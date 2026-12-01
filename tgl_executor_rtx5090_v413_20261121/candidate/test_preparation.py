"""Host checks with a closed-form oracle for CNFs on disjoint variable sets."""
import ctypes
import hashlib
import json
import io
import runpy
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from email.message import Message
from pathlib import Path
from threading import Barrier
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sat_exact as sat


def form(*clauses, n=20):
    return dict(n=n, clauses=[list(c) for c in clauses])


class PreparationTests(unittest.TestCase):
    def setUp(self):
        self.scope = sat.PreparationScope()
        self.calls = []
        self.enterContext(patch.object(ctypes, "CDLL", side_effect=AssertionError("GPU disabled")))
        self.addCleanup(sat.close)
        self.native = sat.Native.__new__(sat.Native)
        self.native.mode = "C"
        self.native.run = self.kernel
        self.enterContext(patch.object(sat._READER, "evaluate", self.evaluate))

    def evaluate(self, mode, rows, beta, allocation):
        self.assertEqual(mode, "C")
        return self.native.evaluate(rows, beta)

    def kernel(self,n,f,offsets,pos,neg,repeat,out,stats,perm,total,sort_bytes,times):
        self.calls.append(f)
        self.assertEqual(repeat,1)
        ctypes.cast(sort_bytes,sat.P64)[0] = 12*total + sat.SORT_FIXED_BYTES
        for i in range(f):
            used, product, domain = 0,1,0
            start,end = offsets[i],offsets[i+1]
            if end-start == n-1 and all(pos[start+k] == 2 << k and neg[start+k] == 1 << k for k in range(n-1)):
                # A satisfying string is a run of zeros followed by a run of ones.
                out[i] = 4*(n+1)
                stats[i].domain_width,stats[i].width,stats[i].max_cells = 2,1,2
                stats[i].transitions = 4*n-8
                for j in range(start,end):
                    perm[j] = j-start
                continue
            for j in range(offsets[i],offsets[i+1]):
                p,q = pos[j],neg[j]
                variables = p | q
                self.assertFalse(used & variables, "Oracle requires disjoint clauses")
                used |= variables
                bits = variables.bit_count()
                domain = max(domain,bits)
                product *= (1<<bits) - int(not (p & q))
                perm[j] = j-offsets[i]
            out[i] = 4*product*(1 << (n-used.bit_count()))
            stats[i].domain_width = domain
            stats[i].width,stats[i].max_cells = 0,1
            stats[i].transitions = offsets[i+1]-offsets[i]
        return 0

    def call(self, forms, **kwargs):
        # Decode again on every call to avoid reusing Python object identities.
        wire = json.dumps(forms,sort_keys=True,separators=(",",":")).encode("ascii")
        r = sat.count(dict(formulas=json.loads(wire),mode="C"),preparation_scope=self.scope,**kwargs)
        self.assertEqual(r["input_sha256"], hashlib.sha256(wire).hexdigest())
        return r

    def test_reordered_inputs_new_native_execution_and_exact_counts(self):
        a,b = form((1,)),form((2,-3),(4,))
        with patch.object(sat,"_geometry",wraps=sat._geometry) as geometry, patch.object(sat,"_mask_columns",wraps=sat._mask_columns) as pack:
            first = self.call([a,b,a])
            second = self.call([b,a,b])
            self.assertEqual((geometry.call_count,pack.call_count),(2,2))
        self.assertEqual(self.calls,[3,3])
        self.assertEqual((first["host_preparation"]["misses"],second["host_preparation"]["hits"]),(2,2))
        self.assertEqual([r["K"] for r in first["results"]],[1<<19,3<<17,1<<19])
        self.assertEqual([r["j"] for r in second["results"]],[12<<17,4<<19,12<<17])

    def test_hash_collision_and_strict_wire(self):
        a,b = form((1,)),form((1,-2))
        with patch.object(sat,"_wire_digest",return_value=b"x"*32):
            self.call([a])
            result = self.call([b])
            self.assertEqual(result["host_preparation"]["hits"],0)
            self.assertEqual(result["results"][0]["K"],3<<18)
            self.assertEqual(self.call([a])["host_preparation"]["hits"],1)
        for f in (form((True,)),form((1.0,)),form((0,)),form((21,)),form((2,),n=1)):
            with self.subTest(f=f), self.assertRaises(ValueError):
                self.call([f])
        self.assertEqual(len(self.calls),3)

    def test_warm_call_checks_fresh_native_output(self):
        a = form((1,))
        self.call([a])
        def corrupt(*args):
            self.kernel(*args)
            args[6][0] = 1
            return 0
        self.native.run = corrupt
        with self.assertRaisesRegex(RuntimeError,"Numerador exato"):
            self.call([a])
        self.assertEqual(self.calls,[1,1])
        self.assertIsNone(sat._PREPARED.owner)

    def test_concurrent_local_scopes(self):
        start = Barrier(2)
        def request(scope):
            start.wait(timeout=5)
            return sat.count(dict(formulas=[form((1,))],mode="C"),preparation_scope=scope)
        with ThreadPoolExecutor(2) as pool:
            reports = list(pool.map(request,[self.scope,sat.PreparationScope()]))
        for r in reports:
            self.assertEqual((r["host_preparation"]["hits"],r["host_preparation"]["misses"]),(0,1))
            self.assertEqual(r["results"][0]["K"],1<<19)

    def test_lru_scope_and_policy_rotation(self):
        a,b,c = (form((v,)) for v in (1,2,3))
        with patch.object(sat,"PREPARATION_ENTRIES",2):
            self.call([a,b])
            self.call([b])
            ctl = self.call([c])["host_preparation"]
            self.assertEqual((ctl["entries"],ctl["evictions"]),(2,1))
            self.assertEqual(self.call([a])["host_preparation"]["misses"],1)
        old = self.scope
        self.scope = sat.PreparationScope()
        self.assertEqual(self.call([a])["host_preparation"]["hits"],0)
        old.close()
        self.assertEqual(self.call([a])["host_preparation"]["hits"],1)
        cfg = sat._configuration()
        with patch.object(sat,"_configuration",return_value=dict(cfg,policy_sha256="alternate-policy")):
            self.assertEqual(self.call([a])["host_preparation"]["hits"],0)
        self.assertEqual(self.call([a])["host_preparation"]["hits"],0)
        self.scope.close()
        self.assertEqual(len(sat._PREPARED.entries),0)

    def test_public_and_memory_pressure(self):
        a = form((1,))
        self.call([a])
        with self.assertRaisesRegex(ValueError,"manifesto"):
            sat.count(dict(formulas=[a]),auto_only=True,preparation_scope=self.scope)
        with self.assertRaises(ValueError):
            sat.count(dict(formulas=[a],preparation_scope="guess"),auto_only=True)
        off = sat.count(dict(formulas=[a],mode="C"))
        self.assertFalse(off["host_preparation"]["enabled"])
        self.assertEqual(off["host_preparation"]["entries"],0)
        for reservation in (sat.BUDGET, sat.BUDGET-sat._request_bound(1,1,1)):
            with patch.object(sat,"PREPARATION_BYTES",reservation):
                small = self.call([a])
                self.assertEqual(small["results"],off["results"])
                self.assertFalse(small["host_preparation"]["enabled"])
        with patch.object(sat,"PREPARATION_BYTES",4200):
            self.assertEqual(self.call([a])["host_preparation"]["entries"],0)

    def test_manifest_and_scope_are_required_for_host_reuse(self):
        chain = form(*[(-k,k+1) for k in range(1,25)],n=25)
        novel = form(*[(k,k) for k in range(1,13)],n=25)
        expected = [26,1<<13]
        for manifest,hits in (("a"*64,0),("a"*64,2),("b"*64,0)):
            report = sat.count(dict(formulas=[chain,novel]),auto_only=True,
                               preparation_scope=self.scope,preparation_manifest_sha256=manifest)
            self.assertEqual(report["host_preparation"]["hits"], hits)
            self.assertEqual([r["K"] for r in report["results"]],expected)
        self.assertEqual(self.calls,[2,2,2])
        resident = tuple(sat._PREPARED.entries)
        with self.assertRaisesRegex(ValueError,"sem calibração"):
            sat.count(dict(formulas=[form((1,),n=27)]),auto_only=True,
                      preparation_scope=self.scope,preparation_manifest_sha256="b"*64)
        self.assertEqual(tuple(sat._PREPARED.entries),resident)
        self.scope.close()
        with self.assertRaisesRegex(ValueError,"Escopo local"):
            sat.count(dict(formulas=[novel]),auto_only=True,
                      preparation_scope="arbitrary",preparation_manifest_sha256="a"*64)

    def test_handler_owns_capability_and_hides_observations(self):
        canonical = ModuleType("bancada.canonical")
        canonical.CanonicalError = ValueError
        canonical.canonical_state = Mock()
        canonical.require_current = Mock(return_value={"canonical_manifest_sha256":"a"*64,"alpha":0.01})
        bench = ModuleType("bancada")
        bench.sat_exact = sat
        with patch.dict(sys.modules,{"bancada":bench,"bancada.canonical":canonical}):
            handler = runpy.run_path(str(Path(__file__).with_name("um_bancada.py")))["H"]
            state = handler._post.__globals__
            state["B"] = SimpleNamespace(_sat_preparation_scope=None)
            novel = form(*[(k,k) for k in range(1,13)],n=25)
            def post(obj, claimed_scope="ignored"):
                h = handler.__new__(handler)
                raw = json.dumps(obj).encode("utf-8")
                h.headers = Message()
                for k,v in (("Content-Type","application/json"),("Content-Length",str(len(raw))),
                            ("Host","127.0.0.1:18777"),("X-Preparation-Scope",claimed_scope)):
                    h.headers[k] = v
                h.path,h.rfile,h.connection = "/api/sat/count",io.BytesIO(raw),Mock()
                h._json = lambda body,code=200: (code,body)
                return h._post()
            for expected_hits,header in ((0,"first"),(1,"second")):
                code,result = post({"formulas":[novel]},header)
                self.assertEqual(code,200)
                self.assertNotIn("host_preparation",result)
                self.assertEqual(sat._PREPARED.hits,expected_hits)
                self.assertEqual(result["results"][0]["K"],1<<13)
            bad,_ = post({"formulas":[novel],"preparation_scope":"arbitrary"})
            self.assertEqual(bad,422)
            state["B"] = SimpleNamespace(_sat_preparation_scope=None)
            self.assertEqual(post({"formulas":[novel]})[0],200)
            self.assertEqual(sat._PREPARED.hits,0)
            self.assertEqual(self.calls,[1,1,1])


if __name__ == "__main__":
    unittest.main()

"""CPU-only contracts, geometry and native ABI boundary tests."""
import ctypes as ct
import hashlib
import json
import math
import random
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import sat_exact as s


BETA_FIXTURE = math.sqrt(math.e) / 137  # synthetic trusted caller
def form(n, clauses):
    return {"n": n, "clauses": clauses}


def pairs(n):
    first = [[-v, v+1] for v in range(1,n,2)]
    return form(n, first + [[-x for x in c] for c in first])


def groups(forms, mode="auto"):
    rows, m, _ = s._normalize({"formulas":forms},mode)
    return [(a,len(rs)) for a,_,rs in s._plan(rows,m)]


class Contracts(unittest.TestCase):
    def test_status_and_pins(self):
        with patch.object(s,"Health",side_effect=AssertionError):
            self.assertEqual(s.status()["origin"],"v413")
        for name,digest in s.PINS.items():
            self.assertEqual(hashlib.sha256((s.ROOT/name).read_bytes()).hexdigest(),digest)
        self.assertEqual(ct.sizeof(s.Stats),48)

    def test_persistence_and_tampering_before_load(self):
        with tempfile.TemporaryDirectory() as td, patch.object(s,"ROOT",Path(td)):
            orig = Path(s.__file__).parent/"sat_cuda"/"config.json"
            cfg=json.loads(orig.read_text(encoding="utf-8-sig"))
            cfg["mode"]="B"
            (s.ROOT/"config.json").write_text(json.dumps(cfg))
            self.assertEqual(s.status()["mode"],"B")
            (s.ROOT/s.NAMES["B"]).write_bytes(b"changed")
            with patch.object(ct,"CDLL",side_effect=AssertionError), self.assertRaises(RuntimeError):
                s.Native("B")
            cfg["budget_bytes"] *= 2
            (s.ROOT/"config.json").write_text(json.dumps(cfg))
            with self.assertRaises(RuntimeError):
                s.status()

    def test_trivial_orders_and_free_variables(self):
        with patch.object(s._READER,"evaluate",side_effect=AssertionError):
            r=s.count({"formulas":[form(24,[]),form(0,[[]]),form(0,[]),form(7,[[1],[]])]})
        self.assertEqual([x["K"] for x in r["results"]],[1<<24,0,1,0])
        self.assertTrue(all(x["j"] == 4*x["K"] for x in r["results"]))
        self.assertEqual(sorted(i for g in r["groups"] for i in g["indices"]),list(range(4)))

    def test_policy_and_order_pins(self):
        forms=[form(2,[]),form(0,[[]])]
        result=s.count({"formulas":forms})
        self.assertEqual(result["policy_sha256"],hashlib.sha256((s.ROOT/"config.json").read_bytes()).hexdigest())
        encoded=json.dumps(forms,sort_keys=True,separators=(",",":")).encode()
        self.assertEqual(result["input_sha256"],hashlib.sha256(encoded).hexdigest())
        self.assertNotEqual(result["input_sha256"],s.count({"formulas":forms[::-1]})["input_sha256"])
        with self.assertRaises(ValueError):
            s.count({"formulas":forms},expected_policy_sha256="outdated")
        with self.assertRaises(ValueError):
            s.count({"formulas":forms,"mode":"C"},auto_only=True)
        self.assertTrue(s.count({"formulas":forms},auto_only=True,
                                expected_policy_sha256=result["policy_sha256"])["ok"])

    def test_peak_memory_arenas_and_shared(self):
        rows,_,_=s._normalize({"formulas":[pairs(20)]*8},"C")
        b=s._allocation("B",rows)
        self.assertEqual(b.shared,2048*s.RESIDENT_BLOCKS)
        narrow=s._allocation("C",rows)
        self.assertEqual(narrow.shared,8*16*4)
        rows[0].width=16
        wide=s._allocation("C",rows)
        self.assertEqual(wide.device-narrow.device,16<<16)
        self.assertEqual(wide.shared,1024*s.RESIDENT_BLOCKS)
        with patch.object(s,"BUDGET",wide.device+wide.host+wide.shared-1),self.assertRaises(ValueError):
            s._allocation("C",rows)

    def test_bad_input_never_dispatches(self):
        invalid=[form(True,[]),form(25,[]),form(-1,[]),form(1,[[0]]),form(2,[[3]]),
                 form(1,[[],[False]]),form(1,[[1.0]]),form(1,["abc"]),form(1,[[None]]),
                 {"n":2,"clauses":[],"permutation":[]}]
        with patch.object(s._READER,"evaluate",side_effect=AssertionError):
            for x in invalid:
                with self.subTest(x=x), self.assertRaises(ValueError):
                    s.count({"formulas":[x]})
            for payload in ({"formulas":[]},{"formulas":[form(0,[])]*65},{"formulas":[form(1,[[1]*33000])]},
                            {"formulas":[form(0,[])],"beta":0},{"formulas":[form(1,[[1]])]}):
                with self.assertRaises(ValueError):
                    s.count(payload)

    def test_selection_and_tail(self):
        for n in (20,22,24):
            for f in (8,32,64):
                self.assertEqual(groups([pairs(n)]*f),[("B" if n==20 and f<64 else "C",f)])
        self.assertEqual(groups([pairs(22)]*9),[("C",8),("B",1)])
        self.assertEqual(groups([form(7,[[2,-1]])]),[("B",1)])

    def test_cost_admission(self):
        cheap = form(24,[[1]]*260)
        self.assertEqual(groups([cheap]),[("C",1)])
        with self.assertRaises(ValueError):
            groups([cheap],"B")
        wide=form(24,[list(range(1,25))]*2)
        for forms in ([cheap,wide],[wide,cheap]):
            self.assertEqual(groups(forms),[("B",1),("C",1)])
        with self.assertRaises(ValueError):
            groups([wide],"C")
        with self.assertRaises(ValueError):
            groups([form(20,[list(range(1,21))]*34)],"C")
        self.assertEqual(groups([form(24,[list(range(1,25))])],"C"),[("C",1)])

    def test_structural_profile(self):
        # Independent stable graph traversal and set intersections at every cut.
        rnd=random.Random(413)
        for _ in range(100):
            n=rnd.randrange(1,12)
            scopes=[set(rnd.sample(range(n),rnd.randrange(1,min(n,3)+1))) for _ in range(rnd.randrange(1,16))]
            components=[{v} for v in range(n)]
            for vs in scopes:
                hits=[part for part in components if part & vs]
                components=[part for part in components if part not in hits]+[set.union(*hits)]
            key={v:min(part) for part in components for v in part}
            ordered=sorted(scopes,key=lambda vs:key[min(vs)])
            left=set();width=domain=terms=0
            for i,clause in enumerate(ordered):
                before=left.intersection(set().union(*ordered[i:]))
                left |= clause
                after=left.intersection(set().union(*ordered[i+1:]))
                width=max(width,len(after));domain=max(domain,len(before|clause));terms+=1<<len(before|after)
            self.assertEqual(s._geometry(n,[(sum(1<<v for v in vs),0) for vs in scopes]),(width,terms,domain))

    def test_mixed_and_no_retry(self):
        data=[pairs(22),form(1,[[1]]),form(0,[])]+[pairs(22)]*7
        def fake(arm,rs,beta,size):
            k=(1<<(rs[0].n//2)) if arm=="C" else 1
            return [4*k]*len(rs),{}
        with patch.object(s._READER,"evaluate",side_effect=fake) as run:
            r=s.count({"formulas":data},beta=BETA_FIXTURE)
            self.assertEqual(run.call_count,2)
            self.assertEqual([x["K"] for x in r["results"]],[2048,1,1]+[2048]*7)
        with patch.object(s._READER,"evaluate",side_effect=[([8192]*8,{}),RuntimeError("uncertain")]) as run, patch.object(s,"close") as close:
            with self.assertRaisesRegex(RuntimeError,"uncertain"):
                s.count({"formulas":data},beta=BETA_FIXTURE)
            self.assertEqual(run.call_count,2)
            close.assert_called_once()

    def test_context_switch_and_failed_close(self):
        owner=s.Reader()
        owner.health=Mock()
        order=[]
        def lib(arm):
            result=Mock()
            result.init.side_effect=lambda pci:order.append("init "+arm) or 0
            result.close.side_effect=lambda:order.append("close "+arm) or 0
            result.evaluate.return_value=([4],{})
            result.bytes.return_value=1024
            def memory(values):
                values[:] = [2048,64,16,2128,2128]
                return 0
            result.memory.side_effect=memory
            return result
        with patch.object(s,"Native",side_effect=lib):
            owner.evaluate("B",[],BETA_FIXTURE,s.Allocation(1024,64,16))
            owner.evaluate("B",[],BETA_FIXTURE,s.Allocation(512,32,16))
            owner.evaluate("C",[],None,s.Allocation(2048,64,16))
            self.assertEqual(order,["init B","close B","init C"])
            owner.libs["C"].check.side_effect=RuntimeError("cleanup")
            with self.assertRaises(RuntimeError):
                owner.close()
            with self.assertRaisesRegex(RuntimeError,"reinício"):
                owner.evaluate("B",[],None,1)

    def test_native_abi_mocks(self):
        rows,_,_ = s._normalize({"formulas":[form(3,[[1,1,-1],[2]]),form(3,[[-3]])]},"C")
        for arm in ("B","C"):
            native=s.Native.__new__(s.Native);native.mode=arm
            def kernel(*args):
                if arm=="B":
                    a,n,f,off,p,q,beta,repeat,out,t=args
                    self.assertEqual((a,beta),(1,BETA_FIXTURE))
                else:
                    n,f,off,p,q,repeat,out,stats,perm,m,sz,t=args
                    self.assertEqual(m,3)
                    for i,row in enumerate(rows):
                        stats[i].width,stats[i].transitions=row.width,row.terms
                    perm[:]=[0,1,0]
                    ct.cast(sz,s.P64)[0]=12*m+196
                self.assertEqual((n,f,repeat),(3,2,1))
                self.assertEqual((off[:],p[:],q[:]),([0,2,3],[1,2,0],[1,0,4]))
                out[:]=[16,16]
                return 0
            native.run=kernel
            self.assertEqual(native.evaluate(rows,BETA_FIXTURE)[0],[16,16])
            if arm=="C":
                def bad(*args):
                    kernel(*args);args[8][1]=0
                    return 0
                native.run=bad
                with self.assertRaisesRegex(RuntimeError,"Permutação"):
                    native.evaluate(rows,None)

    def test_physical_guards(self):
        h=s.Health.__new__(s.Health);h.handle=None
        def guard(free,t,extra):
            def mem(_,p):
                m=ct.cast(p,ct.POINTER(s.Memory)).contents
                m.total=32<<30;m.free=free
                return 0
            def temp(_,sensor,p):
                ct.cast(p,s.P32)[0]=t;return 0
            h.temp,h.mem=temp,mem
            h.guard(extra)
        guard(s.RESERVE+512,79,512)
        for fr,t,extra in [(s.RESERVE,80,0),(s.RESERVE+511,79,512),(0,30,0)]:
            with self.assertRaises(RuntimeError):
                guard(fr,t,extra)

    def test_serialization(self):
        entered=threading.Event();release=threading.Event();second=threading.Event()
        calls=[]
        def fake(*args):
            calls.append(1)
            if len(calls)==1:
                entered.set();release.wait(3)
            return [4],{}
        def invoke():
            return s.count({"formulas":[form(1,[[1]])]},beta=BETA_FIXTURE)
        from concurrent.futures import ThreadPoolExecutor
        with patch.object(s._READER,"evaluate",side_effect=fake), ThreadPoolExecutor(2) as pool:
            a=pool.submit(invoke)
            self.assertTrue(entered.wait(3))
            def other():
                second.set();return invoke()
            b=pool.submit(other);self.assertTrue(second.wait(3))
            self.assertEqual(len(calls),1)
            release.set();self.assertTrue(a.result()["ok"] and b.result()["ok"])

if __name__=="__main__":
    unittest.main()

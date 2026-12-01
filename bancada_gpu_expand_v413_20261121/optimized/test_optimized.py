"""Offline equivalence checks against the reviewed R2 production candidate."""
import ctypes
import hashlib
import importlib.util
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sat_exact as opt
from host_controls import control_batch


def baseline():
    spec = importlib.util.spec_from_file_location("host_reference", HERE.parent / "production/sat_exact.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ref = baseline()


def compact(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("ascii")


class HostPreparation(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(ctypes, "CDLL", side_effect=AssertionError("GPU forbidden")))

    def compare(self, forms, mode="C"):
        payload = {"formulas": forms}
        a, _, old_hash = ref._normalize(payload, mode)
        b, _, new_hash = opt._normalize(payload, mode)
        self.assertEqual(hashlib.sha256(compact(forms)).hexdigest(), new_hash)
        self.assertEqual(new_hash, old_hash)
        for first, second in zip(a, b, strict=True):
            self.assertEqual(list(first.masks), list(second.masks))
            for key in ("index","n","trivial","terms","domain","width","literals","visits"):
                self.assertEqual(getattr(first, key), getattr(second, key))
        return a, b

    def test_corpus_and_two_zero_controls(self):
        cases = json.loads((HERE.parent / "corpus/CASES.json").read_bytes())["cases"]
        forms = [{"n": f["n"], "clauses": f["clauses"]} for f in cases]
        forms.extend([{"n": 0, "clauses": []}, {"n": 0, "clauses": [[]]}])
        self.compare(forms)
        self.compare(forms, "B")

    def test_per_request_cache_and_strict_types(self):
        valid = {"n": 2, "clauses": [[1,-2]]}
        for literal in (True, False, 1.0, "1", None, [1]):
            with self.subTest(literal=literal), self.assertRaises(ValueError):
                opt._normalize({"formulas": [valid, {"n": 2, "clauses": [[literal,-2]]}]}, "C")
        with self.assertRaises(ValueError):
            opt._normalize({"formulas": [valid, {"n": 1, "clauses": [[1,-2]]}]}, "C")
        for bad in ({"n": True, "clauses": []}, {"n": 32, "clauses": []},
                    {"n": 2, "clauses": [(1,)]}, {"n": 2, "clauses": [[0]]}):
            with self.assertRaises(ValueError):
                opt._normalize({"formulas": [valid, bad]}, "C")
        first, _, digest = opt._normalize({"formulas": [valid, valid]}, "C")
        self.assertIs(first[0].masks, first[1].masks)
        valid["clauses"][0][0] = -1
        second, _, changed = opt._normalize({"formulas": [valid, valid]}, "C")
        self.assertNotEqual(digest, changed)
        self.assertEqual(list(first[0].masks), [(1, 2)])
        self.assertEqual(list(second[0].masks), [(0, 3)])

    def test_input_identity_tracks_order_and_literal_multiplicity(self):
        hashes = set()
        for clauses in ([[1,-2],[1]], [[1],[1,-2]], [[-2,1],[1]], [[1,1,-2],[1]]):
            form = {"n": 2, "clauses": clauses}
            self.compare([form, {"n": 2, "clauses": []}, form])
            hashes.add(opt._normalize({"formulas": [form]}, "C")[2])
        self.assertEqual(len(hashes), 4)

    def test_byte_limit_includes_envelope(self):
        forms = [{"n": 1, "clauses": [[1]]}] * 3
        for extra in ({}, {"mode": "C"}):
            payload = dict(formulas=forms, **extra)
            length = len(compact(payload))
            for m in (ref, opt):
                with patch.object(m, "MAX_BODY", length):
                    m._normalize(payload, "C")
                with patch.object(m, "MAX_BODY", length-1), self.assertRaises(ValueError):
                    m._normalize(payload, "C")

    def test_native_columns_offsets_results_and_permutation(self):
        forms = [{"n":31,"clauses":v} for v in ([], [[]], [[31,-31],[1,1]], [[-1]])]
        a, b = self.compare(forms)
        for rows, m in ((a, ref), (b, opt)):
            for row in rows:
                if row.trivial is not None:
                    row.width, row.terms, row.domain = m._geometry(row.n, row.masks)
            for arm in ("B", "C"):
                native = m.Native.__new__(m.Native)
                native.mode = arm
                def kernel(*args):
                    if arm == "C":
                        n,f,offsets,pos,neg,repeat,out,stats,perm,total,sorting,times = args
                        self.assertEqual(total, 4)
                        perm[:] = [0,1,0,0]
                        ctypes.cast(sorting,m.P64)[0] = 12*total+252
                        for i,r in enumerate(rows):
                            stats[i].width, stats[i].domain_width = r.width, r.domain
                            stats[i].transitions, stats[i].max_cells = r.terms, 1 << r.width
                    else:
                        _,n,f,offsets,pos,neg,_,repeat,out,times = args
                    self.assertEqual((n,f,repeat), (31,4,1))
                    self.assertEqual(offsets[:], [0,0,1,3,4])
                    self.assertEqual(pos[:], [0,1<<30,1,0])
                    self.assertEqual(neg[:], [0,1<<30,0,1])
                    out[:] = [1<<33,0,1<<32,1<<32]
                    return 0
                native.run = kernel
                self.assertEqual(native.evaluate(rows, .01)[0], [1<<33,0,1<<32,1<<32])
                if arm == "C":
                    def corrupt(*args):
                        kernel(*args)
                        args[8][1] = 0
                        return 0
                    native.run = corrupt
                    with self.assertRaisesRegex(RuntimeError, "Permutação"):
                        native.evaluate(rows, .01)

    def test_zero_length_abi(self):
        rows = opt._normalize({"formulas": [{"n":0,"clauses":[]}]}, "B")[0]
        native = opt.Native.__new__(opt.Native)
        native.mode = "B"
        def kernel(arm,n,f,offsets,pos,neg,beta,repeat,out,times):
            self.assertEqual((offsets[:],pos[:],neg[:]), ([0,0],[],[]))
            out[0] = 4
            return 0
        native.run = kernel
        self.assertEqual(native.evaluate(rows, .01)[0], [4])

    def test_unique_control_and_repeated_control(self):
        for unique in (False, True):
            forms, js = control_batch(26, 1024, unique=unique, seed=413)
            self.assertEqual(len(set(map(compact,forms))), 1024 if unique else 22)
            self.assertEqual(len(js), 1024)
            self.assertTrue(all(j % 4 == 0 and 0 <= j <= 4 << 26 for j in js))
            self.compare(forms)

    def calibrated(self, rules):
        directory = Path(self.enterContext(TemporaryDirectory()))
        cfg = json.loads((opt.ROOT / "config.json").read_bytes())
        policy = compact(dict(schema=1, dll_sha256=opt.PINS, pci=opt.PCI,
                              gpu_uuid=opt.GPU_UUID.decode(), rules=rules))
        name = "expanded_policy.json"
        (directory / name).write_bytes(policy)
        cfg["calibration"] = dict(file=name, sha256=hashlib.sha256(policy).hexdigest())
        (directory / "config.json").write_bytes(compact(cfg))
        with patch.object(opt, "ROOT", directory):
            return opt._configuration()

    def test_selector_singleton_and_control64(self):
        for n in (25, 26):
            forms = [{"n":n,"clauses":[[1]]}] * 65
            rows = opt._normalize({"formulas":forms}, "auto")[0]
            rule = dict(n=n,batch=1,min_clauses=1,max_clauses=1,max_width=1,
                        max_domain=1,max_terms=1,evidence_sha256="1"*64)
            self.assertEqual(len(opt._plan(rows[:1],"auto",[rule])[0][2]), 1)
            with self.assertRaises(ValueError):
                opt._plan(rows[:64],"auto",[rule])
            rules = self.calibrated([dict(rule,batch=64,strategy="capacity64"),rule])["rules"]
            groups = opt._plan(rows,"auto",rules)
            self.assertEqual([len(g) for _,_,g in groups], [64,1])
            self.assertTrue(all(reason == opt.CAPACITY_REASON for _,reason,_ in groups))
        self.assertEqual(opt.status()["limits"]["approved_cells"], 0)

    def test_exact_mask_identity(self):
        forms = [{"n": n, "clauses": clauses} for n,clauses in (
            (25, [[1,-2],[3]]), (25, [[-2,1,1],[3]]), (25, [[3],[1,-2]]),
            (26, [[1,-2],[3]]), (25, [[1,2],[3]]))]
        rows = opt._normalize({"formulas":forms}, "auto")[0]
        rows[1].masks = list(rows[1].masks)
        self.assertEqual(opt._unique_formulas(rows), 4)

    def test_gain_capacity_dispatch_and_order(self):
        capacity = dict(strategy="capacity64", n=25, batch=64, min_clauses=1,
                        max_clauses=1, max_width=8, max_domain=8, max_terms=opt.MAX_C_TERMS,
                        evidence_sha256="2"*64)
        gain = dict(capacity, strategy="gain", batch=128, min_unique_formulas=1,
                    max_unique_formulas=1, evidence_sha256="3"*64)
        cfg = self.calibrated([capacity, gain])
        unique = [{"n":25, "clauses":[[i+1 for i in range(8) if code & (1<<i)]]}
                  for code in range(1,129)]
        repeated = [unique[0]] * 128
        def exact_single_clause(arm,rows,beta,allocation):
            self.assertEqual(arm, "C")
            return [4*((1<<r.n) - (1<<(r.n - next(iter(r.masks))[0].bit_count()))) for r in rows], {}
        cases = [(unique+[unique[0]], [64,64,1]), (repeated+[unique[1]], [128,1]),
                 (unique+repeated+[unique[2]], [128,64,64,1])]
        with patch.object(opt,"_configuration",return_value=cfg), patch.object(opt._READER,"evaluate",exact_single_clause):
            for forms,sizes in cases:
                result = opt.count({"formulas": forms}, auto_only=True)
                self.assertEqual([g["size"] for g in result["groups"]], sizes)
                for group in result["groups"]:
                    expected_reason = "calibração " + gain["evidence_sha256"] if group["size"]==128 else opt.CAPACITY_REASON
                    self.assertEqual(group["reason"], expected_reason)
                expected = [(1<<25) - (1<<(25-len(f["clauses"][0]))) for f in forms]
                self.assertEqual([(r["K"],r["j"]) for r in result["results"]], [(k,4*k) for k in expected])
        bounded = self.calibrated([capacity,dict(gain,min_unique_formulas=2,max_unique_formulas=3)])["rules"]
        for count,size in ((1,64),(2,128),(3,128),(4,64)):
            forms = [unique[i%count] for i in range(128)]
            rows = opt._normalize({"formulas":forms},"auto")[0]
            self.assertEqual(len(opt._plan(rows,"auto",bounded)[0][2]),size)
        rows = opt._normalize({"formulas": repeated},"auto")[0]
        with patch.object(opt,"MAX_C_TERMS",sum(row.terms for row in rows)-1), self.assertRaisesRegex(ValueError,"trabalho C"):
            opt._plan(rows,"auto",cfg["rules"])
        with self.assertRaisesRegex(ValueError,"memória"):
            opt._plan(rows,"auto",cfg["rules"],request_bytes=opt.BUDGET)
        for form in (dict(n=27,clauses=[[1]]),dict(n=29,clauses=[[1]]),dict(n=25,clauses=[[1],[2]])):
            with self.assertRaisesRegex(ValueError,"sem calibração"):
                opt._plan(opt._normalize({"formulas":[form]},"auto")[0],"auto",cfg["rules"])

    def test_policy_rejects_invalid_bounds(self):
        base = dict(n=25,batch=128,min_clauses=1,max_clauses=1,max_width=1,
                    max_domain=1,max_terms=100,evidence_sha256="4"*64)
        for fields in ({}, {"min_unique_formulas":1}, {"min_unique_formulas":True,"max_unique_formulas":4},
                       {"min_unique_formulas":5,"max_unique_formulas":4},
                       {"min_unique_formulas":1,"max_unique_formulas":129},
                       {"min_unique_formulas":1,"max_unique_formulas":1.0},
                       {"strategy":"capacity64"}, {"strategy":"capacity64","batch":64,"max_unique_formulas":22},
                       {"strategy":"unknown","batch":64}):
            with self.subTest(fields=fields), self.assertRaises(RuntimeError):
                self.calibrated([dict(base,**fields)])


if __name__ == "__main__":
    unittest.main()

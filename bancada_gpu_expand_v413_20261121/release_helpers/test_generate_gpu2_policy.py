"""Exercise GPU2 policy generation on synthetic events in a private directory."""
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_gpu2_policy as generator

release = generator.release


def fixture(root):
    run = root / "host_test"
    for directory in (run, root/"production", root/"corpus"):
        directory.mkdir()
    pins = {}
    for folder in ("runtime", "optimized"):
        for name in ("sat_exact.py", "sat_cuda/config.json", "sat_cuda/batch_reader.dll", "sat_cuda/frontier_fast.dll"):
            dest = root / folder / name
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_bytes((generator.W / folder / name).read_bytes())
            pins[str(dest)] = release.file_sha(dest)
    case = dict(id="x", n=25, clauses=[[1]], j=4*(1<<24))
    corpus = root / "corpus/CASES.json"
    corpus.write_bytes(release.encode(dict(cases=[case])))
    pins[str(corpus)] = release.file_sha(corpus)
    compact = release.compact_hash
    controls = {0:[dict(id="n0/empty",n=0,clauses=[],j=4),dict(id="n0/unsat",n=0,clauses=[[]],j=0)], 25:[case]}
    def proof(cases):
        return dict(count=len(cases), ids_sha256=compact([c["id"] for c in cases]),
                    input_sha256=compact([dict(n=c["n"],clauses=c["clauses"]) for c in cases]),
                    j_sha256=compact([c["j"] for c in cases]))
    control_proofs = {str(n):proof(cases) for n,cases in controls.items()}
    criterion = dict(pairs=20,min_median_gain=.1,min_ci95_gain=.1,min_positive_pairs=19,p95_ratio_max=1.05)
    _, width, domain, terms = release.formula_shape(case)
    binding = lambda d: dict(path=str(root/d/"sat_exact.py"),sha256=pins[str(root/d/"sat_exact.py")])
    frozen = dict(configs=[], controls=control_proofs, pins=pins, criterion=criterion, resamples=10000, seed=123,
                  candidate_module=binding("optimized"),baseline_module=binding("runtime"),
                  formulas=[dict(**case, masks_sha256=compact([25,[[1,0]]]),
                                 formula_sha256=compact(dict(n=25,clauses=[[1]])),
                                 geometry=dict(width=width,domain=domain,terms=terms))])
    def arm(p,label,chunk,ms):
        return dict(**p, label=label, chunk=chunk, calls=(p["count"]+chunk-1)//chunk, request_ms=ms)
    events = [dict(kind="control", n=n, label=l, result=arm(control_proofs[str(n)],l,64,1))
              for n in controls for l in ("old","opt")]
    stats = {}
    for contrast,size,ms,status in (("aggregation",64,2,"IDENTITY_CONTROL"),("aggregation",128,1,"GAIN"),
                                    ("aggregation",256,2,"NO_ROBUST_GAIN"),("implementation",512,1,"GAIN")):
        key = f"{contrast}/corpus/n25/{size}"
        div = dict(masks=dict(min_unique=1,max_unique=1,min_unique_ratio=1/size,max_unique_ratio=1/size))
        details = dict(n=25,batch=size,contrast=contrast,stratum="corpus",distinctness=div)
        packet = proof([case]*size)
        pairs = [dict(**packet,order=("AB","BA")[j%2],case_indices=[0]*size,unique_counts=dict(masks=1)) for j in range(20)]
        frozen["configs"].append(dict(**details,key=key,pairs=pairs))
        for j in range(-1,20):
            order = "BA" if j < 0 else pairs[j]["order"]
            a = arm(packet, "old" if contrast=="implementation" else "opt",size if contrast=="implementation" else 64,2)
            b = arm(packet, "opt",size,ms)
            events.append(dict(kind="warmup" if j<0 else "pair",index=j,key=key,order=order,
                               arms={k:{"A":a,"B":b}[k] for k in order}))
        gain = 1-ms/2
        stats[key] = dict(**details,status=status,gain=gain,ci95=[gain,gain],p95_ms=[2,ms],
                          positive_pairs=20 if gain else 0,timed_outputs=40*size)
    (run/"FROZEN.json").write_bytes(release.encode(frozen))
    plan = release.file_sha(run/"FROZEN.json")
    events = [dict(kind="started",plan=plan),*events,dict(kind="finished")]
    (run/"TIMINGS.jsonl").write_text("".join(json.dumps(e)+"\n" for e in events),encoding="utf-8")
    result = dict(status="ANALYZED",plan_sha256=plan,configs=stats,criterion=criterion,log_sha256=release.file_sha(run/"TIMINGS.jsonl"))
    (run/"RESULT.json").write_bytes(release.encode(result))
    return plan, release.file_sha(run/"RESULT.json")


class Generation(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory())).resolve()
        self.pins = fixture(self.root)
        self.enterContext(patch.object(generator,"W",self.root))
        self.enterContext(patch.object(release,"W",self.root))

    def test_only_measured_rules_and_bytewise_stage(self):
        path = generator.generate(*self.pins)
        receipt = json.loads(path.read_bytes())
        policy = json.loads((path.parent/"sat_cuda/expanded_policy.json").read_bytes())
        rules = policy["rules"]
        self.assertEqual({r["strategy"]:r["batch"] for r in rules},{"capacity64":64,"gain":128})
        self.assertEqual([(r["min_unique_formulas"],r["max_unique_formulas"]) for r in rules if r["strategy"]=="gain"],[(1,1)])
        self.assertTrue(all(r["evidence_sha256"] == self.pins[1] for r in rules))
        self.assertEqual(set(c["key"] for c in policy["provenance"]["cells"]),
                         {"aggregation/corpus/n25/64","aggregation/corpus/n25/128"})
        self.assertEqual(receipt["files"]["sat_exact.py"],release.file_sha(self.root/"optimized/sat_exact.py"))
        self.assertEqual(path, generator.generate(*self.pins))
        (path.parent/"sat_exact.py").write_text("different",encoding="ascii")
        with self.assertRaisesRegex(ValueError,"Existing stage differs"):
            generator.generate(*self.pins)
        self.assertEqual((path.parent/"sat_exact.py").read_text(),"different")

    def test_corruption_and_result_link(self):
        with self.assertRaisesRegex(ValueError,"SHA-256"):
            generator.generate(self.pins[0],"f"*64)
        path = self.root/"host_test/RESULT.json"
        result = json.loads(path.read_bytes())
        result["configs"]["aggregation/corpus/n25/256"]["status"] = "GAIN"
        path.write_bytes(release.encode(result))
        with self.assertRaisesRegex(ValueError,"outcome"):
            generator.generate(self.pins[0],release.file_sha(path))
        (self.root/"runtime/sat_exact.py").write_bytes(b"altered")
        with self.assertRaisesRegex(ValueError,"Frozen source changed"):
            generator.generate(self.pins[0],release.file_sha(path))
        self.assertFalse((self.root/"production/gpu2").exists())


if __name__ == "__main__":
    unittest.main()

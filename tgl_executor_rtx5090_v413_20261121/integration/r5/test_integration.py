"""CPU-only GPU3 install verification and HTTP smoke fixtures."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch
import json
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify_installed as v
import smoke_live as smoke


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(v.http.client,"HTTPConnection",side_effect=AssertionError("Network disabled")))
        self.enterContext(patch.object(v.subprocess,"run",side_effect=AssertionError("Process probe disabled")))
        self.install_fixture(dict(approve_generic_candidate=True, qualified_cells=["n31_unique","n25_unique"]))

    def install_fixture(self, review_fields):
        root = Path(self.enterContext(TemporaryDirectory()))
        bench,work = root/"Bancada",root/"work"
        cuda = bench/"bancada/sat_cuda"
        docs,manifest,plan_path = cuda/"tgl_executor_v413",bench/"canonical_contracts.json",work/"release/PLAN.json"
        for name,path in dict(W=work,BENCH=bench,MANIFEST=manifest,CONFIG=cuda/"config.json",DOCS=docs,PLAN=plan_path).items():
            self.enterContext(patch.object(v,name,path))
        self.old = {}
        def write(p,data):
            raw = data if isinstance(data,bytes) else json.dumps(data).encode()
            p.parent.mkdir(exist_ok=True,parents=True)
            p.write_bytes(raw)
            return dict(sha256=v.digest(raw),bytes=len(raw))
        def original(p,data):
            row = dict(path=str(p),**write(p,data))
            self.old[p]=row
            return row
        science = dict(version="v413",script=original(root/"original.py",b"science"),
                       seal=original(root/"seal.json",b"seal"))
        sections = dict(canonical=science,contracts={"testing":{}},sources=[],sincronizacao={})
        self.enterContext(patch.object(v,"SCIENCE",{k:v.json_pin(x) for k,x in sections.items()}))
        dlls = {name:original(cuda/name, name.encode())["sha256"] for name in ("batch_reader.dll","frontier_fast.dll")}
        policy = original(cuda/"expanded_policy.json",dict(dll_sha256=dlls,rules=[{},{}]))
        cfg = dict(mode="auto",origin="v413",pci="fixture",dll_sha256=dlls,evidence={},
                   calibration=dict(file="expanded_policy.json",sha256=policy["sha256"]))
        config = original(v.CONFIG,cfg)
        self.preserved = root/"app.py"
        original(self.preserved,b"app")
        original(bench/"ferramentas/iniciar_persistente.py",b"startup")
        for name in ("um_bancada.py","bancada/sat_exact.py"):
            original(bench/name,b"old code")
        old_manifest = original(manifest,dict(**sections,deployment_id="B21-v413-GPU2"))["sha256"]
        base_sha = write(work/"BASELINE.json",dict(files=list(self.old.values()),deployment_id="B21-v413-GPU2"))["sha256"]
        winners = ["n25_unique","n31_unique"]
        cells = {k:dict(eligible_for_runtime_review=True,exact_completed_triples=20) for k in winners}
        ev = {}
        def evidence(name,obj):
            pin = write(work/name,obj)["sha256"]
            ev[str(Path(name))] = pin
            return pin
        prior_sha = evidence("energy/FROZEN_R4.json",dict(schema=4))
        obs = "energy/CONCURRENT_GUI_OBSERVATION.json"
        previous = dict(experiment="R4",status="NOT_APPROVED_FOR_ACTIVATION",freeze_sha256=prior_sha,
                        observation_path=obs,observation_sha256=evidence(obs,b"historic observation"))
        criterion = {"fixture":5}
        freeze_sha = evidence("energy_control/FROZEN.json",dict(schema=5,horizon=8,criterion=criterion,r4_freeze_sha256=prior_sha))
        raw_path = "energy_control/TIMINGS.jsonl"
        raw_sha = evidence(raw_path,b"synthetic R5 events")
        evidence("review/ENERGY_CONTROL_HARNESS_REVIEW_R5.json",dict(status="PASS_CPU_R5_PARA_FREEZE",
                 sha256_freeze_especificado=freeze_sha,r4_freeze_sha256=prior_sha,criterio=criterion))
        result_path = "energy_control/RESULT.json"
        result_sha = evidence(result_path,dict(schema=5,freeze=freeze_sha,raw=raw_sha,cells=cells))
        review_path = Path("review/FINAL.json")
        review_sha = evidence(review_path,dict(status="PASS",result_sha256=result_sha,**review_fields))
        rows,code = [],[]
        def install(p,data):
            r = write(p,data)
            rows.append(dict(destination=str(p),before=self.old.get(p,{}).get("sha256"),after=r["sha256"],bytes=r["bytes"]))
            if p!=manifest:
                code.append(dict(path=p.relative_to(bench).as_posix(),**r))
            return r["sha256"]
        for path in (bench/"um_bancada.py",bench/"bancada/sat_exact.py",docs/"BINDING.json",docs/"LEITURA.md"):
            install(path,b"fixture")
        basis="eligible_for_runtime_review"
        deploy = "B21-v413-GPU3"
        self.summary = dict(schema=5,experiment=v.EXPERIMENT,deployment=deploy,previous_trial=previous,horizon=8,
                            complete_triples_per_cell=20,result_path=result_path,result_sha256=result_sha,
                            raw_evidence=raw_path,raw_sha256=raw_sha,freeze_sha256=freeze_sha,r4_freeze_sha256=prior_sha,
                            criterion=criterion,cells=cells,qualified_cells=winners,review_sha256=review_sha)
        summary = install(docs/"ENERGY_SUMMARY.json",self.summary)
        ext = self.extension = dict(previous_manifest_sha256=old_manifest,experiment=v.EXPERIMENT,previous_trial=previous,
                   runtime=dict(qualified_cells=winners,qualification_basis=basis),
                   energy=dict(sha256=summary,result_sha256=result_sha))
        manifest_sha = install(manifest,dict(**sections,deployment_id=deploy,code=code,
                                             extensions=dict(tgl_executor_gpu3=ext)))
        self.plan = dict(deployment_id=deploy,experiment=v.EXPERIMENT,previous_trial=previous,
                         files=rows,previous_manifest_sha256=old_manifest,qualified_cells=winners,qualification_basis=basis,
                         evidence={"BASELINE.json":base_sha,**ev})
        self.plan_sha = write(plan_path,self.plan)["sha256"]
        self.identity = dict(deployment_id=deploy,canonical_version="v413",canonical_manifest_sha256=manifest_sha,
                             um_py_sha256=science["script"]["sha256"],seal_sha256=science["seal"]["sha256"])
        self.contracts = dict(ok=True,**self.identity,contracts=sections["contracts"])
        self.state = self.identity,cfg,config["sha256"],2
        self.status = dict(ok=True,**{k:cfg[k] for k in ("mode","pci","origin","dll_sha256")},
                           evidence={"expanded":cfg["calibration"]},policy_sha256=config["sha256"],
                           canonical_at_delivery=self.contracts,limits=dict(n_max=31,max_formulas=1024,approved_cells=2))

    def reply(self,payload,pin):
        self.assertEqual(pin,self.state[2])
        if "preparation_scope" in payload:
            return 422,dict(erro="SAT_EXPECTED_FORMULAS",canonical_at_delivery=self.contracts)
        forms = payload["formulas"]
        results,groups = [],[]
        for f in forms:
            fixed = {abs(unit[0]) for unit in f["clauses"] if len(unit)==1}
            self.assertEqual(len(fixed),len(f["clauses"]))
            k = 2**(f["n"]-len(fixed))
            results.append(dict(K=k,j=4*k,mode="C"))
        for n in (31,25):
            indices = [i for i,f in enumerate(forms) if f["n"]==n]
            for start in range(0,len(indices),64):
                groups.append(dict(n=n,mode="C",size=64,indices=indices[start:start+64]))
        return 200,dict(ok=True,results=results,groups=groups,dll_sha256=self.state[1]["dll_sha256"],
                        input_sha256=v.json_pin(forms),canonical_at_delivery=self.contracts,policy_sha256=pin)

    def observations(self):
        def get(port,path,validator=None):
            obj={"/api/sat/status":self.status,"/api/contratos":self.contracts,
                 "/api/atividades":{"idle":True,"quiescing":False,"active":[]}}.get(path,{})
            return dict(http=200,**(validator(obj) if validator else {"ok":True}))
        self.enterContext(patch.object(v,"windows",return_value=dict(ok=True,pid=17,created_utc="fixed")))
        self.enterContext(patch.object(v,"health",side_effect=get))

    def test_positive_full_flow_with_mock_transport(self):
        self.observations()
        report = dict(plan_sha256=self.plan_sha,checks={})
        v.verify(report)
        self.assertTrue(all(check["ok"] for check in report["checks"].values()))
        with patch.object(smoke,"post",side_effect=self.reply) as transport:
            smoke.smoke(report)
        self.assertEqual(transport.call_count,3)
        self.assertEqual(report["post_attempts"],["scope_refusal","original","reversed"])
        for label in ("original","reversed"):
            self.assertEqual(report["checks"][label]["c64_groups"],16)
        self.assertNotEqual(report["checks"]["original"]["ordered_K_sha256"],report["checks"]["reversed"]["ordered_K_sha256"])

    def test_no_promotion_or_wrong_pin_precludes_http(self):
        with self.assertRaisesRegex(ValueError,"pin mismatch"),patch.object(smoke,"post",side_effect=AssertionError()):
            smoke.smoke(dict(plan_sha256="0"*64,checks={}))
        self.plan["qualified_cells"]=[]
        raw=json.dumps(self.plan).encode()
        v.PLAN.write_bytes(raw)
        with self.assertRaisesRegex(ValueError,"qualified GPU3"),patch.object(smoke,"post",side_effect=AssertionError()):
            smoke.smoke(dict(plan_sha256=v.digest(raw),checks={}))

    def test_preserved_file_and_http_identity(self):
        self.observations()
        self.preserved.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError,"verification failed"):
            v.verify(dict(plan_sha256=self.plan_sha,checks={}))
        altered=dict(self.status,policy_sha256="old")
        self.assertFalse(v.check_status(altered,self.state))

    def test_final_review_requires_explicit_approval_and_both_cells(self):
        both = ["n25_unique","n31_unique"]
        cases = {
            "missing approval": dict(qualified_cells=both),
            "false approval": dict(approve_generic_candidate=False,qualified_cells=both),
            "numeric approval": dict(approve_generic_candidate=1,qualified_cells=both),
            "missing cells": dict(approve_generic_candidate=True),
            "empty cells": dict(approve_generic_candidate=True,qualified_cells=[]),
            "one cell": dict(approve_generic_candidate=True,qualified_cells=both[:1]),
            "duplicate cell": dict(approve_generic_candidate=True,qualified_cells=both[:1]*2),
            "extra cell": dict(approve_generic_candidate=True,qualified_cells=both+["other"]),
            "keys of object": dict(approve_generic_candidate=True,qualified_cells=dict.fromkeys(both)),
        }
        for label,fields in cases.items():
            self.install_fixture(fields)
            for action in (v.verify,smoke.smoke):
                with self.subTest(label=label,entry=action.__name__), self.assertRaisesRegex(ValueError,"final result review"):
                    action(dict(plan_sha256=self.plan_sha,checks={}))

    def test_refuse_legacy_fallback_even_with_same_result_bytes(self):
        name = self.summary["result_path"]
        legacy = Path("energy/RESULT.json")
        (v.W/legacy).write_bytes((v.W/name).read_bytes())
        with self.assertRaisesRegex(ValueError,"evidence path"):
            v.r5_result(self.plan,dict(self.summary,result_path=legacy.as_posix()),self.extension)
        evidence = self.plan["evidence"].copy()
        evidence[str(legacy)] = evidence.pop(str(Path(name)))
        with self.assertRaisesRegex(ValueError,"plan pin"):
            v.r5_result(dict(self.plan,evidence=evidence),self.summary,self.extension)
        with self.assertRaisesRegex(ValueError,"disposition"):
            v.r5_result(self.plan,self.summary,dict(self.extension,experiment="R4"))

    def test_refuse_conflicting_summary_raw_and_approved_freeze(self):
        with self.assertRaisesRegex(ValueError,"plan pin"):
            v.r5_result(self.plan,dict(self.summary,result_sha256="0"*64),self.extension)
        raw = v.W/self.summary["raw_evidence"]
        before=raw.read_bytes()
        raw.write_bytes(b"new")
        with self.assertRaisesRegex(ValueError,"Evidence bytes differ"):
            v.r5_result(self.plan,self.summary,self.extension)
        raw.write_bytes(before)
        name="review/ENERGY_CONTROL_HARNESS_REVIEW_R5.json"
        path=v.W/name
        protocol=json.loads(path.read_bytes())
        protocol["sha256_freeze_especificado"]="0"*64
        raw=json.dumps(protocol).encode()
        path.write_bytes(raw)
        evidence=dict(self.plan["evidence"])
        evidence[str(Path(name))]=v.digest(raw)
        with self.assertRaisesRegex(ValueError,"freeze or raw"):
            v.r5_result(dict(self.plan,evidence=evidence),self.summary,self.extension)

    def test_relabelled_r4_result_cannot_use_a_matching_content_pin(self):
        name = self.summary["result_path"]
        path = v.W/name
        old = json.loads(path.read_bytes())
        old.update(schema=4,freeze=self.summary["r4_freeze_sha256"])
        raw = json.dumps(old).encode()
        path.write_bytes(raw)
        pin = v.digest(raw)
        evidence = dict(self.plan["evidence"])
        evidence[str(Path(name))] = pin
        with self.assertRaisesRegex(ValueError,"freeze or raw"):
            v.r5_result(dict(self.plan,evidence=evidence),dict(self.summary,result_sha256=pin),self.extension)

    def test_order_privacy_and_no_retry(self):
        forms,answers=smoke.workload()
        _,body=self.reply({"formulas":forms},self.state[2])
        body["results"][0],body["results"][1]=body["results"][1],body["results"][0]
        with self.assertRaisesRegex(ValueError,"ordered output"):
            smoke.check_batch(body,forms,answers,self.state)
        body["groups"][0]["debug"]={"host_preparation":{"hits":3}}
        with self.assertRaisesRegex(ValueError,"privacy"):
            smoke.check_batch(body,forms,answers,self.state)
        refused=Mock(return_value=(422,dict(erro="wrong refusal")))
        with self.assertRaises(ValueError):
            smoke.probes({"checks":{}},self.state,refused)
        self.assertEqual(refused.call_count,1)


if __name__ == "__main__":
    unittest.main()

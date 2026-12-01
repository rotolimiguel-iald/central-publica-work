"""Isolated files only. No service, real installer, GPU, or mission PLAN."""
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import prepare_release as builder


class TestRelease(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.w = Path(temp.name)/"work"
        self.root = Path(temp.name)/"Bancada"
        self.rel = self.w/"release"
        self.rel.mkdir(parents=True)
        self.energy = self.w/"energy"
        self.review = Path("review/FINAL.json")
        self.service = self.w/"candidate/um_bancada.py"
        self.module = self.w/"candidate/sat_exact.py"
        self.put(self.service, b"new server")
        self.put(self.module, b"measured reader")
        canon = {"version":"v413", "script":{"sha256":"a"*64}, "seal":{"sha256":"b"*64}}
        base = {"files":[], "deployment_id":builder.OLD, "canonical":canon}
        code = []
        for name in ("um_bancada.py", "bancada/sat_exact.py", *["bancada/"+s for s in builder.ASSETS],
                     "ferramentas/iniciar_persistente.py"):
            data = name.encode()
            path = self.root / name
            sha = self.put(path,data)
            base["files"].append({"path":str(path),"sha256":sha})
            code.append({"path":name,"sha256":sha,"bytes":len(data)})
            if name.startswith("bancada/sat_cuda/"):
                self.put(self.w/"candidate"/Path(name).relative_to("bancada"),data)
        self.old = dict(canonical=canon, deployment_id=builder.OLD, code=code,
                        contracts={"a":1}, sources=[{"a":2}], sincronizacao={"a":3},
                        extensions={"sat_exact":{"prior":True}}, history=["all previous entries"])
        mf = self.root/"canonical_contracts.json"
        base["files"].append({"path":str(mf),"sha256":self.put(mf,self.old)})
        self.put(self.w/"BASELINE.json",base)
        reading = self.w/"math/LEITURA.md"
        binding = dict(unit=builder.UNIT, lean={"program_sha256":"a"*64},
                       source_sha256={reading.as_posix():self.put(reading,b"notes")})
        math_sha = self.put(self.w/"math/BINDING.json",binding)
        runtime = self.put(self.w/"install/iniciar_persistente.py",b"ferramentas/iniciar_persistente.py")
        installer = self.put(self.w/"install/deploy_bancada.py", b"reviewed installer")
        self.put(self.w/"review/MATH_DEPLOY_R2_REVIEW.json",
                 dict(parecer="PASS_VINCULO_MATEMATICO_E_DELTA_INSTALADOR_R2",unidade=builder.UNIT,
                      binding_sha256=math_sha,instalador={"deploy_sha256":installer,"startup_sha256":runtime}))
        for f in ("analysis.py","paired.py"):
            self.put(self.energy/f, b"frozen harness")
        self.put(self.w/"candidate/CANDIDATE_R1.json",{"fixture":True})
        self.put(self.energy/"NVML_CAPABILITIES.json",{"device":{"model":"fixture","pci":"test","uuid":"test",
                 "driver":"test","configured_limit_mw":575000,"enforced_limit_mw":575000}})
        paths = [self.w/"BASELINE.json", self.module,self.service,self.energy/"analysis.py",self.energy/"paired.py",
                 self.w/"candidate/CANDIDATE_R1.json", self.w/"math/BINDING.json",self.energy/"NVML_CAPABILITIES.json",
                 *(self.w/"candidate"/s for s in builder.ASSETS)]
        self.rule = dict(pairs=20,positives=19,min_energy_ci95_lower_fraction=.1,
                         max_latency_ci95_upper_ratio=1,max_latency_p95_ratio=1.05,speedup_max_latency_ci95_ratio=.95,
                         cold_max_latency_ci95_ratio=1.05, resamples=50000, seed=413509021, unit="paired arm window")
        self.freeze = dict(schema=1,cells=[{"key":"a"},{"key":"b"}],pins={str(p):builder.checksum(p) for p in paths},
                           guards={"fixed_limit_mw":575000},min_window_s=3,target_window_s=4,max_mark_overhead_ns=100,criterion=self.rule)
        for cell in self.freeze["cells"]:
            def pair(i):
                prefix = f"{cell['key']}-{i}".encode()
                return dict(order="AB" if i % 2 == 0 else "BA",
                            input=builder.digest(prefix+b"input"), oracle=builder.digest(prefix+b"oracle"))
            cell.update(pilot=pair(-1), pairs=[pair(i) for i in range(self.rule["pairs"])])
        frozen_hash = self.put(self.energy/"FROZEN.json",self.freeze)
        self.protocol_review = self.w/"review/ENERGY_HARNESS_REVIEW_R4.json"
        protocol_hash = self.put(self.protocol_review, dict(sha256_freeze_especificado=frozen_hash, criterio_R4=self.rule))
        self.enterContext(patch.object(builder, "HARNESS_R4_REVIEW_SHA256", protocol_hash))
        events = [dict(kind="start",freeze=frozen_hash)]
        for ci, cell in enumerate(self.freeze["cells"]):
            for i, row in enumerate([cell["pilot"], *cell["pairs"]], -1):
                count = 3 if i == -1 else 1
                for arm in row["order"]:
                    receipt = dict(arm=arm, repeats=count, formulas=1024*count, request_ns=[100]*count,
                                   input=row["input"], oracle=row["oracle"])
                    events.append(dict(kind="arm", cell=ci,pair=i,arm=arm,result=receipt))
                if i == -1:
                    events.append(dict(kind="repetitions", cell=ci,repeats=1))
        events.append(dict(kind="finish", freeze=frozen_hash))
        raw = b"\n".join(json.dumps(e).encode() for e in events)
        self.win = dict(verdict="INDEFINIDO_ATRIBUICAO_CONCORRENCIA", positive=19, energy_ci95=[.12,.25],
                        latency_ratio_ci95=[.80,.95], p95_request_ratio=1.05, eligible_for_runtime_review=True,
                        eligible_for_energy_policy_review=False,gross_board="ECONOMIA_BRUTA_COM_LATENCIA_PRESERVADA",
                        eligible_for_joint_review=False,robust_latency_gain_at_least_5pct=True,
                        cold_control={"ratio_ci95":[.88,1.0]},cold_nonregression=True,
                        process_visibility={"windows_with_foreign_activity":0,"windows_with_worker_sample":0,
                                            "statuses":["not_supported"]})
        self.result = dict(schema=1, freeze=frozen_hash,
                           raw=self.put(self.energy/"TIMINGS.jsonl",raw),scope="board only",
                           cells={"a":self.win,"b":self.win})
        self.save_result()

    @staticmethod
    def put(path, obj):
        path.parent.mkdir(parents=True,exist_ok=True)
        raw = obj if isinstance(obj, bytes) else builder.encode(obj)
        path.write_bytes(raw)
        return builder.digest(raw)

    def save_result(self, **decision):
        sha = self.put(self.energy/"RESULT.json",self.result)
        self.review_hash = self.put(self.w/self.review,dict(status="PASS",result_sha256=sha,**decision))

    def build(self):
        return builder.prepare(self.w,self.root,self.review,self.review_hash)

    def refused(self):
        with self.assertRaises((ValueError, FileNotFoundError)):
            self.build()
        self.assertFalse((self.rel/"PLAN.json").exists())

    def test_compatible_plan_and_idempotence(self):
        planpath, pin = self.build()
        rows = json.loads(planpath.read_bytes())["files"]
        self.assertEqual(len(rows),6)
        self.assertEqual(builder.checksum(planpath),pin)
        for r in rows:
            self.assertEqual(r["before"],builder.checksum(Path(r["destination"])))
            self.assertEqual(r["after"],builder.checksum(Path(r["source"])))
            self.assertEqual(r["bytes"],Path(r["source"]).stat().st_size)
            self.assertTrue(Path(r["destination"]).is_relative_to(self.root))
            self.assertTrue(Path(r["source"]).is_relative_to(self.w))
        actual = json.loads(Path(rows[-1]["source"]).read_bytes())
        for k in ("canonical","contracts","sources","sincronizacao","history"):
            self.assertEqual(actual[k],self.old[k])
        self.assertEqual(actual["extensions"]["sat_exact"],self.old["extensions"]["sat_exact"])
        self.assertEqual(actual["deployment_id"],builder.NEW)
        ext = actual["extensions"]["tgl_executor_gpu3"]
        self.assertEqual(ext["runtime"]["qualified_cells"], ["a","b"])
        self.assertFalse(ext["energy"]["board_energy"]["exclusive_process_attribution"])
        self.assertNotIn("qualified_cells",ext["energy"])
        summary = json.loads(Path(rows[-2]["source"]).read_bytes())
        self.assertEqual(summary["cells"]["a"]["verdict"],"INDEFINIDO_ATRIBUICAO_CONCORRENCIA")
        self.assertEqual(summary["measured_warm_oracle_positions_both_arms"],2*2*20*1024)
        self.assertEqual(self.build(),(planpath,pin))

    def test_missing_result_or_review(self):
        (self.w/self.review).unlink()
        self.refused()
        self.save_result()
        (self.energy/"RESULT.json").unlink()
        self.refused()

    def test_review_not_pass_or_wrong_result(self):
        self.review_hash=self.put(self.w/self.review,dict(status="FAIL",result_sha256=builder.checksum(self.energy/"RESULT.json")))
        self.refused()
        self.review_hash=self.put(self.w/self.review,dict(status="PASS",result_sha256="0"*64))
        self.refused()

    def test_no_runtime_gain(self):
        self.win.update(eligible_for_runtime_review=False,robust_latency_gain_at_least_5pct=False,
                        latency_ratio_ci95=[.90,.97])
        self.save_result(approve_generic_candidate=True)
        self.refused()

    def test_mixed_not_silently_promoted(self):
        self.result["cells"]["b"]=dict(self.win,eligible_for_runtime_review=False,
                                       cold_nonregression=False,cold_control={"ratio_ci95":[.99,1.06]})
        self.save_result()
        self.refused()
        self.save_result(approve_generic_candidate=True,qualified_cells=["a"])
        path,_ = self.build()
        self.assertEqual(json.loads(path.read_bytes())["qualified_cells"],["a"])

    def test_warm_cold_and_concurrent_activity_guards(self):
        for name, bad in [("latency_ratio_ci95",[.86,.9501]), ("p95_request_ratio",1.051),
                          ("cold_control",{"ratio_ci95":[.99,math.nextafter(1.05, math.inf)]}), ("cold_nonregression",False),
                          ("process_visibility",{"windows_with_foreign_activity":1, "windows_with_worker_sample":0})]:
            with self.subTest(field=name):
                before = self.win[name]
                self.win[name] = bad
                self.save_result()
                self.refused()
                self.win[name] = before

    def test_r4_cold_margin_is_inclusive(self):
        for upper in (1.0, 1.0001, math.nextafter(1.05, 0.0), 1.05):
            with self.subTest(upper=upper):
                self.win["cold_control"]["ratio_ci95"][1] = upper
                self.assertEqual(builder.qualified(self.result, self.freeze, {}), ["a", "b"])

    def test_ineligible_cell_must_agree_with_r4_measurements(self):
        self.result["cells"]["b"] = dict(self.win, eligible_for_runtime_review=False)
        self.save_result(approve_generic_candidate=True, qualified_cells=["a"])
        with self.assertRaisesRegex(ValueError, "contradicts measured controls"):
            self.build()

    def test_changed_freeze_relinked_in_result_and_review(self):
        for change in ({"cold_max_latency_ci95_ratio": 1.0}, {"seed": self.rule["seed"] + 1}):
            with self.subTest(change=change):
                changed = dict(self.freeze, criterion=dict(self.rule, **change))
                self.result["freeze"] = self.put(self.energy/"FROZEN.json", changed)
                self.save_result()
                with self.assertRaisesRegex(ValueError, "reviewed R4 freeze"):
                    self.build()
                self.assertFalse((self.rel/"PLAN.json").exists())

    def test_protocol_review_is_pinned(self):
        self.put(self.protocol_review, {"criterio_R4": self.rule, "sha256_freeze_especificado": "0"*64})
        with self.assertRaisesRegex(ValueError, "Pin mismatch"):
            self.build()

    def test_energy_window_missing_still_allows_runtime(self):
        self.win.update(verdict="INDEFINIDO_JANELA_CURTA")
        for name in ("energy_ci95","positive","gross_board"):
            del self.win[name]
        self.save_result()
        plan, _ = self.build()
        summary = json.loads(Path(json.loads(plan.read_bytes())["files"][-2]["source"]).read_bytes())
        self.assertEqual(summary["board_energy"]["measured_cells"], [])
        self.assertEqual(summary["qualified_cells"], ["a","b"])

    def test_joint_flag_cannot_substitute_for_runtime(self):
        del self.win["eligible_for_runtime_review"]
        self.win["eligible_for_joint_review"] = True
        self.save_result()
        self.refused()

    def test_wrong_paired_oracle_even_if_result_references_raw(self):
        p = self.energy/"TIMINGS.jsonl"
        events = [json.loads(line) for line in p.read_bytes().splitlines()]
        events[-2]["result"]["oracle"] = "0"*64
        self.result["raw"]=self.put(p,b"\n".join(json.dumps(e).encode() for e in events))
        self.save_result()
        self.refused()

    def test_refuse_changed_sources_or_targets(self):
        for path in (self.service,self.module,self.root/"bancada/sat_exact.py",self.w/"math/LEITURA.md",
                     self.w/"install/deploy_bancada.py",self.energy/"TIMINGS.jsonl",self.energy/"FROZEN.json"):
            with self.subTest(path=path):
                original=path.read_bytes()
                self.put(path,original+b"!")
                self.refused()
                self.put(path,original)

    def test_new_destination_occupied(self):
        path = self.root/builder.DOCS/"LEITURA.md"
        self.put(path,b"previous unseen bytes")
        self.refused()
        self.assertEqual(path.read_bytes(), b"previous unseen bytes")

    def test_immutable_staged_object(self):
        path, original=self.build()
        obj=Path(json.loads(path.read_bytes())["files"][0]["source"])
        self.put(obj,b"unrecognized stage")
        with self.assertRaises(ValueError):
            self.build()
        self.assertEqual(builder.checksum(path),original)
        self.assertEqual(obj.read_bytes(),b"unrecognized stage")


if __name__ == "__main__":
    unittest.main()

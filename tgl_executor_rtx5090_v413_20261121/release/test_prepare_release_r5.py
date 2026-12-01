"""R5 staging only. All review, raw, PLAN and destination fixtures live in temporary directories."""
import json
import math
from itertools import permutations
from pathlib import Path
import unittest
from unittest.mock import patch

import prepare_release_r5 as builder
import r5_gate as gate
import test_prepare_release as legacy


class TestR5(unittest.TestCase):
    def setUp(self):
        old = legacy.TestRelease()
        self.addCleanup(old.doCleanups)
        old.setUp()
        self.old = old
        self.w = old.w
        self.trial = self.w / "energy_control"
        self.put = old.put
        r4_sha = self.put(old.energy / "FROZEN_R4.json", old.freeze)
        r4_review_sha = self.put(old.protocol_review, dict(sha256_freeze_especificado=r4_sha))
        observation = self.put(old.energy / "CONCURRENT_GUI_OBSERVATION.json", {"fixture": True})
        pins = old.freeze["pins"].copy()
        for name in ("triples.py", "DESIGN_DECISION.json", "METODO_PROPOSTO.md"):
            pins[str(self.trial / name)] = self.put(self.trial / name, b"fixture")
        pins[str(old.energy / "FROZEN_R4.json")] = r4_sha
        self.freeze = dict(schema=5, horizon=8, cells=[], pins=pins, criterion=gate.CRITERION.copy(),
                           r4_freeze_sha256=r4_sha, guards=old.freeze["guards"],
                           timing_unit="H8", energy_unit="Gross warm board J/task", warm_energy_window_min_s=3)
        events = []
        self.cells = {}
        for ci, key in enumerate(sorted(gate.CELLS)):
            orders = list(permutations(gate.LABELS)) * 3
            for extra in (("A0", "B", "A1"), ("B", "A1", "A0")):
                orders.append(extra if ci == 0 else extra[::-1])
            agenda = []
            for i, order in enumerate([orders[0], *orders], -1):
                pin = builder.digest(f"{key}:{i}".encode())
                agenda.append(dict(order=list(order), input=pin, oracle=pin))
                reps = 3 if i == -1 else 7
                for label in order:
                    ns = 900000 if label == "B" else 1000000
                    arm = dict(replica=label, arm="B" if label == "B" else "A", input=pin, oracle=pin,
                               repeats=reps, request_ns=[ns]*reps, cold_ns=ns, formulas=1024*reps,
                               wall_ns=4_000_000_000, marks=[{"energy_mj":1000},{"energy_mj":1000+reps*100000}],
                               energy_exclusion="PILOTO" if i == -1 else None,
                               energy=None if i == -1 else {"board_j_per_task": 100})
                    events.append(dict(kind="arm", cell=ci, triple=i, label=label, result=arm))
                if i == -1:
                    events.append(dict(kind="repetitions", cell=ci, repeats=7))
            self.freeze["cells"].append(dict(key=key, pilot=agenda[0], pairs=agenda[1:]))
            self.cells[key] = dict(horizon=8, exact_completed_triples=20, eligible_for_runtime_review=True,
                time_criteria_pass=True, warm_p95_ratio=.9,
                amortized_session_ms=dict(aa_late_over_early_ci95=[1., 1.], ratio_ci95=[.90, .90],
                                          aa_equivalent=True),
                cold_ms=dict(medians_by_replica=dict(A0=1, A1=1, B=.9)),
                concurrency={k:{"observed_pids":[101]} for k in gate.LABELS},
                shared_desktop_energy=dict(eligible_triples=20, nonincrease=True,
                                           board_j_per_task=dict(ratio_ci95=[1., 1.])))
        self.freeze_sha = self.put(self.trial / "FROZEN.json", self.freeze)
        draft_sha = self.put(self.trial/"CPU_REVIEW_INPUT_R5.json", dict(design_sha256=self.freeze_sha))
        protocol_sha = self.put(self.w/"review/ENERGY_CONTROL_HARNESS_REVIEW_R5.json", dict(
            status="PASS_CPU_R5_PARA_FREEZE", unidade=builder.UNIT, criterio=gate.CRITERION,
            sha256_freeze_especificado=self.freeze_sha, r4_freeze_sha256=r4_sha, cpu_autor_sha256=draft_sha))
        self.enterContext(patch.multiple(builder, HARNESS_R4_REVIEW_SHA256=r4_review_sha,
                                         R5_PROTOCOL_SHA=protocol_sha, R4_OBSERVATION_SHA=observation))
        self.events = [dict(kind="start", freeze=self.freeze_sha), *events, dict(kind="finish", freeze=self.freeze_sha)]

    def build(self, *, review=None, **overrides):
        raw = b"\n".join(json.dumps(e).encode() for e in self.events)
        raw_sha = self.put(self.trial/"TIMINGS.jsonl", raw)
        result = dict(schema=5, cells=self.cells, freeze=self.freeze_sha, raw=raw_sha)
        result.update(overrides)
        result_sha = self.put(self.trial/"RESULT.json", result)
        if review is None:
            review = dict(status="PASS", approve_generic_candidate=True, qualified_cells=["n31_unique", "n25_unique"])
        review_sha = self.put(self.w/self.old.review, dict(review, result_sha256=result_sha))
        return builder.prepare(self.w, self.old.root, self.old.review, review_sha)

    def test_inclusive_boundaries_gui_and_all_six_destinations(self):
        path, sha = self.build()
        self.assertEqual((path, sha), self.build())
        plan = json.loads(path.read_bytes())
        self.assertEqual(plan["experiment"], "R5_SHARED_DESKTOP_H8")
        self.assertEqual(plan["previous_trial"]["status"], "NOT_APPROVED_FOR_ACTIVATION")
        self.assertEqual(len(plan["files"]), 6)
        for item in plan["files"]:
            self.assertEqual(builder.checksum(Path(item["source"])), item["after"])
            self.assertEqual(builder.checksum(Path(item["destination"])), item["before"])
        manifest = json.loads(Path(plan["files"][-1]["source"]).read_bytes())
        summary = json.loads(Path(plan["files"][-2]["source"]).read_bytes())
        ext = manifest["extensions"]["tgl_executor_gpu3"]
        for doc in (ext, summary):
            self.assertEqual(doc["experiment"], plan["experiment"])
            self.assertEqual(doc["previous_trial"], plan["previous_trial"])
        self.assertEqual(summary["measured_warm_oracle_positions_all_three_arms"], 2*20*3*7*1024)
        self.assertEqual(summary["cells"], self.cells)
        for k in ("canonical", "contracts", "sources", "sincronizacao", "history"):
            self.assertEqual(manifest[k], self.old.old[k])

    def test_review_requires_explicit_boolean_approval(self):
        both = sorted(gate.CELLS)
        reviews = [
            dict(status="PASS_REPLAY_ONLY", qualified_cells=[]),
            dict(status="PASS_REPLAY_ONLY", qualified_cells=both, approve_generic_candidate=True),
            dict(status="PASS", qualified_cells=both),
            dict(status="PASS", qualified_cells=both, approve_generic_candidate=False),
            dict(status="PASS", qualified_cells=both, approve_generic_candidate=1),
        ]
        for review in reviews:
            with self.subTest(review=review):
                with self.assertRaisesRegex(ValueError, "explicitly approve"):
                    self.build(review=review)
                self.assertFalse((self.old.rel/"PLAN.json").exists())
                self.assertFalse((self.old.rel/"objects").exists())

    def test_review_must_name_exactly_both_qualified_cells(self):
        base = dict(status="PASS", approve_generic_candidate=True)
        for names in ({}, {"qualified_cells": []}, {"qualified_cells": ["n25_unique"]},
                      {"qualified_cells": ["n25_unique", "n30_unique"]},
                      {"qualified_cells": ["n25_unique", "n31_unique", "n31_unique"]},
                      {"qualified_cells": {"n25_unique": True, "n31_unique": True}}):
            with self.subTest(names=names):
                with self.assertRaisesRegex(ValueError, "exactly both"):
                    self.build(review={**base, **names})
                self.assertFalse((self.old.rel/"PLAN.json").exists())
                self.assertFalse((self.old.rel/"objects").exists())

    def test_each_gate_and_false_flag(self):
        original = self.cells["n25_unique"]
        original["amortized_session_ms"]["aa_late_over_early_ci95"] = [1/1.05, 1.05]
        original["warm_p95_ratio"] = 1.05
        self.assertTrue(gate.eligible(original))
        edits = [
            ("amortized_session_ms", "ratio_ci95", [.89, math.nextafter(.90, 1)]),
            ("amortized_session_ms", "aa_late_over_early_ci95", [math.nextafter(1/1.05, 0), 1]),
            ("amortized_session_ms", "aa_late_over_early_ci95", [1, math.nextafter(1.05, 2)]),
            ("", "warm_p95_ratio", math.nextafter(1.05, 2)),
            ("shared_desktop_energy", "board_j_per_task", {"ratio_ci95":[1, math.nextafter(1., 2)]}),
            ("shared_desktop_energy", "eligible_triples", 19), ("", "exact_completed_triples", 19),
        ]
        for group, key, value in edits:
            with self.subTest(key=key, value=value):
                cell = json.loads(json.dumps(original))
                (cell[group] if group else cell)[key] = value
                with self.assertRaises(ValueError):
                    gate.eligible(cell)

    def test_review_cannot_override_one_failing_cell(self):
        cell = self.cells["n25_unique"]
        for event in self.events:
            if event.get("kind") == "arm" and event["cell"] == 0 and event["triple"] >= 0 and event["label"] == "B":
                event["result"]["request_ns"] = [1060000]*7
        h8 = (900000 + 7*1060000) / 1e6 / 8
        cell.update(eligible_for_runtime_review=False, time_criteria_pass=False, warm_p95_ratio=1.06)
        cell["amortized_session_ms"]["ratio_ci95"] = [h8, h8]
        with self.assertRaisesRegex(ValueError, "unqualified"):
            self.build()
        self.assertFalse((self.old.rel/"PLAN.json").exists())

    def test_relinked_r4_or_unreviewed_freeze_refused(self):
        with self.assertRaisesRegex(ValueError, "Wrong R5"):
            self.build(schema=1)
        with self.assertRaisesRegex(ValueError, "Wrong R5"):
            self.build(freeze=self.freeze["r4_freeze_sha256"])
        self.freeze["horizon"] = 9
        self.freeze_sha = self.put(self.trial/"FROZEN.json", self.freeze)
        with self.assertRaisesRegex(ValueError, "Pin mismatch"):
            self.build()

    def test_report_cannot_hide_a_missing_window_or_trio(self):
        self.events[-2]["result"]["energy"] = None
        with self.assertRaisesRegex(ValueError, "Board window count"):
            self.build()
        self.events.pop(-2)
        with self.assertRaisesRegex(ValueError, "arm receipt"):
            self.build()

    def test_result_relinked_but_metric_not_from_raw(self):
        self.cells["n31_unique"]["amortized_session_ms"]["ratio_ci95"] = [.85, .89]
        with self.assertRaisesRegex(ValueError, "chronological raw"):
            self.build()

    def test_changed_oracle_and_unbalanced_agenda(self):
        self.events[-2]["result"]["oracle"] = "0"*64
        with self.assertRaisesRegex(ValueError, "oracle"):
            self.build()
        self.freeze["cells"][0]["pairs"].pop()
        with self.assertRaisesRegex(ValueError, "Unbalanced"):
            gate.validate_design(self.freeze)

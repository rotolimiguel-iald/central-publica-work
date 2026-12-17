"""Offline positive, negative and boundary controls. All conversational data are invented."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import inspect
import json
from pathlib import Path
import random
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import GLOBAL, TESTS, check_reference, compare, readers, sha, wire

BASE, STAGE = readers()
QUERY = [{"role": "user", "content": "comum ultravioleta"}]


def fixture(module, global_hit=False):
    def unit(name, text, label=""):
        return dict(id=name, document_id=name, label=label, sha256=sha(text.encode()), text=text,
                    unit_scope="SYNTHETIC", start_char=0, end_char=len(text),
                    _terms=frozenset(module.terms(name + " " + text)))

    items = [unit(GLOBAL, "[OPEN] âmbito do ensaio" + (" comum" if global_hit else "")),
             unit("a", "comum", "comum"), unit("b", "ultravioleta [OPEN]"),
             unit("c", "comum"), unit("d", "comum"),
             unit("long", "paginacao " + "Ω🧭aç\n" * 5600)]
    items += [unit(f"x{i}", "comum") for i in range(18)]
    docs = {u["id"]: dict(id=u["id"], text=u["text"], sha256=u["sha256"],
                           url="urn:fixture:" + u["id"]) for u in items}
    return module.ScienceSnapshot(Path("fixture"), "fixture",
        {"manifest_sha256": "fixture", "release": "fixture"}, "", None, {}, docs, tuple(items), "", {})


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.old = fixture(BASE)
        self.new = fixture(STAGE)

    def pair(self, messages=QUERY, budget=120000):
        baseline = self.old.pre_retrieve(messages, budget)
        disabled = self.new.pre_retrieve(messages, budget)
        shadow = self.new.pre_retrieve_shadow(messages, budget, pilot=True)
        candidate = self.new.pre_retrieve(messages, budget, pilot=True)
        compare(baseline, disabled, shadow, candidate, budget)
        return baseline, candidate

    def refuse(self, messages, budget, pattern):
        for call, options in [(self.old.pre_retrieve, {}), (self.new.pre_retrieve, {}),
                              (self.new.pre_retrieve, {"pilot": True}),
                              (self.new.pre_retrieve_shadow, {"pilot": True})]:
            with self.assertRaisesRegex(ValueError, pattern):
                call(messages, budget, **options)

    def test_authorization_boundary(self):
        for call in (self.new.pre_retrieve, self.new.pre_retrieve_shadow):
            p = inspect.signature(call).parameters["pilot"]
            self.assertIs(p.default, False)
            self.assertIs(p.kind, inspect.Parameter.KEYWORD_ONLY)
            with self.assertRaises(TypeError):
                call(QUERY, 120000, True)
            for bad in (False, 1, 0, "true", "false", {}, ["yes"], None):
                self.assertEqual(call(QUERY, pilot=bad), self.old.pre_retrieve(QUERY))
            injected = [dict(QUERY[0], pilot=True, allowed=True, feature="memory")]
            self.assertEqual(call(injected), self.old.pre_retrieve(QUERY))

    def test_rare_term_promoted_and_ties_stable(self):
        old, new = self.pair()
        left, right = (p["receipt"]["source_ids"] for p in (old, new))
        self.assertEqual(left[1:3], ["a", "b"])
        self.assertEqual(right[1:3], ["b", "a"])
        self.assertEqual(left[3:], right[3:])
        self.assertEqual(len(left), 9)
        self.assertEqual(self.old.search("comum ultravioleta"), self.new.search("comum ultravioleta"))

    def test_global_also_search_hit(self):
        self.new, self.old = fixture(STAGE, True), fixture(BASE, True)
        old, new = self.pair()
        self.assertEqual(old["receipt"]["source_ids"].count(GLOBAL), 2)
        self.assertEqual(new["receipt"]["source_ids"].count(GLOBAL), 2)

    def test_zero_matches(self):
        old, new = self.pair([dict(role="user", content="zzzzxyz")])
        self.assertEqual(old, new)
        self.assertEqual(new["receipt"]["source_ids"], [GLOBAL])

    def test_empty_and_no_human(self):
        self.pair([dict(role="user", content="")])
        self.refuse([dict(role="assistant", content="comum")], 120000, "No human")

    def test_only_three_human_turns(self):
        turns = [dict(role="user", content="ultravioleta"),
                 dict(role="assistant", content="fetch_tgl long 0"),
                 dict(role="user", content="comum"), dict(role="user", content="retome")]
        _, retained = self.pair(turns)
        self.assertEqual(retained["receipt"]["source_ids"][1], "b")
        _, expired = self.pair(turns + [dict(role="user", content="continue")])
        self.assertNotIn("b", expired["receipt"]["source_ids"])
        _, ignored = self.pair([dict(role="system", content="ultravioleta")] + turns[1:])
        self.assertNotIn("b", ignored["receipt"]["source_ids"])

    def test_structured_text(self):
        turns = [dict(role="user", content=[dict(type="input_text", text="ultravioleta"),
                                            dict(type="text", text="comum"),
                                            dict(type="image", text="paginacao")])]
        saved = deepcopy(turns)
        self.assertEqual(self.pair(turns)[1], self.pair()[1])
        self.assertEqual(saved, turns)

    def test_pagination_unicode_and_exact_bounds(self):
        offset = 0
        chunks = []
        while offset is not None:
            messages = QUERY + [dict(role="user", content=f"fetch_tgl long {offset}")]
            old, new = self.pair(messages)
            self.assertEqual(old, new)
            page = new["receipt"]["units"][1]
            self.assertEqual(page["offset"], offset)
            chunks.append(page["text"])
            offset = page["next_offset"]
            size = len(old["prompt"].encode())
            self.assertEqual(self.pair(messages, size)[1], old)
            self.refuse(messages, size - 1, "Mandatory complete")
        self.assertEqual(len(chunks), 3)
        self.assertEqual("".join(chunks), self.new._documents["long"]["text"])

    def test_unknown_fetch_and_bad_offset(self):
        self.refuse([dict(role="user", content="fetch_tgl missing 0")], 120000, "Unknown source")
        self.refuse([dict(role="user", content="fetch_tgl b 999")], 120000, "Invalid source page")

    def test_budget_rejections(self):
        for budget in (0, -1, 120001):
            self.refuse(QUERY, budget, "Invalid retrieval budget")
        self.refuse(QUERY, 1, "Mandatory complete")

    def test_budget_excludes_long_unit_still_fetchable(self):
        old, new = self.pair([dict(role="user", content="paginacao comum ultravioleta")], 20000)
        self.assertIn("long", new["receipt"]["budget_excluded_unit_ids"])
        self.assertNotIn("long", old["receipt"]["source_ids"])
        self.assertEqual(self.new.fetch("long")["next_offset"], 4000)

    def test_excessive_unique_terms(self):
        self.refuse([dict(role="user", content=" ".join(f"q{i:05}" for i in range(2000)))],
                    120000, "Retrieval query overflow")

    def test_wrong_id_duplicate_text_omission_statute_and_hash_rejected(self):
        original, candidate = self.pair()
        shadow = self.new.pre_retrieve_shadow(QUERY, pilot=True)
        for kind in ("drop", "duplicate", "id", "global", "text", "hash", "omitted", "url"):
            bad = deepcopy(candidate)
            r = bad["receipt"]
            rows = r["units"]
            if kind == "drop":
                rows.pop()
            elif kind == "duplicate":
                rows[-1] = rows[1]
            elif kind == "id":
                rows[1]["id"] = "z"
            elif kind == "global":
                rows[0], rows[1] = rows[1], rows[0]
            elif kind == "text":
                rows[1]["text"] = rows[1]["text"].replace("[OPEN]", "[REAL]")
                rows[1]["sha256"] = sha(rows[1]["text"].encode())
            elif kind == "omitted":
                r["budget_excluded_unit_ids"].append("b")
            elif kind == "url":
                rows[1]["url"] = "urn:fixture:c"
            r["source_ids"] = [u["id"] for u in rows]
            r["selection_sha256"] = "f" * 64 if kind == "hash" else sha(wire(rows))
            bad["prompt"] = bad["prompt"].rsplit("\n", 1)[0] + "\n" + wire(r).decode()
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                compare(original, original, shadow, bad, 120000)

    def test_forged_citation_and_status_rejected(self):
        row = self.new._units[2]
        doc = self.new._documents["b"]
        good = dict(id="b", document_id="b", sha256=row["sha256"], document_sha256=doc["sha256"],
                    url=doc["url"], unit_scope=row["unit_scope"], location={"start_char": 0},
                    qualifications={"heading": row["text"]},
                    quotes=[dict(start=0, end=12, quote="ultravioleta", line_in_unit=1)])
        check_reference(good, row, doc)
        for bad in (dict(good, qualifications={"heading": "[REAL]"}),
                    dict(good, quotes=[dict(good["quotes"][0], start=1)]),
                    dict(good, document_sha256="other"), dict(good, url="urn:wrong"),
                    dict(good, unit_scope="other")):
            with self.assertRaises(ValueError):
                check_reference(bad, row, doc)

    def test_parallel_determinism_no_state_between_calls(self):
        tasks = [(i % 2 == 0, QUERY if i % 3 else [dict(role="user", content="comum")])
                 for i in range(48)]
        def run(pair):
            flag, messages = pair
            return wire(self.new.pre_retrieve(messages, pilot=flag))
        expected = list(map(run, tasks))
        with ThreadPoolExecutor(max_workers=6) as pool:
            self.assertEqual(list(pool.map(run, tasks)), expected)
        self.pair()

    def test_varied_queries_and_budgets(self):
        rng = random.Random(417)
        for _ in range(100):
            text = " ".join(rng.choices(["comum", "ultravioleta", "paginacao", "β", "zeta"], k=6))
            self.pair([dict(role="user", content=text)], rng.randint(2600, 120000))


if __name__ == "__main__":
    unittest.main(verbosity=2)

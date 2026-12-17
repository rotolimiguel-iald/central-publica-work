"""Paired mechanical audit. No account, provider, network, write or server import."""
from collections import Counter
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, TESTS, GLOBAL, check, check_reference, compare, readers, sha, wire


def frozen_cases():
    lock = json.loads((TESTS / "LOCK.json").read_bytes())
    data = (TESTS / "KEY.json").read_bytes()
    check(sha(data) == lock["sha256"], "answer key changed")
    key = json.loads(data)
    check(len(key["cases"]) == lock["cases"] == 60, "case count")
    for filename, pin in key["pins"].items():
        check(sha(Path(filename).read_bytes()) == pin, filename)
    check(sha(Path(key["manifest"]).read_bytes()) == key["manifest_sha256"] == lock["manifest_sha256"],
          "manifest changed")
    return key, lock


def reopen(snapshot, ref):
    offset, pages, chunks = 0, 0, []
    while offset is not None:
        page = snapshot.execute_tool("fetch_tgl", {"id": ref["id"], "offset": offset, "max_chars": 12000})
        check(page["id"] == ref["id"] and page["url"] == ref["url"], "page reference")
        check(page["document_sha256"] == ref["document_sha256"] and page["sha256"] == ref["sha256"],
              "page binding")
        check(page["offset"] == offset and page["offset_unit"] == "UNICODE_CODE_POINTS", "page offset")
        check(page["identity"] == dict(snapshot.identity), "page release")
        end = offset + len(page["text"])
        check(end > offset and page["next_offset"] == (end if end < page["total_chars"] else None),
              "pagination")
        chunks.append(page["text"])
        offset = page["next_offset"]
        pages += 1
    check(sha("".join(chunks).encode()) == ref["sha256"], "reopened bytes")
    return pages


def reference_order(before, messages, tokens, frequencies, index):
    # Independent R2 oracle: corpus-wide frequency, not only selected candidates.
    query = " ".join(dict.fromkeys(tokens("\n".join(m["content"] for m in messages[-3:]))))
    wanted = set(tokens(query or "IALD"))
    weights = {k: math.log(1 + (len(index) - frequencies[k] + .5) / (frequencies[k] + .5))
               for k in wanted}

    def score(row):
        body = index[row["id"]]["_terms"]
        labels = set(tokens(row.get("label", "")))
        return (sum(weights[k] for k in sorted(body & wanted))
                + 2 * sum(weights[k] for k in sorted(labels & wanted)))

    ordered = iter(sorted((row for row in before if row["id"] != GLOBAL), key=lambda u: -score(u)))
    return [row if row["id"] == GLOBAL else next(ordered) for row in before]


def evaluate(case, budget, base, stage, index, frequencies, tokens):
    messages = case["messages"]
    human_bytes = wire(messages)
    original = base.pre_retrieve(messages, budget)
    disabled = stage.pre_retrieve(messages, budget)
    shadow = stage.pre_retrieve_shadow(messages, budget, pilot=True)
    candidate = stage.pre_retrieve(messages, budget, pilot=True)
    check(wire(messages) == human_bytes, "input modified")
    before, after = compare(original, disabled, shadow, candidate, budget)
    check(wire(after) == wire(reference_order(before, messages, tokens, frequencies, index)), "R2 oracle")
    check(original["receipt"]["identity"] == stage.check(), "snapshot mismatch")
    for u in after:
        source = index[u["id"]]
        doc = stage._documents[source["document_id"]]
        check(all(u[k] == v for k, v in source.items() if k != "_terms"), "metadata drift")
        if "fetch_id" in u:
            check(u["id"] == u["fetch_id"] and u["document_sha256"] == doc["sha256"]
                  and u["url"] == doc.get("url"), "document reference")
    unsupported = case["unsupported_marker"]
    if unsupported:
        check(unsupported.casefold() not in candidate["prompt"].casefold(), "fabricated nonce")
    refs = case["required"]
    positions = []
    for ref in refs:
        pair = []
        for selection in (before, after):
            rank = None
            for slot, row in enumerate(selection[1:], 1):
                if row["id"] == ref["id"]:
                    check_reference(ref, row, stage._documents[row["document_id"]])
                    rank = slot
                    break
            pair.append(rank)
        old, new = pair
        check(bool(old) == bool(new), "coverage regression")
        positions.append(dict(id=ref["id"], before=old, after=new,
                              budget_excluded=ref["id"] in original["receipt"]["budget_excluded_unit_ids"]))
    return dict(id=case["id"], group=case["group"], positions=positions, bytes=len(original["prompt"].encode()),
                changed=shadow["shadow"]["changed"], before=original["receipt"]["selection_sha256"],
                after=candidate["receipt"]["selection_sha256"], before_ids=original["receipt"]["source_ids"],
                after_ids=candidate["receipt"]["source_ids"],
                excluded=original["receipt"]["budget_excluded_unit_ids"])


def summarize(rows):
    eligible = [r for r in rows if r["positions"]]
    refs = [ref for r in eligible for ref in r["positions"]]
    out = dict(n=len(rows), answerable=len(eligible), expected=len(refs),
               reordered=sum(r["changed"] for r in rows),
               excluded_by_budget=sum(p["budget_excluded"] for p in refs),
               max_bytes=max(r["bytes"] for r in rows))
    for mode in ("before", "after"):
        out[mode] = dict(first=sum(r["positions"][0][mode] == 1 for r in eligible),
                         complete=sum(all(p[mode] for p in r["positions"]) for r in eligible),
                         present=sum(bool(p[mode]) for p in refs))
    for sign, name in ((1, "improved"), (-1, "worsened")):
        out[name] = [r["id"] for r in eligible if any(
            p["before"] and (p["before"] - p["after"]) * sign > 0 for p in r["positions"])]
    return out


def run():
    key, lock = frozen_cases()
    baseline, staged = readers()
    snapshot = staged.ScienceSnapshot.capture(key["manifest"])
    check(snapshot.manifest_sha256 == key["manifest_sha256"] and snapshot.identity["release"] == key["release"],
          "release mismatch")
    base = baseline.ScienceSnapshot(**vars(snapshot))
    index = {u["id"]: u for u in snapshot._units}
    check(len(index) == len(snapshot._units) == key["units"], "unit count / duplicate IDs")
    check(len(snapshot._documents) == key["docs"], "docs")
    frequencies = Counter(k for u in snapshot._units for k in u["_terms"])
    markers = [c["unsupported_marker"].casefold() for c in key["cases"] if c["unsupported_marker"]]
    for doc in snapshot._documents.values():
        check(sha(doc["text"].encode()) == doc["sha256"], "document hash")
        body = doc["text"].casefold()
        check(not any(marker in body for marker in markers), "unsupported literal found")
    references = [ref for c in key["cases"] for ref in c["required"]]
    pages = 0
    for ref in references:
        check_reference(ref, index[ref["id"]], snapshot._documents[ref["document_id"]])
        pages += reopen(snapshot, ref)
    check(len(references) == lock["required_sources"], "required sources")
    trials = {}
    for budget in (120000, 20000):
        rows = [evaluate(case, budget, base, snapshot, index, frequencies, baseline.terms)
                for case in key["cases"]]
        groups = {r["group"] for r in rows}
        trials[str(budget)] = dict(summary=summarize(rows), rows=rows, groups={
            group: summarize([r for r in rows if r["group"] == group]) for group in sorted(groups)})
    check(frozen_cases() == (key, lock), "input drift")
    return dict(status="PASS_MECHANICAL_ONLY", delivery="SHADOW_ONLY", release=key["release"],
                generated_answers=0, blind_reviews=0, citation_precision=None, promotion=False,
                key_sha256=lock["sha256"], lock_sha256=sha((TESTS / "LOCK.json").read_bytes()),
                manifest_sha256=snapshot.manifest_sha256, source_sha256=snapshot.identity["source_sha256"],
                code_sha256={str(p.relative_to(ROOT)): sha(p.read_bytes())
                             for p in [Path(baseline.__file__), Path(staged.__file__), *sorted(TESTS.glob("*.py"))]},
                cases=len(key["cases"]), prior_questions=key["old_cases"], docs=len(snapshot._documents),
                units=len(index), references=len(references), distinct_references=len({r["id"] for r in references}),
                with_literal_statute=sum("estatuto" in r["qualifications"] for r in references),
                quoted_spans=sum(len(ref["quotes"]) for ref in references), pages_reopened=pages,
                unsupported_markers=len(markers), trials=trials)


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

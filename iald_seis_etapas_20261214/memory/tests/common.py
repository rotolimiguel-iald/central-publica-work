"""Read-only helpers for the v417 staging tests. Run with -I -B -X utf8."""
from collections import Counter
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent
GLOBAL = "result_global_statutes"


def guard(event, args):
    if event.startswith(("socket.", "subprocess.", "os.spawn")) or event in {
        "os.remove", "os.rename", "os.mkdir", "os.rmdir", "os.system", "os.startfile",
        "os.chmod", "os.link", "os.symlink", "os.truncate", "os.putenv",
    }:
        raise PermissionError(event)
    if event == "open" and args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND):
        raise PermissionError("read-only test")


sys.addaudithook(guard)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def wire(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode()


def check(value, reason):
    if not value:
        raise ValueError(reason)


def readers():
    base = ROOT / "baseline"
    for name, pin in json.loads((ROOT / "BASELINE.json").read_bytes())["files"].items():
        check(sha((base / name).read_bytes()) == pin["sha256"], name)
    sys.path.insert(0, str(base))

    def load(folder):
        spec = importlib.util.spec_from_file_location(
            "snapshot_" + folder, ROOT / folder / "iald_science_snapshot.py")
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        return module

    return load("baseline"), load("stage")


def assert_packet(packet, budget):
    receipt = packet["receipt"]
    units = receipt["units"]
    check(units[0]["id"] == GLOBAL, "mandatory source")
    check(receipt["source_ids"] == [u["id"] for u in units], "source order")
    check(receipt["selection_sha256"] == sha(wire(units)), "selection hash")
    check(receipt["zero_matches_proves_absence"] is False, "partial coverage")
    check(receipt["coverage"] == "PARTIAL_RETRIEVAL_NOT_FULL_CORPUS", "scope")
    check(packet["prompt"].encode().endswith(wire(receipt)), "serialized receipt")
    check(len(packet["prompt"].encode()) <= budget, "budget")
    if receipt["mode"] == "LOCAL_LEXICAL_WHOLE_UNITS":
        check(all(u["whole_unit"] is True for u in units), "incomplete unit")
        check(all(sha(u["text"].encode()) == u["sha256"] for u in units), "unit hash")
        check(len(units) <= 9, "optional limit")
    return units


def compare(original, disabled, shadow, candidate, budget):
    check(wire(original) == wire(disabled), "disabled output changed")
    check(set(shadow) == {"prompt", "receipt", "shadow"}, "shadow keys")
    check(wire(original) == wire({k: shadow[k] for k in original}), "shadow leaked")
    check(set(candidate) == set(original), "candidate keys")
    before = assert_packet(original, budget)
    after = assert_packet(candidate, budget)
    check(Counter(map(wire, before)) == Counter(map(wire, after)), "unit multiset")
    check(all(wire(after[i]) == wire(u) for i, u in enumerate(before) if u["id"] == GLOBAL),
          "global source moved")
    check(len(original["prompt"].encode()) == len(candidate["prompt"].encode()), "prompt size")
    check(original["prompt"].rsplit("\n", 1)[0] == candidate["prompt"].rsplit("\n", 1)[0],
          "prompt preface")
    expected = dict(original["receipt"], units=after, source_ids=[u["id"] for u in after],
                    selection_sha256=sha(wire(after)))
    check(wire(expected) == wire(candidate["receipt"]), "receipt fields changed")
    check(shadow["shadow"] == dict(policy="RARITY_WHOLE_UNITS_V1", changed=after != before,
                                   candidate_selection_sha256=expected["selection_sha256"]), "shadow digest")
    return before, after


def check_reference(ref, unit, doc):
    text = unit["text"]
    check(ref["id"] == unit["id"] and ref["document_id"] == doc["id"] == unit["document_id"], "source ID")
    check(ref["sha256"] == unit["sha256"] == sha(text.encode()), "citation hash")
    check(ref["document_sha256"] == doc["sha256"] and ref["url"] == doc["url"], "source pin")
    check(ref["unit_scope"] == unit["unit_scope"], "unit scope")
    check(all(unit[k] == v for k, v in ref["location"].items()), "source location")
    if "json_pointer" in unit:
        topic = json.loads(text)["core"][unit["label"]]
        fields = ("estatuto", "status", "verdict", "scope", "does_not_gate_core", "polynomial_bound")
        qualifications = {k: topic[k] for k in fields if k in topic}
    else:
        check(text == doc["text"][unit["start_char"]:unit["end_char"]], "section text")
        qualifications = {"heading": text.splitlines()[0]}
    check(qualifications == ref["qualifications"], "source qualifications")
    for fragment in ref["quotes"]:
        start, end = fragment["start"], fragment["end"]
        check(0 <= start < end <= len(text) and text[start:end] == fragment["quote"], "quoted span")
        check(text.count("\n", 0, start) + 1 == fragment["line_in_unit"], "quoted line")

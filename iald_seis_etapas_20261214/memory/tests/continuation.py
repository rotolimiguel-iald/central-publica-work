"""Supplementary v417 test of explicit continuation, independent of rank scores."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import TESTS, check, compare, readers, sha, wire
from run_cases import frozen_cases


def run():
    key, lock = frozen_cases()
    old, new = readers()
    snapshot = new.ScienceSnapshot.capture(key["manifest"])
    base = old.ScienceSnapshot(**vars(snapshot))
    totals = {}
    for budget in (120000, 20000):
        rows = []
        for case in key["cases"]:
            for reference in case["required"]:
                fragments, offsets, refused = [], [], False
                offset = 0
                while offset is not None:
                    command = f"fetch_tgl {reference['id']} {offset}"
                    turns = [*case["messages"], {"role": "user", "content": command}]
                    calls = (base.pre_retrieve, snapshot.pre_retrieve, snapshot.pre_retrieve_shadow,
                             snapshot.pre_retrieve)
                    packets = []
                    for i, call in enumerate(calls):
                        try:
                            packets.append(call(turns, budget, **({"pilot": True} if i > 1 else {})))
                        except ValueError as err:
                            check(str(err) == "Mandatory complete retrieval units exceed budget; no truncation",
                                  "unexpected refusal")
                            packets.append(None)
                    if any(packet is None for packet in packets):
                        check(all(packet is None for packet in packets), "refusal mismatch")
                        refused = True
                        break
                    before, after = compare(*packets, budget)
                    check(wire(packets[0]) == wire(packets[-1]) and len(after) == 2, "page changed")
                    page = after[1]
                    check(page["id"] == reference["id"] and page["offset"] == offset, "offset or ID")
                    check(page["url"] == reference["url"] and page["document_sha256"] == reference["document_sha256"]
                          and page["sha256"] == reference["sha256"], "source binding")
                    check(page["identity"] == snapshot.check(), "identity")
                    check(page["offset_unit"] == "UNICODE_CODE_POINTS", "wrong character unit")
                    offsets.append(offset)
                    fragments.append(page["text"])
                    end = offset + len(page["text"])
                    check(end > offset and page["next_offset"] == (end if end < page["total_chars"] else None),
                          "page progress")
                    offset = page["next_offset"]
                if not refused:
                    check(sha("".join(fragments).encode()) == reference["sha256"], "source recovery")
                rows.append(dict(case=case["id"], unit=reference["id"], offsets=offsets,
                                 refused_at=offset if refused else None, complete=not refused))
        totals[str(budget)] = dict(pages=sum(len(r["offsets"]) for r in rows),
                                   completed=sum(r["complete"] for r in rows),
                                   refused=sum(not r["complete"] for r in rows), rows=rows)
    check(totals["120000"]["completed"] == lock["required_sources"], "failed at full budget")
    return dict(scope="EXPLICIT_FOLLOWUP_ONLY_NOT_INITIAL_COVERAGE", key_sha256=lock["sha256"],
                manifest_sha256=snapshot.manifest_sha256, reader_sha256=sha(Path(new.__file__).read_bytes()),
                trials=totals)


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

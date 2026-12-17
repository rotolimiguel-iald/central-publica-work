"""Build the source key once. Does not import retrieval code or run a search."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent
APP = Path("C:/IALD/projetos_pyhton/IALD")
STUDY = ROOT.parent.parent / "iald_v417_20261214" / "EXPERIENCIA"


def digest(data):
    return sha256(data).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def normalize(text):
    parts = unicodedata.normalize("NFKD", text.casefold())
    return " ".join(re.findall(r"[^\W_]+", "".join(c for c in parts if not unicodedata.combining(c))))


def source_key(unit, docs, anchors):
    text = unit["text"]
    document = docs[unit["document_id"]]
    check(digest(text.encode()) == unit["sha256"], "unit hash")
    if "json_pointer" in unit:
        value = json.loads(text)["core"][unit["label"]]
        # Preserve verbatim source qualifications, without supplying a missing status.
        qualifications = {k: value[k] for k in (
            "estatuto", "status", "verdict", "scope", "does_not_gate_core", "polynomial_bound"
        ) if k in value}
        location = {"json_pointer": unit["json_pointer"]}
    else:
        location = {key: unit[key] for key in ("start_char", "end_char", "line_start", "line_end")}
        qualifications = {"heading": text.splitlines()[0]}
    quotes = []
    for fragment in anchors:
        start = text.index(fragment)
        quotes.append(dict(quote=fragment, start=start, end=start + len(fragment),
                           line_in_unit=text.count("\n", 0, start) + 1))
    return dict(id=unit["id"], document_id=unit["document_id"], url=document["url"],
                document_sha256=document["sha256"], sha256=unit["sha256"],
                unit_scope=unit["unit_scope"], qualifications=qualifications,
                location=location, quotes=quotes)


def build():
    study = json.loads((STUDY / "BUSCA.json").read_bytes())
    active = APP / "iald_nucleo_fixo.json"
    link = json.loads(active.read_bytes())["science_snapshot"]
    manifest = Path(link["path"]).resolve()
    raw = manifest.read_bytes()
    config = json.loads(raw)
    check(digest(raw) == link["sha256"] == study["manifest"], "different release")
    check(config["identity"]["release"] == "v417", "repeat study for another release")
    artifacts = {row["path"]: row for row in config["artifacts"]}

    def read(name):
        path = (manifest.parent / name).resolve()
        check(path.is_relative_to(manifest.parent), "outside release")
        data = path.read_bytes()
        check(digest(data) == artifacts[name]["sha256"] and len(data) == artifacts[name]["bytes"], name)
        return data

    units = json.loads(read(config["units_file"]))
    docs = {d["id"]: {**d, "sha256": artifacts[d["path"]]["sha256"]} for d in config["documents"]}
    check(len(docs) == 18 and len(units) == 1195, "unexpected public resources")
    original = [normalize(row["question"]) for row in study["results"]]
    check(len(original) == len(set(original)) == 16, "unexpected exploratory set")
    seen = set(original)
    cases = []
    for number, line in enumerate((TESTS / "cases.txt").read_text(encoding="utf-8").splitlines(), 1):
        group, refs, answer, *turns = line.split("|")
        check(all(turns) and 1 <= len(turns) <= 3 and bool(answer), number)
        check((len(turns) > 1) == (group == "followup"), number)
        question = normalize(turns[-1])
        check(question and question not in seen, number)
        seen.add(question)
        keys, marker = [], None
        if group == "absent":
            marker = refs
            check(marker in turns[-1], number)
        else:
            for ref in refs.split(";"):
                index, *quotes = ref.split("~")
                check(len(quotes) >= 2 and all(quotes), number)
                keys.append(source_key(units[int(index)], docs, quotes))
        cases.append(dict(id=f"Q{number:02}", group=group, messages=[
            {"role": "user", "content": t} for t in turns
        ], expected=answer, status="DECLARADO", required=keys, unsupported_marker=marker))
    check(Counter(c["group"] for c in cases) == dict.fromkeys(
        ("formal", "date", "fact", "followup", "conflict", "absent"), 10), "strata")
    check(sum(len(c["required"]) == 2 for c in cases) == 5, "paired sources")
    markers = [c["unsupported_marker"].casefold() for c in cases if c["unsupported_marker"]]
    check(len(set(markers)) == 10, "markers")
    for doc in docs.values():
        body = read(doc["path"]).decode().casefold()
        check(not any(m in body for m in markers), "unexpected nonce")
    baseline = json.loads((ROOT / "BASELINE.json").read_bytes())
    check(baseline["files"]["iald_science_snapshot.py"]["sha256"] == study["reader"], "reader changed")
    inputs = [ROOT / "BASELINE.json", TESTS / "cases.txt", TESTS / "PLANO.md", Path(__file__),
              STUDY / "CADERNO.md", STUDY / "BUSCA.json", STUDY / "reordenar_r2.py",
              ROOT.parent / "CLAIM_memory.json", ROOT.parent / "SESSION_REFERENCE.json"]
    pins = {str(path): digest(path.read_bytes()) for path in inputs}
    return dict(manifest=str(manifest), manifest_sha256=digest(raw), release="v417",
                docs=len(docs), units=len(units), old_cases=len(original), pins=pins, cases=cases)


def serialize(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()


if __name__ == "__main__":
    key = serialize(build())
    # The integrator creates a first immutable key. Replays only compare.
    check(key == (TESTS / "KEY.json").read_bytes(), "frozen source key drift")
    print("Verified", digest(key))

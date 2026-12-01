"""CPU fixtures for paired host/reader measurements on the v413 corpus."""
import json
import random
from pathlib import Path


def control_batch(n, size, *, unique, seed, cases=None):
    """Return independently allocated signed CNFs and their exact corpus j values.

    The unique control relabels variables bijectively. Require distinct mask
    sequences as well as distinct input JSON, so duplicates cannot hit either
    the formula cache or the geometry cache. Clause reuse remains possible.
    """
    if cases is None:
        path = Path(__file__).resolve().parents[1] / "corpus" / "CASES.json"
        cases = json.loads(path.read_bytes())["cases"]
    pool = [r for r in cases if r["n"] == n and r.get("timed")]
    if not pool:
        raise ValueError("No timed corpus for n")
    rng = random.Random(seed)
    rng.shuffle(pool)
    forms, expected, seen = [], [], set()
    for i in range(size):
        source = pool[i % len(pool)]
        for _ in range(1024):
            labels = list(range(1, n + 1))
            if unique:
                rng.shuffle(labels)
            clauses = [[labels[v-1] if v > 0 else -labels[-v-1] for v in c]
                       for c in source["clauses"]]
            if not unique:
                break
            signature = tuple((frozenset(v for v in c if v > 0),
                               frozenset(-v for v in c if v < 0)) for c in clauses)
            if signature not in seen:
                seen.add(signature)
                break
        else:
            raise ValueError("Could not construct a distinct relabeling")
        forms.append({"n": n, "clauses": clauses})
        expected.append(source["j"])
    return forms, expected

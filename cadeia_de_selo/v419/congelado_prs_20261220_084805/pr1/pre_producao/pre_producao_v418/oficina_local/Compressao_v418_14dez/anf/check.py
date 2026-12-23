"""Independent exhaustive tests for compress.py. Output a JSON receipt.

Run with python -B check.py from this directory. Exhaustive enumeration is
confined to this test harness and guarded by a hard small-instance limit.
"""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from random import Random
import json
import sys

from compress import compress, lift


def require(h, message):
    if not h:
        raise AssertionError(message)


def stress(k):
    # Same family as cota/SAT.py, function stress, positive signed IDs.
    return ([(i, j) for i, j in combinations(range(1, k+1), 2)] +
            [(-i, 1+i % k) for i in range(1, k+1)])


def paired(cnf, z):
    return [(*c, last) for c in cnf for last in (z, -z)]


def unique_support(negative):
    rng = Random(418)
    triples = combinations(range(1, 10), 3)
    if negative:
        return [tuple(rng.choice([i, -i]) for i in triple) for triple in triples]
    return list(triples)


def original_models(cnf, labels):
    require(len(labels) <= 10, "brute-force limit")
    result = set()
    for bits in product((False, True), repeat=len(labels)):
        positive = {i for i, flag in zip(labels, bits) if flag}
        if all(any((lit > 0) == (abs(lit) in positive) for lit in clause)
               for clause in cnf):
            result.add(bits)
    return result


def lifted_models(result):
    if result["status"] == "UNSAT":
        return set()
    free = result["free_indices"]
    require(len(free) <= 12, "residual enumeration limit")
    models = set()
    for bits in product((0, 1), repeat=len(free)):
        word = sum(bit << i for i, bit in zip(free, bits))
        if any(sum((m | word) == word for m in p) % 2 for p in result["residual"]):
            continue
        full = lift(result, word)
        key = tuple(full[i] for i in result["labels"])
        require(key not in models, "two lifts to one input model")
        models.add(key)
    return models


def bounds(result):
    stats = result["stats"]
    require(len(result["rounds"]) <= 2, "saturated substitution round bound")
    require(stats["eliminated"] + stats["free_coordinates"] ==
            stats["encoded_variables"], "coordinate budget")
    for step in result["rounds"]:
        d, w = step["variables"], step["columns"]
        require(step["rank"] <= w, "rank bound")
        require(step["multiplier_rows"] <= d * step["low_columns"], "queue bound")
        require(step["rows"] <= step["input_equations"] + d * step["low_columns"],
                "generated rows")
        require(step["row_xors"] <= step["rows"] * w, "row XOR bound")
    if len(result["rounds"]) == 2:
        require(result["rounds"][1]["affine_rank"] == 0, "new affine pivot")
        require(result["status"] == "OPEN", "unexpected second verdict")


def exact(cnf, tally):
    result = compress(cnf)
    bounds(result)
    labels = sorted({abs(x) for c in cnf for x in c})
    require(result["labels"] == labels, "incorrect support")
    models = original_models(cnf, labels)
    require(lifted_models(result) == models, "residual does not preserve models")
    expected = "SAT" if models else "UNSAT"
    require(result["status"] in (expected, "OPEN"), "unsound answer")
    if result["status"] == "SAT":
        require(tuple(result["witness"][x] for x in labels) in models, "wrong witness")
    tally[result["status"] + "_on_" + expected] += 1
    tally["models"] += len(models)
    tally["cases"] += 1
    return result, len(models)


def run():
    tally = Counter()
    # Every subset of the eight non-tautological nonempty clauses on two IDs.
    pool = [(1,), (-1,), (2,), (-2,)] + list(product((1, -1), (2, -2)))
    for mask in range(256):
        exact([c for j, c in enumerate(pool) if (mask >> j) & 1], tally)
    for f in ([()], [(1, -1), (2, 2)], [(10**30, -8, 4, 9, 2, 10)],
              [(1, 2, 3, 4, 5, 6)] + [(-i,) for i in range(1, 7)]):
        exact(f, tally)
    rng = Random(418)
    for n in range(1, 8):
        for k in range(100):
            f = [tuple(rng.choice((-1, 1))*rng.randint(1, n)
                       for _ in range(rng.choice((1, 2, 3, 3, 3))))
                 for _ in range(rng.randrange(1, 20))]
            if n >= 4 and k % 4 == 0:
                f.append(tuple(rng.choice((-1, 1))*i for i in range(1, n+1)))
            exact(f, tally)
    example, number = exact([(1, 2), (1, 3), (-2, -3)], tally)
    require(example["rules"] == [[(0, [0])]] and number == 3, "Macaulay example")
    controls = []
    for negative in (False, True):
        f = unique_support(negative)
        result, count = exact(f, tally)
        require(result["status"] == "OPEN" and result["stats"]["eliminated"] == 0,
                "expected a degree-three stall")
        require(count == (0 if negative else 46), "unexpected control model count")
        controls.append(dict(clauses=f, input_models=count, answer=result["status"],
                             rounds=result["rounds"]))
    trials = []
    for k in (4, 6, 8, 10, 12, 14, 16, 24, 32):
        for contradiction in (False, True):
            f = stress(k) + ([(-1, -2)] if contradiction else [])
            for split in (False, True):
                g = paired(f, k+1) if split else f
                if k <= 8:
                    result, _ = exact(g, tally)
                else:
                    result = compress(g)
                    bounds(result)
                require(result["status"] == ("UNSAT" if contradiction else "SAT"),
                        "failed stress case")
                if not contradiction:
                    require(all(result["witness"][i] for i in range(1, k+1)),
                            "stress variables not all true")
                    require(result["stats"]["eliminated"] == k, "wrong affine rank")
                    require(result["stats"]["free_coordinates"] == int(split),
                            "shared auxiliary not free")
                trials.append(dict(k=k, common_z=split, extra_negative_pair=contradiction,
                                   status=result["status"], stats=result["stats"],
                                   rounds=result["rounds"]))
    for bad in [[(0,)], [(True,)], [(1.5,)]]:
        try:
            compress(bad)
        except ValueError:
            continue
        raise AssertionError("invalid literal accepted")
    return dict(test_result="PASS", python=sys.version.split()[0], seed=418,
                sources={p: sha256(Path(__file__).with_name(p).read_bytes()).hexdigest()
                         for p in ("compress.py", "check.py")},
                scope="Degree-3 closure and exact reduction. OPEN is inconclusive.",
                counters="GF(2) row operations and term products, not Turing steps.",
                exhaustive_model_set_comparisons=dict(tally), malformed_rejections=3,
                multiplication_example=example, distinct_triple_controls=controls,
                stress=trials)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

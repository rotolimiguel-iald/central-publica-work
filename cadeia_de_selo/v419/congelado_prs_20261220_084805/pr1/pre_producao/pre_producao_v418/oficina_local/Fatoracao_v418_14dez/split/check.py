"""Reproducible controls for split_sat.py. Print JSON on standard output."""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
from random import Random
import json
import sys

from split_sat import solve
from families import adversary, controls, cycle, guards, contradictory_square


def require(value, reason):
    if not value:
        raise AssertionError(reason)


def digest(x):
    return sha256(json.dumps(x, separators=(",", ":"), sort_keys=True).encode()).hexdigest()


def model_count(formula):
    labels = sorted({abs(x) for c in formula for x in c})
    require(len(labels) <= 11, "exhaustive reference limit")
    count = 0
    for bits in product((False, True), repeat=len(labels)):
        true_literals = {v if b else -v for v, b in zip(labels, bits)}
        count += all(any(x in true_literals for x in c) for c in formula)
    return count


def inspect(f, expected=None, exhaustive=False):
    result = solve(f)
    verdict, witness, stats = result["status"], result["witness"], result["counters"]
    report = dict(status=verdict, input_sha256=digest(f), counters=stats)
    if expected:
        require(verdict == expected, "wrong family verdict")
    if exhaustive:
        count = model_count(f)
        report["model_count"] = count
        require(verdict == ("SAT" if count else "UNSAT"), "enumeration disagreed")
        if contradictory_square(f)["status"] == "UNSAT":
            require(count == 0, "unsound independent square test")
    if verdict == "SAT":
        require(set(witness) == {abs(x) for c in f for x in c}, "incomplete model")
        true_lits = {i if b else -i for i, b in witness.items()}
        require(all(set(c) & true_lits for c in f), "wrong witness")
        report["verified_model_sha256"] = digest(sorted(true_lits))
    else:
        require(verdict == "UNSAT" and witness is None, "non-decision")
    n = stats["n"]
    if n <= 100:
        require(stats["requests"] <= (1 << (n+1)) - 1, "unfolded bound")
    return report


def small_tests():
    tally = Counter()
    rng = Random(418)
    cases = [[], [()], [(5, -5), (-4, 4)], [(1, 1, 2), (2, 1), (-1,)],
             [(2, 9), (-2, 9), (13, 21), (-13, 21)],
             [(-10**30,), (1,), (8, -8)]]
    pool = [(1,), (-1,), (2,), (-2,)] + list(product((1, -1), (2, -2)))
    cases.extend([c for j, c in enumerate(pool) if (mask >> j) & 1] for mask in range(256))
    for n in range(1, 10):
        for i in range(70):
            labels = rng.sample(range(1, 129), n)
            f = [tuple(rng.choice(labels)*rng.choice((-1, 1))
                       for _ in range(rng.choice((1, 2, 2, 3, 3, 4))))
                 for _ in range(rng.randrange(1, 19))]
            if i % 10 == 0:
                f += [tuple(reversed(c)) for c in f]
                rng.shuffle(f)
            cases.append(f)
    for f in cases:
        r = inspect(f, exhaustive=True)
        tally[r["status"]] += 1
        tally["models"] += r["model_count"]
        tally["cases"] += 1
        s = r["counters"]
        for k in ("distinct", "cache_hits", "cached_unsat", "cached_sat",
                  "second_branches", "literal_visits"):
            tally[k] += s[k]
    for invalid in ([(-1, 0)], [(False,)], [(1.0,)]):
        try:
            solve(invalid)
        except ValueError:
            tally["invalid_literal_rejections"] += 1
        else:
            raise AssertionError("invalid literal accepted")
    return dict(tally)


def run():
    cube = [inspect(f, exhaustive=True) for f in controls()]
    require([r["model_count"] for r in cube] == [46, 0], "nine-variable controls")
    matched = []
    for t in (1, 2, 3, 4, 5, 8, 16, 32, 64, 128, 256, 512, 1024):
        c = inspect(cycle(t), "SAT", t <= 5)
        g = inspect(guards(t), "SAT", t <= 3)
        if t <= 5:
            require(c["model_count"] == 2*3**t, "conditional cycle count")
        if t >= 2:
            for r, d, h, choices, visits in (
                    (c, 4, t-1, 2, 46*t+4), (g, 7, t, 5, 178*t)):
                s = r["counters"]
                require((s["distinct"], s["cache_hits"], s["choices"],
                         s["literal_visits"]) == (d, h, choices, visits), "family counters")
        matched.append(dict(t=t, cycle=c, guards=g))
    worst = []
    for t in range(1, 11):
        f = adversary(t)
        r = inspect(f, "UNSAT", t <= 2)
        s = r["counters"]
        require(s["n"] == 4*t+2 and s["m"] == 9*t+4 and s["N"] == 48*t*t+53*t+20,
                "adversary size")
        require(s["distinct"] == (1 << (t+2))+1 and s["requests"] == 3*(1 << (t+1)),
                "adversary state count")
        control = contradictory_square(f)
        require(control["pair"] == (4*t+1, 4*t+2), "independent core control")
        worst.append(dict(t=t, split=r, square_control=control))
    return dict(test_result="PASS", python=sys.version.split()[0], seed=418,
                sources={n: sha256(Path(__file__).with_name(n).read_bytes()).hexdigest()
                         for n in ("check.py", "families.py", "split_sat.py")},
                scope="Exact decisions. Event counters are not TM2 transitions.",
                small_exhaustive=small_tests(), nine_variables=cube,
                cycle_and_guards=matched, splitting_order_adversary=worst)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

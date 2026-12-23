"""Independent finite control with direct evaluation of partial assignments."""
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path


def cases(n):
    def taut(i):
        return ((i, True), (i, False))
    def opposite(i):
        return ((i, True),), ((i, False),)
    common = tuple(taut(i) for i in reversed(range(n + 1)))
    return (
        ((), taut(0), taut(n)) + common,
        opposite(0) + (taut(n),) + common,
        opposite(n) + (taut(0),) + common,
    )


def failed(clause, bits):
    return all(i < len(bits) and bits[i] != sign for i, sign in clause)


def read(formula, m, bits=()):
    if any(failed(clause, bits) for clause in formula):
        return False, 1, 1
    if len(bits) == m:
        return True, 1, 0
    ok, t, z = read(formula, m, bits + (True,))
    if ok:
        return True, t + 1, z
    ok2, t2, z2 = read(formula, m, bits + (False,))
    return ok2, t + t2 + 1, z + z2


def test(n):
    fs = cases(n)
    m = n + 1
    histograms, profiles, clocks = [], [], []
    for f in fs:
        assert len(f) == n + 4
        assert {i for clause in f for i, _ in clause} == set(range(m))
        profiles.append(Counter(itertools.chain.from_iterable(f)))
        length = 2 + len(f) + sum(1+i for clause in f for i, _ in clause)
        assert length == n*n + 6*n + 12
        histograms.append(Counter(
            sum(failed(clause, bits) for clause in f)
            for bits in itertools.product((True, False), repeat=m)
        ))
        clocks.append(read(f, m))
    assert profiles[0] == profiles[1] == profiles[2]
    assert histograms == [{1: 2**m}] * 3
    assert clocks == [(False, 1, 1), (False, 3, 2), (False, 2**(m+1)-1, 2**m)]
    return dict(n=n, variables=m, tape_symbols=length, clauses=len(fs[0]),
                common_cost_histogram=histograms[0], result_steps_residue=clocks)


if __name__ == "__main__":
    assert __debug__
    rows = [test(n) for n in range(13)]
    print(json.dumps(dict(script=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                          family_order=["immediate", "early", "late"], rows=rows,
                          status="PASS"), indent=2))

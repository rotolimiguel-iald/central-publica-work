"""Finite cross-check of uniqueness, reference splits, and input length."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json


def formulas(n):
    for z in product((False, True), repeat=n):
        yield z, tuple(((i, sign),) for i, sign in enumerate(z))


def check(n):
    words = list(product((False, True), repeat=n))
    messages = [set() for _ in range(n + 1)]
    lengths = set()
    for z, f in formulas(n):
        solutions = [w for w in words
                     if all(any(w[i] == sign for i, sign in clause) for clause in f)]
        assert solutions == [z]
        signs = tuple(unit[0][1] for unit in f)
        assert signs == z
        lengths.add(2 + len(f) + sum(1+i for clause in f for i, _ in clause))
        for b in range(n + 1):
            msg, side = signs[:b], signs[b:]
            assert msg + side == z
            messages[b].add(msg)
    assert lengths == {2 + n*(n+3)//2}
    assert [len(values) for values in messages] == [2**b for b in range(n + 1)]
    return dict(n=n, cases=len(words), tested_pairs=len(words)**2,
                tape_symbols=next(iter(lengths)), answer=True,
                distinct_messages_per_prefix=[len(values) for values in messages])


if __name__ == "__main__":
    assert __debug__
    results = [check(n) for n in range(9)]
    print(json.dumps(dict(status="PASS", script=sha256(Path(__file__).read_bytes()).hexdigest(),
                          tested_pairs=sum(r["tested_pairs"] for r in results),
                          rows=results), indent=2))

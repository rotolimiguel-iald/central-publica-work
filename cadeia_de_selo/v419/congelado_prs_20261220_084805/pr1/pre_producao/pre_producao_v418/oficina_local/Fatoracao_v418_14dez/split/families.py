"""Signed literals using positive IDs starting at 1. Deterministic fixtures."""
from itertools import combinations, product
from random import Random


def controls():
    triples = list(combinations(range(1, 10), 3))
    rng = Random(418)
    return triples, [tuple(rng.choice([i, -i]) for i in c) for c in triples]


def cycle(t):
    """The negative clause uses y_(i+1), with cyclic indices."""
    z = 2*t + 1
    return [c for i in range(1, t+1)
            for c in ((2*i-1, 2*i, z), (1-2*i, -2*(i % t+1), -z))]


def guards(t):
    """All v=a_i,b_i use the same p and q. IDs are z, a, b, then p, q."""
    p, q = 3*t+1, 3*t+2
    formula = [tuple(range(1, t+1))]
    for i in range(1, t+1):
        for v in (t+i, 2*t+i):
            formula.extend([(-i, v), (-v, p, q), (v, -p, -q)])
    return formula


def adversary(t):
    """A connected, easy UNSAT family that defeats this splitting order.

    IDs 1..t are selectors. The marker path has IDs t+1..4t. The four
    contradictory binary clauses have variables p=4t+1 and q=4t+2.
    """
    if type(t) is not int or t < 1:
        raise ValueError("positive integer t required")
    p, q = 4*t+1, 4*t+2
    formula = list(product((p, -p), (q, -q)))
    formula.append((q, t+1))
    formula.extend((j, j+1) for j in range(t+1, 4*t))
    for i in range(1, t+1):
        a = t+3*i-2
        for u, v in combinations((a, a+1, a+2), 2):
            formula.extend([(i, u, -v), (-i, -u, v)])
    return formula


def contradictory_square(cnf):
    """Independent sufficient UNSAT test. Scan the full binary fragment."""
    patterns = {}
    binary_scans = 0
    for clause in cnf:
        if len(clause) != 2 or abs(clause[0]) == abs(clause[1]):
            continue
        binary_scans += 1
        a, b = sorted(clause, key=abs)
        key = abs(a), abs(b)
        mask = int(a < 0) + 2*int(b < 0)
        patterns[key] = patterns.get(key, 0) | (1 << mask)
    found = next((pair for pair, bits in patterns.items() if bits == 15), None)
    return dict(pair=found, clauses=len(cnf), binary_clauses=binary_scans,
                supports=len(patterns), status="UNSAT" if found else "OPEN")

"""Recognize affine blocks, solve over GF(2), and reproduce AFFINE.json.

Run with Python 3.10+ and no arguments to print the report. No dependencies.
A literal is a nonzero signed integer. Variables are positive, sparse IDs.
The promise is a multiset union of units and complete ternary XOR blocks.
Clause order, literal order, and variable labels have no semantic role.
Malformed clauses or incomplete blocks raise OutsidePromise, even if another
component has already contradicted itself. Only recognized inputs get a verdict.

Proof. Each ternary clause on distinct variables excludes one word, whose
one-bits are precisely the negative literals. Four distinct forbidden words
of parity p exclude exactly that half of the cube. The remaining equation
has right side 1-p. Equal multiplicities within each half are necessary and
sufficient to partition a support into such blocks. Opposite blocks on the
same support are allowed. Unit clauses fix single bits. XOR with a stored
equation preserves the solution set and strictly lowers the current pivot.
An all-zero left side with right side one proves inconsistency. Otherwise,
setting free bits to zero and solving in increasing pivot order works since
all nonpivot terms of each row have smaller indices.

For L literals, N active variables and R recognized equations, recognition
uses O(L log(L+2)) label comparisons by sorting, plus linear fixed-size
block checks. Elimination uses at most RN packed row XORs and R(N+1)
row inspections. At most N packed inner products suffice to recover a
witness. The dense GF(2) part therefore costs O((R+1)(N+1)^2) bit work
on padded rows, with O((R+N+1)(N+1)) stored bits after relabeling.
Even worst-case dictionary collisions cost only polynomial time in the
encoded input length. Counts below are algorithmic events, not TM2 steps.
"""
from collections import Counter
from hashlib import sha256
from itertools import combinations, groupby, product
from pathlib import Path
from random import Random
import json


class OutsidePromise(ValueError):
    """The input does not decompose into complete ternary blocks and units."""


def block(a, b, c, rhs=0):
    """Four clauses encoding a XOR b XOR c = rhs on three distinct IDs."""
    return [tuple(-v if bit else v for v, bit in zip((a, b, c), word))
            for word in product((0, 1), repeat=3) if sum(word) % 2 != rhs]


def complete_graph(m):
    """Vertex IDs 1..2m followed by edge IDs in lexicographic endpoint order."""
    if type(m) is not int or m < 1:
        raise ValueError("m must be a positive integer")
    cnf, edges = [], {}
    for i, j in combinations(range(1, 2*m + 1), 2):
        y = 2*m + 1 + len(edges)
        edges[i, j] = y
        cnf.extend(block(i, j, y))
    return cnf, edges


def recognize(cnf):
    if not isinstance(cnf, (tuple, list)):
        raise OutsidePromise("expected a list or tuple of clauses")
    rows, triples, labels = [], [], []
    for clause in cnf:
        if not isinstance(clause, (tuple, list)) or len(clause) not in (1, 3):
            raise OutsidePromise("only unit and ternary clauses are accepted")
        if any(type(lit) is not int or lit == 0 for lit in clause):
            raise OutsidePromise("expected nonzero signed integer literals")
        lits = sorted(clause, key=abs)
        ids = tuple(map(abs, lits))
        labels.extend(ids)
        if len(ids) == 1:
            rows.append((ids, int(lits[0] > 0)))
        elif ids[0] == ids[1] or ids[1] == ids[2]:
            raise OutsidePromise("a ternary support must have three variables")
        else:
            word = sum((lit < 0) << i for i, lit in enumerate(lits))
            triples.append((ids, word))
    units = len(rows)
    for ids, group in groupby(sorted(triples), key=lambda pair: pair[0]):
        counts = Counter(word for _, word in group)
        for parity in (0, 1):
            mult = [counts[w] for w in range(8) if w.bit_count() % 2 == parity]
            if min(mult) != max(mult):
                raise OutsidePromise("unequal multiplicities in a parity class")
            rows.extend([(ids, 1-parity)] * mult[0])
    names = [name for name, _ in groupby(sorted(labels))]
    return rows, names, units


def eliminate(packed, n, counts):
    """General GF(2) elimination. Bit zero stores the RHS, bits 1..n the LHS."""
    basis = [0] * (n+1)
    conflict = False
    for row in packed:
        while True:
            counts["row_inspections"] += 1
            pivot = row.bit_length()-1
            if pivot <= 0:
                conflict |= row == 1
                break
            if not basis[pivot]:
                basis[pivot] = row
                counts["rank"] += 1
                break
            row ^= basis[pivot]
            counts["row_xors"] += 1
    if conflict:
        return None
    assignment = 0
    for pivot, row in enumerate(basis):
        if row:
            bit = (row & 1) ^ ((assignment & row).bit_count() & 1)
            assignment |= bit << pivot
            counts["back_substitution_rows"] += 1
    return assignment


def satisfies(cnf, assignment):
    return all(any(assignment[abs(lit)] == (lit > 0) for lit in clause)
               for clause in cnf)


def solve(cnf):
    """Return a verdict, a SAT witness (None for UNSAT), and event counts."""
    rows, names, units = recognize(cnf)
    n, r = len(names), len(rows)
    positions = {v: i for i, v in enumerate(names, 1)}
    packed = [rhs | sum(1 << positions[v] for v in support)
              for support, rhs in rows]
    counts = dict(clauses=len(cnf), literals=sum(map(len, cnf)), variables=n,
                  equations=r, units=units, blocks=r-units, rank=0,
                  row_inspections=0, row_xors=0, back_substitution_rows=0)
    bits = eliminate(packed, n, counts)
    if counts["row_xors"] > n*r or counts["row_inspections"] != r + counts["row_xors"]:
        raise ArithmeticError("row count bound failed")
    if bits is None:
        return "UNSAT", None, counts
    witness = {v: bool((bits >> i) & 1) for v, i in positions.items()}
    if not satisfies(cnf, witness):
        raise ArithmeticError("witness failed the original CNF")
    return "SAT", witness, counts


def brute_force(cnf):
    names = sorted({abs(lit) for clause in cnf for lit in clause})
    return any(satisfies(cnf, dict(zip(names, bits)))
               for bits in product((False, True), repeat=len(names)))


def scrambled(cnf, rng):
    out = [tuple(rng.sample(clause, len(clause))) for clause in cnf]
    rng.shuffle(out)
    return out


def run():
    seed = 418
    rng = Random(seed)
    checks = Counter()

    def check(cnf, valid=True):
        try:
            verdict, witness, _ = solve(cnf)
        except OutsidePromise:
            if valid:
                raise
            checks["rejected_outside_promise"] += 1
            return
        if not valid:
            raise ArithmeticError("accepted an input outside the promise")
        if (verdict == "SAT") != brute_force(cnf):
            raise ArithmeticError("brute force disagrees")
        if witness is not None and not satisfies(cnf, witness):
            raise ArithmeticError("invalid witness")
        checks["brute_force_" + verdict] += 1

    # Every subset of the eight possible clauses on one support.
    clauses = block(1, 2, 3, 0) + block(1, 2, 3, 1)
    for mask in range(256):
        part = [c for j, c in enumerate(clauses) if (mask >> j) & 1]
        check(scrambled(part, rng), mask in (0, 15, 240, 255))
    for signs in product((-1, 0, 1), repeat=3):
        units = [(v*s,) for v, s in enumerate(signs, 1) if s]
        for half in ([], clauses[:4], clauses[4:], clauses):
            check(scrambled(half + units, rng))
    for bad in ([()], [(0,)], [(True,)], [(1, 2)], [(1, -1, 2)],
                [(1, 2, 3, 4)], [(1,), (-1,), clauses[0]],
                clauses[:4] + [clauses[0]], [None], None):
        check(bad, False)
    check([(1,), (-1,)])
    check(block(7, 10**30, 9, 1) * 3 + [(-7,), (9,)])
    for _ in range(300):
        labels = rng.sample(range(1, 100), rng.randint(3, 8))
        cnf = []
        for _ in range(rng.randrange(1, 11)):
            cnf.extend(block(*rng.sample(labels, 3), rng.randrange(2)))
        for _ in range(rng.randrange(6)):
            cnf.append((rng.choice(labels)*rng.choice((-1, 1)),))
        check(scrambled(cnf, rng))
    measurements = []
    for m in (1, 2, 3, 4, 8, 16, 32):
        base, y = complete_graph(m)
        positive = [(1,), (-2,), (y[1, 2],)]
        negative = [(1,), (-2,), (-y[1, 2],)] if m == 1 else [
            (y[1, 2],), (y[1, 3],), (y[2, 3],)]
        for case, pins in (("free", []), ("consistent", positive),
                           ("inconsistent", negative)):
            cnf = scrambled(base + pins, rng)
            verdict, _, counts = solve(cnf)
            if verdict != ("UNSAT" if case == "inconsistent" else "SAT"):
                raise ArithmeticError("graph check failed")
            if m <= 2:
                check(cnf)
            measurements.append(dict(m=m, case=case, verdict=verdict, **counts))
    return dict(source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                scope="Syntactically recognized affine CNFs only. No general SAT claim.",
                representation="Signed, one-based integer literals. Clause multiplicity retained.",
                construction="K_(2m) with y_ij = x_i XOR x_j, four clauses per edge.",
                counter_model="Packed GF(2) row operations. No TM2 step counts or wall time.",
                bound="R*N row XORs, R*(N+1) inspections, N back substitutions at most.",
                proof=__doc__, seed=seed, checks=dict(checks), measurements=measurements)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

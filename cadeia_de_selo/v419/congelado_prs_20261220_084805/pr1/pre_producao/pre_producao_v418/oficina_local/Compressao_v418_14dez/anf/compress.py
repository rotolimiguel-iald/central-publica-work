"""Degree-three Boolean Macaulay compression. Pure Python, no search.

Input is a CNF of signed nonzero integers. Return SAT with a checked witness,
UNSAT from a derived constant 1 = 0, or OPEN with an exact smaller problem
when progress was possible. All counters describe algebraic events.

Polynomials are frozensets of monomials with nonzero GF(2) coefficient.
A monomial is a bit mask of its variables. Mask 0 denotes the constant 1.
Row integers use a separate graded basis, low degree in the low bits.
"""
from itertools import combinations
from math import comb


ZERO = frozenset()
ONE = frozenset([0])


def product(p, q, stats):
    """Multiply in the Boolean ring, x_i^2 = x_i."""
    terms = set()
    for a in p:
        for b in q:
            stats["term_products"] += 1
            c = a | b
            if c in terms:
                terms.remove(c)
            else:
                terms.add(c)
    return frozenset(terms)


def indices(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def encode(cnf, stats):
    """Encode clause violations. Wide clauses get unique prefix products."""
    names = sorted({abs(x) for c in cnf for x in c})
    pos = {x: i for i, x in enumerate(names)}
    size = len(names)
    equations = []
    for clause in cnf:
        lits = set(clause)
        if any(-x in lits for x in lits):
            continue
        factors = []
        for x in sorted(lits, key=abs):
            var = frozenset([1 << pos[abs(x)]])
            factors.append(var ^ ONE if x > 0 else var)
        value = ONE
        for j, factor in enumerate(factors):
            value = product(value, factor, stats)
            # While at least two factors remain, replace a quadratic
            # prefix by one fresh variable. The final degree is at most 3.
            if 1 <= j < len(factors) - 2:
                aux = frozenset([1 << size])
                equations.append(aux ^ value)
                size += 1
                value = aux
        equations.append(value)
    return names, size, equations


def support(equations):
    mask = 0
    for p in equations:
        for term in p:
            mask |= term
    return list(indices(mask))


def mac_round(equations, live):
    """Close under row addition and x_i times degree <= 2 consequences.

    Queue a new low pivot only once. The low pivots span every consequence
    of degree <= 2 in the row space, because the pivot order is graded.
    """
    d = len(live)
    mons = [sum(1 << i for i in ids) for degree in range(4)
            for ids in combinations(live, degree)]
    code = {m: i for i, m in enumerate(mons)}
    limit = 1 + d + comb(d, 2)
    stat = dict(variables=d, input_equations=len(equations), columns=len(mons),
                low_columns=limit, rank=0, affine_rank=0, rows=0, row_xors=0,
                pivot_inspections=0, multiplier_rows=0, multiplier_terms=0,
                substitution_products=0, contradiction=False)
    basis = {}
    queue = []

    def insert(row):
        stat["rows"] += 1
        while row:
            p = row.bit_length() - 1
            stat["pivot_inspections"] += 1
            if p not in basis:
                basis[p] = row
                stat["rank"] += 1
                if p == 0:
                    stat["contradiction"] = True
                elif p < limit:
                    queue.append(row)
                    if p <= d:
                        stat["affine_rank"] += 1
                return
            row ^= basis[p]
            stat["row_xors"] += 1

    for poly in equations:
        insert(sum(1 << code[m] for m in poly))
        if stat["contradiction"]:
            return None, stat
    while queue:
        row = queue.pop()
        terms = [mons[j] for j in indices(row)]
        for i in live:
            stat["multiplier_rows"] += 1
            stat["multiplier_terms"] += len(terms)
            child = 0
            for term in terms:
                child ^= 1 << code[term | (1 << i)]
            insert(child)
            if stat["contradiction"]:
                return None, stat

    # Expand pivots in ascending order so every RHS uses only free variables.
    substitutions = {}
    for pivot in range(1, d + 1):
        if pivot not in basis:
            continue
        rhs = ZERO
        for j in indices(basis[pivot] ^ (1 << pivot)):
            m = mons[j]
            rhs ^= substitutions.get(m.bit_length()-1, frozenset([m]))
        substitutions[live[pivot-1]] = rhs
    return substitutions, stat


def substitute(equations, rules, stats):
    result = []
    for poly in equations:
        out = ZERO
        for m in poly:
            term = ONE
            for i in indices(m):
                term = product(term, rules.get(i, frozenset([1 << i])), stats)
            out ^= term
        if out:
            result.append(out)
    return result


def evaluate(poly, word):
    return sum((word & m) == m for m in poly) % 2


def lift(result, free_word=0):
    """Reconstruct a full assignment from any solution of the residual.

    Bits in free_word are indexed by the original dense ANF coordinates,
    not the external signed variable IDs. This function never searches.
    """
    if result["status"] == "UNSAT":
        raise ValueError("no assignment for an inconsistent system")
    free = sum(1 << i for i in result["free_indices"])
    if free_word < 0 or free_word & ~free:
        raise ValueError("assignment must use free coordinates only")
    if any(evaluate(p, free_word) for p in result["residual"]):
        raise ValueError("assignment violates a residual equation")
    word = free_word
    for stage in reversed(result["rules"]):
        for i, poly in stage:
            word |= evaluate(poly, word) << i
    return {v: bool((word >> i) & 1) for i, v in enumerate(result["labels"])}


def valid(cnf, assignment):
    return all(any(assignment[abs(x)] == (x > 0) for x in c) for c in cnf)


def compress(formula):
    """Return the exact projected system, dimensions, history and verdict."""
    cnf = [tuple(c) for c in formula]
    if any(type(x) is not int or x == 0 for c in cnf for x in c):
        raise ValueError("expected signed nonzero integer literals")
    total = dict(term_products=0)
    labels, size, equations = encode(cnf, total)
    total.update(original_variables=len(labels), auxiliary_variables=size-len(labels),
                 encoded_variables=size, encoded_equations=len(equations),
                 clauses=len(cnf), literals=sum(map(len, cnf)), eliminated=0)
    free = set(range(size))
    steps, rules = [], []
    status = "SAT"
    while equations:
        live = support(equations)
        sub, cost = mac_round(equations, live)
        steps.append(cost)
        if sub is None:
            status = "UNSAT"
            equations = [ONE]
            break
        if not sub:
            status = "OPEN"
            break
        total["eliminated"] += len(sub)
        free.difference_update(sub)
        rules.append([(i, sorted(rhs)) for i, rhs in sub.items()])
        before = total["term_products"]
        equations = substitute(equations, sub, total)
        cost["substitution_products"] = total["term_products"] - before
    visible = support(equations)
    total.update(rounds=len(steps), free_coordinates=len(free),
                 residual_variables=len(visible), residual_equations=len(equations))
    for field in ("rows", "row_xors", "pivot_inspections", "multiplier_rows",
                  "multiplier_terms", "substitution_products"):
        total[field] = sum(s[field] for s in steps)
    result = dict(status=status, labels=labels, free_indices=sorted(free),
                  residual_indices=visible, residual=[sorted(p) for p in equations],
                  rules=rules, rounds=steps, stats=total, witness=None)
    if status == "SAT":
        result["witness"] = lift(result)
        if not valid(cnf, result["witness"]):
            raise ArithmeticError("failed validation against input clauses")
    return result

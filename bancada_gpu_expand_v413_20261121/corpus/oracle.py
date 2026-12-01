"""Exact integer #SAT using unit propagation, component products and Shannon branching."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product


def components(clauses):
    by_var = defaultdict(list)
    for i, clause in enumerate(clauses):
        for v in {abs(x) for x in clause}:
            by_var[v].append(i)
    unseen = set(by_var)
    groups = []
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        stack, variables, indices = [start], {start}, set()
        while stack:
            for i in by_var[stack.pop()]:
                if i in indices:
                    continue
                indices.add(i)
                for literal in clauses[i]:
                    v = abs(literal)
                    if v in unseen:
                        unseen.remove(v)
                        variables.add(v)
                        stack.append(v)
        groups.append((variables, tuple(clauses[i] for i in sorted(indices))))
    return groups


def restrict(clauses, literal):
    return tuple(tuple(x for x in clause if x != -literal) for clause in clauses if literal not in clause)


def count(n, clauses):
    if type(n) is not int or n < 0:
        raise ValueError("n must be a nonnegative integer")
    normalized = set()
    for clause in clauses:
        if any(type(x) is not int or not 1 <= abs(x) <= n for x in clause):
            raise ValueError("literal outside declared domain")
        literals = set(clause)
        if not any(-x in literals for x in literals):
            normalized.add(tuple(sorted(literals)))

    @lru_cache(maxsize=None)
    def solve(remaining, cs):
        while True:
            if () in cs:
                return 0
            if not cs:
                return 1 << remaining
            unit = next((c[0] for c in cs if len(c) == 1), None)
            if unit is None:
                break
            cs = restrict(cs, unit)
            remaining -= 1
        groups = components(cs)
        if len(groups) > 1:
            total = 1 << (remaining - sum(len(vs) for vs, _ in groups))
            for vs, sub in groups:
                total *= solve(len(vs), sub)
                if not total:
                    break
            return total
        hits = Counter(abs(x) for c in cs for x in c)
        variables = sorted(hits)
        middle = variables[len(variables) // 2]
        v = max(variables, key=lambda i: (hits[i], -abs(i - middle)))
        return solve(remaining - 1, restrict(cs, v)) + solve(remaining - 1, restrict(cs, -v))

    return solve(n, tuple(sorted(normalized)))


def brute(variables, clauses):
    """Direct truth-table evaluation of raw signed clauses, independent of normalization/DPLL."""
    result = 0
    for values in product((False, True), repeat=len(variables)):
        assignment = dict(zip(variables, values))
        result += all(any(assignment[abs(x)] == (x > 0) for x in clause) for clause in clauses)
    return result

"""Exact negative-gradient reader for CNFs, with signed cubes and forest discounts.

Clauses use signed, 1-based literals. No assignments are enumerated here.
Weights are integer numerators with denominator 2**n. A cube is a pair
(required-one mask, required-zero mask). A signed sum represents an indicator.
"""
from __future__ import annotations
from collections import defaultdict
from itertools import combinations
import json
import sys

Cube = tuple[int, int]
Event = dict[Cube, int]


def clause_cube(n: int, clause: list[int]) -> Event:
    one = zero = 0
    for literal in clause:
        if type(literal) is not int or not 1 <= abs(literal) <= n:
            raise ValueError("Invalid literal")
        bit = 1 << (abs(literal) - 1)
        if literal > 0:
            zero |= bit
        else:
            one |= bit
    return {} if one & zero else {(one, zero): 1}


def mass(n: int, event: Event, one: int = 0, zero: int = 0) -> int:
    assert not one & zero
    value = sum(c * (1 << (n - (a | b | one | zero).bit_count()))
                for (a, b), c in event.items() if not ((a & zero) | (b & one)))
    assert 0 <= value <= (1 << (n - (one | zero).bit_count()))
    return value


def intersect(left: Event, right: Event) -> Event:
    out = defaultdict(int)
    for (a, b), u in left.items():
        for (c, d), v in right.items():
            if not ((a & d) | (b & c)):
                out[a | c, b | d] += u * v
    return {cube: count for cube, count in out.items() if count}


def subtract(left: Event, right: Event) -> Event:
    out = defaultdict(int, left)
    for cube, count in intersect(left, right).items():
        out[cube] -= count
    return {cube: count for cube, count in out.items() if count}


def independent(n, events):
    """Greedy disjoint supports. Each selected clause forbids one local pattern."""
    selected, rest, groups = [], [], []
    used = 0
    for i, event in sorted(enumerate(events),
                           key=lambda item: sum((a | b).bit_count() for a, b in item[1])):
        if not event:
            continue
        a, b = next(iter(event))
        if (a | b) & used:
            rest.append(event)
            continue
        selected.append(i)
        groups.append((a,b))
        used |= a | b

    def count(one, zero):
        if one & zero:
            return 0
        fixed = one | zero
        total = 1 << (n - (used | fixed).bit_count())
        for a, b in groups:
            free = ((a | b) & ~fixed).bit_count()
            total *= (1 << free) - int(not ((one & b) | (zero & a)))
            if not total:
                break
        return total

    def measure(dim, event, one=0, zero=0):
        assert n == dim
        value = sum(c*count(one|a,zero|b) for (a,b),c in event.items())
        assert value >= 0
        return value
    return rest, measure, selected


def forest(n: int, events: list[Event], measure=mass):
    """Kruskal, descending. All discounts use events from BEFORE this round."""
    m = len(events)
    edges = []
    for i, j in combinations(range(m), 2):
        w = measure(n, intersect(events[i], events[j]))
        if w:
            edges.append((-w, i, j))
    leader = list(range(m))
    graph = [[] for _ in range(m)]

    def root(i):
        while i != leader[i]:
            leader[i] = leader[leader[i]]
            i = leader[i]
        return i

    for cost, i, j in sorted(edges):
        a, b = root(i), root(j)
        if a != b:
            leader[b] = a
            graph[i].append((j, -cost))
            graph[j].append((i, -cost))
    # Parents are visited before children. A root carries its whole event.
    seen, plan = set(), []
    for i in range(m):
        if i in seen:
            continue
        seen.add(i)
        queue = [i]
        for p in queue:
            for j, w in graph[p]:
                if j not in seen:
                    plan.append((j, p, w))
                    seen.add(j)
                    queue.append(j)
    return plan


def satisfies(clauses, assignment):
    return all(any(assignment[abs(lit) - 1] == (lit > 0) for lit in clause)
               for clause in clauses)


def descend(n, clauses, events, weight, measure=mass):
    """Maximize remaining capacity minus charge, False first on ties."""
    one = zero = 0
    word, margins = [], []
    size = measure(n, {(0,0):1})
    for j in range(n):
        bit = 1 << j
        left = sum(measure(n, e, one, zero | bit) for e in events)
        right = sum(measure(n, e, one | bit, zero) for e in events)
        assert left + right == weight
        lc = measure(n, {(0,0):1}, one, zero|bit)
        rc = size - lc
        choose_right = rc - right > lc - left
        word.append(choose_right)
        if choose_right:
            one |= bit
        else:
            zero |= bit
        weight, size = (right, rc) if choose_right else (left, lc)
        assert weight < size
        margins.append((lc-left, rc-right))
    assert weight == 0 and satisfies(clauses, word)
    return word, margins


def solve(n: int, clauses: list[list[int]], rounds: int = 1, relative: bool = False):
    """A fixed round budget plus the exact equality test. OPEN never means UNSAT."""
    if type(n) is not int or n < 0 or type(rounds) is not int or rounds < 0:
        raise ValueError("Expected natural dimensions and round budget")
    events = [clause_cube(n, c) for c in clauses]
    measure, selected = mass, []
    if relative:
        events, measure, selected = independent(n, events)
    cap = measure(n, {(0,0):1})
    w = sum(measure(n, e) for e in events)
    out = dict(capacity=cap, background=selected, weights=[w], forests=[], tests=0, max_terms=1)
    while w >= cap:
        if w > cap and len(out["forests"]) >= rounds:
            return dict(out, status="OPEN")
        out["tests"] += len(events) * (len(events) - 1) // 2
        plan = forest(n, events, measure)
        if not plan:
            assert w == cap
            return dict(out, status="UNSAT")
        if w == cap:
            plan = plan[:1]  # One double charge suffices at equality.
        updated = events.copy()
        for child, parent, credit in plan:
            updated[child] = subtract(events[child], events[parent])
        events = updated
        w -= sum(edge[2] for edge in plan)
        assert w == sum(measure(n, e) for e in events)
        out["weights"].append(w)
        out["forests"].append(plan)
        out["max_terms"] = max(out["max_terms"], max(map(len, events)))
    word, comparisons = descend(n, clauses, events, w, measure)
    return dict(out, status="SAT", witness=word, comparisons=comparisons)


if __name__ == "__main__":
    print(json.dumps(solve(**json.load(sys.stdin)), separators=(",", ":")))

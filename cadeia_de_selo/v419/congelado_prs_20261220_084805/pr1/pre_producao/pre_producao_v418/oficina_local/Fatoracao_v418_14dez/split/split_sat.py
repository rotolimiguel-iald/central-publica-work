"""Exact SAT via component factorization, one-variable splits and a token trie.

Input literals are nonzero signed integer IDs. No cutoff or timeout is
interpreted as a verdict. A returned SAT witness is checked on the raw input.
The counters measure logical events and selected scans, not TM2 steps.
"""
from collections import Counter


MISSING = object()
SCAN_FIELDS = ("input_literals", "normalization_literals", "relabel_literals",
               "component_literals", "restriction_literals", "verification_literals")


def canonical(raw, cost):
    """Sort, deduplicate, omit tautologies and relabel by increasing active ID.

    Keys identify order-preserving renamings. They need not detect arbitrary
    graph isomorphisms. Keep the inverse map for lifting a cached model.
    """
    rows, active = [], set()
    for clause in raw:
        cost["normalization_clauses"] += 1
        cost["normalization_literals"] += len(clause)
        unique = set()
        tautology = False
        for lit in clause:
            if -lit in unique:
                tautology = True
            unique.add(lit)
        if tautology:
            continue
        if not unique:
            return ((),), ()
        row = tuple(sorted(unique, key=abs))
        rows.append(row)
        active.update(map(abs, row))
    labels = tuple(sorted(active))
    dense = {v: i for i, v in enumerate(labels, 1)}
    key = []
    previous = None
    for row in sorted(rows, key=lambda c: (len(c), c)):
        if previous != row:
            cost["relabel_literals"] += len(row)
            key.append(tuple(dense[x] if x > 0 else -dense[-x] for x in row))
            previous = row
    return tuple(key), labels


class Memo:
    """Separate endpoint values allow one complete key to prefix another."""
    def __init__(self):
        self.children = [{}]
        self.values = [MISSING]

    def endpoint(self, key, cost):
        node = 0
        for row in key:
            for token in (*row, 0):  # 0 terminates a clause, including the empty clause
                cost["cache_token_probes"] += 1
                edges = self.children[node]
                target = edges.get(token)
                if target is None:
                    target = len(self.children)
                    edges[token] = target
                    self.children.append({})
                    self.values.append(MISSING)
                node = target
        return node


def components(key, cost):
    """Union clauses sharing a variable. Count occurrences in the same scan."""
    parent = list(range(len(key)))
    size = [1] * len(key)

    def find(i):
        cost["find_calls"] += 1
        while parent[i] != i:
            cost["find_steps"] += 1
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    owner, counts, positive = {}, Counter(), set()
    cost["component_scans"] += 1
    for i, clause in enumerate(key):
        cost["component_literals"] += len(clause)
        for lit in clause:
            v = abs(lit)
            counts[v] += 1
            if lit > 0:
                positive.add(v)
            if v not in owner:
                owner[v] = i
                continue
            cost["union_attempts"] += 1
            a, b = find(i), find(owner[v])
            if a != b:
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]
    groups = {}
    for i, clause in enumerate(key):
        groups.setdefault(find(i), []).append(clause)
    return list(groups.values()), counts, positive


def restrict(key, lit, cost):
    """Satisfy lit. Charge all literal positions, even in discarded clauses."""
    out = []
    cost["restrictions"] += 1
    cost["restriction_clauses"] += len(key)
    for row in key:
        cost["restriction_literals"] += len(row)
        kept = []
        hit = False
        for x in row:
            if x == lit:
                hit = True
            elif x != -lit:
                kept.append(x)
        if not hit:
            out.append(tuple(kept))
    return out


def solve_state(key, cost):
    """Generator frame. Yield children, receive true-ID sets or None for UNSAT."""
    if not key:
        cost["true_leaves"] += 1
        return frozenset()
    if not key[0]:
        cost["false_leaves"] += 1
        return None
    groups, counts, positive = components(key, cost)
    if len(groups) > 1:
        cost["factor_nodes"] += 1
        cost["groups_found"] += len(groups)
        cost["max_components"] = max(cost["max_components"], len(groups))
        answer = set()
        for group in groups:
            cost["component_calls"] += 1
            part = yield group
            if part is None:
                return None
            answer.update(part)
        return frozenset(answer)
    if len(key[0]) == 1:
        choices = (key[0][0],)
        cost["unit_choices"] += 1
    else:
        # A largest-occurrence pivot. Prefer the smallest dense label on ties.
        cost["choice_candidates"] += len(counts)
        pivot = min(counts, key=lambda v: (-counts[v], v))
        first = pivot if pivot in positive else -pivot
        choices = (first, -first)
        cost["binary_choices"] += 1
    for number, lit in enumerate(choices):
        if number:
            cost["second_branches"] += 1
        part = yield restrict(key, lit, cost)
        if part is not None:
            return part | {lit} if lit > 0 else part
    return None


def solve(formula):
    """Return a SAT/UNSAT result, a model if satisfiable, and deterministic counters."""
    raw = tuple(tuple(c) for c in formula)
    original = set()
    tape = 2 + len(raw)
    for clause in raw:
        for lit in clause:
            if type(lit) is not int or not lit:
                raise ValueError("expected nonzero signed integer IDs")
            original.add(abs(lit))
            tape += abs(lit)
    n = len(original)
    cost = Counter({name: 0 for name in (
        *SCAN_FIELDS, "normalization_clauses", "cache_token_probes", "requests",
        "cache_hits", "cached_sat", "cached_unsat", "distinct", "max_depth",
        "component_scans", "find_calls", "find_steps", "union_attempts",
        "factor_nodes", "groups_found", "component_calls", "max_components",
        "unit_choices", "binary_choices", "choice_candidates", "second_branches",
        "restrictions", "restriction_clauses", "true_leaves", "false_leaves",
        "lifted_true_ids", "verification_clauses")})
    cost.update(dict(n=n, m=len(raw), N=tape, input_literals=sum(map(len, raw))))
    memo, stack = Memo(), []

    def lift(model, labels):
        if model is None:
            return None
        cost["lifted_true_ids"] += len(model)
        return frozenset(labels[i-1] for i in model)

    def request(problem):
        cost["requests"] += 1
        key, labels = canonical(problem, cost)
        node = memo.endpoint(key, cost)
        value = memo.values[node]
        if value is not MISSING:
            cost["cache_hits"] += 1
            cost["cached_sat" if value is not None else "cached_unsat"] += 1
            return lift(value, labels)
        cost["distinct"] += 1
        stack.append((solve_state(key, cost), node, labels))
        cost["max_depth"] = max(cost["max_depth"], len(stack))
        return None  # First send to a newly created generator.

    value = request(raw)
    while stack:
        frame, node, labels = stack[-1]
        try:
            child = frame.send(value)
        except StopIteration as done:
            stack.pop()
            memo.values[node] = done.value
            value = lift(done.value, labels)
        else:
            value = request(child)

    witness = None
    if value is not None:
        witness = {i: i in value for i in sorted(original)}
        for c in raw:
            cost["verification_clauses"] += 1
            cost["verification_literals"] += len(c)
            hit = False
            for x in c:
                hit |= witness[abs(x)] == (x > 0)
            if not hit:
                raise ArithmeticError("model failed verification against raw CNF")
    cost["trie_nodes"] = len(memo.children)
    cost["literal_visits"] = sum(cost[k] for k in SCAN_FIELDS)
    cost["choices"] = cost["unit_choices"] + cost["binary_choices"]
    requests, distinct = cost["requests"], cost["distinct"]
    if not (requests == distinct + cost["cache_hits"]
            == 1 + cost["component_calls"] + cost["restrictions"]
            <= 1 + max(2, n) * distinct
            and cost["restrictions"] == cost["choices"] + cost["second_branches"]
            and cost["max_depth"] <= n + 1
            and cost["trie_nodes"] <= 1 + tape*distinct
            and cost["cache_token_probes"] <= tape*requests
            and cost["literal_visits"] <= tape * (2 + 2*requests + 3*distinct)):
        raise ArithmeticError("event accounting invariant failed")
    return dict(status="SAT" if value is not None else "UNSAT",
                witness=witness, counters=dict(cost))

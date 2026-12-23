#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pi simbólico: relações residuais como BDDs reduzidos e ordenados.

Tenta superar a obstrução da tabela sem esconder o custo. Junção = AND,
projeção de v = (R|v=0 OR R|v=1), leitura terminal = identidade constante.
A largura da cláusula e o número de nós são medidos separadamente.

Não é uma prova de P=NP: BDDs podem crescer exponencialmente. A família dos
pombos é incluída como controle UNSAT adversarial.
"""
from __future__ import annotations

import itertools
import json
import random
import time
from dataclasses import dataclass
from typing import Sequence

Clause = tuple[tuple[int, bool], ...]
CNF = tuple[Clause, ...]


class BDD:
    def __init__(self, order: Sequence[int]):
        self.rank = {v: i for i, v in enumerate(order)}
        self.nodes = {0: (-1, 0, 0), 1: (-1, 1, 1)}
        self.unique = {}
        self.apply_cache = {}
        self.restrict_cache = {}
        self.support_cache = {}
        self.operations = 0

    def mk(self, v: int, lo: int, hi: int) -> int:
        if lo == hi:
            return lo
        key = (v, lo, hi)
        if key in self.unique:
            return self.unique[key]
        i = len(self.nodes)
        self.unique[key] = i
        self.nodes[i] = key
        return i

    def literal(self, v: int, pos: bool) -> int:
        return self.mk(v, 0, 1) if pos else self.mk(v, 1, 0)

    def apply(self, op: str, a: int, b: int) -> int:
        self.operations += 1
        if op == "and":
            if a == 0 or b == 0: return 0
            if a == 1: return b
            if b == 1 or a == b: return a
        else:
            if a == 1 or b == 1: return 1
            if a == 0: return b
            if b == 0 or a == b: return a
        key = (op, a, b)
        if key in self.apply_cache:
            return self.apply_cache[key]
        va, vb = self.nodes[a][0], self.nodes[b][0]
        if va < 0 and vb < 0:
            av, bv = bool(a), bool(b)
            out = int(av and bv) if op == "and" else int(av or bv)
            self.apply_cache[key] = out
            return out
        top = min((v for v in (va, vb) if v >= 0), key=lambda v: self.rank[v])
        def cofactor(x: int, value: int) -> int:
            vx, lo, hi = self.nodes[x]
            if vx < 0 or self.rank[vx] > self.rank[top]:
                return x
            return lo if value == 0 else hi
        lo = self.apply(op, cofactor(a, 0), cofactor(b, 0))
        hi = self.apply(op, cofactor(a, 1), cofactor(b, 1))
        out = self.mk(top, lo, hi)
        self.apply_cache[key] = out
        return out

    def restrict(self, a: int, v: int, value: bool) -> int:
        key = (a, v, value)
        if key in self.restrict_cache:
            return self.restrict_cache[key]
        vx, lo, hi = self.nodes[a]
        if vx < 0:
            return a
        if self.rank[vx] > self.rank[v]:
            out = a
        elif vx == v:
            out = hi if value else lo
        else:
            out = self.mk(vx, self.restrict(lo, v, value), self.restrict(hi, v, value))
        self.restrict_cache[key] = out
        return out

    def exists(self, a: int, v: int) -> int:
        return self.apply("or", self.restrict(a, v, False), self.restrict(a, v, True))

    def support(self, a: int) -> frozenset[int]:
        if a in self.support_cache:
            return self.support_cache[a]
        v, lo, hi = self.nodes[a]
        out = frozenset() if v < 0 else frozenset({v}) | self.support(lo) | self.support(hi)
        self.support_cache[a] = out
        return out

    def live_nodes(self, roots: Sequence[int]) -> int:
        """Nós efetivamente alcançáveis das relações ainda vivas, não o total histórico."""
        seen: set[int] = set()
        stack = list(roots)
        while stack:
            a = stack.pop()
            if a in seen:
                continue
            seen.add(a)
            v, lo, hi = self.nodes[a]
            if v >= 0:
                stack.extend((lo, hi))
        return len(seen)


def order_min_fill(phi: CNF) -> tuple[int, ...]:
    g = {v: set() for c in phi for v, _ in c}
    for c in phi:
        vs = sorted({v for v, _ in c})
        for v in vs:
            g[v].update(u for u in vs if u != v)
    order = []
    while g:
        def key(v):
            ns = g[v]
            fill = sum(1 for a, b in itertools.combinations(ns, 2) if b not in g[a])
            return fill, len(ns), v
        v = min(g, key=key)
        ns = sorted(g[v])
        for a, b in itertools.combinations(ns, 2):
            g[a].add(b); g[b].add(a)
        for u in ns:
            g[u].discard(v)
        del g[v]
        order.append(v)
    return tuple(order)


def brute_force_sat(phi: CNF) -> bool:
    n = max((v for c in phi for v, _ in c), default=-1) + 1
    for bits in itertools.product((False, True), repeat=n):
        if all(any(bits[v] == pos for v, pos in c) for c in phi):
            return True
    return False


def pi_symbolic(phi: CNF, trace: bool = False,
                order_override: Sequence[int] | None = None) -> dict:
    t0 = time.perf_counter()
    order = tuple(order_override) if order_override is not None else order_min_fill(phi)
    B = BDD(order)
    pending = []
    for c in phi:
        root = 0
        for v, pos in c:
            root = B.apply("or", root, B.literal(v, pos))
        pending.append(root)
    max_support = max((len(B.support(r)) for r in pending), default=0)
    eliminations = 0
    trace_rows = []
    if trace:
        trace_rows.append({"after": "initial", "live_nodes": B.live_nodes(pending), "operations": B.operations})
    for v in order:
        involved = [r for r in pending if v in B.support(r)]
        if not involved:
            continue
        pending = [r for r in pending if v not in B.support(r)]
        joined = 1
        for r in involved:
            joined = B.apply("and", joined, r)
        max_support = max(max_support, len(B.support(joined)))
        residual = B.exists(joined, v)
        pending.append(residual)
        eliminations += 1
        max_support = max(max_support, len(B.support(residual)))
        if trace:
            trace_rows.append({"after": v, "live_nodes": B.live_nodes(pending), "operations": B.operations})
    final = 1
    for r in pending:
        final = B.apply("and", final, r)
    index_cardinality = len(B.nodes)  # inclui as duas leituras constantes: falso e verdadeiro
    conditional_edges = 2 * (len(B.nodes) - 2)  # cada nó não terminal é `if v then hi else lo`
    return {
        "identity_SAT": final == 1,
        "nodes_allocated": len(B.nodes) - 2,
        "operations": B.operations,
        "max_residual_support": max_support,
        "eliminations": eliminations,
        "runtime_s": time.perf_counter() - t0,
        "index_cardinality_D": index_cardinality,
        "conditional_matrix_edges": conditional_edges,
        "dense_matrix_cells_D_squared": index_cardinality ** 2,
        "index_reading": "cada nó = if variável then ramo alto else ramo baixo; os dois terminais são as leituras constantes",
        **({"trace": trace_rows} if trace else {}),
    }


def all_clauses(n: int, max_size: int) -> list[Clause]:
    out = [()]
    for k in range(1, max_size + 1):
        for vs in itertools.combinations(range(n), k):
            for signs in itertools.product((False, True), repeat=k):
                out.append(tuple(zip(vs, signs)))
    return sorted(set(out))


def exhaustive_small() -> dict:
    checked = 0
    failures = []
    for n in (2, 3):
        cs = all_clauses(n, 3)
        for size in range(3):
            for formula in itertools.combinations(cs, size):
                got = pi_symbolic(formula)["identity_SAT"]
                expected = brute_force_sat(formula)
                checked += 1
                if got != expected:
                    failures.append({"n": n, "formula": formula})
    return {"checked": checked, "failures": failures, "all_verified": not failures}


def wide_clause_control() -> list[dict]:
    rows = []
    for n in (1, 2, 4, 8, 12, 16, 20):
        phi = (tuple((v, True) for v in range(n)),)
        r = pi_symbolic(phi)
        assert r["identity_SAT"]
        rows.append({"n": n, "nodes": r["nodes_allocated"], "operations": r["operations"]})
    return rows


def pigeonhole(holes: int) -> CNF:
    pigeons = holes + 1
    var = lambda p, h: p * holes + h
    clauses = []
    for p in range(pigeons):
        clauses.append(tuple((var(p, h), True) for h in range(holes)))
    for h in range(holes):
        for p, q in itertools.combinations(range(pigeons), 2):
            clauses.append(((var(p, h), False), (var(q, h), False)))
    return tuple(clauses)


def adversarial_controls() -> list[dict]:
    rows = []
    for holes in (2, 3, 4):
        phi = pigeonhole(holes)
        r = pi_symbolic(phi)
        assert not r["identity_SAT"]
        assert not brute_force_sat(phi)
        rows.append({"holes": holes, "variables": holes * (holes + 1), "clauses": len(phi), **r})
    return rows


def random_frozen() -> list[dict]:
    rng = random.Random(417)
    rows = []
    for n in range(3, 12):
        m = round(4.26 * n)
        runs = []
        for _ in range(12):
            clauses = []
            for _ in range(m):
                vs = sorted(rng.sample(range(n), 3))
                clauses.append(tuple((v, bool(rng.getrandbits(1))) for v in vs))
            phi = tuple(clauses)
            r = pi_symbolic(phi)
            assert r["identity_SAT"] == brute_force_sat(phi)
            runs.append(r)
        rows.append({
            "n": n,
            "m": m,
            "max_nodes": max(r["nodes_allocated"] for r in runs),
            "max_support": max(r["max_residual_support"] for r in runs),
            "operations_total": sum(r["operations"] for r in runs),
            "all_correct": True,
        })
    return rows


def run() -> dict:
    exhaustive = exhaustive_small()
    wide = wide_clause_control()
    adversarial = adversarial_controls()
    random_rows = random_frozen()
    return {
        "schema": "TGL/v417/Pi-simbolico/v1",
        "exhaustive_small": exhaustive,
        "wide_clause_control": wide,
        "pigeonhole_UNSAT_control": adversarial,
        "random_3sat_frozen": random_rows,
        "all_verified": exhaustive["all_verified"],
        "scope": "Pi simbólico por BDD, correto nos testes; nenhuma prova de cota polinomial geral",
        "not_claimed": ["P=NP", "P!=NP", "BDDs polinomiais para toda CNF"],
    }


if __name__ == "__main__":
    result = run()
    print(json.dumps(result, ensure_ascii=False, indent=2))

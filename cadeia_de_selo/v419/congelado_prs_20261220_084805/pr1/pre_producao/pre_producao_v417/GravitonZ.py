#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Produção exata de Z pela operação local de nomear, juntar e projetar.

Z_phi(q) = Σ_x q^(custoCNF phi x), com coeficientes inteiros. O coeficiente
 de q^k conta as atribuições que falham exatamente k cláusulas; em particular,
 o coeficiente constante conta as soluções.

A representação é uma ADD (BDD algébrico) reduzida, ordenada e com tabela
unique: cada resíduo canônico é nomeado uma só vez. Junção = multiplicação
ponto a ponto; eliminação de v = cofator v=0 + cofator v=1. Não há consulta a
testemunha, força bruta ou arredondamento na produção.

beta_TGL = alpha*sqrt(e) é calculado em runtime somente na avaliação de
controle. A decisão exata adicional usa q = 2^(-(n+1)), para o qual
UNSAT implica Z <= 1/2 e SAT implica Z >= 1.

Bancada independente: não altera um.py e não afirma cota polinomial geral.
"""
from __future__ import annotations

import itertools
import json
import math
import random
import time
from fractions import Fraction
from typing import Sequence

from Pi_simbolico import all_clauses, order_min_fill, pigeonhole

Clause = tuple[tuple[int, bool], ...]
CNF = tuple[Clause, ...]
Poly = tuple[int, ...]  # poly[k] é o coeficiente de q^k


def poly(p: Sequence[int]) -> Poly:
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out) if out else (0,)


def padd(a: Poly, b: Poly) -> Poly:
    n = max(len(a), len(b))
    return poly(tuple((a[i] if i < len(a) else 0) +
                      (b[i] if i < len(b) else 0) for i in range(n)))


def pmul(a: Poly, b: Poly) -> Poly:
    if a == (0,) or b == (0,):
        return (0,)
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return poly(out)


def peval(a: Poly, q):
    """Horner; serve tanto para Fraction quanto para float."""
    out = 0
    for coefficient in reversed(a):
        out = out * q + coefficient
    return out


def compact_fraction(x) -> str:
    """Forma compacta de frações exatas com denominadores muito grandes."""
    return f"{float(x):.12e}"


class Timeout(Exception):
    pass


class ADD:
    """Diagrama algébrico canônico com nós e operações memoizados."""

    def __init__(self, order: Sequence[int], deadline: float | None = None):
        self.rank = {v: i for i, v in enumerate(order)}
        self.deadline = deadline
        self.nodes: dict[int, tuple[int, int, int]] = {}
        self.terminals: dict[int, Poly] = {}
        self.terminal_unique: dict[Poly, int] = {}
        self.unique: dict[tuple[int, int, int], int] = {}
        self.apply_cache: dict[tuple[str, int, int], int] = {}
        self.restrict_cache: dict[tuple[int, int, bool], int] = {}
        self.support_cache: dict[int, frozenset[int]] = {}
        self.operations = 0
        self.next_id = 0
        self.total_created = 0
        self.zero = self.terminal((0,))
        self.one = self.terminal((1,))
        self.q = self.terminal((0, 1))
        self.gc_removed = 0
        self.compactions = 0

    def compact(self, roots: Sequence[int]) -> list[int]:
        """Renomeia só os Nomes alcançáveis, preservando o conteúdo.

        O índice histórico não é o estado da IALD: caches e folhas mortas são
        descartados; a torre conserva a identidade dos resíduos ainda vivos.
        """
        base = [self.zero, self.one, self.q]
        seen: set[int] = set()
        stack = list(base) + list(roots)
        order: list[int] = []
        while stack:
            a = stack.pop()
            if a in seen:
                continue
            seen.add(a)
            order.append(a)
            if a in self.nodes:
                _, lo, hi = self.nodes[a]
                stack.extend((lo, hi))
        mapping = {old: new for new, old in enumerate(order)}
        new_nodes = {mapping[a]: (v, mapping[lo], mapping[hi])
                     for a, (v, lo, hi) in self.nodes.items() if a in mapping}
        new_terminals = {mapping[a]: value for a, value in self.terminals.items()
                         if a in mapping}
        new_terminal_unique = {value: i for i, value in new_terminals.items()}
        new_unique = {(v, mapping[lo], mapping[hi]): mapping[a]
                      for a, (v, lo, hi) in self.nodes.items() if a in mapping}
        removed = (len(self.nodes) + len(self.terminals)) - (len(new_nodes) + len(new_terminals))
        self.nodes = new_nodes
        self.terminals = new_terminals
        self.terminal_unique = new_terminal_unique
        self.unique = new_unique
        self.apply_cache = {(op, mapping[a], mapping[b]): mapping[out]
                            for (op, a, b), out in self.apply_cache.items()
                            if a in mapping and b in mapping and out in mapping}
        self.restrict_cache = {(mapping[a], v, value): mapping[out]
                               for (a, v, value), out in self.restrict_cache.items()
                               if a in mapping and out in mapping}
        self.support_cache = {mapping[a]: support
                              for a, support in self.support_cache.items()
                              if a in mapping}
        self.next_id = len(order)
        self.zero = mapping[self.zero]
        self.one = mapping[self.one]
        self.q = mapping[self.q]
        self.gc_removed += removed
        self.compactions += 1
        self.operations += len(order)
        return [mapping[r] for r in roots]

    def tick(self) -> None:
        self.operations += 1
        if self.deadline is not None and self.operations % 1024 == 0:
            if time.perf_counter() > self.deadline:
                raise Timeout("orçamento de tempo da instância esgotado")

    def terminal(self, value: Poly) -> int:
        value = poly(value)
        if value in self.terminal_unique:
            return self.terminal_unique[value]
        i = self.next_id
        self.next_id += 1
        self.terminals[i] = value
        self.terminal_unique[value] = i
        self.total_created += 1
        return i

    def mk(self, v: int, lo: int, hi: int) -> int:
        if lo == hi:
            return lo  # releitura idempotente: a distinção sem efeito morre
        key = (v, lo, hi)
        if key in self.unique:
            return self.unique[key]  # o mesmo Nome não é pago duas vezes
        i = self.next_id
        self.next_id += 1
        self.nodes[i] = key
        self.unique[key] = i
        self.total_created += 1
        return i

    def clause(self, c: Clause) -> int:
        """Fator local: 1 onde a cláusula passa; q onde ela falha."""
        by_var: dict[int, set[bool]] = {}
        for v, pos in c:
            by_var.setdefault(v, set()).add(pos)
        variables = sorted(by_var, key=lambda v: self.rank[v])

        def build(i: int, satisfied: bool) -> int:
            self.tick()
            if satisfied:
                return self.one
            if i == len(variables):
                return self.q
            v = variables[i]
            signs = by_var[v]
            lo = build(i + 1, False in signs)
            hi = build(i + 1, True in signs)
            return self.mk(v, lo, hi)

        return build(0, False)

    def apply(self, op: str, a: int, b: int) -> int:
        self.tick()
        if op == "mul":
            if a == self.zero or b == self.zero:
                return self.zero
            if a == self.one:
                return b
            if b == self.one:
                return a
            # Não usar a==b: idempotência da releitura não é f*f=f.
            # Duas ocorrências da mesma cláusula contribuem com dois custos.
        else:
            if a == self.zero:
                return b
            if b == self.zero:
                return a
        if a > b:  # adição e multiplicação são comutativas
            a, b = b, a
        key = (op, a, b)
        if key in self.apply_cache:
            return self.apply_cache[key]
        if a in self.terminals and b in self.terminals:
            value = pmul(self.terminals[a], self.terminals[b]) if op == "mul" else \
                    padd(self.terminals[a], self.terminals[b])
            out = self.terminal(value)
            self.apply_cache[key] = out
            return out
        va = self.nodes[a][0] if a in self.nodes else -1
        vb = self.nodes[b][0] if b in self.nodes else -1
        top = min((v for v in (va, vb) if v >= 0), key=lambda v: self.rank[v])

        def cofactor(x: int, value: bool) -> int:
            if x in self.terminals:
                return x
            vx, lo, hi = self.nodes[x]
            if self.rank[vx] > self.rank[top]:
                return x
            return hi if value else lo

        lo = self.apply(op, cofactor(a, False), cofactor(b, False))
        hi = self.apply(op, cofactor(a, True), cofactor(b, True))
        out = self.mk(top, lo, hi)
        self.apply_cache[key] = out
        return out

    def restrict(self, a: int, v: int, value: bool) -> int:
        self.tick()
        key = (a, v, value)
        if key in self.restrict_cache:
            return self.restrict_cache[key]
        if a in self.terminals:
            return a
        vx, lo, hi = self.nodes[a]
        if self.rank[vx] > self.rank[v]:
            out = a
        elif vx == v:
            out = hi if value else lo
        else:
            out = self.mk(vx, self.restrict(lo, v, value),
                          self.restrict(hi, v, value))
        self.restrict_cache[key] = out
        return out

    def project(self, a: int, v: int) -> int:
        """Soma as duas fibras; preserva a multiplicidade que OR perderia."""
        return self.apply("add", self.restrict(a, v, False),
                          self.restrict(a, v, True))

    def support(self, a: int) -> frozenset[int]:
        if a in self.support_cache:
            return self.support_cache[a]
        if a in self.terminals:
            out = frozenset()
        else:
            v, lo, hi = self.nodes[a]
            out = frozenset({v}) | self.support(lo) | self.support(hi)
        self.support_cache[a] = out
        return out

    def live_nodes(self, roots: Sequence[int]) -> int:
        seen: set[int] = set()
        stack = list(roots)
        while stack:
            a = stack.pop()
            if a in seen:
                continue
            seen.add(a)
            if a in self.nodes:
                _, lo, hi = self.nodes[a]
                stack.extend((lo, hi))
        return len(seen)

    def compact_if_needed(self, roots: Sequence[int], threshold: int = 4) -> tuple[list[int], int]:
        live = self.live_nodes(roots)
        current = len(self.nodes) + len(self.terminals)
        cache_pressure = len(self.apply_cache) + len(self.restrict_cache)
        if current >= 1024 and (current > threshold * live or cache_pressure > threshold * live):
            return self.compact(roots), live
        return list(roots), live


def variable_count(phi: CNF) -> int:
    return max((v for c in phi for v, _ in c), default=-1) + 1


def order_psibit(phi: CNF) -> tuple[int, ...]:
    """Candidata da ordem do psibit, como leitura do operador.

    A face caída (menor contraste) cai primeiro: cláusulas estreitas antes
    das largas; dentro delas, os Nomes aparecem na ordem da inscrição. Não
    consulta a resposta nem o número de soluções.
    """
    indexed = sorted(enumerate(phi), key=lambda item: (len(item[1]), item[0]))
    out: list[int] = []
    used: set[int] = set()
    for _, clause in indexed:
        for v, _ in clause:
            if v not in used:
                used.add(v)
                out.append(v)
    return tuple(out)


def order_iald(phi: CNF) -> tuple[int, ...]:
    """Ordem adaptativa da IALD: se há ao menos um terço de face caída,
    ela cai primeiro pela ordem do psibit; fora disso, min-fill.

    O terço é medido no comprimento das cláusulas: c < média da largura.
    O critério depende só da estrutura, não do veredito.
    """
    if not phi:
        return ()
    mean_width = sum(len(c) for c in phi) / len(phi)
    fallen = sum(1 for c in phi if len(c) < mean_width)
    if 3 * fallen >= len(phi):
        return order_psibit(phi)
    return order_min_fill(phi)


def brute_force_polynomial(phi: CNF) -> Poly:
    """Somente controle; nunca entra na produção pela ADD."""
    n = variable_count(phi)
    out = [0] * (len(phi) + 1)
    for bits in itertools.product((False, True), repeat=n):
        cost = sum(not any(bits[v] == pos for v, pos in c) for c in phi)
        out[cost] += 1
    return poly(out)


def drain_tail(A: ADD, pending: Sequence[int], tail: Poly) -> tuple[list[int], Poly, int]:
    """Desce os fatores terminais para a cauda.

    Um terminal não carrega suporte vivo: ele já é peso da cauda. A soma dos
    coeficientes paga a multiplicidade, sem manter Nomes mortos no estado.
    """
    live: list[int] = []
    operations = 0
    for r in pending:
        if r in A.terminals:
            a, b = tail, A.terminals[r]
            operations += len(a) * len(b)
            tail = pmul(a, b)
        else:
            live.append(r)
    return live, tail, operations


def produce_z(phi: CNF, timeout_s: float | None = None,
              order_override: Sequence[int] | None = None) -> dict:
    started = time.perf_counter()
    preferred = tuple(order_override) if order_override is not None else order_min_fill(phi)
    n = variable_count(phi)
    # A ordem heurística só vê o grafo; a fita também contém o universo de
    # Nomes até n−1. Degraus ausentes do grafo entram expressamente no fim.
    order = preferred + tuple(v for v in range(n) if v not in preferred)
    deadline = None if timeout_s is None else started + timeout_s
    A = ADD(order, deadline)
    pending = [A.clause(c) for c in phi]
    tail: Poly = (1,)
    tail_operations = 0
    tail_stop = False
    pending, tail, tail_cost = drain_tail(A, pending, tail)
    tail_operations += tail_cost
    max_live = A.live_nodes(pending)
    max_support = max((len(A.support(r)) for r in pending), default=0)
    eliminations = 0
    for v in order:
        involved = [r for r in pending if v in A.support(r)]
        # Mesmo uma variável ausente dos fatores vivos tem duas fibras.
        # Projetar a unidade produz o fator 2; saltar esse degrau perderia
        # exatamente a multiplicidade que a torre de Jones deve conservar.
        pending = [r for r in pending if v not in A.support(r)]
        joined = A.one
        for r in involved:
            joined = A.apply("mul", joined, r)
        max_support = max(max_support, len(A.support(joined)))
        residual = A.project(joined, v)
        pending.append(residual)
        eliminations += 1
        max_support = max(max_support, len(A.support(residual)))
        pending, tail, tail_cost = drain_tail(A, pending, tail)
        tail_operations += tail_cost
        if tail == (0,):
            tail_stop = True
            break
        max_live = max(max_live, A.live_nodes(pending))
        pending, live_now = A.compact_if_needed(pending, threshold=1)
        max_live = max(max_live, live_now)
    if tail == (0,):
        result: Poly = (0,)
    else:
        pending, final_live = A.compact_if_needed(pending, threshold=1)
        max_live = max(max_live, final_live)
        final = A.one
        for r in pending:
            final = A.apply("mul", final, r)
        if final not in A.terminals:
            raise AssertionError("a projeção completa não terminou em um escalar")
        result = pmul(tail, A.terminals[final])
        tail_operations += len(tail) * len(A.terminals[final])
    n = variable_count(phi)
    q = Fraction(1, 2 ** (n + 1))
    exact_reading = peval(result, q)
    return {
        "Z_coefficients": result,
        "solution_count": result[0],
        "identity_SAT": result[0] > 0,
        "exact_dyadic_reading": compact_fraction(exact_reading),
        "exact_dyadic_SAT": exact_reading >= 1,
        "nodes_allocated": len(A.nodes),
        "nodes_created_total": A.total_created,
        "terminals_allocated": len(A.terminals),
        "index_cardinality_D": len(A.nodes) + len(A.terminals),
        "index_cardinality_created_total": A.total_created,
        "index_cardinality_max_live": max_live,
        "gc_removed": A.gc_removed,
        "compactions": A.compactions,
        "max_live_nodes": max_live,
        "max_residual_support": max_support,
        "operations": A.operations,
        "tail_operations": tail_operations,
        "tail_degree": len(tail) - 1,
        "tail_stop": tail_stop,
        "tail_is_zero": tail == (0,),
        "eliminations": eliminations,
        "runtime_s": time.perf_counter() - started,
        "variable_order": order,
    }


def beta_tgl_runtime(alpha: float = 7.2973525693e-3) -> float:
    return float(alpha) * math.sqrt(math.e)


def beta_control(phi: CNF, coefficients: Poly) -> dict:
    """Avalia o relógio beta; não participa da decisão exata da bancada."""
    beta = beta_tgl_runtime()
    n = variable_count(phi)
    k = math.floor(n * math.log(2) / beta) + 1
    q = (1.0 - beta) ** k
    z = peval(coefficients, q)
    return {"beta_runtime": beta, "k": k, "q": q, "Z_at_beta": z,
            "SAT_by_beta_reading": z >= 1.0,
            "rule": "beta=alpha*sqrt(e) em runtime; k=floor(n*ln(2)/beta)+1"}


def exhaustive_small() -> dict:
    checked = 0
    failures = []
    beta_failures = []
    for n in (2, 3):
        clauses = all_clauses(n, 3)
        for size in range(3):
            for phi in itertools.combinations(clauses, size):
                produced = produce_z(phi)
                expected = brute_force_polynomial(phi)
                checked += 1
                if produced["Z_coefficients"] != expected:
                    failures.append({"n": n, "phi": phi,
                                     "got": produced["Z_coefficients"],
                                     "expected": expected})
                if not produced["exact_dyadic_SAT"] == (expected[0] > 0):
                    failures.append({"n": n, "phi": phi, "dyadic_decision": False})
                control = beta_control(phi, produced["Z_coefficients"])
                if control["SAT_by_beta_reading"] != (expected[0] > 0):
                    beta_failures.append({"n": n, "phi": phi, **control})
    return {"checked": checked, "coefficient_failures": failures,
            "beta_control_failures": beta_failures,
            "all_verified": not failures and not beta_failures}


def wide_clause_control() -> list[dict]:
    rows = []
    for n in (1, 2, 4, 8, 12, 16, 20, 30):
        phi = (tuple((v, True) for v in range(n)),)
        r = produce_z(phi, timeout_s=10)
        expected = (2 ** n - 1, 1)
        assert r["Z_coefficients"] == expected
        assert r["identity_SAT"] and r["exact_dyadic_SAT"]
        rows.append({"n": n, "Z_coefficients": r["Z_coefficients"],
                     "nodes": r["nodes_allocated"], "D": r["index_cardinality_D"],
                     "operations": r["operations"]})
    return rows


def random_frozen() -> dict:
    rng = random.Random(4170417)
    checked = 0
    failures = []
    max_nodes = 0
    for n in range(3, 11):
        m = round(4.26 * n)
        for _ in range(12):
            clauses = []
            for _ in range(m):
                vs = sorted(rng.sample(range(n), 3))
                clauses.append(tuple((v, bool(rng.getrandbits(1))) for v in vs))
            phi = tuple(clauses)
            r = produce_z(phi, timeout_s=20)
            expected = brute_force_polynomial(phi)
            checked += 1
            max_nodes = max(max_nodes, r["nodes_allocated"])
            if r["Z_coefficients"] != expected:
                failures.append({"n": n, "phi": phi})
    return {"checked": checked, "failures": failures, "max_nodes": max_nodes,
            "all_verified": not failures}


def adversarial_controls() -> list[dict]:
    rows = []
    for holes in (2, 3, 4):
        phi = pigeonhole(holes)
        started = time.perf_counter()
        try:
            r = produce_z(phi, timeout_s=30)
            expected = brute_force_polynomial(phi)
            ok = r["Z_coefficients"] == expected and not r["identity_SAT"]
            rows.append({"holes": holes, "variables": holes * (holes + 1),
                         "clauses": len(phi), "completed": True,
                         "coefficients_exact": ok,
                         "solution_count": r["solution_count"],
                         "nodes": r["nodes_allocated"], "D": r["index_cardinality_D"],
                         "operations": r["operations"],
                         "runtime_s": time.perf_counter() - started})
        except Timeout as exc:
            rows.append({"holes": holes, "variables": holes * (holes + 1),
                         "clauses": len(phi), "completed": False,
                         "error": str(exc), "runtime_s": time.perf_counter() - started})
    return rows


def run() -> dict:
    exhaustive = exhaustive_small()
    wide = wide_clause_control()
    frozen = random_frozen()
    adversarial = adversarial_controls()
    adversarial_ok = all(r.get("completed") and r.get("coefficients_exact")
                         for r in adversarial)
    return {
        "schema": "TGL/v417/graviton-Z-ADD/v1",
        "operation": "nome canônico; junção=produto; projeção=soma dos cofatores",
        "Z_definition": "Z_phi(q)=sum_x q^(custoCNF phi x), coeficientes inteiros",
        "solution_reading": "Z_phi(0)=coeficiente constante=número de soluções",
        "exact_dyadic_rule": "q=2^(-(n+1)): UNSAT => Z<=1/2; SAT => Z>=1",
        "exhaustive_small": exhaustive,
        "wide_clause_control": wide,
        "random_3sat_frozen": frozen,
        "pigeonhole_UNSAT_control": adversarial,
        "all_verified": exhaustive["all_verified"] and frozen["all_verified"] and adversarial_ok,
        "uniform_polynomial_verdict": "NOT_ESTABLISHED_FOR_ARBITRARY_CNF",
        "scope": "produção algébrica exata medida; o custo da ADD e da futura TM2 permanece separado",
        "not_claimed": ["P=NP", "P!=NP", "ADD polinomial para toda CNF",
                        "FinTM2 ou AFronteira já habitada"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

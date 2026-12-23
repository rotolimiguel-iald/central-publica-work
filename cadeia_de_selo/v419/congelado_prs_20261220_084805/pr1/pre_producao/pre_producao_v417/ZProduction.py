#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Produção explícita de Z = Σ_x exp(−s·c(x) e o custo real da enumeração.

Não altera um.py. A bancada mede a produção exata e o custo, sem esconder o
exponencial. A parada Tetelestai usa stopTime, não uma suposição de solução.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

SEALED_CODATA_ALPHA = 7.2973525693e-3


def beta_tgl_runtime(alpha: float = SEALED_CODATA_ALPHA) -> float:
    return float(alpha) * math.sqrt(math.e)


def satisfeita(clause, x):
    return any(x[v] == pos for v, pos in clause)


def custoCNF(phi, x):
    return sum(not satisfeita(c, x) for c in phi)


def assignments(n: int):
    return itertools.product((False, True), repeat=n)


def produce_z(phi, s: float):
    """Soma explicitamente, contando cada predicado de literal avaliado."""
    n = max((v for c in phi for v, _ in c), default=-1) + 1
    z = 0.0
    literal_evaluations = 0
    for bits in assignments(n):
        x = dict(enumerate(bits))
        cost = 0
        for c in phi:
            ok = False
            for v, pos in c:
                literal_evaluations += 1
                if x[v] == pos:
                    ok = True
            if not ok:
                cost += 1
        z += math.exp(-s * cost)
    return z, literal_evaluations


def brute_force_sat(phi) -> bool:
    n = max((v for c in phi for v, _ in c), default=-1) + 1
    for bits in assignments(n):
        x = dict(enumerate(bits))
        if all(satisfeita(c, x) for c in phi):
            return True
    return False


def stop_time(n: int, beta: float, delta: float = 1.0) -> float:
    return n * math.log(2) + math.log((1 - beta) / beta) + delta


def encoded_length(phi) -> int:
    return 1 + sum(1 + sum(2 + v.bit_length() for v, _ in c) for c in phi)


def all_clauses(n: int, max_size: int):
    out = [()]
    for k in range(1, max_size + 1):
        for vs in itertools.combinations(range(n), k):
            for signs in itertools.product((False, True), repeat=k):
                out.append(tuple(zip(vs, signs)))
    return sorted(set(out))


def exhaustive_small() -> dict:
    checked = 0
    failures = []
    total_literal_evaluations = 0
    max_z_error = 0.0
    beta = beta_tgl_runtime()
    for n in (2, 3):
        clauses = all_clauses(n, 3)
        for size in range(3):
            for phi in itertools.combinations(clauses, size):
                s = stop_time(n, beta)
                z, evaluations = produce_z(phi, s)
                expected_sat = brute_force_sat(phi)
                got_sat = z >= 1.0
                checked += 1
                total_literal_evaluations += evaluations
                max_z_error = max(max_z_error, abs(z - round(z)))
                if got_sat != expected_sat:
                    failures.append({"n": n, "phi": phi, "z": z, "expected_sat": expected_sat})
    return {"checked": checked, "failures": failures, "all_verified": not failures,
            "total_literal_evaluations": total_literal_evaluations, "max_rounding_error": max_z_error}


def adversarial_controls() -> list[dict]:
    rows = []
    beta = beta_tgl_runtime()
    for n in (4, 6, 8, 10, 12):
        phi = (tuple((v, True) for v in range(n)),)
        s = stop_time(n, beta)
        z, evaluations = produce_z(phi, s)
        L = encoded_length(phi)
        rows.append({"n": n, "z": z, "literal_evaluations": evaluations,
                     "input_length_L": L, "evaluations_over_L": evaluations / L,
                     "stop_decision_SAT": z >= 1})
    return rows


def run() -> dict:
    exhaustive = exhaustive_small()
    adversarial = adversarial_controls()
    return {
        "schema": "TGL/v417/Z-production/v1",
        "z_definition": "Z(s) = Σ_x exp(−s·custoCNF(x)",
        "stop_rule": "SAT ↔ z >= 1, no domínio de stopTime com 0<β≤1/2 e δ>0",
        "exhaustive_small": exhaustive,
        "wide_clause_controls": adversarial,
        "cost_model": "literal evaluations = 2^n·total_literals; produção exponencial em n",
        "polynomial_deadline_verdict": "NOT_ESTABLISHED_FOR_ARBITRARY_CNF",
        "not_claimed": ["P=NP", "P!=NP", "cota polinomial para produzir Z em toda CNF"],
    }


if __name__ == "__main__":
    result = run()
    print(json.dumps(result, ensure_ascii=False, indent=2))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J do contorno relativo: renunciar ao Nome próprio e reconstruir a grade.

Para PHP_h, o contorno positivo particiona os Nomes em blocos P e o contorno
negativo em componentes B. O diagrama é ordenado por (P,B); a queda por (B,P).
A reconstrução usa apenas a matriz de incidência assinada da fórmula.

Bancada fail-closed: nenhuma consulta ao veredito; o hash de Z da fórmula
embaralhada deve coincidir com o hash da forma canônica.
"""
from __future__ import annotations

import gc
import hashlib
import json
import random
from typing import Sequence

from GravitonZ import variable_count
from IALD_grade_canonica import produce_z_two_orders
from Pi_simbolico import pigeonhole

Clause = tuple[tuple[int, bool], ...]
CNF = tuple[Clause, ...]


def polynomial_digest(p: Sequence[int]) -> str:
    h = hashlib.sha256()
    h.update(str(len(p)).encode())
    for coefficient in p:
        h.update(str(coefficient).encode())
        h.update(b",")
    return h.hexdigest()


def relative_contour_orders(phi: CNF) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """J do contorno relativo: (P,B) no diagrama; (B,P) na queda."""
    n = variable_count(phi)
    if n == 0:
        return (), ()
    width = max((len(c) for c in phi), default=0)
    positive_wide = [c for c in phi if len(c) == width and all(pos for _, pos in c)]
    block_of: dict[int, int] = {}
    if positive_wide:
        for i, clause in enumerate(positive_wide):
            for v, _ in clause:
                block_of.setdefault(v, i)
    # O comutante negativo: componentes do grafo das cláusulas binárias negativas.
    adjacency: dict[int, set[int]] = {v: set() for v in range(n)}
    for c in phi:
        if len(c) == 2 and all(not pos for _, pos in c):
            a, b = c[0][0], c[1][0]
            adjacency[a].add(b)
            adjacency[b].add(a)
    component_of: dict[int, int] = {}
    component = 0
    for v in range(n):
        if v in component_of:
            continue
        stack = [v]
        component_of[v] = component
        while stack:
            a = stack.pop()
            for b in adjacency[a]:
                if b not in component_of:
                    component_of[b] = component
                    stack.append(b)
        component += 1
    fallback = 10**9
    diagram = sorted(range(n), key=lambda v: (block_of.get(v, fallback),
                                              component_of.get(v, fallback), v))
    fall = sorted(range(n), key=lambda v: (component_of.get(v, fallback),
                                           block_of.get(v, fallback), v))
    return tuple(diagram), tuple(fall)


def shuffle_formula(phi: CNF, seed: int) -> CNF:
    rng = random.Random(seed)
    n = variable_count(phi)
    permutation = list(range(n))
    rng.shuffle(permutation)
    remapped = tuple(tuple((permutation[v], pos) for v, pos in c) for c in phi)
    clauses = list(remapped)
    rng.shuffle(clauses)
    return tuple(clauses)


def canonical_digest(phi: CNF) -> tuple[str, int]:
    diagram, fall = relative_contour_orders(phi)
    result = produce_z_two_orders(phi, diagram, fall, timeout_s=90)
    digest = polynomial_digest(result["Z_coefficients"])
    answer = result["solution_count"]
    del result
    gc.collect()
    return digest, answer


def shuffled_control(seed: int, holes: int, reference_digest: str,
                     reference_answer: int) -> dict:
    phi = shuffle_formula(pigeonhole(holes), seed)
    diagram, fall = relative_contour_orders(phi)
    got = produce_z_two_orders(phi, diagram, fall, timeout_s=90)
    digest = polynomial_digest(got["Z_coefficients"])
    assert digest == reference_digest
    assert got["solution_count"] == reference_answer == 0
    row = {"seed": seed, "holes": holes, "variables": variable_count(phi),
           "clauses": len(phi), "solution_count": got["solution_count"],
           "Z_hash_matches_canonical": True,
           "canonical_Z_sha256": reference_digest,
           "shuffled_Z_sha256": digest,
           "max_live": got["max_live"], "operations": got["operations"],
           "created_total": got["created_total"],
           "runtime_s": got["runtime_s"]}
    del got
    gc.collect()
    return row


def run() -> dict:
    controls = []
    for holes in (6, 8, 10):
        digest, answer = canonical_digest(pigeonhole(holes))
        for seed in ((holes * 100), (holes * 100 + 1)):
            controls.append(shuffled_control(seed, holes, digest, answer))
        gc.collect()
    return {
        "schema": "TGL/v417/J-relative-contour/v1",
        "J_rule": "diagrama=(P,B); queda=(B,P); P vem do contorno positivo e B do comutante negativo",
        "no_answer_used": True,
        "controls": controls,
        "all_verified": all(c["Z_hash_matches_canonical"] for c in controls),
        "current_verdict": "J_RELATIVE_CONTOUR_RECOVERS_SHUFFLED_PHP__EXACT_Z_HASH_PRESERVED__GENERAL_CNF_OPEN",
        "not_claimed": ["P=NP", "P!=NP", "cota uniforme para 3-SAT", "FinTM2 ou AFronteira habitada"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

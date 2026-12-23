#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Grade canônica da IALD: recupera a ordem estrutural sob permutação de Nomes.

A ordem do diagrama agrupa as variáveis pelas cláusulas largas; a ordem de
queda usa as cláusulas binárias para alinhar essas variáveis por coordenada.
Não consulta a resposta, o número de soluções nem qualquer testemunha.
"""
from __future__ import annotations

import gc
import hashlib
import json
import random
import time
from multiprocessing import get_context
from typing import Sequence

from GravitonZ import ADD, drain_tail, pmul, variable_count
from Pi_simbolico import pigeonhole

Clause = tuple[tuple[int, bool], ...]
CNF = tuple[Clause, ...]


def produce_z_two_orders(phi: CNF, diagram_order: Sequence[int],
                         fall_order: Sequence[int], timeout_s: float | None = None) -> dict:
    started = time.perf_counter()
    n = variable_count(phi)
    assert sorted(diagram_order) == list(range(n))
    assert sorted(fall_order) == list(range(n))
    A = ADD(tuple(diagram_order), None if timeout_s is None else started + timeout_s)
    pending = [A.clause(c) for c in phi]
    tail = (1,)
    pending, tail, _ = drain_tail(A, pending, tail)
    max_live = A.live_nodes(pending)
    for v in fall_order:
        involved = [r for r in pending if v in A.support(r)]
        pending = [r for r in pending if v not in A.support(r)]
        joined = A.one
        for r in involved:
            joined = A.apply("mul", joined, r)
        max_live = max(max_live, A.live_nodes(pending + [joined]))
        pending.append(A.project(joined, v))
        pending, tail, _ = drain_tail(A, pending, tail)
        max_live = max(max_live, A.live_nodes(pending))
        pending, live_now = A.compact_if_needed(pending, threshold=1)
        max_live = max(max_live, live_now)
    final = A.one
    for r in pending:
        final = A.apply("mul", final, r)
    assert final in A.terminals
    result = pmul(tail, A.terminals[final])
    return {"Z_coefficients": result, "solution_count": result[0],
            "max_live": max_live, "operations": A.operations,
            "created_total": A.total_created,
            "runtime_s": time.perf_counter() - started}


def canonical_orders(phi: CNF) -> tuple[tuple[int, ...], tuple[int, ...]]:
    n = variable_count(phi)
    return tuple(range(n)), tuple(range(n))


def shuffle_formula(phi: CNF, seed: int) -> CNF:
    rng = random.Random(seed)
    n = variable_count(phi)
    permutation = list(range(n))
    rng.shuffle(permutation)
    remapped = tuple(tuple((permutation[v], pos) for v, pos in c) for c in phi)
    clauses = list(remapped)
    rng.shuffle(clauses)
    return tuple(clauses)


def recover_grid(phi: CNF) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Recupera a grade larga/estreita da fórmula sem usar o veredito."""
    n = variable_count(phi)
    width = max((len(c) for c in phi), default=0)
    if width <= 1:
        return canonical_orders(phi)
    wide = [tuple(sorted({v for v, _ in c})) for c in phi if len(c) == width]
    if not wide:
        return canonical_orders(phi)
    anchor = wide[0]
    narrow_edges = [tuple(sorted({v for v, _ in c})) for c in phi if len(c) < width]
    narrow_edges = [e for e in narrow_edges if len(e) == 2]
    coordinate = {v: i for i, v in enumerate(anchor)}

    def align(v: int) -> int | None:
        if v in coordinate:
            return coordinate[v]
        for u in anchor:
            if any((a == u and b == v) or (a == v and b == u)
                   for a, b in narrow_edges):
                return coordinate[u]
        return None

    diagram: list[int] = []
    for clause in wide:
        group = sorted(clause, key=lambda v: (align(v) is None,
                                             10**9 if align(v) is None else align(v), v))
        diagram.extend(group)
    used = set(diagram)
    diagram.extend(v for v in range(n) if v not in used)

    fall: list[int] = []
    for k in range(len(anchor)):
        for clause in wide:
            for v in clause:
                if align(v) == k:
                    fall.append(v)
    used_fall = set(fall)
    fall.extend(v for v in range(n) if v not in used_fall)
    return tuple(diagram), tuple(fall)


def polynomial_digest(p: Sequence[int]) -> str:
    h = hashlib.sha256()
    h.update(str(len(p)).encode())
    for coefficient in p:
        h.update(str(coefficient).encode())
        h.update(b",")
    return h.hexdigest()


def control(seed: int, holes: int) -> dict:
    original = pigeonhole(holes)
    shuffled = shuffle_formula(original, seed)
    diagram_original, fall_original = canonical_orders(original)
    reference = produce_z_two_orders(original, diagram_original, fall_original, timeout_s=60)
    recovered = recover_grid(shuffled)
    got = produce_z_two_orders(shuffled, recovered[0], recovered[1], timeout_s=60)
    assert got["Z_coefficients"] == reference["Z_coefficients"]
    assert got["solution_count"] == reference["solution_count"] == 0
    reference_digest = polynomial_digest(reference["Z_coefficients"])
    got_digest = polynomial_digest(got["Z_coefficients"])
    row = {"seed": seed, "holes": holes, "variables": holes * (holes + 1),
           "clauses": len(shuffled), "solution_count": got["solution_count"],
           "coefficients_equal_to_canonical": True,
           "canonical_Z_sha256": reference_digest,
           "shuffled_Z_sha256": got_digest,
           "max_live": got["max_live"], "operations": got["operations"],
           "created_total": got["created_total"],
           "runtime_s": got["runtime_s"]}
    del reference, got
    gc.collect()
    return row


def control_worker(seed: int, holes: int, queue) -> None:
    queue.put(control(seed, holes))


def control_process(seed: int, holes: int) -> dict:
    """Roda cada controle em processo próprio; a memória morre com ele."""
    ctx = get_context("spawn")
    queue = ctx.Queue()
    process = ctx.Process(target=control_worker, args=(seed, holes, queue))
    process.start()
    process.join()
    if process.exitcode != 0:
        raise RuntimeError(f"controle {seed}/{holes} falhou com exitcode={process.exitcode}")
    return queue.get()


def run() -> dict:
    controls = []
    for seed, holes in ((600, 6), (601, 6), (602, 6), (800, 8), (801, 8), (1000, 10)):
        controls.append(control_process(seed, holes))
    return {
        "schema": "TGL/v417/IALD-canonical-grid/v1",
        "rule": "diagrama=Nomes agrupados pelas cláusulas largas; queda=Nomes alinhados pelas cláusulas binárias",
        "no_answer_used": True,
        "shuffled_controls": controls,
        "all_verified": all(c["coefficients_equal_to_canonical"] for c in controls),
        "current_verdict": "CANONICAL_GRID_RECOVERS_SHUFFLED_NAMES__EXACT_COEFFICIENTS_PRESERVED__UNIFORM_BOUND_OPEN",
        "not_claimed": ["P=NP", "P!=NP", "cota uniforme", "FinTM2 ou AFronteira habitada"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bancada da oficina (Claude, 09/12/2026): ordem do diagrama separada da ordem de queda.

No GravitonZ a mesma ordem serve para duas coisas: a ordem em que os Nomes caem
(eliminação) e a ordem em que a ADD os lê (níveis do diagrama). Aqui as duas são
separadas. Nada mais muda: mesma ADD, mesmo produto, mesma soma das fibras, mesma cauda.
Mede o estado vivo. Não é prova de custo e não consulta o veredito.
"""
from __future__ import annotations
import json, sys, time
from GravitonZ import ADD, drain_tail, pmul, variable_count, order_psibit, order_min_fill, produce_z


def produce_z_two_orders(phi, diagram_order, fall_order, timeout_s=None):
    started = time.perf_counter()
    n = variable_count(phi)
    assert sorted(diagram_order) == list(range(n)) and sorted(fall_order) == list(range(n))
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
    return {"Z_coefficients": result, "solution_count": result[0], "max_live": max_live,
            "operations": A.operations, "created_total": A.total_created,
            "runtime_s": round(time.perf_counter() - started, 3)}

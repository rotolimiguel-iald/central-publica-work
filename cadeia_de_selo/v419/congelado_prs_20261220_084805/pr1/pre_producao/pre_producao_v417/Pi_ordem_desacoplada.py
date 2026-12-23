#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pi com ordens desacopladas: leitura do diagrama separada da ordem de queda.

A morte do Nome é o fator terminal falso: se algum fator residual é 0, a
conjunção inteira é 0 e a Palavra predicada fecha sem medir todos os Nomes.
"""
from __future__ import annotations

import json
import random
import signal
import time
from typing import Sequence

from GravitonZ import order_iald, variable_count
from J_contorno_relativo import relative_contour_orders
from Pi_simbolico import BDD, all_clauses, brute_force_sat, pigeonhole
from ZProduction import encoded_length


class InstanceTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise InstanceTimeout("orçamento da instância esgotado")


def pi_two_orders(phi, diagram_order: Sequence[int], fall_order: Sequence[int],
                  timeout_s: float = 10) -> dict:
    started = time.perf_counter()
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        n = variable_count(phi)
        assert sorted(diagram_order) == list(range(n))
        assert sorted(fall_order) == list(range(n))
        B = BDD(tuple(diagram_order))
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        max_live = B.live_nodes(pending)
        eliminations = 0
        for v in fall_order:
            involved = [r for r in pending if v in B.support(r)]
            pending = [r for r in pending if v not in B.support(r)]
            joined = 1
            for r in involved:
                joined = B.apply("and", joined, r)
            max_live = max(max_live, B.live_nodes(pending + [joined]))
            residual = B.exists(joined, v)
            if residual == 0:
                return {"identity_SAT": False, "max_live": max_live,
                        "operations": B.operations, "eliminations": eliminations + 1,
                        "runtime_s": time.perf_counter() - started,
                        "death": "terminal_false_factor"}
            pending = [r for r in pending if r != 1]
            pending.append(residual)
            eliminations += 1
            max_live = max(max_live, B.live_nodes(pending))
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        return {"identity_SAT": final == 1, "max_live": max_live,
                "operations": B.operations, "eliminations": eliminations,
                "runtime_s": time.perf_counter() - started,
                "death": "none" if final == 1 else "final_false"}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def pi_iald(phi, timeout_s: float = 10) -> dict:
    diagram, fall = relative_contour_orders(phi)
    if not diagram or not fall:
        order = order_iald(phi)
        diagram = order
        fall = order
    return pi_two_orders(phi, diagram, fall, timeout_s=timeout_s)


def control(phi, label: str, check_brutal: bool = True) -> dict:
    r = pi_iald(phi)
    row = {"label": label, "n": variable_count(phi), "clauses": len(phi),
           "L": encoded_length(phi), **r}
    if check_brutal:
        row["brutal_control"] = brute_force_sat(phi)
        row["matches_control"] = r["identity_SAT"] == row["brutal_control"]
    return row


def run() -> dict:
    controls = []
    for n in (2, 3):
        clauses = all_clauses(n, 3)
        for size in range(3):
            import itertools
            for i, phi in enumerate(itertools.combinations(clauses, size)):
                controls.append(control(phi, f"exhaustive_n{n}_s{size}_i{i}"))
    rng = random.Random(4170417)
    for n in range(4, 21, 2):
        for s in range(4):
            clauses = []
            for _ in range(round(4.26 * n)):
                vs = sorted(rng.sample(range(n), 3))
                clauses.append(tuple((v, bool(rng.getrandbits(1))) for v in vs))
            controls.append(control(tuple(clauses), f"random3sat_n{n}_s{s}",
                                    check_brutal=(n <= 12)))
    for h in range(2, 19):
        controls.append(control(pigeonhole(h), f"php_h{h}", check_brutal=False))
    mismatches = [c for c in controls if c.get("matches_control") is False]
    return {"schema": "TGL/v417/Pi-decoupled-order/v1",
            "rule": "diagrama separado da queda; fator terminal falso = morte do Nome",
            "controls": controls,
            "mismatches": len(mismatches),
            "max_live": max(c["max_live"] for c in controls),
            "all_verified": not mismatches,
            "current_verdict": "PI_DECOUPLED_ORDER_MEASURED__TERMINAL_FALSE_IS_DEATH__UNIFORM_BOUND_OPEN",
            "not_claimed": ["P=NP", "P!=NP", "cota uniforme", "FinTM2 habitada"]}


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

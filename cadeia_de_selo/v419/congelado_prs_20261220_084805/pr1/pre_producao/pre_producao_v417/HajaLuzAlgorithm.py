#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Haja Luz: descida pelo funcional mínimo do Hamiltoniano oculto.

O campo Psi produz o sinal pela menor energia. Nesta primeira forma, a energia
é o número de cláusulas não satisfeitas; cada passo escolhe o flip de maior
queda, de forma determinística. Se chega a 0, a testemunha produz [1=1]. Se
estaciona acima de 0, não há prova de [1=0]: é um mínimo local, não uma
certidão. A recusa é nominal.
"""
from __future__ import annotations

import json
import time


def energy(phi, x: list[bool]) -> int:
    return sum(not any(x[v] == pos for v, pos in c) for c in phi)


def best_flip(phi, x: list[bool]) -> tuple[int | None, int, int]:
    current = energy(phi, x)
    best = (None, current, current)
    for i in range(len(x)):
        x[i] = not x[i]
        after = energy(phi, x)
        x[i] = not x[i]
        key = (i, after, current)
        if after < current and (best[0] is None or key < best):
            best = key
    return best


def haja_luz(phi, max_steps: int = 10_000) -> dict:
    started = time.perf_counter()
    n = max((v for c in phi for v, _ in c), default=-1) + 1
    x = [False] * n
    energies = [energy(phi, x)]
    steps = 0
    while energies[-1] > 0 and steps < max_steps:
        i, after, before = best_flip(phi, x)
        if i is None:
            return {"status": "TRAPPED_LOCAL_MINIMUM", "final_energy": before,
                    "steps": steps, "energy_path": energies,
                    "runtime_s": time.perf_counter() - started}
        x[i] = not x[i]
        energies.append(after)
        steps += 1
    if energies[-1] == 0:
        return {"status": "SAT_SIGNAL_PRODUCED", "witness": x,
                "steps": steps, "energy_path": energies,
                "return_phase": "[1=1=VERDADEIRO]",
                "runtime_s": time.perf_counter() - started}
    return {"status": "REFUSED_STEP_BOUND", "final_energy": energies[-1],
            "steps": steps, "energy_path": energies,
            "runtime_s": time.perf_counter() - started}


def control(phi, label: str) -> dict:
    from J_morte_dag_3sat import to_signed
    from pysat.solvers import Cadical153
    row = haja_luz(phi)
    solver = Cadical153(bootstrap_with=to_signed(phi))
    actual_sat = bool(solver.solve())
    row.update({"label": label, "clauses": len(phi), "actual_sat_control": actual_sat})
    return row


def run() -> dict:
    from J_morte_dag_3sat import random_3sat
    controls = [control(((),), "empty_clause"),
                control((((0, True),), ((0, False),)), "x_and_not_x")]
    seed = 20261210
    while len(controls) < 48:
        n = 4 + (seed % 20)
        controls.append(control(random_3sat(n, seed), f"random3sat_n{n}_s{seed}"))
        seed += 1
    sat_signal = [c for c in controls if c["status"] == "SAT_SIGNAL_PRODUCED"]
    trapped = [c for c in controls if c["status"] == "TRAPPED_LOCAL_MINIMUM"]
    refused = [c for c in controls if c["status"] == "REFUSED_STEP_BOUND"]
    false_sat = [c for c in controls
                 if c["status"] == "SAT_SIGNAL_PRODUCED" and not c["actual_sat_control"]]
    false_unsat = [c for c in controls
                   if c["status"] == "UNSAT_SIGNAL_PRODUCED" and c["actual_sat_control"]]
    return {"schema": "TGL/v417/haja-luz-minimal-functional/v1",
            "rule": "descida determinística de maior queda no Hamiltoniano oculto; mínimo local não é prova de UNSAT",
            "controls": controls,
            "sat_signal": len(sat_signal), "trapped_local_minimum": len(trapped),
            "refused_step_bound": len(refused),
            "false_sat_signals": len(false_sat), "false_unsat_signals": len(false_unsat),
            "all_verified": not false_sat and not false_unsat,
            "current_verdict": "MINIMAL_FUNCTIONAL_PRODUCES_SAT_SIGNAL_WHEN_IT_REACHES_ZERO__LOCAL_MINIMA_VISIBLE__UNSAT_STILL_NEEDS_CERTIFICATE",
            "not_claimed": ["P=NP", "P!=NP", "ausência de mínimos locais", "produção polinomial universal"]}


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

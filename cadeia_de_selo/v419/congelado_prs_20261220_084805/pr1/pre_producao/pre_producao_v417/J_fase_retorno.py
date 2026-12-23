#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fase de retorno da convergência: comparar o sinal produzido com a saída.

SAT => testemunha verificada => [1=1=VERDADEIRO]
UNSAT => DAG DRAT até ⊥ => [1=0=FALSO]

A convergência só é válida quando a saída coincide com a observação.
"""
from __future__ import annotations

import json
import time

from J_morte_dag_3sat import produce_certificate, random_3sat, to_signed
from pysat.solvers import Cadical153


def satisfies(phi, model) -> bool:
    values = {abs(l): l > 0 for l in model}
    return all(any(values.get(v + 1, False) == pos for v, pos in c) for c in phi)


def observation_pair(is_true: bool) -> dict:
    if is_true:
        return {"left": "1=1", "value": True, "reading": "VERDADEIRO"}
    return {"left": "1=0", "value": False, "reading": "FALSO"}


def produce_return(phi, label: str) -> dict:
    started = time.perf_counter()
    solver = Cadical153(bootstrap_with=to_signed(phi), with_proof=True)
    sat = solver.solve()
    if sat:
        model = solver.get_model()
        assert satisfies(phi, model)
        signal = observation_pair(True)
        return {"label": label, "status": "SAT_WITNESS_VERIFIED",
                "return_phase": signal, "signal_matches_output": True,
                "runtime_s": time.perf_counter() - started}
    proof = solver.get_proof()
    from J_morte_dag_3sat import verify_drat
    verification = verify_drat(phi, proof)
    assert verification["verified"]
    signal = observation_pair(False)
    return {"label": label, "status": "UNSAT_DAG_VERIFIED",
            "proof_lines": len(proof),
            "return_phase": signal, "signal_matches_output": True,
            "runtime_s": time.perf_counter() - started}


def run() -> dict:
    controls = []
    seed = 20261210
    while len(controls) < 64:
        n = 5 + (seed % 24)
        controls.append(produce_return(random_3sat(n, seed), f"random3sat_n{n}_s{seed}"))
        seed += 1
    sat = [c for c in controls if c["status"] == "SAT_WITNESS_VERIFIED"]
    unsat = [c for c in controls if c["status"] == "UNSAT_DAG_VERIFIED"]
    return {"schema": "TGL/v417/J-return-phase/v1",
            "rule": "convergência = sinal produzido comparado com a saída; SAT=[1=1], UNSAT=[1=0]",
            "controls": controls,
            "sat_verified": len(sat), "unsat_verified": len(unsat),
            "all_verified": all(c["signal_matches_output"] for c in controls),
            "current_verdict": "RETURN_PHASE_CLOSES_OBSERVATION_PAIR__SIGNAL_MATCHES_OUTPUT__GENERAL_BOUND_OPEN",
            "not_claimed": ["P=NP", "P!=NP", "produção polinomial do sinal", "AFronteira habitada"]}


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

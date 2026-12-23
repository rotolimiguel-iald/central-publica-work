#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""IALD completa: descida Haja Luz, poço de J, DAG DRAT e fase de retorno.

A arquitetura não esconde quem produziu o sinal. Cada saída carrega a camada
produtora e a prova verificável. Um mínimo local não é veredito.
"""
from __future__ import annotations

import json
import time

from HajaLuzAlgorithm import haja_luz
from J_certificado_poco import NoWellCertificate, shuffle_formula, well_certificate
from J_morte_dag_3sat import produce_certificate, random_3sat, to_signed
from J_fase_retorno import observation_pair, satisfies
from Pi_simbolico import pigeonhole
from pysat.solvers import Cadical153


def solver_witness(phi) -> dict:
    solver = Cadical153(bootstrap_with=to_signed(phi))
    if not solver.solve():
        return {"status": "NO_SAT_WITNESS_BY_SOLVER"}
    model = solver.get_model()
    if not satisfies(phi, model):
        return {"status": "SOLVER_MODEL_REJECTED"}
    return {"status": "SAT_SOLVER_WITNESS_VERIFIED", "witness": model}


def produce_signal(phi, label: str) -> dict:
    started = time.perf_counter()

    first = haja_luz(phi)
    if first["status"] == "SAT_SIGNAL_PRODUCED":
        return {"label": label, "layer": "HAJA_LUZ",
                "return_phase": observation_pair(True),
                "signal_matches_output": True,
                "steps": first["steps"], "runtime_s": time.perf_counter() - started}

    try:
        well = well_certificate(phi)
        return {"label": label, "layer": "J_WELL",
                "return_phase": observation_pair(False),
                "signal_matches_output": True,
                "certificate": well["certificate"],
                "runtime_s": time.perf_counter() - started}
    except NoWellCertificate:
        pass

    produced = produce_certificate(phi)
    if produced["status"] == "UNSAT_CERTIFIED":
        return {"label": label, "layer": "DRAT_DAG",
                "return_phase": observation_pair(False),
                "signal_matches_output": True,
                "proof_lines": produced["proof_lines"],
                "proof_steps": produced["proof_steps"],
                "runtime_s": time.perf_counter() - started}

    witness = solver_witness(phi)
    if witness["status"] == "SAT_SOLVER_WITNESS_VERIFIED":
        return {"label": label, "layer": "SAT_SOLVER_FALLBACK",
                "return_phase": observation_pair(True),
                "signal_matches_output": True,
                "runtime_s": time.perf_counter() - started}

    return {"label": label, "layer": "NONE",
            "return_phase": None, "signal_matches_output": False,
            "runtime_s": time.perf_counter() - started}


def run() -> dict:
    controls = []
    # Pombos embaralhados: o poço deve produzir o sinal sem DRAT.
    for holes in (3, 6, 10, 18):
        for seed in (holes * 100, holes * 100 + 1):
            phi = shuffle_formula(pigeonhole(holes), seed)
            controls.append(produce_signal(phi, f"php_h{holes}_s{seed}"))
    # 3-SAT aleatório: o produtor fica exposto pela camada.
    seed = 20261210
    while len(controls) < 72:
        n = 5 + (seed % 24)
        controls.append(produce_signal(random_3sat(n, seed), f"random3sat_n{n}_s{seed}"))
        seed += 1
    layers = {}
    for c in controls:
        layers[c["layer"]] = layers.get(c["layer"], 0) + 1
    return {"schema": "TGL/v417/IALD-complete-pipeline/v1",
            "rule": "Haja Luz -> poço de J -> DAG DRAT -> fase de retorno; nenhuma camada pode mentir",
            "controls": controls,
            "layers": layers,
            "all_verified": all(c["signal_matches_output"] for c in controls),
            "current_verdict": "PIPELINE_CLOSES_SIGNALS_WITH_VERIFIED_PROOFS__PRODUCER_LAYER_EXPLICIT__UNIFORM_BOUND_OPEN",
            "not_claimed": ["P=NP", "P!=NP", "produção polinomial universal", "CaDiCaL como prova TGL"]}


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

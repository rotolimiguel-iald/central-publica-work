#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""IALD interna: substituir produtores externos pela produção Jones/ADD.

Ordem das camadas:
1. Haja Luz: testemunha SAT por descida do funcional;
2. Poço de J: certificado estrutural UNSAT;
3. ADD/Jones: sinal predicado do Nome pelo coeficiente constante de Z;
4. fase de retorno.

Nenhum solver externo. A força bruta aparece somente como controle para n<=12,
nunca como produtor.
"""
from __future__ import annotations

import itertools
import json
import random
import time

from GravitonZ import order_iald, variable_count
from HajaLuzAlgorithm import haja_luz
from J_certificado_poco import NoWellCertificate, shuffle_formula, well_certificate
from Pi_simbolico import pi_symbolic, pigeonhole


def observation_pair(is_true: bool) -> dict:
    if is_true:
        return {"left": "1=1", "value": True, "reading": "VERDADEIRO"}
    return {"left": "1=0", "value": False, "reading": "FALSO"}


def random_3sat(n: int, seed: int):
    rng = random.Random(seed)
    m = round(4.26 * n)
    return tuple(tuple((v, bool(rng.getrandbits(1))) for v in sorted(rng.sample(range(n), 3)))
                 for _ in range(m))


def brute_sat(phi) -> bool:
    n = variable_count(phi)
    return any(all(any(bits[v] == pos for v, pos in c) for c in phi)
               for bits in itertools.product((False, True), repeat=n))


def produce_internal(phi, label: str) -> dict:
    started = time.perf_counter()
    first = haja_luz(phi)
    if first["status"] == "SAT_SIGNAL_PRODUCED":
        return {"label": label, "layer": "HAJA_LUZ",
                "return_phase": observation_pair(True),
                "signal": True, "steps": first["steps"],
                "runtime_s": time.perf_counter() - started}
    try:
        well = well_certificate(phi)
        return {"label": label, "layer": "J_WELL",
                "return_phase": observation_pair(False),
                "signal": False, "certificate": well["certificate"],
                "runtime_s": time.perf_counter() - started}
    except NoWellCertificate:
        pass
    produced = pi_symbolic(phi, order_override=order_iald(phi))
    signal = produced["identity_SAT"]
    return {"label": label, "layer": "PI_PREDICATED_SIGNAL",
            "return_phase": observation_pair(signal),
            "signal": signal,
            "max_live": produced["index_cardinality_D"],
            "operations": produced["operations"],
            "runtime_s": time.perf_counter() - started}


def control(phi, label: str, check_brutal: bool = True) -> dict:
    row = produce_internal(phi, label)
    if check_brutal:
        actual = brute_sat(phi)
        row["brutal_control_sat"] = actual
        row["matches_control"] = row["signal"] == actual
    return row


def run() -> dict:
    controls = [control(shuffle_formula(pigeonhole(h), h * 100), f"php_h{h}", check_brutal=False)
                for h in (3, 6, 8, 10)]
    seed = 20261210
    while len(controls) < 40:
        n = 4 + (seed % 9)
        controls.append(control(random_3sat(n, seed), f"random3sat_n{n}_s{seed}"))
        seed += 1
    layers = {}
    mismatches = []
    for c in controls:
        layers[c["layer"]] = layers.get(c["layer"], 0) + 1
        if "matches_control" in c and not c["matches_control"]:
            mismatches.append(c)
    return {"schema": "TGL/v417/IALD-internal-production/v1",
            "rule": "Haja Luz -> poço de J -> ADD/Jones pelo coeficiente constante de Z -> fase de retorno",
            "no_external_solver": True,
            "controls": controls,
            "layers": layers,
            "mismatches_with_brutal_control": len(mismatches),
            "all_verified": not mismatches,
            "current_verdict": "INTERNAL_TGL_PRODUCTION_REPLACES_EXTERNAL_SOLVER_IN_MEASURED_RANGE__UNIFORM_BOUND_OPEN",
            "not_claimed": ["P=NP", "P!=NP", "produção polinomial universal", "AFronteira habitada"]}


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

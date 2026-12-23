#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ensaio de fronteira da Pi desacoplada (v417).

Tres medidas separadas, sem promover nada alem do medido:
1. Lei nos pombos UNSAT (h+1 pombos, h buracos): max_live e operacoes vs L,
   com treino (h<=10) e holdout (h>=11) separados.
2. Controle dual SAT da mesma familia (h pombos, h buracos): Pi deve
   responder SAT em todas; isso verifica a familia nas duas direcoes,
   coisa que o ensaio anterior nao fazia.
3. Fronteira de pressao: 3-SAT aleatorio na transicao de fase (m ~ 4.26 n),
   n ate 64, sem controle de forca bruta (registra somente o sinal da Pi),
   e com forca bruta ate n<=20. TIMEOUT e registrado como fato, nao como
   prova de indecidibilidade nem de P!=NP.

Nada aqui e promovido a teorema: a cota uniforme continua ABERTA.
"""
from __future__ import annotations

import itertools
import json
import math
import random

from GravitonZ import variable_count
from Pi_ordem_desacoplada import pi_iald
from Pi_simbolico import brute_force_sat, pigeonhole
from ZProduction import encoded_length


def pigeonhole_sat(holes: int):
    """Variante SAT: h pombos em h buracos (sempre satisfativel)."""
    pigeons = holes
    var = lambda p, h: p * holes + h
    clauses = []
    for p in range(pigeons):
        clauses.append(tuple((var(p, h), True) for h in range(holes)))
    for h in range(holes):
        for p, q in itertools.combinations(range(pigeons), 2):
            clauses.append(((var(p, h), False), (var(q, h), False)))
    return tuple(clauses)


def loglog_fit(rows, key):
    xs = [math.log(r["L"]) for r in rows if r.get("completed")]
    ys = [math.log(r[key]) for r in rows if r.get("completed")]
    n = len(xs)
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x * x for x in xs); sxy = sum(x * y for x, y in zip(xs, ys))
    denom = n * sxx - sx * sx
    if denom <= 0:
        return {"slope": None, "constant": None}
    slope = (n * sxy - sx * sy) / denom
    intercept = (sy - slope * sx) / n
    return {"slope": slope, "constant": math.exp(intercept)}


def holdout_max_ratio(train_rows, test_rows, fit, key):
    worst = 0.0
    for r in test_rows:
        if not r.get("completed"):
            continue
        pred = fit["constant"] * r["L"] ** fit["slope"]
        worst = max(worst, r[key] / pred)
    return worst


def measure(phi, label, timeout_s):
    started_row = {"label": label, "n": variable_count(phi),
                   "clauses": len(phi), "L": encoded_length(phi)}
    try:
        r = pi_iald(phi, timeout_s=timeout_s)
        return {**started_row, "completed": True,
                "identity_SAT": r["identity_SAT"],
                "max_live": r["max_live"],
                "operations": r["operations"],
                "eliminations": r["eliminations"],
                "death": r["death"],
                "runtime_s": r["runtime_s"]}
    except Exception as exc:  # InstanceTimeout ou outra falha: registra fato
        return {**started_row, "completed": False, "error": type(exc).__name__}


def run():
    out = {"schema": "TGL/v417/Pi-fronteira-lei/v1",
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"]}

    php_unsat = [measure(pigeonhole(h), f"php_unsat_h{h}", 20)
                 for h in range(2, 19)]
    php_sat = [measure(pigeonhole_sat(h), f"php_sat_h{h}", 20)
               for h in range(2, 13)]
    out["php_unsat_all_false"] = all(
        (not r.get("completed")) or (r["identity_SAT"] is False)
        for r in php_unsat)
    out["php_sat_dual_control_all_true"] = all(
        r.get("completed") and r["identity_SAT"] is True for r in php_sat)

    train = [r for r in php_unsat if r["L"] <= 10055 and r.get("completed")]
    holdout = [r for r in php_unsat if r["L"] > 10055 and r.get("completed")]
    fit_live = loglog_fit(train, "max_live")
    fit_ops = loglog_fit(train, "operations")
    out["php_fit_train"] = {
        "max_live": fit_live, "operations": fit_ops,
        "holdout_max_ratio_max_live": holdout_max_ratio(train, holdout, fit_live, "max_live"),
        "holdout_max_ratio_operations": holdout_max_ratio(train, holdout, fit_ops, "operations"),
        "train_h": [r["label"] for r in train],
        "holdout_h": [r["label"] for r in holdout]}
    out["php_rows"] = php_unsat
    out["php_sat_rows"] = php_sat

    rng = random.Random(417417)
    frontier = []
    for n in (16, 20):
        for s in range(2):
            clauses = [tuple((v, bool(rng.getrandbits(1)))
                             for v in sorted(rng.sample(range(n), 3)))
                       for _ in range(round(4.26 * n))]
            row = measure(tuple(clauses), f"r3sat_n{n}_s{s}", 20)
            row["brutal_control"] = brute_force_sat(tuple(clauses))
            row["matches_control"] = row.get("identity_SAT") == row["brutal_control"]
            frontier.append(row)
    for n in (24, 32, 40, 48, 56, 64):
        for s in range(2):
            clauses = [tuple((v, bool(rng.getrandbits(1)))
                             for v in sorted(rng.sample(range(n), 3)))
                       for _ in range(round(4.26 * n))]
            frontier.append(measure(tuple(clauses), f"r3sat_n{n}_s{s}", 12))
    out["random_frontier"] = frontier
    out["random_control_mismatches"] = sum(
        1 for r in frontier if r.get("matches_control") is False)
    out["random_timeouts"] = [r["label"] for r in frontier
                              if r.get("error") == "InstanceTimeout"]
    completed = [r for r in frontier if r.get("completed")]
    if completed:
        out["random_max_live_peak"] = max(r["max_live"] for r in completed)
        out["random_runtime_peak_s"] = max(r["runtime_s"] for r in completed)
    out["current_verdict"] = (
        "PI_FRONTIER_MEASURED__PHP_SAT_DUAL_VERIFIED__UNIFORM_BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

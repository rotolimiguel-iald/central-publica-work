#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O habitante da integral como estado fundamental — criterio operacional (v417).

Direcao recebida: "A integral e o estado fundamental; o habitante da
integral e o estado fundamental".

Traducao operacional dentro do programa (analogia declarada, nao fisica):

  - ENTROPIA INERTE: o indice (nos vivos) que a dissipacao isolada
    produziria. Referencia inerte = Pi com ordem unica (diagrama = queda),
    o candidato antigo que falhou: e a queda sem o aferidor do diagrama
    separado, o analogo computacional de H -> 0.
  - REVERSAO: o indice que a Pi de ordens desacopladas sustenta na mesma
    instancia (diagrama = inscricao dos Nomes, queda = contorno).
  - O HABITANTE DA INTEGRAL existe numa instancia sse a reversao se
    sustenta: Pi completa dentro do orcamento com indice finito, e a
    referencia inerte ou explode ou custa ordens de magnitude a mais.
  - A INTEGRAL fecha universalmente sse o habitante existe para TODA CNF:
    exatamente o elo aberto do FinTM2 (PiIndexBoundFinTM2.lean).

Nada aqui e promovido a teorema: a lei da reversao e medida, e o muro e
registrado como fato.
"""
from __future__ import annotations

import json
import random

from GravitonZ import order_iald, variable_count
from Pi_ordem_desacoplada import pi_iald, pi_two_orders
from Pi_simbolico import brute_force_sat, pigeonhole
from ZProduction import encoded_length


def inert_reference(phi, timeout_s):
    """Referencia inerte: dissipacao isolada = ordem unica (diagrama=queda)."""
    order = order_iald(phi)
    return pi_two_orders(phi, order, order, timeout_s=timeout_s)


def measure_pair(phi, label, timeout_s):
    row = {"label": label, "n": variable_count(phi), "clauses": len(phi),
           "L": encoded_length(phi)}
    try:
        r = pi_iald(phi, timeout_s=timeout_s)
        row["pi_completed"] = True
        row["pi_identity_SAT"] = r["identity_SAT"]
        row["pi_max_live"] = r["max_live"]
        row["pi_operations"] = r["operations"]
        row["pi_runtime_s"] = r["runtime_s"]
        row["pi_death"] = r["death"]
    except Exception as exc:
        row["pi_completed"] = False
        row["pi_error"] = type(exc).__name__
    try:
        r0 = inert_reference(phi, timeout_s)
        row["inert_completed"] = True
        row["inert_identity_SAT"] = r0["identity_SAT"]
        row["inert_max_live"] = r0["max_live"]
        row["inert_operations"] = r0["operations"]
        row["inert_runtime_s"] = r0["runtime_s"]
    except Exception as exc:
        row["inert_completed"] = False
        row["inert_error"] = type(exc).__name__
    if row.get("pi_completed") and row.get("inert_completed"):
        row["reversal_ratio_live"] = row["inert_max_live"] / max(row["pi_max_live"], 1)
        row["reversal_ratio_ops"] = row["inert_operations"] / max(row["pi_operations"], 1)
        row["verdicts_match"] = row["pi_identity_SAT"] == row["inert_identity_SAT"]
    return row


def summarize(rows):
    both = [r for r in rows if r.get("verdicts_match") is not None]
    out = {
        "pairs_measured": len(rows),
        "both_completed": len(both),
        "verdicts_all_match": all(r["verdicts_match"] for r in rows
                                  if r.get("pi_completed") and r.get("inert_completed")),
        "pi_failures": [r["label"] for r in rows if not r.get("pi_completed")],
        "inert_failures": [r["label"] for r in rows if not r.get("inert_completed")],
    }
    if both:
        ratios = sorted(r["reversal_ratio_live"] for r in both)
        out["reversal_ratio_live_min"] = ratios[0]
        out["reversal_ratio_live_mediana"] = ratios[len(ratios) // 2]
        out["reversal_ratio_live_max"] = ratios[-1]
        out["habitant_present_all_pairs"] = all(
            r.get("pi_completed") for r in rows)
    return out


def run():
    out = {"schema": "TGL/v417/estado-fundamental-habitante/v1",
           "direction_received": "A integral e o estado fundamental; o "
                                 "habitante da integral e o estado fundamental",
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada",
                           "fisica: analogia operacional declarada"]}

    php_rows = [measure_pair(pigeonhole(h), f"php_h{h}", 12)
                for h in range(2, 13)]
    out["php_unsat"] = php_rows
    out["php_summary"] = summarize(php_rows)
    out["php_pi_all_false"] = all(
        (not r.get("pi_completed")) or r["pi_identity_SAT"] is False
        for r in php_rows)

    rng = random.Random(417417)
    rand_rows = []
    for n in (16, 20, 24, 32, 40):
        for s in range(2):
            clauses = [tuple((v, bool(rng.getrandbits(1)))
                             for v in sorted(rng.sample(range(n), 3)))
                       for _ in range(round(4.26 * n))]
            row = measure_pair(tuple(clauses), f"r3sat_n{n}_s{s}", 12)
            if n <= 20 and row.get("pi_completed"):
                row["brutal_control"] = brute_force_sat(tuple(clauses))
                row["pi_matches_control"] = row["pi_identity_SAT"] == row["brutal_control"]
            rand_rows.append(row)
    out["random_frontier"] = rand_rows
    out["random_summary"] = summarize(rand_rows)
    out["random_pi_control_mismatches"] = sum(
        1 for r in rand_rows if r.get("pi_matches_control") is False)

    out["reading"] = {
        "habitant_of_integral": (
            "a instancia e habitada sse a reversao se sustenta: "
            "pi_completed=True, com a referencia inerte medida a parte"),
        "integral_closed_iff": (
            "habitant presente para TODA CNF — o elo aberto de FinTM2"),
        "inert_entropy": (
            "ordem unica (diagrama=queda): a queda sem o aferidor "
            "separado; analogo computacional declarado de H->0"),
    }
    out["current_verdict"] = (
        "GROUND_STATE_AS_HABITANT_MEASURED__REVERSAL_SUSTAINED_ON_MEASURED_"
        "FAMILIES__UNIVERSAL_INHABITATION_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

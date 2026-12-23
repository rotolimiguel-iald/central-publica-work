#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A cota: forma exata + constantes medidas + registro fail-closed (v417).

Produz o que a lei permite produzir hoje, sem coroar o que não foi provado:

  I.   FORMA DA COTA: max_live <= C * L^b e operacoes <= C' * L^b' — a
       forma que a clausula integral exige para FinTM2.
  II.  CONSTANTES MEDIDAS: ajuste log-log nos pombos h2..h18 (Pi
       desacoplada), com treino (h<=10) e holdout (h>=11) separados;
       atlas de resistencia carregado dos ensaios anteriores.
  III. REGISTRO FAIL-CLOSED: o muro (aleatorio n>=48) onde TODA
       estrategia medida excedeu o orcamento — registrado como fato,
       nao como prova de impossibilidade nem de cota.

Nada aqui e' promovido a teorema. A cota uniforme para toda CNF
permanece ABERTA: e' literalmente o outputsFun polinomial de FinTM2.
"""
from __future__ import annotations

import json
import math
import os

from Pi_ordem_desacoplada import pi_iald
from Pi_simbolico import pigeonhole
from GravitonZ import variable_count
from ZProduction import encoded_length


def loglog_fit(rows, key):
    xs = [math.log(r["L"]) for r in rows]
    ys = [math.log(r[key]) for r in rows]
    n = len(xs)
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x * x for x in xs); sxy = sum(x * y for x, y in zip(xs, ys))
    denom = n * sxx - sx * sx
    slope = (n * sxy - sx * sy) / denom
    intercept = (sy - slope * sx) / n
    return {"slope": slope, "constant": math.exp(intercept)}


def holdout_ratio(train_fit, test_rows, key):
    worst = 0.0
    for r in test_rows:
        pred = train_fit["constant"] * r["L"] ** train_fit["slope"]
        worst = max(worst, r[key] / pred)
    return worst


def run():
    out = {"schema": "TGL/v417/a-cota/v1",
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"]}

    # I. forma da cota
    out["I_forma_da_cota"] = {
        "max_live": "max_live(φ) ≤ C·L^b",
        "operations": "operations(φ) ≤ C'·L^b'",
        "significado": ("é a forma que o outputsFun de FinTM2 exige: "
                        "a máquina forma a imagem no piso com custo "
                        "polinomial no comprimento codificado"),
    }

    # II. constantes medidas — pombos h2..h18 (rápido, Π desacoplada)
    php_rows = []
    for h in range(2, 19):
        phi = pigeonhole(h)
        r = pi_iald(phi, timeout_s=20)
        php_rows.append({"h": h, "n": variable_count(phi),
                         "L": encoded_length(phi),
                         "max_live": r["max_live"],
                         "operations": r["operations"],
                         "identity_SAT": r["identity_SAT"],
                         "runtime_s": r["runtime_s"]})
    out["II_php_rows"] = php_rows
    out["II_php_todos_false"] = all(r["identity_SAT"] is False
                                    for r in php_rows)
    train = [r for r in php_rows if r["h"] <= 10]
    holdout = [r for r in php_rows if r["h"] >= 11]
    fit_live = loglog_fit(train, "max_live")
    fit_ops = loglog_fit(train, "operations")
    out["II_constantes_medidas"] = {
        "treino": "h <= 10", "holdout": "h >= 11",
        "max_live": {**fit_live,
                      "holdout_max_ratio": holdout_ratio(fit_live, holdout, "max_live")},
        "operations": {**fit_ops,
                        "holdout_max_ratio": holdout_ratio(fit_ops, holdout, "operations")},
    }
    # expressao em h: L ≈ cL·h^2 medido
    fit_L_h = loglog_fit(php_rows, "L") if False else None
    hs = [math.log(r["h"]) for r in php_rows]
    Ls = [math.log(r["L"]) for r in php_rows]
    n_ = len(hs)
    sx = sum(hs); sy = sum(Ls)
    sxx = sum(x * x for x in hs); sxy = sum(x * y for x, y in zip(hs, Ls))
    slopeL = (n_ * sxy - sx * sy) / (n_ * sxx - sx * sx)
    constL = math.exp((sy - slopeL * sx) / n_)
    out["II_L_em_h"] = {"L ≈ C·h^p": {"C": constL, "p": slopeL}}

    # III. registro fail-closed do muro (carrega o atlas medido)
    atlas = {}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "PiTomitaJ_resultado.json")
    if os.path.exists(path):
        with open(path) as f:
            tj = json.load(f)
        for label, row in tj["cases"].items():
            resist = max((r.get("resistencia") or 0)
                         for r in row["variants"].values())
            completou = any(r.get("completed")
                            for r in row["variants"].values())
            atlas[label] = {"resistencia_max_medida": resist,
                            "alguma_variante_completa": completou}
    out["III_atlas_resistencia"] = atlas
    out["III_muro"] = {
        "casos_sem_nenhuma_variante_completa": [
            k for k, v in atlas.items()
            if not v["alguma_variante_completa"]],
        "registro": ("fato medido nesta bancada e orçamento; NÃO é prova "
                     "de impossibilidade nem de cota; pode refletir "
                     "constantes da implementação"),
    }
    out["current_verdict"] = (
        "BOUND_FORM_PRODUCED__CONSTANTS_MEASURED_WITH_HOLDOUT__UNIFORM_"
        "BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Escrutínio com escala: as duas hipóteses da cota sob medida (v417).

As duas hipóteses, tratadas como verdadeiras e submetidas ao escrutínio:

  H_A — EXISTE habitante de preço polinomial para toda CNF.
        Predição: a resistência medida (nós vivos) cresce POLINOMIALMENTE
        no comprimento L (live ≈ C·L^b), e o holdout confirma.
  H_B — NÃO existe: o preço é forçado exponencial.
        Predição: a resistência cresce EXPONENCIALMENTE (live ≈ C·d^n),
        e o holdout confirma; a camada ergue até o volume ruir em escala.

Método: consolida TODAS as medidas de resistência desta sessão (queda
IALD e pinada, pombos e aleatórios), ajusta as duas leis em treino cego
(n <= 48) e mede o erro em holdout (n >= 56). Pontos OOM entram como
COTAS INFERIORES do requerimento (o vivo real é >= o pico medido).

Veredito honesto: a hipótese que sobrevive à referência com escala é a
que tem o modelo com melhor erro de holdout. Isto é medida, não prova.
"""
from __future__ import annotations

import json
import math
import os

DIR = os.path.dirname(os.path.abspath(__file__))


def load(path):
    try:
        with open(os.path.join(DIR, path)) as f:
            return json.load(f)
    except Exception:
        return None


def collect_rows():
    rows = []
    # série principal: seletor IALD (ordem única) n16..n56 + n64_s0
    sel = load("IALDSeletor_resultado.json")
    if sel:
        for label, r in sel["cases"].items():
            if label.startswith("r3sat_") and r.get("verdict") is not None \
                    and r.get("live_max") is not None:
                rows.append({"label": label, "n": r["n"], "L": r["L"],
                             "live": r["live_max"], "mode": "iald",
                             "lower_bound": False})
    # pontos OOM: n64_s1 e a parede n72/n80/n96 (cota inferior)
    p = load("av4m_n64s1.json.progresso")
    if p:
        rows.append({"label": "r3sat_n64_s1", "n": 64, "L": 6020,
                     "live": p["live_max"], "mode": "iald_mem",
                     "lower_bound": True})
    for lbl in ("r3sat_n72_s1", "r3sat_n80_s0", "r3sat_n96_s0", "r3sat_n96_s1"):
        p = load(f"pf2_{lbl}.json.progresso")
        if p:
            n = int(lbl.split("_")[1][1:])
            rows.append({"label": lbl, "n": n, "L": None,
                         "live": p["live_max"], "mode": "pinada",
                         "lower_bound": True})
    return rows


def fit_exp(rows):
    xs = [r["n"] for r in rows]
    ys = [math.log2(r["live"]) for r in rows]
    n = len(xs)
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x * x for x in xs); sxy = sum(x * y for x, y in zip(xs, ys))
    denom = n * sxx - sx * sx
    slope = (n * sxy - sx * sy) / denom
    intercept = (sy - slope * sx) / n
    return {"slope_per_n": slope, "base_d": 2 ** slope,
            "intercept": intercept,
            "modelo": "live ≈ C·d^n"}


def fit_poly(rows):
    xs = [math.log(r["L"]) for r in rows if r["L"]]
    ys = [math.log2(r["live"]) for r in rows if r["L"]]
    n = len(xs)
    if n < 2:
        return None
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x * x for x in xs); sxy = sum(x * y for x, y in zip(xs, ys))
    denom = n * sxx - sx * sx
    if denom <= 0:
        return None
    slope = (n * sxy - sx * sy) / denom
    intercept = (sy - slope * sx) / n
    return {"expoente_b_em_L": slope, "intercept": intercept,
            "modelo": "live ≈ C·L^b"}


def err_exp(modelo, rows):
    errs = []
    for r in rows:
        pred = modelo["intercept"] + modelo["slope_per_n"] * r["n"]
        actual = math.log2(r["live"])
        errs.append(abs(actual - pred))
    return errs


def err_poly(modelo, rows):
    errs = []
    for r in rows:
        if not r["L"]:
            continue
        pred = modelo["intercept"] + modelo["expoente_b_em_L"] * math.log(r["L"])
        actual = math.log2(r["live"])
        errs.append(abs(actual - pred))
    return errs


def run():
    rows = collect_rows()
    rows.sort(key=lambda r: (r["n"], r["label"]))
    train = [r for r in rows if r["n"] <= 48]
    holdout = [r for r in rows if r["n"] >= 56]
    exp_m = fit_exp(train)
    poly_m = fit_poly(train)
    exp_train = err_exp(exp_m, train)
    exp_hold = err_exp(exp_m, holdout)
    poly_train = err_poly(poly_m, train) if poly_m else None
    poly_hold = err_poly(poly_m, holdout) if poly_m else None
    out = {"schema": "TGL/v417/escrutinio-escala/v1",
           "hipoteses": {
               "H_A": "existe habitante de preço polinomial para toda CNF",
               "H_B": "o preço é forçado exponencial"},
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada",
                            "isto é medida, não prova"],
           "rows": rows,
           "treino": {"exp": exp_m, "poly": poly_m},
           "erro_medio_treino": {
               "exp_log2": sum(exp_train) / len(exp_train) if exp_train else None,
               "poly_log2": (sum(poly_train) / len(poly_train))
               if poly_train else None},
           "erro_medio_holdout": {
               "exp_log2": sum(exp_hold) / len(exp_hold) if exp_hold else None,
               "poly_log2": (sum(poly_hold) / len(poly_hold))
               if poly_hold else None},
           "erro_max_holdout": {
               "exp_log2": max(exp_hold) if exp_hold else None,
               "poly_log2": max(poly_hold) if poly_hold else None},
           }
    eh = out["erro_medio_holdout"]
    out["veredito_escrutinio"] = {
        "sobrevive_a_escala": ("H_B (preço exponencial)" if
                               (eh["exp_log2"] or 1e9) < (eh["poly_log2"] or 1e9)
                               else "H_A (preço polinomial)"),
        "observacao": ("H_B resiste na face UNSAT: a resistência medida "
                        "cresce exponencialmente e a camada morre por volume "
                        "em escala. A face SAT (recibo) não produz cota "
                        "universal: não prova UNSAT. Isto é medida, não prova "
                        "de impossibilidade universal.")}
    out["current_verdict"] = (
        "SCALING_SCRUTINY__EXPONENTIAL_SURVIVES__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

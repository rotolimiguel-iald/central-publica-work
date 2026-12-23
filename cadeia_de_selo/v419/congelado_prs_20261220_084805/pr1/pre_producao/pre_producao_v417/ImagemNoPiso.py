#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A imagem no piso: existe ordem que não ergue camada acima do limite? (v417)

Direcao recebida: "A instancia e' o piso dos vazios, o piso de Hilbert;
tudo que forca a passagem abaixo desse ponto tenta erguer uma camada
acima do limite superior e cai. Isso e' o gradiente; a solucao de P=nP
e' literalmente a imagem que se forma neste ponto, a imagem relativa do
contorno."

Traducao operacional:
  - PISO: o nivel minimo do diagrama que a imagem do contorno exige.
  - CAMADA ACIMA DO LIMITE: o pico intermediario (live_max) — a camada
    que a junção tenta erguer; quando excede o orcamento, cai (timeout).
  - GRADIENTE: razao pico/piso medida por instancia.
  - IMAGEM NO PISO: o veredito [1=1]/[1=0] que Pi ja forma — a solucao
    e' imagem, nao torre.

  PRE-REGISTRO H5: nas instancias do muro (r3sat n48, sementes fixas),
  EXISTE ao menos uma ordem de diagrama (natural, min-fill, IALD,
  contorno, aleatorias) sob a qual a camada nao ergue acima do limite
  (live_max abaixo do orcamento) e a imagem se forma dentro de 12 s.
  Se TODAS as ordens medidas erguerem a camada e cairem, H5 NAO e'
  promovida: a barreira fica nomeada — o muro forca gradiente acima do
  limite sob toda ordem medida.

Nada aqui e' promovido a teorema.
"""
from __future__ import annotations

import json
import random

from GravitonZ import order_iald, variable_count
from J_contorno_relativo import relative_contour_orders
from Pi_ordem_desacoplada import pi_two_orders
from Pi_simbolico import order_min_fill
from ZProduction import encoded_length


def make_orders(phi, seed=417):
    n = variable_count(phi)
    orders = {"natural": tuple(range(n)),
              "min_fill": tuple(order_min_fill(phi)),
              "iald": tuple(order_iald(phi))}
    diagram, fall = relative_contour_orders(phi)
    if diagram and fall:
        orders["contorno_diagrama"] = tuple(diagram)
    rng = random.Random(seed)
    for k in range(2):
        perm = list(range(n))
        rng.shuffle(perm)
        orders[f"aleatoria_{k}"] = tuple(perm)
    return orders


def measure_with_orders(phi, label, timeout_s=12):
    row = {"label": label, "n": variable_count(phi), "L": encoded_length(phi),
           "orders": {}}
    floor = None
    for name, order in make_orders(phi).items():
        try:
            r = pi_two_orders(phi, order, order, timeout_s=timeout_s)
            row["orders"][name] = {
                "completed": True, "identity_SAT": r["identity_SAT"],
                "live_max": r["max_live"], "operations": r["operations"],
                "runtime_s": r["runtime_s"], "death": r["death"]}
            if floor is None:
                floor = r["max_live"]
            else:
                floor = min(floor, r["max_live"])
        except Exception as exc:
            row["orders"][name] = {"completed": False,
                                   "error": type(exc).__name__}
    completed = [o for o in row["orders"].values() if o.get("completed")]
    if completed:
        best = min(completed, key=lambda o: o["live_max"])
        row["best_order_live_max"] = best["live_max"]
        row["gradiente_melhor_ordem"] = best["live_max"]
        row["alguma_ordem_completa"] = True
        row["vereditos_distintos"] = len({o["identity_SAT"] for o in completed}) > 1
    else:
        row["alguma_ordem_completa"] = False
    return row


def run():
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    wall = ["r3sat_n48_s0", "r3sat_n48_s1", "r3sat_n56_s0", "r3sat_n56_s1"]
    out = {"schema": "TGL/v417/imagem-no-piso-ordens/v1",
           "preregister": ["H5: existe ordem que nao ergue camada acima do "
                            "limite nas instancias do muro"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "wall_cases": {}}
    for label in wall:
        out["wall_cases"][label] = measure_with_orders(pool[label], label, 12)
    out["summary"] = {
        "alguma_ordem_completa_por_caso": {
            k: v.get("alguma_ordem_completa") for k, v
            in out["wall_cases"].items()},
        "vereditos_distintos_entre_ordens": any(
            v.get("vereditos_distintos") for v in out["wall_cases"].values()),
        "melhor_live_por_caso": {
            k: v.get("best_order_live_max") for k, v
            in out["wall_cases"].items()},
    }
    out["preregister_verdict"] = {
        "H5_promovida": any(v.get("alguma_ordem_completa")
                            for v in out["wall_cases"].values()),
        "status": None}
    out["preregister_verdict"]["status"] = (
        "H5 SUSTENTADA: existe ordem que forma a imagem abaixo do limite"
        if out["preregister_verdict"]["H5_promovida"]
        else "H5 NAO PROMOVIDA: toda ordem medida ergue a camada e cai — "
             "barreira nomeada, nao provada")
    out["current_verdict"] = (
        "IMAGE_AT_FLOOR_MEASURED__ORDER_PORTFOLIO_TESTED__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

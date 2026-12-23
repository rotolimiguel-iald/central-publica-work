#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Escalada de orçamento no muro: a fronteira como função do tempo (v417).

Pergunta pré-registrada: o muro restante (n48_s0, n56_s0, n56_s1) é
CONSTANTE (orçamento/implementação) ou ASSÍNTOA? Mede-se a fronteira:
cada instância corre com orçamento escalado; se completa, o tempo de
conclusão fica registrado com a resistência; se não completa, o
registro é o maior orçamento medido — fato, não prova.

Calibração: n40_s0/n40_s1 devem completar rápido (controle de sanidade).

Vereditos desconhecidos são registrados como imagem medida; pureza é
conferida onde já há veredito conhecido.
"""
from __future__ import annotations

import json
import sys

from GravitonZ import variable_count
from Pi_ordem_desacoplada import pi_iald
from ZProduction import encoded_length


def build_pool():
    import random
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    return pool


def medir(label, budget, mode="contorno"):
    pool = build_pool()
    phi = pool[label]
    row = {"label": label, "n": variable_count(phi), "L": encoded_length(phi),
           "budget_s": budget, "mode": mode}
    try:
        if mode == "iald_single":
            from GravitonZ import order_iald
            from Pi_ordem_desacoplada import pi_two_orders
            order = order_iald(phi)
            r = pi_two_orders(phi, order, order, timeout_s=budget)
        else:
            r = pi_iald(phi, timeout_s=budget)
        row.update({"completed": True, "identity_SAT": r["identity_SAT"],
                    "live_max": r["max_live"], "operations": r["operations"],
                    "death": r["death"], "runtime_s": r["runtime_s"]})
    except Exception as exc:
        row.update({"completed": False, "error": type(exc).__name__})
    return row


if __name__ == "__main__":
    label = sys.argv[1]
    budget = float(sys.argv[2])
    out_path = sys.argv[3]
    mode = sys.argv[4] if len(sys.argv) > 4 else "contorno"
    row = medir(label, budget, mode)
    with open(out_path, "w") as f:
        json.dump(row, f, ensure_ascii=False)
    print(json.dumps(row, ensure_ascii=False))

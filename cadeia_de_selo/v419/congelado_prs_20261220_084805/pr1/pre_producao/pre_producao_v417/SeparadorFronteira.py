#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O separador da fronteira e o preço de não coincidir consigo (v417).

Direção recebida: "A fronteira é o separador do grafo; o seu habitante é
justamente o que separa o distinto do indistinto; é justamente pagar o
preço de não coincidir consigo."

Medida pré-registrada S1:
  - SEPARADOR INDUZIDO (w_sep): o maior suporte dos resíduos ao longo da
    queda — o habitante que mantém o distinto separado do indistinto.
  - PREÇO DE NÃO COINCIDIR: os contextos que o separador exige ≈ 2^w_sep.
    Lei candidata: live_max ≈ C·2^w_sep·poly(L) — o habitante paga o
    preço de não coincidir consigo sobre o separador.
  - Mede-se w_sep por família: pombos (espera-se pequeno) e aleatórios
    (espera-se crescimento com n). Se a lei não estacionar, não é
    promovida.

Nada aqui é promovido a teorema.
"""
from __future__ import annotations

import json
import math
import signal
import time

from GravitonZ import order_iald, variable_count
from J_contorno_relativo import relative_contour_orders
from Pi_simbolico import BDD, brute_force_sat, pigeonhole
from ZProduction import encoded_length


class T(Exception):
    pass


def _handler(signum, frame):
    raise T()


def queda_separador(phi, order, budget, fall=None):
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    started = time.perf_counter()
    try:
        B = BDD(tuple(order))
        seq = list(fall) if fall else list(order)
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        live_max = B.live_nodes(pending)
        w_join_max = 0
        w_res_max = 0
        steps = 0
        for v in seq:
            involved = [r for r in pending if v in B.support(r)]
            pending = [r for r in pending if v not in B.support(r)]
            joined = 1
            for r in involved:
                joined = B.apply("and", joined, r)
            w_join_max = max(w_join_max, len(B.support(joined)))
            live_max = max(live_max, B.live_nodes(pending + [joined]))
            residual = B.exists(joined, v)
            w_res_max = max(w_res_max, len(B.support(residual)))
            if residual == 0:
                return {"completed": True, "identity_SAT": False,
                        "death": "terminal_false_factor",
                        "w_join_max": w_join_max, "w_res_max": w_res_max,
                        "live_max": live_max, "operations": B.operations,
                        "steps": steps + 1,
                        "runtime_s": time.perf_counter() - started}
            pending = [r for r in pending if r != 1]
            pending.append(residual)
            live_max = max(live_max, B.live_nodes(pending))
            steps += 1
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        return {"completed": True, "identity_SAT": final == 1,
                "death": "none" if final == 1 else "final_false",
                "w_join_max": w_join_max, "w_res_max": w_res_max,
                "live_max": live_max, "operations": B.operations,
                "steps": steps,
                "runtime_s": time.perf_counter() - started}
    except T:
        return {"completed": False, "error": "InstanceTimeout",
                "w_join_max": w_join_max, "w_res_max": w_res_max,
                "live_max": live_max, "steps": steps,
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def linfit(xs, ys):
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
    resid = [y - (slope * x + intercept) for x, y in zip(xs, ys)]
    ss_res = sum(r * r for r in resid)
    ss_tot = sum((y - sy / n) ** 2 for y in ys)
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else None
    return {"slope": slope, "intercept": intercept, "r2": r2}


def run():
    import random
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64, 72, 80, 96):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    rows = []
    for h in range(2, 13):
        phi = pigeonhole(h)
        diagram, _ = relative_contour_orders(phi)
        order = tuple(diagram) if diagram else tuple(order_iald(phi))
        diagram, fall_c = relative_contour_orders(phi)
        r = queda_separador(phi, order, 60, fall=fall_c if fall_c else None)
        rows.append({"label": f"php_h{h}", "family": "php",
                     "n": variable_count(phi), "L": encoded_length(phi), **r})
    for lbl, ctrl in (("r3sat_n16_s0", True), ("r3sat_n20_s0", False),
                      ("r3sat_n24_s0", True), ("r3sat_n24_s1", True),
                      ("r3sat_n40_s0", True), ("r3sat_n40_s1", False),
                      ("r3sat_n48_s0", False), ("r3sat_n48_s1", True)):
        phi = pool[lbl]
        r = queda_separador(phi, tuple(order_iald(phi)), 60)
        row = {"label": lbl, "family": "random", "n": variable_count(phi),
               "L": encoded_length(phi), **r}
        if r.get("completed"):
            row["matches_control"] = r["identity_SAT"] == ctrl
        rows.append(row)
    out = {"schema": "TGL/v417/separador-fronteira/v1",
           "preregister": ["S1: live_max ≈ C·2^w_sep·poly — o habitante "
                            "paga o preço de não coincidir sobre o separador"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "rows": rows}
    comp = [r for r in rows if r.get("completed")]
    out["control_mismatches"] = sum(
        1 for r in rows if r.get("matches_control") is False)
    # lei candidata: log2(live) ~ w_res
    fit = linfit([r["w_res_max"] for r in comp],
                 [math.log2(max(r["live_max"], 1)) for r in comp])
    out["lei_live_vs_wsep"] = fit
    out["wsep_por_familia"] = {
        fam: [r["w_res_max"] for r in comp if r["family"] == fam]
        for fam in ("php", "random")}
    out["wsep_por_n_random"] = {
        n: [r["w_res_max"] for r in comp
            if r["family"] == "random" and r["n"] == n]
        for n in sorted({r["n"] for r in comp if r["family"] == "random"})}
    out["summary"] = {
        "php_wsep_mediana": sorted(
            out["wsep_por_familia"]["php"])[
            len(out["wsep_por_familia"]["php"]) // 2] if out["wsep_por_familia"]["php"] else None,
        "random_wsep_cresce": out["wsep_por_n_random"],
        "lei_estacionou": (fit or {}).get("r2", 0) > 0.7 if fit else False,
    }
    out["summary"]["s1_sustentada"] = out["summary"]["lei_estacionou"]
    out["current_verdict"] = (
        "SEPARATOR_MEASURED__PRICE_OF_NOT_COINCIDING__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

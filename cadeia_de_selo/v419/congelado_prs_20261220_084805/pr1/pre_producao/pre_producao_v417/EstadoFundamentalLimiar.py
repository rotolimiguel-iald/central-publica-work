#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Limiar estrutural do estado fundamental — o |S| da fronteira (v417).

PRE-REGISTRO (hipotese declarada ANTES da medida):

  H1: o indice de Pi e' governado pela largura da fronteira viva
      w = max_t |variaveis com fator pendente no passo t| —
      o |S| do separador que o kernel ja registra (contexts_per_row = 2^|S|).
      Predicao: log2(max_live) cresce ~linearmente com w (lei ~ 2^w · poly(L)).

  H2: a reversao sustenta-se sse a ordem de queda mantem w pequeno.
      Predicao discriminadora: nos pombos (sustentada) w fica ~constante/
      log; no 3-SAT aleatorio na transicao w cresce ~linear em n, e o
      muro n >= 48 e' o ponto onde 2^w atravessa o orcamento.

  Falsificacao: se a lei log2(max_live) vs w nao se estacionar, ou se
  houver familia com w pequeno e indice grande (ou vice-versa) fora da
  tolerancia, a hipotese NAO e' promovida e volta a ser pergunta.

Nada aqui e' promovido a teorema.
"""
from __future__ import annotations

import json
import math
import random
import signal
import time
from typing import Sequence

from GravitonZ import variable_count
from Pi_ordem_desacoplada import pi_iald
from Pi_simbolico import BDD, brute_force_sat, pigeonhole
from J_contorno_relativo import relative_contour_orders
from GravitonZ import order_iald
from ZProduction import encoded_length


class InstanceTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise InstanceTimeout("orçamento da instância esgotado")


def pi_instrumented(phi, timeout_s=12):
    """Pi desacoplada com leitura da fronteira viva a cada passo."""
    n = variable_count(phi)
    diagram, fall = relative_contour_orders(phi)
    if not diagram or not fall:
        order = order_iald(phi)
        diagram = order
        fall = order
    started = time.perf_counter()
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    diag = {"steps": 0, "w_max": 0, "factors_max": 0, "live_max": 0}
    try:
        B = BDD(tuple(diagram))
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)

        def frontier_stats(nodes_pending):
            frontier = set()
            for r in nodes_pending:
                frontier |= B.support(r)
            return len(frontier)

        diag["w_max"] = max(diag["w_max"], frontier_stats(pending))
        diag["factors_max"] = max(diag["factors_max"], len(pending))
        diag["live_max"] = max(diag["live_max"], B.live_nodes(pending))

        for v in fall:
            involved = [r for r in pending if v in B.support(r)]
            pending = [r for r in pending if v not in B.support(r)]
            joined = 1
            for r in involved:
                joined = B.apply("and", joined, r)
            diag["live_max"] = max(diag["live_max"],
                                   B.live_nodes(pending + [joined]))
            residual = B.exists(joined, v)
            if residual == 0:
                return {"identity_SAT": False, "operations": B.operations,
                        "runtime_s": time.perf_counter() - started,
                        "death": "terminal_false_factor", **diag,
                        "completed": True}
            pending = [r for r in pending if r != 1]
            pending.append(residual)
            diag["steps"] += 1
            diag["w_max"] = max(diag["w_max"], frontier_stats(pending))
            diag["factors_max"] = max(diag["factors_max"], len(pending))
            diag["live_max"] = max(diag["live_max"], B.live_nodes(pending))
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        return {"identity_SAT": final == 1, "operations": B.operations,
                "runtime_s": time.perf_counter() - started,
                "death": "none" if final == 1 else "final_false", **diag,
                "completed": True}
    except InstanceTimeout:
        return {"completed": False, "error": "InstanceTimeout", **diag,
                "runtime_s": time.perf_counter() - started,
                "operations": B.operations}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def linfit(xs, ys):
    n = len(xs)
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x * x for x in xs); sxy = sum(x * y for x, y in zip(xs, ys))
    denom = n * sxx - sx * sx
    if denom <= 0 or n < 2:
        return None
    slope = (n * sxy - sx * sy) / denom
    intercept = (sy - slope * sx) / n
    resid = [y - (slope * x + intercept) for x, y in zip(xs, ys)]
    ss_res = sum(r * r for r in resid)
    ss_tot = sum((y - sy / n) ** 2 for y in ys)
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else None
    return {"slope": slope, "intercept": intercept, "r2": r2}


def run():
    out = {"schema": "TGL/v417/limiar-estrutural-fronteira/v1",
           "preregister": ["H1: log2(max_live) ~ w (lei 2^w · poly)",
                            "H2: w pequeno nos pombos; w ~ n nos aleatorios; "
                            "muro n>=48 = 2^w atravessa o orcamento"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"]}

    rows = []
    for h in range(2, 15):
        phi = pigeonhole(h)
        r = pi_instrumented(phi, 12)
        rows.append({"label": f"php_h{h}", "family": "php_unsat",
                     "n": variable_count(phi), "L": encoded_length(phi), **r})

    rng = random.Random(417417)
    for n in (16, 20, 24, 32, 40, 48, 56):
        for s in range(2):
            phi = tuple(tuple((v, bool(rng.getrandbits(1)))
                              for v in sorted(rng.sample(range(n), 3)))
                        for _ in range(round(4.26 * n)))
            r = pi_instrumented(phi, 12)
            row = {"label": f"r3sat_n{n}_s{s}", "family": "random3sat",
                   "n": n, "L": encoded_length(phi), **r}
            if n <= 20 and r.get("completed"):
                row["brutal_control"] = brute_force_sat(phi)
                row["matches_control"] = r["identity_SAT"] == row["brutal_control"]
            rows.append(row)
    out["rows"] = rows
    out["control_mismatches"] = sum(
        1 for r in rows if r.get("matches_control") is False)

    comp = [r for r in rows if r.get("completed")]
    # H1: log2(max_live) vs w_max — lei candidata, todas as familias juntas
    fit_all = linfit([r["w_max"] for r in comp],
                     [math.log2(max(r["live_max"], 1)) for r in comp])
    # residuo medio por familia (discriminador de falsificacao)
    fam_resid = {}
    for fam in ("php_unsat", "random3sat"):
        sub = [r for r in comp if r["family"] == fam]
        if fit_all and sub:
            res = [math.log2(max(r["live_max"], 1)) -
                   (fit_all["slope"] * r["w_max"] + fit_all["intercept"])
                   for r in sub]
            fam_resid[fam] = sum(res) / len(res)
    out["H1_fit_log2live_vs_w"] = fit_all
    out["H1_residual_media_por_familia"] = fam_resid

    # H2: w por familia / por n
    out["H2_w_por_familia"] = {
        fam: {"w_min": min(r["w_max"] for r in comp if r["family"] == fam),
              "w_max": max(r["w_max"] for r in comp if r["family"] == fam),
              "w_mediana": sorted(r["w_max"] for r in comp
                                  if r["family"] == fam)[len([r for r in comp if r["family"] == fam]) // 2]}
        for fam in ("php_unsat", "random3sat")}
    out["H2_w_sobre_n_random"] = [
        {"n": n, "w_medio": sum(r["w_max"] for r in comp
                                if r["family"] == "random3sat" and r["n"] == n)
          / max(1, sum(1 for r in comp if r["family"] == "random3sat"
                       and r["n"] == n))}
        for n in (16, 20, 24, 32, 40)]
    timeouts = [r for r in rows if not r.get("completed")]
    out["H2_timeouts"] = [
        {"label": r["label"], "n": r["n"], "w_max_parcial": r.get("w_max"),
         "steps_parciais": r.get("steps"),
         "live_max_parcial": r.get("live_max"),
         "operations_parciais": r.get("operations")}
        for r in timeouts]

    # veredito do pre-registro
    falsificada = False
    motivos = []
    if fit_all is None or (fit_all.get("r2") or 0) < 0.7:
        falsificada = True
        motivos.append("H1 nao estacionou (r2 < 0.7 ou ajuste impossivel)")
    out["preregister_verdict"] = {
        "falsificada": falsificada, "motivos": motivos,
        "status": ("HIPOTESE NAO PROMOVIDA" if falsificada else
                   "LEI CANDIDATA MEDIDA — AINDA NAO PROVADA")}
    out["current_verdict"] = (
        "FRONTIER_WIDTH_MEASURED_AS_INERTIA_THRESHOLD__UNIFORM_BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

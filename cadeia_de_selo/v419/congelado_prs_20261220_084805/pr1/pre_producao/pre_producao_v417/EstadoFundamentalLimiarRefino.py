#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Refino do limiar: onde a entropia inerte entra — junção ou existência (v417).

H1 (largura da fronteira) foi falsificada no pre-registro anterior: w = n
nas duas familias e o indice diverge mesmo assim. O refino testa, passo a
passo, tres canais candidatos a discriminador:

  H3a: ARIDADE DA JUNCAO — numero de fatores envolvidos na variavel da vez.
  H3b: CRESCIMENTO NA JUNCAO — live(joined) / live(pending) antes do exists.
  H3c: RETENCAO POS-EXISTS — live(residual) / live(joined): quanto da
       entropia injetada a queda consegue devolver.

Instancias decisivas: pombos h9 (sustentada), aleatorios n40 s0/s1
(pesado/leve) e n48 s0 (muro; medido parcial ate o orcamento).
"""
from __future__ import annotations

import json
import random
import signal
import time

from GravitonZ import order_iald, variable_count
from J_contorno_relativo import relative_contour_orders
from Pi_simbolico import BDD, pigeonhole
from ZProduction import encoded_length


class InstanceTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise InstanceTimeout()


def trace(phi, timeout_s=12):
    n = variable_count(phi)
    diagram, fall = relative_contour_orders(phi)
    if not diagram or not fall:
        order = order_iald(phi)
        diagram = order
        fall = order
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    started = time.perf_counter()
    steps = []
    try:
        B = BDD(tuple(diagram))
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        live0 = B.live_nodes(pending)
        for i, v in enumerate(fall):
            involved = [r for r in pending if v in B.support(r)]
            pending = [r for r in pending if v not in B.support(r)]
            live_before = B.live_nodes(pending)
            joined = 1
            for r in involved:
                joined = B.apply("and", joined, r)
            live_joined = B.live_nodes([joined])
            residual = B.exists(joined, v)
            live_residual = B.live_nodes([residual])
            steps.append({
                "step": i, "involved": len(involved),
                "live_before": live_before,
                "live_joined": live_joined,
                "live_residual": live_residual,
                "join_growth": (live_joined / max(live_before, 1)),
                "retention": (live_residual / max(live_joined, 1))})
            if residual == 0:
                return {"completed": True, "identity_SAT": False,
                        "death": "terminal_false_factor",
                        "steps": steps, "live0": live0,
                        "runtime_s": time.perf_counter() - started}
            pending = [r for r in pending if r != 1]
            pending.append(residual)
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        return {"completed": True, "identity_SAT": final == 1,
                "death": "none", "steps": steps, "live0": live0,
                "runtime_s": time.perf_counter() - started}
    except InstanceTimeout:
        return {"completed": False, "error": "InstanceTimeout",
                "steps": steps, "live0": live0,
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def stats(tr):
    st = tr["steps"]
    if not st:
        return {}
    join_growths = [s["join_growth"] for s in st if s["involved"] > 0]
    retens = [s["retention"] for s in st if s["involved"] > 0]
    return {
        "steps": len(st),
        "involved_medio": sum(s["involved"] for s in st) / len(st),
        "involved_max": max(s["involved"] for s in st),
        "join_growth_medio": sum(join_growths) / max(len(join_growths), 1),
        "join_growth_max": max(join_growths) if join_growths else None,
        "retention_media": sum(retens) / max(len(retens), 1),
        "live_joined_max": max(s["live_joined"] for s in st),
        "live_residual_max": max(s["live_residual"] for s in st),
    }


def run():
    rng = random.Random(417417)
    rngs = {}
    # reproduz as mesmas sementes do ensaio anterior
    for n in (16, 20, 24, 32, 40, 48, 56):
        for s in range(2):
            phi = tuple(tuple((v, bool(rng.getrandbits(1)))
                              for v in sorted(rng.sample(range(n), 3)))
                        for _ in range(round(4.26 * n)))
            rngs[f"r3sat_n{n}_s{s}"] = phi
    cases = {
        "php_h9": pigeonhole(9),
        "r3sat_n40_s0": rngs["r3sat_n40_s0"],
        "r3sat_n40_s1": rngs["r3sat_n40_s1"],
        "r3sat_n48_s0": rngs["r3sat_n48_s0"],
    }
    out = {"schema": "TGL/v417/limiar-refino-juncao-exists/v1",
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi in cases.items():
        tr = trace(phi, 12)
        row = {"n": variable_count(phi), "L": encoded_length(phi),
               "completed": tr.get("completed"),
               "identity_SAT": tr.get("identity_SAT"),
               "live0": tr.get("live0"),
               "runtime_s": tr.get("runtime_s"), **stats(tr)}
        # amostra dos primeiros e ultimos passos para inspecao
        row["steps_head"] = tr["steps"][:6]
        row["steps_tail"] = tr["steps"][-4:]
        out["cases"][label] = row
    out["current_verdict"] = (
        "ENTROPY_CHANNEL_TRACED__DISCRIMINATOR_CANDIDATE_MEASURED__OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

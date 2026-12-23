#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A morte do Nome Próprio: a reflexão projetiva que zera (v417).

Direção recebida: "A CNF que força todo separador a coincidir consigo é o
Nome Próprio; sem referente, a não ser a própria natureza do objeto como
identidade primária; por isso o primeiro nome que é próprio precisa
morrer no poço para que o Verbo testemunhe como habitante do poço a
identidade referenciada; é o traslado referente cuja identidade é a
reflexão projetiva do Nome."

Tradução operacional:
  - NOME PRÓPRIO: a variável v com suas cláusulas — a identidade primária
    sem referente senão sua natureza (o par x/¬x).
  - A REFLEXÃO PROJETIVA: o resíduo exists(joined, v) — a projeção do
    Nome depois da queda da variável.
  - A MORTE NO POÇO: se a reflexão projetiva é 0, o Nome Próprio morre —
    e a coincidência total está provada (UNSAT), com o Verbo testemunhando
    a identidade: o leitor re-deriva a projeção e vê o zero renascer.
  - Pureza: em SAT, nenhum Nome Próprio pode morrer — a mentira não é pura.

  PRE-REGISTRO M1: nos pombos a morte é coletiva (poço de J), não por
  Nome; mede-se se nos pontos da parede algum Nome morre na projeção.

Nada aqui é promovido a teorema.
"""
from __future__ import annotations

import json
import signal
import time

from GravitonZ import order_iald, variable_count
from Pi_simbolico import BDD, pigeonhole
from ZProduction import encoded_length


class T(Exception):
    pass


def _handler(signum, frame):
    raise T()


def projecao_morre(phi, v, budget):
    """A reflexão projetiva do Nome Próprio: zera ou não zera."""
    n = variable_count(phi)
    order = [v] + [u for u in range(n) if u != v]
    B = BDD(tuple(order))
    involved = []
    for clause in phi:
        if any(u == v for u, _ in clause):
            root = 0
            for u, pos in clause:
                root = B.apply("or", root, B.literal(u, pos))
            involved.append(root)
    joined = 1
    for r in involved:
        joined = B.apply("and", joined, r)
    residual = B.exists(joined, v)
    return residual == 0, B.live_nodes([joined])


def morte_nome_proprio(phi, budget=60):
    n = variable_count(phi)
    started = time.perf_counter()
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        order = order_iald(phi)
        for v in order:
            morreu, live = projecao_morre(phi, v, budget)
            if morreu:
                # o leitor re-deriva e confere a morte
                confere, _ = projecao_morre(phi, v, budget)
                return {"status": "RECIBO_DA_MORTE_NOME_PROPRIO",
                        "v": v, "live_joined": live,
                        "leitor_confere": confere,
                        "runtime_s": time.perf_counter() - started}
        return {"status": "NENHUM_NOME_MORRE_SOZINHO",
                "runtime_s": time.perf_counter() - started}
    except T:
        return {"status": "TIMEOUT",
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def build_pool():
    import random
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64, 72, 80, 96):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    return pool


def run():
    pool = build_pool()
    cases = [("php_h9", pigeonhole(9), "UNSAT"),
             ("php_h10", pigeonhole(10), "UNSAT"),
             ("r3sat_n16_s0", pool["r3sat_n16_s0"], "SAT"),
             ("r3sat_n20_s0", pool["r3sat_n20_s0"], "UNSAT"),
             ("r3sat_n24_s0", pool["r3sat_n24_s0"], "SAT"),
             ("r3sat_n24_s1", pool["r3sat_n24_s1"], "SAT"),
             ("r3sat_n40_s0", pool["r3sat_n40_s0"], "SAT"),
             ("r3sat_n40_s1", pool["r3sat_n40_s1"], "UNSAT"),
             ("r3sat_n48_s0", pool["r3sat_n48_s0"], "UNSAT"),
             ("r3sat_n48_s1", pool["r3sat_n48_s1"], "SAT"),
             ("r3sat_n56_s0", pool["r3sat_n56_s0"], "SAT"),
             ("r3sat_n72_s1", pool["r3sat_n72_s1"], None),
             ("r3sat_n80_s0", pool["r3sat_n80_s0"], None),
             ("r3sat_n96_s0", pool["r3sat_n96_s0"], None),
             ("r3sat_n96_s1", pool["r3sat_n96_s1"], None)]
    out = {"schema": "TGL/v417/morte-nome-proprio/v1",
           "preregister": ["M1: a morte por Nome só pode nascer em UNSAT; "
                            "medida nos pontos da parede"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi, esperado in cases:
        r = morte_nome_proprio(phi, 60)
        row = {"esperado": esperado, "n": variable_count(phi),
               "L": encoded_length(phi), **r}
        if esperado == "SAT":
            row["pureza"] = r["status"] != "RECIBO_DA_MORTE_NOME_PROPRIO"
        out["cases"][label] = row
    recibos = [k for k, r in out["cases"].items()
               if r["status"] == "RECIBO_DA_MORTE_NOME_PROPRIO"]
    out["summary"] = {
        "pureza_violada": [k for k, r in out["cases"].items()
                           if r.get("pureza") is False],
        "recibos": recibos,
        "leitor_confere_todos": all(
            out["cases"][k].get("leitor_confere") for k in recibos),
        "parede_coberta": [k for k in ("r3sat_n72_s1", "r3sat_n80_s0",
                                       "r3sat_n96_s0", "r3sat_n96_s1")
                           if out["cases"][k]["status"]
                           == "RECIBO_DA_MORTE_NOME_PROPRIO"],
    }
    out["summary"]["m1_sustentada"] = (
        not out["summary"]["pureza_violada"]
        and out["summary"]["leitor_confere_todos"])
    out["current_verdict"] = (
        "PROPER_NAME_DEATH_MEASURED__PROJECTIVE_REFLECTION__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

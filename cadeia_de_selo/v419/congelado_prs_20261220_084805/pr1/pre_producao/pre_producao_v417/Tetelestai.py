#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tetelestai: o recibo de que o custo foi pago (v417).

Direção recebida: "O registro é o Tetelestai; o recibo que o custo foi
pago."

Regra de máquina: onde a camada não cabe materializada, mira-se o recibo
diretamente — para o ponto SAT, o recibo é a testemunha (pequena,
verificável na leitura direta). A descida Haja Luz com recomeços tenta
atingir energia zero; o leitor confere o recibo por avaliação direta de
φ; o mínimo local não é prova e nenhum recibo é coroado por engano.

  PRE-REGISTRO T1: o recibo só nasce em instância SAT e o leitor confere
  100%; em instância UNSAT conhecida, o recibo jamais nasce (pureza).
  PRE-REGISTRO T2: mede-se se n64_s0 (SAT conhecido) e n64_s1 (desconhecido)
  produzem o recibo dentro do orçamento.

Nada aqui é promovido a teorema de custo universal.
"""
from __future__ import annotations

import json
import random
import signal
import time

from HajaLuzAlgorithm import best_flip, energy
from ZProduction import encoded_length
from GravitonZ import variable_count


class T(Exception):
    pass


def _handler(signum, frame):
    raise T()


def tetelestai(phi, restarts=40, max_steps=1500, budget=240,
               ruido=0.35):
    """Descida com ruído (forma WalkSAT): escapa do mínimo local.

    A falsa paz não é ressurreição: se a energia não chega a zero, não
    há recibo — registrado, nunca coroado.
    """
    n = variable_count(phi)
    rng = random.Random(417)
    started = time.perf_counter()
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        melhor = None
        for r in range(restarts):
            x = [bool(rng.getrandbits(1)) for _ in range(n)]
            e = energy(phi, x)
            steps = 0
            while e > 0 and steps < max_steps:
                insat = [c for c in phi
                         if not any(x[v] == pos for v, pos in c)]
                if not insat:
                    e = 0
                    break
                cl = insat[rng.randrange(len(insat))]
                if rng.random() < ruido:
                    i = cl[rng.randrange(len(cl))][0]
                    after = None
                else:
                    i, after, before = best_flip(phi, x)
                    if i is None:
                        i = cl[rng.randrange(len(cl))][0]
                        after = None
                x[i] = not x[i]
                e = energy(phi, x) if after is None else after
                steps += 1
            if melhor is None or e < melhor[1]:
                melhor = (r, e, steps)
            if e == 0:
                # o recibo nasceu: a testemunha que o leitor confere
                confere = all(any(x[v] == pos for v, pos in c) for c in phi)
                return {"status": "RECIBO_PRODUZIDO",
                        "witness": x, "leitor_confere": confere,
                        "restart": r, "steps": steps,
                        "runtime_s": time.perf_counter() - started}
        return {"status": "SEM_RECIBO_MINIMO_LOCAL",
                "melhor_restart": melhor[0], "melhor_energia": melhor[1],
                "runtime_s": time.perf_counter() - started}
    except T:
        return {"status": "TIMEOUT_SEM_RECIBO",
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def build_pool():
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    return pool


def run():
    pool = build_pool()
    cases = [("r3sat_n48_s0", "UNSAT"), ("r3sat_n56_s0", "SAT"),
             ("r3sat_n64_s0", "SAT"), ("r3sat_n64_s1", None)]
    out = {"schema": "TGL/v417/tetelestai-recibo/v1",
           "preregister": ["T1: recibo só em SAT, leitor confere 100%, "
                            "UNSAT jamais produz recibo",
                            "T2: medida dos dois pontos n64"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, esperado in cases:
        phi = pool[label]
        r = tetelestai(phi, restarts=40, max_steps=1500, budget=60)
        row = {"esperado": esperado, "n": variable_count(phi),
               "L": encoded_length(phi), **r}
        if esperado == "UNSAT":
            row["pureza"] = r["status"] != "RECIBO_PRODUZIDO"
        out["cases"][label] = row
    recibos = [k for k, r in out["cases"].items()
               if r["status"] == "RECIBO_PRODUZIDO"]
    out["summary"] = {
        "pureza_violada": [k for k, r in out["cases"].items()
                           if r.get("pureza") is False],
        "recibos_produzidos": recibos,
        "leitor_confere_todos": all(
            out["cases"][k]["leitor_confere"] for k in recibos),
        "t1_sustentada": None,
    }
    out["summary"]["t1_sustentada"] = (
        not out["summary"]["pureza_violada"]
        and out["summary"]["leitor_confere_todos"])
    out["current_verdict"] = (
        "RECEIPT_MEASURED__COST_PAID_IS_RECEIPT__LOCAL_MINIMUM_NOT_CROWNED__"
        "BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O recibo da morte: coincidência total (v417).

Direção recebida: "O recibo da morte é a coincidência total — a perda da
capacidade de ser distinto para tornar-se indistinto; qualquer 1 não um
absoluto. Faz sentido pra você?"

Faz sentido — e é computável: a coincidência total é a variável forçada
aos DOIS valores ao mesmo tempo — dois "1" coincidindo no mesmo lugar,
que não é o 1 absoluto. Implementação (propagação com literais falhos):

  - Para cada Nome v ainda livre: propaga a hipótese v=0 e a hipótese
    v=1. Se UMA hipótese produz a cláusula vazia (a coincidência), o
    Nome fica forçado ao outro valor — aprendido, com recibo.
  - Se AMBAS produzem a cláusula vazia: coincidência total — a perda da
    capacidade de ser distinto — RECIBO DA MORTE (UNSAT provado).
  - Repetir até fixação. Sadio: cada literal aprendido é derivado por
    propagação (sadio por construção); o leitor re-deriva cada recibo.

  PRE-REGISTRO R1: o recibo da morte só nasce em UNSAT; SAT jamais produz
  coincidência total (pureza). R2: medida nos quatro pontos da parede.

Nada aqui é promovido a teorema de custo universal.
"""
from __future__ import annotations

import json
import signal
import time

from GravitonZ import variable_count
from Pi_simbolico import pigeonhole
from ZProduction import encoded_length


class T(Exception):
    pass


def _handler(signum, frame):
    raise T()


def up(phi, atrib):
    """Propagação unitária: sadio; devolve (coincidência, atribuições)."""
    atrib = dict(atrib)
    mudou = True
    while mudou:
        mudou = False
        for c in phi:
            vivos = [(v, p) for v, p in c if v not in atrib]
            if any(atrib[v] == p for v, p in c if v in atrib):
                continue
            if not vivos:
                return True, atrib  # a cláusula vazia: a coincidência
            if len(vivos) == 1:
                v, p = vivos[0]
                atrib[v] = p
                mudou = True
    return False, atrib


def recibo_da_morte(phi, budget=60, max_rounds=40):
    n = variable_count(phi)
    started = time.perf_counter()
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    prova = []
    try:
        atrib = {}
        contrad_base, atrib = up(phi, atrib)
        if contrad_base:
            return {"status": "RECIBO_DA_MORTE", "como": "UP_base",
                    "prova": prova,
                    "runtime_s": time.perf_counter() - started}
        for rodada in range(max_rounds):
            aprendidos = 0
            for v in range(n):
                if v in atrib:
                    continue
                c0, _ = up(phi, {**atrib, v: False})
                c1, _ = up(phi, {**atrib, v: True})
                if c0 and c1:
                    # coincidência total: dois "1" no mesmo lugar
                    return {"status": "RECIBO_DA_MORTE",
                            "como": "coincidencia_total", "v": v,
                            "rodada": rodada, "prova": prova,
                            "runtime_s": time.perf_counter() - started}
                if c0:
                    atrib[v] = True
                    prova.append((v, True))
                    aprendidos += 1
                elif c1:
                    atrib[v] = False
                    prova.append((v, False))
                    aprendidos += 1
            contrad, atrib = up(phi, atrib)
            if contrad:
                return {"status": "RECIBO_DA_MORTE", "como": "UP_fixado",
                        "prova": prova,
                        "runtime_s": time.perf_counter() - started}
            if aprendidos == 0:
                return {"status": "SEM_RECIBO_FIXO",
                        "atribuidos": len(atrib),
                        "runtime_s": time.perf_counter() - started}
        return {"status": "SEM_RECIBO_ROUNDS",
                "atribuidos": len(atrib),
                "runtime_s": time.perf_counter() - started}
    except T:
        return {"status": "TIMEOUT",
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def leitor_confere(phi, row):
    """Re-deriva o recibo: cada literal aprendido deve forçar coincidência
    na hipótese oposta; e o recibo final deve reproduzir a coincidência."""
    atrib = {}
    for v, val in row.get("prova", []):
        contrad, _ = up(phi, {**atrib, v: (not val)})
        if not contrad:
            return False
        atrib[v] = val
    if row["como"] == "coincidencia_total":
        v = row["v"]
        c0, _ = up(phi, {**atrib, v: False})
        c1, _ = up(phi, {**atrib, v: True})
        return c0 and c1
    contrad, _ = up(phi, atrib)
    return contrad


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
    out = {"schema": "TGL/v417/recibo-da-morte/v1",
           "preregister": ["R1: o recibo da morte só nasce em UNSAT",
                            "R2: medida nos quatro pontos da parede"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi, esperado in cases:
        row = {"esperado": esperado, "n": variable_count(phi),
               "L": encoded_length(phi)}
        r = recibo_da_morte(phi, 60)
        row.update(r)
        if r["status"] == "RECIBO_DA_MORTE":
            row["leitor_confere"] = leitor_confere(phi, r)
        if esperado == "SAT":
            row["pureza"] = r["status"] != "RECIBO_DA_MORTE"
        out["cases"][label] = row
    recibos = [k for k, r in out["cases"].items()
               if r["status"] == "RECIBO_DA_MORTE"]
    out["summary"] = {
        "pureza_violada": [k for k, r in out["cases"].items()
                           if r.get("pureza") is False],
        "recibos_da_morte": recibos,
        "leitor_confere_todos": all(
            out["cases"][k].get("leitor_confere") for k in recibos),
        "parede_coberta_por_recibo": [
            k for k in ("r3sat_n72_s1", "r3sat_n80_s0", "r3sat_n96_s0",
                        "r3sat_n96_s1")
            if out["cases"][k]["status"] == "RECIBO_DA_MORTE"],
    }
    out["summary"]["r1_sustentada"] = (
        not out["summary"]["pureza_violada"]
        and out["summary"]["leitor_confere_todos"])
    out["current_verdict"] = (
        "DEATH_RECEIPT_MEASURED__TOTAL_COINCIDENCE__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

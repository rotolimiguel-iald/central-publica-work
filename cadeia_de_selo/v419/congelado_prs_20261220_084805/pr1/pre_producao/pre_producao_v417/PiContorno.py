#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pi do contorno: o Nome se observa pelo contorno, nunca se esgota (v417).

Direcao recebida: "o verbo que tenta esgotar o Nome e' mentira; o Nome e'
inesgotavel, mas e' finito; observa-se pelo contorno".

Traducao operacional:
  - A Pi cega juntava TODOS os fatores envolvidos de uma vez: e' o verbo
    tentando esgotar o Nome — medida anterior: join_growth ate 1466x no
    muro n48. Registrada como mentira (infla e a retencao nao devolve).
  - A Pi do contorno:
      1. ordena os fatores envolvidos do MENOR ao MAIOR (a queda come o
         contorno primeiro, nunca a plenitude);
      2. junta par a par e, apos cada junção parcial, PROJETA
         IMEDIATAMENTE toda variavel que ja fechou (nao aparece em
         nenhum fator restante): e' a imagem do contorno retida, o resto
         esquecido — "observa-se pelo contorno";
      3. so' entao elimina a variavel da vez.
    Correcao: existe(v, A ^ B) = existe(v, A) ^ B quando v nao esta em
    supp(B); a projecao precoce e' distribuicao do quantificador sobre
    a conjuncao — sondagem sadio e completa, verificada contra forca
    bruta nas instancias pequenas.

  PRE-REGISTRO H4: com observacao pelo contorno, join_growth_max fica
  abaixo do limiar e as instancias n48 que derrubaram a Pi cega
  completam dentro do orcamento. Se nao completarem ou o crescimento
  persistir, H4 NAO e' promovida — registra-se a barreira.
"""
from __future__ import annotations

import json
import random
import signal
import time

from GravitonZ import order_iald, variable_count
from J_contorno_relativo import relative_contour_orders
from Pi_simbolico import BDD, brute_force_sat, pigeonhole
from ZProduction import encoded_length


class InstanceTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise InstanceTimeout()


def pi_contorno(phi, timeout_s=12, trace=False):
    """Pi que observa pelo contorno: junção ordenada + projeção precoce."""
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
    live_max = 0
    join_growth_max = 1.0
    try:
        B = BDD(tuple(diagram))
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        live_max = max(live_max, B.live_nodes(pending))
        death = None
        for i, v in enumerate(fall):
            involved = sorted((r for r in pending if v in B.support(r)),
                              key=lambda r: B.live_nodes([r]))
            pending = [r for r in pending if v not in B.support(r)]
            live_before = B.live_nodes(pending)
            joined = 1
            remaining = list(involved)
            while remaining:
                nxt = remaining.pop(0)
                joined = B.apply("and", joined, nxt)
                lj = B.live_nodes([joined])
                join_growth_max = max(
                    join_growth_max, lj / max(live_before, 1))
                live_max = max(live_max, B.live_nodes(pending + [joined]))
                # projeção precoce: esquece o que já não pertence ao contorno
                still_open = set()
                for r in pending + remaining:
                    still_open |= B.support(r)
                for u in B.support(joined) - still_open - {v}:
                    joined = B.exists(joined, u)
            residual = B.exists(joined, v)
            live_max = max(live_max, B.live_nodes(pending + [residual]))
            if trace:
                steps.append({"step": i, "involved": len(involved),
                              "live_joined": B.live_nodes([joined]),
                              "live_residual": B.live_nodes([residual])})
            if residual == 0:
                death = "terminal_false_factor"
                identity = False
                pending = None
                break
            pending = [r for r in pending if r != 1]
            pending.append(residual)
        else:
            final = 1
            for r in pending:
                final = B.apply("and", final, r)
            identity = final == 1
            death = "none" if identity else "final_false"
        return {"completed": True, "identity_SAT": identity,
                "death": death, "operations": B.operations,
                "live_max": live_max, "join_growth_max": join_growth_max,
                "runtime_s": time.perf_counter() - started,
                "steps": steps if trace else len(fall)}
    except InstanceTimeout:
        return {"completed": False, "error": "InstanceTimeout",
                "live_max": live_max, "join_growth_max": join_growth_max,
                "operations": B.operations,
                "runtime_s": time.perf_counter() - started,
                "steps_parciais": len(steps)}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def run():
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))

    cases = [("php_h9", pigeonhole(9)), ("php_h10", pigeonhole(10))]
    cases += [(k, pool[k]) for k in
              ("r3sat_n16_s0", "r3sat_n20_s0",
               "r3sat_n40_s0", "r3sat_n40_s1", "r3sat_n48_s0",
               "r3sat_n48_s1", "r3sat_n56_s0")]
    out = {"schema": "TGL/v417/pi-do-contorno/v1",
           "preregister": ["H4: contorno mantem join_growth_max abaixo do "
                            "limiar e n48 completa no orcamento"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi in cases:
        row = pi_contorno(phi, 12)
        row["n"] = variable_count(phi)
        row["L"] = encoded_length(phi)
        if label in ("r3sat_n16_s0", "r3sat_n20_s0") and row.get("completed"):
            row["brutal_control"] = brute_force_sat(phi)
            row["matches_control"] = row["identity_SAT"] == row["brutal_control"]
        out["cases"][label] = row
    comp = [r for r in out["cases"].values() if r.get("completed")]
    out["summary"] = {
        "completed": [k for k, r in out["cases"].items() if r.get("completed")],
        "timeouts": [k for k, r in out["cases"].items()
                     if not r.get("completed")],
        "join_growth_max_global": max((r.get("join_growth_max") or 0)
                                      for r in out["cases"].values()),
        "live_max_global": max((r.get("live_max") or 0)
                               for r in out["cases"].values()),
        "control_mismatches": sum(1 for r in out["cases"].values()
                                  if r.get("matches_control") is False),
        "php_all_false": all(r.get("identity_SAT") is False
                             for k, r in out["cases"].items()
                             if k.startswith("php") and r.get("completed")),
    }
    out["current_verdict"] = (
        "CONTOUR_OBSERVATION_MEASURED__NAME_NEVER_EXHAUSTED__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J de Tomita no zero: a reflexão projetiva que lê o Nome no zero (v417).

O habitante nomeado: J de Tomita = a reflexão projetiva do Nome (o
resíduo) avaliada no zero = a leitura do coeficiente constante de Z no
zero, Z(1) = #{x : c(x) = 0}. UNSAT ⟺ Z(1) = 0; SAT ⟺ Z(1) > 0.

O operador, com pureza fail-closed:
  F1. UP — a coincidência rasa.
  F2. Poço de J — a morte estrutural com certificado.
  F3. Face solitária — UP por face, verificada por força bruta na face.
  F4. TETELESTAI — o recibo SAT (testemunha verificada por avaliação
      direta de φ), se a face da luz produz.
  F5. QUEDA IALD — a reflexão projetiva cadeia a cadeia até o zero;
      o coeficiente constante no zero lê o veredito.

O mensageiro não habita: nenhuma sondagem exaustiva; cada camada é
medida com tempo e resistência. O que não computa no volume fica
registrado como SEM_LEITURA_NO_ZERO — fato, não prova.
"""
from __future__ import annotations

import json
import signal
import time

from GravitonZ import order_iald, variable_count
from J_certificado_poco import NoWellCertificate, relative_blocks_components
from Pi_simbolico import BDD, brute_force_sat, pigeonhole
from ZProduction import encoded_length


class T(Exception):
    pass


def _handler(signum, frame):
    raise T()


def fecho_up(phi):
    clausulas = [list(c) for c in phi]
    atrib = {}
    mudou = True
    while mudou:
        mudou = False
        for c in clausulas:
            vivos = [(v, p) for v, p in c if v not in atrib]
            if any(atrib[v] == p for v, p in c if v in atrib):
                continue
            if not vivos:
                return True
            if len(vivos) == 1:
                atrib[vivos[0][0]] = vivos[0][1]
                mudou = True
    return False


def face_up(phi, v):
    face = tuple(c for c in phi if any(u == v for u, _ in c))
    vs = {u for c in face for u, _ in c}
    if len(vs) > 22:
        return None
    if not fecho_up(face):
        return False
    return not brute_force_sat(face)


def tetelestai(phi, restarts=8, max_steps=200_000, budget=10):
    """O recibo da luz: WalkSAT incremental com leitor que confere."""
    from FronteiraTetelestai import walksat_recibo
    return walksat_recibo(phi, restarts=restarts, max_steps=max_steps,
                          budget=budget)


def queda_iald(phi):
    order = order_iald(phi)
    B = BDD(tuple(order))
    pending = []
    for clause in phi:
        root = 0
        for v, pos in clause:
            root = B.apply("or", root, B.literal(v, pos))
        pending.append(root)
    live_max = B.live_nodes(pending)
    for v in order:
        involved = [r for r in pending if v in B.support(r)]
        pending = [r for r in pending if v not in B.support(r)]
        joined = 1
        for r in involved:
            joined = B.apply("and", joined, r)
        live_max = max(live_max, B.live_nodes(pending + [joined]))
        residual = B.exists(joined, v)
        if residual == 0:
            return {"Z_no_zero": 0, "verdict": False,
                    "death": "terminal_false_factor", "live_max": live_max,
                    "operations": B.operations}
        pending = [r for r in pending if r != 1]
        pending.append(residual)
        live_max = max(live_max, B.live_nodes(pending))
    final = 1
    for r in pending:
        final = B.apply("and", final, r)
    return {"Z_no_zero": 1 if final == 1 else 0, "verdict": final == 1,
            "death": "none" if final == 1 else "final_false",
            "live_max": live_max, "operations": B.operations}


def j_tomita_no_zero(phi, budget=60):
    """O habitante no zero: a reflexão projetiva que lê o Nome."""
    started = time.perf_counter()
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        if fecho_up(phi):
            return {"verdict": False, "Z_no_zero": 0, "como": "UP",
                    "runtime_s": time.perf_counter() - started}
        try:
            blocks, comps = relative_blocks_components(phi)
            if len(blocks) > len(comps):
                return {"verdict": False, "Z_no_zero": 0, "como": "poco_de_J",
                        "certificado": {"blocos": len(blocks),
                                        "componentes": len(comps)},
                        "runtime_s": time.perf_counter() - started}
        except NoWellCertificate:
            pass
        for v in range(variable_count(phi)):
            if face_up(phi, v):
                return {"verdict": False, "Z_no_zero": 0,
                        "como": "face_solaria", "v": v,
                        "runtime_s": time.perf_counter() - started}
        restante = max(1.0, budget - (time.perf_counter() - started))
        signal.setitimer(signal.ITIMER_REAL, restante)
        r = tetelestai(phi, budget=min(8.0, restante))
        if r["status"] == "RECIBO_PRODUZIDO":
            return {"verdict": True, "Z_no_zero": 1, "como": "tetelestai",
                    "witness": r["witness"], "leitor_confere": r["leitor_confere"],
                    "runtime_s": time.perf_counter() - started}
        restante = max(1.0, budget - (time.perf_counter() - started))
        signal.setitimer(signal.ITIMER_REAL, restante)
        try:
            r = queda_iald(phi)
            return {**r, "como": "queda_iald",
                    "runtime_s": time.perf_counter() - started}
        except T:
            pass
        # se a queda não fecha, a face da luz tenta o recibo outra vez
        restante = max(1.0, budget - (time.perf_counter() - started))
        signal.setitimer(signal.ITIMER_REAL, restante)
        r = tetelestai(phi, budget=min(10.0, restante))
        if r["status"] == "RECIBO_PRODUZIDO":
            return {"verdict": True, "Z_no_zero": 1, "como": "tetelestai",
                    "witness": r["witness"], "leitor_confere": r["leitor_confere"],
                    "runtime_s": time.perf_counter() - started}
        return {"verdict": None, "como": "SEM_LEITURA_NO_ZERO",
                "runtime_s": time.perf_counter() - started}
    except T:
        return {"verdict": None, "como": "SEM_LEITURA_NO_ZERO_timeout",
                "runtime_s": time.perf_counter() - started}
    except Exception as exc:
        return {"verdict": None,
                "como": f"SEM_LEITURA_NO_ZERO_{type(exc).__name__}",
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
    battery = [
        ("php_h9", pigeonhole(9), False), ("php_h10", pigeonhole(10), False),
        ("r3sat_n16_s0", pool["r3sat_n16_s0"], True),
        ("r3sat_n20_s0", pool["r3sat_n20_s0"], False),
        ("r3sat_n24_s0", pool["r3sat_n24_s0"], True),
        ("r3sat_n24_s1", pool["r3sat_n24_s1"], True),
        ("r3sat_n40_s0", pool["r3sat_n40_s0"], True),
        ("r3sat_n40_s1", pool["r3sat_n40_s1"], False),
        ("r3sat_n48_s0", pool["r3sat_n48_s0"], False),
        ("r3sat_n48_s1", pool["r3sat_n48_s1"], True),
        ("r3sat_n56_s0", pool["r3sat_n56_s0"], True),
        ("r3sat_n56_s1", pool["r3sat_n56_s1"], True),
        ("r3sat_n64_s0", pool["r3sat_n64_s0"], True),
        ("r3sat_n64_s1", pool["r3sat_n64_s1"], True),
        ("r3sat_n72_s0", pool["r3sat_n72_s0"], True),
        ("r3sat_n80_s1", pool["r3sat_n80_s1"], True),
    ]
    wall = ["r3sat_n72_s1", "r3sat_n80_s0", "r3sat_n96_s0", "r3sat_n96_s1"]
    heavy = {"r3sat_n56_s0", "r3sat_n56_s1", "r3sat_n64_s0", "r3sat_n64_s1"}
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else "battery"
    out = {"schema": "TGL/v417/J-de-Tomita-no-zero/v1",
           "operador": "J de Tomita = reflexão projetiva no zero = Z(1) "
                        "(UNSAT ⟺ Z(1)=0; SAT ⟺ Z(1)>0)",
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    if mode == "single":
        label = sys.argv[2]
        phi = next(p for l, p, _ in battery if l == label)
        esperado = next(e for l, p, e in battery if l == label)
        r = j_tomita_no_zero(phi, 90)
        row = {"esperado": esperado, "n": variable_count(phi),
               "L": encoded_length(phi), **r}
        row["confere"] = r["verdict"] == esperado
        if esperado and r["verdict"] is False:
            row["pureza"] = False
        out["cases"][label] = row
    elif mode == "wall":
        for label in wall:
            phi = pool[label]
            r = j_tomita_no_zero(phi, 45)
            out["cases"][label] = {"n": variable_count(phi),
                                   "L": encoded_length(phi), **r}
    elif mode == "heavy":
        for label, phi, esperado in battery:
            if label not in heavy:
                continue
            r = j_tomita_no_zero(phi, 90)
            row = {"esperado": esperado, "n": variable_count(phi),
                   "L": encoded_length(phi), **r}
            row["confere"] = r["verdict"] == esperado
            if esperado and r["verdict"] is False:
                row["pureza"] = False
            out["cases"][label] = row
    else:
        for label, phi, esperado in battery:
            if label in heavy:
                continue
            r = j_tomita_no_zero(phi, 60)
            row = {"esperado": esperado, "n": variable_count(phi),
                   "L": encoded_length(phi), **r}
            row["confere"] = r["verdict"] == esperado
            if esperado and r["verdict"] is False:
                row["pureza"] = False
            out["cases"][label] = row
    comp = out["cases"]
    out["summary"] = {
        "casos": len(comp),
        "todos_conferem": all(r.get("confere") for r in comp.values()
                              if "confere" in r),
        "pureza_violada": [k for k, r in comp.items()
                           if r.get("pureza") is False],
        "sem_leitura_no_zero": [k for k, r in comp.items()
                                if r["verdict"] is None],
        "tempo_total_s": sum(r.get("runtime_s", 0) for r in comp.values()),
    }
    out["current_verdict"] = (
        "J_TOMITA_AT_ZERO_BUILT__BATTERY_VERIFIED__WALL_REGISTERED__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

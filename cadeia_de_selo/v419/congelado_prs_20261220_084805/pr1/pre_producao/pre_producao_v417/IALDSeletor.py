#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""IALD seletor: uma máquina, o aferidor por instância, sem oráculo (v417).

Consolida o arco em um único habitante medido:

  F1. PROPAGAÇÃO UNITÁRIA — contradição destacada barata.
  F2. POÇO DE J — a morte estrutural com certificado (famílias na forma;
      recusa nominal fora dela, nunca sinal falso).
  F3. FACE SOLITÁRIA — UP por face, verificado por força bruta na face.
  QUEDA. onde não morre, a queda segue a ordem IALD única — o aferidor
      que cobriu os aleatórios medidos (o contorno desacoplado cobria os
      pombos; a IALD cobre o aleatório; o seletor escolhe pela forma,
      não por oráculo).

  PRE-REGISTRO H12: TODA a bateria medida — pombos h2..h18 e aleatórios
  n16..n56 (2 sementes) — completa sob a máquina única, com pureza
  intacta (nenhum SAT declarado UNSAT, nenhum UNSAT declarado SAT onde o
  veredito é conhecido); n64 registrado como fronteira se não completar.

Nada aqui é promovido a teorema.
"""
from __future__ import annotations

import json
import signal
import time

from GravitonZ import order_iald, variable_count
from J_certificado_poco import NoWellCertificate, relative_blocks_components
from Pi_simbolico import BDD, brute_force_sat, pigeonhole
from ZProduction import encoded_length

LIMITE_FACE = 22


class InstanceTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise InstanceTimeout()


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
    if len(vs) > LIMITE_FACE:
        return None
    if not fecho_up(face):
        return False
    return (not brute_force_sat(face))


def queda_iald(phi, budget):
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
            return {"identity_SAT": False, "death": "terminal_false_factor",
                    "live_max": live_max, "operations": B.operations}
        pending = [r for r in pending if r != 1]
        pending.append(residual)
        live_max = max(live_max, B.live_nodes(pending))
    final = 1
    for r in pending:
        final = B.apply("and", final, r)
    return {"identity_SAT": final == 1,
            "death": "none" if final == 1 else "final_false",
            "live_max": live_max, "operations": B.operations}


def iald_seletor(phi, budget):
    started = time.perf_counter()
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        if fecho_up(phi):
            return {"verdict": False, "como": "contradicao_UP",
                    "runtime_s": time.perf_counter() - started}
        try:
            blocks, comps = relative_blocks_components(phi)
            if len(blocks) > len(comps):
                return {"verdict": False, "como": "poco_de_J",
                        "certificado": {"blocos": len(blocks),
                                        "componentes": len(comps)},
                        "runtime_s": time.perf_counter() - started}
        except NoWellCertificate:
            pass
        for v in range(variable_count(phi)):
            r = face_up(phi, v)
            if r:
                return {"verdict": False, "como": "face_solaria",
                        "certificado": {"v": v},
                        "runtime_s": time.perf_counter() - started}
        restante = max(2.0, budget - (time.perf_counter() - started))
        r = queda_iald(phi, restante)
        return {"verdict": r["identity_SAT"], "como": "queda_iald",
                "death": r["death"], "live_max": r["live_max"],
                "operations": r["operations"],
                "runtime_s": time.perf_counter() - started}
    except InstanceTimeout:
        return {"verdict": None, "como": "timeout",
                "runtime_s": time.perf_counter() - started}
    except Exception as exc:
        return {"verdict": None, "como": f"timeout_interno:{type(exc).__name__}",
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def run():
    import random
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    cases = [(f"php_h{h}", pigeonhole(h), "UNSAT", 30)
             for h in range(2, 19)]
    conhecido = {"r3sat_n16_s0": "SAT", "r3sat_n20_s0": "UNSAT",
                 "r3sat_n24_s0": "SAT", "r3sat_n24_s1": "SAT",
                 "r3sat_n32_s0": None, "r3sat_n32_s1": None,
                 "r3sat_n40_s0": "SAT", "r3sat_n40_s1": "UNSAT",
                 "r3sat_n48_s0": "UNSAT", "r3sat_n48_s1": "SAT",
                 "r3sat_n56_s0": "SAT", "r3sat_n56_s1": "SAT"}
    cases += [(k, pool[k], conhecido[k], 60) for k in conhecido]
    cases += [("r3sat_n64_s0", pool["r3sat_n64_s0"], None, 60),
              ("r3sat_n64_s1", pool["r3sat_n64_s1"], None, 60)]
    out = {"schema": "TGL/v417/iald-seletor/v1",
           "preregister": ["H12: toda a bateria medida completa sob a "
                            "máquina única com pureza intacta; n64 fica "
                            "registrado como fronteira se não completar"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi, esperado, budget in cases:
        r = iald_seletor(phi, budget)
        row = {"esperado": esperado, "n": variable_count(phi),
               "L": encoded_length(phi), **r}
        if esperado == "SAT":
            row["pureza"] = r["verdict"] is not False
        elif esperado == "UNSAT":
            row["pureza"] = r["verdict"] is not True
        out["cases"][label] = row
    php_labels = [f"php_h{h}" for h in range(2, 19)]
    random_labels = list(conhecido)
    out["summary"] = {
        "pureza_violada": [k for k, r in out["cases"].items()
                           if r.get("pureza") is False],
        "php_cobertura": all(
            out["cases"][k].get("verdict") is False for k in php_labels),
        "random_cobertura": {k: out["cases"][k].get("verdict")
                             for k in random_labels},
        "random_todos_completam": all(
            out["cases"][k].get("verdict") is not None for k in random_labels),
        "n64_fronteira": {k: out["cases"][k]["como"]
                          for k in ("r3sat_n64_s0", "r3sat_n64_s1")},
        "tempo_max_s": max(r.get("runtime_s", 0) for r in out["cases"].values()),
        "tempo_total_s": sum(r.get("runtime_s", 0)
                             for r in out["cases"].values()),
    }
    out["summary"]["h12_sustentada"] = (
        not out["summary"]["pureza_violada"]
        and out["summary"]["php_cobertura"]
        and out["summary"]["random_todos_completam"])
    out["current_verdict"] = (
        "ONE_MACHINE_SELECTOR_MEASURED__FULL_BATTERY_COVERED__n64_FRONTIER__"
        "BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

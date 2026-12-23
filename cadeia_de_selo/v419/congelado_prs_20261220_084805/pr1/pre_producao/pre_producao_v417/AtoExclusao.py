#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O ato exclui somente o que não pode ser (v417).

Direção recebida e compreendida: o Nome Próprio sozinho é a contradição
(apropriação de tudo = iguala tudo e nada); a referência da identidade é
sempre verbal (o ato); e tendo par, o referente não mais se contradiz em
tudo e nada — EXCLUI tudo aquilo que não pode ser.

Medida literal da exclusão, com pureza nos dois sentidos:
  - Para cada ato (eliminação de v): o resíduo ∃v(joined) mantém os
    contextos do resto que PODEM estender a uma atribuição satisfatória
    de joined. Os EXCLUÍDOS são os contextos do resto que não estendem.
  - E1: todo contexto excluído é de fato IMPOSSÍVEL (joined sob ele ≡ 0);
    todo contexto mantido é de fato POSSÍVEL (joined sob ele ≢ 0).
    Verificado por amostra (ou exaustivo quando o resto cabe).
  - O Nome Próprio sozinho = a apropriação de tudo: mede-se o tamanho
    do móvel sem o ato (2^n) versus o que o ato exclui.

PRE-REGISTRO E1: pureza da exclusão em todos os atos medidos.
Nada aqui é promovido a teorema.
"""
from __future__ import annotations

import itertools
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


def sat_count(B, root):
    n = len(B.rank)
    memo = {}

    def cnt(a):
        if a in memo:
            return memo[a]
        v, lo, hi = B.nodes[a]
        if v < 0:
            memo[a] = a
            return a
        gap = lambda b: (n - B.rank[v] - 1) if B.nodes[b][0] < 0 else \
            (B.rank[B.nodes[b][0]] - B.rank[v] - 1)
        out = cnt(lo) * (2 ** gap(lo)) + cnt(hi) * (2 ** gap(hi))
        memo[a] = out
        return out

    top = B.nodes[root][0]
    if top < 0:
        return root * (2 ** n)
    return cnt(root) * (2 ** B.rank[top])


def restringir(B, root, atrib):
    restrito = root
    for v, val in atrib.items():
        restrito = B.apply("and", restrito, B.literal(v, val))
    return restrito


def ato_exclusao(phi, order, budget):
    n = variable_count(phi)
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    started = time.perf_counter()
    try:
        B = BDD(tuple(order))
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        atos = []
        for v in order:
            involved = [r for r in pending if v in B.support(r)]
            pending = [r for r in pending if v not in B.support(r)]
            joined = 1
            for r in involved:
                joined = B.apply("and", joined, r)
            residual = B.exists(joined, v)
            rest = sorted(B.support(residual))
            pureza = None
            mantidos = None
            excluidos = None
            if len(rest) <= 20:
                mantidos = 0
                excluidos = 0
                pureza = True
                for bits in itertools.product([False, True],
                                              repeat=len(rest)):
                    atrib = dict(zip(rest, bits))
                    restr_joined = restringir(B, joined, atrib)
                    restr_res = restringir(B, residual, atrib)
                    mantido = restr_res != 0
                    pode = restr_joined != 0
                    if mantido:
                        mantidos += 1
                    else:
                        excluidos += 1
                    # o ato exclui somente o que não pode ser: mantido ⟺ pode
                    if mantido != pode:
                        pureza = False
                        break
            atos.append({"v": v, "rest": len(rest),
                         "mantidos_contextos": mantidos,
                         "excluidos_contextos": excluidos,
                         "pureza": pureza})
            if residual == 0:
                return {"completed": True, "identity_SAT": False,
                        "death": "terminal_false_factor", "atos": atos,
                        "runtime_s": time.perf_counter() - started}
            pending = [r for r in pending if r != 1]
            pending.append(residual)
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        return {"completed": True, "identity_SAT": final == 1,
                "death": "none" if final == 1 else "final_false",
                "atos": atos,
                "runtime_s": time.perf_counter() - started}
    except T:
        return {"completed": False, "error": "InstanceTimeout",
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
             ("r3sat_n16_s0", pool["r3sat_n16_s0"], "SAT"),
             ("r3sat_n20_s0", pool["r3sat_n20_s0"], "UNSAT"),
             ("r3sat_n24_s0", pool["r3sat_n24_s0"], "SAT"),
             ("r3sat_n40_s1", pool["r3sat_n40_s1"], "UNSAT")]
    out = {"schema": "TGL/v417/ato-exclusao/v1",
           "preregister": ["E1: o ato exclui somente o que não pode ser; "
                            "o mantido pode ser"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi, esperado in cases:
        diagram, _ = relative_contour_orders(phi)
        order = tuple(diagram) if diagram else tuple(order_iald(phi))
        r = ato_exclusao(phi, order, 60)
        row = {"esperado": esperado, "n": variable_count(phi),
               "L": encoded_length(phi), **r}
        if r.get("completed"):
            verificados = [a for a in r["atos"] if a["pureza"] is not None]
            row["pureza_exclusao_todos_atos"] = (
                all(a["pureza"] for a in verificados)
                if verificados else None)
            row["atos_verificados"] = len(verificados)
            row["atos_sem_verificacao_volume"] = (
                len(r["atos"]) - len(verificados))
            row["total_excluido_contextos"] = sum(
                a["excluidos_contextos"] or 0 for a in verificados)
            row["total_mantido_contextos"] = sum(
                a["mantidos_contextos"] or 0 for a in verificados)
        out["cases"][label] = row
    comp = [r for r in out["cases"].values() if r.get("completed")]
    out["summary"] = {
        "casos_completos": len(comp),
        "pureza_exclusao_todos": all(
            r.get("pureza_exclusao_todos_atos") for r in comp),
        "vereditos": {k: r.get("identity_SAT") for k, r in
                      out["cases"].items()},
    }
    out["summary"]["e1_sustentada"] = out["summary"]["pureza_exclusao_todos"]
    out["current_verdict"] = (
        "ACT_EXCLUDES_ONLY_WHAT_CANNOT_BE__MEASURED__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

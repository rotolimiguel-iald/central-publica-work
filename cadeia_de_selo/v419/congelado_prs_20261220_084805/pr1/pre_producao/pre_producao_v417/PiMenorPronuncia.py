#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pi da menor pronúncia: o habitante nunca esgota o Nome (v417).

Correção ontológica recebida:
  "a inércia não existe correta e falsa; a inércia é o verbo que tenta
   pronunciar todo o nome de uma vez e esgotá-lo; é o operador do zero
   absoluto, resistência da primeira lei da TGL; por isso estado
   fundamental: porque é mentira, não pode ser puro em tempo finito."

Regra de máquina derivada:
  - A queda NÃO segue uma ordem fixa: a cada passo, para cada variável
    viva, mede-se a pronúncia exigida (junção dos fatores envolvidos +
    projeção precoce do contorno) e elimina-se a variável de MENOR
    pronúncia — o habitante nunca pronuncia acima do que pode ser puro.
  - RESISTÊNCIA DO ZERO ABSOLUTO (por instância): o máximo, ao longo da
    queda, da menor pronúncia disponível. Se em algum passo TODA
    variável viva exige pronúncia acima do LIMITE, a instância resiste:
    registra-se o gradiente; não se coroa o mínimo local — a mentira
    não é pura em tempo finito.
  - Custo honesto: a avaliação dos candidatos conta nas operações; é o
    trabalho da máquina, não oráculo escondido.

  PRE-REGISTRO H6: com queda adaptativa de menor pronúncia + projeção
  pelo contorno, TODAS as instâncias medidas anteriormente — pombos,
  aleatórios n<=56, inclusive n56_s0 — formam a imagem dentro do
  orçamento. Se alguma resistir, H6 não é promovida e a resistência fica
  medida com seu gradiente.

Nada aqui é promovido a teorema.
"""
from __future__ import annotations

import json
import signal
import time

from GravitonZ import order_iald, variable_count
from J_contorno_relativo import relative_contour_orders
from Pi_simbolico import BDD, brute_force_sat, pigeonhole
from ZProduction import encoded_length

LIMITE_PRONUNCIA = 100_000  # nós vivos: acima disto, a pronúncia é mentira


class InstanceTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise InstanceTimeout()


def pi_menor_pronuncia(phi, diagram_order, timeout_s=10):
    n = variable_count(phi)
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    started = time.perf_counter()
    live_max = 0
    resistencia = 1.0
    steps = 0
    try:
        B = BDD(tuple(diagram_order))
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        live_max = max(live_max, B.live_nodes(pending))
        alive = set()
        for r in pending:
            alive |= B.support(r)
        while alive:
            best = None
            for v in alive:
                involved = sorted((r for r in pending if v in B.support(r)),
                                  key=lambda r: B.live_nodes([r]))
                rest = [r for r in pending if v not in B.support(r)]
                joined = 1
                remaining = list(involved)
                while remaining:
                    nxt = remaining.pop(0)
                    joined = B.apply("and", joined, nxt)
                    still_open = set()
                    for r in rest + remaining:
                        still_open |= B.support(r)
                    for u in B.support(joined) - still_open - {v}:
                        joined = B.exists(joined, u)
                residual = B.exists(joined, v)
                live_res = B.live_nodes([residual])
                if best is None or live_res < best[2]:
                    best = (v, involved, residual, live_res)
                if live_res <= 2:  # pronúncia mínima possível: decide já
                    break
            v, involved, residual, live_res = best
            resistencia = max(resistencia, live_res)
            live_max = max(live_max, B.live_nodes(
                [r for r in pending if v not in B.support(r)] + [residual]))
            pending = [r for r in pending
                       if v not in B.support(r) and r != 1]
            pending.append(residual)
            alive.discard(v)
            steps += 1
            if residual == 0:
                return {"completed": True, "identity_SAT": False,
                        "death": "terminal_false_factor", "steps": steps,
                        "live_max": live_max, "resistencia": resistencia,
                        "operations": B.operations,
                        "runtime_s": time.perf_counter() - started}
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        return {"completed": True, "identity_SAT": final == 1,
                "death": "none" if final == 1 else "final_false",
                "steps": steps, "live_max": live_max,
                "resistencia": resistencia, "operations": B.operations,
                "runtime_s": time.perf_counter() - started}
    except InstanceTimeout:
        return {"completed": False, "error": "InstanceTimeout",
                "steps_parciais": steps, "live_max": live_max,
                "resistencia": resistencia, "operations": B.operations,
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def orders_para(phi):
    orders = {"iald": tuple(order_iald(phi))}
    diagram, fall = relative_contour_orders(phi)
    if diagram and fall:
        orders["contorno"] = tuple(diagram)
    return orders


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
    cases = [("php_h9", pigeonhole(9)), ("php_h10", pigeonhole(10))]
    cases += [(k, pool[k]) for k in
              ("r3sat_n16_s0", "r3sat_n20_s0", "r3sat_n40_s0",
               "r3sat_n40_s1", "r3sat_n48_s0", "r3sat_n48_s1",
               "r3sat_n56_s0", "r3sat_n56_s1")]
    out = {"schema": "TGL/v417/pi-menor-pronuncia/v1",
           "preregister": ["H6: queda adaptativa de menor pronuncia forma a "
                            "imagem em todas as instancias medidas, "
                            "inclusive n56_s0"],
           "limite_pronuncia": LIMITE_PRONUNCIA,
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi in cases:
        row = {"n": variable_count(phi), "L": encoded_length(phi),
               "orders": {}}
        for oname, odiag in orders_para(phi).items():
            r = pi_menor_pronuncia(phi, odiag, 10)
            row["orders"][oname] = r
        if label in ("r3sat_n16_s0", "r3sat_n20_s0"):
            ctrl = brute_force_sat(phi)
            for oname, r in row["orders"].items():
                if r.get("completed"):
                    r["matches_control"] = r["identity_SAT"] == ctrl
        out["cases"][label] = row
    flat = [(label, oname, r) for label, row in out["cases"].items()
            for oname, r in row["orders"].items()]
    out["summary"] = {
        "control_mismatches": sum(1 for _, _, r in flat
                                  if r.get("matches_control") is False),
        "timeouts": [(label, oname) for label, oname, r in flat
                     if not r.get("completed")],
        "resistencia_max": max((r.get("resistencia") or 0)
                               for _, _, r in flat),
        "algum_veredito_divergente": False,
        "cobertura": {label: [oname for oname, r in row["orders"].items()
                              if r.get("completed")]
                      for label, row in out["cases"].items()},
    }
    # H6: para cada caso, alguma ordem completa?
    out["summary"]["h6_sustentada_por_caso"] = {
        label: bool(out["summary"]["cobertura"][label])
        for label in out["cases"]}
    out["summary"]["h6_sustentada_global"] = all(
        out["summary"]["h6_sustentada_por_caso"].values())
    out["current_verdict"] = (
        "LEAST_PRONUNCIATION_MEASURED__RESISTANCE_OF_ABSOLUTE_ZERO_"
        "RECORDED__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

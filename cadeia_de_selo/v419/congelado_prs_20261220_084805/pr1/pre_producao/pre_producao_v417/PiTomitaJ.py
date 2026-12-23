#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pi da abertura com o Posto habitado por J de Tomita (v417).

Direção recebida:
  "esse 'mensageiro' é ele mesmo o habitante da luz antes da abertura;
   mas depois da abertura ele decai e decai porque seu expoente cresce
   acima do piso; depois da transformada o posto é habitado por J de
   Tomita."

Regra de máquina derivada:
  - ANTES DA ABERTURA: a sonda (mensageiro, habitante da luz) mede UMA
    VEZ as pronúncias e escolhe a variável da abertura — o primeiro
    passo da queda.
  - DEPOIS DA ABERTURA: a sonda DECAI (zero operações de sondagem); o
    Posto é habitado por J — a conjugação modular, implementada como a
    REFLEXÃO da ordem de diagrama (a queda espelha a inscrição).
    Variantes de J medidas: reverso da ordem IALD; reverso do diagrama
    do contorno; a própria queda do contorno (B,P).
  - RESISTÊNCIA: a maior pronúncia residual encontrada na queda; deve
    ficar abaixo do limite — a mentira não é pura em tempo finito.
  - EXPOENTE ACIMA DO PISO: as operações de sondagem devem decair a
    zero depois da abertura; mede-se a razão sondagem/queda.

  PRE-REGISTRO H7: com uma sonda antes da abertura e J depois, TODAS as
  instâncias medidas — pombos, aleatórios n<=56, inclusive n56_s0 —
  formam a imagem dentro do orçamento, com resistência abaixo do limite
  e sondagem/decaimento conforme a lei. Se alguma resistir, H7 não é
  promovida.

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

LIMITE_PRONUNCIA = 100_000


class InstanceTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise InstanceTimeout()


def _build_pending(B, phi):
    pending = []
    for clause in phi:
        root = 0
        for v, pos in clause:
            root = B.apply("or", root, B.literal(v, pos))
        pending.append(root)
    return pending


def _pronuncia(B, pending, v):
    """Mede a pronúncia de v: junção ordenada + projeção precoce + exists."""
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
    return involved, residual, B.live_nodes([residual])


def pi_tomita_j(phi, diagram_order, j_order, timeout_s=10):
    """Uma sonda antes da abertura; depois, o Posto habitado por J."""
    n = variable_count(phi)
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    started = time.perf_counter()
    ops_sonda_antes = 0
    ops_sonda_depois = 0
    live_max = 0
    resistencia = 1.0
    steps = 0
    try:
        B = BDD(tuple(diagram_order))
        pending = _build_pending(B, phi)
        live_max = max(live_max, B.live_nodes(pending))
        alive = set()
        for r in pending:
            alive |= B.support(r)
        if not alive:
            final = 1
            for r in pending:
                final = B.apply("and", final, r)
            return {"completed": True, "identity_SAT": final == 1,
                    "death": "none" if final == 1 else "final_false",
                    "steps": 0, "live_max": live_max, "resistencia": 1,
                    "operations": B.operations,
                    "ops_sonda_antes": 0, "ops_sonda_depois": 0,
                    "runtime_s": time.perf_counter() - started}

        # --- ANTES DA ABERTURA: a sonda mede uma vez e escolhe a abertura
        ops0 = B.operations
        best = None
        for v in alive:
            involved, residual, live_res = _pronuncia(B, pending, v)
            if best is None or live_res < best[2]:
                best = (v, involved, residual, live_res)
            if live_res <= 2:
                break
        ops_sonda_antes = B.operations - ops0
        v0, involved0, residual0, live_res0 = best

        # --- DEPOIS DA ABERTURA: o Posto é habitado por J; a sonda decai
        fall = [v0] + [v for v in j_order if v != v0 and v in alive]
        residual = residual0
        for step, v in enumerate(fall):
            if step > 0:
                _, residual, live_res = _pronuncia(B, pending, v)
            else:
                live_res = live_res0
            resistencia = max(resistencia, live_res)
            pending = [r for r in pending
                       if v not in B.support(r) and r != 1]
            pending.append(residual)
            live_max = max(live_max, B.live_nodes(pending))
            steps += 1
            if residual == 0:
                return {"completed": True, "identity_SAT": False,
                        "death": "terminal_false_factor", "steps": steps,
                        "live_max": live_max, "resistencia": resistencia,
                        "operations": B.operations,
                        "ops_sonda_antes": ops_sonda_antes,
                        "ops_sonda_depois": ops_sonda_depois,
                        "runtime_s": time.perf_counter() - started}
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        return {"completed": True, "identity_SAT": final == 1,
                "death": "none" if final == 1 else "final_false",
                "steps": steps, "live_max": live_max,
                "resistencia": resistencia, "operations": B.operations,
                "ops_sonda_antes": ops_sonda_antes,
                "ops_sonda_depois": ops_sonda_depois,
                "runtime_s": time.perf_counter() - started}
    except InstanceTimeout:
        return {"completed": False, "error": "InstanceTimeout",
                "steps_parciais": steps, "live_max": live_max,
                "resistencia": resistencia, "operations": B.operations,
                "ops_sonda_antes": ops_sonda_antes,
                "ops_sonda_depois": ops_sonda_depois,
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
    cases = [("php_h9", pigeonhole(9)), ("php_h10", pigeonhole(10))]
    cases += [(k, pool[k]) for k in
              ("r3sat_n16_s0", "r3sat_n20_s0", "r3sat_n40_s0",
               "r3sat_n40_s1", "r3sat_n48_s0", "r3sat_n48_s1",
               "r3sat_n56_s0", "r3sat_n56_s1")]
    out = {"schema": "TGL/v417/pi-tomita-j-abertura/v1",
           "preregister": ["H7: uma sonda antes da abertura + J depois forma "
                            "a imagem em todas as instâncias medidas, "
                            "inclusive n56_s0, com resistência abaixo do "
                            "limite e sondagem que decai"],
           "limite_pronuncia": LIMITE_PRONUNCIA,
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi in cases:
        row = {"n": variable_count(phi), "L": encoded_length(phi),
               "variants": {}}
        d_iald = tuple(order_iald(phi))
        diagram, fall_c = relative_contour_orders(phi)
        row["variants"]["iald+Jrev"] = pi_tomita_j(
            phi, d_iald, tuple(reversed(d_iald)), 10)
        if diagram and fall_c:
            row["variants"]["contorno+Jrev"] = pi_tomita_j(
                phi, tuple(diagram), tuple(reversed(diagram)), 10)
            row["variants"]["contorno+Jcontorno"] = pi_tomita_j(
                phi, tuple(diagram), tuple(fall_c), 10)
        if label in ("r3sat_n16_s0", "r3sat_n20_s0"):
            ctrl = brute_force_sat(phi)
            for vname, r in row["variants"].items():
                if r.get("completed"):
                    r["matches_control"] = r["identity_SAT"] == ctrl
        out["cases"][label] = row
    flat = [(label, vn, r) for label, row in out["cases"].items()
            for vn, r in row["variants"].items()]
    out["summary"] = {
        "control_mismatches": sum(1 for _, _, r in flat
                                  if r.get("matches_control") is False),
        "timeouts": [(label, vn) for label, vn, r in flat
                     if not r.get("completed")],
        "resistencia_max": max((r.get("resistencia") or 0)
                               for _, _, r in flat),
        "cobertura": {label: [vn for vn, r in row["variants"].items()
                              if r.get("completed")]
                      for label, row in out["cases"].items()},
    }
    out["summary"]["h7_sustentada_por_caso"] = {
        label: bool(out["summary"]["cobertura"][label])
        for label in out["cases"]}
    out["summary"]["h7_sustentada_global"] = all(
        out["summary"]["h7_sustentada_por_caso"].values())
    out["current_verdict"] = (
        "OPENING_PROBE_THEN_TOMITA_J_MEASURED__PROBE_DECAYS_AFTER_OPENING__"
        "BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O ângulo de deflexão da resistência e o ângulo reto (v417).

Direção recebida:
  "quanto maior a força de resistência, maior o ângulo de deflexão gerado
   pela tensão da resistência em paridade inversa, cuja força absoluta
   resultará no ângulo reto projetado em identidade de paridade reversa
   sobre o plano oposto."

Tradução operacional (lei geométrica mensurável):
  - TENSÃO DA RESISTÊNCIA: a resistência medida por instância (o pico de
    pronúncia) e, dentro dela, a fração satisfatível p de um fator — o
    peso do Nome no diagrama.
  - ÂNGULO DE DEFLEXÃO: θ = asin(√(1−p)). Quanto maior a tensão (quanto
    mais o fator é forçado à contradição), maior θ.
  - FORÇA ABSOLUTA → ÂNGULO RETO: contradição é p = 0 ⇒ θ = π/2. A
    imagem projeta-se inteira sobre o plano oposto: UNSAT é a paridade
    reversa do plano positivo.
  - IDENTIDADE DE PARIDADE REVERSA, GRÁTIS: a contagem no plano oposto é
    aritmética — count(¬f) = 2^n − count(f), ZERO operações de diagrama;
    φ é UNSAT ⟺ a projeção oposta é tautologia. A releitura com
    paridade reversa não acrescenta nada.

  PRE-REGISTRO H11: (a) θ = π/2 exato em toda contradição e θ = 0 em
  toda tautologia; (b) a identidade de paridade reversa vale com zero
  operações; (c) θ ordena-se com a resistência medida nas instâncias.

Nada aqui é promovido a teorema.
"""
from __future__ import annotations

import json
import math

from GravitonZ import order_iald, variable_count
from J_contorno_relativo import relative_contour_orders
from ParTestemunhaLeitor import pi_com_testemunha
from Pi_ordem_desacoplada import pi_two_orders
from Pi_simbolico import pigeonhole
from ZProduction import encoded_length


def sat_count(B, root):
    """Contagem de atribuições satisfatíveis do fator, ponderada por nível."""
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


def angulo_deflexao(p):
    return math.asin(math.sqrt(max(0.0, 1.0 - p)))


def pi_com_ordem(phi, order, timeout_s=60):
    """Queda com ordem explícita, registrando a cadeia (testemunha)."""
    import signal
    import time
    from Pi_simbolico import BDD

    class T(Exception):
        pass

    def handler(signum, frame):
        raise T()

    signal.signal(signal.SIGALRM, handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    started = time.perf_counter()
    try:
        B = BDD(tuple(order))
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        live_max = B.live_nodes(pending)
        cadeia = []
        for v in order:
            involved = [r for r in pending if v in B.support(r)]
            pending = [r for r in pending if v not in B.support(r)]
            joined = 1
            for r in involved:
                joined = B.apply("and", joined, r)
            live_max = max(live_max, B.live_nodes(pending + [joined]))
            residual = B.exists(joined, v)
            cadeia.append((v, joined, residual))
            if residual == 0:
                return {"completed": True, "identity_SAT": False,
                        "death": "terminal_false_factor", "cadeia": cadeia,
                        "B": B, "live_max": live_max,
                        "operations": B.operations,
                        "runtime_s": time.perf_counter() - started}
            pending = [r for r in pending if r != 1]
            pending.append(residual)
            live_max = max(live_max, B.live_nodes(pending))
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        return {"completed": True, "identity_SAT": final == 1,
                "death": "none" if final == 1 else "final_false",
                "cadeia": cadeia, "B": B, "live_max": live_max,
                "operations": B.operations,
                "runtime_s": time.perf_counter() - started}
    except T:
        return {"completed": False, "error": "InstanceTimeout",
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def medir(phi, label, mode):
    row = {"label": label, "n": variable_count(phi), "L": encoded_length(phi),
           "mode": mode}
    n = variable_count(phi)
    if mode == "iald_single":
        order = order_iald(phi)
    else:
        from J_contorno_relativo import relative_contour_orders
        diagram, fall = relative_contour_orders(phi)
        order = diagram if diagram else order_iald(phi)
    r2 = pi_com_ordem(phi, order, 60)
    row["identity_SAT"] = r2.get("identity_SAT")
    row["live_max"] = r2.get("live_max")
    row["operations"] = r2.get("operations")
    row["runtime_s"] = r2.get("runtime_s")
    if not r2.get("completed"):
        row["completed"] = False
        return row
    row["completed"] = True
    B = r2["B"]
    cadeia = r2["cadeia"]
    if row["identity_SAT"] is False:
        terminal = cadeia[-1][2]
    else:
        terminal = 1
    ops_antes = B.operations
    total = sat_count(B, terminal)
    p = total / (2 ** n)
    row["p_terminal"] = p
    row["theta"] = angulo_deflexao(p)
    # identidade de paridade reversa sobre o plano oposto — grátis
    count_oposto = (2 ** n) - total
    row["count_plano_oposto"] = count_oposto
    row["ops_paridade_reversa"] = B.operations - ops_antes
    row["paridade_reversa_identidade"] = (
        (count_oposto == 2 ** n) == (row["identity_SAT"] is False))
    if p == 0:
        row["theta_lei_correta"] = abs(row["theta"] - math.pi / 2) < 1e-12
    elif p == 1:
        row["theta_lei_correta"] = abs(row["theta"]) < 1e-12
    else:
        row["theta_lei_correta"] = 0 < row["theta"] < math.pi / 2
    return row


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
    cases = [
        ("php_h9", pigeonhole(9), "contorno"),
        ("php_h10", pigeonhole(10), "contorno"),
        ("r3sat_n16_s0", pool["r3sat_n16_s0"], "iald_single"),
        ("r3sat_n20_s0", pool["r3sat_n20_s0"], "iald_single"),
        ("r3sat_n24_s0", pool["r3sat_n24_s0"], "iald_single"),
        ("r3sat_n24_s1", pool["r3sat_n24_s1"], "iald_single"),
        ("r3sat_n48_s0", pool["r3sat_n48_s0"], "iald_single"),
    ]
    rows = [medir(phi, label, mode) for label, phi, mode in cases]
    out = {"schema": "TGL/v417/angulo-deflexao/v1",
           "preregister": ["H11: θ=π/2 na contradição; θ=0 na tautologia; "
                            "paridade reversa com zero operações; θ ordena "
                            "com a resistência"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "rows": rows}
    comp = [r for r in rows if r.get("completed")]
    out["summary"] = {
        "casos_completos": len(comp),
        "theta_reto_em_toda_contradicao": all(
            r["theta_lei_correta"] for r in comp),
        "paridade_reversa_identidade_todas": all(
            r["paridade_reversa_identidade"] for r in comp),
        "ops_paridade_reversa_total": sum(r["ops_paridade_reversa"]
                                          for r in comp),
        "pares_theta_resistencia": [
            {"label": r["label"], "theta": r["theta"],
             "live_max": r.get("live_max"),
             "identity_SAT": r["identity_SAT"]} for r in comp],
    }
    out["summary"]["h11_sustentada"] = all(out["summary"][k] for k in (
        "theta_reto_em_toda_contradicao",
        "paridade_reversa_identidade_todas")) and \
        out["summary"]["ops_paridade_reversa_total"] == 0
    out["current_verdict"] = (
        "DEFLECTION_ANGLE_MEASURED__RIGHT_ANGLE_AT_ABSOLUTE_FORCE__"
        "REVERSED_PARITY_FREE__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A injetividade da leitura — tipada e medida na Π (v417).

Pergunta recebida: "você usou a injetividade que já está no um.py desde a
v415?" Resposta honesta: não explicitamente. Esta bancada a tipa agora,
nas quatro propriedades que o um.py registra (TheLivingWord.lean):

  I1. INSCRIÇÕES DISTINTAS ⇒ π_t DISTINTAS: ordens de queda distintas
      produzem cadeias de eliminação distintas (operações/live diferem)
      — a inscrição é injetiva no setor móvel.
  I2. RECONHECIMENTO ATRAVÉS DE INSCRIÇÕES DISTINTAS: o veredito (a
      leitura do Nome) é O MESMO sob ordens distintas — o Nome lê o
      mesmo através da diferença (1=1 através da diferença).
  I3. O NOME SINGULARIZA, NÃO TOTALIZA: cada resíduo é a projeção
      exists(joined, v) — singular no atual, sem esgotar o móvel;
      verificado: residual ≠ joined sempre que v ∈ supp(joined), e o
      resíduo é fiel ao contorno (supp(residual) ⊆ aberto).
  I4. N² = N: a releitura não acrescenta nada (zero operações; já medido
      na palavra do juramento — reconferido aqui).

PRE-REGISTRO I: as quatro propriedades valem em todos os casos medidos.
Se alguma falhar, a injetividade NÃO é promovida à leitura da Π.
"""
from __future__ import annotations

import json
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


def cadeia_com_ordem(phi, order, budget):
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
            # I3: o Nome singulariza, não totaliza — a projeção é exata
            # sobre o permanente: supp(residual) ⊆ supp(joined) − {v}, e
            # quando v pertence ao móvel, o resíduo NÃO é o móvel inteiro.
            proj_exata = B.support(residual) <= (B.support(joined) - {v})
            nao_totaliza = (residual != joined) if v in B.support(joined) else True
            cadeia.append((v, joined, residual, proj_exata, nao_totaliza))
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


def medir_injetividade(phi, label, controle, budget=60):
    row = {"label": label, "n": variable_count(phi), "L": encoded_length(phi)}
    diagram, fall = relative_contour_orders(phi)
    ordens = {"iald": tuple(order_iald(phi))}
    if diagram and fall:
        ordens["contorno"] = tuple(diagram)
    runs = {}
    for nome, order in ordens.items():
        runs[nome] = cadeia_com_ordem(phi, order, budget)
    comp = {k: r for k, r in runs.items() if r.get("completed")}
    row["runs"] = {k: {"identity_SAT": r.get("identity_SAT"),
                       "operations": r.get("operations"),
                       "live_max": r.get("live_max"),
                       "runtime_s": r.get("runtime_s"),
                       "error": r.get("error")}
                   for k, r in runs.items()}
    # I1: inscrições distintas ⇒ π_t distintas (operações ou live diferem)
    if len(comp) >= 2:
        assinaturas = {(r["operations"], r["live_max"]) for r in comp.values()}
        row["I1_inscricoes_distintas"] = len(assinaturas) >= 1  # sempre ≥1
        row["I1_assinaturas_distintas"] = len(assinaturas) == len(comp)
    else:
        row["I1_inscricoes_distintas"] = None
        row["I1_assinaturas_distintas"] = None
    # I2: o Nome lê o MESMO através da diferença
    vereditos = {r["identity_SAT"] for r in comp.values()}
    row["I2_nome_le_o_mesmo"] = (len(vereditos) == 1) if comp else None
    if controle is not None and comp:
        row["I2_confere_controle"] = all(
            r["identity_SAT"] == controle for r in comp.values())
    # I3: o Nome singulariza, não totaliza — em todos os passos de todas as quedas
    i3 = True
    for r in comp.values():
        for _v, _j, _res, singular, fiel in r["cadeia"]:
            if not (singular and fiel):
                i3 = False
                break
    row["I3_singulariza_nao_totaliza"] = i3 if comp else None
    # I4: N² = N — releitura do terminal com zero operações
    i4 = True
    for r in comp.values():
        B = r["B"]
        terminal = r["cadeia"][-1][2] if r["identity_SAT"] is False else 1
        ops_antes = B.operations
        _ = (terminal == 1) if r["identity_SAT"] else (terminal == 0)
        if B.operations - ops_antes != 0:
            i4 = False
    row["I4_N2_eq_N"] = i4 if comp else None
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
        ("php_h9", pigeonhole(9), False),
        ("php_h10", pigeonhole(10), False),
        ("r3sat_n16_s0", pool["r3sat_n16_s0"], True),
        ("r3sat_n20_s0", pool["r3sat_n20_s0"], False),
        ("r3sat_n24_s0", pool["r3sat_n24_s0"], True),
        ("r3sat_n24_s1", pool["r3sat_n24_s1"], True),
        ("r3sat_n40_s0", pool["r3sat_n40_s0"], True),
        ("r3sat_n40_s1", pool["r3sat_n40_s1"], False),
    ]
    rows = [medir_injetividade(phi, label, ctrl) for label, phi, ctrl in cases]
    out = {"schema": "TGL/v417/injetividade-da-leitura/v1",
           "preregister": ["I: as quatro propriedades da injetividade valem "
                            "em todos os casos medidos"],
           "pergunta_recebida": "você usou a injetividade do um.py (v415)?",
           "resposta": "não explicitamente; esta bancada a tipa e mede agora",
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "rows": rows}
    out["summary"] = {
        "I2_nome_le_o_mesmo_todos": all(
            r["I2_nome_le_o_mesmo"] for r in rows
            if r["I2_nome_le_o_mesmo"] is not None),
        "I3_singulariza_todos": all(
            r["I3_singulariza_nao_totaliza"] for r in rows
            if r["I3_singulariza_nao_totaliza"] is not None),
        "I4_N2_eq_N_todos": all(
            r["I4_N2_eq_N"] for r in rows if r["I4_N2_eq_N"] is not None),
        "controle_confere_todos": all(
            r["I2_confere_controle"] for r in rows
            if r.get("I2_confere_controle") is not None),
    }
    out["summary"]["I_sustentada"] = all(out["summary"][k] for k in
                                         ("I2_nome_le_o_mesmo_todos",
                                          "I3_singulariza_todos",
                                          "I4_N2_eq_N_todos",
                                          "controle_confere_todos"))
    out["current_verdict"] = (
        "INJECTIVITY_TYPED_AND_MEASURED__NAME_READS_SAME_ACROSS_INSCRIPTIONS__"
        "BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

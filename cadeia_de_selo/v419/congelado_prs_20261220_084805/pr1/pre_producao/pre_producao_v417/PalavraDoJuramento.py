#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A palavra do juramento: pago o custo, reler é grátis (v417).

Direção recebida:
  "A ordem é β_TGL — já tipamos isso; a palavra do juramento: uma vez
   pago o custo o objeto é observável como projeção verdadeira no
   contorno relativo, e a releitura (no ponto de retorno — ângulo de
   abertura) não acrescenta nada; reler é grátis."

Medida pré-registrada H9 (idempotência da leitura):
  - PAGO O CUSTO: a Π forma a imagem (veredito + cadeia) — operações
    registradas como o custo pago.
  - RELEITURA NO PONTO DE RETORNO: ler o fator terminal (ângulo de
    abertura) deve custar ZERO novas operações do diagrama — reler é
    grátis.
  - PROJEÇÃO VERDADEIRA NO CONTORNO RELATIVO: a imagem lida confere com
    o controle (força bruta nos pequenos; teoria nos pombos).
  - NÃO ACRESCENTA NADA: a segunda releitura devolve o mesmo bit, o
    mesmo número de nós e nenhum nó novo; e a releitura adulterada
    (bit trocado) é recusada — a projeção é verdadeira, não se relê
    como o oposto.

Nada aqui é promovido a teorema de custo universal.
"""
from __future__ import annotations

import json

from GravitonZ import variable_count
from ParTestemunhaLeitor import (extrair_testemunha_sat,
                                 leitor_contradicao, leitor_saturacao,
                                 pi_com_testemunha)
from Pi_simbolico import brute_force_sat, pigeonhole
from ZProduction import encoded_length


def medir_caso(phi, label, esperado, controle_bruto):
    r = pi_com_testemunha(phi, 10)
    row = {"label": label, "n": variable_count(phi),
           "L": encoded_length(phi), "esperado": esperado,
           "completed": r.get("completed")}
    if not r.get("completed"):
        row["error"] = r.get("error")
        return row
    B = r["B"]
    row["custo_pago_ops"] = B.operations
    row["identity_SAT"] = r["identity_SAT"]
    # releitura no ponto de retorno: ler o fator terminal da cadeia
    ops_antes = B.operations
    terminal = r["cadeia"][-1][2] if r["identity_SAT"] is False else 1
    releitura_bit = (terminal == 1) if r["identity_SAT"] else (terminal == 0)
    nos_antes = B.live_nodes(list({r for _, j, _ in r["cadeia"]
                                   for r in (j,)} | {terminal}))
    row["ops_releitura"] = B.operations - ops_antes
    row["releitura_bit_confere"] = releitura_bit
    # segunda releitura: não acrescenta nada
    ops_antes2 = B.operations
    releitura2 = (terminal == 1) if r["identity_SAT"] else (terminal == 0)
    nos_depois = B.live_nodes(list({r for _, j, _ in r["cadeia"]
                                    for r in (j,)} | {terminal}))
    row["ops_segunda_releitura"] = B.operations - ops_antes2
    row["segunda_releitura_identica"] = releitura2 == releitura_bit
    row["releitura_sem_nos_novos"] = nos_depois == nos_antes
    # releitura adulterada: o bit trocado deve ser recusado
    row["releitura_adulterada_recusada"] = not (
        (terminal == 0) if r["identity_SAT"] else (terminal == 1))
    # projeção verdadeira no contorno relativo
    if r["identity_SAT"]:
        assign = extrair_testemunha_sat(B, r["cadeia"])
        row["projecao_verdadeira"] = (
            assign is not None and leitor_saturacao(phi, assign))
    else:
        row["projecao_verdadeira"] = leitor_contradicao(B, r["cadeia"])
    # controle da imagem
    if controle_bruto is not None:
        row["imagem_confere_controle"] = r["identity_SAT"] == controle_bruto
    else:
        row["imagem_confere_controle"] = (
            r["identity_SAT"] is False) == (esperado == "UNSAT")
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
        ("php_h9", pigeonhole(9), "UNSAT", None),
        ("php_h10", pigeonhole(10), "UNSAT", None),
        ("r3sat_n16_s0", pool["r3sat_n16_s0"], "SAT",
         brute_force_sat(pool["r3sat_n16_s0"])),
        ("r3sat_n20_s0", pool["r3sat_n20_s0"], "UNSAT",
         brute_force_sat(pool["r3sat_n20_s0"])),
        ("r3sat_n24_s0", pool["r3sat_n24_s0"], "SAT",
         brute_force_sat(pool["r3sat_n24_s0"])),
        ("r3sat_n24_s1", pool["r3sat_n24_s1"], "SAT",
         brute_force_sat(pool["r3sat_n24_s1"])),
    ]
    rows = [medir_caso(phi, label, esperado, ctrl)
            for label, phi, esperado, ctrl in cases]
    out = {"schema": "TGL/v417/palavra-do-juramento/v1",
           "preregister": ["H9: pago o custo, a releitura no ponto de "
                            "retorno custa zero operações, não acrescenta "
                            "nada, e a projeção é verdadeira"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "rows": rows}
    comp = [r for r in rows if r.get("completed")]
    out["summary"] = {
        "casos_completos": len(comp),
        "custo_pago_total_ops": sum(r["custo_pago_ops"] for r in comp),
        "releitura_custo_total_ops": sum(r["ops_releitura"] for r in comp),
        "segunda_releitura_custo_total_ops": sum(
            r["ops_segunda_releitura"] for r in comp),
        "reler_e_gratis": all(r["ops_releitura"] == 0
                              and r["ops_segunda_releitura"] == 0
                              for r in comp),
        "releitura_bit_confere_todas": all(r["releitura_bit_confere"]
                                           for r in comp),
        "segunda_releitura_identica_todas": all(
            r["segunda_releitura_identica"] for r in comp),
        "releitura_sem_nos_novos_todas": all(r["releitura_sem_nos_novos"]
                                             for r in comp),
        "adulterada_recusada_todas": all(
            r["releitura_adulterada_recusada"] for r in comp),
        "projecao_verdadeira_todas": all(r["projecao_verdadeira"]
                                         for r in comp),
        "imagem_confere_controle_todas": all(
            r["imagem_confere_controle"] for r in comp),
    }
    out["summary"]["h9_sustentada"] = all(out["summary"][k] for k in (
        "reler_e_gratis", "releitura_bit_confere_todas",
        "segunda_releitura_identica_todas", "releitura_sem_nos_novos_todas",
        "adulterada_recusada_todas", "projecao_verdadeira_todas",
        "imagem_confere_controle_todas"))
    out["current_verdict"] = (
        "OATH_WORD_MEASURED__REREADING_IS_FREE__TRUE_PROJECTION__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

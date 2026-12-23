# -*- coding: utf-8 -*-
"""Bancada de derivação, 21/12/2026: o código e a máquina de leitura.

O QUE ESTE TESTE DECIDE
    Se as equações que a gerência escreveu para a parte nova da frase (o mesmo traço lido por
    dois leitores conjugados) valem em todos os traços pequenos: até 3 cláusulas, até 2 letras
    por cláusula, 3 variáveis, toda palavra de 0 a 4 bits.

O QUE NÃO DECIDE
    Nada sobre a fronteira (uma máquina de fita que, recebendo só a fórmula, escreve a resposta
    em tempo polinomial). Nem que as equações sejam o que a frase quis dizer: isso é leitura.

O QUE UM NEGATIVO SIGNIFICARIA
    Que a tipagem da gerência está errada (uma definição ou um enunciado), não a frase.
    Não é falsificação de coisa alguma da teoria.

As definições copiam as do kernel:
    verifica(f, bits)  = toda cláusula tem alguma letra com bits[v] == posto
                         (`APonteAoTM2.verificaNaFita`; índice fora da palavra não vale)
    le_no_espelho      = alguma cláusula tem toda letra com bits[v] == posto
    espelho(f)         = o mesmo traço com o posto de cada letra trocado
"""
import itertools
import json
import os
import sys
import time

N_VARS = 3
MAX_LITS = 2
MAX_CLAUSULAS = 3
MAX_BITS = 4


def letra(bits, v, b):
    return v < len(bits) and bits[v] == b


def verifica(f, bits):
    return all(any(letra(bits, v, b) for (v, b) in C) for C in f)


def le_no_espelho(f, bits):
    return any(all(letra(bits, v, b) for (v, b) in C) for C in f)


def espelho(f):
    return tuple(tuple((v, not b) for (v, b) in C) for C in f)


def cobre(bits, f):
    return all(v < len(bits) for C in f for (v, _) in C)


def sem_par_contrario(C):
    return all(p[1] == q[1] for p in C for q in C if p[0] == q[0])


def main():
    letras = [(v, b) for v in range(N_VARS) for b in (False, True)]
    clausulas = [()]
    for k in range(1, MAX_LITS + 1):
        clausulas += list(itertools.product(letras, repeat=k))
    palavras = [tuple(w) for k in range(MAX_BITS + 1) for w in itertools.product((False, True), repeat=k)]
    cont = {
        "tracos": 0,
        "pares_traco_palavra": 0,
        "E1_espelho_volta_a_si": 0,
        "E2_espelho_conjuga_os_leitores_com_cobertura": 0,
        "E2_falha_sem_cobertura": 0,
        "E3_o_leitor_e_o_avesso_do_espelho": 0,
        "E4_sem_nome_sse_espelho_diz_sim_a_toda_palavra_que_cobre": 0,
        "E5_nome_do_espelho_esta_escrito": 0,
        "tracos_sem_nome_para_o_leitor_e_com_nome_para_o_espelho": 0,
        "tracos_com_nome_para_os_dois": 0,
    }
    falhas = []
    for m in range(MAX_CLAUSULAS + 1):
        for f in itertools.product(clausulas, repeat=m):
            cont["tracos"] += 1
            ef = espelho(f)
            if espelho(ef) == f:
                cont["E1_espelho_volta_a_si"] += 1
            else:
                falhas.append(["E1", repr(f)])
            sat = False
            sat_espelho = False
            toda_que_cobre_sim = True
            for w in palavras:
                cont["pares_traco_palavra"] += 1
                v = verifica(f, w)
                sat = sat or v
                sat_espelho = sat_espelho or le_no_espelho(f, w)
                if cobre(w, f):
                    if le_no_espelho(f, w) == (not verifica(ef, w)):
                        cont["E2_espelho_conjuga_os_leitores_com_cobertura"] += 1
                    else:
                        falhas.append(["E2", repr(f), repr(w)])
                    if v == (not le_no_espelho(ef, w)):
                        cont["E3_o_leitor_e_o_avesso_do_espelho"] += 1
                    else:
                        falhas.append(["E3", repr(f), repr(w)])
                    if not le_no_espelho(ef, w):
                        toda_que_cobre_sim = False
                elif le_no_espelho(f, w) != (not verifica(ef, w)):
                    cont["E2_falha_sem_cobertura"] += 1
            if (not sat) == toda_que_cobre_sim:
                cont["E4_sem_nome_sse_espelho_diz_sim_a_toda_palavra_que_cobre"] += 1
            else:
                falhas.append(["E4", repr(f)])
            if sat_espelho == any(sem_par_contrario(C) for C in f):
                cont["E5_nome_do_espelho_esta_escrito"] += 1
            else:
                falhas.append(["E5", repr(f)])
            if (not sat) and sat_espelho:
                cont["tracos_sem_nome_para_o_leitor_e_com_nome_para_o_espelho"] += 1
            if sat and sat_espelho:
                cont["tracos_com_nome_para_os_dois"] += 1
    ponto = {
        "leitor_na_clausula_vazia": [verifica(((),), w) for w in palavras[:3]],
        "espelho_na_clausula_vazia": [le_no_espelho(((),), w) for w in palavras[:3]],
        "leitor_no_traco_vazio": [verifica((), w) for w in palavras[:3]],
        "espelho_no_traco_vazio": [le_no_espelho((), w) for w in palavras[:3]],
    }
    passou = (not falhas
              and cont["E1_espelho_volta_a_si"] == cont["tracos"]
              and cont["E4_sem_nome_sse_espelho_diz_sim_a_toda_palavra_que_cobre"] == cont["tracos"]
              and cont["E5_nome_do_espelho_esta_escrito"] == cont["tracos"])
    saida = {
        "contrato": "BANCADA_DE_DERIVACAO_o_codigo_e_a_maquina_de_leitura_R1",
        "quando": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "o_que_decide": "se as equações da gerência para os dois leitores conjugados valem em todo traço pequeno",
        "o_que_nao_decide": "nada sobre a fronteira; nem que as equações sejam o sentido da frase",
        "o_que_um_negativo_significaria": "tipagem da gerência errada; não falsifica a teoria nem a frase",
        "limites": {"variaveis": N_VARS, "letras_por_clausula": MAX_LITS,
                    "clausulas": MAX_CLAUSULAS, "bits": MAX_BITS},
        "contagens": cont,
        "ponto_de_contradicao": ponto,
        "falhas": falhas[:20],
        "numero_de_falhas": len(falhas),
        "passou": passou,
    }
    destino = os.path.join(os.path.dirname(os.path.abspath(__file__)), "RESULTADO.json")
    tmp = destino + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fo:
        json.dump(saida, fo, ensure_ascii=False, indent=1)
    os.replace(tmp, destino)
    print(json.dumps({"passou": passou, "falhas": len(falhas), **cont}, ensure_ascii=False, indent=1))
    return 0 if passou else 1


if __name__ == "__main__":
    sys.exit(main())

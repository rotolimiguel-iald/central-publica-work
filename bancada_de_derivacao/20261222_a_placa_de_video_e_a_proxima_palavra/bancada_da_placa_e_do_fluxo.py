# -*- coding: utf-8 -*-
"""Bancada da placa e do fluxo (22/12/2026, gerência c1).

A PARTITURA (o que esta medida decide, o que não decide, e o que um negativo significaria)

Decide:
  T1  se as contas do módulo `OsPassosDoFluxo` estão exatas em fórmulas pequenas: a leitura do fluxo
      depois de K = teto((n + 1)·ln 2 / β_TGL) passos passa de 1/2 se e só se a fórmula tem Nome
      (conferido contra a busca exaustiva); e se K cresce em linha reta com n.
  T2  se a palavra sai letra a letra, com uma pergunta por letra ao bit do fluxo (a próxima letra),
      e se a palavra escrita cumpre a fórmula.
  T3  quanto custa um passo do fluxo quando o vetor tem uma casa por palavra: o tempo de um passo
      e o número de casas, em função de n.

Não decide:
  nada sobre toda fórmula; nada sobre máquina de fita; nada sobre a fronteira (`AFronteira`).
  Não diz se existe outro modo de guardar o vetor em poucas casas.

Um negativo em T1 ou T2 seria erro deste script ou do enunciado de quem escreveu o módulo; nunca
falsificação da frase do autor. T3 não tem negativo: é a medida de um custo.

β_TGL nunca é literal: é a constante de estrutura fina (CODATA 2018) vezes a raiz de e, em runtime.
"""
import json
import math
import os
import sys
import time

import numpy as np

ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
BETA_TGL = ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)
SEMENTE = 20261222


def formula_aleatoria(rng, n, m):
    """m cláusulas de três letras distintas, cada lado com sinal sorteado."""
    f = []
    for _ in range(m):
        letras = rng.choice(n, size=3, replace=False)
        sinais = rng.integers(0, 2, size=3)
        f.append([(int(v), bool(s)) for v, s in zip(letras, sinais)])
    return f


def energia(f, n):
    """E(x) = número de cláusulas violadas, para as 2^n palavras (a letra i é o bit i do índice)."""
    idx = np.arange(1 << n, dtype=np.uint32)
    e = np.zeros(1 << n, dtype=np.int32)
    for clausula in f:
        vale = np.zeros(1 << n, dtype=bool)
        for v, s in clausula:
            bit = ((idx >> np.uint32(v)) & np.uint32(1)).astype(bool)
            vale |= bit if s else ~bit
        e += ~vale
    return e


def passos_do_sentido(n):
    return math.ceil((n + 1) * math.log(2.0) / BETA_TGL)


def leitura(e, k):
    """A soma dos pesos (1 - β)^(k·E(x)) nas palavras: a leitura do fluxo depois de k passos."""
    return float(np.sum(np.power(1.0 - BETA_TGL, k * e.astype(np.float64))))


def cumpre(f, palavra):
    return all(any(palavra[v] == s for v, s in c) for c in f)


def t1(rng):
    linhas, falhas = [], 0
    for n in range(8, 23, 2):
        k = passos_do_sentido(n)
        for densidade in (3.4, 3.8, 4.8, 5.4):
            f = formula_aleatoria(rng, n, round(densidade * n))
            e = energia(f, n)
            tem_nome = bool((e == 0).any())
            nomes = int((e == 0).sum())
            lei = leitura(e, k)
            veredito = lei > 0.5
            ok = (veredito == tem_nome) and ((lei >= 1.0 - 1e-9) if tem_nome else (lei <= 0.5))
            falhas += 0 if ok else 1
            linhas.append({"n": n, "clausulas": len(f), "tem_nome": tem_nome, "nomes": nomes,
                           "passos": k, "leitura": lei, "ok": ok})
    return {"pontos": len(linhas), "falhas": falhas, "linhas": linhas}


def t2(rng):
    """A palavra letra a letra: a letra i fica 'True' se o bit do fluxo, no subcubo do prefixo com
    essa letra em True, diz que há Nome; senão fica 'False'. Uma pergunta por letra."""
    casos, falhas = [], 0
    for n in range(8, 17, 2):
        k = passos_do_sentido(n)
        for densidade in (3.2, 3.8, 4.2):
            f = formula_aleatoria(rng, n, round(densidade * n))
            e = energia(f, n)
            pesos = np.power(1.0 - BETA_TGL, k * e.astype(np.float64))
            tem_nome = bool((e == 0).any())
            valor, perguntas, palavra = 0, 0, []
            for i in range(n):
                perguntas += 1
                com_um = valor | (1 << i)
                bit = float(np.sum(pesos[com_um::(1 << (i + 1))])) > 0.5
                palavra.append(bit)
                if bit:
                    valor = com_um
            escrita_cumpre = cumpre(f, palavra)
            ok = (perguntas == n) and (escrita_cumpre == tem_nome)
            falhas += 0 if ok else 1
            casos.append({"n": n, "clausulas": len(f), "tem_nome": tem_nome, "perguntas": perguntas,
                          "a_palavra_cumpre": escrita_cumpre, "ok": ok})
    return {"pontos": len(casos), "falhas": falhas, "casos": casos}


def t3(rng):
    """O custo de um passo com uma casa por palavra: w <- w * fator, com 2^n casas."""
    linhas = []
    for n in range(14, 27, 2):
        e = rng.integers(0, 12, size=1 << n, dtype=np.int32)
        fator = np.power(1.0 - BETA_TGL, e.astype(np.float64))
        w = np.ones(1 << n, dtype=np.float64)
        repeticoes = 8
        t0 = time.perf_counter()
        for _ in range(repeticoes):
            w *= fator
        dt = (time.perf_counter() - t0) / repeticoes
        k = passos_do_sentido(n)
        linhas.append({"n": n, "casas": 1 << n, "bytes_do_vetor": 8 * (1 << n), "passos": k,
                       "segundos_por_passo": dt, "segundos_dos_passos": dt * k})
        del e, fator, w
    razoes = [linhas[i + 1]["segundos_por_passo"] / linhas[i]["segundos_por_passo"]
              for i in range(len(linhas) - 1) if linhas[i]["segundos_por_passo"] > 0]
    return {"linhas": linhas, "razao_do_tempo_a_cada_duas_letras": razoes}


def main():
    rng = np.random.default_rng(SEMENTE)
    inicio = time.perf_counter()
    r1 = t1(rng)
    r2 = t2(rng)
    r3 = t3(rng)
    passos = [{"n": n, "passos": passos_do_sentido(n),
               "passos_por_letra_mais_uma": passos_do_sentido(n) / (n + 1)} for n in (10, 20, 50, 100, 1000)]
    bytes_por_casa = 8
    maior_n_em_32_gb = max(n for n in range(1, 80) if bytes_por_casa * (1 << n) <= 32 * 10 ** 9)
    saida = {
        "semente": SEMENTE,
        "beta_tgl_em_runtime": BETA_TGL,
        "ln2_sobre_beta": math.log(2.0) / BETA_TGL,
        "T1_o_fluxo_le_o_sentido": r1,
        "T2_a_palavra_letra_a_letra": r2,
        "T3_o_custo_de_um_passo": r3,
        "os_passos_em_funcao_de_n": passos,
        "casas": {"bytes_por_casa": bytes_por_casa, "maior_n_que_cabe_em_32e9_bytes": maior_n_em_32_gb,
                  "casas_para_100_letras": str(1 << 100)},
        "segundos": time.perf_counter() - inicio,
    }
    aqui = os.path.dirname(os.path.abspath(__file__))
    destino = os.path.join(aqui, "RESULTADO_bancada_da_placa_e_do_fluxo.json")
    tmp = destino + ".tmp"
    with open(tmp, "w", encoding="utf-8") as h:
        json.dump(saida, h, ensure_ascii=False, indent=1)
    os.replace(tmp, destino)
    print("T1 pontos", r1["pontos"], "falhas", r1["falhas"])
    print("T2 pontos", r2["pontos"], "falhas", r2["falhas"])
    for linha in r3["linhas"]:
        print("T3 n", linha["n"], "casas", linha["casas"], "passos", linha["passos"],
              "s/passo %.6f" % linha["segundos_por_passo"], "s total %.2f" % linha["segundos_dos_passos"])
    print("razao a cada duas letras", ["%.2f" % r for r in r3["razao_do_tempo_a_cada_duas_letras"]])
    print("ln2/beta %.3f" % (math.log(2.0) / BETA_TGL), "| maior n em 32e9 bytes:", maior_n_em_32_gb)
    print("segundos %.1f" % saida["segundos"])
    return 0 if (r1["falhas"] == 0 and r2["falhas"] == 0) else 2


if __name__ == "__main__":
    sys.exit(main())

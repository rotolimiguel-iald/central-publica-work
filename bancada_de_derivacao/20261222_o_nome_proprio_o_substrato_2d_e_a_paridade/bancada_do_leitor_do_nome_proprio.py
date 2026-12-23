# -*- coding: utf-8 -*-
"""Bancada de derivacao de 22/12/2026, o elo seguinte: a formula com a tabela e' de novo formula.

A PARTITURA (o que cada medida decide, o que nao decide, e o que um negativo significaria)

O kernel ja' prova o enunciado para todos os casos (pedra de rascunho OLeitorDoNomeProprio). As
medidas abaixo recodificam, de forma independente, as DEFINICOES da pedra, e conferem em casos
pequenos que elas dizem o que a gerencia escreveu que dizem. Um negativo significa que a traducao
da linha de paridade em clausulas foi LIDA errada pela gerencia (erro de quem escreveu), e manda
corrigir a definicao ou a frase; nao e' medida da frase do autor nem da igualdade das classes.
Nenhuma destas medidas decide se o leitor do posto um corre na fita em tempo polinomial: isso
continua sem termo no kernel (AFronteira).

T6  A formula com a tabela. Cada linha (eixo a, valor b) entra com n + 1 letras auxiliares (as
    somas parciais s_0 .. s_n) e as clausulas: s_0 = 0; para cada letra t, s_{t+1} = s_t xor x_t
    quando o eixo tem a letra acesa (quatro clausulas de tres literais), ou s_{t+1} = s_t (duas
    clausulas de dois literais); e s_n = b.
    Confere, por forca bruta no cubo inteiro das letras novas:
      (a) o numero de Nomes da formula com a tabela e' o numero de Nomes da formula que servem a
          tabela;
      (b) todo Nome da formula com a tabela tem, nas n primeiras letras, um Nome da formula que
          serve a tabela, e, nas auxiliares, as somas parciais dele;
      (c) o numero de clausulas e' no maximo m + k (4 n + 2) e nenhuma clausula nova passa de
          tres literais;
      (d) quando a formula com a tabela tem um so' Nome, o leitor do posto um (letra i = existe
          Nome com a letra i verdadeira) le^, nas n primeiras letras, uma palavra de custo zero
          na formula.
    Decide: se as definicoes foram lidas certo. Nao decide tempo, nem constroi a placa.

T7  Os tamanhos pela conta do teorema (nao e' construcao). Para a familia das formulas de m
    clausulas de tres letras distintas sobre n letras, F = (8 C(n,3))^m:
      tabelas por altura t = 4 (piso(log2 F) + 1), e confere-se, com inteiros exatos, que
      F 13^t < 16^t; alturas de 0 a n + 2; leituras do posto um = (n + 3) t; cada leitura usa as
      n primeiras letras e uma conferencia na formula; a maior formula com tabela tem
      n + (n + 2)(n + 1) letras e ate' m + (n + 2)(4 n + 2) clausulas.
    Decide: a ordem de grandeza. Nao decide o custo de cada leitura na fita.
"""
import json
import math
import os
import random
import sys

SEMENTE = 20261222


def bit(x, i):
    return (x >> i) & 1


def mascaras(C):
    """Clausula como par de mascaras: violada sse todas as letras de pos=1 estao em 0 e todas as
    de pos=0 estao em 1."""
    mp = 0
    mn = 0
    for v, pos in C:
        if pos:
            mp |= 1 << v
        else:
            mn |= 1 << v
    return mp, mn


def nomes_de(phi, nletras):
    ms = [mascaras(C) for C in phi]
    out = []
    for x in range(1 << nletras):
        ok = True
        for mp, mn in ms:
            if (x & mp) == 0 and (x & mn) == mn:
                ok = False
                break
        if ok:
            out.append(x)
    return out


def paridade(x, eixo, n):
    s = 0
    for i in range(n):
        s ^= eixo[i] & bit(x, i)
    return s


def aux(n, j, t):
    # finProdFinEquiv (j, t) = t + (n + 1) * j, depois das n letras da formula
    return n + t + (n + 1) * j


def com_tabela(phi, n, E):
    psi = [list(C) for C in phi]
    for j, (eixo, b) in enumerate(E):
        psi.append([(aux(n, j, 0), 0)])
        for t in range(n):
            u, l, w = aux(n, j, t), t, aux(n, j, t + 1)
            if eixo[t]:
                psi += [[(u, 0), (l, 0), (w, 0)], [(u, 1), (l, 1), (w, 0)],
                        [(u, 1), (l, 0), (w, 1)], [(u, 0), (l, 1), (w, 1)]]
            else:
                psi += [[(u, 0), (w, 1)], [(u, 1), (w, 0)]]
        psi.append([(aux(n, j, n), b)])
    return psi


def t6():
    rng = random.Random(SEMENTE + 6)
    casos = 0
    falhas = {"a_contagem": 0, "b_restricao_e_somas": 0, "c_tamanho_e_largura": 0, "d_leitor": 0}
    posto_um = 0
    maior = {"letras_novas": 0}
    por_tamanho = []
    for n in (1, 2, 3, 4, 5):
        for k in (0, 1, 2, 3, 4):
            N = n + k * (n + 1)
            if N > 15:
                continue
            repeticoes = 40 if N <= 12 else 10
            feitos = 0
            for _ in range(repeticoes):
                m = rng.randrange(0, 2 * n + 2)
                phi = []
                for _c in range(m):
                    largura = rng.randrange(1, 4)
                    phi.append([(rng.randrange(n), rng.randrange(2)) for _l in range(largura)])
                E = [([rng.randrange(2) for _ in range(n)], rng.randrange(2)) for _ in range(k)]
                psi = com_tabela(phi, n, E)
                nomes_phi = nomes_de(phi, n)
                servem = [x for x in nomes_phi if all(paridade(x, e, n) == b for e, b in E)]
                nomes_psi = nomes_de(psi, N)
                casos += 1
                feitos += 1
                # (a)
                if len(nomes_psi) != len(servem):
                    falhas["a_contagem"] += 1
                # (b)
                for z in nomes_psi:
                    x = z & ((1 << n) - 1)
                    bom = x in servem
                    for j, (e, b) in enumerate(E):
                        s = 0
                        for t in range(n + 1):
                            if bit(z, aux(n, j, t)) != s:
                                bom = False
                            if t < n:
                                s ^= e[t] & bit(x, t)
                    if not bom:
                        falhas["b_restricao_e_somas"] += 1
                # (c)
                if len(psi) > m + k * (4 * n + 2) or any(len(C) > 3 for C in psi[m:]):
                    falhas["c_tamanho_e_largura"] += 1
                # (d)
                if len(nomes_psi) == 1:
                    posto_um += 1
                    lido = 0
                    for i in range(n):
                        if any(bit(z, i) == 1 for z in nomes_psi):
                            lido |= 1 << i
                    if lido not in nomes_phi:
                        falhas["d_leitor"] += 1
                if N > maior["letras_novas"]:
                    maior = {"letras": n, "linhas": k, "letras_novas": N, "clausulas": len(psi)}
            por_tamanho.append({"letras": n, "linhas": k, "letras_da_formula_com_a_tabela": N,
                                "casos": feitos})
    return {"casos": casos, "falhas": falhas, "casos_com_posto_um": posto_um,
            "maior_caso": maior, "por_tamanho": por_tamanho}


def t7():
    linhas = []
    for n in (20, 50, 100, 200):
        m = int(round(4.26 * n))
        F = (8 * math.comb(n, 3)) ** m
        piso = F.bit_length() - 1
        t = 4 * (piso + 1)
        assert F * 13 ** t < 16 ** t
        alturas = n + 3
        k = n + 2
        linhas.append({
            "letras": n, "clausulas": m,
            "piso_do_log2_do_numero_de_formulas": piso,
            "tabelas_por_altura": t,
            "confere_F_13_t_menor_que_16_t": True,
            "alturas": alturas,
            "leituras_do_posto_um": alturas * t,
            "letras_lidas_por_leitura": n,
            "decisoes_de_letra_ao_todo": alturas * t * n,
            "conferencias_na_formula": alturas * t,
            "maior_formula_com_tabela": {"linhas": k, "letras": n + k * (n + 1),
                                          "clausulas_no_maximo": m + k * (4 * n + 2)},
        })
    return {"pela_conta_do_teorema": linhas}


def main():
    saida = sys.argv[1] if len(sys.argv) > 1 else None
    res = {
        "bancada": "o leitor do nome proprio: a formula com a tabela e' de novo formula (22/12/2026)",
        "semente": SEMENTE,
        "T6_a_formula_com_a_tabela": t6(),
        "T7_os_tamanhos_pela_conta_do_teorema": t7(),
    }
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if saida:
        with open(saida + ".tmp", "w", encoding="utf-8", newline="\n") as f:
            f.write(txt + "\n")
        os.replace(saida + ".tmp", saida)
    print(txt)


if __name__ == "__main__":
    main()

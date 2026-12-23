# -*- coding: utf-8 -*-
"""Bancada de derivacao de 22/12/2026, o elo seguinte, segunda medida: basta reconhecer o posto
ate' um.

A PARTITURA (o que a medida decide, o que nao decide, e o que um negativo significaria)

O kernel ja' prova o enunciado para todos os casos (pedra de rascunho OLeitorDoNomeProprio,
teoremas com_mais_clausulas_ha_menos_nomes e reconhecer_o_posto_ate_um_basta). A medida abaixo
recodifica as definicoes, de forma independente, nos mesmos 670 casos da T6, e confere que elas
dizem o que a gerencia escreveu que dizem. Um negativo significa que a gerencia LEU errado o
enunciado (erro de quem escreveu) e manda corrigir a frase ou a definicao; nao e' medida da frase
do autor nem da igualdade das classes. A medida nao decide quanto custa, na fita, reconhecer o
posto ate' um: isso continua sem termo no kernel (AFronteira).

T8  O reconhecedor R diz se a formula tem Nome, e so' se compromete nas formulas de no maximo um
    Nome; fora disso responde o que o adversario quiser (sempre sim, sempre nao, ou um sorteio).
    A palavra lida tem, na letra l da formula, a resposta de R a pergunta "a formula com a tabela
    e a letra l afirmada tem Nome?".
    Confere, por forca bruta no cubo inteiro da formula com a tabela:
      (a) quando a formula com a tabela tem um so' Nome, nenhuma das n perguntas sai da promessa
          (cada uma tem zero ou um Nome), e a palavra lida tem custo zero na formula, com os tres
          adversarios;
      (b) clausula a mais nao cria Nome: com uma clausula sorteada a mais, e com cada clausula de
          uma letra, a contagem de Nomes nao sobe;
      (c) fora do posto um (dois Nomes ou mais), quantas vezes a palavra lida NAO e' Nome da
          formula: e' a conta do que a placa evita. Nao e' falha: a conferencia na formula recusa
          a palavra.
    Controle: um reconhecedor que mente DENTRO da promessa. A medida tem de acusar.
"""
import importlib.util
import json
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))


def carregar(nome_do_arquivo):
    spec = importlib.util.spec_from_file_location("bancada_t6", os.path.join(AQUI, nome_do_arquivo))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


B = carregar("bancada_do_leitor_do_nome_proprio.py")


def casos():
    """Os mesmos casos da T6: a mesma semente e a mesma ordem de sorteios."""
    rng = random.Random(B.SEMENTE + 6)
    for n in (1, 2, 3, 4, 5):
        for k in (0, 1, 2, 3, 4):
            N = n + k * (n + 1)
            if N > 15:
                continue
            repeticoes = 40 if N <= 12 else 10
            for _ in range(repeticoes):
                m = rng.randrange(0, 2 * n + 2)
                phi = []
                for _c in range(m):
                    largura = rng.randrange(1, 4)
                    phi.append([(rng.randrange(n), rng.randrange(2)) for _l in range(largura)])
                E = [([rng.randrange(2) for _ in range(n)], rng.randrange(2)) for _ in range(k)]
                yield n, k, N, phi, E


def reconhecedor(contagem, adversario, rng, mente_dentro=False):
    """Responde 'tem Nome?' para uma formula com `contagem` Nomes."""
    if contagem <= 1:
        honesto = contagem == 1
        return (not honesto) if mente_dentro else honesto
    if adversario == "sempre_sim":
        return True
    if adversario == "sempre_nao":
        return False
    return rng.randrange(2) == 1


def t8():
    rng_adv = random.Random(B.SEMENTE + 8)
    rng_cl = random.Random(B.SEMENTE + 88)
    adversarios = ("sempre_sim", "sempre_nao", "sorteio")
    total = 0
    posto_um = 0
    fora_da_promessa = 0
    falha_a = {a: 0 for a in adversarios}
    falha_b = {"clausula_sorteada": 0, "clausula_de_uma_letra": 0}
    fora_do_posto_um = 0
    nao_e_nome = {a: 0 for a in adversarios}
    controle_acusou = 0
    for n, k, N, phi, E in casos():
        total += 1
        psi = B.com_tabela(phi, n, E)
        nomes_phi = set(B.nomes_de(phi, n))
        n_psi = len(B.nomes_de(psi, N))
        # as n perguntas: a formula com a tabela e a letra l afirmada
        contagens = [len(B.nomes_de([[(l, 1)]] + psi, N)) for l in range(n)]
        # (b) clausula a mais nao cria Nome
        if any(c > n_psi for c in contagens):
            falha_b["clausula_de_uma_letra"] += 1
        largura = rng_cl.randrange(1, 4)
        C = [(rng_cl.randrange(N), rng_cl.randrange(2)) for _ in range(largura)]
        if len(B.nomes_de([C] + psi, N)) > n_psi:
            falha_b["clausula_sorteada"] += 1
        # a palavra lida, por adversario
        for a in adversarios:
            lido = 0
            for l in range(n):
                if reconhecedor(contagens[l], a, rng_adv):
                    lido |= 1 << l
            if n_psi == 1:
                if lido not in nomes_phi:
                    falha_a[a] += 1
            elif n_psi >= 2:
                if lido not in nomes_phi:
                    nao_e_nome[a] += 1
        if n_psi == 1:
            posto_um += 1
            fora_da_promessa += sum(1 for c in contagens if c > 1)
            # controle: o reconhecedor que mente dentro da promessa
            lido = 0
            for l in range(n):
                if reconhecedor(contagens[l], "sempre_sim", rng_adv, mente_dentro=True):
                    lido |= 1 << l
            if lido not in nomes_phi:
                controle_acusou += 1
        elif n_psi >= 2:
            fora_do_posto_um += 1
    return {
        "casos": total,
        "casos_com_posto_um": posto_um,
        "a_perguntas_fora_da_promessa_no_posto_um": fora_da_promessa,
        "a_falhas_da_palavra_lida_no_posto_um": falha_a,
        "b_falhas_clausula_a_mais_cria_nome": falha_b,
        "c_casos_com_dois_nomes_ou_mais": fora_do_posto_um,
        "c_palavra_lida_que_nao_e_nome_fora_do_posto_um": nao_e_nome,
        "controle_reconhecedor_que_mente_dentro_da_promessa": {
            "casos_com_posto_um": posto_um, "vezes_que_a_medida_acusou": controle_acusou},
    }


def main():
    saida = sys.argv[1] if len(sys.argv) > 1 else None
    r = t8()
    anterior = None
    caminho_t6 = os.path.join(AQUI, "RESULTADO_bancada_do_leitor_do_nome_proprio.json")
    if os.path.exists(caminho_t6):
        with open(caminho_t6, encoding="utf-8") as f:
            t6 = json.load(f)["T6_a_formula_com_a_tabela"]
        anterior = {"casos_da_T6": t6["casos"], "posto_um_da_T6": t6["casos_com_posto_um"],
                    "sao_os_mesmos_casos": t6["casos"] == r["casos"]
                    and t6["casos_com_posto_um"] == r["casos_com_posto_um"]}
    res = {
        "bancada": "basta reconhecer o posto ate' um (22/12/2026)",
        "semente": B.SEMENTE,
        "T8_basta_reconhecer_o_posto_ate_um": r,
        "conferencia_com_a_T6": anterior,
    }
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if saida:
        with open(saida + ".tmp", "w", encoding="utf-8", newline="\n") as f:
            f.write(txt + "\n")
        os.replace(saida + ".tmp", saida)
    print(txt)


if __name__ == "__main__":
    main()

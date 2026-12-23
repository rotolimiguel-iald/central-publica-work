# -*- coding: utf-8 -*-
"""Bancada de derivacao de 22/12/2026: o nome proprio, o substrato 2D e a paridade.

A PARTITURA (o que cada medida decide, o que nao decide, e o que um negativo significaria)

Todas as medidas abaixo conferem EQUACOES que a gerencia escreveu ao derivar a fala do autor,
antes de prova-las no kernel. Um negativo em qualquer uma delas significa que a equacao foi
ESCRITA ERRADA pela gerencia (erro de quem derivou), e manda corrigir o enunciado antes da
prova; nao e' medida da frase do autor nem da igualdade das classes. Nenhuma destas medidas
decide se a formula geral e' lida na fita em tempo polinomial: isso continua sem termo no
kernel (AFronteira).

T1  O custo como soma, sobre as clausulas, do produto das projecoes de paridade dos pares.
    Par = (letra dada pela palavra, sinal pedido pela formula); paridade do par na convencao
    do kernel (AParidadeDoPsibitEmH4.par): -1 quando os dois concordam, +1 quando discordam.
    Equacao: violada(C, x) = prod_{l em C} (1 + par_l)/2, e o produto aberto e' a soma de
    2^|C| paridades. Decide: se a identidade vale para toda forma de clausula (vazia, com
    literal repetido, com a letra e a sua negacao). Nao decide tempo.

T2  Sem oposto em letra nenhuma, a formula e' lida de graca: a palavra feita dos sinais com
    que cada letra aparece cumpre toda clausula nao vazia. E, na razao dura das formulas de
    tres letras ao acaso, quanto da formula a regra alcanca (com a regra repetida ate' parar).
    Decide: a regra como sera' escrita no kernel; e mede quanto ela alcanca. Nao decide a
    formula que sobra.

T3  O nome proprio pela paridade (o lema do isolamento de Valiant e Vazirani, 1986, contado
    por inteiro): para um conjunto S de nomes e k equacoes de paridade (eixo, valor) tiradas
    de TODAS as tabelas possiveis, U = numero de tabelas que deixam exatamente um nome.
    Equacoes: (a) 2^k * U + s(s-1) * 2^(n k) >= s * 2^k * 2^(n k);
              (b) se 2 s <= 2^k <= 4 s, entao 16 U >= 3 * (numero de tabelas).
    U e' contado EXATO (programacao dinamica sobre os subconjuntos sobreviventes).
    Decide: as duas desigualdades como serao escritas no kernel. Nao decide como achar o nome.

T4  O tamanho da placa ajustada, pela conta do teorema (nao e' construcao): quantas tabelas
    de paridade bastam para que TODA formula satisfazivel de um dado tamanho tenha nome
    proprio em alguma delas. Conta: cada tabela falha com fracao <= 13/16; com t tabelas por
    altura, falham no maximo (13/16)^t; bastam t com F * (13/16)^t < 1, F = numero de formulas.
    Decide: a ordem de grandeza da placa. Nao decide como ler o nome proprio.

T5  Com o nome proprio, cada letra do nome e' lida pela mesma soma do fluxo, sem fixar letra
    alguma antes: a letra i e' verdadeira sse a soma do fluxo da formula com a letra i posta
    e' >= 1, com os mesmos passos lineares (k > n ln 2 / beta_tgl). Decide: a equacao como
    sera' escrita. Nao reduz as 2^n celulas de cada soma.

beta_tgl e' calculado em runtime: ALPHA_FINE_CODATA_2018 * sqrt(e).
"""
import json
import math
import random
import sys
from collections import Counter

ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
BETA_TGL = ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)

SEMENTE = 20261222


def bit(x, i):
    return (x >> i) & 1


# ---------------------------------------------------------------- formulas
# literal = (var, pos) com pos em {0,1}; clausula = lista de literais; formula = lista de clausulas

def vale(lit, x):
    return bit(x, lit[0]) == lit[1]


def satisfeita(C, x):
    return any(vale(l, x) for l in C)


def custo(phi, x):
    return sum(0 if satisfeita(C, x) else 1 for C in phi)


def par_do_par(dado, pedido):
    """A paridade do par na convencao do kernel: sL * sV, com sL = -1 se o primeiro e' true,
    sV = +1 se o segundo e' true. Da' -1 quando os dois concordam."""
    sL = -1 if dado else 1
    sV = 1 if pedido else -1
    return sL * sV


def clausula_ao_acaso(rng, n, largura):
    return [(rng.randrange(n), rng.randrange(2)) for _ in range(largura)]


# ---------------------------------------------------------------- T1

def t1():
    rng = random.Random(SEMENTE + 1)
    pontos = 0
    falhas = 0
    formas = Counter()
    for _ in range(400):
        n = rng.randrange(1, 8)
        m = rng.randrange(0, 7)
        phi = [clausula_ao_acaso(rng, n, rng.randrange(0, 5)) for _ in range(m)]
        for C in phi:
            vs = [l[0] for l in C]
            if len(C) == 0:
                formas["vazia"] += 1
            elif len(set(C)) < len(C):
                formas["literal_repetido"] += 1
            elif len(set(vs)) < len(vs):
                formas["letra_e_negacao"] += 1
            else:
                formas["comum"] += 1
        for x in range(2 ** n):
            soma = 0
            for C in phi:
                pares = [par_do_par(bit(x, v), p) for (v, p) in C]
                # (a) o produto das projecoes (1 + par)/2, em inteiros: 2^|C| * violada
                prod = 1
                for q in pares:
                    prod *= (1 + q)
                viol = 0 if satisfeita(C, x) else 1
                if prod != (2 ** len(C)) * viol:
                    falhas += 1
                # (b) o produto aberto: soma de 2^|C| paridades
                aberto = 0
                for T in range(2 ** len(C)):
                    t = 1
                    for j in range(len(C)):
                        if (T >> j) & 1:
                            t *= pares[j]
                    aberto += t
                if aberto != prod:
                    falhas += 1
                soma += viol
                pontos += 2
            if soma != custo(phi, x):
                falhas += 1
            pontos += 1
    return {"pontos": pontos, "falhas": falhas, "formas_de_clausula": dict(formas)}


# ---------------------------------------------------------------- T2

def letras_com_os_dois_sinais(phi):
    sinais = {}
    for C in phi:
        for (v, p) in C:
            sinais.setdefault(v, set()).add(p)
    return sorted(v for v, s in sinais.items() if len(s) == 2), sinais


def t2():
    rng = random.Random(SEMENTE + 2)
    pontos = 0
    falhas = 0
    # (a) formulas sem oposto: a palavra dos sinais cumpre
    for _ in range(3000):
        n = rng.randrange(1, 13)
        sinal = [rng.randrange(2) for _ in range(n)]
        m = rng.randrange(0, 20)
        phi = []
        for _ in range(m):
            larg = rng.randrange(1, 5)
            phi.append([(v, sinal[v]) for v in (rng.randrange(n) for _ in range(larg))])
        _, sinais = letras_com_os_dois_sinais(phi)
        x = 0
        for v in range(n):
            # a palavra do teorema: verdadeira onde a letra aparece com o sinal positivo
            if 1 in sinais.get(v, set()):
                x |= 1 << v
        if custo(phi, x) != 0:
            falhas += 1
        pontos += 1
    # (b) a contrapositiva, por forca bruta: sem leitura => ha' clausula vazia ou letra com os dois sinais
    insat = 0
    for _ in range(3000):
        n = rng.randrange(1, 7)
        m = rng.randrange(1, 30)
        phi = [clausula_ao_acaso(rng, n, rng.randrange(0, 4)) for _ in range(m)]
        tem_nome = any(custo(phi, x) == 0 for x in range(2 ** n))
        if not tem_nome:
            insat += 1
            duplas, _ = letras_com_os_dois_sinais(phi)
            if not (any(len(C) == 0 for C in phi) or duplas):
                falhas += 1
        pontos += 1
    # (c) quanto a regra alcanca na razao dura (4,26 clausulas por letra, largura 3), repetida ate' parar
    alcance = []
    for n in (50, 200, 1000):
        fr_letras = []
        fr_claus = []
        for _ in range(20):
            m = int(round(4.26 * n))
            phi = []
            for _ in range(m):
                vs = rng.sample(range(n), 3)
                phi.append([(v, rng.randrange(2)) for v in vs])
            vivas = list(phi)
            lidas = 0
            while True:
                duplas, sinais = letras_com_os_dois_sinais(vivas)
                puras = {v: next(iter(s)) for v, s in sinais.items() if len(s) == 1}
                if not puras:
                    break
                lidas += len(puras)
                vivas = [C for C in vivas if not any(v in puras for (v, _) in C)]
            fr_letras.append(lidas / n)
            fr_claus.append(1 - len(vivas) / m)
        alcance.append({"letras": n, "fracao_media_de_letras_lidas_de_graca": sum(fr_letras) / len(fr_letras),
                        "fracao_media_de_clausulas_que_saem": sum(fr_claus) / len(fr_claus)})
    return {"pontos": pontos, "falhas": falhas, "formulas_sem_leitura_examinadas": insat,
            "alcance_na_razao_dura": alcance}


# ---------------------------------------------------------------- T3

def conta_exatamente_um(S, n, k):
    """U = numero de tabelas de k equacoes (eixo em 2^n, valor em 2) que deixam exatamente um ponto de S."""
    s = len(S)
    cheio = (1 << s) - 1
    linhas = Counter()
    for a in range(2 ** n):
        m1 = 0
        for idx, x in enumerate(S):
            if bin(x & a).count("1") & 1:
                m1 |= 1 << idx
        linhas[cheio & ~m1] += 1   # valor falso
        linhas[m1] += 1            # valor verdadeiro
    cont = {cheio: 1}
    for _ in range(k):
        novo = {}
        for sub, c in cont.items():
            for rm, mult in linhas.items():
                t = sub & rm
                novo[t] = novo.get(t, 0) + c * mult
        cont = novo
    U = sum(c for sub, c in cont.items() if bin(sub).count("1") == 1)
    N = (2 ** (n + 1)) ** k
    assert sum(cont.values()) == N
    return U, N


def t3():
    rng = random.Random(SEMENTE + 3)
    conjuntos = []
    # n = 3: todos os subconjuntos nao vazios
    for mask in range(1, 2 ** 8):
        conjuntos.append((3, [x for x in range(8) if (mask >> x) & 1], "todos_n3"))
    # n = 4, 5, 6: ao acaso, estruturados e nomes de formulas
    for n in (4, 5, 6):
        for _ in range(40):
            s = rng.randrange(1, min(2 ** n, 12) + 1)
            conjuntos.append((n, sorted(rng.sample(range(2 ** n), s)), "acaso"))
        for d in range(0, 4):  # subcubos de dimensao d
            conjuntos.append((n, list(range(2 ** d)), "subcubo"))
        for r in (1, 2):  # bolas de Hamming em torno do zero, cortadas a 12 pontos
            bola = [x for x in range(2 ** n) if bin(x).count("1") <= r][:12]
            conjuntos.append((n, bola, "bola"))
        achados = 0
        tent = 0
        while achados < 12 and tent < 4000:
            tent += 1
            m = rng.randrange(n, 6 * n)
            phi = []
            for _ in range(m):
                vs = rng.sample(range(n), 3)
                phi.append([(v, rng.randrange(2)) for v in vs])
            nomes = [x for x in range(2 ** n) if custo(phi, x) == 0]
            if 1 <= len(nomes) <= 12:
                conjuntos.append((n, nomes, "nomes_de_formula"))
                achados += 1
    casos = 0
    falhas_a = 0
    falhas_b = 0
    na_janela = 0
    menor = None
    for (n, S, tipo) in conjuntos:
        s = len(S)
        for k in range(0, n + 3):
            if (2 ** (n + 1)) ** k > 2 ** 44 and s > 10:
                continue
            U, N = conta_exatamente_um(S, n, k)
            casos += 1
            if (2 ** k) * U + s * (s - 1) * 2 ** (n * k) < s * (2 ** k) * 2 ** (n * k):
                falhas_a += 1
            if 2 * s <= 2 ** k <= 4 * s:
                na_janela += 1
                if 16 * U < 3 * N:
                    falhas_b += 1
                fr = U / N
                if menor is None or fr < menor["fracao"]:
                    menor = {"fracao": fr, "n": n, "s": s, "k": k, "tipo": tipo}
    return {"conjuntos": len(conjuntos), "casos": casos, "falhas_da_desigualdade_a": falhas_a,
            "casos_na_janela": na_janela, "falhas_da_desigualdade_b": falhas_b,
            "menor_fracao_na_janela": menor, "tres_dezesseis_avos": 3 / 16}


# ---------------------------------------------------------------- T4

def t4():
    linhas = []
    for n in (20, 50, 100, 200):
        m = int(round(4.26 * n))
        # numero de formulas de m clausulas de tres letras distintas: (8 * C(n,3))^m
        log2F = m * math.log2(8 * math.comb(n, 3))
        t = int(math.floor(log2F * math.log(2) / math.log(16 / 13))) + 1
        alturas = list(range(2, n + 3))
        bits = sum(t * k * (n + 1) for k in alturas)
        linhas.append({"letras": n, "clausulas": m, "log2_do_numero_de_formulas": log2F,
                       "tabelas_por_altura": t, "alturas": len(alturas), "bits_da_placa": bits,
                       "gigabytes": bits / 8 / 1e9})
    return {"placa_pela_conta_do_teorema": linhas}


# ---------------------------------------------------------------- T5

def t5():
    rng = random.Random(SEMENTE + 5)
    pontos = 0
    falhas = 0
    menor_margem = None
    feitos = []
    for n in (6, 8, 10, 12):
        k = int(math.floor(n * math.log(2) / BETA_TGL)) + 1
        for _ in range(6):
            xs = rng.randrange(2 ** n)
            phi = []
            vivos = list(range(2 ** n))
            while len(vivos) > 1:
                vs = rng.sample(range(n), 3)
                C = [(v, rng.randrange(2)) for v in vs]
                if not satisfeita(C, xs):
                    continue
                phi.append(C)
                vivos = [x for x in vivos if satisfeita(C, x)]
            assert vivos == [xs]
            custos = [custo(phi, x) for x in range(2 ** n)]
            for i in range(n):
                # o fluxo da formula com a letra i posta: uma clausula de uma letra a mais
                soma = 0.0
                for x in range(2 ** n):
                    c = custos[x] + (0 if bit(x, i) == 1 else 1)
                    soma += (1.0 - BETA_TGL) ** (k * c)
                lida = soma >= 1.0
                if lida != (bit(xs, i) == 1):
                    falhas += 1
                margem = abs(soma - 1.0) if not lida else soma - 1.0
                if not lida and (menor_margem is None or (1.0 - soma) < menor_margem):
                    menor_margem = 1.0 - soma
                pontos += 1
            feitos.append({"letras": n, "passos": k, "clausulas": len(phi), "celulas_por_soma": 2 ** n})
    return {"pontos": pontos, "falhas": falhas, "menor_folga_abaixo_de_um": menor_margem,
            "passos_por_letra": math.log(2) / BETA_TGL, "exemplos": feitos[:4]}


def main():
    saida = sys.argv[1] if len(sys.argv) > 1 else None
    res = {
        "bancada": "o nome proprio, o substrato 2D e a paridade (22/12/2026)",
        "beta_tgl_em_runtime": BETA_TGL,
        "semente": SEMENTE,
        "T1_custo_como_produto_das_projecoes_de_paridade": t1(),
        "T2_sem_oposto_a_formula_e_lida_de_graca": t2(),
        "T3_o_nome_proprio_pela_paridade": t3(),
        "T4_o_tamanho_da_placa_ajustada": t4(),
        "T5_com_o_nome_proprio_as_letras_sao_lidas_em_paralelo": t5(),
    }
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if saida:
        with open(saida + ".tmp", "w", encoding="utf-8", newline="\n") as f:
            f.write(txt + "\n")
        import os
        os.replace(saida + ".tmp", saida)
    print(txt)


if __name__ == "__main__":
    main()

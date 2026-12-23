# -*- coding: utf-8 -*-
"""Bancada numerica da frase «A máquina que dá nomes é a lagrangeana da TGL».

PARTITURA (lida ao autor antes de rodar)
  O que decide: se as contas escritas na pedra `APedraDaMaquina` (itens 25 a 32) estao exatas, por
    forca bruta em formulas pequenas, numa transcricao independente em Python das definicoes do Lean
    (`nomeDoPar`, `nomeia`, `paresDe`, `curtaDe`, `paresDaFormula`, `setasDaFormula`, a Lagrangiana
    na fita e a morte da letra).
  O que nao decide: nada sobre `AFronteira`; nenhuma contagem finita decide uma afirmacao sobre toda
    formula, e o kernel e' quem prova os itens. Tambem nao mede tempo de maquina de fita.
  O que um negativo significaria: erro de enunciado ou de transcricao de quem escreveu (a corrigir);
    nao seria falsificacao da frase do autor nem parede medida.
  Escolhas do desenho, ditas antes: semente fixa; letras e clausulas pequenas (ate' 4 letras, ate'
    5 lados); palavras de comprimento exato; o custo conta clausulas violadas com multiplicidade.

Lingua da fita: formula = lista de clausulas; clausula = lista de lados (indice, sinal); palavra =
lista de bits; um lado vale se o indice esta' na palavra e o bit e' o sinal.

uso: python -I -B -X utf8 bancada_da_maquina_que_da_nomes.py <saida.json>
"""
import itertools
import json
import os
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
SEMENTE = 20261221
rng = random.Random(SEMENTE)


def vale(bs, r):
    return r[0] < len(bs) and bs[r[0]] == r[1]


def cumpre(bs, C):
    return any(vale(bs, r) for r in C)


def verifica(f, bs):
    return all(cumpre(bs, C) for C in f)


def neg(r):
    return (r[0], not r[1])


def nome_do_par(m, p, q):
    return [[(m, False), p], [(m, False), q], [(m, True), neg(p), neg(q)]]


def nomeia(ns, m, f):
    for (p, q) in ns:
        f = nome_do_par(m, p, q) + f
        m += 1
    return f


def pares_de(m, a, b, R):
    out = []
    for c in R:
        out.append((neg(a), neg(b)))
        a, b, m = (m, False), c, m + 1
    return out


def curta_de(m, a, b, R):
    for c in R:
        a, b, m = (m, False), c, m + 1
    return [a, b]


def pares_da_formula(m, f):
    out = []
    for C in f:
        if len(C) >= 2:
            ps = pares_de(m, C[0], C[1], C[2:])
            out += ps
            m += len(ps)
    return out


def setas_da_formula(m, f):
    out = []
    for C in f:
        if len(C) >= 2:
            out.append(curta_de(m, C[0], C[1], C[2:]))
            m += len(pares_de(m, C[0], C[1], C[2:]))
        else:
            out.append(list(C))
    return out


def lagrangiana(f, bs, mu):
    tot = 0.0
    for C, u in zip(f, mu):
        v = 0.0 if cumpre(bs, C) else 1.0
        tot += v * (1.0 + u * v)
    return tot


def afirma(i, C):
    return (i, True) in C


def nega(i, C):
    return (i, False) in C


def tira(i, C):
    return [r for r in C if r[0] != i]


def morte(i, f):
    fica = [C for C in f if not afirma(i, C) and not nega(i, C)]
    A = [C for C in f if afirma(i, C) and not nega(i, C)]
    N = [C for C in f if nega(i, C) and not afirma(i, C)]
    return fica + [tira(i, C) + tira(i, D) for C in A for D in N]


def palavras(n):
    return [list(t) for t in itertools.product([False, True], repeat=n)]


def lado(m):
    return (rng.randrange(m), rng.random() < 0.5)


def clausula(m, kmax):
    return [lado(m) for _ in range(rng.randint(1, kmax))]


def formula(m, cmax, kmax):
    return [clausula(m, kmax) for _ in range(rng.randint(1, cmax))]


res = {"semente": SEMENTE, "testes": {}}
falhas = []


def registra(nome, pontos, ruins, extra=None):
    d = {"pontos": pontos, "violacoes": ruins}
    if extra:
        d.update(extra)
    res["testes"][nome] = d
    if ruins:
        falhas.append(nome)
    print("%-58s pontos %8d | violacoes %d" % (nome, pontos, ruins), extra if extra else "")


# T1 (itens 26 e 27): as tres clausulas valem <=> bit novo = produto; Lagrangiana zero <=> idem;
# a formula com o nome passa <=> a formula passa e o bit e' o produto.
m = 3
pts = ruins = 0
lados = [(i, s) for i in range(m) for s in (False, True)]
for p in lados:
    for q in lados:
        nm = nome_do_par(m, p, q)
        for bs in palavras(m + 1):
            prod = vale(bs, p) and vale(bs, q)
            a = verifica(nm, bs)
            mu = [rng.random() * 3 for _ in nm]
            z = lagrangiana(nm, bs, mu) == 0.0
            f = formula(m, 3, 3)
            c = verifica(nm + f, bs) == ((bs[m] == prod) and verifica(f, bs))
            pts += 1
            if not (a == (bs[m] == prod) and z == (bs[m] == prod) and c):
                ruins += 1
registra("T1 o nome e' o produto; a Lagrangiana do nome zera nele", pts, ruins)

# T2 (item 30): com o nome valendo, a negacao da letra nova vale <=> vale a negacao de um dos lados.
pts = ruins = 0
for p in lados:
    for q in lados:
        nm = nome_do_par(m, p, q)
        for bs in palavras(m + 1):
            if verifica(nm, bs):
                pts += 1
                if (bs[m] is False) != (vale(bs, neg(p)) or vale(bs, neg(q))):
                    ruins += 1
registra("T2 com o nome, dois lados sao um", pts, ruins)

# T3 (itens 28 e 29): toda lista de nomes (com nome de nome) guarda o numero de Nomes e o bit do zero.
pts = ruins = 0
for _ in range(400):
    m0 = rng.randint(2, 4)
    f = formula(m0, 4, 3)
    k = rng.randint(1, 3)
    ns, mm = [], m0
    for _ in range(k):
        ns.append((lado(mm), lado(mm)))     # letras ja' escritas: as da formula e as dos nomes antes
        mm += 1
    g = nomeia(ns, m0, f)
    a = sum(1 for bs in palavras(m0) if verifica(f, bs))
    b = sum(1 for bs in palavras(m0 + k) if verifica(g, bs))
    pts += 1
    if a != b:
        ruins += 1
registra("T3 toda lista de nomes guarda os Nomes (contagem igual)", pts, ruins)

# T4 (item 31): toda formula e' setas e nomes.
pts = ruins = 0
nomes_total = lados_alem = 0
tres = fora = 0
for _ in range(500):
    m0 = rng.randint(2, 4)
    f = formula(m0, 4, 5)
    ps = pares_da_formula(m0, f)
    st = setas_da_formula(m0, f)
    k = len(ps)
    nomes_total += k
    lados_alem += sum(max(0, len(C) - 2) for C in f)
    forma = nomeia(ps, m0, st)
    com_f = nomeia(ps, m0, f)
    ok = all(len(C) <= 2 for C in st) and k == sum(max(0, len(C) - 2) for C in f)
    terceiras = [nome_do_par(m0 + j, p, q)[2] for j, (p, q) in enumerate(ps)]
    for C in forma:
        if len(C) >= 3:
            tres += 1
            if C not in terceiras:
                fora += 1
    iguais = all(verifica(forma, bs) == verifica(com_f, bs) for bs in palavras(m0 + k))
    a = sum(1 for bs in palavras(m0) if verifica(f, bs))
    b = sum(1 for bs in palavras(m0 + k) if verifica(forma, bs))
    pts += 1
    if not (ok and iguais and a == b):
        ruins += 1
registra("T4 toda formula e' setas e nomes", pts, ruins,
         {"nomes_dados": nomes_total, "lados_alem_do_segundo": lados_alem,
          "clausulas_de_tres_lados_na_forma": tres, "dessas_fora_dos_nomes": fora})
if fora or nomes_total != lados_alem:
    falhas.append("T4 (contagens)")

# T5: morta a letra de cada nome (do ultimo ao primeiro), volta uma formula com os mesmos Nomes da
# formula dada; mede-se quantas clausulas voltam (sem afirmar nada sobre esse numero).
pts = ruins = 0
antes = depois = 0
for _ in range(300):
    m0 = rng.randint(2, 3)
    f = formula(m0, 3, 4)
    ps = pares_da_formula(m0, f)
    g = nomeia(ps, m0, setas_da_formula(m0, f))
    for j in reversed(range(len(ps))):
        g = morte(m0 + j, g)
    antes += len(f)
    depois += len(g)
    pts += 1
    if any(verifica(g, bs) != verifica(f, bs) for bs in palavras(m0)):
        ruins += 1
registra("T5 mortas as letras dos nomes, volta a formula (mesmos Nomes)", pts, ruins,
         {"clausulas_das_formulas": antes, "clausulas_depois_das_mortes": depois})

# T6: a conta de uma morte. custo(morte) = resto + alfa*delta; minimo nas duas faces = resto + min.
pts = ruins = maior = 0
for _ in range(1500):
    n = rng.randint(2, 4)
    f = formula(n, 6, 3)
    i = rng.randrange(n)
    A = [C for C in f if afirma(i, C) and not nega(i, C)]
    N = [C for C in f if nega(i, C) and not afirma(i, C)]
    F = [C for C in f if not afirma(i, C) and not nega(i, C)]
    mf = morte(i, f)
    for bs in palavras(n):
        r = sum(1 for C in F if not cumpre(bs, C))
        al = sum(1 for C in A if not cumpre(bs, tira(i, C)))
        de = sum(1 for C in N if not cumpre(bs, tira(i, C)))
        custo_morte = sum(1 for C in mf if not cumpre(bs, C))
        faces = []
        for b in (True, False):
            w = list(bs)
            w[i] = b
            faces.append(sum(1 for C in f if not cumpre(w, C)))
        pts += 1
        if custo_morte != r + al * de or min(faces) != r + min(al, de):
            ruins += 1
        if custo_morte > min(faces):
            maior += 1
registra("T6 a morte custa o produto; o minimo nas faces custa o minimo", pts, ruins,
         {"pontos_em_que_a_morte_custa_mais_que_o_minimo": maior})

# T7: o nome troca o produto pela soma, e a morte do nome devolve o produto.
pts = ruins = 0
soma_t = prod_t = 0
for _ in range(400):
    m0 = rng.randint(2, 3)
    A = [clausula(m0, 2) for _ in range(rng.randint(1, 4))]
    N = [clausula(m0, 2) for _ in range(rng.randint(1, 4))]
    produto = [C + D for C in A for D in N]
    soma = [[(m0, True)] + C for C in A] + [[(m0, False)] + D for D in N]
    soma_t += len(soma)
    prod_t += len(produto)
    volta = morte(m0, soma)
    mesmos = all(verifica(produto, bs) == any(verifica(soma, bs + [b]) for b in (False, True))
                 for bs in palavras(m0))
    pts += 1
    if not (volta == produto and mesmos):
        ruins += 1
registra("T7 o nome troca o produto pela soma; morto o nome, volta o produto", pts, ruins,
         {"clausulas_na_soma": soma_t, "clausulas_no_produto": prod_t})

res["veredito"] = "CONTAS_EXATAS_NAS_AMOSTRAS" if not falhas else "HA_CONTA_ERRADA: " + ", ".join(falhas)
res["o_que_nao_decide"] = "nada sobre AFronteira; o kernel e' quem prova os itens"
saida = sys.argv[1]
b = json.dumps(res, ensure_ascii=False, indent=1).encode("utf-8")
with open(saida + ".tmp", "wb") as fh:
    fh.write(b)
assert os.path.getsize(saida + ".tmp") == len(b)
os.replace(saida + ".tmp", saida)
print("veredito:", res["veredito"])

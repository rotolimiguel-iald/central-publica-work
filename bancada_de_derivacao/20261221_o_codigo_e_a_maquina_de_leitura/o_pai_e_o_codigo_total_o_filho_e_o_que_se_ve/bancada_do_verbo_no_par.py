# -*- coding: utf-8 -*-
"""BANCADA DE DERIVACAO, parte 5 (gerencia c1, 21/12/2026): o Verbo no par.

A frase do autor esta' no arquivo de bytes que comeca por OPERADOR_21dez_o_filho_e_a_projecao_inversa_do_pai
(work/cunhagens_13out). A tipagem posta 'a prova aqui: o Verbo no par e' o operador de H4

    V_P = esq P . dir conj(P)  +  esq (1 - P) . dir conj(1 - P),

com P a matriz de um Nome de dois niveis; a palavra de uma matriz z e' o vetor que ela escreve no par; o operador
do Nome e' nameOp P z = P z P + (1 - P) z (1 - P); a morada de P sao as matrizes z com nameOp P z = z.

O QUE ESTE TESTE DECIDE: se as equacoes abaixo valem, em aritmetica exata (racionais de Gauss), nos Nomes de
dois niveis da mesma familia finita das partes 3 e 4 (o vazio, o inteiro e as projecoes de posto um geradas pelos
vetores com entradas inteiras de Gauss de partes em -2..2):
  W1  V_P leva a palavra de z 'a palavra de nameOp P z (nas quatro matrizes unitarias; o resto e' linearidade);
  W2  V_P e' simetrico: <V x, y> = <x, V y> nos vetores da base;
  W3  V_P e' idempotente: V (V x) = V x nos vetores da base;
  W4  V_P cai nas palavras da morada (a imagem de cada vetor da base e' a palavra de uma matriz da morada) e
      devolve como sao as palavras da morada (nas imagens das quatro matrizes unitarias por nameOp P, que geram a
      morada);
  W5  V_P nao aumenta a norma (nas palavras das 256 matrizes de entradas em {0, 1, -1, i});
  W6  o traco de V_P (a dimensao da sua imagem, por W2 e W3) e' 2 quando o posto de P e' um, e 4 no vazio e no
      inteiro;
  W7  V_P se escreve com um lado so' (V_P = esq a para alguma matriz a, ou V_P = dir b para alguma b) se e so' se
      P e' o vazio ou o inteiro.
W2, W3 e W4 juntos dizem que V_P e' a projecao ortogonal de H4 sobre as palavras da morada.
O QUE NAO DECIDE: nada sobre a fronteira (AFronteira segue [OPEN]); nem que estas equacoes sejam o sentido da
frase; nem o que sao, fora da matematica, o Pai, o Filho e o Verbo: isso e' leitura do autor. Vale para dois
niveis, o tamanho de um fator do par.
O QUE UM NEGATIVO SIGNIFICARIA: erro da tipagem da gerencia (parede da minha escrita), nao falsificacao da frase
nem da teoria.

O par entra sem normalizar (|00> + |11>): a palavra de z tem por coordenadas as entradas de z.

Uso: python -I -B -X utf8 bancada_do_verbo_no_par.py
"""
import datetime
import itertools
import json
import os
from fractions import Fraction as F


class Q:
    """Racional de Gauss exato."""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re, self.im = F(re), F(im)

    def __add__(self, o):
        return Q(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return Q(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        return Q(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return Q(self.re, -self.im)

    def sobre(self, r):
        return Q(self.re / r, self.im / r)

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im

    def __hash__(self):
        return hash((self.re, self.im))

    def zero(self):
        return self.re == 0 and self.im == 0


Z, UM = Q(0), Q(1)
IDX = ((0, 0), (0, 1), (1, 0), (1, 1))
OMEGA = {p: (UM if p[0] == p[1] else Z) for p in IDX}


def soma(xs):
    s = Z
    for x in xs:
        s = s + x
    return s


def esq(a, x):
    return {(i, j): soma(a[i][k] * x[(k, j)] for k in (0, 1)) for (i, j) in IDX}


def dir_(b, x):
    return {(i, j): soma(b[j][k] * x[(i, k)] for k in (0, 1)) for (i, j) in IDX}


def conj(a):
    return tuple(tuple(v.conj() for v in row) for row in a)


def adj(a):
    return tuple(tuple(a[j][i].conj() for j in (0, 1)) for i in (0, 1))


def transp(a):
    return tuple(tuple(a[j][i] for j in (0, 1)) for i in (0, 1))


def mul(a, b):
    return tuple(tuple(soma(a[i][k] * b[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


def msoma(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in (0, 1)) for i in (0, 1))


def msub(a, b):
    return tuple(tuple(a[i][j] - b[i][j] for j in (0, 1)) for i in (0, 1))


def posto(a):
    if all(a[i][j].zero() for i in (0, 1) for j in (0, 1)):
        return 0
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    return 1 if det.zero() else 2


def interno(x, y):
    return soma(x[p].conj() * y[p] for p in IDX)


def vsoma(x, y):
    return {p: x[p] + y[p] for p in IDX}


ZERO2 = ((Z, Z), (Z, Z))
UM2 = ((UM, Z), (Z, UM))
UNIT = [tuple(tuple((UM if (i, j) == (r, c) else Z) for j in (0, 1)) for i in (0, 1)) for (r, c) in IDX]
BASE = [{p: (UM if p == q else Z) for p in IDX} for q in IDX]


def name_op(P, z):
    R = msub(UM2, P)
    return msoma(mul(mul(P, z), P), mul(mul(R, z), R))


def verbo_no_par(P, x):
    R = msub(UM2, P)
    return vsoma(esq(P, dir_(conj(P), x)), esq(R, dir_(conj(R), x)))


def matriz_da_palavra(w):
    """A matriz z com esq z OMEGA = w (o par sem normalizar: as coordenadas da palavra sao as entradas de z)."""
    return tuple(tuple(w[(i, j)] for j in (0, 1)) for i in (0, 1))


# --- a familia dos Nomes de dois niveis (a mesma das partes 3 e 4) ---
nomes = {ZERO2, UM2}
gauss = [Q(r, s) for r in range(-2, 3) for s in range(-2, 3)]
for x, y in itertools.product(gauss, repeat=2):
    n2 = x.re ** 2 + x.im ** 2 + y.re ** 2 + y.im ** 2
    if n2 == 0:
        continue
    v = (x, y)
    nomes.add(tuple(tuple((v[i] * v[j].conj()).sobre(n2) for j in (0, 1)) for i in (0, 1)))
nomes = sorted(nomes, key=lambda a: tuple((v.re, v.im) for row in a for v in row))

VAL = (Z, UM, Q(-1), Q(0, 1))
mats = [((m[0], m[1]), (m[2], m[3])) for m in itertools.product(VAL, repeat=4)]

res = {"nomes": len(nomes), "matrizes": len(mats)}
falhas = []


def conta(nome, ok, onde):
    res.setdefault(nome, 0)
    res[nome] += int(ok)
    if not ok:
        falhas.append((nome, onde))


um_lado_no_posto_um = um_lado_no_vazio_e_no_inteiro = 0
for n, P in enumerate(nomes):
    assert adj(P) == P and mul(P, P) == P, "a familia tem de ser de projecoes"
    r = posto(P)
    imagens = [verbo_no_par(P, e) for e in BASE]
    # W1: a palavra de z vai 'a palavra de nameOp P z
    conta("W1", all(verbo_no_par(P, esq(z, OMEGA)) == esq(name_op(P, z), OMEGA) for z in UNIT), n)
    # W2: simetrico
    conta("W2", all(interno(imagens[a], BASE[b]) == interno(BASE[a], imagens[b]) for a in range(4) for b in range(4)), n)
    # W3: idempotente
    conta("W3", all(verbo_no_par(P, w) == w for w in imagens), n)
    # W4: cai nas palavras da morada e devolve como sao as palavras da morada
    cai = all(name_op(P, matriz_da_palavra(w)) == matriz_da_palavra(w) for w in imagens)
    geradores = [name_op(P, z) for z in UNIT]
    assert all(name_op(P, g) == g for g in geradores)
    fixa = all(verbo_no_par(P, esq(g, OMEGA)) == esq(g, OMEGA) for g in geradores)
    conta("W4", cai and fixa, n)
    # W5: nao aumenta a norma
    ok5 = True
    for z in mats:
        w = esq(z, OMEGA)
        vw = verbo_no_par(P, w)
        if interno(vw, vw).re > interno(w, w).re:
            ok5 = False
            break
    conta("W5", ok5, n)
    # W6: o traco
    traco = soma(imagens[k][IDX[k]] for k in range(4))
    conta("W6", traco == Q(2 if r == 1 else 4), n)
    # W7: um lado so'
    a = matriz_da_palavra(imagens_omega := verbo_no_par(P, OMEGA))
    so_esq = all(imagens[k] == esq(a, BASE[k]) for k in range(4))
    b = transp(matriz_da_palavra(imagens_omega))
    so_dir = all(imagens[k] == dir_(b, BASE[k]) for k in range(4))
    um_lado = so_esq or so_dir
    if r == 1:
        um_lado_no_posto_um += int(um_lado)
    else:
        um_lado_no_vazio_e_no_inteiro += int(so_esq and so_dir)
    conta("W7", um_lado == (r != 1), n)

res["W7_posto_um_com_um_lado_so"] = um_lado_no_posto_um
res["W7_vazio_e_inteiro_com_um_lado_so"] = um_lado_no_vazio_e_no_inteiro
res["posto_um"] = sum(1 for P in nomes if posto(P) == 1)
res["falhas"] = len(falhas)
res["exemplos_de_falha"] = [list(map(str, f)) for f in falhas[:5]]
res["passou"] = (len(falhas) == 0)
res["quando"] = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
aqui = os.path.dirname(os.path.abspath(__file__))
saida = os.path.join(aqui, "RESULTADO_do_verbo_no_par.json")
tmp = saida + ".tmp"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
os.replace(tmp, saida)
print(json.dumps(res, ensure_ascii=False))
raise SystemExit(0 if res["passou"] else 1)

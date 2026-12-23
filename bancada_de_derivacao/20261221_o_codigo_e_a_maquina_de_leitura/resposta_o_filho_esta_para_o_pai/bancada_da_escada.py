# -*- coding: utf-8 -*-
"""BANCADA DE DERIVACAO, parte 3 (gerencia c1, 21/12/2026): a escada do Nome no par.

A frase do autor esta' no arquivo de bytes que comeca por OPERADOR_21dez_o_filho_esta_para_o_pai
(work/cunhagens_13out). A tipagem posta 'a prova aqui usa a letra anterior dele: o signo e' a forma da
matriz (o Nome objeto P, uma projecao P = P* = P.P); o referente e' o Nome lido (tr P sobre a dimensao);
a palavra e' o vetor que P escreve no par; o outro lado do espelho e' a conjugada de P no outro fator.

O QUE ESTE TESTE DECIDE: se as equacoes abaixo valem, em aritmetica exata (racionais de Gauss), em todos
os Nomes de dois niveis de uma familia finita (o vazio, o inteiro e as projecoes de posto um geradas pelos
vetores com entradas inteiras de Gauss de partes em -2..2) e, na E0, nas 256 matrizes de entradas em
{0, 1, -1, i}:
  E0  o espelho J devolve igual a palavra de uma matriz  <=>  a matriz e' autoadjunta;
  E1  a conjugada de P, no outro fator, escreve no par a mesma palavra que P;
  E2  o espelho J devolve igual a palavra de P;
  E3  a leitura da palavra de P no par e' tr P / 2, o Nome lido em dois niveis;
  E4  P num fator e a conjugada no outro sao o MESMO operador  <=>  P e' o vazio ou o inteiro;
  E5  posto de P igual a um  <=>  Nome lido igual a 1/2  <=>  os dois operadores sao diferentes;
  E6  (parede) o espelho nunca leva a palavra da face P 'a palavra da coface 1 - P.
O QUE NAO DECIDE: nada sobre a fronteira (AFronteira segue [OPEN]); nem que estas equacoes sejam o sentido
da frase; nem quem e' o Pai e quem e' o Filho: isso e' leitura do autor. Vale para dois niveis, o tamanho
de um fator do par; nao diz nada de Nomes maiores.
O QUE UM NEGATIVO SIGNIFICARIA: erro da tipagem da gerencia (parede da minha escrita), nao falsificacao da
frase nem da teoria. A E6 e' parede medida: registra o que o espelho do par NAO faz.

O par entra sem normalizar (|00> + |11>); a leitura E3 divide por 2 (a norma ao quadrado do par).

Uso: python -I -B -X utf8 bancada_da_escada.py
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
KETS = [{p: (UM if p == q else Z) for p in IDX} for q in IDX]


def soma(xs):
    s = Z
    for x in xs:
        s = s + x
    return s


def esq(a, x):
    return {(i, j): soma(a[i][k] * x[(k, j)] for k in (0, 1)) for (i, j) in IDX}


def dir_(b, x):
    return {(i, j): soma(b[j][k] * x[(i, k)] for k in (0, 1)) for (i, j) in IDX}


def J(x):
    return {(i, j): x[(j, i)].conj() for (i, j) in IDX}


def conj(a):
    return tuple(tuple(v.conj() for v in row) for row in a)


def adj(a):
    return tuple(tuple(a[j][i].conj() for j in (0, 1)) for i in (0, 1))


def mul(a, b):
    return tuple(tuple(soma(a[i][k] * b[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


def menos(a, b):
    return tuple(tuple(a[i][j] - b[i][j] for j in (0, 1)) for i in (0, 1))


def tr(a):
    return a[0][0] + a[1][1]


def posto(a):
    if all(a[i][j].zero() for i in (0, 1) for j in (0, 1)):
        return 0
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    return 1 if det.zero() else 2


def interno(x, y):
    return soma(x[p].conj() * y[p] for p in IDX)


def mesmo_operador(f, g):
    return all(f(k) == g(k) for k in KETS)


ZERO2 = ((Z, Z), (Z, Z))
UM2 = ((UM, Z), (Z, UM))

# --- a familia dos Nomes de dois niveis ---
nomes = {ZERO2, UM2}
gauss = [Q(r, s) for r in range(-2, 3) for s in range(-2, 3)]
for x, y in itertools.product(gauss, repeat=2):
    n2 = x.re ** 2 + x.im ** 2 + y.re ** 2 + y.im ** 2
    if n2 == 0:
        continue
    v = (x, y)
    P = tuple(tuple((v[i] * v[j].conj()).sobre(n2) for j in (0, 1)) for i in (0, 1))
    nomes.add(P)
nomes = sorted(nomes, key=lambda a: tuple((v.re, v.im) for row in a for v in row))

res = {"nomes": len(nomes), "posto": {0: 0, 1: 0, 2: 0}}
falhas = []
for P in nomes:
    assert adj(P) == P and mul(P, P) == P, "a familia tem de ser de projecoes"
    r = posto(P)
    res["posto"][r] += 1
    palavra = esq(P, OMEGA)
    e1 = dir_(conj(P), OMEGA) == palavra
    e2 = J(palavra) == palavra
    lido = interno(OMEGA, palavra).sobre(2)
    e3 = lido == tr(P).sobre(2)
    coincide = mesmo_operador(lambda k: esq(P, k), lambda k: dir_(conj(P), k))
    e4 = coincide == (P == ZERO2 or P == UM2)
    e5 = (r == 1) == (lido == Q(F(1, 2))) == (not coincide)
    e6 = J(palavra) != esq(menos(UM2, P), OMEGA)
    for nome, ok in (("E1", e1), ("E2", e2), ("E3", e3), ("E4", e4), ("E5", e5), ("E6", e6)):
        res.setdefault(nome, 0)
        res[nome] += int(ok)
        if not ok:
            falhas.append((nome, [[(str(v.re), str(v.im)) for v in row] for row in P]))

# --- E0, nas 256 matrizes ---
VAL = (Z, UM, Q(-1), Q(0, 1))
e0 = e0_auto = 0
mats = [((m[0], m[1]), (m[2], m[3])) for m in itertools.product(VAL, repeat=4)]
for a in mats:
    w = esq(a, OMEGA)
    fixa, auto = (J(w) == w), (adj(a) == a)
    e0 += int(fixa == auto)
    e0_auto += int(auto)
    if fixa != auto:
        falhas.append(("E0", [[(str(v.re), str(v.im)) for v in row] for row in a]))
res["E0"] = e0
res["E0_matrizes"] = len(mats)
res["E0_autoadjuntas"] = e0_auto

res["falhas"] = len(falhas)
res["exemplos_de_falha"] = falhas[:5]
res["passou"] = (len(falhas) == 0)
res["quando"] = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
res["posto"] = {str(k): v for k, v in res["posto"].items()}
aqui = os.path.dirname(os.path.abspath(__file__))
saida = os.path.join(aqui, "RESULTADO_da_escada.json")
tmp = saida + ".tmp"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
os.replace(tmp, saida)
print(json.dumps(res, ensure_ascii=False))
raise SystemExit(0 if res["passou"] else 1)

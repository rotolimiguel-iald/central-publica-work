# -*- coding: utf-8 -*-
"""BANCADA DE DERIVACAO, parte 4 (gerencia c1, 21/12/2026): o codigo total e o que se ve.

A frase do autor esta' no arquivo de bytes que comeca por OPERADOR_21dez_o_filho_e_a_projecao_inversa_do_pai
(work/cunhagens_13out). A tipagem posta 'a prova aqui: o codigo total e' a matriz (para um Nome, a projecao
P = P* = P.P); a palavra atribuida 'a matriz e' o vetor que ela escreve no par; o que se ve, quando medido, e'
a leitura dessa palavra pelo par; o posto e' o posto da matriz.

O QUE ESTE TESTE DECIDE: se as equacoes abaixo valem, em aritmetica exata (racionais de Gauss), nos Nomes de
dois niveis de uma familia finita (o vazio, o inteiro e as projecoes de posto um geradas pelos vetores com
entradas inteiras de Gauss de partes em -2..2) e, onde dito, nas 256 matrizes de entradas em {0, 1, -1, i}:
  V1  o que se ve, quando medido, e' o posto: a leitura da palavra de P no par e' posto(P) / 2;
  V2  dois Nomes tem a mesma leitura  <=>  tem o mesmo posto;
  V3  o codigo total e' invisivel 'a medida: ha' pares de Nomes DIFERENTES com a mesma leitura (contados);
  V4  o codigo so' se toca na palavra: Nomes diferentes escrevem palavras diferentes (e o mesmo nas 256
      matrizes);
  V5  a identidade de um exige a presenca do outro: leitura 1 <=> P inteiro; leitura 0 <=> P vazio;
      palavra igual ao par <=> P inteiro; palavra nula <=> P vazio;
  V6  medida do outro lado do espelho: a leitura da palavra da conjugada de P, no outro fator, e' o mesmo
      posto(P) / 2;
  V7  (parede) nas 256 matrizes: em todo idempotente o traco e' o posto; fora dos idempotentes ha' matrizes em
      que o traco NAO e' o posto (contadas). A medida so' representa o posto quando a matriz e' um posto.
O QUE NAO DECIDE: nada sobre a fronteira (AFronteira segue [OPEN]); nem que estas equacoes sejam o sentido da
frase; nem o que sao, fora da matematica, o Pai, o Filho e o Verbo: isso e' leitura do autor. Vale para dois
niveis, o tamanho de um fator do par.
O QUE UM NEGATIVO SIGNIFICARIA: erro da tipagem da gerencia (parede da minha escrita), nao falsificacao da frase
nem da teoria. V3 e V7 sao paredes medidas: registram o que a medida NAO ve.

O par entra sem normalizar (|00> + |11>); a leitura divide por 2 (a norma ao quadrado do par).

Uso: python -I -B -X utf8 bancada_do_que_se_ve.py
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
NULO = {p: Z for p in IDX}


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


def mul(a, b):
    return tuple(tuple(soma(a[i][k] * b[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


def tr(a):
    return a[0][0] + a[1][1]


def posto(a):
    if all(a[i][j].zero() for i in (0, 1) for j in (0, 1)):
        return 0
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    return 1 if det.zero() else 2


def interno(x, y):
    return soma(x[p].conj() * y[p] for p in IDX)


def chave(x):
    return tuple((x[p].re, x[p].im) for p in IDX)


ZERO2 = ((Z, Z), (Z, Z))
UM2 = ((UM, Z), (Z, UM))

# --- a familia dos Nomes de dois niveis (a mesma da parte 3) ---
nomes = {ZERO2, UM2}
gauss = [Q(r, s) for r in range(-2, 3) for s in range(-2, 3)]
for x, y in itertools.product(gauss, repeat=2):
    n2 = x.re ** 2 + x.im ** 2 + y.re ** 2 + y.im ** 2
    if n2 == 0:
        continue
    v = (x, y)
    nomes.add(tuple(tuple((v[i] * v[j].conj()).sobre(n2) for j in (0, 1)) for i in (0, 1)))
nomes = sorted(nomes, key=lambda a: tuple((v.re, v.im) for row in a for v in row))

res = {"nomes": len(nomes)}
falhas = []


def conta(nome, ok, onde):
    res.setdefault(nome, 0)
    res[nome] += int(ok)
    if not ok:
        falhas.append((nome, onde))


dados = []
for n, P in enumerate(nomes):
    assert adj(P) == P and mul(P, P) == P, "a familia tem de ser de projecoes"
    r = posto(P)
    palavra = esq(P, OMEGA)
    lido = interno(OMEGA, palavra).sobre(2)
    dados.append((P, r, palavra, lido))
    conta("V1", lido == Q(F(r, 2)), n)
    v5 = ((lido == UM) == (P == UM2)) and ((lido == Z) == (P == ZERO2)) \
        and ((palavra == OMEGA) == (P == UM2)) and ((palavra == NULO) == (P == ZERO2))
    conta("V5", v5, n)
    do_outro_lado = interno(OMEGA, dir_(conj(P), OMEGA)).sobre(2)
    conta("V6", do_outro_lado == Q(F(r, 2)), n)

pares = v2 = v3 = 0
for (P, r, _, lido), (P2, r2, _, lido2) in itertools.combinations(dados, 2):
    pares += 1
    v2 += int((lido == lido2) == (r == r2))
    v3 += int(P != P2 and lido == lido2)
res["pares_de_nomes"] = pares
res["V2"] = v2
if v2 != pares:
    falhas.append(("V2", "algum par"))
res["V3_pares_diferentes_com_a_mesma_leitura"] = v3
if v3 == 0:
    falhas.append(("V3", "nenhum par: a parede nao apareceu"))
res["V4_palavras_distintas_dos_nomes"] = len({chave(p) for (_, _, p, _) in dados})
if res["V4_palavras_distintas_dos_nomes"] != len(nomes):
    falhas.append(("V4", "nomes"))

# --- as 256 matrizes ---
VAL = (Z, UM, Q(-1), Q(0, 1))
mats = [((m[0], m[1]), (m[2], m[3])) for m in itertools.product(VAL, repeat=4)]
res["matrizes"] = len(mats)
res["V4_palavras_distintas_das_matrizes"] = len({chave(esq(a, OMEGA)) for a in mats})
if res["V4_palavras_distintas_das_matrizes"] != len(mats):
    falhas.append(("V4", "matrizes"))
idem = idem_ok = fora = fora_diferente = 0
for a in mats:
    e_posto = tr(a) == Q(posto(a))
    if mul(a, a) == a:
        idem += 1
        idem_ok += int(e_posto)
    else:
        fora += 1
        fora_diferente += int(not e_posto)
res["V7_idempotentes"] = idem
res["V7_idempotentes_com_traco_igual_ao_posto"] = idem_ok
res["V7_nao_idempotentes"] = fora
res["V7_nao_idempotentes_com_traco_diferente_do_posto"] = fora_diferente
if idem_ok != idem:
    falhas.append(("V7", "idempotente com traco diferente do posto"))
if fora_diferente == 0:
    falhas.append(("V7", "a parede nao apareceu"))

res["falhas"] = len(falhas)
res["exemplos_de_falha"] = [list(map(str, f)) for f in falhas[:5]]
res["passou"] = (len(falhas) == 0)
res["quando"] = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
aqui = os.path.dirname(os.path.abspath(__file__))
saida = os.path.join(aqui, "RESULTADO_do_que_se_ve.json")
tmp = saida + ".tmp"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
os.replace(tmp, saida)
print(json.dumps(res, ensure_ascii=False))
raise SystemExit(0 if res["passou"] else 1)

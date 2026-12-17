# -*- coding: utf-8 -*-
"""Bancada de derivacao (gerencia c1, 14/12/2026) para a fala do operador
«a instância é o traço, a linha é a fita, o código é a máquina e a expressão é a luz».

O QUE ESTA BANCADA DECIDE: se a TRANSCRICAO que a gerencia fez das frases em equacoes fecha na aritmetica, em formulas pequenas
sorteadas. O QUE NAO DECIDE: nada sobre custo, tempo polinomial ou a fronteira; nem substitui termo de kernel. UM NEGATIVO aqui
significaria que a transcricao da gerencia esta' errada, nao que a frase do operador e' falsa.

As equacoes (phi: CNF com n variaveis e m clausulas; v_c(x) = 1 se a atribuicao x viola a clausula c; E(x) = soma dos v_c(x)):
 E1  a instancia e' o traco:   tr_normalizado( prod_c (1 - e_c) ) = #Sol(phi) / 2^n      (e_c = projecao diagonal das que violam c)
 E4a a expressao, nao a enumeracao do traco:
       #Sol(phi) / 2^n = soma sobre S contido nas clausulas de (-1)^|S| * [S consistente] * 2^(-|vars(S)|)
 E4b Z(1) = coeficiente constante:  com Z(q) = soma_x q^E(x) e W(u) = soma_x prod_c (1 - u*v_c(x)):
       W(1) = Z(0) = [q^0] Z = #Sol(phi)   e   W(0) = Z(1) = 2^n   (u = 1 - q)
 E4c o bit do sentido (o enunciado do kernel, OBitDoSentido): no tempo t = (n+1) ln 2, com q = e^(-t) = 2^-(n+1):
       phi satisfazivel => Z(q) >= 1 ;  phi insatisfazivel => Z(q) <= 1/2
Aritmetica exata (fracoes). Semente fixa. Saida: RESULTADO.json ao lado."""
import itertools
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SEMENTE, N_FORMULAS = 20261214, 4000
rnd = random.Random(SEMENTE)


def sorteia():
    n = rnd.randint(1, 8)
    m = rnd.randint(0, 9)
    cl = []
    for _ in range(m):
        k = rnd.randint(1, min(3, n))
        vs = rnd.sample(range(n), k)
        cl.append(tuple((v, rnd.random() < 0.5) for v in vs))   # literal (variavel, sinal): satisfeito se x[v] == sinal
    return n, cl


def viola(c, x):
    return all(x[v] != s for v, s in c)


falhas = {"E1": 0, "E4a": 0, "E4b": 0, "E4c": 0}
n_sat = n_unsat = 0
maior_m = 0
for _ in range(N_FORMULAS):
    n, cl = sorteia()
    maior_m = max(maior_m, len(cl))
    xs = list(itertools.product((False, True), repeat=n))
    V = [[viola(c, x) for c in cl] for x in xs]
    E = [sum(r) for r in V]
    sol = sum(1 for e in E if e == 0)
    n_sat += sol > 0
    n_unsat += sol == 0
    # E1: normalized trace of the product of the diagonal projections (1 - e_c)
    diag = [1] * len(xs)
    for j in range(len(cl)):
        diag = [d * (0 if V[i][j] else 1) for i, d in enumerate(diag)]
    if Fraction(sum(diag), 2 ** n) != Fraction(sol, 2 ** n):
        falhas["E1"] += 1
    # E4a: inclusion-exclusion read from the SYNTAX of the formula (no enumeration of assignments)
    tot = Fraction(0)
    for r in range(len(cl) + 1):
        for S in itertools.combinations(range(len(cl)), r):
            req, ok = {}, True
            for j in S:
                for v, s in cl[j]:
                    need = not s                      # to violate the clause, x[v] must differ from the sign
                    if req.setdefault(v, need) != need:
                        ok = False
            if ok:
                tot += Fraction((-1) ** r, 2 ** len(req))
    if tot != Fraction(sol, 2 ** n):
        falhas["E4a"] += 1
    # E4b: Z in q and W in u = 1 - q
    coef = [sum(1 for e in E if e == k) for k in range(len(cl) + 1)]
    Z = lambda q: sum(Fraction(c) * (Fraction(q) ** k) for k, c in enumerate(coef))   # noqa: E731
    W = lambda u: sum(Fraction(1) * _prod(1 - Fraction(u) * (1 if vv else 0) for vv in row) for row in V)   # noqa: E731

    def _prod(it):
        p = Fraction(1)
        for a in it:
            p *= a
        return p
    if not (W(1) == Z(0) == coef[0] == sol and W(0) == Z(1) == 2 ** n and all(W(Fraction(a, 7)) == Z(1 - Fraction(a, 7)) for a in range(8))):
        falhas["E4b"] += 1
    # E4c: the bit of the sense
    q = Fraction(1, 2 ** (n + 1))
    z = Z(q)
    if (sol > 0 and not z >= 1) or (sol == 0 and not z <= Fraction(1, 2)):
        falhas["E4c"] += 1
res = {"semente": SEMENTE, "formulas": N_FORMULAS, "satisfaziveis": n_sat, "insatisfaziveis": n_unsat, "maior_numero_de_clausulas": maior_m,
       "falhas": falhas, "veredito": "AS_QUATRO_EQUACOES_FECHAM_NAS_FORMULAS_SORTEADAS" if not any(falhas.values()) else "TRANSCRICAO_DA_GERENCIA_NAO_FECHA",
       "o_que_decide": "so' a aritmetica da transcricao da gerencia; nada sobre custo, tempo polinomial ou a fronteira",
       "o_que_um_negativo_significaria": "erro da transcricao da gerencia, nao falsificacao da frase do operador"}
Path(__file__).with_name("RESULTADO.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))

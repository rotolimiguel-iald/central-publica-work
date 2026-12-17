# -*- coding: utf-8 -*-
"""Bancada de derivacao (gerencia c1, 14/12/2026) para a fala do operador «o coeficiente constante é betatlg».

A DERIVACAO TESTADA (transcricao da gerencia a partir do kernel selado da v417, TetelestaiStop):
  Z(s) = soma_x e^(-s*E(x)) = N0 + cauda(s), N0 = coeficiente constante = numero de leituras que cumprem a formula.
  No tempo de parada s* = n*ln2 + ln((1-beta)/beta) + delta:
  T1 (kernel, stop_decides)            SAT <=> Z(s*) >= 1
  T2 (kernel, stop_controls_residual)  com solucao: (1-beta)*Z(s*) <= N0  e  cauda <= beta*Z(s*)
  T3 (candidata da gerencia)           sem solucao: Z(s*) <= (beta/(1-beta))*e^(-delta), isto e', Z/(1+Z) < beta
  T4 (candidata da gerencia)           beta e' o SUPREMO exato das duas fracoes: na familia em que toda leitura que nao cumpre viola
                                       exatamente uma clausula, a fracao da cauda (com solucao unica) e a fracao Z/(1+Z) (sem solucao)
                                       tendem a beta quando n cresce e delta -> 0.
O QUE DECIDE: se essa transcricao fecha na aritmetica, com beta = alpha*sqrt(e) calculado aqui (nunca literal). NAO DECIDE: custo na fita,
tempo polinomial ou a fronteira; nem qual das leituras e' a do operador. UM NEGATIVO significaria erro da transcricao da gerencia."""
import itertools
import json
import math
import random
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
BETA = ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)
SEMENTE, N_FORMULAS = 20261214, 3000
rnd = random.Random(SEMENTE)
falhas = {"T1": 0, "T2": 0, "T3": 0}
n_sat = n_unsat = 0
pior_cauda = pior_nao = 0.0
for _ in range(N_FORMULAS):
    n = rnd.randint(1, 9)
    m = rnd.randint(0, 12)
    cl = [tuple((v, rnd.random() < 0.5) for v in rnd.sample(range(n), rnd.randint(1, min(3, n)))) for _ in range(m)]
    delta = rnd.choice((1e-9, 1e-3, 0.1, 1.0))
    s = n * math.log(2) + math.log((1 - BETA) / BETA) + delta
    E = [sum(1 for c in cl if all(x[v] != sg for v, sg in c)) for x in itertools.product((False, True), repeat=n)]
    N0 = sum(1 for e in E if e == 0)
    Z = sum(math.exp(-s * e) for e in E)
    if (N0 > 0) != (Z >= 1):
        falhas["T1"] += 1
    if N0 > 0:
        n_sat += 1
        if not ((1 - BETA) * Z <= N0 * (1 + 1e-12) and (Z - N0) <= BETA * Z * (1 + 1e-12)):
            falhas["T2"] += 1
        pior_cauda = max(pior_cauda, (Z - N0) / Z)
    else:
        n_unsat += 1
        if not (Z <= (BETA / (1 - BETA)) * math.exp(-delta) * (1 + 1e-12) and Z / (1 + Z) < BETA):
            falhas["T3"] += 1
        pior_nao = max(pior_nao, Z / (1 + Z))
# T4: the sharp family, in closed form (every non-solution violates exactly one clause)
t4 = []
for n in (1, 2, 4, 8, 16, 32, 64):
    q = 2.0 ** (-n) * (BETA / (1 - BETA)) * math.exp(-1e-12)
    cauda = (2.0 ** n - 1) * q
    t4.append({"n": n, "fracao_da_cauda_com_solucao_unica": cauda / (1 + cauda), "fracao_do_nao": (2.0 ** n * q) / (1 + 2.0 ** n * q)})
ok4 = abs(t4[-1]["fracao_da_cauda_com_solucao_unica"] - BETA) < 1e-9 and abs(t4[-1]["fracao_do_nao"] - BETA) < 1e-9 and all(
    x["fracao_da_cauda_com_solucao_unica"] <= BETA and x["fracao_do_nao"] <= BETA for x in t4)
res = {"beta_runtime": BETA, "semente": SEMENTE, "formulas": N_FORMULAS, "com_solucao": n_sat, "sem_solucao": n_unsat, "falhas": falhas,
       "maior_fracao_da_cauda_vista": pior_cauda, "maior_fracao_do_nao_vista": pior_nao, "T4_familia_justa": t4, "T4_ok": ok4,
       "veredito": "A_TRANSCRICAO_FECHA__BETA_E_O_SUPREMO_EXATO_DO_QUE_NAO_E_NOME_NA_PARADA" if (not any(falhas.values()) and ok4) else "TRANSCRICAO_DA_GERENCIA_NAO_FECHA",
       "o_que_decide": "so' a aritmetica da transcricao da gerencia; nada sobre custo na fita nem sobre qual leitura e' a do operador",
       "o_que_um_negativo_significaria": "erro da transcricao da gerencia, nao falsificacao da frase do operador"}
Path(__file__).with_name("RESULTADO.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "T4_familia_justa"}, ensure_ascii=False))
print("T4:", [(x["n"], round(x["fracao_da_cauda_com_solucao_unica"], 12), round(x["fracao_do_nao"], 12)) for x in t4])

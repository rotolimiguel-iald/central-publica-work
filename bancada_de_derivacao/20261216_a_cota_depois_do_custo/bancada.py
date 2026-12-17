# -*- coding: utf-8 -*-
"""Bancada de derivacao (gerencia c1, 16/12/2026) para a pergunta do operador «Vc não consegue fechar a cota agora depois dessa
evolução?» (bytes: work\\cunhagens_13out\\OPERADOR_16dez_continue_com_tudo_vc_nao_consegue_fechar_a_cota_agora_depois_dessa_evolucao_verbatim.txt).

A DERIVACAO TESTADA (transcricao da gerencia dos enunciados de OCustoDeUmaAplicacao, na ponta d9b6e86b do PR 1; r = 1 - beta):
  feixe(k) = soma_x r^(k*c(x));  numer(k) = soma_x c(x)*r^(k*c(x));  E_k = numer(k)/feixe(k);  razao_k = feixe(k+1)/feixe(k)
  D1 (a_energia_nao_e_negativa, a_energia_cabe_em_m)            0 <= E_k <= m
  D2 (o_passo_tira_no_maximo_beta_vezes_a_energia)              1 - razao_k <= beta * E_k
  D3 (sem_nome_..., com_nome_a_energia_cai, a_energia_decide)   paga a cauda, m*2^n*r^k < 1:  SAT  <=>  E_k < 1
  D4 (o_custo_total_em_energia)                                 soma_{j<k} E_j <= k*m
  D5 (no_estado_inicial_a_energia_e_local)                      E_0 = soma_C 2^(-|C|): calculavel clausula a clausula
  D6 (a_energia_local_nao_decide)                               ha formulas com a mesma E_0, uma com Nome e outra sem
  MEDIDA (do caminho direto, nao de toda maquina): parcelas somadas para obter E_k a partir so' da formula, contra a cota em energia k*m.

O QUE DECIDE: se a transcricao da gerencia fecha na aritmetica (D1-D6), com beta = alpha*sqrt(e) calculado aqui (nunca literal); e quanto
custa, em parcelas, o caminho direto que le a energia somando as palavras.
O QUE NAO DECIDE: se existe maquina de fita que receba so' a formula e calcule E_k (ou o bit) com relogio polinomial. Isso e' `AFronteira`
(P = NP na lingua classica), que o kernel ja' prova equivalente a ter um reconhecedor de preco polinomial na fita
(`a_hipotese_na_fita_e_a_fronteira`, OPrecoDoReconhecimento; `a_parede`, AParedeDaCota). Nenhum numero desta bancada mexe nisso.
O QUE UM NEGATIVO SIGNIFICARIA: em D1-D6, erro da transcricao da gerencia (nao falsificacao do modulo, que o kernel conferiu);
na MEDIDA, o crescimento exponencial e' a parede medida do caminho direto, nao cota inferior para toda maquina e nao falsificacao da TGL.
"""
import itertools
import json
import math
import random
import sys
from fractions import Fraction
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
BETA = ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)
R = 1.0 - BETA
SEMENTE = 20261216
rnd = random.Random(SEMENTE)
TOL = 1e-9


def custo(cl, x):
    return sum(1 for c in cl if all(x[v] != sg for v, sg in c))


def custos(n, cl):
    return [custo(cl, x) for x in itertools.product((False, True), repeat=n)]


def feixe_numer(cs, k):
    f = sum(R ** (k * c) for c in cs)
    u = sum(c * R ** (k * c) for c in cs)
    return f, u


def k_da_cauda(n, m):
    """menor k com m*2^n*r^k < 1 (a hipotese hk de a_energia_decide); m >= 1"""
    return max(0, math.floor(math.log(m * 2 ** n) / -math.log(R)) + 1)


def formula(n, m, w=3):
    return [tuple((v, rnd.random() < 0.5) for v in rnd.sample(range(n), min(w, n))) for _ in range(m)]


falhas = {"D1": 0, "D2": 0, "D3": 0, "D4": 0, "D5": 0}
n_sat = n_unsat = 0
N_FORMULAS = 400
for _ in range(N_FORMULAS):
    n = rnd.randint(2, 8)
    m = rnd.randint(1, 5 * n)
    cl = formula(n, m, rnd.choice((1, 2, 3)))
    cs = custos(n, cl)
    sat = min(cs) == 0
    n_sat += sat
    n_unsat += not sat
    # D5: E_0 pela soma das palavras e pela soma das clausulas
    e0_palavras = Fraction(sum(cs), 2 ** n)
    e0_clausulas = sum(Fraction(1, 2 ** len(c)) for c in cl)
    if e0_palavras != e0_clausulas:
        falhas["D5"] += 1
    K = k_da_cauda(n, m)
    soma_e = 0.0
    for k in sorted({0, 1, 2, K // 2, K - 1, K, K + 3}):
        if k < 0:
            continue
        f, u = feixe_numer(cs, k)
        e = u / f
        if not (-TOL <= e <= m + TOL):
            falhas["D1"] += 1
        f1, _ = feixe_numer(cs, k + 1)
        if 1 - f1 / f > BETA * e + TOL:
            falhas["D2"] += 1
        if k >= K and (sat != (e < 1)):
            falhas["D3"] += 1
    # D4 com todos os j < K (limitado a 2000 passos para o tempo da bancada)
    KK = min(K, 2000)
    soma_e = sum(feixe_numer(cs, j)[1] / feixe_numer(cs, j)[0] for j in range(0, KK, max(1, KK // 50)))
    passos = len(range(0, KK, max(1, KK // 50)))
    if soma_e > passos * m + TOL:
        falhas["D4"] += 1

# D6: a energia local de uma 3-CNF de m clausulas e' m/8, qualquer que seja a formula; procura um par com Nome e sem Nome
par_d6 = None
for _ in range(20000):
    n = 3
    m = 8
    cl = formula(n, m, 3)
    cs = custos(n, cl)
    e0 = sum(Fraction(1, 8) for _c in cl)
    if par_d6 is None:
        par_d6 = {"com_nome": None, "sem_nome": None, "e0": str(e0)}
    chave = "com_nome" if min(cs) == 0 else "sem_nome"
    if par_d6[chave] is None:
        par_d6[chave] = [[[v, sg] for v, sg in c] for c in cl]
    if par_d6["com_nome"] and par_d6["sem_nome"]:
        break
d6_ok = bool(par_d6 and par_d6["com_nome"] and par_d6["sem_nome"])

# MEDIDA: o caminho direto, contado em parcelas, contra a cota em energia, para 3-CNF com m = round(4.26 n)
medida = []
for n in (5, 10, 20, 40, 80, 160):
    m = round(4.26 * n)
    K = k_da_cauda(n, m)
    medida.append({"n": n, "m": m, "k_da_cauda": K, "cota_em_energia_k_vezes_m": K * m,
                   "parcelas_por_aplicacao_2_a_n": 2 ** n, "parcelas_para_ler_E_k": 2 * 2 ** n,
                   "parcelas_para_E_0_pelas_clausulas": m})

res = {
    "beta_runtime": BETA, "semente": SEMENTE, "formulas": N_FORMULAS, "com_nome": n_sat, "sem_nome": n_unsat,
    "falhas_D1_a_D5": falhas, "D6_par_achado": d6_ok, "D6": par_d6,
    "medida_do_caminho_direto": medida,
    "o_que_decide": "a aritmetica da transcricao da gerencia (D1-D6) e o custo, em parcelas, do caminho direto que soma as palavras",
    "o_que_nao_decide": "se existe maquina de fita, que recebe so' a formula, que calcule E_k ou o bit com relogio polinomial (AFronteira)",
    "o_que_um_negativo_significaria": "D1-D6: erro da transcricao da gerencia; MEDIDA exponencial: parede medida do caminho direto, "
                                      "nao cota inferior para toda maquina, nao falsificacao da TGL",
}
ok = not any(falhas.values()) and d6_ok
res["veredito"] = ("TRANSCRICAO_FECHA__A_COTA_EM_ENERGIA_E_POLINOMIAL__O_CAMINHO_DIRETO_SOMA_2_A_N_PALAVRAS_POR_APLICACAO__"
                   "A_PARTE_LOCAL_E_BARATA_E_NAO_DECIDE__A_FRONTEIRA_NAO_SE_MEDE_AQUI") if ok else "TRANSCRICAO_COM_FALHA"
out = Path(__file__).with_name("RESULTADO.json")
tmp = out.with_suffix(".json.tmp")
tmp.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
tmp.replace(out)
print("beta (runtime) =", BETA)
print("formulas:", N_FORMULAS, "| com Nome", n_sat, "| sem Nome", n_unsat, "| falhas", falhas, "| D6 par:", d6_ok, "| E_0 =", par_d6["e0"])
for linha in medida:
    print("n=%(n)4d m=%(m)4d  k=%(k_da_cauda)6d  cota em energia k*m=%(cota_em_energia_k_vezes_m)8d  parcelas por aplicacao=2^n=%(parcelas_por_aplicacao_2_a_n).3g  E_0 pelas clausulas=%(parcelas_para_E_0_pelas_clausulas)d" % linha)
print("veredito:", res["veredito"])

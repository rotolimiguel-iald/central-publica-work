# -*- coding: utf-8 -*-
"""
Conferencia numerica (so stdlib) das identidades usadas na derivacao independente
DERIVACAO_INDEPENDENTE_sonnet.md. Nada aqui e prova: e teste de sanidade das formulas.

Convencoes (as do modulo OCustoDeUmaAplicacao):
  c(x)   = numero de clausulas violadas por x            (custoCNF)
  N_j    = #{x : c(x) = j}                               (histograma do custo)
  feixe  = sum_x r^(k c(x)) = sum_j N_j r^(k j)          (AMargemEOAcoplamento.feixe)
  numer  = sum_x c(x) r^(k c(x))
  E_k    = numer / feixe                                 (OCustoDeUmaAplicacao.energia)
  rho_k  = feixe(k+1) / feixe(k)                         (razao)
beta nunca literal: beta_TGL = alpha * sqrt(e), calculado aqui em runtime (alpha CODATA 2018).
Tambem se roda beta = 1/4 (qualquer beta em (0,1) serve para as identidades).
"""
import json
import math
import random
import sys
from decimal import Decimal, getcontext

getcontext().prec = 90

ALPHA_CODATA_2018 = Decimal("7.2973525693e-3")


def beta_tgl():
    return ALPHA_CODATA_2018 * Decimal(1).exp().sqrt()


def hist(n, clauses):
    """histograma N_j e volumes por clausula; atribuicao x e inteiro de n bits."""
    N = {}
    vol = [0] * len(clauses)
    for x in range(1 << n):
        c = 0
        for i, C in enumerate(clauses):
            ok = False
            for (v, p) in C:
                if bool((x >> v) & 1) == p:
                    ok = True
                    break
            if not ok:
                c += 1
                vol[i] += 1
        N[c] = N.get(c, 0) + 1
    return N, vol


def feixe_numer(N, r, k):
    t = r ** k
    z = Decimal(0)
    num = Decimal(0)
    for j, nj in N.items():
        tj = t ** j
        z += nj * tj
        num += j * nj * tj
    return z, num


def rodar(nome, n, clauses, beta):
    m = len(clauses)
    N, vol = hist(n, clauses)
    jstar = min(N)
    N0 = N.get(0, 0)
    sat = N0 > 0
    r = Decimal(1) - beta
    ln2 = math.log(2)
    b = float(beta)
    # prazo linear (o_prazo_linear) e a cauda do modulo novo (m 2^n r^K < 1)
    K0 = math.ceil((n * ln2 + math.log(2 / b)) / b)
    K1 = 0
    while Decimal(m) * Decimal(2) ** n * r ** K1 >= 1:
        K1 += 1
    K = max(K0, K1)
    lnr = float(-r.ln())
    soma_E = 0.0
    viol = []
    prev_E = None
    mono = True
    for k in range(K + 1):
        z, num = feixe_numer(N, r, k)
        z1, _ = feixe_numer(N, r, k + 1)
        E = num / z
        rho = z1 / z
        # Bernoulli do modulo: 1 - rho <= beta E
        if not (1 - rho <= beta * E + Decimal("1e-60")):
            viol.append(("bernoulli", k))
        # Jensen: -ln rho <= E (-ln r)
        if not (float(-rho.ln()) <= float(E) * lnr + 1e-12):
            viol.append(("jensen", k))
        if prev_E is not None and E > prev_E + Decimal("1e-60"):
            mono = False
        prev_E = E
        if k < K:
            soma_E += float(E)
    zK, numK = feixe_numer(N, r, K)
    EK = numK / zK
    zK0, _ = feixe_numer(N, r, 0)
    E0, _n0 = feixe_numer(N, r, 0)
    E0 = _n0 / E0
    E0_local = Decimal(sum(vol)) / Decimal(2 ** n)
    LB = (n * ln2 - math.log(float(zK))) / lnr
    UB = K * m
    out = {
        "nome": nome, "n": n, "m": m, "beta": float(beta), "K": K, "K_prazo_linear": K0,
        "K_cauda_m2nrK": K1, "SAT": sat, "N0": N0, "jstar_min_clausulas_violadas": jstar,
        "feixe_K": float(zK), "feixe_K_ge_1": bool(zK >= 1), "E_K": float(EK),
        "E_K_lt_1": bool(EK < 1), "E_K_menos_jstar": float(EK - jstar),
        "decide_ok_feixe": bool((zK >= 1) == sat), "decide_ok_energia": bool((EK < 1) == sat),
        "E0": float(E0), "E0_local_soma_volumes_sobre_2n": float(E0_local),
        "E0_igual_local": bool(abs(E0 - E0_local) < Decimal("1e-50")),
        "soma_E_k_lt_K": soma_E, "limite_inferior_info": LB, "limite_superior_Km": UB,
        "sanduiche_ok": bool(LB - 1e-9 <= soma_E <= UB + 1e-9),
        "E_nao_cresce_em_k": mono, "violacoes_bernoulli_jensen": viol,
        "trabalho_forca_bruta_2n_vezes_m": (2 ** n) * m,
        "trabalho_dado_o_histograma_K_vezes_m1": K * (m + 1),
    }
    if sat:
        out["E_K_cota_m2nrK"] = float(Decimal(m) * Decimal(2) ** n * r ** K)
    return out


def formula_aleatoria(rng, n, m, w):
    clauses = []
    for _ in range(m):
        vs = rng.sample(range(n), w)
        clauses.append([(v, rng.random() < 0.5) for v in vs])
    return clauses


def main():
    rng = random.Random(20261216)
    # semPar / comPar de ORelogioDoPareamento (n = 2, quatro clausulas de dois lados)
    sem = [[(0, True), (1, True)], [(0, False), (1, False)], [(0, True), (1, False)], [(0, False), (1, True)]]
    com = [[(0, True), (1, True)], [(0, False), (1, False)], [(0, True), (1, True)], [(0, False), (1, False)]]
    instancias = [("semPar(n=2,sem Nome)", 2, sem), ("comPar(n=2,com Nome)", 2, com)]
    instancias.append(("3-CNF n=12 m=30", 12, formula_aleatoria(rng, 12, 30, 3)))
    instancias.append(("3-CNF n=12 m=60", 12, formula_aleatoria(rng, 12, 60, 3)))
    instancias.append(("3-CNF n=14 m=75", 14, formula_aleatoria(rng, 14, 75, 3)))
    instancias.append(("2-CNF n=12 m=30", 12, formula_aleatoria(rng, 12, 30, 2)))
    instancias.append(("2-CNF n=14 m=45", 14, formula_aleatoria(rng, 14, 45, 2)))
    betas = [("beta=1/4", Decimal(1) / Decimal(4)), ("beta_TGL=alpha*sqrt(e)", beta_tgl())]
    resultados = []
    for nome, n, cl in instancias:
        for bn, bv in betas:
            res = rodar(nome + " | " + bn, n, cl, bv)
            resultados.append(res)
    with open(sys.argv[1] if len(sys.argv) > 1 else "verifica_numerica_sonnet_saida.json", "w", encoding="utf-8") as f:
        json.dump(resultados, f, ensure_ascii=False, indent=1)
    cab = ("instancia", "SAT", "j*", "K", "E_K", "E_K-j*", "dec(feixe)", "dec(E)", "E0=local", "LB<=sum<=UB", "viol")
    print(" | ".join(cab))
    for r in resultados:
        print(" | ".join(str(x) for x in (
            r["nome"], r["SAT"], r["jstar_min_clausulas_violadas"], r["K"], round(r["E_K"], 6),
            round(r["E_K_menos_jstar"], 6), r["decide_ok_feixe"], r["decide_ok_energia"],
            r["E0_igual_local"], (round(r["limite_inferior_info"], 1), round(r["soma_E_k_lt_K"], 1), r["limite_superior_Km"]),
            len(r["violacoes_bernoulli_jensen"]))))


if __name__ == "__main__":
    main()

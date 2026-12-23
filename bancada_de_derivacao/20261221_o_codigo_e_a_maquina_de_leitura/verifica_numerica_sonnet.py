# -*- coding: utf-8 -*-
"""Verificação numérica/simbólica pequena (sonnet, 21/12/2026) das equações derivadas da frase do operador
«o próprio código sendo a máquina de leitura, porque não existe código sem leitor». Python puro (sem numpy).

O QUE ESTE TESTE DECIDE: se as equações que escrevi (as mesmas dos candidatos Lean em Candidatas_sonnet_21dez.lean)
estão transcritas sem erro, em tamanhos pequenos (até 4 letras; matrizes 2x2; |A| <= 3).
O QUE NÃO DECIDE: não prova nada (a prova é o Lean); não toca `AFronteira`; não mede custo de fita; não testa a
leitura teológica; não é teste com a natureza.
O QUE UM NEGATIVO SIGNIFICARIA: erro de transcrição da minha equação (ou do enunciado Lean), nunca falsificação da
frase do operador nem da TGL. Positivo = coerência da transcrição em tamanhos pequenos, não confirmação.
β_TGL é calculado em runtime: α (CODATA 2018) vezes sqrt(e). Nenhum literal de β.
"""
import itertools
import json
import math
import os
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
BETA_TGL = ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)
R_PASSO = 1.0 - BETA_TGL  # o passo 1 - beta
out = {"beta_tgl_runtime": BETA_TGL, "testes": {}}


# ---------- B: o traço sem leitura é dispersão; com leitura separa ----------
def custo(phi, x):
    return sum(0 if any(x[v] == p for v, p in C) else 1 for C in phi)  # cláusula vazia nunca satisfeita


def feixe(phi, n, r, k):
    return sum(r ** (k * custo(phi, x)) for x in itertools.product([False, True], repeat=n))


def nomes(phi, n):
    return sum(1 for x in itertools.product([False, True], repeat=n) if custo(phi, x) == 0)


random.seed(21)
tb = {"formulas": 0, "k0_igual_2n": True, "leitura_decide": True, "casos_sat": 0, "casos_unsat": 0}
for n in (1, 2, 3, 4):
    k = math.floor(n * math.log(2) / (-math.log(R_PASSO))) + 1
    assert (2 ** n) * R_PASSO ** k < 1
    for _ in range(40):
        m = random.randint(0, 6)
        phi = [[(random.randrange(n), random.random() < 0.5) for _ in range(random.randint(0, 3))] for _ in range(m)]
        tb["formulas"] += 1
        if abs(feixe(phi, n, R_PASSO, 0) - 2 ** n) > 1e-9:
            tb["k0_igual_2n"] = False
        sat = nomes(phi, n) > 0
        tb["casos_sat" if sat else "casos_unsat"] += 1
        if sat != (feixe(phi, n, R_PASSO, k) >= 1 - 1e-12):
            tb["leitura_decide"] = False
out["testes"]["B_dispersao_e_leitura"] = tb


# ---------- C: o par em H4 = C^2 (x) C^2 no vetor de Bell (Python puro) ----------
def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def kron(A, B):
    n, m = len(A), len(B)
    return [[A[i // m][j // m] * B[i % m][j % m] for j in range(n * m)] for i in range(n * m)]


I2 = [[1, 0], [0, 1]]
S = 1 / math.sqrt(2)
Om = [S, 0, 0, S]  # índice (i,j) -> 2i+j


def esq(a):
    return kron(a, I2)


def dir_(b):
    return kron(I2, b)


def vdot(u, v):
    return sum(complex(x).conjugate() * y for x, y in zip(u, v))


def close(u, v, tol=1e-9):
    if isinstance(u, (list, tuple)):
        return all(close(x, y, tol) for x, y in zip(u, v))
    return abs(u - v) < tol


def J(v):  # (J x)(i,j) = conj(x(j,i))
    return [complex(v[2 * j + i]).conjugate() for i in range(2) for j in range(2)]


def T(a):
    return [[a[0][0], a[1][0]], [a[0][1], a[1][1]]]


def dag(a):
    return [[complex(a[j][i]).conjugate() for j in range(2)] for i in range(2)]


def rank(M, tol=1e-9):
    M = [[complex(x) for x in r] for r in M]
    rk, rows, cols = 0, len(M), len(M[0])
    for c in range(cols):
        p = max(range(rk, rows), key=lambda i: abs(M[i][c]), default=None)
        if p is None or abs(M[p][c]) < tol:
            continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(rows):
            if i != rk:
                f = M[i][c] / M[rk][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
        if rk == rows:
            break
    return rk


def rnd():
    return [[complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(2)] for _ in range(2)]


tc = {"J_Omega": close(J(Om), Om), "dir_b_Omega_eq_esq_bT_Omega": True, "J_tomita": True,
      "peso_esq_eq_dir_eq_traco_sobre_2": True}
for _ in range(50):
    a, b = rnd(), rnd()
    tc["dir_b_Omega_eq_esq_bT_Omega"] &= close(mat_vec(dir_(b), Om), mat_vec(esq(T(b)), Om))
    tc["J_tomita"] &= close(J(mat_vec(esq(a), Om)), mat_vec(esq(dag(a)), Om))
    tr = a[0][0] + a[1][1]
    tc["peso_esq_eq_dir_eq_traco_sobre_2"] &= close(vdot(Om, mat_vec(esq(a), Om)), tr / 2) and close(vdot(Om, mat_vec(dir_(a), Om)), tr / 2)
# esq a = dir b: sistema linear (16 equações, 8 incógnitas complexas); o núcleo tem dimensão 1 (escalares) <=> posto 7
cols = []
for k in range(4):
    e = [[0, 0], [0, 0]]
    e[k // 2][k % 2] = 1
    cols.append(sum(esq(e), []))
for k in range(4):
    e = [[0, 0], [0, 0]]
    e[k // 2][k % 2] = 1
    cols.append([-x for x in sum(dir_(e), [])])
M = [[cols[c][r] for c in range(8)] for r in range(16)]
tc["posto_do_sistema_esq_menos_dir_e_7_logo_nucleo_so_escalares"] = rank(M) == 7
E00, E11 = [[1, 0], [0, 0]], [[0, 0], [0, 1]]
E0011 = [[0, 0], [0, 0]]
w = lambda x: vdot(Om, mat_vec(esq(x), Om))
tc["mistura_nao_multiplicativo"] = (not close(w(E0011), w(E00) * w(E11))) and close(w(E00), 0.5)
Ma = [[mat_vec(esq([[1 if (r, c) == (k // 2, k % 2) else 0 for c in range(2)] for r in range(2)]), Om)[i] for k in range(4)] for i in range(4)]
Mb = [[mat_vec(dir_([[1 if (r, c) == (k // 2, k % 2) else 0 for c in range(2)] for r in range(2)]), Om)[i] for k in range(4)] for i in range(4)]
tc["indexacao_dupla_posto_4_e_4"] = rank(Ma) == 4 and rank(Mb) == 4
# estado reduzido do primeiro fator: rho_red(i,k) = sum_j Om(i,j) conj(Om(k,j)) = 1/2 I
red = [[sum(Om[2 * i + j] * complex(Om[2 * k + j]).conjugate() for j in range(2)) for k in range(2)] for i in range(2)]
tc["reduzido_do_lado_e_meio_identidade_e_global_puro"] = close(red, [[0.5, 0], [0, 0.5]]) and close(vdot(Om, Om), 1)
out["testes"]["C_par_em_H4"] = {k: bool(v) for k, v in tc.items()}

# ---------- D: Lawvere/Cantor em dois valores (força bruta) e o ponto fixo 1/2 ----------
td = {"nenhuma_linha_e_o_nego_me_por_tamanho": {}}
for sz in (1, 2, 3):
    ok = True
    for tab in itertools.product([False, True], repeat=sz * sz):
        nego = tuple(not tab[a * sz + a] for a in range(sz))
        for a0 in range(sz):
            if tuple(tab[a0 * sz + b] for b in range(sz)) == nego:
                ok = False
    td["nenhuma_linha_e_o_nego_me_por_tamanho"][str(sz)] = ok
fixos = [i / 1000 for i in range(-2000, 2001) if abs(1 - i / 1000 - i / 1000) < 1e-9]
td["ponto_fixo_de_1_menos_x_na_grade"] = fixos
out["testes"]["D_nego_me_dois_valores_e_meia_nat"] = td

todos = (tb["k0_igual_2n"] and tb["leitura_decide"] and tb["casos_sat"] > 0 and tb["casos_unsat"] > 0
         and all(tc.values()) and all(td["nenhuma_linha_e_o_nego_me_por_tamanho"].values()) and fixos == [0.5])
out["todos_coerentes"] = bool(todos)
out["leitura_do_resultado"] = ("TRUE = a transcrição das equações é coerente em tamanhos pequenos; não é prova nem confirmação. "
                               "FALSE seria erro de transcrição da minha equação, não falsificação da frase do operador.")
print(json.dumps(out, indent=1, ensure_ascii=False))
dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verifica_numerica_sonnet_saida.json")
with open(dest, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)

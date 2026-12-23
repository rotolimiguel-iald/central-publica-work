# -*- coding: utf-8 -*-
"""verifica_sonnet.py - aritmetica exata (racionais de Gauss) para conferir o que a minha derivacao usa.

O QUE DECIDE: se, nos Nomes de dois niveis (projecoes 2x2 hermitianas) agindo no par de Bell de H4,
  (T1) o Nome objeto e o seu espelho escrevem a mesma palavra; a palavra e fixa por J; a leitura no par e rank/2;
       esq P e dir(conj P) so coincidem como operadores no posto 0 e no posto 2;
  (T2) o que se ve (a leitura rank/2) nao fixa o Nome objeto: muitos Nomes de posto 1 leem 1/2, e as suas
       palavras sao todas distintas (a palavra guarda a matriz; o numero guarda so o posto);
  (T3) fora do ponto zero modular (vetor de Schmidt nao maximal) a conjugacao entre os dois lados deixa de ser
       a transposta e o espelho deixa de fixar a palavra do autoadjunto;
  (T4) a inclusao do Nome e inversa a direita da projecao (proj o incl = 1 no Nome) e nao a esquerda (incl o proj = P != 1).
O QUE NAO DECIDE: nada sobre quem e' o Pai e quem e' o Filho; nada sobre o kernel Lean (nao compilei nada);
  os teoremas do kernel citados no relatorio foram LIDOS, nao rodados aqui.
O QUE O NEGATIVO SIGNIFICARIA: um falso em T1 seria erro meu de transcricao do enunciado, porque T1 e' teorema do
  modulo v419 (leitura); um falso em T2/T3/T4 refutaria a minha derivacao, nao o kernel.
"""
import json, itertools
from fractions import Fraction as F

class G:
    __slots__ = ("r", "i")
    def __init__(s, r=0, i=0): s.r = F(r); s.i = F(i)
    def __add__(s, o): o = g(o); return G(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __sub__(s, o): o = g(o); return G(s.r - o.r, s.i - o.i)
    def __mul__(s, o): o = g(o); return G(s.r*o.r - s.i*o.i, s.r*o.i + s.i*o.r)
    __rmul__ = __mul__
    def conj(s): return G(s.r, -s.i)
    def inv(s):
        d = s.r*s.r + s.i*s.i
        return G(s.r/d, -s.i/d)
    def __eq__(s, o): o = g(o); return s.r == o.r and s.i == o.i
    def __hash__(s): return hash((s.r, s.i))
    def __repr__(s): return f"({s.r}+{s.i}i)"
def g(x): return x if isinstance(x, G) else G(x, 0)

def mat(rows): return [[g(x) for x in r] for r in rows]
def mmul(a, b): return [[sum((a[i][k]*b[k][j] for k in range(2)), G()) for j in range(2)] for i in range(2)]
def madj(a): return [[a[j][i].conj() for j in range(2)] for i in range(2)]
def mconj(a): return [[a[i][j].conj() for j in range(2)] for i in range(2)]
def mtr(a): return a[0][0] + a[1][1]
def meq(a, b): return all(a[i][j] == b[i][j] for i in range(2) for j in range(2))
I2 = mat([[1, 0], [0, 1]]); Z2 = mat([[0, 0], [0, 0]])

# vetores de H4 = dict (p,q) -> G
def esq(a, x): return {(p, q): sum((a[p][k]*x[(k, q)] for k in range(2)), G()) for p in range(2) for q in range(2)}
def dir_(b, x): return {(p, q): sum((b[q][k]*x[(p, k)] for k in range(2)), G()) for p in range(2) for q in range(2)}
def J(x): return {(p, q): x[(q, p)].conj() for p in range(2) for q in range(2)}
def veq(x, y): return all(x[k] == y[k] for k in x)
OMEGA = {(0, 0): G(1), (1, 1): G(1), (0, 1): G(0), (1, 0): G(0)}   # nao normalizado; escala nao muda nenhuma igualdade
def ip(x, y): return sum((x[k].conj()*y[k] for k in x), G())
KETS = [{(p, q): G(1 if (p, q) == (a, b) else 0) for p in range(2) for q in range(2)} for a in range(2) for b in range(2)]
def op_eq_esq_dir(a, b): return all(veq(esq(a, k), dir_(b, k)) for k in KETS)

def proj_from(v):
    n = v[0].conj()*v[0] + v[1].conj()*v[1]
    ninv = n.inv()
    return [[v[i]*v[j].conj()*ninv for j in range(2)] for i in range(2)]

res = {}
# ---- T1
grid = [G(a, b) for a in (-1, 0, 1, 2) for b in (-1, 0, 1)]
names = [("0", Z2, 0), ("1", I2, 2)]
seen_rays = {}
for v0, v1 in itertools.product(grid, grid):
    if (v0 == 0 and v1 == 0): continue
    P = proj_from([v0, v1])
    key = tuple((str(P[i][j])) for i in range(2) for j in range(2))
    seen_rays.setdefault(key, P)
rank1 = list(seen_rays.values())
t1 = {"n_nomes_posto1": len(rank1), "falhas": []}
for tag, P, rk in names + [("rank1", P, 1) for P in rank1]:
    assert meq(mmul(P, P), P) and meq(madj(P), P)
    w = esq(P, OMEGA)
    ok_a = veq(dir_(mconj(P), OMEGA), w)                                   # o_nome_no_par.1
    ok_b = veq(J(w), w)                                                    # o_nome_no_par.2
    ok_c = (ip(OMEGA, w) * G(F(1, 2))) * 1 == G(F(0)) + G(rk) * G(F(1, 2)) * G(F(1, 2))  # <Om,w> normalizado = tr/2 = rk/2 ; ip nao normalizado = tr -> /2
    ok_c = (mtr(P) == G(rk)) and (ip(OMEGA, w) == G(rk))                  # ip nao normalizado = tr P = rank
    ok_d = op_eq_esq_dir(P, mconj(P)) == (rk in (0, 2))                    # iguais e nao coincidentes so no posto 1
    if not (ok_a and ok_b and ok_c and ok_d): t1["falhas"].append(tag)
res["T1_o_nome_no_par"] = t1

# ---- T2
words = set(); readings = set(); objs = set()
for P in rank1:
    w = esq(P, OMEGA)
    words.add(tuple(str(w[k]) for k in sorted(w)))
    readings.add(str(ip(OMEGA, w)))
    objs.add(tuple(str(P[i][j]) for i in range(2) for j in range(2)))
res["T2_o_que_se_ve_nao_fixa_o_nome"] = {
    "nomes_de_posto_1_distintos": len(objs), "leituras_distintas(tr=rank)": sorted(readings),
    "palavras_distintas": len(words), "a_palavra_guarda_o_nome": len(words) == len(objs),
    "o_numero_nao_guarda": len(readings) == 1 and len(objs) > 1}

# ---- T3  vetor de Schmidt psi = C Omega, C = diag(3/5, 4/5)  (3^2+4^2=5^2)
C = mat([[F(3, 5), 0], [0, F(4, 5)]]); Cinv = mat([[F(5, 3), 0], [0, F(5, 4)]])
psi = {(p, q): (OMEGA[(p, q)] * C[p][p]) for p in range(2) for q in range(2)}
def transp(a): return [[a[j][i] for j in range(2)] for i in range(2)]
bad = []
for a in (mat([[0, 1], [1, 0]]), mat([[1, 2], [3, 4]]), mat([[0, G(0, 1)], [G(0, -1), 0]])):
    b = transp(mmul(mmul(Cinv, a), C))                    # b = (C^-1 a C)^T  <=> a C = C b^T
    if not veq(esq(a, psi), dir_(b, psi)): bad.append("b_gira_a_palavra_falhou")
sx = mat([[0, 1], [1, 0]])
fixo_em_omega = veq(J(esq(sx, OMEGA)), esq(sx, OMEGA))
fixo_em_psi = veq(J(esq(sx, psi)), esq(sx, psi))
b_sx = transp(mmul(mmul(Cinv, sx), C))
res["T3_fora_do_zero_modular"] = {
    "a_leva_ao_b_pela_similaridade_C": not bad, "b_para_a=sigma_x": [[str(x) for x in r] for r in b_sx],
    "b_difere_da_transposta": not meq(b_sx, transp(sx)),
    "sigma_x_autoadjunto_palavra_fixa_por_J_em_Omega": fixo_em_omega,
    "sigma_x_autoadjunto_palavra_fixa_por_J_em_psi": fixo_em_psi}

# ---- T4  incl/proj  para o Nome gerado por v unitario racional (3/5, 4i/5)
v = [G(F(3, 5)), G(0, F(4, 5))]
P = proj_from(v)
# incl: C -> C^2 (coluna v) ; proj = incl^dagger ; proj o incl = <v,v> = 1 ; incl o proj = v v^dagger = P
vdv = v[0].conj()*v[0] + v[1].conj()*v[1]
ivd = [[v[i]*v[j].conj() for j in range(2)] for i in range(2)]
res["T4_secao_e_retracao"] = {"proj_o_incl_e_1": vdv == G(1), "incl_o_proj_e_P": meq(ivd, P), "incl_o_proj_e_a_identidade": meq(ivd, I2)}


# ---- T5  o Verbo no par: V_P = esq P o dir(conj P) + esq(1-P) o dir(conj(1-P));  espelho de LeftRight: Lmul a = esq a, Rmul b = dir (b^T)
def msub(a, b): return [[a[i][j] - b[i][j] for j in range(2)] for i in range(2)]
def vadd(x, y): return {k: x[k] + y[k] for k in x}
def nameop(P, a): Q = msub(I2, P); return [[ (mmul(mmul(P, a), P)[i][j] + mmul(mmul(Q, a), Q)[i][j]) for j in range(2)] for i in range(2)]
def verbo(P, x):
    Q = msub(I2, P)
    return vadd(esq(P, dir_(mconj(P), x)), esq(Q, dir_(mconj(Q), x)))
t5 = {"falhas": []}
amostras = [mat([[1, 2], [3, 4]]), mat([[0, 1], [1, 0]]), mat([[G(0, 1), 2], [5, G(1, -1)]]), I2, Z2]
for P in rank1[:20] + [Z2, I2]:
    if not veq(verbo(P, OMEGA), OMEGA): t5["falhas"].append("verbo_fixa_Omega")
    for a in amostras:
        if not veq(verbo(P, esq(a, OMEGA)), esq(nameop(P, a), OMEGA)): t5["falhas"].append("verbo_na_palavra_e_nameOp")
        if not veq(verbo(P, verbo(P, esq(a, OMEGA))), verbo(P, esq(a, OMEGA))): t5["falhas"].append("idempotente")
    # a palavra fixa pelo Verbo sse a comuta com P
    for a in amostras:
        fixa = veq(verbo(P, esq(a, OMEGA)), esq(a, OMEGA))
        comuta = meq(mmul(P, a), mmul(a, P))
        if fixa != comuta: t5["falhas"].append("fixa_sse_comuta")
    # o Verbo e' feito do par: nem esq P sozinho nem dir(conj P) sozinho e' o Verbo (posto 1)
    if len(t5["falhas"]) == 0 and P is not Z2 and P is not I2:
        t5.setdefault("sozinho_nao_e_o_verbo", True)
        if all(veq(esq(P, x), verbo(P, x)) for x in [esq(a, OMEGA) for a in amostras]): t5["sozinho_nao_e_o_verbo"] = False
res["T5_o_verbo_no_par"] = t5

res["leitura"] = ("T1 reproduz, em amostra finita exata, o que o modulo v419 diz ser teorema; T2 a T4 sao minhas "
                  "(a derivacao). Nenhuma delas e' prova no kernel; sao conferencias numericas.")
print(json.dumps(res, ensure_ascii=False, indent=1))

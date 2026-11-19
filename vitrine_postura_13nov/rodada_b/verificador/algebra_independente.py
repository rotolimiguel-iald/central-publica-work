# -*- coding: utf-8 -*-
"""Verificador distinto: algebra independente do ½ do acoplamento nao minimo.
Assinatura (-+++), 3+1 plana; R tratado como coeficiente (a contagem de fatores nao depende disso).
Metodo diferente do da custodia: (i) 3+1 em vez de 1+1; (ii) equacoes de Euler-Lagrange em Psi e em Psi* e conferencia cruzada;
(iii) decomposicao em duas componentes reais por Euler-Lagrange nas componentes e reconstrucao da equacao complexa;
(iv) valor conforme por forca bruta: tensor de Ricci de g = Omega^2 eta em n dimensoes e covariancia de (box - xi R) sob Weyl;
(v) o vetor: variacao de gauge de xi R A_mu A^mu; Maxwell conforme so em n = 4.
Somente leitura do mundo; so imprime."""
import sympy as sp
from sympy.calculus.euler import euler_equations

res = []


def rep(nome, ok, extra=""):
    res.append(bool(ok))
    print("%-92s %s %s" % (nome, "OK" if ok else "FALHA", extra))


# ---------- (i)+(ii) 3+1 plana ----------
t, x, y, z = sp.symbols("t x y z", real=True)
X = (t, x, y, z)
eta = sp.diag(-1, 1, 1, 1)
m, xi, R = sp.symbols("m xi R", positive=True)
P = sp.Function("P")(*X)
Pc = sp.Function("Pc")(*X)


def d(f, mu):
    return sp.diff(f, X[mu])


def dot(f, g):  # eta^{mu nu} d_mu f d_nu g
    return sum(eta[i, i] * d(f, i) * d(g, i) for i in range(4))


def box(f):
    return sum(eta[i, i] * sp.diff(f, X[i], 2) for i in range(4))


def EL(L, F):
    e = euler_equations(L, [F], list(X))[0]
    return sp.simplify(e.lhs - e.rhs)


kin = -dot(Pc, P)                    # -d_mu Psi* d^mu Psi
alvo1 = box(P) - m**2 * P - xi * R * P
L_c1 = kin - m**2 * Pc * P - xi * R * Pc * P
rep("complexa coef.1: EL(Psi*) = (box - m^2 - xi R)Psi", sp.simplify(EL(L_c1, Pc) - alvo1) == 0)
alvo1c = box(Pc) - m**2 * Pc - xi * R * Pc
rep("complexa coef.1: EL(Psi)  = (box - m^2 - xi R)Psi*  (conjugada, mesma equacao)", sp.simplify(EL(L_c1, P) - alvo1c) == 0)

L_c2 = sp.Rational(1, 2) * (kin - m**2 * Pc * P - xi * R * Pc * P)
rep("complexa, 1/2 nos tres: EL = 1/2 (box - m^2 - xi R)Psi", sp.simplify(EL(L_c2, Pc) - sp.Rational(1, 2) * alvo1) == 0)

L_c3 = sp.Rational(1, 2) * kin - m**2 * Pc * P - xi * R * Pc * P
rep("MISTURA (cinetico 1/2; massa e curvatura sem 1/2): EL = 1/2 (box - 2m^2 - 2 xi R)Psi", sp.simplify(EL(L_c3, Pc) - sp.Rational(1, 2) * (box(P) - 2 * m**2 * P - 2 * xi * R * P)) == 0)

# so a curvatura sem 1/2 (massa com 1/2): 2 xi R so na curvatura
L_c4 = sp.Rational(1, 2) * (kin - m**2 * Pc * P) - xi * R * Pc * P
rep("mistura so na curvatura: EL = 1/2 (box - m^2 - 2 xi R)Psi  (e o '2 xi R' da observacao)", sp.simplify(EL(L_c4, Pc) - sp.Rational(1, 2) * (box(P) - m**2 * P - 2 * xi * R * P)) == 0)

# ---------- (iii) componentes reais ----------
a = sp.Function("a")(*X)
b = sp.Function("b")(*X)
Ps = (a + sp.I * b) / sp.sqrt(2)
Pcs = (a - sp.I * b) / sp.sqrt(2)
L_re = sp.expand(L_c1.subs({P: Ps, Pc: Pcs}).doit())
alvoR = sp.Rational(1, 2) * (-dot(a, a) - dot(b, b)) - sp.Rational(1, 2) * (m**2 + xi * R) * (a**2 + b**2)
rep("complexa coef.1 com Psi=(a+ib)/sqrt2 == -1/2(da)^2 -1/2(db)^2 -1/2(m^2+xi R)(a^2+b^2)", sp.simplify(L_re - sp.expand(alvoR)) == 0)
ea = EL(sp.expand(alvoR), a)
eb = EL(sp.expand(alvoR), b)
rep("componentes reais: EL(a)=(box-m^2-xi R)a ; EL(b)=(box-m^2-xi R)b", sp.simplify(ea - (box(a) - m**2 * a - xi * R * a)) == 0 and sp.simplify(eb - (box(b) - m**2 * b - xi * R * b)) == 0)

# ---------- (iv) valor conforme por forca bruta, n dimensoes ----------
def conforme(n):
    co = sp.symbols("x0:%d" % n, real=True)
    Om = sp.Function("Om")(co[0], co[1])
    phi = sp.Function("phi")(*co)
    g = sp.diag(*([-1] + [1] * (n - 1))) * Om**2
    gi = g.inv()
    # Christoffel
    Gam = [[[sum(gi[i, l] * (sp.diff(g[l, j], co[k]) + sp.diff(g[l, k], co[j]) - sp.diff(g[j, k], co[l])) for l in range(n)) / 2
             for k in range(n)] for j in range(n)] for i in range(n)]
    # Riemann R^r_{s m n} = d_m G^r_{n s} - d_n G^r_{m s} + G^r_{m l} G^l_{n s} - G^r_{n l} G^l_{m s}
    def Riem(r, s, mu, nu):
        return (sp.diff(Gam[r][nu][s], co[mu]) - sp.diff(Gam[r][mu][s], co[nu])
                + sum(Gam[r][mu][l] * Gam[l][nu][s] - Gam[r][nu][l] * Gam[l][mu][s] for l in range(n)))
    Ric = sp.Matrix(n, n, lambda s, nu: sum(Riem(r, s, r, nu) for r in range(n)))
    Rs = sp.simplify(sum(gi[i, j] * Ric[i, j] for i in range(n) for j in range(n)))
    sg = Om**n

    def boxg(f):
        return sp.simplify(sum(sp.diff(sg * gi[i, i] * sp.diff(f, co[i]), co[i]) for i in range(n)) / sg)
    k = sp.Rational(n - 2, 2)
    phihat = phi / Om**k
    ee = sp.symbols("xi_", real=True)
    lhs = boxg(phihat) - ee * Rs * phihat
    # covariancia de Weyl: (box_g - xi R_g) (Om^-k phi) = Om^-(k+2) (box_eta phi)
    alvo = (sum(sp.diff(phi, co[i], 2) * (-1 if i == 0 else 1) for i in range(n))) / Om**(k + 2)
    dif = sp.simplify(sp.expand(lhs - alvo) * Om**(k + 2))
    sol = sp.solve(sp.Poly(sp.expand(dif), *[s for s in dif.atoms(sp.Derivative)]).coeffs(), ee, dict=True) if dif != 0 else [{}]
    return Rs, sol

for n in (3, 4, 5):
    Rs, sol = conforme(n)
    esp = sp.Rational(n - 2, 4 * (n - 1))
    ok = bool(sol) and all(s.get(sp.Symbol("xi_", real=True)) == esp for s in sol if s)
    rep("valor conforme por forca bruta n=%d: xi = (n-2)/(4(n-1)) = %s" % (n, esp), ok, "solucao=%s ; R(g=Om^2 eta) = %s" % (sol, sp.simplify(Rs) if n == 4 else "-"))

# ---------- (v) o vetor ----------
A = [sp.Function("A%d" % i)(*X) for i in range(4)]
lam = sp.Function("lam")(*X)
Av = [A[i] + d(lam, i) for i in range(4)]
F = lambda Aa, i, j: d(Aa[j], i) - d(Aa[i], j)
maxw = -sp.Rational(1, 4) * sum(eta[i, i] * eta[j, j] * F(Av, i, j) ** 2 for i in range(4) for j in range(4))
curv = -xi * R * sum(eta[i, i] * Av[i] ** 2 for i in range(4))
_em = euler_equations(maxw, [lam], list(X))
e_m = sp.simplify(_em[0].lhs - _em[0].rhs) if _em else 0
_ec = euler_equations(curv, [lam], list(X))
e_c = sp.simplify(_ec[0].lhs - _ec[0].rhs)
rep("Maxwell -1/4 F^2 e invariante de gauge (EL em lambda = 0)", e_m == 0)
rep("termo -xi R A_mu A^mu NAO e invariante de gauge (EL em lambda != 0)", e_c != 0, " EL(lam) = %s" % e_c)

print("\nRESULTADO:", "todas as checagens conferem" if all(res) else "HA FALHA", "(%d/%d)" % (sum(res), len(res)))

# ---------- consequencia numerica: o 2 da dispersao do psion ----------
import math
beta = 0.0072973525693 * math.sqrt(math.e)   # so para conferir a ordem de grandeza; o artigo le ALPHA_CODATA*sqrt(e)
for c in (1, 2):
    print("dispersao omega^2 = %d*beta*R, R = beta*u^2, u = 1 eV: (1/2) omega = %.4f meV" % (c, 0.5 * math.sqrt(c) * beta * 1000))
print("beta*sin45*u = %.4f meV" % (beta * math.sin(math.pi / 4) * 1000))

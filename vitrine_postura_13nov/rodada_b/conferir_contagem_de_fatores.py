# -*- coding: utf-8 -*-
"""Confere por cálculo simbólico (sympy; Euler–Lagrange) a contagem de fatores das duas escritas e da mistura.
Assinatura (− + + +) em 1+1 dimensões planas com R tratado como coeficiente (a contagem de fatores não depende disso):
  kin(Ψ) = −η^{μν} ∂_μΨ* ∂_νΨ = +|∂_tΨ|² − |∂_xΨ|²      e      □ = −∂_t² + ∂_x².
Só leitura; não escreve nada. Uso: python -X utf8 <este>"""
import sympy as sp
from sympy.calculus.euler import euler_equations

t, x = sp.symbols("t x", real=True)
m, xi, R = sp.symbols("m xi R", positive=True)
P = sp.Function("P")(t, x)      # Ψ
Pc = sp.Function("Pc")(t, x)    # Ψ*, variado como campo independente
f = sp.Function("f")(t, x)      # campo real


def box(u):
    return -sp.diff(u, t, 2) + sp.diff(u, x, 2)


def kin_c():   # −∂_μΨ* ∂^μΨ
    return sp.diff(Pc, t) * sp.diff(P, t) - sp.diff(Pc, x) * sp.diff(P, x)


def kin_r():   # −(∂f)²
    return sp.diff(f, t) ** 2 - sp.diff(f, x) ** 2


def eq_em_psi_conj(L):
    """a equação de Euler–Lagrange da variação em Ψ*"""
    eqs = euler_equations(L, [Pc], [t, x])
    return sp.simplify(eqs[0].lhs - eqs[0].rhs)


casos = []
# 1. escrita complexa, coeficiente 1
L1 = kin_c() - m**2 * Pc * P - xi * R * Pc * P
e1 = eq_em_psi_conj(L1)
casos.append(("complexa, coef. 1: −∂Ψ*∂Ψ − m²|Ψ|² − ξR|Ψ|²", sp.simplify(e1 - (box(P) - m**2 * P - xi * R * P)) == 0, "(□ − m² − ξR)Ψ"))
# 2. complexa com ½ nos três termos
L2 = sp.Rational(1, 2) * kin_c() - sp.Rational(1, 2) * m**2 * Pc * P - sp.Rational(1, 2) * xi * R * Pc * P
e2 = eq_em_psi_conj(L2)
casos.append(("complexa, ½ nos três: −½∂Ψ*∂Ψ − ½m²|Ψ|² − ½ξR|Ψ|²", sp.simplify(e2 - sp.Rational(1, 2) * (box(P) - m**2 * P - xi * R * P)) == 0, "½(□ − m² − ξR)Ψ"))
# 3. a mistura: movimento com ½, massa e curvatura sem ½
L3 = sp.Rational(1, 2) * kin_c() - m**2 * Pc * P - xi * R * Pc * P
e3 = eq_em_psi_conj(L3)
casos.append(("mistura: −½∂Ψ*∂Ψ − m²|Ψ|² − ξR|Ψ|²", sp.simplify(e3 - sp.Rational(1, 2) * (box(P) - 2 * m**2 * P - 2 * xi * R * P)) == 0, "½(□ − 2m² − 2ξR)Ψ"))
# 4. campo real, ½ nos três
L4 = sp.Rational(1, 2) * kin_r() - sp.Rational(1, 2) * m**2 * f**2 - sp.Rational(1, 2) * xi * R * f**2
e4 = euler_equations(L4, [f], [t, x])[0]
casos.append(("real, ½ nos três: −½(∂φ)² − ½m²φ² − ½ξRφ²", sp.simplify((e4.lhs - e4.rhs) - (box(f) - m**2 * f - xi * R * f)) == 0, "(□ − m² − ξR)φ"))
# 5. campo real, a mistura do «2ξR»
L5 = sp.Rational(1, 2) * kin_r() - sp.Rational(1, 2) * m**2 * f**2 - xi * R * f**2
e5 = euler_equations(L5, [f], [t, x])[0]
casos.append(("real, mistura: −½(∂φ)² − ½m²φ² − ξRφ²", sp.simplify((e5.lhs - e5.rhs) - (box(f) - m**2 * f - 2 * xi * R * f)) == 0, "(□ − m² − 2ξR)φ"))
# 6. a escrita complexa de coeficiente 1 é, por componente real, a escrita com ½ (Ψ = (a + i b)/√2)
a, b = sp.Function("a")(t, x), sp.Function("b")(t, x)
sub = {P: (a + sp.I * b) / sp.sqrt(2), Pc: (a - sp.I * b) / sp.sqrt(2)}
L1r = sp.expand(L1.subs(sub).doit())
alvo = (sp.Rational(1, 2) * (sp.diff(a, t) ** 2 - sp.diff(a, x) ** 2) - sp.Rational(1, 2) * (m**2 + xi * R) * a**2
        + sp.Rational(1, 2) * (sp.diff(b, t) ** 2 - sp.diff(b, x) ** 2) - sp.Rational(1, 2) * (m**2 + xi * R) * b**2)
casos.append(("complexa coef. 1 = duas componentes reais com ½ cada", sp.simplify(L1r - sp.expand(alvo)) == 0, "−½(∂a)² − ½(m²+ξR)a² + idem b"))
# 7. −¼ΦΦ tem coeficiente ½ por componente: −¼Φ_μνΦ^μν = −½(∂_μA_ν∂^μA^ν − ∂_μA_ν∂^νA^μ)  (1+1: uma componente independente Φ_tx)
At, Ax = sp.Function("At")(t, x), sp.Function("Ax")(t, x)
Ftx = sp.diff(Ax, t) - sp.diff(At, x)
# η = diag(−1, +1): Φ_μνΦ^μν = 2 Φ_tx Φ^tx = 2 Φ_tx · (η^tt η^xx Φ_tx) = −2 Φ_tx²
quarto = -sp.Rational(1, 4) * (-2 * Ftx**2)
dA = {("t", "t"): sp.diff(At, t), ("t", "x"): sp.diff(Ax, t), ("x", "t"): sp.diff(At, x), ("x", "x"): sp.diff(Ax, x)}   # ∂_μ A_ν
eta = {"t": -1, "x": 1}
s1 = sum(eta[mu] * eta[nu] * dA[(mu, nu)] * dA[(mu, nu)] for mu in "tx" for nu in "tx")          # ∂_μA_ν ∂^μA^ν
s2 = sum(eta[mu] * eta[nu] * dA[(mu, nu)] * dA[(nu, mu)] for mu in "tx" for nu in "tx")          # ∂_μA_ν ∂^νA^μ
casos.append(("−¼Φ_μνΦ^μν = −½(∂_μA_ν∂^μA^ν − ∂_μA_ν∂^νA^μ)", sp.simplify(quarto - (-sp.Rational(1, 2)) * (s1 - s2)) == 0, "coeficiente ½"))

ok = True
for nome, passou, leitura in casos:
    print("%-66s %s   -> %s" % (nome, "OK" if passou else "FALHA", leitura))
    ok = ok and bool(passou)
print("RESULTADO:", "todas as contagens conferem" if ok else "HÁ FALHA")
raise SystemExit(0 if ok else 1)

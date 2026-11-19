# -*- coding: utf-8 -*-
"""Conta da candidata F (só aritmética; não prova nada): omegaSq do kernel contra beta*k_partial com k = |1+w|*beta*u^2, w = 1."""
import math
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
beta = ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)      # nunca literal
u = 1.0                                                 # eV, o Um posto
R_P = beta * u ** 2                                     # pagamentoComoCurvatura
w2_kernel = 2 * beta * R_P                              # omegaSq beta R
w = 1.0
k_partial = abs(1 + w) * beta * u ** 2
w2_F = beta * k_partial
m_kernel = 0.5 * math.sqrt(w2_kernel) * 1e3
m_F = 0.5 * math.sqrt(w2_F) * 1e3
m_forma = beta * math.sin(math.pi / 4) * u * 1e3
print("beta = %.15f" % beta)
print("meio omega (kernel)      = %.6f meV" % m_kernel)
print("meio omega (candidata F) = %.6f meV" % m_F)
print("beta sen45 u             = %.6f meV" % m_forma)
print("sem o 2 (leitura proporcional) = %.6f meV" % (0.5 * math.sqrt(beta * R_P) * 1e3))
ok = abs(m_kernel - m_F) < 1e-12 and abs(m_kernel - m_forma) < 1e-9
print("RESULTADO:", "os tres numeros coincidem" if ok else "NAO COINCIDEM")
raise SystemExit(0 if ok else 1)

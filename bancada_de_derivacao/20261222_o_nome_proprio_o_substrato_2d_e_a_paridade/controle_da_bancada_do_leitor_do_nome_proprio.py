# -*- coding: utf-8 -*-
"""Negative control for the bench of the new link: load the bench script from the path given as argument,
break the translation on purpose (one clause of the xor step with the wrong sign; then the last clause of
the line dropped), and report whether T6 sees it. Also times the honest run.

Usage: python -I -B -X utf8 controle_da_bancada_do_elo.py <bancada_do_leitor_do_nome_proprio.py>
"""
import importlib.util
import sys
import time

spec = importlib.util.spec_from_file_location("bancada_elo", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

t0 = time.time()
honesto = mod.t6()
dt = time.time() - t0
print("honesto: casos", honesto["casos"], "| falhas", honesto["falhas"], "| posto um", honesto["casos_com_posto_um"],
      "| %.2f s" % dt)

original = mod.com_tabela


def sinal_errado(phi, n, E):
    # The first clause of a lit step only bites when the incoming partial sum is 1, which never happens at
    # the first lit letter (the sum starts at zero): flipping it there is semantically neutral. So the
    # control flips the SECOND clause of the first lit step (it bites when sum = 0 and letter = 0).
    psi = original(phi, n, E)
    m = len(phi)
    vistos = 0
    for idx in range(m, len(psi)):
        if len(psi[idx]) == 3:
            vistos += 1
            if vistos == 2:
                v, pos = psi[idx][2]
                psi[idx][2] = (v, 1 - pos)
                break
    return psi


def sem_o_valor_pedido(phi, n, E):
    psi = original(phi, n, E)
    if E:
        psi.pop()
    return psi


for nome, quebrada in (("sinal errado num passo", sinal_errado), ("sem a clausula do valor pedido", sem_o_valor_pedido)):
    mod.com_tabela = quebrada
    r = mod.t6()
    print("controle (%s): casos %d | falhas %s" % (nome, r["casos"], r["falhas"]))
mod.com_tabela = original

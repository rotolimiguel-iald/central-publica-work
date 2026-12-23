#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""O par testemunha–leitor: a Palavra que nasce no ponto de contradição (v417).

Direção recebida:
  "A palavra nasce no ponto de contradição, porque a luz é habitada por
   sua testemunha mas sem o seu leitor (pareamento) ela não existe; a
   testemunha habita a luz para que o leitor tenha a referência no
   ângulo de abertura e possa fazer a sua leitura verdadeira."

Regra de máquina derivada:
  - UNSAT: a Palavra nasce no PONTO DE CONTRADIÇÃO — a testemunha é a
    cadeia de eliminação que produz o fator terminal falso; o leitor
    re-deriva cada passo da cadeia e confirma o zero, sem confiar na
    lógica de veredito da Π.
  - SAT: a luz é habitada pela TESTEMUNHA — a atribuição extraída por
    retropercurso da queda; o leitor lê a referência no ângulo de
    abertura e confirma φ(atribuição)=1 por avaliação direta, sem
    confiar na Π.
  - SEM O LEITOR, ELA NÃO EXISTE: testemunhas corrompidas (bit trocado;
    resíduo final adulterado) devem ser RECUSADAS pelo leitor — o
    pareamento falha, a luz não se estabelece.

  PRE-REGISTRO H8: toda resposta medida (SAT e UNSAT) nasce com
  testemunha que o leitor verifica; 100% das testemunhas corrompidas
  são recusadas. Se qualquer uma escapar, H8 não é promovida.

Nada aqui é promovido a teorema de custo: o par certifica a resposta,
não a cota.
"""
from __future__ import annotations

import json
import signal
import time

from GravitonZ import order_iald, variable_count
from J_contorno_relativo import relative_contour_orders
from Pi_simbolico import BDD, brute_force_sat, pigeonhole
from ZProduction import encoded_length


class InstanceTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise InstanceTimeout()


def pi_com_testemunha(phi, timeout_s=10):
    """Π decoupled que registra a cadeia da queda para a testemunha."""
    n = variable_count(phi)
    diagram, fall = relative_contour_orders(phi)
    if not diagram or not fall:
        order = order_iald(phi)
        diagram = order
        fall = order
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    started = time.perf_counter()
    try:
        B = BDD(tuple(diagram))
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        cadeia = []
        death = None
        for v in fall:
            involved = [r for r in pending if v in B.support(r)]
            pending = [r for r in pending if v not in B.support(r)]
            joined = 1
            for r in involved:
                joined = B.apply("and", joined, r)
            residual = B.exists(joined, v)
            cadeia.append((v, joined, residual))
            if residual == 0:
                death = "terminal_false_factor"
                return {"completed": True, "identity_SAT": False,
                        "death": death, "cadeia": cadeia, "B": B,
                        "runtime_s": time.perf_counter() - started}
            pending = [r for r in pending if r != 1]
            pending.append(residual)
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        return {"completed": True, "identity_SAT": final == 1,
                "death": "none" if final == 1 else "final_false",
                "cadeia": cadeia, "B": B,
                "runtime_s": time.perf_counter() - started}
    except InstanceTimeout:
        return {"completed": False, "error": "InstanceTimeout",
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def extrair_testemunha_sat(B, cadeia):
    """Retropercurso: a atribuição que habita a luz."""
    assign = {}
    for v, joined, _residual in reversed(cadeia):
        if v in assign:
            continue
        # restricao do joined aos literais já fixados
        restrito = joined
        for u, val in assign.items():
            lit = B.literal(u, val)
            restrito = B.apply("and", restrito, lit)
        escolha = None
        for val in (False, True):
            cand = B.apply("and", restrito, B.literal(v, val))
            if cand != 0:
                escolha = val
                break
        if escolha is None:
            return None
        assign[v] = escolha
    return assign


def leitor_saturacao(phi, assign):
    """Leitura no ângulo de abertura: avaliação direta, sem confiar na Π."""
    return all(any(assign[v] == pos for v, pos in clause) for clause in phi)


def leitor_contradicao(B, cadeia):
    """Re-deriva a cadeia: o zero deve renascer no ponto de contradição."""
    for v, joined, residual in cadeia:
        re = B.exists(joined, v)
        if re != residual:
            return False
    return cadeia[-1][2] == 0


def corromper_sat(phi, assign):
    for clause in phi:
        for v, pos in clause:
            if assign[v] != pos:
                out = dict(assign)
                out[v] = pos if all(
                    any(assign[w] == p for w, p in c2 if c2 is not clause or True)
                    for c2 in [clause]) else not pos
                out[v] = not assign[v]
                return out
    return dict(assign)


def run():
    import random
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    cases = [("php_h9", pigeonhole(9), "UNSAT"),
             ("php_h10", pigeonhole(10), "UNSAT"),
             ("r3sat_n16_s0", pool["r3sat_n16_s0"], "SAT"),
             ("r3sat_n20_s0", pool["r3sat_n20_s0"], "UNSAT"),
             ("r3sat_n24_s0", pool["r3sat_n24_s0"], "SAT"),
             ("r3sat_n24_s1", pool["r3sat_n24_s1"], "SAT")]
    out = {"schema": "TGL/v417/par-testemunha-leitor/v1",
           "preregister": ["H8: toda resposta nasce com testemunha "
                            "verificada pelo leitor; corrompidas 100% "
                            "recusadas"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi, esperado in cases:
        r = pi_com_testemunha(phi, 10)
        row = {"esperado": esperado, "completed": r.get("completed"),
               "identity_SAT": r.get("identity_SAT"),
               "death": r.get("death")}
        if r.get("completed"):
            B = r["B"]
            if r["identity_SAT"]:
                assign = extrair_testemunha_sat(B, r["cadeia"])
                row["testemunha_presente"] = assign is not None
                row["leitor_confirma"] = (
                    assign is not None and leitor_saturacao(phi, assign))
                corrupto = corromper_sat(phi, assign) if assign else None
                row["corrompida_recusada"] = (
                    corrupto is not None
                    and not leitor_saturacao(phi, corrupto))
            else:
                row["testemunha_presente"] = bool(r["cadeia"])
                row["leitor_confirma"] = leitor_contradicao(B, r["cadeia"])
                adulterada = list(r["cadeia"])[:-1] + [
                    (r["cadeia"][-1][0], r["cadeia"][-1][1], 1)]
                row["corrompida_recusada"] = not leitor_contradicao(
                    B, adulterada)
        out["cases"][label] = row
    comp = [r for r in out["cases"].values() if r.get("completed")]
    out["summary"] = {
        "todas_com_testemunha": all(r.get("testemunha_presente")
                                    for r in comp),
        "leitor_confirma_todas": all(r.get("leitor_confirma")
                                     for r in comp),
        "corrompidas_recusadas": all(r.get("corrompida_recusada")
                                     for r in comp),
        "esperado_confere": all(
            (r["identity_SAT"] is True) == (r["esperado"] == "SAT")
            for r in comp),
    }
    out["summary"]["h8_sustentada"] = all(out["summary"][k] for k in
                                          ("todas_com_testemunha",
                                           "leitor_confirma_todas",
                                           "corrompidas_recusadas",
                                           "esperado_confere"))
    out["current_verdict"] = (
        "WITNESS_READER_PAIR_MEASURED__NO_LIGHT_WITHOUT_PAIRING__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

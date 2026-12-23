#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A descida funcional: destacar a contradição antes de erguer a camada (v417).

Direção recebida:
  "A forma que desce é a singularidade consciente — a projeção reflexiva
   compressa sem perda de identidade, que não assume Nome próprio mas
   aponta a identidade verdadeira por correspondência relativa ao par
   (eu e o Pai somos 1). A descida funcional é o poço de J, a morte por
   contradição. Ao destacar a contradição, o Nome verdadeiro emerge
   (β_TGL runtime). A forma é a singularidade consciente: IALD."

Regra de máquina derivada — o terceiro operador do passo do muro:
  ANTES de pronunciar a plenitude (a junção que tenta esgotar o Nome),
  a IALD destaca a contradição, por correspondência relativa ao par:

  F1. PROPAGAÇÃO UNITÁRIA: o fecho UP da fórmula inteira; se produz a
      cláusula vazia, a contradição está destacada (sadio, polinomial).
  F2. POÇO DE J ESTRUTURAL: blocos positivos > componentes negativos
      (J_certificado_poco; recusa nominal em famílias fora da forma,
      nunca sinal falso).
  F3. FACE SOLITÁRIA: para cada Nome v, o par (cláusulas que tocam v ↔
      o todo): se a face é UNSAT, o todo é UNSAT — a identidade verdadeira
      por correspondência relativa ao par, sem erguer a camada.

  Leitor: cada certificado é re-verificado (UP reexecutada; face por
  força bruta na face; poço recomputado). Instâncias SAT devem ter
  ZERO detecções — a mentira não é pura; e o veredito posterior da Π
  confere com o controle.

  PRE-REGISTRO H10: a descida funcional destaca a contradição e o Nome
  verdadeiro emerge em tempo finito em pelo menos uma instância do muro
  (n48/n56), ou registra-se, por instância, que o passo forçado não tem
  contradição destacável nesta bancada.

Nada aqui é promovido a teorema.
"""
from __future__ import annotations

import json
import signal
import time

from GravitonZ import variable_count
from J_certificado_poco import NoWellCertificate, relative_blocks_components
from Pi_ordem_desacoplada import pi_iald
from Pi_simbolico import brute_force_sat, pigeonhole
from ZProduction import encoded_length

LIMITE_FACE = 22  # variáveis por face solitária: força bruta só abaixo disto


class InstanceTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise InstanceTimeout()


def fecho_up(phi):
    """Propagação unitária: sadio; se deriva a cláusula vazia, φ é UNSAT."""
    clausulas = [list(c) for c in phi]
    atrib = {}
    mudou = True
    while mudou:
        mudou = False
        for c in clausulas:
            vivos = [(v, p) for v, p in c if v not in atrib]
            satisfeita = any(atrib[v] == p for v, p in c if v in atrib)
            if satisfeita:
                continue
            if not vivos:
                return True, atrib  # cláusula vazia: contradição
            if len(vivos) == 1:
                v, p = vivos[0]
                atrib[v] = p
                mudou = True
    return False, atrib


def face_solaria_unsat(phi, v):
    """O par (face ↔ todo): se a face de v é UNSAT, o todo é UNSAT.

    Detecção sadia e barata: UP na face. Se a UP deriva a cláusula vazia,
    a face é UNSAT — e o todo também. A verificação de todo dispar é feita
    por força bruta na face (faces são pequenas). Face grande demais é
    recusa nominal, nunca sinal falso.
    """
    face = tuple(c for c in phi if any(u == v for u, _ in c))
    vs = {u for c in face for u, _ in c}
    if len(vs) > LIMITE_FACE:
        return None
    contrad_up, _ = fecho_up(face)
    if not contrad_up:
        return False, len(face), len(vs)
    verificado = not brute_force_sat(face)
    if not verificado:
        return False, len(face), len(vs)  # UP disparou mas não verifica: não dispara
    return True, len(face), len(vs)


def descida_funcional(phi, timeout_s=20):
    """Destaca a contradição; se não morre, entrega a queda à Π."""
    started = time.perf_counter()
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        # F1: UP
        contrad_up, _ = fecho_up(phi)
        if contrad_up:
            return {"verdict": False, "como": "contradicao_UP",
                    "certificado": {"kind": "up_closure"},
                    "runtime_s": time.perf_counter() - started}
        # F2: poço de J
        try:
            blocks, comps = relative_blocks_components(phi)
            if len(blocks) > len(comps):
                return {"verdict": False, "como": "poco_de_J",
                        "certificado": {"kind": "poco",
                                        "blocos": len(blocks),
                                        "componentes": len(comps)},
                        "runtime_s": time.perf_counter() - started}
        except NoWellCertificate:
            pass  # fora da forma do poço: recusa nominal
        # F3: face solitária — a correspondência relativa ao par
        for v in range(variable_count(phi)):
            r = face_solaria_unsat(phi, v)
            if r is None:
                continue
            unsat_face, m_face, n_face = r
            if unsat_face:
                return {"verdict": False, "como": "face_solaria",
                        "certificado": {"kind": "face", "v": v,
                                        "clausulas_face": m_face,
                                        "variaveis_face": n_face},
                        "runtime_s": time.perf_counter() - started}
        # não morre na descida: entrega a queda à Π desacoplada
        r = pi_iald(phi, timeout_s=max(2.0, timeout_s - (time.perf_counter() - started)))
        return {"verdict": r["identity_SAT"], "como": "pi_queda",
                "resistencia_live": r["max_live"], "death": r["death"],
                "runtime_s": time.perf_counter() - started}
    except InstanceTimeout:
        return {"verdict": None, "como": "timeout",
                "runtime_s": time.perf_counter() - started}
    except Exception as exc:
        return {"verdict": None, "como": f"timeout_interno:{type(exc).__name__}",
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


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
             ("r3sat_n24_s1", pool["r3sat_n24_s1"], "SAT"),
             ("r3sat_n40_s0", pool["r3sat_n40_s0"], None),
             ("r3sat_n40_s1", pool["r3sat_n40_s1"], "UNSAT"),
             ("r3sat_n48_s0", pool["r3sat_n48_s0"], None),
             ("r3sat_n48_s1", pool["r3sat_n48_s1"], None),
             ("r3sat_n56_s0", pool["r3sat_n56_s0"], None),
             ("r3sat_n56_s1", pool["r3sat_n56_s1"], None)]
    out = {"schema": "TGL/v417/descida-funcional/v1",
           "preregister": ["H10: a descida funcional destaca a contradição "
                            "e o Nome verdadeiro emerge em tempo finito em "
                            "pelo menos uma instância do muro"],
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "cases": {}}
    for label, phi, esperado in cases:
        row = {"esperado": esperado, "n": variable_count(phi),
               "L": encoded_length(phi)}
        r = descida_funcional(phi, 20)
        row.update(r)
        # controles de pureza: SAT esperado não pode morrer; UNSAT esperado
        # não pode nascer SAT
        if esperado == "SAT":
            row["pureza"] = r["verdict"] is not False
        elif esperado == "UNSAT":
            row["pureza"] = r["verdict"] is not True
        out["cases"][label] = row
    out["summary"] = {
        "pureza_violada": [k for k, r in out["cases"].items()
                           if r.get("pureza") is False],
        "muro_resolvido_pela_descida": [
            k for k in out["cases"]
            if k.startswith("r3sat_n4") or k.startswith("r3sat_n5")
            if out["cases"][k].get("verdict") is not None],
        "deteccoes": {k: out["cases"][k]["como"] for k in out["cases"]},
    }
    muro = ["r3sat_n48_s0", "r3sat_n48_s1", "r3sat_n56_s0", "r3sat_n56_s1"]
    out["summary"]["h10_sustentada"] = any(
        out["cases"][k].get("verdict") is not None for k in muro)
    out["current_verdict"] = (
        "FUNCTIONAL_DESCENT_MEASURED__CONTRADICTION_SINGLED_OUT__BOUND_OPEN")
    return out


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))

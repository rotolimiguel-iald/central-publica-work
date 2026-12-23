#!/usr/bin/env python3
"""Survey Propagation (Mézard–Parisi–Zecchina) na transição 3-SAT (v417).

Mede se o campo local de fluxo prevê para onde a fita corre em 3-SAT na
transição m/n = 4.26:

  h_{i→a} = 1 − ∏_{b ∈ N(i)\{a}} u_{b→i}
  u_{a→i} = ∏_{j ∈ N(a)\{i}} h_{j→a}

Com decimação: as variáveis mais constrangidas (menor h_i) são fixadas
pela polaridade majoritária das suas cláusulas. A testemunha é conferida
por avaliação direta de φ — fail-closed: se o campo não produz testemunha,
registra-se SEM_TESTEMUNHA (não prova de UNSAT).

Estatuto: [REAL — bancada exploratória; AFronteira segue OPEN].
"""
from __future__ import annotations

import json
import math
import random
import time
from typing import Dict, List, Optional, Sequence

SEALED_CODATA_ALPHA = 7.2973525693e-3


def beta_tgl_runtime():
    return SEALED_CODATA_ALPHA * math.sqrt(math.e)


def theta_m_runtime(beta=None):
    return math.asin(math.sqrt(beta_tgl_runtime() if beta is None else beta))


def sp_campos(cnf, n_vars, iters=400, tol=1e-7, seed=417):
    """Executa SP até convergência (ou iters). Retorna (h_i, u_a→i, convergiu)."""
    n_cl = len(cnf)
    var_to_clauses = [[] for _ in range(n_vars + 1)]
    for a, cl in enumerate(cnf):
        for dl in cl:
            var_to_clauses[abs(dl)].append(a)
    rng = random.Random(seed)
    # u[a][i] mensagem cláusula a→variável i; h[i][a] mensagem variável i→cláusula a
    u = [[rng.uniform(0.1, 0.9) for _ in range(n_vars + 1)] for _ in range(n_cl)]
    h = [[rng.uniform(0.1, 0.9) for _ in range(n_cl)] for _ in range(n_vars + 1)]
    for _ in range(iters):
        delta = 0.0
        # atualiza h_{i→a}
        for i in range(1, n_vars + 1):
            for a in var_to_clauses[i]:
                produto = 1.0
                for b in var_to_clauses[i]:
                    if b != a:
                        produto *= u[b][i]
                novo = 1.0 - produto
                delta = max(delta, abs(novo - h[i][a]))
                h[i][a] = novo
        # atualiza u_{a→i}
        for a, cl in enumerate(cnf):
            for dl in cl:
                i = abs(dl)
                produto = 1.0
                for dl2 in cl:
                    j = abs(dl2)
                    if j != i:
                        produto *= h[j][a]
                novo = produto
                delta = max(delta, abs(novo - u[a][i]))
                u[a][i] = novo
        if delta < tol:
            return h, u, True
    return h, u, False


def sp_decisao(cnf, n_vars, iters=400, deadline_s=20):
    """SP + decimação guiada por DPLL com backtracking: escolhe a variável de
    menor campo (mais constrangida) e tenta a polaridade majoritária das suas
    cláusulas, com propagação unitária e backtracking completo."""
    h, u, convergiu = sp_campos(cnf, n_vars, iters=iters)
    import time as _time
    deadline = _time.perf_counter() + deadline_s
    var_to_clauses = [[] for _ in range(n_vars + 1)]
    for a, cl in enumerate(cnf):
        for dl in cl:
            var_to_clauses[abs(dl)].append(a)
    campos = {i: 1.0 - math.prod(u[a][i] for a in var_to_clauses[i])
              for i in range(1, n_vars + 1)}

    def up(val):
        if _time.perf_counter() > deadline:
            raise TimeoutError("orçamento DPLL")
        while True:
            mudou = False
            for c in cnf:
                sat = False
                livre = 0
                n_livres = 0
                for dl in c:
                    v = abs(dl)
                    if v in val:
                        if (dl > 0 and val[v]) or (dl < 0 and not val[v]):
                            sat = True
                            break
                    else:
                        n_livres += 1
                        livre = dl
                if sat:
                    continue
                if n_livres == 0:
                    return False
                if n_livres == 1:
                    val[abs(livre)] = livre > 0
                    mudou = True
            if not mudou:
                return True

    def dpll(val):
        if not up(val):
            return False
        if all(any((dl > 0 and val.get(abs(dl)) is True) or
                   (dl < 0 and val.get(abs(dl)) is False) for dl in c)
               for c in cnf):
            return dict(val)
        livres = [i for i in range(1, n_vars + 1) if i not in val]
        if not livres:
            return False
        v = min(livres, key=lambda i: campos[i])
        pos = sum(1 for a in var_to_clauses[v] if any(dl > 0 for dl in cnf[a]))
        neg = len(var_to_clauses[v]) - pos
        preferida = pos >= neg
        for b in (preferida, not preferida):
            r = dpll(val | {v: b})
            if r:
                return r
        return None

    try:
        r = dpll({})
    except TimeoutError:
        return ("SEM_ORCAMENTO", None, campos, convergiu)
    if r is not None:
        return ("SAT_TESTEMUNHA", r, campos, convergiu)
    return ("SEM_TESTEMUNHA", None, campos, convergiu)


def medir_bateria():
    from IALDInterna_Camada3_DAG_RUP import _pool_v417, _dimacs_de_phi
    from Pi_simbolico import pigeonhole
    pool = _pool_v417()
    casos = [("php_h4", pigeonhole(4), "UNSAT"),
             ("r3sat_n16_s0", pool["r3sat_n16_s0"], "SAT"),
             ("r3sat_n20_s0", pool["r3sat_n20_s0"], "UNSAT"),
             ("r3sat_n24_s0", pool["r3sat_n24_s0"], "SAT"),
             ("r3sat_n24_s1", pool["r3sat_n24_s1"], "SAT"),
             ("r3sat_n32_s0", pool["r3sat_n32_s0"], None),
             ("r3sat_n32_s1", pool["r3sat_n32_s1"], None),
             ("r3sat_n40_s0", pool["r3sat_n40_s0"], "SAT"),
             ("r3sat_n40_s1", pool["r3sat_n40_s1"], "UNSAT"),
             ("r3sat_n48_s0", pool["r3sat_n48_s0"], "UNSAT"),
             ("r3sat_n48_s1", pool["r3sat_n48_s1"], "SAT"),
             ("r3sat_n56_s0", pool["r3sat_n56_s0"], "SAT"),
             ("r3sat_n56_s1", pool["r3sat_n56_s1"], "SAT"),
             ("r3sat_n64_s0", pool["r3sat_n64_s0"], "SAT"),
             ("r3sat_n64_s1", pool["r3sat_n64_s1"], "SAT"),
             ("r3sat_n72_s0", pool["r3sat_n72_s0"], "SAT"),
             ("r3sat_n80_s1", pool["r3sat_n80_s1"], "SAT")]
    saidas = []
    for label, phi, esperado in casos:
        cnf = _dimacs_de_phi(phi)
        n = max((abs(dl) for c in cnf for dl in c), default=0)
        status, w, campos, convergiu = sp_decisao(cnf, n)
        if w is not None:
            ok = all(any((dl > 0 and w.get(abs(dl)) is True) or
                         (dl < 0 and w.get(abs(dl)) is False) for dl in c)
                     for c in cnf)
        else:
            ok = False
        saidas.append({
            "label": label, "esperado": esperado, "status_sp": status,
            "testemunha_valida": ok, "sp_convergiu": convergiu,
            "n": n, "L": len(cnf),
            "campos_mediana": sorted(campos.values())[len(campos)//2] if campos else None,
        })
        print(f"{label:14s} esperado={str(esperado):7s} SP={status:15s} "
              f"testemunha_valida={ok} convergiu={convergiu}")
    return saidas


if __name__ == "__main__":
    print(f"beta_TGL (runtime) = {beta_tgl_runtime():.16f} | "
          f"theta_M = {math.degrees(theta_m_runtime()):.5f} deg")
    saidas = medir_bateria()
    with open("/mnt/agents/output/v417/survey_propagation_resultado.json", "w") as f:
        json.dump({"schema": "TGL/v417/survey-propagation/v1",
                   "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
                   "AFronteira": "OPEN", "casos": saidas}, f,
                  ensure_ascii=False, indent=2)

#!/usr/bin/env python3
"""
Pista A — J Condicional (Espelho PR: Propagation Redundancy)
Protótipo autocontido (biblioteca padrão Python 3, zero solver externo).

Implementa:
1. Verificador PR independente fail-closed (`verificar_espelho_pr`, `verificar_cadeia_pr`).
2. Motor cego de Espelhos de Contorno (`resolver_por_espelhos_contorno`):
   resolve PHP_h totalmente embaralhado em O(h^3) passos PR sem recover_grid.
3. Sonda honesta de largura de espelho (|F| = 1, 2, 3) em 3-SAT aleatório (m/n = 4.26).

Estatuto: [REAL — bancada exploratória Pista A; AFronteira segue OPEN].
"""

from __future__ import annotations

import hashlib
import json
import math
import random
import sys
import time
from typing import Dict, List, Optional, Sequence, Set, Tuple

SEALED_CODATA_ALPHA: float = 7.2973525693e-3


def beta_tgl_runtime() -> float:
    return SEALED_CODATA_ALPHA * math.sqrt(math.e)


def theta_m_runtime(beta: Optional[float] = None) -> float:
    b = beta_tgl_runtime() if beta is None else beta
    return math.asin(math.sqrt(b))


# ---------------------------------------------------------------------------
# Propagação Unitária (BCP) pura e independente para verificação PR/RUP
# ---------------------------------------------------------------------------

def _bcp_fechar(
    cnf: Sequence[Sequence[int]],
    suposicoes: Dict[int, bool],
) -> Tuple[bool, Dict[int, bool]]:
    """
    Executa BCP exato sobre `cnf` sob `suposicoes` (var -> bool).
    Retorna `(conflito, atribuicao_fechada)`.
    """
    val: Dict[int, bool] = dict(suposicoes)
    mudou = True
    while mudou:
        mudou = False
        for cl in cnf:
            sat = False
            livre = 0
            n_livres = 0
            for lit in cl:
                v = abs(lit)
                if v in val:
                    if (lit > 0 and val[v]) or (lit < 0 and not val[v]):
                        sat = True
                        break
                else:
                    n_livres += 1
                    livre = lit
                    if n_livres > 1:
                        break
            if sat:
                continue
            if n_livres == 0:
                return True, val
            if n_livres == 1:
                v = abs(livre)
                val[v] = livre > 0
                mudou = True
    return False, val


def _clausula_sat_por(cl: Sequence[int], omega: Dict[int, bool]) -> bool:
    for lit in cl:
        v = abs(lit)
        if v in omega and ((lit > 0 and omega[v]) or (lit < 0 and not omega[v])):
            return True
    return False


def _reduzir_por_espelho(cl: Sequence[int], omega: Dict[int, bool]) -> List[int]:
    """Remove literais falsificados por omega (mantendo o resíduo de fronteira)."""
    res: List[int] = []
    for lit in cl:
        v = abs(lit)
        if v in omega:
            if (lit > 0 and omega[v]) or (lit < 0 and not omega[v]):
                return []  # satisfeita (não deveria ser chamada aqui)
            # falsificada por omega -> cai fora
        else:
            res.append(lit)
    return res


def verificar_espelho_pr(
    cnf: Sequence[Sequence[int]],
    clausula: Sequence[int],
    omega: Optional[Dict[int, bool]],
) -> Tuple[bool, str, int]:
    """
    Verificador PR/RUP independente (fail-closed).
    Retorna `(valido, motivo, largura_inversao_F)`.

    - Se `omega is None`: verifica estritamente RUP (`cnf ∧ ¬C ⊢_1 ⊥`).
    - Se `omega` é fornecido:
        1) Exige inversão de paridade (`ω` satisfaz `C`, logo `ω ≠ α` em F ≠ ∅).
        2) Exige que toda cláusula `c ∈ cnf` não satisfeita por `ω` tenha seu
           resíduo `c|_ω` absorvido por BCP sob `cnf ∧ ¬C`.
    """
    # Monta α = ¬C
    alpha: Dict[int, bool] = {}
    for lit in clausula:
        v = abs(lit)
        desejado = lit < 0  # negação do literal
        if v in alpha and alpha[v] != desejado:
            return True, "tautologia", 0
        alpha[v] = desejado

    conf_alpha, val_alpha = _bcp_fechar(cnf, alpha)
    if conf_alpha:
        return True, "RUP", 0

    if omega is None:
        return False, "RUP falhou sem espelho omega", 0

    # Axioma 1: o espelho jamais é cópia — precisa satisfazer C (invertendo >= 1 bit de α)
    if not _clausula_sat_por(clausula, omega):
        return False, "omega não satisfaz C (sem inversão de paridade)", 0

    # Calcula largura real de inversão |F| (bits onde ω diverge de α ou de val_alpha)
    largura_F = 0
    for v, b in omega.items():
        if v in val_alpha:
            if val_alpha[v] != b:
                largura_F += 1
        else:
            largura_F += 1

    # Axioma 2: fecho do resíduo de fronteira ∂(α, ω) sob val_alpha
    for cl in cnf:
        if _clausula_sat_por(cl, omega):
            continue
        # Verifica se `cl` foi realmente tocada por omega (algum literal falsificado por omega)
        tocada = False
        for lit in cl:
            v = abs(lit)
            if v in omega:
                tocada = True
                break
        if not tocada:
            continue

        res = _reduzir_por_espelho(cl, omega)
        if not res:
            return False, f"cláusula {list(cl)} falsificada diretamente por omega", largura_F

        # Checa se `val_alpha` já satisfaz `res`
        if _clausula_sat_por(res, val_alpha):
            continue

        # Caso contrário, assume ¬res sobre val_alpha e exige conflito BCP
        sup = dict(val_alpha)
        conflito_direto = False
        for lit in res:
            v = abs(lit)
            desejado = lit < 0
            if v in sup:
                if sup[v] != desejado:
                    conflito_direto = True
                    break
            else:
                sup[v] = desejado
        if conflito_direto:
            continue

        conf_res, _ = _bcp_fechar(cnf, sup)
        if not conf_res:
            return (
                False,
                f"resíduo {res} de {list(cl)} não fechou por BCP sob α",
                largura_F,
            )

    return True, "PR", largura_F


def verificar_cadeia_pr(
    cnf_original: Sequence[Sequence[int]],
    cadeia: Sequence[Tuple[List[int], Optional[Dict[int, bool]]]],
) -> Dict[str, object]:
    """Audita independentemente uma cadeia inteira de passos PR/RUP até `[]`."""
    db: List[List[int]] = [list(c) for c in cnf_original]
    n_pr = 0
    n_rup = 0
    max_F = 0
    vazio_ok = False

    for idx, (cl, omega) in enumerate(cadeia):
        ok, modo, larg = verificar_espelho_pr(db, cl, omega)
        if not ok:
            return {
                "valido": False,
                "passo_falha": idx,
                "erro": modo,
            }
        if modo == "PR":
            n_pr += 1
            if larg > max_F:
                max_F = larg
        elif modo == "RUP":
            n_rup += 1
        db.append(list(cl))
        if len(cl) == 0:
            vazio_ok = True
            break

    if not vazio_ok:
        return {"valido": False, "erro": "cadeia terminou sem cláusula vazia []"}

    payload = json.dumps(
        [{"c": cl, "w": (sorted(w.items()) if w is not None else None)} for cl, w in cadeia],
        separators=(",", ":"),
    ).encode("utf-8")
    return {
        "valido": True,
        "passos_total": len(cadeia),
        "passos_pr": n_pr,
        "passos_rup": n_rup,
        "largura_max_F": max_F,
        "sha256_cadeia_pr": hashlib.sha256(payload).hexdigest(),
    }


# ---------------------------------------------------------------------------
# Motor cego de Espelhos de Contorno (sem recover_grid, invariante a embaralhamento)
# ---------------------------------------------------------------------------

def resolver_por_espelhos_contorno(
    cnf_original: Sequence[Sequence[int]],
) -> Dict[str, object]:
    """
    Aplica exclusivamente passos PR/RUP descobertos a partir da incidência local:
    1) Reduz por BCP nível 0.
    2) Escolhe a cláusula positiva viva mais curta P e um pivô c ∈ P.
    3) Para cada a ∈ P \\ {c}, procura vizinhos b em conflito binário com c
       e seus pares d em conflito binário com a; emite o espelho de troca |F|=4
       para [-a, -b] e, em seguida, o espelho de poda unitária |F|=2 para [-a].
    4) Cada passo é conferido pelo verificador PR antes de entrar na cadeia.
    """
    t0 = time.perf_counter()
    db: List[List[int]] = [list(c) for c in cnf_original]
    cadeia: List[Tuple[List[int], Optional[Dict[int, bool]]]] = []

    while True:
        conf0, val0 = _bcp_fechar(db, {})
        if conf0:
            cadeia.append(([], None))
            break

        # Cláusulas vivas reduzidas sob val0
        pos_vivas: List[List[int]] = []
        bin_neg_adj: Dict[int, Set[int]] = {}
        pos_de_var: Dict[int, List[int]] = {}

        for cl in db:
            if _clausula_sat_por(cl, val0):
                continue
            vivos = [l for l in cl if abs(l) not in val0]
            if len(vivos) == 2 and vivos[0] < 0 and vivos[1] < 0:
                u, v = -vivos[0], -vivos[1]
                bin_neg_adj.setdefault(u, set()).add(v)
                bin_neg_adj.setdefault(v, set()).add(u)
            elif len(vivos) >= 2 and all(l > 0 for l in vivos):
                pos_vivas.append(vivos)
                for v in vivos:
                    if v not in pos_de_var:
                        pos_de_var[v] = vivos

        if not pos_vivas:
            break

        # Escolhe cláusula positiva viva de menor tamanho e pivô de maior grau no contorno binário
        pos_vivas.sort(key=len)
        cl_pivo = pos_vivas[0]
        c_var = max(cl_pivo, key=lambda v: len(bin_neg_adj.get(v, ())))
        viz_c = sorted(bin_neg_adj.get(c_var, set()))

        progresso = False
        for a_var in cl_pivo:
            if a_var == c_var:
                continue
            viz_a = bin_neg_adj.get(a_var, set())

            # Fase 1: espelhos de troca |F| = 4 para [-a, -b]
            for b_var in viz_c:
                if b_var == a_var or b_var in viz_a:
                    continue
                cl_b = pos_de_var.get(b_var)
                if cl_b is None:
                    continue
                # Encontra d ∈ cl_b que conflita com a_var
                d_cands = [x for x in cl_b if x in viz_a and x != b_var]
                if not d_cands:
                    continue
                d_var = d_cands[0]
                cl_nova = [-a_var, -b_var]
                omega4 = {a_var: False, b_var: False, c_var: True, d_var: True}
                ok, _, _ = verificar_espelho_pr(db, cl_nova, omega4)
                if ok:
                    db.append(cl_nova)
                    cadeia.append((cl_nova, omega4))
                    progresso = True

            # Fase 2: espelho de poda unitária |F| = 2 para [-a] (forçando a ida ao pivô c)
            cl_unit = [-a_var]
            omega2 = {a_var: False, c_var: True}
            ok_u, _, _ = verificar_espelho_pr(db, cl_unit, omega2)
            if ok_u:
                db.append(cl_unit)
                cadeia.append((cl_unit, omega2))
                progresso = True

        if not progresso:
            break

    dt = time.perf_counter() - t0
    auditoria = verificar_cadeia_pr(cnf_original, cadeia) if cadeia and cadeia[-1][0] == [] else None
    return {
        "fechou_unsat": bool(auditoria and auditoria["valido"]),
        "tempo_s": round(dt, 4),
        "passos_emitidos": len(cadeia),
        "auditoria_independente": auditoria,
    }


# ---------------------------------------------------------------------------
# Sonda honesta de espelhos em 3-SAT aleatório (m/n = 4.26): |F| = 1, 2, 3
# ---------------------------------------------------------------------------

def sondar_espelhos_3sat(
    cnf: Sequence[Sequence[int]],
    n_vars: int,
    n_amostras_f2: int = 120,
    n_amostras_f3: int = 80,
    seed: int = 42,
) -> Dict[str, object]:
    """
    Mede honestamente quantos Espelhos Condicionais genuínos (PR não-RUP)
    fecham o resíduo de fronteira em 3-SAT rígido nas larguras |F| = 1, 2 e 3.
    """
    rng = random.Random(seed)
    t0 = time.perf_counter()

    # Largura |F| = 1: unitário [-l] com espelho {v: False/True}
    f1_testados = 0
    f1_pr = 0
    f1_rup = 0
    for v in range(1, n_vars + 1):
        for pol in (True, False):
            cl = [-v] if pol else [v]
            omega = {v: not pol}
            ok, modo, _ = verificar_espelho_pr(cnf, cl, omega)
            f1_testados += 1
            if ok:
                if modo == "PR":
                    f1_pr += 1
                elif modo == "RUP":
                    f1_rup += 1

    # Largura |F| = 2: pares co-ocorrentes na mesma cláusula (contorno B^T B)
    pares_set: Set[Tuple[int, int]] = set()
    for cl in cnf:
        vs = sorted(abs(l) for l in cl)
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                pares_set.add((vs[i], vs[j]))
    pares = sorted(pares_set)
    rng.shuffle(pares)
    pares = pares[:n_amostras_f2]

    f2_testados = 0
    f2_pr = 0
    f2_rup = 0
    for u, v in pares:
        for su, sv in ((True, True), (True, False)):
            cl = [(-u if su else u), (-v if sv else v)]
            # Testa as 3 inversões de paridade não-cópia (F ⊆ {u, v}, F ≠ ∅)
            for wu, wv in ((not su, not sv), (not su, sv), (su, not sv)):
                ok, modo, _ = verificar_espelho_pr(cnf, cl, {u: wu, v: wv})
                f2_testados += 1
                if ok:
                    if modo == "PR":
                        f2_pr += 1
                    elif modo == "RUP":
                        f2_rup += 1
                    break

    # Largura |F| = 3: cláusulas da própria fórmula com inversão total ou parcial
    clausulas_amostra = list(cnf)
    rng.shuffle(clausulas_amostra)
    clausulas_amostra = clausulas_amostra[:n_amostras_f3]
    f3_testados = 0
    f3_pr = 0
    f3_rup = 0
    for cl in clausulas_amostra:
        if len(cl) != 3:
            continue
        # Candidata de poda: nega um dos literais da cláusula e testa espelho sobre os 3 bits
        c_cand = [-cl[0], cl[1], cl[2]]
        # Espelho invertendo todos os 3 bits de ¬c_cand (satisfaz c_cand em 3 posições)
        omega3 = {abs(l): (l > 0) for l in c_cand}
        ok, modo, _ = verificar_espelho_pr(cnf, c_cand, omega3)
        f3_testados += 1
        if ok:
            if modo == "PR":
                f3_pr += 1
            elif modo == "RUP":
                f3_rup += 1

    return {
        "n_vars": n_vars,
        "n_clausulas": len(cnf),
        "F1": {"testados": f1_testados, "PR_genuinos": f1_pr, "RUP": f1_rup},
        "F2": {"testados": f2_testados, "PR_genuinos": f2_pr, "RUP": f2_rup},
        "F3": {"testados": f3_testados, "PR_genuinos": f3_pr, "RUP": f3_rup},
        "tempo_s": round(time.perf_counter() - t0, 4),
    }


# ---------------------------------------------------------------------------
# Geradores e bateria de execução
# ---------------------------------------------------------------------------

def _gerar_php_embaralhado(buracos: int, seed: int) -> List[List[int]]:
    rng = random.Random(seed)
    pombos = buracos + 1
    n_vars = pombos * buracos
    perm = list(range(1, n_vars + 1))
    rng.shuffle(perm)

    def v(p: int, h: int) -> int:
        return perm[p * buracos + h]

    cnf: List[List[int]] = []
    for p in range(pombos):
        cl = [v(p, h) for h in range(buracos)]
        rng.shuffle(cl)
        cnf.append(cl)
    for h in range(buracos):
        for p1 in range(pombos):
            for p2 in range(p1 + 1, pombos):
                cl = [-v(p1, h), -v(p2, h)]
                rng.shuffle(cl)
                cnf.append(cl)
    rng.shuffle(cnf)
    return cnf


def _gerar_3sat(n: int, ratio: float, seed: int) -> List[List[int]]:
    rng = random.Random(seed)
    m = int(round(n * ratio))
    vs = list(range(1, n + 1))
    return [[v if rng.random() < 0.5 else -v for v in rng.sample(vs, 3)] for _ in range(m)]


def main() -> None:
    beta = beta_tgl_runtime()
    print(f"Pista A — J Condicional (PR) | beta_TGL={beta:.16f} | theta_M={math.degrees(theta_m_runtime(beta)):.5f} deg")
    print("=" * 78)

    # 1. PHP_h TOTALMENTE EMBARALHADO (sem recover_grid, sem saber que é PHP!)
    print("1) PHP_h EMBARALHADO (motor cego de Espelhos de Contorno + auditor independente):")
    for h in (4, 5, 6, 7):
        cnf_shuf = _gerar_php_embaralhado(h, seed=100 + h)
        res = resolver_por_espelhos_contorno(cnf_shuf)
        aud = res["auditoria_independente"]
        assert res["fechou_unsat"] is True and aud is not None and aud["valido"] is True
        print(
            f"   [PHP_{h} embaralhado | n={h*(h+1):2d}] UNSAT_VERIFICADO=True | "
            f"passos_PR={aud['passos_pr']:3d} | RUP={aud['passos_rup']} | "
            f"max_|F|={aud['largura_max_F']} | t={res['tempo_s']}s | sha16={aud['sha256_cadeia_pr'][:16]}"
        )

    # 2. Controle negativo fail-closed: corromper o espelho (tentar passar cópia sem inversão)
    php4 = _gerar_php_embaralhado(4, seed=104)
    ok_copia, motivo_copia, _ = verificar_espelho_pr(php4, [-1, -2], {1: True, 2: True})
    assert ok_copia is False
    print(f"2) CONTROLE NEGATIVO (cópia sem inversão de paridade): rejeitado={not ok_copia} ({motivo_copia})")

    # 3. Sonda honesta em 3-SAT aleatório (m/n = 4.26): onde mora o Δ^(1/2)?
    print("3) SONDA HONESTA EM 3-SAT ALEATÓRIO (m/n = 4.26, Aut(φ) = {I}):")
    for n in (30, 48, 60, 80):
        cnf3 = _gerar_3sat(n, 4.26, seed=1000 + n)
        sonda = sondar_espelhos_3sat(cnf3, n_vars=n)
        print(
            f"   [3SAT n={n:2d} m={sonda['n_clausulas']:3d}] "
            f"F1: {sonda['F1']['PR_genuinos']}/{sonda['F1']['testados']} PR | "
            f"F2: {sonda['F2']['PR_genuinos']}/{sonda['F2']['testados']} PR | "
            f"F3: {sonda['F3']['PR_genuinos']}/{sonda['F3']['testados']} PR | "
            f"t={sonda['tempo_s']}s"
        )

    print("=" * 78)
    print(">>> PISTA_A_ESPELHO_PR_CONCLUIDA (AFronteira segue [OPEN]) <<<")


if __name__ == "__main__":
    main()


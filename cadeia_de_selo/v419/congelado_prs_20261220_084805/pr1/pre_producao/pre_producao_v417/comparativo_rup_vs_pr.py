#!/usr/bin/env python3
"""Comparativo real RUP puro vs. Híbrido RUP+PR (v417, Pista A).

Três grupos, exigindo prova_hibrida_verificada=True em UNSAT e
modelo_verificado=True em SAT, com status, conflitos, passos PR/RUP,
max|F|, tempo e sha16 por ponto.
"""
from __future__ import annotations

import json
import sys

sys.path.insert(0, "/mnt/agents/output/v417")
from IALDInterna_Camada3_DAG_RUP import _pool_v417, _dimacs_de_phi
from IALDInterna_Camada3_Hibrida_RUP_PR import (
    resolver_camada3_hibrida, _gerar_php_embaralhado, _gerar_3sat,
)
from Pi_simbolico import pigeonhole


def medir(cnf, label, grupo):
    out = {"label": label, "grupo": grupo}
    for modo in (False, True):
        r = resolver_camada3_hibrida(cnf, habilitar_pr=modo)
        est = r["estatisticas"]
        aud = r.get("auditoria_prova", {})
        out["RUP" if not modo else "HIBRIDO"] = {
            "status": r["status"],
            "conflitos": est["conflitos"],
            "passos_total": aud.get("passos_total"),
            "passos_pr": aud.get("passos_pr"),
            "passos_rup": aud.get("passos_rup"),
            "passos_pr_fortalecimento": est.get("passos_pr_fortalecimento"),
            "passos_pr_cubo": est.get("passos_pr_cubo"),
            "max_F": aud.get("largura_max_F"),
            "tempo_solve_s": est["tempo_solve_s"],
            "tempo_verificacao_s": r.get("tempo_verificacao_s"),
            "prova_hibrida_verificada": r.get("prova_hibrida_verificada"),
            "modelo_verificado": r.get("modelo_verificado"),
            "sha16": (aud.get("sha256_prova_hibrida") or "")[:16],
        }
    # exigências fail-closed
    for modo in ("RUP", "HIBRIDO"):
        st = out[modo]["status"]
        if st == "UNSAT":
            assert out[modo]["prova_hibrida_verificada"] is True, (label, modo)
        elif st == "SAT":
            assert out[modo]["modelo_verificado"] is True, (label, modo)
    return out


def run():
    pool = _pool_v417()
    rows = []
    # Grupo A: os 3 pontos de parede UNSAT
    for label in ("r3sat_n72_s1", "r3sat_n80_s0", "r3sat_n96_s0"):
        rows.append(medir(_dimacs_de_phi(pool[label]), label, "A_parede_UNSAT"))
    # Grupo B: PHP embaralhado
    for h in (5, 6, 7):
        rows.append(medir(_gerar_php_embaralhado(h, seed=200 + h),
                          f"php_shuf_{h}", "B_php_embaralhado"))
    # Grupo C: 3-SAT aleatório m/n=4.26, 3 seeds por n
    for n in (48, 60, 80, 96):
        for seed in (1, 2, 3):
            rows.append(medir(_gerar_3sat(n, 4.26, seed),
                              f"r3sat_n{n}_s{seed}", "C_3sat_4.26"))
    # n96_s1: o ponto SAT da parede
    rows.append(medir(_dimacs_de_phi(pool["r3sat_n96_s1"]),
                      "r3sat_n96_s1", "A_parede_SAT"))
    out = {"schema": "TGL/v417/comparativo-rup-vs-pr/v1",
           "not_claimed": ["P=NP", "P!=NP", "cota uniforme provada"],
           "AFronteira": "OPEN", "rows": rows}
    # resumo: PR acendeu? reduziu conflitos?
    acendeu = [r["label"] for r in rows
               if (r["HIBRIDO"]["passos_pr"] or 0) > 0
               or (r["HIBRIDO"]["passos_pr_fortalecimento"] or 0) > 0
               or (r["HIBRIDO"]["passos_pr_cubo"] or 0) > 0]
    reduziu = [r["label"] for r in rows
               if r["HIBRIDO"]["conflitos"] < r["RUP"]["conflitos"]]
    out["resumo"] = {
        "casos": len(rows),
        "pr_acendeu_casos": acendeu,
        "conflitos_reduziram_casos": reduziu,
        "parede_A_pr": {r["label"]: r["HIBRIDO"]["passos_pr"]
                        for r in rows if r["grupo"] == "A_parede_UNSAT"},
        "veredito": ("PR acendeu e reduziu conflitos nos 3 pontos de parede"
                     if all(r["HIBRIDO"]["conflitos"] < r["RUP"]["conflitos"]
                            for r in rows if r["grupo"] == "A_parede_UNSAT")
                     else "PR restrito ao setor simétrico/misto — veredito medido"),
    }
    return out


if __name__ == "__main__":
    resultado = run()
    with open("/mnt/agents/output/v417/comparativo_rup_vs_pr_resultado.json", "w") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)
    for r in resultado["rows"]:
        h, u = r["HIBRIDO"], r["RUP"]
        pr = h['passos_pr'] if h['passos_pr'] is not None else 0
        rup = h['passos_rup'] if h['passos_rup'] is not None else 0
        mf = h['max_F'] if h['max_F'] is not None else 0
        print(f"{r['label']:18s} | RUP conf={u['conflitos']:4d} | HIB conf={h['conflitos']:4d} "
              f"PR={pr:3d} RUP={rup:4d} maxF={mf} "
              f"t={h['tempo_solve_s']:.4f}s status={h['status']}")
    print("=" * 72)
    print(json.dumps(resultado["resumo"], ensure_ascii=False, indent=2))

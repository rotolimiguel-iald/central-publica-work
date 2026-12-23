#!/usr/bin/env python3
"""J_imagem_invariancia.py (oficina, 11/12/2026)

Teste de invariancia: a contagem de imagens vivas distintas por corte depende da ordem em que
os Nomes sao lidos? Mesmas 56 formulas de J_imagem_no_corte (3-SAT, razao 4,26, n=10..22) e
calibracao estruturada (h pombos em h buracos, satisfazivel, Z = h!). Para cada formula,
ORDENS ordens aleatorias de leitura (a primeira e a identidade). Medida, nao cota.
"""
import itertools, json, math, random, sys, time
import numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from J_imagem_no_corte import random_3sat, truth_table

ORDENS = 12

def profile(phi, n, perm):
    phi2 = tuple(tuple((perm[v], p) for v, p in C) for C in phi)
    tt = truth_table(phi2, n)
    Z = int(tt.sum())
    prof = []
    for k in range(n + 1):
        M = tt.reshape(1 << k, 1 << (n - k))
        M = M[M.any(axis=1)]
        prof.append(0 if M.shape[0] == 0 else int(np.unique(np.packbits(M, axis=1), axis=0).shape[0]))
    return Z, prof

def php_sat(h):
    var = lambda p, k: p * h + k
    cl = [tuple((var(p, k), True) for k in range(h)) for p in range(h)]
    for k in range(h):
        for p, q in itertools.combinations(range(h), 2):
            cl.append(((var(p, k), False), (var(q, k), False)))
    return tuple(cl)

def study(name, phi, n, rng):
    rows = []
    for j in range(ORDENS):
        perm = list(range(n))
        if j: rng.shuffle(perm)
        Z, prof = profile(phi, n, perm)
        rows.append({"Z": Z, "max": max(prof), "soma": sum(prof), "perfil": prof})
    Zs = {r["Z"] for r in rows}; mx = [r["max"] for r in rows]; sm = [r["soma"] for r in rows]
    perfis = {tuple(r["perfil"]) for r in rows}
    return {"nome": name, "n": n, "Z": rows[0]["Z"], "Z_invariante": len(Zs) == 1,
            "max_min": min(mx), "max_max": max(mx), "soma_min": min(sm), "soma_max": max(sm),
            "perfis_distintos": len(perfis), "ordens": ORDENS,
            "max_le_Z": all(m <= max(rows[0]["Z"], 0) for m in mx),
            "extremos_invariantes": all(r["perfil"][0] == (1 if rows[0]["Z"] else 0) and
                                        r["perfil"][-1] == (1 if rows[0]["Z"] else 0) for r in rows),
            "perfil_identidade": rows[0]["perfil"]}

def main():
    t0 = time.time(); rng = random.Random(20261211); out = []
    for n in (10, 12, 14, 16, 18, 20, 22):
        for seed in range(8):
            r = study(f"r3sat_n{n}_seed{1000*n+seed}", random_3sat(n, 1000 * n + seed), n, rng)
            out.append(r); print({k: v for k, v in r.items() if k != "perfil_identidade"}, flush=True)
    cal = []
    for h in (3, 4):
        r = study(f"pombos_{h}_em_{h}", php_sat(h), h * h, rng)
        cal.append(r); print({k: v for k, v in r.items() if k != "perfil_identidade"}, flush=True)
    sat = [r for r in out if r["Z"] > 0]
    res = {"formulas": len(out), "falsas": len(out) - len(sat),
           "Z_invariante_em_todas": all(r["Z_invariante"] for r in out + cal),
           "falsas_perfil_nulo_em_toda_ordem": all(r["max_max"] == 0 for r in out if r["Z"] == 0),
           "verdadeiras_com_max_invariante": sum(1 for r in sat if r["max_min"] == r["max_max"]),
           "verdadeiras_com_soma_invariante": sum(1 for r in sat if r["soma_min"] == r["soma_max"]),
           "verdadeiras_com_perfil_invariante": sum(1 for r in sat if r["perfis_distintos"] == 1),
           "verdadeiras": len(sat),
           "max_le_Z_em_todas": all(r["max_le_Z"] for r in out + cal),
           "extremos_invariantes_em_todas": all(r["extremos_invariantes"] for r in out + cal),
           "verdadeiras_com_Z_1": sum(1 for r in sat if r["Z"] == 1),
           "Z_1_perfil_invariante": all(r["perfis_distintos"] == 1 for r in sat if r["Z"] == 1),
           "maior_razao_max": max(r["max_max"] / r["max_min"] for r in sat)}
    print(res)
    json.dump({"schema": "TGL/v417/J-imagem-invariancia/v1", "nota": "medida, nao cota; AFronteira segue OPEN",
               "resumo": res, "formulas": out, "calibracao": cal, "tempo_s": round(time.time() - t0, 1)},
              open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
main()

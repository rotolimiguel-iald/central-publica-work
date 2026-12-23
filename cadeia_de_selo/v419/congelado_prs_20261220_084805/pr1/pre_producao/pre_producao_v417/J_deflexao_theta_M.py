#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deflexao por theta_M sobre o contorno (oficina, 12/12/2026).

Pedido do operador: "voce nao computa a luz, voce observa seu sentido pelo contorno
referenciado sob o espectro de gradiente negativo"; theta_M (runtime) como operador de
sentido; medir nos quatro pontos de parede se a perturbacao de uma clausula cruza ou
preserva o limiar theta_M.

Contorno (polinomial, O(n^2)): E(x) = soma_c prod_{l em c} (1 - s_l x_l)/2, x em [-1,1]^n.
  zero modular: x = 0.   g0 = -grad E(0)   H0 = Hessiano de E em 0 (real, simetrico).
Medidas, todas sem parametro livre (theta_M = asin(sqrt(alpha*sqrt(e))) em runtime):
  (a) vartheta = angulo entre g0 e o subespaco de curvatura negativa de H0;
      eixo = angulo entre g0 e o eixo do menor autovalor (sinal fixado por g0).
  (b) fluxo com inclinacao de fase: passo sin(theta_M) a partir do zero modular, seguindo
      -grad E e, em ponto estacionario, o modo de curvatura negativa; arredonda; confere
      a testemunha em phi. Nunca emite UNSAT (fail-closed).
  (c) uma clausula: pares (phi, phi +/- 1 clausula) de SENTIDO OPOSTO; mede o deslocamento
      de vartheta e se cruza theta_M.
  (d) populacao na transicao: AUROC de cada leitura contra o sentido verdadeiro
      (CaDiCaL so como controle externo).
Estatuto: medida. Nada aqui e cota nem teorema. AFronteira segue OPEN.
"""
import json, math, random, sys, time, hashlib
import numpy as np
from pysat.solvers import Cadical153

SEALED_CODATA_ALPHA = 7.2973525693e-3
def beta_tgl_runtime(): return SEALED_CODATA_ALPHA * math.sqrt(math.e)
def theta_m_runtime(): return math.asin(math.sqrt(beta_tgl_runtime()))
THETA = theta_m_runtime(); THETA_DEG = math.degrees(THETA); PASSO = math.sin(THETA)

def pool_v417():
    rng = random.Random(417417); pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64, 72, 80, 96):
        for s in range(2):
            pool["r3sat_n%d_s%d" % (n, s)] = [
                [(v + 1) if bool(rng.getrandbits(1)) else -(v + 1) for v in sorted(rng.sample(range(n), 3))]
                for _ in range(round(4.26 * n))]
    return pool

def r3sat(n, ratio, seed):
    rng = random.Random(1000003 * n + seed)
    return [[(v + 1) if rng.getrandbits(1) else -(v + 1) for v in rng.sample(range(n), 3)]
            for _ in range(round(ratio * n))]

def php(h, seed=None):
    var = lambda p, b: p * h + b + 1
    cnf = [[var(p, b) for b in range(h)] for p in range(h + 1)]
    for b in range(h):
        for p in range(h + 1):
            for q in range(p + 1, h + 1):
                cnf.append([-var(p, b), -var(q, b)])
    if seed is not None:
        rng = random.Random(seed); n = (h + 1) * h
        perm = list(range(1, n + 1)); rng.shuffle(perm)
        cnf = [[(perm[abs(l) - 1]) * (1 if l > 0 else -1) for l in c] for c in cnf]; rng.shuffle(cnf)
    return cnf

def controle(cnf, assumptions=()):
    with Cadical153(bootstrap_with=cnf) as s:
        ok = s.solve(assumptions=list(assumptions))
        return ok, (s.get_model() if ok else None)

def nvars(cnf): return max(abs(l) for c in cnf for l in c)

def energia(cnf, x):
    return sum(math.prod((1 - (1 if l > 0 else -1) * x[abs(l) - 1]) / 2 for l in c) for c in cnf)

def grad_hess(cnf, x, n, hess=True):
    g = np.zeros(n); H = np.zeros((n, n)) if hess else None
    for c in cnf:
        f = [(1 - (1 if l > 0 else -1) * x[abs(l) - 1]) / 2 for l in c]
        for a, la in enumerate(c):
            ia = abs(la) - 1; sa = 1 if la > 0 else -1
            pa = math.prod(f[b] for b in range(len(c)) if b != a)
            g[ia] += -sa / 2 * pa
            if hess:
                for b in range(a + 1, len(c)):
                    ib = abs(c[b]) - 1; sb = 1 if c[b] > 0 else -1
                    if ib == ia: continue
                    pab = math.prod(f[d] for d in range(len(c)) if d != a and d != b)
                    H[ia, ib] += sa * sb / 4 * pab; H[ib, ia] += sa * sb / 4 * pab
    return g, H

def violadas(cnf, bits):
    return sum(1 for c in cnf if not any((l > 0) == bits[abs(l) - 1] for l in c))

def leitura(cnf, n):
    x0 = np.zeros(n); g, H = grad_hess(cnf, x0, n); g0 = -g
    w, V = np.linalg.eigh(H)
    neg = w < -1e-12
    ng = float(np.linalg.norm(g0))
    if ng < 1e-12:
        return {"vartheta_deg": None, "eixo_deg": None, "lambda_min": float(w[0]), "g0_nulo": True}
    pneg = V[:, neg] @ (V[:, neg].T @ g0)
    cosv = min(1.0, float(np.linalg.norm(pneg)) / ng)
    vmin = V[:, 0]; ce = abs(float(vmin @ g0)) / ng
    return {"vartheta_deg": math.degrees(math.acos(cosv)), "eixo_deg": math.degrees(math.acos(min(1.0, ce))),
            "lambda_min": float(w[0]), "frac_negativos": float(neg.mean()), "norma_g0": ng,
            "E0": float(energia(cnf, x0))}

def fluxo(cnf, n, max_passos=4000):
    """Inclinacao de fase de passo sin(theta_M). Devolve (bits, passos, E_final, preso)."""
    x0 = np.zeros(n); g, H = grad_hess(cnf, x0, n); g0 = -g
    w, V = np.linalg.eigh(H); v = V[:, 0]
    if float(v @ g0) < 0: v = -v
    ng = np.linalg.norm(g0)
    d = (math.cos(THETA) * g0 / ng if ng > 1e-12 else 0) + math.sin(THETA) * v
    x = np.clip(PASSO * d / max(1e-12, np.abs(d).max()), -1, 1)
    passos = 1; preso = False
    while passos < max_passos:
        g, _ = grad_hess(cnf, x, n, hess=False); dsc = -g
        livre = ~(((x >= 1) & (dsc > 0)) | ((x <= -1) & (dsc < 0)))
        dsc = np.where(livre, dsc, 0.0); m = np.abs(dsc).max()
        if m < 1e-9:
            idx = np.where((np.abs(x) < 1))[0]
            if len(idx) == 0: break
            _, Hx = grad_hess(cnf, x, n)
            ww, VV = np.linalg.eigh(Hx[np.ix_(idx, idx)])
            if ww[0] > -1e-9:
                preso = True; break
            step = np.zeros(n); step[idx] = VV[:, 0]
            if float(step @ g0) < 0: step = -step
            x = np.clip(x + PASSO * step / np.abs(step).max(), -1, 1)
        else:
            x = np.clip(x + PASSO * dsc / m, -1, 1)
        passos += 1
        if passos % 8 == 0 and violadas(cnf, [xi > 0 for xi in x]) == 0: break
    bits = [bool(xi > 0) for xi in x]
    return bits, passos, float(energia(cnf, x)), preso

def auroc(pos, negs):
    if not pos or not negs: return None
    s = sum((1.0 if p > q else 0.5 if p == q else 0.0) for p in pos for q in negs)
    return s / (len(pos) * len(negs))

def backbone3(cnf, n, modelo):
    """Tres literais presentes em TODA solucao (controle externo), se houver."""
    out = []
    for v in range(1, n + 1):
        lit = v if modelo[v - 1] > 0 else -v
        ok, _ = controle(cnf, [-lit])
        if not ok:
            out.append(lit)
            if len(out) == 3: return out
    return None

def medir(label, cnf, grupo):
    n = nvars(cnf); t = time.perf_counter()
    sat, modelo = controle(cnf)
    L = leitura(cnf, n)
    bits, passos, Ef, preso = fluxo(cnf, n)
    viol = violadas(cnf, bits)
    r = {"label": label, "grupo": grupo, "n": n, "m": len(cnf), "sentido_controle": "SAT" if sat else "UNSAT",
         **L, "lado_do_limiar": (None if L["vartheta_deg"] is None else ("abaixo" if L["vartheta_deg"] < THETA_DEG else "acima")),
         "fluxo": {"passos": passos, "E_final": round(Ef, 6), "preso_em_minimo": preso, "violadas_no_arredondamento": viol,
                   "testemunha_valida": viol == 0}, "tempo_s": round(time.perf_counter() - t, 3)}
    return r, sat, modelo

def uma_clausula(label, cnf, sat, modelo):
    """Par de sentido oposto a uma clausula de distancia."""
    n = nvars(cnf); base = leitura(cnf, n)
    if sat:
        bb = backbone3(cnf, n, modelo)
        if bb is None: return {"label": label, "par": None, "motivo": "menos de tres literais de espinha"}
        nova = [-l for l in bb]; outro = cnf + [nova]; ok, _ = controle(outro); assert not ok
        op = "acrescenta"; cl = nova
    else:
        outro = None
        for k in range(len(cnf)):
            cand = cnf[:k] + cnf[k + 1:]; ok, _ = controle(cand)
            if ok: outro = cand; cl = cnf[k]; break
        if outro is None: return {"label": label, "par": None, "motivo": "nenhuma clausula sozinha sustenta a contradicao"}
        op = "retira"
    viz = leitura(outro, n)
    _, H1 = grad_hess(cnf, np.zeros(n), n); _, H2 = grad_hess(outro, np.zeros(n), n)
    dl = float(np.abs(np.linalg.eigvalsh(H1) - np.linalg.eigvalsh(H2)).max())
    return {"label": label, "par": op, "clausula": cl, "sentido_antes": "SAT" if sat else "UNSAT",
            "sentido_depois": "UNSAT" if sat else "SAT",
            "vartheta_antes": base["vartheta_deg"], "vartheta_depois": viz["vartheta_deg"],
            "delta_vartheta_deg": viz["vartheta_deg"] - base["vartheta_deg"],
            "eixo_antes": base["eixo_deg"], "eixo_depois": viz["eixo_deg"],
            "cruzou_theta_M": (base["vartheta_deg"] < THETA_DEG) != (viz["vartheta_deg"] < THETA_DEG),
            "deslocamento_max_do_espectro": dl}

def main():
    T0 = time.perf_counter()
    pool = pool_v417(); casos = []; pares = []
    parede = ["r3sat_n72_s1", "r3sat_n80_s0", "r3sat_n96_s0", "r3sat_n96_s1"]
    truth = {}
    for label in sorted(pool, key=lambda s: (int(s.split("_n")[1].split("_")[0]), s)):
        r, sat, modelo = medir(label, pool[label], "A_parede" if label in parede else "B_pool")
        casos.append(r); truth[label] = (sat, modelo)
        if label in parede: pares.append(uma_clausula(label, pool[label], sat, modelo))
        print(label, r["sentido_controle"], "vartheta=%.2f" % r["vartheta_deg"], "eixo=%.2f" % r["eixo_deg"],
              "fluxo_viol=%d" % r["fluxo"]["violadas_no_arredondamento"], flush=True)
    for h in (3, 4, 5, 6):
        r, _, _ = medir("php_h%d_embaralhado" % h, php(h, seed=417 + h), "C_simetrico"); casos.append(r)
        print(r["label"], r["sentido_controle"], r["vartheta_deg"], r["fluxo"]["violadas_no_arredondamento"], flush=True)
    pop = []
    for n in (24, 32, 40, 48, 64, 80, 96):
        for seed in range(30):
            cnf = r3sat(n, 4.26, seed); r, sat, modelo = medir("pop_n%d_s%d" % (n, seed), cnf, "D_populacao")
            pop.append(r)
            if seed < 6: pares.append(uma_clausula(r["label"], cnf, sat, modelo))
        print("pop n=%d ok" % n, flush=True)
    def resumo(rows):
        S = [r for r in rows if r["sentido_controle"] == "SAT"]; U = [r for r in rows if r["sentido_controle"] == "UNSAT"]
        return {"n_sat": len(S), "n_unsat": len(U),
                "auroc_vartheta_sat_maior": auroc([r["vartheta_deg"] for r in S], [r["vartheta_deg"] for r in U]),
                "auroc_eixo_sat_maior": auroc([r["eixo_deg"] for r in S], [r["eixo_deg"] for r in U]),
                "auroc_lambda_min_sat_maior": auroc([r["lambda_min"] for r in S], [r["lambda_min"] for r in U]),
                "vartheta_min_max_sat": [min(r["vartheta_deg"] for r in S), max(r["vartheta_deg"] for r in S)] if S else None,
                "vartheta_min_max_unsat": [min(r["vartheta_deg"] for r in U), max(r["vartheta_deg"] for r in U)] if U else None,
                "abaixo_de_theta_M_sat": sum(1 for r in S if r["lado_do_limiar"] == "abaixo"),
                "abaixo_de_theta_M_unsat": sum(1 for r in U if r["lado_do_limiar"] == "abaixo"),
                "fluxo_resolve_sat": "%d/%d" % (sum(1 for r in S if r["fluxo"]["testemunha_valida"]), len(S)),
                "fluxo_preso_em_minimo_sat": sum(1 for r in S if r["fluxo"]["preso_em_minimo"]),
                "fluxo_violadas_mediana_unsat": (sorted(r["fluxo"]["violadas_no_arredondamento"] for r in U)[len(U) // 2] if U else None),
                "fluxo_violadas_mediana_sat": (sorted(r["fluxo"]["violadas_no_arredondamento"] for r in S)[len(S) // 2] if S else None)}
    por_n = {}
    for n in (24, 32, 40, 48, 64, 80, 96):
        por_n[str(n)] = resumo([r for r in pop if r["n"] == n])
    validos = [p for p in pares if p.get("par")]
    out = {"schema": "TGL/v417/deflexao-theta-M/oficina/v1", "beta_TGL_runtime": beta_tgl_runtime(),
           "theta_M_deg_runtime": THETA_DEG, "passo_sin_theta_M": PASSO,
           "casos": casos, "populacao_resumo_por_n": por_n, "populacao_resumo_total": resumo(pop),
           "pool_resumo": resumo([c for c in casos if c["grupo"] in ("A_parede", "B_pool")]),
           "pares_de_uma_clausula": pares,
           "pares_resumo": {"pares": len(validos), "cruzaram_theta_M": sum(1 for p in validos if p["cruzou_theta_M"]),
                            "delta_vartheta_abs_mediana_deg": sorted(abs(p["delta_vartheta_deg"]) for p in validos)[len(validos) // 2] if validos else None,
                            "delta_vartheta_abs_max_deg": max(abs(p["delta_vartheta_deg"]) for p in validos) if validos else None,
                            "deslocamento_espectral_max": max(p["deslocamento_max_do_espectro"] for p in validos) if validos else None},
           "not_claimed": ["P=NP", "P!=NP", "cota inferior"], "AFronteira": "OPEN",
           "tempo_total_s": round(time.perf_counter() - T0, 1)}
    out["sha16"] = hashlib.sha256(json.dumps({k: v for k, v in out.items() if k != "tempo_total_s"}, sort_keys=True, default=str).encode()).hexdigest()[:16]
    json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: out[k] for k in ("populacao_resumo_total", "pool_resumo", "pares_resumo")}, indent=1))

if __name__ == "__main__":
    main()

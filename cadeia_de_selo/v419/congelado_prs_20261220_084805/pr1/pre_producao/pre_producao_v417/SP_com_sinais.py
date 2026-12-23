#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Survey Propagation com os sinais dos literais (oficina, 12/12/2026).

O SurveyPropagation.py do pacote propaga mensagens que ignoram o sinal do literal e quem
acha a testemunha e um DPLL com retrocesso. Esta bancada implementa o SP de
Braunstein-Mezard-Zecchina na forma publicada, para a tese ser medida na forma forte:

  eta_{a->i} = prod_{j em a, j != i}  Pu_j / (Pu_j + Ps_j + P0_j)
  Pu_j = [1 - prod_{b em Vu}(1-eta_{b->j})] prod_{b em Vs}(1-eta_{b->j})
  Ps_j = [1 - prod_{b em Vs}(1-eta_{b->j})] prod_{b em Vu}(1-eta_{b->j})
  P0_j = prod_{b != a}(1-eta_{b->j})
  (Vs: clausulas onde j aparece com o mesmo sinal que em a; Vu: com o sinal oposto)

Leituras:
  1. SENTIDO pelo campo: a complexidade Sigma do SP (Sigma < 0 e a leitura UNSAT do
     proprio metodo); AUROC contra o sentido verdadeiro (CaDiCaL so como controle).
  2. NOME pelo campo: decimacao SEM retrocesso (fixa as variaveis mais polarizadas,
     propaga unidade; campo trivial -> WalkSAT com orcamento linear). Custo polinomial
     por construcao. Testemunha conferida em phi. Nunca emite UNSAT (fail-closed).
  3. Controle: WalkSAT sozinho com o mesmo orcamento.
Estatuto: medida. AFronteira segue OPEN.
"""
import json, math, random, sys, time, hashlib
from pysat.solvers import Cadical153

SEALED_CODATA_ALPHA = 7.2973525693e-3
def beta_tgl_runtime(): return SEALED_CODATA_ALPHA * math.sqrt(math.e)
def theta_m_runtime(): return math.asin(math.sqrt(beta_tgl_runtime()))

def pool_v417():
    rng = random.Random(417417); pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64, 72, 80, 96):
        for s in range(2):
            pool["r3sat_n%d_s%d" % (n, s)] = [
                [(v + 1) if bool(rng.getrandbits(1)) else -(v + 1) for v in sorted(rng.sample(range(n), 3))]
                for _ in range(round(4.26 * n))]
    return pool

def r3sat(n, ratio, seed):
    rng = random.Random(7919 * n + 104729 * int(round(ratio * 100)) + seed)
    return [[(v + 1) if rng.getrandbits(1) else -(v + 1) for v in rng.sample(range(n), 3)]
            for _ in range(round(ratio * n))]

def controle(cnf):
    with Cadical153(bootstrap_with=cnf) as s:
        return s.solve()

def confere(cnf, val):
    return all(any(val.get(abs(l)) == (l > 0) for l in c) for c in cnf)

def simplifica(cnf, val):
    """Aplica val e propaga unidade. Devolve (cnf_residual, val) ou (None, val) em contradicao."""
    val = dict(val)
    while True:
        novo = []; unidade = None
        for c in cnf:
            sat = False; r = []
            for l in c:
                v = val.get(abs(l))
                if v is None: r.append(l)
                elif v == (l > 0): sat = True; break
            if sat: continue
            if not r: return None, val
            if len(r) == 1 and unidade is None: unidade = r[0]
            novo.append(r)
        cnf = novo
        if unidade is None: return cnf, val
        val[abs(unidade)] = unidade > 0

class SP:
    def __init__(self, cnf, rng):
        self.cnf = cnf; self.rng = rng
        self.eta = [[rng.random() for _ in c] for c in cnf]
        self.vars = sorted({abs(l) for c in cnf for l in c})
        # produto de (1-eta) por variavel e por sinal, com contagem de zeros
        self.P = {v: [1.0, 1.0] for v in self.vars}; self.Z = {v: [0, 0] for v in self.vars}
        self.occ = {v: [] for v in self.vars}
        for a, c in enumerate(cnf):
            for k, l in enumerate(c):
                self.occ[abs(l)].append((a, k)); self._mul(abs(l), l > 0, 1.0 - self.eta[a][k])
    def _mul(self, v, s, x):
        if x < 1e-16: self.Z[v][s] += 1
        else: self.P[v][s] *= x
    def _div(self, v, s, x):
        if x < 1e-16: self.Z[v][s] -= 1
        else: self.P[v][s] /= x
    def _prod(self, v, s, excl=None):
        z = self.Z[v][s]; p = self.P[v][s]
        if excl is not None:
            if excl < 1e-16: z -= 1
            else: p /= excl
        return 0.0 if z > 0 else p
    def _pis(self, a, k):
        l = self.cnf[a][k]; v = abs(l); s = l > 0
        ps = self._prod(v, s, 1.0 - self.eta[a][k]); pu = self._prod(v, not s)
        return (1.0 - pu) * ps, (1.0 - ps) * pu, ps * pu
    def varre(self):
        """Uma varredura sequencial em ordem aleatoria. Devolve a maior variacao, ou None em contradicao."""
        delta = 0.0; ordem = list(range(len(self.cnf))); self.rng.shuffle(ordem)
        for a in ordem:
            c = self.cnf[a]; rz = []
            for k in range(len(c)):
                u, s_, z = self._pis(a, k); t = u + s_ + z
                if t < 1e-300: return None
                rz.append(u / t)
            for k in range(len(c)):
                novo = 1.0
                for j in range(len(c)):
                    if j != k: novo *= rz[j]
                velho = self.eta[a][k]
                if abs(novo - velho) > delta: delta = abs(novo - velho)
                v = abs(c[k]); s = c[k] > 0
                self._div(v, s, 1.0 - velho); self._mul(v, s, 1.0 - novo); self.eta[a][k] = novo
        return delta
    def converge(self, max_iter=1000, tol=1e-3):
        for it in range(1, max_iter + 1):
            d = self.varre()
            if d is None: return "CONTRADICAO", it
            if d < tol: return "CONVERGIU", it
        return "NAO_CONVERGIU", max_iter
    def vieses(self):
        out = {}
        for v in self.vars:
            pp = self._prod(v, True); pm = self._prod(v, False)
            wp = (1.0 - pp) * pm; wm = (1.0 - pm) * pp; w0 = pp * pm; t = wp + wm + w0
            out[v] = (wp / t, wm / t) if t > 1e-300 else (0.5, 0.5)
        return out
    def eta_max(self): return max((e for r in self.eta for e in r), default=0.0)
    def complexidade(self):
        tot = 0.0
        for a, c in enumerate(self.cnf):
            pt = 1.0; pu = 1.0
            for k in range(len(c)):
                u, s_, z = self._pis(a, k); pt *= (u + s_ + z); pu *= u
            x = pt - pu
            if x <= 1e-300: return None
            tot += math.log(x)
        for v in self.vars:
            pp = self._prod(v, True); pm = self._prod(v, False)
            t = (1.0 - pp) * pm + (1.0 - pm) * pp + pp * pm
            if t <= 1e-300: return None
            tot -= (len(self.occ[v]) - 1) * math.log(t)
        return tot

def walksat(cnf, val_fix, n_livres, flips, rng, p=0.5):
    vs = sorted({abs(l) for c in cnf for l in c})
    if not cnf: return dict(val_fix), 0
    val = {v: rng.random() < 0.5 for v in vs}
    occ = {v: [] for v in vs}
    for a, c in enumerate(cnf):
        for l in c: occ[abs(l)].append(a)
    nt = [sum(1 for l in c if val[abs(l)] == (l > 0)) for c in cnf]
    uns = {a for a, k in enumerate(nt) if k == 0}
    for f in range(flips):
        if not uns:
            r = dict(val_fix); r.update(val); return r, f
        a = rng.choice(tuple(uns)) if len(uns) < 64 else next(iter(uns)); c = cnf[a]
        if rng.random() < p: v = abs(rng.choice(c))
        else:
            best = None; bb = None
            for l in c:
                x = abs(l); brk = 0
                for b in occ[x]:
                    if nt[b] == 1 and any(abs(m) == x and val[x] == (m > 0) for m in cnf[b]): brk += 1
                if bb is None or brk < bb: bb = brk; best = x
            v = best
        val[v] = not val[v]
        for b in occ[v]:
            k = sum(1 for l in cnf[b] if val[abs(l)] == (l > 0))
            if k == 0: uns.add(b)
            else: uns.discard(b)
            nt[b] = k
    if not uns:
        r = dict(val_fix); r.update(val); return r, flips
    return None, flips

def sp_decimacao(cnf, n, seed=417, fracao=0.01, orc_flips_por_var=2000, limite_s=90):
    rng = random.Random(seed); t0 = time.perf_counter()
    val = {}; res = [list(c) for c in cnf]; varreduras = 0; fixadas_sp = 0; rodadas = 0
    while True:
        if not res:
            for v in range(1, n + 1): val.setdefault(v, True)
            return {"status": "TESTEMUNHA", "val": val, "varreduras": varreduras, "fixadas_pelo_campo": fixadas_sp, "rodadas": rodadas, "fim": "campo"}
        if time.perf_counter() - t0 > limite_s:
            return {"status": "SEM_ORCAMENTO", "val": None, "varreduras": varreduras, "fixadas_pelo_campo": fixadas_sp, "rodadas": rodadas, "fim": "tempo"}
        sp = SP(res, rng); st, it = sp.converge(); varreduras += it; rodadas += 1
        if st != "CONVERGIU":
            return {"status": "SEM_LEITURA", "val": None, "varreduras": varreduras, "fixadas_pelo_campo": fixadas_sp, "rodadas": rodadas, "fim": st}
        if sp.eta_max() < 1e-2:
            livres = len({abs(l) for c in res for l in c})
            w, fl = walksat(res, val, livres, orc_flips_por_var * max(1, livres), rng)
            if w is None:
                return {"status": "SEM_LEITURA", "val": None, "varreduras": varreduras, "fixadas_pelo_campo": fixadas_sp, "rodadas": rodadas, "fim": "campo_trivial_walksat_esgotou", "flips": fl}
            for v in range(1, n + 1): w.setdefault(v, True)
            return {"status": "TESTEMUNHA", "val": w, "varreduras": varreduras, "fixadas_pelo_campo": fixadas_sp, "rodadas": rodadas, "fim": "campo_trivial_walksat", "flips": fl}
        W = sp.vieses(); ordem = sorted(W, key=lambda v: -abs(W[v][0] - W[v][1]))
        k = max(1, int(fracao * len(ordem)))
        for v in ordem[:k]: val[v] = W[v][0] > W[v][1]
        fixadas_sp += k
        res, val = simplifica(res, val)
        if res is None:
            return {"status": "SEM_LEITURA", "val": None, "varreduras": varreduras, "fixadas_pelo_campo": fixadas_sp, "rodadas": rodadas, "fim": "contradicao_na_decimacao"}

def auroc(pos, negs):
    if not pos or not negs: return None
    return sum((1.0 if p > q else 0.5 if p == q else 0.0) for p in pos for q in negs) / (len(pos) * len(negs))

def medir(label, cnf, n, grupo):
    t = time.perf_counter(); sat = controle(cnf)
    rng = random.Random(417); sp = SP([list(c) for c in cnf], rng); st, it = sp.converge()
    sig = sp.complexidade() if st == "CONVERGIU" else None
    W = sp.vieses() if st == "CONVERGIU" else {}
    pol = (sum(abs(a - b) for a, b in W.values()) / len(W)) if W else None
    d = sp_decimacao(cnf, n)
    ok = d["val"] is not None and confere(cnf, d["val"])
    w, fl = walksat([list(c) for c in cnf], {}, n, 2000 * n, random.Random(418))
    r = {"label": label, "grupo": grupo, "n": n, "m": len(cnf), "sentido_controle": "SAT" if sat else "UNSAT",
         "campo_inicial": {"estado": st, "varreduras": it, "eta_max": round(sp.eta_max(), 6) if st != "CONTRADICAO" else None,
                           "complexidade_por_var": (None if sig is None else round(sig / n, 6)),
                           "polarizacao_media": (None if pol is None else round(pol, 6))},
         "decimacao": {k: v for k, v in d.items() if k != "val"}, "testemunha_valida": ok,
         "walksat_sozinho_resolve": w is not None and confere(cnf, w), "tempo_s": round(time.perf_counter() - t, 2)}
    return r

def resumo(rows):
    S = [r for r in rows if r["sentido_controle"] == "SAT"]; U = [r for r in rows if r["sentido_controle"] == "UNSAT"]
    conv = [r for r in rows if r["campo_inicial"]["estado"] == "CONVERGIU"]
    nt = [r for r in conv if r["campo_inicial"]["eta_max"] >= 1e-2]
    sg = lambda rs: [r["campo_inicial"]["complexidade_por_var"] for r in rs if r["campo_inicial"]["estado"] == "CONVERGIU" and r["campo_inicial"]["eta_max"] >= 1e-2 and r["campo_inicial"]["complexidade_por_var"] is not None]
    fins = {}
    for r in rows: fins[r["decimacao"]["fim"]] = fins.get(r["decimacao"]["fim"], 0) + 1
    return {"n_sat": len(S), "n_unsat": len(U), "campo_convergiu": len(conv), "campo_nao_trivial": len(nt),
            "campo_convergiu_em_sat": sum(1 for r in S if r["campo_inicial"]["estado"] == "CONVERGIU"),
            "campo_convergiu_em_unsat": sum(1 for r in U if r["campo_inicial"]["estado"] == "CONVERGIU"),
            "auroc_complexidade_sat_maior": auroc(sg(S), sg(U)), "complexidade_lida_em": [len(sg(S)), len(sg(U))],
            "unsat_com_complexidade_negativa": sum(1 for x in sg(U) if x < 0), "sat_com_complexidade_negativa": sum(1 for x in sg(S) if x < 0),
            "nome_pelo_campo_em_sat": "%d/%d" % (sum(1 for r in S if r["testemunha_valida"]), len(S)),
            "walksat_sozinho_em_sat": "%d/%d" % (sum(1 for r in S if r["walksat_sozinho_resolve"]), len(S)),
            "testemunha_falsa_em_unsat": sum(1 for r in U if r["testemunha_valida"]), "fins_da_decimacao": fins}

def _tarefa(t):
    label, n, ratio, seed, grupo = t
    cnf = pool_v417()[label] if grupo == "pool_v417" else r3sat(n, ratio, seed)
    return medir(label, cnf, n, grupo)

def main():
    import multiprocessing as mp
    T0 = time.perf_counter(); pool = pool_v417(); tarefas = []
    for label in sorted(pool, key=lambda s: (int(s.split("_n")[1].split("_")[0]), s)):
        tarefas.append((label, int(label.split("_n")[1].split("_")[0]), 4.26, 0, "pool_v417"))
    NS = (100, 200, 300); RS = (3.8, 4.0, 4.2, 4.26)
    for n in NS:
        for ratio in RS:
            for seed in range(8):
                tarefas.append(("r3sat_n%d_a%s_s%d" % (n, ratio, seed), n, ratio, seed, "grade"))
    with mp.Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as P:
        casos = []
        for r in P.imap(_tarefa, tarefas, chunksize=1):
            casos.append(r)
            print(r["label"], r["sentido_controle"], r["campo_inicial"]["estado"], r["campo_inicial"]["complexidade_por_var"], r["decimacao"]["fim"], r["testemunha_valida"], r["tempo_s"], flush=True)
    grade = {}
    for n in NS:
        for ratio in RS:
            grade["n%d_a%s" % (n, ratio)] = resumo([c for c in casos if c["label"].startswith("r3sat_n%d_a%s_" % (n, ratio))])
    out = {"schema": "TGL/v417/survey-propagation-com-sinais/oficina/v1", "beta_TGL_runtime": beta_tgl_runtime(),
           "theta_M_deg_runtime": math.degrees(theta_m_runtime()),
           "orcamento": {"varreduras_max": 1000, "tolerancia": 1e-3, "fracao_por_rodada": 0.01, "flips_por_variavel": 2000, "limite_s_por_instancia": 90},
           "casos": casos, "grade_resumo": grade,
           "pool_resumo": resumo([c for c in casos if c["grupo"] == "pool_v417"]),
           "transicao_resumo": resumo([c for c in casos if c["grupo"] == "grade" and "_a4.26_" in c["label"]]),
           "grade_total_resumo": resumo([c for c in casos if c["grupo"] == "grade"]),
           "not_claimed": ["P=NP", "P!=NP", "cota inferior"], "AFronteira": "OPEN"}
    out["tempo_total_s"] = round(time.perf_counter() - T0, 1)
    json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"pool": out["pool_resumo"], "transicao": out["transicao_resumo"], "grade": out["grade_total_resumo"]}, indent=1))

if __name__ == "__main__":
    main()

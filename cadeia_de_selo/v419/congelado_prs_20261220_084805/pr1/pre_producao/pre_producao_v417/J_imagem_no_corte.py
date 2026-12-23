#!/usr/bin/env python3
"""J_imagem_no_corte.py (oficina, 11/12/2026)

Mede o tamanho da IMAGEM que atravessa o corte.

Corte k: as k primeiras variaveis (Nomes) ja foram lidas; as n-k restantes estao por ler.
Imagem de uma leitura alfa (atribuicao as k primeiras): o que ela obriga a parte por ler.

  A. imagem EXATA (semantica): a subfuncao residual de F sob alfa, como tabela-verdade nas
     variaveis por ler. O numero de imagens vivas distintas no corte e a largura do diagrama
     de decisao nessa ordem. Calculada por forca bruta (n pequeno).
  B. a mesma contagem QUOCIENTADA pelo espelho de paridade: duas imagens contam como uma se
     uma e a outra com a polaridade de algumas variaveis por ler invertida (classe exata,
     minimo sobre todas as 2^(n-k) inversoes).
  C. nos pontos de parede (n grande): residuos SINTATICOS vivos distintos por nivel, com e
     sem quociente de paridade (forma canonica heuristica: cota superior do quociente),
     ate estourar o orcamento.

Medida nao e cota. Nada aqui decide AFronteira.
"""
import itertools, json, math, random, sys, time
import numpy as np

SCHEMA = "TGL/v417/J-imagem-no-corte/v1"

def random_3sat(n, seed):
    rng = random.Random(seed)
    m = round(4.26 * n)
    return tuple(tuple((v, bool(rng.getrandbits(1))) for v in sorted(rng.sample(range(n), 3)))
                 for _ in range(m))

def build_pool():
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64, 72, 80, 96):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1))) for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    return pool

def pigeonhole(holes):
    pigeons = holes + 1
    var = lambda p, h: p * holes + h
    cl = []
    for p in range(pigeons):
        cl.append(tuple((var(p, h), True) for h in range(holes)))
    for h in range(holes):
        for p, q in itertools.combinations(range(pigeons), 2):
            cl.append(((var(p, h), False), (var(q, h), False)))
    return tuple(cl)

def truth_table(phi, n):
    """Vetor booleano de 2^n posicoes; variavel 0 e o bit MAIS significativo (lida primeiro)."""
    idx = np.arange(1 << n, dtype=np.uint32)
    ok = np.ones(1 << n, dtype=bool)
    for C in phi:
        c = np.zeros(1 << n, dtype=bool)
        for v, pos in C:
            bit = ((idx >> (n - 1 - v)) & 1).astype(bool)
            c |= bit if pos else ~bit
        ok &= c
    return ok

def exact_image(phi, n, quot_budget=1.2e9):
    tt = truth_table(phi, n)
    sat = bool(tt.any())
    rows = []
    for k in range(0, n + 1):
        c = 1 << (n - k)
        M = tt.reshape(1 << k, c)
        M = M[M.any(axis=1)]
        if M.shape[0] == 0:
            rows.append({"k": k, "imagens": 0, "quociente_paridade": 0}); continue
        U = np.unique(np.packbits(M, axis=1), axis=0)
        u = U.shape[0]
        q = None
        if u * c * c <= quot_budget:
            Ub = np.unpackbits(U, axis=1)[:, :c].astype(bool)
            cols = np.arange(c)
            best = [None] * u
            for m in range(c):
                P = np.packbits(Ub[:, cols ^ m], axis=1)
                for i in range(u):
                    b = P[i].tobytes()
                    if best[i] is None or b < best[i]:
                        best[i] = b
            q = len(set(best))
        rows.append({"k": k, "imagens": int(u), "quociente_paridade": q})
    wmax = max(r["imagens"] for r in rows)
    qs = [r["quociente_paridade"] for r in rows if r["quociente_paridade"] is not None]
    # quociente no corte de largura maxima, quando calculado
    kmax = max(rows, key=lambda r: r["imagens"])
    return {"sat": sat, "largura_max": wmax, "k_da_largura_max": kmax["k"],
            "quociente_no_k_max": kmax["quociente_paridade"],
            "quociente_max_calculado": max(qs) if qs else None, "por_corte": rows}

def fit_exp(xs, ys):
    """ajuste log2(y) = a + b x ; devolve b e o periodo de dobra 1/b"""
    ly = [math.log2(y) for y in ys]
    n = len(xs); mx = sum(xs) / n; my = sum(ly) / n
    b = sum((x - mx) * (l - my) for x, l in zip(xs, ly)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    rss = sum((l - (a + b * x)) ** 2 for x, l in zip(xs, ly))
    return {"a": round(a, 4), "b_bits_por_variavel": round(b, 4),
            "dobra_a_cada": round(1 / b, 3) if b > 0 else None, "rss": round(rss, 4)}

def fit_pow(xs, ys):
    lx = [math.log2(x) for x in xs]; ly = [math.log2(y) for y in ys]
    n = len(xs); mx = sum(lx) / n; my = sum(ly) / n
    b = sum((x - mx) * (l - my) for x, l in zip(lx, ly)) / sum((x - mx) ** 2 for x in lx)
    a = my - b * mx
    rss = sum((l - (a + b * x)) ** 2 for x, l in zip(lx, ly))
    return {"expoente": round(b, 4), "rss": round(rss, 4)}

# ---------- residuos sintaticos (parede) ----------
def restrict(clauses, v, val):
    out = []
    for C in clauses:
        keep = []; satisfied = False
        for (w, pos) in C:
            if w == v:
                if pos == val: satisfied = True; break
            else:
                keep.append((w, pos))
        if satisfied: continue
        if not keep: return None
        out.append(tuple(keep))
    return frozenset(out)

def parity_canon(res):
    pos = {}; neg = {}
    for C in res:
        for (w, p) in C:
            (pos if p else neg)[w] = (pos if p else neg).get(w, 0) + 1
    flip = {w for w in set(pos) | set(neg) if neg.get(w, 0) > pos.get(w, 0)}
    if not flip: return res
    return frozenset(tuple((w, (not p) if w in flip else p) for (w, p) in C) for C in res)

def syntactic_levels(phi, n, budget, tmax):
    t0 = time.time()
    level = {frozenset(tuple(C) for C in phi)}
    rows = []
    for k in range(n):
        nxt = set()
        for st in level:
            for val in (False, True):
                r = restrict(st, k, val)
                if r is not None: nxt.add(r)
            if len(nxt) > budget or time.time() - t0 > tmax: break
        over = len(nxt) > budget or time.time() - t0 > tmax
        if over:
            rows.append({"k": k + 1, "residuos": None, "quociente_paridade_ub": None,
                         "estouro": True}); break
        q = len({parity_canon(r) for r in nxt})
        rows.append({"k": k + 1, "residuos": len(nxt), "quociente_paridade_ub": q})
        level = nxt
        if not level: break
    return rows

def main():
    t0 = time.time()
    out = {"schema": SCHEMA, "nota": "medida, nao cota; AFronteira segue OPEN"}
    # A/B: escala exata
    escala = []
    for n in (10, 12, 14, 16, 18, 20, 22):
        for seed in range(8):
            phi = random_3sat(n, 1000 * n + seed)
            r = exact_image(phi, n)
            escala.append({"n": n, "seed": 1000 * n + seed, "sat": r["sat"],
                           "largura_max": r["largura_max"], "k_max": r["k_da_largura_max"],
                           "quociente_no_k_max": r["quociente_no_k_max"],
                           "quociente_max_calculado": r["quociente_max_calculado"]})
            print(escala[-1], flush=True)
    out["escala_3sat_exata"] = escala
    ns = sorted({e["n"] for e in escala})
    gm = lambda v: math.exp(sum(math.log(x) for x in v) / len(v))
    res = []
    for n in ns:
        W = [e["largura_max"] for e in escala if e["n"] == n and e["largura_max"] > 0]
        Q = [e["quociente_no_k_max"] for e in escala if e["n"] == n and e["quociente_no_k_max"]]
        res.append({"n": n, "media_geom_imagens": round(gm(W), 2),
                    "media_geom_quociente": round(gm(Q), 2) if Q else None, "com_quociente": len(Q)})
    out["escala_resumo"] = res
    out["ajuste_imagens"] = {"exponencial": fit_exp([r["n"] for r in res], [r["media_geom_imagens"] for r in res]),
                             "potencia": fit_pow([r["n"] for r in res], [r["media_geom_imagens"] for r in res])}
    rq = [r for r in res if r["media_geom_quociente"]]
    if len(rq) >= 3:
        out["ajuste_quociente"] = {"exponencial": fit_exp([r["n"] for r in rq], [r["media_geom_quociente"] for r in rq]),
                                   "potencia": fit_pow([r["n"] for r in rq], [r["media_geom_quociente"] for r in rq])}
    print(json.dumps(res), flush=True)
    # pombos (calibracao)
    pombos = []
    for h in (2, 3, 4):
        phi = pigeonhole(h); n = h * (h + 1)
        r = exact_image(phi, n)
        pombos.append({"buracos": h, "n": n, "largura_max": r["largura_max"],
                       "quociente_no_k_max": r["quociente_no_k_max"],
                       "quociente_max_calculado": r["quociente_max_calculado"]})
        print(pombos[-1], flush=True)
    out["pombos_exato"] = pombos
    # parede: residuos sintaticos
    pool = build_pool()
    parede = {}
    for name in ("r3sat_n48_s0", "r3sat_n64_s1", "r3sat_n72_s1", "r3sat_n80_s0", "r3sat_n96_s0", "r3sat_n96_s1"):
        n = int(name.split("_")[1][1:])
        rows = syntactic_levels(pool[name], n, budget=400000, tmax=120)
        ok = [r for r in rows if r.get("residuos")]
        tail = ok[-8:]
        fit = fit_exp([r["k"] for r in tail], [r["residuos"] for r in tail]) if len(tail) >= 3 else None
        fitq = fit_exp([r["k"] for r in tail], [r["quociente_paridade_ub"] for r in tail]) if len(tail) >= 3 else None
        parede[name] = {"niveis": rows, "ultimos_8_niveis_ajuste_residuos": fit,
                        "ultimos_8_niveis_ajuste_quociente": fitq}
        print(name, [(r["k"], r.get("residuos"), r.get("quociente_paridade_ub")) for r in rows[-4:]], fit, fitq, flush=True)
    out["parede_sintatico"] = parede
    out["tempo_s"] = round(time.time() - t0, 1)
    json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "J_imagem_no_corte_resultado.json", "w"),
              indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()

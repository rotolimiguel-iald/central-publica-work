#!/usr/bin/env python3
"""J_separador_do_grafo.py (oficina, 14/12/2026)

Mede o tamanho do separador do grafo da formula (grafo primal: variaveis ligadas quando
partilham clausula) por duas cotas da largura de arvore:
  - cota SUPERIOR: eliminacao por grau minimo (maior vizinhanca eliminada);
  - cota INFERIOR: MMD+ (grau minimo com contracao no vizinho de menor grau).
A operacao do separador (TGLExt.OSeparadorDoGrafo) custa 2^k leituras para um separador de
k variaveis; todo separador balanceado tem ao menos (largura+1)/~log n variaveis e existe
um com no maximo largura+1. E medida, nao cota para SAT: outras operacoes podem nao passar
pelo separador.
"""
import json, random, sys, math, time

def r3sat(n, ratio, seed):
    rng = random.Random(seed)
    m = int(round(ratio * n))
    return n, [tuple(rng.sample(range(n), 3)) for _ in range(m)]

def pombos(h):
    P = h + 1
    v = lambda p, b: p * h + b
    cl = [tuple(v(p, b) for b in range(h)) for p in range(P)]
    for b in range(h):
        for p in range(P):
            for q in range(p + 1, P):
                cl.append((v(p, b), v(q, b)))
    return P * h, cl

def cadeia(n, ratio, seed, janela=6):
    rng = random.Random(seed)
    m = int(round(ratio * n))
    cl = []
    for _ in range(m):
        a = rng.randrange(n - janela)
        cl.append(tuple(a + d for d in rng.sample(range(janela), 3)))
    return n, cl

def primal(n, cl):
    adj = [set() for _ in range(n)]
    for c in cl:
        for i in c:
            for j in c:
                if i != j:
                    adj[i].add(j)
    return adj

def sup_grau_minimo(adj):
    adj = {i: set(s) for i, s in enumerate(adj)}
    w = 0
    import heapq
    heap = [(len(s), i) for i, s in adj.items()]
    heapq.heapify(heap)
    while adj:
        d, v = heapq.heappop(heap)
        if v not in adj or len(adj[v]) != d:
            continue
        nb = adj.pop(v)
        w = max(w, len(nb))
        for a in nb:
            adj[a].discard(v)
        nb = list(nb)
        for x in range(len(nb)):
            a = nb[x]
            for y in range(x + 1, len(nb)):
                b = nb[y]
                if b not in adj[a]:
                    adj[a].add(b); adj[b].add(a)
        for a in nb:
            heapq.heappush(heap, (len(adj[a]), a))
    return w

def inf_mmd_mais(adj):
    adj = {i: set(s) for i, s in enumerate(adj) if s}
    lb = 0
    while len(adj) > 1:
        v = min(adj, key=lambda i: len(adj[i]))
        d = len(adj[v])
        lb = max(lb, d)
        if d == 0:
            adj.pop(v); continue
        u = min(adj[v], key=lambda i: len(adj[i]))
        nb = adj.pop(v)
        for a in nb:
            adj[a].discard(v)
        for a in nb:
            if a != u:
                adj[u].add(a); adj[a].add(u)
    return lb

def medir(nome, n, cl):
    adj = primal(n, cl)
    t = time.time()
    sup = sup_grau_minimo(adj)
    inf = inf_mmd_mais(adj)
    return {"familia": nome, "n": n, "clausulas": len(cl), "largura_inf": inf,
            "largura_sup": sup, "s": round(time.time() - t, 2)}

def main(saida):
    linhas = []
    for n in (50, 100, 150, 200, 300, 400):
        for seed in range(5):
            linhas.append(dict(medir("3sat_4.26", *r3sat(n, 4.26, 1000 * n + seed)), seed=seed))
    for h in range(3, 13):
        linhas.append(medir("pombos", *pombos(h)) | {"h": h})
    for n in (50, 100, 200, 400):
        for seed in range(3):
            linhas.append(dict(medir("cadeia_janela6", *cadeia(n, 4.26, 7 * n + seed)), seed=seed))
    res = {}
    for L in linhas:
        k = (L["familia"], L["n"])
        res.setdefault(k, []).append(L)
    resumo = []
    for (fam, n), ls in sorted(res.items()):
        inf = sum(x["largura_inf"] for x in ls) / len(ls)
        sup = sum(x["largura_sup"] for x in ls) / len(ls)
        resumo.append({"familia": fam, "n": n, "amostras": len(ls),
                       "largura_inf_media": round(inf, 1), "largura_sup_media": round(sup, 1),
                       "inf_sobre_n": round(inf / n, 3), "sup_sobre_n": round(sup / n, 3)})
    out = {"schema": "tgl.v417.oficina.separador_do_grafo.v1",
           "nota": "medida de largura de arvore do grafo primal; nao e cota para SAT",
           "resumo": resumo, "linhas": linhas}
    json.dump(out, open(saida, "w"), ensure_ascii=False, indent=1)
    for r in resumo:
        print(r)

if __name__ == "__main__":
    main(sys.argv[1])

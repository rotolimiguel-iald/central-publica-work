#!/usr/bin/env python3
"""J_polinomio_derivado.py (oficina, 14/12/2026)

O polinomio derivado (TGLExt.ADerivadaEOPolinomio.mob): os coeficientes, sobre o corpo de
dois elementos, da leitura da formula. Conta os monomios do polinomio do prefixo de
clausulas (clausula a clausula, na ordem dada) e guarda o maximo e o final.
Formula falsa => polinomio final nulo (0 monomios); o custo esta nos intermediarios.
Medida exata por tabela (2^n), por isso n <= 20. Nao e cota: outra ordem de clausulas ou
outra base pode dar intermediarios menores.
"""
import json, random, sys
import numpy as np

def r3sat(n, ratio, seed):
    rng = random.Random(seed)
    cl = []
    for _ in range(int(round(ratio * n))):
        vs = rng.sample(range(n), 3)
        cl.append(tuple((v + 1) * (1 if rng.random() < 0.5 else -1) for v in vs))
    return n, cl

def pombos(h):
    P = h + 1
    v = lambda p, b: p * h + b + 1
    cl = [tuple(v(p, b) for b in range(h)) for p in range(P)]
    for b in range(h):
        for p in range(P):
            for q in range(p + 1, P):
                cl.append((-v(p, b), -v(q, b)))
    return P * h, cl

def cadeia(n, ratio, seed, janela=6):
    rng = random.Random(seed)
    cl = []
    for _ in range(int(round(ratio * n))):
        a = rng.randrange(n - janela)
        vs = sorted(a + d for d in rng.sample(range(janela), 3))
        cl.append(tuple((v + 1) * (1 if rng.random() < 0.5 else -1) for v in vs))
    cl.sort(key=lambda c: min(abs(l) for l in c))
    return n, cl

def mobius(t, n):
    a = t.copy()
    for i in range(n):
        a = a.reshape(-1, 2, 1 << i)
        a[:, 1, :] ^= a[:, 0, :]
        a = a.reshape(-1)
    return a

def medir(fam, n, cl, extra):
    idx = np.arange(1 << n, dtype=np.uint32)
    t = np.ones(1 << n, dtype=np.uint8)
    maximo = 1; onde = 0
    for k, c in enumerate(cl, 1):
        sat = np.zeros(1 << n, dtype=np.uint8)
        for l in c:
            bit = ((idx >> (abs(l) - 1)) & 1).astype(np.uint8)
            sat |= bit if l > 0 else (1 - bit)
        t &= sat
        m = int(mobius(t, n).sum())
        if m > maximo:
            maximo = m; onde = k
    final = int(mobius(t, n).sum())
    return dict(familia=fam, n=n, clausulas=len(cl), nomes=int(t.sum()), monomios_final=final,
                monomios_max=maximo, clausula_do_max=onde, max_sobre_2n=round(maximo / (1 << n), 4),
                **extra)

def main(saida):
    linhas = []
    for n in (10, 12, 14, 16, 18):
        for seed in range(4):
            linhas.append(medir("3sat_4.26", *r3sat(n, 4.26, 1000 * n + seed), {"seed": seed}))
    for h in (2, 3, 4):
        linhas.append(medir("pombos", *pombos(h), {"h": h}))
    for n in (10, 12, 14, 16, 18):
        for seed in range(3):
            linhas.append(medir("cadeia_janela6", *cadeia(n, 4.26, 7 * n + seed), {"seed": seed}))
    grupos = {}
    for L in linhas:
        grupos.setdefault((L["familia"], L["n"]), []).append(L)
    resumo = []
    for (fam, n), ls in sorted(grupos.items()):
        resumo.append({"familia": fam, "n": n, "amostras": len(ls),
                       "max_medio": round(sum(x["monomios_max"] for x in ls) / len(ls), 1),
                       "max_sobre_2n_medio": round(sum(x["max_sobre_2n"] for x in ls) / len(ls), 4),
                       "final": [x["monomios_final"] for x in ls],
                       "nomes": [x["nomes"] for x in ls]})
    json.dump({"schema": "tgl.v417.oficina.polinomio_derivado.v1",
               "nota": "monomios do polinomio sobre F2 do prefixo de clausulas; medida, nao cota",
               "resumo": resumo, "linhas": linhas}, open(saida, "w"), ensure_ascii=False, indent=1)
    for r in resumo:
        print(r)

if __name__ == "__main__":
    main(sys.argv[1])

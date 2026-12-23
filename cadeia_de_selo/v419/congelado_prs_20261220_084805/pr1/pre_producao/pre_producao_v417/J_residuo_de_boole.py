#!/usr/bin/env python3
"""J_residuo_de_boole.py (oficina, 14/12/2026)

A regra de Boole no psibit, executada como procedimento (TGLExt.ARegraDeBooleNoPsibit.arvore),
com poda: o ramo e apagado assim que aparece clausula vazia (falso); para no primeiro Nome.
Conta os bits de residuo z = ramos falsos apagados. Duas variantes: so a regra (ordem das
variaveis), e a regra com propagacao de unidade (letra forcada nao abre par).
Medida, nao cota: outra ordem ou outra regra pode apagar menos.
"""
import json, random, sys, time
sys.setrecursionlimit(100000)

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
        vs = [a + d for d in rng.sample(range(janela), 3)]
        cl.append(tuple((v + 1) * (1 if rng.random() < 0.5 else -1) for v in vs))
    return n, cl

class Estouro(Exception):
    pass

def regra(n, cl, unidade, teto):
    val = [0] * (n + 1)
    cont = {"z": 0, "nos": 0}
    def estado():
        unit = None
        for c in cl:
            sat = False; livre = 0; ul = 0
            for l in c:
                v = val[abs(l)]
                if v == 0:
                    livre += 1; ul = l
                elif (v > 0) == (l > 0):
                    sat = True; break
            if sat:
                continue
            if livre == 0:
                return "F", None
            if livre == 1 and unit is None:
                unit = ul
        return "?", unit
    def desce(i):
        cont["nos"] += 1
        if cont["nos"] > teto:
            raise Estouro()
        trilha = []
        while True:
            st, unit = estado()
            if st == "F":
                cont["z"] += 1
                for v in trilha: val[v] = 0
                return False
            if unidade and unit is not None:
                val[abs(unit)] = 1 if unit > 0 else -1
                trilha.append(abs(unit))
                continue
            break
        while i <= n and val[i] != 0:
            i += 1
        if i > n:
            return True
        for s in (1, -1):
            val[i] = s
            if desce(i + 1):
                return True
            val[i] = 0
        for v in trilha: val[v] = 0
        return False
    t = time.time()
    try:
        r = desce(1)
        return {"sentido": r, "z": cont["z"], "nos": cont["nos"], "s": round(time.time() - t, 2)}
    except Estouro:
        return {"sentido": None, "z": cont["z"], "nos": cont["nos"], "estouro": True,
                "s": round(time.time() - t, 2)}

def main(saida):
    teto = 30000
    linhas = []
    def roda(fam, n, cl, extra):
        for un in (False, True):
            r = regra(n, cl, un, teto)
            linhas.append(dict(familia=fam, n=n, clausulas=len(cl), unidade=un, **extra, **r))
    for n in (50, 100, 200, 400):
        for seed in range(3):
            roda("cadeia_janela6", *cadeia(n, 4.26, 7 * n + seed), {"seed": seed})
    for h in range(3, 8):
        roda("pombos", *pombos(h), {"h": h})
    for n in (20, 30, 40, 50, 60):
        for seed in range(5):
            roda("3sat_4.26", *r3sat(n, 4.26, 1000 * n + seed), {"seed": seed})
    import statistics
    grupos = {}
    for L in linhas:
        grupos.setdefault((L["familia"], L["n"], L["unidade"]), []).append(L)
    resumo = []
    for (fam, n, un), ls in sorted(grupos.items()):
        zs = [x["z"] for x in ls]
        resumo.append({"familia": fam, "n": n, "unidade": un, "amostras": len(ls),
                       "z_mediana": statistics.median(zs), "z_max": max(zs),
                       "estouros": sum(1 for x in ls if x.get("estouro")),
                       "verdadeiras": sum(1 for x in ls if x["sentido"] is True),
                       "falsas": sum(1 for x in ls if x["sentido"] is False)})
    json.dump({"schema": "tgl.v417.oficina.residuo_de_boole.v1", "teto_de_nos": teto,
               "nota": "z = ramos falsos apagados pela regra de Boole podada; medida, nao cota",
               "resumo": resumo, "linhas": linhas}, open(saida, "w"), ensure_ascii=False, indent=1)
    for r in resumo:
        print(r)

if __name__ == "__main__":
    main(sys.argv[1])

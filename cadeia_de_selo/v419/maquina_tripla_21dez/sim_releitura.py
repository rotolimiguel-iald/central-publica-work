# -*- coding: utf-8 -*-
"""Read-only experiment for the 'releitura' verification (R1-R4, R7).
Transcribes the list-level algorithm of AMaquinaDasMortesNaFita (vetor, ins, inicial, parte, ou, comTodos,
rodada), the list `morte` of AMorteNoPocoComoSinal, `fixa`/`oNome`/`passoParcial` of OSentidoConstroiONome /
Fronteira418.ColetaDoSentido, and the cost formulas cIns/cQ/cRod/cCla/tempo. No Lean is run.
usage: python -I -B -X utf8 sim_releitura.py > sim_releitura_out.txt"""
import itertools
import random
import sys
from functools import reduce

sys.stdout.reconfigure(encoding="utf-8")


# ---------- the tape algorithm on lists ----------
def cod_len(f):
    return sum(sum(1 + q[0] for q in C) + 1 for C in f) + 1 + 1


def vetor(L, C):
    v = [False] * (2 * L)
    for (i, p) in C:
        j = 2 * i + (0 if p else 1)
        if j < len(v):
            v[j] = True
    return tuple(v)


class Conta:
    """counts calls of ins: first readings (writes) and rereadings, and the cIns time bound of each call"""

    def __init__(self):
        self.leituras = 0
        self.escritas = 0
        self.releituras = 0
        self.tempo_ins = 0          # sum of cIns(|S|, len r) over calls (the bound the kernel uses)
        self.tempo_ins_releitura = 0
        self.tempo_ins_escrita = 0


def cIns(m, l):
    return 3 * m * (l + 1) + 2 * l + 6


def cQ(n, M, l):
    return n * (2 * l + 5 + cIns(M, l)) + n * (l + 1) + l + 4


def cRod(n, M, l):
    return 1 + (n * (l + 2) + 1) + (n * (l + 4 + cIns(M, l)) + 1) + (n * cQ(n, M, l) + 1) + (n * (l + 1) + 1)


def cCla(L, M):
    return 2 * L + 6 + L * (3 * L + 5) + cIns(M, 2 * L)


def tempo(L, M):
    return (L + 1) + (L + 1) + (L * cCla(L, M) + 1) + (L * cRod(M, M, 2 * L) + 1) + (M + 3)


def ins(S, r, ct=None):
    achou = r in S
    if ct is not None:
        ct.leituras += 1
        c = cIns(len(S), len(r))
        ct.tempo_ins += c
        if achou:
            ct.releituras += 1
            ct.tempo_ins_releitura += c
        else:
            ct.escritas += 1
            ct.tempo_ins_escrita += c
    return S if achou else [r] + S


def inicial(L, f, ct=None):
    return reduce(lambda S, C: ins(S, vetor(L, C), ct), f, [])


def parte(ABC, v):
    A, B, C = ABC
    if len(v) >= 2:
        a, b, t = v[0], v[1], v[2:]
        if a and not b:
            return ([t] + A, B, C)
        if (not a) and b:
            return (A, [t] + B, C)
        if (not a) and (not b):
            return (A, B, [t] + C)
    return ABC


def ou(a, b):
    return tuple(x or y for x, y in zip(a, b))


def rodada(S, ct=None, info=None):
    A, B, C = reduce(parte, S, ([], [], []))
    if info is not None:
        info.append((len(S), len(A), len(B), len(C)))
    base = reduce(lambda T, c: ins(T, c, ct), C, [])
    return reduce(lambda T, a: reduce(lambda T2, b: ins(T2, ou(a, b), ct), B, T), A, base)


def corrida(f):
    """full run with vectors as int bitmasks (bit j of the int = position j of the vector); same algorithm:
    ins = membership test then write; rodada rebuilds the shadow from empty. Returns L, per-round dicts, final."""
    L = cod_len(f)
    larg = 2 * L
    S, visto = [], set()
    le = es = re_ = te = tr = 0
    for C in f:
        v = 0
        for (i, pol) in C:
            j = 2 * i + (0 if pol else 1)
            if j < larg:
                v |= 1 << j
        c = cIns(len(S), larg)
        le += 1
        if v in visto:
            re_ += 1
            tr += c
        else:
            es += 1
            te += c
            visto.add(v)
            S.append(v)
    linhas = [dict(k=0, sombra=len(S), leituras=le, escritas=es, releituras=re_, A=None, B=None, C=None,
                   t_esc=te, t_rel=tr)]
    for k in range(1, L + 1):
        A, B, Cc = [], [], []
        for v in S:
            top = v & 3            # bit0 = afirma, bit1 = nega
            t = v >> 2
            if top == 1:
                A.append(t)
            elif top == 2:
                B.append(t)
            elif top == 0:
                Cc.append(t)
        larg -= 2
        T, visto = [], set()
        le = es = re_ = te = tr = 0

        def insere(r):
            nonlocal le, es, re_, te, tr
            c = cIns(len(T), larg)
            le += 1
            if r in visto:
                re_ += 1
                tr += c
            else:
                es += 1
                te += c
                visto.add(r)
                T.append(r)
        for c0 in Cc:
            insere(c0)
        for a0 in A:
            for b0 in B:
                insere(a0 | b0)
        assert es == len(T) and le == len(Cc) + len(A) * len(B) and len(A) + len(B) + len(Cc) <= len(S)
        linhas.append(dict(k=k, sombra=len(T), leituras=le, escritas=es, releituras=re_, A=len(A), B=len(B),
                           C=len(Cc), t_esc=te, t_rel=tr))
        S = T
        if len(S) == 0 or larg == 0:
            break
    return L, linhas, S


def corrida_listas(f):
    """the slow literal transcription, kept to cross-check the bitmask run on small inputs"""
    L = cod_len(f)
    S = inicial(L, f)
    tam = [len(S)]
    for k in range(1, L + 1):
        S = rodada(S)
        tam.append(len(S))
        if len(S) == 0 or all(len(v) == 0 for v in S):
            break
    return tam


# ---------- families ----------
def php(n):
    v = lambda i, h: i * n + h
    f = [[(v(i, h), True) for h in range(n)] for i in range(n + 1)]
    for h in range(n):
        for i in range(n + 1):
            for j in range(i + 1, n + 1):
                f.append([(v(i, h), False), (v(j, h), False)])
    return f


def xor_def(y, a, b):
    return [[(y, False), (a, True), (b, True)], [(y, False), (a, False), (b, False)],
            [(y, True), (a, False), (b, True)], [(y, True), (a, True), (b, False)]]


def tseitin_y_first(n):
    Y = {j: j - 1 for j in range(1, n)}
    X = {j: (n - 1) + (j - 1) for j in range(1, n + 1)}
    f = xor_def(Y[1], X[1], X[2])
    for j in range(2, n):
        f += xor_def(Y[j], Y[j - 1], X[j + 1])
    f += [[(Y[n - 1], True)]]
    return f


def resumo(nome, f):
    L, linhas, S = corrida(f)
    M = max(r["sombra"] for r in linhas)
    tot_l = sum(r["leituras"] for r in linhas)
    tot_e = sum(r["escritas"] for r in linhas)
    tot_r = sum(r["releituras"] for r in linhas)
    te = sum(r["t_esc"] for r in linhas)
    tr = sum(r["t_rel"] for r in linhas)
    print(f"{nome}: L={L} rodadas={len(linhas) - 1} M(maior sombra)={M} soma_das_sombras={sum(r['sombra'] for r in linhas)}")
    print(f"   chamadas de ins (leituras)={tot_l}  escritas (r nao em S)={tot_e}  releituras (r em S)={tot_r}")
    print(f"   soma de cIns nas escritas={te}  soma de cIns nas releituras={tr}  (cota do kernel, passos)")
    print(f"   tempo L M (def do kernel)={tempo(L, M)}   400(L+1)^3(M+1)^3={400 * (L + 1) ** 3 * (M + 1) ** 3}")
    pior = max(linhas[1:], key=lambda r: r["leituras"]) if len(linhas) > 1 else None
    if pior:
        print(f"   rodada com mais leituras: k={pior['k']} |A|={pior['A']} |B|={pior['B']} |C|={pior['C']} "
              f"leituras={pior['leituras']} escritas={pior['escritas']} releituras={pior['releituras']}")
    return L, linhas


# ---------- list-level morte (AMorteNoPocoComoSinal) ----------
def afirma(i, C):
    return any(v == i and p for (v, p) in C)


def nega(i, C):
    return any(v == i and not p for (v, p) in C)


def tira(i, C):
    return [l for l in C if l[0] != i]


def morte(i, phi):
    sem = [C for C in phi if not afirma(i, C) and not nega(i, C)]
    so_a = [C for C in phi if afirma(i, C) and not nega(i, C)]
    so_n = [D for D in phi if nega(i, D) and not afirma(i, D)]
    return sem + [tira(i, C) + tira(i, D) for C in so_a for D in so_n]


def cnf_aleatoria(rng, n, m, kmax):
    phi = []
    for _ in range(m):
        k = rng.randint(0, kmax)
        phi.append([(rng.randrange(n), rng.random() < 0.5) for _ in range(k)])
    return phi


def tabela(f, nv):
    return tuple(all(any(bits[i] == p for i, p in C) for C in f)
                 for bits in itertools.product([False, True], repeat=nv))


# ---------- fixa / oNome / passoParcial (OSentidoConstroiONome; Fronteira418.ColetaDoSentido) ----------
def fixaC(C):
    return [(k - 1, s) for (k, s) in C if k != 0]


def fixa(b, f):
    out = []
    for C in f:
        if any(k == 0 and s == b for (k, s) in C):
            continue
        out.append(fixaC(C))
    return out


def verificaNaFita(f, bits):
    return all(any(p[0] < len(bits) and bits[p[0]] == p[1] for p in C) for C in f)


def decideSAT(f):
    nv = 1 + max([p[0] for C in f for p in C], default=-1)
    return any(verificaNaFita(f, list(bits)) for bits in itertools.product([False, True], repeat=nv))


def passoParcial(s):
    f, bits = s
    b = decideSAT(fixa(True, f))
    return (fixa(b, f), [b] + bits)


def oNome(n, f):
    if n == 0:
        return []
    b = decideSAT(fixa(True, f))
    return [b] + oNome(n - 1, fixa(b, f))


if __name__ == "__main__":
    print("== R1/R3: leituras, escritas e releituras da inserção, por família (transcrição do algoritmo em listas) ==")
    for n in (1, 2, 3):
        assert corrida_listas(php(n)) == [r["sombra"] for r in corrida(php(n))[1]], "bitmask == listas"
    assert corrida_listas(tseitin_y_first(4)) == [r["sombra"] for r in corrida(tseitin_y_first(4))[1]]
    print("   (conferido: a corrida por máscaras dá as mesmas sombras que a transcrição em listas, PHP n=1..3 e paridade n=4)")
    for n in (2, 3, 4):
        resumo(f"PHP^{n + 1}_{n}", php(n))
    for n in (4, 6, 8):
        resumo(f"cadeia de paridade n={n}, auxiliares primeiro", tseitin_y_first(n))

    print()
    print("== R1: a sombra é refeita do zero a cada rodada: a mesma cláusula é escrita de novo em cada rodada em que sobrevive ==")
    f = [[(5, True), (6, True)], [(0, True)], [(0, False), (1, True)]]
    L, linhas, S = corrida(f)
    for r in linhas[:8]:
        print("   ", r)
    print("   (a cláusula {x5 ou x6} não tem as letras 0..4: é reescrita em cada rodada, k=1..5, como vetor mais curto)")

    print()
    print("== R2: morte i (morte i phi) = morte i phi como LISTAS (teste aleatório, não é prova) ==")
    rng = random.Random(20261221)
    falhas = 0
    casos = 0
    nao_trivial = 0
    for _ in range(20000):
        n = rng.randint(1, 5)
        phi = cnf_aleatoria(rng, n, rng.randint(0, 7), 4)
        i = rng.randrange(n)
        m1 = morte(i, phi)
        casos += 1
        if m1 != phi:
            nao_trivial += 1
        if morte(i, m1) != m1:
            falhas += 1
    print(f"   casos={casos} com morte != phi: {nao_trivial} falhas da idempotência: {falhas}")
    # the stronger and simpler fact that the proof really uses
    falhas2 = 0
    for _ in range(20000):
        n = rng.randint(2, 5)
        i = rng.randrange(n)
        psi = [[l for l in C if l[0] != i] for C in cnf_aleatoria(rng, n, rng.randint(0, 7), 4)]
        if morte(i, psi) != psi:
            falhas2 += 1
    print(f"   fato usado na prova (se nenhuma cláusula tem a letra i, morte i psi = psi): falhas={falhas2}")
    print("   na FITA não há análogo: rodada(rodada S) mata a letra seguinte:")
    f = [[(0, True), (1, True)], [(0, False), (1, True)], [(1, False), (2, True)]]
    L = cod_len(f)
    S0 = inicial(L, f)
    S1 = rodada(S0)
    S2 = rodada(S1)
    print(f"   |S0|={len(S0)} bits/vetor={len(S0[0])}; |rodada S0|={len(S1)} bits/vetor={len(S1[0])}; "
          f"|rodada(rodada S0)|={len(S2)} bits/vetor={len(S2[0]) if S2 else '-'}; rodada(rodada S0)==rodada S0? {S2 == S1}")

    print()
    print("== R7: duas escritas em cláusulas da mesma função; a máquina as guarda como sombras diferentes ==")
    exemplos = [
        ("phi1 = {x0 ou x1, ~x0 ou x2}", [[(0, True), (1, True)], [(0, False), (2, True)]]),
        ("phi2 = phi1 + {x1 ou x2}  (resolvente, implicado)", [[(0, True), (1, True)], [(0, False), (2, True)], [(1, True), (2, True)]]),
        ("phi3 = phi1 + {x1 ou x2 ou x3} (implicado, subsumido pelo resolvente)",
         [[(0, True), (1, True)], [(0, False), (2, True)], [(1, True), (2, True), (3, True)]]),
    ]
    tabs = []
    for nome, f in exemplos:
        t = tabela(f, 4)
        tabs.append(t)
        Lm = 12  # same vector width for the three, only to compare the initial shadows as sets of vectors
        S0 = inicial(Lm, f)
        S1 = rodada(S0)
        print(f"   {nome}: |sombra inicial|={len(S0)}  |depois da morte da letra 0|={len(S1)}  "
              f"vetores depois da morte (faces ligadas)={sorted(tuple(j for j, b in enumerate(v) if b) for v in S1)}")
    print(f"   mesmas tabelas-verdade (4 letras)? phi1==phi2: {tabs[0] == tabs[1]}  phi1==phi3: {tabs[0] == tabs[2]}")
    a = inicial(12, exemplos[0][1])
    b = inicial(12, exemplos[1][1])
    print(f"   sombras iniciais iguais como conjuntos de vetores? phi1 vs phi2: {set(a) == set(b)}")
    print("   a ordem e a repetição das letras DENTRO da cláusula não contam (o vetor é canônico para a cláusula):")
    print("   vetor([x0,x1]) == vetor([x1,x0,x0])?", vetor(4, [(0, True), (1, True)]) == vetor(4, [(1, True), (0, True), (0, True)]))
    print("   duas tautologias diferentes (mesma função constante verdadeira), vetores diferentes?",
          vetor(4, [(1, True), (1, False), (2, True)]) != vetor(4, [(1, True), (1, False), (3, True)]))

    print()
    print("== R4: passoParcial decideSAT (decideSAT por força bruta, só ilustração) ==")
    casos4 = [
        ("com Nome: {x0 ou x1},{~x0},{x1 ou x2}", [[(0, True), (1, True)], [(0, False)], [(1, True), (2, True)]], 3),
        ("sem Nome: {x0},{~x0 ou x1},{~x1}", [[(0, True)], [(0, False), (1, True)], [(1, False)]], 2),
        ("sem Nome: PHP^3_2", php(2), 6),
    ]
    for nome, f, nv in casos4:
        s = (f, [])
        for _ in range(nv):
            s = passoParcial(s)
        bits = list(reversed(s[1]))
        print(f"   {nome}: decideSAT={decideSAT(f)}  bits escritos (na ordem das letras)={bits}  "
              f"igual a oNome? {bits == oNome(nv, f)}  é Nome (verificaNaFita)? {verificaNaFita(f, bits)}")

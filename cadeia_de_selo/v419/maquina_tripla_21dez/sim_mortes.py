# Faithful Python transcription of AMaquinaDasMortesNaFita list-level algorithm
# (vetor, ins, inicial, parte, ou, comTodos, rodada, algo, tamanho) plus codificaSoFormula length.
# Read-only experiment; no Lean.
import itertools, sys
from functools import reduce

def cod_len(f):
    # codificaLiteral: 1 + idx ; codificaClausula: sum + 1 ; codificaFormula: sum + 1 ; ++ [sep] ++ codificaBits []
    return sum(sum(1 + q[0] for q in C) + 1 for C in f) + 1 + 1

def vetor(L, C):
    v = [False] * (2 * L)
    for (i, p) in C:
        j = 2 * i + (0 if p else 1)
        if j < len(v):
            v[j] = True
    return tuple(v)

def ins(S, r):
    return S if r in S else [r] + S

def inicial(L, f):
    return reduce(lambda S, C: ins(S, vetor(L, C)), f, [])

def parte(ABC, v):
    A, B, C = ABC
    if len(v) >= 2:
        a, b, t = v[0], v[1], v[2:]
        if a and not b: return ([t] + A, B, C)
        if (not a) and b: return (A, [t] + B, C)
        if (not a) and (not b): return (A, B, [t] + C)
    return ABC

def ou(a, b):
    return tuple(x or y for x, y in zip(a, b))

def comTodos(B, S, a):
    return reduce(lambda S, b: ins(S, ou(a, b)), B, S)

def rodada(S):
    A, B, C = reduce(parte, S, ([], [], []))
    base = reduce(ins, C, [])
    return reduce(lambda S, a: comTodos(B, S, a), A, base)

def run(f, kmax=None):
    L = cod_len(f)
    S = inicial(L, f)
    sizes = [len(S)]
    k = 0
    while k < L:
        if kmax is not None and k >= kmax:
            break
        S = rodada(S)
        sizes.append(len(S))
        k += 1
        if len(S) == 0 or all(len(v) == 0 for v in S):
            # remaining rounds keep [] or [()] fixed; stop early
            break
    return L, sizes, S

def nontaut_count(S):
    c = 0
    for v in S:
        taut = any(v[2*j] and v[2*j+1] for j in range(len(v)//2))
        if not taut: c += 1
    return c

def xor_def(y, a, b):
    # y <-> a xor b
    return [[(y, False), (a, True), (b, True)], [(y, False), (a, False), (b, False)],
            [(y, True), (a, False), (b, True)], [(y, True), (a, True), (b, False)]]

def tseitin_chain(n, order='y_first'):
    # x_1..x_n, y_1..y_{n-1}
    if order == 'y_first':
        Y = {j: j - 1 for j in range(1, n)}
        X = {j: (n - 1) + (j - 1) for j in range(1, n + 1)}
    else:  # chain order: x1, x2, y1, x3, y2, x4, y3 ...
        idx = 0; X = {}; Y = {}
        X[1] = idx; idx += 1; X[2] = idx; idx += 1; Y[1] = idx; idx += 1
        for j in range(2, n):
            X[j + 1] = idx; idx += 1; Y[j] = idx; idx += 1
    f = xor_def(Y[1], X[1], X[2])
    for j in range(2, n):
        f += xor_def(Y[j], Y[j - 1], X[j + 1])
    f += [[(Y[n - 1], True)]]
    return f, X, Y

def php(n):
    # n+1 pigeons, n holes; var p(i,h) index i*n+h
    v = lambda i, h: i * n + h
    f = [[(v(i, h), True) for h in range(n)] for i in range(n + 1)]
    for h in range(n):
        for i in range(n + 1):
            for j in range(i + 1, n + 1):
                f.append([(v(i, h), False), (v(j, h), False)])
    return f

def brute_sat(f, nv):
    for bits in itertools.product([False, True], repeat=nv):
        if all(any(bits[i] == p for i, p in C) for C in f):
            return True
    return False

if __name__ == '__main__':
    print('== C3: Tseitin parity chain, y letters first (indices 0..n-2) ==')
    for n in range(2, 10):
        f, X, Y = tseitin_chain(n, 'y_first')
        L, sizes, _ = run(f, kmax=n - 1)
        # shadow after killing the n-1 y's
        L2 = cod_len(f)
        S = inicial(L2, f)
        for _ in range(n - 1):
            S = rodada(S)
        nt = nontaut_count(S)
        # check semantics: the non-tautological clauses over x letters define parity==1
        ok = True
        xs = [X[j] for j in range(1, n + 1)]
        base = n - 1  # after n-1 rounds, vector starts at letter n-1
        for bits in itertools.product([False, True], repeat=n):
            val = {xs[k]: bits[k] for k in range(n)}
            sat = all(any((v[2*k] and bits[k]) or (v[2*k+1] and not bits[k]) for k in range(n)) for v in S)
            par = sum(bits) % 2 == 1
            if sat != par: ok = False
        print(f'n={n} L={L2} shadow_after_y={len(S)} nontaut={nt} 2^(n-1)={2**(n-1)} equiv_parity={ok} max_shadow_first_{n-1}_rounds={max(sizes)} sat={brute_sat(f, 2*n-1) if n<=7 else "skip"}')
    print('== C5: same chain, chain order (x1,x2,y1,x3,y2,...) ==')
    for n in range(2, 12):
        f, X, Y = tseitin_chain(n, 'chain')
        L, sizes, S = run(f)
        print(f'n={n} L={L} max_shadow={max(sizes)} final_empty={len(S)==0}')
    print('== C4: PHP^{n+1}_n full run ==')
    for n in range(1, 5):
        f = php(n)
        L, sizes, S = run(f)
        print(f'n={n} L={L} max_shadow={max(sizes)} sum_shadows={sum(sizes)} final={S}')

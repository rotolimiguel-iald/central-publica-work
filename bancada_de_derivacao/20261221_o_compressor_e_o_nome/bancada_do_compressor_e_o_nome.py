# -*- coding: utf-8 -*-
"""BANCADA DE DERIVAÇÃO: o compressor e o Nome (21/12/2026, gerência c1).

A PARTITURA (lida ao operador antes de rodar)

  O QUE ESTA MEDIDA DECIDE
    A. Se o código que o Kimi entregou na conversa (o «código do Nome»; [DECLARADO pelo Kimi],
       transcrito abaixo em KIMI_CODE) acerta em fórmulas pequenas, contra a busca exaustiva; e se
       ele é, letra por letra, o `oNome` da casa (`OSentidoConstroiONome.oNome`) com o bit da
       eliminação no posto.
    B. Se a tipagem que a gerência deu à equação do operador, (compressor polinomial geral) = Nome,
       se sustenta em casos finitos: o passo do Nome guarda o sentido, não cresce (em cláusulas e em
       casas da fita), tira uma letra e, aplicado uma vez por letra, deixa a fórmula vazia se e só se
       há Nome; e se o mesmo fim vale para outros compressores (a outra face primeiro, o salto, a
       morte da letra).
    C. Nas fórmulas dos pombos: quanto cresce a sombra da eliminação (as mortes, sem nomes novos) e
       de que tamanho fica a refutação quando se dão nomes aos pares (a regra de extensão, com as
       definições de Cook 1976), cada passo conferido por um verificador de resolução escrito aqui.

  O QUE NÃO DECIDE
    Nada sobre toda fórmula; nada sobre máquina de fita nem sobre relógio. `AFronteira` segue [OPEN]
    com qualquer resultado daqui. Em C, os nomes são dados pela construção de Cook, não achados pela
    máquina: a medida não diz que uma máquina os acha.

  O QUE UM NEGATIVO SIGNIFICARIA
    Em A, defeito do código transcrito ou da transcrição. Em B, defeito deste script ou da leitura
    que a gerência fez do enunciado (os teoremas estão no kernel, e é o kernel que manda). Em C,
    defeito da construção escrita aqui. Em nenhum caso é falsificação da frase do operador.

Uso: python -I -B -X utf8 bancada_do_compressor_e_o_nome.py <pasta_de_saida> [--export-md <arquivo.md>]
  --export-md: a exportação da conversa (só leitura, como texto): confere que KIMI_CODE é igual ao
  bloco de código da mensagem 35. O texto da exportação não é executado.
"""
import datetime
import hashlib
import itertools
import json
import math
import os
import random
import re
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")

SEED = 20261221

# --------------------------------------------------------------------------------------------------
# Part A source: the code as it appears in message 35 of the exported conversation.
# [DECLARADO pelo Kimi]. Transcribed; the two example prints at the end are left out.
# --------------------------------------------------------------------------------------------------
KIMI_CODE = r'''Lit = int
Clause = frozenset[int]
CNF = set[Clause]


def normalize(phi) -> CNF:
    """Deduplica cláusulas e remove tautologias."""
    S = set()

    for clause in phi:
        C = frozenset(clause)

        if 0 in C:
            raise ValueError("O literal 0 não é permitido.")

        # C ∨ x ∨ ¬x é sempre verdadeira.
        if any(-lit in C for lit in C):
            continue

        S.add(C)

    return S


def assign(S: CNF, literal: Lit) -> CNF:
    """Propaga literal = verdadeiro."""
    out = set()

    for C in S:
        if literal in C:
            # A cláusula já está satisfeita.
            continue

        if -literal in C:
            # Remove o literal falso.
            out.add(frozenset(C - {-literal}))
        else:
            out.add(C)

    return out


def eliminate(S: CNF, x: int) -> CNF:
    """Elimina x por resolução, com deduplicação da sombra."""
    A, B, D = [], [], set()

    for C in S:
        if x in C:
            A.append(C - {x})
        elif -x in C:
            B.append(C - {-x})
        else:
            D.add(C)

    R = set(D)

    for a in A:
        for b in B:
            resolvent = a | b

            # Resolventes tautológicos não acrescentam informação.
            if any(-lit in resolvent for lit in resolvent):
                continue

            R.add(resolvent)

    return R


def shadow_sat(phi) -> bool:
    """Decide SAT por eliminação, sem solver externo."""
    S = normalize(phi)

    if frozenset() in S:
        return False

    variables = sorted({abs(lit) for C in S for lit in C})

    for x in variables:
        S = eliminate(S, x)

        if frozenset() in S:
            return False

        if not S:
            return True

    return not S


def satisfies(phi, assignment: dict[int, bool]) -> bool:
    """Verifica se uma atribuição completa satisfaz a fórmula."""
    return all(
        any(
            assignment[abs(lit)] == (lit > 0)
            for lit in C
        )
        for C in phi
    )


def michael(phi) -> dict[int, bool] | None:
    """
    CÓDIGO DO NOME.

    Entrada:
        CNF com literais inteiros:
        x  -> x
        ¬x -> -x

    Saída:
        dicionário com uma testemunha completa;
        None, se não existir Nome.
    """
    original = [frozenset(C) for C in phi]
    variables = sorted({abs(lit) for C in original for lit in C})
    S = normalize(original)

    if not shadow_sat(S):
        return None

    witness = {}

    for x in variables:
        positive = assign(S, x)

        if shadow_sat(positive):
            witness[x] = True
            S = positive
        else:
            # Como a fórmula atual tem Nome, a outra face o preserva.
            witness[x] = False
            S = assign(S, -x)

    assert satisfies(original, witness)
    return witness
'''


class Meter:
    """Counters read around the transcribed code (the code itself is not edited)."""

    def __init__(self):
        self.calls = 0
        self.max_shadow = 0
        self.assign_grew = 0


def load_kimi(meter):
    ns = {}
    exec(compile(KIMI_CODE, "<kimi_code_transcribed>", "exec"), ns)
    raw_shadow, raw_elim, raw_assign = ns["shadow_sat"], ns["eliminate"], ns["assign"]

    def shadow_sat(phi):
        meter.calls += 1
        return raw_shadow(phi)

    def eliminate(S, x):
        R = raw_elim(S, x)
        meter.max_shadow = max(meter.max_shadow, len(S), len(R))
        return R

    def assign(S, literal):
        out = raw_assign(S, literal)
        if len(out) > len(S):
            meter.assign_grew += 1
        return out

    ns["shadow_sat"], ns["eliminate"], ns["assign"] = shadow_sat, eliminate, assign
    return ns


def transcription_check(path):
    """Text comparison only: the fenced python block of the export that holds `def michael`."""
    text = open(path, "rb").read().decode("utf-8").replace("\r\n", "\n")
    blocks = re.findall(r"```python\n(.*?)```", text, flags=re.S)
    cand = [b for b in blocks if "def michael" in b]
    if len(cand) != 1:
        return {"found_blocks": len(cand), "identical": False}
    block = cand[0]
    cut = block.find("\n# Exemplos")
    if cut >= 0:
        block = block[:cut]
    norm = lambda s: "\n".join(l.rstrip() for l in s.strip().split("\n"))
    return {"found_blocks": 1, "identical": norm(block) == norm(KIMI_CODE),
            "export_sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(),
            "block_lines": len(norm(block).split("\n")), "transcribed_lines": len(norm(KIMI_CODE).split("\n"))}


# --------------------------------------------------------------------------------------------------
# The house's objects (as defined in the sealed kernel):
#   formula = list of clauses; clause = list of (letter >= 0, sign)
#   fixaC, fixa, oNome: `OSentidoConstroiONome`; tape code: `APonteAoTM2.codificaLiteral` etc.
# --------------------------------------------------------------------------------------------------
def fixa_c(C):
    return [(k - 1, s) for (k, s) in C if k > 0]


def fixa(b, f):
    out = []
    for C in f:
        if any(k == 0 and s == b for (k, s) in C):
            continue
        out.append(fixa_c(C))
    return out


_MASKS = {}


def lit_masks(n):
    if n not in _MASKS:
        full = (1 << (1 << n)) - 1
        tbl = []
        for k in range(n):
            m = 0
            for w in range(1 << n):
                if (w >> k) & 1:
                    m |= 1 << w
            tbl.append((full & ~m, m))
        _MASKS[n] = (full, tbl)
    return _MASKS[n]


def sat(f, n):
    """The sense, by exhaustive search over the 2^n words (all letters of f below n)."""
    full, tbl = lit_masks(n)
    acc = full
    for C in f:
        cm = 0
        for (k, s) in C:
            cm |= tbl[k][1 if s else 0]
        acc &= cm
        if not acc:
            return False
    return True


def accepts(f, w):
    return all(any(k < len(w) and w[k] == s for (k, s) in C) for C in f)


def tape_length(f):
    """(codificaSoFormula f).length: literal = 1 mark + index ticks; clause end; formula end; separator."""
    return sum(sum(1 + k for (k, _) in C) + 1 for C in f) + 2


def letters_below(f, n):
    return all(k < n for C in f for (k, _) in C)


def o_nome(sigma, n, f):
    """oNome σ n f, with σ receiving (formula, number of letters)."""
    word = []
    for step in range(n):
        b = sigma(fixa(True, f), n - step - 1)
        word.append(b)
        f = fixa(b, f)
    return word


def death0(f):
    """The death of the first letter, read as a set of clauses (no repetition), letters shifted."""
    A, B, D = [], [], []
    for C in f:
        pos = any(k == 0 and s for (k, s) in C)
        neg = any(k == 0 and not s for (k, s) in C)
        rest = tuple(sorted(set((k - 1, s) for (k, s) in C if k > 0)))
        if pos and neg:
            continue
        if pos:
            A.append(rest)
        elif neg:
            B.append(rest)
        else:
            D.append(rest)
    out = set(D)
    for a in A:
        for b in B:
            out.add(tuple(sorted(set(a) | set(b))))
    return [list(c) for c in sorted(out)]


def random_formula(rng, n):
    m = rng.randint(0, 3 * n + 2)
    f = []
    for _ in range(m):
        r = rng.random()
        if r < 0.03:
            f.append([])
            continue
        width = rng.choice((1, 2, 2, 3, 3, 3, 4))
        letters = rng.sample(range(n), min(width, n))
        C = [(k, rng.random() < 0.5) for k in letters]
        if rng.random() < 0.05 and C:
            k, s = rng.choice(C)
            C.append((k, not s if rng.random() < 0.5 else s))
        f.append(C)
    return f


def to_kimi(f):
    return [[(k + 1) if s else -(k + 1) for (k, s) in C] for C in f]


# --------------------------------------------------------------------------------------------------
# Part A
# --------------------------------------------------------------------------------------------------
def part_a(rng, total):
    meter = Meter()
    ns = load_kimi(meter)
    res = {"formulas": 0, "sat": 0, "unsat": 0, "verdict_mismatch": 0, "witness_fails": 0,
           "calls_mismatch": 0, "letter_mismatch_vs_house_oNome": 0, "house_oNome_with_elimination_bit_mismatch": 0,
           "assign_grew": 0, "max_questions": 0, "max_letters": 0}
    for t in range(total):
        n = 1 + t % 8
        f = random_formula(rng, n)
        phi = to_kimi(f)
        truth = sat(f, n)
        occurring = sorted({k for C in f for (k, _) in C})
        meter.calls = 0
        w = ns["michael"](phi)
        res["formulas"] += 1
        res["sat" if truth else "unsat"] += 1
        if (w is not None) != truth:
            res["verdict_mismatch"] += 1
            continue
        expected_calls = (len(occurring) + 1) if truth else 1
        if meter.calls != expected_calls:
            res["calls_mismatch"] += 1
        res["max_questions"] = max(res["max_questions"], meter.calls)
        res["max_letters"] = max(res["max_letters"], len(occurring))
        house = o_nome(sat, n, f)
        if truth:
            word = [w.get(k + 1, True) for k in range(n)]
            if not accepts(f, word):
                res["witness_fails"] += 1
            if any(w[k + 1] != house[k] for k in occurring):
                res["letter_mismatch_vs_house_oNome"] += 1
            if not accepts(f, house):
                res["witness_fails"] += 1
        # the house code with the elimination bit in the post
        by_elim = o_nome(lambda g, m: ns["shadow_sat"](to_kimi(g)), n, f)
        if by_elim != house:
            res["house_oNome_with_elimination_bit_mismatch"] += 1
    res["assign_grew"] = meter.assign_grew
    res["max_shadow_seen"] = meter.max_shadow
    return res


# --------------------------------------------------------------------------------------------------
# Part B
# --------------------------------------------------------------------------------------------------
def k_name(f, n):
    return fixa(sat(fixa(True, f), n - 1), f)


def k_other_face_first(f, n):
    return fixa(not sat(fixa(False, f), n - 1), f)


def k_jump(f, n):
    return [] if sat(f, n) else [[]]


def k_death(f, n):
    return death0(f)


def part_b(rng, total):
    comps = {"passo_do_nome": k_name, "outra_face_primeiro": k_other_face_first, "salto": k_jump,
             "morte_da_letra": k_death}
    res = {"formulas": 0,
           "T22_face_do_nome_guarda_o_sentido_falhas": 0,
           "T24_nao_cresce_em_clausulas_falhas": 0, "T24_nao_cresce_na_fita_falhas": 0,
           "T24_tira_uma_letra_falhas": 0, "passoParcial_falhas": 0,
           "T23_por_compressor": {k: {"hipotese_sentido_falhas": 0, "hipotese_letra_falhas": 0,
                                      "conclusao_falhas": 0, "maior_crescimento_em_clausulas": 0}
                                  for k in comps}}
    for t in range(total):
        n = 1 + t % 8
        f = random_formula(rng, n)
        truth = sat(f, n)
        res["formulas"] += 1
        b_star = sat(fixa(True, f), n - 1)
        g = fixa(b_star, f)
        if sat(g, n - 1) != truth:
            res["T22_face_do_nome_guarda_o_sentido_falhas"] += 1
        for b in (False, True):
            h = fixa(b, f)
            if len(h) > len(f):
                res["T24_nao_cresce_em_clausulas_falhas"] += 1
            if tape_length(h) > tape_length(f):
                res["T24_nao_cresce_na_fita_falhas"] += 1
            if not letters_below(h, n - 1):
                res["T24_tira_uma_letra_falhas"] += 1
        # passoParcial decideSAT (f, bs) = (fixa b* f, b* :: bs)
        if k_name(f, n) != g:
            res["passoParcial_falhas"] += 1
        for name, K in comps.items():
            r = res["T23_por_compressor"][name]
            cur, m = f, n
            for _ in range(n):
                nxt = K(cur, m)
                if sat(nxt, m - 1) != sat(cur, m):
                    r["hipotese_sentido_falhas"] += 1
                if not letters_below(nxt, m - 1):
                    r["hipotese_letra_falhas"] += 1
                r["maior_crescimento_em_clausulas"] = max(r["maior_crescimento_em_clausulas"], len(nxt) - len(cur))
                cur, m = nxt, m - 1
            if (cur == []) != truth:
                r["conclusao_falhas"] += 1
    return res


# --------------------------------------------------------------------------------------------------
# Part C: the pigeons
# --------------------------------------------------------------------------------------------------
def php(n, hole_major):
    def v(i, j):
        return ((j - 1) * (n + 1) + i) if hole_major else ((i - 1) * n + j)

    cls = [[v(i, j) for j in range(1, n + 1)] for i in range(1, n + 2)]
    for j in range(1, n + 1):
        for i in range(1, n + 2):
            for i2 in range(i + 1, n + 2):
                cls.append([-v(i, j), -v(i2, j)])
    return cls


class Overflow(Exception):
    pass


def elimination_profile(cnf, cap_clauses, cap_pairs, deadline):
    """Sizes of the shadow along the deaths (same rule as `eliminate`: no repetition, no tautology)."""
    S = {frozenset(c) for c in cnf if not any(-l in c for l in c)}
    profile = [len(S)]
    first_empty = None
    for step, x in enumerate(sorted({abs(l) for C in S for l in C})):
        A = [C - {x} for C in S if x in C]
        B = [C - {-x} for C in S if -x in C]
        R = {C for C in S if x not in C and -x not in C}
        if len(A) * len(B) > cap_pairs:
            raise Overflow("pairs %d at death %d; profile so far %s" % (len(A) * len(B), step + 1, profile))
        for a in A:
            for b in B:
                r = a | b
                if any(-l in r for l in r):
                    continue
                R.add(r)
            if len(R) > cap_clauses or time.time() > deadline:
                raise Overflow("clauses %d at death %d; profile so far %s" % (len(R), step + 1, profile))
        S = R
        profile.append(len(S))
        if first_empty is None and frozenset() in S:
            first_empty = step + 1
    return {"profile": profile, "largest_shadow": max(profile), "clauses_written_in_total": sum(profile),
            "deaths": len(profile) - 1, "first_death_with_the_empty_clause": first_empty,
            "final_shadow_is_the_empty_clause_alone": S == {frozenset()}}


def extended_refutation(n):
    """An extended-resolution refutation of the pigeons (n holes), with Cook's definitions.

    Level k has k + 1 pigeons and k holes, letters v(k, i, j). Level k - 1 is named from level k:
        v(k-1, i, j)  :=  v(k, i, j)  or  ( v(k, i, k) and v(k, k+1, j) ).
    Each line is an axiom, one of the four clauses of a definition, or a resolvent.
    """
    ids = {}

    def var(k, i, j):
        key = (k, i, j)
        if key not in ids:
            ids[key] = len(ids) + 1
        return ids[key]

    lines, kinds, just = [], [], []

    def add(kind, clause, why):
        lines.append(frozenset(clause))
        kinds.append(kind)
        just.append(why)
        return len(lines) - 1

    def res(i1, i2, pivot):
        c1, c2 = lines[i1], lines[i2]
        return add("res", (c1 - {pivot}) | (c2 - {-pivot}), (i1, i2, pivot))

    P, H = {}, {}
    for i in range(1, n + 2):
        P[i] = add("ax", [var(n, i, j) for j in range(1, n + 1)], None)
    for j in range(1, n + 1):
        for i in range(1, n + 2):
            for i2 in range(i + 1, n + 2):
                H[(i, i2, j)] = add("ax", [-var(n, i, j), -var(n, i2, j)], None)
    for k in range(n, 0, -1):
        E = {}
        for i in range(1, k + 1):
            for j in range(1, k):
                q, a, b, c = var(k - 1, i, j), var(k, i, j), var(k, i, k), var(k, k + 1, j)
                E[(i, j)] = (add("ext", [-q, a, b], (q, a, b, c, 0)), add("ext", [-q, a, c], (q, a, b, c, 1)),
                             add("ext", [-a, q], (q, a, b, c, 2)), add("ext", [-b, -c, q], (q, a, b, c, 3)))
        new_p, new_h = {}, {}
        for i in range(1, k + 1):
            cur = P[k + 1]
            for j in range(1, k):
                cur = res(cur, E[(i, j)][3], var(k, k + 1, j))
            cur = res(cur, H[(i, k + 1, k)], var(k, k + 1, k))
            cur2 = P[i]
            for j in range(1, k):
                cur2 = res(cur2, E[(i, j)][2], var(k, i, j))
            new_p[i] = res(cur2, cur, var(k, i, k))
        for j in range(1, k):
            for i in range(1, k + 1):
                for i2 in range(i + 1, k + 1):
                    a, b, c = var(k, i, j), var(k, i, k), var(k, k + 1, j)
                    a2, b2 = var(k, i2, j), var(k, i2, k)
                    r1 = res(res(E[(i2, j)][1], H[(i, i2, j)], a2), H[(i, k + 1, j)], c)
                    r2 = res(res(E[(i, j)][1], H[(i, i2, j)], a), H[(i2, k + 1, j)], c)
                    r3 = res(E[(i2, j)][0], res(E[(i, j)][0], H[(i, i2, k)], b), b2)
                    new_h[(i, i2, j)] = res(res(r3, r1, a), r2, a2)
        P, H = new_p, new_h
    return lines, kinds, just, ids


def check_refutation(n, lines, kinds, just, ids):
    """Independent check of every line. Returns counts; raises AssertionError on any defect."""
    inv = {v: key for key, v in ids.items()}
    axioms = sorted(tuple(sorted(c)) for c, kd in zip(lines, kinds) if kd == "ax")
    expected = []
    for i in range(1, n + 2):
        expected.append(tuple(sorted(ids[(n, i, j)] for j in range(1, n + 1))))
    for j in range(1, n + 1):
        for i in range(1, n + 2):
            for i2 in range(i + 1, n + 2):
                expected.append(tuple(sorted((-ids[(n, i, j)], -ids[(n, i2, j)]))))
    assert axioms == sorted(expected), "the axioms are not the pigeon formula"
    known = {abs(l) for c, kd in zip(lines, kinds) if kd == "ax" for l in c}
    defined = {}
    counts = {"axioms": 0, "names": 0, "definition_clauses": 0, "resolution_steps": 0, "largest_clause": 0}
    for t, (c, kd, why) in enumerate(zip(lines, kinds, just)):
        counts["largest_clause"] = max(counts["largest_clause"], len(c))
        if kd == "ax":
            counts["axioms"] += 1
        elif kd == "ext":
            q, a, b, cc, which = why
            if which == 0:
                assert kinds[t + 1:t + 4] == ["ext"] * 3, "a definition is not four lines"
                assert [just[t + s] for s in (1, 2, 3)] == [(q, a, b, cc, s) for s in (1, 2, 3)], "definition group"
                assert q not in known and q not in defined, "the name is not new"
                assert a in known and b in known and cc in known, "a definition uses an unknown letter"
                assert inv[q][0] == inv[a][0] - 1, "level"
            else:
                assert defined.get(q) == (a, b, cc) or which > 0 and kinds[t - which] == "ext" and just[t - which][:4] == (q, a, b, cc)
            want = (frozenset([-q, a, b]), frozenset([-q, a, cc]), frozenset([-a, q]), frozenset([-b, -cc, q]))[which]
            assert c == want, "definition clause"
            if which == 3:
                defined[q] = (a, b, cc)
                known.add(q)
                counts["names"] += 1
            counts["definition_clauses"] += 1
        else:
            i1, i2, pivot = why
            assert i1 < t and i2 < t, "a resolvent cites a later line"
            c1, c2 = lines[i1], lines[i2]
            assert pivot in c1 and -pivot in c2, "the pivot is not in the premises"
            r = (c1 - {pivot}) | (c2 - {-pivot})
            assert not any(-l in r for l in r), "tautological resolvent"
            assert r == c, "wrong resolvent"
            assert all(abs(l) in known for l in r), "unknown letter"
            counts["resolution_steps"] += 1
    assert lines[-1] == frozenset(), "the last line is not the empty clause"
    counts["lines"] = len(lines)
    return counts


def part_c(max_n_names, deadline_seconds):
    out = {"mortes_sem_nomes": {}, "com_nomes": {}, "codigo_do_kimi_nos_pombos": {}}
    for label, hole_major in (("letras_por_pombo", False), ("letras_por_buraco", True)):
        rows = {}
        for n in range(1, 9):
            try:
                rows[str(n)] = elimination_profile(php(n, hole_major), 800000, 40000000,
                                                   time.time() + deadline_seconds)
                rows[str(n)].pop("profile") if n > 3 else None
            except Overflow as e:
                rows[str(n)] = {"estouro_da_medida": str(e)[:300]}
                break
        out["mortes_sem_nomes"][label] = rows
    meter = Meter()
    ns = load_kimi(meter)
    for n in range(1, 5):
        meter.calls, meter.max_shadow = 0, 0
        t0 = time.time()
        w = ns["michael"](php(n, False))
        out["codigo_do_kimi_nos_pombos"][str(n)] = {"saida": w, "perguntas": meter.calls,
                                                     "maior_sombra": meter.max_shadow,
                                                     "segundos": round(time.time() - t0, 3)}
    prev = None
    for n in range(1, max_n_names + 1):
        t0 = time.time()
        lines, kinds, just, ids = extended_refutation(n)
        counts = check_refutation(n, lines, kinds, just, ids)
        counts["letras_da_formula"] = n * (n + 1)
        counts["clausulas_da_formula"] = counts["axioms"]
        counts["segundos"] = round(time.time() - t0, 3)
        if prev is not None and prev[1] > 0:
            counts["expoente_local"] = round(math.log(counts["lines"] / prev[1]) / math.log(n / prev[0]), 3)
        prev = (n, counts["lines"])
        out["com_nomes"][str(n)] = counts
    return out


def main():
    out_dir = sys.argv[1]
    export_md = sys.argv[sys.argv.index("--export-md") + 1] if "--export-md" in sys.argv else None
    rng = random.Random(SEED)
    t0 = time.time()
    result = {
        "bancada": "o compressor e o Nome",
        "quando": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "semente": SEED,
        "script_sha256": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(),
        "o_que_decide": "A: o codigo do Kimi acerta em formulas pequenas e coincide com o oNome da casa; "
                        "B: a tipagem (compressor = passo do Nome) em casos finitos; "
                        "C: pombos, a sombra das mortes sem nomes e o tamanho da refutacao com nomes (Cook 1976), conferida passo a passo",
        "o_que_nao_decide": "nada sobre toda formula, nem sobre maquina de fita ou relogio; AFronteira segue [OPEN]",
        "o_que_um_negativo_significaria": "defeito do codigo transcrito, deste script ou da tipagem da gerencia; nunca falsificacao da frase do operador",
    }
    if export_md:
        result["transcricao_do_codigo_do_kimi"] = transcription_check(export_md)
    result["A_codigo_do_kimi_[DECLARADO_pelo_Kimi]"] = part_a(rng, 4000)
    result["B_tipagem_da_equacao"] = part_b(rng, 4000)
    result["C_pombos"] = part_c(24, 150)
    result["segundos_no_total"] = round(time.time() - t0, 1)
    name = "RESULTADO_bancada_do_compressor_e_o_nome.json"
    path = os.path.join(out_dir, name)
    if os.path.exists(path):
        path = os.path.join(out_dir, name.replace(".json", "_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"))
    data = json.dumps(result, ensure_ascii=False, indent=1).encode("utf-8")
    with open(path + ".tmp", "wb") as fh:
        fh.write(data)
    assert os.path.getsize(path + ".tmp") == len(data)
    os.replace(path + ".tmp", path)
    a, b, c = result["A_codigo_do_kimi_[DECLARADO_pelo_Kimi]"], result["B_tipagem_da_equacao"], result["C_pombos"]
    print("A:", json.dumps(a, ensure_ascii=False))
    print("B:", json.dumps(b, ensure_ascii=False))
    for label, rows in c["mortes_sem_nomes"].items():
        print("C mortes sem nomes,", label, ":", {n: (r.get("largest_shadow"), r.get("clauses_written_in_total")) if "largest_shadow" in r else r for n, r in rows.items()})
    print("C codigo do Kimi nos pombos:", json.dumps(c["codigo_do_kimi_nos_pombos"], ensure_ascii=False))
    print("C com nomes (n: linhas, nomes, passos, expoente local):",
          {n: (r["lines"], r["names"], r["resolution_steps"], r.get("expoente_local")) for n, r in c["com_nomes"].items()})
    if export_md:
        print("transcricao:", result["transcricao_do_codigo_do_kimi"])
    print("gravado:", path, "| sha256", hashlib.sha256(data).hexdigest(), "|", result["segundos_no_total"], "s")


if __name__ == "__main__":
    main()

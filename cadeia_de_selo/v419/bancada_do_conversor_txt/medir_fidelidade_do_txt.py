# -*- coding: utf-8 -*-
"""medir_fidelidade_do_txt.py <um.py selado> <artigo.tex> [n_trocas=120] [--linhas] [--saida <txt>] -- read-only bench of the patch of _tex_to_txt.
It extracts _tex_to_txt (and _v415_tex_sem_sumario with the helpers it asks for) from the sealed program by ast, applies the pieces of
remendo_txt.EDITS (each old text exactly once, no overlap), converts the same TeX with the function as it is and with the patched one, and
reports: lines changed, the word-level replacements by count, what the generic rule still dissolves after the patch, and whether any command
is left in the output. With --saida it writes the patched TXT to the given file (outside the chain) for reading by eye."""
import ast
import collections
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import remendo_txt  # noqa: E402

SRC = open(sys.argv[1], encoding="utf-8").read()
TEX = open(sys.argv[2], encoding="utf-8").read()
NT = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 120
TODAS = {n.name: n for n in ast.parse(SRC).body if isinstance(n, ast.FunctionDef)}
base = ast.get_source_segment(SRC, TODAS["_tex_to_txt"])

# the pieces, applied by position on the base text (as the generator does)
pos = []
for pid, old, new in remendo_txt.EDITS:
    assert base.count(old) == 1, ("the old text must occur exactly once", pid, base.count(old))
    a = base.index(old)
    pos.append((a, a + len(old), new, pid))
pos.sort()
for i in range(1, len(pos)):
    assert pos[i][0] >= pos[i - 1][1], ("pieces overlap", pos[i - 1][3], pos[i][3])
novo = base
for a, b, new, pid in reversed(pos):
    novo = novo[:a] + new + novo[b:]
compile(novo, "<remendado>", "exec")
print("pecas:", len(pos), "| a funcao: %d -> %d caracteres" % (len(base), len(novo)))

GEN = '_re.sub(r"\\\\[A-Za-z@]+(\\[[^\\]]*\\])?", " ", t)'
CNT = collections.Counter()


def _conta(m):
    CNT[re.match(r"\\[A-Za-z@]+", m.group(0)).group(0)] += 1
    return " "


def carregar(code, contar=False):
    if contar:
        assert code.count(GEN) == 1
        code = code.replace(GEN, '_re.sub(r"\\\\[A-Za-z@]+(\\[[^\\]]*\\])?", _conta, t)')
    ns = {"_conta": _conta}
    exec(code, ns)
    return ns["_tex_to_txt"]


pre = TEX
if "_v415_tex_sem_sumario" in TODAS:
    ns0 = {"re": re, "_re": re}
    exec(ast.get_source_segment(SRC, TODAS["_v415_tex_sem_sumario"]), ns0)
    for _ in range(12):   # the helpers the function asks for, taken from the program by name
        try:
            pre = ns0["_v415_tex_sem_sumario"](TEX)
            print("sumario retirado como no programa: %d -> %d caracteres" % (len(TEX), len(pre)))
            break
        except NameError as e:
            falta = re.search(r"name '(\w+)'", str(e)).group(1)
            assert falta in TODAS, ("the program has no such function", falta)
            exec(ast.get_source_segment(SRC, TODAS[falta]), ns0)
TA = carregar(base)(pre)
TB = carregar(novo)(pre)
if "--saida" in sys.argv:
    out = sys.argv[sys.argv.index("--saida") + 1]
    assert not os.path.exists(out), "the output file exists"
    open(out, "w", encoding="utf-8", newline="\n").write(TB)
    print("TXT remendado gravado em", out)
A, B = TA.split("\n"), TB.split("\n")
print("linhas: antes", len(A), "| depois", len(B))
CNT.clear()
carregar(novo, contar=True)(pre)
print("o que a regra geral ainda dissolve depois do remendo (%d, %d nomes):" % (sum(CNT.values()), len(CNT)))
print("   " + " · ".join("%s %d" % (k, v) for k, v in CNT.most_common()))
print("linhas do depois com comando sobrando:", len([1 for l in B if re.search(r"\\[A-Za-z]", l)]))
if len(A) != len(B):
    sm0 = difflib.SequenceMatcher(None, A, B, autojunk=False)
    for tag, i1, i2, j1, j2 in sm0.get_opcodes():
        if tag != "equal" and (i2 - i1) != (j2 - j1):
            print("contagem diferente em: antes linhas %d-%d | depois linhas %d-%d" % (i1 + 1, i2, j1 + 1, j2))
            for l in A[i1:i2][:4]:
                print("   antes |", l[:400])
            for l in B[j1:j2][:4]:
                print("   depois|", l[:400])
    sys.exit(3)
dif = [i for i in range(len(A)) if A[i] != B[i]]
print("linhas diferentes:", len(dif))
TROCAS = collections.Counter()
ONDE = {}
for i in dif:
    wa, wb = A[i].split(" "), B[i].split(" ")
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        k = (" ".join(wa[i1:i2]), " ".join(wb[j1:j2]))
        TROCAS[k] += 1
        ONDE.setdefault(k, i + 1)
print("trocas distintas (por palavras):", len(TROCAS), "| no total:", sum(TROCAS.values()))
for (a, b), n in TROCAS.most_common(NT):
    print("  %4d x | linha %5d | %s  =>  %s" % (n, ONDE[(a, b)], a[:70], b[:80]))
if "--linhas" in sys.argv:
    print("linhas:", " ".join(str(i + 1) for i in dif[:400]))

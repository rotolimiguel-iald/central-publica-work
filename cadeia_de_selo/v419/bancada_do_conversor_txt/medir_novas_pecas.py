# -*- coding: utf-8 -*-
"""medir_novas_pecas.py <txt_antes> <txt_depois> <artigo.tex> [n=60] -- read-only: compares two conversions of the same TeX line by line and
separates (a) lines that differ only in blanks (the permission to break a line inside a name), counting the blanks that left, from (b) lines
whose text changed, whose word-level replacements it lists by count; (c) takes from the TeX every name written with the permission to break
after an underscore and checks that it is whole in the second TXT."""
import collections
import difflib
import io
import re
import sys

A = io.open(sys.argv[1], encoding="utf-8").read().split("\n")
B = io.open(sys.argv[2], encoding="utf-8").read().split("\n")
TEX = io.open(sys.argv[3], encoding="utf-8").read()
N = int(sys.argv[4]) if len(sys.argv) > 4 else 60
print("linhas: %d -> %d" % (len(A), len(B)))
assert len(A) == len(B), "the two conversions must have the same number of lines"
iguais = so_brancos = texto = 0
saiu = entrou = 0
trocas = collections.Counter()
exemplos = {}
for i, (a, b) in enumerate(zip(A, B)):
    if a == b:
        iguais += 1
        continue
    if a.replace(" ", "") == b.replace(" ", ""):
        so_brancos += 1
        d = len(a) - len(b)
        if d >= 0:
            saiu += d
        else:
            entrou += -d
        continue
    texto += 1
    ta, tb = a.split(" "), b.split(" ")
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        ka, kb = " ".join(ta[i1:i2]), " ".join(tb[j1:j2])
        if ka.replace(" ", "") == kb.replace(" ", ""):
            continue
        trocas[(ka, kb)] += 1
        exemplos.setdefault((ka, kb), i + 1)
print("linhas iguais: %d | so' brancos: %d (brancos que sairam: %d; que entraram: %d) | texto mudou: %d" % (iguais, so_brancos, saiu, entrou, texto))
print("trocas de texto distintas: %d | no total: %d" % (len(trocas), sum(trocas.values())))
for (ka, kb), n in trocas.most_common(N):
    print("  %4d x  [%s]  ->  [%s]   (linha %d)" % (n, ka[:90], kb[:110], exemplos[(ka, kb)]))

# (c) the names
i = TEX.index("\\begin{document}")
body = TEX[i:]
print("permissoes de quebra no corpo:", len(re.findall(r"\\allowbreak(?![A-Za-z])", body)))
nomes = set()
for m in re.finditer(r"(?:[A-Za-z0-9.']+\\_\\allowbreak\{\})+[A-Za-z0-9.']+", body):
    nomes.add(m.group(0).replace("\\_\\allowbreak{}", "_"))
tb = "\n".join(B)
ta = "\n".join(A)
achados = [n for n in nomes if n in tb]
antes = [n for n in nomes if n in ta]
faltam = sorted(n for n in nomes if n not in tb)
print("nomes com a permissao de quebra no TeX: %d | inteiros no TXT de antes: %d | inteiros no TXT de depois: %d" % (len(nomes), len(antes), len(achados)))
for n in faltam[:20]:
    print("   falta inteiro:", n[:120])
print("sublinhado seguido de branco: antes %d | depois %d" % (len(re.findall(r"_ ", ta)), len(re.findall(r"_ ", tb))))

# -*- coding: utf-8 -*-
"""conferir_remendo_no_candidato.py <gerar_candidato_v419.py> <um.py selado> [<um.py candidato> [<um.py candidato anterior>]] -- read-only.
(1) the pieces the generator applies inside _tex_to_txt, read from its source by ast, are exactly the measured ones (remendo_txt.EDITS), in
the same order; (2) the function _tex_to_txt of the candidate is exactly the sealed function with the measured pieces applied (the function
the bench measured); (3) against the previous candidate, every changed line lies inside _tex_to_txt. Exit 0 only if all that was asked holds."""
import ast
import difflib
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import remendo_txt  # noqa: E402

GEN = open(sys.argv[1], encoding="utf-8").read()
SEL = open(sys.argv[2], encoding="utf-8").read()
ok = True

# (1) the pieces in the generator
pecas = []
for n in ast.walk(ast.parse(GEN)):
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "inside" and n.args \
            and isinstance(n.args[0], ast.Constant) and n.args[0].value == "_tex_to_txt":
        assert len(n.args) == 4 and all(isinstance(a, ast.Constant) for a in n.args), "inside() with constant arguments is expected"
        pecas.append((n.lineno, n.args[3].value, n.args[1].value, n.args[2].value))
pecas.sort()
do_gerador = [(p, o, nv) for _, p, o, nv in pecas]
medidas = list(remendo_txt.EDITS)
print("(1) pecas no gerador: %d | medidas: %d" % (len(do_gerador), len(medidas)))
if do_gerador == medidas:
    print("    IGUAIS, na mesma ordem:", ", ".join(p for p, _, _ in medidas))
else:
    ok = False
    print("    DIFERENTES")
    for i in range(max(len(do_gerador), len(medidas))):
        a = do_gerador[i] if i < len(do_gerador) else None
        b = medidas[i] if i < len(medidas) else None
        if a != b:
            print("      posicao %d: gerador %r | medida %r" % (i, a and a[0], b and b[0]))


def funcao(src):
    for n in ast.parse(src).body:
        if isinstance(n, ast.FunctionDef) and n.name == "_tex_to_txt":
            return ast.get_source_segment(src, n), n.lineno, n.end_lineno
    raise SystemExit("no _tex_to_txt")


base, _, _ = funcao(SEL)
pos = []
for pid, old, new in medidas:
    assert base.count(old) == 1, (pid, base.count(old))
    a = base.index(old)
    pos.append((a, a + len(old), new, pid))
pos.sort()
for i in range(1, len(pos)):
    assert pos[i][0] >= pos[i - 1][1], "pieces overlap"
esperada = base
for a, b, new, pid in reversed(pos):
    esperada = esperada[:a] + new + esperada[b:]
print("    a funcao medida: %d caracteres, sha16 %s" % (len(esperada), hashlib.sha256(esperada.encode("utf-8")).hexdigest()[:16]))

# (2) the function of the candidate
if len(sys.argv) > 3:
    CAND = open(sys.argv[3], encoding="utf-8").read()
    f, l1, l2 = funcao(CAND)
    print("(2) a funcao do candidato: linhas %d a %d, %d caracteres, sha16 %s" % (l1, l2, len(f), hashlib.sha256(f.encode("utf-8")).hexdigest()[:16]))
    if f == esperada:
        print("    IGUAL 'a funcao medida")
    else:
        ok = False
        print("    DIFERENTE da funcao medida")
        for d in list(difflib.unified_diff(esperada.split("\n"), f.split("\n"), "medida", "candidato", lineterm="", n=0))[:20]:
            print("      " + d[:200])
    # (3) against the previous candidate
    if len(sys.argv) > 4:
        ANT = open(sys.argv[4], encoding="utf-8").read()
        fa, a1, a2 = funcao(ANT)
        A, B = ANT.split("\n"), CAND.split("\n")
        antes_a, antes_b = A[:a1 - 1], B[:l1 - 1]
        depois_a, depois_b = A[a2:], B[l2:]
        print("(3) contra o candidato anterior: antes da funcao %s | depois da funcao %s" % (
            "IGUAL (%d linhas)" % len(antes_a) if antes_a == antes_b else "DIFERENTE",
            "IGUAL (%d linhas)" % len(depois_a) if depois_a == depois_b else "DIFERENTE"))
        if antes_a != antes_b or depois_a != depois_b:
            ok = False
print("RESULTADO:", "TUDO CONFERE" if ok else "NAO CONFERE")
sys.exit(0 if ok else 1)

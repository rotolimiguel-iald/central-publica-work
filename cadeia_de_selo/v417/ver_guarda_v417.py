# -*- coding: utf-8 -*-
"""ver_guarda_v417.py -- which sentences of the v417 registers (and of the article section) the inherited phrase guard refuses.
Takes from the candidate program (C:\\t\\k417\\candidato\\um.py), by ast, the guard functions and every top-level function or table of
the program they reach (their closure by name), executes ONLY those definitions in an empty namespace (they are pure text functions
of the house's own program; the rite is not run), and passes each register body through the same call the program makes
(_v412_travessia). Prints every violation: register, field, rule and the excerpt.
usage: python -I -B -X utf8 ver_guarda_v417.py"""
import ast
import sys

sys.stdout.reconfigure(encoding="utf-8")
CAND = r"C:\t\k417\candidato\um.py"
t = open(CAND, "rb").read().decode("utf-8").replace("\r\n", "\n")
tree = ast.parse(t)
lines = t.split("\n")
top = {}
for n in tree.body:
    k = getattr(n, "name", None)
    if k is None and isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
        k = n.targets[0].id
    if k:
        top.setdefault(k, n)
quer, feito = ["_v417_travessia", "_v417_oraculo_negado", "_v412_travessia", "_v412_guarda_frases", "_v412_unidades_de_texto", "_v412_unidades_tex"], []
while quer:
    k = quer.pop()
    if k in feito or k not in top:
        continue
    feito.append(k)
    for x in ast.walk(top[k]):
        if isinstance(x, ast.Name) and x.id in top and x.id not in feito and (x.id.startswith("_v") or x.id.startswith("_V") or x.id.startswith("_P")):
            quer.append(x.id)
ns = {}
for k in sorted(feito, key=lambda k: top[k].lineno):
    n = top[k]
    exec(compile("\n".join(lines[n.lineno - 1:n.end_lineno]), "um.py:%s" % k, "exec"), ns)
print("definicoes da guarda executadas:", len(feito), "|", ", ".join(sorted(feito))[:300])
if "--md" in sys.argv:      # the page drafts themselves, before any candidate is generated: each unit of the Markdown through the same guard
    n_v = 0
    for p_ in sys.argv[sys.argv.index("--md") + 1:]:
        r = ns.get("_v417_travessia", ns["_v412_travessia"])("pagina", open(p_, "rb").read().decode("utf-8").replace("\r\n", "\n").replace("`", "").replace("**", ""))
        print("\n== %s: unidades %d | violacoes %d" % (p_[-44:], r["n_unidades"], len(r["violacoes"])))
        for campo, tipo, regra, trecho in r["violacoes"]:
            n_v += 1
            print("   [%s] %s\n      «%s»" % (tipo, regra, str(trecho)[:260]))
    print("\ntotal de violacoes nas paginas:", n_v)
    raise SystemExit(1 if n_v else 0)
SPECS = ast.literal_eval(top["_V417_SPECS"].value)
SECAO = ast.literal_eval(top["_V417_SECAO"].value)
tot = 0
for s in SPECS:
    r = ns.get("_v417_travessia", ns["_v412_travessia"])("registro:" + s["nome"], {"corpo": {k: s.get(k) for k in ("erratas", "limites", "diz", "nao_diz", "leituras_do_operador", "extras")},
                                                        "veredito": s["veredito_prefixo"] + "__" + s["veredito_sufixo"]})
    print("\n== %s: unidades %d | violacoes %d" % (s["nome"], r["n_unidades"], len(r["violacoes"])))
    for campo, tipo, regra, trecho in r["violacoes"]:
        tot += 1
        print("   [%s | %s] %s\n      «%s»" % (campo, tipo, regra, str(trecho)[:260]))
for lg in ("pt", "en"):
    r = ns.get("_v417_travessia", ns["_v412_travessia"])("artigo:" + lg, list(SECAO[lg]), "tex")
    print("\n== artigo:%s: unidades %d | violacoes %d" % (lg, r["n_unidades"], len(r["violacoes"])))
    for campo, tipo, regra, trecho in r["violacoes"]:
        tot += 1
        print("   [%s | %s] %s\n      «%s»" % (campo, tipo, regra, str(trecho)[:260]))
print("\ntotal de violacoes:", tot)

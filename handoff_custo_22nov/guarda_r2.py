# -*- coding: utf-8 -*-
"""SO LEITURA. A guarda selada de frases contra a docstring (selada, R2) e contra o texto publico pela formulacao do operador.
Tambem: em que superficies o motor chama a travessia (a docstring e' uma delas?)."""
import ast
import builtins
import re
from pathlib import Path

E = Path(r"C:\IALD\um_interface\native\engine\um.py")
D = Path(r"C:\IALD\Central de Patentes\work\handoff_custo_22nov")
src = E.read_text(encoding="utf-8")
mod = ast.parse(src)
defs = {}
for no in mod.body:
    if isinstance(no, (ast.FunctionDef, ast.ClassDef)):
        defs.setdefault(no.name, []).append(no)
    elif isinstance(no, ast.Assign):
        for t in no.targets:
            if isinstance(t, ast.Name):
                defs.setdefault(t.id, []).append(no)
usa, fila = set(), ["_v412_travessia", "_v412_guarda_frases"]
while fila:
    n = fila.pop()
    if n in usa or n not in defs:
        continue
    usa.add(n)
    for no in defs[n]:
        loc = {x.id for x in ast.walk(no) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store)} if isinstance(no, ast.FunctionDef) else set()
        fila += [x.id for x in ast.walk(no) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load) and x.id not in loc]
corpo = sorted({id(no): no for n in usa for no in defs[n]}.values(), key=lambda no: no.lineno)


def so_re(nome, *a, **k):
    if nome in ("re", "json"):
        return __import__(nome)
    raise ImportError(nome)


bi = {k: v for k, v in vars(builtins).items() if k not in ("open", "exec", "eval", "compile", "input")}
bi["__import__"] = so_re
g = {"__builtins__": bi, "re": re}
exec(compile(ast.Module(corpo, []), "guarda", "exec"), g)
T = g["_v412_travessia"]


def doc(t):
    a = t.index("/-!")
    return t[a + 3:t.index("-/", a)]


selada = (D / "PonteCookLevin.SELADA.lean.bytes").read_bytes().decode("utf-8")
r2 = (D / "CANDIDATA_R2" / "PonteCookLevin.lean").read_text(encoding="utf-8")
FORM_PT = ("A distinção restante é apenas de modelo: a verificação TM2 clássica recebe uma atribuição, enquanto a decisão global usa uma leitura do leitor TGL. "
           "A máquina clássica sem leitor continua sendo um enunciado separado, marcado [OPEN].")
casos = {
    "docstring selada": doc(selada),
    "docstring R2": doc(r2),
    "bloco E R2 do ESTADO": (D / "CANDIDATO_BLOCO_ESTADO_ATUAL_R2.md").read_text(encoding="utf-8"),
    "publico: formulacao dele, sem dizer P = nP": FORM_PT,
    "publico: titulo P = nP + formulacao dele": "P = nP é teorema da TGL nas classes do seu dicionário. " + FORM_PT,
    "publico: titulo P = nP + frase apagada (controle)": "P = nP é teorema da TGL nas classes do seu dicionário; contado na máquina de fita, o custo de produzir a leitura não está demonstrado.",
    "publico: titulo P = nP + so o aberto classico": "P = nP é teorema da TGL nas classes do seu dicionário; na máquina de fita, sem o leitor, SAT em tempo polinomial não está demonstrado.",
}
for nome, t in casos.items():
    r = T(nome, {"t": t})
    print("%-55s ok=%s %s" % (nome, r["ok"], sorted({v[2] for v in r["violacoes"]})))
print("--- onde o motor chama a travessia")
for i, l in enumerate(src.split("\n"), 1):
    if "_v412_travessia(" in l and not l.lstrip().startswith("def "):
        a = re.search(r"_v412_travessia\(([^,]{0,90}),([^,\n]{0,90})", l)
        print("   ", i, a.groups() if a else l.strip()[:120])

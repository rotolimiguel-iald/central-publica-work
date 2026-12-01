# -*- coding: utf-8 -*-
"""Varre o resultado novo do runner (19-39-03): cada folha de texto com frase de gate imóvel, classificada pela origem."""
import json, re, collections
from pathlib import Path
CEN = Path(r"C:\IALD\Central de Patentes")
RES = CEN / "fronteira_tgl" / "results" / "fronteira_2026-11-26T19-39-03.json"
RUN = (CEN / "fronteira_tgl" / "runner" / "one_fronteira.py").read_text(encoding="utf-8")
GEN = (CEN / "fronteira_tgl" / "runner" / "custodia_generica.py").read_text(encoding="utf-8")
V = CEN / "vault" / "originals_copy" / "um_unificado_v415"
CORE = (V / "um_absoluto.json").read_text(encoding="utf-8") + (V / "um_absoluto_selo.json").read_text(encoding="utf-8")
RX = re.compile(r"(GATE_UNMOVED|SEAL_UNMOVED|gate n[aã]o se move|gate INALTERAD|gate inalterad|n[aã]o move o gate|GATE_INALTERAD|gate permanece|gate segue|gate fica|UNMOVED_GATE|GATE_NOT_MOVED|gate_unmoved|nao moveu o gate|não moveu o gate)", re.I)
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, path + "[%d]" % i)
    else:
        yield path, o
d = json.loads(RES.read_text(encoding="utf-8"))
linhas = []
cont = collections.Counter()
for k, v in walk(d):
    if not isinstance(v, str) or not RX.search(v):
        continue
    # origem: o texto (ou um pedaço de 60+ caracteres em volta da frase) está no core, no runner ou na pedra genérica?
    m = RX.search(v)
    a, b = max(0, m.start() - 40), min(len(v), m.end() + 40)
    trecho = v[a:b]
    if v in CORE or trecho in CORE:
        org = "CORE"
    elif trecho in RUN or v in RUN:
        org = "RUNNER_LITERAL"
    elif trecho in GEN or v in GEN:
        org = "GENERICA_LITERAL"
    else:
        org = "COMPOSTO"
    topo = k.split("/")[1] if k.count("/") >= 1 else k
    sub = "/".join(k.split("/")[1:3])
    cont[(org, sub)] += 1
    linhas.append((org, k, v))
print("total de folhas:", len(linhas))
por_org = collections.Counter(o for o, _, _ in linhas)
print("por origem:", dict(por_org))
print("--- RUNNER_LITERAL, GENERICA_LITERAL e COMPOSTO (as que o runner escreve):")
for org, k, v in linhas:
    if org != "CORE":
        m = RX.search(v)
        print("[%s] %s | ...%s..." % (org, k, v[max(0, m.start()-110):m.end()+70].replace("\n", " ")))

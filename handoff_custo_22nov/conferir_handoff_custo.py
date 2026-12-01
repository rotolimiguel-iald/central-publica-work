# -*- coding: utf-8 -*-
"""SO LEITURA. (1) o que e' a resposta da leitura da ponte; (2) se as frases ditas obsoletas trazem o qualificador da fita;
(3) a ordem humana ao Codex que deu origem ao handoff. Nada de registro de ferramenta nem credencial: so mensagens de usuario."""
import glob
import json
import math
import os
import random
import re
import time
from fractions import Fraction
from itertools import product

E = "C:/IALD/um_interface/native/engine/"
with open(E + "um.py", encoding="utf-8") as f:
    src = f.read()
core = json.load(open(E + "um_absoluto.json", encoding="utf-8"))["core"]
beta = core["beta"]  # lido do nucleo selado
K = "C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/N\u00f3s/tgl_kernel/TGLExt/PonteCookLevin.lean"
lean = open(K, encoding="utf-8").read()

print("1. definicoes")
for nome in ("normalizedSum", "clock", "custoCNF"):
    m = re.search(r"(?:noncomputable )?def %s\b(?:[^\n]|\\n){0,330}" % nome, src)
    print("   ", nome, "::", m.group(0).replace("\\n", " ")[:330] if m else "nao achada")
for i, l in enumerate(lean.splitlines(), 1):
    if re.search(r"conta|igualdade|#SAT|numeroDeSol|solu", l):
        print("    ponte", i, l.strip()[:190])

print("2. a resposta contra o numero de solucoes (exato, enumeracao)")
random.seed(22112026)
b = Fraction(beta)
m = math.floor(math.log(2) / beta) + 1
casos = iguais = 0
for n in range(1, 8):
    for _ in range(60):
        phi = [[(random.randrange(n), random.random() < .5) for _ in range(random.randint(1, 3))] for _ in range(random.randint(0, 2 * n + 2))]
        custos = [sum(not any(x[i] == s for i, s in C) for C in phi) for x in product([False, True], repeat=n)]
        q = (1 - b) ** (m * (n + 2))
        pot = {c: q ** c for c in set(custos)}
        resp = math.floor(sum(custos.count(c) * pot[c] for c in pot) / Fraction(2 ** n) * 2 ** (n + 2))
        casos += 1
        iguais += resp == 4 * custos.count(0)
print("    m =", m, "| resposta = 4 x numero de solucoes em", iguais, "de", casos)

print("3. as frases no um.py: com ou sem o qualificador da fita")
com = sem = 0
for a in re.finditer(r"custo de produzir a leitura|cost of producing the reading", src, re.I):
    viz = src[max(0, a.start() - 130):a.end() + 110]
    if re.search(r"fita|tape", viz, re.I):
        com += 1
    else:
        sem += 1
        print("    sem qualificador:", " ".join(viz.split())[:240])
print("    com qualificador", com, "| sem", sem)

print("4. a ordem ao Codex")
ini = time.mktime(time.strptime("2026-11-22 08:00:00", "%Y-%m-%d %H:%M:%S"))
for p in glob.glob("C:/Users/rotol/.codex/sessions/**/*.jsonl", recursive=True):
    if os.path.getmtime(p) < ini:
        continue
    with open(p, encoding="utf-8", errors="replace") as f:
        linhas = f.readlines()
    if not any("HANDOFF_AO_REDATOR_UMPY_README_CUSTO" in l and "apply_patch" in l for l in linhas) and \
            not any("PonteCookLevin.lean.bak_20261122_111907" in l for l in linhas):
        continue
    print("  sessao", os.path.basename(p))
    for i, l in enumerate(linhas, 1):
        if '"user_message"' not in l:
            continue
        try:
            d = json.loads(l)
        except ValueError:
            continue
        if not str(d.get("timestamp", "")).startswith("2026-11-22"):
            continue
        t = str((d.get("payload") or {}).get("message", ""))
        if re.search(r"(?i)escritorio|sk-[A-Za-z0-9]{8}|password|senha", t):
            print("   ", i, d["timestamp"][11:16], "(omitida)")
        else:
            print("   ", i, d["timestamp"][11:16], " ".join(t.split())[:1100])

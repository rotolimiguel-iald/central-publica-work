# -*- coding: utf-8 -*-
"""texto_do_registro_R5_v419.py -- (gerencia c1, 21/12/2026, 03h; by hand) writes R5 of o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json
for the page R8. The second independent reading of 21/12 found limits of the register that still said more than the types (the frontier
and the reader; the largest shadow and Haken; the generator; the Hessian; deciding and writing the reader in polynomial time) and words of
the verdict suffix that said more than the type. The changes come from entradas_r8_registro.json, drafted by an agent, validated by
validar_entradas_r8_v419.py and reviewed by the manager entry by entry: a limit is replaced whole (the entry names how the current limit
starts); a word of the suffix is replaced where it occurs once. The «não diz» list and the sections do not change. Every code span of the
register must be a code span of the page R8 (the register says nothing the page does not). R4 is kept by a byte backup; temp -> read
back -> replace.
usage: python -I -B -X utf8 texto_do_registro_R5_v419.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "o_que_fica_claro_v419", "TEXTO_DO_REGISTRO_v419.json")
R8 = os.path.join(HERE, "o_que_fica_claro_v419", "RASCUNHO_O_QUE_FICA_CLARO_v419_R8.md")
ENTRADAS = os.path.join(HERE, "entradas_r8_registro.json")
CODE = re.compile(r"`([^`]+)`")
RENOMEADOS = ("o_custo_morto_e_o_minimo", "a_morte_e_o_legendre_da_letra")

b0 = open(P, "rb").read()
T = json.loads(b0)
assert T["revisao"] == "R4" and T["secoes_diz"] == list(range(2, 14)) and T["secao_das_leituras"] == 14 and len(T["limites"]) == 12, \
    "not the R4 this script reads"
suf0, nao0, secs0 = T["veredito_sufixo"], list(T["nao_diz"]), list(T["secoes_diz"])
E = json.loads(open(ENTRADAS, "rb").read().decode("utf-8"))
pagina = open(R8, "rb").read().decode("utf-8")
na_pagina = set(CODE.findall(pagina))
secs = re.split(r"(?m)^## ", pagina)
assert len(secs) == 18 and secs[14].startswith("14. ") and secs[7].startswith("7. "), "R8 must have 17 sections, with the readings in 14"
for e in E["limites"]:
    idx = [i for i, x in enumerate(T["limites"]) if x.startswith(e["comeca_com"])]
    assert len(idx) == 1, (e["comeca_com"][:60], idx)
    T["limites"][idx[0]] = e["novo"]
suf = T["veredito_sufixo"]
for e in E["sufixo"]:
    assert suf.count(e["de"]) == 1 and re.fullmatch(r"[A-Z0-9_]+", e["para"]), (e["de"], suf.count(e["de"]))
    suf = suf.replace(e["de"], e["para"])
T["veredito_sufixo"] = suf
T["revisao"] = "R5"
assert T["nao_diz"] == nao0 and T["secoes_diz"] == secs0 and len(T["limites"]) == 12
for refutada in ("tem gap β_TGL e apaga", "o custo morto é o mínimo", "não está tipada [OPEN]") + RENOMEADOS:
    assert not any(refutada in x for x in T["limites"]), ("a refuted sentence or an old name is still in the limits", refutada)
todos = sorted({s for x in T["limites"] + T["nao_diz"] for s in CODE.findall(x)} - na_pagina)
assert not todos, ("a line of the register names what the page R8 does not", todos)
assert not re.search(r"0[.,]0120313", json.dumps(T, ensure_ascii=False)), "beta literal"
assert not re.search(r"Kimi|Qwen|Codex|gerência|operador (?:disse|pediu|mandou)", json.dumps(T, ensure_ascii=False)), "a word of process"
assert not re.search(r"«|»", json.dumps(T["limites"], ensure_ascii=False)), "angular quotes in a limit"
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("limites %d (trocados %d) | sufixo %s | %d -> %d bytes" % (len(T["limites"]), len(E["limites"]),
      "igual" if suf == suf0 else "mudou em %d palavra(s)" % len(E["sufixo"]), len(b0), len(out)))
if "--seco" in sys.argv:
    sys.exit(0)
bak = P + ".bak_%s_R4" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
tmp = P + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T
os.replace(tmp, P)
print("gravado", P, "| backup", os.path.basename(bak))

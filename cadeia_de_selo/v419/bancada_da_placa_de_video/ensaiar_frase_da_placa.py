# -*- coding: utf-8 -*-
"""ensaiar_frase_da_placa.py <escrever_revisao_da_gerencia_v419.py> <fala de 22/12> -- read-only rehearsal of the paragraph of the author's
word in the manager's review tool, before any package exists: runs ONLY the block that reads the word about the video card and the
statement that builds the paragraph, taken from the tool's own source, with the two values the rest of the tool would supply replaced
by stand-ins (the manager's contract and the hash of the catalogue). Prints the paragraph and what it checked. Writes nothing."""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
TOOL, FALA = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
src = open(TOOL, encoding="utf-8").read()
lines = src.split("\n")


def span(first, last):
    i = next(k for k, l in enumerate(lines) if l.startswith(first))
    j = next(k for k in range(i, len(lines)) if lines[k].rstrip().endswith(last))
    return "\n".join(lines[i:j + 1])


bloco = span("# the video card at the launch", 'rest_m.group(1))')
frase = span("if fixa:", 'CAN["pedras_v419_sha256"][:16]))')
HERE = os.path.dirname(TOOL)
ns = {"os": os, "re": re, "json": json, "hashlib": hashlib, "HERE": HERE,
      "CUN": os.path.join(os.path.dirname(os.path.dirname(HERE)), "cunhagens_13out"),
      "rd": lambda p: open(p, "rb").read(), "sha": lambda b: hashlib.sha256(b).hexdigest(),
      "fixa": False, "FALA": FALA, "fala": open(FALA, "rb").read(),
      "MG": {"contrato": "<CONTRATO>"}, "CAN": {"pedras_v419_sha256": "<CATALOGO>" + "0" * 54}}
exec(compile(bloco, "bloco_da_placa", "exec"), ns)
exec(compile(frase, "frase_da_palavra", "exec"), ns)
p = ns["palavra"]
print("bloco: %d linhas | frase: %d linhas | paragrafo: %d caracteres" % (bloco.count("\n") + 1, frase.count("\n") + 1, len(p)))
print("marcadores no paragrafo:", len(re.findall(r"<<GERENCIA_ESCREVE:[^>]*>>", p)))
print("sobras de formato (%s) no paragrafo:", p.count("%s"))
print("fala da placa nos bytes do arquivo:", ns["placa"].decode("utf-8").strip() in p, "| quando:", ns["REST_QUANDO"], "| recibo:", ns["REST"])
print("---")
print(p)

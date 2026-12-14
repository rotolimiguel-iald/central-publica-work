# -*- coding: utf-8 -*-
"""ver_guarda_nos_blocos_v417.py -- (READ-ONLY) the page of the v417, section by section as the handoff carries it (plain Markdown blocks),
through the program's inherited phrase guard (_v412_guarda_frases) with the rule on the oracle narrowed as the v417 narrows it
(_v417_oraculo_negado): the functions are the candidate's own, imported from C:\\t\\k417\\candidato\\um.py (nothing runs but the import).
usage: python -B -X utf8 ver_guarda_nos_blocos_v417.py"""
import importlib.util
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
V = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("um_cand", r"C:\t\k417\candidato\um.py")
M = importlib.util.module_from_spec(spec)
sys.modules["um_cand"] = M
spec.loader.exec_module(M)
REGRA = "F43_leitor_de_turing_sem_a_E28"
tot, livres = [], 0
for lg in ("pt", "en"):
    t = (V / "o_que_fica_claro_v417" / ("O_QUE_FICA_CLARO_v417%s.md" % ("" if lg == "pt" else "_en"))).read_bytes().decode("utf-8").replace("\r\n", "\n")
    for m in re.finditer(r"^## (\d+)\. ([^\n]*)\n(.*?)(?=^## \d+\. |\Z)", t, re.M | re.S):
        for r_, tr_ in M._v412_guarda_frases(m.group(0).strip()):
            if r_ == REGRA and M._v417_oraculo_negado(tr_):
                livres += 1
            else:
                tot.append((lg, m.group(1), r_, tr_[:200].replace("\n", " ")))
print("violacoes que ficam: %d | trechos que so' negam o oraculo ou so' nomeiam um termo: %d" % (len(tot), livres))
for x in tot:
    print("  -", x)

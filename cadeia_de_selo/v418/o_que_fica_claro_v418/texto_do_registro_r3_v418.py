# -*- coding: utf-8 -*-
"""texto_do_registro_r3_v418.py -- (gerencia c1, 16/12/2026) R3 of the register's own lines (TEXTO_DO_REGISTRO_v418.json):
(1) limites[3] said «..., não passos de fita»: the phrase guard of the sealed um.py refuses that form (F59a) on the body of the register,
    and the dry rehearsal of the candidate 7ab114841282ec8e failed on check h7 of pedras_v418 because of it; the sentence is said in the
    form the page already uses: «..., e a sua tradução em passos de fita não está tipada»;
(2) the verdict word gains what this version adds to the step 1 − β: the floor of its energy cost in β_TGL (module OPisoDoCusto);
(3) revisao R2 -> R3.
Each old value is asserted before it is replaced; backup of bytes before; writing by temporary, checked, then replaced.
usage: python -I -B -X utf8 texto_do_registro_r3_v418.py"""
import json
import os
import shutil
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "TEXTO_DO_REGISTRO_v418.json")
b0 = open(P, "rb").read()
d = json.loads(b0)
# the file round-trips byte for byte in this format, so the only bytes that change are the three declared below
assert (json.dumps(d, ensure_ascii=False, indent=1) + ("\n" if b0.endswith(b"\n") else "")).encode("utf-8") == b0, "the format of the file is not the one assumed"
assert d["revisao"] == "R2", d["revisao"]
L3_OLD = ("[REAL] os prazos e os relógios das regras contam sucessões, cláusulas, restos, ordens, aplicações do passo ou energia do funcional, "
          "não passos de fita; o custo de fita de cada leitura e de cada aplicação do passo, a partir só da fórmula, não está derivado")
L3_NEW = ("[REAL] os prazos e os relógios das regras contam sucessões, cláusulas, restos, ordens, aplicações do passo ou energia do funcional, "
          "e a sua tradução em passos de fita não está tipada; o custo de fita de cada leitura e de cada aplicação do passo, a partir só da fórmula, "
          "não está derivado")
assert d["limites"][3] == L3_OLD, d["limites"][3]
d["limites"][3] = L3_NEW
V_OLD = "__THE_STEP_ONE_MINUS_BETA_WITH_ITS_STOPPING_RULE_AND_NO_TAPE_COST__"
V_NEW = "__THE_STEP_ONE_MINUS_BETA_WITH_ITS_STOPPING_RULE_AND_NO_TAPE_COST__THE_FLOOR_OF_THE_ENERGY_COST_OF_THE_STEP_IN_BETA__"
assert d["veredito_sufixo"].count(V_OLD) == 1
d["veredito_sufixo"] = d["veredito_sufixo"].replace(V_OLD, V_NEW)
d["revisao"] = "R3"
txt = json.dumps(d, ensure_ascii=False, indent=1)
if b0.endswith(b"\n"):
    txt += "\n"
b1 = txt.encode("utf-8")
assert json.loads(b1) == d
stamp = time.strftime("%Y%m%d_%H%M%S")
bak = P + ".bak_" + stamp
if not os.path.exists(bak):
    shutil.copyfile(P, bak)
assert open(bak, "rb").read() == b0
with open(P + ".tmp", "wb") as f:
    f.write(b1)
assert open(P + ".tmp", "rb").read() == b1
os.replace(P + ".tmp", P)
print("R3 gravado:", len(b0), "->", len(b1), "bytes; backup", os.path.basename(bak))

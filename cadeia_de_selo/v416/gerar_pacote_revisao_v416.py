# -*- coding: utf-8 -*-
"""gerar_pacote_revisao_v416.py -- derives pacote_revisao_v416.py (the script that freezes the review package of the v416 launch)
from the v415 one: v415 -> v416 (names), v413 -> v415 (the sealed base whose seal the launcher pins), and the patterns of the
supporting files of this chain (the frozen workshop sources, the survey, the «nothing was lost» receipt, the short run and its
checker receipts, the declared difference of the short checker). Each count asserted.
usage: python -X utf8 -B gerar_pacote_revisao_v416.py"""
import ast
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "pacote_revisao_v415.py")
OUT = os.path.join(HERE, "pacote_revisao_v416.py")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")
assert "\x00" not in t
n415, n413 = t.count("v415"), t.count("v413")
t = t.replace("v415", "\x00").replace("v413", "v415").replace("\x00", "v416")
old = '        "o_que_fica_claro_v416\\\\*.md"]'
assert t.count(old) == 1, t.count(old)
t = t.replace(old, '        "o_que_fica_claro_v416\\\\*.md", "fontes_congeladas\\\\*", "LEVANTAMENTO_v416.json", "NADA_SE_PERDEU_v416.json", "PLANO_v416.md",\n'
                   '        "GUARDA_PRIVADA_v416_pre.json", "RODADA_CURTA_v416_*.json", "CONFERENCIA_RODADA_CURTA_v416_*.json", "curta_diferenca_do_pilar_v416.txt",\n'
                   '        "fontes_do_executor\\\\*", "fontes_da_gerencia\\\\*", "MANIFESTO_FONTES_DO_EXECUTOR_v416.json", "INVENTARIO_ADENDO_DAS_FALAS_DA_TARDE_v416.md",\n'
                   '        "INVENTARIO_DO_APRESENTADO_AO_KIMI_v416.md", "congelar_executor_v416.py", "montar_rascunho_r3_v416.py", "depois_da_caixa_v416.py"]')
assert "v413" not in t and "v414" not in t
ast.parse(t)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("pacote_revisao_v416.py", len(out), hashlib.sha256(out).hexdigest()[:16], "| v415->v416 %d, v413->v415 %d" % (n415, n413))

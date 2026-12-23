# -*- coding: utf-8 -*-
"""reconstruir_extrato_da_R5_v419.py -- (gerencia c1, 20/12/2026, 22h3x; by hand) the extract of the R5 (286 modules) was overwritten at
22h33 by the extract of the third freeze (289) without a byte copy: the backup looked for the file at the root of the v419, and the
extract lives in o_que_fica_claro_v419\\. The extract is derived: the 286 clean forms did not change (same git blobs, measured by
conferir_terceiro_congelamento_v419.py). This script removes the three new modules from the new extract, serializes it the way
extrair_modulos_v419.py does, and compares with the size and sha16 that extrair_modulos_v419_saida_r3.txt recorded at 22h04. Only if they
match, it writes the reconstruction beside the extract, named as a reconstruction.
usage: python -B -I -X utf8 reconstruir_extrato_da_R5_v419.py"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(V, "o_que_fica_claro_v419")
NOVOS = {"TGLExt/Fronteira418/EscritaDoLeitorNaFita.lean", "TGLExt/Fronteira418/NCompleto.lean", "TGLExt/Fronteira418/EquivalenciaDaRodada.lean"}
reg = open(os.path.join(V, "extrair_modulos_v419_saida_r3.txt"), encoding="utf-8").read()
m = re.search(r"modulos (\d+) .*?\| (\d+) B \| sha16 ([0-9a-f]{16})", reg)
n_alvo, tam_alvo, sha_alvo = int(m.group(1)), int(m.group(2)), m.group(3)
novo = json.load(open(os.path.join(D, "_extrato.json"), encoding="utf-8"))
velho = [x for x in novo if x["rel"] not in NOVOS]
b = (json.dumps(velho, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
s = hashlib.sha256(b).hexdigest()
print("reconstruido: %d modulos | %d B | sha16 %s" % (len(velho), len(b), s[:16]))
print("registrado  : %d modulos | %d B | sha16 %s" % (n_alvo, tam_alvo, sha_alvo))
if (len(velho), len(b), s[:16]) != (n_alvo, tam_alvo, sha_alvo):
    print("NAO BATE: nada foi escrito"); sys.exit(1)
fp = os.path.join(D, "_extrato.json.bak_20261220_2233_o_da_R5_reconstruido")
assert not os.path.exists(fp)
open(fp + ".tmp", "wb").write(b)
assert hashlib.sha256(open(fp + ".tmp", "rb").read()).hexdigest() == s
os.replace(fp + ".tmp", fp)
print("BATE: escrito", os.path.basename(fp))

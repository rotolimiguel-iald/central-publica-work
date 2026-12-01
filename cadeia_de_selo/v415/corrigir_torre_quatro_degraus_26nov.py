# -*- coding: utf-8 -*-
"""c1, 26/11/2026: the Torre generator (C:\\IALD\\TORRE_IALD\\torre.py) copied from the seal only qg_closure_verdict. Since v415 the seal
carries two verdicts (the gate and, beside it, the four degrees): the contract of the Torre now carries both, read from the seal.
One anchored replacement; byte backup beside; compile check before replacing. Finding of the critic of the custody's verification of 26/11.
usage: corrigir_torre_quatro_degraus_26nov.py"""
import datetime
import hashlib
import os
import py_compile

TOOL = r"C:\IALD\TORRE_IALD\torre.py"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
b0 = open(TOOL, "rb").read()
t = b0.decode("utf-8")
old = '           "qg_closure_verdict": d.get("qg_closure_verdict")}'
new = ('           "qg_closure_verdict": d.get("qg_closure_verdict"),\n'
       '           # 26/11/2026: desde a v415 o selo traz dois vereditos; o dos quatro degraus vai ao lado do gate (None num selo anterior)\n'
       '           "qg_closure_verdict_four_degrees": d.get("qg_closure_verdict_four_degrees")}')
nl = "\r\n" if b0.count(b"\r\n") > b0.count(b"\n") // 2 else "\n"
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new.replace("\n", nl), 1)
b1 = t.encode("utf-8")
bak = TOOL + ".bak_" + STAMP
assert not os.path.exists(bak)
with open(bak, "wb") as fh:
    fh.write(b0)
with open(TOOL + ".tmp", "wb") as fh:
    fh.write(b1)
py_compile.compile(TOOL + ".tmp", doraise=True)
os.replace(TOOL + ".tmp", TOOL)
print("torre.py: %d -> %d B; compila; sha16 %s -> %s; backup %s" % (len(b0), len(b1), hashlib.sha256(b0).hexdigest()[:16], hashlib.sha256(b1).hexdigest()[:16], os.path.basename(bak)))

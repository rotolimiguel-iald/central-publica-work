# -*- coding: utf-8 -*-
"""gerar_instalar_v416.py -- derives instalar_v416.py (the installation of the sealed v416 run in Nos) from the v415 installer:
v415 -> v416 (the installed version, the run folder, the names) and v413 -> v415 (the sealed base Nos still holds). The three
mentions of the version that lived inside the v415 are comments, rewritten here by exact replacement. Counts asserted; the result
must compile. Nothing else is changed: the body, the locks and the record are the v415 ones.
usage: python -X utf8 -B gerar_instalar_v416.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "instalar_v415.py")
OUT = os.path.join(HERE, "instalar_v416.py")
raw = open(SRC, "rb").read()
t = raw.decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")
n415, n413, n414 = t.count("v415"), t.count("v413"), t.count("v414")
assert (n415, n413, n414) == (29, 34, 3), (n415, n413, n414)
assert "\x00" not in t and "k415" in t
linhas14 = [ln for ln in t.split("\n") if "v414" in ln]
t = t.replace("v415", "\x00").replace("v413", "v415").replace("\x00", "v416")
t = t.replace("k415", "k416").replace("V415_ENSAIO_DIR", "V416_ENSAIO_DIR")
for velho, novo in (
        ("(24/11/2026; ensaiado em 24/11 com a rodada selada da v414 no papel da v416: APLICADO, Nos == selo novo; ato da gerencia c1 depois do TUDO_BATE).",
         "(derivado do instalador da v415 por gerar_instalar_v416.py; ato da gerencia c1 depois do TUDO_BATE)."),
        ("  * a v415 trocava o um.py no Nos e o rito rodava DENTRO do Nos; a v416 (como a v414, que nunca foi instalada e entra inteira na v416) rodou em",
         "  * a v416, como a v415, rodou em"),
        ("# a versao instalada; a base selada que o Nos ainda guarda (a v414 nunca foi instalada)", "# a versao instalada; a base selada que o Nos ainda guarda")):
    assert t.count(velho) == 1, (velho[:60], t.count(velho))
    t = t.replace(velho, novo)
assert "v414" not in t
# the probes of the final degree keep the name the program gives them (the degree entered the program in the v415): the files of the run
# are tgl_v415_final_probe_*, and the installer must take those
assert t.count("tgl_v416_final_probe_") == 2
t = t.replace("tgl_v416_final_probe_", "tgl_v415_final_probe_")
# the base of the v416 is the v415, whose seal already carries the gate of the final degree and the four degrees beside it: the lock of
# origin compares like with like (the four degrees with the four degrees, the gate with the gate); and the register of the final degree
# keeps in the seal the name the program gives it (final_proof_v415)
for velho, novo in (
        ('assert S.get("qg_closure_verdict_four_degrees") == selo0.get("qg_closure_verdict"), "OS QUATRO DEGRAUS MUDARAM -- nao instalo"',
         'assert S.get("qg_closure_verdict_four_degrees") == selo0.get("qg_closure_verdict_four_degrees") == CM["gate_quatro_degraus"] '
         'and S.get("qg_closure_verdict") == selo0.get("qg_closure_verdict"), "O GATE OU OS QUATRO DEGRAUS MUDARAM EM RELACAO A BASE -- nao instalo"'),
        ('_pf = S.get("final_proof_v416") or {}', '_pf = S.get("final_proof_v415") or {}')):
    assert t.count(velho) == 1, (velho[:60], t.count(velho))
    t = t.replace(velho, novo)
compile(t, OUT, "exec")
b = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print(os.path.basename(OUT), len(b), hashlib.sha256(b).hexdigest()[:16], "| base", hashlib.sha256(raw).hexdigest()[:16], "| v415->v416", n415, "| v413->v415", n413)
print("linhas com a versao que vivia dentro da v415 (comentarios, a conferir):")
for ln in linhas14:
    print("   ", ln.strip()[:230])

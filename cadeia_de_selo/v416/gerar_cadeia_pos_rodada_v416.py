# -*- coding: utf-8 -*-
"""gerar_cadeia_pos_rodada_v416.py -- derives the post-run chain of the v416 (cadeia_pos_rodada_v416.sh) and its B(n) counter
(bn_resolvido_v416.py) from the v415 ones. v415 -> v416 in every name and k415 -> k416; the title guard keeps its own path (it lives
in the v413 folder and takes the version as an argument); the two phrases that named the base of the v415 are rewritten for the base
of the v416, which is the v415 with a vault. Counts asserted. The chain itself is not run here.
usage: python -X utf8 -B gerar_cadeia_pos_rodada_v416.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V415 = os.path.join(os.path.dirname(HERE), "v415")
sha16 = lambda b: hashlib.sha256(b).hexdigest()[:16]


def grava(nome, b):
    p = os.path.join(HERE, nome)
    open(p + ".tmp", "wb").write(b)
    assert os.path.getsize(p + ".tmp") == len(b)
    os.replace(p + ".tmp", p)
    print(nome, len(b), sha16(b))


# ---- the B(n) counter
raw = open(os.path.join(V415, "bn_resolvido_v415.py"), "rb").read()
t = raw.decode("utf-8")
assert t.count("v415") >= 1 and "v416" not in t
t = t.replace("v415", "v416")
compile(t, "bn_resolvido_v416.py", "exec")
grava("bn_resolvido_v416.py", t.encode("utf-8"))
# ---- the chain
raw = open(os.path.join(V415, "cadeia_pos_rodada_v415.sh"), "rb").read()
t = raw.decode("utf-8")
assert "\r\n" not in t and "v416" not in t
GUARDA_TITULO = "$CS/v413/pos_rito/guarda_titulo_versao_v413.py"
assert t.count(GUARDA_TITULO) == 2
for velho, novo, n in (
        ("os diffs da v415 (contra a v413)", "os diffs da v416 (contra a v415)", 1),
        ("(DIFF_v413_v415.diff, DIFF_KERNEL_v415.txt, recibo, and", "(DIFF_v415_v416.diff, DIFF_KERNEL_v416.txt, recibo, and", 1),
        ("a instalacao no Nos (a deriva conhecida do kernel do Nos, DERIVA_CONHECIDA_NOS_v413.json, so' passa se a v415 substitui o arquivo; nada volta aos bytes da v413)",
         "a instalacao no Nos (o Nos tem de bater, arquivo por arquivo, com o selo da v415)", 1),
        ("backup _p415", "backup _p416", 1)):
    assert t.count(velho) == n, (velho[:50], t.count(velho))
    t = t.replace(velho, novo)
t = t.replace("v415", "v416").replace("k415", "k416").replace("V415_ENSAIO_DIR", "V416_ENSAIO_DIR")
assert t.count(GUARDA_TITULO) == 2 and "v414" not in t
resto = [ln for ln in t.split("\n") if "v413" in ln and GUARDA_TITULO not in ln]
grava("cadeia_pos_rodada_v416.sh", t.encode("utf-8"))
print("linhas que ainda citam a v413 fora da guarda do titulo (comentarios do molde):")
for ln in resto:
    print("   ", ln[:200])

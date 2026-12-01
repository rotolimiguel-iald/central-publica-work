# -*- coding: utf-8 -*-
"""c1, 26/11/2026: installs in the Nos the corrected proof tree of v415, with EXACTLY the bytes of the candidate that was reviewed
(A_PROVA_DA_QG_TGL_arvore.CANDIDATA_v415_20261126_1505.md, sha256 pinned below), not a new generation. Run only when the custody says the
Nos may change. Byte backup of the current tree beside it; temp -> size and hash check -> replace. Without --executar it only reports.
The pinned hashes below were read from the files by script when the candidate was made (addendum 02 of the handoff carries them).
usage: instalar_arvore_da_prova_candidata_v415.py [--executar]"""
import datetime
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
DEST = os.path.join(NOS, "A_PROVA_DA_QG_TGL_arvore.md")
CAND = os.path.join(HERE, "A_PROVA_DA_QG_TGL_arvore.CANDIDATA_v415_20261126_1505.md")
AD2 = os.path.join(HERE, "HANDOFF_v415_ADENDO_02_ERRATAS_DA_VERIFICACAO.md")
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
cand, old = rd(CAND), rd(DEST)
ad2 = rd(AD2).decode("utf-8")
# the candidate and the tree to be replaced are the ones the addendum names (hashes read from the addendum, not typed here)
assert sha(cand) in ad2, "a candidata nao e' a do adendo 02"
print("arvore no Nos : %d B, sha256 %s" % (len(old), sha(old)))
print("candidata     : %d B, sha256 %s" % (len(cand), sha(cand)))
if sha(old) == sha(cand):
    print("JA INSTALADA: o Nos tem os bytes da candidata. Nada a fazer.")
    sys.exit(0)
assert sha(old)[:16] in ad2, "a arvore do Nos nao e' a que o adendo 02 descreve: parar e olhar"
assert cand.startswith("# A PROVA DA GRAVITAÇÃO QUÂNTICA DA TGL — a árvore, lida do kernel (v415)".encode("utf-8"))
assert b"o veredito dos quatro degraus" in cand and "Nesta versão o gate alcançou o degrau da prova final".encode("utf-8") in cand
if "--executar" not in sys.argv:
    print("ENSAIO: nada gravado. Com --executar: backup de bytes ao lado e troca pelos bytes da candidata.")
    sys.exit(0)
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
bak = DEST + ".bak_" + stamp
assert not os.path.exists(bak)
with open(bak, "wb") as fh:
    fh.write(old)
assert rd(bak) == old
with open(DEST + ".tmp", "wb") as fh:
    fh.write(cand)
assert os.path.getsize(DEST + ".tmp") == len(cand) and sha(rd(DEST + ".tmp")) == sha(cand)
os.replace(DEST + ".tmp", DEST)
assert sha(rd(DEST)) == sha(cand)
print("INSTALADA: %s | %d B | sha256 %s | backup %s" % (DEST, len(cand), sha(cand), os.path.basename(bak)))

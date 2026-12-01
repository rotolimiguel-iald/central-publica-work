# -*- coding: utf-8 -*-
"""bn_resolvido_v416.py -- whether the B(n) link of v416 is closed, read with the custody's OWN function (G1: fatos.recibos_bn_resolvidos,
imported read-only, never edited), so the chain after the run and the custody count the same receipts the same way: one receipt per role
(application, stop, restart), found by file name under bancada_B3*, outside rehearsals and batteries. Exit 0 when the three roles are
resolved; 1 otherwise, with the problems printed. usage: python -B -X utf8 bn_resolvido_v416.py"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import fatos as FG  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

res, problemas = FG.recibos_bn_resolvidos(Caminhos({}), "v416")
for papel in ("aplicacao", "parada", "religamento"):
    x = res.get(papel)
    print("B(n) %-11s %s" % (papel, ("%s (sha16 %s)" % (x["rel"], x["sha16"])) if x else "-"))
for p in problemas:
    print("PROBLEMA:", p)
sys.exit(0 if (not problemas and len(res) == 3) else 1)

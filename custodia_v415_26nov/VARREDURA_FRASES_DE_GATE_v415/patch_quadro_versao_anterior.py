# -*- coding: utf-8 -*-
"""tools\\estado_do_organismo.py (o quadro do organismo), achado do C19 da v415 (26/11/2026 ~17h40): o item «backup da versão anterior fora do repo»
procurava um_v<N-1>_*, mas a versão anterior no espelho nem sempre é N-1: a v414 não teve custódia, e antes da v415 o espelho estava na v413 (o
backup um_v413_c2e67bf2657a063e existe, feito no E01). Conserto ao lado: a anterior sai dos FATOS_CUSTODIA do cofre da versão (o campo
"anterior", pinado pelo CUSTODY_MANIFEST); sem eles, N-1, como antes. A linha velha fica como comentário. Backup de bytes; EOL preservado;
ast.parse antes de gravar. Só grava com --aplicar."""
import ast
import hashlib
import os
import sys
import time

P = r"C:\IALD\Central de Patentes\tools\estado_do_organismo.py"
b = open(P, "rb").read()
NL = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8")
velha = ('    bks = sorted(BK.glob("um_v%d_*" % (N - 1)))' + NL +
         '    item("Espelho", "backup da versão anterior fora do repo (um_v%d_*)" % (N - 1), "existe", bool(bks), bool(bks))' + NL)
assert s.count(velha) == 1, s.count(velha)
nova = ('    # AO LADO (26/11/2026, claude-site-custodia; o C19 da v415): a versão anterior no espelho nem sempre é N-1 (a v414 não teve custódia; antes' + NL +
        '    # da v415 o espelho estava na v413). Lê-se a anterior dos FATOS_CUSTODIA do cofre da versão; sem eles, N-1, como antes. Eram:' + NL +
        '    #     bks = sorted(BK.glob("um_v%d_*" % (N - 1)))' + NL +
        '    #     item("Espelho", "backup da versão anterior fora do repo (um_v%d_*)" % (N - 1), "existe", bool(bks), bool(bks))' + NL +
        '    try:' + NL +
        '        _ant = json.loads((CEN / "vault" / "originals_copy" / ("um_unificado_%s" % V) / "FATOS_CUSTODIA.json").read_text(encoding="utf-8")).get("anterior") or ("v%d" % (N - 1))' + NL +
        '    except Exception:  # noqa: BLE001' + NL +
        '        _ant = "v%d" % (N - 1)' + NL +
        '    bks = sorted(BK.glob("um_%s_*" % _ant))' + NL +
        '    item("Espelho", "backup da versão anterior fora do repo (um_%s_*)" % _ant, "existe", bool(bks), bool(bks))' + NL)
s2 = s.replace(velha, nova, 1)
ast.parse(s2)
nb = s2.encode("utf-8")
print("estado_do_organismo:", len(b), "->", len(nb), "B | sha16", hashlib.sha256(b).hexdigest()[:16], "->", hashlib.sha256(nb).hexdigest()[:16], "| EOL", repr(NL))
if "--aplicar" not in sys.argv:
    print("MODO SECO")
    sys.exit(0)
bk = P + ".bak_v415_c19_versao_anterior_" + time.strftime("%Y%m%d_%H%M%S")
assert not os.path.exists(bk)
open(bk, "wb").write(b)
open(P + ".tmp", "wb").write(nb)
assert open(P + ".tmp", "rb").read() == nb
os.replace(P + ".tmp", P)
print("gravado; backup", os.path.basename(bk))

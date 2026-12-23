# -*- coding: utf-8 -*-
"""ver_restantes_v419.py -- (gerencia c1) READ-ONLY. For the modules named on the command line, prints, per namespace, how many declarations
are identical to the sealed one (by the key of receita_colisoes_v419), how many differ from it, and how many have no sealed counterpart,
with the names that differ; and which modules import them.
usage: python -B -I -X utf8 ver_restantes_v419.py Existencia418/Pr/AuditPaid Escolha418/Relay ..."""
import io
import contextlib
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
sys.argv, args = sys.argv[:1], sys.argv[1:]
with contextlib.redirect_stdout(io.TextIOWrapper(io.BytesIO(), encoding="utf-8")):
    import comparar_retratos_v419 as C   # noqa: E402
    import receita_colisoes_v419 as R   # noqa: E402,F401  (its main() runs; output discarded)
sel = {nm: (mod, R.chave(t)) for nm, (mod, t) in C.txt_selado.items()}
for m in args:
    rel = "TGLExt/" + m + ".lean"
    bl = {nm: R.chave(t) for nm, t in C.blocos(C.fonte[rel].read_text(encoding="utf-8")).items()}
    por = defaultdict(Counter)
    difs = defaultdict(list)
    for nm, k in bl.items():
        ns = nm.rsplit(".", 1)[0] if "." in nm else "(raiz)"
        if nm not in sel:
            por[ns]["sem_selado"] += 1
        elif sel[nm][1] == k:
            por[ns]["igual"] += 1
        else:
            por[ns]["difere"] += 1
            difs[ns].append(nm.rsplit(".", 1)[-1])
    imp = [o[7:-5] for o, i in C.LEV["modulos"].items() if rel in i["deps"]]
    print("\n== %s (%d nomes) importado por %s" % (m, len(bl), imp))
    for ns in sorted(por):
        print("   %-50s %s %s" % (ns, dict(por[ns]), ("difere: " + ", ".join(difs[ns][:8])) if difs[ns] else ""))

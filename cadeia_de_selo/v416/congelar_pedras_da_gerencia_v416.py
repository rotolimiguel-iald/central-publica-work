# -*- coding: utf-8 -*-
"""congelar_pedras_da_gerencia_v416.py -- the stones composed by the manager for the v416 (compositions by citation, typed at the
author's request) enter the chain: each source of candidata_composicao\\ whose compilation receipt beside it says «only the three
axioms» is copied by bytes to fontes_da_gerencia\\ and pinned in the manifest of the frozen sources (keys da_gerencia and
arquivos_da_gerencia). Refuses to overwrite a frozen source whose bytes differ. Byte backup of the manifest.
usage: python -X utf8 -B congelar_pedras_da_gerencia_v416.py <Name> [<Name> ...]"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "candidata_composicao")
FG = os.path.join(HERE, "fontes_da_gerencia")
MP = os.path.join(HERE, "fontes_congeladas", "MANIFESTO_FONTES_CONGELADAS_v416.json")
os.makedirs(FG, exist_ok=True)
sha = lambda b: hashlib.sha256(b).hexdigest()
raw = open(MP, "rb").read()
man = json.loads(raw)
ger = list(man.get("da_gerencia") or [])
arq = {a["arquivo"]: a for a in (man.get("arquivos_da_gerencia") or [])}
for n in sys.argv[1:]:
    b = open(os.path.join(SRC, n + ".lean"), "rb").read()
    rec = re.sub(r"\s+", " ", open(os.path.join(SRC, n + "_compilacao.txt"), encoding="utf-8", errors="replace").read()).strip()
    assert re.fullmatch(r"'TGLExt\.%s\.[A-Za-z_0-9]+' depends on axioms: \[propext, Classical\.choice, Quot\.sound\]" % re.escape(n), rec), (n, rec[:200])
    assert os.path.getmtime(os.path.join(SRC, n + "_compilacao.txt")) >= os.path.getmtime(os.path.join(SRC, n + ".lean")), "the receipt is older than the source"
    assert not re.search(r"\b(sorry|admit|native_decide|unsafe)\b|^axiom\b", b.decode("utf-8"), re.M), n
    dst = os.path.join(FG, n + ".lean")
    if os.path.isfile(dst) and sha(open(dst, "rb").read()) != sha(b):
        raise SystemExit("a fonte congelada de %s difere da de agora: decidir antes de trocar" % n)
    if not os.path.isfile(dst):
        open(dst, "wb").write(b)
    if n not in ger:
        ger.append(n)
    arq[n + ".lean"] = {"arquivo": n + ".lean", "bytes": len(b), "sha256": sha(b), "recibo_da_compilacao": rec}
    print("%-44s %6d B  sha16 %s" % (n, len(b), sha(b)[:16]))
man["da_gerencia"] = ger
man["arquivos_da_gerencia"] = [arq[k] for k in sorted(arq)]
out = (json.dumps(man, ensure_ascii=False, indent=1)).encode("utf-8")
if out != raw:
    open("%s.bak_%s" % (MP, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb").write(raw)
    open(MP + ".tmp", "wb").write(out)
    assert os.path.getsize(MP + ".tmp") == len(out)
    os.replace(MP + ".tmp", MP)
print("manifesto: da_gerencia =", ger)

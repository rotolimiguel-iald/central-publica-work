# -*- coding: utf-8 -*-
"""guarda_privada_v414.py -- the house guard over what v414 would add to publication (mold: v413\\guarda_privada_v413.py, stage pre).

The counting function and the markers are the house's (tools\\custodia_g1\\espelho_pares). No marker is printed or written:
only counts. An item is barred when it has more hits than what is already published. No exemption is used.
Also the history guard of the generator over the texts that are new.
"""
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
CEN = Path(r"C:\IALD\Central de Patentes")
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import espelho_pares as EP  # noqa: E402

V = Path(__file__).resolve().parent
PUB = Path(r"C:\IALD\Artigo\the_boundary\Um (absoluto) — Grande Atrator")
MAN = json.loads((V / "CANDIDATO_v414.json").read_text(encoding="utf-8"))
CAND = Path(MAN["candidato"])
assert hashlib.sha256(CAND.read_bytes()).hexdigest() == MAN["sha256"], "the candidate is not the manifest's"
priv = EP.carregar_marcadores_privados()
assert priv and EP.GUARDA, "guard without markers"
stones = sorted((V / "insumos" / "pedras_limpas" / "TGLExt").glob("*.lean"))
assert len(stones) == 9
page = [V / "o_que_fica_claro_v414" / n for n in ("O_QUE_FICA_CLARO_v414_R4.md", "O_QUE_FICA_CLARO_v414_R4_en.md")]
edit = V / "insumos" / "kernel_edits" / "PonteCookLevin.lean"
runtime = [V / "insumos" / "runtime" / "runtime_v414_R3.py"]
pairs = [("um.py", CAND, PUB / "um.py")] + [(p.name, p, None) for p in stones + [edit] + page + runtime]
rows = []
for name, src, dst in pairs:
    new = EP.guarda_conta(src, priv, ())
    assert new is not None, ("unreadable", name)
    old = 0
    if dst is not None:
        assert dst.is_file(), ("published baseline absent", name)
        old = EP.guarda_conta(dst, priv, ())
        assert old is not None, ("unreadable baseline", name)
    rows.append({"nome": name, "sha256": hashlib.sha256(Path(src).read_bytes()).hexdigest(), "ocorrencias": new,
                 "ja_publicadas": old, "barrado": bool(new > old)})
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d", re.I)
history = [p.name for p in stones + page + runtime if HISTORY.search(p.read_text(encoding="utf-8"))]
rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "candidato_sha256": MAN["sha256"], "fase": "pre",
       "n_marcadores_privados": len(priv), "n_termos_da_casa": len(EP.GUARDA), "artefatos": rows,
       "barrados": [r["nome"] for r in rows if r["barrado"]], "conversa_em_texto_novo": history}
rec["limpo"] = not rec["barrados"] and not history
out = V / ("GUARDA_PRIVADA_v414_pre_%s.json" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
tmp = out.with_name(out.name + ".tmp")
tmp.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
os.replace(tmp, out)
for r in rows:
    print("%-48s %5d publicadas=%5d %s" % (r["nome"], r["ocorrencias"], r["ja_publicadas"], "BARRADO" if r["barrado"] else "ok"))
print("conversa em texto novo:", history, "| limpo:", rec["limpo"])
print(out)

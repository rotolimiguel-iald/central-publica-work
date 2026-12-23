# -*- coding: utf-8 -*-
"""isencao_termo_privado_v419.py -- (gerencia c1) the exempt-names decision of the v419 for the private guard, written WITH the candidate,
before the run (lesson of the v418: the root of the kernel lists the imports, so it changes with every version; the v416 and the v417 had the
decision recorded before the run, the v418 did not, and the post guard stopped the chain at 05h38 of 17/12).

The decision is the v418 one carried over by the same rite: the SAME list of exact names, nothing added, under the SAME words of the operator
(the file named in «ordem», checked by its sha256), in the manager's own name, revocable by him. It NEVER prints a name nor any field that
could carry one: only keys, counts, lengths and hashes.

usage: python -I -B -X utf8 isencao_termo_privado_v419.py --ver        (read-only: the structure of the v418 decision)
       python -I -B -X utf8 isencao_termo_privado_v419.py --gravar     (writes decisoes\\TERMO_PRIVADO_ISENTO_v419.json; refuses to overwrite a different one)"""
import datetime
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
CEN = r"C:\IALD\Central de Patentes"
DEC = os.path.join(CEN, "work", "custodia_G1", "decisoes")
SRC = os.path.join(DEC, "TERMO_PRIVADO_ISENTO_v418.json")
DST = os.path.join(DEC, "TERMO_PRIVADO_ISENTO_v419.json")
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()

raw = rd(SRC)
d = json.loads(raw)
assert d.get("versao") == "v418", "the source is not the v418 decision"
vb = str(d.get("ordem", ""))
vb = vb if os.path.isabs(vb) else os.path.join(CEN, vb)
assert os.path.isfile(vb) and sha(rd(vb)) == d.get("ordem_sha256"), "the operator's words named by the v418 decision do not check by sha256"
nomes = d.get("nomes_exatos") or []
assert nomes and all(isinstance(s, str) and len(s) >= 12 for s in nomes), "exempt names empty or short"
shape = {k: ("lista de %d" % len(v) if isinstance(v, list) else "dict de %d" % len(v) if isinstance(v, dict) else "%s de %d" % (type(v).__name__, len(str(v))))
         for k, v in d.items()}
print("v418:", sha(raw)[:16], "| campos:", json.dumps(shape, ensure_ascii=False))
print("ordem confere por sha256:", d["ordem_sha256"][:16], "| nomes:", len(nomes), "| sha da lista:", sha(json.dumps(nomes, ensure_ascii=False).encode("utf-8"))[:16])
if "--gravar" not in sys.argv:
    raise SystemExit(0)

new = {"schema": d.get("schema"), "versao": "v419", "ordem": d["ordem"], "ordem_sha256": d["ordem_sha256"],
       "marcadores": d.get("marcadores"), "nomes_exatos": list(nomes), "alcance": d.get("alcance"),
       "quando": datetime.datetime.now().isoformat(timespec="seconds"),
       "quem": "gerencia c1 (claude-c1), em nome proprio; revogavel pelo operador",
       "derivado_de": {"arquivo": os.path.basename(SRC), "sha256": sha(raw)},
       "rito": ("a mesma lista da v418, sem acrescimo, sob as mesmas palavras do operador (conferidas por sha256), gravada com o candidato da v419 e "
                "antes da rodada, porque a raiz do kernel lista os imports e muda a cada versao (licao da v418: sem a decisao gravada antes, a guarda "
                "pos parou a cadeia antes da instalacao)")}
b = (json.dumps(new, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if os.path.exists(DST):
    old = json.loads(rd(DST))
    same = {k: old.get(k) for k in ("versao", "ordem", "ordem_sha256", "nomes_exatos")} == {k: new[k] for k in ("versao", "ordem", "ordem_sha256", "nomes_exatos")}
    assert same, "a different v419 decision already exists: read it before going on"
    print("ja gravada, igual na lista e na ordem:", sha(rd(DST))[:16])
    raise SystemExit(0)
with open(DST + ".tmp", "wb") as f:
    f.write(b)
assert os.path.getsize(DST + ".tmp") == len(b)
os.replace(DST + ".tmp", DST)
chk = json.loads(rd(DST))
assert chk["nomes_exatos"] == nomes and chk["versao"] == "v419"
print("gravada:", DST, len(b), "B", sha(b)[:16], "| nomes:", len(nomes))

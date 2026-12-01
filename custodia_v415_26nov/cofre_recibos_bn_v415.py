# -*- coding: utf-8 -*-
"""Os recibos do B(n) da v415 (B21 -> B22) no cofre, AO LADO do um_unificado_v415 (que não se toca: o cofre não se sobrescreve), em pasta nova
vault\\originals_copy\\recibos_bancada_v415\\, a pedido da gerência c1 (HANDOFF_v415_ADENDO_01_BN_B22.md, item 3): os três recibos e o pino
conjunto com os bytes e o sha256 do adendo, o próprio adendo e um MANIFESTO (sha256 de cada um, a origem, o commit do espelho que os publicou).
Nunca sobrescreve; temporário -> conferir -> substituir. claude-site-custodia, 26/11/2026."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
CAD = CEN / "work" / "cadeia_de_selo" / "v415"
AD = CAD / "HANDOFF_v415_ADENDO_01_BN_B22.md"
DEST = CEN / "vault" / "originals_copy" / "recibos_bancada_v415"
TB = Path(r"C:\IALD\Artigo\the_boundary")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def gravar_novo(p, b):
    if p.exists():
        if p.read_bytes() != b:
            sys.exit("PARAR: já existe com bytes diferentes: %s" % p)
        return "já estava, idêntico"
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    if tmp.read_bytes() != b:
        sys.exit("PARAR: o temporário não confere: %s" % tmp)
    tmp.replace(p)
    return "gravado"


ab = AD.read_bytes()
if not sha(ab).startswith("79a645a7bec3ce92"):
    sys.exit("PARAR: o adendo não é o da gerência")
linhas = re.findall(r"^\|\s*(aplicação|parada|religamento|pino conjunto)\s*\|\s*`([^`]+)`\s*\|\s*`([0-9a-f]{64})`\s*\|", ab.decode("utf-8"), re.M)
assert [x[0] for x in linhas] == ["aplicação", "parada", "religamento", "pino conjunto"], linhas
commit = subprocess.run(["git", "-C", str(TB), "log", "-1", "--format=%H", "--", "Um (absoluto) \u2014 Grande Atrator/recibos_bancada_v415"],
                        capture_output=True).stdout.decode().strip()
assert re.fullmatch(r"[0-9a-f]{40}", commit), commit
DEST.mkdir(parents=True, exist_ok=True)
arquivos = []
for papel, rel, pino in linhas:
    src = CAD / rel.replace("\\", "/")
    b = src.read_bytes()
    if sha(b) != pino:
        sys.exit("PARAR: %s sem o sha256 do adendo" % src)
    print(papel, src.name, gravar_novo(DEST / src.name, b))
    arquivos.append({"papel": papel, "arquivo": src.name, "bytes": len(b), "sha256": pino,
                     "origem": "work\\cadeia_de_selo\\v415\\" + rel})
print("adendo", AD.name, gravar_novo(DEST / AD.name, ab))
arquivos.append({"papel": "adendo do handoff (gerência c1)", "arquivo": AD.name, "bytes": len(ab), "sha256": sha(ab),
                 "origem": "work\\cadeia_de_selo\\v415\\" + AD.name})
man = {"schema": "iald.custodia.recibos_bancada_ao_lado/v1", "versao": "v415", "quando": "2026-11-26", "por": "claude-site-custodia",
       "o_que": ("os recibos do B(n) da Bancada da v415 (B21-v413-GPU3 -> B22-v415-20261126-R1), que rodou depois do C3 desta custódia; ficam AO "
                 "LADO do cofre um_unificado_v415, que não se sobrescreve (a cadeia_de_selo_v415 do cofre é a de antes do B(n))"),
       "pedido": "HANDOFF_v415_ADENDO_01_BN_B22.md, item 3 (gerência c1)",
       "espelho": {"commit": commit, "pasta": "Um (absoluto) \u2014 Grande Atrator/recibos_bancada_v415/"},
       "arquivos": arquivos,
       "le_se": "o B(n) confere identidade; não decide nada da teoria, do selo nem do gate. Validade, não creditação."}
mb = (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
print("manifesto", gravar_novo(DEST / "MANIFESTO_RECIBOS_BANCADA_v415.json", mb), len(mb), "B sha16", sha(mb)[:16])

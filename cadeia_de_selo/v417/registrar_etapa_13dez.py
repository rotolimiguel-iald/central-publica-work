# -*- coding: utf-8 -*-
"""registrar_etapa_13dez.py -- (gerencia c1) records a stage of 13/12/2026 of the v417: (1) memory topic v417-preparacao-01dez.md, AO LADO,
with backup of BYTES and writing by temporary; (2) Mapa de Rotas: ANOTACAO on the v417 route; (3) ACOM transition. The text of the stage
comes from a JSON file (argument) with the keys: marca, titulo_memoria, bloco_memoria, mapa (dict), acom_id, acom_texto, artefatos (list of
paths). Hashes are read from the files here, never typed. usage: python -B -X utf8 registrar_etapa_13dez.py <etapa.json>"""
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
V = Path(__file__).resolve().parent
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
REF = r"C:\IALD\Central de Patentes\work\cinco_sigma_fora_da_cosmologia_27out\SESSION_REFERENCE_c1_27e28out.json"
ROTA = "um_py.v417.a_meta_de_fechar_p_igual_np_e_o_selo_de_versao_intermediaria"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()   # noqa: E731
E = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
ARTS = [Path(a) for a in E["artefatos"]]
for a in ARTS:
    assert a.is_file(), a
STAMP = time.strftime("%Y%m%d_%H%M%S")
S16 = {a.name: sha(a)[:16] for a in ARTS}
def fmt(s):
    """Only the markers {<file name with non-word characters as _>} are filled; any other brace of the text stays as it is."""
    for k, v in S16.items():
        s = s.replace("{" + re.sub(r"\W", "_", k) + "}", v)
    assert not re.search(r"\{[A-Za-z0-9_]+_(?:json|md|txt|lean)\}", s), re.findall(r"\{[A-Za-z0-9_]+_(?:json|md|txt|lean)\}", s)
    return s

# (1) the memory topic
p = MEM / "v417-preparacao-01dez.md"
raw = p.read_bytes()
marca = "<!-- %s -->" % E["marca"]
if marca.encode("utf-8") in raw:
    print("(1) JA ESTA:", p.name)
else:
    nl = "\r\n" if raw.count(b"\r\n") > raw.count(b"\n") // 2 else "\n"
    bloco = "## %s\n%s\n%s" % (E["titulo_memoria"], marca, fmt(E["bloco_memoria"]))
    novo = raw.rstrip(b"\r\n") + (nl * 2).encode() + bloco.replace("\n", nl).encode("utf-8") + nl.encode()
    assert len(novo) > len(raw)
    p.with_name(p.name + ".bak_" + STAMP + "_c1").write_bytes(raw)
    tmp = p.with_name(p.name + ".tmp_c1")
    tmp.write_bytes(novo)
    assert tmp.read_bytes() == novo
    tmp.replace(p)
    print("(1) %s: %d -> %d B" % (p.name, len(raw), len(novo)))

# (2) the Mapa
an = dict(E["mapa"], tipo="ANOTACAO", rota_id=ROTA, dominio="UM_PY", artefatos=[str(a) for a in ARTS])
for k in ("resultado", "nota", "proximo_passo", "defeito", "nao_refazer"):
    if k in an:
        an[k] = fmt(an[k])
pj = V / ("mapa_anotacao_%s.json" % E["marca"])
pj.write_text(json.dumps(an, ensure_ascii=False, indent=1), encoding="utf-8")
r = subprocess.run([PY, "-B", "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(pj), "--quem", "gerencia-c1 (claude-code, sessao 6da8f00d)"],
                   capture_output=True, stdin=subprocess.DEVNULL, timeout=300)
out = r.stdout.decode("utf-8", "replace")
assert r.returncode == 0, (out[:600], r.stderr.decode("utf-8", "replace")[-400:])
m = re.search(r'"seq":\s*(\d+)', out)
print("(2) Mapa seq", m.group(1) if m else "?")


# (3) ACOM
def acom(req):
    rr = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    return rr.stdout


def acha(x, k):
    if isinstance(x, dict):
        for kk, vv in x.items():
            if kk == k:
                return vv
            y = acha(vv, k)
            if y is not None:
                return y
    elif isinstance(x, list):
        for vv in x:
            y = acha(vv, k)
            if y is not None:
                return y
    return None


rev = acha(json.loads(acom({"operation": "project", "reference": REF}).decode("utf-8")), "revision")
t = acom({"operation": "transition", "reference": REF, "actor": {"id": "claude-c1", "kind": "agent"}, "expected_revision": rev, "event_id": E["acom_id"],
          "changes": {"records": [{"id": E["acom_id"], "kind": "fact", "statute": "REAL", "text": fmt(E["acom_texto"]),
                                   "sources": [{"kind": "artifact", "ref": "%s#sha256:%s" % (a, sha(a))} for a in ARTS]}]}}).decode("utf-8", "replace")
print("(3) ACOM rev %s | ok %s" % (rev, '"ok": true' in t))
assert '"ok": true' in t, t[:500]

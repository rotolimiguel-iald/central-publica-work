# -*- coding: utf-8 -*-
"""pacote_revisao_v415.py -- freezes the review package of the v415 launch: revisao\\<REV>\\MANIFESTO_<REV>.json pins, by sha256,
the candidate, the sealed v413 seal (the base the launcher's TeX probe reads), the launch chain (CANDIDATO_v415.json,
MANIFESTO_DADO_DA_RODADA_v415.json, rodada_v415.py, conferir_pos_rodada_v415.py), the page (both languages) and every
supporting file of the chain (generators, receipts, flags, clean stones, probes, tests, rehearsal). Never overwrites.
usage: python -X utf8 pacote_revisao_v415.py <REV>"""
import datetime
import glob
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
REV = sys.argv[1]
assert REV.replace("_", "").isalnum()
D = os.path.join(HERE, "revisao", REV)
MP = os.path.join(D, "MANIFESTO_%s.json" % REV)
assert not os.path.exists(MP), "a frozen manifest is never overwritten"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
man = json.load(open(os.path.join(HERE, "CANDIDATO_v415.json"), encoding="utf-8"))
assert sha(man["candidato"]) == man["sha256"], "the candidate on disk is not the one of CANDIDATO_v415.json"
seal = os.path.join(NOS, "um_absoluto_selo.json")
assert json.load(open(seal, encoding="utf-8"))["um_version"] == "v413"
CHAIN = ["CANDIDATO_v415.json", "MANIFESTO_DADO_DA_RODADA_v415.json", "rodada_v415.py", "conferir_pos_rodada_v415.py"]
PAGE = ["o_que_fica_claro_v415\\O_QUE_FICA_CLARO_v415.md", "o_que_fica_claro_v415\\O_QUE_FICA_CLARO_v415_en.md"]
files = {}
for rel in CHAIN + PAGE:
    files[rel] = sha(os.path.join(HERE, *rel.split("\\")))
pats = ["*.py", "PEDRAS_v415.json", "PREPARO_DA_PASTA_v415_*.json", "ENSAIO_A_SECO_v415_*.json", "kernel\\*.json", "kernel\\*.py",
        "pedras_limpas\\TGLExt\\*.lean", "sondas\\*", "oficina_compilada\\*.json", "testes_lancador_v415\\*.py", "testes_lancador_v415\\SAIDA_*.txt",
        "o_que_fica_claro_v415\\*.md"]
for pat in pats:
    for p in glob.glob(os.path.join(HERE, pat)):
        if os.path.isfile(p):
            rel = os.path.relpath(p, HERE)
            files.setdefault(rel, sha(p))
rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "candidato": man["candidato"], "candidato_sha256": man["sha256"],
       "selo_v413": seal, "selo_v413_sha256": sha(seal), "arquivos": dict(sorted(files.items()))}
os.makedirs(D, exist_ok=True)
open(MP + ".tmp", "w", encoding="utf-8", newline="\n").write(json.dumps(rec, ensure_ascii=False, indent=1))
os.replace(MP + ".tmp", MP)
print("MANIFESTO", MP, sha(MP)[:16], len(files), "arquivos; candidato", man["sha256"][:16])

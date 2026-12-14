# -*- coding: utf-8 -*-
"""pacote_revisao_v417.py -- freezes the review package of the v417 launch (the complete run, the one that seals):
revisao\\<REV>\\MANIFESTO_<REV>.json pins, by sha256, the candidate, the sealed v416 seal (the base the launcher's TeX probe reads), the
launch chain (CANDIDATO_v417.json, MANIFESTO_DADO_DA_RODADA_v417.json, rodada_completa_v417.py, conferir_pos_rodada_v417.py), the page
(both languages) and the supporting files of the chain (tools, receipts, flags, the sources of the house, the benches, the rehearsals).
Modelled on v416\\pacote_revisao_v416.py. Refuses when the newest receipt of the rehearsal run of THIS candidate does not say TUDO_BATE.
Never overwrites.
usage: python -I -B -X utf8 pacote_revisao_v417.py <REV>"""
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
js = lambda p: json.load(open(p, encoding="utf-8"))
man = js(os.path.join(HERE, "CANDIDATO_v417.json"))
assert sha(man["candidato"]) == man["sha256"], "the candidate on disk is not the one of CANDIDATO_v417.json"
seal = os.path.join(NOS, "um_absoluto_selo.json")
assert js(seal)["um_version"] == "v416"
# the rehearsal run of this candidate, and its checker receipt written after it
rod = [p for p in glob.glob(os.path.join(HERE, "RODADA_ENSAIO_v417_*.json")) if js(p).get("candidato_sha256") == man["sha256"] and js(p).get("rc_final_do_lancador") == 0]
assert rod, "there is no rehearsal run of this candidate that ended with code 0"
rod_p = max(rod, key=os.path.getmtime)
cf_p = sorted(glob.glob(os.path.join(HERE, "CONFERENCIA_POS_RODADA_ENSAIO_v417_*.json")))[-1]
CF = js(cf_p)
assert CF["veredito"] == "TUDO_BATE" and CF["n_ok"] == CF["n"] and os.path.getmtime(cf_p) >= os.path.getmtime(rod_p), "the newest checker receipt of the rehearsal does not say TUDO_BATE for this run"
CHAIN = ["CANDIDATO_v417.json", "MANIFESTO_DADO_DA_RODADA_v417.json", "rodada_completa_v417.py", "conferir_pos_rodada_v417.py"]
PAGE = ["o_que_fica_claro_v417\\O_QUE_FICA_CLARO_v417.md", "o_que_fica_claro_v417\\O_QUE_FICA_CLARO_v417_en.md"]
files = {}
for rel in CHAIN + PAGE:
    files[rel] = sha(os.path.join(HERE, *rel.split("\\")))
assert [files[p] for p in PAGE] == [man["paginas"]["pt"], man["paginas"]["en"]], "the pages on disk are not the ones the candidate pinned"
pats = ["*.py", "PEDRAS_v417.json", "PEDRAS_RAMO_v417.json", "PEDRAS_C1_v417.json", "MANIFESTO_RAMO_v417.json", "PREPARO_DA_PASTA_v417_*.json",
        "PREPARO_DA_PASTA_ENSAIO_v417_*.json", "ENSAIO_A_SECO_v417_*.json", "kernel\\*.json", "kernel\\*.py", "candidatas_c1\\*.lean",
        "o_que_fica_claro_v417\\*.md", "NADA_SE_PERDEU_v417.json", "GUARDA_PRIVADA_v417_pre.json", "RODADA_ENSAIO_v417_*.json",
        "CONFERENCIA_POS_RODADA_ENSAIO_v417_*.json", "RODADA_v417_DIFERENCAS.json", "MANIFESTO_DADO_DA_RODADA_ENSAIO_v417.json",
        "ANCORAS_DA_CLAUSULA_INTEGRAL_v417.json", "ESQUELETO_TROCAS_v417.json", "TEXTO_DO_REGISTRO_v417.json", "bancadas\\*.json", "bancadas\\*.py"]
for pat in pats:
    for p in glob.glob(os.path.join(HERE, pat)):
        if os.path.isfile(p):
            files.setdefault(os.path.relpath(p, HERE), sha(p))
rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "candidato": man["candidato"], "candidato_sha256": man["sha256"],
       "selo_v416": seal, "selo_v416_sha256": sha(seal), "rodada_de_ensaio": os.path.basename(rod_p), "conferencia_do_ensaio": os.path.basename(cf_p),
       "arquivos": dict(sorted(files.items()))}
os.makedirs(D, exist_ok=True)
with open(MP + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(json.dumps(rec, ensure_ascii=False, indent=1))
os.replace(MP + ".tmp", MP)
print("MANIFESTO", MP, sha(MP)[:16], len(files), "arquivos; candidato", man["sha256"][:16])

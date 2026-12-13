# -*- coding: utf-8 -*-
"""registrar_palavra_do_lancamento_v417.py -- the receipt of the author's word for the run that seals the v417: his words by bytes (a file
under work\\cunhagens_13out, never retyped here), pinned to the candidate of CANDIDATO_v417.json and to the pages it pins. The composer
of the handoff reads this receipt. It decides nothing by itself and launches nothing.
usage: python -I -B -X utf8 registrar_palavra_do_lancamento_v417.py <file with the author's words, by bytes>"""
import datetime
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CUN = r"C:\IALD\Central de Patentes\work\cunhagens_13out"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
fala = os.path.abspath(sys.argv[1])
assert os.path.isfile(fala) and os.path.normcase(os.path.dirname(fala)) == os.path.normcase(CUN) and os.path.basename(fala).startswith("OPERADOR_"), \
    "the author's words must be a file by bytes under work\\cunhagens_13out"
can = json.load(open(os.path.join(HERE, "CANDIDATO_v417.json"), encoding="utf-8"))
assert sha(can["candidato"]) == can["sha256"], "the candidate on disk is not the one of CANDIDATO_v417.json"
rec = {"contrato": "RECIBO_PALAVRA_DO_LANCAMENTO_v417_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "decisao": "LANCAR",
       "fala": fala, "fala_sha256": sha(fala), "fala_bytes": os.path.getsize(fala), "candidato_sha256": can["sha256"],
       "paginas": can["paginas"], "paginas_p_igual_np": can["paginas_p_igual_np"],
       "o_que_decide": "que a rodada intermediaria da v417 (rodada_v417.py) pode comecar com este candidato e estas paginas",
       "o_que_nao_decide": "a teoria, a creditacao, nem a mudanca das checagens da custodia"}
p = os.path.join(HERE, "RECIBO_PALAVRA_DO_LANCAMENTO_v417.json")
b = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if os.path.isfile(p):
    with open("%s.bak_%s" % (p, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb") as f:
        f.write(open(p, "rb").read())
with open(p + ".tmp", "wb") as f:
    f.write(b)
assert os.path.getsize(p + ".tmp") == len(b)
os.replace(p + ".tmp", p)
print(os.path.basename(p), "| fala sha16", rec["fala_sha256"][:16], "| candidato sha16", can["sha256"][:16])

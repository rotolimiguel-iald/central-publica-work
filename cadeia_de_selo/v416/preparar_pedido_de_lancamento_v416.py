# -*- coding: utf-8 -*-
"""preparar_pedido_de_lancamento_v416.py -- builds the author's receipt (question 1 of RESPONDER_AQUI_um_py_v416.md) and the launch request, only from what
exists: the author's own bytes (exactly «1: concordo», only line ends around it) and the third party's approving parecer of a
frozen revision, or, with --ordem, the manager's own review of that revision under the author's order of 23/11/2026 (his own
bytes, whose sha256 the launcher pins). It never normalizes the author's words and never writes an approval that is not given.

usage: python -X utf8 preparar_pedido_de_lancamento_v416.py --fala <file with the author's bytes> --revisao REVnn
       [--ordem <file with the author's order of 23/11/2026, by bytes>]
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = [os.path.join(HERE, "o_que_fica_claro_v416", n) for n in ("O_QUE_FICA_CLARO_v416.md", "O_QUE_FICA_CLARO_v416_en.md")]
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()


def refuse(why):
    print("RECUSADO:", why)
    raise SystemExit(2)


ap = argparse.ArgumentParser()
ap.add_argument("--fala", required=True)
ap.add_argument("--revisao", required=True, help="the frozen revision folder name, e.g. R1")
ap.add_argument("--ordem", default=None, help="the author's order of 23/11/2026, by bytes: the review is then the manager's own")
a = ap.parse_args()
man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v416.json")))
s = sha(rd(man["candidato"]))
if s != man["sha256"]:
    refuse("the candidate on disk is not the frozen one")
fala = rd(a.fala)
if re.fullmatch(rb"1: ?concordo", fala.strip(b"\r\n")) is None:
    refuse("the author's bytes are not «1: concordo» (only line ends around them; the space after «1:» is optional); nothing is written")
mp = os.path.join(HERE, "revisao", a.revisao, "MANIFESTO_%s.json" % a.revisao)
if a.ordem:      # the manager's own review, only with the very bytes the launcher pins
    pin = re.search(r'^AUTHOR_ORDER_SHA256 = "([0-9a-f]{64})"$', rd(os.path.join(HERE, "rodada_v416.py")).decode("utf-8"), re.M)
    if not pin or sha(rd(a.ordem)) != pin.group(1):
        refuse("the bytes given as the author's order are not the ones the launcher pins; nothing is written")
    pp = os.path.join(HERE, "revisao_gerencia", "REVISAO_DA_GERENCIA_%s.md" % a.revisao)
    verdicts = ("VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR",)
else:
    pp = os.path.join(HERE, "revisao", "PARECER_CODEX_%s.md" % a.revisao)   # the name the launcher reads (not used before the run)
    verdicts = ("VEREDITO: APROVADO", "VEREDITO: APROVADO_COM_RESSALVAS")
mb, pb = rd(mp), rd(pp)
m = json.loads(mb.decode("utf-8"))
lines = pb.decode("utf-8", "replace").splitlines()[:2]
if not (len(lines) == 2 and lines[0].strip() in verdicts
        and lines[1].strip() == "CANDIDATO: %s" % s and m.get("candidato_sha256") == s and os.path.getmtime(pp) > os.path.getmtime(mp)):
    refuse("the review of %s is not an approving one of this candidate, written after the frozen manifest" % a.revisao)
page_sha = [sha(rd(p)) for p in PAGE]
if [m["arquivos"].get("o_que_fica_claro_v416\\" + os.path.basename(p)) for p in PAGE] != page_sha:
    refuse("the page on disk is not the page frozen in %s" % a.revisao)
now = datetime.datetime.now().isoformat(timespec="seconds")
rec_p = os.path.join(HERE, "RECIBO_PALAVRA_PERGUNTA_1_v416.json")
rev_p = os.path.join(HERE, "REVISAO_APROVADA_v416.json")
if os.path.exists(rec_p) or os.path.exists(rev_p):
    refuse("a receipt or a launch request already exists; it is never overwritten")
receipt = {"quando": now, "pergunta": 1, "decisao": "CONCORDA", "candidato_sha256": s, "pagina_sha256": page_sha,
           "fala": os.path.abspath(a.fala), "fala_sha256": sha(fala)}
with open(rec_p, "w", encoding="utf-8") as f:
    json.dump(receipt, f, ensure_ascii=False, indent=1)
request = {"quando": now, "aprovado": True, "candidato_sha256": s,
           "manifesto_rev": mp, "manifesto_rev_sha256": sha(mb), "parecer": pp, "parecer_sha256": sha(pb),
           "palavra_do_autor": {"recibo": rec_p, "recibo_sha256": sha(rd(rec_p))}}
if a.ordem:
    request["ordem_do_autor"] = os.path.abspath(a.ordem)
with open(rev_p, "w", encoding="utf-8") as f:
    json.dump(request, f, ensure_ascii=False, indent=1)
print("recibo", sha(rd(rec_p))[:16], "| pedido", sha(rd(rev_p))[:16], "| revisao", lines[0].strip(), "|", a.revisao,
      "| por", "gerencia, por ordem do autor" if a.ordem else "terceiro")

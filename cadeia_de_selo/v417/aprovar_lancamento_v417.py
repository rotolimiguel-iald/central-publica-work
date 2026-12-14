# -*- coding: utf-8 -*-
"""aprovar_lancamento_v417.py -- writes the two files the complete launcher of the v417 asks for, from what is already on disk:
  * RECIBO_PALAVRA_DO_AUTOR_v417.json -- the receipt of the author's word, pinned to the candidate and to the page: his own bytes (a file
    under work\\cunhagens_13out, never retyped), either the fixed form «1: concordo» (pergunta 1, CONCORDA) or his order of 13/12/2026 to
    run the complete version unattended up to the handoff (no question was put: pergunta null, ORDEM_DE_RODAR_A_COMPLETA_DESASSISTIDA);
  * REVISAO_APROVADA_v417.json -- the request the launcher reads: the frozen review manifest, the manager's review of it, the author's
    order of 23/11/2026 (the manager reviews) and the receipt above, each by absolute path and sha256.
It decides nothing: the launcher checks every pin again. Refuses to overwrite a receipt of another candidate without a byte backup.
usage: python -I -B -X utf8 aprovar_lancamento_v417.py <REV> <file with the author's word, by bytes>"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CUN = os.path.join(os.path.dirname(os.path.dirname(HERE)), "cunhagens_13out")
REV, FALA = sys.argv[1], os.path.abspath(sys.argv[2])
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
js = lambda p: json.loads(rd(p))
CAN = js(os.path.join(HERE, "CANDIDATO_v417.json"))
S = CAN["sha256"]
assert sha(rd(CAN["candidato"])) == S, "the candidate on disk is not the one of CANDIDATO_v417.json"
MP = os.path.join(HERE, "revisao", REV, "MANIFESTO_%s.json" % REV)
M = js(MP)
assert M["candidato_sha256"] == S, "the frozen package is not of this candidate"
PP = os.path.join(HERE, "revisao_gerencia", "REVISAO_DA_GERENCIA_%s.md" % REV)
par = rd(PP).decode("utf-8").splitlines()[:2]
assert par == ["VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR", "CANDIDATO: %s" % S] and os.path.getmtime(PP) > os.path.getmtime(MP)
ORD = os.path.join(CUN, "OPERADOR_23nov_nao_quero_mais_o_codex_revisando_nada_vc_faz_todas_as_revisoes_ate_ficar_certo_verbatim.txt")
assert os.path.isfile(ORD) and os.path.dirname(FALA) == CUN, "the author's bytes live under work\\cunhagens_13out"
pages = [os.path.join(HERE, "o_que_fica_claro_v417", n) for n in ("O_QUE_FICA_CLARO_v417.md", "O_QUE_FICA_CLARO_v417_en.md")]
page_sha = [sha(rd(p)) for p in pages]
assert page_sha == [CAN["paginas"]["pt"], CAN["paginas"]["en"]] == [M["arquivos"]["o_que_fica_claro_v417\\" + os.path.basename(p)] for p in pages]
fala = rd(FALA)
fixa = re.fullmatch(rb"1: ?concordo", fala.strip(b"\r\n")) is not None
lan = rd(os.path.join(HERE, "rodada_completa_v417.py")).decode("utf-8")
pinada = re.search(r'^AUTHOR_LAUNCH_ORDER_SHA256 = "([0-9a-f]{64})"', lan, re.M).group(1)
assert fixa or sha(fala) == pinada, "the file is neither the fixed form nor the order the launcher pins"
now = datetime.datetime.now()
rec = {"quando": now.isoformat(timespec="seconds"), "pergunta": 1 if fixa else None,
       "decisao": "CONCORDA" if fixa else "ORDEM_DE_RODAR_A_COMPLETA_DESASSISTIDA", "candidato_sha256": S, "pagina_sha256": page_sha,
       "fala": FALA, "fala_sha256": sha(fala)}
if not fixa:
    rec["nota"] = ("a forma fixa «1: concordo» nao foi pedida: o autor deu a ordem de rodar a versao completa de forma desassistida ate' o handoff "
                   "e nao estava para ser perguntado; a pagina e' a que o candidato pina, e ele nao a leu na forma final")


def grava(nome, obj):
    p = os.path.join(HERE, nome)
    b = (json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.isfile(p):
        with open("%s.bak_%s" % (p, now.strftime("%Y%m%d_%H%M%S")), "wb") as fh:
            fh.write(rd(p))
    with open(p + ".tmp", "wb") as fh:
        fh.write(b)
    assert os.path.getsize(p + ".tmp") == len(b)
    os.replace(p + ".tmp", p)
    return p, sha(b)


rp, rsha = grava("RECIBO_PALAVRA_DO_AUTOR_v417.json", rec)
ap, asha = grava("REVISAO_APROVADA_v417.json", {
    "quando": now.isoformat(timespec="seconds"), "aprovado": True, "candidato_sha256": S, "manifesto_rev": MP, "manifesto_rev_sha256": sha(rd(MP)),
    "parecer": PP, "parecer_sha256": sha(rd(PP)), "palavra_do_autor": {"recibo": rp, "recibo_sha256": rsha}, "ordem_do_autor": ORD})
print("recibo %s %s | pedido %s %s | forma: %s" % (os.path.basename(rp), rsha[:16], os.path.basename(ap), asha[:16], rec["decisao"]))

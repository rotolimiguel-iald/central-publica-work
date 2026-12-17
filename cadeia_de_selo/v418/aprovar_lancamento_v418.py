# -*- coding: utf-8 -*-
# DERIVED by hand (sonnet) from v417\aprovar_lancamento_v417.py -- reviewed by the manager before use.
"""aprovar_lancamento_v418.py -- writes the two files the complete launcher of the v418 asks for, from what is already on disk:
  * RECIBO_PALAVRA_DO_AUTOR_v418.json -- the receipt of the author's word, pinned to the candidate and to the page: his own bytes (a file
    under work\\cunhagens_13out, never retyped), either the fixed form «1: concordo» (pergunta 1, CONCORDA) or his word of 16/12/2026 to
    launch the complete run once the short one matches (no question in the receipt: pergunta null, ORDEM_DE_16_12_LANCAR_A_COMPLETA);
  * REVISAO_APROVADA_v418.json -- the request the launcher reads: the frozen review manifest, the manager's review of it, the author's
    order of 23/11/2026 (the manager reviews) and the receipt above, each by absolute path and sha256.
The launcher checks every pin again. What it does not check is the author's condition of 16/12/2026 («depois de rodar a curta e tudo
bater»): the package of the review and the review refuse without the TUDO_BATE receipt of the short run of this candidate, and this tool
reads that receipt once more before it writes anything. Refuses to overwrite a receipt of another candidate without a byte backup.
usage: python -I -B -X utf8 aprovar_lancamento_v418.py <REV> <file with the author's word, by bytes>"""
import datetime
import hashlib
import json
import os
import re
import sys

if sys.flags.optimize:
    raise SystemExit("REFUSED: run without -O (the guards are assert)")
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CUN = os.path.join(os.path.dirname(os.path.dirname(HERE)), "cunhagens_13out")
# the head of the PR 1 the catalogue must carry (PEDRAS_PRS_v418.json is checked against it). His launch word of 16/12/2026 answered for d9b6e86b
# (the module of the cost); his later word of the same day (FALA_COTA, below) asked that the last bound he was finishing in the PR enter this
# version before the complete run: the head that carries it is 3ea5d3f7 (three modules more, compiled by the workshop of the PR). A new head
# needs a new freeze and a new edit here, never a silent pass.
PR1_ANSWERED = "3ea5d3f7"
FALA_COTA = os.path.join(CUN, "OPERADOR_16dez_sim_vamos_pausar_o_treino_enquanto_rodamos_a_v418_antes_estou_fazendo_a_ultima_cota_no_pr_embutir_tudo_nesta_versao_verbatim.txt")
FALA_COTA_SHA256 = "503891d0ce04e40b965e42ec620493fe534dd2d682c9d82f3eeaf2f776650aee"   # read from the file by sha256sum on 16/12/2026 19:19
# his word of the same evening that closes the PR side of the v418: nothing more to add (the remote heads of the eight PRs were read equal to the freeze)
FALA_FIM = os.path.join(CUN, "OPERADOR_16dez_pode_finalizar_a_v418_acho_que_ja_colocamos_tudo_do_pr_confirme_nada_a_acrescentar_prossiga_com_tudo_verbatim.txt")
FALA_FIM_SHA256 = "541651d31bb07470ccf75261512bfb8afa3641fe5471b4b7b61cd69692ae9bdc"   # read from the file by sha256sum on 16/12/2026 20:00
assert len(sys.argv) == 3, __doc__
REV, FALA = sys.argv[1], os.path.abspath(sys.argv[2])
assert REV.replace("_", "").isalnum()
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
js = lambda p: json.loads(rd(p))
is0 = lambda x: type(x) is int and x == 0
CAN = js(os.path.join(HERE, "CANDIDATO_v418.json"))
S = CAN["sha256"]
assert sha(rd(CAN["candidato"])) == S, "the candidate on disk is not the one of CANDIDATO_v418.json"
MP = os.path.join(HERE, "revisao", REV, "MANIFESTO_%s.json" % REV)
M = js(MP)
assert M["candidato_sha256"] == S, "the frozen package is not of this candidate"
lan = rd(os.path.join(HERE, "rodada_completa_v418.py")).decode("utf-8")


def const(k):
    m = re.search(r'^%s = "([^"]+)"' % k, lan, re.M)
    assert m, "the launcher has no %s" % k
    return m.group(1)


MV, ORD_SHA, LAUNCH_SHA = const("MANAGER_VERDICT"), const("AUTHOR_ORDER_SHA256"), const("AUTHOR_LAUNCH_ORDER_SHA256")
PP = os.path.join(HERE, "revisao_gerencia", "REVISAO_DA_GERENCIA_%s.md" % REV)
par = rd(PP).decode("utf-8").splitlines()[:2]
assert par == [MV, "CANDIDATO: %s" % S] and os.path.getmtime(PP) > os.path.getmtime(MP), "the manager's review is not of this candidate, or is older than the package"
ORD = os.path.join(CUN, "OPERADOR_23nov_nao_quero_mais_o_codex_revisando_nada_vc_faz_todas_as_revisoes_ate_ficar_certo_verbatim.txt")
assert os.path.isfile(ORD) and sha(rd(ORD)) == ORD_SHA, "the author's order of 23/11 is not the one the launcher pins"
assert os.path.normcase(os.path.dirname(FALA)) == os.path.normcase(CUN), "the author's bytes live under work\\cunhagens_13out"
pages = [os.path.join(HERE, "o_que_fica_claro_v418", n) for n in ("O_QUE_FICA_CLARO_v418.md", "O_QUE_FICA_CLARO_v418_en.md")]
page_sha = [sha(rd(p)) for p in pages]
assert page_sha == [CAN["paginas"]["pt"], CAN["paginas"]["en"]] == [M["arquivos"]["o_que_fica_claro_v418\\" + os.path.basename(p)] for p in pages]

# the author's condition, read once more from the package: the short run of this candidate and the checker receipt that says TUDO_BATE
rod_p, cf_p = os.path.join(HERE, M["rodada_de_ensaio"]), os.path.join(HERE, M["conferencia_do_ensaio"])
RR, CF = js(rod_p), js(cf_p)
assert M["arquivos"][M["rodada_de_ensaio"]] == sha(rd(rod_p)) and M["arquivos"][M["conferencia_do_ensaio"]] == sha(rd(cf_p)), \
    "the rehearsal run or its checker receipt changed after the package was frozen"
assert (RR["candidato_sha256"] == S and is0(RR["rc"]) and is0(RR["rc_final_do_lancador"]) and CF["veredito"] == "TUDO_BATE" and CF["n"] > 0 and CF["n_ok"] == CF["n"]
        and os.path.basename(rod_p) in {x["detalhe"].get("registro") for x in CF["checagens"] if isinstance(x.get("detalhe"), dict)}), \
    "the short run of this candidate did not match (TUDO_BATE): the author's condition is not met"

fala = rd(FALA)
fixa = re.fullmatch(rb"1: ?concordo", fala.strip(b"\r\n")) is not None
assert fixa or sha(fala) == LAUNCH_SHA, "the file is neither the fixed form nor the word the launcher pins"
if not fixa:
    # his word answered for a head of the PR 1 (the module of the cost): the catalogue the candidate was made from must still carry that head
    P = js(os.path.join(HERE, "PEDRAS_PRS_v418.json"))
    assert sha(rd(os.path.join(HERE, "PEDRAS_PRS_v418.json"))) == CAN["pedras_v418_sha256"] and P["cabecas"]["1"].startswith(PR1_ANSWERED), \
        "the PR 1 head in the catalogue is not the one the author's word answered for (%s): ask him again" % PR1_ANSWERED
    assert os.path.isfile(FALA_COTA) and sha(rd(FALA_COTA)) == FALA_COTA_SHA256, "the author's word of the last bound is not the one pinned here"
    assert os.path.isfile(FALA_FIM) and sha(rd(FALA_FIM)) == FALA_FIM_SHA256, "the author's word that closes the PR side is not the one pinned here"
now = datetime.datetime.now()
rec = {"quando": now.isoformat(timespec="seconds"), "pergunta": 1 if fixa else None,
       "decisao": "CONCORDA" if fixa else "ORDEM_DE_16_12_LANCAR_A_COMPLETA", "candidato_sha256": S, "pagina_sha256": page_sha,
       "fala": FALA, "fala_sha256": sha(fala)}
if not fixa:
    rec["fala_da_ultima_cota"] = FALA_COTA
    rec["fala_da_ultima_cota_sha256"] = FALA_COTA_SHA256
    rec["cabeca_do_pr1"] = P["cabecas"]["1"]
    rec["fala_de_finalizar"] = FALA_FIM
    rec["fala_de_finalizar_sha256"] = FALA_FIM_SHA256
    rec["nota"] = ("o autor respondeu à pergunta da gerência de 16/12 (tratar o custo como fechado com o módulo do PR 1 em d9b6e86b, lançar a completa se a curta bater "
                   "e provar o piso no kernel) com a fala fixada por bytes; depois, no mesmo dia, pediu que a última cota que ele finalizava no PR entrasse nesta "
                   "versão antes de rodar a completa (a fala da última cota, por bytes), e por fim mandou finalizar a v418, sem nada mais a acrescentar do PR (a fala "
                   "de finalizar, por bytes): o catálogo deste candidato traz o PR 1 em %s; a condição dele, depois de "
                   "rodar a curta e tudo bater, é conferida pelo pacote da revisão, que recusa sem o recibo TUDO_BATE da rodada curta deste candidato" % PR1_ANSWERED)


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


rp, rsha = grava("RECIBO_PALAVRA_DO_AUTOR_v418.json", rec)
ap, asha = grava("REVISAO_APROVADA_v418.json", {
    "quando": now.isoformat(timespec="seconds"), "aprovado": True, "candidato_sha256": S, "manifesto_rev": MP, "manifesto_rev_sha256": sha(rd(MP)),
    "parecer": PP, "parecer_sha256": sha(rd(PP)), "palavra_do_autor": {"recibo": rp, "recibo_sha256": rsha}, "ordem_do_autor": ORD})
print("recibo %s %s | pedido %s %s | forma: %s | curta: %s %d de %d" % (os.path.basename(rp), rsha[:16], os.path.basename(ap), asha[:16], rec["decisao"],
                                                                      CF["veredito"], CF["n_ok"], CF["n"]))

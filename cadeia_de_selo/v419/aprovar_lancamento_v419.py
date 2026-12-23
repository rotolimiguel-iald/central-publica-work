# -*- coding: utf-8 -*-
# PORTED by hand (not GENERATED) from v418\aprovar_lancamento_v418.py (itself by hand from v417\aprovar_lancamento_v417.py) -- to be reviewed by the manager before use.
"""aprovar_lancamento_v419.py -- writes the two files the complete launcher of the v419 asks for, from what is already on disk:
  * RECIBO_PALAVRA_DO_AUTOR_v419.json -- the receipt of the author's word, pinned to the candidate and to the page: his own bytes (a file
    under work\\cunhagens_13out, never retyped), either the fixed form «1: concordo» (pergunta 1, CONCORDA) or his word of 22/12/2026 to
    close the v419 and proceed with everything (no question in the receipt: pergunta null, ORDEM_DE_22_12_FECHAR_A_V419);
  * REVISAO_APROVADA_v419.json -- the request the launcher reads: the frozen review manifest, the manager's review of it, the author's
    order of 23/11/2026 (the manager reviews) and the receipt above, each by absolute path and sha256.
The launcher checks every pin again. What it does not check is the order of the short run first (13/12/2026): the package of the review
and the review refuse without the TUDO_BATE receipt of the short run of this candidate, and this tool reads that receipt once more before
it writes anything. Refuses to overwrite a receipt of another candidate without a byte backup.
What changed from the mold (v418): the names of the version; the pin of the head of the PR 1 and of the modules of the last bound
(PR1_ANSWERED, COTA_MODS, the two falas of 16/12) are gone; in their place the material that entered through the manager's channel is
bound by what is on disk and by what the manager read: this tool reads and records in the receipt (i) the sha256 of
gerencia_v419\\MANIFESTO_GERENCIA_v419.json and its «contrato», (ii) the sha256 of PEDRAS_PRS_v419.json, and (iii) the heads of the pull
requests 11 and 14 of rotolimiguel-iald/the_boundary as the manager read them (the constants PR11_LIDO and PR14_LIDO below), and it asks
the remote for the same heads (gh pr view, read only): a head that differs from the constant is NEW MATERIAL WITHOUT A READING and the tool
refuses. While a constant still holds the value PREENCHER_PELA_GERENCIA the tool refuses too.
usage: python -I -B -X utf8 aprovar_lancamento_v419.py <REV> <file with the author's word, by bytes>"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

if sys.flags.optimize:
    raise SystemExit("REFUSED: run without -O (the guards are assert)")
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CUN = os.path.join(os.path.dirname(os.path.dirname(HERE)), "cunhagens_13out")
# the heads of the pull requests 11 and 14 of the public repository, as the manager READ them (hex, 8 to 40 characters; the head the remote
# gives now must start with it). The head the catalogue froze is recorded beside and need not be the one read: what a pull request gained
# after the freeze entered through the manager's channel, module by module, with its provenance in the manager's manifest. The manager fills
# these two lines when the reading is done; until then the tool refuses. A head that moved after the reading needs a new reading and a new
# edit here, never a silent pass.
PR11_LIDO = "a3d29e35ec067d430cf7485d92a75da72d2b7b76"
PR14_LIDO = "45d74bc27b5a57e2b01f29fd0b1e95bd8c3b127d"
REPO = "rotolimiguel-iald/the_boundary"
PLACEHOLDER = "PREENCHER_PELA_GERENCIA"


def refuse(msg):
    raise SystemExit("REFUSED: " + msg)


assert len(sys.argv) == 3, __doc__
REV, FALA = sys.argv[1], os.path.abspath(sys.argv[2])
assert REV.replace("_", "").isalnum()
for _n, _v in (("PR11_LIDO", PR11_LIDO), ("PR14_LIDO", PR14_LIDO)):
    if _v == PLACEHOLDER:
        refuse("%s still holds %s: the manager has not filled in the head of the pull request as read; the tool does not approve a launch without that reading" % (_n, PLACEHOLDER))
    if not re.fullmatch(r"[0-9a-f]{8,40}", _v):
        refuse("%s is not a hexadecimal head of 8 to 40 characters: %r" % (_n, _v))
LIDAS = {"11": PR11_LIDO, "14": PR14_LIDO}
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
js = lambda p: json.loads(rd(p))
is0 = lambda x: type(x) is int and x == 0
CAN = js(os.path.join(HERE, "CANDIDATO_v419.json"))
S = CAN["sha256"]
assert sha(rd(CAN["candidato"])) == S, "the candidate on disk is not the one of CANDIDATO_v419.json"
MP = os.path.join(HERE, "revisao", REV, "MANIFESTO_%s.json" % REV)
M = js(MP)
assert M["candidato_sha256"] == S, "the frozen package is not of this candidate"
lan = rd(os.path.join(HERE, "rodada_completa_v419.py")).decode("utf-8")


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
pages = [os.path.join(HERE, "o_que_fica_claro_v419", n) for n in ("O_QUE_FICA_CLARO_v419.md", "O_QUE_FICA_CLARO_v419_en.md")]
page_sha = [sha(rd(p)) for p in pages]
assert page_sha == [CAN["paginas"]["pt"], CAN["paginas"]["en"]] == [M["arquivos"]["o_que_fica_claro_v419\\" + os.path.basename(p)] for p in pages]

# the order of the short run first, read once more from the package: the short run of this candidate and the checker receipt that says TUDO_BATE
rod_p, cf_p = os.path.join(HERE, M["rodada_de_ensaio"]), os.path.join(HERE, M["conferencia_do_ensaio"])
RR, CF = js(rod_p), js(cf_p)
assert M["arquivos"][M["rodada_de_ensaio"]] == sha(rd(rod_p)) and M["arquivos"][M["conferencia_do_ensaio"]] == sha(rd(cf_p)), \
    "the rehearsal run or its checker receipt changed after the package was frozen"
assert (RR["candidato_sha256"] == S and is0(RR["rc"]) and is0(RR["rc_final_do_lancador"]) and CF["veredito"] == "TUDO_BATE" and CF["n"] > 0 and CF["n_ok"] == CF["n"]
        and os.path.basename(rod_p) in {x["detalhe"].get("registro") for x in CF["checagens"] if isinstance(x.get("detalhe"), dict)}), \
    "the short run of this candidate did not match (TUDO_BATE): the order of the short run first is not met"

# the material that entered through the manager's channel: what is on disk (read here, and equal to what the package froze) ...
MGP, PEP = os.path.join(HERE, "gerencia_v419", "MANIFESTO_GERENCIA_v419.json"), os.path.join(HERE, "PEDRAS_PRS_v419.json")
mg_sha, pe_sha = sha(rd(MGP)), sha(rd(PEP))
MG = js(MGP)
P = js(PEP)
assert isinstance(MG.get("contrato"), str) and MG["contrato"], "the manager's manifest carries no «contrato»"
assert M["arquivos"]["gerencia_v419\\MANIFESTO_GERENCIA_v419.json"] == mg_sha == P["gerencia"]["sha256"], \
    "the manager's manifest changed after the package was frozen, or is not the one the catalogue names"
assert M["arquivos"]["PEDRAS_PRS_v419.json"] == pe_sha == CAN["pedras_v419_sha256"], "the catalogue of the pull requests changed after the package was frozen, or is not the one the candidate pins"
# ... and what the manager read: the heads of the pull requests 11 and 14 (the remote must start with the head read). The heads the
# catalogue froze are recorded beside: the modules that came from a later head entered through the manager's channel, with their provenance
cat = {n: P["cabecas"].get(n) for n in LIDAS}
assert all(isinstance(cat[n], str) and re.fullmatch(r"[0-9a-f]{40}", cat[n]) for n in LIDAS), ("the catalogue carries no head for a pull request", cat)
remoto = {}
for n, lido in LIDAS.items():
    r = subprocess.run(["gh", "pr", "view", n, "--repo", REPO, "--json", "headRefOid"], capture_output=True, timeout=120)
    if r.returncode != 0:
        refuse("gh pr view %s failed (rc %s): %s -- the head of the remote cannot be read, so the tool does not approve" % (n, r.returncode, r.stderr.decode("utf-8", "replace")[-300:]))
    try:
        head = json.loads(r.stdout.decode("utf-8"))["headRefOid"]
    except Exception as e:
        refuse("gh pr view %s gave no headRefOid (%s)" % (n, e))
    assert isinstance(head, str) and re.fullmatch(r"[0-9a-f]{40}", head), ("the remote head of the PR %s is not a commit id" % n, head)
    if not head.startswith(lido):
        refuse("the head of the PR %s on the remote (%s) is not the one the manager read (%s): new material without a reading" % (n, head, lido))
    remoto[n] = head

fala = rd(FALA)
fixa = re.fullmatch(rb"1: ?concordo", fala.strip(b"\r\n")) is not None
assert fixa or sha(fala) == LAUNCH_SHA, "the file is neither the fixed form nor the word the launcher pins"
now = datetime.datetime.now()
rec = {"quando": now.isoformat(timespec="seconds"), "pergunta": 1 if fixa else None,
       "decisao": "CONCORDA" if fixa else "ORDEM_DE_22_12_FECHAR_A_V419", "candidato_sha256": S, "pagina_sha256": page_sha,
       "fala": FALA, "fala_sha256": sha(fala),
       "manifesto_gerencia": MGP, "manifesto_gerencia_sha256": mg_sha, "manifesto_gerencia_contrato": MG["contrato"],
       "pedras_prs": PEP, "pedras_prs_sha256": pe_sha,
       "cabecas_lidas_pela_gerencia": {"repo": REPO, "11": PR11_LIDO, "14": PR14_LIDO},
       "cabecas_no_catalogo": cat, "cabecas_no_remoto": remoto}
if not fixa:
    rec["nota"] = ("o autor mandou, por bytes (%s), fechar a v419 e prosseguir com tudo; o material que entrou pelo canal da gerência está preso aqui pelo hash do "
                   "manifesto da gerência (contrato %s) e do catálogo dos pull requests, e as cabeças dos pull requests 11 e 14 do repositório público foram lidas "
                   "pela gerência (constantes deste aprovador) e conferidas no remoto antes de gravar; as cabeças que o catálogo congelou ficam ao lado, e o que "
                   "veio de cabeça posterior entrou pelo canal da gerência, com a procedência no manifesto; a ordem de 13/12/2026, a curta primeiro e tudo bater, é "
                   "conferida pelo pacote da revisão, que recusa sem o recibo TUDO_BATE da rodada curta deste candidato" % (os.path.basename(FALA), MG["contrato"]))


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


rp, rsha = grava("RECIBO_PALAVRA_DO_AUTOR_v419.json", rec)
ap, asha = grava("REVISAO_APROVADA_v419.json", {
    "quando": now.isoformat(timespec="seconds"), "aprovado": True, "candidato_sha256": S, "manifesto_rev": MP, "manifesto_rev_sha256": sha(rd(MP)),
    "parecer": PP, "parecer_sha256": sha(rd(PP)), "palavra_do_autor": {"recibo": rp, "recibo_sha256": rsha}, "ordem_do_autor": ORD})
print("recibo %s %s | pedido %s %s | forma: %s | curta: %s %d de %d | PR 11 %s, PR 14 %s" % (os.path.basename(rp), rsha[:16], os.path.basename(ap), asha[:16], rec["decisao"],
                                                                                          CF["veredito"], CF["n_ok"], CF["n"], remoto["11"][:8], remoto["14"][:8]))

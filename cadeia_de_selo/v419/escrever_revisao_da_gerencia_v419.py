# -*- coding: utf-8 -*-
# PORTED by hand (not GENERATED) from v418\escrever_revisao_da_gerencia_v418.py (itself by hand from v417\escrever_revisao_da_gerencia_v417.py) -- to be reviewed by the manager before use.
"""escrever_revisao_da_gerencia_v419.py -- writes the manager's own review of a frozen review package of the v419 (the review the
complete launcher reads under the author's order of 23/11/2026), with every number READ from the receipts of this candidate. Every file
it reads must be pinned by the frozen package and unchanged since (the review is of what the package froze). Refuses if any receipt is
not of the candidate the package froze, if the short run of this candidate did not end with TUDO_BATE (the order of the short run first,
13/12/2026), or if the review already exists (it is never overwritten). Modelled on v418\\escrever_revisao_da_gerencia_v418.py.
What changed from the mold: the names of the version; the parts that read files the v419 does not have (REVISAO_PROPOSTA_COMENTARIOS_v418.json,
the three modules of the last bound of the v418 and the two falas of 16/12) are gone; the registers of the v419 are checked; the guard of
the pages is read in its v419 form (three lines per page, the F43 narrowing counted); the review counts the declared changes of code lines
and the renamings of the recipe of the collisions, which the v419 has and the v418 had not. EVERY sentence of content that was proper to
the v418 and that cannot be rewritten only from facts read from a file is a marker «<<GERENCIA_ESCREVE: ...>>» in the text; while there is
a marker the tool REFUSES (exit 3, with the list) and writes nothing: the manager writes those sentences, not this tool.
usage: python -I -B -X utf8 escrever_revisao_da_gerencia_v419.py <REV> <file with the author's order to close the v419, by bytes>"""
import collections
import glob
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
assert len(sys.argv) == 3, __doc__
REV, FALA = sys.argv[1], os.path.abspath(sys.argv[2])
assert REV.replace("_", "").isalnum()
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
fmt = lambda x: "{:,}".format(x).replace(",", ".")
at = lambda rel: os.path.join(HERE, *rel.split("\\"))
rel = lambda p: os.path.relpath(p, HERE)
is0 = lambda x: type(x) is int and x == 0
TRIO = {"Classical.choice", "Quot.sound", "propext"}
M = json.loads(rd(at("revisao\\%s\\MANIFESTO_%s.json" % (REV, REV))))


def pinned(r):
    """The bytes of a file of the frozen package. Refuses if the package does not pin it or if it changed since."""
    b = rd(at(r))
    assert M["arquivos"].get(r) == sha(b), "a file the review reads is not the one the package froze (or the package does not pin it): " + r
    return b


jp = lambda r: json.loads(pinned(r))
CAN = jp("CANDIDATO_v419.json")
S = CAN["sha256"]
assert sha(rd(CAN["candidato"])) == S and M["candidato_sha256"] == S, "the candidate on disk is not the one the package froze"
assert sha(rd(M["selo_v418"])) == M["selo_v418_sha256"], "the sealed v418 of Nós is not the one the package pinned"
for n in ("MANIFESTO_DADO_DA_RODADA_v419.json", "conferir_pos_rodada_v419.py"):
    pinned(n)                                                          # the launch chain, as frozen
lan_b = pinned("rodada_completa_v419.py")
lan = lan_b.decode("utf-8")


def const(k):
    m = re.search(r'^%s = "([^"]+)"' % k, lan, re.M)
    assert m, "the launcher has no %s" % k
    return m.group(1)


MV, ORD_SHA, LAUNCH_SHA = const("MANAGER_VERDICT"), const("AUTHOR_ORDER_SHA256"), const("AUTHOR_LAUNCH_ORDER_SHA256")
assert MV.startswith("VEREDITO: ") and re.fullmatch(r"[0-9a-f]{64}", ORD_SHA) and re.fullmatch(r"[0-9a-f]{64}", LAUNCH_SHA)
ORD = os.path.join(CUN, "OPERADOR_23nov_nao_quero_mais_o_codex_revisando_nada_vc_faz_todas_as_revisoes_ate_ficar_certo_verbatim.txt")
assert os.path.isfile(ORD) and sha(rd(ORD)) == ORD_SHA, "the author's order of 23/11 is not the one the launcher pins"
assert os.path.normcase(os.path.dirname(FALA)) == os.path.normcase(CUN), "the author's bytes live under work\\cunhagens_13out"
fala = rd(FALA)
fixa = re.fullmatch(rb"1: ?concordo", fala.strip(b"\r\n")) is not None
assert fixa or sha(fala) == LAUNCH_SHA, "the file is neither the fixed form nor the word the launcher pins"
# the video card at the launch: the author's word of 23/12/2026, by bytes, and the executor's own receipt of the end of the pilot of the native model
PLACA = os.path.join(CUN, "OPERADOR_23dez_pode_parar_o_modelo_e_deixar_sem_nenhum_modelo_ativo_ate_terminar_verbatim.txt")
PLACA_SHA256 = "1fd8f6d9eb0751cda1c0f28b0a683a9f06a9634bdb03ec4c79f95c2d358626a5"
assert os.path.isfile(PLACA) and sha(rd(PLACA)) == PLACA_SHA256, "the author's word about the video card is not the one saved by bytes on 23/12/2026"
placa = rd(PLACA)
REST_REL = "work\\iald_nativa_qwen_20261222\\max01\\RESTORED.json"
REST = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), *REST_REL.split("\\"))
assert os.path.isfile(REST), "the executor's controller left no receipt of the end of the pilot of the native model"
rest_j = json.loads(rd(REST))
rest_m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):\d{2}(?:\.\d+)?-03:00", str(rest_j.get("time")))
assert rest_m and type(rest_j.get("replacement")) is int, "the executor's receipt is not in the form the manager read on 23/12/2026"
REST_QUANDO = "%sh%s de %s/%s/%s" % (rest_m.group(4), rest_m.group(5), rest_m.group(3), rest_m.group(2), rest_m.group(1))

# the sandbox pass the candidate pins: build, audit, flags
AUD, BLD = jp("kernel\\" + CAN["recibos_do_sandbox"]["audit"]), jp("kernel\\" + CAN["recibos_do_sandbox"]["build"])
assert BLD["rc"] == 0 and AUD["rc"] == 0 and not AUD["perdidas"] and not AUD["fora_do_trio"] and AUD["sorryAx_no_log"] == 0 and AUD.get("nao_lidas") == [], \
    "the sandbox pass is not clean"
assert (AUD["cobertura"] == CAN["cobertura"] and BLD["hash_formal_previsto"] == CAN["hash_formal_previsto"] and BLD["entradas_do_hash"] == CAN["entradas_do_hash"]
        and AUD["novas_da_casa"] == CAN["novas_da_casa"] and AUD["novas_de_terceiros"] == CAN["novas_de_terceiros"] == 0 and CAN["n_terceiros"] == 0), \
    "the receipts of the sandbox are not the numbers the candidate carries"
FL = jp("kernel\\FLAGS_v419.json")
assert (all(FL["checagens"].values()) and FL["log_sha256"] == AUD["log_sha256"] and FL["n_flags"] == len(FL["flags"]) == CAN["n_bandeiras"]
        and FL["escada"] == CAN["escada"] and FL["de_terceiros"] == 0), "the flags are not the ones the candidate carries"

# the house modules: the catalogue, the freeze of the pull requests, the manager's own modules
P = jp("PEDRAS_PRS_v419.json")
assert sha(pinned("PEDRAS_PRS_v419.json")) == CAN["pedras_v419_sha256"], "PEDRAS_PRS_v419.json is not the one the candidate was generated from"
assert [p["modulo"] for p in P["pedras"]] == CAN["pedras"] and not P.get("terceiros"), "the catalogue is not the module list of the candidate (or brings a third-party file)"
org = collections.Counter(p["origem"] for p in P["pedras"])
assert sum(org.values()) == len(CAN["pedras"]) == len(P["pedras"]) and all(re.fullmatch(r"pr\d+", k) or k == "gerencia" for k in org), org
assert sha(pinned(P["instantaneo"] + "\\MANIFESTO_PRS.json")) == P["manifesto_sha256"], "the freeze of the pull requests is not the one the catalogue names"
assert CAN["fora_do_candidato"] == (P.get("fora_do_candidato") or {}) and CAN["imports_trocados"] == (P.get("imports_trocados") or {})
MG = jp("gerencia_v419\\MANIFESTO_GERENCIA_v419.json")
assert sha(pinned("gerencia_v419\\MANIFESTO_GERENCIA_v419.json")) == P["gerencia"]["sha256"], "the manager's manifest is not the one the catalogue names"
assert org.get("gerencia", 0) == len(MG["modulos"]) and sorted(m["rel"] for m in MG["modulos"]) == sorted(P["gerencia"]["modulos"])
for m in MG["modulos"]:
    ped = [p for p in P["pedras"] if p["rel"] == m["rel"] and p["origem"] == "gerencia"]
    assert (len(ped) == 1 and ped[0]["sha256_congelada"] == m["sha256"] == sha(pinned("gerencia_v419\\" + m["rel"].replace("/", "\\")))
            and ped[0]["teoremas"] == m["teoremas"]), ("the manager's module is not the one the catalogue freezes", m["rel"])
    assert set(m["compilacao"]["axiomas"]) <= TRIO and m["compilacao"]["ultima_linha"].startswith("rc=0"), ("the manager's module did not compile clean", m["rel"])
prs = sorted({int(k[2:]) for k in org if k.startswith("pr")})
ng = org.get("gerencia", 0)
nproc = sum(1 for m in MG["modulos"] if m.get("procedencia"))
# the recipe of the collisions (the renamings of namespaces) and the declared changes of code lines: the v419 has them, the v418 had not
assert P["receita"]["sha256"] == sha(pinned("RECEITA_COLISOES_v419.json")), "the recipe of the collisions is not the one the catalogue names"
nrec = len(P["receita"]["namespaces"])
ncod_m, ncod_t = len(P["codigo_trocado"]), sum(len(v) for v in P["codigo_trocado"].values())

# the page, in the form the candidate pinned: three readings by script
pg = {k: pinned(n) for k, n in (("pt", "o_que_fica_claro_v419\\O_QUE_FICA_CLARO_v419.md"), ("en", "o_que_fica_claro_v419\\O_QUE_FICA_CLARO_v419_en.md"),
                                 ("npt", "o_que_fica_claro_v419\\P_IGUAL_NP_v419.md"), ("nen", "o_que_fica_claro_v419\\P_IGUAL_NP_v419_en.md"))}
assert [sha(pg["pt"]), sha(pg["en"])] == [CAN["paginas"]["pt"], CAN["paginas"]["en"]], "the pages are not the ones the candidate pinned"
assert [sha(pg["npt"]), sha(pg["nen"])] == [CAN["paginas_p_igual_np"]["pt"], CAN["paginas_p_igual_np"]["en"]], "the P = nP pages are not the ones the candidate pinned"
tx = {k: v.decode("utf-8").replace("\r\n", "\n") for k, v in pg.items()}
nsec = len(re.findall(r"^## \d+\. ", tx["pt"], re.M))
assert nsec > 0 and nsec == len(re.findall(r"^## \d+\. ", tx["en"], re.M)), "the two pages do not have the same number of sections"
sem = lambda t: [n for n in CAN["pedras"] if not re.search(r"(?<![A-Za-z0-9_.])%s(?![A-Za-z0-9_])" % re.escape(n), t)]
assert not sem(tx["pt"]) and not sem(tx["en"]), ("a house module is not named in the page", sem(tx["pt"]), sem(tx["en"]))
cod = lambda t: sorted(re.findall(r"`[^`]+`", t))
assert cod(tx["pt"]) == cod(tx["en"]), "the two pages do not carry the same names between backticks"
PD = CAN["p_igual_np_diferenca"]["pt"]
# the phrase guard the program applies to its article section (the crossing of the v417, with the F43 narrowing of the v419 beside) and the
# portao of text of G1, rule 2, run again by this review over the four pages the candidate pinned. The v419 guard prints, before any page, the
# line of the five controls of the exemption, and then one line per page: «== <page>: guarda 0 | portao 0 | F43 solta pela isencao v419: N unidade(s)»
pinned("conferir_guarda_pagina_v419.py")
pinned("isencao_oraculo_v419.py")
pinned("pagina_tex_v419.py")
GP = [at("o_que_fica_claro_v419\\" + n) for n in ("O_QUE_FICA_CLARO_v419.md", "O_QUE_FICA_CLARO_v419_en.md", "P_IGUAL_NP_v419.md", "P_IGUAL_NP_v419_en.md")]
gr = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", at("conferir_guarda_pagina_v419.py")] + GP, capture_output=True)
gout = gr.stdout.decode("utf-8").splitlines()
gl = [x for x in gout if x.startswith("== ")]
GRX = re.compile(r"== [^:]+: guarda 0 \| portao 0 \| F43 solta pela isencao v419: (\d+) unidade\(s\)")
assert (gr.returncode == 0 and len(gl) == 4 and all(GRX.fullmatch(x) for x in gl) and [x for x in gout if x.startswith("controles da isencao")] == ["controles da isencao: 5 de 5 certos"]), \
    ("the phrase guard or the portao refuses a page, or the controls of the exemption are not 5 of 5", gr.stdout.decode("utf-8")[-800:], gr.stderr.decode("utf-8")[-400:])
nsolta = sum(int(GRX.fullmatch(x).group(1)) for x in gl)
F43 = CAN["regra_f43_estreitada"]

# the checks of the candidate: dry rehearsal, private guard, «nothing was lost»
ens = sorted(p for p in glob.glob(at("ENSAIO_A_SECO_v419_*.json")) if json.loads(pinned(rel(p))).get("candidato_sha256") == S)
assert ens, "there is no dry rehearsal of this candidate"
ens_p = ens[-1]
E = json.loads(pinned(rel(ens_p)))
assert E["passou"] is True
assert all(v["all_verified"] is True for k in ("registros_v414", "registros_v415", "registros_v416", "registros_v417", "registros_v418", "registros_v419") for v in E[k].values())
assert sorted(E["registros_v419"]) == sorted(CAN["registros_v419"]) and len(E["artigo"]) == 2 and all(v.get("pdf") is True for v in E["artigo"].values())
G = jp("GUARDA_PRIVADA_v419_pre.json")
assert G["candidato_sha256"] == S and G["fase"] == "pre" and G["termos_novos"] == 0
N = jp("NADA_SE_PERDEU_v419.json")
assert N["candidato_sha256"] == S and N["nada_se_perdeu"] is True and N["terceiros"]["arquivos"] == 0
assert (N["total"]["no_audit_no_trio"] == N["total"]["teoremas_na_fonte_congelada"] and N["total"]["com_bandeira"] == N["total"]["bandeira_no_candidato"]
        and N["total"]["com_bandeira"] + N["total"]["privados"] == N["total"]["teoremas_na_fonte_congelada"]), "the «nothing was lost» receipt does not add up"

# the short run of this candidate (the order of the short run first, 13/12/2026) and the earlier ones of this version
rods = sorted((p for p in glob.glob(at("RODADA_ENSAIO_v419_*.json")) if re.search(r"_[0-9a-f]{32}\.json$", p)), key=os.path.getmtime)
RUNS = [(p, json.loads(pinned(rel(p)))) for p in rods]
mine = [(p, o) for p, o in RUNS if o.get("candidato_sha256") == S]
assert mine, "there is no rehearsal run of this candidate"
rr_p, RR = max(mine, key=lambda x: os.path.getmtime(x[0]))
CFS = [(p, json.loads(pinned(rel(p)))) for p in sorted(glob.glob(at("CONFERENCIA_POS_RODADA_ENSAIO_v419_*.json")))]
assert CFS, "there is no checker receipt of the rehearsal run"
cc_p, CC = CFS[-1]
regs = lambda c: {x["detalhe"].get("registro") for x in c.get("checagens", []) if isinstance(x.get("detalhe"), dict)}
assert (CC.get("modo") == "INTERMEDIARIA_ENSAIO" and CC["veredito"] == "TUDO_BATE" and CC["n"] > 0 and CC["n_ok"] == CC["n"] and all(x["ok"] is True for x in CC["checagens"])
        and os.path.getmtime(cc_p) >= os.path.getmtime(rr_p) and os.path.basename(rr_p) in regs(CC)), \
    "the newest checker receipt of the rehearsal does not say TUDO_BATE for the newest rehearsal run of this candidate"
assert is0(RR["rc"]) and is0(RR["rc_final_do_lancador"]) and RR["modo"] == "INTERMEDIARIA" and RR["selo_v418_sha256"] == M["selo_v418_sha256"]
assert M.get("rodada_de_ensaio") == os.path.basename(rr_p) and M.get("conferencia_do_ensaio") == os.path.basename(cc_p)
antes = []
for p, o in RUNS:
    if p == rr_p:
        continue
    lig = [c for _, c in CFS if os.path.basename(p) in regs(c)]
    c0 = lig[-1] if lig else {}
    antes.append("`%s` (candidato `%s`): código %s; %s" % (o.get("rodada_id"), str(o.get("candidato_sha256"))[:16], o.get("rc"),
                 ("o conferidor disse %s, %s de %s" % (c0["veredito"], c0["n_ok"], c0["n"])) if c0 else "sem recibo do conferidor"))

# the launcher and what it was derived from
DIF = jp("CADEIA_v419_DIFERENCAS.json")
DL = DIF["ferramentas"]["rodada_completa_v419.py"]
assert DL["sha256"] == sha(lan_b), "the launcher is not the one the derivation record describes (derive again)"
assert any("ORDEM_DE_22_12_FECHAR_A_V419" in str(x.get("para")) for x in DL["substituicoes"]), "the derivation of the launcher does not carry the decision label of the word of 22/12/2026"
src = os.path.join(os.path.dirname(HERE), *DL["derivado_de"].split("\\"))
assert sha(rd(src)) == DL["fonte_sha256"], "the v418 launcher changed since the derivation"
sh = lambda s: s if len(s) <= 120 else s[:117] + "..."
if fixa:
    palavra = "a forma fixa «1: concordo» (por bytes: `%s`, sha16 `%s`), com a pergunta 1 e a decisão CONCORDA no recibo." % (os.path.basename(FALA), sha(fala)[:16])
else:
    palavra = ("a de 22/12/2026, por bytes (`%s`, sha16 `%s`): «%s». O lançador pina pelo hash os bytes dessa fala, e o recibo da palavra os pina também; a decisão que o recibo "
               "carrega é `ORDEM_DE_22_12_FECHAR_A_V419`. A forma fixa “1: concordo” não foi pedida. A fala veio depois de a gerência escrever a ele, no mesmo dia, que não "
               "rodaria a completa sem a ordem dele, e é a condição (c) do handoff de 20/12, a ordem do autor para fundir e selar. Três escolhas ficaram sem a palavra dele e "
               "foram ditas a ele: fica a forma do canal da gerência para a cadeia na máquina, em vez do módulo `ACadeiaNaMaquina` do pull request 11; a instalação no Nós "
               "vai com o desvio declarado do pré-selo do B(n), que não rodou (a Bancada é do executor), como na v416 e na v417; e, nos textos da custódia, o título da "
               "versão, o resumo e a lista curta do que segue aberto são da gerência, cada frase amarrada à página por trechos exatos, com a página inteira nos blocos do "
               "README. "
               "A placa de vídeo no lançamento: ela estava quase toda com o piloto do modelo nativo no aplicativo, que é trabalho do executor. A palavra do autor, de "
               "23/12/2026, por bytes (`%s`, sha16 `%s`): «%s». A gerência pediu a parada ao próprio controlador do piloto, pelo arquivo de pedido que ele lê, e não "
               "encerrou processo algum: o controlador conferiu que o modelo estava ocioso, encerrou o piloto e gravou, às %s, o recibo da volta do servidor nativo da casa "
               "à porta 8081 (`%s`, sha16 `%s`). O lançador para esse servidor pelo rito da casa, pela identidade que ele mesmo observa na porta; a máquina fica sem modelo "
               "nativo ligado durante a rodada, e o lançador o religa no fecho. O piloto fica desligado até o executor religá-lo. O aprovador do lançamento confere, antes de gravar o "
               "recibo, as cabeças dos pull requests 11 e 14 de `%s` no remoto contra as constantes que a gerência preenche com o que leu, e grava no recibo o hash do manifesto da "
               "gerência (contrato `%s`) e o do catálogo dos pull requests (`%s`)."
               % (os.path.basename(FALA), sha(fala)[:16], fala.decode("utf-8").strip(),
                  os.path.basename(PLACA), sha(placa)[:16], placa.decode("utf-8").strip(), REST_QUANDO, REST_REL, sha(rd(REST))[:16],
                  "rotolimiguel-iald/the_boundary", MG["contrato"], CAN["pedras_v419_sha256"][:16]))

txt = """%(MV)s
CANDIDATO: %(S)s

# Revisão da gerência do pacote %(REV)s da v419

Por ordem do autor de 23/11/2026 (bytes em `work\\cunhagens_13out\\`, sha16 `%(osha)s`, a ordem que o lançador pina): a gerência revisa até ficar certo. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar, e é feita pela gerência (ordem de 25/11/2026). Esta é a revisão do pacote de lançamento da rodada completa.

## O que foi conferido, com o número lido do arquivo

1. **O candidato:** `um.py` sha256 `%(S)s` (%(bytes)s B), gerado da v418 selada (`um.py` sha16 `%(b16)s`) por %(rem)d remendos ancorados; o gerador recusa mudança fora da lista declarada.
2. **O kernel:** %(nm)d módulos novos da casa: %(npr)d dos pull requests do autor em `the_boundary` (%(porpr)s; congelados por bytes em `%(inst)s`, manifesto sha16 `%(msha)s`; pontas lidas: %(cab)s) e %(ng)d da gerência (manifesto `%(mgc)s`, sha16 `%(mgsha)s`; %(nproc)d deles com a procedência declarada no manifesto; %(gm)s). Nenhum arquivo de terceiros novo: a biblioteca pública da v417 vem herdada da base selada (a v418), sem mudança e sem bandeira. Ficam fora do candidato %(nfora)d arquivos de oficina (`fora_do_candidato` em `PEDRAS_PRS_v419.json`, cada um com o motivo), e %(nimp)d troca de import é declarada (`imports_trocados`). Na caixa (passagem `%(pass)s`): %(decl)s declarações, %(thm)s teoremas, %(fora)d fora dos três axiomas; novas da casa %(nc)s, de terceiros %(nt3)s; hash formal `%(formal)s`, %(ent)s entradas.
3. **As formas limpas dos módulos dos pull requests:** a forma integrada é a fonte congelada, depois do que o catálogo declara à parte (a troca dos imports, %(nrec)d entradas da receita das colisões que renomeiam namespaces em `RECEITA_COLISOES_v419.json`, sha16 `%(recsha)s`, e %(ncodt)d trocas declaradas de linhas de código em %(ncodm)d módulos, `codigo_trocado` em `PEDRAS_PRS_v419.json`), e sem as linhas que imprimem na compilação (%(lq)d linhas); a limpa é o mesmo código que a integrada, e só os comentários mudam, por %(regras)d regras mecânicas, %(trocas)d trocas da tabela (`trocas_v419.json`) e %(cabc)d cabeçalhos; o portão do montador confere que a limpa e a integrada têm o mesmo código e que nenhuma palavra do processo sobra num comentário (o catálogo só se grava quando todo módulo passa). As trocas da tabela foram escritas pela gerência, lendo cada parágrafo que o portão reprovou; não houve proposta de agente a rever par a par. Duas leituras independentes dos módulos novos, de 20 e de 21/12, apontaram frases maiores que os tipos: onde a frase podia ser provada, a tabela a prova; onde não, a frase passou a dizer o que o tipo diz. Cada rodada da tabela está registrada nela mesma, ao lado (`nota` e `nota_ao_lado` a `nota_ao_lado_11`). As trocas declaradas de linhas de código mudam código, e por isso vão uma a uma no catálogo, cada uma com o motivo: quatro teoremas novos da v419 mudam de nome, porque o nome dizia mais do que o tipo ou dizia de quem era a família, e um deles passa também a nomear, no enunciado, o conjugado de Legendre–Fenchel da letra; o enunciado `gapEspectralPolinomial`, que como tipado valia com p = 0, passa a exigir 0 < p n, com a prova ajustada; entram uma definição e cinco teoremas que provam o que antes estava só em comentário (o conjugado da letra e o mínimo das faces; o gap como positividade; o núcleo, os autovalores e os autovetores do gerador); seis cadeias de texto de um mapa, que nenhum teorema lê, passam a dizer o que os termos dizem; e uma notação declarada duas vezes vira um import. Nada do kernel selado muda de nome nem de enunciado, e tudo foi compilado na caixa com o resto.
4. **As bandeiras:** %(nfl)s, pela pertença ao módulo de origem, nenhuma em arquivo de terceiros; escada %(e0)s → %(e1)s.
5. **A página:** PT `%(pt)s` e EN `%(en)s` (as que o candidato pinou), %(nsec)d seções. O portão de forma da casa é `conferir_pagina_v419.py`; esta revisão refez três leituras por script sobre a página final: todo módulo da casa (%(nm)d) é nomeado nas duas línguas, as duas têm o mesmo número de seções e os mesmos nomes entre crases. A conferência por script garante que cada módulo é nomeado, não que cada frase diga exatamente o enunciado. As frases da página foram escritas pela gerência a partir dos enunciados lidos nas fontes, e cada nome entre crases foi conferido contra o kernel por script. As leituras do autor entram como definição, na seção própria, cada uma numa linha “Leitura [INPUT/ONTO]:” seguida de um “Ao lado:” que nomeia os termos do kernel e diz o limite onde o termo prova menos; entram pelas palavras dele, sem aspas, e onde a gerência cortou ou pontuou a fala inteira fica guardada por bytes. A seção própria da computação (P = nP): PT `%(npt)s`, EN `%(nen)s`; no artigo ela passa de %(l0)d para %(l1)d linhas em português (saem %(ls)d, entram %(le)d). Frases do artigo herdado que o kernel desta versão torna falsas: %(nart)d trocas (`TROCAS_DO_ARTIGO_v419.json`), cada uma com a razão e a declaração do kernel que sustenta a frase nova. Esta revisão passou de novo, sobre as quatro páginas pinadas, a guarda de frases herdada, a que o programa aplica à seção do artigo, e o portão de texto da G1 (`conferir_guarda_pagina_v419.py`): zero violação e nenhuma frase com “provada” ou “proved” sem palavra de estatuto; antes das páginas, os cinco controles da isenção deram 5 de 5 certos.
6. **A guarda de frases:** a herdada da v417, com a regra F43 estreitada ao lado (`isencao_oraculo_v419.py`, sha16 `%(isen)s`, embutida por inteiro no candidato): a regra herdada da v409 que exigia duas ressalvas em todo trecho com a palavra “oráculo” era da gerência, não do autor (ele o disse em 13/12/2026, por bytes); desde a v417 ela está estreitada ao trecho que afirma um oráculo (o que só nega o oráculo não deve as ressalvas), e a v419 libera também o trecho em que a palavra só aparece dentro de um de %(nf43)d nomes do kernel (%(f43n)s), cuja presença no kernel de cada rito o registro `pedras_v419` confere por %(nf43c)d checagens. Nas quatro páginas pinadas a isenção soltou %(nsolta)d unidade(s). Nos registros novos da v419 o gerador põe as checagens herdadas h7 e h8 (zero violação; mais de zero unidades examinadas), que o ensaio a seco confere: %(nreg)d registros novos verificados.
7. **O ensaio a seco:** `%(ens)s`: todos os registros selam; artigo em PDF em português e em inglês.
8. **A guarda privada (fase pré):** %(ga)d artefatos, %(gt)d termo(s) novo(s).
9. **A rodada curta (o ensaio, nunca instalado):** `%(rid)s`, do Um ao selo em %(cmin).0f min, código %(rrc)s; o conferidor (recibo `%(cfn)s`) diz %(cv)s, %(cok)d de %(cn)d. É a ordem de 13/12/2026, a curta primeiro e a completa depois: o pacote só se congelou depois desse recibo, ligado a esta rodada pelo registro que ele nomeia.%(antes)s
10. **Nada se perdeu:** %(nt)s de %(nt0)s teoremas das fontes congeladas da casa estão no kernel do candidato, só com os três axiomas; %(ncb)s têm a sua bandeira e %(npv)s são privados (estão no relatório de axiomas, sem bandeira). Arquivos de terceiros novos: nenhum.
11. **O lançador:** `rodada_completa_v419.py` sha16 `%(lan)s`, derivado do lançador completo da v418 (`%(src)s`, sha16 `%(src16)s`) por %(nsub)d trocas contadas, %(nocc)d ocorrências (em `CADEIA_v419_DIFERENCAS.json`): os nomes da versão, a base selada (v418) e a palavra de fechar a v419 de 22/12 (o pino dos bytes dele, o rótulo da decisão do recibo, a mensagem de recusa e o registro da rodada).
12. **A palavra do autor:** %(palavra)s
13. **Mudanças de propósito em registros e dados herdados:** %(ndel)d, cada uma com o que mudou, de onde e para onde, no candidato: %(delib)s.

## O que esta revisão não cobre

- As provas dos módulos (os dos pull requests do autor e os %(ng)d da gerência) não foram lidas linha a linha: quem as confere é o kernel do Lean, na caixa e de novo na rodada.
- Os módulos dos pull requests entram congelados por bytes nas pontas lidas no congelamento (`%(inst)s`); esta revisão não relê o remoto (o aprovador do lançamento confere as cabeças dos pull requests 11 e 14 no remoto, contra as constantes que a gerência preenche).
- A biblioteca de terceiros da v417 vem herdada: não foi revisada por dentro nesta revisão.
- A limpeza dos comentários dos módulos dos pull requests é da gerência: o autor não a revisou, e o que ele quiser mudar entra na versão seguinte ou numa rodada nova, por ordem dele.
- A página em inglês é tradução da gerência.
- O autor não leu a página na forma final: as leituras dele entram pelas palavras dele, guardadas por bytes.
- A bateria de testes do lançador da v417 não foi repetida para o da v418 nem para o da v419; a lógica é a mesma, e as trocas de cada derivação estão contadas.
- A rodada completa: o kernel do zero, o autoteste, o pilar e os ritos recalculados são o que ela faz e a curta não faz.
- A cadeia de depois da rodada (os diffs, a guarda privada da fase pós, o instalador e a revisão final) é derivada da v418 por `derivar_cadeia_v419.py`: %(nfer)d ferramentas, %(nanc)d trocas ancoradas (`CADEIA_v419_DIFERENCAS.json`).%(comp)s O instalador só roda depois de o conferidor dizer que tudo bate.
- Nada nesta revisão move o gate: o veredito esperado no candidato é o da base selada, `%(gate)s`.
""" % {"MV": MV, "S": S, "REV": REV, "osha": ORD_SHA[:16], "bytes": fmt(CAN["bytes"]), "b16": CAN["base_sha256"][:16], "rem": CAN["n_remendos"],
       "nm": len(CAN["pedras"]), "npr": len(CAN["pedras"]) - ng,
       "porpr": ", ".join("%d do PR %d" % (org["pr%d" % n], n) for n in prs), "inst": P["instantaneo"], "msha": P["manifesto_sha256"][:16],
       "cab": ", ".join("PR %d em %s" % (n, P["cabecas"][str(n)][:8]) for n in prs), "ng": ng, "mgc": MG["contrato"], "mgsha": P["gerencia"]["sha256"][:16], "nproc": nproc,
       "gm": "; ".join("`%s`, %d teoremas, compilado pela gerência no sandbox da caixa (%s), só com os três axiomas" % (m["modulo"], m["teoremas"], m["compilacao"]["ultima_linha"])
                       for m in MG["modulos"]),
       "nfora": len(CAN["fora_do_candidato"]), "nimp": sum(len(v) for v in CAN["imports_trocados"].values()),
       "pass": os.path.basename(CAN["recibos_do_sandbox"]["build"])[-20:-5], "decl": fmt(CAN["cobertura"]["decl"]), "thm": fmt(CAN["cobertura"]["thm"]),
       "fora": CAN["cobertura"]["fora_do_trio"], "nc": fmt(CAN["novas_da_casa"]), "nt3": fmt(CAN["novas_de_terceiros"]),
       "formal": CAN["hash_formal_previsto"][:16], "ent": fmt(CAN["entradas_do_hash"]),
       "lq": P["mudancas"]["linhas_que_imprimem"], "regras": P["mudancas"]["regras"], "trocas": P["mudancas"]["trocas"], "cabc": P["mudancas"]["cabecalho"],
       "nrec": nrec, "recsha": P["receita"]["sha256"][:16], "ncodt": ncod_t, "ncodm": ncod_m,
       "nfl": fmt(CAN["n_bandeiras"]), "e0": fmt(CAN["escada"][0]), "e1": fmt(CAN["escada"][1]),
       "pt": CAN["paginas"]["pt"][:16], "en": CAN["paginas"]["en"][:16], "nsec": nsec, "npt": CAN["paginas_p_igual_np"]["pt"][:16], "nen": CAN["paginas_p_igual_np"]["en"][:16],
       "l0": PD["linhas_antes"], "l1": PD["linhas_agora"], "ls": PD["saem"], "le": PD["entram"], "nart": CAN["trocas_do_artigo"],
       "isen": F43["isencao_sha256"][:16], "nf43": len(F43["nomes"]), "f43n": ", ".join("`%s`" % n for n in F43["nomes"]), "nf43c": len(F43["checks"]), "nsolta": nsolta,
       "nreg": len(E["registros_v419"]), "ens": os.path.basename(ens_p), "ga": G["n_artefatos"], "gt": G["termos_novos"],
       "rid": RR["rodada_id"], "cmin": RR["duracao_do_programa_s"] / 60.0, "rrc": RR["rc"], "cfn": os.path.basename(cc_p), "cv": CC["veredito"], "cok": CC["n_ok"], "cn": CC["n"],
       "antes": (" Antes dela, nesta versão: " + "; ".join(antes) + ". O que cada uma achou está no recibo do conferidor correspondente.") if antes else "",
       "nt": fmt(N["total"]["no_audit_no_trio"]), "nt0": fmt(N["total"]["teoremas_na_fonte_congelada"]), "ncb": fmt(N["total"]["com_bandeira"]), "npv": fmt(N["total"]["privados"]),
       "lan": sha(lan_b)[:16], "src": DL["derivado_de"], "src16": DL["fonte_sha256"][:16], "nsub": len(DL["substituicoes"]), "nocc": sum(x["vezes"] for x in DL["substituicoes"]),
       "palavra": palavra,
       "ndel": len(CAN["mudancas_de_proposito_em_registros_herdados"]),
       "delib": "; ".join(sh(d.get("o_que", "?")) for d in CAN["mudancas_de_proposito_em_registros_herdados"]),
       "nfer": DIF["n_ferramentas"], "nanc": DIF["n_substituicoes_ancoradas"],
       "comp": (" O compositor do handoff não é derivado: escreve-se depois do selo (consta de `nao_derivadas` no mesmo arquivo)."
                if "montar_handoff_e_linhagem_v419.py" in DIF.get("nao_derivadas", {}) else ""),
       "gate": CAN["gate_esperado"]}
marcadores = re.findall(r"<<GERENCIA_ESCREVE:[^>]*>>", txt)
if marcadores:
    print("REFUSED: %d marcador(es) <<GERENCIA_ESCREVE: ...>> no texto; a gerência escreve essas frases (nada foi gravado):" % len(marcadores))
    for i, mk in enumerate(marcadores, 1):
        print("  %d. %s" % (i, mk))
    raise SystemExit(3)
os.makedirs(at("revisao_gerencia"), exist_ok=True)
dst = at("revisao_gerencia\\REVISAO_DA_GERENCIA_%s.md" % REV)
assert not os.path.exists(dst), "the review already exists: it is never overwritten"
b = txt.encode("utf-8")
with open(dst + ".tmp", "wb") as fh:
    fh.write(b)
assert os.path.getsize(dst + ".tmp") == len(b)
os.replace(dst + ".tmp", dst)
print(os.path.basename(dst), len(b), "B", sha(b)[:16])

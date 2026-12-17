# -*- coding: utf-8 -*-
# DERIVED by hand (sonnet) from v417\escrever_revisao_da_gerencia_v417.py -- reviewed by the manager before use.
"""escrever_revisao_da_gerencia_v418.py -- writes the manager's own review of a frozen review package of the v418 (the review the
complete launcher reads under the author's order of 23/11/2026), with every number READ from the receipts of this candidate. Every file
it reads must be pinned by the frozen package and unchanged since (the review is of what the package froze). Refuses if any receipt is
not of the candidate the package froze, if the short run of this candidate did not end with TUDO_BATE (the author's condition of
16/12/2026), or if the review already exists (it is never overwritten). Modelled on v417\\escrever_revisao_da_gerencia_v417.py.
usage: python -I -B -X utf8 escrever_revisao_da_gerencia_v418.py <REV> <file with the author's order to launch, by bytes>"""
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
CAN = jp("CANDIDATO_v418.json")
S = CAN["sha256"]
assert sha(rd(CAN["candidato"])) == S and M["candidato_sha256"] == S, "the candidate on disk is not the one the package froze"
assert sha(rd(M["selo_v417"])) == M["selo_v417_sha256"], "the sealed v417 of Nós is not the one the package pinned"
for n in ("MANIFESTO_DADO_DA_RODADA_v418.json", "conferir_pos_rodada_v418.py"):
    pinned(n)                                                          # the launch chain, as frozen
lan_b = pinned("rodada_completa_v418.py")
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

# the sandbox pass the candidate pins: build, audit, flags
AUD, BLD = jp("kernel\\" + CAN["recibos_do_sandbox"]["audit"]), jp("kernel\\" + CAN["recibos_do_sandbox"]["build"])
assert BLD["rc"] == 0 and AUD["rc"] == 0 and not AUD["perdidas"] and not AUD["fora_do_trio"] and AUD["sorryAx_no_log"] == 0 and AUD.get("nao_lidas") == [], \
    "the sandbox pass is not clean"
assert (AUD["cobertura"] == CAN["cobertura"] and BLD["hash_formal_previsto"] == CAN["hash_formal_previsto"] and BLD["entradas_do_hash"] == CAN["entradas_do_hash"]
        and AUD["novas_da_casa"] == CAN["novas_da_casa"] and AUD["novas_de_terceiros"] == CAN["novas_de_terceiros"] == 0 and CAN["n_terceiros"] == 0), \
    "the receipts of the sandbox are not the numbers the candidate carries"
FL = jp("kernel\\FLAGS_v418.json")
assert (all(FL["checagens"].values()) and FL["log_sha256"] == AUD["log_sha256"] and FL["n_flags"] == len(FL["flags"]) == CAN["n_bandeiras"]
        and FL["escada"] == CAN["escada"] and FL["de_terceiros"] == 0), "the flags are not the ones the candidate carries"

# the house modules: the catalogue, the freeze of the pull requests, the manager's own modules
P = jp("PEDRAS_PRS_v418.json")
assert sha(pinned("PEDRAS_PRS_v418.json")) == CAN["pedras_v418_sha256"], "PEDRAS_PRS_v418.json is not the one the candidate was generated from"
assert [p["modulo"] for p in P["pedras"]] == CAN["pedras"] and not P.get("terceiros"), "the catalogue is not the module list of the candidate (or brings a third-party file)"
org = collections.Counter(p["origem"] for p in P["pedras"])
assert sum(org.values()) == len(CAN["pedras"]) == len(P["pedras"]) and all(re.fullmatch(r"pr\d+", k) or k == "gerencia" for k in org), org
assert sha(pinned(P["instantaneo"] + "\\MANIFESTO_PRS.json")) == P["manifesto_sha256"], "the freeze of the pull requests is not the one the catalogue names"
assert CAN["fora_do_candidato"] == (P.get("fora_do_candidato") or {}) and CAN["imports_trocados"] == (P.get("imports_trocados") or {})
MG = jp("gerencia_v418\\MANIFESTO_GERENCIA_v418.json")
assert sha(pinned("gerencia_v418\\MANIFESTO_GERENCIA_v418.json")) == P["gerencia"]["sha256"], "the manager's manifest is not the one the catalogue names"
assert org.get("gerencia", 0) == len(MG["modulos"]) and sorted(m["rel"] for m in MG["modulos"]) == sorted(P["gerencia"]["modulos"])
for m in MG["modulos"]:
    ped = [p for p in P["pedras"] if p["rel"] == m["rel"] and p["origem"] == "gerencia"]
    assert (len(ped) == 1 and ped[0]["sha256_congelada"] == m["sha256"] == sha(pinned("gerencia_v418\\" + m["rel"].replace("/", "\\")))
            and ped[0]["teoremas"] == m["teoremas"]), ("the manager's module is not the one the catalogue freezes", m["rel"])
    assert set(m["compilacao"]["axiomas"]) <= TRIO and m["compilacao"]["ultima_linha"].startswith("rc=0"), ("the manager's module did not compile clean", m["rel"])
prs = sorted({int(k[2:]) for k in org if k.startswith("pr")})
ng = org.get("gerencia", 0)
RC = jp("REVISAO_PROPOSTA_COMENTARIOS_v418.json")
interp = [k for k, v in RC["decisoes"].items() if "reescrita interpretativa" in v]
# the last bound of the author (his word of 16/12, by bytes): three modules of the PR 1 that came after the proposal of the comments was reviewed;
# the table entries for their comments were written by the manager, outside that proposal (the gate of the assembler checks them like the others)
COTA_MODS = ("OACEAEsperancaCondicional", "OCustoGeometricoDoZeroAbsoluto", "AFormulaPrimitiva")
FALA_COTA = os.path.join(CUN, "OPERADOR_16dez_sim_vamos_pausar_o_treino_enquanto_rodamos_a_v418_antes_estou_fazendo_a_ultima_cota_no_pr_embutir_tudo_nesta_versao_verbatim.txt")
FALA_FIM = os.path.join(CUN, "OPERADOR_16dez_pode_finalizar_a_v418_acho_que_ja_colocamos_tudo_do_pr_confirme_nada_a_acrescentar_prossiga_com_tudo_verbatim.txt")
assert all(m in CAN["pedras"] for m in COTA_MODS), "a module of the last bound is not in the candidate"
TBL = jp("trocas_v418.json")["trocas"]
cota_tab = {m: len(TBL[m]) for m in COTA_MODS if m in TBL}
assert all(m not in RC["decisoes"] for m in COTA_MODS), "a module of the last bound is in the reviewed proposal: the sentence of item 3 would be false"

# the page, in the form the candidate pinned: three readings by script
pg = {k: pinned(n) for k, n in (("pt", "o_que_fica_claro_v418\\O_QUE_FICA_CLARO_v418.md"), ("en", "o_que_fica_claro_v418\\O_QUE_FICA_CLARO_v418_en.md"),
                                 ("npt", "o_que_fica_claro_v418\\P_IGUAL_NP_v418.md"), ("nen", "o_que_fica_claro_v418\\P_IGUAL_NP_v418_en.md"))}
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
# the phrase guard the program applies to its article section (the crossing of the v417) and the portao of text of G1, rule 2, run
# again by this review over the four pages the candidate pinned
pinned("conferir_guarda_pagina_v418.py")
GP = [at("o_que_fica_claro_v418\\" + n) for n in ("O_QUE_FICA_CLARO_v418.md", "O_QUE_FICA_CLARO_v418_en.md", "P_IGUAL_NP_v418.md", "P_IGUAL_NP_v418_en.md")]
gr = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", at("conferir_guarda_pagina_v418.py")] + GP, capture_output=True)
gl = [x for x in gr.stdout.decode("utf-8").splitlines() if x.startswith("== ")]
assert gr.returncode == 0 and len(gl) == 4 and all(x.endswith("guarda 0 | portao 0") for x in gl), \
    ("the phrase guard or the portao refuses a page", gr.stdout.decode("utf-8")[-800:], gr.stderr.decode("utf-8")[-400:])

# the checks of the candidate: dry rehearsal, private guard, «nothing was lost»
ens = sorted(p for p in glob.glob(at("ENSAIO_A_SECO_v418_*.json")) if json.loads(pinned(rel(p))).get("candidato_sha256") == S)
assert ens, "there is no dry rehearsal of this candidate"
ens_p = ens[-1]
E = json.loads(pinned(rel(ens_p)))
assert E["passou"] is True
assert all(v["all_verified"] is True for k in ("registros_v414", "registros_v415", "registros_v416", "registros_v417", "registros_v418") for v in E[k].values())
assert sorted(E["registros_v418"]) == sorted(CAN["registros_v418"]) and len(E["artigo"]) == 2 and all(v.get("pdf") is True for v in E["artigo"].values())
G = jp("GUARDA_PRIVADA_v418_pre.json")
assert G["candidato_sha256"] == S and G["fase"] == "pre" and G["termos_novos"] == 0
N = jp("NADA_SE_PERDEU_v418.json")
assert N["candidato_sha256"] == S and N["nada_se_perdeu"] is True and N["terceiros"]["arquivos"] == 0
assert (N["total"]["no_audit_no_trio"] == N["total"]["teoremas_na_fonte_congelada"] and N["total"]["com_bandeira"] == N["total"]["bandeira_no_candidato"]
        and N["total"]["com_bandeira"] + N["total"]["privados"] == N["total"]["teoremas_na_fonte_congelada"]), "the «nothing was lost» receipt does not add up"

# the short run of this candidate (the author's condition of 16/12/2026) and the earlier ones of this version
rods = sorted((p for p in glob.glob(at("RODADA_ENSAIO_v418_*.json")) if re.search(r"_[0-9a-f]{32}\.json$", p)), key=os.path.getmtime)
RUNS = [(p, json.loads(pinned(rel(p)))) for p in rods]
mine = [(p, o) for p, o in RUNS if o.get("candidato_sha256") == S]
assert mine, "there is no rehearsal run of this candidate"
rr_p, RR = max(mine, key=lambda x: os.path.getmtime(x[0]))
CFS = [(p, json.loads(pinned(rel(p)))) for p in sorted(glob.glob(at("CONFERENCIA_POS_RODADA_ENSAIO_v418_*.json")))]
assert CFS, "there is no checker receipt of the rehearsal run"
cc_p, CC = CFS[-1]
regs = lambda c: {x["detalhe"].get("registro") for x in c.get("checagens", []) if isinstance(x.get("detalhe"), dict)}
assert (CC.get("modo") == "INTERMEDIARIA_ENSAIO" and CC["veredito"] == "TUDO_BATE" and CC["n"] > 0 and CC["n_ok"] == CC["n"] and all(x["ok"] is True for x in CC["checagens"])
        and os.path.getmtime(cc_p) >= os.path.getmtime(rr_p) and os.path.basename(rr_p) in regs(CC)), \
    "the newest checker receipt of the rehearsal does not say TUDO_BATE for the newest rehearsal run of this candidate"
assert is0(RR["rc"]) and is0(RR["rc_final_do_lancador"]) and RR["modo"] == "INTERMEDIARIA" and RR["selo_v417_sha256"] == M["selo_v417_sha256"]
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
DIF = jp("CADEIA_v418_DIFERENCAS.json")
DL = DIF["ferramentas"]["rodada_completa_v418.py"]
assert DL["sha256"] == sha(lan_b), "the launcher is not the one the derivation record describes (derive again)"
src = os.path.join(os.path.dirname(HERE), *DL["derivado_de"].split("\\"))
assert sha(rd(src)) == DL["fonte_sha256"], "the v417 launcher changed since the derivation"
sh = lambda s: s if len(s) <= 120 else s[:117] + "..."
if fixa:
    palavra = "a forma fixa «1: concordo» (por bytes: `%s`, sha16 `%s`), com a pergunta 1 e a decisão CONCORDA no recibo." % (os.path.basename(FALA), sha(fala)[:16])
else:
    assert os.path.isfile(FALA_COTA) and os.path.isfile(FALA_FIM), "a word of the author of the last bound is not on disk"
    fala_cota, fala_fim = rd(FALA_COTA), rd(FALA_FIM)
    palavra = ("a de 16/12/2026, por bytes (`%s`, sha16 `%s`): «%s». Ela responde à pergunta da gerência de 16/12: tratar o custo como fechado com o módulo do PR 1 "
               "em `d9b6e86b` e lançar a completa se a curta bater. A mesma fala manda provar o piso no kernel: o que a gerência entrega para isso é o que o item 2 diz dos "
               "módulos dela. Depois, no mesmo dia, o autor escreveu, por bytes (`%s`, sha16 `%s`): «%s». E por fim (`%s`, sha16 `%s`): «%s». O catálogo deste "
               "candidato traz o PR 1 em `%s`, com os três módulos da última cota (%s), compilados na caixa; as cabeças das oito PRs no remoto foram lidas iguais às do "
               "congelamento depois dessa última fala. O lançador pina pelo hash os bytes da fala de lançar; o recibo da palavra pina também os da última cota e os da "
               "fala de finalizar. A forma fixa «1: concordo» não foi pedida. A condição dele é a do item 9: o pacote recusa sem o recibo TUDO_BATE da rodada curta deste candidato."
               % (os.path.basename(FALA), sha(fala)[:16], fala.decode("utf-8").strip(), os.path.basename(FALA_COTA), sha(fala_cota)[:16],
                  fala_cota.decode("utf-8").strip(), os.path.basename(FALA_FIM), sha(fala_fim)[:16], fala_fim.decode("utf-8").strip(),
                  P["cabecas"]["1"][:8], ", ".join("`%s`" % m for m in COTA_MODS)))

txt = """%(MV)s
CANDIDATO: %(S)s

# Revisão da gerência do pacote %(REV)s da v418

Por ordem do autor de 23/11/2026 (bytes em `work\\cunhagens_13out\\`, sha16 `%(osha)s`, a ordem que o lançador pina): a gerência revisa até ficar certo. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar, e é feita pela gerência (ordem de 25/11/2026). Esta é a revisão do pacote de lançamento da rodada completa.

## O que foi conferido, com o número lido do arquivo

1. **O candidato:** `um.py` sha256 `%(S)s` (%(bytes)s B), gerado da v417 selada (`um.py` sha16 `%(b16)s`) por %(rem)d remendos ancorados; o gerador recusa mudança fora da lista declarada.
2. **O kernel:** %(nm)d módulos novos da casa: %(npr)d dos pull requests do autor em `the_boundary` (%(porpr)s; congelados por bytes em `%(inst)s`, manifesto sha16 `%(msha)s`; pontas lidas: %(cab)s) e %(ng)d da gerência (%(gm)s). Nenhum arquivo de terceiros novo: a biblioteca pública da v417 vem herdada da base selada, sem mudança e sem bandeira. Ficam fora do candidato %(nfora)d retratos de oficina que repetem nomes de módulos verdadeiros (`fora_do_candidato` em `PEDRAS_PRS_v418.json`, cada um com o motivo), e %(nimp)d troca de import é declarada (`imports_trocados`). Na caixa (passagem `%(pass)s`): %(decl)s declarações, %(thm)s teoremas, %(fora)d fora dos três axiomas; novas da casa %(nc)s, de terceiros %(nt3)s; hash formal `%(formal)s`, %(ent)s entradas.
3. **As formas limpas dos módulos dos pull requests:** a forma integrada é a fonte congelada sem as linhas que imprimem na compilação (%(lq)d linhas); a limpa é o mesmo código, e só os comentários mudam, por %(regras)d regras mecânicas e %(trocas)d trocas escritas lendo cada comentário; o portão do montador confere que a limpa e a integrada têm o mesmo código e que nenhuma palavra do processo sobra num comentário (o catálogo só se grava quando todo módulo passa). A proposta do agente para as trocas foi revista par a par pela gerência (`REVISAO_PROPOSTA_COMENTARIOS_v418.json`): %(ac)d aceitas, %(re)d reescritas, %(su)d substituídas, %(no)d novas, com %(nd)d decisões registradas; `conferir_proposta_comentarios_v418.py` confere, sem gravar recibo, que o código fora dos comentários fica igual byte a byte.%(interp)s%(cota)s
4. **As bandeiras:** %(nfl)s, pela pertença ao módulo de origem, nenhuma em arquivo de terceiros; escada %(e0)s → %(e1)s.
5. **A página:** PT `%(pt)s` e EN `%(en)s` (as que o candidato pinou), %(nsec)d seções. O portão de forma da casa é `conferir_pagina_v418.py`; esta revisão refez três leituras por script sobre a página final: todo módulo da casa (%(nm)d) é nomeado nas duas línguas, as duas têm o mesmo número de seções e os mesmos nomes entre crases. As frases foram escritas a partir dos enunciados lidos nas fontes; a conferência por script garante que cada módulo é nomeado, não que cada frase diga exatamente o enunciado. As leituras do autor entram como definição, cada uma ao lado do termo, com o limite dito onde o termo prova menos. A seção própria da computação (P = nP): PT `%(npt)s`, EN `%(nen)s`; no artigo ela passa de %(l0)d para %(l1)d linhas em português (saem %(ls)d, entram %(le)d). Frases do artigo herdado que o kernel desta versão torna falsas: %(nart)d trocas (`TROCAS_DO_ARTIGO_v418.json`), cada uma com a razão e a declaração do kernel que sustenta a frase nova (o gerador recusa sem elas). Esta revisão passou de novo, sobre as quatro páginas pinadas, a guarda de frases herdada, a que o programa aplica à seção do artigo, e o portão de texto da G1 (`conferir_guarda_pagina_v418.py`): zero violação e nenhuma frase com «provada» ou «proved» sem palavra de estatuto.
6. **A guarda de frases:** a herdada da v417. A regra herdada da v409 que exigia duas ressalvas em todo trecho com a palavra «oráculo» era da gerência, não do autor (ele o disse em 13/12/2026, por bytes); desde a v417 ela está estreitada: o trecho que só nega o oráculo, ou só nomeia um termo do kernel, não deve as ressalvas; o que afirma um oráculo continua devendo. Nos registros novos da v418 o gerador põe as checagens herdadas h7 e h8 (zero violação; mais de zero unidades examinadas), que o ensaio a seco confere: %(nreg)d registros novos verificados.
7. **O ensaio a seco:** `%(ens)s`: todos os registros selam; artigo em PDF em português e em inglês.
8. **A guarda privada (fase pré):** %(ga)d artefatos, %(gt)d termo(s) novo(s).
9. **A rodada curta (o ensaio, nunca instalado):** `%(rid)s`, do Um ao selo em %(cmin).0f min, código %(rrc)s; o conferidor (recibo `%(cfn)s`) diz %(cv)s, %(cok)d de %(cn)d. É a condição do autor de 16/12/2026, «depois de rodar a curta e tudo bater»: o pacote só se congelou depois desse recibo, ligado a esta rodada pelo registro que ele nomeia.%(antes)s
10. **Nada se perdeu:** %(nt)s de %(nt0)s teoremas das fontes congeladas da casa estão no kernel do candidato, só com os três axiomas; %(ncb)s têm a sua bandeira e %(npv)s são privados (estão no relatório de axiomas, sem bandeira). Arquivos de terceiros novos: nenhum.
11. **O lançador:** `rodada_completa_v418.py` sha16 `%(lan)s`, derivado do lançador completo da v417 (`%(src)s`, sha16 `%(src16)s`) por %(nsub)d trocas contadas, %(nocc)d ocorrências (em `CADEIA_v418_DIFERENCAS.json`): os nomes da versão, a base selada (v417) e a palavra de lançamento de 16/12 (o pino dos bytes dele, o rótulo da decisão do recibo, a mensagem de recusa e o registro da rodada).
12. **A palavra do autor:** %(palavra)s
13. **Mudanças de propósito em registros e dados herdados:** %(ndel)d, cada uma com o que mudou, de onde e para onde, no candidato: %(delib)s.

## O que esta revisão não cobre

- As provas dos módulos (os dos pull requests do autor e o da gerência) não foram lidas linha a linha: quem as confere é o kernel do Lean, na caixa e de novo na rodada. A gerência leu os enunciados dos teoremas que a página cita.
- Os módulos dos pull requests entram congelados por bytes nas pontas lidas no congelamento (`%(inst)s`); esta revisão não relê o remoto. A limpeza dos comentários é da gerência: o autor não a revisou, e o que ele quiser mudar entra na versão seguinte ou numa rodada nova, por ordem dele.
- A biblioteca de terceiros da v417 vem herdada: não foi revisada por dentro nesta revisão.
- A página em inglês é tradução da gerência.
- O autor não leu a página na forma final: as leituras dele entram por bytes.
- A bateria de testes do lançador da v417 não foi repetida para o da v418; a lógica é a mesma, e as trocas estão contadas.
- A rodada completa: o kernel do zero, o autoteste, o pilar e os ritos recalculados são o que ela faz e a curta não faz.
- A cadeia de depois da rodada (os diffs, a guarda privada da fase pós, o instalador e a revisão final) é derivada da v417 por `derivar_cadeia_v418.py`: %(nfer)d ferramentas, %(nanc)d trocas ancoradas (`CADEIA_v418_DIFERENCAS.json`).%(comp)s O instalador só roda depois de o conferidor dizer que tudo bate.
- Nada nesta revisão move o gate: o veredito esperado no candidato é o da base selada, `%(gate)s`.
""" % {"MV": MV, "S": S, "REV": REV, "osha": ORD_SHA[:16], "bytes": fmt(CAN["bytes"]), "b16": CAN["base_sha256"][:16], "rem": CAN["n_remendos"],
       "nm": len(CAN["pedras"]), "npr": len(CAN["pedras"]) - ng,
       "porpr": ", ".join("%d do PR %d" % (org["pr%d" % n], n) for n in prs), "inst": P["instantaneo"], "msha": P["manifesto_sha256"][:16],
       "cab": ", ".join("PR %d em %s" % (n, P["cabecas"][str(n)][:8]) for n in prs), "ng": ng,
       "gm": "; ".join("`%s`, %d teoremas, compilado pela gerência no sandbox da caixa (%s), só com os três axiomas" % (m["modulo"], m["teoremas"], m["compilacao"]["ultima_linha"])
                       for m in MG["modulos"]),
       "nfora": len(CAN["fora_do_candidato"]), "nimp": sum(len(v) for v in CAN["imports_trocados"].values()),
       "pass": os.path.basename(CAN["recibos_do_sandbox"]["build"])[-20:-5], "decl": fmt(CAN["cobertura"]["decl"]), "thm": fmt(CAN["cobertura"]["thm"]),
       "fora": CAN["cobertura"]["fora_do_trio"], "nc": fmt(CAN["novas_da_casa"]), "nt3": fmt(CAN["novas_de_terceiros"]),
       "formal": CAN["hash_formal_previsto"][:16], "ent": fmt(CAN["entradas_do_hash"]),
       "lq": P["mudancas"]["linhas_que_imprimem"], "regras": P["mudancas"]["regras"], "trocas": P["mudancas"]["trocas"],
       "ac": RC["aceitas_do_agente"], "re": RC["reescritas"], "su": RC["substituidas"], "no": RC["novas"], "nd": len(RC["decisoes"]),
       "interp": (" As reescritas interpretativas da gerência (%s) ficam para o autor conferir." % ", ".join("`%s`" % k for k in interp)) if interp else "",
       "cota": (" Os três módulos da última cota do autor (%s) vieram depois dessa revisão da proposta: as trocas dos comentários deles (%s) foram escritas pela "
                "gerência fora da proposta, e o portão do montador as confere como as outras; o cabeçalho que dizia candidato, versão e data perde essas marcas, "
                "e a fala do autor vira «Leitura [ONTO]:», com as palavras dele sem aspas." % (", ".join("`%s`" % m for m in COTA_MODS),
                                                                                                "; ".join("%d em `%s`" % (n, m) for m, n in cota_tab.items()) or "nenhuma")),
       "nfl": fmt(CAN["n_bandeiras"]), "e0": fmt(CAN["escada"][0]), "e1": fmt(CAN["escada"][1]),
       "pt": CAN["paginas"]["pt"][:16], "en": CAN["paginas"]["en"][:16], "nsec": nsec, "npt": CAN["paginas_p_igual_np"]["pt"][:16], "nen": CAN["paginas_p_igual_np"]["en"][:16],
       "l0": PD["linhas_antes"], "l1": PD["linhas_agora"], "ls": PD["saem"], "le": PD["entram"], "nart": CAN["trocas_do_artigo"],
       "nreg": len(E["registros_v418"]), "ens": os.path.basename(ens_p), "ga": G["n_artefatos"], "gt": G["termos_novos"],
       "rid": RR["rodada_id"], "cmin": RR["duracao_do_programa_s"] / 60.0, "rrc": RR["rc"], "cfn": os.path.basename(cc_p), "cv": CC["veredito"], "cok": CC["n_ok"], "cn": CC["n"],
       "antes": (" Antes dela, nesta versão: " + "; ".join(antes) + ". O que cada uma achou está no recibo do conferidor correspondente.") if antes else "",
       "nt": fmt(N["total"]["no_audit_no_trio"]), "nt0": fmt(N["total"]["teoremas_na_fonte_congelada"]), "ncb": fmt(N["total"]["com_bandeira"]), "npv": fmt(N["total"]["privados"]),
       "lan": sha(lan_b)[:16], "src": DL["derivado_de"], "src16": DL["fonte_sha256"][:16], "nsub": len(DL["substituicoes"]), "nocc": sum(x["vezes"] for x in DL["substituicoes"]),
       "palavra": palavra,
       "ndel": len(CAN["mudancas_de_proposito_em_registros_herdados"]),
       "delib": "; ".join(sh(d.get("o_que", "?")) for d in CAN["mudancas_de_proposito_em_registros_herdados"]),
       "nfer": DIF["n_ferramentas"], "nanc": DIF["n_substituicoes_ancoradas"],
       "comp": (" O compositor do handoff não é derivado: escreve-se depois do selo (consta de `nao_derivadas` no mesmo arquivo)."
                if "montar_handoff_e_linhagem_v418.py" in DIF.get("nao_derivadas", {}) else ""),
       "gate": CAN["gate_esperado"]}
os.makedirs(at("revisao_gerencia"), exist_ok=True)
dst = at("revisao_gerencia\\REVISAO_DA_GERENCIA_%s.md" % REV)
assert not os.path.exists(dst), "the review already exists: it is never overwritten"
b = txt.encode("utf-8")
with open(dst + ".tmp", "wb") as fh:
    fh.write(b)
assert os.path.getsize(dst + ".tmp") == len(b)
os.replace(dst + ".tmp", dst)
print(os.path.basename(dst), len(b), "B", sha(b)[:16])

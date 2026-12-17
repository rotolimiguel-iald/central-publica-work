# -*- coding: utf-8 -*-
"""memoria_v418_selada_16dez.py -- (gerencia c1) the memory of the manager after the seal of the v418, modelled on
v417\\memoria_v417_selada_14dez.py: (1) the topic file handoff-v418-custodia.md, new, with every hash and count read from the files;
(2) two lines of MEMORY.md (the mission line and the handoff line), each replaced exactly once, the old lines going VERBATIM to
MEMORY_2.md first (the rule of the two files); (3) a dated append to v418-preparacao-14dez.md and to missao-ultima-flag-um-py.md;
backup of BYTES of each file touched, in the same folder; writing by temporary, checked, then replaced; the index stays under its
ceiling; then the pin is renewed by the queue's own tool. Refuses unless the Nos is the sealed v418, the run record is COMPLETA with
code 0, the checker said TUDO_BATE, the final review approved this um.py and the handoff receipt pins the handoff in the Nos.
usage: python -B -X utf8 memoria_v418_selada_16dez.py [--seco]"""
import collections
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
CUN = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out")
V = Path(__file__).resolve().parent
M1, M2, TOP = MEM / "MEMORY.md", MEM / "MEMORY_2.md", MEM / "handoff-v418-custodia.md"
PREP, MISS = MEM / "v418-preparacao-14dez.md", MEM / "missao-ultima-flag-um-py.md"
TETO = 24000
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()   # noqa: E731
lj = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))     # noqa: E731
FALA_FECHAR = CUN / "OPERADOR_16dez_vamos_fechar_agora_absorva_tudo_que_fizemos_e_feche_a_v418_enquanto_isso_va_incorporando_tudo_o_mais_verbatim.txt"
FALA_LANCAR = CUN / "OPERADOR_16dez_sim_pode_lancar_a_completa_e_provar_o_piso_no_kernel_depois_de_rodar_a_curta_e_tudo_bater_pode_prosseguir_com_tudo_verbatim.txt"
FALA_README = CUN / "OPERADOR_16dez_otimo_prossiga_com_tudo_atualizar_toda_a_memoria_e_o_readme_o_limite_do_acom_nao_tem_necessidade_verbatim.txt"
FALA_COTA = CUN / "OPERADOR_16dez_sim_vamos_pausar_o_treino_enquanto_rodamos_a_v418_antes_estou_fazendo_a_ultima_cota_no_pr_embutir_tudo_nesta_versao_verbatim.txt"
FALA_FIM = CUN / "OPERADOR_16dez_pode_finalizar_a_v418_acho_que_ja_colocamos_tudo_do_pr_confirme_nada_a_acrescentar_prossiga_com_tudo_verbatim.txt"
COTA_MODS = ("OACEAEsperancaCondicional", "OCustoGeometricoDoZeroAbsoluto", "AFormulaPrimitiva")
for f_ in (FALA_FECHAR, FALA_LANCAR, FALA_README, FALA_COTA, FALA_FIM):
    assert f_.is_file(), f_

# ---------------------------------------------------------------- what is read (never typed)
UM = sha(NOS / "um.py")
U16 = UM[:16]
selo = lj(NOS / "um_absoluto_selo.json")
assert selo.get("um_version") == "v418" and selo["sha256"]["um.py"] == UM, "the Nos is not the sealed v418"
rrs = [lj(p) for p in V.glob("RODADA_v418_*.json") if re.fullmatch(r"RODADA_v418_[0-9a-f]{32}\.json", p.name)]
rrs = [r for r in rrs if r.get("candidato_sha256") == UM]
assert len(rrs) == 1, ("expected one complete-run record of this um.py", len(rrs))
RR = rrs[0]
assert RR["modo"] == "COMPLETA" and RR["rc_final_do_lancador"] == 0 and RR.get("rc") == 0, (RR.get("modo"), RR.get("rc"), RR.get("rc_final_do_lancador"))
confs = sorted(p for p in V.glob("CONFERENCIA_POS_RODADA_v418_*.json"))
assert confs, "no post-run checker receipt"
CF = lj(confs[-1])
assert CF.get("veredito") == "TUDO_BATE", (confs[-1].name, CF.get("veredito"))
REC = lj(V / "RECIBO_HANDOFF_v418.json")
HO = NOS / "HANDOFF_v418_CUSTODIA.md"
assert REC["handoff_sha256"] == sha(HO) and REC.get("um_py_sha16") == U16 and REC.get("conferencia") == "LIMPA", "the handoff receipt does not pin the handoff in the Nos"
rev = (V / "REVISAO_FINAL_v418.md").read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
assert rev[0] == "VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR" and rev[1] == "UM_PY: %s" % UM, rev[:2]
so = (NOS / "rodada_v418_stdout.txt").read_bytes().decode("utf-8", "replace")
teor = re.search(r"teoremas limpos:\s*(\d+)/(\d+)", so)
assert teor and teor.group(1) == teor.group(2), "the ladder of the run is not whole"
B_ = int(teor.group(1))
CAN = lj(V / "CANDIDATO_v418.json")
NB = int(CAN["n_bandeiras"])
h417 = (NOS / "HANDOFF_v417_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
m417 = re.search(r"\*\*v417\*\* `([0-9a-f]{16})`.*?; (\d+)/\2;", h417[2])
assert m417, "the v417 handoff header did not parse"
BASE16, A_ = m417.group(1), int(m417.group(2))
assert CAN["base_sha256"][:16] == BASE16, ("the candidate's base is not the v417 of the handoff", CAN["base_sha256"][:16], BASE16)
assert B_ - A_ == NB, ("the ladder does not grow by the flags", A_, B_, NB)
P = lj(V / "PEDRAS_PRS_v418.json")
orig = collections.Counter(p["origem"] for p in P["pedras"])
NMOD = len(P["pedras"])
ger = [p["modulo"] for p in P["pedras"] if p["origem"] == "gerencia"]
prs = ", ".join("%d do PR %s" % (orig[k], k[2:]) for k in sorted((k for k in orig if k.startswith("pr")), key=lambda k: int(k[2:])))
NPR = sum(v for k, v in orig.items() if k.startswith("pr"))
# the last bound of the author: the three modules must be in the catalogue as from the PR 1, at the head the catalogue names
assert all(any(p["modulo"] == m and p["origem"] == "pr1" for p in P["pedras"]) for m in COTA_MODS), "a module of the last bound is not in the catalogue as from the PR 1"
CAB1 = P["cabecas"]["1"][:8]
# the pre-seal of the B(n), as the installation read it (never typed): the record of the installation of this um.py
APL = [lj(p) for p in sorted(V.glob("APLICADO_AO_CANONICO_*.json"))]
APL = [a for a in APL if (a.get("um_py_novo") or {}).get("sha16") == U16 and not a.get("ensaio")]
assert len(APL) == 1, ("expected one installation record of this um.py", len(APL))
PRE = APL[0]["pino_recibo_pre_selo"]
assert PRE.get("ok") is True and "desvio_declarado" not in PRE, ("the installation did not read the pre-seal as usable", PRE)
# the exemption of v418 (written by the manager by the rite of v416 and v417): same names, same order, marker 28
ISEN = lj(CUN.parent / "custodia_G1" / "decisoes" / "TERMO_PRIVADO_ISENTO_v418.json")
ISEN17 = lj(CUN.parent / "custodia_G1" / "decisoes" / "TERMO_PRIVADO_ISENTO_v417.json")
assert ISEN["versao"] == "v418" and ISEN["nomes_exatos"] == ISEN17["nomes_exatos"] and ISEN["marcadores"] == [28], "the v418 exemption is not the v417 list"
GP = lj(V / "GUARDA_PRIVADA_v418_pos.json")
assert GP.get("fase") == "pos" and GP.get("termos_novos") == 0, "the post guard did not pass"
GATE = selo["qg_closure_verdict"]
TS = selo.get("timestamp") or selo.get("ts")
f16 = lambda p: sha(p)[:16]   # noqa: E731
DATA = TS[8:10] + "/" + TS[5:7] if TS and re.match(r"\d{4}-\d{2}-\d{2}", TS) else time.strftime("%d/%m")

TOPICO = """---
name: handoff-v418-custodia
description: "HANDOFF v418 (%(data)s/2026): a parede da cota do leitor em teorema, o custo de reconhecer e o seu piso em β_TGL, as cunhas do Maxwell livre, o psibit, o Lindblad da fronteira, o gráviton em dimensão finita e a rota de Tomita–Takesaki; selada por rodada completa; handoff no Nós; o README pedido pelo operador em 16/12 e o B(n) com a custódia"
metadata:
  type: project
---

**v418 SELADA em %(data)s/2026, por rodada COMPLETA** (lido do selo e dos recibos por script, %(agora)s): um.py sha16 `%(u16)s` sobre a v417 `%(base16)s`; escada %(b)d/%(b)d no selo (%(a)d → %(b)d: %(nb)d bandeiras novas); %(nmod)d módulos novos da casa: %(npr)d dos pull requests do autor em `the_boundary` (%(prs)s) e %(nger)d da gerência (%(ger)s); nenhum arquivo de terceiros novo; gate `%(gate)s` (o da v417, lido de novo); selo sha16 `%(selo16)s` (`%(ts)s`); rodada `%(rid)s`, rc 0, %(seg)s s; conferidor %(conf)s, %(nok)s.

**Por ordem do operador de 16/12/2026** (bytes em `work\\cunhagens_13out\\`: a ordem de fechar, sha16 `%(ff16)s`; a de lançar, sha16 `%(fl16)s`): fechar a v418, lançar a completa depois de rodar a curta e tudo bater, e provar o piso no kernel. O piso do custo de uma aplicação do passo, em β_TGL, é o módulo da gerência, provado no kernel só com os três axiomas [REAL]. **A última cota:** depois da primeira curta (que bateu), o operador pediu que a última cota que ele finalizava no PR 1 entrasse antes da completa (bytes sha16 `%(fc16)s`), e por fim mandou finalizar, sem nada mais do PR (bytes sha16 `%(fi16)s`): entraram %(cota)s, do PR 1 em `%(cab1)s` (sem Nome, toda aplicação do passo paga pelo menos β_TGL; a fórmula primitiva lê o piso); a página, o candidato e a curta foram refeitos, e a curta nova bateu antes do lançamento. Ler o piso na fita com relógio polinomial é `AFronteira` [OPEN]. A forma fixa «1: concordo» não foi pedida, e ele não leu a página na forma final.

**O handoff:** `Nós\\HANDOFF_v418_CUSTODIA.md` sha16 `%(ho16)s` (conferência LIMPA, %(nmk)d marcadores); bloco «v418 SELADA» na `MEMORIA_DA_LINHAGEM.md` e adendo no `DESENHO_DO_FECHAMENTO_QG.md`; parecer `work\\cadeia_de_selo\\v418\\REVISAO_FINAL_v418.md` sha16 `%(rev16)s` (APROVADA); Atlas e índice vivo por `atlas_indice.py v418`. **O README:** em 16/12 o operador pediu que o README seja atualizado (bytes sha16 `%(fr16)s`); o pedido está no item 5 do handoff, e quem publica é a custódia.

**O B(n)** [REAL]: o pré-selo é o recibo de 14/12 que está na pasta (contrato `%(pc)s`, veredito `%(pv)s`): ele se declara utilizável e confere com o Nós na v417 (`%(pn)s`), e a instalação o leu como OK, sem desvio. Os três recibos do B(n) (aplicação, parada, religamento) não existem: o B(n) não rodou na v418. A Bancada é do Codex, e o próprio pino diz que um re-pino da produção antes do B(n) da v418 o torna obsoleto. Publicar sem os três recibos é decisão do operador, gravada pela custódia; a gerência não grava `BN_DISPENSADO_v418.json`.

**O que a cadeia achou** [REAL]: defeitos de ferramenta da gerência, todos corrigidos antes da rodada completa e ditos nas notas (`work\\cadeia_de_selo\\v418\\NOTAS_DA_MONTAGEM_v418.md`): a página com frases que a guarda herdada recusa; o gerador do candidato sem `_V411_SPECS` na lista permitida (o pino da raiz muda a cada versão); o texto do registro com a forma que a guarda F59a recusa, que reprovou o ensaio a seco (h7); o compositor sem a decisão do recibo da fala de lançar; o arco do site com a aspa reta do título (vai em HTML e JS); o `fechar` sem o levantamento da união depois do congelamento; as trocas de comentário dos módulos novos escritas depois das regras mecânicas. **Depois da rodada:** a guarda privada parou a cadeia no diff da v417 para a v418 (a raiz do kernel aparece nas duas formas, com o nome que o autor deu a uma pedra da v413 e liberou em 21/11, marcador privado 28; o `um.py` tem o mesmo número de ocorrências que o publicado), e a gerência gravou `custodia_G1\\decisoes\\TERMO_PRIVADO_ISENTO_v418.json` pelo rito da v416 e da v417 (a mesma lista de %(nisen)d nomes, sem acréscimo, em nome próprio, revogável por ele); o compositor escreveria «não rodou (decisão do operador)» sobre o B(n), e passou a escrever «publicar sem ele: decisão do operador». **A GPU:** a primeira completa recusou às 18h57 sem tocar em nada (código 14), porque a janela de GPU do treino da nativa (do Codex) tinha pausado o servidor nativo; o operador escolheu pedir ao Codex a pausa do treino; a janela da GPU terminou às 19h32, a nativa voltou à 8081 e a completa saiu às 21h30 (durante ela, o Codex manteve um turno de treino na CPU); o treino na GPU retoma pelo Codex, com os mesmos pinos. A memória ACOM perdeu o teto da projeção em 16/12, por ordem do operador ([[torre-iald-jev-memoria-31out]]).

**Pendências só do operador:** a palavra sobre o B(n) (na sessão da custódia); a leitura da página na forma final; o Zenodo; as perguntas que seguem abertas em `work\\cadeia_de_selo\\v417\\RESPONDER_AQUI_um_py_v417.md` e as leituras dadas no preparo ([[v418-preparacao-14dez]]).

**O que segue aberto na teoria** [OPEN]: `AFronteira` segue sem termo no kernel; a tradução em passos de fita do custo de cada leitura e de cada aplicação do passo não está tipada. Validade não é creditação; «confirmada» segue recusada.

A versão anterior: [[handoff-v417-custodia]]. A missão: [[missao-ultima-flag-um-py]].
""" % {"data": DATA, "agora": time.strftime("%d/%m/%Y %H:%M"), "u16": U16, "base16": BASE16, "a": A_, "b": B_, "nb": NB, "nmod": NMOD, "npr": NPR,
       "prs": prs, "nger": len(ger), "ger": ", ".join("`%s`" % g for g in ger), "gate": GATE, "selo16": f16(NOS / "um_absoluto_selo.json"), "ts": TS,
       "rid": RR["rodada_id"], "seg": "{:,}".format(int(RR["segundos"])).replace(",", "."), "conf": CF["veredito"],
       "nok": "%s de %s" % (CF.get("n_ok"), CF.get("n_total") or CF.get("n")), "ff16": f16(FALA_FECHAR), "fl16": f16(FALA_LANCAR),
       "ho16": f16(HO), "nmk": len(REC.get("marcadores") or []), "rev16": f16(V / "REVISAO_FINAL_v418.md"), "fr16": f16(FALA_README),
       "fc16": f16(FALA_COTA), "fi16": f16(FALA_FIM), "cota": ", ".join("`%s`" % m for m in COTA_MODS), "cab1": CAB1,
       "pc": PRE["contrato"], "pv": PRE["veredito"], "pn": PRE["um_py_sha16_do_nos"], "nisen": len(ISEN["nomes_exatos"])}

VELHO_A = ("- [Missão: mover a última flag do um.py](missao-ultima-flag-um-py.md) — **v417 PUBLICADA 14/12; v418 em preparo** · "
           "[preparo](v418-preparacao-14dez.md) · íntegra no MEMORY_2.md (movidas 24/11, 13 e 14/12)")
NOVO_A = ("- [Missão: mover a última flag do um.py](missao-ultima-flag-um-py.md) — **v418 SELADA %s (completa)** · "
          "[preparo](v418-preparacao-14dez.md) · íntegra no MEMORY_2.md (movidas 24/11, 13, 14 e 16/12)" % DATA)
VELHO_B = ("- **[HANDOFF v417 — a igualdade clássica amarrada à fronteira](handoff-v417-custodia.md)** — **14/12: PUBLICADA**; Zenodo 25188940; "
           "custódia fechada · `702baa7a6266896c` · [lições](licoes-custodia-v417-14dez.md) · [Bancada na v417: pedido do Codex](bancada-v417-recuperacao.md) · "
           "íntegra no MEMORY_2.md (movidas 01, 13 e 14/12)")
NOVO_B = ("- **[HANDOFF v418 — a parede da cota do leitor e o piso do custo em β_TGL](handoff-v418-custodia.md)** — **%s: SELADA**; README e B(n) com a "
          "custódia · `%s` · [v417](handoff-v417-custodia.md) publicada 14/12 · [lições](licoes-custodia-v417-14dez.md) · [Bancada](bancada-v417-recuperacao.md) · "
          "íntegra no MEMORY_2.md (movidas 01, 13, 14 e 16/12)" % (DATA, U16))

AP_PREP = """

## %(data)s/2026 — a v418 foi SELADA (nota da gerência c1)
<!-- c1:v418_selada_preparo -->

Selada por rodada completa: um.py sha16 `%(u16)s`, escada %(b)d/%(b)d, gate o da v417. O handoff, o B(n), o README pedido em 16/12 e o que a cadeia achou: [[handoff-v418-custodia]]. As leituras abertas acima (as de «o coeficiente constante») seguem com o operador.
""" % {"data": DATA, "u16": U16, "b": B_}
AP_MISS = """

## %(data)s/2026 — v416, v417 e v418 (nota da gerência c1; esta página parou na v415)
<!-- c1:v418_selada_missao -->

O detalhe de cada versão está no tópico próprio: v416 em [[handoff-v416-custodia]]; v417 (selada e publicada em 14/12) em [[handoff-v417-custodia]]; **v418 SELADA em %(data)s/2026 por rodada completa** (um.py sha16 `%(u16)s`, escada %(a)d → %(b)d, %(nmod)d módulos novos da casa, gate `%(gate)s`, o mesmo da v417) em [[handoff-v418-custodia]]. A última flag segue onde estava: o gate é o da v415; `AFronteira` segue sem termo no kernel [OPEN].
""" % {"data": DATA, "u16": U16, "a": A_, "b": B_, "nmod": NMOD, "gate": GATE}

# ---------------------------------------------------------------- the composition (checked before writing)
r1, r2, rp, rm = M1.read_bytes(), M2.read_bytes(), PREP.read_bytes(), MISS.read_bytes()
t = r1.decode("utf-8")
assert t.count(VELHO_A) == 1 and t.count(VELHO_B) == 1, (t.count(VELHO_A), t.count(VELHO_B))
nl = "\r\n" if r1.count(b"\r\n") > r1.count(b"\n") // 2 else "\n"
linhas = [x for x in t.split(nl) if x == VELHO_A or x == VELHO_B]
assert len(linhas) == 2, len(linhas)
b1 = t.replace(VELHO_A, NOVO_A).replace(VELHO_B, NOVO_B).encode("utf-8")
for marca, raw in (("c1:v418_selada_preparo", rp), ("c1:v418_selada_missao", rm)):
    assert marca.encode("utf-8") not in raw, "the note %s is already there" % marca
nlp = "\r\n" if rp.count(b"\r\n") > rp.count(b"\n") // 2 else "\n"
nlm = "\r\n" if rm.count(b"\r\n") > rm.count(b"\n") // 2 else "\n"
bp = rp.rstrip(b"\r\n") + AP_PREP.replace("\n", nlp).encode("utf-8")
bm = rm.rstrip(b"\r\n") + AP_MISS.replace("\n", nlm).encode("utf-8")
print("MEMORY.md: %d -> %d B (teto %d)" % (len(r1), len(b1), TETO))
for x in b1.decode("utf-8").split(nl):
    if x in (NOVO_A, NOVO_B):
        print("linha nova:", x)
print("topico: %d B | preparo %d -> %d B | missao %d -> %d B | ts do selo: %s" % (len(TOPICO.encode("utf-8")), len(rp), len(bp), len(rm), len(bm), TS))
if "--seco" in sys.argv:
    print(TOPICO)
if len(b1) > TETO or "--seco" in sys.argv:
    raise SystemExit(0 if len(b1) <= TETO else 3)
assert not TOP.exists(), "the topic already exists: update it beside, not over"
nl2 = "\r\n" if r2.count(b"\r\n") > r2.count(b"\n") // 2 else "\n"
b2 = r2.rstrip(b"\r\n") + (nl2 * 2 + "## %s/2026 — linhas movidas do MEMORY.md (regra dos dois arquivos; íntegras, como estavam)" % DATA
                           + nl2 * 2 + (nl2 * 2).join(linhas) + nl2).encode("utf-8")

# ---------------------------------------------------------------- the writing (backup of bytes; temporary; check; replace)
stamp = time.strftime("%Y%m%d_%H%M%S")
tmp = TOP.with_name(TOP.name + ".tmp_c1")
tmp.write_bytes(TOPICO.encode("utf-8"))
assert tmp.read_bytes() == TOPICO.encode("utf-8") and len(TOPICO.encode("utf-8")) > 1500
tmp.replace(TOP)
for p, raw, b in ((M2, r2, b2), (PREP, rp, bp), (MISS, rm, bm), (M1, r1, b1)):
    bak = p.with_name(p.name + ".bak_" + stamp + "_c1")
    bak.write_bytes(raw)
    assert bak.read_bytes() == raw
    tmp = p.with_name(p.name + ".tmp_c1")
    tmp.write_bytes(b)
    assert tmp.read_bytes() == b
    tmp.replace(p)
    assert p.read_bytes() == b
assert len(M2.read_bytes()) > len(r2) and len(M1.read_bytes()) <= TETO
print("MEMORY_2.md: %d -> %d B | topico gravado: %s (%d B)" % (len(r2), len(b2), TOP.name, TOP.stat().st_size))
env = dict(os.environ, MEMORIA_GERENCIA="claude-c1")
r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(MEM / "fila" / "memoria.py"), "pinar", "--motivo",
                    "%s: a v418 esta' SELADA por rodada completa e o handoff no Nos; a linha da missao e o gancho do handoff (v418; a v417 publicada fica na mesma linha); as linhas integras no MEMORY_2.md" % DATA],
                   capture_output=True, env=env)
print("pinar rc %d | %s" % (r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace").strip()[:300]))

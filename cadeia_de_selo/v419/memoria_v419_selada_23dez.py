# -*- coding: utf-8 -*-
"""memoria_v419_selada_23dez.py -- (gerencia c1; by hand) the memory of the manager after the seal of the v419, modelled on
v418\\memoria_v418_selada_16dez.py: (1) the topic file handoff-v419-custodia.md, new, with every hash and count read from the files;
(2) two lines of MEMORY.md (the mission line and the handoff line), each replaced exactly once, the old lines going VERBATIM to
MEMORY_2.md first (the rule of the two files); (3) a dated append to v419-preparacao-20dez.md and to missao-ultima-flag-um-py.md;
backup of BYTES of each file touched, in the same folder; writing by temporary, checked, then replaced; the index stays under its
ceiling; then the pin is renewed by the queue's own tool. Refuses unless the Nos is the sealed v419, the run record is COMPLETA with
code 0, the checker that said TUDO_BATE names that record, the final review approved this um.py and the handoff receipt pins the
handoff in the Nos. What differs from the v418: the pre-seal of the B(n) may be a DECLARED DEVIATION of the installation (then the
topic says so, with the reason the record carries); the manager's channel is described by the provenance its manifest records; and
the paragraph of what the chain found is written by the manager after the run: while its marker stands, nothing is written.
usage: python -B -X utf8 memoria_v419_selada_23dez.py [--seco]"""
import collections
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
M1, M2, TOP = MEM / "MEMORY.md", MEM / "MEMORY_2.md", MEM / "handoff-v419-custodia.md"
PREP, MISS = MEM / "v419-preparacao-20dez.md", MEM / "missao-ultima-flag-um-py.md"
TETO = 24000
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()   # noqa: E731
lj = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))     # noqa: E731
FALA_HANDOFF = CUN / "OPERADOR_20dez_v419_o_fechamento_de_p_np_fronteira_igual_linguagem_incorporar_tudo_e_a_constante_da_luz_no_readme_verbatim.txt"
FALA_NOITE = CUN / "OPERADOR_20dez_noite_avancamos_bastante_no_pr_14_e_os_avancos_do_kimi_vamos_absorver_e_incorporar_tudo_verbatim.txt"
FALA_FECHAR = CUN / "OPERADOR_22dez_vamos_fechar_a_v419_prossiga_com_tudo_verbatim.txt"
for f_ in (FALA_HANDOFF, FALA_NOITE, FALA_FECHAR):
    assert f_.is_file(), f_
ORDEM = FALA_FECHAR.read_bytes().decode("utf-8").strip()
assert ORDEM == "vamos fechar a v419, prossiga com tudo", "the order of 22/12 on disk is not the sentence this script quotes"

# the paragraph the manager writes AFTER the run (what the chain found, the video card at the launch): by hand, below, after the
# reads, so that every count in it comes from a receipt; the author's word about the video card is read from its bytes
FALA_PLACA = CUN / "OPERADOR_23dez_pode_parar_o_modelo_e_deixar_sem_nenhum_modelo_ativo_ate_terminar_verbatim.txt"
assert FALA_PLACA.is_file(), FALA_PLACA
PLACA = FALA_PLACA.read_bytes().decode("utf-8").strip()
assert PLACA == "Pode parar o modelo e deixar sem nenhum modelo ativo até terminar", "the word of 23/12 on disk is not the sentence this script quotes"

# ---------------------------------------------------------------- what is read (never typed)
UM = sha(NOS / "um.py")
U16 = UM[:16]
selo = lj(NOS / "um_absoluto_selo.json")
assert selo.get("um_version") == "v419" and selo["sha256"]["um.py"] == UM, "the Nos is not the sealed v419"
rrs = [(p, lj(p)) for p in V.glob("RODADA_v419_*.json") if re.fullmatch(r"RODADA_v419_[0-9a-f]{32}\.json", p.name)]
rrs = [(p, r) for p, r in rrs if r.get("candidato_sha256") == UM]
assert len(rrs) == 1, ("expected one complete-run record of this um.py", len(rrs))
RRP, RR = rrs[0]
assert RR["modo"] == "COMPLETA" and RR["rc_final_do_lancador"] == 0 and RR.get("rc") == 0, (RR.get("modo"), RR.get("rc"), RR.get("rc_final_do_lancador"))
confs = sorted(p for p in V.glob("CONFERENCIA_POS_RODADA_v419_*.json"))
assert confs, "no post-run checker receipt"
CF = lj(confs[-1])
assert CF.get("veredito") == "TUDO_BATE", (confs[-1].name, CF.get("veredito"))
assert any(isinstance(c.get("detalhe"), dict) and c["detalhe"].get("registro") == RRP.name for c in (CF.get("checagens") or [])), \
    "the checker receipt that said TUDO_BATE does not name the record of this run"
REC = lj(V / "RECIBO_HANDOFF_v419.json")
HO = NOS / "HANDOFF_v419_CUSTODIA.md"
assert REC["handoff_sha256"] == sha(HO) and REC.get("um_py_sha16") == U16 and REC.get("conferencia") == "LIMPA", "the handoff receipt does not pin the handoff in the Nos"
rev = (V / "REVISAO_FINAL_v419.md").read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
assert rev[0] == "VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR" and rev[1] == "UM_PY: %s" % UM, rev[:2]
so = (NOS / "rodada_v419_stdout.txt").read_bytes().decode("utf-8", "replace")
teor = re.search(r"teoremas limpos:\s*(\d+)/(\d+)", so)
assert teor and teor.group(1) == teor.group(2), "the ladder of the run is not whole"
B_ = int(teor.group(1))
CAN = lj(V / "CANDIDATO_v419.json")
assert CAN["sha256"] == UM, "CANDIDATO_v419.json does not describe the um.py in the Nos"
NB = int(CAN["n_bandeiras"])
h418 = (NOS / "HANDOFF_v418_CUSTODIA.md").read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
m418 = re.search(r"\*\*v418\*\* `([0-9a-f]{16})`.*?; (\d+)/\2;", h418[2])
assert m418, "the v418 handoff header did not parse"
BASE16, A_ = m418.group(1), int(m418.group(2))
assert CAN["base_sha256"][:16] == BASE16, ("the candidate's base is not the v418 of the handoff", CAN["base_sha256"][:16], BASE16)
assert B_ - A_ == NB and list(CAN["escada"]) == [A_, B_], ("the ladder does not grow by the flags", A_, B_, NB, CAN["escada"])
assert CAN["n_terceiros"] == 0 and CAN["novas_de_terceiros"] == 0, "the candidate carries new third-party files or declarations: the topic must say so"
P = lj(V / "PEDRAS_PRS_v419.json")
assert sha(V / "PEDRAS_PRS_v419.json") == CAN["pedras_v419_sha256"], "PEDRAS_PRS_v419.json is not the one the candidate was generated from"
orig = collections.Counter(p["origem"] for p in P["pedras"])
NMOD = len(P["pedras"])
assert NMOD == len(CAN["pedras"]), (NMOD, len(CAN["pedras"]))
ger = [p["modulo"] for p in P["pedras"] if p["origem"] == "gerencia"]
prs = ", ".join("%d do PR %s" % (orig[k], k[2:]) for k in sorted((k for k in orig if k.startswith("pr")), key=lambda k: int(k[2:])))
NPR = sum(v for k, v in orig.items() if k.startswith("pr"))
# the manager's channel, by the provenance its manifest records (never typed): written by the manager, from commits of a pull
# request read after the freeze, or from the working folders of the Kimi
GM = lj(V / "gerencia_v419" / "MANIFESTO_GERENCIA_v419.json")
assert sha(V / "gerencia_v419" / "MANIFESTO_GERENCIA_v419.json") == P["gerencia"]["sha256"], "the manager's manifest is not the one the catalogue names"
PROC = {m["modulo"]: (m.get("procedencia") or {}) for m in GM["modulos"]}
assert set(PROC) == set(ger), "the manager's manifest and the catalogue disagree on the channel"
# (the same split the composer of the handoff makes: the modules read from the Kimi's folders also carry an "autor" field, the Kimi)
tipo = lambda d: "pr" if d.get("pull_request") else (   # noqa: E731
    "gerencia" if str(d.get("autor") or "").startswith("claude-c1") else ("kimi" if d.get("pasta") else "?"))
canal = collections.Counter(tipo(PROC[m]) for m in ger)
assert "?" not in canal and sum(canal.values()) == len(ger), canal
prs_canal = sorted({int(PROC[m]["pull_request"]) for m in ger if tipo(PROC[m]) == "pr"})
# the pre-seal of the B(n), as the installation read it (never typed): the record of the installation of this um.py
APL = [(p, lj(p)) for p in sorted(V.glob("APLICADO_AO_CANONICO_*.json"))]
APL = [(p, a) for p, a in APL if (a.get("um_py_novo") or {}).get("sha16") == U16 and not a.get("ensaio")]
assert len(APL) == 1, ("expected one installation record of this um.py", len(APL))
APLP, PRE = APL[0][0], APL[0][1]["pino_recibo_pre_selo"]
DESVIO = PRE.get("desvio_declarado")
assert (PRE.get("ok") is True) != bool(DESVIO), ("the installation read the pre-seal neither as usable nor as a declared deviation", PRE)
BN = REC.get("bn") or {}
assert BN.get("modo"), "the handoff receipt does not say how the B(n) paragraph was composed"
TRES = BN["modo"] == "RECIBOS"      # the three receipts of the B(n), as the composer resolved them by the custody's own function
DEC = CUN.parent / "custodia_G1" / "decisoes"
assert not (DEC / "BN_DISPENSADO_v419.json").exists(), "a decision file of the B(n) exists: the paragraph of the B(n) below must be rewritten from it"
# the exemption of v419 (written by the manager by the rite of v416, v417 and v418): same names, same order, marker 28
ISEN, ISEN18 = lj(DEC / "TERMO_PRIVADO_ISENTO_v419.json"), lj(DEC / "TERMO_PRIVADO_ISENTO_v418.json")
assert ISEN["versao"] == "v419" and ISEN["nomes_exatos"] == ISEN18["nomes_exatos"] and ISEN["marcadores"] == [28], "the v419 exemption is not the v418 list"
GP = lj(V / "GUARDA_PRIVADA_v419_pos.json")
assert GP.get("fase") == "pos" and GP.get("termos_novos") == 0, "the post guard did not pass"
GATE = selo["qg_closure_verdict"]
assert GATE == CAN["gate_esperado"], ("the gate of the seal is not the one the candidate expected", GATE)
TS = selo.get("timestamp") or selo.get("ts")
f16 = lambda p: sha(p)[:16]   # noqa: E731
DATA = TS[8:10] + "/" + TS[5:7] if TS and re.match(r"\d{4}-\d{2}-\d{2}", TS) else time.strftime("%d/%m")

# what the chain found (written by the manager on 23/12, after the run): the counts and the hours come from the receipts read above;
# the facts of the assembly (the short runs, the reading of 21/12, the converter) are the ones the notes of the assembly record
assert CF.get("n_ok") == CF.get("n") and GP.get("excesso_total") == 0, (CF.get("n_ok"), CF.get("n"), GP.get("excesso_total"))
assert RR["servidor_religado"] is True and RR["encerramentos_forcados"] == [], "the run record does not say the house server came back"
hm = lambda iso: iso[11:13] + "h" + iso[14:16]   # noqa: E731
SEG = int(RR["segundos"])
ACHOU = (
    "defeitos de ferramenta da gerência, todos corrigidos antes da rodada completa e ditos nas notas "
    "(`work\\cadeia_de_selo\\v419\\NOTAS_DA_MONTAGEM_v419.md`): o filtro herdado das linhas que imprimem apagava só a primeira linha de um "
    "`#eval` de várias linhas (a primeira construção falhou em quatro módulos; eram 18 linhas em 7 módulos); a raiz do kernel recusou uma "
    "notação declarada duas vezes (`Residuo418.Quick`), o que compilar módulo a módulo não pega, e a montagem ganhou a tabela de troca de "
    "código declarada, com motivo; seis pares de módulos tinham o mesmo último nome nas chaves das bandeiras; a leitura independente de "
    "21/12 achou 18 frases que diziam mais do que o tipo Lean (em nomes, na página e no registro), corrigidas antes do selo, com três lemas "
    "provados em vez de comentados e dois nomes novos mudados; a curta r2 deu NAO_BATE (65 de 67) porque o rito dos controles Lean recusou "
    "selar por erro de ambiente (8 dos 115 negativos caíram no import; a causa, 24 processos Lean sem caber na memória com o treino e o "
    "servidor nativo ligados, é conta sobre a medida da r3, não medida do instante), e as curtas seguintes correram com 8 trabalhadores no "
    "rito, sem mudar um byte do candidato (o registro da completa diz %(lean)d compiladores Lean em paralelo); o conversor herdado do artigo "
    "para TXT (`_tex_to_txt`) trocava por um espaço todo comando que não conhecia, e o TXT não dizia o que o PDF mostra (a razão entre "
    "β_TGL e √e saía escrita como produto, marcas de estatuto sumiam, nomes de termos saíam partidos): remendado em oito peças medidas na "
    "bancada (`bancada_do_conversor_txt\\`), com um erro de digitação herdado corrigido (uma letra), as duas mudanças declaradas no handoff; "
    "as curtas r8 e r9 bateram (67 de 67). **Depois da rodada:** a cadeia passou na primeira vez: conferidor %(conf)s (%(nok)d de %(n)d); "
    "guarda privada com %(novos)d termos novos em %(nart)d artefatos, sem parada (a isenção da v419 estava gravada desde 20/12, a mesma "
    "lista de %(nisen)d nomes da v418, sem acréscimo); o TXT do artigo é, byte a byte, o que a bancada calcula do TeX da rodada; contra o "
    "artigo da curta, tirado o relógio, diferem 8 linhas por língua, todas do pilar quântico (calculado na completa, reaproveitado na "
    "curta). A leitura final achou, herdado da v418 e deixado para a próxima versão: no artigo em inglês, a razão do registro de "
    "reprodutibilidade da v385 sai em português dentro de duas frases em inglês. **A placa de vídeo:** a completa esperou a placa, ocupada "
    "pelo piloto do modelo nativo no aplicativo (trabalho do Codex, unidade `F9.APP_QWEN_REPARO_20261222`); a palavra do operador em 23/12 "
    "(bytes em `work\\cunhagens_13out\\`, sha16 `%(fp16)s`): «%(placa)s». A gerência pediu a parada pelo controlador do próprio piloto (um "
    "arquivo `STOP.request`, depois de conferir a identidade e a ociosidade) e não encerrou processo nenhum; o controlador gravou "
    "`RESTORED.json` às 05h29, a nativa da casa voltou à porta 8081, e o lançador a parou e a religou pelo rito da casa. A completa correu "
    "das %(ini)s às %(fim)s (%(h)d h %(m)d min). **O piloto fica desligado até o Codex religá-lo** (o controlador dele pede um ensaio novo; "
    "a gerência não o roda), e o aplicativo aponta para a porta 18855, sem ninguém. O procedimento está em "
    "`work\\cadeia_de_selo\\v419\\bancada_da_placa_de_video\\LEIA.md`."
    % {"lean": int(RR["compiladores_lean_em_paralelo"]), "conf": CF["veredito"], "nok": int(CF["n_ok"]), "n": int(CF["n"]),
       "novos": int(GP["termos_novos"]), "nart": int(GP["n_artefatos"]), "nisen": len(ISEN["nomes_exatos"]), "fp16": sha(FALA_PLACA)[:16],
       "placa": PLACA, "ini": hm(RR["inicio"]), "fim": hm(RR["fim"]), "h": SEG // 3600, "m": (SEG % 3600) // 60})

if DESVIO:
    assert not TRES, "the installation declared the deviation of the pre-seal, but the composer resolved the three receipts of the B(n): read both before writing"
    BN_TXT = ("não há recibo de pré-selo da v419: o B(n) não rodou, e a Bancada é do executor (Codex). A instalação no Nós foi com o desvio declarado, gravado no "
              "registro `%s` com o motivo por extenso, como na v416 e na v417. Os três recibos do B(n) (aplicação, parada, religamento) não existem. No handoff, o "
              "parágrafo do B(n) foi composto no modo `%s`. Publicar sem os três recibos é decisão do operador, gravada pela custódia; a gerência não grava "
              "`BN_DISPENSADO_v419.json`" % (APLP.name, BN["modo"]))
else:
    BN_TXT = ("o pré-selo é o recibo que está na pasta (contrato `%s`, veredito `%s`): a instalação o leu como utilizável, sem desvio. No handoff, o parágrafo do "
              "B(n) foi composto no modo `%s`. Os três recibos do B(n) (aplicação, parada, religamento) %s. Publicar sem eles é decisão do operador, gravada pela "
              "custódia; a gerência não grava `BN_DISPENSADO_v419.json`" % (PRE.get("contrato"), PRE.get("veredito"), BN["modo"],
                                                                         "existem" if TRES else "não existem"))

TOPICO = """---
name: handoff-v419-custodia
description: "HANDOFF v419 (%(data)s/2026): a constante da luz como a imagem do corte inteiro, a assinatura de Lorentz pelo par e pelo grupo das cunhas, a máquina das mortes na fita e a parede das famílias, o nome próprio por paridade; o arco de P = nP dito como aberto (AFronteira segue [OPEN]); selada por rodada completa por ordem do operador de 22/12; handoff no Nós; o B(n) e o README com a custódia"
metadata:
  type: project
---

**v419 SELADA em %(data)s/2026, por rodada COMPLETA** (lido do selo e dos recibos por script, %(agora)s): um.py sha16 `%(u16)s` sobre a v418 `%(base16)s`; escada %(b)d/%(b)d no selo (%(a)d → %(b)d: %(nb)d bandeiras novas); %(nmod)d módulos novos da casa: %(npr)d dos pull requests do autor em `the_boundary` (%(prs)s) e %(nger)d do canal da gerência (%(nesc)d escritos pela gerência, %(ncpr)d de commits do PR %(prcanal)s lidos depois do congelamento, %(nkimi)d das pastas de trabalho do Kimi, lidos por inteiro antes de entrar); nenhum arquivo de terceiros novo; gate `%(gate)s` (o da v418, lido de novo); selo sha16 `%(selo16)s` (`%(ts)s`); rodada `%(rid)s`, rc 0, %(seg)s s; conferidor %(conf)s, %(nok)s.

**Por ordem do operador** (bytes em `work\\cunhagens_13out\\`): o handoff de 20/12 (sha16 `%(fh16)s`), que pediu a v419 como o fecho de P = nP e a incorporação de tudo; a ordem da noite de 20/12 (sha16 `%(fn16)s`), que mandou absorver o PR 14 e os avanços do Kimi; e a ordem de 22/12 (sha16 `%(ff16)s`): «%(ordem)s». A cota não fechou até o selo: `AFronteira` segue sem termo no kernel [OPEN], e o arco de P = nP está escrito como aberto, com o ponto dito uma vez (reconhecer na fita, com relógio polinomial, se uma fórmula de cláusulas de até três literais que tem no máximo um Nome tem um Nome). Nenhuma igualdade nem diferença de classes é afirmada. A forma fixa “1: concordo” não foi pedida, e ele não leu a página na forma final.

**O handoff:** `Nós\\HANDOFF_v419_CUSTODIA.md` sha16 `%(ho16)s` (conferência LIMPA, %(nmk)d marcadores); bloco “v419 SELADA” na `MEMORIA_DA_LINHAGEM.md` e adendo no `DESENHO_DO_FECHAMENTO_QG.md`; parecer `work\\cadeia_de_selo\\v419\\REVISAO_FINAL_v419.md` sha16 `%(rev16)s` (APROVADA); Atlas e índice vivo por `atlas_indice.py v419`. **O README:** os blocos `TEXTO_PUBLICO_README_*_v419` do handoff trazem a página inteira; o handoff de 20/12 pede no README a constante da luz e o estatuto novo da assinatura de Lorentz; o título da versão, o resumo e a lista curta do que segue aberto são da gerência, cada frase amarrada à página por trechos exatos. Quem publica é a custódia.

**O B(n)** [REAL]: %(bn)s.

**O que a cadeia achou** [REAL]: %(achou)s

**Pendências só do operador:** a palavra sobre o B(n) (na sessão da custódia); a leitura da página na forma final; o Zenodo; o ponto 7 de `work\\cadeia_de_selo\\v419\\RESPONDER_AQUI_um_py_v419.md` (a forma da primeira leitura na pedra), pequeno, que não trava; e as leituras dadas no preparo ([[v419-preparacao-20dez]]).

**O que segue aberto na teoria** [OPEN] (a seção 16 da página traz a lista inteira): a fronteira na língua clássica, `AFronteira` (haver uma máquina de fita da Mathlib que, recebendo só a fórmula, escreve `decideSAT` dentro de um polinômio fixo do comprimento da entrada); uma cota inferior para toda máquina (as paredes desta versão valem para a máquina, a regra, o livro ou a representação nomeados); o nome próprio na fita (reconhecer na fita, com relógio polinomial, se uma fórmula de cláusulas de até três literais que tem no máximo um Nome tem um Nome); a creditação de β_TGL na natureza; o τ★ em segundos; no caso curvo, a covariância local do predicado de Clausius, a dinâmica e a solução global da lei de campo; e o coeficiente de Einstein–Hilbert da ação espectral no triplo espectral do par. Validade não é creditação; “confirmada” segue recusada.

A versão anterior: [[handoff-v418-custodia]]. A missão: [[missao-ultima-flag-um-py]].
""" % {"data": DATA, "agora": time.strftime("%d/%m/%Y %H:%M"), "u16": U16, "base16": BASE16, "a": A_, "b": B_, "nb": NB, "nmod": NMOD, "npr": NPR,
       "prs": prs, "nger": len(ger), "nesc": canal["gerencia"], "ncpr": canal["pr"], "prcanal": " e ".join(str(n) for n in prs_canal) or "-",
       "nkimi": canal["kimi"], "gate": GATE, "selo16": f16(NOS / "um_absoluto_selo.json"), "ts": TS,
       "rid": RR["rodada_id"], "seg": "{:,}".format(int(RR["segundos"])).replace(",", "."), "conf": CF["veredito"],
       "nok": "%s de %s" % (CF.get("n_ok"), CF.get("n_total") or CF.get("n")), "fh16": f16(FALA_HANDOFF), "fn16": f16(FALA_NOITE), "ff16": f16(FALA_FECHAR),
       "ordem": ORDEM, "ho16": f16(HO), "nmk": len(REC.get("marcadores") or []), "rev16": f16(V / "REVISAO_FINAL_v419.md"), "bn": BN_TXT, "achou": ACHOU}

VELHO_A = ("- [Missão: mover a última flag do um.py](missao-ultima-flag-um-py.md) — **v418 PUBLICADA 17/12; v419 em preparo, sem selar sem a ordem dele** · "
           "[preparo](v419-preparacao-20dez.md) · íntegra no MEMORY_2.md (movidas 24/11, 13, 14, 16 e 17/12)")
NOVO_A = ("- [Missão: mover a última flag do um.py](missao-ultima-flag-um-py.md) — **v419 SELADA %s (completa)** · "
          "[preparo](v419-preparacao-20dez.md) · íntegra no MEMORY_2.md (movidas 24/11, 13, 14, 16, 17 e %s/12)" % (DATA, DATA[:2]))
VELHO_B = ("- **[HANDOFF v418 — a parede da cota do leitor e o piso do custo em β_TGL](handoff-v418-custodia.md)** — **17/12: PUBLICADA**; Zenodo 25323286 "
           "(sem o PDF EN) · `ea783c67ba314ce2` · [v417](handoff-v417-custodia.md) · íntegra no MEMORY_2.md (movidas 01, 13, 14, 16 e 17/12)")
NOVO_B = ("- **[HANDOFF v419 — a constante da luz, a assinatura de Lorentz e a máquina das mortes na fita](handoff-v419-custodia.md)** — **%s: SELADA**; "
          "B(n) e README com a custódia · `%s` · [v418](handoff-v418-custodia.md) publicada 17/12 · íntegra no MEMORY_2.md (movidas 01, 13, 14, 16, 17 e %s/12)"
          % (DATA, U16, DATA[:2]))
assert DATA[3:] == "12", ("the seal is not of December: the phrase of the moved lines must be rewritten", DATA)

AP_PREP = """

## %(data)s/2026 — a v419 foi SELADA (nota da gerência c1)
<!-- c1:v419_selada_preparo -->

Selada por rodada completa: um.py sha16 `%(u16)s`, escada %(b)d/%(b)d, gate o da v418. O handoff, o B(n), o README e o que a cadeia achou: [[handoff-v419-custodia]]. `AFronteira` segue [OPEN]; o ponto 7 do arquivo de perguntas segue com o operador.
""" % {"data": DATA, "u16": U16, "b": B_}
AP_MISS = """

## %(data)s/2026 — a v419 (nota da gerência c1)
<!-- c1:v419_selada_missao -->

**v419 SELADA em %(data)s/2026 por rodada completa** (um.py sha16 `%(u16)s`, escada %(a)d → %(b)d, %(nmod)d módulos novos da casa, gate `%(gate)s`, o mesmo da v418), em [[handoff-v419-custodia]]. A última flag segue onde estava: o gate é o da v415; `AFronteira` segue sem termo no kernel [OPEN], e nenhuma igualdade nem diferença de classes é afirmada.
""" % {"data": DATA, "u16": U16, "a": A_, "b": B_, "nmod": NMOD, "gate": GATE}

# ---------------------------------------------------------------- the composition (checked before writing)
r1, r2, rp, rm = M1.read_bytes(), M2.read_bytes(), PREP.read_bytes(), MISS.read_bytes()
t = r1.decode("utf-8")
assert t.count(VELHO_A) == 1 and t.count(VELHO_B) == 1, (t.count(VELHO_A), t.count(VELHO_B))
nl = "\r\n" if r1.count(b"\r\n") > r1.count(b"\n") // 2 else "\n"
linhas = [x for x in t.split(nl) if x == VELHO_A or x == VELHO_B]
assert len(linhas) == 2, len(linhas)
b1 = t.replace(VELHO_A, NOVO_A).replace(VELHO_B, NOVO_B).encode("utf-8")
for marca, raw in (("c1:v419_selada_preparo", rp), ("c1:v419_selada_missao", rm)):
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
if "<<GERENCIA_ESCREVE" in TOPICO:
    raise SystemExit("RECUSO: o parágrafo do que a cadeia achou ainda não foi escrito pela gerência (o marcador segue no tópico); nada foi gravado")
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
                    "%s: a v419 esta' SELADA por rodada completa e o handoff no Nos; a linha da missao e o gancho do handoff (v419; a v418 publicada fica na mesma linha); as linhas integras no MEMORY_2.md" % DATA],
                   capture_output=True, env=env)
print("pinar rc %d | %s" % (r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace").strip()[:300]))

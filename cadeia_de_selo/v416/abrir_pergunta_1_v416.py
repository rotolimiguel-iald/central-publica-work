# -*- coding: utf-8 -*-
"""abrir_pergunta_1_v416.py -- writes question 1 of RESPONDER_AQUI_um_py_v416.md (the page of the v416 and the moment of the complete
run) with every number READ: the candidate (CANDIDATO_v416.json), the pages the candidate pinned (sha256 recomputed from disk and
compared), the frozen review package revisao\\<REV>\\MANIFESTO_<REV>.json, the newest dry rehearsal and short-run receipts of this
candidate, the «nothing was lost» receipt, and the state of the four pending stones on the bench (read from disk now). Creates the
file if it does not exist; an earlier answer is kept above as a record, never rewritten. Byte backup; temp -> replace.
usage: python -X utf8 -B abrir_pergunta_1_v416.py <REV>"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
BANCADA = os.path.join(os.path.dirname(HERE), "v412", "candidatas_kimi")
REV = sys.argv[1]
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
js = lambda p: json.loads(rd(p))
CAN = js(os.path.join(HERE, "CANDIDATO_v416.json"))
assert sha(rd(CAN["candidato"])) == CAN["sha256"], "the candidate on disk is not the frozen one"
M = js(os.path.join(HERE, "revisao", REV, "MANIFESTO_%s.json" % REV))
assert M.get("candidato_sha256") == CAN["sha256"], "the frozen review package is not of this candidate"
D = os.path.join(HERE, "o_que_fica_claro_v416")
PG = {"pt": os.path.join(D, "O_QUE_FICA_CLARO_v416.md"), "en": os.path.join(D, "O_QUE_FICA_CLARO_v416_en.md")}
PN = {"pt": os.path.join(D, "P_IGUAL_NP_v416.md"), "en": os.path.join(D, "P_IGUAL_NP_v416_en.md")}
ps, pn = {lg: sha(rd(p)) for lg, p in PG.items()}, {lg: sha(rd(p)) for lg, p in PN.items()}
assert ps == CAN["paginas"] and pn == CAN["paginas_p_igual_np"], "the pages on disk are not the ones the candidate pinned"
assert all(M["arquivos"].get("o_que_fica_claro_v416\\" + os.path.basename(p)) == sha(rd(p)) for p in list(PG.values()) + list(PN.values())), "the pages are not the frozen ones"
nomes = CAN["pedras"]
e0, e1 = CAN["escada"]
fmt = lambda x: "{:,}".format(x).replace(",", ".")
sec = re.findall(r"^## (\d+)\. (.+)$", rd(PG["pt"]).decode("utf-8"), re.M)
ens = [p for p in sorted(glob.glob(os.path.join(HERE, "ENSAIO_A_SECO_v416_*.json"))) if js(p).get("candidato_sha256") == CAN["sha256"]]
assert ens and js(ens[-1]).get("passou") is True, "there is no passed dry rehearsal of this candidate: the question is not opened"
E = js(ens[-1])
G = js(os.path.join(HERE, "GUARDA_PRIVADA_v416_pre.json"))
assert G.get("candidato_sha256") == CAN["sha256"] and G.get("fase") == "pre"
curtas = [p for p in glob.glob(os.path.join(HERE, "RODADA_CURTA_v416_*.json")) if re.search(r"_[0-9a-f]{32}\.json$", p) and js(p).get("candidato_sha256") == CAN["sha256"]]
assert curtas, "there is no short run of this candidate: the question is not opened"
RR = js(max(curtas, key=os.path.getmtime))
CC = js(sorted(glob.glob(os.path.join(HERE, "CONFERENCIA_RODADA_CURTA_v416_*.json")))[-1])
assert CC["veredito"] == "TUDO_BATE", "the newest short checker receipt does not say TUDO_BATE: the question is not opened"
N = js(os.path.join(HERE, "NADA_SE_PERDEU_v416.json"))
assert N["candidato_sha256"] == CAN["sha256"] and N["nada_se_perdeu"] is True
LEV = js(os.path.join(HERE, "LEVANTAMENTO_v416.json"))
pend = [n for n in LEV["pendentes"] if n not in nomes]
sem_prova = [n for n in pend if not os.path.isfile(os.path.join(BANCADA, "RESULTADO_%s.json" % n))]
hoje = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
PEND_FR = ("**As pedras ainda pendentes na bancada** (%s): lidas em %s, %s. Elas entram quando estiverem depositadas com a compilação limpa; "
           "se for depois da rodada, na versão seguinte." % (
               ", ".join("`%s`" % n for n in pend), hoje,
               ("todas ainda são cabeçalho, sem prova e sem resultado de compilação" if len(sem_prova) == len(pend) else
                "%d ainda sem resultado de compilação (%s) e %d com resultado, a ler" % (len(sem_prova), ", ".join(sem_prova), len(pend) - len(sem_prova))))) if pend else ""
TXT = """A página que o `um.py` v416 carrega no artigo e publica, em português e em inglês, está congelada no pacote `%(rev)s`:

- a seção da v416, PT: `work\\cadeia_de_selo\\v416\\o_que_fica_claro_v416\\O_QUE_FICA_CLARO_v416.md` (sha16 `%(pt)s`); EN: `…\\O_QUE_FICA_CLARO_v416_en.md` (sha16 `%(en)s`);
- a seção própria da computação, com um item a mais no arco, duas linhas do aberto ajustadas e a língua do leitor trocada, PT: `…\\P_IGUAL_NP_v416.md` (sha16 `%(npt)s`); EN: `…\\P_IGUAL_NP_v416_en.md` (sha16 `%(nen)s`).

As seções da v416: %(sec)s.

O candidato: `um.py` v416 sha16 `%(csha)s` (%(cb)s B), a v415 inteira e %(nm)d módulos novos (%(mods)s), escada %(e0)s → %(e1)s, cobertura %(decl)s declarações e %(thm)s teoremas, nenhuma fora do trio. O ensaio a seco deste candidato passou (`%(ens)s`: todos os registros selam; artigo em PDF nas duas línguas); a guarda privada acha %(gt)d termo(s) novo(s). A rodada curta deste candidato (%(cmin).0f min, do Um ao selo retido, nenhum selo exposto) bateu %(cok)d de %(cn)d na conferência curta; a única diferença declarada do modo curto é o pilar reaproveitado. Dos teoremas das fontes da bancada, %(nt)d de %(nt0)d estão no kernel do candidato, só com os três axiomas, cada um com a sua bandeira: nada se perdeu.

**O que a v416 afirma:** a escalonadora (a eliminação sobre GF(2)) é uma máquina de Turing padrão concreta, correta para toda entrada e com custo coberto por um polinômio no comprimento da fita [REAL]. A poda definitiva nunca perde a solução e decide dentro de uma cota exponencial; a descida estrita do custo é falsa [REAL]. O leitor, como função, é o veredito que a fronteira pede à máquina, e quem decide é o leitor: a fronteira é o custo do leitor na fita [REAL nos termos; a leitura é sua]. O bootstrap, escrito como passo de leitura, dá um sinal exato; numa família medida, de cláusulas de dois literais, leva 8·2^k − 7 leituras e não admite cota polinomial [REAL]. O retorno de Jones e a leitura de Bell decidem por uma leitura sobre um índice de 2^n pontos [REAL]. As suas leituras entram como definição, cada uma ao lado do termo do kernel (seção 10 da página).

**O que a v416 não afirma:** que alguma máquina de fita que recebe só a fórmula decida SAT em tempo polinomial; nem o contrário. A fronteira na língua clássica, o custo do leitor na fita, segue sem termo [OPEN]. O gate não muda: é o da v415 (`%(gate)s`), lido de novo a cada rodada.

**O que mudou na língua:** a seção própria da computação e o resumo do artigo deixam de escrever «a máquina sem o leitor»; dizem «a máquina de fita que recebe só a fórmula, com o leitor dentro da transição».

**O que ficou de fora, para a sua palavra:** a pedra da fórmula, com [fase única] = 1 absoluto; a leitura do oráculo externo, porque a guarda de frases do programa pede uma ressalva que a fala não traz; e a frase de 26/11 sobre o solver GF(2) = Tipo II, que veio sem sujeito. Dois módulos da bancada eram tentativas que não compilam e não entraram. O que a bancada produzir depois do congelamento fica para a versão seguinte. O mapa de cada fala está em `work\\cadeia_de_selo\\v416\\INVENTARIO_ADENDO_DAS_FALAS_DA_TARDE_v416.md`.

%(pend)s

**«1: concordo» decide:** que a rodada completa da v416 pode começar com esta página e este candidato (uma rodada só, cerca de 5 horas; ela para o servidor nativo e usa a GPU), e que os nomes dos módulos trazidos da bancada ficam como estão. Depois dela vêm a conferência, a instalação no Nós, o handoff à custódia e a ativação da sessão irmã; app e bancada ficam com o Codex.

**«1: espera» decide:** que a rodada completa espera uma mudança sua na página, ou a entrada do que ficou de fora. Diga o que muda.

**Não decide:** a teoria nem a creditação. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar, e é feita pela gerência; depois dela o handoff vai à sessão da custódia.

Escreva só `1: concordo` (ou `1: espera`, com o que muda).""" % {
    "rev": REV, "pt": ps["pt"][:16], "en": ps["en"][:16], "npt": pn["pt"][:16], "nen": pn["en"][:16], "sec": "; ".join("%s. %s" % s for s in sec),
    "csha": CAN["sha256"][:16], "cb": fmt(CAN["bytes"]), "nm": len(nomes), "mods": (", ".join("`%s`" % n for n in nomes) if len(nomes) <= 12 else
             ", ".join("`%s`" % n for n in nomes[:8]) + " e mais %d, todos nomeados na página" % (len(nomes) - 8)), "e0": fmt(e0), "e1": fmt(e1),
    "decl": fmt(CAN["cobertura"]["decl"]), "thm": fmt(CAN["cobertura"]["thm"]), "ens": os.path.basename(ens[-1]), "gt": G.get("termos_novos"),
    "cmin": RR["duracao_do_programa_s"] / 60.0, "cok": CC["n_ok"], "cn": CC["n"], "nt": N["total"]["no_audit_no_trio"], "nt0": N["total"]["teoremas_na_fonte_congelada"],
    "gate": CAN["gate_esperado"], "pend": PEND_FR}
R = os.path.join(HERE, "RESPONDER_AQUI_um_py_v416.md")
if not os.path.exists(R):
    raw = ("# O que o um.py v416 precisa de você\n\nUm lugar só para as perguntas da v416. Cada pergunta diz o que a sua resposta decide e o que não decide.\n\n"
           "## 1. A página da v416 pode ser a página da v416, e a rodada completa sai já ou espera a sua derivação final?\n\n(a abrir)\n\n"
           "RESPOSTA 1:\n<!-- pergunta_1_pagina_v416 -->\n").encode("utf-8")
else:
    raw = rd(R)
    open(R + ".bak_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S"), "wb").write(raw)
t2 = raw.decode("utf-8").replace("\r\n", "\n")
ma = re.search(r"(\nRESPOSTA 1:\n<!-- pergunta_1_pagina_v416 -->\n)(.*?)(?=\n\n## |\Z)", t2, re.S)
assert ma, "the answer slot of question 1 was not found"
antiga = ma.group(2).strip()
if antiga:
    reg = "\n*Registro: a resposta anterior a esta pergunta foi %s; ela vale para a página e o candidato daquele pacote, não para os de agora.*\n" % antiga
    t2 = t2[:ma.start()] + reg + ma.group(1) + t2[ma.end():]
m = re.search(r"(## 1\. [^\n]*\n\n)(.*?)(\n\n\*Registro: |\n\nRESPOSTA 1:)", t2, re.S)
assert m, "the block of question 1 was not found"
t2 = t2[:m.start(2)] + TXT + t2[m.end(2):]
b = t2.encode("utf-8")
open(R + ".tmp", "wb").write(b)
assert os.path.getsize(R + ".tmp") == len(b)
os.replace(R + ".tmp", R)
print("pergunta 1 aberta:", R, "| paginas", ps["pt"][:16], ps["en"][:16], "| candidato", CAN["sha256"][:16], "| pacote", REV, "| pendentes sem prova:", len(sem_prova))

# -*- coding: utf-8 -*-
"""abrir_pergunta_1_v415.py -- writes question 1 of RESPONDER_AQUI_um_py_v415.md (the page of v415) with every number READ: the candidate
(CANDIDATO_v415.json: sha256, bytes, ladder, flags, stones), the two pages the candidate pinned (sha256 recomputed from disk and compared), and the
frozen review package revisao\\<REV>\\MANIFESTO_<REV>.json. The question text replaces only the placeholder paragraph under «## 1.»; the answer
line «RESPOSTA 1:» and its marker stay as they are. Byte backup of the file; temp -> replace. usage: python -X utf8 abrir_pergunta_1_v415.py <REV>"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REV = sys.argv[1]
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
CAN = json.loads(rd(os.path.join(HERE, "CANDIDATO_v415.json")))
assert sha(rd(CAN["candidato"])) == CAN["sha256"], "the candidate on disk is not the frozen one"
MP = os.path.join(HERE, "revisao", REV, "MANIFESTO_%s.json" % REV)
M = json.loads(rd(MP))
assert M.get("candidato_sha256") == CAN["sha256"], "the frozen review package is not of this candidate"
PG = {lg: os.path.join(HERE, "o_que_fica_claro_v415", n) for lg, n in (("pt", "O_QUE_FICA_CLARO_v415.md"), ("en", "O_QUE_FICA_CLARO_v415_en.md"))}
ps = {lg: sha(rd(p)) for lg, p in PG.items()}
assert ps == CAN["paginas"], "the pages on disk are not the ones the candidate pinned"
assert [M["arquivos"].get("o_que_fica_claro_v415\\" + os.path.basename(PG[lg])) for lg in ("pt", "en")] == [ps["pt"], ps["en"]], "the pages are not the frozen ones"
P = json.loads(rd(os.path.join(HERE, "PEDRAS_v415.json")))
nomes = [x["modulo"] for x in P["pedras"]]
e0, e1 = CAN["escada"]
fmt = lambda x: "{:,}".format(x).replace(",", ".")
sec = re.findall(r"^## (\d+)\. (.+)$", rd(PG["pt"]).decode("utf-8"), re.M)
# every claim of the question about the package is READ from its receipt, for this candidate; none is written by hand
_ens = [p for p in sorted(os.listdir(HERE)) if re.fullmatch(r"ENSAIO_A_SECO_v415_\d{8}_\d{6}\.json", p)
        and json.loads(rd(os.path.join(HERE, p))).get("candidato_sha256") == CAN["sha256"]]
assert _ens, "there is no dry run of this candidate: the question is not opened"
_E = json.loads(rd(os.path.join(HERE, _ens[-1])))
assert _E.get("passou") is True, "the newest dry run of this candidate did not pass: the question is not opened"
_EA = _E.get("artigo") or {}
_G = json.loads(rd(os.path.join(HERE, "GUARDA_PRIVADA_v415_pre.json")))
assert _G.get("candidato_sha256") == CAN["sha256"] and _G.get("fase") == "pre", "the private guard receipt is not of this candidate"
ENSAIO_FR = ("O ensaio a seco deste candidato passou (`%s`: todos os registros selam; artigo em PDF nas duas línguas, %s e %s entradas no sumário, "
             "a dedicatória e o fecho no fim); a guarda de frases do próprio programa não acha violação na página nem no resumo (o artigo não sai com "
             "violação); a guarda privada acha %d termo(s) novo(s) (`GUARDA_PRIVADA_v415_pre.json`)."
             % (_ens[-1], (_EA.get("pt") or {}).get("n_entradas_do_sumario"), (_EA.get("en") or {}).get("n_entradas_do_sumario"), _G.get("termos_novos")))
# the modules the paragraph on the workshop's stones names must be in this candidate
KIMI_MODS = ["AMontagemFinal", "AContagemDaTensaoMinima", "APonteDoDecisor", "AMedidaDaHipoteseDaMontagem", "AMedidaDaPonteDoDecisor",
             "APodaFechaOContorno", "OAlgoritmoPenP", "OLivroConsultado", "ODentroOuMorto", "AOQueSouEAContagem", "AMaquinaVerificaCompleta", "AMaquinaVerificaHabitante"]
assert all(n_ in nomes for n_ in KIMI_MODS), ("a module the question names is not in this candidate", [n_ for n_ in KIMI_MODS if n_ not in nomes])
TXT ="""A página que o `um.py` v415 carrega no artigo e publica, em português e em inglês, está congelada no pacote `%s`:

- PT: `work\\cadeia_de_selo\\v415\\o_que_fica_claro_v415\\O_QUE_FICA_CLARO_v415.md` (sha16 `%s`)
- EN: `work\\cadeia_de_selo\\v415\\o_que_fica_claro_v415\\O_QUE_FICA_CLARO_v415_en.md` (sha16 `%s`)

As seções: %s.

O candidato: `um.py` v415 sha16 `%s` (%s B), a v414 inteira e %d módulos novos (%s), escada %s → %s, cobertura %s declarações e %s teoremas, nenhuma fora do trio. %s

**O gate (seção 6 da página):** o gate do `um.py` ganha o degrau da prova final, que fecha pela natureza (o teste H0DN × BG1, a n ≥ 5 sigmas) ou pela computação com o leitor. O alvo da computação é a máquina com o leitor (`AlvoDaMaquinaComLeitor`): uma máquina de Turing padrão lê na fita a fórmula e a leitura e responde em tempo polinomial; a leitura aceita é correspondente (a máquina aceita uma leitura se e só se ela satisfaz a fórmula); a fórmula tem solução se e só se alguma leitura de n bits é aceita; e essa leitura existe se e só se «o que sou» da fórmula é diferente de zero. O termo do kernel é `a_maquina_com_o_leitor_decide_SAT`, conferido a cada rodada por uma sonda compilada contra o kernel, no trio. Com o teste como está e esse termo, o gate desta rodada vai a `%s`; os quatro degraus ficam como estavam (`%s`). A rodada também traz a segunda passada do build do kernel (a correção da falha passageira da rodada de validação).

**O que o caminho da computação decide, e o que não decide:** decide que a máquina com o leitor está provada no kernel. Na língua de Cook–Levin, esse enunciado é o de que SAT está em NP (Cook 1971) [KNOWN]. Não decide a máquina sem o leitor (`AlvoFechamentoComputacional`: a mesma máquina, recebendo só a fórmula, decidir em tempo polinomial), que equivale a P = NP e segue aberta; a rodada confere que o termo do gate não é termo dela. Não decide a creditação do problema do milênio.

**«1: concordo» decide:** que a rodada da v415 pode começar com esta página e este candidato (uma rodada só), e os nomes do veredito novo do gate que a seção 6 mostra. Depois dela vêm a conferência, a instalação no Nós e o handoff à custódia.

**Não decide:** a teoria nem a creditação. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar (ordem de 23/11), e é feita pela gerência, sem outro modelo (ordem de 25/11); depois dela o handoff vai à sessão da custódia.

**As pedras do Kimi estão dentro deste pacote**, com a completude condicional montada (`AMontagemFinal`, `AContagemDaTensaoMinima`) e a ponte do decisor (`APonteDoDecisor`), todas sob a hipótese nomeada `hgate`. A gerência mediu essa hipótese no kernel (`AMedidaDaHipoteseDaMontagem`, `AMedidaDaPonteDoDecisor`): ela é falsa em fórmulas satisfazíveis de três e de quatro variáveis. A busca com a poda (`APodaFechaOContorno`) responde só com solução. O algoritmo (`OAlgoritmoPenP`, a busca com a poda e o livro) nunca perde a solução: havendo solução, todo silêncio dele é falta de combustível (teorema do kernel); o livro consultado é finito, com no máximo 3ⁿ·2n registros (`OLivroConsultado`); e, com combustível de pelo menos 2·3ⁿ·2n + 1, a busca com o livro decide: havendo solução, responde com uma solução; sem solução, cala (`ODentroOuMorto`, teorema do kernel; a cota é exponencial, e uma cota polinomial segue aberta). «O que sou» é a contagem das soluções dividida por 2ⁿ, e a busca o lê (`AOQueSouEAContagem`). A verificadora TM2 concreta, com as duas guardas (não fabrica bit quando a testemunha se esgota; exige o bit presente antes do valor), dá o veredito da casa para toda fórmula e toda testemunha, com no máximo L² + 20L + 10 passos, sendo L o comprimento da entrada (`AMaquinaVerificaCompleta`), e habita a definição de tempo polinomial da Mathlib com o polinômio X² + 20X + 10 (`AMaquinaVerificaHabitante`): é a cota do tempo que você decidiu esperar (`DECISOES_OPERADOR_25nov_topo_e_corte_R11.md`), e ela está neste pacote. É o terceiro caminho para esse enunciado (os outros dois já estavam no kernel); na língua de Cook–Levin, é SAT em NP [KNOWN]. O Kimi anotou como restante a injetividade da codificação da entrada; ela já é teorema do kernel desde a v413 (`APonteAoTM2.codificaEntrada_injetiva`). Nenhuma dessas pedras é o termo do gate. Se o Kimi depositar pedra nova antes da sua resposta e você quiser esperar por ela, escreva `1: espera o Kimi`; eu integro e reabro esta pergunta. Com `1: concordo`, congelo nesta, e o que ele entregar depois vai para a versão seguinte.

Escreva só `1: concordo` (ou só `1: espera o Kimi`), sem mais nada na mensagem.""" % (
    REV, ps["pt"][:16], ps["en"][:16], "; ".join("%s. %s" % s for s in sec), CAN["sha256"][:16], fmt(CAN["bytes"]), len(nomes), ", ".join("`%s`" % n for n in nomes),
    fmt(e0), fmt(e1), fmt(CAN["cobertura"]["decl"]), fmt(CAN["cobertura"]["thm"]), ENSAIO_FR, CAN["gate_esperado"], CAN["gate_quatro_degraus"])
R = os.path.join(HERE, "RESPONDER_AQUI_um_py_v415.md")
raw = rd(R)
t = raw.decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
m = re.search(r"(## 1\. [^\n]*\n\n)(.*?)(\n\nRESPOSTA 1:)", t.replace("\r\n", "\n"), re.S)
assert m, "the block of question 1 was not found"
t2 = t.replace("\r\n", "\n")
# an earlier answer belongs to an earlier page: it moves above the answer line as a record, and the answer slot is left empty
ma = re.search(r"(\nRESPOSTA 1:\n<!-- pergunta_1_pagina_v415 -->\n)(.*?)(?=\n\n## |\Z)", t2, re.S)
assert ma, "the answer slot of question 1 was not found"
antiga = ma.group(2).strip()
if antiga:
    reg = "\n*Registro: a resposta anterior a esta pergunta foi %s; ela vale para a página e o candidato daquele pacote, não para os de agora.*\n" % antiga
    t2 = t2[:ma.start()] + reg + ma.group(1) + t2[ma.end():]
# the question text ends at the first record of an earlier answer, or at the answer line (records are never rewritten)
m = re.search(r"(## 1\. [^\n]*\n\n)(.*?)(\n\n\*Registro: |\n\nRESPOSTA 1:)", t2, re.S)
assert m, "the block of question 1 was not found"
t2 = t2[:m.start(2)] + TXT + t2[m.end(2):]
b = t2.replace("\n", nl).encode("utf-8")
open(R + ".bak_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S"), "wb").write(raw)
open(R + ".tmp", "wb").write(b)
assert os.path.getsize(R + ".tmp") == len(b)
os.replace(R + ".tmp", R)
print("pergunta 1 aberta:", R, "| paginas", ps["pt"][:16], ps["en"][:16], "| candidato", CAN["sha256"][:16], "| pacote", REV)

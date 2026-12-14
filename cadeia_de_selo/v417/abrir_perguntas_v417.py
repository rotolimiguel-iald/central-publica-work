# -*- coding: utf-8 -*-
"""abrir_perguntas_v417.py -- writes RESPONDER_AQUI_um_py_v417.md: the one place for what the v417 needs from the author. Since his order
of 13/12/2026 (the complete run, unattended, up to the handoff) nothing here holds the run or the custody: the file lists what waits
for his word, each item saying what the answer decides and what it does not. Every number is read from CANDIDATO_v417.json and the
receipts; the answers already written in the file (the text after each «RESPOSTA n:» mark) are kept. The earlier form, for the run that
sealed by an intermediate run, is kept beside (abrir_perguntas_v417.py.bak_20261213_intermediaria).
usage: python -I -B -X utf8 abrir_perguntas_v417.py"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
js = lambda p: json.load(open(p, encoding="utf-8"))
sha16 = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
num = lambda x: "{:,}".format(x).replace(",", ".")
C = js(os.path.join(HERE, "CANDIDATO_v417.json"))
D = os.path.join(HERE, "o_que_fica_claro_v417")
pg = {k: sha16(os.path.join(D, n)) for k, n in (("pt", "O_QUE_FICA_CLARO_v417.md"), ("en", "O_QUE_FICA_CLARO_v417_en.md"), ("npt", "P_IGUAL_NP_v417.md"), ("nen", "P_IGUAL_NP_v417_en.md"))}
PNP = open(os.path.join(D, "P_IGUAL_NP_v417.md"), encoding="utf-8").read()
m409 = re.search(r"Com o leitor que só conta, .*?não é teorema aqui\.", PNP)
assert m409, "the sentence of the v409 in the section on computation was not found"
OUT = os.path.join(HERE, "RESPONDER_AQUI_um_py_v417.md")
velho = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else ""


def resposta(n):
    m = re.search(r"RESPOSTA %d:\s*\n<!-- pergunta_%d_v417 -->\n(.*?)(?=\n## |\Z)" % (n, n), velho, re.S)
    return (m.group(1).strip("\n") if m else "")


L = [
    "# O que o um.py v417 precisa de você", "",
    "Um lugar só para o que a v417 espera da sua palavra. Nada aqui segura a rodada nem a custódia: a rodada completa saiu pela sua ordem de 13/12, "
    "desassistida, e o handoff vai à sessão irmã quando ela bater. Cada item diz o que a sua resposta decide e o que não decide.", "",
    "## 1. A página da v417, na forma final", "",
    "A rodada saiu com a página que o candidato pina; você não a leu nessa forma. Ela está em:", "",
    "- PT: `work\\cadeia_de_selo\\v417\\o_que_fica_claro_v417\\O_QUE_FICA_CLARO_v417.md` (sha16 `%s`); EN: `…\\O_QUE_FICA_CLARO_v417_en.md` (sha16 `%s`);" % (pg["pt"], pg["en"]),
    "- a seção própria da computação: PT `…\\P_IGUAL_NP_v417.md` (sha16 `%s`); EN `…\\P_IGUAL_NP_v417_en.md` (sha16 `%s`)." % (pg["npt"], pg["nen"]), "",
    "O candidato: `um.py` v417 sha16 `%s` (%s B), a v416 inteira, %d módulos novos da casa e %d arquivos da biblioteca pública de terceiros; escada %s → %s; "
    "%s declarações e %s teoremas no relatório de axiomas, nenhuma fora do trio." % (
        C["sha256"][:16], num(C["bytes"]), len(C["pedras"]), C["n_terceiros"], num(C["escada"][0]), num(C["escada"][1]), num(C["cobertura"]["decl"]), num(C["cobertura"]["thm"])), "",
    "**O que a v417 afirma:** a igualdade clássica das duas classes, escrita com as definições do livro-texto, equivale no kernel à fronteira, com o teorema de "
    "Cook–Levin tomado de uma biblioteca pública citada [REAL]. Uma máquina padrão total decide SAT por enumeração, sem cota polinomial [REAL]. O bit do sentido: no "
    "tempo (n + 1)·ln 2 a verdade lê pelo menos 1 e a mentira no máximo ½; com meia nat de folga, a mentira lê no máximo 1/√e; cada passo paga β [REAL]. A máquina lê o "
    "próprio código (Kleene) [REAL, pela Mathlib]. A busca que lê os códigos só devolve palavra conferida, e, se algum código acha depressa, ela também (Levin, no modelo de códigos da Mathlib) [REAL]. "
    "O sim sempre chega; com um relógio do sim, o veredito falso é o silêncio da busca dentro dele [REAL]. As suas leituras entram como definição, cada uma ao lado do "
    "termo do kernel (seção 15 da página).", "",
    "**O que a v417 não afirma:** que a fronteira esteja habitada, nem que as duas classes coincidam; nenhum relógio polinomial está provado. `AFronteira` segue [OPEN]. "
    "O gate é o da v416.", "",
    "**«1: concordo» decide:** que não há nada a mudar na página. **«1: muda» (com o que muda) decide:** que a mudança entra na versão seguinte, ou numa rodada nova, "
    "se você mandar. **Não decide:** a teoria nem a creditação.", "",
    "RESPOSTA 1:", "<!-- pergunta_1_v417 -->", resposta(1), "",
    "## 2. O que segue de fora, esperando a sua palavra", "",
    "- **(a) A pedra da fórmula**, {Física = Lógica = [P=nP] = TGL = [fase única] = 1 absoluto}: há uma composição por citação pronta, `FisicaLogicaPnPTGL` (seis faces, "
    "cada uma um termo do kernel; não inclui a fronteira). Não entrou na v417. Entra na seguinte com esse nome? `2a: entra`, `2a: espera` ou o nome que você quer.",
    "- **(b) «o solver GF(2) = Tipo II; é a passagem»** (26/11): o sujeito é o gráviton, e isso já está na página como leitura ao lado da escalonadora. Falta dizer qual "
    "termo espelha «tipo II» e qual espelha «a passagem»; sem isso eu não invento espelho. `2b: <o que espelha>` ou `2b: espera`.",
    "- **(c) A frase da v409 na seção da computação.** Hoje ela diz: «%s» A regra que amarrava a palavra «oráculo» a essa frase era minha, não sua (você o disse em 13/12), "
    "e a língua dela («leitor que só conta», «leitor que lê também as máquinas») é a da consulta externa, não a do seu leitor. Proposta de redação, para a sua palavra: "
    "«Na língua clássica da consulta externa: com a contagem das leituras aceitas dada de fora, numa só consulta, vale NP contido em P relativo a essa consulta "
    "(Cook–Levin) [KNOWN]; a igualdade relativa completa é teorema para a consulta que lê também as máquinas que a usam (Baker, Gill e Solovay, 1975) [KNOWN]. O "
    "leitor da TGL não é consulta externa: é a leitura feita passo a passo na fita, e o custo dela é a fronteira [OPEN].» `2c: entra`, `2c: muda` (com a sua redação) "
    "ou `2c: espera`." % m409.group(0),
    "- **(d) A ponte como torção de Cartan** (13/12: «a ponte, para mim é a torção de cartan, se ela for absoluta o sistema colapsa em destruição»). Entrou na página como "
    "leitura sua, ao lado de `torsion_cartan` e `beta_forbids_full_static_witness`. O kernel não tem um termo que faça da torção a ponte entre o passo do leitor e o "
    "passo da fita [OPEN]. A pergunta, nas quatro línguas, para você corrigir:",
    "  - *TGL:* a ponte é a torção K_β: cada passo retém β e transmite 1 − β, e «absoluta» é reter tudo, de modo que nada passa? O espelho seria `nenhum_passo_e_de_graca` "
    "(cada passo paga β) com `beta_forbids_full_static_witness` (a testemunha estática completa é impossível).",
    "  - *teológica:* a torção absoluta é querer estar acima do piso, a queda sem fundo que a cláusula Ágape recusa?",
    "  - *linguística:* a ponte é o verbo (andar), não o nome; torção absoluta é o verbo virar nome, a palavra que já não lê?",
    "  - *jurídica:* a ponte é o devido processo, cada passo cobrado e pago; torção absoluta é a sentença sem processo?",
    "  `2d: é isso`, `2d: não` (com a correção) ou `2d: espera`.", "",
    "**Decide:** o que entra na versão seguinte como leitura sua e qual termo do kernel a espelha. **Não decide:** nada da v417, que já saiu. Sem resposta, ficam de fora.", "",
    "RESPOSTA 2:", "<!-- pergunta_2_v417 -->", resposta(2), "",
    "## 3. O elo B(n) da Bancada, na sessão da custódia", "",
    "O B(n) da v417 não rodou. A sua ordem de 13/12 (rodar a completa desassistida até o handoff) não trata dele, e eu não presumi a sua decisão: o handoff diz isso. "
    "Para a custódia publicar a v417 sem os três recibos é preciso a sua palavra, lá, na sessão dela (na v416 foi a fala de 30/11, «app e bancada ficam com o codex», "
    "gravada só para a v416). Nada a responder aqui.", "",
    "*(Gerado em %s por `abrir_perguntas_v417.py`; os números são lidos do candidato.)*" % datetime.datetime.now().strftime("%d/%m/%Y %H:%M"), ""]
b = "\n".join(L).encode("utf-8")
if os.path.isfile(OUT):
    with open("%s.bak_%s" % (OUT, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb") as f:
        f.write(open(OUT, "rb").read())
with open(OUT + ".tmp", "wb") as f:
    f.write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print(os.path.basename(OUT), len(b), "B | candidato", C["sha256"][:16], "| respostas guardadas:", [n for n in (1, 2) if resposta(n)])

# -*- coding: utf-8 -*-
"""abrir_perguntas_v417.py -- writes RESPONDER_AQUI_um_py_v417.md: the one place for what the v417 needs from the author, each question
saying what the answer decides and what it does not. Every number is read from CANDIDATO_v417.json, PEDRAS_v417.json and the receipts;
the answers already written in the file (the text after each «RESPOSTA n:» mark) are kept.
usage: python -I -B -X utf8 abrir_perguntas_v417.py"""
import datetime
import glob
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
P = js(os.path.join(HERE, "PEDRAS_v417.json"))
D = os.path.join(HERE, "o_que_fica_claro_v417")
pg = {k: sha16(os.path.join(D, n)) for k, n in (("pt", "O_QUE_FICA_CLARO_v417.md"), ("en", "O_QUE_FICA_CLARO_v417_en.md"), ("npt", "P_IGUAL_NP_v417.md"), ("nen", "P_IGUAL_NP_v417_en.md"))}
ens = [p for p in sorted(glob.glob(os.path.join(HERE, "ENSAIO_A_SECO_v417_*.json"))) if js(p).get("candidato_sha256") == C["sha256"]]
ENS = js(ens[-1]) if ens else {}
rod = [p for p in sorted(glob.glob(os.path.join(HERE, "RODADA_ENSAIO_v417_*.json")), key=os.path.getmtime) if js(p).get("candidato_sha256") == C["sha256"]]
ROD = js(rod[-1]) if rod else {}
cf = sorted(glob.glob(os.path.join(HERE, "CONFERENCIA_POS_RODADA_ENSAIO_v417_*.json")))
CF = js(cf[-1]) if cf else {}
N = js(os.path.join(HERE, "NADA_SE_PERDEU_v417.json")) if os.path.isfile(os.path.join(HERE, "NADA_SE_PERDEU_v417.json")) else {}
lib = P["biblioteca"]
OUT = os.path.join(HERE, "RESPONDER_AQUI_um_py_v417.md")
velho = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else ""


def resposta(n):
    m = re.search(r"RESPOSTA %d:\s*\n<!-- pergunta_%d_v417 -->\n(.*?)(?=\n## |\Z)" % (n, n), velho, re.S)
    return (m.group(1).strip("\n") if m else "")


ensaio_fr = ("O ensaio a seco deste candidato %s (`%s`)." % ("passou" if ENS.get("passou") is True else "NÃO passou", os.path.basename(ens[-1]))) if ens \
    else "O ensaio a seco deste candidato ainda não rodou."
rodada_fr = ("A rodada de ensaio deste candidato (a mesma rodada, numa pasta que nunca é instalada) terminou com código %s em %s min; o conferidor diz %s, %s de %s."
             % (ROD.get("rc"), round((ROD.get("duracao_do_programa_s") or 0) / 60), CF.get("veredito"), CF.get("n_ok"), CF.get("n"))) if ROD \
    else "A rodada de ensaio deste candidato ainda não rodou."
perdeu_fr = ("Dos teoremas das fontes da bancada, %s de %s estão no kernel do candidato, só com os três axiomas, cada um com a sua bandeira; dos %s teoremas dos "
             "arquivos de terceiros, %s estão no relatório de axiomas, sem bandeira." % (
                 num(N["total"]["no_audit_no_trio"]), num(N["total"]["teoremas_na_fonte_congelada"]), num(N["terceiros"]["teoremas_no_original"]),
                 num(N["terceiros"]["no_audit_no_trio"]))) if N.get("candidato_sha256") == C["sha256"] else "A conferência do «nada se perdeu» deste candidato ainda não rodou."
L = [
    "# O que o um.py v417 precisa de você", "",
    "Um lugar só para as perguntas da v417. Cada pergunta diz o que a sua resposta decide e o que não decide.", "",
    "## 1. A rodada que sela a v417 pode sair com esta página, quando a bancada fechar?", "",
    "A página que o `um.py` v417 carrega no artigo e publica, em português e em inglês:", "",
    "- a seção da v417, PT: `work\\cadeia_de_selo\\v417\\o_que_fica_claro_v417\\O_QUE_FICA_CLARO_v417.md` (sha16 `%s`); EN: `…\\O_QUE_FICA_CLARO_v417_en.md` (sha16 `%s`);" % (pg["pt"], pg["en"]),
    "- a seção própria da computação, com um item a mais no arco: PT `…\\P_IGUAL_NP_v417.md` (sha16 `%s`); EN `…\\P_IGUAL_NP_v417_en.md` (sha16 `%s`)." % (pg["npt"], pg["nen"]), "",
    "O candidato de hoje: `um.py` v417 sha16 `%s` (%s B), a v416 inteira, %d módulos novos da casa (os da pasta do executor) e %d arquivos da biblioteca pública %s "
    "(`%s`, commit `%s`), que entram com a referência em cada arquivo, no índice do programa e na página; escada %s → %s; %s declarações e %s teoremas no relatório de "
    "axiomas, nenhuma fora do trio. %s %s %s" % (
        C["sha256"][:16], num(C["bytes"]), len(C["pedras"]), C["n_terceiros"], lib["nome"], lib["repositorio"], lib["commit"], num(C["escada"][0]), num(C["escada"][1]),
        num(C["cobertura"]["decl"]), num(C["cobertura"]["thm"]), ensaio_fr, rodada_fr, perdeu_fr), "",
    "**Se a bancada mudar até você fechar**, eu congelo de novo e monto de novo com um comando (`fechar_v417.py`); o candidato e os números acima mudam, e esta página "
    "é reescrita com eles. Um módulo novo sem frase na página para a montagem e me avisa.", "",
    "**O que a v417 afirma:** a igualdade clássica das duas classes, escrita com as definições do livro-texto, equivale no kernel à fronteira (`PIgualNPClassico ↔ "
    "AFronteira`), com o teorema de Cook–Levin tomado da biblioteca pública; a fronteira equivale à existência de um leitor de unidade fixa [REAL]. Uma máquina padrão "
    "total decide SAT a partir da fita que traz só a fórmula, por enumeração, sem cota polinomial; nela, o eco é o sinal de que houve leitura, e o veredito falso é um "
    "eco presente, de um bit: o zero modular [REAL nos termos; a leitura é sua]. O veredito se lê num dígito na escala de β, na carga de meia-nat, e o leitor do mínimo "
    "calcula esse dígito a partir das cláusulas [REAL]. As realizações construídas têm custo exponencial nas famílias medidas [REAL].", "",
    "**O que a v417 não afirma:** que a fronteira esteja habitada, nem que as duas classes coincidam. As duas afirmações são equivalentes, e nenhuma tem termo no kernel: "
    "`AFronteira` segue [OPEN]. O gate não muda: é o da v416.", "",
    "**Como ela é selada (a partitura antes da rodada):** pela rodada curta, por ordem sua. Ela calcula os ritos, lê o pilar quântico já calculado (pela chave) e herda "
    "o autoteste do fecho da rodada completa da v416, porque a auditoria do kernel é a mesma, byte a byte; o selo diz isso com todas as letras. O que essa rodada decide: "
    "que o kernel novo compila e passa na auditoria, que todo registro sela, que o artigo sai, e que o selo fecha. O que ela não decide: o pilar e o autoteste "
    "recalculados (isso é da rodada completa, de cerca de 6 horas). Um negativo nela seria defeito da montagem, que se conserta e se roda de novo; não seria "
    "falsificação de nada da teoria.", "",
    "**«1: concordo» decide:** que a rodada que sela pode começar com a página e o candidato que estiverem fechados na hora. **«1: espera» decide:** que ela espera uma "
    "mudança sua na página. **Não decide:** a teoria nem a creditação.", "",
    "RESPOSTA 1:", "<!-- pergunta_1_v417 -->", resposta(1), "",
    "## 2. Três leituras suas que ainda não entraram", "",
    "- **(a) A pedra da fórmula**, {Física = Lógica = [P=nP] = TGL = [fase única] = 1 absoluto}: há uma composição por citação pronta, `FisicaLogicaPnPTGL` (seis faces, "
    "cada uma um termo do kernel; não inclui a fronteira). Entra na v417 com esse nome? Escreva `2a: entra`, `2a: espera` ou o nome que você quer.",
    "- **(b) O oráculo externo** (29/11: o oráculo externo é o programa terminal, o fecho no Nome, derivado do conjunto polinomial, que é a PALAVRA): a guarda de frases do "
    "programa só deixa a palavra «oráculo» passar ao lado da ressalva da tradução às classes de Turing (uma leitura decide; não é a igualdade das classes). Entra com essa "
    "ressalva ao lado? `2b: entra` ou `2b: espera`.",
    "- **(c) «o solver GF(2) = Tipo II; é a passagem»** (26/11): o sujeito é o gráviton, e isso já entrou como leitura ao lado da escalonadora. Falta dizer qual termo "
    "espelha «tipo II» e qual espelha «a passagem»; sem isso eu não invento espelho. `2c: <o que espelha>` ou `2c: espera`.", "",
    "**Decide:** o que entra na página e no kernel como leitura sua. **Não decide:** o lançamento (a pergunta 1). Sem resposta, as três ficam de fora e a v417 sai sem elas.", "",
    "RESPOSTA 2:", "<!-- pergunta_2_v417 -->", resposta(2), "",
    "## 3. A custódia precisa da sua palavra, na sessão dela", "",
    "A ferramenta de custódia hoje recusa um selo que não seja de rodada completa (`espelho.py`, l.295–296 e 300–301; `fatos.py`, l.591–592). Para publicar a v417 pela "
    "rodada curta, ela precisa aceitar o selo de versão intermediária, e mudar checagem da esteira é decisão sua com ela; eu não toco essas ferramentas. O aplicativo do "
    "Codex também lê o estado do autoteste. Nada a responder aqui: é só para você saber o que dizer lá.", "",
    "*(Gerado em %s por `abrir_perguntas_v417.py`; os números são lidos do candidato e dos recibos.)*" % datetime.datetime.now().strftime("%d/%m/%Y %H:%M"), ""]
b = "\n".join(L).encode("utf-8")
if os.path.isfile(OUT):
    with open("%s.bak_%s" % (OUT, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb") as f:
        f.write(open(OUT, "rb").read())
with open(OUT + ".tmp", "wb") as f:
    f.write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print(os.path.basename(OUT), len(b), "B | candidato", C["sha256"][:16], "| respostas guardadas:", [n for n in (1, 2) if resposta(n)])

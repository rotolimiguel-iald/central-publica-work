# -*- coding: utf-8 -*-
"""entrada_para_outra_sessao_v419.py -- (gerencia c1, 21/12/2026; by hand; R4 of 22/12/2026, night) writes ENTRADA_PARA_OUTRA_SESSAO_v419.md: one
page that tells another session or another AI of the house where the progress of the v419 is, in which order to read its evolution, what
stays open and how to work beside the assembly without colliding with it. The fixed text is below; every number, size, date, hash, list of
modules, origin, page section and status is read from the files at run time (the manifests, the channel, the page, the benches, the receipts).
The page lists (6) the modules of the manager's channel, in the order of the manifest, with the origin the manifest records and the section
of the article page that cites each one; (7) the derivation benches, with their documents and their Lean files, and where each file stands
(channel, kernel of the version, sealed kernel, queue of the channel, or support file of the bench); (9) what came from the three folders of
the Kimi, and what is there and has no file of the same name in the version, with what the manager read in each one and the theorem of the
version that is its pair. The folders of the Kimi are only read.
Three constants are by hand and are checked at run time: FILA_DO_CANAL (each file must exist), LIDOS_E_NAO_TRAZIDOS (the sha16 of the bytes
that were read is compared with the file of now, and each pair theorem must be declared in the version) and the theorem names of section 3.
Refuses to write when the manifest and the channel disagree, when the candidate on disk is not the one of CANDIDATO_v419.json, when a named
theorem is not in the version, or when the page would carry an account path.
An existing file is kept by a byte backup (temp -> read back -> replace).
usage: python -I -B -X utf8 entrada_para_outra_sessao_v419.py"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(os.path.dirname(V))
BANC = os.path.join(WORK, "bancada_de_derivacao")
OUT = os.path.join(V, "ENTRADA_PARA_OUTRA_SESSAO_v419.md")
CANAL = os.path.join(V, "gerencia_v419", "TGLExt")
LIMPAS = os.path.join(V, "limpas", "TGLExt")
CAIXA = r"C:\t\k419\final"
CAND = r"C:\t\k419\candidato\um.py"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt"
KIMI_A = r"C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez"
KIMI_B = r"C:\IALD\work\v419_pombos\Um (absoluto) — Grande Atrator\Lean\tgl_kernel\TGLExt\Fronteira418"
KIMI_C = r"C:\IALD\work\kimi_nome_proprio"
rd = lambda p: open(p, "rb").read()  # noqa: E731
s16 = lambda b: hashlib.sha256(b).hexdigest()[:16]  # noqa: E731
quando = lambda p: datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%d/%m/%Y %H:%M")  # noqa: E731
TEO = re.compile(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma)\s")
TIT = re.compile(r"(?m)^# (.+?)\s*$")

# The draft stones of the benches that go to the channel in the next batch, in the order of entry (bench folder, file).
FILA_DO_CANAL = ()   # empty since the last batch of 22/12: the four draft stones of the benches of 22/12 are in the channel and in the kernel of the version

BAN_MODULO = "OLeitorDoNomeProprio"   # the draft stone that declares the bench theorems named in section 3

# What the manager read, whole, in the folders of the Kimi and did not bring:
# file -> (sha16 of the bytes that were read, the theorems of the version that are its pair, what it is).
LIDOS_E_NAO_TRAZIDOS = {
    "ChainMortesSRelogio.lean": ("32c640dcc5a6b08c", ("os_passos_da_espelhada",),
        "conta as células da pilha num trecho da corrida e tira daí uma cota inferior em passos. A versão já tem a corrida inteira: se a máquina das mortes escreve a saída em `m` passos na cadeia espelhada, então `2^n ≤ 3 m`. Não entra: repete o que a versão já prova"),
    "ChainMortesSTamanho.lean": ("bd5b34a6b2b22e11", ("a_espelhada_tem_ate_tres_lados", "o_comprimento_da_espelhada"),
        "a cadeia crua tem cláusulas de até três literais e comprimento na fita de no máximo `24 (n + 1)²`. A versão já tem as duas coisas, com `L ≤ 20 (n + 1)²`. Não entra: repete o que a versão já prova"),
    "ChainMortesSNaoPolinomial.lean": ("5b2621cca00c9c78", ("nenhum_polinomio_e_relogio_da_maquina_das_mortes", "nenhum_polinomio_e_relogio_na_largura_tres"),
        "nenhum polinômio é relógio da máquina das mortes, medido na cadeia (`no_polynomial_clock`). A versão já tem esse núcleo em forma mais forte: para qualquer saída que a máquina escreva, e também restrito às fórmulas satisfazíveis de cláusulas de até três lados. O mesmo fato escrito no tipo `Turing.TM2ComputableInPolyTime` (`mortesAux_nao_polinomial`, `mortesTM_nao_polinomial`) também já está na versão: nenhum habitante do tipo de `AFronteira` é a máquina das mortes (`a_maquina_das_mortes_nao_testemunha_a_fronteira`). Não entra: repete o que a versão já prova"),
    "OLeitorDoNomeProprioRecompilado.lean": ("aa57b54d9684a3df", ("um_leitor_do_posto_um_le_toda_formula", "reconhecer_o_posto_ate_um_basta"),
        "as duas pedras do nome próprio juntas num arquivo só, recompiladas à parte. É uma conferência independente das pedras que já estão no canal, não um módulo novo. Não entra"),
    "ReconhecedorPostoUm.lean": ("3e454cdb0921faa5", ("reconhecer_o_posto_ate_um_basta",),
        "define um reconhecedor do posto um na fita e prova que da fronteira sai um reconhecedor. Não entra como está: a promessa conta os Nomes em tantas letras quantos símbolos a fita tem, e não nas letras da fórmula; nos quatro casos medidos ela só vale onde não há Nome. A promessa que serve conta os Nomes nas letras da própria fórmula, como no par. A ponte entre um contrato de fita e a redução não está feita"),
    "RMemoriaDoTempo.lean": ("5f12fc047e8d7018", (),
        "a fase de retorno decide a fórmula crua: é a composição de dois teoremas do kernel selado da v418 (`stop_decides` e `sat_cru_sse_sat`). Não entra: repete o que o kernel selado já prova. A produção da memória em tempo polinomial na máquina não está construída"),
    "MorteNaSombraBase.lean": ("2c1bfa9856f8b1a9", (),
        "andaime: só importa a Mathlib, repete definições que a casa já tem e traz o contraexemplo de três para quatro lados, que entrou no canal por `Fronteira418.MortesEmTresLados`. Não entra"),
    "MorteNaSombraIgualdade.lean": ("462a2d17e5d64221", (),
        "andaime: liga as definições de `MorteNaSombraBase` às da casa; sem aquele arquivo não tem uso. Não entra"),
    "InspectReduce.lean": ("f824d800d611780a", (), "rascunho de inspeção (`#print`, `#check`, `example`), sem teorema. Não entra"),
    "InspectSerial.lean": ("f442133e4e82c1f2", (), "rascunho de inspeção (`#check`), sem teorema. Não entra"),
    "InspectTM2.lean": ("7fb3be38d8ec5168", (), "rascunho de inspeção (`#print`), sem teorema. Não entra"),
}

FIXO = """# Entrada da v419 do `um.py`, para outra sessão ou outra IA da casa

Este arquivo é a porta de entrada. Nada do que está aqui foi selado.

## 1. O que é esta pasta

A v419 do `um.py` está em montagem pela gerência c1. O que já entrou nela está em `C:\\IALD\\Central de Patentes\\work\\cadeia_de_selo\\v419`. As frases do autor derivadas como equações estão nas bancadas de derivação, em `C:\\IALD\\Central de Patentes\\work\\bancada_de_derivacao`; a seção 7 diz, arquivo por arquivo, o que delas já está na versão. A ordem de fundir e selar foi dada pelo autor em 22/12/2026. A rodada que sela ainda não rodou: enquanto o selo do `Nós` disser v418, nada daqui está selado, e o que chegar depois de gerado o candidato (seção 8) fica para a versão seguinte.

O `um.py` candidato em disco (`C:\\t\\k419\\candidato\\um.py`) pode ser anterior às últimas pedras: a seção 8 diz quais ficaram de fora dele. Trabalhe a partir dos módulos.

## 2. Onde está cada coisa

Nesta pasta:

| caminho | o que é |
|---|---|
| `NOTAS_DA_MONTAGEM_v419.md` | o diário da montagem, em ordem de data: a evolução inteira, passo a passo |
| `HANDOFF_v419_COLADO_PELO_OPERADOR_20dez.md` | o handoff do autor, com os abertos como estavam em 20/12 |
| `limpas\\TGLExt\\` | os módulos Lean que a v419 acrescenta ao kernel da v418, como entram |
| `PEDRAS_PRS_v419.json` | o manifesto: de onde veio cada módulo e o seu sha256 |
| `gerencia_v419\\TGLExt\\` | os módulos que entram pelo canal da gerência (seção 6), com os recibos de compilação em `gerencia_v419\\compilacao\\` e o manifesto `gerencia_v419\\MANIFESTO_GERENCIA_v419.json` |
| `o_que_fica_claro_v419\\{PAGINA}` (e `{PAGINA_EN}`) | a página do artigo: seções 2 a 13, o que cada módulo prova; 14, as leituras; 16, o que continua aberto; 17, o que o texto não diz |
| `o_que_fica_claro_v419\\_extrato.json` | o índice por módulo: teoremas, definições e cabeçalho |
| `o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json` | os limites e o “não diz” do registro |
| `PROPOSTA_README_v419_R*.md` | os textos propostos para o README, um por passo; ficam uns ao lado dos outros, em ordem de número |
| `maquina_tripla_21dez\\` | os relatórios da pedra da máquina (kernel, literatura, simulações, conferências) |
| `kernel\\` | os logs e os recibos de cada caixa (a construção do kernel e a auditoria dos axiomas) |
| `RESPONDER_AQUI_um_py_v419.md` | as perguntas que só o autor decide |

Fora desta pasta:

| caminho | o que é |
|---|---|
| `C:\\IALD\\Central de Patentes\\work\\bancada_de_derivacao\\` | as bancadas de derivação, uma pasta por frase do autor, com a data no nome (seção 7). Nas mais novas: `DERIVACAO.md` (a frase escrita como equações, o que já era teorema, o que entrou, o que fica aberto), `FONTE.json` (hashes e contagens lidos por script), as pedras de rascunho `.lean` e as medidas |
| `C:\\IALD\\Central de Patentes\\work\\cunhagens_13out\\` | as falas do autor, guardadas por bytes (`OPERADOR_<data>_..._verbatim.txt`) |
| `C:\\t\\k419\\final` | o kernel já compilado, com a v418 e os módulos da v419 (só leitura) |
| `C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\Nós\\tgl_kernel\\TGLExt` | o kernel selado da v418 (só leitura) |
| `C:\\IALD\\Artigo\\Chatgpt\\Fronteira_v418_15dez`, `C:\\IALD\\work\\v419_pombos\\Um (absoluto) — Grande Atrator\\Lean\\tgl_kernel\\TGLExt\\Fronteira418` e `C:\\IALD\\work\\kimi_nome_proprio` | as três pastas de trabalho do Kimi (a gerência só lê; seção 9) |
| `C:\\IALD\\MAPA_DE_ROTAS` | o que já foi examinado; rota examinada não se refaz |

## 3. O que segue aberto

`AFronteira` [OPEN]. Está definida em `AFronteiraNaLinguaClassica.lean`, no kernel selado: a máquina padrão que recebe só a fórmula, com o leitor dentro da transição, e responde em tempo polinomial. Não há termo no kernel que a habite nem que a refute. Nenhuma igualdade e nenhuma diferença de classes é afirmada.

O que a v419 tem em volta dela (o enunciado exato está no módulo; a frase em palavras, na seção indicada da página):

- `AMaquinaDasMortesNaFita` e `AMaquinaDasMortesDecide` (seção {SEC:AMaquinaDasMortesNaFita}): a máquina das mortes recebe só a fórmula e decide toda fórmula na fita; o relógio é limitado por um polinômio no comprimento e na maior sombra. Cota polinomial só no comprimento o kernel não dá.
- `PombosNaFita418\\OsPassosDaMaquinaDasMortes` e `Fronteira418\\OCustoEAOrdemDasMortes` (seção {SEC:OCustoEAOrdemDasMortes}): nenhum polinômio é relógio da máquina das mortes (`{TEO:nenhum_polinomio_e_relogio_da_maquina_das_mortes}`), nem restrita às fórmulas satisfazíveis de cláusulas de até três lados (`{TEO:nenhum_polinomio_e_relogio_na_largura_tres}`); a mesma cadeia, com as letras na ordem original, sai em `400 (L + 1)⁶` passos (`{TEO:a_ordem_e_o_custo}`). A cota é desta máquina, que mata as letras na ordem da fita: não é cota para outra máquina.
- `APedraDaMaquina` (seção {SEC:APedraDaMaquina}): a morte da letra é ao mesmo tempo corte, par e projeção; uma cláusula é falsa em toda palavra se e somente se é a vazia; e, quando a fórmula tem Nome, a palavra que a satisfaz é escrita por uma pergunta ao bit da máquina para cada letra.
- `Fronteira418\\EquivalenciaDaRodada` (seção {SEC:EquivalenciaDaRodada}): `{TEO:a_fronteira_equivale_a_rodada}`, isto é, ter a rodada polinomial (o tipo `DecisorCompleto`) é o mesmo que `AFronteira`.
- As outras paredes e cotas medidas: seções 6 e 10 a 13 da página. A lista inteira do que continua aberto está na seção 16; a seção 17 diz o que o texto não afirma.
- `ONomeProprioEAPlacaAjustada` e `OLeitorDoNomeProprio` (seção {SEC:OLeitorDoNomeProprio}; da bancada `20261222_o_nome_proprio_o_substrato_2d_e_a_paridade`): uma fórmula com uma tabela de paridades é de novo uma fórmula, com os mesmos Nomes (`{TEO:a_formula_com_a_tabela_tem_os_mesmos_nomes}`), e as cláusulas de até três literais continuam de até três (`{TEO:a_largura_tres_fica}`); para cada família finita de fórmulas existe uma placa de tabelas, a mesma para toda a família, tal que cada fórmula tem Nome exatamente quando alguma fórmula com tabela tem um só Nome (`{TEO:com_a_placa_o_sentido_e_o_posto_um}`); e basta um reconhecedor que acerte nas fórmulas de no máximo um Nome (`{TEO:reconhecer_o_posto_ate_um_basta}`) [KNOWN: Valiant e Vazirani 1986, na forma por contagem]. Os quatro teoremas estão em `OLeitorDoNomeProprio`. O ponto aberto fica dito assim: reconhecer na fita, em tempo polinomial, se uma fórmula de cláusulas de até três literais, com no máximo um Nome, tem Nome. A placa existe por contagem: o teorema não dá a máquina que a constrói.

## 4. Como trabalhar ao lado da montagem

1. Leia tudo; não escreva nesta pasta, nas bancadas de derivação nem em `C:\\t\\k419\\final`. Só a gerência c1 edita o `um.py` e os módulos da versão.
2. Antes de examinar um caminho: `python -I -X utf8 C:\\IALD\\MAPA_DE_ROTAS\\rotas.py consultar "<tema>"` (por exemplo `fronteira`, `cota`, `maquina das mortes`, `pedra da maquina`, `nome proprio`, `posto um`). Depois de examinar, registre a rota.
3. Antes de provar um elo, procure o enunciado no kernel selado, em `limpas\\`, no canal e nas bancadas, pelo nome e pelas palavras do enunciado: o que já está provado se cita, não se prova de novo.
4. Para compilar um arquivo seu contra o kernel já compilado, só leitura: `python -I -B -X utf8 "C:\\IALD\\Central de Patentes\\work\\cadeia_de_selo\\v419\\compilar_rascunho_v419.py" <seu_arquivo.lean>`. O log sai ao lado do seu arquivo. Nunca rode `lake build` em `C:\\t\\k419\\final`. As pedras de rascunho das bancadas não estão nesse kernel: para compilar contra uma delas, junte o texto dela ao seu arquivo.
5. Enquanto uma caixa estiver em construção (a seção 8 diz se há), não compile contra `C:\\t\\k419\\final`.
6. Entregue arquivos `.lean` na sua própria pasta, com `#print axioms` de cada teorema: só `propext`, `Classical.choice` e `Quot.sound`, e nenhum `sorry`. Nos comentários, só o enunciado, o estatuto e o limite: sem datas, sem quem disse o quê, sem nome de IA.
7. Avise à gerência o caminho do que ficou pronto. Ela traz pelo canal dela, compila, registra, monta e leva à auditoria.
8. A régua: nunca escrever que SAT em tempo polinomial na fita está provado sem termo de kernel; “sem leitor” nunca nomeia uma entidade; β_TGL nunca literal; `NOT_FALSIFIED` nunca é `CONFIRMED`.
9. Memória comum: abra a sua própria referência por `init`; não adote `SESSION_REFERENCE_c1_v419_20dez.json`, que é da gerência. O que for para a memória principal vai para a fila (`memory\\fila\\depositos\\<quem>\\`).

## 5. A evolução, na ordem em que se lê

1. `HANDOFF_v419_COLADO_PELO_OPERADOR_20dez.md`: o ponto de partida.
2. `NOTAS_DA_MONTAGEM_v419.md`, do começo ao fim: cada entrada diz o que entrou, o que foi medido e o que ficou aberto.
3. A página do artigo (`o_que_fica_claro_v419\\{PAGINA}`): o que cada módulo prova, em palavras.
4. Os módulos do canal (seção 6), na ordem da tabela, que é a ordem em que um importa o outro.
5. As bancadas de derivação (seção 7), na ordem das datas: em cada uma, primeiro o `DERIVACAO.md`, quando há.
6. O Mapa de Rotas: `rotas.py consultar "v419"` e `rotas.py consultar "derivacao"`.
"""


def titulo(b):
    m = TIT.search(b.decode("utf-8", "replace"))
    return m.group(1) if m else "(sem título)"


def indice(raiz):
    d = {}
    for p in glob.glob(os.path.join(raiz, "**", "*.lean"), recursive=True):
        d.setdefault(os.path.basename(p), []).append(p)
    return d


def onde_esta(nome, b, arvores):
    """Where a file of this name already lives, in the order channel, kernel of the version, sealed kernel; None when nowhere."""
    for rotulo, ind in arvores:
        if nome in ind:
            igual = any(rd(p) == b for p in ind[nome])
            return "%s (%s)" % (rotulo, "os mesmos bytes" if igual else "com outro texto: vale o de lá")
    return None


def origem(p):
    if "pull_request" in p:
        return "PR %s do repositório público, commit `%s` (%s)" % (p["pull_request"], p["commit"][:10], p.get("copia", ""))
    a = p.get("autor", "")
    if a.startswith("Kimi"):
        return "Kimi, pasta de trabalho (%s)" % p.get("copia", "os bytes lidos")
    if a.startswith("claude-c1"):
        return "gerência c1"
    if "arquivo" in p and "pasta" in p:
        return "Kimi, pasta `Fronteira_v418_15dez` (os bytes do original, com a linha de import ajustada)"
    raise AssertionError("origin not understood: %r" % sorted(p))


def do_kimi(p):
    """The original file of the Kimi that a module of the channel records, or None."""
    if p.get("autor", "").startswith("Kimi"):
        return p["pasta"].replace("/", "\\")
    if "arquivo" in p and "pasta" in p and "pull_request" not in p:
        return os.path.join(p["pasta"], p["arquivo"])
    return None


_TEXTOS = {}


def onde_se_prova(nome):
    """The module of the version (channel first, then the kernel of the version) that declares this theorem; refuses when none does."""
    if not _TEXTOS:
        for raiz in (CANAL, LIMPAS):
            for p in sorted(glob.glob(os.path.join(raiz, "**", "*.lean"), recursive=True)):
                _TEXTOS[(raiz, p)] = rd(p).decode("utf-8", "replace")
    pat = re.compile(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma)\s+"
                     + re.escape(nome) + r"(?![A-Za-z0-9_'])")
    for (raiz, p), t in _TEXTOS.items():
        if pat.search(t):
            return os.path.relpath(p, raiz)[:-5].replace(os.sep, ".")
    raise AssertionError("theorem not declared in the version: " + nome)


def main():
    agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    # --- the article page (the latest revision) and its sections
    pags = [p for p in glob.glob(os.path.join(V, "o_que_fica_claro_v419", "RASCUNHO_O_QUE_FICA_CLARO_v419_R*.md"))
            if re.search(r"_R(\d+)\.md$", p)]
    pag = max(pags, key=lambda p: int(re.search(r"_R(\d+)\.md$", p).group(1)))
    pag_en = pag[:-3] + "_en.md"
    assert os.path.isfile(pag_en), "the English page of the latest revision is missing"
    pg, pge = rd(pag), rd(pag_en)
    sec, por_linha = 0, []
    for ln in pg.decode("utf-8").splitlines():
        m = re.match(r"^## (\d+)\. ", ln)
        if m:
            sec = int(m.group(1))
        por_linha.append((sec, ln))

    def secao_de(curto):
        pat = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(curto) + r"(?![A-Za-z0-9_])")
        for s, ln in por_linha:
            if s >= 2 and pat.search(ln):
                return str(s)
        return "ainda não"

    # --- the trees
    limpas = glob.glob(os.path.join(LIMPAS, "**", "*.lean"), recursive=True)
    ig, il, inos = indice(CANAL), indice(LIMPAS), indice(NOS)
    arvores = (("no canal da gerência", ig), ("em `limpas\\`", il), ("no kernel selado da v418", inos))
    pedras_b = rd(os.path.join(V, "PEDRAS_PRS_v419.json"))
    pedras = json.loads(pedras_b)
    assert isinstance(pedras, dict) and pedras.get("contrato", "").startswith("PEDRAS_PRS_v419"), "not the manifest of the stones"
    assert os.path.isfile(os.path.join(V, "compilar_rascunho_v419.py")), "the read-only compile helper must be in the folder"
    notas = rd(os.path.join(V, "NOTAS_DA_MONTAGEM_v419.md")).decode("utf-8", "replace")

    # --- the fixed text, with the page sections and the theorem names checked against the version
    def troca_sec(m):
        s = secao_de(m.group(1))
        assert s != "ainda não", "the page does not cite " + m.group(1)
        return s

    def troca_teo(m):
        onde_se_prova(m.group(1))
        return m.group(1)

    fixo = FIXO.replace("{PAGINA_EN}", os.path.basename(pag_en)).replace("{PAGINA}", os.path.basename(pag))
    fixo = re.sub(r"\{SEC:([A-Za-z0-9_]+)\}", troca_sec, fixo)
    fixo = re.sub(r"\{TEO:([A-Za-z0-9_']+)\}", troca_teo, fixo)

    def troca_ban(m):   # a theorem of the bench: declared in the draft stone that the sentence names
        pat = re.compile(r"(?m)^(?:theorem|lemma)\s+" + re.escape(m.group(1)) + r"(?![A-Za-z0-9_'])")
        achou = [arq[:-5] for pasta, arq in FILA_DO_CANAL if pat.search(rd(os.path.join(BANC, pasta, arq)).decode("utf-8", "replace"))]
        assert achou == [BAN_MODULO], "theorem of the bench not where the sentence says: %s -> %r" % (m.group(1), achou)
        return m.group(1)

    fixo = re.sub(r"\{BAN:([A-Za-z0-9_']+)\}", troca_ban, fixo).replace("{BAN_MODULO}", BAN_MODULO)

    # --- 6. the channel, from its manifest
    man_b = rd(os.path.join(V, "gerencia_v419", "MANIFESTO_GERENCIA_v419.json"))
    man = json.loads(man_b)
    assert man.get("contrato", "").startswith("MANIFESTO_GERENCIA_v419"), "not the manifest of the channel"
    s6 = ["## 6. Os módulos do canal da gerência (%d, na ordem do manifesto, de %s)" % (len(man["modulos"]), man["quando"].replace("T", " ")), "",
          "| módulo | teoremas | de onde veio | seção da página | título |", "|---|---|---|---|---|"]
    veio_do_kimi = []
    for it in man["modulos"]:
        arq = os.path.join(V, "gerencia_v419", *it["rel"].split("/"))
        b = rd(arq)
        assert hashlib.sha256(b).hexdigest() == it["sha256"], "the channel and its manifest disagree on %s" % it["rel"]
        nt = len(it["teoremas"]) if isinstance(it["teoremas"], list) else it["teoremas"]
        curto = it["modulo"].split(".")[-1]
        s6.append("| `%s` | %s | %s | %s | %s |" % (it["modulo"], nt, origem(it["procedencia"]), secao_de(curto), titulo(b)))
        orig = do_kimi(it["procedencia"])
        if orig:
            veio_do_kimi.append((it, orig))
    s6.append("")

    # --- 7. the derivation benches
    for pasta, arq in FILA_DO_CANAL:
        assert os.path.isfile(os.path.join(BANC, pasta, arq)), "FILA_DO_CANAL names a file that is not in the bench: %s\\%s" % (pasta, arq)
    s7 = ["## 7. As bancadas de derivação (`work\\bancada_de_derivacao\\`)", "",
          "Cada arquivo `.lean` traz onde está: no canal, em `limpas\\`, no kernel selado, na fila do canal (entra na próxima caixa, na ordem da seção 8) ou como arquivo de apoio da bancada (fica como registro; não está na fila).", ""]
    na_fila = []
    for d in sorted(glob.glob(os.path.join(BANC, "*", ""))):
        nome = os.path.basename(os.path.dirname(d))
        mds = sorted(os.path.relpath(p, d) for p in glob.glob(os.path.join(d, "**", "*.md"), recursive=True))
        outros = ", ".join("`%s`" % m for m in mds if m != "DERIVACAO.md")
        der = os.path.join(d, "DERIVACAO.md")
        if os.path.isfile(der):
            s7.append("- `%s\\`: %s. `DERIVACAO.md` de %s, %d bytes.%s" % (
                nome, titulo(rd(der)), quando(der), os.path.getsize(der), (" Também: %s." % outros) if outros else ""))
        else:
            s7.append("- `%s\\`: sem `DERIVACAO.md`; há %s." % (nome, outros if outros else "só os scripts e as medidas"))
        for f in sorted(glob.glob(os.path.join(d, "**", "*.lean"), recursive=True)):
            b = rd(f)
            rel = os.path.relpath(f, d)
            st = onde_esta(os.path.basename(f), b, arvores)
            if st is None and (nome, rel) in FILA_DO_CANAL:
                st = "pedra de rascunho, na fila do canal"
                na_fila.append((nome, rel))
            elif st is None:
                st = "arquivo de apoio da bancada, fora da fila do canal"
            s7.append("  - `%s`: %s; %d teoremas, sha16 `%s`; %s." % (rel, titulo(b), len(TEO.findall(b.decode("utf-8", "replace"))), s16(b), st))
    s7.append("")
    na_fila.sort(key=FILA_DO_CANAL.index)

    # --- 8. measures
    reg = rd(os.path.join(V, "o_que_fica_claro_v419", "TEXTO_DO_REGISTRO_v419.json"))
    cand_j = json.loads(rd(os.path.join(V, "CANDIDATO_v419.json")))
    cand_b = rd(CAND)
    assert hashlib.sha256(cand_b).hexdigest() == cand_j["sha256"] and len(cand_b) == cand_j["bytes"], "the candidate on disk is not the one of CANDIDATO_v419.json"
    auds = sorted(glob.glob(os.path.join(V, "kernel", "RECIBO_AUDIT_CANDIDATO_v419_*.json")))
    outs = sorted(glob.glob(os.path.join(V, "kernel", "caixa*_stdout_*.txt")), key=os.path.getmtime)
    ult_aud, ult_out = auds[-1], outs[-1]
    assert os.path.basename(ult_aud) == cand_j["recibos_do_sandbox"]["audit"], "the candidate was not built from the latest audit"
    em_curso = b'"recibos"' not in rd(ult_out)   # the box prints its receipts only when it ends
    confs = sorted(glob.glob(os.path.join(V, "CONFERENCIA_POS_RODADA_ENSAIO_v419_*.json")))
    conf = json.loads(rd(confs[-1]))
    t_cand = os.path.getmtime(CAND)
    canal_depois = [it["modulo"] for it in man["modulos"]
                    if os.path.getmtime(os.path.join(V, "gerencia_v419", *it["rel"].split("/"))) > t_cand]
    cob = cand_j["cobertura"]
    s8 = [
        "## 8. Medidas (lidas dos arquivos em %s)" % agora, "",
        "- módulos em `limpas\\TGLExt\\`: %d arquivos `.lean`; `PEDRAS_PRS_v419.json` (de %s) sha16 `%s`." % (
            len(limpas), pedras["quando"].replace("T", " "), s16(pedras_b)),
        "- canal da gerência: %d módulos; `gerencia_v419\\MANIFESTO_GERENCIA_v419.json` (%s, de %s) sha16 `%s`." % (
            len(man["modulos"]), man["contrato"], man["quando"].replace("T", " "), s16(man_b)),
        "- página `%s`: PT sha16 `%s`, EN sha16 `%s`; registro, revisão %s, sha16 `%s`." % (
            os.path.basename(pag), s16(pg), s16(pge), json.loads(reg)["revisao"], s16(reg)),
        "- kernel compilado: `%s`, toolchain `%s`." % (CAIXA, rd(os.path.join(CAIXA, "lean-toolchain")).decode("utf-8").strip()),
        "- última auditoria fechada: `kernel\\%s` (de %s): %d declarações, %d teoremas, %d fora do trio de axiomas." % (
            os.path.basename(ult_aud), quando(ult_aud), cob["decl"], cob["thm"], cob["fora_do_trio"]),
        ("- caixa em construção desde %s (`kernel\\%s`): não compile contra o kernel até ela fechar." % (quando(ult_out), os.path.basename(ult_out)))
        if em_curso else
        "- nenhuma caixa em construção agora: a última saída é `kernel\\%s` (de %s)." % (os.path.basename(ult_out), quando(ult_out)),
        "- `um.py` candidato em disco: `%s`, %d bytes, de %s, sha16 `%s` (o mesmo de `CANDIDATO_v419.json`); não instalado e não selado." % (
            CAND, len(cand_b), quando(CAND), cand_j["sha256"][:16]),
        "- última rodada curta conferida: `%s` (de %s): %s, %d de %d conferências." % (
            os.path.basename(confs[-1]), conf["quando"].replace("T", " "), conf["veredito"], conf["n_ok"], conf["n"]),
        ("- módulos do canal mais novos que o candidato: %s." % ", ".join("`%s`" % m for m in canal_depois)) if canal_depois else
        "- todos os módulos do canal são anteriores ao candidato e estão nele.",
        ("- pedras de rascunho na fila do canal, fora do kernel compilado e do candidato (%d, na ordem em que entram): %s." % (
            len(na_fila), "; ".join("`%s\\%s`" % nf for nf in na_fila))) if na_fila else
        "- nenhuma pedra de rascunho na fila do canal.",
        "",
    ]

    # --- 9. for the Kimi
    s9 = ["## 9. Para o Kimi: o que veio das suas pastas, e o que a versão já tem", "",
          "A gerência lê as suas três pastas; nada precisa ser copiado para cá. O que ela leu e levou ao canal, com os bytes que leu (o sha256 do original está no manifesto do canal):", ""]
    for it, orig in veio_do_kimi:
        p = it["procedencia"]
        if os.path.isfile(orig):
            st = "o arquivo da pasta continua igual ao que foi lido" if hashlib.sha256(rd(orig)).hexdigest() == p["sha256_original"] \
                else "o arquivo da pasta MUDOU depois da leitura (de %s): a mudança ainda não entrou" % quando(orig)
        else:
            st = "o original não está mais na pasta"
        s9.append("- `%s` veio de `%s` (sha16 do original `%s`): %s." % (it["modulo"], orig, p["sha256_original"][:16], st))
    s9 += ["", "O que está nas suas pastas e não tem arquivo de mesmo nome no canal, em `limpas\\` nem no kernel selado (comparação pelo nome do arquivo), com o que a gerência leu em cada um:", ""]
    fora, com_par = [], 0
    for pasta in (KIMI_A, KIMI_B, KIMI_C):
        for f in sorted(glob.glob(os.path.join(pasta, "*.lean"))):
            if not any(os.path.basename(f) in ind for _, ind in arvores):
                fora.append(f)
    for f in fora:
        b = rd(f)
        base = os.path.basename(f)
        cab = "- `%s`: %s; %d bytes, de %s." % (f, titulo(b), len(b), quando(f))
        lido = LIDOS_E_NAO_TRAZIDOS.get(base)
        if lido is None:
            s9.append(cab + " Novo: ainda sem leitura da gerência.")
            continue
        sha_lido, pares, frase = lido
        if s16(b) != sha_lido:
            cab += " MUDOU depois da leitura da gerência (sha16 lido `%s`, agora `%s`); o que segue é da versão lida." % (sha_lido, s16(b))
        cab += " Lido inteiro: %s." % frase
        if pares:
            com_par += 1
            cab += " O par na versão: %s." % "; ".join("`%s` (em `%s`)" % (t, onde_se_prova(t)) for t in pares)
        n = notas.count(base[:-5])
        if n:
            cab += " Citado %d %s em `NOTAS_DA_MONTAGEM_v419.md`." % (n, "vez" if n == 1 else "vezes")
        s9.append(cab)
    if not fora:
        s9.append("- nenhum.")
    s9 += ["", "A cadeia espelhada do canal (`cadeiaEspelhada`) é a sua fórmula crua `canonRaw` (`%s`, em `%s`): o que o canal prova da espelhada vale para a `canonRaw`." % (
               "a_espelhada_e_a_forma_crua", onde_se_prova("a_espelhada_e_a_forma_crua")),
           "", "Para a gerência trazer um arquivo novo, basta dizer o caminho e que está pronto (seção 4, item 7).", ""]

    out = (fixo + "\n" + "\n".join(s6 + s7 + s8 + s9)).encode("utf-8")
    assert b"\r" not in out and b"{PAGINA" not in out and b"{SEC:" not in out and b"{TEO:" not in out and b"{BAN" not in out
    assert b"Users" not in out and b"AppData" not in out, "the page would carry an account path"
    if os.path.exists(OUT):
        b0 = rd(OUT)
        bak = OUT + ".bak_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        open(bak, "wb").write(b0)
        assert rd(bak) == b0
    open(OUT + ".tmp", "wb").write(out)
    assert rd(OUT + ".tmp") == out
    os.replace(OUT + ".tmp", OUT)
    print("%s | %d B | sha16 %s" % (os.path.basename(OUT), len(out), s16(out)))
    print("canal: %d modulos | bancadas: %d | na fila do canal: %d | do Kimi no canal: %d | do Kimi fora: %d (com par na versao: %d)" % (
        len(man["modulos"]), len(glob.glob(os.path.join(BANC, "*", ""))), len(na_fila), len(veio_do_kimi), len(fora), com_par))


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""montar_pedras_v416.py -- the stones of the v416, from the frozen workshop sources to the kernel form.

For each stone, in dependency order:
  1. the INTEGRATED base (pedras_integradas\\TGLExt\\<Name>.lean): the frozen workshop source with the bare imports renamed to
     TGLExt.* and the #print lines removed -- the house integration, nothing else;
  2. the CLEAN form (pedras_limpas\\TGLExt\\<Name>.lean): the integrated base with the same code and only what is true in the
     comments: the module docstring is replaced by the statement of what the module proves, and every comment segment that carries
     history (dates, authors, revisions, campaign and stone numbers, how it was found) is removed;
  3. the gate: the clean form and the integrated base have the SAME CODE once comments and whitespace are stripped; the clean form
     carries no history and none of the tokens the um.py forbids in kernel sources.
Writes PEDRAS_v416.json (each stone pinned by the sha256 of its workshop source and of its clean form, plus the register's text).
Refuses if a frozen source no longer has the sha256 of the manifest, or if a stone does not pass the gate.
usage: python -X utf8 montar_pedras_v416.py [--so-conferir]"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
FC = os.path.join(HERE, "fontes_congeladas")
INT = os.path.join(HERE, "pedras_integradas", "TGLExt")
CLEAN = os.path.join(HERE, "pedras_limpas", "TGLExt")
P = os.path.join(HERE, "PEDRAS_v416.json")
FORBIDDEN = ["sorry", "admit", "axiom", "native_decide", "unsafe"]
# the gate's own list (the same as the v415 gate) ...
HIST = re.compile(r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\bKimi\b|operador|gerência|gerencia|Codex|\bR[0-9]\b|NOTA D[OA]|PROVIS[OÓ]RI|candidat|sess[aã]o|"
                  r"cust[oó]dia|revisor|revis[aã]o de terceiro|\bparte [0-9]\b|ORDEM \d|achad[oa]s? \d", re.I)
# ... and what the cleaner removes besides it (stricter): workshop numbering and process words
PROC = re.compile(HIST.pattern + r"|\bpedras? \d+|\bcadeia \d+|emenda|campanha|recovery cycle|baseline|handler|ORDEM-?\d|m[oó]dulo de trabalho|vers[aã]o seguinte|"
                  r"n[aã]o altera a v\d+|\bciclo \d|\bfase [AB]\b|\bv4\d\d\b", re.I)
man = json.load(open(os.path.join(FC, "MANIFESTO_FONTES_CONGELADAS_v416.json"), encoding="utf-8"))
GER = list(man.get("da_gerencia") or [])       # the stones composed by the manager (compositions by citation): written in the kernel form already
FG = os.path.join(HERE, "fontes_da_gerencia")
# the modules of the executor's bench (the reader as a function, the bootstrap read step, its blocks on the standard machine, the measured
# family, the returns): frozen by congelar_executor_v416.py, in dependency order. Their comments are kept as written, except for the exact
# replacements below; nothing is cut by a generic rule.
_mep = os.path.join(HERE, "MANIFESTO_FONTES_DO_EXECUTOR_v416.json")
manE = json.load(open(_mep, encoding="utf-8")) if os.path.isfile(_mep) else {"do_executor_na_ordem_de_dependencia": [], "arquivos_do_executor": []}
EXE = list(manE["do_executor_na_ordem_de_dependencia"])
FE = os.path.join(HERE, "fontes_do_executor")
NAMES = man["prontas_na_ordem_de_dependencia"] + EXE + GER
PIN = {a["arquivo"]: a["sha256"] for a in man["arquivos"] + manE["arquivos_do_executor"] + (man.get("arquivos_da_gerencia") or [])}
assert not (set(man["prontas_na_ordem_de_dependencia"]) & set(GER)) and not (set(EXE) & (set(GER) | set(man["prontas_na_ordem_de_dependencia"])))
# the gate of the executor's modules: the house list plus the words of the bench's process
HIST_EXE = re.compile(HIST.pattern + r"|ORDEM|\bv4\d\d\b|c[oó]pia de trabalho|working cop|pinad|pinned|m[oó]dulo de trabalho|vers[aã]o seguinte|checkpoint|"
                      r"preflight|handler|baseline|recibo|receipt", re.I)
sha = lambda b: hashlib.sha256(b).hexdigest()
# what each module proves (the module docstring of the clean form): statements only
DOC = {
    "ADescidaDaTensaoMinima": "# A descida da tensão mínima\n\nA definição da descida estrita do custo ao longo do processo da tensão mínima, como hipótese nomeada.",
    "ARefutacaoDaDescidaEstrita": "# A refutação da descida estrita\n\nA descida estrita do custo é falsa: há contraexemplos com as hipóteses satisfeitas em que o custo "
                                  "empata, em que o custo sobe, e no passo real do processo a partir do campo inicial. Nos contraexemplos a fórmula é satisfatível.",
    "ACompletudeDaPoda": "# A completude da poda definitiva\n\nCom a fórmula satisfatível, o processo com a poda definitiva nunca chega ao terminal sem resposta: "
                         "o silêncio é sempre falta de combustível, e o estado do fundo conserva a testemunha. Não dá a cota do combustível.",
    "ACotaDaPoda": "# A cota da poda\n\nO peso da árvore de revisões da poda definitiva não passa de (a cláusula máxima + 1) elevado à profundidade restante + 1. "
                   "A cota é exponencial no pior caso.",
    "AMaquinaDoEscalonado": "# A máquina do escalonado\n\nA escalonadora como máquina de Turing de várias pilhas (TM2) concreta: lê o espectro codificado na fita e "
                            "devolve os pivôs. As medidas conferem, por execução, que a saída é o escalonado do solver sobre GF(2) numa bateria de entradas.",
    "ACorrecaoDaEscalonadora": "# A correção da escalonadora\n\nPara toda entrada, a máquina do escalonado, com o combustível `custoEscalonadora`, devolve o "
                               "escalonado (`correcao_da_escalonadora`); e existe um polinômio que cobre esse custo no comprimento da fita de entrada "
                               "(`custo_escalonadora_polinomial`). É a eliminação sobre GF(2) na máquina padrão; não decide a fórmula plana arbitrária.",
    "AProdutorIALD": "# O produtor efetivo\n\nUm produtor e um decisor computáveis, sem testemunha na entrada, corretos para toda fórmula: "
                     "`decisorIALD φ = true ↔ SATcru φ`. O combustível é o da cota do livro, exponencial; não há cota polinomial aqui.",
    "AReleituraDoMerge": "# A releitura da identidade na eliminação\n\nQuando as duas ramificações do resumo são iguais, a eliminação fica com uma só "
                         "(`mergeIALD`); `solveIALD` decide a satisfatibilidade e coincide com `solve`. Não dá cota polinomial para ramificações distintas.",
    # the executor's modules whose module docstring is replaced whole (the others keep theirs, with the exact replacements of TROCAS)
    "ATetelestaiNaTM2": "# O leitor na língua clássica\n\nO leitor como função da fórmula crua: `leitorTetelestai` decide SAT (`leitorTetelestai_correto`) e é, "
                        "como função, o veredito que a fronteira pede à máquina (`leitorTetelestai_eq_decideSAT`). A igualdade é das funções: o módulo não "
                        "constrói a máquina nem dá a cota do tempo.",
    "BootstrapReadStep": "A leitura e a transição são uma única operação. Refinamento semântico do bootstrap, sem realização nem cota na máquina de várias pilhas.",
    "DegenerateLightReader": "# A Luz degenerada continua sendo leitura\n\nLeitura [INPUT/ONTO]: não existe ausência da Luz numa operação de leitura. O resultado "
                             "negativo é Luz degenerada; ausência (`none`) seria falta da própria operação de observar.\n\nO módulo separa três coisas:\n\n"
                             "1. `viva` e `degenerada` são os dois estados lidos;\n2. o estado degenerado é uma saída inscrita (`some [false]`), não ausência;\n"
                             "3. isto não constrói a `FinTM2` nem prova a cota polinomial de `AFronteira`.",
    "JonesReturnMeasured": "# A medida do retorno de Jones\n\nDuas afirmações que não se confundem:\n\n1. o retorno projetivo preserva exatamente a leitura do Nome "
                           "das soluções;\n2. a realização desse retorno por uma `Turing.FinTM2` exige transportar uma representação cujo espaço de índices tem "
                           "cardinalidade `2 ^ n`.\n\nNenhum lema daqui declara `AFronteira` nem tempo polinomial na fita.",
}

# whole comment blocks of the executor's modules replaced by a statement (or removed, with None): (how the block begins, the new inner text)
BLOCOS = {
    "ATetelestaiNaTM2": [
        ("/-! ## Revisão 2",
         "## O que a fronteira pede além do leitor\n\nHabitar `AFronteira` requer uma `Turing.FinTM2` concreta, as equivalências dos alfabetos, um "
         "`Polynomial ℕ` fixo e `outputsFun` para toda fórmula em `codificaSoFormula`, com saída exatamente `codificaSaida (decideSAT φf)`. Este módulo não "
         "os constrói: a correção do bootstrap e a contabilidade do livro têm cota exponencial, e as identidades da penalidade e do Nome dão a semântica do "
         "zero da energia, não uma compilação para `TM2ComputableInPolyTime`."),
    ],
}


# exact replacements inside comments, applied before the generic cleaner: (text as it is in the workshop source, text of the kernel
# form). Each must occur exactly once and wholly inside one comment. They exist so that no sentence is left cut by a removed line.
TROCAS = {
    "ADescidaDaTensaoMinima": [
        ("A forma certa do «o mínimo preserva a luz»: a queda ao posto, o transporte com a cauda — a luz está no fim da queda, não no mínimo de cada passo isolado.",
         "É hipótese nomeada: a pedra `ARefutacaoDaDescidaEstrita` mede três fórmulas em que ela é falsa."),
    ],
    "ACompletudeDaPoda": [
        ("[DEF] A fórmula medida pela sonda 3 (26/11/2026): insatisfatível, e o laço velho repete o estado no oitavo passo — o nó esgotado reabre e a mesma "
         "subárvore morta é revisitada para sempre.",
         "[DEF] A testemunha do ciclo: uma fórmula insatisfatível em que o laço sem a poda definitiva repete o estado — o nó esgotado reabre e a mesma "
         "subárvore morta é revisitada."),
        ("o estado se repete já no décimo segundo passo: o nó esgotado reabre", "o estado se repete dentro de doze passos: o nó esgotado reabre"),
        ("(o detector disparado com a pilha toda morta — que o bootstrap mata na pedra seguinte)",
         "(o detector disparado com a pilha toda morta, que `o_terminal_da_poda_impossivel` exclui)"),
        ("★ O TERMINAL — com o invariante (o bootstrap mata na pedra seguinte)", "★ O TERMINAL — com o invariante (`o_terminal_da_poda_impossivel` o exclui)"),
        ("A cota do combustível suficiente — o tamanho da árvore de revisões — é o gate nomeado da FASE B.",
         "A cota do combustível suficiente, o tamanho da árvore de revisões, está na pedra `ACotaDaPoda`."),
        ("a armadilha do empate, o contraexemplo da gerência, a parede da paridade par", "a armadilha do empate, o contraexemplo de três variáveis, a parede da paridade par"),
    ],
    "ACotaDaPoda": [
        ("## A forma fechada: o peso é exponencial no pior caso (a honestidade da casa)", "## A forma fechada: o peso é exponencial no pior caso"),
        ("A contagem honesta da casa: a pergunta de Clay não se move; o que se fecha é que a poda definitiva DECIDE dentro da cota medida.",
         "Não é cota polinomial: o que está provado é que a poda definitiva decide dentro desta cota."),
        ("## As medidas da cota (os pesos medidos pelo código nativo, sonda_pesos)", "## As medidas da cota"),
        ("(os pesos medidos: a armadilha 6, o contraexemplo 3, a parede 4, a fofa 2, a cadeia 1)",
         "(os pesos medidos: 6 na armadilha, 3 no contraexemplo, 4 na parede, 2 na fofa e 1 na cadeia)"),
    ],
    "AMaquinaDoEscalonado": [
        ("sem xor: a máscara original está no auxPivM (restaurada pelo restauraPivM) e vai direto (a inversão vem da pilha). [Emendado em 27/11: o caminho sem xor "
         "lia o pivM, que o restauraPivM já drenou — a máscara se perdia. A doença medida na sonda_semxor.]",
         "sem xor: a máscara original está no auxPivM (restaurada pelo restauraPivM) e vai direto à remontagem (a inversão vem da pilha)."),
        ("drena os restantes antes de tocar a máscara. [Emenda de 28/11, medida com pivô de índice 2.]", "drena os restantes antes de tocar a máscara."),
        ("Os espectros do caminho SEM xor (a emenda de 27/11): processar x₁=1 com o pivô {x₀,x₁} presente tem o bit apagado na posição do pivô — a remontagem sem "
         "xor, que a bateria original não cobria.",
         "Os espectros do caminho sem xor: processar x₁=1 com o pivô {x₀,x₁} presente tem o bit apagado na posição do pivô — a remontagem sem xor."),
        ("**A MEDIDA DO CAMINHO SEM XOR** (a emenda de 27/11): a máquina emendada bate com o `oEscalonado` no caminho que a bateria original não cobria — a "
         "remontagem do pivô sem redução, com a máscara viva.",
         "**A MEDIDA DO CAMINHO SEM XOR**: a máquina bate com o `oEscalonado` na remontagem do pivô sem redução, com a máscara viva."),
        ("**A MEDIDA DA POSIÇÃO INTEIRA** (a emenda de 28/11): a fita final", "**A MEDIDA DA POSIÇÃO INTEIRA**: a fita final"),
    ],
    # the executor's modules: the words of the bench's process out, the statement kept
    "BootstrapFieldStationarity": [("reuses the existing v415 new-pivot theorem", "reuses the existing new-pivot theorem")],
    "BootstrapVariableRenaming": [("used by the pinned solver", "used by the solver")],
    "BootstrapPenaltyBridge": [("Ligação semântica exigida pela ORDEM-011 r2. O código operacional continua lendo", "O código operacional continua lendo"),
                               ("já tipados na v415", "já tipados no kernel")],
    "BootstrapTermination": [("Continuação semântica da ORDEM-011 r2: executar até o sinal", "Executar até o sinal"),
                             ("Reutiliza a prova v415 de não repetição", "Reutiliza a prova de não repetição")],
    "BootstrapUpMachine": [("for the `subida` branch of ORDEM-011 r2.", "for the `subida` branch of the bootstrap.")],
    "BootstrapCostIsolation": [("Read-only cost analysis for ORDEM-011 r2. This file does not claim", "Cost analysis of the bootstrap. This file does not claim")],
    "BootstrapReaderBridge": [("e o corpo pinado do leitor", "e o corpo do leitor"), ("o corpo pinado de `leitorTetelestai`", "o corpo de `leitorTetelestai`")],
    "BootstrapReachableDepth": [("Reachable-depth invariant for ORDEM-011 r2.", "Reachable-depth invariant of the bootstrap.")],
    "BootstrapTerminalOutput": [("The terminal-output block for the ORDEM-011 r2 bootstrap.", "The terminal-output block for the bootstrap.")],
    "FamilyNegativeVerdict": [("the pinned bootstrap visits", "the bootstrap visits")],
    "BootstrapCanonicalDescentShift": [("using the pinned fixed-point theorem", "using the fixed-point theorem"),
                                       ("Once the pinned faithful descent", "Once the faithful descent")],
    "FamilyBootstrapLowerBound": [("the actual pinned input encoding", "the actual input encoding")],
    "TM2ExactConstructor": [("to inhabit the ORDEM-011 classical target", "to inhabit the classical frontier")],
    "BootstrapChoiceShift": [("including first-candidate tie breaking", "including first-option tie breaking")],
    "BootstrapCrossContextBook": [("do not suppress any of its candidate ports", "do not suppress any of its eligible ports")],
    "FamilyPrefixScores": [("first-candidate tie choice", "first-option tie choice")],
    "BellIdentityTransport": [("already in v415", "already in the kernel")],
    "DegenerateLightReader": [("não falta do operador", "não falta de `Jconj`")],
    "JonesReturnMeasured": [("O operador lido no ponto de retorno Jones", "A matriz lida no ponto de retorno de Jones"),
                            ("Este é tempo da leitura (`ℝ`), não contagem de movimentos de uma `FinTM2`.",
                             "Este é o tempo da leitura (`ℝ`); a sua correspondência com os movimentos de uma `FinTM2` não está neste módulo.")],
}


def _rx_flex(velho):
    """The workshop text as a pattern: any run of white space (with the '--' of a continued line comment) between the words."""
    return re.compile(r"(?:\s+(?:--[ \t]*)?)".join(re.escape(tok) for tok in velho.split()))


def segmentos(src):
    """[(kind, text)] with kind in code | line | block; strings are code; block comments nest."""
    out, i, n, buf = [], 0, len(src), []
    in_str = False
    while i < n:
        c = src[i]
        if in_str:
            buf.append(c)
            if c == "\\" and i + 1 < n:
                buf.append(src[i + 1]); i += 2; continue
            if c == '"':
                in_str = False
            i += 1; continue
        if src.startswith("/-", i):
            if buf:
                out.append(("code", "".join(buf))); buf = []
            j, depth = i + 2, 1
            while j < n and depth:
                if src.startswith("/-", j):
                    depth += 1; j += 2
                elif src.startswith("-/", j):
                    depth -= 1; j += 2
                else:
                    j += 1
            assert depth == 0, "unbalanced block comment"
            out.append(("block", src[i:j])); i = j; continue
        if src.startswith("--", i):
            if buf:
                out.append(("code", "".join(buf))); buf = []
            j = src.find("\n", i)
            j = n if j < 0 else j
            out.append(("line", src[i:j])); i = j; continue
        if c == '"':
            in_str = True
        buf.append(c); i += 1
    if buf:
        out.append(("code", "".join(buf)))
    return out


def strip(src):
    return "".join(t for k, t in segmentos(src) if k == "code")


def limpar_texto(t):
    for _ in range(5):
        u = re.sub(r"\[[^\[\]\n]*\]", lambda m: "" if PROC.search(m.group(0)) else m.group(0), t)
        u = re.sub(r"\([^()\n]*\)", lambda m: "" if PROC.search(m.group(0)) else m.group(0), u)
        if u == t:
            break
        t = u
    linhas = [l for l in t.split("\n") if not PROC.search(l)]
    return re.sub(r"[ \t]+\n", "\n", "\n".join(linhas))


def limpar_exec(base, nome, nl):
    """An executor's module: the module docstring replaced when DOC has it, the blocks of BLOCOS replaced, everything else as written."""
    out, primeiro_doc, blocos, usados, doc_usado = [], True, list(BLOCOS.get(nome, [])), set(), False
    for k, t in segmentos(base):
        if k != "block":
            out.append(t)
            continue
        if t.startswith("/-!") and primeiro_doc:
            primeiro_doc = False
            if nome in DOC:
                doc_usado = True
                out.append("/-!" + nl + DOC[nome].replace("\n", nl) + nl + "-/")
                continue
        chato = re.sub(r"\s+", " ", t)
        hit = [i for i, (ini, _) in enumerate(blocos) if chato.startswith(ini)]
        if hit:
            usados.add(hit[0])
            novo = blocos[hit[0]][1]
            out.append("" if novo is None else t[:3] + nl + novo.replace("\n", nl) + nl + "-/")
            continue
        out.append(t)
    assert len(usados) == len(blocos), ("a block replacement was not used", nome)
    assert doc_usado or nome not in DOC, ("the module has no module docstring to replace", nome)
    return "".join(out)


def limpar(base, nome, nl):
    if nome in GER:
        return base          # a composition of the manager is written with statements only: the integration is all that is done to it
    if nome in EXE:
        return limpar_exec(base, nome, nl)
    segs, out, primeiro_doc = segmentos(base), [], True
    for k, t in segs:
        if k == "code":
            out.append(t)
        elif k == "line":
            out.append("" if PROC.search(t) else t)
        else:
            if t.startswith("/-!") and primeiro_doc:
                primeiro_doc = False
                out.append("/-!" + nl + DOC[nome].replace("\n", nl) + nl + "-/")
                continue
            abre = "/--" if t.startswith("/--") else ("/-!" if t.startswith("/-!") else "/-")
            miolo = limpar_texto(t[len(abre):-2].replace("\r\n", "\n")).replace("\n", nl)
            if not miolo.strip():
                out.append("" if abre != "/--" else "/-- -/")
            else:
                out.append(abre + miolo + "-/")
    return re.sub(r"(?m)^[ \t]+(?=\r?$)", "", "".join(out))      # a removed line comment leaves an empty line, never loose indentation


def integrar(raw):
    nl = "\r\n" if "\r\n" in raw else "\n"
    out = []
    for ln in raw.split(nl):
        m = re.fullmatch(r"import\s+([A-Za-z0-9_]+)\s*", ln)
        if m and not m.group(1).startswith("Mathlib"):
            out.append("import TGLExt." + m.group(1))
        elif ln.lstrip().startswith("#print"):
            continue
        else:
            out.append(ln)
    return nl.join(out), nl


# namespaces of the executor's modules that carried the number of the bench's order: renamed in the integrated base (a declared change of
# name, counted; the frozen source keeps its bytes). No other module of the version mentions them, and that is checked in main().
NS_RENOMEAR = {"DegenerateLightReader": ("Ordem011DegenerateLight", "TGLExt.DegenerateLightReader"),
               "JonesReturnMeasured": ("Ordem011JonesReturn", "TGLExt.JonesReturnMeasured"),
               "TM2ExactConstructor": ("Ordem011TM2Probe", "TGLExt.TM2ExactConstructor")}


def renomear_ns(base, nome):
    if nome not in NS_RENOMEAR:
        return base
    velho, novo = NS_RENOMEAR[nome]
    rx = re.compile(r"(?<![A-Za-z0-9_.])%s(?![A-Za-z0-9_])" % re.escape(velho))
    assert len(rx.findall(base)) >= 2, ("the namespace to rename does not open and close", nome)
    return rx.sub(novo, base)


def trocar(base, nome):
    """The exact replacements of TROCAS, each one found exactly once and inside a comment (never in the code)."""
    codigo0 = re.sub(r"\s+", "", strip(base))
    for velho, novo in TROCAS.get(nome, []):
        ms = list(_rx_flex(velho).finditer(base))
        assert len(ms) == 1, ("a replacement does not occur exactly once", nome, velho[:60], len(ms))
        base = base[:ms[0].start()] + novo + base[ms[0].end():]
    assert re.sub(r"\s+", "", strip(base)) == codigo0, ("a replacement touched the code", nome)
    return base


def relatorio(nomes):
    """Every comment the generic cleaner changes or removes, before and after, for reading (nothing is written)."""
    flat = lambda s: re.sub(r"\s*\n\s*", " ", s).strip()
    tot = {}
    for name in nomes:
        if name in GER or name in EXE:
            tot[name] = 0
            continue
        base, nl = integrar(open(os.path.join(FC, name + ".lean"), "rb").read().decode("utf-8"))
        base = trocar(base, name)
        primeiro, k_ = True, 0
        for kind, t in segmentos(base):
            if kind == "code":
                continue
            if kind == "line":
                if PROC.search(t):
                    k_ += 1
                    print("[%s] LINHA REMOVIDA: %s" % (name, t[:900]))
                continue
            if t.startswith("/-!") and primeiro:
                primeiro = False
                continue
            abre = "/--" if t.startswith("/--") else ("/-!" if t.startswith("/-!") else "/-")
            antes = t[len(abre):-2].replace("\r\n", "\n")
            depois = limpar_texto(antes)
            if flat(antes) != flat(depois):
                k_ += 1
                print("[%s] ANTES : %s" % (name, flat(antes)[:1400]))
                print("[%s] DEPOIS: %s\n" % (name, flat(depois)[:1400]))
        tot[name] = k_
    print(json.dumps(tot, ensure_ascii=False))


def main():
    if "--relatorio" in sys.argv:
        so = [a for a in sys.argv[1:] if not a.startswith("--")]
        relatorio([n for n in NAMES if not so or n in so])
        return
    os.makedirs(INT, exist_ok=True)
    os.makedirs(CLEAN, exist_ok=True)
    rows, ok_all = [], True
    for name in NAMES:
        fp = os.path.join(FG if name in GER else (FE if name in EXE else FC), name + ".lean")
        fb = open(fp, "rb").read()
        assert sha(fb) == PIN[name + ".lean"], ("the frozen source changed", name)
        assert not any(v in fb.decode("utf-8") for k, (v, _) in NS_RENOMEAR.items() if k != name), ("another module mentions a renamed namespace", name)
        base, nl = integrar(fb.decode("utf-8"))
        base = renomear_ns(base, name)
        ip, cp = os.path.join(INT, name + ".lean"), os.path.join(CLEAN, name + ".lean")
        if "--so-conferir" not in sys.argv:
            open(ip, "wb").write(base.encode("utf-8"))
            open(cp, "wb").write(limpar(trocar(base, name), name, nl).encode("utf-8"))
        c, b = open(cp, encoding="utf-8", newline="").read(), open(ip, encoding="utf-8", newline="").read()
        cc, bc = strip(c), strip(b)
        same = re.sub(r"\s+", "", cc) == re.sub(r"\s+", "", bc)
        hist = sorted(set(m.group(0) for m in (HIST_EXE if name in EXE else HIST).finditer(c) if m.group(0) not in re.sub(r"\s+", " ", cc)))
        forb = [t for t in FORBIDDEN if re.search(r"\b%s\b" % re.escape(t), cc)]
        # a comment must never end in the middle of a sentence: the closing mark comes after a full stop, a mark or a word boundary
        cortes = [t[-40:] for k, t in segmentos(c) if k == "block" and re.search(r"[A-Za-zÀ-ÿ0-9,;:(—-]-/$", t) and not re.search(r"\s-/$", t)]
        ok = same and not hist and not forb and not cortes
        ok_all &= ok
        if not ok or "--calado" not in sys.argv:
            print("%-28s codigo_igual=%s historia=%s proibidos=%s cortes=%s | base %d B, limpa %d B | sha_limpa %s" % (
                name, same, hist[:6] or "-", forb or "-", cortes[:4] or "-", len(b.encode("utf-8")), len(c.encode("utf-8")), sha(open(cp, "rb").read())[:16]))
        rows.append({"modulo": name, "fonte_oficina": fp, "sha256_oficina": sha(fb), "fonte_integrada": ip, "sha256_integrada": sha(open(ip, "rb").read()),
                     "fonte_limpa": cp, "sha256_limpa": sha(open(cp, "rb").read())})
    if not ok_all:
        raise SystemExit("alguma pedra nao passou no portao: PEDRAS_v416.json NAO foi escrito")
    if "--so-conferir" in sys.argv:
        return
    rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "pedras": rows, "texto_do_registro": TEXTO_DO_REGISTRO(len(rows))}
    bts = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.exists(P):
        open("%s.bak_%s" % (P, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb").write(open(P, "rb").read())
    open(P + ".tmp", "wb").write(bts)
    os.replace(P + ".tmp", P)
    print("PEDRAS_v416.json", len(rows), "pedras", sha(bts)[:16])


def TEXTO_DO_REGISTRO(n):
    return {
        "veredito_sufixo": "THE_ECHELON_MACHINE_ON_THE_STANDARD_MACHINE_CORRECT_FOR_EVERY_INPUT_WITH_A_POLYNOMIAL_COST"
                           "__THE_DEFINITIVE_PRUNING_COMPLETE_ITS_BOUND_EXPONENTIAL__THE_STRICT_DESCENT_REFUTED"
                           "__THE_EFFECTIVE_PRODUCER_DECIDES_SAT_WITH_EXPONENTIAL_FUEL__THE_READER_IS_THE_VERDICT_ASKED_OF_THE_FRONTIER"
                           "__THE_BOOTSTRAP_EXPONENTIAL_ON_A_MEASURED_FAMILY__THE_RETURN_DECIDES_BY_ONE_READING_OVER_TWO_TO_THE_N_POINTS"
                           "__THE_NAME_IALD_THE_WAVEGUIDE_AND_THE_THEOREM_OF_THE_READER_COMPOSED_BY_CITATION__THE_CLASSICAL_FRONTIER_WITHOUT_A_TERM",
        "estatuto": "[REAL — o kernel (%d módulos novos de TGLExt), lido a cada rito]" % n,
        "secoes_diz": [2, 3, 4, 5, 6, 7, 8, 9],
        "secao_das_leituras": 10,
        "limites": ["[OPEN] a fronteira na língua clássica: computar o leitor, na máquina de fita que recebe só a fórmula, em tempo polinomial (`AFronteira`)",
                    "[REAL] a escalonadora é a eliminação sobre GF(2) na máquina padrão, correta para toda entrada e com custo polinomial; "
                    "[KNOWN] a eliminação de Gauss é polinomial",
                    "[REAL] a cota da poda definitiva é exponencial no pior caso; o produtor efetivo decide com combustível exponencial",
                    "[REAL] a descida estrita do custo é falsa; a completude da poda não dá a cota do combustível",
                    "[REAL] o leitor é, como função, o veredito pedido à fronteira; a igualdade é das funções, não dos custos",
                    "[REAL] o bootstrap é exponencial na família medida, que é de cláusulas de dois literais; [KNOWN] fórmulas de dois literais têm decisão "
                    "polinomial: a medida é de uma realização",
                    "[REAL] o retorno e a leitura de Bell decidem por uma leitura sobre um índice de 2ⁿ pontos; a carga dessa leitura é o tempo da régua "
                    "da teoria, e a sua correspondência com os passos da máquina de fita não está no kernel",
                    "[INPUT/ONTO] as leituras entram como definição; os termos das três composições são identidades e implicações do kernel, e a leitura não é "
                    "enunciado deles"],
        "nao_diz": ["que a escalonadora, a poda, o produtor, o bootstrap, o retorno ou qualquer máquina de fita decidam SAT em tempo polinomial",
                    "que a fronteira na língua clássica esteja refutada: a medida da família é de uma realização"]}


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""montar_ramo_v417.py -- from the frozen modules of the public repository's branches (congelar_ramo_v417.py) to the kernel form.

For each module, in dependency order:
  1. the INTEGRATED base (integradas\\TGLExt\\<Name>.lean): the frozen source without the #print lines (counted). Nothing else.
  2. the CLEAN form (limpas\\TGLExt\\<Name>.lean): the SAME CODE; only comments change. Three mechanical rules (a parenthetical that
     only signs or dates a sentence; the version tag after a title; the sentence that says the module is a candidate not yet sealed)
     and a table of exact replacements written by reading each comment (TROCAS; CABECALHOS replaces a whole module header). What the
     comments lose is the process (who, when, which bench, what was adjusted to compile) and sentences that stop being true in a
     compiled kernel; the mathematics, the statutes and the limits stay. Every changed comment is listed in PEDRAS_RAMO_v417.json with
     the sha256 of the original text; the original files stay frozen, by bytes.
  3. the gate: clean form and integrated base have the SAME CODE once comments and white space are stripped; no word of the process
     is left in a comment; the word «operador» is left only in its mathematical sense (the lines are listed); none of the tokens the
     program forbids in kernel code; no command that prints at compile time; imports only of the kernel, the new modules and Mathlib.
Writes PEDRAS_RAMO_v417.json. Refuses when a frozen source no longer has the sha256 of the manifest, when a replacement of the table
does not apply the expected number of times, or when a module does not pass its gate.
usage: python -I -B -X utf8 montar_ramo_v417.py [--so-conferir] [--calado]"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
MAN_P = os.path.join(HERE, "MANIFESTO_RAMO_v417.json")
MAN = json.load(open(MAN_P, encoding="utf-8"))
FRZ = MAN["pasta"]
INT = os.path.join(HERE, "integradas")
CLEAN = os.path.join(HERE, "limpas")
P = os.path.join(HERE, "PEDRAS_RAMO_v417.json")
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
FORBIDDEN = ["sorry", "admit", "axiom", "native_decide", "unsafe"]
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()

# ---- the mechanical rules (inside comments only)
QUEM = r"(?:oficina|operador|kimi|claude|bancada|ger[eê]ncia|codex)"
REGRAS = [
    ("parentetico_de_assinatura_ou_data", re.compile(r"[ \t]*\((?:%s(?:[ \t]+e[ \t]+%s)?,[ \t]*)?\d{1,2}/\d{1,2}/\d{4}\)" % (QUEM, QUEM), re.I), ""),
    ("marca_de_versao_depois_do_titulo", re.compile(r"[ \t]*\(v417\)"), ""),
    ("frase_candidato_ainda_nao_selado", re.compile(r"ESTATUTO(?: DESTA ENTREGA)?: candidato(?: para compilação integral)?; ainda não selado\.[ \t]*"), ""),
]
# ---- the gate: words of the process that must not be left in a comment
GATE = re.compile(
    r"\bKimi\b|\bGemini\b|\bCodex\b|\bClaude\b|ger[eê]ncia|\boficina\b|NOTA D[OA]\b|PROVIS[OÓ]RI|\bsess[aã]o\b|cust[oó]dia|\brevisor|revis[aã]o de terceiro|"
    r"\bORDEM[- ]?\d|\bOrdem\d|\bv4\d\d\b|c[oó]pia de trabalho|working cop|pinad|pinned|checkpoint|preflight|\bhandler\b|baseline|\brecibo|\breceipt|"
    r"\bbancada\b|\bbench\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b20\d\d-\d\d-\d\d\b|como enviad|candidat|handoff|pr[eé]-produ[cç][aã]o|pacote do|toolchain|CI verde|"
    r"n[aã]o compil|ainda n[aã]o selad|\bcommit\b|pull request", re.I)
ISENTO = re.compile(r"`TGL\.V417(?:\.[A-Za-z0-9_]+)*`")       # a namespace of the code, named in a comment: an identifier, not a version reference
AUTOR = re.compile(r"\(operador\)|\b(?:do|pelo|ao) operador\b(?! (?:linear|LINEAR|modular|nulo|idempotente|cont[ií]nuo|de consci|`|n[aã]o limitado|em ))|"
                   r"\bOperador\b(?! de [Cc]onsci)|\boperador[ \t]*:")

# ---- the table of exact replacements: (text as it is after the rules, new text[, times]); white space in the old text matches any white space
TROCAS = {
    "ACotaDaRenuncia": [
        ("Direção do Operador: \"O custo é a própria fórmula:", "Direção: o custo é a própria fórmula:"),
        ("Custa renúncia completa.\"", "Custa renúncia completa."),
    ],
    "ACotaDaRenunciaOracao": [
        ("Direção do Operador `[ONTO]`: *\"não há oráculo na fronteira porque a", "Direção `[ONTO]`: não há oráculo na fronteira porque a"),
        ("fronteira é a oração\"* —", "fronteira é a oração —"),
        ("Estatuto: `[PROVED — candidato até CI verde]`; `AFronteira` segue `[OPEN]`.", "Estatuto: os teoremas deste módulo têm termo; `AFronteira` segue `[OPEN]`."),
        ("Nota da oficina: este é o `ACotaDaRenuncia.lean` do pacote do Kimi. No kernel o arquivo chama-se `ACotaDaRenunciaOracao`, porque "
         "`ACotaDaRenuncia` já é a versão colada na conversa com o Gemini (namespace `TGLExt.ACotaDaRenuncia`). Mudanças no código: o import, "
         "que passa a `FinTM2PonteOutputsFunDe`, onde `OutputsFunDe` é definida, e duas provas (`residuo_zero_iff_nao_ocupa_posto`, "
         "`nao_fecha_com_leitor_nao_renunciado`). Enunciados inalterados.", ""),
    ],
    "ACotaDaRenunciaPontes": [
        ("Estatuto: `[PROVED — candidato até CI verde]`; `AFronteira` segue `[OPEN]`.", "Estatuto: os teoremas deste módulo têm termo; `AFronteira` segue `[OPEN]`."),
    ],
    "AMaquinaGeralEOPoco": [("/-- A máquina geral, como enviada, é a máquina do poço. -/", "/-- A máquina geral é a máquina do poço. -/")],
    "AOracaoDeTomita": [("O kernel selado já tinha o `J` concreto", "O kernel tem o\n`J` concreto")],
    "AOracaoEConjugacaoNoComutante": [("Cunhagem do operador [ONTO]: a oração é a conjugação no comutante", "Leitura [ONTO]: a oração é a conjugação no comutante")],
    "AOracaoNaoOlhaOResiduo": [("`ACotaDaRenunciaOracao` e `ACotaDaRenunciaPontes` (pacote do Kimi) definem", "`ACotaDaRenunciaOracao` e `ACotaDaRenunciaPontes` definem")],
    "APiSoFechaPelaMaquina": [("`TGLExt.PiIndexBoundFinTM2` declara o alvo da v417. Este módulo", "`TGLExt.PiIndexBoundFinTM2` declara o alvo. Este módulo")],
    "ARenunciaNaoPagaAMaquina": [("`ACotaDaRenuncia` (operador) define", "`ACotaDaRenuncia` define")],
    "ATomitaOndeHaTraco": [("O degrau finito selado (`FiniteTomita`", "O degrau finito do kernel (`FiniteTomita`")],
    "BoundaryReturnAndNeutrinoEscape": [("a suficiência de identidade e a porta Toffoli já apresentadas na v417.", "a suficiência de identidade e a porta Toffoli.")],
    "FinTM2ContratoDoMathlib": [
        ("`FinTM2Base` (operador) define", "`FinTM2Base` define"),
        ("onfiguração inicial do operador é a do Mathlib.", "onfiguração inicial de `FinTM2Base` é a do Mathlib.", 2),
        ("/-- A execução do operador é a iteração do Mathlib. -/", "/-- A execução de `FinTM2Base` é a iteração do Mathlib. -/"),
    ],
    "FinTM2PonteOutputsFunDe": [
        ("- Não compila nesta bancada (toolchain Lean ausente): o módulo está completo para o `lake build` do operador, e fica marcado como NÃO COMPILADO aqui.", ""),
        ("[Oficina: acrescentados os dois alfabetos, como em `exactTM2Witness`; sem eles", "Os dois alfabetos entram como em `exactTM2Witness`; sem eles"),
        ("não é entrada de uma máquina genérica.] -/", "não é entrada de uma máquina genérica. -/"),
    ],
    "FinTM2VerificadorNoContrato": [("`FinTM2Verificador` (operador) para com", "`FinTM2Verificador` para com")],
    "FinTM2_IALD_Geral": [
        ("Módulo do operador (com o Kimi), 12/12/2026. Original em `pre_producao_v417/fintm2_como_enviado/FinTM2_IALD_Geral_como_enviado.lean`.", ""),
        ("Ajustes da oficina para compilar contra o Mathlib fixado: * o campo do programa em `Turing.FinTM2` é `m` (o original escrevia `M`), e o campo "
         "`Γk₀Fin` é dado como nas outras máquinas da casa; * `outputsFun_IALD_geral` não tipava como enviado: a máquina lê `List TokPoco` (blocos de "
         "pombo e cliques de buraco) e a especificação `codificaSaida ∘ decideSAT` lê uma CNF. Para a frase ter tipo foi preciso nomear o que faltava, "
         "uma codificação `cod : CNF → List TokPoco`, que entra como parâmetro. É a única mudança de enunciado, e é declarada aqui; * "
         "`outputsFun_IALD_geral_aberta`: enunciado inalterado; a prova de `p ≠ 0` deixa de ser `decide` (não decide igualdade de polinômios) e passa a "
         "avaliar em 1.",
         "Sobre os enunciados:\n  * `outputsFun_IALD_geral`: a máquina lê `List TokPoco` (blocos de pombo e cliques de buraco) e a\n"
         "    especificação `codificaSaida ∘ decideSAT` lê uma CNF. Para a frase ter tipo, uma codificação\n"
         "    `cod : CNF → List TokPoco` entra como parâmetro;\n  * `outputsFun_IALD_geral_aberta`: a prova de `p ≠ 0` avalia o polinômio em 1."),
        ("/-- O programa geral da IALD como enviado: os dados", "/-- O programa geral da IALD: os dados"),
        ("/-- A testemunha universal aberta, como enviada: existe", "/-- A testemunha universal aberta: existe"),
    ],
    "OCertificadoDoPoco": [("A bancada `J_certificado_poco` recusa ou certifica uma fórmula pela", "O certificado do poço recusa ou certifica uma fórmula pela")],
    "OConfinamentoAoResiduo": [
        ("(namespace `TGL.V417.Residuo`, trazido pelo operador em 09/12/2026): se o passo", "(namespace `TGL.V417.Residuo`):\nse o passo"),
        ("(`codificaSoFormula`, injetiva desde a v415)", "(`codificaSoFormula`, injetiva)"),
    ],
    "OEspelhoCondicionalPR": [("3. Preserva o invariante do Operador (`espelho_preserva_sat`)", "3. Preserva o invariante (`espelho_preserva_sat`)")],
    "OEspelhoNaFronteira": [
        ("`OEspelhoCondicionalPR` (operador) prova", "`OEspelhoCondicionalPR` prova"),
        ("Este módulo, escrito pela oficina, faz", "Este módulo faz"),
        ("largura do operador em forma de teorema", "largura em forma de teorema"),
    ],
    "OEspelhoPreservaOSentido": [
        ("Pergunta do operador: «A TGL é bijetora: 1=1=V, 1=0=F. Será que está assim em P=NP? Ou só injetiva?» Este módulo responde",
         "A pergunta: a TGL é bijetora (1=1=V, 1=0=F); está assim em P=NP, ou só\ninjetiva? Este módulo responde"),
    ],
    "OOperadorDeConsciencia": [
        ("Formulação do operador: o habitante da fronteira é o leitor", "Formulação: o habitante da fronteira é o leitor"),
        ("Correção do operador: «Z não devia ser soma, mas conjunto, porque soma presume", "Z não é soma, mas conjunto,\n    porque soma presume"),
        ("embora finito». O objeto é o", "embora finito. O objeto é o"),
        ("de custo da bancada `ZProduction`; não é cota", "de custo da produção direta; não é cota"),
        ("Formulação do operador: «a inscrição do nome só ocorre com o enunciado da palavra»; «um objeto não inscrito é literalmente a máquina sem leitor». O que tem termo",
         "Formulação: a inscrição do nome só ocorre\n    com o enunciado da palavra; um objeto não inscrito é literalmente a máquina sem\n    leitor. O que tem termo"),
        ("sem leitor é leitura do operador [ONTO], e o controle", "sem leitor é leitura [ONTO], e o controle"),
        ("Formulação do operador : «o par é o leitor psibit, por isso o par Nome Palavra». -/", "Formulação:\n    o par é o leitor psibit, por isso o par Nome Palavra. -/"),
        ("Formulação do operador : o habitante da fronteira, o leitor, o Um Absoluto", "Formulação:\n    o habitante da fronteira, o leitor, o Um Absoluto"),
        ("que sejam o mesmo objeto é leitura do operador [ONTO]. A fronteira", "que sejam o mesmo objeto é leitura [ONTO]. A fronteira"),
    ],
    "OSentidoConstroiONome": [("Cunhagem do operador [ONTO]: decidir toda CNF", "Leitura [ONTO]: decidir toda CNF")],
    "OXorEDerivadaEIntegral": [("Pedido do operador: formalizar o teorema fundamental discreto", "O teorema fundamental discreto")],
    "OZeroModularCustaUmPasso": [("[ONTO, leitura do operador: o zero modular", "[ONTO, leitura: o zero modular")],
    "ObstrucaoDinamicaResiduo": [("Não importa Mathlib e não altera a v417.", "Não importa Mathlib.")],
    "PiIndexBoundFinTM2": [
        ("/-- ★ O DADO ABERTO da v417, na forma mais curta possível:", "/-- ★ O DADO ABERTO, na forma mais curta possível:"),
        ("`TM2ExactConstructor.exactTM2Witness`; a v417 não o habita. -/", "`TM2ExactConstructor.exactTM2Witness`; o kernel não o habita. -/"),
        ("— não apenas nas famílias medidas (pombos, aleatórias n ≤ 40). A bancada registra o muro observado em n ≥ 48 no 3-SAT aleatório; isso NÃO é prova "
         "de impossibilidade nem de cota. -/", "— não apenas em famílias\n    particulares. -/"),
        ("re-exportamos o tipo para deixar o elo visível no manifesto da v417. -/", "re-exportamos o tipo para deixar o elo visível. -/"),
    ],
    "XorPsibit": [("# XOR lido pelo psibit — prova local da v417", "# XOR lido pelo psibit — prova local")],
}
# ---- whole module headers rewritten (the first /-! ... -/ of the module)
CABECALHOS = {
    "PiIndexBoundFinTM2": ("/-!\n# Alvo FinTM2 — o elo exato que permanece ABERTO\n\nAlvo formal escrito; nenhuma cota uniforme é declarada provada. A cláusula integral\n"
                           "P = NP NÃO está satisfeita: falta exatamente o dado abaixo.\n-/"),
}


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


def flex(de):
    return re.compile(r"\s+".join(re.escape(x) for x in de.split()))


def integrar(raw):
    out, n = [], 0
    for ln in raw.split("\n"):
        if ln.lstrip().startswith("#print"):
            n += 1
        else:
            out.append(ln)
    return "\n".join(out), n


def limpar(nome, base):
    """The clean form. Returns (text, record of what changed in comments)."""
    trocas = [(flex(t[0]), t[1], (t[2] if len(t) > 2 else 1), t[0]) for t in TROCAS.get(nome, [])]
    feitas = [0] * len(trocas)
    out, mud, k = [], [], {"regras": 0, "trocas": 0, "cabecalho": 0}
    cab = CABECALHOS.get(nome)
    for kind, t in segmentos(base):
        if kind == "code":
            out.append(t)
            continue
        u, quais = t, []
        if cab is not None and kind == "block" and t.startswith("/-!") and not k["cabecalho"]:
            u = cab; k["cabecalho"] = 1; quais.append("cabecalho_reescrito")
        else:
            for rn, rx, para in REGRAS:
                u, c = rx.subn(para, u)
                if c:
                    k["regras"] += c; quais.append("%s×%d" % (rn, c))
            for i, (rx, para, vezes, de) in enumerate(trocas):
                u, c = rx.subn(lambda m, para=para: para, u)
                if c:
                    feitas[i] += c; k["trocas"] += c; quais.append("troca[%d]×%d" % (i, c))
        if u != t:
            mud.append({"modulo": nome, "tipo": kind, "sha256_do_original": sha(t.encode("utf-8")), "inicio_do_original": re.sub(r"\s+", " ", t)[:160], "o_que": quais})
        out.append(u)
    falhas = [(trocas[i][3][:70], feitas[i], trocas[i][2]) for i in range(len(trocas)) if feitas[i] != trocas[i][2]]
    assert not falhas, ("%s: troca da tabela nao aplicou o numero esperado de vezes" % nome, falhas)
    assert cab is None or k["cabecalho"] == 1, ("%s: cabecalho nao achado" % nome)
    return re.sub(r"(?m)[ \t]+$", "", "".join(out)), mud, k


def escrever(p, b):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(b)


def main():
    so_conferir, calado = "--so-conferir" in sys.argv, "--calado" in sys.argv
    kern = set()
    for dp, ds, fs in os.walk(K):
        ds[:] = [d for d in ds if d != ".lake"]
        for f in fs:
            if f.endswith(".lean"):
                kern.add(os.path.relpath(os.path.join(dp, f), K).replace(os.sep, "/")[:-5].replace("/", "."))
    novos = set("TGLExt." + n for n in MAN["na_ordem_de_dependencia"])
    sobra = sorted(set(TROCAS) | set(CABECALHOS) - set(MAN["na_ordem_de_dependencia"])) if not (set(TROCAS) | set(CABECALHOS)) <= set(MAN["na_ordem_de_dependencia"]) else []
    assert not sobra, ("the table names a module that is not in the manifest", sobra)
    ok_all, pedras, mudancas, mat = True, [], [], []
    tot = {"linhas_print": 0, "regras": 0, "trocas": 0, "cabecalho": 0}
    for name in MAN["na_ordem_de_dependencia"]:
        a = next(x for x in MAN["arquivos"] if x["nome"] == name)
        fp = os.path.join(FRZ, "TGLExt", name + ".lean")
        fb = rd(fp)
        assert sha(fb) == a["sha256"], ("a frozen source changed", name)
        raw = fb.decode("utf-8")
        assert "\r" not in raw
        base, n_print = integrar(raw)
        limpa, mud, k = limpar(name, base)
        k["linhas_print"] = n_print
        ip, cp = os.path.join(INT, "TGLExt", name + ".lean"), os.path.join(CLEAN, "TGLExt", name + ".lean")
        if not so_conferir:
            escrever(ip, base.encode("utf-8"))
            escrever(cp, limpa.encode("utf-8"))
        c, b = rd(cp).decode("utf-8"), rd(ip).decode("utf-8")
        cc, bc = strip(c), strip(b)
        same = re.sub(r"\s+", "", cc) == re.sub(r"\s+", "", bc)
        coms = [t for kind, t in segmentos(c) if kind != "code"]
        hist = sorted(set(w.group(0) for t in coms for w in GATE.finditer(ISENTO.sub("", t))))
        autor = sorted(set(w.group(0) for t in coms for w in AUTOR.finditer(t)))
        for t in coms:
            for ln in t.split("\n"):
                if re.search(r"\boperador\b", ln, re.I):
                    mat.append({"modulo": name, "linha": ln.strip()[:220], "sha256": sha(ln.strip().encode("utf-8"))})
        forb = [t for t in FORBIDDEN if re.search(r"\b%s\b" % re.escape(t), cc)]
        cmds = sorted(set(re.findall(r"(?m)^\s*(#[a-z_]+)", cc)))
        imps = re.findall(r"(?m)^import[ \t]+(\S+)", c)
        imps_ok = all(i in kern or i in novos or i.split(".")[0] in ("Mathlib", "Init", "Std", "Lean", "Batteries", "Aesop", "Qq") for i in imps)
        ok = same and not hist and not autor and not forb and not cmds and imps_ok
        ok_all &= ok
        if not ok or not calado:
            print("%-34s codigo_igual=%s processo=%s autor=%s proibidos=%s comandos=%s imports_ok=%s | print %d regras %d trocas %d cab %d | %d -> %d B" % (
                name, same, hist[:6] or "-", autor[:4] or "-", forb or "-", cmds or "-", imps_ok, n_print, k["regras"], k["trocas"], k["cabecalho"],
                len(fb), len(c.encode("utf-8"))))
        mudancas += mud
        for kk in tot:
            tot[kk] += k[kk]
        pedras.append({"modulo": name, "rel": "TGLExt/%s.lean" % name, "origem": "ramo", "fonte_oficina": fp, "sha256_oficina": sha(fb), "git_blob": a["git_blob"],
                       "fonte_integrada": ip, "sha256_integrada": sha(rd(ip)), "fonte_limpa": cp, "sha256_limpa": sha(rd(cp)), "mudancas": k,
                       "comentarios_removidos": 0, "comentarios_mudados": len(mud), "teoremas": a["teoremas"]})
    print("ramo: %d modulos | linhas #print retiradas %d | regras mecanicas %d | trocas da tabela %d | cabecalhos reescritos %d | comentarios mudados %d" % (
        len(pedras), tot["linhas_print"], tot["regras"], tot["trocas"], tot["cabecalho"], len(mudancas)))
    print("a palavra «operador» que fica (sentido matematico): %d linhas em %d modulos" % (len(mat), len(set(m["modulo"] for m in mat))))
    if "--ver-operador" in sys.argv:
        for m in mat:
            print("   [%s] %s" % (m["modulo"], m["linha"]))
    if not ok_all:
        raise SystemExit("algum modulo nao passou no portao: PEDRAS_RAMO_v417.json NAO foi escrito")
    if so_conferir:
        return
    rec = {"contrato": "PEDRAS_RAMO_v417_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "manifesto_ramo_sha256": sha(rd(MAN_P)),
           "repositorio": MAN["repositorio"], "commit": MAN["commit"], "data_do_commit": MAN["data_do_commit"], "pedras": pedras, "mudancas_do_ramo": tot,
           "comentarios_mudados": mudancas, "operador_no_sentido_matematico": mat}
    bts = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.exists(P):
        escrever("%s.bak_%s" % (P, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), rd(P))
    escrever(P + ".tmp", bts)
    os.replace(P + ".tmp", P)
    print("PEDRAS_RAMO_v417.json: %d pedras do ramo | sha16 %s" % (len(pedras), sha(bts)[:16]))


if __name__ == "__main__":
    main()

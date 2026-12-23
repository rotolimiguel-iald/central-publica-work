# -*- coding: utf-8 -*-
"""montar_prs_v419.py -- from the frozen modules of the PRs (congelar_prs_v419.py) to the kernel form of the v419.
Mold: v417\\montar_ramo_v417.py (the same three layers and the same gate). The modules are the CLOSURE of the modules the handoff names
(LEVANTAMENTO_UNIAO.json, key `fecho`), in dependency order. For each one:
  1. the INTEGRATED base (integradas\\<rel>): the frozen source without the lines that print at compile time (#print, #eval, #check, counted);
  2. the CLEAN form (limpas\\<rel>): the SAME CODE; only comments change, by mechanical rules (a parenthetical that only signs or dates;
     the version tag; «Palavras do operador (date): «...»» becomes «Leitura [ONTO]: ...») and by the table TROCAS, written by reading
     each comment. What the comments lose is the process (who, when, which workshop); the mathematics, the statutes and the limits stay;
  3. the gate: clean and integrated have the same code once comments and white space are stripped; no word of the process is left in
     a comment; no forbidden token; no command that prints; imports only of the kernel, the new modules and Mathlib.
The manager's own modules (gerencia_v419\\TGLExt\\..., pinned by gerencia_v419\\MANIFESTO_GERENCIA_v419.json, which
registrar_gerencia_v419.py writes with the receipt of their compilation) come after the closure, through the same three layers and the
same gate; their entry carries origem "gerencia" and, when the manifest gives it, the procedencia of the bytes (20/12 night: the two
files of the Kimi folder, with only the import line retargeted to the kernel path). A module of the channel may import an earlier one.
Writes PEDRAS_PRS_v419.json only when every module passes. The table lives in trocas_v419.json beside this file (module -> list of
[old, new, times]); white space in the old text matches any white space.
usage: python -I -B -X utf8 montar_prs_v419.py [--so-conferir] [--calado] [--ver <Modulo>]"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
INT, CLEAN = os.path.join(HERE, "integradas"), os.path.join(HERE, "limpas")
P = os.path.join(HERE, "PEDRAS_PRS_v419.json")
FORBIDDEN = ["sorry", "admit", "axiom", "native_decide", "unsafe"]
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
cong = sorted(d for d in os.listdir(HERE) if d.startswith("congelado_prs_") and os.path.isfile(os.path.join(HERE, d, "MANIFESTO_PRS.json")))[-1]
MAN = json.loads(rd(os.path.join(HERE, cong, "MANIFESTO_PRS.json")))
LEV = json.loads(rd(os.path.join(HERE, cong, "LEVANTAMENTO_UNIAO.json")))
TROCAS_P = os.path.join(HERE, "trocas_v419.json")
TB = json.loads(rd(TROCAS_P)) if os.path.isfile(TROCAS_P) else {}
TROCAS, CABECALHOS = TB.get("trocas", {}), TB.get("cabecalhos", {})
# the recipe of the collisions (receita_colisoes_v419.py, section 2.5 of the handoff): what stays out of the root, the import lines that replace
# an import of a module left out, and the namespaces each module renames (whole words, code and comments), with the count measured there
RECEITA_P = os.path.join(HERE, "RECEITA_COLISOES_v419.json")
RECEITA = json.loads(rd(RECEITA_P))
assert not RECEITA["erros"] and RECEITA["colisoes_restantes"] == {"com_o_selado": 0, "entre_novos": 0}, "the recipe is not clean"


def renomear(nome, txt):
    """the namespace changes of the recipe for module `nome` (dotted); each must apply exactly the number of times the recipe measured"""
    tab = RECEITA["namespaces"].get(nome.replace(".", "/"), {})
    esperado = RECEITA["renomeacoes_contadas"].get(nome.replace(".", "/"), {})
    feitas = {}
    for de in sorted(tab, key=len, reverse=True):
        txt, c = re.subn(r"(?<![\w.])%s(?![\w])" % re.escape(de), tab[de], txt)
        feitas[de] = c
    assert {k: v for k, v in feitas.items() if v} == {k: v for k, v in esperado.items() if v}, ("renaming count differs from the recipe", nome, feitas, esperado)
    return txt, {k: v for k, v in feitas.items() if v}

QUEM = r"(?:oficina|operador|kimi|claude|chatgpt|bancada|ger[eê]ncia|codex|candidat[oa]s?|m[oó]dulo candidato)"
DATA = r"\d{1,2}/\d{1,2}/\d{4}"
def _fala_vira_leitura(m):
    """the paragraph that opens with the author's words: the lead-in becomes «Leitura [ONTO]:» and the quotation marks of that paragraph go"""
    return "Leitura [ONTO]: " + m.group(1).replace("«", "").replace("»", "")


REGRAS = [
    ("rodape_de_origem_em_linha", re.compile(r"^--\s*(?:Rodada\b.*\boficina local\b.*|só os imports foram trocados pelos módulos verdadeiros do kernel e do PR \d\.)\s*$"), "--"),
    ("colchete_de_origem", re.compile(r"\[TGLExt — candidat[oa] v41[89];[^\]]*\]\n?", re.S), ""),
    ("paragrafo_com_secao_e_fala", re.compile(r"\((§\d+); fala do operador de %s: «.*?»\)" % DATA, re.S), lambda m: "(%s)" % m.group(1)),
    ("fala_do_operador_vira_leitura", re.compile(r"(?:Fala|Palavras) do operador(?:[ \t]*\(%s\))?(?:,[^:«\n]*)?[ \t]*:\s*((?:«.*?»(?:\s*;\s*)?)+)" % DATA, re.S), _fala_vira_leitura),
    ("definicao_do_operador", re.compile(r"Definição\s+do\s+operador(?:\s*\(%s\))?\s*:" % DATA), "Definição:"),
    ("parentetico_palavras_do_operador", re.compile(r"[ \t]*\(palavras do operador, \d{1,2}/\d{1,2}(?:/\d{4})?\)"), ""),
    ("titulo_candidato_v41x", re.compile(r"[ \t]*\(candidat[oa] v41[89](?:,[^)\n]*)?\)", re.I), ""),
    ("provada_no_pr", re.compile(r"provada no PR \d, "), "provada em "),
    ("virgula_pr_fecha", re.compile(r", PR \d\)"), ")"),
    ("parentetico_de_assinatura_ou_data", re.compile(r"[ \t]*\((?:%s(?:[ \t]+e[ \t]+%s)?,[ \t]*)?%s\)" % (QUEM, QUEM, DATA), re.I), ""),
    ("marca_de_versao_depois_do_titulo", re.compile(r"[ \t]*\(v41[89]\)"), ""),
    ("parentetico_candidato", re.compile(r"[ \t]*\(candidat[oa]\)", re.I), ""),
]
GATE = re.compile(
    r"\bKimi\b|\bGemini\b|\bCodex\b|\bClaude\b|ChatGPT|ger[eê]ncia|\boficina\b|NOTA D[OA]\b|PROVIS[OÓ]RI|\bsess[aã]o\b|cust[oó]dia|\brevisor|revis[aã]o de terceiro|"
    r"\bORDEM[- ]?\d|\bOrdem\d|\bv4\d\d\b|c[oó]pia de trabalho|working cop|pinad|pinned|checkpoint|preflight|\bhandler\b|baseline|\brecibo|\breceipt|"
    r"\bbancada\b|\bbench\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b20\d\d-\d\d-\d\d\b|como enviad|candidat|handoff|pr[eé]-produ[cç][aã]o|pacote do|toolchain|CI verde|"
    r"n[aã]o compil|ainda n[aã]o selad|\bcommit\b|pull request|\bPR \d|\brodada\b|\bthread\b", re.I)
ISENTO = re.compile(r"`(?:TGL\.V41\d|TGLExt)(?:\.[A-Za-z0-9_]+)*`|`[A-Za-z0-9_.]*418[A-Za-z0-9_.]*`")
AUTOR = re.compile(r"\(operador\)|\b(?:do|pelo|ao)\s+operador\b(?!\s+(?:linear|LINEAR|modular|nulo|idempotente|cont[ií]nuo|de |`|n[aã]o limitado|em |que |positivo|auto|limitado|unit[aá]rio|antilinear|antiunit))|"
                   r"\bOperador\b(?! de [Cc]onsci)|\boperador[ \t]*:")


def segmentos(src):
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


strip = lambda src: "".join(t for k, t in segmentos(src) if k == "code")   # noqa: E731
flex = lambda de: re.compile(r"\s+".join(re.escape(x) for x in de.split()))   # noqa: E731


CONTINUACOES = {"linhas": 0, "modulos": set(), "ambiguas": 0}
CODIGO_TROCADO = {}


def integrar(raw, nome=None):
    """drops the commands that print at compile time; a line inside a comment is never touched.
    v419: a printing command that spans lines is dropped WHOLE: after its first line, every following code line that is more indented
    than it (blank lines kept) is its continuation and goes with it. (The v418 tool dropped only the first line; a continuation left
    behind is applied as an argument to the declaration above it -- the v419 build caught it in three modules.) A continuation that
    starts mid-line after a block comment is counted as ambiguous and the run stops."""
    out, n = [], {"#print": 0, "#eval": 0, "#check": 0}
    drop_ind = None
    at_line_start = True
    for kind, t in segmentos(raw):
        if kind != "code":
            out.append(t)
            at_line_start = t.endswith("\n")
            continue
        ls = []
        for idx, ln in enumerate(t.split("\n")):
            starts_line = at_line_start if idx == 0 else True
            m = re.match(r"\s*(#print|#eval|#check)\b", ln) if starts_line else None
            ind = len(ln) - len(ln.lstrip(" \t"))
            if m:
                n[m.group(1)] += 1
                drop_ind = ind
                continue
            if drop_ind is not None and ln.strip():
                if not starts_line:
                    CONTINUACOES["ambiguas"] += 1
                    ls.append(ln)
                    continue
                if ind > drop_ind:
                    CONTINUACOES["linhas"] += 1
                    CONTINUACOES["modulos"].add(nome)
                    continue
                drop_ind = None
            ls.append(ln)
        joined = "\n".join(ls)
        out.append(joined)
        at_line_start = joined.endswith("\n") or (joined == "" and at_line_start)
    return "".join(out), n


def limpar(nome, base):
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
    ver = sys.argv[sys.argv.index("--ver") + 1] if "--ver" in sys.argv else None
    kern = set()
    for dp, ds, fs in os.walk(K):
        ds[:] = [d for d in ds if d != ".lake"]
        for f in fs:
            if f.endswith(".lean"):
                kern.add(os.path.relpath(os.path.join(dp, f), K).replace(os.sep, "/")[:-5].replace("/", "."))
    fonte = {}
    for n in ["1", "11", "12", "14"]:   # 14 from 20/12 night (the spectral triple of the pair)
        for it in MAN["prs"].get(n, {}).get("arquivos", []):
            rel = it["rel"] if it["kernel"] else None
            if rel and rel not in fonte:
                fonte[rel] = (n, os.path.join(HERE, cong, "pr" + n, *it["rel"].split("/")), it)
    info = LEV["modulos"]
    nome_de = lambda rel: rel[7:-5].replace("/", ".")   # noqa: E731
    # what stays out of the candidate (module -> reason), the declared changes of import lines (module -> [[old module, [new modules]]]) and
    # the namespace changes: the only changes of CODE this tool makes, each one counted and written to the catalogue. All three come from the
    # recipe of the collisions; the table trocas_v419.json may add more (never the same module twice)
    FORA = dict(RECEITA["fora_do_candidato"])
    IMPS = {k: [list(x) for x in v] for k, v in RECEITA["imports"].items()}
    for k, v in TB.get("fora_do_candidato", {}).items():
        assert k not in FORA, k
        FORA[k] = v
    for k, v in TB.get("imports", {}).items():
        assert k not in IMPS, k
        IMPS[k] = v
    uniao = sorted(LEV["modulos"])
    assert len(uniao) == LEV["uniao"]
    assert set(FORA) <= set(nome_de(r) for r in uniao), sorted(set(FORA) - set(nome_de(r) for r in uniao))
    fecho = [r for r in uniao if nome_de(r) not in FORA]
    raws, deps, renomeados = {}, {}, {}
    for rel in fecho:
        fb_ = rd(fonte[rel][1])
        assert sha(fb_) == fonte[rel][2]["sha256"], ("a frozen source changed", rel)
        raw_ = fb_.decode("utf-8")
        for de, para in IMPS.get(nome_de(rel), []):
            para = para if isinstance(para, list) else [para]
            assert len(re.findall(r"(?m)^import[ \t]+%s[ \t]*$" % re.escape(de), raw_)) == 1, (rel, de)
            raw_ = re.sub(r"(?m)^import[ \t]+%s[ \t]*\n" % re.escape(de), lambda m, para=para: "".join("import %s\n" % x for x in para), raw_)
        raw_, renomeados[rel] = renomear(nome_de(rel), raw_)
        # v419: a declared change of CODE lines (trocas_v419.json -> "codigo": module -> [[old text, new text, reason]]): the old text must occur
        # exactly once, at the start of a line; each change is counted and written to the catalogue (codigo_trocado) with its reason
        for de, para, porque_ in TB.get("codigo", {}).get(nome_de(rel), []):
            assert porque_ and len(re.findall(r"(?m)^" + re.escape(de), raw_)) == 1, (rel, de)
            raw_ = re.sub(r"(?m)^" + re.escape(de), lambda m, para=para: para, raw_, count=1)
            CODIGO_TROCADO.setdefault(nome_de(rel), []).append({"de": de, "para": para, "porque": porque_})
        raws[rel] = raw_
        imps_ = ["TGLExt/" + i.replace(".", "/") + ".lean" for i in re.findall(r"(?m)^(?:public[ \t]+)?import[ \t]+TGLExt\.(\S+)", raw_)]
        fora_ = [i for i in imps_ if nome_de(i) in FORA]
        assert not fora_, ("a module of the candidate imports a module left out", rel, fora_)
        deps[rel] = [i for i in imps_ if i in set(fecho)]
    ordem, falta = [], set(fecho)
    while falta:
        prontos = sorted(r for r in falta if all(d not in falta for d in deps[r]))
        assert prontos, "ciclo"
        ordem += prontos
        falta -= set(prontos)
    # the manager's own modules (gerencia_v419\, by MANIFESTO_GERENCIA_v419.json, written by registrar_gerencia_v419.py): after the closure
    # of the PRs, each one pinned by sha256; they import only the closure or the sealed kernel, and nothing of the closure imports them
    GD = os.path.join(HERE, "gerencia_v419")
    GMP = os.path.join(GD, "MANIFESTO_GERENCIA_v419.json")
    GM = json.loads(rd(GMP)) if os.path.isfile(GMP) else {"modulos": []}
    ger = []
    for g in GM["modulos"]:
        rel = g["rel"]
        assert rel not in fonte and rel not in set(fecho) and ("TGLExt." + nome_de(rel)) not in kern, ("a manager module repeats a module", rel)
        fp_ = os.path.join(GD, *rel.split("/"))
        b_ = rd(fp_)
        assert sha(b_) == g["sha256"], ("a manager source changed after its manifest", rel)
        fonte[rel] = ("g", fp_, {"sha256": g["sha256"], "git_blob": g["git_blob"], "procedencia": g.get("procedencia")})
        raws[rel] = b_.decode("utf-8")
        imps_ = re.findall(r"(?m)^(?:public[ \t]+)?import[ \t]+(TGLExt\.\S+)", raws[rel])
        # (20/12, 22h35) a module of this channel may also import an EARLIER module of the same channel (the manifest is in dependency order)
        assert all(("TGLExt/" + i[7:].replace(".", "/") + ".lean") in set(fecho) or i in kern
                   or ("TGLExt/" + i[7:].replace(".", "/") + ".lean") in ger for i in imps_), (
            "a manager module imports outside the closure, the kernel and the earlier manager modules", rel, imps_)
        info[rel] = {"teoremas": g["teoremas"]}
        ger.append(rel)
    ordem += ger
    novos = set(r[:-5].replace("/", ".") for r in fecho + ger)
    sobra = sorted((set(TROCAS) | set(CABECALHOS)) - set(nome_de(r) for r in fecho + ger))   # (20/12, 22h5x) the channel's modules too
    assert not sobra, ("the table names a module that is not in the closure", sobra)
    ok_all, pedras, mudancas, mat, reprovados = True, [], [], [], 0
    tot = {"linhas_que_imprimem": 0, "regras": 0, "trocas": 0, "cabecalho": 0}
    for rel in ordem:
        name = nome_de(rel)
        pr, fp, it = fonte[rel]
        fb = rd(fp)
        assert sha(fb) == it["sha256"], ("a frozen source changed", rel)
        raw = raws[rel]
        assert "\r" not in raw, ("CR in a frozen source", rel)
        base, n_print = integrar(raw, name)
        limpa, mud, k = limpar(name, base)
        k["linhas_que_imprimem"] = sum(n_print.values())
        ip, cp = os.path.join(INT, *rel.split("/")), os.path.join(CLEAN, *rel.split("/"))
        if not so_conferir:
            escrever(ip, base.encode("utf-8"))
            escrever(cp, limpa.encode("utf-8"))
        c, b = limpa, base
        cc, bc = strip(c), strip(b)
        same = re.sub(r"\s+", "", cc) == re.sub(r"\s+", "", bc)
        coms = [t for kind, t in segmentos(c) if kind != "code"]
        hist = sorted(set(w.group(0) for t in coms for w in GATE.finditer(ISENTO.sub("", t))))
        # the narrow exemption of trocas_v419.json: in these modules the word is a mathematical object of the module, not a mark of process
        isento_ = [s.lower() for s in TB.get("isentos", {}).get(name, {}).get("palavras", [])]
        hist = [w for w in hist if not any(w.lower().startswith(s) for s in isento_)]
        autor = sorted(set(w.group(0) for t in coms for w in AUTOR.finditer(t)))
        for t in coms:
            for ln in t.split("\n"):
                if re.search(r"\boperador\b", ln, re.I):
                    mat.append({"modulo": name, "linha": ln.strip()[:220]})
        forb = [t for t in FORBIDDEN if re.search(r"\b%s\b" % re.escape(t), cc)]
        cmds = sorted(set(re.findall(r"(?m)^\s*(#[a-z_]+)", cc)))
        imps = re.findall(r"(?m)^(?:public[ \t]+)?import[ \t]+(\S+)", c)
        imps_ok = all(i in kern or i in novos or i.split(".")[0] in ("Mathlib", "Init", "Std", "Lean", "Batteries", "Aesop", "Qq") for i in imps)
        ok = same and not hist and not autor and not forb and not cmds and imps_ok
        ok_all &= ok
        reprovados += (not ok)
        if (not ok and not calado) or ver == name:
            print("%-44s pr%s igual=%s processo=%s autor=%s proib=%s cmds=%s imports=%s | imprime %d regras %d trocas %d" % (
                name, pr, same, hist[:7] or "-", autor[:3] or "-", forb or "-", cmds or "-", imps_ok, k["linhas_que_imprimem"], k["regras"], k["trocas"]))
        if ver == name or (ver == "*" and not ok):
            for t in coms:
                pars = re.split(r"\n[ \t]*\n", t)
                for par in pars:
                    if GATE.search(ISENTO.sub("", par)) or AUTOR.search(par):
                        print("      §§ " + " ".join(par.split())[:900])
        mudancas += mud
        for kk in tot:
            tot[kk] += k[kk]
        pedras.append({"modulo": name, "rel": rel, "origem": ("pr" + pr) if pr != "g" else "gerencia", "fonte_congelada": fp, "sha256_congelada": sha(fb), "git_blob": it["git_blob"],
                       "sha256_integrada": sha(base.encode("utf-8")), "sha256_limpa": sha(limpa.encode("utf-8")), "mudancas": k, "comentarios_mudados": len(mud),
                       "teoremas": info[rel]["teoremas"], "imports_trocados": IMPS.get(name, []), "namespaces_trocados": renomeados.get(rel, {})})
        if pr == "g" and it.get("procedencia"):   # (20/12, 22h35) where the bytes of a module of the manager's channel came from
            pedras[-1]["procedencia"] = it["procedencia"]
    print("fecho: %d modulos | reprovados no portao: %d | linhas que imprimem retiradas %d | regras %d | trocas %d | cabecalhos %d | comentarios mudados %d" % (
        len(pedras), reprovados, tot["linhas_que_imprimem"], tot["regras"], tot["trocas"], tot["cabecalho"], len(mudancas)))
    print("a palavra «operador» que fica nos comentarios: %d linhas em %d modulos" % (len(mat), len(set(m["modulo"] for m in mat))))
    print("continuacoes de comando que imprime retiradas: %d linhas em %d modulos; ambiguas %d" % (CONTINUACOES["linhas"], len(CONTINUACOES["modulos"]), CONTINUACOES["ambiguas"]))
    assert CONTINUACOES["ambiguas"] == 0, "continuation mid-line after a block comment: look at it by hand"
    if not ok_all:
        raise SystemExit("ha' modulo que nao passou no portao: PEDRAS_PRS_v419.json NAO foi escrito")
    if so_conferir:
        return
    rec = {"contrato": "PEDRAS_PRS_v419_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "instantaneo": cong,
           "manifesto_sha256": sha(rd(os.path.join(HERE, cong, "MANIFESTO_PRS.json"))), "cabecas": {n: MAN["prs"][n]["head"] for n in MAN["prs"]},
           "gerencia": {"manifesto": GMP, "sha256": sha(rd(GMP)) if os.path.isfile(GMP) else None, "modulos": ger},
           "na_ordem_de_dependencia": ordem, "pedras": pedras, "mudancas": tot, "fora_do_candidato": FORA, "imports_trocados": IMPS, "receita": {"arquivo": RECEITA_P, "sha256": sha(rd(RECEITA_P)), "namespaces": RECEITA["namespaces"]}, "comentarios_mudados": mudancas, "operador_no_sentido_matematico": mat,
           "continuacoes_de_comando_que_imprime": {"linhas": CONTINUACOES["linhas"], "modulos": sorted(CONTINUACOES["modulos"])}, "codigo_trocado": CODIGO_TROCADO}
    bts = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.exists(P):
        escrever("%s.bak_%s" % (P, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), rd(P))
    escrever(P + ".tmp", bts)
    os.replace(P + ".tmp", P)
    print("PEDRAS_PRS_v419.json: %d pedras | sha16 %s" % (len(pedras), sha(bts)[:16]))
    # the two folders hold exactly the candidate: a form left by an earlier run of a module that is out now is removed (it is derived, never a source)
    ficam, sobras = set(s["rel"] for s in pedras), []
    for raiz in (INT, CLEAN):
        for dp, _ds, fs in os.walk(raiz):
            for f in fs:
                r_ = os.path.relpath(os.path.join(dp, f), raiz).replace(os.sep, "/")
                if f.endswith(".lean") and r_ not in ficam:
                    os.remove(os.path.join(dp, f))
                    sobras.append(os.path.basename(raiz) + "/" + r_)
    if sobras:
        print("formas de rodada anterior retiradas (modulo fora do candidato): %d" % len(sobras))


if __name__ == "__main__":
    main()

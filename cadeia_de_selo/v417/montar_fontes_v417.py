# -*- coding: utf-8 -*-
"""montar_fontes_v417.py -- from the frozen sources (congelar_v417.py) to the kernel form of the v417.

The executor's modules (house code), in dependency order:
  1. the INTEGRATED base (integradas\\TGLExt\\<Name>.lean): the frozen source with the imports of the folder's own modules renamed to
     TGLExt.<Name>, the imports of the public library renamed to TGLExt.CLRSLean.*, the #print lines removed and the namespace root that
     carried the number of the bench's order renamed (Ordem011.* -> GoalPNP.*; counted) -- the house integration, nothing else;
  2. the CLEAN form (limpas\\TGLExt\\<Name>.lean): the integrated base with the same code; inside comments, the adjectives of the bench's
     process are taken out («pinned», «v4NN» before a noun), and a comment that still carries a word of the process is removed whole
     (each removal is listed in PEDRAS_v417.json, with the sha256 of the removed text);
  3. the gate: clean form and integrated base have the SAME CODE once comments and white space are stripped; no word of the process is
     left in a comment; none of the tokens the program forbids in kernel code; no command that prints at compile time.
The modules of the public library (third-party code), closed by their imports:
  the original bytes of the commit with a header comment that names the library, the repository, the commit, the original path and the
  sha256 and git blob of the original file, and with only the module path of the imports of the library's own modules changed
  (CLRSLean.* -> TGLExt.CLRSLean.*; counted). Nothing else is touched; the gate proves it by undoing the two changes and comparing bytes.
Writes PEDRAS_v417.json. Refuses when a frozen source no longer has the sha256 of the manifest or a module does not pass its gate.
usage: python -I -B -X utf8 montar_fontes_v417.py [--so-conferir] [--calado]"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
MAN_P = os.path.join(HERE, "MANIFESTO_FONTES_v417.json")
MAN = json.load(open(MAN_P, encoding="utf-8"))
FRZ = MAN["pasta"]
INT = os.path.join(HERE, "integradas")
CLEAN = os.path.join(HERE, "limpas")
P = os.path.join(HERE, "PEDRAS_v417.json")
FORBIDDEN = ["sorry", "admit", "axiom", "native_decide", "unsafe"]
LIBROOT = "CLRSLean"
LIBNEW = "TGLExt.CLRSLean"
NS_VELHO, NS_NOVO = "Ordem011", "GoalPNP"
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
# adjectives of the bench's process inside comments: taken out, the noun stays
ADJ = re.compile(r"\b(?:pinned|pinad[oa]s?)[ \t]+|\bv4\d\d[ \t]+(?=[A-Za-zÀ-ÿ`])")
# a comment that still carries one of these is removed whole
HIST = re.compile(r"\bKimi\b|\boperador\b|ger[eê]ncia|Codex|NOTA D[OA]|PROVIS[OÓ]RI|\bsess[aã]o\b|cust[oó]dia|revisor|revis[aã]o de terceiro|ORDEM|\bOrdem\d|"
                  r"\bv4\d\d\b|c[oó]pia de trabalho|working cop|pinad|pinned|m[oó]dulo de trabalho|vers[aã]o seguinte|checkpoint|preflight|\bhandler\b|baseline|"
                  r"\brecibo|\breceipt|research copy|\bbancada\b|\bbench\b|\bgoal\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b20\d\d-\d\d-\d\d\b", re.I)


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


LOCAIS = set(MAN["executor"]["na_ordem_de_dependencia"])
IMP = re.compile(r"^(import[ \t]+)([A-Za-z0-9_.]+)([ \t]*)$")


def integrar(raw):
    """The house integration of an executor's module. Returns (text, counts)."""
    nl = "\r\n" if "\r\n" in raw else "\n"
    out, k = [], {"imports_locais": 0, "imports_biblioteca": 0, "linhas_print": 0, "namespace": 0}
    for ln in raw.split(nl):
        m = IMP.fullmatch(ln)
        if m and m.group(2) in LOCAIS:
            out.append("%sTGLExt.%s%s" % m.groups()); k["imports_locais"] += 1
        elif m and (m.group(2) == LIBROOT or m.group(2).startswith(LIBROOT + ".")):
            out.append("%s%s%s%s" % (m.group(1), LIBNEW, m.group(2)[len(LIBROOT):], m.group(3))); k["imports_biblioteca"] += 1
        elif ln.lstrip().startswith("#print"):
            k["linhas_print"] += 1
        else:
            out.append(ln)
    t = nl.join(out)
    rx = re.compile(r"(?<![A-Za-z0-9_.])%s(?=\.)" % re.escape(NS_VELHO))
    k["namespace"] = len(rx.findall(t))
    return rx.sub(NS_NOVO, t), k


def limpar(base):
    """The clean form of an executor's module. Returns (text, removed comments)."""
    out, removidos = [], []
    for kind, t in segmentos(base):
        if kind == "code":
            out.append(t)
            continue
        u = ADJ.sub("", t)
        if HIST.search(u):
            removidos.append({"tipo": kind, "sha256": sha(t.encode("utf-8")), "inicio": re.sub(r"\s+", " ", t)[:200],
                              "palavras": sorted(set(w.group(0).lower() for w in HIST.finditer(u)))})
            out.append("")
        else:
            out.append(u)
    return re.sub(r"(?m)^[ \t]+(?=\r?$)", "", "".join(out)), removidos


def cabecalho(lib, r, n_imp, nl):
    return ("/-" + nl
            + "Third-party source, included with attribution. Library: %s (%s), commit %s." % (lib["nome"], lib["repositorio"], lib["commit"]) + nl
            + "Original file: %s (sha256 %s; git blob %s)." % (r["caminho_no_repositorio"], r["sha256"], r["git_blob"]) + nl
            + "Changed here: only the module path of the imports of the library's own modules (%s.* to %s.*), %d line(s). Nothing else." % (LIBROOT, LIBNEW, n_imp) + nl
            + "-/" + nl)


def terceiro(raw, lib, r):
    """The kernel form of a module of the public library: header + the original with the library's own imports re-rooted."""
    nl = "\r\n" if "\r\n" in raw else "\n"
    out, n = [], 0
    for ln in raw.split(nl):
        m = re.fullmatch(r"((?:public[ \t]+|private[ \t]+)?(?:meta[ \t]+)?import[ \t]+(?:all[ \t]+)?)%s((?:\.[A-Za-z0-9_.«»']+)?)([ \t]*)" % LIBROOT, ln)
        if m:
            out.append(m.group(1) + LIBNEW + m.group(2) + m.group(3)); n += 1
        else:
            out.append(ln)
    return cabecalho(lib, r, n, nl) + nl.join(out), n, nl


def desfazer_terceiro(txt, lib, r, n, nl):
    """Undoes the two changes of a third-party file: the proof that nothing else was touched."""
    cab = cabecalho(lib, r, n, nl)
    assert txt.startswith(cab)
    corpo = txt[len(cab):]
    return re.sub(r"(?m)^((?:public[ \t]+|private[ \t]+)?(?:meta[ \t]+)?import[ \t]+(?:all[ \t]+)?)%s(?=[.\s]|$)" % re.escape(LIBNEW), lambda m: m.group(1) + LIBROOT, corpo)


def escrever(p, b):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(b)


def main():
    so_conferir, calado = "--so-conferir" in sys.argv, "--calado" in sys.argv
    lib = MAN["biblioteca"]
    ok_all, pedras, terceiros, removidos_todos = True, [], [], []
    tot = {"imports_locais": 0, "imports_biblioteca": 0, "linhas_print": 0, "namespace": 0}
    # ---- third-party modules, in an order that respects their imports
    mods = {r["modulo"]: r for r in lib["modulos"]}
    ordem, feito, pend = [], set(), dict(mods)
    while pend:
        prontos = sorted(m for m, r in pend.items() if all(i in feito for i in r["imports_biblioteca"]))
        assert prontos, "cycle in the library's imports"
        for m in prontos:
            ordem.append(m); feito.add(m); del pend[m]
    for m in ordem:
        r = mods[m]
        src = os.path.join(FRZ, "biblioteca", *r["caminho_no_repositorio"][len(lib["raiz_no_repositorio"]):].split("/"))
        b = rd(src)
        assert sha(b) == r["sha256"], ("a frozen third-party source changed", m)
        rel = "TGLExt/" + r["caminho_no_repositorio"][len(lib["raiz_no_repositorio"]):]
        cp = os.path.join(CLEAN, *rel.split("/"))
        txt, n, nl = terceiro(b.decode("utf-8"), lib, r)
        if not so_conferir:
            escrever(cp, txt.encode("utf-8"))
        c = rd(cp).decode("utf-8")
        volta = desfazer_terceiro(c, lib, r, n, nl).encode("utf-8")
        igual = volta == b and n == len(r["imports_biblioteca"])
        forb = [t for t in FORBIDDEN if re.search(r"\b%s\b" % re.escape(t), strip(c))]
        ok = igual and not forb
        ok_all &= ok
        if not ok:
            print("TERCEIRO %-60s so_as_duas_mudancas=%s proibidos=%s imports %d/%d" % (m[-60:], igual, forb or "-", n, len(r["imports_biblioteca"])))
        terceiros.append({"modulo": LIBNEW + m[len(LIBROOT):], "rel": rel, "original": r["caminho_no_repositorio"], "sha256_original": r["sha256"],
                          "git_blob": r["git_blob"], "bytes_original": r["bytes"], "fonte_limpa": cp, "sha256_limpa": sha(rd(cp)), "imports_trocados": n,
                          "teoremas": r["teoremas"]})
    # ---- the executor's modules
    for name in MAN["executor"]["na_ordem_de_dependencia"]:
        a = next(x for x in MAN["executor"]["arquivos"] if x["nome"] == name)
        fp = os.path.join(FRZ, "executor", name + ".lean")
        fb = rd(fp)
        assert sha(fb) == a["sha256"], ("a frozen source changed", name)
        base, k = integrar(fb.decode("utf-8"))
        limpa, rem = limpar(base)
        ip, cp = os.path.join(INT, "TGLExt", name + ".lean"), os.path.join(CLEAN, "TGLExt", name + ".lean")
        if not so_conferir:
            escrever(ip, base.encode("utf-8"))
            escrever(cp, limpa.encode("utf-8"))
        c, b = rd(cp).decode("utf-8"), rd(ip).decode("utf-8")
        cc, bc = strip(c), strip(b)
        same = re.sub(r"\s+", "", cc) == re.sub(r"\s+", "", bc)
        hist = sorted(set(w.group(0) for kind, t in segmentos(c) if kind != "code" for w in HIST.finditer(t)))
        forb = [t for t in FORBIDDEN if re.search(r"\b%s\b" % re.escape(t), cc)]
        cmds = sorted(set(re.findall(r"(?m)^\s*(#[a-z_]+)", cc)))
        ordem_no_codigo = sorted(set(re.findall(r"(?<![A-Za-z0-9_])Ordem\d+", cc)))
        imps_ok = all(i.startswith(("TGLExt.", "Mathlib")) or i.split(".")[0] in ("Init", "Std", "Lean", "Batteries", "Aesop", "Qq") for i in re.findall(r"(?m)^import[ \t]+(\S+)", c))
        ok = same and not hist and not forb and not cmds and not ordem_no_codigo and imps_ok
        ok_all &= ok
        if not ok or not calado:
            print("%-30s codigo_igual=%s historia=%s proibidos=%s comandos=%s ordem=%s imports_ok=%s | removidos %d | %d -> %d B" % (
                name, same, hist[:5] or "-", forb or "-", cmds or "-", ordem_no_codigo or "-", imps_ok, len(rem), len(fb), len(c.encode("utf-8"))))
        for x in rem:
            removidos_todos.append(dict(x, modulo=name))
        for kk in tot:
            tot[kk] += k[kk]
        pedras.append({"modulo": name, "rel": "TGLExt/%s.lean" % name, "fonte_oficina": fp, "sha256_oficina": sha(fb), "fonte_integrada": ip,
                       "sha256_integrada": sha(rd(ip)), "fonte_limpa": cp, "sha256_limpa": sha(rd(cp)), "mudancas": k, "comentarios_removidos": len(rem),
                       "teoremas": a["teoremas"]})
    print("executor: %d modulos | imports locais %d, da biblioteca %d, linhas #print %d, raiz de namespace trocada %d vez(es) | comentarios removidos %d" % (
        len(pedras), tot["imports_locais"], tot["imports_biblioteca"], tot["linhas_print"], tot["namespace"], len(removidos_todos)))
    print("terceiros: %d modulos | imports trocados %d | bytes na forma do kernel %d" % (
        len(terceiros), sum(t["imports_trocados"] for t in terceiros), sum(os.path.getsize(t["fonte_limpa"]) for t in terceiros)))
    if not ok_all:
        raise SystemExit("algum modulo nao passou no portao: PEDRAS_v417.json NAO foi escrito")
    if so_conferir:
        return
    rec = {"contrato": "PEDRAS_v417_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "manifesto_fontes_sha256": sha(rd(MAN_P)),
           "pedras": pedras, "terceiros": terceiros,
           "biblioteca": {k: lib[k] for k in ("nome", "repositorio", "commit", "data_do_commit", "toolchain_da_origem", "arquivos_no_commit",
                                              "arquivo_de_licenca_na_arvore", "raiz_no_repositorio", "importados_direto", "bytes", "teoremas")},
           "mudancas_do_executor": tot, "comentarios_removidos": removidos_todos}
    bts = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.exists(P):
        escrever("%s.bak_%s" % (P, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), rd(P))
    escrever(P + ".tmp", bts)
    os.replace(P + ".tmp", P)
    print("PEDRAS_v417.json: %d pedras da casa, %d arquivos de terceiros | sha16 %s" % (len(pedras), len(terceiros), sha(bts)[:16]))


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""congelar_v417.py -- freezes, by bytes, what the v417 brings into the kernel: the modules of the executor's folder (goal_p_np) and the
closure of the public library they import (CLRS-Lean), the latter taken from the objects of the git clone at the pinned commit (never
from the working tree).

Reads only (the executor's folder, the clone and the sealed kernel of Nos). Measures each module: bytes, sha256, compiled object beside
it, imports by class (local, house kernel, public library, Mathlib/core, missing), theorems, definitions, the tokens the program forbids
in kernel code (the program's own stripper and list), a name already taken in the kernel; orders the executor's modules by their local
imports; closes the library by its own imports. Without --congelar it only prints the measurement. With --congelar it copies everything
into congelado_<stamp>\\ (executor\\<Name>.lean and biblioteca\\CLRSLean\\...) and writes MANIFESTO_FONTES_v417.json.

usage: python -I -B -X utf8 congelar_v417.py [--congelar] [--fora <Name,Name,...>]"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
LIB = r"C:\IALD\Artigo\.iald_session\goal_p_np_deps\clrs_reference"
LIB_COMMIT = "9352a92ba9b1d44ad1349f9e57ac31c858ec81b8"       # read from the clone on 01/12/2026 and checked again at every run
LIB_PREFIX = "src/"                                           # where the library's Lean root lives in the repository
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
FORB = ["sorry", "admit", "axiom", "native_decide", "unsafe"]  # the program's _LEAN_FORBIDDEN_TOKENS (checked against the program below)
UM = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py"
FORA = set(x for x in (sys.argv[sys.argv.index("--fora") + 1].split(",") if "--fora" in sys.argv else []) if x)
sha = lambda b: hashlib.sha256(b).hexdigest()
CORE_ROOTS = ("Mathlib", "Init", "Std", "Lean", "Batteries", "Aesop", "Qq", "Plausible", "ProofWidgets", "ImportGraph", "LeanSearchClient")
IMPORT = re.compile(r"(?m)^(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?([A-Za-z0-9_.«»']+)\s*$")


def strip(src):
    """The program's _lean_strip_comments_and_strings, copied: comments and strings out, for the lexical scan."""
    out, i, n = [], 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            depth, i = 1, i + 2
            while i < n and depth > 0:
                if src.startswith("/-", i):
                    depth += 1; i += 2
                elif src.startswith("-/", i):
                    depth -= 1; i += 2
                else:
                    i += 1
            continue
        if src.startswith("--", i):
            while i < n and src[i] != "\n":
                i += 1
            continue
        if src[i] == '"':
            i += 1
            while i < n and src[i] != '"':
                i += 2 if src[i] == "\\" else 1
            i += 1
            continue
        out.append(src[i]); i += 1
    return "".join(out)


def git(*a, inp=None):
    r = subprocess.run(["git", "-C", LIB] + list(a), input=inp, capture_output=True)
    assert r.returncode == 0, ("git", a, r.stderr[-300:])
    return r.stdout


def medir(txt):
    code = strip(txt)
    return {"teoremas": len(re.findall(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)?(?:theorem|lemma)\s", code)),
            "defs": len(re.findall(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(?:def|abbrev|structure|inductive|instance|class)\s", code)),
            "proibidos": [t for t in FORB if re.search(r"\b%s\b" % re.escape(t), code)]}


# ---- the program's own list of forbidden tokens is the one used here
_um = open(UM, "rb").read().decode("utf-8")
_m = re.search(r"(?m)^_LEAN_FORBIDDEN_TOKENS = (\[[^\]]*\])", _um)
assert _m and json.loads(_m.group(1)) == FORB, "the list of forbidden tokens here is not the program's"
del _um

# ---- the sealed kernel (module names)
kern = set()
for dp, ds, fs in os.walk(K):
    if ".lake" in dp.split(os.sep):
        continue
    for f in fs:
        if f.endswith(".lean"):
            kern.add(os.path.relpath(os.path.join(dp, f), K).replace(os.sep, "/")[:-5].replace("/", "."))

# ---- the public library: the tree of the pinned commit
head = git("rev-parse", "HEAD").decode().strip()
assert head == LIB_COMMIT, ("the clone is not at the pinned commit", head)
url = git("remote", "get-url", "origin").decode().strip()
quando = git("show", "-s", "--format=%cI", LIB_COMMIT).decode().strip()
tree = {}
for ln in git("ls-tree", "-r", LIB_COMMIT).decode("utf-8").splitlines():
    meta, path = ln.split("\t", 1)
    modo, tipo, oid = meta.split()
    if tipo == "blob":
        tree[path] = oid
licencas = sorted(p for p in tree if re.search(r"(?i)(^|/)(licen[cs]e|copying|notice)[^/]*$", p))
toolchain_origem = git("show", "%s:lean-toolchain" % LIB_COMMIT).decode("utf-8").strip() if "lean-toolchain" in tree else None


def blobs(paths):
    """The bytes of the given paths, read from the objects of the commit in one batch."""
    out = {}
    data = git("cat-file", "--batch", inp=("\n".join(tree[p] for p in paths) + "\n").encode())
    i = 0
    for p in paths:
        j = data.index(b"\n", i)
        oid, tipo, size = data[i:j].decode().split()
        assert oid == tree[p] and tipo == "blob"
        b = data[j + 1:j + 1 + int(size)]
        assert hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest() == oid, ("blob id", p)
        out[p] = b
        i = j + 1 + int(size) + 1
    return out


def mod_path(m):
    return LIB_PREFIX + m.replace(".", "/") + ".lean"


# ---- the executor's modules
rows, nomes = [], sorted(f[:-5] for f in os.listdir(G) if re.fullmatch(r"[A-Z][A-Za-z0-9_]*\.lean", f))
estranhos = sorted(f for f in os.listdir(G) if f.endswith(".lean") and f[:-5] not in nomes)
lib_direto = set()
for n in nomes:
    p = os.path.join(G, n + ".lean")
    b = open(p, "rb").read()
    t = b.decode("utf-8")
    imps = IMPORT.findall(t)
    r = {"nome": n, "bytes": len(b), "sha256": sha(b), "mtime": datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%Y-%m-%d %H:%M:%S"),
         "objeto_ao_lado": os.path.isfile(os.path.join(G, n + ".olean")),
         "objeto_mais_novo_que_a_fonte": os.path.isfile(os.path.join(G, n + ".olean")) and os.path.getmtime(os.path.join(G, n + ".olean")) >= os.path.getmtime(p) - 1,
         "imports_locais": [i for i in imps if i in nomes], "imports_kernel": [i for i in imps if i in kern],
         "imports_biblioteca": [i for i in imps if i.startswith("CLRSLean")],
         "imports_core": [i for i in imps if i.split(".")[0] in CORE_ROOTS],
         "nome_ja_no_kernel": ("TGLExt." + n) in kern}
    r["imports_sem_fonte"] = [i for i in imps if i not in r["imports_locais"] + r["imports_kernel"] + r["imports_biblioteca"] + r["imports_core"]]
    r.update(medir(t))
    lib_direto |= set(r["imports_biblioteca"])
    rows.append(r)
por_nome = {r["nome"]: r for r in rows}

# ---- the closure of the library by its own imports
fecho, fila, lib_rows, lib_fora = {}, sorted(lib_direto), [], set()
while fila:
    lote = [m for m in fila if m not in fecho]
    fila = []
    faltam = [m for m in lote if mod_path(m) not in tree]
    assert not faltam, ("a module of the library is not in the commit", faltam[:5])
    bs = blobs([mod_path(m) for m in lote])
    for m in lote:
        b = bs[mod_path(m)]
        t = b.decode("utf-8")
        imps = IMPORT.findall(t)
        fecho[m] = {"modulo": m, "caminho_no_repositorio": mod_path(m), "bytes": len(b), "sha256": sha(b), "git_blob": tree[mod_path(m)],
                    "imports_biblioteca": [i for i in imps if i.startswith("CLRSLean")], "imports_core": [i for i in imps if i.split(".")[0] in CORE_ROOTS],
                    "_b": b}
        fecho[m].update(medir(t))
        outros = [i for i in imps if i not in fecho[m]["imports_biblioteca"] + fecho[m]["imports_core"]]
        lib_fora |= set(outros)
        fila += [i for i in fecho[m]["imports_biblioteca"] if i not in fecho]
    fila = sorted(set(fila))
lib_rows = [fecho[m] for m in sorted(fecho)]

# ---- the measurement
sel = [r for r in rows if r["nome"] not in FORA]
print("executor: %d modulos | %d B | teoremas %d | defs %d | o mais novo: %s" % (
    len(rows), sum(r["bytes"] for r in rows), sum(r["teoremas"] for r in rows), sum(r["defs"] for r in rows), max(r["mtime"] for r in rows)))
print("   arquivos .lean fora do padrao de nome:", estranhos or "-")
print("   sem objeto compilado ao lado:", [r["nome"] for r in rows if not r["objeto_ao_lado"]] or "-")
print("   objeto mais velho que a fonte:", [r["nome"] for r in rows if r["objeto_ao_lado"] and not r["objeto_mais_novo_que_a_fonte"]] or "-")
print("   com termo proibido no codigo:", [(r["nome"], r["proibidos"]) for r in rows if r["proibidos"]] or "-")
print("   nome ja' no kernel selado:", [r["nome"] for r in rows if r["nome_ja_no_kernel"]] or "-")
print("   imports sem fonte:", sorted(set((r["nome"], i) for r in rows for i in r["imports_sem_fonte"])) or "-")
print("   sem teorema e sem definicao:", [r["nome"] for r in rows if not r["teoremas"] and not r["defs"]] or "-")
print("biblioteca: %s | commit %s (%s) | toolchain da origem: %s" % (url, LIB_COMMIT, quando, toolchain_origem))
print("   arquivos no commit: %d | arquivo de licenca na arvore: %s" % (len(tree), licencas or "NENHUM"))
print("   importados direto pelo executor: %d | fecho: %d modulos | %d B | teoremas %d | defs %d" % (
    len(lib_direto), len(lib_rows), sum(r["bytes"] for r in lib_rows), sum(r["teoremas"] for r in lib_rows), sum(r["defs"] for r in lib_rows)))
print("   com termo proibido no codigo:", [(r["modulo"], r["proibidos"]) for r in lib_rows if r["proibidos"]][:20] or "-",
      "| total:", sum(1 for r in lib_rows if r["proibidos"]))
print("   imports do fecho fora da biblioteca e do Mathlib/core:", sorted(lib_fora) or "-")
print("   maiores:", [(r["modulo"].split(".")[-1], r["bytes"]) for r in sorted(lib_rows, key=lambda r: -r["bytes"])[:5]])

# ---- the order of the executor's modules (by local imports; ties by name)
ordem, feito, pend = [], set(), {r["nome"]: r for r in sel}
while pend:
    prontos = sorted(n for n, r in pend.items() if all(i in feito for i in r["imports_locais"]))
    if not prontos:
        print("NAO ORDENA (ciclo, ou import de modulo deixado de fora):", {n: [i for i in r["imports_locais"] if i not in feito] for n, r in list(pend.items())[:12]})
        raise SystemExit(3)
    for n in prontos:
        ordem.append(n); feito.add(n); del pend[n]
print("selecionados: %d | fora: %s" % (len(ordem), sorted(FORA) or "-"))
if "--congelar" not in sys.argv:
    print("(medida apenas; nada foi copiado)")
    raise SystemExit(0)

bloqueios = ([("sem objeto compilado", r["nome"]) for r in sel if not r["objeto_ao_lado"]]
             + [("objeto mais velho que a fonte", r["nome"]) for r in sel if r["objeto_ao_lado"] and not r["objeto_mais_novo_que_a_fonte"]]
             + [("termo proibido", r["nome"]) for r in sel if r["proibidos"]] + [("nome ja' no kernel", r["nome"]) for r in sel if r["nome_ja_no_kernel"]]
             + [("import sem fonte", r["nome"]) for r in sel if r["imports_sem_fonte"]] + [("biblioteca importa fora", x) for x in sorted(lib_fora)])
if bloqueios and "--mesmo-assim" not in sys.argv:
    print("NAO CONGELO:", bloqueios[:20])
    raise SystemExit(4)
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
DST = os.path.join(HERE, "congelado_" + STAMP)
os.makedirs(os.path.join(DST, "executor"))
arqs = []
for n in ordem:
    r = por_nome[n]
    b = open(os.path.join(G, n + ".lean"), "rb").read()
    assert sha(b) == r["sha256"], ("the source changed during the freeze", n)
    with open(os.path.join(DST, "executor", n + ".lean"), "wb") as f:
        f.write(b)
    arqs.append({k: r[k] for k in ("nome", "bytes", "sha256", "mtime", "teoremas", "defs", "imports_locais", "imports_kernel", "imports_biblioteca", "imports_core")})
libs = []
for r in lib_rows:
    p = os.path.join(DST, "biblioteca", *r["caminho_no_repositorio"][len(LIB_PREFIX):].split("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(r["_b"])
    assert sha(open(p, "rb").read()) == r["sha256"]
    libs.append({k: r[k] for k in ("modulo", "caminho_no_repositorio", "bytes", "sha256", "git_blob", "teoremas", "defs", "imports_biblioteca")})
man = {"contrato": "MANIFESTO_FONTES_v417_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "pasta": DST,
       "executor": {"origem": G, "na_ordem_de_dependencia": ordem, "deixados_de_fora": sorted(FORA), "arquivos": arqs,
                    "bytes": sum(a["bytes"] for a in arqs), "teoremas": sum(a["teoremas"] for a in arqs), "bloqueios_ignorados": bloqueios},
       "biblioteca": {"nome": "CLRS-Lean", "repositorio": url, "commit": LIB_COMMIT, "data_do_commit": quando, "toolchain_da_origem": toolchain_origem,
                      "arquivos_no_commit": len(tree), "arquivo_de_licenca_na_arvore": licencas, "raiz_no_repositorio": LIB_PREFIX,
                      "importados_direto": sorted(lib_direto), "modulos": libs, "bytes": sum(a["bytes"] for a in libs),
                      "teoremas": sum(a["teoremas"] for a in libs),
                      "como_foi_lido": "os bytes de cada arquivo vieram dos objetos do commit (git cat-file), com o id do blob conferido"}}
bts = (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
mp = os.path.join(HERE, "MANIFESTO_FONTES_v417.json")
if os.path.isfile(mp):
    with open("%s.bak_%s" % (mp, STAMP), "wb") as f:
        f.write(open(mp, "rb").read())
with open(mp + ".tmp", "wb") as f:
    f.write(bts)
assert os.path.getsize(mp + ".tmp") == len(bts)
os.replace(mp + ".tmp", mp)
print("congelado em %s: executor %d modulos (%d B, %d teoremas) | biblioteca %d modulos (%d B, %d teoremas) | manifesto sha16 %s" % (
    DST, len(arqs), man["executor"]["bytes"], man["executor"]["teoremas"], len(libs), man["biblioteca"]["bytes"], man["biblioteca"]["teoremas"], sha(bts)[:16]))

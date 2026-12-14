# -*- coding: utf-8 -*-
"""congelar_ramo_v417.py -- freezes, by bytes, the kernel modules that the pre-production branches of the public repository add to the
sealed kernel (the bench's work of the period, uploaded as pull requests). Everything is read from the OBJECTS of the pinned commit of a
local clone (git ls-tree -z / git cat-file), never from a working tree; nothing of the branch is executed.

What it checks before freezing:
  * the commit is the head of the newest branch, and the head of the other branch is its ancestor;
  * every file of the branch's kernel tree is either byte-identical to the sealed kernel of Nos (or identical up to line ends) or NEW;
    a file that differs otherwise blocks the freeze (the branch must not have changed a sealed stone);
  * the branch's root is the sealed root plus one import line per new module, nothing else;
  * each new module: imports only the sealed kernel, the other new modules and Mathlib/core; none of the tokens the program forbids
    in kernel code; a name not yet in the kernel.
Without --congelar it only prints the measurement. With --congelar it copies the new modules into congelado_ramo_<stamp>\\TGLExt\\ (and
the branch's root beside them, for the record) and writes MANIFESTO_RAMO_v417.json.
usage: python -I -B -X utf8 congelar_ramo_v417.py [--congelar]"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = r"C:\t\v417_pr\repo"
RAMO_NOVO = "origin/claude/project-thread-xen7aa"       # the newest head (pull request 3)
RAMO_BASE = "origin/claude/project-thread-k8kf3f"       # the head of pull request 1
PRINCIPAL = "origin/main"
PREFIX = "Um (absoluto) — Grande Atrator/Lean/tgl_kernel/"
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
UM = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py"
FORB = ["sorry", "admit", "axiom", "native_decide", "unsafe"]
CORE_ROOTS = ("Mathlib", "Init", "Std", "Lean", "Batteries", "Aesop", "Qq", "Plausible", "ProofWidgets", "ImportGraph", "LeanSearchClient")
IMPORT = re.compile(r"(?m)^(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?([A-Za-z0-9_.«»']+)\s*$")
sha = lambda b: hashlib.sha256(b).hexdigest()
blob_id = lambda b: hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def git(*a, inp=None):
    r = subprocess.run(["git", "-C", REPO] + list(a), input=inp, capture_output=True)
    assert r.returncode == 0, ("git", a, r.stderr[-300:])
    return r.stdout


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


_um = open(UM, "rb").read().decode("utf-8")
_m = re.search(r"(?m)^_LEAN_FORBIDDEN_TOKENS = (\[[^\]]*\])", _um)
assert _m and json.loads(_m.group(1)) == FORB, "the list of forbidden tokens here is not the program's"
del _um

commit = git("rev-parse", RAMO_NOVO).decode().strip()
base = git("rev-parse", RAMO_BASE).decode().strip()
principal = git("rev-parse", PRINCIPAL).decode().strip()
anc = subprocess.run(["git", "-C", REPO, "merge-base", "--is-ancestor", base, commit], capture_output=True).returncode == 0
anc_main = subprocess.run(["git", "-C", REPO, "merge-base", "--is-ancestor", principal, commit], capture_output=True).returncode == 0
url = git("remote", "get-url", "origin").decode().strip()
quando = git("show", "-s", "--format=%cI", commit).decode().strip()
print("repositorio: %s\n   cabeca mais nova %s (%s) | a cabeca do outro ramo %s e' ancestral: %s | o principal %s e' ancestral: %s" % (
    url, commit, quando, base[:12], anc, principal[:12], anc_main))

tree = {}
for ent in git("ls-tree", "-r", "-z", commit, "--", PREFIX).split(b"\0"):
    if not ent:
        continue
    meta, path = ent.split(b"\t", 1)
    modo, tipo, oid = meta.decode().split()
    if tipo == "blob":
        tree[path.decode("utf-8")[len(PREFIX):]] = oid
assert tree, "the kernel tree of the branch is empty: wrong prefix?"

# ---- the sealed kernel of Nos: every source file, by relative path
kern_files = {}
for dp, ds, fs in os.walk(K):
    ds[:] = [d for d in ds if d not in (".lake", ".git")]
    for f in fs:
        rel = os.path.relpath(os.path.join(dp, f), K).replace(os.sep, "/")
        kern_files[rel] = os.path.join(dp, f)
kern_mods = set(r[:-5].replace("/", ".") for r in kern_files if r.endswith(".lean"))

iguais, iguais_fim_de_linha, diferentes, novos, so_no_nos = 0, [], [], [], []
for rel, oid in sorted(tree.items()):
    p = kern_files.get(rel)
    if p is None:
        novos.append(rel)
        continue
    b = open(p, "rb").read()
    if blob_id(b) == oid:
        iguais += 1
    elif blob_id(b.replace(b"\r\n", b"\n")) == oid or blob_id(b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")) == oid:
        iguais_fim_de_linha.append(rel)
    else:
        diferentes.append(rel)
so_no_nos = sorted(r for r in kern_files if r not in tree and r.endswith(".lean"))
diferentes = [x for x in diferentes if x != "TGLExt.lean"]            # the root is checked apart, below
portas = sorted(r for r in novos if r.rsplit("/", 1)[-1] in ("PORTA.md", "PORTA.json"))   # the doors of the public mirror: not kernel
novos = [r for r in novos if r not in portas]
# the other branch's kernel tree must be inside the newest one (same paths, same blobs): the newest head carries everything
tree_base = {}
for ent in git("ls-tree", "-r", "-z", base, "--", PREFIX).split(b"\0"):
    if ent:
        meta, path = ent.split(b"\t", 1)
        if meta.decode().split()[1] == "blob":
            tree_base[path.decode("utf-8")[len(PREFIX):]] = meta.decode().split()[2]
fora_do_novo = sorted(r for r, o in tree_base.items() if tree.get(r) != o and r != "TGLExt.lean" and r.rsplit("/", 1)[-1] not in ("PORTA.md", "PORTA.json"))
so_no_novo = sorted(r for r in tree if r not in tree_base)
print("   a arvore do kernel do outro ramo (%d arquivos) esta' dentro da mais nova: %s | so' na mais nova: %d | portas do espelho (fora do kernel): %d" % (
    len(tree_base), not fora_do_novo, len(so_no_novo), len(portas)))
print("   .lean so' no Nos:", so_no_nos or "-")
print("arvore do kernel no ramo: %d arquivos | iguais ao kernel selado: %d | iguais a menos do fim de linha: %d | DIFERENTES: %s | novos: %d | .lean so' no Nos: %d" % (
    len(tree), iguais, len(iguais_fim_de_linha), diferentes or "-", len(novos), len(so_no_nos)))
novos_lean = sorted(r for r in novos if r.startswith("TGLExt/") and r.endswith(".lean"))
novos_outros = sorted(r for r in novos if r not in novos_lean)
print("   novos fora de TGLExt/*.lean:", novos_outros or "-")


def blobs(rels):
    out = {}
    data = git("cat-file", "--batch", inp=("\n".join(tree[r] for r in rels) + "\n").encode())
    i = 0
    for r in rels:
        j = data.index(b"\n", i)
        oid, tipo, size = data[i:j].decode().split()
        assert oid == tree[r] and tipo == "blob", (r, data[i:j])
        b = data[j + 1:j + 1 + int(size)]
        assert blob_id(b) == oid, ("blob id", r)
        out[r] = b
        i = j + 1 + int(size) + 1
    return out


BS = blobs(novos_lean + ["TGLExt.lean"])
nomes = [r[len("TGLExt/"):-5].replace("/", ".") for r in novos_lean]
rows = []
for rel, n in zip(novos_lean, nomes):
    b = BS[rel]
    t = b.decode("utf-8")
    code = strip(t)
    imps = IMPORT.findall(t)
    r = {"nome": n, "rel": rel, "bytes": len(b), "sha256": sha(b), "git_blob": tree[rel], "crlf": t.count("\r\n"),
         "imports_novos": [i[7:] for i in imps if i.startswith("TGLExt.") and i[7:] in nomes], "imports_kernel": [i for i in imps if i in kern_mods],
         "imports_core": [i for i in imps if i.split(".")[0] in CORE_ROOTS],
         "teoremas": len(re.findall(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)?(?:theorem|lemma)\s", code)),
         "defs": len(re.findall(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(?:def|abbrev|structure|inductive|instance|class)\s", code)),
         "proibidos": [x for x in FORB if re.search(r"\b%s\b" % re.escape(x), code)],
         "nome_ja_no_kernel": ("TGLExt." + n) in kern_mods}
    r["imports_sem_fonte"] = [i for i in imps if i not in r["imports_kernel"] + r["imports_core"] and not (i.startswith("TGLExt.") and i[7:] in nomes)]
    rows.append(r)
por_nome = {r["nome"]: r for r in rows}

# ---- the root: the sealed root plus one import per new module
raiz_ramo = BS["TGLExt.lean"].decode("utf-8").replace("\r\n", "\n")
raiz_selo = open(os.path.join(K, "TGLExt.lean"), "rb").read().decode("utf-8").replace("\r\n", "\n")
resto = raiz_ramo[len(raiz_selo.rstrip("\n")):] if raiz_ramo.startswith(raiz_selo.rstrip("\n")) else None
linhas_resto = [x for x in (resto or "").split("\n") if x.strip()]
raiz_ok = resto is not None and sorted(linhas_resto) == sorted("import TGLExt." + n for n in nomes)
print("raiz do ramo = raiz selada + %d imports, um por modulo novo: %s" % (len(linhas_resto), raiz_ok))
print("modulos novos: %d | %d B | teoremas %d | defs %d | com CRLF %d" % (
    len(rows), sum(r["bytes"] for r in rows), sum(r["teoremas"] for r in rows), sum(r["defs"] for r in rows), sum(1 for r in rows if r["crlf"])))
print("   termo proibido no codigo:", [(r["nome"], r["proibidos"]) for r in rows if r["proibidos"]] or "-")
print("   nome ja' no kernel selado:", [r["nome"] for r in rows if r["nome_ja_no_kernel"]] or "-")
print("   imports sem fonte:", sorted((r["nome"], i) for r in rows for i in r["imports_sem_fonte"]) or "-")

ordem, feito, pend = [], set(), dict(por_nome)
while pend:
    prontos = sorted(n for n, r in pend.items() if all(i in feito for i in r["imports_novos"]))
    assert prontos, ("cycle among the new modules", list(pend)[:8])
    for n in prontos:
        ordem.append(n); feito.add(n); del pend[n]
bloqueios = ([("arquivo do kernel selado mudado no ramo", x) for x in diferentes] + [("novo fora de TGLExt", x) for x in novos_outros]
             + ([] if raiz_ok else [("a raiz nao e' a selada mais os imports novos", "TGLExt.lean")])
             + [("arquivo do kernel do outro ramo que a cabeca mais nova nao tem igual", x) for x in fora_do_novo]
             + [("termo proibido", r["nome"]) for r in rows if r["proibidos"]] + [("nome ja' no kernel", r["nome"]) for r in rows if r["nome_ja_no_kernel"]]
             + [("import sem fonte", r["nome"]) for r in rows if r["imports_sem_fonte"]])
print("bloqueios:", bloqueios or "nenhum")
if "--congelar" not in sys.argv:
    print("(medida apenas; nada foi copiado)")
    raise SystemExit(0)
if bloqueios:
    print("NAO CONGELO")
    raise SystemExit(4)
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
DST = os.path.join(HERE, "congelado_ramo_" + STAMP)
os.makedirs(os.path.join(DST, "TGLExt"))
for n in ordem:
    r = por_nome[n]
    p = os.path.join(DST, *r["rel"].split("/"))
    with open(p, "wb") as f:
        f.write(BS[r["rel"]])
    assert sha(open(p, "rb").read()) == r["sha256"]
with open(os.path.join(DST, "TGLExt.lean"), "wb") as f:
    f.write(BS["TGLExt.lean"])
man = {"contrato": "MANIFESTO_RAMO_v417_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "pasta": DST,
       "repositorio": url, "commit": commit, "data_do_commit": quando, "ramo": RAMO_NOVO, "outro_ramo": RAMO_BASE, "cabeca_do_outro_ramo": base,
       "a_outra_cabeca_e_ancestral": anc, "a_arvore_do_kernel_do_outro_ramo_esta_dentro_da_mais_nova": not fora_do_novo,
       "so_na_cabeca_mais_nova": so_no_novo, "principal": principal, "raiz_no_repositorio": PREFIX,
       "arvore_do_kernel_no_ramo": {"arquivos": len(tree), "iguais_ao_kernel_selado": iguais, "iguais_a_menos_do_fim_de_linha": iguais_fim_de_linha,
                                    "diferentes": diferentes, "novos": novos, "lean_so_no_nos": so_no_nos},
       "raiz": {"sha256": sha(BS["TGLExt.lean"]), "git_blob": tree["TGLExt.lean"], "selada_mais_os_imports_novos": raiz_ok},
       "na_ordem_de_dependencia": ordem,
       "arquivos": [{k: por_nome[n][k] for k in ("nome", "rel", "bytes", "sha256", "git_blob", "teoremas", "defs", "imports_novos", "imports_kernel", "imports_core")} for n in ordem],
       "bytes": sum(r["bytes"] for r in rows), "teoremas": sum(r["teoremas"] for r in rows),
       "como_foi_lido": "os bytes de cada arquivo vieram dos objetos do commit (git cat-file), com o id do blob conferido"}
bts = (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
mp = os.path.join(HERE, "MANIFESTO_RAMO_v417.json")
if os.path.isfile(mp):
    with open("%s.bak_%s" % (mp, STAMP), "wb") as f:
        f.write(open(mp, "rb").read())
with open(mp + ".tmp", "wb") as f:
    f.write(bts)
assert os.path.getsize(mp + ".tmp") == len(bts)
os.replace(mp + ".tmp", mp)
print("congelado em %s: %d modulos (%d B, %d teoremas) | manifesto sha16 %s" % (DST, len(ordem), man["bytes"], man["teoremas"], sha(bts)[:16]))

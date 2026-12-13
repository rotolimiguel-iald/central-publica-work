# -*- coding: utf-8 -*-
"""medir_modulos_do_pr_v417.py -- (READ-ONLY) the new kernel modules of the newest head of the public repository's v417 branches (extracted
to C:\\t\\v417_pr\\kernel_novos by git show), measured for the assembly: imports by class (the sealed kernel of Nos, the other new
modules, the executor's folder goal_p_np, the public library, Mathlib/core, missing), theorems and definitions, the tokens the program
forbids in kernel code (the program's own stripper), name collisions (with the sealed kernel, with the executor's modules, with the
modules frozen on 01/12), words of process in comments (the gate of the house), and the root's new imports. Also the state of the
executor's folder today against the freeze of 01/12. Writes MODULOS_DO_PR_v417.json. Nothing is executed.
usage: python -I -B -X utf8 medir_modulos_do_pr_v417.py"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(HERE)
NOVOS = r"C:\t\v417_pr\kernel_novos"
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
FORB = ["sorry", "admit", "axiom", "native_decide", "unsafe"]
HIST = re.compile(r"\bKimi\b|\boperador\b|ger[eê]ncia|Codex|Claude|oficina|NOTA D[OA]|PROVIS[OÓ]RI|\bsess[aã]o\b|cust[oó]dia|revisor|ORDEM|\bOrdem\d|"
                  r"\bv4\d\d\b|c[oó]pia de trabalho|pinad|pinned|checkpoint|\bhandler\b|baseline|\brecibo|\breceipt|\bbancada\b|\bbench\b|\bgoal\b|"
                  r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\b20\d\d-\d\d-\d\d\b|como enviado|reparo|ajustad", re.I)
sha = lambda b: hashlib.sha256(b).hexdigest()


def partes(src):
    """(code, comments) by the program's stripper rules: block comments nest, line comments, strings out."""
    code, com, i, n = [], [], 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            j, depth = i + 2, 1
            while j < n and depth > 0:
                if src.startswith("/-", j):
                    depth += 1; j += 2
                elif src.startswith("-/", j):
                    depth -= 1; j += 2
                else:
                    j += 1
            com.append(src[i:j]); i = j; continue
        if src.startswith("--", i):
            j = src.find("\n", i)
            j = n if j < 0 else j
            com.append(src[i:j]); i = j; continue
        if src[i] == '"':
            i += 1
            while i < n and src[i] != '"':
                i += 2 if src[i] == "\\" else 1
            i += 1
            continue
        code.append(src[i]); i += 1
    return "".join(code), com


kern = set()
for dp, ds, fs in os.walk(K):
    if ".lake" in dp.split(os.sep):
        continue
    for f in fs:
        if f.endswith(".lean"):
            kern.add(os.path.relpath(os.path.join(dp, f), K).replace(os.sep, "/")[:-5].replace("/", "."))
exe = sorted(f[:-5] for f in os.listdir(G) if re.fullmatch(r"[A-Z][A-Za-z0-9_]*\.lean", f)) if os.path.isdir(G) else []
man = json.load(open(os.path.join(V, "MANIFESTO_FONTES_v417.json"), encoding="utf-8"))
frz = {a["nome"]: a["sha256"] for a in man["executor"]["arquivos"]}
mods = sorted(f[:-5] for f in os.listdir(os.path.join(NOVOS, "TGLExt")) if f.endswith(".lean"))
rows = []
for m in mods:
    b = open(os.path.join(NOVOS, "TGLExt", m + ".lean"), "rb").read()
    t = b.decode("utf-8")
    code, com = partes(t)
    imps = re.findall(r"(?m)^import\s+(\S+)\s*$", t)
    r = {"modulo": m, "bytes": len(b), "sha256": sha(b), "crlf": t.count("\r\n"),
         "imports_kernel": [i for i in imps if i in kern], "imports_novos": [i[7:] for i in imps if i.startswith("TGLExt.") and i[7:] in mods],
         "imports_core": [i for i in imps if i.split(".")[0] in ("Mathlib", "Init", "Std", "Lean", "Batteries", "Aesop", "Qq")],
         "teoremas": len(re.findall(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)?(?:theorem|lemma)\s", code)),
         "defs": len(re.findall(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(?:def|abbrev|structure|inductive|instance|class)\s", code)),
         "proibidos": [x for x in FORB if re.search(r"\b%s\b" % x, code)], "comandos": sorted(set(re.findall(r"(?m)^\s*(#[a-z_]+)", code))),
         "namespaces": sorted(set(x.split(".")[0] + ("." + x.split(".")[1] if "." in x else "") for x in re.findall(r"(?m)^namespace\s+(\S+)", code)))[:4],
         "ja_no_kernel": ("TGLExt." + m) in kern, "nome_do_executor": m in exe or m in frz,
         "processo_nos_comentarios": sorted(set(w.group(0).lower() for c in com for w in HIST.finditer(c)))}
    r["imports_sem_fonte"] = [i for i in imps if i not in r["imports_kernel"] and i not in r["imports_core"] and not (i.startswith("TGLExt.") and i[7:] in mods)]
    rows.append(r)
raiz = open(os.path.join(NOVOS, "TGLExt.lean"), "rb").read().decode("utf-8")
raiz0 = open(os.path.join(K, "TGLExt.lean"), "rb").read().decode("utf-8")
imp_novos = [x for x in re.findall(r"(?m)^import\s+TGLExt\.(\S+)", raiz) if ("TGLExt." + x) not in kern]
print("modulos novos na cabeca mais nova: %d | %d B | teoremas %d | defs %d" % (len(rows), sum(r["bytes"] for r in rows), sum(r["teoremas"] for r in rows), sum(r["defs"] for r in rows)))
print("   a raiz importa %d modulos novos; a raiz selada e' prefixo da nova: %s; modulos novos fora da raiz: %s" % (
    len(imp_novos), raiz.replace("\r\n", "\n").startswith(raiz0.replace("\r\n", "\n").rstrip("\n")), sorted(set(mods) - set(imp_novos)) or "-"))
print("   com CRLF:", sum(1 for r in rows if r["crlf"]), "| imports sem fonte:", sorted((r["modulo"], i) for r in rows for i in r["imports_sem_fonte"]) or "-")
print("   termo proibido no codigo:", [(r["modulo"], r["proibidos"]) for r in rows if r["proibidos"]] or "-")
print("   comandos que imprimem:", sorted(set(c for r in rows for c in r["comandos"])) or "-", "em", sum(1 for r in rows if r["comandos"]), "modulos")
print("   nome ja' no kernel selado:", [r["modulo"] for r in rows if r["ja_no_kernel"]] or "-", "| nome igual a modulo do executor:", [r["modulo"] for r in rows if r["nome_do_executor"]] or "-")
pc = [r for r in rows if r["processo_nos_comentarios"]]
print("   com palavra de processo nos comentarios: %d de %d | palavras: %s" % (len(pc), len(rows), sorted(set(w for r in pc for w in r["processo_nos_comentarios"]))[:40]))
ns = sorted(set(n for r in rows for n in r["namespaces"]))
print("   namespaces (ate' dois niveis): %d | fora de TGLExt: %s" % (len(ns), [n for n in ns if not n.startswith("TGLExt")][:30]))
# the executor's folder today against the freeze of 01/12
hoje = {}
for n in exe:
    hoje[n] = sha(open(os.path.join(G, n + ".lean"), "rb").read())
novos_exe = sorted(set(hoje) - set(frz)); mudou_exe = sorted(n for n in set(hoje) & set(frz) if hoje[n] != frz[n]); saiu_exe = sorted(set(frz) - set(hoje))
ult = max((os.path.getmtime(os.path.join(G, n + ".lean")) for n in exe), default=0)
print("pasta do executor hoje: %d modulos (congelados em 01/12: %d) | novos %d | mudaram %d | sairam %d | o mais novo: %s" % (
    len(exe), len(frz), len(novos_exe), len(mudou_exe), len(saiu_exe), datetime.datetime.fromtimestamp(ult).strftime("%d/%m/%Y %H:%M") if ult else "-"))
print("   novos:", novos_exe[:40], "| mudaram:", mudou_exe[:20])
json.dump({"quando": datetime.datetime.now().isoformat(timespec="seconds"), "modulos": rows, "raiz_importa_novos": imp_novos,
           "executor_hoje": {"n": len(exe), "novos": novos_exe, "mudaram": mudou_exe, "sairam": saiu_exe}},
          open(os.path.join(HERE, "MODULOS_DO_PR_v417.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

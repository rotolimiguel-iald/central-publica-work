# -*- coding: utf-8 -*-
"""conferir_nada_se_perdeu_v417.py -- every theorem of the frozen sources of the v417 is in the candidate kernel.

House modules (PEDRAS_v417.json, «pedras»): the theorem and lemma names are read from the FROZEN source of the executor's folder
(comments stripped), with the namespaces open where each is declared (the namespace root the assembly renames is read with its kernel
name); each must be a declaration of the sandbox audit the candidate was generated from, with axioms only in the trio, must have a flag
in FLAGS_v417.json and must be a flag of the candidate um.py. A private theorem must be in the audit, in the trio (it has no flag).
Third-party files («terceiros»): the theorem and lemma names of the ORIGINAL file (the frozen bytes of the commit) must each be the last
component of a declaration the audit attributes to that file's module, within the trio; they must have NO flag.
Writes NADA_SE_PERDEU_v417.json. Exit 0 only if nothing is missing.
usage: python -I -B -X utf8 conferir_nada_se_perdeu_v417.py"""
import ast
import hashlib
import importlib.util
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
TRIO = {"propext", "Classical.choice", "Quot.sound"}
js = lambda p: json.load(open(p, encoding="utf-8"))
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
spec = importlib.util.spec_from_file_location("montar", os.path.join(HERE, "montar_fontes_v417.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)          # the functions only: its main part runs under __main__
can = js(os.path.join(HERE, "CANDIDATO_v417.json"))
ped = js(os.path.join(HERE, "PEDRAS_v417.json"))
assert sha(rd(os.path.join(HERE, "PEDRAS_v417.json"))) == can["pedras_v417_sha256"], "PEDRAS_v417.json is not the one the candidate was generated from"
aud = js(os.path.join(HERE, "kernel", can["recibos_do_sandbox"]["audit"]))
log = rd(aud["log"])
assert sha(log) == aud["log_sha256"]
log = log.decode("utf-8", "replace")
ax = {}
for name, a in re.findall(r"(?m)^'(.+?)' depends on axioms: \[([^\]]*)\]\r?$", log):
    ax[name] = {x.strip() for x in a.split(",") if x.strip()}
for name in re.findall(r"(?m)^'(.+?)' does not depend on any axioms\r?$", log):
    ax[name] = set()
fonte = dict(re.findall(r"(?m)^TGL_DECL_SOURCE\t(\S+)\t(\S+)\r?$", log))
flags = {r[1] for r in js(os.path.join(HERE, "kernel", "FLAGS_v417.json"))["flags"]}
cand = rd(can["candidato"])
assert sha(cand) == can["sha256"]
tree = ast.parse(cand.decode("utf-8").replace("\r\n", "\n"))
F1 = set(ast.literal_eval(next(n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "_LEAN_THEOREM_FLAGS").value).values())
RX = re.compile(r"^[ \t]*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec)\s+)*(theorem|lemma)\s+([^\s:(\[{]+)")
RXP = re.compile(r"^[ \t]*(?:@\[[^\]]*\]\s*)*private\s+(?:(?:protected|noncomputable|nonrec)\s+)*(?:theorem|lemma)\s+([^\s:(\[{]+)")


def teoremas(src, renomear=None):
    """[(full name, short name, private)] of the theorems of a source, by the namespaces open where each is declared."""
    pilha, out = [], []
    for ln in src.split("\n"):
        mm = re.match(r"^(namespace|section|end)\b[ \t]*(\S*)", ln)
        if mm:
            if mm.group(1) == "namespace":
                ns = mm.group(2)
                if renomear and (ns == renomear[0] or ns.startswith(renomear[0] + ".")):
                    ns = renomear[1] + ns[len(renomear[0]):]
                pilha.append(("ns", ns))
            elif mm.group(1) == "section":
                pilha.append(("sec", mm.group(2)))
            elif pilha:
                pilha.pop()
            continue
        mt = RX.match(ln)
        if mt:
            n = mt.group(2)
            if n.startswith("_root_."):
                full = n[len("_root_."):]
            else:
                full = ".".join([x for k, x in pilha if k == "ns" and x] + [n])
            out.append((full, n, bool(RXP.match(ln))))
    return out


rows, falta = [], []
for p in ped["pedras"]:
    b = rd(p["fonte_oficina"])
    assert sha(b) == p["sha256_oficina"]
    ts = teoremas(M.strip(b.decode("utf-8")), (M.NS_VELHO, M.NS_NOVO))
    r = {"modulo": p["modulo"], "teoremas_na_fonte_congelada": len(ts), "privados": sum(1 for t in ts if t[2]), "no_audit_no_trio": 0,
         "com_bandeira": 0, "bandeira_no_candidato": 0}
    for full, n, priv in ts:
        if priv:
            alvo = [k for k in ax if k.startswith("_private.") and k.endswith("." + n) and fonte.get(k) == "TGLExt." + p["modulo"]]
            ok = bool(alvo) and all(ax[k] <= TRIO for k in alvo)
            r["no_audit_no_trio"] += ok
            if not ok:
                falta.append([full, "privado: nao esta' no audit ou fora do trio"])
            continue
        if full in ax and ax[full] <= TRIO and fonte.get(full) == "TGLExt." + p["modulo"]:
            r["no_audit_no_trio"] += 1
        else:
            falta.append([full, "nao esta' no audit" if full not in ax else ("fonte %s" % fonte.get(full) if fonte.get(full) != "TGLExt." + p["modulo"]
                                                                              else "fora do trio: %s" % sorted(ax[full] - TRIO))])
        if full in flags:
            r["com_bandeira"] += 1
        else:
            falta.append([full, "sem bandeira em FLAGS_v417.json"])
        if full in F1:
            r["bandeira_no_candidato"] += 1
        else:
            falta.append([full, "a bandeira nao esta' no um.py candidato"])
    rows.append(r)
# third-party files: by (module, last component of the name)
por_mod = {}
for n, m in fonte.items():
    por_mod.setdefault(m, set()).add(n.split(".")[-1])
    por_mod.setdefault(("full", m), set()).add(n)
t3 = {"arquivos": 0, "teoremas_no_original": 0, "no_audit_no_trio": 0, "com_bandeira": 0, "declaracoes_no_audit": 0, "fora_do_trio": 0}
for t in ped["terceiros"]:
    ob = rd(os.path.join(M.FRZ, "biblioteca", *t["original"][len(ped["biblioteca"]["raiz_no_repositorio"]):].split("/")))
    assert sha(ob) == t["sha256_original"]
    ts = teoremas(M.strip(ob.decode("utf-8")))
    curtos = por_mod.get(t["modulo"], set())
    decl = por_mod.get(("full", t["modulo"]), set())
    t3["arquivos"] += 1
    t3["teoremas_no_original"] += len(ts)
    t3["declaracoes_no_audit"] += len(decl)
    t3["fora_do_trio"] += sum(1 for n in decl if n not in ax or not ax[n] <= TRIO)
    t3["com_bandeira"] += sum(1 for n in decl if n in flags or n in F1)
    for full, n, priv in ts:
        if n.split(".")[-1] in curtos:
            t3["no_audit_no_trio"] += 1
        else:
            falta.append([t["modulo"] + " :: " + full, "teorema do arquivo de terceiros que o audit nao atribui a esse modulo"])
tot = {k: sum(r[k] for r in rows) for k in ("teoremas_na_fonte_congelada", "privados", "no_audit_no_trio", "com_bandeira", "bandeira_no_candidato")}
ok = (not falta and tot["no_audit_no_trio"] == tot["teoremas_na_fonte_congelada"] and t3["no_audit_no_trio"] == t3["teoremas_no_original"]
      and t3["fora_do_trio"] == 0 and t3["com_bandeira"] == 0 and t3["declaracoes_no_audit"] == can["novas_de_terceiros"])
rec = {"candidato_sha256": can["sha256"], "audit": os.path.basename(aud["log"]), "audit_sha256": aud["log_sha256"], "por_pedra": rows, "total": tot,
       "terceiros": t3, "falta": falta[:400], "n_falta": len(falta), "nada_se_perdeu": ok}
out = os.path.join(HERE, "NADA_SE_PERDEU_v417.json")
b = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
open(out + ".tmp", "wb").write(b)
os.replace(out + ".tmp", out)
print("CASA", tot)
print("TERCEIROS", t3)
print("falta (%d):" % len(falta), falta[:8])
print("NADA_SE_PERDEU" if ok else "FALTA", out)
sys.exit(0 if ok else 1)

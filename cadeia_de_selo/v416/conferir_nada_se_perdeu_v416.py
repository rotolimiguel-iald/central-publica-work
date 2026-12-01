# -*- coding: utf-8 -*-
"""conferir_nada_se_perdeu_v416.py -- every theorem of the frozen workshop sources of the v416 is in the candidate kernel.
For each stone of PEDRAS_v416.json: the theorem and lemma names are read from the FROZEN workshop source (comments stripped); each
must be a declaration of the sandbox audit of the candidate (kernel\\audit_v416_<stamp>.log, the pass the candidate was generated
from), with axioms only in the trio, must have a flag in FLAGS_v416.json and must be a flag of the candidate um.py. Also: the
theorems of the workshop file that did not enter as a file (ACompletudeDaTensaoMinima) are declarations of the sealed kernel.
Writes NADA_SE_PERDEU_v416.json. Exit 0 only if nothing is missing.
usage: python -X utf8 -B conferir_nada_se_perdeu_v416.py"""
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
spec = importlib.util.spec_from_file_location("montar", os.path.join(HERE, "montar_pedras_v416.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)          # the functions only: its main part runs under __main__
can = js(os.path.join(HERE, "CANDIDATO_v416.json"))
ped = js(os.path.join(HERE, "PEDRAS_v416.json"))
aud = js(os.path.join(HERE, "kernel", can["recibos_do_sandbox"]["audit"]))
log = open(aud["log"], "rb").read()
assert sha(log) == aud["log_sha256"]
log = log.decode("utf-8", "replace")
ax = {}
for name, a in re.findall(r"'([^'\n]+(?:'[^ \n]*)?)' depends on axioms: \[([^\]]*)\]", log):
    ax[name] = {x.strip() for x in a.split(",") if x.strip()}
for name in re.findall(r"'([^'\n]+(?:'[^ \n]*)?)' does not depend on any axioms", log):
    ax[name] = set()
flags = {r[1] for r in js(os.path.join(HERE, "kernel", "FLAGS_v416.json"))["flags"]}
cand = open(can["candidato"], "rb").read()
assert sha(cand) == can["sha256"]
T = cand.decode("utf-8").replace("\r\n", "\n")
tree = ast.parse(T)
F1 = set(ast.literal_eval(next(n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "_LEAN_THEOREM_FLAGS").value).values())
RX = re.compile(r"(?m)^[ \t]*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec)\s+)*(theorem|lemma)\s+([^\s:(\[{]+)")
NS = re.compile(r"(?m)^(namespace|end)\s+(\S+)")
rows, falta = [], []
for p in ped["pedras"]:
    src = M.strip(open(p["fonte_oficina"], "rb").read().decode("utf-8"))
    assert sha(open(p["fonte_oficina"], "rb").read()) == p["sha256_oficina"]
    # the full name of each theorem: the namespaces open where it is declared (a module may declare in a namespace that is not its own
    # name); the three namespaces the assembly renames are read with their kernel name
    ren = dict([M.NS_RENOMEAR[p["modulo"]]]) if p["modulo"] in getattr(M, "NS_RENOMEAR", {}) else {}
    pilha, cheio = [], {}
    for ln in src.split("\n"):
        mm = re.match(r"^(namespace|section|end)\b\s*(\S*)", ln)
        if mm:
            if mm.group(1) == "namespace":
                pilha.append(("ns", ren.get(mm.group(2), mm.group(2))))
            elif mm.group(1) == "section":
                pilha.append(("sec", mm.group(2)))
            elif pilha:
                pilha.pop()
            continue
        mt = RX.match(ln)
        if mt:
            cheio.setdefault(mt.group(2), ".".join(x for k, x in pilha if k == "ns" and x))
    nomes = [n for _, n in RX.findall(src)]
    assert set(nomes) == set(cheio), (p["modulo"], sorted(set(nomes) ^ set(cheio))[:5])
    priv = set(n for m in re.finditer(r"(?m)^[ \t]*(?:@\[[^\]]*\]\s*)*private\s+(?:theorem|lemma)\s+([^\s:(\[{]+)", src) for n in [m.group(1)])
    r = {"modulo": p["modulo"], "teoremas_na_fonte_congelada": len(nomes), "privados": len(priv), "no_audit_no_trio": 0, "com_bandeira": 0, "bandeira_no_candidato": 0}
    for n in nomes:
        full = (cheio[n] + "." + n) if cheio[n] else n
        if n in priv:
            alvo = [k for k in ax if k.startswith("_private.") and k.endswith("." + n)]
            ok = bool(alvo) and all(ax[k] <= TRIO for k in alvo)
            r["no_audit_no_trio"] += ok
            if not ok:
                falta.append([full, "privado: nao esta' no audit ou fora do trio"])
            continue
        if full in ax and ax[full] <= TRIO:
            r["no_audit_no_trio"] += 1
        else:
            falta.append([full, "nao esta' no audit" if full not in ax else "fora do trio: %s" % sorted(ax[full] - TRIO)])
        if full in flags:
            r["com_bandeira"] += 1
        else:
            falta.append([full, "sem bandeira em FLAGS_v416.json"])
        if full in F1:
            r["bandeira_no_candidato"] += 1
        else:
            falta.append([full, "a bandeira nao esta' no um.py candidato"])
    rows.append(r)
# the workshop file that did not enter as a file: its theorems are declarations of the kernel already
lev = js(os.path.join(HERE, "LEVANTAMENTO_v416.json"))
fora = [d for d in lev["fora_do_kernel"] if d["arquivo"][:-5] not in lev["prontas"] and d["arquivo"][:-5] not in lev["pendentes"]]
ja = []
for d in fora:
    for n in d.get("nomes_dos_teoremas") or []:
        onde = sorted(k for k in ax if k.endswith("." + n) and not k.startswith("_private."))
        ja.append({"arquivo": d["arquivo"], "teorema": n, "no_kernel_como": onde[:3]})
        if not onde:
            falta.append([d["arquivo"] + ":" + n, "teorema de arquivo da bancada que nao entrou e nao esta' no kernel"])
tot = {k: sum(r[k] for r in rows) for k in ("teoremas_na_fonte_congelada", "privados", "no_audit_no_trio", "com_bandeira", "bandeira_no_candidato")}
rec = {"candidato_sha256": can["sha256"], "audit": os.path.basename(aud["log"]), "audit_sha256": aud["log_sha256"], "por_pedra": rows, "total": tot,
       "arquivos_da_bancada_que_nao_entraram_como_arquivo": ja, "pendentes_na_bancada_sem_prova": lev["pendentes"], "falta": falta,
       "nada_se_perdeu": not falta and tot["no_audit_no_trio"] == tot["teoremas_na_fonte_congelada"]}
out = os.path.join(HERE, "NADA_SE_PERDEU_v416.json")
b = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
open(out + ".tmp", "wb").write(b)
os.replace(out + ".tmp", out)
for r in rows:
    print("%-28s teoremas %3d | no audit, no trio %3d | com bandeira %3d | no candidato %3d" % (r["modulo"], r["teoremas_na_fonte_congelada"], r["no_audit_no_trio"],
                                                                                               r["com_bandeira"], r["bandeira_no_candidato"]))
print("TOTAL", tot, "| arquivo que nao entrou como arquivo:", [(x["teorema"], x["no_kernel_como"][:1]) for x in ja])
print("falta:", falta[:10])
print("NADA_SE_PERDEU" if rec["nada_se_perdeu"] else "FALTA", out)
sys.exit(0 if rec["nada_se_perdeu"] else 1)

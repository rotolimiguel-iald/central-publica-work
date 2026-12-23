# -*- coding: utf-8 -*-
"""extrair_modulos_v419.py -- (gerencia c1) the extract of the v419 house modules, for the writing of the page O_QUE_FICA_CLARO_v419: per module
(in the order of PEDRAS_PRS_v419.json) the name, the path, the size, the module docstring (/-! ... -/ blocks, in the clean kernel form of limpas\\),
the docstrings marked with a star (★), and the names of the theorems/lemmas and of the definitions, as declared (namespaces opened).
Writes o_que_fica_claro_v419\\_extrato.json (temp -> verify -> replace). Reads only.
usage: python -I -B -X utf8 extrair_modulos_v419.py"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, "PEDRAS_PRS_v419.json"), encoding="utf-8"))
DECL = re.compile(r"(?m)^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|scoped)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|class|instance|opaque)\s+([^\s:({\[]+)")
NS = re.compile(r"(?m)^\s*(namespace|end|section)\b[ \t]*(\S*)")
out = []
for p in P["pedras"]:
    src = open(os.path.join(HERE, "limpas", *p["rel"].split("/")), encoding="utf-8").read()
    assert hashlib.sha256(src.encode("utf-8")).hexdigest() == p["sha256_limpa"], p["modulo"]
    mod_docs = [m.group(1).strip() for m in re.finditer(r"/-!(.*?)-/", src, re.S)]
    star = [m.group(1).strip() for m in re.finditer(r"/--(\s*★.*?)-/", src, re.S)]
    # names with their namespace: walk the file in order
    stack, thms, defs = [], [], []
    events = sorted([(m.start(), "ns", m.group(1), m.group(2)) for m in NS.finditer(src)] +
                    [(m.start(), "decl", m.group(1), m.group(2)) for m in DECL.finditer(src)])
    for _, kind, a, b in events:
        if kind == "ns":
            if a == "namespace":
                stack.append(b)
            elif a == "section":
                stack.append(None)
            elif stack:
                stack.pop()
            continue
        pre = ".".join(x for x in stack if x)
        full = b.removeprefix("_root_.") if b.startswith("_root_.") else ((pre + "." + b) if pre else b)
        (thms if a in ("theorem", "lemma") else defs).append(full)
    out.append({"modulo": p["modulo"], "rel": p["rel"], "origem": p["origem"], "size": len(src.encode("utf-8")),
                "header": "\n\n".join(mod_docs)[:6000], "estrelas": [s[:1200] for s in star][:40], "thms": thms, "defs": defs})
d = os.path.join(HERE, "o_que_fica_claro_v419")
os.makedirs(d, exist_ok=True)
fp = os.path.join(d, "_extrato.json")
b = (json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
open(fp + ".tmp", "wb").write(b)
assert os.path.getsize(fp + ".tmp") == len(b)
os.replace(fp + ".tmp", fp)
print("modulos %d | teoremas %d | definicoes %d | sem cabecalho %d | %d B | sha16 %s" % (
    len(out), sum(len(x["thms"]) for x in out), sum(len(x["defs"]) for x in out), sum(1 for x in out if not x["header"]), len(b), hashlib.sha256(b).hexdigest()[:16]))

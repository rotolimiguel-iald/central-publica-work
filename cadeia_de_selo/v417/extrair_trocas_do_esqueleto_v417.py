# -*- coding: utf-8 -*-
"""extrair_trocas_do_esqueleto_v417.py -- what the branch's draft um.py changed in the text of the chapter of the old stones
(_esqueleto_chapter): the names of kernel terms added beside sentences that already were there. Read by script from the two sources
(the sealed v416 of Nos and the draft; nothing is executed): the changed blocks of lines become exact replacements (old block -> new
block), each old block occurring exactly once in the sealed function. Every name the new text adds inside \\texttt{...} must be a
declaration of the sealed kernel's axiom report (by its last component) or a key of the sealed core; a name that is neither is listed
and stops the tool. Writes ESQUELETO_TROCAS_v417.json.
usage: python -I -B -X utf8 extrair_trocas_do_esqueleto_v417.py"""
import ast
import difflib
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
STG = r"C:\t\v417_pr\um_staging.py"
sha = lambda b: hashlib.sha256(b).hexdigest()


def fonte(p, nome):
    t = open(p, "rb").read().decode("utf-8").replace("\r\n", "\n")
    tree = ast.parse(t)
    n = next(x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == nome)
    return t.split("\n")[n.lineno - 1:n.end_lineno]


A, B = fonte(os.path.join(NOS, "um.py"), "_esqueleto_chapter"), fonte(STG, "_esqueleto_chapter")
core = json.load(open(os.path.join(NOS, "um_absoluto.json"), encoding="utf-8"))["core"]
rep = core["kernel_formalization"]["axiom_report"]
ultimos = set(k.split(".")[-1] for k in rep)
chaves = set()


def anda(x):
    if isinstance(x, dict):
        for k, v in x.items():
            chaves.add(k); anda(v)
    elif isinstance(x, list):
        for v in x:
            anda(v)


anda({k: v for k, v in core.items() if k != "kernel_formalization"})
chaves |= set(core["kernel_formalization"])
anda(json.load(open(os.path.join(NOS, "um_absoluto_selo.json"), encoding="utf-8")))       # the fields of the seal are names of the program too
trocas, nomes_novos, fora = [], [], []
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    assert tag == "replace", (tag, A[i1:i2][:2], B[j1:j2][:2])       # the draft only rewrites lines; it neither drops nor adds a paragraph
    velho, novo = "\n".join(A[i1:i2]), "\n".join(B[j1:j2])
    assert "\n".join(A).count(velho) == 1, ("an old block is not unique", velho[:80])
    tt = lambda s: set(x.replace("\\_", "_").replace("\\allowbreak{}", "") for x in re.findall(r"\\texttt\{([^}]*)\}", s))
    for n in sorted(tt(novo) - tt(velho)):
        base = n.split("/")
        for b in base:
            b = b.strip()
            if b.startswith("_"):       # a suffix after a slash, as in name/_internal_fix: the family is named by its first member
                continue
            nomes_novos.append(b)
            if not (b in ultimos or b in chaves or any(k.split(".")[-1].startswith(b) for k in rep)):
                fora.append(b)
    trocas.append({"linha_na_funcao": i1 + 1, "velho": velho, "novo": novo})
print("blocos trocados: %d | linhas da funcao: %d -> %d | nomes acrescentados em \\texttt: %d | NAO ACHADOS no kernel selado nem no core: %s" % (
    len(trocas), len(A), len(B), len(nomes_novos), sorted(set(fora)) or "-"))
print("   nomes:", ", ".join(sorted(set(nomes_novos)))[:900])
hist = re.compile(r"operador|Kimi|Codex|oficina|bancada|\b\d{1,2}/\d{1,2}/\d{4}\b|candidat", re.I)
com_hist = [t["linha_na_funcao"] for t in trocas if hist.search(t["novo"]) and not hist.search(t["velho"])]
print("   blocos novos com palavra de processo que o velho nao tinha:", com_hist or "-")
if fora or com_hist:
    raise SystemExit("ha' nome sem termo ou palavra de processo: ESQUELETO_TROCAS_v417.json NAO foi escrito")
rec = {"contrato": "ESQUELETO_TROCAS_v417_R1", "rascunho_sha256": sha(open(STG, "rb").read()), "funcao": "_esqueleto_chapter",
       "nomes_acrescentados": sorted(set(nomes_novos)), "trocas": trocas}
b = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
p = os.path.join(HERE, "ESQUELETO_TROCAS_v417.json")
with open(p + ".tmp", "wb") as f:
    f.write(b)
os.replace(p + ".tmp", p)
print("ESQUELETO_TROCAS_v417.json: %d trocas | %d B | sha16 %s" % (len(trocas), len(b), sha(b)[:16]))

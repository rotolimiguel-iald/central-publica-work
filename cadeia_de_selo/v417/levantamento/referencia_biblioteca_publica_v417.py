# -*- coding: utf-8 -*-
"""referencia_biblioteca_publica_v417.py -- THE REFERENCE of the public library the executor's modules use (the author's order of 01/12/2026, by
bytes in work\\cunhagens_13out: a third-party library enters with its reference indexed; what is not admitted is hidden use).
For every module of the library in the transitive closure of what the executor's folder imports: the path in the repository, the sha256 of the
source the house has, the sha256 of the SAME path in the repository's own git at the pinned commit (git show), and whether they are identical;
the modules of the house that import each one; the repository, the commit, its date, and whether the tree carries a license file.
Reads only; files of the downloaded library are read as text and through git, never executed. Writes REFERENCIA_BIBLIOTECA_PUBLICA_v417.json
beside this script (temp -> replace). usage: python -I -B -X utf8 referencia_biblioteca_publica_v417.py"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
R = r"C:\IALD\Artigo\.iald_session\goal_p_np_deps\clrs_reference"
RAIZ = "CLRSLean"
imp = re.compile(r"^import\s+(\S+)", re.M)
h = lambda b: hashlib.sha256(b).hexdigest()


def git(*a, binario=False):
    y = subprocess.run(["git", "-C", R] + list(a), capture_output=True, timeout=300)
    assert y.returncode == 0, (a, y.stderr.decode("utf-8", "replace")[:300])
    return y.stdout if binario else y.stdout.decode("utf-8", "replace")


commit = git("log", "-1", "--format=%H").strip()
data = git("log", "-1", "--format=%ad", "--date=short").strip()
remoto = re.findall(r"url\s*=\s*(\S+)", open(os.path.join(R, ".git", "config"), encoding="utf-8").read())
arvore = [x for x in git("ls-tree", "-r", "--name-only", "HEAD").split("\n") if x]
licenca = [x for x in arvore if re.search(r"(^|/)(licen[sc]e|copying|notice)", x, re.I)]
sujo = git("status", "--short").strip()
quem = {}
for p in sorted(glob.glob(os.path.join(G, "*.lean"))):
    for m in imp.findall(open(p, encoding="utf-8", errors="replace").read()):
        if m.split(".")[0] == RAIZ:
            quem.setdefault(m, []).append(os.path.basename(p)[:-5])
caminho = lambda m: "src/" + m.replace(".", "/") + ".lean"
fecho, fila, de_fora = {}, list(quem), {}
while fila:
    m = fila.pop()
    if m in fecho:
        continue
    rel = caminho(m)
    assert rel in arvore, ("module of the library not in the repository tree at the pinned commit", m)
    blob = git("show", "HEAD:" + rel, binario=True)
    disco = open(os.path.join(R, *rel.split("/")), "rb").read()
    t = blob.decode("utf-8", "replace")
    fecho[m] = {"caminho_no_repositorio": rel, "sha256_no_commit": h(blob), "sha256_no_disco": h(disco), "bytes": len(blob),
                "identico_ao_commit": h(blob) == h(disco) or blob.replace(b"\r\n", b"\n") == disco.replace(b"\r\n", b"\n"),
                "teoremas": len(re.findall(r"^\s*(?:theorem|lemma)\s", t, re.M)), "tem_sorry": bool(re.search(r"\bsorry\b", t)),
                "tem_axiom": bool(re.search(r"^\s*axiom\s", t, re.M)), "importado_direto_por": sorted(quem.get(m, []))}
    for x in imp.findall(t):
        if x.split(".")[0] == RAIZ:
            fila.append(x)
        else:
            de_fora[x.split(".")[0]] = de_fora.get(x.split(".")[0], 0) + 1
rec = sorted(glob.glob(os.path.join(G, "verificacao_*.json")), key=os.path.getmtime)
pd = (json.load(open(rec[-1], encoding="utf-8")).get("public_dependency") or {}) if rec else {}
pm = pd.get("modules") or {}
ex = next(iter(pm.items())) if isinstance(pm, dict) and pm else None
out = {"contrato": "REFERENCIA_BIBLIOTECA_PUBLICA_v417_R1", "quando": time.strftime("%Y-%m-%d %H:%M:%S"),
       "biblioteca": {"nome": "CLRS-Lean", "repositorio": remoto[0] if remoto else None, "commit": commit, "data_do_commit": data, "arquivos_no_commit": len(arvore),
                      "arquivo_de_licenca_na_arvore": licenca or "NENHUM", "clone_local_sem_alteracao": not sujo},
       "uso": {"modulos_da_casa_que_importam_direto": sorted({x for v in quem.values() for x in v}), "modulos_da_biblioteca_no_fecho": len(fecho),
               "bytes_de_fonte": sum(v["bytes"] for v in fecho.values()), "teoremas_da_biblioteca_no_fecho": sum(v["teoremas"] for v in fecho.values()),
               "todos_identicos_ao_commit": all(v["identico_ao_commit"] for v in fecho.values()), "com_sorry": sorted(m for m, v in fecho.items() if v["tem_sorry"]),
               "com_axiom": sorted(m for m, v in fecho.items() if v["tem_axiom"]), "o_fecho_importa_de_fora": de_fora},
       "recibo_do_executor": {"arquivo": os.path.basename(rec[-1]) if rec else None, "commit": pd.get("commit"), "count": pd.get("count"),
                              "source_toolchain": pd.get("source_toolchain"), "mesmo_commit": pd.get("commit") == commit,
                              "mesmos_modulos": (sorted(pm) == sorted(fecho)) if isinstance(pm, dict) else None},
       "modulos": dict(sorted(fecho.items())),
       "regra": "biblioteca de terceiros entra com a referencia indexada (ordem do autor de 01/12/2026, por bytes); os teoremas dela sao dela: conferidos, nao contados como da casa"}
p = os.path.join(HERE, "REFERENCIA_BIBLIOTECA_PUBLICA_v417.json")
b = json.dumps(out, ensure_ascii=False, indent=1).encode("utf-8")
open(p + ".tmp", "wb").write(b)
assert os.path.getsize(p + ".tmp") == len(b)
os.replace(p + ".tmp", p)
print(json.dumps({"biblioteca": out["biblioteca"], "uso": {k: v for k, v in out["uso"].items() if k != "modulos_da_casa_que_importam_direto"},
                  "recibo_do_executor": out["recibo_do_executor"]}, ensure_ascii=False, indent=1))
print("exemplo de entrada do recibo do executor:", json.dumps(ex, ensure_ascii=False)[:300] if ex else None)
print("gravado:", p, len(b), "B | sha16", h(b)[:16])

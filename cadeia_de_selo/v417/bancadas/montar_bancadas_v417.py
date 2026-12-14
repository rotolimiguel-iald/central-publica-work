# -*- coding: utf-8 -*-
"""montar_bancadas_v417.py -- the digest of the bench numbers the article cites: BANCADAS_v417.json.

The map MAPA_DOS_NUMEROS_v417.json (id -> result file and path) was written by a delegated reader and is only a DECLARED pointer. Here each
pointer is checked: the result file is read by bytes from the folder extracted from the commit's objects, its git blob id must be the one
of the commit's tree (pr_github\\ARVORE_pr3.json), the path is walked, and the value found is the one that enters the digest (when it
differs from the value the map says it found, the entry is refused and listed). Only entries with a direct path enter; a number that is
a count or a derivation over many rows does not. Nothing of the folder is executed.
usage: python -I -B -X utf8 montar_bancadas_v417.py [--ver]"""
import hashlib
import json
import math
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(HERE)
PRE = r"C:\t\v417_pr\pre\Um (absoluto) — Grande Atrator\pre_producao_v417"
RAIZ = "Um (absoluto) — Grande Atrator/pre_producao_v417/"
sha = lambda b: hashlib.sha256(b).hexdigest()
blob = lambda b: hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
MAN = json.load(open(os.path.join(V, "MANIFESTO_RAMO_v417.json"), encoding="utf-8"))
ARV = json.load(open(os.path.join(V, "pr_github", "ARVORE_pr3.json"), encoding="utf-8"))
assert ARV.get("truncated") is False and ARV.get("sha"), "the saved tree is not whole"
TREE = {e["path"]: e["sha"] for e in ARV["tree"] if e["type"] == "blob"}
M = json.load(open(os.path.join(HERE, "MAPA_DOS_NUMEROS_v417.json"), encoding="utf-8"))


def igual(a, b):
    if isinstance(a, float) or isinstance(b, float):
        return isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool) and math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)
    return a == b


arqs, nums, recusados, fora = {}, {}, [], 0
cache = {}
# pointers added here, read by the same rule (the map gave the complement of these two as if it were a field of the file)
M = M + [{"id": "B23.soma_invariante", "arquivo": "J_imagem_invariancia_resultado.json", "caminho": ["resumo", "verdadeiras_com_soma_invariante"], "valor_achado": 11, "confere": True},
         {"id": "B23.max_invariante", "arquivo": "J_imagem_invariancia_resultado.json", "caminho": ["resumo", "verdadeiras_com_max_invariante"], "valor_achado": 22, "confere": True}]
ROTULOS = ("h", "holes", "buracos", "n", "label", "nome", "pombos", "pigeons", "instancia", "ponto")
for e in M:
    cam = e.get("caminho")
    if not e.get("arquivo") or not isinstance(cam, list) or any(x == "*" for x in cam):
        fora += 1
        continue
    rel = e["arquivo"]
    if rel not in cache:
        b = open(os.path.join(PRE, *rel.split("/")), "rb").read()
        assert TREE.get(RAIZ + rel) == blob(b), ("the file is not the one of the commit's tree", rel)
        cache[rel] = (b, json.loads(b.decode("utf-8")))
        arqs[rel] = {"bytes": len(b), "sha256": sha(b), "git_blob": blob(b)}
    x, ok, linha = cache[rel][1], True, {}
    for k in cam:
        try:
            x = x[k]
        except (KeyError, IndexError, TypeError):
            ok = False
            break
        if isinstance(k, int) and isinstance(x, dict):      # the row of a list: what names it (holes, n, label), for the reader of the digest
            linha = {r: x[r] for r in ROTULOS if r in x and isinstance(x[r], (int, float, str))}
    if not ok or isinstance(x, (dict,)) or not igual(x, e.get("valor_achado")):
        recusados.append({"id": e["id"], "arquivo": rel, "caminho": cam, "o_mapa_diz": e.get("valor_achado"), "o_arquivo_tem": (x if ok and not isinstance(x, dict) else None)})
        continue
    nums[e["id"]] = {"arquivo": rel, "caminho": cam, "valor": x, "confere_com_o_afirmado": bool(e.get("confere"))}
    if linha:
        nums[e["id"]]["linha"] = linha
usados = sorted(set(v["arquivo"] for v in nums.values()))
rec = {"contrato": "BANCADAS_v417_R1", "repositorio": MAN["repositorio"], "commit": MAN["commit"], "pasta_no_repositorio": RAIZ.rstrip("/"),
       "estatuto": "[COMPUTED] medidas de bancada, lidas dos arquivos de resultado do commit; nao sao teoremas e nao foram recalculadas no rito",
       "arquivos": {r: arqs[r] for r in usados}, "numeros": dict(sorted(nums.items()))}
b = (json.dumps(rec, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8")
print("mapa: %d entradas | com caminho direto: %d | entram no resumo: %d | recusadas: %d | derivadas (fora): %d | arquivos: %d" % (
    len(M), len(M) - fora, len(nums), len(recusados), fora, len(usados)))
for r in recusados:
    print("   RECUSADA %s | %s %s | o mapa diz %r | o arquivo tem %r" % (r["id"], r["arquivo"], r["caminho"], r["o_mapa_diz"], r["o_arquivo_tem"]))
if "--ver" in sys.argv:
    for k, v in sorted(nums.items()):
        if v.get("linha") or "--tudo" in sys.argv:
            print("   %-36s %-22s linha %s" % (k, json.dumps(v["valor"], ensure_ascii=False)[:22], json.dumps(v.get("linha"), ensure_ascii=False)[:120]))
p = os.path.join(HERE, "BANCADAS_v417.json")
with open(p + ".tmp", "wb") as f:
    f.write(b)
os.replace(p + ".tmp", p)
print("BANCADAS_v417.json: %d numeros de %d arquivos | %d B | sha16 %s" % (len(nums), len(usados), len(b), sha(b)[:16]))

# -*- coding: utf-8 -*-
"""levantar_uniao_v418.py -- (gerencia c1) READ-ONLY survey of the union of new Lean modules frozen from the PRs, to size the work of the
kernel forms: the import graph; the closure of the modules NAMED by the handoff (every new file directly under TGLExt/, the six of
Gravity418 and Espelho418/EspelhamentoNoKernel of PR 6, the Tomita modules of PR 4 whose name the sealed kernel does not have); which
workshop sub-folders fall inside that closure; per module the count of theorems and of comment lines that the house gate of the v417
would refuse (words of the process). Writes LEVANTAMENTO_UNIAO.json in the snapshot folder.
usage: python -B -I -X utf8 levantar_uniao_v418.py"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
KER = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel")
cong = sorted(p for p in V.glob("congelado_prs_*") if (p / "MANIFESTO_PRS.json").is_file())[-1]
man = json.loads((cong / "MANIFESTO_PRS.json").read_text(encoding="utf-8"))
selados = {str(p.relative_to(KER).with_suffix("")).replace("\\", "/") for p in (KER / "TGLExt").rglob("*.lean")}
GATE = re.compile(
    r"\bKimi\b|\bGemini\b|\bCodex\b|\bClaude\b|ChatGPT|ger[eê]ncia|\boficina\b|NOTA D[OA]\b|PROVIS[OÓ]RI|\bsess[aã]o\b|cust[oó]dia|\brevisor|revis[aã]o de terceiro|"
    r"\bORDEM[- ]?\d|\bOrdem\d|\bv4\d\d\b|c[oó]pia de trabalho|working cop|pinad|pinned|checkpoint|preflight|\bhandler\b|baseline|\brecibo|\breceipt|"
    r"\bbancada\b|\bbench\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b20\d\d-\d\d-\d\d\b|como enviad|candidat|handoff|pr[eé]-produ[cç][aã]o|pacote do|toolchain|CI verde|"
    r"n[aã]o compil|ainda n[aã]o selad|\bcommit\b|pull request|\bPR \d|\brodada\b|thread|Palavras do operador|\bdo operador\b|\boperador \(", re.I)
uniao = {}
for n in ["1", "5", "7", "9", "6", "4"]:
    for it in man["prs"].get(n, {}).get("arquivos", []):
        if it["rel"].startswith("tomita_oficina/TGLExt/"):
            rel = "TGLExt/" + it["rel"].split("/TGLExt/", 1)[1]
            if rel[:-5] in selados:
                continue
        elif it["kernel"]:
            rel = it["rel"]
        else:
            continue
        if rel.endswith(".lean") and rel not in uniao and rel[:-5] not in selados:
            uniao[rel] = {"pr": n, "fonte": cong / ("pr" + n) / it["rel"], "bytes": it["bytes"]}


def comentarios(src):
    out = []
    for m in re.finditer(r"/-.*?-/", src, re.S):
        out.append(m.group(0))
    sem = re.sub(r"/-.*?-/", " ", src, flags=re.S)
    out += re.findall(r"--[^\n]*", sem)
    return out, sem


info = {}
for rel, u in uniao.items():
    t = u["fonte"].read_text(encoding="utf-8", errors="replace")
    imps = ["TGLExt/" + i.replace(".", "/") + ".lean" for i in re.findall(r"(?m)^(?:public\s+)?import\s+TGLExt\.(\S+)", t)]
    coms, codigo = comentarios(t)
    hits = [m.group(0).lower() for c in coms for m in GATE.finditer(c)]
    info[rel] = {"pr": u["pr"], "bytes": u["bytes"], "deps": [i for i in imps if i in uniao], "ausentes": [i for i in imps if i not in uniao and i[:-5] not in selados],
                 "teoremas": len(re.findall(r"(?m)^(?:theorem|lemma)\s", codigo)), "defs": len(re.findall(r"(?m)^(?:noncomputable\s+)?(?:def|abbrev|structure|inductive|instance)\s", codigo)),
                 "proibidos": [w for w in ("sorry", "admit", "axiom", "native_decide", "unsafe") if re.search(r"\b%s\b" % w, codigo)],
                 "imprime": len(re.findall(r"(?m)^\s*#(?:print|eval|check)\b", codigo)), "linhas_de_processo": len(hits), "palavras": Counter(hits).most_common(4),
                 "tem_cabecalho": bool(re.search(r"/-!", t))}
nomeados = {r for r in info if r.count("/") == 1 or r.startswith("TGLExt/Gravity418/") or r == "TGLExt/Espelho418/EspelhamentoNoKernel.lean"}
fecho, pilha = set(), list(nomeados)
while pilha:
    r = pilha.pop()
    if r in fecho:
        continue
    fecho.add(r)
    pilha.extend(info[r]["deps"])
sub = lambda r: r.split("/")[1] if r.count("/") > 1 else "(direto)"   # noqa: E731
print("instantaneo %s | uniao: %d modulos | nomeados: %d | fecho dos nomeados: %d | fora do fecho: %d" % (cong.name, len(info), len(nomeados), len(fecho), len(info) - len(fecho)))
print("por PR (uniao):", dict(Counter(i["pr"] for i in info.values())), "| por PR (fecho):", dict(Counter(info[r]["pr"] for r in fecho)))
print("subpastas no fecho:", dict(Counter(sub(r) for r in fecho if sub(r) != "(direto)")))
print("subpastas fora do fecho:", dict(Counter(sub(r) for r in info if r not in fecho)))
tt = lambda rs: (sum(info[r]["teoremas"] for r in rs), sum(info[r]["defs"] for r in rs), sum(info[r]["bytes"] for r in rs))   # noqa: E731
print("fecho: %d teoremas, %d definicoes, %d B | fora do fecho: %d teoremas, %d definicoes, %d B" % (*tt(fecho), *tt([r for r in info if r not in fecho])))
print("imports ausentes:", {r[7:-5]: [a[7:-5] for a in i["ausentes"]] for r, i in info.items() if i["ausentes"]})
print("palavras proibidas no codigo:", {r[7:-5]: i["proibidos"] for r, i in info.items() if i["proibidos"]})
print("comandos que imprimem (#print, #eval, #check):", sum(i["imprime"] for i in info.values()), "em", sum(1 for i in info.values() if i["imprime"]), "modulos")
print("comentarios com palavra de processo: %d ocorrencias em %d modulos (no fecho: %d em %d)" % (
    sum(i["linhas_de_processo"] for i in info.values()), sum(1 for i in info.values() if i["linhas_de_processo"]),
    sum(info[r]["linhas_de_processo"] for r in fecho), sum(1 for r in fecho if info[r]["linhas_de_processo"])))
tot = Counter()
for r in fecho:
    for w, n in info[r]["palavras"]:
        tot[w] += n
print("as mais frequentes no fecho:", tot.most_common(14))
print("sem cabecalho de modulo (/-!) no fecho:", sum(1 for r in fecho if not info[r]["tem_cabecalho"]))
(cong / "LEVANTAMENTO_UNIAO.json").write_text(json.dumps({"nomeados": sorted(nomeados), "fecho": sorted(fecho), "modulos": info}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")

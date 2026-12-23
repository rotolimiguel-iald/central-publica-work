# -*- coding: utf-8 -*-
"""comparar_retratos_v419.py -- (gerencia c1) READ-ONLY. For every module of the union that collides (LEVANTAMENTO_UNIAO.json), compares
the TEXT of each colliding declaration with its counterpart (the sealed module that declares the same full name, or the other new module),
comments stripped and white space collapsed. Says, per module, how many colliding names are textually identical, how many differ, and
how many of its public names collide at all. This decides the recipe of section 2.5 of the handoff: a portrait whose every name is
identical to the sealed one can become a module of imports only (nothing is lost); one that differs keeps its text in its own namespace.
For Escolha418/Convergence (the aggregate), says whether every one of its names exists elsewhere with the same text.
Writes COMPARACAO_RETRATOS_v419.json beside the survey.
usage: python -B -I -X utf8 comparar_retratos_v419.py"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
import levantar_uniao_v419 as L   # noqa: E402  (re-runs the survey: read-only; it rewrites LEVANTAMENTO_UNIAO.json with the same content)

TOP = re.compile(r"^(?:@\[|(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|scoped)\s+)*(?:theorem|lemma|def|abbrev|structure|inductive|class|instance|opaque|axiom)\b"
                 r"|namespace\b|section\b|noncomputable section\b|end\b|open\b|variable\b|universe\b|set_option\b|attribute\b|example\b|#|mutual\b|import\b)")


def blocos(src):
    """full name -> normalized text of its declaration (from its line to the next top-level line)"""
    cod = L.sem_comentarios(src)
    linhas = cod.split("\n")
    pilha, out, i = [], {}, 0
    while i < len(linhas):
        s = linhas[i].strip()
        m = re.match(r"(namespace|section|noncomputable section|end)\b\s*([^\s]*)", s)
        if m:
            k, nm = m.group(1), m.group(2)
            if k == "namespace":
                pilha.append(("ns", nm))
            elif k in ("section", "noncomputable section"):
                pilha.append(("sec", nm))
            elif pilha:
                pilha.pop()
            i += 1
            continue
        d = L.DECL.match(s)
        if not d or "private" in d.group(1):
            i += 1
            continue
        nome = d.group(3)
        ns = ".".join(n for k, n in pilha if k == "ns" and n)
        cheio = nome[len("_root_."):] if nome.startswith("_root_.") else ((ns + "." + nome) if ns else nome)
        j = i + 1
        while j < len(linhas) and not (linhas[j] and not linhas[j][0].isspace() and TOP.match(linhas[j])):
            j += 1
        out.setdefault(cheio, " ".join(" ".join(linhas[i:j]).split()))
        i = j
    return out


LEV = json.loads((L.cong / "LEVANTAMENTO_UNIAO.json").read_text(encoding="utf-8"))
mods = LEV["modulos"]
txt_selado = {}
for mod, p in L.selados.items():
    for nm, t in blocos(p.read_text(encoding="utf-8", errors="replace")).items():
        txt_selado.setdefault(nm, (mod, t))
fonte = {}
for n in ["1", "11", "12", "14"]:   # 14 from 20/12 night (the spectral triple of the pair)
    for it in L.man["prs"].get(n, {}).get("arquivos", []):
        if it["rel"] in mods:
            fonte[it["rel"]] = L.cong / ("pr" + n) / it["rel"]
txt_novo = {rel: blocos(fonte[rel].read_text(encoding="utf-8", errors="replace")) for rel in mods}
dono_novo = defaultdict(list)
for rel, bl in txt_novo.items():
    for nm in bl:
        dono_novo[nm].append(rel)
res = {}
for rel, i in mods.items():
    if i["classe"] == "LIMPO":
        continue
    bl = txt_novo[rel]
    ig, dif, so_aqui, contra = 0, [], 0, Counter()
    for nm, t in bl.items():
        alvos = []
        if nm in txt_selado:
            alvos.append(("selado:" + txt_selado[nm][0], txt_selado[nm][1]))
        alvos += [("novo:" + o[7:-5], txt_novo[o][nm]) for o in dono_novo[nm] if o != rel]
        if not alvos:
            so_aqui += 1
            continue
        if any(t == ta for _q, ta in alvos):
            ig += 1
            contra.update(q for q, ta in alvos if t == ta)
        else:
            dif.append(nm)
    res[rel] = {"classe": i["classe"], "nomes": len(bl), "colidem": ig + len(dif), "identicos": ig, "diferentes": len(dif), "so_neste": so_aqui,
                "exemplos_diferentes": dif[:6], "contraparte_identica": dict(contra.most_common(6))}
print("%-38s %-18s %5s %6s %5s %5s %5s" % ("modulo", "classe", "nomes", "colide", "igual", "difer", "so_aq"))
for rel, r in sorted(res.items(), key=lambda kv: (kv[1]["classe"], kv[0])):
    print("%-38s %-18s %5d %6d %5d %5d %5d %s" % (rel[7:-5], r["classe"], r["nomes"], r["colidem"], r["identicos"], r["diferentes"], r["so_neste"],
                                                ("dif: " + ", ".join(x.split(".")[-1] for x in r["exemplos_diferentes"][:3])) if r["diferentes"] else ""))
(V / "COMPARACAO_RETRATOS_v419.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

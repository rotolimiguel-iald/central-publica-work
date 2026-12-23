# -*- coding: utf-8 -*-
"""levantar_uniao_v419.py -- (gerencia c1) READ-ONLY survey of the union of new Lean modules frozen from the PRs for the v419
(molde: v418\\levantar_uniao_v418.py). In the v419 every frozen module enters (the operator's rule: received packages are run and
incorporated whole), so the survey's job is the NAME COLLISIONS the handoff of 20/12 describes (section 2.5): two modules that declare
the same full name cannot live under one root. Declarations are read from the source (namespace stack; private skipped; _root_ honoured)
for the new modules and for the sealed kernel (Nós); the sealed names are cross-checked against the audit of the v418 box.
Classes per colliding module: RETRATO_DO_SELADO (every public name of it is sealed), PARCIAL_DO_SELADO, AGREGADO (Escolha418/Convergence),
COPIA (collides only with other new modules), and the modules that import a colliding one (transitively). Also, as in the v418: imports,
theorems, forbidden words in code, process words in comments. Writes LEVANTAMENTO_UNIAO.json in the snapshot folder.
usage: python -B -I -X utf8 levantar_uniao_v419.py"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
KER = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel")
AUD = sorted((V.parent / "v418" / "kernel").glob("audit_v418_*.log"))[-1]
cong = sorted(p for p in V.glob("congelado_prs_*") if (p / "MANIFESTO_PRS.json").is_file())[-1]
man = json.loads((cong / "MANIFESTO_PRS.json").read_text(encoding="utf-8"))
selados = {str(p.relative_to(KER).with_suffix("")).replace("\\", "/"): p for p in (KER / "TGLExt").rglob("*.lean")}
GATE = re.compile(
    r"\bKimi\b|\bGemini\b|\bCodex\b|\bClaude\b|ChatGPT|ger[eê]ncia|\boficina\b|NOTA D[OA]\b|PROVIS[OÓ]RI|\bsess[aã]o\b|cust[oó]dia|\brevisor|revis[aã]o de terceiro|"
    r"\bORDEM[- ]?\d|\bOrdem\d|\bv4\d\d\b|c[oó]pia de trabalho|working cop|pinad|pinned|checkpoint|preflight|\bhandler\b|baseline|\brecibo|\breceipt|"
    r"\bbancada\b|\bbench\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b20\d\d-\d\d-\d\d\b|como enviad|candidat|handoff|pr[eé]-produ[cç][aã]o|pacote do|toolchain|CI verde|"
    r"n[aã]o compil|ainda n[aã]o selad|\bcommit\b|pull request|\bPR \d|\brodada\b|thread|Palavras do operador|\bdo operador\b|\boperador \(", re.I)
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)*((?:(?:private|protected|noncomputable|partial|unsafe|nonrec|scoped)\s+)*)"
                  r"(theorem|lemma|def|abbrev|structure|inductive|class|instance|opaque|axiom)\s+(?:\([^)]*\)\s+)?([^\s:({\[⦃]+)", re.M)


def sem_comentarios(src):
    out, i, prof, n = [], 0, 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            prof += 1
            i += 2
            continue
        if prof and src.startswith("-/", i):
            prof -= 1
            i += 2
            continue
        if not prof and src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        if not prof:
            out.append(src[i])
        elif src[i] == "\n":
            out.append("\n")
        i += 1
    return "".join(out)


def declaracoes(src):
    """full names of the public declarations, with the namespace stack (namespace/section/end)."""
    cod = sem_comentarios(src)
    pilha, nomes = [], []
    for linha in cod.split("\n"):
        s = linha.strip()
        m = re.match(r"(namespace|section|noncomputable section|end)\b\s*([^\s]*)", s)
        if m:
            k, nm = m.group(1), m.group(2)
            if k == "namespace":
                pilha.append(("ns", nm))
            elif k in ("section", "noncomputable section"):
                pilha.append(("sec", nm))
            elif k == "end" and pilha:
                pilha.pop()
            continue
        d = DECL.match(s)
        if not d:
            continue
        mods, tipo, nome = d.group(1), d.group(2), d.group(3)
        if "private" in mods or nome.startswith((":", "where")) or (tipo == "instance" and nome in ("_", "(priority")):
            continue
        ns = ".".join(n for k, n in pilha if k == "ns" and n)
        cheio = nome[len("_root_."):] if nome.startswith("_root_.") else ((ns + "." + nome) if ns else nome)
        nomes.append(cheio)
    return nomes, cod


# the union (every new module of the kernel folder of PR 1, 11, 12 and, from 20/12 night, 14)
uniao = {}
for n in ["1", "11", "12", "14"]:
    for it in man["prs"].get(n, {}).get("arquivos", []):
        if it["kernel"] and it["rel"].endswith(".lean") and it["rel"][:-5] not in selados and it["rel"] not in uniao:
            uniao[it["rel"]] = {"pr": n, "fonte": cong / ("pr" + n) / it["rel"], "bytes": it["bytes"], "sha256": it["sha256"]}

# sealed names: from source, cross-checked with the audit of the v418 box
dono_selado = {}
for mod, p in selados.items():
    for nm in declaracoes(p.read_text(encoding="utf-8", errors="replace"))[0]:
        dono_selado.setdefault(nm, mod)
auditados = set()
for l in AUD.open(encoding="utf-8", errors="replace"):
    m = re.match(r"@?([^\s:@][^\s]*) : ", l)
    if m:
        auditados.add(m.group(1))

info, dono_novo = {}, defaultdict(list)
for rel, u in uniao.items():
    t = u["fonte"].read_text(encoding="utf-8", errors="replace")
    nomes, cod = declaracoes(t)
    imps = ["TGLExt/" + i.replace(".", "/") + ".lean" for i in re.findall(r"(?m)^(?:public\s+)?import\s+TGLExt\.(\S+)", t)]
    coms = re.findall(r"/-.*?-/", t, re.S) + re.findall(r"--[^\n]*", re.sub(r"/-.*?-/", " ", t, flags=re.S))
    hits = [m.group(0).lower() for c in coms for m in GATE.finditer(c)]
    info[rel] = {"pr": u["pr"], "bytes": u["bytes"], "sha256": u["sha256"], "deps": [i for i in imps if i in uniao],
                 "deps_selados": [i[:-5] for i in imps if i[:-5] in selados], "ausentes": [i for i in imps if i not in uniao and i[:-5] not in selados],
                 "n_nomes": len(nomes), "teoremas": len(re.findall(r"(?m)^(?:@\[[^\]]*\]\s*)*(?:protected\s+|private\s+)*(?:theorem|lemma)\s", cod)),
                 "proibidos": [w for w in ("sorry", "admit", "axiom", "native_decide", "unsafe") if re.search(r"\b%s\b" % w, cod)],
                 "imprime": len(re.findall(r"(?m)^\s*#(?:print|eval|check|guard_msgs)\b", cod)), "linhas_de_processo": len(hits),
                 "palavras": Counter(hits).most_common(4), "tem_cabecalho": bool(re.search(r"/-!", t))}
    for nm in set(nomes):
        dono_novo[nm].append(rel)
    info[rel]["_nomes"] = sorted(set(nomes))

# collisions
for rel, i in info.items():
    nomes = i.pop("_nomes")
    com_selado = Counter(dono_selado[nm] for nm in nomes if nm in dono_selado)
    com_novo = Counter(o for nm in nomes for o in dono_novo[nm] if o != rel)
    i["colide_com_selado"] = dict(com_selado.most_common())
    i["colide_com_novo"] = dict(com_novo.most_common())
    i["nomes_no_selado"] = sum(1 for nm in nomes if nm in dono_selado)
    i["nomes_no_selado_pela_auditoria"] = sum(1 for nm in nomes if nm in auditados)
    if rel.endswith("Escolha418/Convergence.lean"):
        cl = "AGREGADO"
    elif nomes and i["nomes_no_selado"] == len(nomes):
        cl = "RETRATO_DO_SELADO"
    elif i["nomes_no_selado"]:
        cl = "PARCIAL_DO_SELADO"
    elif com_novo:
        so_agregado = set(com_novo) == {"TGLExt/Escolha418/Convergence.lean"}
        cl = "SO_COM_O_AGREGADO" if so_agregado else "COPIA_ENTRE_NOVOS"
    else:
        cl = "LIMPO"
    i["classe"] = cl
colidentes = {r for r, i in info.items() if i["classe"] not in ("LIMPO",)}
diretos = {r for r, i in info.items() if i["classe"] in ("RETRATO_DO_SELADO", "PARCIAL_DO_SELADO", "AGREGADO", "COPIA_ENTRE_NOVOS")}
# who reaches a colliding module by imports (transitively), among the clean ones
alcanca = {}
for r in info:
    vistos, pilha = set(), list(info[r]["deps"])
    while pilha:
        d = pilha.pop()
        if d in vistos:
            continue
        vistos.add(d)
        pilha.extend(info.get(d, {}).get("deps", []))
    alcanca[r] = sorted(vistos & colidentes)
dependentes = {r: a for r, a in alcanca.items() if r not in colidentes and a}
for r in info:
    info[r]["alcanca_colidentes"] = alcanca[r]

cls = Counter(i["classe"] for i in info.values())
print("instantaneo %s | uniao: %d modulos | por PR: %s" % (cong.name, len(info), dict(Counter(i["pr"] for i in info.values()))))
print("nomes selados lidos da fonte: %d | da auditoria da v418: %d | nomes da fonte ausentes da auditoria: %d" % (
    len(dono_selado), len(auditados), sum(1 for nm in dono_selado if nm not in auditados)))
print("classes:", dict(cls))
print("colidem: %d (o caderno diz 53) | sem colisao propria mas importam um colidente: %d (o caderno diz 78)" % (len(colidentes), len(dependentes)))
for c in ("RETRATO_DO_SELADO", "PARCIAL_DO_SELADO", "AGREGADO", "COPIA_ENTRE_NOVOS"):
    for r, i in sorted(info.items()):
        if i["classe"] == c:
            print("  %-18s %-44s selado:%s novo:%s" % (c, r[7:-5], list(i["colide_com_selado"])[:4], [x[7:-5] for x in list(i["colide_com_novo"])[:4]]))
print("SO_COM_O_AGREGADO:", sorted(r[7:-5] for r, i in info.items() if i["classe"] == "SO_COM_O_AGREGADO"))
print("imports ausentes:", {r[7:-5]: [a[7:-5] for a in i["ausentes"]] for r, i in info.items() if i["ausentes"]})
print("palavras proibidas no codigo:", {r[7:-5]: i["proibidos"] for r, i in info.items() if i["proibidos"]})
print("comandos que imprimem:", sum(i["imprime"] for i in info.values()), "em", sum(1 for i in info.values() if i["imprime"]), "modulos:",
      sorted(r[7:-5] for r, i in info.items() if i["imprime"])[:20])
print("comentarios com palavra de processo: %d ocorrencias em %d modulos" % (
    sum(i["linhas_de_processo"] for i in info.values()), sum(1 for i in info.values() if i["linhas_de_processo"])))
print("teoremas: %d | bytes: %d" % (sum(i["teoremas"] for i in info.values()), sum(i["bytes"] for i in info.values())))
(cong / "LEVANTAMENTO_UNIAO.json").write_text(json.dumps({"uniao": len(info), "classes": dict(cls), "colidentes": sorted(colidentes),
                                                          "dependentes_de_colidente": dependentes, "modulos": info}, ensure_ascii=False, indent=1,
                                                         default=str), encoding="utf-8")

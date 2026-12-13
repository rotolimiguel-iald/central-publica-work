# -*- coding: utf-8 -*-
"""medir_comentarios_v417.py -- (READ-ONLY) in the executor's modules of goal_p_np: the comment segments (block or line) that carry words of
the bench's process (the gate of the v416 for the executor's modules), the commands that print at compile time (#print, #eval, #check,
#guard...), and the namespaces that carry an order number. Nothing is written.
usage: python -I -B -X utf8 medir_comentarios_v417.py [--mostrar N]"""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
G = r"C:\IALD\Artigo\.iald_session\goal_p_np"
MOSTRAR = int(sys.argv[sys.argv.index("--mostrar") + 1]) if "--mostrar" in sys.argv else 40
HIST = re.compile(r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\bKimi\b|operador|gerência|gerencia|Codex|\bR[0-9]\b|NOTA D[OA]|PROVIS[OÓ]RI|candidat|sess[aã]o|"
                  r"cust[oó]dia|revisor|revis[aã]o de terceiro|\bparte [0-9]\b|ORDEM \d|achad[oa]s? \d"
                  r"|ORDEM|\bv4\d\d\b|c[oó]pia de trabalho|working cop|pinad|pinned|m[oó]dulo de trabalho|vers[aã]o seguinte|checkpoint|"
                  r"preflight|handler|baseline|recibo|receipt|research copy|bancada|\bbench\b|\bgoal\b", re.I)


def segmentos(src):
    out, i, n, buf = [], 0, len(src), []
    in_str = False
    while i < n:
        c = src[i]
        if in_str:
            buf.append(c)
            if c == "\\" and i + 1 < n:
                buf.append(src[i + 1]); i += 2; continue
            if c == '"':
                in_str = False
            i += 1; continue
        if src.startswith("/-", i):
            if buf:
                out.append(("code", "".join(buf))); buf = []
            j, depth = i + 2, 1
            while j < n and depth:
                if src.startswith("/-", j):
                    depth += 1; j += 2
                elif src.startswith("-/", j):
                    depth -= 1; j += 2
                else:
                    j += 1
            out.append(("block", src[i:j])); i = j; continue
        if src.startswith("--", i):
            if buf:
                out.append(("code", "".join(buf))); buf = []
            j = src.find("\n", i)
            j = n if j < 0 else j
            out.append(("line", src[i:j])); i = j; continue
        if c == '"':
            in_str = True
        buf.append(c); i += 1
    if buf:
        out.append(("code", "".join(buf)))
    return out


mods = sorted(f[:-5] for f in os.listdir(G) if f.endswith(".lean"))
tot = collections.Counter()
hits, cmds, ns_ordem, palavras = [], collections.Counter(), collections.Counter(), collections.Counter()
for m in mods:
    t = open(os.path.join(G, m + ".lean"), encoding="utf-8").read()
    segs = segmentos(t)
    code = "".join(x for k, x in segs if k == "code")
    for c in re.findall(r"(?m)^\s*(#[a-z_]+)", code):
        cmds[c] += 1
    for x in re.findall(r"(?<![A-Za-z0-9_.])(Ordem\d+[A-Za-z0-9_]*)", code):
        ns_ordem[(m, x)] += 1
    for k, x in segs:
        if k == "code":
            continue
        tot[k] += 1
        ws = sorted(set(w.group(0).lower() for w in HIST.finditer(x)))
        if ws:
            tot[k + "_com_processo"] += 1
            for w in ws:
                palavras[w] += 1
            hits.append((m, k, re.sub(r"\s+", " ", x)[:260], ws))
print("modulos: %d | segmentos de comentario: %s" % (len(mods), dict(tot)))
print("comandos que imprimem na compilacao:", dict(cmds))
print("namespaces com numero de ordem (modulo, nome): %s" % dict(ns_ordem))
print("palavras de processo achadas:", dict(palavras.most_common(40)))
print("modulos com algum comentario de processo: %d" % len(set(h[0] for h in hits)))
for m, k, x, ws in hits[:MOSTRAR]:
    print("   [%s] %s %s :: %s" % (m, k, ws, x))

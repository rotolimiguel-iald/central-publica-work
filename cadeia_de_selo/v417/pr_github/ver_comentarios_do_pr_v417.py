# -*- coding: utf-8 -*-
"""ver_comentarios_do_pr_v417.py -- (READ-ONLY) for the new kernel modules of the branch: per module, the words of process found in
comments and how many comments carry them (of how many); then, for each word, a few lines of context. To decide the cleaning rule.
usage: python -I -B -X utf8 ver_comentarios_do_pr_v417.py [--palavra <w>] [--modulo <Name>] [--n N]"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
NOVOS = r"C:\t\v417_pr\kernel_novos\TGLExt"
HIST = re.compile(r"\bKimi\b|\boperador\b|ger[eê]ncia|Codex|Claude|oficina|NOTA D[OA]|PROVIS[OÓ]RI|\bsess[aã]o\b|cust[oó]dia|revisor|ORDEM|\bOrdem\d|"
                  r"\bv4\d\d\b|c[oó]pia de trabalho|pinad|pinned|checkpoint|\bhandler\b|baseline|\brecibo|\breceipt|\bbancada\b|\bbench\b|\bgoal\b|"
                  r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\b20\d\d-\d\d-\d\d\b|como enviado|reparo|ajustad|pr[eé]-produ[cç][aã]o|candidat|handoff|entrega|\bPR\b|commit", re.I)


def segmentos(src):
    out, i, n, buf, in_str = [], 0, len(src), [], False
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


arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
PAL, MOD, N = arg("--palavra"), arg("--modulo"), int(arg("--n", "6"))
tot = {}
ctx = {}
for f in sorted(os.listdir(NOVOS)):
    if not f.endswith(".lean") or (MOD and f[:-5] != MOD):
        continue
    t = open(os.path.join(NOVOS, f), "rb").read().decode("utf-8")
    segs = segmentos(t)
    coms = [(k, s) for k, s in segs if k != "code"]
    com_hit, palavras, bytes_com, bytes_hit = 0, {}, 0, 0
    for k, s in coms:
        bytes_com += len(s)
        ws = [w.group(0).lower() for w in HIST.finditer(s)]
        if ws:
            com_hit += 1; bytes_hit += len(s)
            for w in ws:
                palavras[w] = palavras.get(w, 0) + 1
            for ln in s.splitlines():
                for w in HIST.finditer(ln):
                    ctx.setdefault(w.group(0).lower(), []).append((f[:-5], ln.strip()[:230]))
    if not PAL:
        print("%-44s com. %3d, com palavra %3d (%5d de %5d B) | %s" % (f[:-5], len(coms), com_hit, bytes_hit, bytes_com,
              ", ".join("%s×%d" % kv for kv in sorted(palavras.items(), key=lambda kv: -kv[1])[:9])))
    for w, c in palavras.items():
        tot[w] = tot.get(w, 0) + c
print("\nTOTAL por palavra:", ", ".join("%s×%d" % kv for kv in sorted(tot.items(), key=lambda kv: -kv[1])))
for w in ([PAL.lower()] if PAL else []):
    print("\n== contexto de «%s» (%d linhas; mostro %d):" % (w, len(ctx.get(w, [])), N))
    for m, ln in ctx.get(w, [])[:N]:
        print("  [%s] %s" % (m, ln))

# -*- coding: utf-8 -*-
"""residuo_dos_comentarios_v417.py -- (READ-ONLY) the comment lines of the branch's new kernel modules that still carry a word of process
after the mechanical rule (the parenthetical that only dates or signs a sentence is dropped). Prints module, line number and line, to
write the table of exact replacements. usage: python -I -B -X utf8 residuo_dos_comentarios_v417.py [--de N] [--ate N]"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ver_comentarios_do_pr_v417 import segmentos  # noqa: E402

NOVOS = r"C:\t\v417_pr\kernel_novos\TGLExt"
QUEM = r"(?:oficina|operador|kimi|claude|bancada|ger[eê]ncia|codex)"
S1 = re.compile(r"[ \t]*\((?:%s(?:[ \t]+e[ \t]+%s)?,[ \t]*)?\d{1,2}/\d{1,2}/\d{4}\)" % (QUEM, QUEM), re.I)
HIST = re.compile(r"\bKimi\b|\boperador\b|ger[eê]ncia|Codex|Claude|oficina|NOTA D[OA]|PROVIS[OÓ]RI|\bsess[aã]o\b|cust[oó]dia|revisor|revis[aã]o de terceiro|ORDEM|\bOrdem\d|"
                  r"\bv4\d\d\b|c[oó]pia de trabalho|working cop|pinad|pinned|m[oó]dulo de trabalho|vers[aã]o seguinte|checkpoint|preflight|\bhandler\b|baseline|"
                  r"\brecibo|\breceipt|research copy|\bbancada\b|\bbench\b|\bgoal\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b20\d\d-\d\d-\d\d\b|como enviad|candidat|\bentreg|handoff|"
                  r"pr[eé]-produ[cç][aã]o|\bcommit|\bselad|ainda n[aã]o", re.I)
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
DE, ATE = int(arg("--de", "0")), int(arg("--ate", "999"))
n, s1 = 0, 0
for f in sorted(os.listdir(NOVOS)):
    if not f.endswith(".lean"):
        continue
    t = open(os.path.join(NOVOS, f), "rb").read().decode("utf-8")
    pos = 0
    for k, s in segmentos(t):
        ini = t.count("\n", 0, pos) + 1
        pos += len(s)
        if k == "code":
            continue
        u, c = S1.subn("", s)
        s1 += c
        for i, ln in enumerate(u.split("\n")):
            if HIST.search(ln):
                n += 1
                if DE <= n <= ATE:
                    print("%3d [%s:%d] %s" % (n, f[:-5], ini + i, ln.strip()[:400]))
print("\nparenteticos de assinatura ou data retirados pela regra: %d | linhas de comentario que ainda levam palavra de processo: %d" % (s1, n))

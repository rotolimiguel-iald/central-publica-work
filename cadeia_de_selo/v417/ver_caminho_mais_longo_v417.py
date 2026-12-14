# -*- coding: utf-8 -*-
"""ver_caminho_mais_longo_v417.py -- (READ-ONLY) the longest file paths under a folder, and what they would measure under another root
of a different length: the complete run builds the kernel inside C:\\t\\k417\\rodada\\tgl_kernel, one character longer than the folder of
the rehearsal, and the third-party library has long paths (the Windows limit without long-path support is 259 characters).
usage: python -I -B -X utf8 ver_caminho_mais_longo_v417.py <root> [<other root to project the lengths onto>]"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(sys.argv[1])
OUTRO = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else ROOT
d = len(OUTRO) - len(ROOT)
top, n = [], 0
for dp, _dn, fn in os.walk("\\\\?\\" + ROOT):
    for f in fn:
        n += 1
        p = os.path.join(dp, f)[4:]
        top.append((len(p), p))
    if len(top) > 4000:
        top = sorted(top, reverse=True)[:40]
top = sorted(top, reverse=True)[:8]
print("arquivos: %d | raiz %s (%d) | projetada em %s (%+d)" % (n, ROOT, len(ROOT), OUTRO, d))
for ln, p in top:
    print("  %d -> %d  ...%s" % (ln, ln + d, p[-110:]))
print("o mais longo projetado: %d (limite sem suporte a caminho longo: 259)" % (top[0][0] + d if top else 0))

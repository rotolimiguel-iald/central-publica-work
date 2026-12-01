# -*- coding: utf-8 -*-
"""memorias._pendencias_resolvidas (prévia dos textos da Central, 26/11/2026 ~17h05): o texto «AO LADO» dizia «os três recibos estão em
recibos_bancada_v415/ no espelho (commit 2ffed80e)», porque `git log -1 -- <pasta>` devolve o ÚLTIMO commit que tocou a pasta, e o terceiro
commit do espelho regerou o PORTA.json dela. O commit que levou os recibos é 1adc5b54. Conserto ao lado: o commit mais antigo que ACRESCENTOU
arquivos à pasta (`git log --diff-filter=A`), a linha velha fica como comentário. Backup de bytes; CRLF preservado; ast.parse antes de gravar."""
import ast
import hashlib
import os
import time

P = r"C:\IALD\Central de Patentes\tools\custodia_g1\memorias.py"
b = open(P, "rb").read()
bk = P + ".bak_v415_antes_do_commit_dos_recibos_" + time.strftime("%Y%m%d_%H%M%S")
assert not os.path.exists(bk)
open(bk, "wb").write(b)
s = b.decode("utf-8")
NL = "\r\n"
velha = '        h = util.git(ctx.c.TB, "log", "-1", "--format=%h", "--", rel).strip() if (ctx.c.TB / rel).is_dir() else ""' + NL
assert s.count(velha) == 1, s.count(velha)
nova = ('        # AO LADO (26/11/2026, claude-site-custodia; a prévia dos textos da Central): era a linha abaixo, que devolvia o ÚLTIMO commit que tocou a' + NL +
        '        # pasta (na v415, o terceiro commit, que só regerou o PORTA.json dela), e não o commit que levou os recibos:' + NL +
        '        #     h = util.git(ctx.c.TB, "log", "-1", "--format=%h", "--", rel).strip() if (ctx.c.TB / rel).is_dir() else ""' + NL +
        '        _adds = util.git(ctx.c.TB, "log", "--diff-filter=A", "--format=%h", "--", rel).split() if (ctx.c.TB / rel).is_dir() else []' + NL +
        '        h = _adds[-1] if _adds else ""          # o mais antigo que acrescentou arquivos à pasta: o que levou os recibos' + NL)
s = s.replace(velha, nova, 1)
ast.parse(s)
nb = s.encode("utf-8")
assert nb.count(b"\n") == nb.count(b"\r\n")
open(P + ".tmp", "wb").write(nb)
assert open(P + ".tmp", "rb").read() == nb
os.replace(P + ".tmp", P)
print("memorias:", len(b), "->", len(nb), "B | sha16", hashlib.sha256(nb).hexdigest()[:16], "| backup", os.path.basename(bk))

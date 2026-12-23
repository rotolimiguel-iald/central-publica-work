# -*- coding: utf-8 -*-
"""Parses each given Python file (no execution, nothing written) and reports size, sha16 and the parse result.
usage: python -I -B -X utf8 conferir_sintaxe.py <file.py> [...]"""
import ast
import hashlib
import sys

rc = 0
for p in sys.argv[1:]:
    b = open(p, "rb").read()
    try:
        ast.parse(b.decode("utf-8"), filename=p)
        ok = "sintaxe ok"
    except SyntaxError as e:
        ok = "ERRO DE SINTAXE linha %s: %s" % (e.lineno, e.msg)
        rc = 1
    print("%s | %d B | sha16 %s | %s" % (p.replace("\\", "/").split("/")[-1], len(b), hashlib.sha256(b).hexdigest()[:16], ok))
sys.exit(rc)

# -*- coding: utf-8 -*-
"""c1: run only the checker verdict-type part of the round-R5 tests against the current checker."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
import hashlib as _h
_F = os.path.join(r"C:\IALD\Central de Patentes\work\cadeia_de_selo", "v414", "conferir_pos_rodada_v414.py")
print('fonte testada:', _F, 'sha256', _h.sha256(open(_F, 'rb').read()).hexdigest(), flush=True)
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "testes_R5.py"), encoding="utf-8").read()
part = src[src.index('CK = rd(os.path.join(V, "conferir_pos_rodada_v414.py"))'):]
g = {"os": os, "V": r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414", "rd": lambda p: open(p, "rb").read()}
exec(compile(part, "so_conferidor_R5", "exec"), g)

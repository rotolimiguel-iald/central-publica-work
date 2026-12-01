# -*- coding: utf-8 -*-
"""gerar_lancador_v416.py -- derives the v416 launcher (rodada_v416.py) from the v415 launcher, the one that ran the sealed v415
run. Every change is a counted replacement; nothing else moves.
What changes, and only this:
  1. the names: v415 -> v416 (chain folder, run folder C:\\t\\k416\\rodada, candidate C:\\t\\k416\\candidato\\um.py, marker, log,
     record, page, launch chain, lock, console, temp prefixes, the sandbox whose lake-manifest is read);
  2. the sealed base the launcher pins: the v415 seal in Nós (it was the v413 one), in the review manifest and in the record;
  3. the marker of an earlier run that refuses the launch: the one a v415 run may have left (it was the v414 one).
The author's word keeps its form («1: concordo», question 1 of RESPONDER_AQUI_um_py_v416.md).
usage: python -X utf8 -B gerar_lancador_v416.py"""
import ast
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "rodada_v415.py")
OUT = os.path.join(HERE, "rodada_v416.py")
raw = open(SRC, "rb").read()
t = raw.decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:80], c, n)
    t = t.replace(old, new)


assert "\x00" not in t
n415, n413, k415 = t.count("v415"), t.count("v413"), t.count("k415")
t = t.replace("v415", "\x00").replace("v413", "v415").replace("\x00", "v416").replace("k415", "k416")
print("v415 -> v416: %d | v413 -> v415: %d | k415 -> k416: %d" % (n415, n413, k415))
rep('"""rodada_v416.py -- the single complete run of v416 (derived from the v414 launcher R29 by gerar_lancador_v416.py).',
    '"""rodada_v416.py -- the single complete run of v416 (derived from the v415 launcher by gerar_lancador_v416.py).')
rep('MARK_V414 = r"C:\\IALD\\Central de Patentes\\work\\cadeia_de_selo\\v414\\SERVIDOR_PARADO_PELA_RODADA_v414.json"   # a v414 run\'s marker',
    'MARK_V414 = r"C:\\IALD\\Central de Patentes\\work\\cadeia_de_selo\\v415\\SERVIDOR_PARADO_PELA_RODADA_v415.json"   # the marker of an earlier (v415) run; the name of the variable is the inherited one')
rep('"a marker left by a v414 run exists (%s)', '"a marker left by a v415 run exists (%s)')
rep('   # the v416 sandbox kernel, byte-equal to what the candidate embeds (25/11: was the v414 folder)',
    '   # the v416 sandbox kernel, byte-equal to what the candidate embeds')
left = [ln.strip()[:150] for ln in t.splitlines() if "v414" in ln or "V414" in ln]
allowed = ("MARK_V414", "the first v414 run ran out", "um_sonda_v414", "M._v414_inputs_before()", 'DETACH_ENV = "RODADA_V414_DESPRENDIDA"')
assert all(any(a in ln for a in allowed) for ln in left), [ln for ln in left if not any(a in ln for a in allowed)]
assert "v413" not in t and "k415" not in t
ast.parse(t)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
assert os.path.getsize(OUT + ".tmp") == len(out)
os.replace(OUT + ".tmp", OUT)
print("rodada_v416.py", len(out), hashlib.sha256(out).hexdigest()[:16], "| base", hashlib.sha256(raw).hexdigest()[:16], "| linhas com v414 que ficam:", len(left))
for ln in sorted(set(x for x in t.splitlines() if "v415" in x))[:14]:
    print("   v415:", ln.strip()[:170])

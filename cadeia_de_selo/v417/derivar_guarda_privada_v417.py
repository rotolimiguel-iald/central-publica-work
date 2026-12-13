# -*- coding: utf-8 -*-
"""derivar_guarda_privada_v417.py -- derives guarda_privada_v417.py (the house guard of private material, before the installation and the
handoff) from v416\\guarda_privada_v416.py. What changes: the version names (the candidate, the run folder, the receipt, the exempt-names
decision, the diffs); the sealed base is the v416 (in Nós, or in the mirror); the pages are the two of the v417 section and the two of
the P = nP section. The probes of the degree of the final proof keep their v415 names (the gate's code is the v415 one). Each count is
asserted. The tool never prints a private marker.
usage: python -I -B -X utf8 derivar_guarda_privada_v417.py"""
import ast
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v416", "guarda_privada_v416.py")
OUT = os.path.join(HERE, "guarda_privada_v417.py")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:90], c, n)
    t = t.replace(old, new)


assert "\x00" not in t
n416, n415 = t.count("v416"), t.count("v415")
t = t.replace("v416", "\x00").replace("v415", "v416").replace("\x00", "v417")
print("v416 -> v417: %d | v415 -> v416: %d" % (n416, n415))
rep('k416', 'k417', 2)                 # the run folder, in the text and in RUN
rep('RUN.glob("tgl_v416_final_probe_*")', 'RUN.glob("tgl_v415_final_probe_*")')
assert "v415" in t and "k416" not in t
ast.parse(t)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("guarda_privada_v417.py", len(out), hashlib.sha256(out).hexdigest()[:16], "| base", hashlib.sha256(open(SRC, "rb").read()).hexdigest()[:16])

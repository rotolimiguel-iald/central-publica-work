# -*- coding: utf-8 -*-
"""gerar_guarda_privada_v416.py -- derives guarda_privada_v416.py (the house guard of private material, before the installation
and the handoff) from guarda_privada_v415.py. What changes: the version names (the candidate, the run folder, the receipt, the
exempt-names decision, the diffs); the sealed base is the v415 (in Nós, or in the mirror); the pages are the two of the v416
section and the two of the P = nP section (the v414 pages, never published on their own, went out with the v415). The probes of the
degree of the final proof keep their v415 names (the gate's code is the v415 one). Each count is asserted.
usage: python -X utf8 -B gerar_guarda_privada_v416.py"""
import ast
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "guarda_privada_v415.py")
OUT = os.path.join(HERE, "guarda_privada_v416.py")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:90], c, n)
    t = t.replace(old, new)


assert "\x00" not in t
n415, n413 = t.count("v415"), t.count("v413")
t = t.replace("v415", "\x00").replace("v413", "v415").replace("\x00", "v416")
print("v415 -> v416: %d | v413 -> v415: %d" % (n415, n413))
rep('k415', 'k416', 2)                 # the run folder, in the text and in RUN
rep('RUN.glob("tgl_v416_final_probe_*")', 'RUN.glob("tgl_v415_final_probe_*")')
rep('V414 = V.parent / "v414"\n', '')
rep('CAN14 = json.loads((V414 / "CANDIDATO_v414.json").read_text(encoding="utf-8"))\n', '')
rep('the pages that the candidates pinned (v416, and v414 that\n                              was never published);',
    'the pages that the candidate pinned (the v416 section and\n                              the P = nP section);')
rep('    for lg in ("pt", "en"):\n'
    '        achou = [p for p in sorted((V414 / "o_que_fica_claro_v414").glob("O_QUE_FICA_CLARO_v414_R*.md")) if sha(p) == CAN14["paginas"][lg]]\n'
    '        assert len(achou) == 1, ("the v414 page pinned by the v414 candidate was not found (exactly one)", lg)\n'
    '        P.append(("pagina v414 " + lg, achou[0], None, "PAGINA"))\n',
    '    for lg, n in (("pt", "P_IGUAL_NP_v416.md"), ("en", "P_IGUAL_NP_v416_en.md")):\n'
    '        p = V / "o_que_fica_claro_v416" / n\n'
    '        assert sha(p) == CAN["paginas_p_igual_np"][lg], ("the P = nP page is not the one the candidate pinned", lg)\n'
    '        P.append(("pagina P = nP v416 " + lg, p, None, "PAGINA"))\n')
assert "v414" not in t and "v413" not in t and "CAN14" not in t and "V414" not in t, "an old version reference is left"
ast.parse(t)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("guarda_privada_v416.py", len(out), hashlib.sha256(out).hexdigest()[:16], "| base", hashlib.sha256(open(SRC, "rb").read()).hexdigest()[:16])

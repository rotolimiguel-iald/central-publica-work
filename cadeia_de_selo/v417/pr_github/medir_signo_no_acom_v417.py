# -*- coding: utf-8 -*-
"""medir_signo_no_acom_v417.py -- (READ-ONLY) the public ACOM mirror (Genesis da Unificação/ACOM/Acom_v17_mirror.py) as it is on the
main branch of the public repository and on the head of the v417 branch, read from the objects of the clone (git show), and the copy
of the bench's delivery in C:\\IALD\\Artigo\\v417. For each: the lines that carry the coupling sign (alpha, alpha2, alpha squared, beta,
the literal 0.012..., sqrt(e), the fine-structure constant), so that what the old file said and what the branch changed is MEASURED
before any note is written. Nothing is executed. usage: python -I -B -X utf8 medir_signo_no_acom_v417.py"""
import hashlib
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
REPO = r"C:\t\v417_pr\repo"
ARQ = "Genesis da Unificação/ACOM/Acom_v17_mirror.py"
ENT = r"C:\IALD\Artigo\v417\Kimi_Agent_Teste de Aceitação v417\v417\Acom_v17_mirror.py"
RX = re.compile(r"alpha|ALPHA|α|beta|BETA|β|0\.0120|0\.012\b|sqrt\(e\)|SQRT_E|math\.e\b|exp\(0\.5\)|7\.297|137\.0|fine", re.I)


def git(rev):
    r = subprocess.run(["git", "-C", REPO, "show", "%s:%s" % (rev, ARQ)], capture_output=True)
    assert r.returncode == 0, r.stderr[-300:]
    return r.stdout


fontes = {"main (publico hoje)": git("origin/main"), "ramo da v417 (cabeca)": git("c5b2a0886882288eefc4477228fcadb7cf6045a8"),
          "entrega do Kimi": open(ENT, "rb").read()}
linhas = {}
for nome, b in fontes.items():
    t = b.decode("utf-8", "replace").replace("\r\n", "\n")
    ls = [(i + 1, ln) for i, ln in enumerate(t.split("\n")) if RX.search(ln)]
    linhas[nome] = ls
    lit = re.findall(r"0\.0120\d*|(?<![\d.])0\.012(?!\d)", t)
    print("== %s: %d B | sha16 %s | linhas com o signo: %d | literal 0.012...: %d | 'alpha2'/'alpha_2'/'α₂'/'α²': %d | 'beta_tgl'/'β_TGL'/'beta_TGL': %d | sqrt(e) em runtime: %s" % (
        nome, len(b), hashlib.sha256(b).hexdigest()[:16], len(ls), len(lit),
        len(re.findall(r"alpha_?2|α₂|α²|alpha\s*\*\*\s*2|alpha\^2|alpha ao quadrado|alpha squared", t, re.I)),
        len(re.findall(r"beta_?tgl|β_?TGL", t, re.I)),
        bool(re.search(r"sqrt\(\s*(?:math\.)?e\s*\)|math\.exp\(\s*0?\.5\s*\)|np\.exp\(\s*0?\.5\s*\)|\*\*\s*0\.5", t))))
print("\n--- main: as linhas com o signo (ate' 40)")
for i, ln in linhas["main (publico hoje)"][:40]:
    print("  %5d  %s" % (i, ln.strip()[:210]))
a = set(ln for _, ln in linhas["main (publico hoje)"])
print("\n--- ramo: linhas com o signo que o main nao tem (ate' 40)")
for i, ln in [x for x in linhas["ramo da v417 (cabeca)"] if x[1] not in a][:40]:
    print("  %5d  %s" % (i, ln.strip()[:210]))
bset = set(ln for _, ln in linhas["ramo da v417 (cabeca)"])
print("\n--- main: linhas com o signo que o ramo ja' nao tem (ate' 40)")
for i, ln in [x for x in linhas["main (publico hoje)"] if x[1] not in bset][:40]:
    print("  %5d  %s" % (i, ln.strip()[:210]))

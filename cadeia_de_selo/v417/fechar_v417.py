# -*- coding: utf-8 -*-
"""fechar_v417.py -- THE CLOSING OF THE v417, from the executor's folder to «ready for the run», in one command; each step stops the chain
if it fails, and prints one line.
  1. the freeze of the sources by bytes (congelar_v417.py --congelar): the executor's modules and the closure of the public library;
  2. the kernel forms (montar_fontes_v417.py): PEDRAS_v417.json;
  3. the page against the frozen modules (preencher_pagina_v417.py --so-conferir): a module without a sentence STOPS here, with the list
     (the page is written by hand);
  4. the sandbox (caixa_v417.py construir): lake build and the audit;
  5. what comes after the sandbox (depois_da_caixa_v417.py): the flags, the pages, the candidate, the folder of the run, the tools of the
     run, the private guard, the dry rehearsal and the «nothing was lost» check.
It does NOT launch the run: the run that seals waits for the author's word. The page drafts are the ones of the highest R in
o_que_fica_claro_v417\\.
usage: python -X utf8 fechar_v417.py [--de N] [--threads N] [--sem-congelar]"""
import glob
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
arg = lambda k, d: (sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d)
DE = int(arg("--de", 1))
THREADS = arg("--threads", "16")


def rascunho(sufixo):
    c = [p for p in glob.glob(os.path.join(HERE, "o_que_fica_claro_v417", "RASCUNHO_O_QUE_FICA_CLARO_v417_R*%s.md" % sufixo))
         if re.fullmatch(r"RASCUNHO_O_QUE_FICA_CLARO_v417_R(\d+)%s\.md" % sufixo, os.path.basename(p))]
    assert c, "no draft of the page"
    return max(c, key=lambda p: int(re.search(r"_R(\d+)", os.path.basename(p)).group(1)))


PT, EN = rascunho(""), rascunho("_en")
assert re.search(r"_R(\d+)", os.path.basename(PT)).group(1) == re.search(r"_R(\d+)", os.path.basename(EN)).group(1), "the two drafts are of different revisions"
PASSOS = [
    (1, "congelar as fontes", ["-I", "-B", "-X", "utf8", "congelar_v417.py", "--congelar"], "congelar_v417_saida.txt"),
    (2, "as formas do kernel", ["-I", "-B", "-X", "utf8", "montar_fontes_v417.py", "--calado"], "montar_fontes_v417_saida.txt"),
    (3, "a pagina nomeia todo modulo", ["-I", "-B", "-X", "utf8", "preencher_pagina_v417.py", PT, EN, "--so-conferir"], None),
    (4, "a caixa (build e audit)", ["-X", "utf8", "caixa_v417.py", "construir", THREADS], "caixa_v417_construir_saida.txt"),
    (5, "depois da caixa", ["-X", "utf8", "depois_da_caixa_v417.py", PT, EN], "depois_da_caixa_v417_saida.txt"),
]
print("rascunhos da pagina: %s | %s" % (os.path.basename(PT), os.path.basename(EN)), flush=True)
for n, nome, args, saida in PASSOS:
    if n < DE or (n == 1 and "--sem-congelar" in sys.argv):
        continue
    t0 = time.time()
    r = subprocess.run([PY] + args, cwd=HERE, capture_output=True)
    out = (r.stdout + r.stderr).decode("utf-8", "replace")
    if saida:
        open(os.path.join(HERE, saida), "w", encoding="utf-8", newline="\n").write(out)
    fim = [ln for ln in out.strip().split("\n") if ln.strip()][-6 if n == 5 else -2:]
    print("%d. %-28s rc %d | %5.0f s\n   %s" % (n, nome, r.returncode, time.time() - t0, "\n   ".join(" ".join(x.split())[:300] for x in fim)), flush=True)
    if r.returncode != 0:
        print("PAROU no passo %d (%s). Depois de consertar: fechar_v417.py --de %d" % (n, nome, n), flush=True)
        sys.exit(r.returncode or 1)
print("FECHADA ATE' «PRONTO PARA A RODADA»: falta a palavra do autor para lancar rodada_v417.py", flush=True)

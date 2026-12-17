# -*- coding: utf-8 -*-
"""Bancada de derivacao (gerencia c1, 14/12/2026). READ-ONLY check of what the independent derivation cites: the kernel declarations (file,
docstring, statement, cut), the operator's speeches of November it quotes (searched in the bytes folder), and the two clock numbers,
with beta computed here (never literal). usage: python -B -I -X utf8 conferir_independente.py [chars]"""
import hashlib
import math
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 330
KER = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel")
CUN = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out")
NOMES = ["o_tetelestai_e_um_menos_beta", "beta_e_o_operador_modular_do_tetelestai", "exact_witness_of_annihilating_word", "leakage_rate_unique",
         "o_pagamento_e_preco_vezes_tempo", "a_constante_da_luz_e_a_escala_do_tempo", "the_leak_is_beta"]
MODS = ["OPolinomioFixoEBeta", "RelogioBeta", "OPassoEOFim"]
pat = {n: re.compile(r"(?m)^(?:noncomputable\s+)?(?:theorem|lemma|def|abbrev)\s+" + re.escape(n) + r"\b") for n in NOMES}
falta, ach, mods = set(NOMES), {}, {}
for p in KER.rglob("*.lean"):
    if "CLRSLean" in p.parts:
        continue
    t = None
    if p.stem in MODS:
        t = p.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"/-!(.*?)-/", t, re.S)
        mods[p.stem] = (" ".join((m.group(1) if m else "").split())[:LIM + 320], re.findall(r"(?m)^(?:noncomputable\s+)?(?:theorem|lemma|def|abbrev)\s+([^\s:({\[]+)", t)[:14])
    if falta:
        t = t if t is not None else p.read_text(encoding="utf-8", errors="replace")
        for n in list(falta):
            mm = pat[n].search(t)
            if mm:
                antes = t[:mm.start()]
                k = antes.rfind("/--")
                doc = " ".join(antes[k:].split()) if k >= 0 and antes[k:].count("-/") == 1 and len(antes) - k < 1500 else ""
                ach[n] = (p.stem, doc[:LIM], " ".join(t[mm.start():mm.start() + 460].split()).split(":= by")[0][:LIM])
                falta.discard(n)
for n in NOMES:
    print("\n%s  %s" % (n, ("[%s]\n   doc: %s\n   enunciado: %s" % ach[n]) if n in ach else "NAO ACHADO"))
for s in MODS:
    print("\n### %s  %s" % (s, ("\n  doc: %s\n  nomes: %s" % (mods[s][0], ", ".join(mods[s][1]))) if s in mods else "NAO ACHADO"))
print("\n== falas do operador por bytes que a derivacao cita:")
for chave in ("polinômio fixo", "polinomio fixo", "custo movimento", "1-betatgl", "betatgl"):
    hits = []
    for f in sorted(CUN.glob("OPERADOR_*")):
        if f.suffix.lower() in (".txt", ".json"):
            tx = f.read_text(encoding="utf-8", errors="replace")
            i = tx.find(chave)
            if i >= 0:
                hits.append((f.name[:70], hashlib.sha256(f.read_bytes()).hexdigest()[:16], " ".join(tx[max(0, i - 110):i + 170].split())))
    print("  %-16r %d arquivo(s)" % (chave, len(hits)))
    for h in hits[:2]:
        print("     %s | sha16 %s | ...%s..." % h)
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
BETA = ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)
print("\n== relogios (beta em runtime = %.15f): ln2/beta = %.4f | ln2/(-ln(1-beta)) = %.4f | ln((1-beta)/beta) = %.4f nats = %.4f bits"
      % (BETA, math.log(2) / BETA, math.log(2) / (-math.log(1 - BETA)), math.log((1 - BETA) / BETA), math.log((1 - BETA) / BETA) / math.log(2)))

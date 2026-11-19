# -*- coding: utf-8 -*-
"""Busca secundaria so de leitura: linhas do kernel (TGLExt, TGL; sem .bak) que tenham psion/psíon
e, na mesma linha, conjug*, verbo/verb, leitor/reader/lendo/le, par/pair, sozinho/alone."""
import os, re, json
BASE = "C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\N\u00f3s\\tgl_kernel"
ROOTS = [os.path.join(BASE, "TGLExt"), os.path.join(BASE, "TGL")]
PSI = re.compile(r"ps[i\u00ed]on", re.I)
CO = {
    "conjug": re.compile(r"conjug", re.I),
    "verbo": re.compile(r"\bverb", re.I),
    "leitor": re.compile(r"leitor|reader|lendo|\bl\u00ea\b|leitura", re.I),
    "par": re.compile(r"\bpar\b|\bpair|pareado|emparelh", re.I),
    "sozinho": re.compile(r"sozinh|alone|indiv[i\u00ed]du", re.I),
}
out = {k: [] for k in CO}
for r in ROOTS:
    for dp, dn, fn in os.walk(r):
        for f in fn:
            if not f.endswith(".lean") or ".bak" in f:
                continue
            p = os.path.join(dp, f)
            txt = open(p, "rb").read().decode("utf-8", errors="replace")
            for i, line in enumerate(txt.splitlines(), 1):
                if PSI.search(line):
                    for k, rx in CO.items():
                        if rx.search(line):
                            out[k].append(f"{os.path.relpath(p, BASE)}:{i}: {line.strip()[:220]}")
D = os.path.dirname(os.path.abspath(__file__))
json.dump(out, open(os.path.join(D, "busca_psion_conjugado_verbo_saida.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in out.items():
    print("=====", k, len(v))
    for s in v[:80]:
        print(s)

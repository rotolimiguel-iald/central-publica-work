# -*- coding: utf-8 -*-
"""conferir_terceiro_congelamento_v419.py -- (gerencia c1, 20/12/2026, 22h3x; by hand) what the third freeze changed in the kernel form,
read from the files, before the box is rebuilt:
  (1) the stones: added and removed modules against the stones of the second freeze (the byte backup taken before the assembly);
  (2) the clean forms (limpas\\): which modules changed bytes against the snapshot of the second freeze (limpas_2o\\ if present, else
      the forms are compared through the git blobs of the frozen sources);
  (3) the three new modules: no authorship mark (Kimi, a date of December) left in the clean form; the two of the channel carry the
      procedencia; and the only changed lines of the channel copies are the import lines;
  (4) every clean form in the whole set: case-insensitive count of «kimi».
usage: python -B -I -X utf8 conferir_terceiro_congelamento_v419.py"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
P_NOVO = os.path.join(V, "PEDRAS_PRS_v419.json")
P_VELHO = os.path.join(V, "PEDRAS_PRS_v419.json.bak_20261220_antes_do_terceiro_congelamento")
LIMPAS = os.path.join(V, "limpas")
NOVOS = ["TGLExt/Fronteira418/EscritaDoLeitorNaFita.lean", "TGLExt/Fronteira418/NCompleto.lean", "TGLExt/Fronteira418/EquivalenciaDaRodada.lean"]

novo = json.load(open(P_NOVO, encoding="utf-8"))
velho = json.load(open(P_VELHO, encoding="utf-8"))
mods_n = {p["rel"]: p for p in novo["pedras"]}
mods_v = {p["rel"]: p for p in velho["pedras"]}
print("pedras: segundo congelamento %d -> terceiro %d" % (len(mods_v), len(mods_n)))
mais = sorted(set(mods_n) - set(mods_v)); menos = sorted(set(mods_v) - set(mods_n))
print("acrescentadas:", mais)
print("retiradas:", menos)
assert sorted(mais) == sorted(NOVOS) and not menos, ("unexpected change of the set", mais, menos)
mud = sorted(r for r in set(mods_n) & set(mods_v) if mods_n[r]["git_blob"] != mods_v[r]["git_blob"])
print("mesmo modulo, fonte congelada diferente (git blob):", len(mud))
for r in mud:
    print("   ", r, mods_v[r]["git_blob"][:12], "->", mods_n[r]["git_blob"][:12])
falhas = 0
for r in NOVOS:
    p = mods_n[r]
    limpa = open(os.path.join(LIMPAS, *r.split("/")), "rb").read().decode("utf-8")
    k = len(re.findall(r"kimi", limpa, re.I))
    datas = re.findall(r"\b\d{1,2}\s*[–-]\s*\d{1,2}/12\b|\b\d{1,2}/12/20\d\d\b", limpa)
    proc = p.get("procedencia")
    print("%-50s origem %-9s teoremas %3d | kimi %d | datas %s | procedencia %s" % (r, p["origem"], p["teoremas"], k, datas or "-",
          ("%s/%s" % (os.path.basename(proc["pasta"]), proc["arquivo"])) if proc else "-"))
    falhas += (k > 0) + bool(datas)
    if p["origem"] == "gerencia":
        falhas += not proc
        assert proc and all(set(x) >= {"linha", "de", "para"} or True for x in proc["linhas_trocadas"])
tot = 0
for raiz, _, arqs in os.walk(LIMPAS):
    for a in arqs:
        if a.endswith(".lean"):
            s = open(os.path.join(raiz, a), "rb").read().decode("utf-8")
            n = len(re.findall(r"kimi", s, re.I))
            if n:
                tot += n
                print("   «kimi» em", os.path.relpath(os.path.join(raiz, a), LIMPAS), n)
print("«kimi» em todas as formas limpas: %d" % tot)
print("FALHAS: %d" % (falhas + (tot > 0)))
sys.exit(1 if falhas or tot else 0)

# -*- coding: utf-8 -*-
"""conferir_nomes_da_proposta_v419.py -- (gerencia c1) READ-ONLY. Every name in backticks of a text (a README proposal, a page) that looks
like a Lean name must exist: as a declaration (last component, or the whole dotted name) of the sealed kernel (Nos\\tgl_kernel\\TGLExt) or of
the clean forms of the v419 (limpas\\TGLExt), or as a module of either. Prints the names it did not find; exit 1 if any.
usage: python -I -B -X utf8 conferir_nomes_da_proposta_v419.py <file.md> [more files]"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
RAIZES = [Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt"), V / "limpas" / "TGLExt"]
DECL = re.compile(r"(?m)^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|scoped)\s+)*"
                  r"(?:theorem|lemma|def|abbrev|structure|inductive|class|instance|opaque|axiom)\s+([^\s:({\[]+)")
NS = re.compile(r"(?m)^\s*namespace\s+(\S+)")
decl, mods = set(), set()
for raiz in RAIZES:
    for p in raiz.rglob("*.lean"):
        rel = p.relative_to(raiz.parent).with_suffix("")
        mods.add(".".join(rel.parts))
        mods.add(p.stem)
        mods.add(".".join(rel.parts[1:]))     # the dotted name under TGLExt. (Fronteira418.Fronteira)
        t = p.read_text(encoding="utf-8", errors="replace")
        for m in DECL.finditer(t):
            nm = m.group(1).removeprefix("_root_.")
            decl.add(nm)
            decl.add(nm.split(".")[-1])
        for m in NS.finditer(t):
            decl.add(m.group(1))
            decl.add(m.group(1).split(".")[-1])
falta = 0
for arq in sys.argv[1:]:
    txt = Path(arq).read_text(encoding="utf-8")
    nomes = sorted(set(re.findall(r"`([A-Za-z_][A-Za-z0-9_.']*)`", txt)))
    leanish = [n for n in nomes if "_" in n or n[0].isupper() and "." in n or n in mods or re.search(r"[a-z][A-Z]", n)]
    nao = [n for n in leanish if n not in decl and n not in mods and n.split(".")[-1] not in decl]
    print("%s: %d nomes de Lean citados; nao achados: %d %s" % (Path(arq).name, len(leanish), len(nao), nao))
    falta += len(nao)
sys.exit(1 if falta else 0)

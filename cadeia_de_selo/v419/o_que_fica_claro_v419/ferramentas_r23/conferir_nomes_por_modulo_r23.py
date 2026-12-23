# -*- coding: utf-8 -*-
"""Read-only. For each block of new text of the page R23 (the items and the 'beside' lines written by fazer_trocas_pagina_r23.py), every
name in backticks must be declared in one of the modules the block itself names (the module of the item, or a module of the sealed kernel
or of the clean forms named in the same block), or be a module name. Prints the names without a home; exit 1 if any.
usage: python -I -B -X utf8 conferir_nomes_por_modulo_r23.py <folder of the v419 chain>"""
import importlib.util
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("trocas_r23", os.path.join(HERE, "fazer_trocas_pagina_r23.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
RAIZES = [r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt", os.path.join(V, "limpas", "TGLExt")]
DECL = re.compile(r"(?m)^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|nonrec|scoped)\s+)*"
                  r"(?:theorem|lemma|def|abbrev|structure|inductive|class|instance|opaque)\s+([^\s:({\[]+)")


def arquivo(mod):
    """the file of a module name as the page writes it (dotted under TGLExt, or the bare stem)"""
    rel = mod.replace(".", os.sep) + ".lean"
    for raiz in RAIZES:
        p = os.path.join(raiz, rel)
        if os.path.exists(p):
            return p
    return None


def nomes_de(p):
    t = open(p, "rb").read().decode("utf-8")
    out = set()
    for m in DECL.finditer(t):
        out.add(m.group(1))
        out.add(m.group(1).split(".")[-1])
    return out


BLOCOS = [(k, getattr(M, k)) for k in dir(M) if re.fullmatch(r"(?:[FPNRO]|A[123]|S17)_(?:PT|EN)", k)]
# the two names every block may use without naming their module (the frontier and the cost of the house)
GLOBAIS = nomes_de(arquivo("AFronteiraNaLinguaClassica")) & {"AFronteira"} | nomes_de(arquivo("TraducaoTuring")) & {"custoCNF"}
assert GLOBAIS == {"AFronteira", "custoCNF"}, GLOBAIS
# the 'beside' lines and the open point name theorems of the four modules of the batch and of the module of the generator, whose items
# are in sections 7 and 13 of the same page
DO_LOTE = set()
for _m in ("Fronteira418.OFluxoEOLindblad", "AFormulaEAParidadeDoPar", "ONomeProprioEAPlacaAjustada", "OLeitorDoNomeProprio",
           "Fronteira418.QWEN.ConexaoKMSGKLS"):
    assert arquivo(_m), _m
    DO_LOTE |= nomes_de(arquivo(_m))
ruins = 0
for chave, texto in sorted(BLOCOS):
    cit = sorted(set(re.findall(r"`([A-Za-z_][A-Za-z0-9_.']*)`", texto)))
    mods = [c for c in cit if arquivo(c)]
    # a dotted name whose prefix is a module: Module.name
    casa = set(GLOBAIS)
    if re.match(r"A[123]_|O_", chave):
        casa |= DO_LOTE
    for m in mods:
        casa |= nomes_de(arquivo(m))
    sem = []
    for c in cit:
        if c in mods:
            continue
        if "." in c:
            pre, ult = c.rsplit(".", 1)
            p = arquivo(pre)
            if p and ult in nomes_de(p):
                continue
            sem.append(c)
            continue
        if c in casa:
            continue
        sem.append(c)
    # names without a module in the block: allowed only if declared in a module named in the paired item of the same language
    print("%-7s citados %3d | modulos nomeados %d | sem casa no bloco: %s" % (chave, len(cit), len(mods), sem))
    ruins += len(sem)
sys.exit(1 if ruins else 0)

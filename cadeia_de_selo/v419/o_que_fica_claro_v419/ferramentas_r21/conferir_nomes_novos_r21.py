"""Read-only early check, before the extract of the modules is regenerated: every code span of the lines of the given texts that
mention one of the four new modules must be a declared name (or a module name) in the manager's channel, in the clean stones or in
the sealed kernel. The formal check is conferir_pagina_v419.py --final; this one only catches a typo early.

usage: python -I -B -X utf8 conferir_nomes_novos_r21.py <folder of the v419 chain> <sealed TGLExt folder> <text>...
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
NOVOS = ("AsSetasComOsNomes", "ACasaForaDoBalde", "AsTresDobras", "OOtimoEOPerfeito")
DECL = re.compile(r"(?m)^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+([^\s:({\[]+)")


def nomes_de(pasta):
    out, mods = set(), set()
    for r, _, fs in os.walk(pasta):
        for f in fs:
            if not f.endswith(".lean"):
                continue
            p = os.path.join(r, f)
            mods.add(f[:-5])
            mods.add(os.path.relpath(p, pasta)[:-5].replace(os.sep, "."))
            with open(p, "rb") as h:
                s = h.read().decode("utf-8", "replace")
            for m in DECL.finditer(s):
                out.add(m.group(1).split(".")[-1])
    return out, mods


def main():
    V, K = sys.argv[1], sys.argv[2]
    nomes, mods = set(), set()
    for pasta in (os.path.join(V, "gerencia_v419", "TGLExt"), os.path.join(V, "limpas", "TGLExt"), K):
        a, b = nomes_de(pasta)
        nomes |= a
        mods |= b
    ruim = 0
    for t in sys.argv[3:]:
        with open(t, "rb") as h:
            linhas = h.read().decode("utf-8").split("\n")
        vistos, faltam = 0, []
        for ln in linhas:
            if not any(n in ln for n in NOVOS):
                continue
            for sp in re.findall(r"`([^`]+)`", ln):
                if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.']*", sp):
                    continue
                vistos += 1
                ult = sp.split(".")[-1]
                if ult in nomes or sp in mods or ult in mods:
                    continue
                faltam.append(sp)
        print("%s | nomes vistos %d | sem declaracao achada: %s" % (os.path.basename(t), vistos, sorted(set(faltam)) or "-"))
        ruim += len(set(faltam))
    sys.exit(1 if ruim else 0)


if __name__ == "__main__":
    main()

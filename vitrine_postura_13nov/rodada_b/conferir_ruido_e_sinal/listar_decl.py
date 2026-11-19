# -*- coding: utf-8 -*-
"""So leitura: lista declaracoes (theorem/def) de arquivos Lean do kernel com a primeira linha da docstring que as precede.
Uso: python -X utf8 listar_decl.py ARQ1 [ARQ2 ...]   (nomes sem .lean, relativos ao TGLExt do kernel do No's)
Nao escreve nada em disco; imprime em stdout."""
import os
import re
import sys

KERNEL = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós", "tgl_kernel")
DECL = re.compile(r"^(theorem|lemma|def|noncomputable def|structure|abbrev|instance)\s+([^\s:({\[]+)")

def main(names):
    for nm in names:
        rel = nm if nm.endswith(".lean") else nm + ".lean"
        p = os.path.join(KERNEL, rel) if (os.sep in rel or "/" in rel) else os.path.join(KERNEL, "TGLExt", rel)
        if not os.path.exists(p):
            print("=== AUSENTE:", p)
            continue
        with open(p, "rb") as f:
            raw = f.read()
        txt = raw.decode("utf-8", errors="replace")
        lines = txt.splitlines()
        print("=== %s (%d linhas)" % (rel, len(lines)))
        doc_start = None
        for i, ln in enumerate(lines):
            s = ln.strip()
            if s.startswith("/--"):
                doc_start = i
            m = DECL.match(ln)
            if m:
                head = ""
                if doc_start is not None and i - doc_start < 25:
                    head = lines[doc_start].strip()[:230]
                print("%5d %s %s | %s" % (i + 1, m.group(1), m.group(2), head))
                doc_start = None

if __name__ == "__main__":
    main(sys.argv[1:])

# -*- coding: utf-8 -*-
"""provar_conversor_v418.py -- (gerencia c1) two proofs of the converter of the v418 (pagina_tex_v418.py), read only:
  (A) on the four pages of the v417 it gives the SAME lines as the converter of the v417 generator (so an inherited page, converted
      again, does not change in the article);
  (B) optional, with a page as argument: the converted page compiles with pdflatex in a scratch folder (two-column-free minimal document,
      inputenc utf8, T1 off: the plain defaults, the harder case for glyphs). It decides only that LaTeX accepts the lines.
usage: python -I -B -X utf8 provar_conversor_v418.py [<page.md> ...]"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pagina_tex_v418 as PT  # noqa: E402

V417 = os.path.join(os.path.dirname(HERE), "v417", "o_que_fica_claro_v417")


def esc_v417(s):
    for x in "&%#_":
        s = s.replace(x, "\\" + x)
    for x, y in PT.MATH_V417:
        s = s.replace(x, y)
    return s


def inline_v417(s):
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", s):
        if part.startswith("**"):
            out.append("\\textbf{%s}" % esc_v417(part[2:-2]))
        elif part.startswith("`"):
            out.append("\\texttt{%s}" % part[1:-1].replace("_", "\\_\\allowbreak{}"))
        else:
            out.append(esc_v417(part))
    return "".join(out)


def to_tex_v417(md):
    out, inlist = [], False
    for ln in md.split("\n"):
        if not ln.strip():
            continue
        if inlist and not ln.startswith("- "):
            out.append("\\end{itemize}")
            inlist = False
        if ln.startswith("## "):
            out.append("\\subsection*{%s}" % inline_v417(ln[3:]))
        elif ln.startswith("# "):
            t = ln[2:].strip()
            out += ["\\section*{%s}" % inline_v417(t), "\\addcontentsline{toc}{section}{%s}" % inline_v417(t)]
        elif ln.startswith("- "):
            if not inlist:
                out.append("\\begin{itemize}")
                inlist = True
            out.append("\\item " + inline_v417(ln[2:]))
        else:
            out.append(inline_v417(ln))
    if inlist:
        out.append("\\end{itemize}")
    return out


ok = True
for nome in ("O_QUE_FICA_CLARO_v417.md", "O_QUE_FICA_CLARO_v417_en.md", "P_IGUAL_NP_v417.md", "P_IGUAL_NP_v417_en.md"):
    p = os.path.join(V417, nome)
    if not os.path.exists(p):
        print("(A) AUSENTE", nome)
        ok = False
        continue
    md = open(p, "rb").read().decode("utf-8").replace("\r\n", "\n")
    a, b = to_tex_v417(md), PT.to_tex(md)[0]
    dif = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
    igual = a == b
    ok = ok and igual
    print("(A)", nome, "linhas", len(a), "IGUAL" if igual else "DIFERE em %d linha(s)" % (len(dif) + abs(len(a) - len(b))))
    for i in dif[:3]:
        k = next(j for j, (c, d) in enumerate(zip(a[i], b[i])) if c != d)
        print("     v417:", a[i][max(0, k - 40):k + 40])
        print("     v418:", b[i][max(0, k - 40):k + 40])

eng = shutil.which("pdflatex")
for p in sys.argv[1:]:
    md = PT.PLACEHOLDER.sub("0", open(p, "rb").read().decode("utf-8").replace("\r\n", "\n"))
    tex, _ = PT.to_tex(md)
    if not eng:
        print("(B) pdflatex ausente: nao provado")
        ok = False
        break
    d = tempfile.mkdtemp(prefix="pag418_")
    doc = ["\\documentclass[11pt]{article}", "\\usepackage[utf8]{inputenc}\\usepackage[T1]{fontenc}", "\\usepackage{lmodern}\\usepackage{cmap}\\usepackage{microtype}",
           "\\usepackage[a4paper,margin=2.3cm]{geometry}", "\\usepackage{amsmath,amssymb,amsthm}\\usepackage[hidelinks]{hyperref}",
           "\\usepackage{parskip}\\usepackage{booktabs}\\usepackage{xcolor}", "\\emergencystretch=3.5em",
           "\\let\\UMunderscore\\_\\renewcommand{\\_}{\\UMunderscore\\allowbreak}", "\\begin{document}"] + tex + ["\\end{document}"]   # the preamble of the article
    open(os.path.join(d, "p.tex"), "w", encoding="utf-8", newline="\n").write("\n".join(doc) + "\n")
    r = subprocess.run([eng, "-interaction=nonstopmode", "-halt-on-error", "p.tex"], cwd=d, capture_output=True, text=True, encoding="latin-1", timeout=600)
    log = open(os.path.join(d, "p.log"), encoding="latin-1", errors="replace").read() if os.path.exists(os.path.join(d, "p.log")) else r.stdout
    erros = [x for x in log.split("\n") if x.startswith("!")]
    faltam = sorted(set(re.findall(r"Missing character: There is no (\S+) in font", log)))
    cheias = len(re.findall(r"Overfull \\hbox", log))
    pdf = os.path.exists(os.path.join(d, "p.pdf"))
    ok = ok and r.returncode == 0 and pdf and not erros and not faltam
    print("(B)", os.path.basename(p), "rc", r.returncode, "pdf", pdf, "erros", len(erros), erros[:3], "glifos ausentes", faltam[:10], "linhas cheias", cheias)
    if erros:
        k = log.find(erros[0])
        print(log[k:k + 500])
    shutil.rmtree(d, ignore_errors=True)
print("PROVA DO CONVERSOR:", "PASSOU" if ok else "NAO PASSOU")
sys.exit(0 if ok else 2)

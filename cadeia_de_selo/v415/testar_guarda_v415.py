# -*- coding: utf-8 -*-
"""testar_guarda_v415.py -- runs a v415 page (PT and EN Markdown) through the phrase guard the um.py itself applies at run time
(_v412_travessia over the TeX lines of the article section, and over a register body), using the guard functions of the v414
candidate (v415 does not change them). Read only. Prints every violation; exit 0 only if there is none.
usage: python -X utf8 testar_guarda_v415.py <page_pt.md> <page_en.md>"""
import importlib.util
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
CAND = r"C:\t\k414c\candidato_r10\um.py"
MATH = [("θ\\_M", "$\\theta_M$"), ("≥", "$\\geq$"), ("‖", "$\\|$"), ("III₁", "III$_1$"), ("τ★", "$\\tau$$\\star$"), ("|φ|", "$|\\varphi|$"), ("φ", "$\\varphi$"),
        ("β", "$\\beta$"), ("Λ", "$\\Lambda$"), ("→", "$\\rightarrow$"), ("−", "$-$"), ("·", "$\\cdot$"), ("²", "$^2$"), ("η", "$\\eta$"), ("λ", "$\\lambda$"),
        ("′", "$^{\\prime}$"), ("₀", "$_0$"), ("ℓ", "$\\ell$"), ("≠", "$\\neq$"), ("≤", "$\\leq$"),
        ("2ⁿ", "$2^n$"), ("2ᵏ", "$2^k$"), ("ⁿ", "$^n$"), ("ᵏ", "$^k$"), ("⊕", "$\\oplus$"), ("↔", "$\\leftrightarrow$"), ("₁", "$_1$"), ("₂", "$_2$"),
        ("∅", "$\\emptyset$"), ("×", "$\\times$")]


def esc(s):
    for x in "&%#_":
        s = s.replace(x, "\\" + x)
    for x, y in MATH:
        s = s.replace(x, y)
    return s


def inline(s):
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", s):
        if part.startswith("**"):
            out.append("\\textbf{%s}" % esc(part[2:-2]))
        elif part.startswith("`"):
            out.append("\\texttt{%s}" % part[1:-1].replace("_", "\\_\\allowbreak{}"))
        else:
            out.append(esc(part))
    return "".join(out)


def to_tex(md):
    out, inlist = [], False
    for ln in md.split("\n"):
        if not ln.strip():
            continue
        if inlist and not ln.startswith("- "):
            out.append("\\end{itemize}")
            inlist = False
        if ln.startswith("## "):
            out.append("\\subsection*{%s}" % inline(ln[3:]))
        elif ln.startswith("# "):
            out += ["\\section*{%s}" % inline(ln[2:].strip()), "\\addcontentsline{toc}{section}{%s}" % inline(ln[2:].strip())]
        elif ln.startswith("- "):
            if not inlist:
                out.append("\\begin{itemize}")
                inlist = True
            out.append("\\item " + inline(ln[2:]))
        else:
            out.append(inline(ln))
    if inlist:
        out.append("\\end{itemize}")
    return out


spec = importlib.util.spec_from_file_location("um_guarda_v415", CAND)
M = importlib.util.module_from_spec(spec)
sys.modules["um_guarda_v415"] = M
spec.loader.exec_module(M)
bad = 0
for lang, p in (("pt", sys.argv[1]), ("en", sys.argv[2])):
    md = open(p, encoding="utf-8").read().replace("\r\n", "\n")
    tex = to_tex(md)
    non_latin = sorted({c for c in "".join(tex) if ord(c) > 0x17F and c not in "–—’“”"})
    if non_latin:
        print(lang, "SIMBOLO SEM FORMA LATEX:", non_latin)
        bad += 1
    t = M._v412_travessia("artigo:" + lang, list(tex), "tex")
    print(lang, "artigo: unidades", t.get("n_unidades"), "violacoes", len(t["violacoes"]))
    for v in t["violacoes"]:
        print("   ", v)
    bad += len(t["violacoes"])
    lines = [re.sub(r"\*\*|`", "", re.sub(r"^- ", "", x)) for x in md.split("\n") if x.startswith("- ")]
    r = M._v412_travessia("registro:teste_" + lang, {"corpo": {"diz": ["[REAL] " + x for x in lines], "limites": [], "nao_diz": [], "erratas": [],
                                                               "leituras_do_operador": [], "extras": {}}, "veredito": "TGL_STONES_V415__TEST__GATE_UNMOVED"})
    print(lang, "registro: unidades", r.get("n_unidades"), "violacoes", len(r["violacoes"]))
    for v in r["violacoes"]:
        print("   ", v)
    bad += len(r["violacoes"])
sys.exit(0 if bad == 0 else 2)

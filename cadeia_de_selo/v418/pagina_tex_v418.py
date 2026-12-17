# -*- coding: utf-8 -*-
"""pagina_tex_v418.py -- the conversion of a page (Markdown) into the LaTeX lines of the article, and the gate of the page. One place, used by
the generator of the candidate (gerar_candidato_v418.py) and by the checker (conferir_pagina_v418.py), so the two never diverge.

The conversion is the one of the v417 generator, extended; on a page the v417 converter accepted it gives the same lines (proved by
provar_conversor_v418.py on the four pages of the v417). What the v418 adds, because its pages carry formulas:
  * a power written with '^' outside a code span becomes a text superscript: 2^n, (2n + 1)^k, 2^(4w), 2^|S|, x^{1/2}. The exponent is a run
    of letters and digits, |S|, or one group in parentheses or braces without an inner group (the delimiters are dropped);
  * a brace outside a code span is printed as a brace;
  * a code span may carry the symbols of the table (they go in math mode inside \\texttt) and the characters { } & % # ^ (escaped);
  * more symbols in the table (subscripts, the sum, the composition, <, >).
What a page may never contain: a backslash, a dollar sign, a tilde; a `{NAME}` in capitals left in the final page (it is a placeholder of
the counts, allowed in a draft); a '^' that is not a power as above; a symbol the table does not know."""
import re

MATH_V417 = [("θ\\_M", "$\\theta_M$"), ("≥", "$\\geq$"), ("‖", "$\\|$"), ("III₁", "III$_1$"), ("τ★", "$\\tau$$\\star$"), ("|φ|", "$|\\varphi|$"),
             ("φ", "$\\varphi$"),
             ("β", "$\\beta$"), ("α", "$\\alpha$"), ("Λ", "$\\Lambda$"), ("→", "$\\rightarrow$"), ("−", "$-$"), ("·", "$\\cdot$"), ("²", "$^2$"), ("³", "$^3$"),
             ("η", "$\\eta$"),
             ("λ", "$\\lambda$"), ("′", "$^{\\prime}$"), ("₀", "$_0$"), ("ℓ", "$\\ell$"), ("≠", "$\\neq$"), ("≤", "$\\leq$"),
             ("2ⁿ", "$2^n$"), ("2ᵏ", "$2^k$"), ("ⁿ", "$^n$"), ("ᵏ", "$^k$"), ("⊕", "$\\oplus$"), ("↔", "$\\leftrightarrow$"), ("₁", "$_1$"), ("₂", "$_2$"),
             ("∅", "$\\emptyset$"), ("×", "$\\times$"), ("¬", "$\\neg$"), ("∧", "$\\wedge$"), ("½", "$\\tfrac12$"), ("⅙", "$\\tfrac16$"),
             ("√n", "$\\sqrt{n}$"), ("√", "$\\surd$"), ("ρ", "$\\rho$"), ("Ω", "$\\Omega$"), ("ω", "$\\omega$")]
MATH_V418 = [("Φ⁺", "$\\Phi^{+}$"), ("Φ", "$\\Phi$"), ("∂", "$\\partial$"), ("κ", "$\\kappa$"), ("τ", "$\\tau$"), ("Δ", "$\\Delta$"), ("δ", "$\\delta$"),
             ("ε", "$\\varepsilon$"), ("π", "$\\pi$"), ("σ", "$\\sigma$"), ("θ", "$\\theta$"), ("γ", "$\\gamma$"), ("μ", "$\\mu$"), ("ν", "$\\nu$"),
             ("ψ", "$\\psi$"), ("Ψ", "$\\Psi$"), ("Σ", "$\\Sigma$"), ("ħ", "$\\hbar$"), ("ℝ", "$\\mathbf{R}$"), ("ℂ", "$\\mathbf{C}$"), ("ℕ", "$\\mathbf{N}$"),
             ("∘", "$\\circ$"), ("∑", "$\\sum$"), ("⊆", "$\\subseteq$"), ("∈", "$\\in$"), ("∨", "$\\vee$"), ("∀", "$\\forall$"), ("∃", "$\\exists$"),
             ("⊗", "$\\otimes$"), ("⊥", "$\\perp$"), ("∞", "$\\infty$"), ("≈", "$\\approx$"), ("±", "$\\pm$"), ("†", "$^{\\dagger}$"), ("⟺", "$\\Leftrightarrow$"),
             ("⟹", "$\\Rightarrow$"), ("⇒", "$\\Rightarrow$"), ("⇔", "$\\Leftrightarrow$"), ("↦", "$\\mapsto$"), ("∩", "$\\cap$"), ("∪", "$\\cup$"),
             ("ᵗ", "$^t$"), ("ʲ", "$^j$"), ("ᴶ", "$^J$"), ("ᵐ", "$^m$"), ("ʷ", "$^w$"), ("⁺", "$^{+}$"), ("⁻", "$^{-}$"), ("¹", "$^1$"), ("⁴", "$^4$"),
             ("ₓ", "$_x$"), ("ⱼ", "$_j$"), ("ᵢ", "$_i$"), ("ₖ", "$_k$"), ("ₙ", "$_n$"), ("₃", "$_3$"), ("₄", "$_4$"), ("₊", "$_{+}$"), ("₋", "$_{-}$"),
             ("Γ", "$\\Gamma$"), ("Π", "$\\Pi$"), ("ξ", "$\\xi$"), ("⟨", "$\\langle$"), ("⟩", "$\\rangle$"), ("⟪", "$\\langle\\!\\langle$"),
             ("⟫", "$\\rangle\\!\\rangle$"), ("⊓", "$\\sqcap$"), ("⊔", "$\\sqcup$"), ("𝓡", "$\\mathcal{R}$"), ("𝓓", "$\\mathcal{D}$"), ("𝓣", "$\\mathcal{T}$"),
             ("ᴴ", "$^{H}$"), ("ᵀ", "$^{T}$"), ("ᗮ", "$^{\\perp}$"),
             ("<", "$<$"), (">", "$>$")]
MATH = MATH_V417 + MATH_V418
MATH_CODE = [(x, y) for x, y in MATH if all(ord(c) > 0x7F for c in x)]
PRE = [("ρ̄", "")]                      # a letter with a combining mark: taken before the table reads the letter alone
POS = [("", "$\\bar{\\rho}$"), ("", "\\textsuperscript{"), ("", "}")]
ALLOWED_PLAIN = "–—’“”"
SUP = re.compile(r"\^(?:\(([^()]*)\)|\{([^{}]*)\}|(\|[A-Za-z]+\|)|([A-Za-z0-9]+))")
PLACEHOLDER = re.compile(r"\{[A-Z][A-Z_0-9]*\}")
READING = {"pt": "Leitura [INPUT/ONTO]: ", "en": "Reading [INPUT/ONTO]: "}


def esc(s, tabela=MATH):
    s = SUP.sub(lambda m: "" + next(g for g in m.groups() if g is not None) + "", s)
    for x, y in (("{", "\\{"), ("}", "\\}")):
        s = s.replace(x, y)
    for x in "&%#_":
        s = s.replace(x, "\\" + x)
    for x, y in PRE:
        s = s.replace(x, y)
    for x, y in tabela:
        s = s.replace(x, y)
    for x, y in POS:
        s = s.replace(x, y)
    return s


def code(s):
    for x, y in (("{", "\\{"), ("}", "\\}"), ("&", "\\&"), ("%", "\\%"), ("#", "\\#"), ("^", "\\textasciicircum{}")):
        s = s.replace(x, y)
    s = s.replace("_", "\\_\\allowbreak{}")
    for x, y in PRE + MATH_CODE + POS[:1]:
        s = s.replace(x, y)
    return s


def inline(s, tabela=MATH):
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", s):
        if part.startswith("**"):
            out.append("\\textbf{%s}" % esc(part[2:-2], tabela))
        elif part.startswith("`"):
            out.append("\\texttt{%s}" % code(part[1:-1]))
        else:
            out.append(esc(part, tabela))
    return "".join(out)


def to_tex(md, tabela=MATH):
    out, inlist, title = [], False, None
    for ln in md.split("\n"):
        if not ln.strip():
            continue
        if inlist and not ln.startswith("- "):
            out.append("\\end{itemize}")
            inlist = False
        if ln.startswith("## "):
            out.append("\\subsection*{%s}" % inline(ln[3:], tabela))
        elif ln.startswith("# "):
            title = ln[2:].strip()
            out += ["\\section*{%s}" % inline(title, tabela), "\\addcontentsline{toc}{section}{%s}" % inline(title, tabela)]
        elif ln.startswith("- "):
            if not inlist:
                out.append("\\begin{itemize}")
                inlist = True
            out.append("\\item " + inline(ln[2:], tabela))
        else:
            out.append(inline(ln, tabela))
    if inlist:
        out.append("\\end{itemize}")
    return out, title


def sem_forma(tex_lines):
    """The characters the converted lines still carry and pdflatex has no glyph for."""
    return sorted({c for c in "".join(tex_lines) if ord(c) > 0x17F and c not in ALLOWED_PLAIN})


def problemas(md, final=False, lingua="pt"):
    """The gate of a page: a list of (line number, what, sample). Empty = the page converts to LaTeX lines the article can compile."""
    probs = []
    for i, ln in enumerate(md.split("\n"), 1):
        if ln.count("`") % 2:
            probs.append((i, "odd number of backticks", ln[:80]))
            continue
        if ln.count("**") % 2:
            probs.append((i, "odd number of bold marks", ln[:80]))
        for j, part in enumerate(re.split(r"(`[^`]+`)", ln)):
            if j % 2:
                bad = sorted({c for c in part[1:-1] if c in "\\$~"})
                left = sem_forma([code(part[1:-1])])
                if bad or left:
                    probs.append((i, "code span: " + " ".join(bad + left), part[:80]))
            else:
                src = part if final else PLACEHOLDER.sub("", part)
                bad = sorted({c for c in src if c in "\\$~"}) + (["^"] if "^" in SUP.sub("", src) else [])
                left = sem_forma([esc(src)])
                for c in bad + left:
                    k = src.find(c)
                    probs.append((i, "text: " + c, src[max(0, k - 30):k + 30]))
        m = re.match(r"(Leitura|Reading) \[", ln)
        if m and not ln.startswith(READING[lingua]):
            probs.append((i, "a reading line not marked [INPUT/ONTO]", ln[:60]))
    if final and PLACEHOLDER.search(md):
        probs.append((0, "a placeholder was left unfilled", ""))
    return probs

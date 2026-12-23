# -*- coding: utf-8 -*-
"""remendo_txt.py -- the anchored pieces of the patch of _tex_to_txt (the converter of the article to TXT), as data: (id, old, new). Each old text
occurs exactly once inside the function in the sealed v418 um.py, and the pieces do not overlap. The bench (medir_fidelidade_do_txt.py) applies
them to the sealed function and measures; the derivador of the chain carries the same texts into the generator of the candidate."""

EDITS = []

# (1) the exponent written outside math mode
_ANC1 = r'''        t = _re.sub(r"\\(?:textbf|textit|emph|texttt|textsf|textrm|mathrm|text|mbox|"'''
EDITS.append(("txt_expoente", _ANC1,
              r'''        t = _re.sub(r"\\textsuperscript\{([^{}]*)\}", lambda mm: "^" + (mm.group(1) if len(mm.group(1)) == 1 else "(" + mm.group(1) + ")"), t)'''
              + "\n" + _ANC1))

# (2) the macros of the article itself, the name of a term, and a function name right before another command
_ANC2 = r'''    for _cmd, _sym in (("neq", "≠"), ("to", "→"), ("rightarrow", "→"),'''
EDITS.append(("txt_macros_nomes_e_funcoes", _ANC2,
              r'''    # a line break glued to a word, or followed by a blank, is a line break (not the command of that name, nor a blank after a bar)
    t = _re.sub(r"(?<!\\)\\\\(?=[A-Za-z \t])", "\n", t)
    # the control symbols read as the PDF shows them: the accent of a letter (on the dotless i and on any letter), the caret, the number sign
    # and the ampersand written in text, the bars of the norm; the spacing of a formula is not text (the empty group keeps two commands apart)
    import unicodedata as _ud
    t = _re.sub(r"(?<!\\)\\'(?:\{\\i\}|\\i(?![A-Za-z])(?:\{\})?)", "í", t)
    _cmb = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303"}
    t = _re.sub(r"(?<!\\)\\(['`^\"~])(?:\{([A-Za-z])\}|([A-Za-z]))",
                lambda mm: _ud.normalize("NFC", (mm.group(2) or mm.group(3)) + _cmb[mm.group(1)]), t)
    _cs = {"^{}": "^", "#": "#", "&": "&", "|": "‖", ";": " ", "!": "{}"}
    t = _re.sub(r"(?<!\\)\\(\^\{\}|[#&|;!])", lambda mm: _cs[mm.group(1)], t)
    # the marks of the article itself read as the PDF shows them: the mark of the statute, of the literature and of the kernel, with their
    # brackets; their definition, repeated inside the body, prints nothing
    t = _re.sub(r"\\(?:providecommand|newcommand|renewcommand)\*?\s*\{\\[A-Za-z@]+\}(?:\[\d\])?\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}", "", t)
    t = _re.sub(r"\\statusmk(?![A-Za-z])\s*\{((?:[^{}]|\{[^{}]*\})*)\}", r"{}[\1]", t)
    t = _re.sub(r"\\knownmk(?![A-Za-z])\s*(?=\{)", "{}[KNOWN] ", t)
    t = _re.sub(r"\\kernelmk(?![A-Za-z])\s*(?=\{)", "{}[KERNEL] ", t)
    # the permission to break a line inside a name is not a blank: the name of a term stays whole, as it is written in the kernel; nor are the
    # upright switch inside an index and the blank written before an index: the index stays on its letter
    t = _re.sub(r"(\\[A-Za-z@]+)\\(?:allowbreak|rm)(?![A-Za-z])(?:\{\})?[ \t]*", r"\1{}", t)   # after another command, the empty group keeps the two apart
    t = _re.sub(r"\\allowbreak(?![A-Za-z])(?:\{\})?[ \t]*", "", t)
    t = _re.sub(r"\\rm(?![A-Za-z])[ \t]*", "", t)
    t = _re.sub(r"(?<=\S) +(?=[_^]\{)", "", t)
    # a function name right before another command keeps its name and a blank ("\ker\mathcal{D}" and "\log\cosh" read as nothing)
    _fns = r"arcsin|arccos|arctan|sinh|cosh|tanh|sech|sin|cos|tan|log|ln|exp|det|dim|ker|min|max|lim|arg"
    t = _re.sub(r"\\(" + _fns + r")(?![A-Za-z])(?=\\(?:math[a-z]+|" + _fns + r")(?![A-Za-z]))", r"\1 ", t)
''' + _ANC2))

# (3) the signs that had no entry in the table
_ANC3 = r'''("hbar", "ℏ")):'''
EDITS.append(("txt_sinais", _ANC3,
              r'''("hbar", "ℏ"),
                       # the signs the article uses that had no entry and were dissolved into a blank (the root, the star of the clock, the
                       # brackets of the state, the connectives of the clause, the sums and products of spaces, the prime of the commutant,
                       # the caret written in text): each reads in the TXT as in the PDF
                       ("eta", "η"), ("zeta", "ζ"), ("iota", "ι"), ("star", "★"), ("ast", "∗"), ("dagger", "†"), ("prime", "′"),
                       ("langle", "⟨"), ("rangle", "⟩"), ("lVert", "‖"), ("rVert", "‖"), ("Vert", "‖"), ("lfloor", "⌊"), ("rfloor", "⌋"),
                       ("neg", "¬"), ("lnot", "¬"), ("vee", "∨"), ("wedge", "∧"), ("oplus", "⊕"), ("otimes", "⊗"), ("odot", "⊙"),
                       ("rtimes", "⋊"), ("sqcup", "⊔"), ("sqcap", "⊓"), ("bigsqcup", "⨆"), ("setminus", "∖"), ("circ", "°"), ("surd", "√"),
                       ("equiv", "≡"), ("propto", "∝"), ("simeq", "≃"), ("cong", "≅"), ("succeq", "⪰"), ("lesssim", "≲"), ("gtrsim", "≳"),
                       ("gg", "≫"), ("mp", "∓"), ("notin", "∉"), ("ni", "∋"), ("supset", "⊃"), ("Longrightarrow", "⟹"),
                       ("xrightarrow", "→"), ("ldots", "…"), ("dots", "…"), ("cdots", "⋯"), ("angle", "∠"), ("sharp", "♯"),
                       ("natural", "♮"), ("blacksquare", "■"), ("Box", "□"), ("checkmark", "✓"), ("textasciicircum", "^")):'''))

# (8) the sign of "of the order of": the table wrote it as the tie of TeX, which the last lines of the function turn into a blank
EDITS.append(("txt_da_ordem_de", r'''("sim", "~")''', r'''("sim", "∼")'''))

# (4) the accents of a letter
_ANC4 = r'''    t = _re.sub(r"\\math(?:rm|bf|it|sf|bb|frak)\s*\{([^{}]*)\}", r"\1", t)'''
EDITS.append(("txt_acentos", _ANC4, _ANC4 + "\n" +
              r'''    # the accent of a letter stays on it (the mean density is not the density); over more than one character, the name and the argument
    _acc = {"hat": "\u0302", "bar": "\u0304", "tilde": "\u0303", "dot": "\u0307", "overline": "\u0305"}

    def _acento(mm):
        a = mm.group(2) if mm.group(2) is not None else mm.group(3)
        return a + _acc[mm.group(1)] if len(a) == 1 else mm.group(1) + "(" + a + ")"
    t = _re.sub(r"\\(hat|bar|tilde|dot|overline)(?![A-Za-z])\s*(?:\{([^{}]*)\}|([^\s{}\\]))", _acento, t)'''))

# (5) the fractions: one rule for all (braces inside, no braces, a sum in the numerator or in the denominator)
_ANC5 = r"""    t = _re.sub(r"\\[td]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"(\1/\2)", t)
    t = _re.sub(r"\\[td]?frac\s*(\d)\s*(\d)", r"\1/\2", t)"""
EDITS.append(("txt_fracoes", _ANC5,
              r"""    #     the numerator and the denominator may have braces inside or come without braces, and a sum in either of them stays grouped
    def _grupo(a):
        d = 0
        for ch in a:
            d += (ch in "({") - (ch in ")}")
            if d == 0 and ch in "+-−±∓ ":
                return "(" + a + ")"
        return a

    def _fracao(mm):
        a = mm.group(1) if mm.group(1) is not None else mm.group(2)
        b = mm.group(3) if mm.group(3) is not None else mm.group(4)
        if mm.group(1) is None and mm.group(3) is None and a.isdigit() and b.isdigit():
            return a + "/" + b
        return "(" + _grupo(a) + "/" + _grupo(b) + ")"
    _fa = r"(?:\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}|([^\s{}\\]))"
    for _ in range(3):
        t = _re.sub(r"\\[td]?frac(?![A-Za-z])\s*" + _fa + r"\s*" + _fa, _fracao, t)"""))

# (6) the function names that had no entry
_ANC6 = r'''"sin", "cos", "tan", "log", "ln", "exp", "det", "dim", "ker"):'''
EDITS.append(("txt_min_max_lim_arg", _ANC6, r'''"sin", "cos", "tan", "log", "ln", "exp", "det", "dim", "ker", "min", "max", "lim", "arg"):'''))

# (7) the radicand of more than one character
_ANC7 = r"""    t = _re.sub(r"\^\{([^{}]{2,})\}", r"^(\1)", t)"""
EDITS.append(("txt_radicando", _ANC7,
              r"""    def _radicando(mm):   # the radicand of more than one character stays grouped, as the exponent below; one group already between parentheses stays as it is
        a = mm.group(1)
        s = a.replace("{", "").replace("}", "")
        if len(s) <= 1:
            return "√" + a
        if s[0] == "(":
            d = 0
            for i, ch in enumerate(s):
                d += (ch == "(") - (ch == ")")
                if d == 0:
                    break
            if i == len(s) - 1:
                return "√" + a
        return "√(" + a + ")"
    t = _re.sub(r"√\s*\{((?:[^{}]|\{[^{}]*\})*)\}", _radicando, t)
""" + _ANC7))

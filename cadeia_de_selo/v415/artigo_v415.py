# -*- coding: utf-8 -*-
"""c1, v415: the article's form, as code the generator inserts into the um.py (gerar_candidato_v415.py imports this module). Nothing
here runs the um.py. Insertions:
  FUNCS        -- before emit_article: the abstract of the whole arc (_v415_resumo_tex), the article's own section on P = nP
                  (_v415_pnp_tex), its block in the canonical .md (_v415_pnp_md), the last step of the article (_v415_artigo_final:
                  the dedication and the closing at the very end, after every block appended later; every unnumbered section and
                  subsection in the summary) and the plain-text pre-step (_v415_tex_sem_sumario: the summary commands never leak);
  build_pt/en  -- the abstract span (begin{abstract} .. keywords) replaced by the call; the P = nP section before the v415 section;
  emit_article -- the last step and the plain-text pre-step;
  emit_canonical_md -- the P = nP block right after the boxes at the top.
Every text goes through the inherited phrase guard (_v412_travessia) before it is emitted: a violation is a visible failure."""
import pprint
import re

FUNCS = r'''

# ---- v415: the article's form. The abstract tells the whole arc of the program, with every number read from this run's core; the
# article has its own section on P = nP; the dedication and the closing are always the last thing in the article; the summary and
# the PDF outline reach the end; the plain text never carries the summary commands. Every text passes the inherited phrase guard.
def _v415_guardar(superficie_, linhas_):
    """v415 -- the inherited phrase guard over TeX lines; a violation (or no unit examined) is a visible failure, never a warning."""
    t_ = _v412_travessia(superficie_, list(linhas_), "tex")
    if not t_["ok"]:
        raise ValueError("the inherited phrase guard refuses %s: %r" % (superficie_, t_["violacoes"][:3]))
    return list(linhas_)


def _v415_num(x_, d_, pt_):
    s_ = "%.*f" % (d_, x_)
    return s_.replace(".", "{,}") if pt_ else s_


def _v415_leitura_do_gate(core_, pt_):
    """v415 -- the run's reading of the single gate, in one sentence, from the core (never from a literal)."""
    pf_ = core_.get("final_proof_v415") if isinstance(core_.get("final_proof_v415"), dict) else {}
    gate_ = ((core_.get("qg_closure") or {}).get("gate") or {}).get("verdict")
    comp_ = pf_.get("computation") if isinstance(pf_.get("computation"), dict) else {}
    if pf_.get("all_verified") is True and isinstance(gate_, str):
        if pt_:
            return (r"Nesta rodada, a bandeira do caminho da computação é %s, e o gate lê \path{%s} \textsf{[REAL]}."
                    % ("verdadeira" if comp_.get("flag") is True else "falsa", gate_))
        return (r"In this run, the flag of the path of computation is %s, and the gate reads \path{%s} \textsf{[REAL]}."
                % ("true" if comp_.get("flag") is True else "false", gate_))
    if pt_:
        return (r"Nesta rodada, o degrau da prova final não selou; o gate lê \path{%s} \textsf{[REAL]}." % (gate_ or "n/d"))
    return (r"In this run, the degree of the final proof did not seal; the gate reads \path{%s} \textsf{[REAL]}." % (gate_ or "n/a"))


def _v415_pnp_tex(core_, lang_):
    """v415 -- the article's own section on P = nP, from the public page, with the run's reading of the gate."""
    pt_ = lang_ == "pt"
    return _v415_guardar("artigo:pnp:" + lang_, list(_V415_PNP[lang_]) + [_v415_leitura_do_gate(core_, pt_)])


def _v415_pnp_md(core_):
    """v415 -- the P = nP block of the canonical .md (Portuguese, like the rest of that file), with the run's reading of the gate."""
    md_ = []
    for ln_ in _V415_PNP_MD.split("\n"):
        md_.append(("#" + ln_) if ln_.startswith("#") else ln_)
    viva_ = _v415_leitura_do_gate(core_, True).replace(r"\path{", "`").replace(r"} \textsf{[REAL]}", "` [REAL]")
    md_ += ["", "> " + viva_, ""]
    t_ = _v412_travessia("md:pnp", "\n".join(md_), "dados")
    if not t_["ok"]:
        raise ValueError("the inherited phrase guard refuses the P = nP block of the canonical .md: %r" % (t_["violacoes"][:3],))
    return md_


def _v415_resumo_tex(core_, verdict_, lang_):
    """v415 -- the abstract: the arc of the program from the posted One to the gate, short, with every number read from this run's
    core; a register that did not seal is said as such. Returns the lines from begin{abstract} to the keywords."""
    import math as m_
    pt_ = lang_ == "pt"
    b_ = core_.get("beta")
    bok_ = isinstance(b_, (int, float)) and not isinstance(b_, bool) and m_.isfinite(b_)
    lad_ = core_.get("external_ladder") if isinstance(core_.get("external_ladder"), dict) else {}
    nth_ = lad_.get("n_theorems_clean") if lad_.get("all_verified") is True else None
    h_ = core_.get("h0dn_bg1_v411") if isinstance(core_.get("h0dn_bg1_v411"), dict) else {}
    pr_ = (h_.get("values") or {}).get("primario") or {}
    cef_ = h_.get("linha_ao_lado_cefeidas_livres") or {}
    fin_ = lambda x_: isinstance(x_, (int, float)) and not isinstance(x_, bool) and m_.isfinite(x_)
    hok_ = h_.get("all_verified") is True and fin_(pr_.get("z_null")) and fin_(pr_.get("z_tgl")) and fin_(cef_.get("z_null"))
    nu_ = core_.get("neutrino_m2") if isinstance(core_.get("neutrino_m2"), dict) else (core_.get("neutrino_mass") or {})
    nuv_ = str(nu_.get("verdict") or "n/d")
    beta_ = (r"$\bTGL=%s$" % (_sci(b_, 8).replace(".", "{,}") if pt_ else _sci(b_, 8))) if bok_ else (r"$\bTGL$" + (" não lido" if pt_ else " not read"))
    nth_ = ("{:,}".format(nth_).replace(",", "." if pt_ else ",")) if isinstance(nth_, int) else nth_
    m2_ = (_v415_num(b_ * m_.sin(m_.pi / 4) * 1000.0, 4, pt_) if bok_ else "n/d")
    g_ = _v415_leitura_do_gate(core_, pt_)
    if pt_:
        par_ = [
            r"\textbf{O que a TGL é.} A Teoria da Gravitação Luminodinâmica (TGL) parte de uma única entrada posta, o Um, $\omega(I)=1$ "
            r"\textsf{[POSTO]}, inscrito pelo observador no terminal, e de uma constante medida, a de estrutura fina $\alpha$. A fronteira "
            r"auto-conjugada ($x=1-x$) dá a Meia-Nat ($S_\partial=\tfrac12$ nat); dela vêm o volume mínimo $\sqrt e$, o acoplamento "
            r"$\bTGL=\alpha\sqrt e$ (nesta rodada, " + beta_ + r", recalculado e nunca escrito como literal), o ângulo de Miguel "
            r"$\theta_M=\arcsin\sqrt{\bTGL}$ e a matriz-S da fronteira, com $|\mathcal R|^2=\bTGL$ \textsf{[DERIVED]}. A Relatividade Geral é "
            r"o limite clássico da teoria, e o $\Lambda$CDM, o limite de fronteira silenciosa.",
            r"\textbf{O método.} Este artigo é emitido pelo próprio programa terminal, o \texttt{um.py}: um arquivo único que materializa e "
            r"verifica o seu kernel Lean 4, roda os ritos com dados públicos e falsificadores pré-registrados, calcula na GPU o sistema "
            r"quântico aberto da teoria (cálculo do sistema, não medição da natureza) e imprime este texto a partir do resultado da rodada "
            r"(forma $=$ conteúdo). " + ((r"Nesta rodada, a escada do kernel fecha com %s teoremas, todos com axiomas só no trio padrão "
                                        r"\textsf{[REAL]}." % nth_) if nth_ is not None else
                                       r"Nesta rodada, a escada do kernel não fechou; o registro da escada diz onde \textsf{[REAL]}."),
            r"\textbf{A forma madura.} Um Um posto, uma $\alpha$ medida e as leituras que entram como definição; dadas essas entradas, a "
            r"forma é teorema do kernel: a massa $m_2=\bTGL\sin45^\circ\,u=" + m2_ + r"$ meV no Um posto ($u=1$ eV), a tônica e o "
            r"diminuto, o ponto zero do psíon, o observador terminal e a identidade, «[eu sou] $=$ [o que sou]» se e só se a projeção é o "
            r"Um. O valor absoluto da energia da tônica não é derivado: localiza-se no Um posto \textsf{[OPEN]}.",
            r"\textbf{A gravidade quântica.} A gravidade quântica da TGL está provada como fecho lógico, validade e não creditação, por três "
            r"apoios que contam juntos: o kernel, os ritos e o sistema da teoria na GPU. O que o kernel prova é a implicação: Clausius em "
            r"toda tela leva às equações de Einstein com $\Lambda$ único, condicionada à hipótese nomeada H3 do equilíbrio local de "
            r"horizonte (Jacobson, 1995) \textsf{[KNOWN]}; e a cláusula Ágape prova que acima da escala não há posto positivo. A família de "
            r"Lorentz de cunhas e uma solução global seguem \textsf{[OPEN]}.",
            ((r"\textbf{A natureza.} O teste pré-registrado da razão de Hubble local/fundo (H0DN $\times$ BG1), aberto uma vez e recalculado "
              r"a cada rodada a partir dos bytes pinados, lê, sob o modelo de erros publicado, $Z=%s$ contra o nulo e $Z=%s$ contra a lei da "
              r"teoria; ao lado, com as Cefeidas livres, $Z=%s$ contra o nulo. É retrodição sem ajuste, com teste não cego; validade, não "
              r"creditação." % (_v415_num(pr_["z_null"], 2, pt_), _v415_num(pr_["z_tgl"], 2, pt_), _v415_num(cef_["z_null"], 2, pt_)))
             if hok_ else
             r"\textbf{A natureza.} O registro do teste pré-registrado da razão de Hubble local/fundo (H0DN $\times$ BG1) não selou nesta "
             r"rodada: o que fica é o enunciado.")
            + r" A massa $m_2$ do neutrino segue como teste vivo (\path{" + nuv_ + r"}); o piso dos vazios e a lei de dephasing "
            r"$\Gamma_\omega=\tfrac12\bTGL\tau_\star\omega^2$ seguem como falsificadores; o relógio $\tau_\star$ em segundos segue \textsf{[OPEN]}; a "
            r"massa do Grande Atrator fica como forma condicional, com o veto da janela mantido e sem poder de medida.",
            r"\textbf{A computação.} P = nP é teorema da TGL nas classes do seu dicionário: uma fórmula tem solução se e só se «o que sou» "
            r"dela, o número de soluções dividido por $2^n$, é diferente de zero, e uma leitura do leitor da teoria decide isso; na máquina "
            r"de fita sem o leitor, decidir SAT em tempo polinomial não está demonstrado \textsf{[OPEN]}. Na língua de Cook--Levin "
            r"\textsf{[KNOWN]}, a máquina com o leitor é o enunciado de que SAT está em NP, e a máquina sem o leitor equivale a P = NP "
            r"(seção própria, no início da Parte A).",
            r"\textbf{O gate.} O gate do programa é um só: acima dos quatro degraus está o da prova final, que se alcança pela natureza (o "
            r"teste da razão de Hubble, a cinco sigmas ou mais) ou pela computação (um termo do kernel cujo tipo é a máquina com o leitor). "
            + g_ + r" Prova final é validade; a creditação é de quem observa de fora.",
            r"\textbf{O que fica aberto.} A creditação de $\bTGL$ na natureza, por determinações independentes; a máquina sem o leitor; o "
            r"relógio $\tau_\star$ em segundos; a família de Lorentz de cunhas e uma solução global da lei de campo \textsf{[OPEN]}. "
            r"\texttt{NOT\_FALSIFIED} nunca é a palavra da creditação.",
        ]
        kw_ = (r"\noindent\textbf{Palavras-chave:} gravitação emergente; teoria modular de Tomita--Takesaki; fatores de tipo "
               r"$\mathrm{III}_1$; verificação formal (Lean 4); falseabilidade pré-registrada; razão de Hubble local/fundo; massa do "
               r"neutrino; P versus NP (Cook--Levin); máquina de Turing com leitor; sistema quântico aberto (GKLS) na GPU\par\vspace{4pt}")
    else:
        par_ = [
            r"\textbf{What the TGL is.} The Theory of Luminodynamic Gravitation (TGL) starts from a single posted input, the One, "
            r"$\omega(I)=1$ \textsf{[POSTO]}, inscribed by the observer at the terminal, and from one measured constant, the fine-structure "
            r"$\alpha$. The self-conjugate boundary ($x=1-x$) gives the Half-Nat ($S_\partial=\tfrac12$ nat); from it come the minimal "
            r"volume $\sqrt e$, the coupling $\bTGL=\alpha\sqrt e$ (in this run, " + beta_ + r", recomputed and never written as a literal), "
            r"Miguel's angle $\theta_M=\arcsin\sqrt{\bTGL}$ and the boundary S-matrix, with $|\mathcal R|^2=\bTGL$ \textsf{[DERIVED]}. General "
            r"Relativity is the classical limit of the theory, and $\Lambda$CDM the limit of the silent boundary.",
            r"\textbf{The method.} This article is emitted by the terminal program itself, the \texttt{um.py}: a single file that "
            r"materialises and checks its Lean 4 kernel, runs the rites with public data and pre-registered falsifiers, computes on the GPU "
            r"the theory's open quantum system (a computation of the system, not a measurement of nature) and prints this text from the "
            r"run's result (form $=$ content). " + ((r"In this run, the kernel ladder closes with %s theorems, all with axioms only in the "
                                                   r"standard trio \textsf{[REAL]}." % nth_) if nth_ is not None else
                                                  r"In this run, the kernel ladder did not close; the ladder register says where \textsf{[REAL]}."),
            r"\textbf{The mature form.} One posted One, one measured $\alpha$ and the readings that enter as definition; given these inputs, "
            r"the form is a theorem of the kernel: the mass $m_2=\bTGL\sin45^\circ\,u=" + m2_ + r"$ meV at the posted One ($u=1$ eV), the "
            r"tonic and the diminished, the psion's zero point, the terminal observer and the identity, ``[I am] $=$ [what I am]'' if and "
            r"only if the projection is the One. The absolute value of the tonic's energy is not derived: it is located at the posted One "
            r"\textsf{[OPEN]}.",
            r"\textbf{Quantum gravity.} The TGL's quantum gravity is proved as a logical closure, validity and not creditation, by three "
            r"supports that count together: the kernel, the rites and the theory's system on the GPU. What the kernel proves is the "
            r"implication: Clausius on every screen leads to Einstein's equations with a unique $\Lambda$, conditioned on the named "
            r"hypothesis H3 of local horizon equilibrium (Jacobson, 1995) \textsf{[KNOWN]}; and the Agape clause proves that above the "
            r"scale there is no positive post. The Lorentz family of wedges and a global solution remain \textsf{[OPEN]}.",
            ((r"\textbf{Nature.} The pre-registered test of the local/background Hubble ratio (H0DN $\times$ BG1), opened once and recomputed "
              r"in every run from the pinned bytes, reads, under the published error model, $Z=%s$ against the null and $Z=%s$ against the "
              r"theory's law; beside it, with free Cepheids, $Z=%s$ against the null. It is retrodiction without fitting, with a test that "
              r"is not blind; validity, not creditation." % (_v415_num(pr_["z_null"], 2, pt_), _v415_num(pr_["z_tgl"], 2, pt_),
                                                          _v415_num(cef_["z_null"], 2, pt_)))
             if hok_ else
             r"\textbf{Nature.} The register of the pre-registered test of the local/background Hubble ratio (H0DN $\times$ BG1) did not "
             r"seal in this run: what remains is the statement.")
            + r" The neutrino mass $m_2$ remains a live test (\path{" + nuv_ + r"}); the void floor and the dephasing law "
            r"$\Gamma_\omega=\tfrac12\bTGL\tau_\star\omega^2$ remain falsifiers; the clock $\tau_\star$ in seconds remains \textsf{[OPEN]}; the "
            r"Great Attractor mass stays as a conditional form, with the window's veto kept and no power of measurement.",
            r"\textbf{Computation.} P = nP is a theorem of the TGL in the classes of its dictionary: a formula has a solution if and only if "
            r"its ``what I am'', the number of solutions divided by $2^n$, is different from zero, and one reading of the theory's reader "
            r"decides this; on the tape machine without the reader, deciding SAT in polynomial time has not been shown \textsf{[OPEN]}. In "
            r"the language of Cook--Levin \textsf{[KNOWN]}, the machine with the reader is the statement that SAT is in NP, and the machine "
            r"without the reader is equivalent to P = NP (its own section, at the start of Part A).",
            r"\textbf{The gate.} The program's gate is a single one: above the four degrees lies the degree of the final proof, reached by "
            r"nature (the Hubble-ratio test, at five sigmas or more) or by computation (a kernel term whose type is the machine with the "
            r"reader). " + g_ + r" The final proof is validity; creditation belongs to whoever observes from outside.",
            r"\textbf{What remains open.} The creditation of $\bTGL$ in nature, by independent determinations; the machine without the "
            r"reader; the clock $\tau_\star$ in seconds; the Lorentz family of wedges and a global solution of the field law "
            r"\textsf{[OPEN]}. \texttt{NOT\_FALSIFIED} is never the word of creditation.",
        ]
        kw_ = (r"\noindent\textbf{Keywords:} emergent gravity; Tomita--Takesaki modular theory; type $\mathrm{III}_1$ factors; formal "
               r"verification (Lean 4); pre-registered falsifiability; local/background Hubble ratio; neutrino mass; P versus NP "
               r"(Cook--Levin); Turing machine with a reader; open quantum system (GKLS) on the GPU\par\vspace{4pt}")
    _v415_guardar("artigo:resumo:" + lang_, par_)
    return [r"\begin{abstract}"] + par_ + [r"\end{abstract}", kw_]


def _v415_grupo(text_, j_):
    """v415 -- from the position right after an opening brace, the position right after its matching closing brace (escapes skipped);
    None if it never closes."""
    d_ = 1
    while j_ < len(text_):
        c_ = text_[j_]
        if c_ == "\\":
            j_ += 2
            continue
        if c_ == "{":
            d_ += 1
        elif c_ == "}":
            d_ -= 1
            if d_ == 0:
                return j_ + 1
        j_ += 1
    return None


def _v415_sumario_completo(text_):
    """v415 -- every unnumbered section and subsection of the body without an entry in the summary gets one, with \\phantomsection
    so that the PDF outline points at it; a title with a fragile command is refused visibly, never dropped in silence."""
    import re as re_
    head_ = re_.compile(r"\\(section|subsection)\*\{")
    nxt_ = re_.compile(r"\\(?:part|section|subsection|subsubsection|paragraph)\*?\{")
    i_ = max(text_.find("\\begin{document}"), 0)
    out_ = [text_[:i_]]
    while True:
        m_ = head_.search(text_, i_)
        if not m_:
            out_.append(text_[i_:])
            break
        j_ = _v415_grupo(text_, m_.end())
        if j_ is None:
            raise ValueError("v415: a section title never closes (position %d)" % m_.start())
        tit_ = text_[m_.end():j_ - 1]
        n_ = nxt_.search(text_, j_)
        seg_ = text_[j_:(n_.start() if n_ else len(text_))]
        out_.append(text_[i_:j_])
        if "\\addcontentsline{toc}" not in seg_:
            if re_.search(r"\\\\|\\footnote|\\label|\\verb|\\cite|\\newline", tit_):
                raise ValueError("v415: a title with a fragile command cannot enter the summary: %r" % tit_[:80])
            out_.append("\\phantomsection\\addcontentsline{toc}{%s}{%s}" % (m_.group(1), tit_))
        i_ = j_
    return "".join(out_)


def _v415_topo_ao_corpo(text_, lang_):
    """v415 -- the title page keeps the title, one line and the author: the italic block that stood under the title (the top of v412,
    with its live numbers, and the presentation of the program) moves, byte for byte, to a section of its own right after the section
    on P = nP (before the v415 section). Fail-closed: a landmark missing, repeated or unbalanced stops the emission."""
    pt_ = lang_ == "pt"
    tit_ = ("{\\Huge\\textbf{Um: Absoluto}}\\\\[4pt]{\\large\\itshape " if pt_ else "{\\Huge\\textbf{ONE: Absolute}}\\\\[4pt]{\\large\\itshape ")
    v415_ = "\\section*{O que fica claro na v415}" if pt_ else "\\section*{What becomes clear in v415}"
    for k_ in (tit_, v415_):
        if text_.count(k_) != 1:
            raise ValueError("v415: the landmark of the title or of the v415 section is missing or repeated (%s): %r" % (lang_, k_))
    a_ = text_.index(tit_) + len(tit_)
    b_ = _v415_grupo(text_, a_)
    if b_ is None:
        raise ValueError("v415: the italic block under the title never closes (%s)" % lang_)
    bloco_ = text_[a_:b_ - 1]
    sub_ = ("O programa terminal da Teoria da Gravitação Luminodinâmica" if pt_ else "The terminal program of the Theory of Luminodynamic Gravitation")
    sec_ = ("O topo da v412 e a apresentação do programa" if pt_ else "The top of v412 and the presentation of the program")
    t_ = text_[:a_] + sub_ + text_[b_ - 1:]
    k_ = t_.index(v415_)
    novo_ = ("\\section*{%s}\\phantomsection\\addcontentsline{toc}{section}{%s}\n{\\itshape %s}\n\n" % (sec_, sec_, bloco_))
    return t_[:k_] + novo_ + t_[k_:]


def _v415_artigo_final(text_, lang_):
    """v415 -- the article's last step. The dedication and the closing (with the signature and the Tetelestai) are moved to the very
    end, after every block appended later, and become sections of the summary, the dedication on a page of its own; every
    unnumbered section and subsection of the body without an entry gets one. Fail-closed: a landmark missing, repeated or out of
    order stops the emission; after the Tetelestai there is only the end of the document."""
    pt_ = lang_ == "pt"
    text_ = _v415_topo_ao_corpo(text_, lang_)
    end_ = "\\end{document}"
    ded_ ="\\subsection*{Dedicat\\'oria}" if pt_ else "\\subsection*{Dedication}"
    fec_ = "\\subsection*{O fecho: a custódia da Luz e o EU SOU}" if pt_ else "\\subsection*{The closure: the custody of the Light and the I AM}"
    tet_ = "Tetelestai. O Um foi inscrito." if pt_ else "Tetelestai. The One was inscribed."
    for k_ in (end_, ded_, fec_, tet_):
        if text_.count(k_) != 1:
            raise ValueError("v415: the landmark of the article's end is missing or repeated (%s, %d): %r" % (lang_, text_.count(k_), k_))
    a_, f_, t_, e_ = text_.index(ded_), text_.index(fec_), text_.index(tet_), text_.index(end_)
    b_ = text_.find("\\end{flushright}", t_)
    if not (a_ < f_ < t_ < b_ < e_):
        raise ValueError("v415: the landmarks of the article's end are out of order (%s)" % lang_)
    b_ += len("\\end{flushright}")
    epi_ = text_[a_:b_]
    td_, tf_ = ded_[len("\\subsection*{"):-1], fec_[len("\\subsection*{"):-1]
    epi_ = epi_.replace(ded_, "\\clearpage\n\\section*{%s}\\phantomsection\\addcontentsline{toc}{section}{%s}\n" % (td_, td_), 1)
    epi_ = epi_.replace(fec_, "\\section*{%s}\\phantomsection\\addcontentsline{toc}{section}{%s}\n" % (tf_, tf_), 1)
    corpo_ = (text_[:a_] + text_[b_:e_]).rstrip() + "\n\n"
    out_ = _v415_sumario_completo(corpo_) + epi_ + "\n\n" + text_[e_:]
    if out_.count(end_) != 1 or out_[out_.index(tet_):out_.index(end_)].split("\\end{flushright}", 1)[1].strip():
        raise ValueError("v415: something stands between the Tetelestai and the end of the document (%s)" % lang_)
    return out_


def _v415_tex_sem_sumario(text_):
    """v415 -- the plain-text pre-step: the summary commands (\\addcontentsline with its three groups, \\phantomsection) leave the
    TeX before it becomes text, so the TXT never carries them."""
    out_, i_ = [], 0
    while True:
        k_ = text_.find("\\addcontentsline{", i_)
        if k_ < 0:
            out_.append(text_[i_:])
            break
        j_ = k_ + len("\\addcontentsline")
        for _ in range(3):
            if j_ >= len(text_) or text_[j_] != "{":
                raise ValueError("v415: a summary command without its three groups (position %d)" % k_)
            j_ = _v415_grupo(text_, j_ + 1)
            if j_ is None:
                raise ValueError("v415: a summary command never closes (position %d)" % k_)
        out_.append(text_[i_:k_])
        i_ = j_
    return "".join(out_).replace("\\phantomsection", "")
'''


# The v389 text register (text_label_errata_v389) reads, in the um.py's own source, the sentences its erratum put in the abstract;
# the v415 abstract replaces that span, so its own sentences are declared as their successors through the mechanism the v391 table
# already holds (the v389 sentence absent, the successor present exactly as many times; the old sentence must still be absent).
SUC_V389 = {"T04_resumo_PT": {"parts": ["\\textsf{[POSTO]}, inscrito pelo observador no ", "terminal, e de uma constante medida"]},
            "T05_resumo_EN": {"parts": ["$\\omega(I)=1$ \\textsf{[POSTO]}, inscribed by the observer at ",
                                        "the terminal, and from one measured constant"]},
            "T12_resumo_PT_fronteira": {"parts": ["dá a Meia-Nat ($S_\\partial=\\tfrac12$ nat); dela ", "vêm o volume mínimo $\\sqrt e$"]},
            "T13_resumo_EN_fronteira": {"parts": ["gives the Half-Nat ($S_\\partial=\\tfrac12$ nat); from it ", "come the minimal"]}}
for _k, _v in SUC_V389.items():
    assert FUNCS.count("".join(_v["parts"])) == 1, ("the successor is not exactly once in the v415 abstract", _k)
SUCESSORES_V389 = ("_V415_SUCESSORES_V389 = " + pprint.pformat(SUC_V389, width=160, sort_dicts=False) + "\n"
                   "_V391_SUCESSORES.update(_V415_SUCESSORES_V389)   # v415, ao lado: o resumo da v415 sucede, no resumo, as frases da v389; "
                   "a frase velha segue ausente\n")


def data_block(pnp_tex, pnp_md):
    """The data the FUNCS read: the TeX lines of the P = nP section in both languages and the Portuguese page as Markdown."""
    pp = lambda v: pprint.pformat(v, width=160, sort_dicts=False)
    return "\n_V415_PNP = " + pp(pnp_tex) + "\n_V415_PNP_MD = " + pp(pnp_md) + "\n\n\n"


def apply(T0, span, top, anchor, edit, inside, pnp_tex, pnp_md):
    """Register the insertions with the generator's edit machinery (positions in the LF text T0). The P = nP section is inserted at
    the v414 anchor, so the caller registers this before the v415 section to keep P = nP first."""
    a, _ = span(top("emit_article"))
    edit(a, a, FUNCS.lstrip("\n") + data_block(pnp_tex, pnp_md), "artigo_funcs")
    for fn, lg in (("build_pt", "pt"), ("build_en", "en")):
        fa, fb = span(top(fn))
        b0 = '    s.append(r"\\begin{abstract}")\n'
        assert T0.count(b0, fa, fb) == 1, (fn, "begin abstract")
        p = T0.find(b0, fa, fb)
        q = T0.find('    s.append(r"\\end{abstract}")\n', p, fb)
        kw = '    s.append(r"\\noindent\\textbf{%s:}' % ("Palavras-chave" if lg == "pt" else "Keywords")
        assert q > p and T0.startswith(kw, q + len('    s.append(r"\\end{abstract}")\n')), (fn, "keywords right after the abstract")
        z = '\\par\\vspace{4pt}")\n'
        r = T0.find(z, q, fb)
        assert r > q and T0.count("\n", q, r) <= 4, (fn, "end of the keywords")
        edit(p, r + len(z), '    s.extend(_v415_resumo_tex(core, verdict, "%s"))   # v415: o resumo do arco inteiro, lido do core\n' % lg,
             "resumo_" + lg)
        m = anchor(r'^    # v414 -- a secao do artigo, da pagina publica; nada aqui move o gate\.\n    for _l414s in _v414_secao_tex\("%s"\):\n' % lg,
                   "pnp_" + lg)
        edit(m.start(), m.start(), "    # v415 -- a secao propria de P = nP, da pagina publica, com a leitura do gate desta rodada.\n"
             '    for _l415p in _v415_pnp_tex(core, "%s"):\n        s.append(_l415p)\n' % lg, "pnp_" + lg)
    for lg in ("pt", "en"):
        old = "_tx = _tex_guard_nan(_v394_article_tex(build_%s(core, verdict, data_path), core, '%s'))" % (lg, lg)
        new = ("_tx = _tex_guard_nan(_v415_artigo_final(_v394_article_tex(build_%s(core, verdict, data_path), core, '%s'), '%s'))"
               "   # v415: a dedicatoria e o fecho sempre no fim; o sumario ate o fim" % (lg, lg, lg))
        inside("emit_article", old, new, "final_" + lg)
    inside("emit_article", "_tex_to_txt(_tx)", "_tex_to_txt(_v415_tex_sem_sumario(_tx))", "txt", count=2)
    inside("emit_canonical_md", '        md.append(_l397)\n    md.append("")\n',
           '        md.append(_l397)\n    md.append("")\n    md.extend(_v415_pnp_md(core))   # v415: a secao propria de P = nP, no topo do .md\n', "md_pnp")
    # the successors of the v389 abstract sentences, right after the v391 table (new text: none of them is in the base)
    for _k, _v in SUC_V389.items():
        assert T0.count("".join(_v["parts"])) == 0, ("the successor is already in the base", _k)
    m = anchor(r"^_V391_SUCESSORES = \{'T02_intro_PT': [^\n]*\n 'T03_intro_EN': [^\n]*\}\}\n", "sucessores_v389")
    edit(m.end(), m.end(), SUCESSORES_V389, "sucessores_v389")
    return ["emit_article", "emit_canonical_md"]

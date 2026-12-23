# -*- coding: utf-8 -*-
"""montar_rascunho_R7_v419.py -- (gerencia c1, 21/12/2026, 01h0x; by hand) writes the drafts R7 of the page «O que fica claro na v419»
(PT and EN) from R6. The independent reading of 20/12 (six readers, read only, each finding checked against the Lean type) confirmed
sentences of the page that said more than the types; R7 is R6 with explicit replacements, each applied exactly once in its language:
  section 1   the decider of the composition is the complete decider, with a polynomial clock;
  section 3   the three readings are for every DIAGONAL faithful state, with no trace condition; the non diagonal case is [KNOWN];
  section 5   the dead cost is zero exactly where the minimum over the two faces is zero (the type is zero iff zero); reading the
              elimination by the minimum as Legendre is [ONTO];
  section 7   the lead (having the round, with a polynomial clock, is the frontier); the generator: eigenvalues 0 only if there is a
              Name, the gap β_TGL by definition, the statement of the gap is its positivity (`gapEspectralPolinomial_iff`, the lemma
              of table r7), the equivalence with the frontier is [REAL] and the frontier stays [OPEN]; the Hessian: the theorem is the
              quadratic form, the non convexity is the calculus step [KNOWN]; the map: the marks are set in the list and
              `contagemBloqueios` counts them; the clock of the loop asks fuel of at most the length of the encoded input;
  section 16  the frontier: the zero of the Lagrangian and the reader of the sense are it, the formula with a right reader gives it
              (`decidir_sse_escrever_o_leitor` is the equivalence; `o_que_falta_e_escrever_o_leitor` one direction); the largest
              shadow: no polynomial bound for every formula [KNOWN, Haken], the lower bound not typed [OPEN]; the loop: the fuel, and
              the equivalence with the frontier is [REAL] while the decider stays a hypothesis [OPEN].
Checks before writing: each old text occurs exactly once in its language and is gone after; the PT/EN twins carry the same code spans;
every code span of the new text is a module of the version, a PUBLIC declaration of the clean forms or of the kernel, or a span R6 already
carries; the two drafts have the same skeleton and the same code spans; no span of R6 is lost; the form gate of pagina_tex_v419 is clean;
no word of process; no β literal. R6 is not touched; R7 is never overwritten.
usage: python -I -B -X utf8 montar_rascunho_R7_v419.py"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pagina_tex_v419 as PTX   # noqa: E402

D = os.path.join(HERE, "o_que_fica_claro_v419")
R6 = {"pt": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R6.md"), "en": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R6_en.md")}
R7 = {"pt": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R7.md"), "en": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R7_en.md")}
NOS_KERNEL = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"

# (PT old, PT new, EN old, EN new)
REPL = [
    # section 1: the decider of the composition
    ("dado o decisor, uma máquina polinomial escreve o leitor, e ter a rodada polinomial é o mesmo que a fronteira.",
     "dado o decisor completo, de relógio polinomial, uma máquina polinomial escreve o leitor, e ter a rodada polinomial é o mesmo que a fronteira.",
     "given the decider, a polynomial machine writes the reader, and having the polynomial round is the same as the frontier.",
     "given the complete decider, with a polynomial clock, a polynomial machine writes the reader, and having the polynomial round is the same as the frontier."),
    # section 3: the diagonal faithful state
    ("para todo estado fiel ρ = e^{−h}, com o dígito Ω = ρ^{1/2},",
     "para todo estado fiel diagonal ρ = e^{−h}, com h = diag(h₀, h₁) real, sem exigir traço 1, e o dígito Ω = ρ^{1/2},",
     "for every faithful state ρ = e^{−h}, with the digit Ω = ρ^{1/2},",
     "for every diagonal faithful state ρ = e^{−h}, with h = diag(h₀, h₁) real, with no trace condition, and the digit Ω = ρ^{1/2},"),
    ("O módulo do dígito é, no par, o operador modular |S| = Δ^{1/2} de Tomita.",
     "O módulo do dígito é, no par, o operador modular |S| = Δ^{1/2} de Tomita; o caso de ρ não diagonal, por conjugação unitária, é [KNOWN] e não está no kernel.",
     "The modulus of the digit is, in the pair, Tomita's modular operator |S| = Δ^{1/2}.",
     "The modulus of the digit is, in the pair, Tomita's modular operator |S| = Δ^{1/2}; the case of a non diagonal ρ, by unitary conjugation, is [KNOWN] and is not in the kernel."),
    # section 5: the dead cost and the minimum
    ("a morte realiza o bit, é a projeção, e o custo morto é o mínimo (",
     "a morte realiza o bit, é a projeção, e o custo morto zera exatamente onde zera o mínimo do custo nas duas faces da letra (",
     "the death realizes the bit, is the projection, and the dead cost is the minimum (",
     "the death realizes the bit, is the projection, and the dead cost is zero exactly where the minimum of the cost over the two faces of the letter is zero ("),
    ("a morte é a transformada de Legendre da letra (`a_morte_e_o_legendre_da_letra`);",
     "a morte de uma letra zera o custo exatamente onde zera o mínimo do custo nas duas faces da letra, e ler essa eliminação pelo mínimo como a transformada de Legendre é leitura [ONTO] (`a_morte_e_o_legendre_da_letra`);",
     "the death is the Legendre transform of the letter (`a_morte_e_o_legendre_da_letra`);",
     "the death of a letter zeroes the cost exactly where the minimum of the cost over the two faces of the letter is zero, and reading this elimination by the minimum as the Legendre transform is a reading [ONTO] (`a_morte_e_o_legendre_da_letra`);"),
    # section 7: the lead
    ("peça por peça, numa máquina de fita, e que ter essa máquina é a própria fronteira.",
     "peça por peça, numa máquina de fita, e que ter a rodada que ela consulta, com relógio polinomial, é a própria fronteira.",
     "piece by piece, in a tape machine, and that having that machine is the frontier itself.",
     "piece by piece, in a tape machine, and that having the round it queries, with a polynomial clock, is the frontier itself."),
    # section 7: the generator
    ("anula os Nomes e vale −β_TGL no complemento (`gerador_anula_os_nomes`, `gerador_no_complemento`): o gap é β_TGL, o mesmo em toda fórmula e em todo n;",
     "anula os Nomes e vale −β_TGL no complemento (`gerador_anula_os_nomes`, `gerador_no_complemento`), de modo que os seus autovalores são 0, só se há Nome, e −β_TGL, só se há palavra que não é Nome; o gap é β_TGL por definição, o mesmo em toda fórmula e em todo n, e o enunciado gap ≥ 1/p(n), com p(n) > 0, é só a positividade dele (`gapEspectralPolinomial_iff`);",
     "annihilates the Names and is −β_TGL on the complement (`gerador_anula_os_nomes`, `gerador_no_complemento`): the gap is β_TGL, the same on every formula and every n;",
     "annihilates the Names and is −β_TGL on the complement (`gerador_anula_os_nomes`, `gerador_no_complemento`), so that its eigenvalues are 0, only if there is a Name, and −β_TGL, only if some word is not a Name; the gap is β_TGL by definition, the same on every formula and every n, and the statement gap ≥ 1/p(n), with p(n) > 0, is only its positivity (`gapEspectralPolinomial_iff`);"),
    ("o bit que diz se há Nome é a própria `AFronteira` (`a_lagrangiana_na_fita_e_a_fronteira`) [OPEN].",
     "o bit que diz se há Nome é a própria `AFronteira` (`a_lagrangiana_na_fita_e_a_fronteira`) [REAL], que segue [OPEN].",
     "the bit that says whether there is a Name is `AFronteira` itself (`a_lagrangiana_na_fita_e_a_fronteira`) [OPEN].",
     "the bit that says whether there is a Name is `AFronteira` itself (`a_lagrangiana_na_fita_e_a_fronteira`) [REAL], which stays [OPEN]."),
    # section 7: the Hessian and the map
    ("a forma quadrática em (1, −1) vale −2: a extensão não é convexa nos negativos (`hessiana_nao_e_semidefinida`) [REAL].",
     "a forma quadrática em (1, −1) vale −2 (`hessiana_nao_e_semidefinida`) [REAL]; que a extensão, por isso, não é convexa nos negativos é o passo de cálculo [KNOWN].",
     "the quadratic form at (1, −1) is −2: the extension is not convex on the negatives (`hessiana_nao_e_semidefinida`) [REAL].",
     "the quadratic form at (1, −1) is −2 (`hessiana_nao_e_semidefinida`) [REAL]; that the extension is therefore not convex on the negatives is the calculus step [KNOWN]."),
    ("(`o_mapa_em_teorema`); seis entradas fecham em teorema ou parede, e uma fica [OPEN]: escrever na fita o bit do zero, que é `AFronteira` (`contagemBloqueios`) [REAL].",
     "(`o_mapa_em_teorema`) [REAL]. Seis entradas estão marcadas como fechadas e uma como [OPEN], escrever na fita o bit do zero, que é `AFronteira`; as marcas são postas na lista do mapa, e `contagemBloqueios` as conta [REAL].",
     "(`o_mapa_em_teorema`); six entries close in a theorem or a wall, and one stays [OPEN]: writing on the tape the bit of the zero, which is `AFronteira` (`contagemBloqueios`) [REAL].",
     "(`o_mapa_em_teorema`) [REAL]. Six entries are marked as closed and one as [OPEN], writing on the tape the bit of the zero, which is `AFronteira`; the marks are set in the list of the map, and `contagemBloqueios` counts them [REAL]."),
    # section 7: the clock of the loop
    ("e o relógio é limitado por um polinômio fixo na entrada inicial, porque cada rodada acrescenta no máximo um bit (`loopClock_le_bound`)",
     "e, com combustível de no máximo o comprimento da entrada codificada, o relógio é limitado por um polinômio fixo na entrada inicial, porque cada rodada acrescenta no máximo um bit (`loopClock_le_bound`)",
     "and the clock is bounded by a fixed polynomial in the initial input, because each round adds at most one bit (`loopClock_le_bound`)",
     "and, with fuel of at most the length of the encoded input, the clock is bounded by a fixed polynomial in the initial input, because each round adds at most one bit (`loopClock_le_bound`)"),
    # section 16: the frontier
    ("escrever na fita o bit do zero da Lagrangiana, ou escrever o leitor da fórmula, também é ela (`a_lagrangiana_na_fita_e_a_fronteira`, `o_que_falta_e_escrever_o_leitor`).",
     "escrever na fita o bit do zero da Lagrangiana também é ela (`a_lagrangiana_na_fita_e_a_fronteira`), e escrever o leitor do sentido também (`decidir_sse_escrever_o_leitor`); escrever a fórmula com um leitor certo a dá (`o_que_falta_e_escrever_o_leitor`).",
     "writing on the tape the bit of the zero of the Lagrangian, or writing the reader of the formula, is also it (`a_lagrangiana_na_fita_e_a_fronteira`, `o_que_falta_e_escrever_o_leitor`).",
     "writing on the tape the bit of the zero of the Lagrangian is also it (`a_lagrangiana_na_fita_e_a_fronteira`), and so is writing the reader of the sense (`decidir_sse_escrever_o_leitor`); writing the formula with a right reader gives it (`o_que_falta_e_escrever_o_leitor`)."),
    # section 16: the largest shadow
    ("(Haken) [KNOWN]; uma cota polinomial para toda fórmula não está mostrada [OPEN].",
     "(Haken) [KNOWN]; logo, não há cota polinomial para toda fórmula [KNOWN]; a cota inferior de Haken não está tipada no kernel [OPEN].",
     "(Haken) [KNOWN]; a polynomial bound for every formula is not shown [OPEN].",
     "(Haken) [KNOWN]; hence there is no polynomial bound for every formula [KNOWN]; Haken's lower bound is not typed in the kernel [OPEN]."),
    # section 16: the loop of the self-reduction
    ("- O laço da autorredução: com um decisor completo, o relógio do laço é polinomial (`loopClock_le_bound`); com ele, a composição escreve o leitor em tempo polinomial (`o_escritor_do_leitor`); o decisor completo é hipótese, e existir um é o mesmo que `AFronteira` (`a_fronteira_equivale_a_rodada`) [OPEN].",
     "- O laço da autorredução: com um decisor completo e combustível de no máximo o comprimento da entrada codificada, o relógio do laço é polinomial (`loopClock_le_bound`); com ele, a composição escreve o leitor em tempo polinomial (`o_escritor_do_leitor`) [REAL, dado o decisor completo]; existir um decisor completo é o mesmo que `AFronteira` (`a_fronteira_equivale_a_rodada`) [REAL], e por isso ele segue hipótese [OPEN].",
     "- The loop of the self-reduction: with a complete decider, the clock of the loop is polynomial (`loopClock_le_bound`); with it, the composition writes the reader in polynomial time (`o_escritor_do_leitor`); the complete decider is a hypothesis, and that one exists is the same as `AFronteira` (`a_fronteira_equivale_a_rodada`) [OPEN].",
     "- The loop of the self-reduction: with a complete decider and fuel of at most the length of the encoded input, the clock of the loop is polynomial (`loopClock_le_bound`); with it, the composition writes the reader in polynomial time (`o_escritor_do_leitor`) [REAL, given the complete decider]; that a complete decider exists is the same as `AFronteira` (`a_fronteira_equivale_a_rodada`) [REAL], and so it stays a hypothesis [OPEN]."),
]
# what must be gone after the replacements (the sentences the reading refuted)
FORA = {
    "pt": ["o custo morto é o mínimo (", "a morte é a transformada de Legendre da letra", "seis entradas fecham", "para todo estado fiel ρ",
           "(`a_lagrangiana_na_fita_e_a_fronteira`) [OPEN]", "uma cota polinomial para toda fórmula não está mostrada",
           "a extensão não é convexa nos negativos (", "o gap é β_TGL, o mesmo", "e que ter essa máquina"],
    "en": ["the dead cost is the minimum (", "the death is the Legendre transform of the letter", "six entries close", "for every faithful state ρ",
           "(`a_lagrangiana_na_fita_e_a_fronteira`) [OPEN]", "a polynomial bound for every formula is not shown",
           "the extension is not convex on the negatives (", "the gap is β_TGL, the same", "and that having that machine"],
}
CODE = re.compile(r"`([^`]+)`")
DECL = re.compile(r"(?m)^[ \t]*((?:@\[[^\]\n]*\][ \t]*)?(?:(?:private|protected|noncomputable|partial)[ \t]+)*)"
                  r"(?:theorem|lemma|def|abbrev|structure|inductive|class|instance|opaque)[ \t]+([^\s:({\[]+)")


def declaracoes(path):
    """(public short names, private short names) declared in a Lean file"""
    t = open(path, "rb").read().decode("utf-8")
    pub, priv = set(), set()
    for mods, nome in DECL.findall(t):
        (priv if "private" in mods else pub).add(nome.split(".")[-1])
    return pub, priv


def spans(s):
    return sorted(CODE.findall(s))


def main():
    txt = {lg: open(p, "rb").read().decode("utf-8") for lg, p in R6.items()}
    assert all("\r" not in t for t in txt.values()), "R6 has CR"
    for r in REPL:
        assert spans(r[1]) == spans(r[3]), ("PT and EN twins differ in code spans", r[1][:60], sorted(set(spans(r[1])) ^ set(spans(r[3]))))
        assert spans(r[0]) == spans(r[2]), ("PT and EN old texts differ in code spans", r[0][:60])
        assert set(spans(r[0])) <= set(spans(r[1])), ("a replacement drops a code span", r[0][:60])
    ext = json.load(open(os.path.join(D, "_extrato.json"), encoding="utf-8"))
    modulos = {e["modulo"] for e in ext}
    r6_spans = set(CODE.findall(txt["pt"]))
    glob_pub, glob_priv = set(), set()
    for raiz in (os.path.join(HERE, "limpas"), NOS_KERNEL):
        for dp, _dn, fns in os.walk(raiz):
            for fn in fns:
                if fn.endswith(".lean"):
                    pub, priv = declaracoes(os.path.join(dp, fn))
                    glob_pub |= pub
                    glob_priv |= priv
    novos = set()
    for r in REPL:
        for s in CODE.findall(r[1]):
            if s in modulos or s in r6_spans:
                continue
            assert s in glob_pub, ("a code span that is no module, no public declaration and not in R6", s)
            novos.add(s)
    print("spans novos resolvidos como declaracao publica:", sorted(novos))
    out = {}
    for lg, t in txt.items():
        i = 0 if lg == "pt" else 2
        for r in REPL:
            assert t.count(r[i]) == 1, ("replacement must apply exactly once", lg, r[i][:80], t.count(r[i]))
            t = t.replace(r[i], r[i + 1])
        for f in FORA[lg]:
            assert f not in t, (lg, "a refuted sentence is still there", f)
        out[lg] = t
    for lg, t in out.items():
        secs = [ln for ln in t.split("\n") if ln.startswith("## ")]
        assert [int(re.match(r"## (\d+)\. ", s).group(1)) for s in secs] == list(range(1, 18)), (lg, secs)
        probs = PTX.problemas(t, False, lg)
        assert not probs, (lg, probs[:8])
        hist = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex|"
                          r"\bPR \d|\boficina\b|workshop|pull request|management|…", re.I)
        assert not hist.search(t), (lg, "a word of process", hist.search(t).group(0))
        assert not re.search(r"Qwen", t), (lg, "a model's name in prose")
        assert not re.search(r"0[.,]0120313", t), "beta literal"
    itens = {lg: [len([x for x in s.split("\n") if x.startswith("- ")]) for s in re.split(r"(?m)^## ", t)[1:]] for lg, t in out.items()}
    assert itens["pt"] == itens["en"], itens
    itens6 = [len([x for x in s.split("\n") if x.startswith("- ")]) for s in re.split(r"(?m)^## ", txt["pt"])[1:]]
    assert itens["pt"] == itens6, ("the skeleton changed", itens6, itens["pt"])
    assert spans(out["pt"]) == spans(out["en"]), "PT and EN differ in code spans"
    sp7 = set(CODE.findall(out["pt"]))
    assert r6_spans <= sp7, ("a span of R6 is gone", sorted(r6_spans - sp7))
    print("spans novos na R7:", sorted(sp7 - r6_spans))
    for lg, p in R7.items():
        b = out[lg].encode("utf-8")
        if os.path.exists(p):
            raise SystemExit("R7 already exists: %s (write R8 instead of overwriting)" % p)
        open(p + ".tmp", "wb").write(b)
        assert open(p + ".tmp", "rb").read() == b
        os.replace(p + ".tmp", p)
        print("%s  %d bytes  sha16 %s" % (os.path.basename(p), len(b), hashlib.sha256(b).hexdigest()[:16]))
    print("itens por secao:", itens["pt"])
    print("secoes 17 | trocas %d | frases recusadas fora %d+%d" % (len(REPL), len(FORA["pt"]), len(FORA["en"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())

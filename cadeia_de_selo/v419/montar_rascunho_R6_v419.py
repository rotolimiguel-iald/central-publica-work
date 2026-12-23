# -*- coding: utf-8 -*-
"""montar_rascunho_R6_v419.py -- (gerencia c1, 20/12/2026, 22h4x; by hand) writes the drafts R6 of the page «O que fica claro na v419»
(PT and EN) from R5, for the three modules of the third freeze (Fronteira418.EscritaDoLeitorNaFita, Fronteira418.NCompleto,
Fronteira418.EquivalenciaDaRodada). Nothing of R5 is retyped: R6 is R5 with
  (1) explicit replacements, each applied exactly once in its language: the summary of section 7, the lead of section 7, the last
      sentence of the item of the loop (the composition is no longer [OPEN]: it is the next item), the open item of the loop, and the
      sentence of «what this text does not say» on the decider;
  (2) one new item after the item of the loop: the composition (deciding is writing the reader) and its wall (the complete decider
      exists if and only if `AFronteira` holds).
Each sentence was written by reading the Lean statements in the clean forms (limpas\\TGLExt\\Fronteira418\\...).
Checks before writing: the PT/EN twins carry the same code spans; every code span of the new text names a module of the version or a
PUBLIC declaration read from the Lean sources (first in the modules the same item names); the three modules are named in both; the two
drafts have the same skeleton and the same code spans; the form gate of pagina_tex_v419 is clean; no word of process; no β literal.
R5 is not touched; R6 is never overwritten.
usage: python -I -B -X utf8 montar_rascunho_R6_v419.py"""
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
R5 = {"pt": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R5.md"), "en": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R5_en.md")}
R6 = {"pt": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R6.md"), "en": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R6_en.md")}
NOVOS = ["Fronteira418.EscritaDoLeitorNaFita", "Fronteira418.NCompleto", "Fronteira418.EquivalenciaDaRodada"]

REPL = [
    # section 1, the summary of section 7
    ("tem a rodada e o laço montados na fita, com relógio polinomial dado o decisor.",
     "tem a rodada, o laço e a composição montados na fita: dado o decisor, uma máquina polinomial escreve o leitor, e ter a rodada polinomial é o mesmo que a fronteira.",
     "has the round and the loop assembled on the tape, with a polynomial clock given the decider.",
     "has the round, the loop and the composition assembled on the tape: given the decider, a polynomial machine writes the reader, and having the polynomial round is the same as the frontier."),
    # section 7, the lead
    ("peça por peça, numa máquina de fita. Nada nesta seção habita",
     "peça por peça, numa máquina de fita, e que ter essa máquina é a própria fronteira. Nada nesta seção habita",
     "piece by piece, in a tape machine. Nothing in this section inhabits",
     "piece by piece, in a tape machine, and that having that machine is the frontier itself. Nothing in this section inhabits"),
    # section 7, the item of the loop: its last sentence
    ("a composição que entrega o Nome a partir dele ainda não está no kernel [OPEN].",
     "a composição que entrega o Nome a partir dele é o item seguinte.",
     "the composition that delivers the Name from it is not yet in the kernel [OPEN].",
     "the composition that delivers the Name from it is the next item."),
    # the open list
    ("a composição que entrega o Nome a partir dele está [OPEN], e o decisor completo é hipótese.",
     "com ele, a composição escreve o leitor em tempo polinomial (`o_escritor_do_leitor`); o decisor completo é hipótese, e existir um é o mesmo que `AFronteira` (`a_fronteira_equivale_a_rodada`) [OPEN].",
     "the composition that delivers the Name from it is [OPEN], and the complete decider is a hypothesis.",
     "with it, the composition writes the reader in polynomial time (`o_escritor_do_leitor`); the complete decider is a hypothesis, and that one exists is the same as `AFronteira` (`a_fronteira_equivale_a_rodada`) [OPEN]."),
    # what this text does not say
    ("nem que o laço da autorredução decida SAT sozinho: o decisor completo é hipótese dele.",
     "nem que o laço da autorredução decida SAT sozinho: o decisor completo é hipótese dele, e a sua existência é a própria fronteira (`a_fronteira_equivale_a_rodada`).",
     "nor that the loop of the self-reduction decides SAT by itself: the complete decider is its hypothesis.",
     "nor that the loop of the self-reduction decides SAT by itself: the complete decider is its hypothesis, and that it exists is the frontier itself (`a_fronteira_equivale_a_rodada`)."),
]
ANCORA = ("- **O laço do sentido e o seu relógio**", "- **The loop of the sense and its clock**")
ITEM = (
    "- **A composição: decidir é escrever o leitor** (módulos `Fronteira418.EscritaDoLeitorNaFita`, `Fronteira418.NCompleto`, `Fronteira418.EquivalenciaDaRodada`): sobre a rodada, o laço é uma máquina polinomial: a fórmula é empacotada com uma marca de combustível por símbolo de cláusula, uma marca a menos que o número de nomes da fita, e o laço faz uma rodada por nome (`empacotador`, `marcas_da_formula`, `laco`); os bits da última rodada, invertidos, são os do leitor do sentido (`os_bits_do_laco`); compostos o empacotador, o laço, a projeção dos bits e a inversão, um decisor completo escreve o leitor numa máquina de fita do Mathlib com relógio polinomial, lendo só a fórmula (`o_escritor_do_leitor`), e um decisor polinomial do bit, posto na rodada concreta, também o escreve (`o_decisor_escreve_o_leitor`); logo `AFronteira` vale se e somente se uma máquina polinomial escreve o leitor (`decidir_sse_escrever_o_leitor`), e a escrita da Lagrangiana tem máquina se e somente se o leitor é escrito (`a_escrita_sse_o_leitor_escrito`) [REAL]. Por uma segunda montagem, com o pacote linear e consultas a mais, que não prejudicam a testemunha, um decisor completo dá `AFronteira` pela escrita do leitor (`leitorEstendido_certo`, `a_fronteira_se_a_rodada_for_dada`) [REAL]. Parede: o decisor completo existe se e somente se vale `AFronteira`: uma decisão polinomial produz a rodada, e uma rodada polinomial produz a fronteira (`a_fronteira_equivale_a_rodada`) [REAL]. A rodada polinomial não é hipótese mais fraca que a fronteira: é a autorredução de SAT, decisão ⇔ busca [KNOWN], agora inteira na fita; a composição não constrói o decisor, e `AFronteira` segue [OPEN].",
    "- **The composition: deciding is writing the reader** (modules `Fronteira418.EscritaDoLeitorNaFita`, `Fronteira418.NCompleto`, `Fronteira418.EquivalenciaDaRodada`): over the round, the loop is a polynomial machine: the formula is packed with one fuel mark per clause symbol, one mark fewer than the number of names of the tape, and the loop makes one round per name (`empacotador`, `marcas_da_formula`, `laco`); the bits of the last round, reversed, are those of the reader of the sense (`os_bits_do_laco`); with the packer, the loop, the projection of the bits and the reversal composed, a complete decider writes the reader on a Mathlib tape machine with a polynomial clock, reading only the formula (`o_escritor_do_leitor`), and a polynomial decider of the bit, put in the concrete round, also writes it (`o_decisor_escreve_o_leitor`); so `AFronteira` holds if and only if a polynomial machine writes the reader (`decidir_sse_escrever_o_leitor`), and the writing of the Lagrangian has a machine if and only if the reader is written (`a_escrita_sse_o_leitor_escrito`) [REAL]. By a second assembly, with the linear package and extra queries, which do not harm the witness, a complete decider gives `AFronteira` through the writing of the reader (`leitorEstendido_certo`, `a_fronteira_se_a_rodada_for_dada`) [REAL]. Wall: a complete decider exists if and only if `AFronteira` holds: a polynomial decision produces the round, and a polynomial round produces the frontier (`a_fronteira_equivale_a_rodada`) [REAL]. The polynomial round is not a weaker hypothesis than the frontier: it is the self-reduction of SAT, decision ⇔ search [KNOWN], now whole on the tape; the composition does not build the decider, and `AFronteira` stays [OPEN].",
)
CODE = re.compile(r"`([^`]+)`")
NOS_KERNEL = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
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
    txt = {lg: open(p, "rb").read().decode("utf-8") for lg, p in R5.items()}
    assert all("\r" not in t for t in txt.values()), "R5 has CR"
    pares = [ITEM] + [(r[1], r[3]) for r in REPL]
    for a, b in pares:
        assert spans(a) == spans(b), ("PT and EN twins differ in code spans", a[:60], sorted(set(spans(a)) ^ set(spans(b))))
    ext = json.load(open(os.path.join(D, "_extrato.json"), encoding="utf-8"))
    modulos = {e["modulo"] for e in ext}
    assert set(NOVOS) <= modulos, sorted(set(NOVOS) - modulos)
    r5_spans = set(CODE.findall(txt["pt"]))
    glob_pub, glob_priv = set(), set()
    for raiz in (os.path.join(HERE, "limpas"), NOS_KERNEL):
        for dp, _dn, fns in os.walk(raiz):
            for fn in fns:
                if fn.endswith(".lean"):
                    pub, priv = declaracoes(os.path.join(dp, fn))
                    glob_pub |= pub
                    glob_priv |= priv
    fora_do_item, novos_spans = [], set()
    for a, _ in pares:
        ss = CODE.findall(a)
        novos_spans |= set(ss)
        mods = [s for s in ss if s in modulos]
        pub_i, priv_i = set(), set()
        for m in mods:
            p_, q_ = declaracoes(os.path.join(HERE, "limpas", "TGLExt", *m.split(".")) + ".lean")
            pub_i |= p_
            priv_i |= q_
        for s in ss:
            if s in modulos or s in pub_i:
                continue
            assert s not in priv_i, ("a private declaration is cited", s, mods)
            assert s in r5_spans or s in glob_pub, ("a code span that is no module and no public declaration", s, mods)
            fora_do_item.append(s)
    print("spans resolvidos fora dos modulos do proprio item (conferir):", sorted(set(fora_do_item)))
    out = {}
    for lg, t in txt.items():
        i = 0 if lg == "pt" else 2
        for r in REPL:
            assert t.count(r[i]) == 1, ("replacement must apply exactly once", lg, r[i][:80], t.count(r[i]))
            t = t.replace(r[i], r[i + 1])
        linhas = t.split("\n")
        anc = ANCORA[0 if lg == "pt" else 1]
        idx = [j for j, ln in enumerate(linhas) if ln.startswith(anc)]
        assert len(idx) == 1, (lg, idx)
        linhas[idx[0] + 1: idx[0] + 1] = [ITEM[0 if lg == "pt" else 1]]
        out[lg] = "\n".join(linhas)
    for lg, t in out.items():
        secs = [ln for ln in t.split("\n") if ln.startswith("## ")]
        assert [int(re.match(r"## (\d+)\. ", s).group(1)) for s in secs] == list(range(1, 18)), (lg, secs)
        falta = [n for n in NOVOS if not re.search(r"(?<![A-Za-z0-9_.])%s(?![A-Za-z0-9_])" % re.escape(n), t)]
        assert not falta, (lg, "new modules not named", falta)
        probs = PTX.problemas(t, False, lg)
        assert not probs, (lg, probs[:8])
        hist = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex|"
                          r"\bPR \d|\boficina\b|workshop|pull request|management|…", re.I)
        assert not hist.search(t), (lg, "a word of process", hist.search(t).group(0))
        assert not re.search(r"Qwen", t), (lg, "a model's name in prose")
        assert not re.search(r"0[.,]0120313", t), "beta literal"
        assert "ainda não está no kernel [OPEN]" not in t and "not yet in the kernel [OPEN]" not in t
    itens = {lg: [len([x for x in s.split("\n") if x.startswith("- ")]) for s in re.split(r"(?m)^## ", t)[1:]] for lg, t in out.items()}
    assert itens["pt"] == itens["en"], itens
    assert spans(out["pt"]) == spans(out["en"]), "PT and EN differ in code spans"
    sp5 = set(CODE.findall(txt["pt"]))
    sp6 = set(CODE.findall(out["pt"]))
    assert sp5 <= sp6, ("a span of R5 is gone", sorted(sp5 - sp6))
    print("spans novos na R6:", sorted(sp6 - sp5))
    for lg, p in R6.items():
        b = out[lg].encode("utf-8")
        if os.path.exists(p):
            raise SystemExit("R6 already exists: %s (write R7 instead of overwriting)" % p)
        open(p + ".tmp", "wb").write(b)
        assert open(p + ".tmp", "rb").read() == b
        os.replace(p + ".tmp", p)
        print("%s  %d bytes  sha16 %s" % (os.path.basename(p), len(b), hashlib.sha256(b).hexdigest()[:16]))
    print("itens por secao:", itens["pt"])
    print("secoes 17 | modulos novos nomeados %d de %d | spans novos conferidos %d | trocas %d" % (len(NOVOS), len(NOVOS), len(novos_spans), len(REPL)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

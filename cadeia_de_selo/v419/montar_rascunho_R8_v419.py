# -*- coding: utf-8 -*-
"""montar_rascunho_R8_v419.py -- (gerencia c1, 21/12/2026, 03h; by hand) writes the drafts R8 of the page «O que fica claro na v419» (PT
and EN) from R7. The second independent reading of 21/12 (seven readers and seven adversarial checkers, read only, each finding checked
against the Lean type) kept 96 findings, ten more came from the checkers; R8 is R7 with the replacements of entradas_r8_pagina.json,
drafted by two agents (sections 1-7 and 8-17), validated by validar_entradas_r8_v419.py and reviewed by the manager entry by entry before
this script runs. Besides the corrections of sentence, R8 names the lemmas of table r8 (the eigenvalues of the generator; the minimum of the
two faces as minus the Legendre-Fenchel conjugate at slope zero) and the two names that change before the seal.
Checks before writing: each old text occurs exactly once in its language when it applies and the refuted sentences are gone after; the
PT/EN twins carry the same code spans; a replacement drops a code span only if the span is one of the renamed names (DROP_OK); every code
span of the new text is a module of the version, a PUBLIC declaration of the clean forms or of the kernel, or a span R7 already carries;
the two drafts have the same skeleton (17 sections, the same items per section as R7) and the same code spans; no span of R7 is lost but
the renamed ones; the form gate of pagina_tex_v419 is clean; no word of process; no β literal. R7 is not touched; R8 is never overwritten.
usage: python -I -B -X utf8 montar_rascunho_R8_v419.py [--seco]"""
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
R7 = {"pt": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R7.md"), "en": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R7_en.md")}
R8 = {"pt": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R8.md"), "en": os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v419_R8_en.md")}
ENTRADAS = os.path.join(HERE, "entradas_r8_pagina.json")
NOS_KERNEL = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
# the names that change before the seal (table r8): a replacement may drop them, and they must be gone after
DROP_OK = {"o_custo_morto_e_o_minimo", "a_morte_e_o_legendre_da_letra", "AMorteNoPocoComoSinal.o_custo_morto_e_o_minimo",
           "APrimitivaNaFita.a_morte_e_o_legendre_da_letra"}
# what must be gone after the replacements (the sentences the second reading refuted)
FORA = {
    "pt": ["tem gap β_TGL e apaga", "o custo morto é o mínimo", "a morte é o Legendre", "o lido da fita é a fórmula (",
           "A fórmula é a sua própria codificação: o que a fita lê é a fórmula.", "e é linear em n", "com 12 pilhas e 38 rótulos",
           "a eliminação a lê em tempo linear", "«o piso é zero»", "«nenhuma violação»"],
    # 21/12, 03h1x: "the death is the Legendre of" (the old name's claim); "the death is the Legendre transform" stays in
    # section 14, where it is the operator's reading, marked [INPUT/ONTO]
    "en": ["has gap β_TGL and erases", "the dead cost is the minimum", "the death is the Legendre of", "what the tape reads is the formula (",
           "The formula is its own encoding: what the tape reads is the formula.", "and is linear in n", "with 12 stacks and 38 labels",
           "the elimination reads it in linear time"],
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
    txt = {lg: open(p, "rb").read().decode("utf-8") for lg, p in R7.items()}
    assert all("\r" not in t for t in txt.values()), "R7 has CR"
    E = json.loads(open(ENTRADAS, "rb").read().decode("utf-8"))
    REPL = [(e["pt_de"], e["pt_para"], e["en_de"], e["en_para"]) for e in E["trocas"]]
    for r in REPL:
        assert spans(r[1]) == spans(r[3]), ("PT and EN twins differ in code spans", r[1][:60], sorted(set(spans(r[1])) ^ set(spans(r[3]))))
        assert spans(r[0]) == spans(r[2]), ("PT and EN old texts differ in code spans", r[0][:60])
        # a span that comes back qualified (`Namespace.name`) is not dropped (21/12, 03h0x: the page names the owner of a name
        # that has two owners in the kernel, e.g. `PublicCookLevin.equality_iff_frontier`)
        caiu = {s for s in set(spans(r[0])) - set(spans(r[1])) - DROP_OK
                if not any(n.endswith("." + s) for n in spans(r[1]))}
        assert not caiu, ("a replacement drops a code span", r[0][:60], sorted(caiu))
    ext = json.load(open(os.path.join(D, "_extrato.json"), encoding="utf-8"))
    modulos = {e["modulo"] for e in ext}
    r7_spans = set(CODE.findall(txt["pt"]))
    glob_pub, glob_priv = set(), set()
    # 21/12, 03h1x: the sealed kernel's own modules (TGLExt/X/Y.lean -> X.Y) are modules too, e.g. `FiniteTomita`
    nos_tglext = os.path.join(NOS_KERNEL, "TGLExt")
    modulos_nos = set()
    for raiz in (os.path.join(HERE, "limpas"), NOS_KERNEL):
        for dp, _dn, fns in os.walk(raiz):
            for fn in fns:
                if fn.endswith(".lean"):
                    p = os.path.join(dp, fn)
                    pub, priv = declaracoes(p)
                    glob_pub |= pub
                    glob_priv |= priv
                    if raiz == NOS_KERNEL and os.path.commonpath([p, nos_tglext]) == nos_tglext:
                        modulos_nos.add(os.path.relpath(p, nos_tglext)[:-5].replace(os.sep, "."))
    novos = set()
    for r in REPL:
        for s in CODE.findall(r[1]):
            if s in modulos or s in modulos_nos or (s in r7_spans and s not in DROP_OK):
                continue
            assert s.split(".")[-1] in glob_pub, ("a code span that is no module, no public declaration and not in R7", s)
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
        for s in DROP_OK:
            assert "`%s`" % s not in t, (lg, "a renamed name is still there", s)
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
    assert out["pt"].count("«") == 0 and out["pt"].count("»") == 0, "angular quotes left in the PT page (they are for the operator's words)"
    itens = {lg: [len([x for x in s.split("\n") if x.startswith("- ")]) for s in re.split(r"(?m)^## ", t)[1:]] for lg, t in out.items()}
    assert itens["pt"] == itens["en"], itens
    itens7 = [len([x for x in s.split("\n") if x.startswith("- ")]) for s in re.split(r"(?m)^## ", txt["pt"])[1:]]
    assert itens["pt"] == itens7, ("the skeleton changed", itens7, itens["pt"])
    assert spans(out["pt"]) == spans(out["en"]), "PT and EN differ in code spans"
    sp8 = set(CODE.findall(out["pt"]))
    # a span of R7 that comes back qualified (`Namespace.name`) is not gone (21/12, 03h1x; as in the drop check above)
    sumiu = {s for s in r7_spans - DROP_OK - sp8 if not any(n.endswith("." + s) for n in sp8)}
    assert not sumiu, ("a span of R7 is gone", sorted(sumiu))
    print("spans novos na R8:", sorted(sp8 - r7_spans))
    print("itens por secao:", itens["pt"])
    print("secoes 17 | trocas %d | frases recusadas fora %d+%d" % (len(REPL), len(FORA["pt"]), len(FORA["en"])))
    if "--seco" in sys.argv:
        return 0
    for lg, p in R8.items():
        b = out[lg].encode("utf-8")
        if os.path.exists(p):
            raise SystemExit("R8 already exists: %s (write R9 instead of overwriting)" % p)
        open(p + ".tmp", "wb").write(b)
        assert open(p + ".tmp", "rb").read() == b
        os.replace(p + ".tmp", p)
        print("%s  %d bytes  sha16 %s" % (os.path.basename(p), len(b), hashlib.sha256(b).hexdigest()[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(main())

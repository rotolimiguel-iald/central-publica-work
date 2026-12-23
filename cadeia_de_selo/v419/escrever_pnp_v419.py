# -*- coding: utf-8 -*-
"""escrever_pnp_v419.py -- (gerencia c1, 21/12/2026; by hand) writes the v419 P = nP pages (o_que_fica_claro_v419\\P_IGUAL_NP_v419(.md|_en.md))
in the version «the bound of the reader stays open» (5.3 and 5.5 of the v419 handoff, with the corrections of the manager approved by the
operator on 21/12: OPERADOR_21dez_concordo_com_tudo_..._verbatim.txt). Until now the pages were the v418 ones, byte for byte (asserted).
Four changes, each counted: (1) the parenthesis of the title: on the tape machine that receives only the formula, a POLYNOMIAL cost of the
reader is not shown (the machine of the deaths receives only the formula and has a shown cost, polynomial in the length and in the largest
shadow); (2) the item of the v419 in the arc, after the item of the v418; (3) the first item of the open list; (4) one sentence more in what
the section does not say. Every other byte stays. Byte backup of each page; temp -> read back -> replace.
usage: python -I -B -X utf8 escrever_pnp_v419.py [--seco]"""
import datetime
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = {"pt": os.path.join(HERE, "o_que_fica_claro_v419", "P_IGUAL_NP_v419.md"),
     "en": os.path.join(HERE, "o_que_fica_claro_v419", "P_IGUAL_NP_v419_en.md")}
P18 = {"pt": os.path.join(os.path.dirname(HERE), "v418", "o_que_fica_claro_v418", "P_IGUAL_NP_v418.md"),
       "en": os.path.join(os.path.dirname(HERE), "v418", "o_que_fica_claro_v418", "P_IGUAL_NP_v418_en.md")}

TIT = {
    "pt": ("o custo do leitor não está demonstrado)", "um custo polinomial do leitor não está demonstrado)"),
    "en": ("the cost of the reader has not been shown)", "a polynomial cost of the reader has not been shown)"),
}
ITEM = {
    "pt": (
        "- **v419, a máquina das mortes, as famílias na fita e a rodada:** codificar e ler de volta é a identidade, e o lido da fita está em "
        "bijeção com as fórmulas (`codificar_e_ler_e_a_identidade`, `o_lido_da_fita_e_a_formula`, na pedra AFormulaComoFunctor) [REAL]; que a "
        "fórmula seja a sua própria codificação é leitura [INPUT/ONTO]. Toda função das fórmulas nos bits é seta da mesma categoria, e a "
        "fronteira é exatamente haver máquina de fita com relógio polinomial para `decideSAT` (`toda_resposta_e_transporte`, "
        "`o_relogio_nao_vem_do_functor`) [REAL]. A máquina das mortes, `mortesTM`, uma máquina de fita do Mathlib (`Turing.FinTM2`) que recebe "
        "só a fórmula, para com `decideSAT` em toda fórmula (`AMaquinaDasMortesNaFita.execucao`, `AMaquinaDasMortesDecide.a_ponte`), em no "
        "máximo 400·(L + 1)³·(M + 1)³ passos, sendo L o comprimento da fórmula codificada e M a maior sombra (`tempo_poli`) [REAL]: o custo "
        "dela está demonstrado, polinomial em L e em M, não em L sozinho. Em tempo polinomial na fita estão as fórmulas cujas cláusulas têm "
        "até dois lados (`o_triangulo_aberto_esta_em_P`, v418), as fórmulas cuja largura induzida na ordem das letras é logarítmica no "
        "comprimento (`a_largura_logaritmica_esta_em_P`) e a família dos pombos definida no kernel, com os pares diagonais, reconhecida pela "
        "escrita exata quando há menos buracos que pombos (`a_familia_PHP_na_fita`) [REAL]; essa família não é a casa dos pombos de Haken "
        "(1985) [KNOWN]. Um reconhecedor na fita seguro (só diz sim em fórmula sem Nome) e completo (diz sim em toda fórmula sem Nome) existe "
        "exatamente quando vale a fronteira (`a_parede_das_familias`) [REAL]. A autorredução de SAT, decisão ⇔ busca [KNOWN], está montada na "
        "fita, e haver um decisor completo de relógio polinomial é a própria fronteira (`a_fronteira_equivale_a_rodada`) [REAL]. Nenhuma "
        "destas pedras é termo da fronteira [OPEN]."),
    "en": (
        "- **v419, the machine of the deaths, the families on the tape and the round:** encoding and reading back is the identity, and what "
        "is read from the tape is in bijection with the formulas (`codificar_e_ler_e_a_identidade`, `o_lido_da_fita_e_a_formula`, in the "
        "stone AFormulaComoFunctor) [REAL]; that the formula is its own encoding is a reading [INPUT/ONTO]. Every function from the formulas "
        "to the bits is an arrow of the same category, and the frontier is exactly having a tape machine with a polynomial clock for "
        "`decideSAT` (`toda_resposta_e_transporte`, `o_relogio_nao_vem_do_functor`) [REAL]. The machine of the deaths, `mortesTM`, a Mathlib "
        "tape machine (`Turing.FinTM2`) that receives only the formula, halts with `decideSAT` on every formula "
        "(`AMaquinaDasMortesNaFita.execucao`, `AMaquinaDasMortesDecide.a_ponte`), within at most 400·(L + 1)³·(M + 1)³ steps, where L is the "
        "length of the encoded formula and M the largest shadow (`tempo_poli`) [REAL]: its cost is shown, polynomial in L and in M, not in L "
        "alone. In polynomial time on the tape are the formulas whose clauses have at most two sides (`o_triangulo_aberto_esta_em_P`, v418), "
        "the formulas whose induced width in the order of the letters is logarithmic in the length (`a_largura_logaritmica_esta_em_P`), and "
        "the pigeon family defined in the kernel, with the diagonal pairs, recognized by its exact writing when there are fewer holes than "
        "pigeons (`a_familia_PHP_na_fita`) [REAL]; this family is not Haken's pigeonhole family (1985) [KNOWN]. A recognizer on the tape that "
        "is safe (it says yes only on a formula without a Name) and complete (it says yes on every formula without a Name) exists exactly when "
        "the frontier holds (`a_parede_das_familias`) [REAL]. The self-reduction of SAT, decision ⇔ search [KNOWN], is assembled on the tape, "
        "and having a complete decider with a polynomial clock is the frontier itself (`a_fronteira_equivale_a_rodada`) [REAL]. None of "
        "these stones is a term of the frontier [OPEN]."),
}
ABERTO = {
    "pt": ("- Decidir SAT em tempo polinomial na máquina de fita que recebe só a fórmula:",
           "- Decidir SAT em tempo polinomial na máquina de fita que recebe só a fórmula: a fronteira na língua clássica (`AFronteira`), um "
           "custo polinomial do leitor na fita, no comprimento da fórmula codificada [OPEN]. Não é o alvo do gate. Desde a v417, o kernel traz "
           "que ela equivale à igualdade clássica das duas classes, à existência de um leitor de unidade fixa e a um relógio polinomial para a "
           "máquina, já escrita, que recebe só a fórmula [REAL]. Desde a v418, o kernel traz a máquina de fita que decide, com relógio de grau "
           "três, as fórmulas de cláusulas de até dois lados [REAL]. Desde a v419, o kernel traz a máquina das mortes, que decide toda fórmula "
           "na fita com relógio polinomial no comprimento e na maior sombra, e polinomial no comprimento quando a largura induzida na ordem "
           "das letras é logarítmica [REAL]; a fronteira equivale ainda a haver um decisor completo de relógio polinomial e a haver um "
           "reconhecedor na fita seguro e completo [REAL]. Para as fórmulas de três lados em geral, a máquina de relógio polinomial no "
           "comprimento não está construída e não está refutada [OPEN]."),
    "en": ("- Deciding SAT in polynomial time on the tape machine that receives only the formula:",
           "- Deciding SAT in polynomial time on the tape machine that receives only the formula: the frontier in the classical language "
           "(`AFronteira`), a polynomial cost of the reader on the tape, in the length of the encoded formula [OPEN]. It is not the target of "
           "the gate. Since v417, the kernel carries that it is equivalent to the classical equality of the two classes, to the existence of a "
           "fixed-unit reader and to a polynomial clock for the machine, already written, that receives only the formula [REAL]. Since v418, "
           "the kernel carries the tape machine that decides, with a clock of degree three, the formulas whose clauses have at most two sides "
           "[REAL]. Since v419, the kernel carries the machine of the deaths, which decides every formula on the tape with a clock polynomial "
           "in the length and in the largest shadow, and polynomial in the length when the induced width in the order of the letters is "
           "logarithmic [REAL]; the frontier is also equivalent to having a complete decider with a polynomial clock and to having a safe and "
           "complete recognizer on the tape [REAL]. For formulas of three sides in general, the machine with a clock polynomial in the length "
           "is not built and is not refuted [OPEN]."),
}
NAO_DIZ = {
    "pt": (" Validade no kernel não é creditação.",
           " Também não diz que a máquina das mortes decida em tempo polinomial no comprimento: o relógio dela é polinomial no comprimento e "
           "na maior sombra. Validade no kernel não é creditação."),
    "en": (" Validity in the kernel is not creditation.",
           " Nor does it say that the machine of the deaths decides in time polynomial in the length: its clock is polynomial in the length "
           "and in the largest shadow. Validity in the kernel is not creditation."),
}
V418_ITEM = {"pt": "- **v418, ", "en": "- **v418, "}

saida = {}
for lg in ("pt", "en"):
    b0 = open(P[lg], "rb").read()
    assert b0 == open(P18[lg], "rb").read(), ("the v419 page is no longer the v418 one, byte for byte", lg)
    t = b0.decode("utf-8")
    assert "\r" not in t
    L = t.split("\n")
    # (1) the title
    assert L[0].startswith("# ") and L[0].endswith(TIT[lg][0]) and t.count(TIT[lg][0]) == 1, (lg, "title")
    L[0] = L[0][: -len(TIT[lg][0])] + TIT[lg][1]
    # (2) the item of the v419, right after the item of the v418
    i18 = [i for i, x in enumerate(L) if x.startswith(V418_ITEM[lg])]
    assert len(i18) == 1 and L[i18[0] + 1] == "" and L[i18[0] + 2].startswith("## 3"), (lg, "the v418 item is not the last item of the arc")
    L.insert(i18[0] + 1, ITEM[lg])
    # (3) the first item of the open list
    ia = [i for i, x in enumerate(L) if x.startswith(ABERTO[lg][0])]
    assert len(ia) == 1, (lg, "open item", ia)
    L[ia[0]] = ABERTO[lg][1]
    # (4) what the section does not say
    inao = [i for i, x in enumerate(L) if x.endswith(NAO_DIZ[lg][0])]
    assert len(inao) == 1, (lg, "does not say", inao)
    L[inao[0]] = L[inao[0]][: -len(NAO_DIZ[lg][0])] + NAO_DIZ[lg][1]
    out = "\n".join(L).encode("utf-8")
    assert out.count(b"\n") == b0.count(b"\n") + 1
    for proibido in ("sem o leitor", "without the reader", "0.01203", "0,01203"):
        assert proibido not in out.decode("utf-8"), (lg, proibido)
    saida[lg] = (b0, out)
    print("%s: %d -> %d bytes; linhas %d -> %d" % (lg, len(b0), len(out), b0.count(b"\n"), out.count(b"\n")))
if "--seco" in sys.argv:
    sys.exit(0)
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
for lg, (b0, out) in saida.items():
    bak = P[lg] + ".bak_%s_igual_a_v418" % stamp
    open(bak, "wb").write(b0)
    assert open(bak, "rb").read() == b0
    tmp = P[lg] + ".tmp"
    open(tmp, "wb").write(out)
    assert open(tmp, "rb").read() == out
    os.replace(tmp, P[lg])
    print("gravado", os.path.basename(P[lg]), "| backup", os.path.basename(bak))

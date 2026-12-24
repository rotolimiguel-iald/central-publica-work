# -*- coding: utf-8 -*-
"""escrever_pnp_v420.py -- (gerencia c1; by hand) writes the v420 P = nP pages (o_que_fica_claro_v420\\P_IGUAL_NP_v420(.md|_en.md)) from the
frozen v419 pages (v419\\o_que_fica_claro_v419\\P_IGUAL_NP_v419(.md|_en.md), pinned here by sha256, read by script). Three changes, each
counted: (1) the item of the v420 in the arc, right after the item of the v419; (2) one sentence more at the end of the first item of the
open list; (3) one sentence more in what the section does not say. The title and every other byte stay. The source is never written.
Byte backup of an existing destination; temp -> read back -> replace.
usage: python -I -B -X utf8 escrever_pnp_v420.py [--seco]"""
import datetime
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = {"pt": os.path.join(os.path.dirname(HERE), "v419", "o_que_fica_claro_v419", "P_IGUAL_NP_v419.md"),
       "en": os.path.join(os.path.dirname(HERE), "v419", "o_que_fica_claro_v419", "P_IGUAL_NP_v419_en.md")}
SRC_SHA = {"pt": "00e28f210a071453890168ed8af0f4f36a81f602c543452c8d699aabacabd8a2",
           "en": "6ea2ffd307052dfb560cbc959eb41abbd04146d348010fd1c7586a0ada074fb7"}
DST = {"pt": os.path.join(HERE, "o_que_fica_claro_v420", "P_IGUAL_NP_v420.md"),
       "en": os.path.join(HERE, "o_que_fica_claro_v420", "P_IGUAL_NP_v420_en.md")}

ITEM = {
    "pt": (
        "- **v420, o operador da fronteira, o relógio do piso e o custo existencial do feixe:** o ato da fronteira é o primeiro ato do passo "
        "1 − β_TGL em que a leitura “o feixe é ao menos um” vale exatamente quando há Nome, em toda fórmula de n letras; ele é único, é onde a "
        "parte inteira do feixe passa a ser o número de Nomes, e vem no máximo no teto de (n + 1)·ln 2/β_TGL (`o_ato_da_fronteira_e_unico`, "
        "`o_ato_de_identidade`, `o_ato_da_fronteira_e_linear`) [REAL]. Do relógio do piso em diante, também linear em n, há Nome se e somente "
        "se o pagamento fica abaixo de β_TGL (`o_relogio_do_piso_decide`, `o_relogio_do_piso_e_linear`) [REAL]. Cada ato age sobre os 2ⁿ pesos "
        "das palavras de uma vez: contar atos não é contar passos de fita. A leitura existencial do feixe referencial do Nome é `decideSAT` "
        "(`a_leitura_existencial_e_a_resposta`) e existe na máquina de fita que recebe só a fórmula, a exaustiva, com o relógio "
        "2^L·(6L + 4) + 7L + 8 (`o_feixe_referencial_existe_na_fita`); a fronteira vale se e somente se essa mesma leitura existe ali com "
        "relógio polinomial (`a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`) [REAL]. O numerador inteiro da leitura exata "
        "de Jones, dividido pela sua potência de dois, é o número de Nomes (`o_avaliador_exato_le_a_identidade`) [REAL]; contar os Nomes é "
        "completo na classe de contagem de Valiant (1979) [KNOWN], e decidir não exige contar. Nenhuma destas pedras é termo da fronteira "
        "[OPEN]."),
    "en": (
        "- **v420, the operator of the frontier, the clock of the floor and the existential cost of the beam:** the act of the frontier is "
        "the first act of the step 1 − β_TGL at which the reading “the beam is at least one” holds exactly when there is a Name, on every "
        "formula of n letters; it is unique, is where the integer part of the beam becomes the number of Names, and comes at most at the "
        "ceiling of (n + 1)·ln 2/β_TGL (`o_ato_da_fronteira_e_unico`, `o_ato_de_identidade`, `o_ato_da_fronteira_e_linear`) [REAL]. From the "
        "clock of the floor on, also linear in n, there is a Name if and only if the payment drops below β_TGL (`o_relogio_do_piso_decide`, "
        "`o_relogio_do_piso_e_linear`) [REAL]. Each act acts on the 2ⁿ weights of the words at once: counting acts is not counting tape "
        "steps. The existential reading of the referential beam of the Name is `decideSAT` (`a_leitura_existencial_e_a_resposta`) and exists "
        "on the tape machine that receives only the formula, the exhaustive one, with the clock 2^L·(6L + 4) + 7L + 8 "
        "(`o_feixe_referencial_existe_na_fita`); the frontier holds if and only if that same reading exists there with a polynomial clock "
        "(`a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`) [REAL]. The integer numerator of the exact Jones reading, divided "
        "by its power of two, is the number of Names (`o_avaliador_exato_le_a_identidade`) [REAL]; counting the Names is complete in Valiant's "
        "counting class (1979) [KNOWN], and deciding does not require counting. None of these stones is a term of the frontier [OPEN]."),
}
ABERTO = {
    "pt": ("- Decidir SAT em tempo polinomial na máquina de fita que recebe só a fórmula:",
           " e a placa existe por contagem, sem a máquina que a constrói.",
           " Desde a v420, o kernel traz que a leitura existencial do feixe referencial do Nome, que é `decideSAT`, existe na máquina de fita "
           "que recebe só a fórmula, com relógio exponencial (`o_feixe_referencial_existe_na_fita`), e que a fronteira é haver para essa mesma "
           "leitura um relógio polinomial (`a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`) [REAL]: é a mesma proposição, "
           "não um termo dela."),
    "en": ("- Deciding SAT in polynomial time on the tape machine that receives only the formula:",
           " and the board exists by counting, without the machine that builds it.",
           " Since v420, the kernel carries that the existential reading of the referential beam of the Name, which is `decideSAT`, exists on "
           "the tape machine that receives only the formula, with an exponential clock (`o_feixe_referencial_existe_na_fita`), and that the "
           "frontier is there being a polynomial clock for that same reading "
           "(`a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`) [REAL]: it is the same proposition, not a term of it."),
}
NAO_DIZ = {
    "pt": (" Validade no kernel não é creditação.",
           " Também não diz que o número linear de atos do operador da fronteira seja um custo polinomial na fita: cada ato age sobre os 2ⁿ "
           "pesos das palavras, e a leitura existencial do feixe referencial só está na fita com relógio exponencial. Validade no kernel não é "
           "creditação."),
    "en": (" Validity in the kernel is not creditation.",
           " Nor does it say that the linear number of acts of the operator of the frontier is a polynomial cost on the tape: each act acts "
           "on the 2ⁿ weights of the words, and the existential reading of the referential beam is on the tape only with an exponential clock. "
           "Validity in the kernel is not creditation."),
}
V419_ITEM = "- **v419, "

saida = {}
for lg in ("pt", "en"):
    b0 = open(SRC[lg], "rb").read()
    assert hashlib.sha256(b0).hexdigest() == SRC_SHA[lg], ("the v419 page is not the pinned one", lg)
    t = b0.decode("utf-8")
    assert "\r" not in t
    L = t.split("\n")
    # (1) the item of the v420, right after the item of the v419, which must be the last item of the arc
    i19 = [i for i, x in enumerate(L) if x.startswith(V419_ITEM)]
    assert len(i19) == 1 and L[i19[0] + 1] == "" and L[i19[0] + 2].startswith("## 3"), (lg, "the v419 item is not the last item of the arc")
    L.insert(i19[0] + 1, ITEM[lg])
    # (2) one sentence more at the end of the first item of the open list
    ia = [i for i, x in enumerate(L) if x.startswith(ABERTO[lg][0])]
    assert len(ia) == 1 and L[ia[0]].endswith(ABERTO[lg][1]), (lg, "open item", ia)
    L[ia[0]] = L[ia[0]] + ABERTO[lg][2]
    # (3) what the section does not say
    inao = [i for i, x in enumerate(L) if x.endswith(NAO_DIZ[lg][0])]
    assert len(inao) == 1 and L[inao[0] - 2].startswith("## 5"), (lg, "does not say", inao)
    L[inao[0]] = L[inao[0]][: -len(NAO_DIZ[lg][0])] + NAO_DIZ[lg][1]
    out = "\n".join(L).encode("utf-8")
    assert out.count(b"\n") == b0.count(b"\n") + 1 and L[0] == t.split("\n")[0]
    for proibido in ("sem o leitor", "without the reader", "0.01203", "0,01203"):
        assert proibido not in out.decode("utf-8"), (lg, proibido)
    saida[lg] = (b0, out)
    print("%s: %d -> %d bytes; linhas %d -> %d; sha16 %s" % (lg, len(b0), len(out), b0.count(b"\n"), out.count(b"\n"),
                                                           hashlib.sha256(out).hexdigest()[:16]))
if "--seco" in sys.argv:
    sys.exit(0)
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
os.makedirs(os.path.dirname(DST["pt"]), exist_ok=True)
for lg, (b0, out) in saida.items():
    if os.path.exists(DST[lg]):
        old = open(DST[lg], "rb").read()
        if old == out:
            print("igual, nada a gravar:", os.path.basename(DST[lg]))
            continue
        bak = DST[lg] + ".bak_%s" % stamp
        open(bak, "wb").write(old)
        assert open(bak, "rb").read() == old
    tmp = DST[lg] + ".tmp"
    open(tmp, "wb").write(out)
    assert open(tmp, "rb").read() == out
    os.replace(tmp, DST[lg])
    print("gravado", os.path.basename(DST[lg]))

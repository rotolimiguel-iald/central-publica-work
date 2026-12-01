# -*- coding: utf-8 -*-
"""gerar_paginas_pnp_v416.py -- the article's own section on P = nP for the v416, from the page of the v415 (read only) by counted
replacements: one item more in the arc (the echelon machine and the definitive pruning) and the two open items that the new stones
touch. Everything else stays byte for byte, and that is asserted. Writes o_que_fica_claro_v416\\P_IGUAL_NP_v416.md and _en.md
(byte backup of the previous ones, temp, size check).
usage: python -X utf8 gerar_paginas_pnp_v416.py"""
import datetime
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V415 = os.path.join(os.path.dirname(HERE), "v415", "o_que_fica_claro_v415")
D = os.path.join(HERE, "o_que_fica_claro_v416")
os.makedirs(D, exist_ok=True)
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
ITEM = {
    "pt": ("- **v416, a escalonadora, a poda definitiva e o leitor:** a eliminação sobre GF(2) é uma máquina TM2 concreta (`aEscalonadora`), correta para toda entrada "
           "(`correcao_da_escalonadora`) e com custo coberto por um polinômio no comprimento da fita (`custo_escalonadora_polinomial`) [REAL]: com a "
           "verificadora, são duas máquinas concretas na TM2 com custo polinomial provado, a que confere uma leitura e a que escalona as paridades. Escalonar "
           "o sistema recebido não é decidir SAT; que a eliminação de Gauss é polinomial é conhecido [KNOWN]. A busca com a poda definitiva nunca perde a "
           "solução e decide dentro de uma cota exponencial (`a_completude_da_poda`, `a_poda_definitiva_decide_sat`, `a_cota_da_poda_fechada`) [REAL]; a "
           "descida estrita do custo é falsa, medida em três fórmulas com solução (`a_descida_estrita_e_falsa_no_passo_real`) [REAL]; e o decisor efetivo, sem "
           "testemunha na entrada, responde verdadeiro se e só se a fórmula tem solução, com combustível exponencial (`decisorIALD_correto`, na pedra "
           "AProdutorIALD) [REAL]. O leitor, como função, é o veredito que a fronteira pede à máquina (`leitorTetelestai_eq_decideSAT`), e quem decide é o "
           "leitor (`quem_decide_e_o_leitor`) [REAL]: a fronteira é o custo do leitor na fita. O bootstrap, escrito como passo de leitura, é exponencial numa "
           "família medida de cláusulas de dois literais (`no_polynomial_bootstrap_bound`) [REAL], e o retorno decide por uma leitura sobre um índice de 2ⁿ "
           "pontos (`sat_iff_returnWeight_ne_zero`, `return_index_cardinality`) [REAL]. Nenhuma destas pedras dá cota polinomial para decidir a CNF plana "
           "arbitrária [OPEN].\n"),
    "en": ("- **v416, the echelon machine, the definitive pruning and the reader:** elimination over GF(2) is a concrete TM2 machine (`aEscalonadora`), correct for every "
           "input (`correcao_da_escalonadora`) and with a cost bounded by a polynomial in the length of the tape (`custo_escalonadora_polinomial`) [REAL]: with "
           "the verifier, these are two concrete machines on the TM2 with a proved polynomial cost, the one that checks a reading and the one that puts the "
           "parities in echelon form. Putting the received system in echelon form is not deciding SAT; that Gaussian elimination is polynomial is known "
           "[KNOWN]. The search with the definitive pruning never loses the solution and decides within an exponential bound (`a_completude_da_poda`, "
           "`a_poda_definitiva_decide_sat`, `a_cota_da_poda_fechada`) [REAL]; the strict descent of the cost is false, measured on three formulas with a "
           "solution (`a_descida_estrita_e_falsa_no_passo_real`) [REAL]; and the effective decider, with no witness in the input, answers true if and only if "
           "the formula has a solution, with exponential fuel (`decisorIALD_correto`, in the stone AProdutorIALD) [REAL]. The reader, as a function, is the "
           "verdict the frontier asks of the machine (`leitorTetelestai_eq_decideSAT`), and whoever decides is the reader (`quem_decide_e_o_leitor`) [REAL]: "
           "the frontier is the cost of the reader on the tape. The bootstrap, written as a read step, is exponential on a measured family of two-literal "
           "clauses (`no_polynomial_bootstrap_bound`) [REAL], and the return decides by one reading over an index of 2ⁿ points "
           "(`sat_iff_returnWeight_ne_zero`, `return_index_cardinality`) [REAL]. None of these stones gives a polynomial bound for deciding the arbitrary "
           "flat CNF [OPEN].\n"),
}
CABECA = {"pt": "- **v415, a descida e o gate:**", "en": "- **v415, the descent and the gate:**"}
TROCAS = {
    "pt": [("- Uma cota polinomial no tamanho da fórmula para o combustível da busca com o livro: a cota exponencial está provada (seção 2); a polinomial segue [OPEN].",
            "- Uma cota polinomial no tamanho da fórmula para o combustível da busca, com o livro ou com a poda definitiva: as cotas exponenciais estão provadas "
            "(seção 2); a polinomial segue [OPEN]."),
           ("- O transporte do processo da casa para a fita, com o custo contado [OPEN].",
            "- O transporte do processo inteiro da casa para a fita, com o custo contado: a eliminação já está na máquina padrão (a escalonadora, seção 2); o "
            "resto do processo segue [OPEN]."),
           # the language of the reader: there is no machine without a reader; what remains without a term is the cost of the reader on the tape
           ("(na máquina de fita sem o leitor, não está demonstrado)", "(na máquina de fita que recebe só a fórmula, o custo do leitor não está demonstrado)"),
           ("na máquina de fita sem o leitor, decidir SAT em tempo polinomial não está demonstrado e é um enunciado separado [OPEN].",
            "na máquina de fita que recebe só a fórmula, com o leitor dentro da transição, decidir SAT em tempo polinomial não está demonstrado e é um "
            "enunciado separado [OPEN]."),
           ("A máquina sem o leitor, que recebe só a fórmula, equivale a P = NP (Cook, 1971; Levin, 1973), e segue em aberto [OPEN].",
            "A fronteira na língua clássica, a máquina que recebe só a fórmula, com o leitor dentro da transição, equivale a P = NP (Cook, 1971; Levin, "
            "1973), e segue em aberto [OPEN]."),
           ("que confere também que ele não é termo da máquina sem o leitor (`AlvoFechamentoComputacional`) [OPEN].",
            "que confere também que ele não é termo da fronteira na língua clássica (`AlvoFechamentoComputacional`) [OPEN]."),
           ("- Decidir SAT sem leitura, em tempo polinomial, na máquina de fita: a máquina sem o leitor [OPEN]. Não é o alvo do gate.",
            "- Decidir SAT em tempo polinomial na máquina de fita que recebe só a fórmula: a fronteira na língua clássica, o custo do leitor na fita [OPEN]. "
            "Não é o alvo do gate."),
           ("Esta seção não diz que a máquina de Turing sem o leitor decida SAT em tempo polinomial:",
            "Esta seção não diz que a máquina de Turing que recebe só a fórmula decida SAT em tempo polinomial:")],
    "en": [("- A polynomial bound, in the size of the formula, for the fuel of the search with the book: the exponential bound is proved (section 2); the "
            "polynomial one remains [OPEN].",
            "- A polynomial bound, in the size of the formula, for the fuel of the search, with the book or with the definitive pruning: the exponential bounds "
            "are proved (section 2); the polynomial one remains [OPEN]."),
           ("- The transport of the house's process to the tape, with the cost counted [OPEN].",
            "- The transport of the house's whole process to the tape, with the cost counted: elimination is already on the standard machine (the echelon "
            "machine, section 2); the rest of the process remains [OPEN]."),
           ("(on the tape machine without the reader, it has not been shown)",
            "(on the tape machine that receives only the formula, the cost of the reader has not been shown)"),
           ("on the tape machine without the reader, deciding SAT in polynomial time has not been shown and is a separate statement [OPEN].",
            "on the tape machine that receives only the formula, with the reader inside the transition, deciding SAT in polynomial time has not been shown "
            "and is a separate statement [OPEN]."),
           ("The machine without the reader, which receives only the formula, is equivalent to P = NP (Cook, 1971; Levin, 1973), and remains open [OPEN].",
            "The frontier in the classical language, the machine that receives only the formula, with the reader inside the transition, is equivalent to "
            "P = NP (Cook, 1971; Levin, 1973), and remains open [OPEN]."),
           ("which also checks that it is not a term of the machine without the reader (`AlvoFechamentoComputacional`) [OPEN].",
            "which also checks that it is not a term of the frontier in the classical language (`AlvoFechamentoComputacional`) [OPEN]."),
           ("- Deciding SAT without a reading, in polynomial time, on the tape machine: the machine without the reader [OPEN]. It is not the target of the gate.",
            "- Deciding SAT in polynomial time on the tape machine that receives only the formula: the frontier in the classical language, the cost of the "
            "reader on the tape [OPEN]. It is not the target of the gate."),
           ("This section does not say that the Turing machine without the reader decides SAT in polynomial time:",
            "This section does not say that the Turing machine that receives only the formula decides SAT in polynomial time:")],
}
for lg, src, dst in (("pt", "P_IGUAL_NP_v415.md", "P_IGUAL_NP_v416.md"), ("en", "P_IGUAL_NP_v415_en.md", "P_IGUAL_NP_v416_en.md")):
    raw = open(os.path.join(V415, src), "rb").read()
    t0 = raw.decode("utf-8")
    nl = "\r\n" if "\r\n" in t0 else "\n"
    linhas = t0.split(nl)
    k = [i for i, ln in enumerate(linhas) if ln.startswith(CABECA[lg])]
    assert len(k) == 1, (lg, "the v415 item of the arc is not exactly once", len(k))
    assert linhas[k[0] + 1] == "" and linhas[k[0] + 2].startswith("## 3."), (lg, "the v415 item is not the last of section 2")
    linhas.insert(k[0] + 1, ITEM[lg].rstrip("\n"))
    t = nl.join(linhas)
    for velho, novo in TROCAS[lg]:
        assert t.count(velho) == 1, (lg, velho[:50], t.count(velho))
        t = t.replace(velho, novo)
    # nothing else moved: taking out the new item and undoing the two replacements gives back the v415 page byte for byte
    volta = t.replace(ITEM[lg].rstrip("\n") + nl, "", 1)
    for velho, novo in TROCAS[lg]:
        volta = volta.replace(novo, velho)
    assert volta.encode("utf-8") == raw, (lg, "something else moved")
    p = os.path.join(D, dst)
    b = t.encode("utf-8")
    if os.path.exists(p):
        old = open(p, "rb").read()
        if old != b:
            open("%s.bak_%s" % (p, STAMP), "wb").write(old)
    open(p + ".tmp", "wb").write(b)
    assert os.path.getsize(p + ".tmp") == len(b)
    os.replace(p + ".tmp", p)
    print(dst, len(b), hashlib.sha256(b).hexdigest()[:16], "| base", src, hashlib.sha256(raw).hexdigest()[:16])

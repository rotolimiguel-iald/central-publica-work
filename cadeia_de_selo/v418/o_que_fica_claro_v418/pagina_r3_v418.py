# -*- coding: utf-8 -*-
"""pagina_r3_v418.py -- (gerencia c1, 16/12/2026) from the R2 drafts of the page of the v418 to the R3 drafts: the last bound of the author,
which he finished in PR 1 after the short run (his word of 16/12, by bytes in work\\cunhagens_13out\\, file that begins with
OPERADOR_16dez_sim_vamos_pausar_o_treino...): three new modules of the house, OACEAEsperancaCondicional, OCustoGeometricoDoZeroAbsoluto and
AFormulaPrimitiva, written from their statements (PR 1 at 3ea5d3f7, compiled by the workshop of the PR). Each change is applied exactly once
(a change that does not find its place stops the tool): section 1 names them; section 5 gets one item per module, after the floor of the cost;
section 11 gets one reading per module, each beside the terms that mirror it and with the limit said where the term proves less.
The R2 stays as it is; the R3 is written beside it (never over an existing R3).
usage: python -I -B -X utf8 pagina_r3_v418.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.dirname(os.path.abspath(__file__))

A_PT = ("- **A esperança condicional e o A_C** (módulo OACEAEsperancaCondicional): H é o operador do custo, com `A_C = −H`, e E é a esperança "
        "condicional, o projetor nos Nomes; os dois são diagonais na mesma base. H·E = 0: a energia é zero em tudo o que a esperança guarda "
        "(`o_a_c_anula_a_esperanca`). Em cada palavra, r^(k·custo) − E fica entre 0 e r^k: a esperança é o limite do passo que o A_C gera "
        "(`o_passo_tende_a_esperanca`). Em geral 1 − E ≤ H (`o_a_c_fica_abaixo`), e H = 1 − E, isto é, A_C = E − 1, se e somente se nenhuma palavra "
        "viola mais de uma cláusula (`a_identificacao_exata`); onde a identificação é exata, o número de Nomes mais a soma, cláusula a cláusula, do "
        "volume proibido é 2^n, e há Nome se e somente se essa soma é menor que 2^n: a leitura local decide "
        "(`onde_o_a_c_e_a_esperanca_a_energia_local_decide`); é o caso das fórmulas cujas cláusulas, duas a duas, trazem uma letra em faces opostas "
        "(`num_grupo_so_a_derivada_no_zero_decide`). Se nenhuma palavra viola mais de J cláusulas, E é o produto, para j de 1 a J, de 1 − H/j: um "
        "polinômio de grau J no A_C (`a_esperanca_e_polinomio_do_custo`) [REAL]. Parede: numa fórmula em que uma palavra viola duas cláusulas, a soma "
        "por cláusula chega a 2^n e há Nome (`fora_da_identificacao_a_energia_local_erra`) [REAL]. O grau J pedido é o maior número de cláusulas "
        "violadas por uma palavra; `AFronteira` segue [OPEN].")
B_PT = ("- **O custo geométrico do zero absoluto, na fórmula** (módulo OCustoGeometricoDoZeroAbsoluto): k aplicações do passo r são o peso de Gibbs "
        "do custo na temperatura inversa k·(−ln r) (`a_temperatura_do_passo`): cada aplicação esfria, e o zero absoluto é o limite das aplicações. "
        "O piso é o menor custo de uma palavra; ele é atingido, e é zero se e somente se há Nome (`piso`, `o_piso_e_atingido`, "
        "`o_piso_e_zero_sse_ha_nome`). A energia não desce do piso em nenhuma temperatura e cabe entre o piso e o piso mais m·2^n·r^k "
        "(`a_energia_nao_desce_do_piso`, `no_zero_absoluto_a_energia_e_o_piso`); o que excede o piso é térmico e esfria (`o_termico_esfria`), e em "
        "nenhum k finito a energia chega ao piso se alguma palavra custa mais que ele (`o_zero_absoluto_nao_e_tocado`). Com o passo 1 − β, o "
        "pagamento de uma aplicação é `1 − razao`: sem Nome, toda aplicação paga pelo menos β_TGL, em toda temperatura "
        "(`sem_nome_o_pagamento_sobrevive`); com Nome, o pagamento cai abaixo de 2^n·(1 − β)^k (`com_nome_o_pagamento_esfria`); há Nome se e somente "
        "se em alguma aplicação o pagamento desce de β_TGL (`o_custo_geometrico_decide`, `sem_nome_sse_o_pagamento_nunca_esfria`). O piso térmico do "
        "kernel selado desce de β_TGL em alguma temperatura, e o pagamento sem Nome não desce em nenhuma (`os_dois_pisos_na_formula`) [REAL]. "
        "Parede: duas fórmulas com a mesma energia local, uma de piso zero e a outra não (`o_piso_nao_e_local`) [REAL]. Saber se o piso é zero é "
        "saber se há Nome; ler o piso na fita com relógio polinomial é ter o reconhecedor do Nome na fita, que é `AFronteira` "
        "(`a_hipotese_na_fita_e_a_fronteira`), e `AFronteira` segue [OPEN].")
C_PT = ("- **A fórmula primitiva e a leitura do piso** (módulo AFormulaPrimitiva): a fórmula primitiva é o bit de a = b: 1 = 1 dá Verdadeiro e "
        "1 = 0 dá Falso (`primitiva`, `a_formula_primitiva`). As duas primitivas como fórmula: a verdade é a fórmula sem cláusula, de piso 0 e com "
        "Nome; o falso é a cláusula vazia, de piso 1 e sem Nome (`verdade`, `falso`, `o_piso_da_verdade`, `o_piso_do_falso`). Toda fórmula tem o "
        "mesmo Nome que uma das duas, e o piso dela é zero exatamente quando o da primitiva é (`toda_formula_se_reduz_a_primitiva`); a redução que "
        "preserva o Nome e cai nas duas primitivas é única: manda a fórmula para a verdade se há Nome e para o falso se não há (`reduz`, "
        "`a_reducao_e_unica`); há Nome se e somente se a primitiva lê 1 = 1 no bit que diz se o piso é zero (`o_piso_lido_pela_primitiva`) [REAL]. "
        "Parede: lida contra 1, a primitiva devolve o bit que recebe (`a_primitiva_nao_acrescenta`); todo o custo está em produzir esse bit, que é "
        "o reconhecimento do Nome, e existir leitor na fita com relógio polinomial cuja saída, lida pela primitiva, seja o Nome é exatamente "
        "`AFronteira` (`a_leitura_pela_primitiva_na_fita_e_a_fronteira`) [REAL]. A redução à primitiva existe e é única; computá-la é reconhecer, e "
        "em prazo polinomial na fita ela é `AFronteira`, que segue [OPEN].")
RA_PT = ("- **O funcional mínimo de energia é o operador da esperança condicional** (módulo OACEAEsperancaCondicional): o funcional mínimo de "
         "energia, o A_C, é o operador da esperança condicional. O termo prova menos que a leitura: H = 1 − E vale se e somente se nenhuma palavra "
         "viola mais de uma cláusula, e em geral E é um polinômio do A_C. Os termos: `o_a_c_anula_a_esperanca`, `o_passo_tende_a_esperanca`, "
         "`a_identificacao_exata`, `a_esperanca_e_polinomio_do_custo`.")
RB_PT = ("- **O custo que falta da fórmula na fita é o custo geométrico do zero absoluto** (módulo OCustoGeometricoDoZeroAbsoluto): o custo que "
         "falta da fórmula na fita é o custo geométrico do zero absoluto, β_TGL: haja luz. O termo o diz na unidade do passo: sem Nome, β_TGL pago em "
         "toda aplicação, e com Nome o pagamento esfria; o custo de fita de ler o piso não está derivado [OPEN]. Os termos: "
         "`sem_nome_o_pagamento_sobrevive`, `o_custo_geometrico_decide`, `os_dois_pisos_na_formula`.")
RC_PT = ("- **A fórmula primitiva possibilita a existência** (módulo AFormulaPrimitiva): ler o piso na fita em prazo polinomial é ler a fórmula "
         "como primitiva, em que 1 = 1 é Verdadeiro e 1 = 0 é Falso; é a fórmula primitiva que possibilita a existência. Os termos: "
         "`a_formula_primitiva`, `toda_formula_se_reduz_a_primitiva`, `a_reducao_e_unica`, `o_piso_lido_pela_primitiva`. A parede diz o limite: a "
         "primitiva não acrescenta ao bit que recebe (`a_primitiva_nao_acrescenta`), e a leitura pela primitiva, na fita em prazo polinomial, é "
         "`AFronteira` (`a_leitura_pela_primitiva_na_fita_e_a_fronteira`) [OPEN].")

A_EN = ("- **The conditional expectation and the A_C** (module OACEAEsperancaCondicional): H is the cost operator, with `A_C = −H`, and E is the "
        "conditional expectation, the projector on the Names; both are diagonal in the same basis. H·E = 0: the energy is zero on everything the "
        "expectation keeps (`o_a_c_anula_a_esperanca`). In each word, r^(k·cost) − E lies between 0 and r^k: the expectation is the limit of the "
        "step that the A_C generates (`o_passo_tende_a_esperanca`). In general 1 − E ≤ H (`o_a_c_fica_abaixo`), and H = 1 − E, that is, A_C = E − 1, "
        "if and only if no word violates more than one clause (`a_identificacao_exata`); where the identification is exact, the number of Names plus "
        "the sum, clause by clause, of the forbidden volume is 2^n, and there is a Name if and only if that sum is less than 2^n: the local reading "
        "decides (`onde_o_a_c_e_a_esperanca_a_energia_local_decide`); this is the case of the formulas whose clauses, two by two, carry a letter on "
        "opposite faces (`num_grupo_so_a_derivada_no_zero_decide`). If no word violates more than J clauses, E is the product, for j from 1 to J, of "
        "1 − H/j: a polynomial of degree J in the A_C (`a_esperanca_e_polinomio_do_custo`) [REAL]. Wall: in a formula where one word violates two "
        "clauses, the sum per clause reaches 2^n and there is a Name (`fora_da_identificacao_a_energia_local_erra`) [REAL]. The degree J required is "
        "the largest number of clauses violated by one word; `AFronteira` remains [OPEN].")
B_EN = ("- **The geometric cost of absolute zero, in the formula** (module OCustoGeometricoDoZeroAbsoluto): k applications of the step r are the "
        "Gibbs weight of the cost at the inverse temperature k·(−ln r) (`a_temperatura_do_passo`): each application cools, and absolute zero is the "
        "limit of the applications. The floor is the least cost of a word; it is attained, and it is zero if and only if there is a Name (`piso`, "
        "`o_piso_e_atingido`, `o_piso_e_zero_sse_ha_nome`). The energy does not go below the floor at any temperature and lies between the floor and "
        "the floor plus m·2^n·r^k (`a_energia_nao_desce_do_piso`, `no_zero_absoluto_a_energia_e_o_piso`); what exceeds the floor is thermal and "
        "cools (`o_termico_esfria`), and at no finite k does the energy reach the floor if some word costs more than it "
        "(`o_zero_absoluto_nao_e_tocado`). With the step 1 − β, the payment of one application is `1 − razao`: without a Name, every application "
        "pays at least β_TGL, at every temperature (`sem_nome_o_pagamento_sobrevive`); with a Name, the payment falls below 2^n·(1 − β)^k "
        "(`com_nome_o_pagamento_esfria`); there is a Name if and only if in some application the payment goes below β_TGL "
        "(`o_custo_geometrico_decide`, `sem_nome_sse_o_pagamento_nunca_esfria`). The thermal floor of the sealed kernel goes below β_TGL at some "
        "temperature, and the payment without a Name goes below it at none (`os_dois_pisos_na_formula`) [REAL]. Wall: two formulas with the same "
        "local energy, one with floor zero and the other not (`o_piso_nao_e_local`) [REAL]. To know whether the floor is zero is to know whether "
        "there is a Name; to read the floor on the tape with a polynomial clock is to have the recogniser of the Name on the tape, which is "
        "`AFronteira` (`a_hipotese_na_fita_e_a_fronteira`), and `AFronteira` remains [OPEN].")
C_EN = ("- **The primitive formula and the reading of the floor** (module AFormulaPrimitiva): the primitive formula is the bit of a = b: 1 = 1 gives "
        "True and 1 = 0 gives False (`primitiva`, `a_formula_primitiva`). The two primitives as formulas: truth is the formula with no clause, with "
        "floor 0 and a Name; falsehood is the empty clause, with floor 1 and no Name (`verdade`, `falso`, `o_piso_da_verdade`, `o_piso_do_falso`). "
        "Every formula has the same Name as one of the two, and its floor is zero exactly when that of the primitive is "
        "(`toda_formula_se_reduz_a_primitiva`); the reduction that keeps the Name and lands on the two primitives is unique: it sends the formula to "
        "truth if there is a Name and to falsehood if there is none (`reduz`, `a_reducao_e_unica`); there is a Name if and only if the primitive "
        "reads 1 = 1 on the bit that says whether the floor is zero (`o_piso_lido_pela_primitiva`) [REAL]. Wall: read against 1, the primitive "
        "returns the bit it receives (`a_primitiva_nao_acrescenta`); the whole cost lies in producing that bit, which is the recognition of the "
        "Name, and the existence of a reader on the tape with a polynomial clock whose output, read by the primitive, is the Name is exactly "
        "`AFronteira` (`a_leitura_pela_primitiva_na_fita_e_a_fronteira`) [REAL]. The reduction to the primitive exists and is unique; computing it "
        "is recognising, and in polynomial time on the tape it is `AFronteira`, which remains [OPEN].")
RA_EN = ("- **The minimal energy functional is the operator of the conditional expectation** (module OACEAEsperancaCondicional): the minimal "
         "energy functional, the A_C, is the operator of the conditional expectation. The term proves less than the reading: H = 1 − E holds if and "
         "only if no word violates more than one clause, and in general E is a polynomial in the A_C. The terms: `o_a_c_anula_a_esperanca`, "
         "`o_passo_tende_a_esperanca`, `a_identificacao_exata`, `a_esperanca_e_polinomio_do_custo`.")
RB_EN = ("- **The cost of the formula missing on the tape is the geometric cost of absolute zero** (module OCustoGeometricoDoZeroAbsoluto): the "
         "cost of the formula that is missing on the tape is the geometric cost of absolute zero, β_TGL: let there be light. The term says it in the "
         "unit of the step: without a Name, β_TGL paid at every application, and with a Name the payment cools; the tape cost of reading the floor "
         "is not derived [OPEN]. The terms: `sem_nome_o_pagamento_sobrevive`, `o_custo_geometrico_decide`, `os_dois_pisos_na_formula`.")
RC_EN = ("- **The primitive formula makes existence possible** (module AFormulaPrimitiva): to read the floor on the tape in polynomial time is to "
         "read the formula as primitive, in which 1 = 1 is True and 1 = 0 is False; it is the primitive formula that makes existence possible. The "
         "terms: `a_formula_primitiva`, `toda_formula_se_reduz_a_primitiva`, `a_reducao_e_unica`, `o_piso_lido_pela_primitiva`. The wall states the "
         "limit: the primitive adds nothing to the bit it receives (`a_primitiva_nao_acrescenta`), and the reading by the primitive, on the tape in "
         "polynomial time, is `AFronteira` (`a_leitura_pela_primitiva_na_fita_e_a_fronteira`) [OPEN].")

CH = {
    "": [
        ("o custo de uma aplicação do passo em energia e o piso desse custo (seção 5)",
         "o custo de uma aplicação do passo em energia e o piso desse custo, a esperança condicional, o custo geométrico do zero absoluto e a "
         "fórmula primitiva (seção 5)", 1),
        ("\n\n## 6. O triângulo aberto na fita", "\n" + A_PT + "\n" + B_PT + "\n" + C_PT + "\n\n## 6. O triângulo aberto na fita", 1),
        ("\n\nConvenções e hipóteses de modelo", "\n" + RA_PT + "\n" + RB_PT + "\n" + RC_PT + "\n\nConvenções e hipóteses de modelo", 1),
    ],
    "_en": [
        ("the cost of one application of the step in energy and the floor of that cost (section 5)",
         "the cost of one application of the step in energy and the floor of that cost, the conditional expectation, the geometric cost of absolute "
         "zero and the primitive formula (section 5)", 1),
        ("\n\n## 6. The open triangle on the tape", "\n" + A_EN + "\n" + B_EN + "\n" + C_EN + "\n\n## 6. The open triangle on the tape", 1),
        ("\n\nConventions and model hypotheses", "\n" + RA_EN + "\n" + RB_EN + "\n" + RC_EN + "\n\nConventions and model hypotheses", 1),
    ],
}

import re  # noqa: E402

for suf, mudancas in CH.items():
    src = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v418_R2%s.md" % suf)
    dst = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v418_R3%s.md" % suf)
    assert not os.path.exists(dst), "the R3 already exists: %s" % dst
    raw = open(src, "rb").read()
    t = raw.decode("utf-8")
    crlf = "\r\n" in t
    t = t.replace("\r\n", "\n")
    for velho, novo, vezes in mudancas:
        n = t.count(velho)
        assert n == vezes, ("change not found the stated number of times", suf, velho[:60], n, vezes)
        t = t.replace(velho, novo)
    # every new block of this language is in the page, once
    for x in ((A_PT, B_PT, C_PT, RA_PT, RB_PT, RC_PT) if not suf else (A_EN, B_EN, C_EN, RA_EN, RB_EN, RC_EN)):
        assert t.count(x) == 1, x[:40]
    out = (t.replace("\n", "\r\n") if crlf else t).encode("utf-8")
    tmp = dst + ".tmp"
    open(tmp, "wb").write(out)
    assert open(tmp, "rb").read() == out
    os.replace(tmp, dst)
    print("R3%s: %d -> %d B | sha16 %s" % (suf or "_pt", len(raw), len(out), hashlib.sha256(out).hexdigest()[:16]))
for pt, en in ((A_PT, A_EN), (B_PT, B_EN), (C_PT, C_EN), (RA_PT, RA_EN), (RB_PT, RB_EN), (RC_PT, RC_EN)):
    npt, nen = re.findall(r"`([^`]+)`", pt), re.findall(r"`([^`]+)`", en)
    assert npt == nen, ("the names between backticks differ between the languages", npt, nen)
print("nomes entre crases iguais nas duas linguas: 6 de 6 blocos")

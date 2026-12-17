# -*- coding: utf-8 -*-
"""fechar_pagina_v418.py -- (gerencia c1) from the R1 draft of the page to the R2 draft: the few changes of the review, each applied exactly
the number of times stated (a change that does not find its sentence stops the tool). The R1 stays as it is; the R2 is written beside it.
What the changes are: (a) three powers whose exponent was a code span (LaTeX cannot raise a code span: said in words); (b) the gate «of the
v417», as the page of the v417 said «of the v416»; (c) the item of the Bell basis names the object of its module (the fixed subspace of the
mirror) so it does not collide with the adopted definition of the binding sector in the next item (the line of the bound pair); (d) the
sentences the phrase guard of the um.py refuses (the run passes the section through it): the dry negation of the tape steps, the equation
of the Bell vector with the name Ω and the payment said of the reader; (e) the portao of text of G1, rule 2 (below, with pinned counts).
usage: python -I -B -X utf8 fechar_pagina_v418.py"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "o_que_fica_claro_v418")
CH = {
    "": [
        ("(1 − β)^(`custoCNF φ x`)", "(1 − β) elevado a `custoCNF φ x`", 1),
        ("(1 − β)^(k · `custoCNF φ x`)", "(1 − β) elevado a k · `custoCNF φ x`", 1),
        ("O gate é o da versão anterior, sem mudança de regra", "O gate é o da v417, sem mudança de regra", 1),
        ("A forma que fecha: o setor de ligação é o subespaço fixo do espelho, de dimensão dois, gerado por Φ⁺ e Ψ⁺",
         "O subespaço fixo do espelho, que o módulo chama de setor de ligação, tem dimensão dois e é gerado por Φ⁺ e Ψ⁺", 1),
        ("atingido só no setor de ligação quando V₀ ≠ 0", "atingido só nesse subespaço quando V₀ ≠ 0", 1),
        ("o preço de reconhecer (seção 5)", "o preço de reconhecer, o custo de uma aplicação do passo em energia e o piso desse custo (seção 5)", 1),
        ("\n\n## 6. O triângulo aberto na fita",
         "\n- **O custo de uma aplicação e o funcional de energia** (módulo OCustoDeUmaAplicacao): a energia do estado da fórmula depois de k aplicações do passo, "
         "`energia φ r k`, é a média do custo com os pesos r^(k·custo): o numerador `numer` dividido pelo feixe. O numerador é o funcional de energia que o kernel já "
         "traz, `re ⟨v, H v⟩` com `A_C = −H`, lido no estado de pesos s^(k·custo), com r = s² (`a_energia_do_estado_e_o_a_c`). Para toda fórmula de m cláusulas: a "
         "energia não é negativa e cabe em m (`a_energia_nao_e_negativa`, `a_energia_cabe_em_m`); no estado inicial ela é local, a soma, cláusula a cláusula, do "
         "volume proibido, dividida por 2^n (`no_estado_inicial_a_energia_e_local`); uma aplicação do passo 1 − β, com 0 ≤ β < 1, tira da leitura no máximo β vezes "
         "a energia, `1 − razao ≤ β · energia` (`bernoulli`, `o_passo_tira_no_maximo_beta_vezes_a_energia`); sem Nome a energia não desce de um, e com Nome ela "
         "fica abaixo de m·2^n·r^k (`sem_nome_a_energia_nao_desce_de_um`, `com_nome_a_energia_cai`); paga a cauda, m·2^n·r^k < 1, há Nome se e somente se a energia "
         "é menor que um (`a_energia_decide`); e a energia somada ao longo de k aplicações não passa de k·m (`o_custo_total_em_energia`) [REAL]. Parede: a energia "
         "local, a de k = 0, é a mesma em duas fórmulas, uma com Nome e a outra sem (`a_energia_local_nao_decide`) [REAL]. A cota k·m é polinomial na unidade do "
         "funcional; de k = 1 em diante a energia é um quociente de somas sobre as 2^n palavras, e que a unidade do funcional seja passo de fita não está provado: "
         "`AFronteira` segue [OPEN].\n"
         "- **O piso do custo** (módulo OPisoDoCusto): o que uma aplicação do passo tira da leitura, em nats, ln feixe(k) − ln feixe(k+1), não passa de "
         "−ln r vezes a energia do estado (`o_passo_cobra_a_informacao`; a prova é a reta tangente da exponencial, `a_reta_tangente`, somada com os pesos do "
         "estado); somada ao longo de K aplicações, a informação tirada das 2^n palavras, n·ln 2 − ln feixe(K), não passa de −ln r vezes a energia somada "
         "(`o_piso_do_custo`); com o passo 1 − β, a energia somada é pelo menos a informação tirada dividida por −ln(1 − β) (`o_piso_do_custo_em_beta`) [REAL]. "
         "A energia paga fica entre esse piso e o teto k·m: o teto decorre só de cada energia caber em m, e o piso usa β. Os dois estão na unidade do "
         "funcional; `AFronteira` segue [OPEN].\n\n## 6. O triângulo aberto na fita", 1),
        ("\n\nConvenções e hipóteses de modelo, nomeadas, que os teoremas citam e não provam:",
         "\n- **O custo de uma aplicação é o funcional mínimo de energia** (módulo OCustoDeUmaAplicacao): o custo de uma aplicação do passo é o funcional mínimo "
         "de energia, o A_C. Os termos: `a_energia_do_estado_e_o_a_c`, `o_passo_tira_no_maximo_beta_vezes_a_energia`, `a_energia_decide`.\n\n"
         "Convenções e hipóteses de modelo, nomeadas, que os teoremas citam e não provam:", 1),
        # (d) the phrase guard of the um.py: the run passes this section through it and refuses any violation (F59a, F21, F59b)
        ("O relógio conta cláusulas, não passos de fita;", "O relógio conta cláusulas, e a sua tradução em passos de fita não está tipada aqui;", 1),
        ("o relógio conta restos, não passos de fita [OPEN]", "o relógio conta restos, e a sua tradução em passos de fita não está tipada [OPEN]", 1),
        ("e conta sucessões, não passos de fita;", "e conta sucessões, cuja tradução em passos de fita não está tipada;", 1),
        ("o prazo conta sucessões, não passos de fita [OPEN]", "o prazo conta sucessões, e a sua tradução em passos de fita não está tipada [OPEN]", 1),
        ("é a reta do par ligado Ω = Φ⁺, que dentro do setor do espelho é o que a paridade −1 isola.",
         "é a reta do par ligado, o vetor de Bell Φ⁺, que os módulos de H4 chamam de Ω (nome local de H4, não o vácuo de Fock) e que, dentro do setor do "
         "espelho, é o que a paridade −1 isola.", 1),
        ("agindo no primeiro fator de H4 e Ω = Φ⁺.", "agindo no primeiro fator de H4, e seja Ω o vetor de Bell Φ⁺, nome local de H4.", 1),
        ("): Ω = Φ⁺ é separador e cíclico", "): o vetor de Bell Φ⁺, que o módulo chama de Ω, é separador e cíclico", 1),
        ("e o leitor por camadas paga 2·2^t nela (", "e o custo contado pelo leitor por camadas nela é pelo menos 2·2^t (", 1),
    ],
    "_en": [
        ("2^(`largura f k`)", "2^(largura f k)", 1),
        ("(1 − β)^(`custoCNF φ x`)", "(1 − β) to the power `custoCNF φ x`", 1),
        ("(1 − β)^(k · `custoCNF φ x`)", "(1 − β) to the power k · `custoCNF φ x`", 1),
        ("The gate is that of the previous version, with no change of rule", "The gate is that of v417, with no change of rule", 1),
        ("The form that closes: the binding sector is the fixed subspace of the mirror, of dimension two, generated by Φ⁺ and Ψ⁺",
         "The fixed subspace of the mirror, which the module calls the binding sector, has dimension two and is generated by Φ⁺ and Ψ⁺", 1),
        ("attained only in the binding sector when V₀ ≠ 0", "attained only in that subspace when V₀ ≠ 0", 1),
        ("the price of recognising (section 5)", "the price of recognising, the cost of one application of the step in energy and the floor of that cost (section 5)", 1),
        ("\n\n## 6. The open triangle on the tape",
         "\n- **The cost of one application and the energy functional** (module OCustoDeUmaAplicacao): the energy of the state of the formula after k applications of "
         "the step, `energia φ r k`, is the mean of the cost with the weights r^(k·cost): the numerator `numer` divided by the bundle. The numerator is the energy "
         "functional the kernel already carries, `re ⟨v, H v⟩` with `A_C = −H`, read in the state of weights s^(k·cost), with r = s² (`a_energia_do_estado_e_o_a_c`). "
         "For every formula of m clauses: the energy is not negative and fits in m (`a_energia_nao_e_negativa`, `a_energia_cabe_em_m`); in the initial state it is "
         "local, the sum, clause by clause, of the forbidden volume, divided by 2^n (`no_estado_inicial_a_energia_e_local`); one application of the step 1 − β, with "
         "0 ≤ β < 1, takes from the reading at most β times the energy, `1 − razao ≤ β · energia` (`bernoulli`, `o_passo_tira_no_maximo_beta_vezes_a_energia`); "
         "without a Name the energy does not go below one, and with a Name it stays below m·2^n·r^k (`sem_nome_a_energia_nao_desce_de_um`, `com_nome_a_energia_cai`); "
         "once the tail is paid, m·2^n·r^k < 1, there is a Name if and only if the energy is less than one (`a_energia_decide`); and the energy summed along k "
         "applications does not exceed k·m (`o_custo_total_em_energia`) [REAL]. Wall: the local energy, that of k = 0, is the same in two formulas, one with a Name "
         "and the other without (`a_energia_local_nao_decide`) [REAL]. The bound k·m is polynomial in the unit of the functional; from k = 1 on the energy is a "
         "quotient of sums over the 2^n words, and that the unit of the functional is a tape step is not proved: `AFronteira` remains [OPEN].\n"
         "- **The floor of the cost** (module OPisoDoCusto): what one application of the step takes from the reading, in nats, ln feixe(k) − ln feixe(k+1), "
         "does not exceed −ln r times the energy of the state (`o_passo_cobra_a_informacao`; the proof is the tangent line of the exponential, `a_reta_tangente`, "
         "summed with the weights of the state); summed along K applications, the information taken from the 2^n words, n·ln 2 − ln feixe(K), does not exceed "
         "−ln r times the summed energy (`o_piso_do_custo`); with the step 1 − β, the summed energy is at least the information taken divided by −ln(1 − β) "
         "(`o_piso_do_custo_em_beta`) [REAL]. The energy paid lies between this floor and the ceiling k·m: the ceiling comes only from each energy fitting in m, "
         "and the floor uses β. Both are in the unit of the functional; `AFronteira` remains [OPEN].\n\n"
         "## 6. The open triangle on the tape", 1),
        ("\n\nConventions and model hypotheses, named, that the theorems cite and do not prove:",
         "\n- **The cost of one application is the minimal energy functional** (module OCustoDeUmaAplicacao): the cost of one application of the step is the "
         "minimal energy functional, the A_C. The terms: `a_energia_do_estado_e_o_a_c`, `o_passo_tira_no_maximo_beta_vezes_a_energia`, `a_energia_decide`.\n\n"
         "Conventions and model hypotheses, named, that the theorems cite and do not prove:", 1),
        # (d) the phrase guard of the um.py (F21, F59b; the four sentences of the tape steps follow the PT ones, which F59a refuses)
        ("The clock counts clauses, not tape steps;", "The clock counts clauses, and its translation into tape steps is not typed here;", 1),
        ("the clock counts remainders, not tape steps [OPEN]", "the clock counts remainders, and its translation into tape steps is not typed [OPEN]", 1),
        ("and it counts successions, not tape steps;", "and it counts successions, whose translation into tape steps is not typed;", 1),
        ("the deadline counts successions, not tape steps [OPEN]", "the deadline counts successions, and its translation into tape steps is not typed [OPEN]", 1),
        ("is the line of the bound pair Ω = Φ⁺, which inside the sector of the mirror is what the parity −1 isolates.",
         "is the line of the bound pair, the Bell vector Φ⁺, which the modules of H4 call Ω (a local name in H4, not the Fock vacuum) and which, inside the "
         "sector of the mirror, is what the parity −1 isolates.", 1),
        ("acting on the first factor of H4 and Ω = Φ⁺.", "acting on the first factor of H4, and let Ω be the Bell vector Φ⁺, a local name in H4.", 1),
        ("): Ω = Φ⁺ is separating and cyclic", "): the Bell vector Φ⁺, which the module calls Ω, is separating and cyclic", 1),
        ("and the layered reader pays 2·2^t on it (", "and the cost counted by the layered reader on it is at least 2·2^t (", 1),
    ],
}
# (e) the portao of text of G1, rule 2 (the custody applies it to every public text; the page of the v417 carried no bare occurrence): in a
# sentence without a status word, «provada» -> «demonstrada», and «proved» -> «shown» after is/are/not/neither/nor/be/been/was/were and
# «demonstrated» elsewhere. The sentence split and the status words are those of the composer of the handoff; the counts are pinned.
STATUS = re.compile(r"validade|validity|≠|creditação|creditacao|accreditation|creditation|judgement|nature", re.I)
VERBAL = {"is", "are", "not", "neither", "nor", "be", "been", "was", "were"}
PORTAO = {"": 5, "_en": 35}


def portao(t, suf):
    n = [0]

    def frase(s):
        if STATUS.search(s):
            return s
        if suf == "":
            s2, k = re.subn(r"\bprovada\b", "demonstrada", s)
            n[0] += k
            return s2

        def w(m):
            pv = re.search(r"(\w+)\s+$", s[:m.start()])
            n[0] += 1
            return "shown" if pv and pv.group(1).lower() in VERBAL else "demonstrated"
        return re.sub(r"\bproved\b", w, s)
    out = []
    for ln in t.split("\n"):
        partes = re.split(r"((?<=[.;:!?])\s+)", ln)
        out.append("".join(frase(p) if i % 2 == 0 else p for i, p in enumerate(partes)))
    t2 = "\n".join(out)
    sobra = [s for s in re.split(r"(?<=[.;:!?])\s+|\n", t2) if re.search(r"\b(PROVADA|PROVED|provada|proved)\b", s) and not STATUS.search(s)]
    assert not sobra, (suf, sobra[:3])
    return t2, n[0]



for suf, changes in CH.items():
    src = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v418_R1%s.md" % suf)
    dst = os.path.join(D, "RASCUNHO_O_QUE_FICA_CLARO_v418_R2%s.md" % suf)
    b = open(src, "rb").read()
    crlf = b"\r\n" in b
    t = b.decode("utf-8").replace("\r\n", "\n")
    for old, new, n in changes:
        assert t.count(old) == n, (suf, old[:50], t.count(old), n)
        t = t.replace(old, new)
    t, npor = portao(t, suf)
    assert npor == PORTAO[suf], ("portao", suf, npor, PORTAO[suf])
    out = (t.replace("\n", "\r\n") if crlf else t).encode("utf-8")
    tmp = dst + ".tmp"
    open(tmp, "wb").write(out)
    assert os.path.getsize(tmp) == len(out)
    os.replace(tmp, dst)
    print("R1", os.path.basename(src), hashlib.sha256(b).hexdigest()[:16], "-> R2", os.path.basename(dst), hashlib.sha256(out).hexdigest()[:16], len(out), "bytes;", len(changes), "trocas;", npor, "do portao")

# -*- coding: utf-8 -*-
"""The P = nP pages of v418: the v417 pages plus the item of the version (section 2) and one sentence in section 4.

Reads   v417\\o_que_fica_claro_v417\\P_IGUAL_NP_v417.md / _en.md (never changed)
Writes  o_que_fica_claro_v418\\P_IGUAL_NP_v418.md / _en.md
Checks  every anchor occurs exactly once; every `name` cited in the new text is a declaration of the module the text names
        (looked up in limpas\\TGLExt, and for a module not yet there, in the newest frozen snapshot); PT and EN cite the same names.
Usage   python montar_pagina_pnp_v418.py [--so-conferir]
"""
import glob
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
V417 = os.path.join(os.path.dirname(HERE), "v417", "o_que_fica_claro_v417")
OUT = os.path.join(HERE, "o_que_fica_claro_v418")
LIMPAS = os.path.join(HERE, "limpas", "TGLExt")


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


# (module, [names]) cited by the new item, in the order of the text
CITA = [
    ("AParedeDaCota", ["a_parede", "a_parede_desenhada"]),
    ("AMaquinaDasSetas", ["a_leitura_das_setas_e_polinomial", "a_seta_na_fita", "o_triangulo_aberto_esta_em_P"]),
    ("OFechoComoProjecao", ["o_fecho_e_projecao", "a_resposta_esta_no_ponto_fixo"]),
    ("OTerceiroLadoNaoFecha", ["o_terceiro_lado_nao_fecha_na_largura_tres"]),
    ("ORelogioDoPareamento", ["o_relogio_do_pareamento", "tetelestai_no_corte", "a_cota_em_aplicacoes_nao_e_cota_de_fita"]),
    ("OPrecoDoReconhecimento", ["a_hipotese_na_fita_e_a_fronteira"]),
    ("OCustoDeUmaAplicacao", ["a_energia_do_estado_e_o_a_c", "o_custo_total_em_energia", "a_energia_decide"]),
    ("OPisoDoCusto", ["o_piso_do_custo_em_beta"]),
]

ITEM = {
    "pt": (
        "- **v418, a parede do leitor, as cláusulas de dois lados na fita e o passo 1 − β:** a fronteira equivale a existir uma máquina `TM2` que computa "
        "`decideSAT` nas codificações da casa com relógio dominado por um polinômio (`a_parede`, na pedra AParedeDaCota), e o mesmo termo junta o que cada regra "
        "de leitura custa na forma em que foi tipada (`a_parede_desenhada`) [REAL]: são cotas dessas regras, não cota inferior para toda máquina. A leitura que só "
        "segue setas está escrita como máquina `Turing.FinTM2` fixa, que recebe só a fórmula e para com o seu bit dentro de um relógio de grau três no comprimento "
        "da entrada (`a_leitura_das_setas_e_polinomial`, na pedra AMaquinaDasSetas); nas fórmulas de cláusulas de até dois lados esse bit é o veredito "
        "(`a_seta_na_fita`, `o_triangulo_aberto_esta_em_P`) [REAL]. Que as fórmulas de cláusulas de dois literais se decidem em tempo polinomial é conhecido "
        "[KNOWN]; com três lados o bit dessa máquina não é o veredito. O fecho de uma inscrição é projeção, e a cláusula vazia está nele se e só se a fórmula não "
        "tem solução (`o_fecho_e_projecao`, `a_resposta_esta_no_ponto_fixo`, na pedra OFechoComoProjecao); truncado em largura três, com a seta entre duas "
        "cláusulas, ele nunca inscreve a cláusula vazia numa fórmula sem solução de dezesseis cláusulas de três lados "
        "(`o_terceiro_lado_nao_fecha_na_largura_tres`, na pedra OTerceiroLadoNaoFecha) [REAL]: é a parede dessa regra nessa largura, não de toda máquina. O passo "
        "de fator 1 − β, aplicado um número de vezes linear no número de letras, decide por uma razão lida com erro menor que β/4, e a regra de parada responde "
        "certo (`o_relogio_do_pareamento`, `tetelestai_no_corte`, na pedra ORelogioDoPareamento) [REAL]; cada aplicação é uma soma sobre as 2ⁿ palavras, e a cota "
        "em aplicações não é cota de fita (`a_cota_em_aplicacoes_nao_e_cota_de_fita`) [REAL]. Um reconhecedor realizado por máquina de fita com relógio "
        "polinomial é exatamente a fronteira (`a_hipotese_na_fita_e_a_fronteira`, na pedra OPrecoDoReconhecimento) [REAL]. O custo de uma aplicação, lido em "
        "energia, é o funcional de energia do kernel no estado da fórmula (`a_energia_do_estado_e_o_a_c`, na pedra OCustoDeUmaAplicacao); a energia somada em k "
        "aplicações não passa de k vezes o número de cláusulas (`o_custo_total_em_energia`), e, paga a cauda, a fórmula tem solução se e só se a energia é menor "
        "que um (`a_energia_decide`) [REAL]; a energia somada tem piso: ela é pelo menos a informação que as aplicações tiraram das 2ⁿ palavras dividida por "
        "−ln(1 − β) (`o_piso_do_custo_em_beta`, na pedra OPisoDoCusto) [REAL]; a unidade do funcional não é passo de fita. Nenhuma destas pedras é termo da "
        "fronteira [OPEN]."
    ),
    "en": (
        "- **v418, the wall of the reader, clauses of two sides on the tape and the step 1 − β:** the frontier is equivalent to the existence of a `TM2` machine "
        "that computes `decideSAT` on the encodings of the house with a clock dominated by a polynomial (`a_parede`, in the stone AParedeDaCota), and the same "
        "term gathers what each reading rule costs in the form in which it was typed (`a_parede_desenhada`) [REAL]: they are bounds of those rules, not a lower "
        "bound for every machine. The reading that only follows arrows is written as a fixed `Turing.FinTM2` machine, which receives only the formula and stops "
        "with its bit within a clock of degree three in the length of the input (`a_leitura_das_setas_e_polinomial`, in the stone AMaquinaDasSetas); on formulas "
        "whose clauses have at most two sides that bit is the verdict (`a_seta_na_fita`, `o_triangulo_aberto_esta_em_P`) [REAL]. That formulas of two-literal "
        "clauses are decided in polynomial time is known [KNOWN]; with three sides the bit of that machine is not the verdict. The closure of an inscription is "
        "a projection, and the empty clause is in it if and only if the formula has no solution (`o_fecho_e_projecao`, `a_resposta_esta_no_ponto_fixo`, in the "
        "stone OFechoComoProjecao); truncated at width three, with the arrow between two clauses, it never inscribes the empty clause on a formula without "
        "solution of sixteen clauses of three sides (`o_terceiro_lado_nao_fecha_na_largura_tres`, in the stone OTerceiroLadoNaoFecha) [REAL]: it is the wall of "
        "that rule at that width, not of every machine. The step of factor 1 − β, applied a number of times linear in the number of letters, decides by a ratio "
        "read with an error smaller than β/4, and the stopping rule answers correctly (`o_relogio_do_pareamento`, `tetelestai_no_corte`, in the stone "
        "ORelogioDoPareamento) [REAL]; each application is a sum over the 2ⁿ words, and the bound in applications is not a tape bound "
        "(`a_cota_em_aplicacoes_nao_e_cota_de_fita`) [REAL]. A recogniser realised by a tape machine with a polynomial clock is exactly the frontier "
        "(`a_hipotese_na_fita_e_a_fronteira`, in the stone OPrecoDoReconhecimento) [REAL]. The cost of one application, read in energy, is the energy functional "
        "of the kernel in the state of the formula (`a_energia_do_estado_e_o_a_c`, in the stone OCustoDeUmaAplicacao); the energy summed over k applications "
        "does not exceed k times the number of clauses (`o_custo_total_em_energia`), and, once the tail is paid, the formula has a solution if and only if the "
        "energy is less than one (`a_energia_decide`) [REAL]; the summed energy has a floor: it is at least the information the applications took from the 2ⁿ "
        "words divided by −ln(1 − β) (`o_piso_do_custo_em_beta`, in the stone OPisoDoCusto) [REAL]; the unit of the functional is not a tape step. None of "
        "these stones is a term of the frontier [OPEN]."
    ),
}

# (anchor, replacement) pairs, each anchor exactly once in the v417 page
TROCAS = {
    "pt": [
        ("Nenhuma destas pedras é termo da fronteira [OPEN].\n\n## 3. O gate: o caminho da computação",
         "Nenhuma destas pedras é termo da fronteira [OPEN].\n" + ITEM["pt"] + "\n\n## 3. O gate: o caminho da computação"),
        ("e a um relógio polinomial para a máquina, já escrita, que recebe só a fórmula [REAL].",
         "e a um relógio polinomial para a máquina, já escrita, que recebe só a fórmula [REAL]. Desde a v418, o kernel traz a máquina de fita que decide, com "
         "relógio de grau três, as fórmulas de cláusulas de até dois lados [REAL]; para as de três lados a máquina de relógio polinomial não está construída e "
         "não está refutada [OPEN]."),
    ],
    "en": [
        ("None of these stones is a term of the frontier [OPEN].\n\n## 3. The gate: the path of computation",
         "None of these stones is a term of the frontier [OPEN].\n" + ITEM["en"] + "\n\n## 3. The gate: the path of computation"),
        ("and to a polynomial clock for the machine, already written, that receives only the formula [REAL].",
         "and to a polynomial clock for the machine, already written, that receives only the formula [REAL]. Since v418, the kernel carries the tape machine "
         "that decides, with a clock of degree three, the formulas whose clauses have at most two sides [REAL]; for those of three sides the machine with a "
         "polynomial clock is not built and is not refuted [OPEN]."),
    ],
}

SRC = {"pt": os.path.join(V417, "P_IGUAL_NP_v417.md"), "en": os.path.join(V417, "P_IGUAL_NP_v417_en.md")}
DST = {"pt": os.path.join(OUT, "P_IGUAL_NP_v418.md"), "en": os.path.join(OUT, "P_IGUAL_NP_v418_en.md")}
DECL = re.compile(r"^\s*(?:noncomputable\s+|private\s+|protected\s+)*(?:theorem|lemma|def|abbrev|instance|structure|inductive)\s+([A-Za-zÀ-ÿ_][\w'À-ÿ]*)", re.M)


def fonte_do_modulo(mod):
    p = os.path.join(LIMPAS, mod + ".lean")
    if os.path.isfile(p):
        return p, "limpas"
    cong = sorted(d for d in glob.glob(os.path.join(HERE, "congelado_prs_*")) if os.path.isfile(os.path.join(d, "MANIFESTO_PRS.json")))
    for d in reversed(cong):
        hit = glob.glob(os.path.join(d, "**", "TGLExt", mod + ".lean"), recursive=True)
        if hit:
            return hit[0], os.path.basename(d)
    return None, None


def main():
    so_conferir = "--so-conferir" in sys.argv
    falhas = []
    for mod, nomes in CITA:
        p, onde = fonte_do_modulo(mod)
        if not p:
            falhas.append("module not found: " + mod)
            continue
        decl = set(DECL.findall(rd(p).decode("utf-8")))
        for nm in nomes:
            if nm not in decl:
                falhas.append("%s: `%s` is not a declaration of the module (%s)" % (mod, nm, onde))
        print("%-26s %-28s %d nomes" % (mod, onde, len(nomes)))
    citados = [n for _, ns in CITA for n in ns]
    for lg in ("pt", "en"):
        no_texto = re.findall(r"`([^`]+)`", ITEM[lg])
        extra = [n for n in no_texto if n not in citados and n not in ("TM2", "decideSAT", "Turing.FinTM2")]
        falta = [n for n in citados if n not in no_texto]
        if extra or falta:
            falhas.append("%s: names in the text and in the list differ: extra %r, missing %r" % (lg, extra, falta))
        for mod, _ in CITA:
            if mod not in ITEM[lg]:
                falhas.append("%s: module %s is not named in the text" % (lg, mod))
    saida = {}
    for lg in ("pt", "en"):
        t = rd(SRC[lg]).decode("utf-8").replace("\r\n", "\n")
        for velho, novo in TROCAS[lg]:
            if t.count(velho) != 1:
                falhas.append("%s: anchor occurs %d times: %r" % (lg, t.count(velho), velho[:70]))
                continue
            t = t.replace(velho, novo)
        saida[lg] = t
    if falhas:
        for f in falhas:
            print("FALHA", f)
        return 2
    for lg in ("pt", "en"):
        b = saida[lg].encode("utf-8")
        print("%s: v417 %s (%d B) -> v418 %s (%d B)" % (lg, sha16(rd(SRC[lg])), len(rd(SRC[lg])), sha16(b), len(b)))
        if so_conferir:
            continue
        tmp = DST[lg] + ".tmp"
        with open(tmp, "wb") as f:
            f.write(b)
        assert os.path.getsize(tmp) == len(b)
        os.replace(tmp, DST[lg])
    print("so conferido" if so_conferir else "escritas")
    return 0


if __name__ == "__main__":
    sys.exit(main())

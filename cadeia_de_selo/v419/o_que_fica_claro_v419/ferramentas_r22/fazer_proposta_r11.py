"""Write the README proposal R11 of the v419 (for the custody session): the counts are read from the clean stones, the sizes are
measured here, and the file is written once (refuses to overwrite).

usage: python -I -B -X utf8 fazer_proposta_r11.py <folder of the v419 chain> <total of new modules of the house>
"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
SAIDA = "PROPOSTA_README_v419_R11_A_ORDEM_E_O_CUSTO_DAS_MORTES.md"


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def conta(L, rel):
    src = rd(os.path.join(L, *rel.split("/"))).decode("utf-8")
    t = len(re.findall(r"(?m)^(?:@\[[^\]\n]*\][ \t]*)?(?:theorem|lemma)\s+\S+", src))
    d = len(re.findall(r"(?m)^(?:noncomputable\s+)?(?:def|abbrev)\s+\S+", src))
    return t, d


def plural(n, um, muitos):
    return "%d %s" % (n, um if n == 1 else muitos)


def td(c):
    if c[1] == 0:
        return "%s, nenhuma definição" % plural(c[0], "teorema", "teoremas")
    return "%s e %s" % (plural(c[0], "teorema", "teoremas"), plural(c[1], "definição", "definições"))


def main():
    V, total = sys.argv[1], int(sys.argv[2])
    L = os.path.join(V, "limpas", "TGLExt")
    # the rule of counting is the one of the earlier proposals: checked on the two modules whose counts the R7 gives
    assert conta(L, "PombosNaFita418/AParedeDaMaquinaDasMortes.lean") == (31, 9), conta(L, "PombosNaFita418/AParedeDaMaquinaDasMortes.lean")
    assert conta(L, "Fronteira418/OEspelhoNaFita.lean") == (17, 7), conta(L, "Fronteira418/OEspelhoNaFita.lean")
    c1 = conta(L, "Fronteira418/ChainMortesS.lean")
    c2 = conta(L, "Fronteira418/ChainMortesSCanonico.lean")
    c3 = conta(L, "Fronteira418/ChainMortesSNaMaquina.lean")
    tres = conta(L, "Fronteira418/MortesEmTresLados.lean")
    nomes = conta(L, "Fronteira418/AsSetasComOsNomesNaFita.lean")
    custo = conta(L, "Fronteira418/OCustoEAOrdemDasMortes.lean")
    n_mod = len([1 for r, _, fs in os.walk(L) for f in fs if f.endswith(".lean")])
    assert n_mod == total, ("the clean stones are not the declared total", n_mod, total)

    ancora_en = "does not cover the whole family."
    ancora_pt = "não cobre a família inteira."
    r10 = rd(os.path.join(V, "PROPOSTA_README_v419_R10_LER_AS_SETAS_COM_OS_NOMES_E_A_FRONTEIRA.md")).decode("utf-8")
    assert r10.count(ancora_en) == 1 and r10.count(ancora_pt) == 1, "the sentence of the R10 is not the one this proposal follows"

    s1_en = ("At width three, the cost of this machine is in the order of the letters: for every exponent c there is a chain, with a "
             "Name and clauses of at most three sides, that the machine of the deaths answers in 400·((L + 1)³)² steps in its original "
             "letters and does not answer in L^c steps with the letters in inverted order (`a_ordem_e_o_custo`, in "
             "`Fronteira418.OCustoEAOrdemDasMortes`, on the bound of the rounds `chain_rodada_length_lower`, in "
             "`Fronteira418.ChainMortesSNaMaquina`) [REAL]; hence no polynomial in the length is a clock of it even on the formulas "
             "with a Name of at most three sides (`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. It is a wall of this machine, "
             "which kills the letters in the order of the tape; it does not say that every formula has a good order.")
    s1_pt = ("Na largura três, o custo desta máquina está na ordem das letras: para todo expoente c há uma cadeia, com Nome e "
             "cláusulas de até três lados, que a máquina das mortes responde em 400·((L + 1)³)² passos nas letras originais e não "
             "responde em L^c passos com as letras em ordem invertida (`a_ordem_e_o_custo`, em "
             "`Fronteira418.OCustoEAOrdemDasMortes`, sobre a cota das rodadas `chain_rodada_length_lower`, em "
             "`Fronteira418.ChainMortesSNaMaquina`) [REAL]; por isso nenhum polinômio no comprimento é relógio dela nem nas fórmulas "
             "com Nome de até três lados (`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. É parede desta máquina, que mata as "
             "letras na ordem da fita; não diz que toda fórmula tenha uma ordem boa.")

    def cit(en, pt):   # the form of the earlier proposals: the English sentence, a bare quote line, the Portuguese one in italics
        return "> %s\n>\n> *PT — %s*\n" % (en, pt)

    def nb(s):
        return len(s.encode("utf-8"))

    txt = []
    txt.append("# v419: proposta de redação do README, R11 (a ordem e o custo das mortes)\n")
    txt.append("Gerência c1, 22/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 "
               "(`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`), "
               "da R6 (`PROPOSTA_README_v419_R6_SETAS_E_NOMES.md`), da R7 (`PROPOSTA_README_v419_R7_A_PAREDE_E_O_ESPELHO_NA_FITA.md`), "
               "da R8 (`PROPOSTA_README_v419_R8_OS_PASSOS_DA_MAQUINA_DAS_MORTES.md`), da R9 "
               "(`PROPOSTA_README_v419_R9_QUEM_HABITA_A_FRONTEIRA_NAO_GUARDA_A_SOMBRA.md`) e da R10 "
               "(`PROPOSTA_README_v419_R10_LER_AS_SETAS_COM_OS_NOMES_E_A_FRONTEIRA.md`). A R11 mexe na seção 4 da R2 (a parte "
               "`p_igual_np.md` do README) em um lugar: acrescenta uma frase à parede, depois da frase da R10. O resto da R2, da R3, "
               "da R5, da R6, da R7, da R8, da R9 e da R10 segue valendo inteiro.\n")
    txt.append("Entraram seis módulos no kernel da v419. Cinco vieram da pasta de trabalho do Kimi, pelos bytes: "
               "`Fronteira418.ChainMortesS` (%s), `Fronteira418.ChainMortesSCanonico` (%s), `Fronteira418.ChainMortesSNaMaquina` (%s), "
               "`Fronteira418.MortesEmTresLados` (%s) e `Fronteira418.AsSetasComOsNomesNaFita` (%s). Um foi escrito pela gerência: "
               "`Fronteira418.OCustoEAOrdemDasMortes` (%s). Contagens medidas aqui nas formas limpas; axiomas só no trio padrão, sem "
               "`sorry`. Os módulos novos da casa passam a %d (a custódia lê a contagem do selo). Cada nome entre crases foi "
               "conferido por script (`conferir_nomes_da_proposta_v419.py`).\n" % (td(c1), td(c2), td(c3), td(tres), td(nomes), td(custo), n_mod))
    txt.append("## 1. A frase que se acrescenta à parede: a ordem e o custo das mortes\n")
    txt.append("Na frase da parede, logo depois da frase da R10, que termina em “does not cover the whole family.”, e antes da frase "
               "de Haken. No bloco em português, depois de “não cobre a família inteira.”.\n")
    txt.append(cit(s1_en, s1_pt))
    txt.append("## O que a frase não diz\n")
    txt.append("- Não diz que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco.\n"
               "- A cota é da máquina das mortes, que mata as letras na ordem da fita. Não é cota para outra máquina. A mesma cadeia sai "
               "depressa nas letras originais, e isso também é só desta máquina, nesta família.\n"
               "- Não diz que toda fórmula tenha uma ordem boa, nem como achá-la. Na casa dos pombos as mortes, em qualquer ordem, são "
               "resolução (`as_mortes_sao_resolucao`) [REAL], e toda refutação por resolução dela tem tamanho exponencial (Haken 1985) "
               "[KNOWN], sem teorema no kernel.\n"
               "- A classe em que o relógio é polinomial (`puraNaOrdem`: a menor letra de uma cláusula nunca é, com o sinal oposto, a "
               "menor letra de outra) é uma classe de fórmulas, não toda fórmula; o teorema dela "
               "(`na_ordem_pura_o_relogio_e_polinomial`) fica no artigo e não entra na frase.\n"
               "- Os outros dois módulos ficam no artigo e não entram na frase: a morte de uma letra não guarda os três lados "
               "(`a_sombra_nao_permanece_em_tres_lados`), e a parede dos Nomes lida na corrida da máquina das setas na fita "
               "(`a_parede_dos_nomes_na_fita`).\n")
    txt.append("## Tamanho\n")
    txt.append("A frase acrescenta %d bytes (%d em inglês e %d em português), medidos por script, sem a marca de citação. A custódia "
               "mede o total do README na montagem; se faltar espaço, a forma mínima é até `a_ordem_e_o_custo`, em "
               "`Fronteira418.OCustoEAOrdemDasMortes`) [REAL], seguida da última oração (“It is a wall of this machine…”).\n" % (
                   nb(s1_en) + nb(s1_pt), nb(s1_en), nb(s1_pt)))
    out = "\n".join(txt)
    assert "\u00ab" not in out and "\u00bb" not in out, "angular quotes are only for the operator's verified words"
    assert "Users" not in out and "AppData" not in out
    b = out.encode("utf-8")
    dst = os.path.join(V, SAIDA)
    assert not os.path.exists(dst), ("refuses to overwrite", dst)
    with open(dst + ".tmp", "wb") as f:
        f.write(b)
    assert rd(dst + ".tmp") == b
    os.replace(dst + ".tmp", dst)
    print("%s | %d B | sha16 %s" % (SAIDA, len(b), hashlib.sha256(b).hexdigest()[:16]))
    print("contagens: cadeia %s %s %s | tres lados %s | nomes na fita %s | custo %s | modulos %d" % (c1, c2, c3, tres, nomes, custo, n_mod))


if __name__ == "__main__":
    main()

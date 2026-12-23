"""Write the README proposal R12 of the v419 (for the custody session): the counts are read from the clean stones, the sizes are
measured here, and the file is written once (refuses to overwrite).

usage: python -I -B -X utf8 fazer_proposta_r12.py <folder of the v419 chain> <total of new modules of the house>
"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
SAIDA = "PROPOSTA_README_v419_R12_O_NOME_PROPRIO_E_A_PLACA_AJUSTADA.md"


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
    fluxo = conta(L, "Fronteira418/OFluxoEOLindblad.lean")
    par = conta(L, "AFormulaEAParidadeDoPar.lean")
    nome = conta(L, "ONomeProprioEAPlacaAjustada.lean")
    leitor = conta(L, "OLeitorDoNomeProprio.lean")
    n_mod = len([1 for r, _, fs in os.walk(L) for f in fs if f.endswith(".lean")])
    assert n_mod == total, ("the clean stones are not the declared total", n_mod, total)

    ancora_en = "it does not say that every formula has a good order."
    ancora_pt = "não diz que toda fórmula tenha uma ordem boa."
    r11 = rd(os.path.join(V, "PROPOSTA_README_v419_R11_A_ORDEM_E_O_CUSTO_DAS_MORTES.md")).decode("utf-8")
    assert r11.count(ancora_en) == 1 and r11.count(ancora_pt) == 1, "the sentence of the R11 is not the one this proposal follows"

    s1_en = ("The proper name: when the Name is only one, the projector onto the Names is the projector of one word, written in n "
             "clauses of one letter (`no_nome_proprio_o_projetor_e_o_da_palavra`, in `ONomeProprioEAPlacaAjustada`) [REAL]. For "
             "every finite family Φ of formulas there is a fixed board of parity tables, 4·(log₂|Φ| + 1) per height, such that each "
             "formula of the family has a Name if and only if some formula with a table, of clauses of at most three sides, has only "
             "one Name (`com_a_placa_o_sentido_e_o_posto_um`, in `OLeitorDoNomeProprio`, on the counting "
             "`tres_em_dezesseis_tabelas_dao_nome_proprio`) [REAL]; and a function that says, on every formula of at most one Name, "
             "whether it has a Name decides the family with the board (`reconhecer_o_posto_ate_um_basta`) [REAL]. The counting is "
             "that of isolation (Valiant and Vazirani 1986), and the fixed list is in the manner of Adleman (1978) [KNOWN]. The "
             "board exists by counting, one per size and per family, and the theorem does not give the machine that builds it; "
             "recognizing on the tape, with a polynomial clock, whether a formula of at most one Name has a Name stays without a "
             "term [OPEN].")
    s1_pt = ("O nome próprio: quando o Nome é um só, o projetor nos Nomes é o projetor de uma palavra, escrita em n cláusulas de uma "
             "letra (`no_nome_proprio_o_projetor_e_o_da_palavra`, em `ONomeProprioEAPlacaAjustada`) [REAL]. Para toda família finita "
             "Φ de fórmulas há uma placa fixa de tabelas de paridade, 4·(log₂|Φ| + 1) por altura, tal que cada fórmula da família tem "
             "Nome se e somente se alguma fórmula com tabela, de cláusulas de até três lados, tem um só Nome "
             "(`com_a_placa_o_sentido_e_o_posto_um`, em `OLeitorDoNomeProprio`, sobre a contagem "
             "`tres_em_dezesseis_tabelas_dao_nome_proprio`) [REAL]; e uma função que diga, em toda fórmula de no máximo um Nome, se "
             "ela tem Nome decide a família com a placa (`reconhecer_o_posto_ate_um_basta`) [REAL]. A contagem é a do isolamento "
             "(Valiant e Vazirani 1986), e a lista fixa é à maneira de Adleman (1978) [KNOWN]. A placa existe por contagem, uma por "
             "tamanho e por família, e o teorema não dá a máquina que a constrói; reconhecer na fita, com relógio polinomial, se uma "
             "fórmula de no máximo um Nome tem Nome segue sem termo [OPEN].")

    def cit(en, pt):   # the form of the earlier proposals: the English sentence, a bare quote line, the Portuguese one in italics
        return "> %s\n>\n> *PT — %s*\n" % (en, pt)

    def nb(s):
        return len(s.encode("utf-8"))

    txt = []
    txt.append("# v419: proposta de redação do README, R12 (o nome próprio e a placa ajustada)\n")
    txt.append("Gerência c1, 22/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 "
               "(`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`), "
               "da R6 (`PROPOSTA_README_v419_R6_SETAS_E_NOMES.md`), da R7 (`PROPOSTA_README_v419_R7_A_PAREDE_E_O_ESPELHO_NA_FITA.md`), "
               "da R8 (`PROPOSTA_README_v419_R8_OS_PASSOS_DA_MAQUINA_DAS_MORTES.md`), da R9 "
               "(`PROPOSTA_README_v419_R9_QUEM_HABITA_A_FRONTEIRA_NAO_GUARDA_A_SOMBRA.md`), da R10 "
               "(`PROPOSTA_README_v419_R10_LER_AS_SETAS_COM_OS_NOMES_E_A_FRONTEIRA.md`) e da R11 "
               "(`PROPOSTA_README_v419_R11_A_ORDEM_E_O_CUSTO_DAS_MORTES.md`). A R12 mexe na seção 4 da R2 (a parte `p_igual_np.md` "
               "do README) em um lugar: acrescenta uma frase à parede, depois da frase da R11. O resto da R2, da R3, da R5, da R6, da "
               "R7, da R8, da R9, da R10 e da R11 segue valendo inteiro.\n")
    txt.append("Entraram quatro módulos no kernel da v419, escritos pela gerência: `Fronteira418.OFluxoEOLindblad` (%s), "
               "`AFormulaEAParidadeDoPar` (%s), `ONomeProprioEAPlacaAjustada` (%s) e `OLeitorDoNomeProprio` (%s). Contagens medidas "
               "aqui nas formas limpas; axiomas só no trio padrão, sem `sorry`. Os módulos novos da casa passam a %d (a custódia lê a "
               "contagem do selo). Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).\n" % (
                   td(fluxo), td(par), td(nome), td(leitor), n_mod))
    txt.append("## 1. A frase que se acrescenta à parede: o nome próprio e a placa ajustada\n")
    txt.append("Na frase da parede, logo depois da frase da R11, que termina em “it does not say that every formula has a good "
               "order.”, e antes da frase de Haken. No bloco em português, depois de “não diz que toda fórmula tenha uma ordem "
               "boa.”.\n")
    txt.append(cit(s1_en, s1_pt))
    txt.append("## O que a frase não diz\n")
    txt.append("- Não diz que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco.\n"
               "- A placa não é uma máquina. Ela existe por contagem, uma por tamanho e por família, e o kernel não tem a máquina que "
               "a constrói, nem uma placa só para todos os tamanhos.\n"
               "- O reconhecedor entra como função sobre as fórmulas do kernel, com a promessa de no máximo um Nome contada nas letras "
               "da própria fórmula. A máquina dele na fita não está no kernel: é o ponto que segue [OPEN].\n"
               "- A placa dos teoremas é uma lista fixa de tabelas de paridade. A frase não diz que ela seja a de uma rede treinada; "
               "isso é leitura, e está no artigo como leitura.\n"
               "- A redução por sorteio ao caso de um só Nome é de Valiant e Vazirani (1986), e a lista fixa tirada da contagem é à "
               "maneira de Adleman (1978) [KNOWN]. No kernel, a contagem está escrita como contagem exata sobre as tabelas, sem medida "
               "de probabilidade.\n"
               "- Os outros dois módulos ficam no artigo e não entram na frase: o fluxo da Lagrangiana é o passo sem salto do "
               "Lindblad da fronteira e é o peso de Gibbs da fórmula (`o_fluxo_e_a_populacao_do_passo_sem_salto`, "
               "`o_fluxo_e_o_peso_de_gibbs`), e o custo de toda fórmula é a soma dos produtos das projeções de paridade dos pares "
               "(`o_custo_e_a_soma_dos_produtos`).\n")
    txt.append("## Tamanho\n")
    txt.append("A frase acrescenta %d bytes (%d em inglês e %d em português), medidos por script, sem a marca de citação. A custódia "
               "mede o total do README na montagem; se faltar espaço, a forma mínima é a segunda oração, de “For every finite "
               "family” até `reconhecer_o_posto_ate_um_basta`) [REAL], seguida da última (“The board exists by counting…”).\n" % (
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
    print("contagens: fluxo %s | paridade do par %s | nome proprio %s | leitor %s | modulos %d" % (fluxo, par, nome, leitor, n_mod))


if __name__ == "__main__":
    main()

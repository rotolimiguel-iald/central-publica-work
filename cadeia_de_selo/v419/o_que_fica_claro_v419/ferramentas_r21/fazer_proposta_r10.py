"""Write the README proposal R10 of the v419 (for the custody session): the counts are read from the clean stones, the sizes are
measured here, and the file is written once (refuses to overwrite).

usage: python -I -B -X utf8 fazer_proposta_r10.py <folder of the v419 chain> <total of new modules of the house>
"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
SAIDA = "PROPOSTA_README_v419_R10_LER_AS_SETAS_COM_OS_NOMES_E_A_FRONTEIRA.md"


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def conta(L, rel):
    src = rd(os.path.join(L, *rel.split("/"))).decode("utf-8")
    t = len(re.findall(r"(?m)^(?:theorem|lemma)\s+\S+", src))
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
    setas = conta(L, "Fronteira418/AsSetasComOsNomes.lean")
    casa = conta(L, "PombosNaFita418/ACasaForaDoBalde.lean")
    dobras = conta(L, "Fronteira418/AsTresDobras.lean")
    otimo = conta(L, "Fronteira418/OOtimoEOPerfeito.lean")
    passos = conta(L, "PombosNaFita418/OsPassosDaMaquinaDasMortes.lean")
    n_mod = len([1 for r, _, fs in os.walk(L) for f in fs if f.endswith(".lean")])
    assert n_mod == total, ("the clean stones are not the declared total", n_mod, total)

    velha_en = ("The three-sided clauses that remain are the ones saying that the pair commands the name; a tape machine that reads the "
                "arrows together with the names, with a clock, has no term.")
    velha_pt = ("As cláusulas de três lados que ficam são as que dizem que o par manda o nome; uma máquina de fita que leia as setas "
                "junto com os nomes, com relógio, não tem termo.")
    r6 = rd(os.path.join(V, "PROPOSTA_README_v419_R6_SETAS_E_NOMES.md")).decode("utf-8")
    assert r6.count(velha_en) == 1 and r6.count(velha_pt) == 1, "the sentence of the R6 is not the one this proposal replaces"

    s1_en = ("The three-sided clauses that remain are the ones saying that the pair commands the name; answering on the tape, with a "
             "polynomial clock and receiving only the formula, the sense of every formula of at most three sides, which is what reading "
             "the arrows together with the names asks, is the same as `AFronteira` (`ler_as_setas_com_os_nomes_e_a_fronteira`, in "
             "`Fronteira418.AsSetasComOsNomes`) [REAL]; the machine of the arrows reads every formula of at most two sides within its "
             "polynomial clock and does not read three sides (`de_dois_a_tres_lados`) [REAL].")
    s1_pt = ("As cláusulas de três lados que ficam são as que dizem que o par manda o nome; responder na fita, com relógio polinomial e "
             "recebendo só a fórmula, o sentido de toda fórmula de até três lados, que é o que ler as setas junto com os nomes pede, é o "
             "mesmo que `AFronteira` (`ler_as_setas_com_os_nomes_e_a_fronteira`, em `Fronteira418.AsSetasComOsNomes`) [REAL]; a máquina "
             "das setas lê toda fórmula de até dois lados dentro do seu relógio polinomial e não lê três lados (`de_dois_a_tres_lados`) "
             "[REAL].")
    s2_en = ("For every exponent c there is a true pigeonhole that is not a formula of the bucket of logarithmic width of exponent c "
             "(`a_casa_fora_do_balde`, in `PombosNaFita418.ACasaForaDoBalde`) [REAL]: with one fixed exponent, the theorem that puts "
             "logarithmic width in P on the tape (`a_largura_logaritmica_esta_em_P`) does not cover the whole family.")
    s2_pt = ("Para todo expoente c há uma casa dos pombos verdadeira que não é fórmula do balde de largura logarítmica de expoente c "
             "(`a_casa_fora_do_balde`, em `PombosNaFita418.ACasaForaDoBalde`) [REAL]: com um expoente fixo, o teorema que põe a largura "
             "logarítmica em P na fita (`a_largura_logaritmica_esta_em_P`) não cobre a família inteira.")
    s3_en = ("The beam that sums, over the 2^n words of n letters, the weight left by k cuts of factor 1 − β, for any real rate β with "
             "0 < β ≤ 1 and k worth n + 1 half-times ((n + 1)·ln 2 ≤ β·k), is at least 1 exactly when there is a Name, and its integer "
             "part is the number of Names (`as_tres_dobras`, in `Fronteira418.AsTresDobras`); writing that bit on the tape, with a "
             "polynomial clock and receiving only the formula, is the same as `AFronteira` (`as_tres_dobras_na_fita_e_a_fronteira`) "
             "[REAL]. And the optimum is not the Name: for every fraction below one there is a formula without a Name and a reading that "
             "fulfils at least that fraction of its clauses (`o_otimo_nao_e_o_nome`, in `Fronteira418.OOtimoEOPerfeito`), while a "
             "reading fulfils at least a fixed fraction a/b of the clauses of the padded formula exactly when the formula has a Name "
             "(`o_limiar_e_o_nome`) [REAL]: deciding whether the optimum reaches a fixed fraction is deciding the Name.")
    s3_pt = ("O feixe que soma, nas 2^n palavras de n letras, o peso que sobra de k cortes de fator 1 − β, para qualquer taxa real β "
             "com 0 < β ≤ 1 e k valendo n + 1 meios-tempos ((n + 1)·ln 2 ≤ β·k), é ao menos 1 exatamente quando há Nome, e a sua parte "
             "inteira é o número de Nomes (`as_tres_dobras`, em `Fronteira418.AsTresDobras`); escrever esse bit na fita, com relógio "
             "polinomial e recebendo só a fórmula, é o mesmo que `AFronteira` (`as_tres_dobras_na_fita_e_a_fronteira`) [REAL]. E o ótimo "
             "não é o Nome: para toda fração menor que um há fórmula sem Nome e leitura que cumpre ao menos essa fração das cláusulas "
             "dela (`o_otimo_nao_e_o_nome`, em `Fronteira418.OOtimoEOPerfeito`), enquanto uma leitura cumpre ao menos uma fração fixa "
             "a/b das cláusulas da fórmula acolchoada exatamente quando a fórmula tem Nome (`o_limiar_e_o_nome`) [REAL]: decidir se o "
             "ótimo chega a uma fração fixa é decidir o Nome.")

    def cit(en, pt):   # the form of the earlier proposals: the English sentence, a bare quote line, the Portuguese one in italics
        return "> %s\n>\n> *PT — %s*\n" % (en, pt)

    def nb(s):
        return len(s.encode("utf-8"))

    b1 = cit(s1_en, s1_pt)
    b2 = cit(s2_en, s2_pt)
    b3 = cit(s3_en, s3_pt)
    liq1 = (nb(s1_en) - nb(velha_en)) + (nb(s1_pt) - nb(velha_pt))

    txt = []
    txt.append("# v419: proposta de redação do README, R10 (ler as setas com os nomes é a fronteira; a casa fora do balde; as três dobras; o ótimo e o perfeito)\n")
    txt.append("Gerência c1, 22/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 "
               "(`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`), da R6 "
               "(`PROPOSTA_README_v419_R6_SETAS_E_NOMES.md`), da R7 (`PROPOSTA_README_v419_R7_A_PAREDE_E_O_ESPELHO_NA_FITA.md`), da R8 "
               "(`PROPOSTA_README_v419_R8_OS_PASSOS_DA_MAQUINA_DAS_MORTES.md`) e da R9 "
               "(`PROPOSTA_README_v419_R9_QUEM_HABITA_A_FRONTEIRA_NAO_GUARDA_A_SOMBRA.md`). A R10 mexe na seção 4 da R2 (a parte "
               "`p_igual_np.md` do README) em três lugares: troca o fim da frase da R6, acrescenta uma frase à parede (R7, R8 e R9) e "
               "acrescenta uma frase depois da do espelho (R7). Corrige ao lado uma contagem da R9. O resto da R2, da R3, da R5, da R6, da "
               "R7, da R8 e da R9 segue valendo inteiro.\n")
    txt.append("Entraram quatro módulos no kernel da v419: `Fronteira418.AsSetasComOsNomes` (%s), `PombosNaFita418.ACasaForaDoBalde` (%s), "
               "`Fronteira418.AsTresDobras` (%s) e `Fronteira418.OOtimoEOPerfeito` (%s), medidos aqui nas formas limpas; axiomas só no "
               "trio padrão, sem `sorry`. O módulo `PombosNaFita418.OsPassosDaMaquinaDasMortes` passou a citar `os_buracos_cabem`, de "
               "`ACasaForaDoBalde`, em lugar de provar o mesmo lema: tem agora %s; a R9 diz 24 teoremas. Os módulos novos da casa passam a "
               "%d (a custódia lê a contagem do selo). Cada nome entre crases foi conferido por script "
               "(`conferir_nomes_da_proposta_v419.py`).\n" % (td(setas), td(casa), td(dobras), td(otimo), td(passos), total))
    txt.append("## 1. O fim da frase da R6 que se troca: ler as setas com os nomes é a fronteira\n")
    txt.append("Na frase da R6, a última oração dizia que uma máquina de fita que leia as setas junto com os nomes, com relógio, não tem "
               "termo. Agora há termo, e ele diz outra coisa: essa leitura é a própria `AFronteira`. A frase “The three-sided clauses that "
               "remain are the ones saying that the pair commands the name; a tape machine that reads the arrows together with the names, "
               "with a clock, has no term.” dá lugar à frase abaixo; no bloco em português, a frase “As cláusulas de três lados que ficam "
               "são as que dizem que o par manda o nome; uma máquina de fita que leia as setas junto com os nomes, com relógio, não tem "
               "termo.” dá lugar à frase em português.\n")
    txt.append(b1)
    txt.append("## 2. A frase que se acrescenta à parede: a casa dos pombos fora do balde\n")
    txt.append("Na frase da parede, logo depois do trecho da R9, que termina em “this does not say how to decide without storing.”, e "
               "antes da frase de Haken. No bloco em português, depois de “isso não diz como decidir sem guardar.”.\n")
    txt.append(b2)
    txt.append("## 3. A frase que se acrescenta depois da do espelho: as três dobras, o ótimo e o perfeito\n")
    txt.append("No mesmo bloco, logo depois da frase do espelho (R7), que termina em “the mirror swaps the question at no cost and does "
               "not make it cheaper.”. No bloco em português, depois da frase que termina em “o espelho troca a pergunta sem custo e não "
               "a barateia.”.\n")
    txt.append(b3)
    txt.append("## O que as frases não dizem\n")
    txt.append("- Não dizem que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco. O que a seção 1 muda é o lugar "
               "do ponto aberto: ler as setas junto com os nomes não é um ponto ao lado da fronteira, é ela.\n"
               "- A equivalência da seção 1 é com responder o sentido de toda fórmula de até três lados. A passagem de uma fórmula à sua "
               "forma com os nomes (`formaComNomes`) não está escrita na fita nesse módulo.\n"
               "- A casa fora do balde fala da largura na ordem das letras da máquina das mortes. Não é o limite de Haken, que segue "
               "[KNOWN] e fora do kernel; e nessa família o bit é constante e se decide por outra via (`PHP_insatisfativel`).\n"
               "- As três dobras não decidem na fita: o feixe é uma soma de 2^n pesos. A taxa β desse teorema é um real qualquer com "
               "0 < β ≤ 1; o módulo não a liga a β_TGL. Ler o corte, a borda, o toro e o meio-tempo nesses objetos é leitura, e está no "
               "artigo marcada como leitura.\n"
               "- No módulo do ótimo nenhuma máquina de fita é escrita. A parte da moeda (repetir o lance apaga o erro, "
               "`a_repeticao_apaga_o_erro`; acerto médio não é decisão, `o_acerto_medio_depende_da_amostra`) fica no artigo e não entra "
               "na frase. O resultado de Håstad (2001) sobre a fração 7/8 é [KNOWN], sem teorema no kernel.\n")
    txt.append("## Tamanho\n")
    txt.append("A troca da seção 1 acrescenta %d bytes líquidos (a frase nova tem %d bytes em inglês e %d em português); a seção 2 "
               "acrescenta %d bytes (%d em inglês e %d em português); a seção 3 acrescenta %d bytes (%d em inglês e %d em português), "
               "medidos por script, sem a marca de citação. A custódia mede o total do README na montagem; se faltar espaço, a seção 1 "
               "entra inteira (ela corrige uma frase que deixou de ser verdadeira), a forma mínima da seção 3 é até "
               "`as_tres_dobras_na_fita_e_a_fronteira`) [REAL], e a seção 2 pode sair.\n" % (
                   liq1, nb(s1_en), nb(s1_pt), nb(s2_en) + nb(s2_pt), nb(s2_en), nb(s2_pt), nb(s3_en) + nb(s3_pt), nb(s3_en), nb(s3_pt)))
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
    print("contagens: setas %s | casa %s | dobras %s | otimo %s | passos %s | modulos %d" % (setas, casa, dobras, otimo, passos, n_mod))


if __name__ == "__main__":
    main()

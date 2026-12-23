# -*- coding: utf-8 -*-
"""Takes TEXTO_DO_REGISTRO_v419.json from R17 to R18: the four modules that came on 22/12 (the arrows with the names, the
pigeonhole outside the logarithmic bucket, the three folds, the optimum and the perfect). Reading the arrows together with the
names stops being said as a point without a term: it is the frontier itself, by theorem. Byte backup of R17; temporary file; same
file form (indent 1, accents not escaped).

usage: python -I -B -X utf8 fazer_registro_R18.py
"""
import datetime
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\o_que_fica_claro_v419\TEXTO_DO_REGISTRO_v419.json"
b = open(P, "rb").read()
r = json.loads(b.decode("utf-8"))
if r["revisao"] != "R17":
    print("RECUSA: esperava R17, achei", r["revisao"])
    sys.exit(1)
assert (json.dumps(r, ensure_ascii=False, indent=1)).encode("utf-8") == b.rstrip(b"\n"), "a forma do arquivo nao e' indent 1"
termina_com_nl = b.endswith(b"\n")
assert len(r["limites"]) == 15 and len(r["nao_diz"]) == 24


def troca(texto, velho, novo, onde):
    n = texto.count(velho)
    if n != 1:
        print("RECUSA em", onde, ": esperava 1 ocorrencia, achei", n)
        sys.exit(1)
    return texto.replace(velho, novo)


def um_so(lista, trecho, onde):
    ks = [k for k, x in enumerate(lista) if trecho in x]
    assert len(ks) == 1, (onde, ks)
    return ks[0]


L, N = r["limites"], r["nao_diz"]

# limits [the frontier]: answering the sense of every formula of at most three sides is also the frontier
k = um_so(L, "[OPEN] a fronteira na língua clássica", "limite da fronteira")
L[k] = troca(L[k],
             "também (`a_tautologia_do_espelho_e_a_fronteira`); ter o decisor completo",
             "também (`a_tautologia_do_espelho_e_a_fronteira`); responder assim o sentido de toda fórmula de até três lados "
             "também (`ler_as_setas_com_os_nomes_e_a_fronteira`); ter o decisor completo", "limite da fronteira")

# limits [the machine of the deaths]: the true pigeonhole outside every fixed logarithmic bucket
k = um_so(L, "[REAL] a máquina das mortes decide toda fórmula", "limite da maquina das mortes")
FIM = "a cota inferior de Haken é [KNOWN] e não está tipada no kernel"
assert L[k].endswith(FIM), L[k][-120:]
L[k] = L[k] + ("; essa casa dos pombos não cabe em balde de largura logarítmica de expoente fixo: para todo expoente c há um número "
               "de buracos em que a fórmula não tem largura induzida w, na ordem das letras, com 2^(w+1) ≤ L^c "
               "(`a_casa_nao_mora_no_balde_logaritmico`)")

# limits [the stone of the machine]: reading the arrows together with the names is the frontier itself
k = um_so(L, "[REAL] a pedra da máquina", "limite da pedra")
L[k] = troca(L[k],
             "(`as_setas_sao_lidas_na_fita`), e uma máquina de fita que leia as setas junto com os nomes, com relógio, não tem "
             "termo;",
             "(`as_setas_sao_lidas_na_fita`); ler as setas junto com os nomes, na fita, com relógio polinomial e recebendo só a "
             "fórmula, é a própria fronteira (`ler_as_setas_com_os_nomes_e_a_fronteira`): toda forma de setas e nomes tem até três "
             "lados (`as_setas_com_os_nomes_tem_ate_tres_lados`), e a máquina das setas lê dois lados e não lê três "
             "(`a_maquina_das_setas_nao_le_tres_lados`, `de_dois_a_tres_lados`);", "limite da pedra")

# limits: two new items, before the item of the readings
k = um_so(L, "[INPUT/ONTO] as leituras entram como definição", "limite das leituras")
assert k == len(L) - 1
DOBRAS = ("[REAL] as três dobras: para toda taxa β com 0 < β ≤ 1 e k cortes com (n + 1)·ln 2 ≤ β·k, o feixe de fator 1 − β é ao "
          "menos 1 se e somente se há Nome, e a sua parte inteira é o número de Nomes (`as_tres_dobras`); a leitura que compara o "
          "feixe com 1 acerta toda fórmula de n letras se e somente se 2^n·r^k < 1 (`o_meio_tempo_e_exato`); o feixe soma 2^n "
          "pesos, e escrever na fita, com relógio polinomial e recebendo só a fórmula, o bit que essa leitura dá é o mesmo que "
          "`AFronteira` (`as_tres_dobras_na_fita_e_a_fronteira`); a identificação do corte com o passo 1 − β, da borda com os "
          "Nomes e do toro com o cubo das palavras é leitura [ONTO]")
OTIMO = ("[REAL] o ótimo e o perfeito: para toda fração menor que um há fórmula sem Nome com uma leitura que cumpre ao menos essa "
         "fração das cláusulas (`o_otimo_nao_e_o_nome`), e a fórmula acolchoada tem leitura que cumpre ao menos a fração fixa das "
         "suas cláusulas se e somente se a fórmula tem Nome (`o_limiar_e_o_nome`, `o_bit_do_limiar_e_o_decideSAT`): decidir se o "
         "ótimo chega a uma fração fixa é decidir o Nome; num procedimento com moeda, se numa fórmula com Nome no máximo 12 de cada "
         "1000 lances não acham, a resposta de k lances erra em no máximo uma fração 2^(−6k) das sequências de lances "
         "(`a_repeticao_apaga_o_erro`), e acerto médio numa amostra não é decisão (`o_acerto_medio_depende_da_amostra`); nenhuma "
         "máquina de fita é escrita para o limiar nem para a repetição; que um procedimento polinomial com moeda que ache o Nome "
         "ponha NP em RP é [KNOWN], não está tipado no kernel e não é `AFronteira`, que pede máquina sem moeda")
L[k:k] = [DOBRAS, OTIMO]

# what the register does not say: the arrows with the names
k = um_so(N, "que as setas sozinhas sejam a fórmula", "nao diz das setas")
assert N[k] == "que as setas sozinhas sejam a fórmula, nem que haja máquina de fita que leia as setas junto com os nomes, com relógio"
N[k] = ("que as setas sozinhas sejam a fórmula, nem que ler as setas junto com os nomes, na fita e com relógio, seja um ponto "
        "aberto ao lado da fronteira: é ela (`ler_as_setas_com_os_nomes_e_a_fronteira`)")

# what the register does not say: three new items, after the mirror
k = um_so(N, "que o espelho dos leitores decida a fronteira", "nao diz do espelho")
N[k + 1:k + 1] = [
    "que as três dobras decidam na fita: o feixe soma 2^n pesos, e escrever na fita, com relógio polinomial e recebendo só a "
    "fórmula, o bit que essa leitura dá é a mesma fronteira (`as_tres_dobras_na_fita_e_a_fronteira`)",
    "que cumprir uma fração das cláusulas decida: o ótimo não é o Nome (`o_otimo_nao_e_o_nome`), e decidir se o ótimo chega a uma "
    "fração fixa é decidir o Nome (`o_limiar_e_o_nome`)",
    "que haja procedimento polinomial com moeda que ache o Nome: a conta da repetição supõe os lances (`a_repeticao_apaga_o_erro`)",
]

# the verdict suffix: three places
s = r["veredito_sufixo"]
s = troca(s, "__ITS_LARGEST_SHADOW_NOT_POLYNOMIAL_ON_THE_TRUE_PIGEONHOLE_AND_NO_POLYNOMIAL_IS_ITS_CLOCK__",
          "__ITS_LARGEST_SHADOW_NOT_POLYNOMIAL_ON_THE_TRUE_PIGEONHOLE_AND_NO_POLYNOMIAL_IS_ITS_CLOCK__"
          "THE_TRUE_PIGEONHOLE_OUTSIDE_EVERY_FIXED_LOGARITHMIC_BUCKET__", "o sufixo, a casa")
s = troca(s, "__EVERY_FORMULA_AS_ARROWS_AND_NAMES_WITH_EACH_NAME_THE_ZERO_OF_ITS_LAGRANGIAN__",
          "__EVERY_FORMULA_AS_ARROWS_AND_NAMES_WITH_EACH_NAME_THE_ZERO_OF_ITS_LAGRANGIAN__"
          "READING_THE_ARROWS_WITH_THE_NAMES_ON_THE_TAPE_IS_THE_SAME_FRONTIER_AND_THE_MACHINE_OF_THE_ARROWS_DOES_NOT_READ_THREE_SIDES__",
          "o sufixo, as setas")
s = troca(s, "__HAVING_THE_COMPLETE_DECIDER_IS_THE_FRONTIER_ITSELF__",
          "__HAVING_THE_COMPLETE_DECIDER_IS_THE_FRONTIER_ITSELF__"
          "THE_BEAM_AFTER_N_PLUS_ONE_HALF_TIMES_IS_AT_LEAST_ONE_EXACTLY_WHEN_THERE_IS_A_NAME_AND_WRITING_THAT_BIT_ON_THE_TAPE_IS_THE_SAME_FRONTIER__"
          "THE_OPTIMUM_IS_NOT_THE_NAME_AND_DECIDING_ITS_THRESHOLD_IS_DECIDING_THE_NAME__", "o sufixo, as dobras e o otimo")
assert all(ch.isupper() or ch.isdigit() or ch == "_" for ch in s), "o sufixo so' tem maiusculas, digitos e sublinhado"
assert "___" not in s and not s.startswith("_") and not s.endswith("_")
r["veredito_sufixo"] = s
r["revisao"] = "R18"
assert len(r["limites"]) == 17 and len(r["nao_diz"]) == 27
for x in r["limites"] + r["nao_diz"]:
    assert "\u00ab" not in x and "\u00bb" not in x

novo = json.dumps(r, ensure_ascii=False, indent=1).encode("utf-8") + (b"\n" if termina_com_nl else b"")
ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
with open(P + ".bak_" + ts + "_R17", "wb") as f:
    f.write(b)
assert os.path.getsize(P + ".bak_" + ts + "_R17") == len(b)
tmp = P + ".tmp"
with open(tmp, "wb") as f:
    f.write(novo)
assert os.path.getsize(tmp) == len(novo)
os.replace(tmp, P)
print("registro R17 -> R18 |", len(b), "->", len(novo), "bytes | limites", len(r["limites"]), "| nao_diz", len(r["nao_diz"]),
      "| sufixo", len(r["veredito_sufixo"]), "caracteres | backup", ts)

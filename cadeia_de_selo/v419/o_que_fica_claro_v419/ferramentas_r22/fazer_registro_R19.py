# -*- coding: utf-8 -*-
"""Takes TEXTO_DO_REGISTRO_v419.json from R18 to R19: the six modules of 22/12 (the chain in the shadow of the deaths, down to
the tape; the cost and the order of the deaths; the deaths that do not keep three sides; the wall of the Names on the tape).
Byte backup of R18; temporary file; same file form (indent 1, accents not escaped).

usage: python -I -B -X utf8 fazer_registro_R19.py
"""
import datetime
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\o_que_fica_claro_v419\TEXTO_DO_REGISTRO_v419.json"
b = open(P, "rb").read()
r = json.loads(b.decode("utf-8"))
if r["revisao"] != "R18":
    print("RECUSA: esperava R18, achei", r["revisao"])
    sys.exit(1)
assert (json.dumps(r, ensure_ascii=False, indent=1)).encode("utf-8") == b.rstrip(b"\n"), "a forma do arquivo nao e' indent 1"
termina_com_nl = b.endswith(b"\n")
assert len(r["limites"]) == 17 and len(r["nao_diz"]) == 27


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

# limits [the machine of the deaths]: width three with a Name, and the order of the letters
k = um_so(L, "[REAL] a máquina das mortes decide toda fórmula", "limite da maquina das mortes")
FIM = "com 2^(w+1) ≤ L^c (`a_casa_nao_mora_no_balde_logaritmico`)"
assert L[k].endswith(FIM), L[k][-120:]
L[k] = L[k] + ("; na largura três, com Nome: na cadeia com as letras em ordem invertida, a lista da máquina depois de n + 1 rodadas "
               "tem ao menos 2^n vetores (`chain_rodada_length_lower`), se a máquina escreve a saída em m passos então 2^n ≤ 3·m "
               "(`os_passos_da_espelhada`), e nenhum polinômio no comprimento é relógio dela nas fórmulas com Nome de cláusulas de "
               "até três lados (`nenhum_polinomio_e_relogio_na_largura_tres`); a mesma cadeia, nas letras originais, sai em "
               "400·((L + 1)³)² passos (`a_ordem_e_o_custo`): nessa família o custo desta máquina está na ordem das letras; nas "
               "fórmulas em que a menor letra de uma cláusula nunca é, com o sinal oposto, a menor letra de outra, cada morte só "
               "apaga cláusulas e o relógio é polinomial (`na_ordem_pura_o_relogio_e_polinomial`); que toda fórmula tenha uma "
               "ordem boa não está tipado; a morte de uma letra não guarda os três lados (`a_sombra_nao_permanece_em_tres_lados`)")

# limits [the stone of the machine]: the wall of the Names read in the run of the machine on the tape
k = um_so(L, "[REAL] a pedra da máquina", "limite da pedra")
L[k] = troca(L[k],
             "(`a_maquina_das_setas_nao_le_tres_lados`, `de_dois_a_tres_lados`);",
             "(`a_maquina_das_setas_nao_le_tres_lados`, `de_dois_a_tres_lados`), o que se lê também na corrida dela na fita, com a "
             "saída e o relógio (`a_parede_dos_nomes_na_fita`);", "limite da pedra")

# what the register does not say: the wall of the machine of the deaths, now on two families
k = um_so(N, "que a parede da máquina das mortes valha para outra máquina", "nao diz da parede")
N[k] = troca(N[k],
             "na ordem das letras dela, na casa dos pombos verdadeira; matar as letras noutra ordem ou dar nomes novos antes de "
             "matar é outra máquina;",
             "na ordem das letras dela, na casa dos pombos verdadeira e na cadeia com as letras em ordem invertida; matar as letras "
             "noutra ordem ou dar nomes novos antes de matar é outra máquina, e a mesma cadeia, nas letras originais, sai em tempo "
             "polinomial (`a_ordem_e_o_custo`);", "nao diz da parede")
N[k + 1:k + 1] = [
    "que a ordem das letras decida a fronteira: a cota da cadeia com as letras em ordem invertida e o relógio polinomial nas letras "
    "originais são desta máquina, nesta família; não dizem que toda fórmula tenha uma ordem boa, nem como achá-la, e na casa dos "
    "pombos não há ordem boa para a resolução (Haken 1985) [KNOWN]",
]

# the verdict suffix: one place
s = r["veredito_sufixo"]
s = troca(s, "__ITS_LARGEST_SHADOW_NOT_POLYNOMIAL_ON_THE_TRUE_PIGEONHOLE_AND_NO_POLYNOMIAL_IS_ITS_CLOCK__",
          "__ITS_LARGEST_SHADOW_NOT_POLYNOMIAL_ON_THE_TRUE_PIGEONHOLE_AND_NO_POLYNOMIAL_IS_ITS_CLOCK__"
          "ON_A_CHAIN_OF_WIDTH_THREE_WITH_A_NAME_ITS_CLOCK_IS_POLYNOMIAL_IN_THE_ORIGINAL_ORDER_OF_THE_LETTERS_AND_BEYOND_EVERY_POWER_"
          "IN_THE_INVERTED_ORDER__", "o sufixo, a ordem")
assert all(ch.isupper() or ch.isdigit() or ch == "_" for ch in s), "o sufixo so' tem maiusculas, digitos e sublinhado"
assert "___" not in s and not s.startswith("_") and not s.endswith("_")
r["veredito_sufixo"] = s
r["revisao"] = "R19"
assert len(r["limites"]) == 17 and len(r["nao_diz"]) == 28
for x in r["limites"] + r["nao_diz"]:
    assert "\u00ab" not in x and "\u00bb" not in x

novo = json.dumps(r, ensure_ascii=False, indent=1).encode("utf-8") + (b"\n" if termina_com_nl else b"")
ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
with open(P + ".bak_" + ts + "_R18", "wb") as f:
    f.write(b)
assert os.path.getsize(P + ".bak_" + ts + "_R18") == len(b)
tmp = P + ".tmp"
with open(tmp, "wb") as f:
    f.write(novo)
assert os.path.getsize(tmp) == len(novo)
os.replace(tmp, P)
print("registro R18 -> R19 |", len(b), "->", len(novo), "bytes | limites", len(r["limites"]), "| nao_diz", len(r["nao_diz"]),
      "| sufixo", len(r["veredito_sufixo"]), "caracteres | backup", ts)

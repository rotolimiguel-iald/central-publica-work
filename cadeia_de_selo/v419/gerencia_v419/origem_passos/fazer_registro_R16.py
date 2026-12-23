# -*- coding: utf-8 -*-
"""Takes TEXTO_DO_REGISTRO_v419.json from R15 to R16, for the recomposed form of the module
`PombosNaFita418.OsPassosDaMaquinaDasMortes` (the wall of whoever stores, for every tape machine):
 - limit 1 (the machine of the deaths) gains what the kernel proves of every tape machine;
 - what the register does not say: the item of the wall gains what the wall of whoever stores does not say (same item count);
 - one token in the verdict suffix.
Byte backup of R15; temporary file; same file form (indent 1, accents not escaped).

usage: python -I -B -X utf8 fazer_registro_R16.py
"""
import datetime
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\o_que_fica_claro_v419\TEXTO_DO_REGISTRO_v419.json"
b = open(P, "rb").read()
r = json.loads(b.decode("utf-8"))
if r["revisao"] != "R15":
    print("RECUSA: esperava R15, achei", r["revisao"])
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


# ---------------------------------------------------------------- limit 1: the machine of the deaths
assert r["limites"][1].startswith("[REAL] a máquina das mortes decide toda fórmula")
r["limites"][1] = troca(
    r["limites"][1],
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`); em qualquer ordem,",
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`); de toda máquina de fita, o kernel prova só a parede de quem guarda: "
    "para todo habitante do tipo de `AFronteira` há um número de pombos em que nenhuma configuração da sua corrida tem na fita, "
    "somando todas as pilhas, tantas células quantos são os vetores dessa lista (`quem_habita_a_fronteira_nao_guarda_a_sombra`); "
    "em qualquer ordem,",
    "o limite da maquina das mortes")

# ---------------------------------------------------------------- what the register does not say
A = ("que a parede da máquina das mortes valha para outra máquina: ela cota as listas e os passos desta máquina, na "
     "ordem das letras dela, na casa dos pombos verdadeira; matar as letras noutra ordem ou dar nomes novos antes "
     "de matar é outra máquina")
k = r["nao_diz"].index(A)
r["nao_diz"][k] = (A + "; nem que a parede de quem guarda diga como decidir sem guardar, ou que haja máquina de relógio "
                   "polinomial: ela só diz que quem habita a fronteira não tem essa lista escrita por inteiro na fita")

# ---------------------------------------------------------------- the verdict suffix
s = r["veredito_sufixo"]
s = troca(s, "__ITS_LARGEST_SHADOW_NOT_POLYNOMIAL_ON_THE_TRUE_PIGEONHOLE_AND_NO_POLYNOMIAL_IS_ITS_CLOCK__",
          "__ITS_LARGEST_SHADOW_NOT_POLYNOMIAL_ON_THE_TRUE_PIGEONHOLE_AND_NO_POLYNOMIAL_IS_ITS_CLOCK__"
          "WHOEVER_INHABITS_THE_FRONTIER_DOES_NOT_STORE_THAT_SHADOW_ON_THE_TAPE__", "o sufixo, quem guarda")
assert all(ch.isupper() or ch.isdigit() or ch == "_" for ch in s), "o sufixo so' tem maiusculas, digitos e sublinhado"
r["veredito_sufixo"] = s
r["revisao"] = "R16"
assert len(r["limites"]) == 15 and len(r["nao_diz"]) == 24

novo = json.dumps(r, ensure_ascii=False, indent=1).encode("utf-8") + (b"\n" if termina_com_nl else b"")
ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
with open(P + ".bak_" + ts + "_R15", "wb") as f:
    f.write(b)
assert os.path.getsize(P + ".bak_" + ts + "_R15") == len(b)
tmp = P + ".tmp"
with open(tmp, "wb") as f:
    f.write(novo)
assert os.path.getsize(tmp) == len(novo)
os.replace(tmp, P)
print("registro R15 -> R16 |", len(b), "->", len(novo), "bytes | limites", len(r["limites"]), "| nao_diz", len(r["nao_diz"]),
      "| sufixo", len(r["veredito_sufixo"]), "caracteres | backup", ts)

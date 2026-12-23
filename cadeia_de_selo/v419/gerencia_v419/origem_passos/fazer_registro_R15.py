# -*- coding: utf-8 -*-
"""Takes TEXTO_DO_REGISTRO_v419.json from R14 to R15, for the module that entered
(`PombosNaFita418.OsPassosDaMaquinaDasMortes`):
 - limit 1 (the machine of the deaths) says the wall in steps: the clock is at least a third of the largest shadow, no polynomial
   in the length is a clock of the machine, and no inhabitant of the type of `AFronteira` is this machine;
 - what the register does not say: the item of the wall no longer says that it is not a bound on steps; it says whose wall it is;
 - one token in the verdict suffix.
Byte backup of R14; temporary file; same file form (indent 1, accents not escaped).

usage: python -I -B -X utf8 fazer_registro_R15.py
"""
import datetime
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\o_que_fica_claro_v419\TEXTO_DO_REGISTRO_v419.json"
b = open(P, "rb").read()
r = json.loads(b.decode("utf-8"))
if r["revisao"] != "R14":
    print("RECUSA: esperava R14, achei", r["revisao"])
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
    "é a parede desta máquina, na ordem das letras dela, e mede as listas, não os passos; em qualquer ordem,",
    "é a parede desta máquina, na ordem das letras dela; o relógio dela é ao menos um terço da maior sombra "
    "(`a_maior_sombra_cota_os_passos`), nenhum polinômio no comprimento é relógio dela em toda fórmula "
    "(`nenhum_polinomio_e_relogio_da_maquina_das_mortes`), e nenhum habitante do tipo de `AFronteira` é a máquina das mortes com os "
    "alfabetos da identidade (`a_maquina_das_mortes_nao_testemunha_a_fronteira`); em qualquer ordem,",
    "o limite da maquina das mortes")

# ---------------------------------------------------------------- what the register does not say
A = ("que a parede da máquina das mortes seja cota inferior de passos ou valha para outra máquina: ela mede as listas desta "
     "máquina, na ordem das letras dela, na casa dos pombos verdadeira")
k = r["nao_diz"].index(A)
r["nao_diz"][k] = ("que a parede da máquina das mortes valha para outra máquina: ela cota as listas e os passos desta máquina, na "
                   "ordem das letras dela, na casa dos pombos verdadeira; matar as letras noutra ordem ou dar nomes novos antes "
                   "de matar é outra máquina")

# ---------------------------------------------------------------- the verdict suffix
s = r["veredito_sufixo"]
s = troca(s, "__ITS_LARGEST_SHADOW_NOT_POLYNOMIAL_ON_THE_TRUE_PIGEONHOLE__",
          "__ITS_LARGEST_SHADOW_NOT_POLYNOMIAL_ON_THE_TRUE_PIGEONHOLE_AND_NO_POLYNOMIAL_IS_ITS_CLOCK__", "o sufixo, os passos")
assert all(ch.isupper() or ch.isdigit() or ch == "_" for ch in s), "o sufixo so' tem maiusculas, digitos e sublinhado"
r["veredito_sufixo"] = s
r["revisao"] = "R15"
assert len(r["limites"]) == 15 and len(r["nao_diz"]) == 24

novo = json.dumps(r, ensure_ascii=False, indent=1).encode("utf-8") + (b"\n" if termina_com_nl else b"")
ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
with open(P + ".bak_" + ts + "_R14", "wb") as f:
    f.write(b)
assert os.path.getsize(P + ".bak_" + ts + "_R14") == len(b)
tmp = P + ".tmp"
with open(tmp, "wb") as f:
    f.write(novo)
assert os.path.getsize(tmp) == len(novo)
os.replace(tmp, P)
print("registro R14 -> R15 |", len(b), "->", len(novo), "bytes | limites", len(r["limites"]), "| nao_diz", len(r["nao_diz"]),
      "| sufixo", len(r["veredito_sufixo"]), "caracteres | backup", ts)

# -*- coding: utf-8 -*-
"""Writes the README wording proposal of the v419, R8 (the steps of the machine of the deaths), beside R2, R3, R5, R6 and R7, which
stay whole except for one stretch of the sentence of section 1 of R7, which R8 proposes to replace in the two languages, and one item
of R7's list of what the sentences do not say. The module count and the sizes are measured here. Refuses if the file exists.
Temporary file.

usage: python -I -B -X utf8 fazer_proposta_readme_R8.py
"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419"
ALVO = os.path.join(V, "PROPOSTA_README_v419_R8_OS_PASSOS_DA_MAQUINA_DAS_MORTES.md")
assert not os.path.exists(ALVO), "a R8 ja' existe: nao sobrescrevo"


def conta(rel):
    mod = open(os.path.join(V, "limpas", "TGLExt", rel), "rb").read().decode("utf-8")
    n_teo = sum(1 for ln in mod.split("\n") if ln.startswith("theorem "))
    n_def = sum(1 for ln in mod.split("\n") if ln.startswith("def ") or ln.startswith("noncomputable def "))
    return n_teo, n_def


PS = conta(os.path.join("PombosNaFita418", "OsPassosDaMaquinaDasMortes.lean"))
assert PS == (25, 2), PS
N_CASA = sum(1 for _r, _d, fs in os.walk(os.path.join(V, "limpas", "TGLExt")) for f in fs if f.endswith(".lean"))
assert N_CASA == 296, N_CASA
R7 = open(os.path.join(V, "PROPOSTA_README_v419_R7_A_PAREDE_E_O_ESPELHO_NA_FITA.md"), "rb").read().decode("utf-8")
VELHO_EN = "and it measures the lists, not the steps."
VELHO_PT = "e mede as listas, não os passos."
assert R7.count(VELHO_EN) == 1 and R7.count(VELHO_PT) == 1, "o trecho da R7 que a R8 troca tem de estar la' uma vez em cada lingua"
ITEM_R7 = ("- A parede é desta máquina, na ordem das letras dela, numa família: não é cota inferior de passos, não vale para outra "
           "máquina, e não é o teorema de Haken, que segue [KNOWN] e fora do kernel.")
assert R7.count(ITEM_R7) == 1, "o item da R7 que a R8 substitui tem de estar la' uma vez"

NOVO_EN = (
    "and it holds in steps: the clock of the machine is at least a third of its largest shadow "
    "(`a_maior_sombra_cota_os_passos`, in `PombosNaFita418.OsPassosDaMaquinaDasMortes`), and no polynomial in the length is a clock "
    "of it on every formula (`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]; the machine of the deaths does not inhabit "
    "`AFronteira` (`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], and this says nothing of another machine."
)
NOVO_PT = (
    "e vale em passos: o relógio da máquina é ao menos um terço da sua maior sombra (`a_maior_sombra_cota_os_passos`, em "
    "`PombosNaFita418.OsPassosDaMaquinaDasMortes`), e nenhum polinômio no comprimento é relógio dela em toda fórmula "
    "(`nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL]; a máquina das mortes não habita `AFronteira` "
    "(`a_maquina_das_mortes_nao_testemunha_a_fronteira`) [REAL], e isso não diz nada de outra máquina."
)
# the whole sentence of section 1 of R7, as it becomes
linhas = R7.split("\n")
frase_en = [ln for ln in linhas if ln.startswith("> On the true pigeonhole")]
frase_pt = [ln for ln in linhas if ln.startswith("> *PT — Na casa dos pombos verdadeira")]
assert len(frase_en) == 1 and len(frase_pt) == 1
INTEIRA_EN = frase_en[0].replace(VELHO_EN, NOVO_EN)
INTEIRA_PT = frase_pt[0].replace(VELHO_PT, NOVO_PT)
assert INTEIRA_EN != frase_en[0] and INTEIRA_PT != frase_pt[0]
liq_en = len(NOVO_EN.encode("utf-8")) - len(VELHO_EN.encode("utf-8"))
liq_pt = len(NOVO_PT.encode("utf-8")) - len(VELHO_PT.encode("utf-8"))

DOC = """# v419: proposta de redação do README, R8 (os passos da máquina das mortes)

Gerência c1, 22/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 (`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`), da R6 (`PROPOSTA_README_v419_R6_SETAS_E_NOMES.md`) e da R7 (`PROPOSTA_README_v419_R7_A_PAREDE_E_O_ESPELHO_NA_FITA.md`). A R8 mexe em um trecho da frase da seção 1 da R7, nas duas línguas, e substitui um item da lista “O que as frases não dizem” da R7. O resto da R2, da R3, da R5, da R6 e da R7 segue valendo inteiro.

Entrou um módulo no kernel da v419: `PombosNaFita418.OsPassosDaMaquinaDasMortes` (%d teoremas e %d definições), medido aqui na forma limpa; axiomas só no trio padrão, sem `sorry`. Os módulos novos da casa passam a %d (a custódia lê a contagem do selo). Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## 1. O trecho que se troca na frase da parede

Na frase da seção 1 da R7, o trecho “%s” dá lugar ao trecho em inglês abaixo; na frase em português, o trecho “%s” dá lugar ao trecho em português. O que muda: a parede da máquina das mortes passou das listas para os passos da máquina de fita, em teorema do kernel.

> %s
>
> *PT — %s*

## 2. A frase inteira, como fica

%s
>
%s

## O que a frase não diz

- Não diz que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco.
- A parede é desta máquina, na ordem das letras dela: não vale para outra máquina (matar as letras noutra ordem, ou dar nomes novos antes de matar, é outra máquina) e não é o teorema de Haken, que segue [KNOWN] e fora do kernel. Este item fica no lugar do segundo item da lista da R7, que dizia que a parede não era cota inferior de passos.

## Tamanho

A troca acrescenta %d bytes líquidos (%d em inglês e %d em português), medidos por script. A custódia mede o total do README na montagem; se faltar espaço, a forma mínima vai até `nenhum_polinomio_e_relogio_da_maquina_das_mortes`) [REAL], seguida de ponto final.
""" % (PS[0], PS[1], N_CASA, VELHO_EN, VELHO_PT, NOVO_EN, NOVO_PT, INTEIRA_EN, INTEIRA_PT, liq_en + liq_pt, liq_en, liq_pt)

b = DOC.encode("utf-8")
with open(ALVO + ".tmp", "wb") as f:
    f.write(b)
assert os.path.getsize(ALVO + ".tmp") == len(b)
os.replace(ALVO + ".tmp", ALVO)
print("R8:", len(b), "B, sha16", hashlib.sha256(b).hexdigest()[:16], "| trecho EN", len(NOVO_EN.encode("utf-8")), "PT",
      len(NOVO_PT.encode("utf-8")), "| liquido", liq_en + liq_pt)

# -*- coding: utf-8 -*-
"""Writes the README wording proposal of the v419, R9 (whoever inhabits the frontier does not store the shadow), beside R2, R3, R5,
R6, R7 and R8, which stay whole. R9 corrects beside the count R8 gives for the module (the module was recomposed) and proposes one
more stretch right after the stretch R8 proposes, in the two languages. The module count and the sizes are measured here.
Refuses if the file exists. Temporary file.

usage: python -I -B -X utf8 fazer_proposta_readme_R9.py
"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419"
ALVO = os.path.join(V, "PROPOSTA_README_v419_R9_QUEM_HABITA_A_FRONTEIRA_NAO_GUARDA_A_SOMBRA.md")
assert not os.path.exists(ALVO), "a R9 ja' existe: nao sobrescrevo"


def conta(rel):
    mod = open(os.path.join(V, "limpas", "TGLExt", rel), "rb").read().decode("utf-8")
    n_teo = sum(1 for ln in mod.split("\n") if ln.startswith("theorem "))
    n_def = sum(1 for ln in mod.split("\n") if ln.startswith("def ") or ln.startswith("noncomputable def "))
    return n_teo, n_def


PS = conta(os.path.join("PombosNaFita418", "OsPassosDaMaquinaDasMortes.lean"))
assert PS == (24, 1), PS
N_CASA = sum(1 for _r, _d, fs in os.walk(os.path.join(V, "limpas", "TGLExt")) for f in fs if f.endswith(".lean"))
assert N_CASA == 296, N_CASA
R8 = open(os.path.join(V, "PROPOSTA_README_v419_R8_OS_PASSOS_DA_MAQUINA_DAS_MORTES.md"), "rb").read().decode("utf-8")
FIM_EN = "and this says nothing of another machine."
FIM_PT = "e isso não diz nada de outra máquina."
# in R8 each ending is there twice: in the stretch and in the whole sentence
assert R8.count(FIM_EN) == 2 and R8.count(FIM_PT) == 2, (R8.count(FIM_EN), R8.count(FIM_PT))
assert "(25 teoremas e 2 definições)" in R8

MAIS_EN = (
    " Of every tape machine the kernel proves the wall of whoever stores: for whoever inhabits `AFronteira` there is a number of pigeons on "
    "which it never has on its tape, written in full, the list of the pigeons "
    "(`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; this does not say how to decide without storing."
)
MAIS_PT = (
    " De toda máquina de fita o kernel prova a parede de quem guarda: para quem habita `AFronteira` há um número de pombos em "
    "que nunca tem na fita, escrita por inteiro, a lista dos pombos (`quem_habita_a_fronteira_nao_guarda_a_sombra`) [REAL]; "
    "isso não diz como decidir sem guardar."
)
linhas = R8.split("\n")
frase_en = [ln for ln in linhas if ln.startswith("> On the true pigeonhole")]
frase_pt = [ln for ln in linhas if ln.startswith("> *PT — Na casa dos pombos verdadeira")]
assert len(frase_en) == 1 and len(frase_pt) == 1
assert frase_en[0].count(FIM_EN) == 1 and frase_pt[0].count(FIM_PT) == 1
INTEIRA_EN = frase_en[0].replace(FIM_EN, FIM_EN + MAIS_EN)
INTEIRA_PT = frase_pt[0].replace(FIM_PT, FIM_PT + MAIS_PT)
liq_en = len(MAIS_EN.encode("utf-8"))
liq_pt = len(MAIS_PT.encode("utf-8"))

DOC = """# v419: proposta de redação do README, R9 (quem habita a fronteira não guarda a sombra)

Gerência c1, 22/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 (`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`), da R6 (`PROPOSTA_README_v419_R6_SETAS_E_NOMES.md`), da R7 (`PROPOSTA_README_v419_R7_A_PAREDE_E_O_ESPELHO_NA_FITA.md`) e da R8 (`PROPOSTA_README_v419_R8_OS_PASSOS_DA_MAQUINA_DAS_MORTES.md`). A R9 corrige ao lado a contagem que a R8 dá para o módulo e acrescenta um trecho logo depois do trecho que a R8 propõe, nas duas línguas. O resto da R2, da R3, da R5, da R6, da R7 e da R8 segue valendo inteiro.

O módulo `PombosNaFita418.OsPassosDaMaquinaDasMortes` foi recomposto. O crescimento das pilhas por passo deixou de ser provado nele: é citado do lema geral do kernel selado (`run_growth`, módulo `TM2WordBudget`) e de `tape_growth` (módulo `Pareamento418.Pay`). E entrou a parede de quem guarda, para toda máquina de fita. Na forma limpa de agora, medida aqui, ele tem %d teoremas e %d definição; a R8 diz 25 teoremas e 2 definições, que era a forma anterior. Axiomas só no trio padrão, sem `sorry`. Os módulos novos da casa seguem %d (a custódia lê a contagem do selo). Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## 1. O trecho que se acrescenta

Na frase da parede, logo depois de “%s” (em português, depois de “%s”), entra o trecho abaixo. O que ele diz: a parede dos passos é da máquina das mortes; de toda outra máquina de fita, o kernel prova uma coisa só, que quem tem relógio polinomial não tem lugar na fita para a lista inteira dos pombos.

>%s
>
> *PT —%s*

## 2. A frase inteira, como fica

%s
>
%s

## O que o trecho não diz

- Não diz que `AFronteira` esteja habitada, nem que não esteja: o teorema vale para todo habitante do tipo, haja ou não habitante, e `AFronteira` segue [OPEN].
- Não diz que nenhuma máquina de fita decida em tempo polinomial: diz só que uma máquina de relógio polinomial nunca tem na fita, somando todas as pilhas, tantas células quantos são os vetores dessa lista, em algum número de pombos. Decidir sem guardar a lista é o que segue aberto.
- Que o tempo cota o espaço é [KNOWN]. O teorema do kernel é a composição desse fato, já selado na casa, com a parede das listas na casa dos pombos verdadeira.

## Tamanho

O trecho acrescenta %d bytes (%d em inglês e %d em português), medidos por script. A custódia mede o total do README na montagem; se faltar espaço, o trecho da R9 sai inteiro e a frase da R8 fica como está.
""" % (PS[0], PS[1], N_CASA, FIM_EN, FIM_PT, MAIS_EN, MAIS_PT, INTEIRA_EN, INTEIRA_PT, liq_en + liq_pt, liq_en, liq_pt)

b = DOC.encode("utf-8")
with open(ALVO + ".tmp", "wb") as f:
    f.write(b)
assert os.path.getsize(ALVO + ".tmp") == len(b)
os.replace(ALVO + ".tmp", ALVO)
print("R9:", len(b), "B, sha16", hashlib.sha256(b).hexdigest()[:16], "| trecho EN", liq_en, "PT", liq_pt, "| total", liq_en + liq_pt)

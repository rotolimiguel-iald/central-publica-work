# -*- coding: utf-8 -*-
"""notas_gap_positivo_v419.py -- (gerencia c1, 20/12/2026, 22h5x; by hand) appends to NOTAS_DA_MONTAGEM_v419.md, at the end of the section of the
third freeze (before «## A fazer, nesta ordem»), the correction of `gapEspectralPolinomial`, the stop of the seventh box and two slips; and one
line beside item 0000 of the to-do list. Byte backup first; temp -> read back -> replace; the file must grow by exactly the inserted bytes.
usage: python -I -B -X utf8 notas_gap_positivo_v419.py"""
import datetime
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(V, "NOTAS_DA_MONTAGEM_v419.md")
BLOCO = """- O enunciado vazio foi corrigido, em vez de só apontado. `gapEspectralPolinomial`, como tipado, valia com p = 0 (no Lean 1/0 = 0) e não dizia nada. `trocas_dos_novos_v419_r6.py` exige 0 < p n e dá a positividade do mesmo p constante ⌈1/β_TGL⌉ (`Nat.ceil_pos`, `one_div_pos`, `β_TGL_pos`); a docstring diz por quê, e o cabeçalho escrito pela tabela diz o enunciado com a positividade. Antes da tabela, `testar_gap_positivo_v419.py` compilou à parte contra a caixa, só leitura: rc 0 em 23 s, axiomas no trio. Nenhum outro módulo cita o enunciado. Na troca da docstring, o texto velho se conta na forma limpa, porque o montador aplica as trocas de comentário depois das regras (uma regra tira «do Qwen» dessa docstring).
- A sétima caixa foi parada pelo id da tarefa (`bq80a2npn`) às 22h44, para não construir duas vezes; os quatro PIDs foram conferidos parados. Ela já tinha compilado no lake os três módulos novos e a raiz (`build_v419_20261220_223312.log`: `NCompleto`, `EscritaDoLeitorNaFita` e `EquivalenciaDaRodada` em 19 a 21 s).
- Pedras de novo: 289, sha16 `e0c24610a8c2eada`; só a forma limpa de `ConexaoKMSGKLS` mudou (`comparar_pedras_v419.py`; backup `.bak_20261220_antes_do_gap_positivo`). Extrato: sha16 `7f3d054c42d46b18`, com o anterior ao lado (`.bak_20261220_2246_antes_do_gap_positivo`).
- A oitava caixa (289 módulos, com o gap corrigido) começou às 22h47 (`caixa_construir_20dez_saida_r9.txt`, tarefa `buefeaytu`).
- Deslize 1: a primeira compilação à parte chamou o lean fora da pasta da caixa. Sem `lean-toolchain` na pasta, o elan resolveu o padrão («stable») e baixou e instalou a v4.37.1 (3,6 GB) às 22h41. A compilação falhou por cabeçalho incompatível com as .olean da v4.31.0. A toolchain foi desinstalada pelo próprio elan (`elan toolchain uninstall leanprover/lean4:v4.37.1`), depois de conferir que a pasta tinha nascido naquela chamada. Regra: compilação à parte roda com o diretório na pasta da caixa, como em `compilar_gerencia_v419.py`.
- Deslize 2: rodei um `python -` com heredoc (vazio), que a regra proíbe; ele ficou preso, foi parado pelo id da tarefa (`beo3bh3sx`), e não sobrou processo. Nada foi executado.

"""
LINHA = """      Ao lado (22h5x): a sétima caixa foi parada às 22h44 para a correção do gap; a oitava (r9) está em curso.
"""
b0 = open(P, "rb").read()
t = b0.decode("utf-8")
assert "\r" not in t
MARCA = "## A fazer, nesta ordem\n\n"
ITEM0 = "0000. (20/12, 22h5x) Terceiro congelamento (acima). A sétima caixa está em curso. Depois: bandeiras, preencher a R6, candidato, nada se perdeu, guarda privada, pastas, ensaio a seco e a curta de novo. A completa e o selo seguem só com a ordem (c).\n"
assert t.count(MARCA) == 1 and t.count(ITEM0) == 1 and "O enunciado vazio foi corrigido" not in t
novo = t.replace(MARCA, BLOCO + MARCA, 1).replace(ITEM0, ITEM0 + LINHA, 1)
b1 = novo.encode("utf-8")
assert len(b1) == len(b0) + len((BLOCO + LINHA).encode("utf-8"))
bak = P + ".bak_%s_antes_do_gap" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
open(P + ".tmp", "wb").write(b1)
assert open(P + ".tmp", "rb").read() == b1
os.replace(P + ".tmp", P)
print("NOTAS: %d -> %d bytes | backup %s" % (len(b0), len(b1), os.path.basename(bak)))

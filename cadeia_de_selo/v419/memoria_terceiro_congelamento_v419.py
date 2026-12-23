# -*- coding: utf-8 -*-
"""memoria_terceiro_congelamento_v419.py -- (gerencia c1, 20/12/2026, 22h5x; by hand) appends, beside, to the memory topic
v419-preparacao-20dez.md the state after the signal (b) of the operator: one dated «AO LADO» block, inserted before «**How to apply:**»;
nothing of the topic is rewritten. Byte backup in the same folder first; temp -> read back -> replace; the file must grow by exactly the block.
usage: python -I -B -X utf8 memoria_terceiro_congelamento_v419.py"""
import datetime
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\v419-preparacao-20dez.md"
BLOCO = """**AO LADO (20/12/2026, 22h5x, gerência c1): chegou o sinal (b)** (a fala das 21h21, guardada por bytes, sha16 `2cc58156f14f93aa`).
- **Terceiro congelamento:** o PR 11 em 290bae25 traz `EscritaDoLeitorNaFita`. Da pasta do Kimi entram `NCompleto` e `EquivalenciaDaRodada`, pelo canal da gerência (`gerencia_v419\\`): só a linha de import foi trocada, e a procedência está no manifesto.
- **289 pedras**, nenhuma reprovada no portão; nenhuma forma limpa traz «kimi».
- **A matemática nova [REAL]:**
  - `decidir_sse_escrever_o_leitor`: `AFronteira` vale se e somente se uma máquina polinomial escreve o leitor;
  - `a_fronteira_se_a_rodada_for_dada`;
  - a parede `a_fronteira_equivale_a_rodada`: o decisor completo existe se e somente se vale `AFronteira`.

  É a autorredução de SAT [KNOWN], agora inteira na fita. `AFronteira` segue [OPEN].
- **Pronto:** a página R6 e o registro R3. A sétima caixa (289 módulos) está em curso; depois vêm as bandeiras, o candidato e a curta de novo. A completa e o selo, só com a ordem (c).
- **Achados para o operador:**
  - `gapEspectralPolinomial` é vazio (p = 0 dá 1/0 = 0) e não se cita;
  - a família tipada `phpCNF` traz a diagonal e não é a de Haken;
  - a Hessiana nos negativos tem diagonal zero por definição.

"""
b0 = open(P, "rb").read()
t = b0.decode("utf-8")
MARCA = "**How to apply:**"
assert t.count(MARCA) == 1 and "chegou o sinal (b)" not in t
nl = "\r\n" if "\r\n" in t else "\n"
bloco = BLOCO.replace("\n", nl)
novo = t.replace(MARCA, bloco + MARCA, 1)
b1 = novo.encode("utf-8")
assert len(b1) == len(b0) + len(bloco.encode("utf-8"))
bak = P + ".bak_%s" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
open(P + ".tmp", "wb").write(b1)
assert open(P + ".tmp", "rb").read() == b1
os.replace(P + ".tmp", P)
print("memoria: %d -> %d bytes | backup %s" % (len(b0), len(b1), os.path.basename(bak)))

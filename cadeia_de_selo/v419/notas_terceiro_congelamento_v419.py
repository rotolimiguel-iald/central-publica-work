# -*- coding: utf-8 -*-
"""notas_terceiro_congelamento_v419.py -- (gerencia c1, 20/12/2026, 22h5x; by hand) appends to NOTAS_DA_MONTAGEM_v419.md the section of the
third freeze (before «## A fazer, nesta ordem») and a new first item of the to-do list (above item 000; the older items stay as they are).
Byte backup first; temp -> read back -> replace; the file must grow by exactly the inserted bytes.
usage: python -I -B -X utf8 notas_terceiro_congelamento_v419.py"""
import datetime
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(V, "NOTAS_DA_MONTAGEM_v419.md")
SECAO = """## O terceiro congelamento: o PR 11 em 290bae25 e a pasta do Kimi (20/12/2026, 22h–23h)

- A sexta caixa (286 módulos, tarefa `biyk7k51g`) foi parada pelo id da tarefa às 22h25, na compilação de `TGL/Audit.lean`. A construção tinha chegado a «Built TGLExt» às 22h01 (`build_v419_20261220_220041.log`). Os quatro PIDs da árvore foram conferidos parados. Não há recibo nem log de auditoria do carimbo 220041.
- A fala do operador das 21h21 está guardada por bytes: `work\\cunhagens_13out\\OPERADOR_20dez_noite_avancamos_bastante_no_pr_14_e_os_avancos_do_kimi_vamos_absorver_e_incorporar_tudo_verbatim.txt` (267 bytes, sha16 `2cc58156f14f93aa`). Foi extraída do transcrito por `extrair_fala_20dez_noite_v419.py`, que pega o texto que começa pela marca, porque os resumos de compactação também a citam.
- Terceiro congelamento: `congelado_prs_20261220_222517` (1969 arquivos, manifesto sha16 `06a36e4f5c630fb8`). O PR 11 está em 290bae25; `DECLARADO[11]` foi atualizado em `congelar_prs_v419.py` (backup `.bak_20261220_2228_antes_do_terceiro`). O PR 11 traz `Fronteira418/EscritaDoLeitorNaFita.lean` (271 linhas). A união tem 310 módulos ({'1': 191, '11': 116, '12': 2, '14': 1}), sem import ausente e sem palavra proibida.
- A pasta do Kimi (`Chatgpt\\Fronteira_v418_15dez`, só leitura): `NCompleto.lean` (21h38) e `EquivalenciaDaRodada.lean` (21h44) são novos. Os outros .lean de 19 e 20/12 já estavam no PR 11, iguais a menos das linhas de import, exceto `InspectReduce.lean`, que é rascunho (#print e example, sem pedra). Os `Anexos_v419\\` não trazem nada novo: seis .lean iguais às cópias do PR 11 em `pre_producao`, um README igual a um congelado e um rascunho antigo da Lagrangiana com a cota polinomial, que o kernel refuta (`conjecturaCotaPolinomial_falsa`).
- O canal da gerência: as duas cópias estão em `gerencia_v419\\TGLExt\\Fronteira418\\`, só com a linha 1 trocada (o import pelo nome curto passa a `TGLExt.Fronteira418.…`). `compilar_gerencia_v419.py` compila cada uma contra a caixa, só leitura: rc 0 em 27 s, axiomas no trio. `registrar_gerencia_v419.py` confere os bytes, as linhas trocadas e os recibos e escreve `MANIFESTO_GERENCIA_v419.json` (sha16 `540795ad0a7dcd64`), com a procedência de cada módulo.
- `montar_prs_v419.py` (backup `.bak_20261220_2235_antes_do_canal_do_kimi`): um módulo do canal pode importar um módulo anterior do próprio canal; a pedra do canal leva a `procedencia`; a conferência das sobras da tabela conta também os módulos do canal.
- A tabela:
  - `trocas_dos_novos_v419_r4.py` reescreve o cabeçalho de `EscritaDoLeitorNaFita` sem autoria e sem data, com a mesma matemática, os mesmos nomes e a mesma parede; troca uma docstring («o controlador do laço») e uma grafia de `EquivalenciaDaRodada` («autorredutibilidade»);
  - `trocas_dos_novos_v419_r5.py` isenta «rodada» e «pacote do» nos três módulos, onde são termos da matemática (a rodada da autorredução, o pacote do laço), como já nos outros módulos da rodada.
- A montagem: 289 pedras, nenhuma reprovada; `PEDRAS_PRS_v419.json` sha16 `be439db4f0b9b1d7` (as 286 ficam em `.bak_20261220_antes_do_terceiro_congelamento`). `conferir_terceiro_congelamento_v419.py`: entram só os três; os 286 têm o mesmo git blob; nenhuma forma limpa traz «kimi»; as duas pedras do canal trazem a procedência.
- Deslize: sobrescrevi sem cópia o extrato da R5 (`o_que_fica_claro_v419\\_extrato.json`, sha16 `886f6411a334f4d8`), porque procurei o arquivo na raiz da v419. Ele é derivado. `reconstruir_extrato_da_R5_v419.py` tirou os três módulos do extrato novo, e o resultado bateu byte a byte com o registrado: 286 módulos, 333398 bytes, `886f6411a334f4d8`. A reconstrução está ao lado, com nome que diz que é reconstrução. O extrato novo tem 289 módulos e 2818 teoremas (sha16 `af85a914edca9abd`).
- A sétima caixa (289 módulos) começou às 22h3x (`caixa_construir_20dez_saida_r8.txt`, tarefa `bq80a2npn`).
- A página R6 (`montar_rascunho_R6_v419.py`, a partir da R5): entra o item «A composição: decidir é escrever o leitor», depois do item do laço. O item do laço deixa de dizer que a composição está [OPEN]. A lista dos abertos e o «não diz» passam a dizer que existir o decisor completo é a própria fronteira (`a_fronteira_equivale_a_rodada`). PT sha16 `37b41c0cbf1c7cdb` (111545 bytes), EN `4280154a643eca6a` (115172). `conferir_pagina` e `conferir_guarda_pagina` passam.
- O registro R3 (`texto_do_registro_R3_v419.py`; o R2 fica em backup ao lado):
  - o limite da fronteira clássica ganha a escrita do leitor e o decisor completo;
  - o limite da autorredução diz o que agora é teorema;
  - o sufixo nomeia a composição e segue terminando em `__GATE_UNMOVED`.

  sha16 `a7ee1b08064dbcf4`.

"""
ITEM = """0000. (20/12, 22h5x) Terceiro congelamento (acima). A sétima caixa está em curso. Depois: bandeiras, preencher a R6, candidato, nada se perdeu, guarda privada, pastas, ensaio a seco e a curta de novo. A completa e o selo seguem só com a ordem (c).
"""
b0 = open(P, "rb").read()
t = b0.decode("utf-8")
assert "\r" not in t
MARCA = "## A fazer, nesta ordem\n\n"
assert t.count(MARCA) == 1 and t.count("\n000. (20/12, noite) Segundo congelamento") == 1
assert "## O terceiro congelamento" not in t, "already appended"
novo = t.replace(MARCA, SECAO + MARCA + ITEM, 1)
b1 = novo.encode("utf-8")
assert len(b1) == len(b0) + len((SECAO + ITEM).encode("utf-8"))
bak = P + ".bak_%s_antes_do_terceiro" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
open(P + ".tmp", "wb").write(b1)
assert open(P + ".tmp", "rb").read() == b1
os.replace(P + ".tmp", P)
print("NOTAS: %d -> %d bytes | backup %s" % (len(b0), len(b1), os.path.basename(bak)))

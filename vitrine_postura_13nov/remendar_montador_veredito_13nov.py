# -*- coding: utf-8 -*-
"""Remenda o montador com três achados BAIXOS/MÉDIOS do verificador distinto (13/11/2026):
  - o título novo da seção do ESTADO_ATUAL anunciava «What the test does not decide», mas os cinco itens disso moram na seção das ressalvas,
    no topo; o título e a abertura dos dois P2_ESTADO passam a dizer só o que a seção traz (corte das orações D2/R2);
  - a peça «crases nos dois rótulos selados» era descrição, não cola literal: vira mapa mecânico;
  - M1/M2: as frases de REGISTRO DO ATO que não são do v3 (a entrada do LEDGER, a nota ao lado do REGISTRO_FASE9_V2, os rótulos do cartão de
    estado e da proveniência) entram no arquivo, numa chave própria, e na tabela para ler.
Backup de bytes; trocas contadas; idempotente pela marca."""
import sys, time
from pathlib import Path

P = Path(__file__).resolve().parent / "montar_vitrine_ratificada_v411.py"
b = P.read_bytes()
s = b.decode("utf-8")
MARCA = "(13/11/2026, depois do veredito do verificador distinto)"
if MARCA in s:
    print("já aplicado")
    sys.exit(0)


def troca(a, n):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, n)


troca('TITULO_EN = [o("D2"), c(", "), o("F2"), c(" "), o("F4", "baixa"), c(", "), o("F3a")]\n'
      'TITULO_PT = [o("R2"), c(", "), o("G2"), c(" "), o("G4", "baixa"), c(" "), o("G3a")]\n',
      '# ' + MARCA + ': o título dizia «What the test does not decide», mas os cinco itens disso estão na seção das ressalvas, no topo;\n'
      '# o título e a abertura dos dois P2_ESTADO dizem só o que a seção traz (corte de D2/R2)\n'
      'TITULO_EN = [o("F2", "alta"), c(" "), o("F4", "baixa"), c(", "), o("F3a")]\n'
      'TITULO_PT = [o("G2"), c(" "), o("G4", "baixa"), c(" "), o("G3a")]\n')
troca('    "ESTATUTO_P2_ESTADO_EN": [c("*"), o("F1"), c(" "), o("D2", "baixa"), c(", "), o("F2"), c(" "), o("F4", "baixa"), c(", "), o("F3"),',
      '    "ESTATUTO_P2_ESTADO_EN": [c("*"), o("F1"), c(" "), o("F2"), c(" "), o("F4", "baixa"), c(", "), o("F3"),')
troca('    "ESTATUTO_P2_ESTADO_PT": [c("*"), o("G1"), c(" "), o("R2"), c(", "), o("G2"), c(" "), o("G4", "baixa"), c(" "), o("G3"),',
      '    "ESTATUTO_P2_ESTADO_PT": [c("*"), o("G1"), c(" "), o("G2"), c(" "), o("G4", "baixa"), c(" "), o("G3"),')
troca('    "D2": ("v3:ESTADO_SECAO_DO_TESTE_EN", "What the test does not decide"),\n', '')
troca('    "R2": ("12nov:README_H0DN", "o que o teste não decide"),\n', '')
troca('        tab.append({"tipo": "cola", "texto": "crases nos dois rótulos selados, como no marcador de 12/11"})',
      '        tab.append({"tipo": "mapa_mecanico", "texto": "crases nos dois rótulos selados, como no marcador de 12/11"})')
troca('       "fontes": fontes, "oracoes": {k: {"origem": org, "texto": txt} for k, (org, txt) in O.items()}, "textos": textos}',
      '       "fontes": fontes, "oracoes": {k: {"origem": org, "texto": txt} for k, (org, txt) in O.items()}, "textos": textos,\n'
      '       "registros_do_ato": REGISTROS_DO_ATO}')
troca('doc = {"schema": "iald.custodia.vitrine_ratificada/v1",',
      '# ' + MARCA + ': as frases de REGISTRO DO ATO, que não são do v3 nem composição dele. Não apresentam o resultado\n'
      '# (onde o citam, citam por X1+X3+X4); dizem o que foi feito, onde e quando. Aceitas pela gerência c1 em 13/11; vão NOMEADAS ao operador.\n'
      'REGISTROS_DO_ATO = [\n'
      '    {"onde": "LEDGER.md do espelho, entrada nova no fim (só acréscimo)", "frases": [\n'
      '        "### The showcase revised: the statement of the H0DN × BG1 result and the README core (2026-11-13)",\n'
      '        "Beside the custody of v411 (written on 2026-11-13 by the custody session of the Central, on the author’s order and ratification of that day; the texts and the table of their origin are pinned by sha256 in the Central): the front pages of this repository and of the site were revised to state the result of the test in the author’s term and with both lines side by side.",\n'
      '        "The seven reservations written before the opening and what the test does not decide stay in `ESTADO_ATUAL.md`. No number changed; the seal, the kernel and the gate did not move.",\n'
      '        "In the README, the block «The core on one page» was revised: the paragraph «What the gate does NOT mean», its Portuguese core and its three «Beside» notes gave way to one paragraph built from those same notes. The text of that block as it was published until this revision (README of commit `f770aab8`) is kept below, whole; it is a record, not the current reading."]},\n'
      '    {"onde": "REGISTRO_FASE9_V2.md do espelho, nota ao lado logo abaixo do painel (o registro não é cortado)", "frases": [\n'
      '        "> ⚠ **Beside (13/11/2026):** the closing clause above («β_TGL in nature at 5σ is the open step») was the status of that date; the status now is at the top of the README."]},\n'
      '    {"onde": "secoes/07 e secoes/08 (espelho e site), nota ao lado depois da síntese EN e da PT", "frases": [\n'
      '        "> ⚠ **Beside (13/11/2026):** What nature answered in the Hubble ratio: the status line of part 06.  [o texto depois dos dois-pontos é o VITRINE_REGUA_PONTEIRO_EN]"]},\n'
      '    {"onde": "README.md, a linha «Where each number comes from»", "frases": ["Phase 9 V2 result  [era «Hubble result»: o hash é o do resultado da Fase 9 V2]"]},\n'
      '    {"onde": "README.md, a nota «Beside» do bloco de citação (parte citar.md)", "frases": ["(see “The core on one page”)  [era «(see the beside note under the core)»: a nota saiu]"]},\n'
      '    {"onde": "estado.json e estado.txt do site (rótulos de campo, não prosa do resultado)", "frases": [\n'
      '        "H0DN x BG1 (local/background Hubble ratio)", "earlier reading (Phase 9 V2), below the 5-sigma step; not current", "history (Phase 9 V1)",\n'
      '        "current reading:", "earlier reading (Unique Word Test, Phase 9 V2; not current)"]},\n'
      '    {"onde": "llms.txt do site, a descrição do cartão de estado", "frases": ["a leitura corrente da natureza (o teste H0DN x BG1, com as duas linhas) e o historico separado"]},\n'
      '    {"onde": "secoes_fatias.json (o «por quê» de três trechos das partes 01 e 06)", "frases": [\n'
      '        "Resumo vigente do núcleo, nas quatro primeiras linhas da tabela do README: … (13/11/2026: o resumo em português saiu do README por decisão do autor e está inteiro no LEDGER.md; o trecho passou a ser o da tabela.)",\n'
      '        "(13/11/2026, tarde: o título da seção mudou; o marcador de início é o título novo.) O começo da seção: …", "A continuação da seção: …"]},\n'
      ']\n'
      'doc = {"schema": "iald.custodia.vitrine_ratificada/v1",')
troca('tab_blob = ("\\n".join(L) + "\\n").encode("utf-8")',
      'L += ["## Frases de registro do ato (fora do v3; não apresentam o resultado)", "", "Aceitas pela gerência c1 em 13/11/2026; nomeadas ao operador no aviso final.", ""]\n'
      'for r_ in REGISTROS_DO_ATO:\n'
      '    L += ["- **%s**" % r_["onde"]] + ["  - %s" % f_ for f_ in r_["frases"]]\n'
      'L += [""]\n'
      'tab_blob = ("\\n".join(L) + "\\n").encode("utf-8")')
bak = P.with_name(P.name + ".bak_%s_veredito" % time.strftime("%Y%m%d_%H%M%S"))
bak.write_bytes(b)
compile(s, str(P), "exec")
P.write_bytes(s.encode("utf-8"))
print("aplicado: %d -> %d B" % (len(b), len(s.encode("utf-8"))))

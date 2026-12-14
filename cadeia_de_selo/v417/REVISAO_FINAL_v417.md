VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
UM_PY: 702baa7a6266896cab835010489e93805dd6bc5fb6cfb713ac65bfe1c5bc13d3

# Revisão final da v417, pela gerência

Por ordem do autor de 23/11/2026 (uma revisão, com tudo instalado e funcionando, antes de publicar; `OPERADOR_23nov_revisao_somente_depois_de_tudo_instalado_e_funcionando_pronto_para_publicar_verbatim.txt`, sha16 `3b9e5a3e8ad8b1a9`) e de 25/11/2026 (feita pela gerência, sem outro modelo; `OPERADOR_25nov_siga_com_o_r12_avise_na_pergunta_1_handoff_a_irma_revisao_final_por_vc_mesmo_verbatim.txt`, sha16 `8c258d2123253bcd`). Os módulos da casa vieram do ramo publicado pelo autor, da pasta do executor e da gerência, congelados por bytes; os arquivos de terceiros vieram dos objetos do commit citado da biblioteca pública; as mudanças do programa (o artigo, os registros, o selo de versão intermediária, os scripts da cadeia) são da própria gerência, e o autor decidiu que a revisão dela basta. Revisão é validade, não creditação; `NOT_FALSIFIED` nunca é `CONFIRMED`.

## O que foi conferido por script (14/12/2026 03:41)

- [A] o um.py do Nós é o candidato **OK**: sha16 702baa7a6266896c
- [A] o um.py da pasta da rodada é o mesmo **OK**
- [A] o selo do Nós diz v417 **OK**: v417
- [A] o selo pina o disco (recalculado agora) **OK**: 14 arquivos; divergentes: nenhum
- [A] o selo pina o um.py **OK**
- [B] o registro da rodada é deste candidato **OK**: RODADA_v417_670d43c49b884215b77bd60fc42b7617.json
- [B] a rodada completa, que sela, terminou com código 0 (ou 18) **OK**: rc 0; rc final 0; 21355 s
- [B] sem encerramento forçado nem falha **OK**
- [B] o conferidor pós-rodada bateu **OK**: TUDO_BATE 62/62 (CONFERENCIA_POS_RODADA_v417_20261214_033449.json)
- [C] a instalação no Nós terminou APLICADO, fora de ensaio **OK**: APLICADO_AO_CANONICO_20261214_033959.json
- [D] a guarda privada pós-rodada: zero termo novo **OK**: termos novos 0
- [D] o recibo dos diffs existe **OK**: DIFFS_v417_RECIBO.json
- [E] o veredito do gate no selo é o esperado **OK**: TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION
- [F] todo módulo da casa e todo arquivo de terceiros está no kernel do Nós na forma do kernel **OK**: 161 módulos da casa e 689 arquivos de terceiros; fora: nenhum
- [F] a biblioteca de terceiros: todo arquivo do índice pinado, o commit citado, nenhuma declaração fora dos três axiomas e nenhuma bandeira **OK**: 689 arquivos; 45313 declarações; commit 9352a92ba9b1
- [I] o selo diz o que foi a rodada: completa, a chave dos pontos de controle desligada, nenhum rito reaproveitado **OK**: chave ligada: False; reaproveitados: 0
- [I] o pilar foi calculado nesta rodada e está verificado **OK**: COMPUTE
- [I] o autoteste do fecho rodou nesta rodada e passou (o selo não traz o bloco da herança, que o programa só grava quando herda) **OK**: FAIL_CLOSED_SELFTEST_PASSED; bloco da herança no selo: ausente
- [G] artigo PT: TeX, TXT, sumário e PDF no Nós **OK**
- [G] artigo PT: o PDF é pinado pelo selo **OK**
- [G] artigo PT: a referência da biblioteca de terceiros (o repositório e o commit) **OK**
- [G] artigo PT: a seção de P = nP vem antes da da v417 **OK**
- [G] artigo PT: o topo da v412 no corpo, depois de P = nP **OK**
- [G] artigo PT: o resumo novo **OK**
- [G] artigo PT: a dedicatória e o fecho no fim, nada depois da assinatura **OK**
- [G] artigo PT: o sumário vai até o fim **OK**: 367 entradas
- [G] artigo PT: o TXT sem comandos do sumário **OK**
- [G] artigo EN: TeX, TXT, sumário e PDF no Nós **OK**
- [G] artigo EN: o PDF é pinado pelo selo **OK**
- [G] artigo EN: a referência da biblioteca de terceiros (o repositório e o commit) **OK**
- [G] artigo EN: a seção de P = nP vem antes da da v417 **OK**
- [G] artigo EN: o topo da v412 no corpo, depois de P = nP **OK**
- [G] artigo EN: o resumo novo **OK**
- [G] artigo EN: a dedicatória e o fecho no fim, nada depois da assinatura **OK**
- [G] artigo EN: o sumário vai até o fim **OK**: 368 entradas
- [G] artigo EN: o TXT sem comandos do sumário **OK**
- [G] a forma canônica extraída traz o bloco de P = nP **OK**
- [H] a fala do autor por bytes: OPERADOR_23nov_revisao_somente_depois_de **OK**
- [H] a fala do autor por bytes: OPERADOR_25nov_siga_com_o_r12_avise_na_p **OK**

## A leitura da gerência

Notas escritas pela gerência depois de ler (`NOTAS_DA_LEITURA_FINAL_v417.md`, sha16 `6a62f75cea26e278`):

Notas da leitura final da v417, pela gerência c1, em 14/12/2026.

**O que foi lido, e como.** O texto novo desta versão (a página «O que fica claro na v417», em português e em inglês, a seção própria da computação, o resumo e os registros da v417) foi lido por inteiro na revisão R1 da gerência, antes da rodada, nas fontes do candidato cujo sha256 é o do `um.py` instalado (sha16 `702baa7a6266896c`); depois disso o candidato não mudou um byte. O artigo que esse candidato emite passou, por script, pelo ensaio a seco e pela conferência da rodada curta (63 de 63). Para esta revisão, o artigo emitido pela rodada completa (o TXT em português, sha16 `bdd728d7fe9aaa9a`, e o TXT em inglês, sha16 `13502de5fb59b809`, os mesmos que estão instalados) foi comparado por script, linha a linha, com o da rodada curta (`COMPARACAO_ARTIGO_COMPLETA_CURTA_v417.json`, sha16 `ab2e5eaae1e42280`): 8.599 linhas em português e 8.603 em inglês; diferem 2.039 linhas em cada idioma. Trocado o relógio de cada rodada por uma marca, 2.031 delas ficam iguais: diferem só pela data e hora da rodada. As outras 8, as mesmas nos dois idiomas, eu li por inteiro. Seis são do capítulo do pilar quântico: nesta rodada o pilar foi calculado, e não reaproveitado; mudam o modo, os tempos da GPU (133 minutos), a frase do reaproveitamento e a da reprodutibilidade (não havia resultado anterior no cache desta chave para comparar). Duas são linhas da tabela de registros: a reprodutibilidade da v385 e o reaproveitamento da v386, com os mesmos dois vereditos do artigo selado da v416. Nenhuma linha da página da v417 (linhas 194 a 423 do TXT em português) difere entre os dois artigos. Depois da instalação reli, no artigo instalado, as seções 16 a 19 da página (o selo de uma rodada intermediária, o gate, o que continua aberto, o que o texto não diz), porque são as que dependem do tipo da rodada: a seção 16 descreve o que uma rodada intermediária faz e diz que o selo «traz o bloco do que herdou»; o selo desta rodada, que foi completa, não herdou nada e não traz esse bloco. As duas coisas concordam.

**O que não foi relido.** O corpo herdado das versões anteriores não foi relido: é o texto selado na v416, e a comparação acima mostra que ele só mudou onde o modo da rodada muda. As provas dos módulos novos não foram lidas linha a linha: quem as confere é o kernel do Lean, do zero, nesta rodada. A biblioteca de terceiros não foi revisada por dentro. O autor não leu a página na forma final: a ordem dele de 13/12/2026 foi rodar a completa de forma desassistida até o handoff; o que ele quiser mudar entra na versão seguinte ou numa rodada nova, por ordem dele.

**O que a leitura achou.** Um defeito das ferramentas da gerência, não do programa nem da rodada. Quatro ferramentas de depois da rodada (o conferidor, o instalador, esta revisão e o compositor do handoff) esperavam achar no selo um bloco `selftest_inheritance_v417` com o estado `NOT_ASKED`. O programa só grava esse bloco quando o autoteste é herdado; numa rodada completa ele não existe. Por isso a primeira conferência (`CONFERENCIA_POS_RODADA_v417_20261214_033017.json`, sha16 `3b912996f9a40a18`) disse NAO_BATE, 61 de 62, só nessa checagem, e nada foi instalado. Corrigi a leitura nas quatro derivações: agora se lê o veredito `FAIL_CLOSED_SELFTEST_PASSED`, a ausência do bloco, a linha do selo no log, a ausência de herança e de salto no log, e as duas capturas do autoteste na pasta da rodada. O lançador e a ferramenta da rodada curta não mudaram um byte. A conferência seguinte (`CONFERENCIA_POS_RODADA_v417_20261214_033449.json`, sha16 `06a6ef3b77d10f6e`) disse TUDO_BATE, 62 de 62. O candidato, a rodada e o selo são os mesmos; as duas conferências ficam guardadas. Na página, nada a corrigir.

**Em que a revisão se apoia.** No selo do próprio programa (a escada inteira, o autoteste do fail-closed, que rodou nesta rodada, e as duas testemunhas) e na leitura, por script, dos números do selo contra o candidato. Por palavra do autor de 01/12/2026 (bytes na pasta das cunhagens), o selo do programa basta: depois dele vem o transporte (a instalação, a linhagem e o handoff), não outra verificação do programa.

## O que esta revisão não decide

- A teoria, a creditação e o 5σ da natureza: nada disso muda por revisão.
- A publicação: é da sessão da custódia, com o handoff; o texto que ela escrever além dos parágrafos do handoff volta à gerência antes do push.

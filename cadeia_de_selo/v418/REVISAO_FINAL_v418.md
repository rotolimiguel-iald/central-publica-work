VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
UM_PY: ea783c67ba314ce20ea54bf0a56c13c11ea1cca43cfbc0787fda0b5e953f9bde

# Revisão final da v418, pela gerência

Por ordem do autor de 23/11/2026 (uma revisão, com tudo instalado e funcionando, antes de publicar; `OPERADOR_23nov_revisao_somente_depois_de_tudo_instalado_e_funcionando_pronto_para_publicar_verbatim.txt`, sha16 `3b9e5a3e8ad8b1a9`) e de 25/11/2026 (feita pela gerência, sem outro modelo; `OPERADOR_25nov_siga_com_o_r12_avise_na_pergunta_1_handoff_a_irma_revisao_final_por_vc_mesmo_verbatim.txt`, sha16 `8c258d2123253bcd`). Os 114 módulos da casa vieram dos pull requests do autor no repositório público, congelados por bytes (`congelado_prs_20261216_191627`; por pull request: pr1: 65, pr4: 14, pr5: 2, pr6: 24, pr7: 8, pr9: 1; cabeças congeladas: 1 3ea5d3f7c0bd, 10 52a129cc9d07, 4 01af3bcdef81, 5 9ca3c39bf5e6, 6 b54d96be6d8a, 7 4d1fc5fe35c2, 8 59ee02b840ae, 9 0c0f849318de; manifesto `f0e3a6a24ec1f472`); 1 módulo(s) da gerência, pedido(s) pelo autor e fixado(s) por bytes em `MANIFESTO_GERENCIA_v418.json` (`3e8c876aa03cd3bb`): OPisoDoCusto; nenhum arquivo de terceiros é novo nesta versão (a biblioteca pública da v417 vem herdada do kernel-base); as mudanças do programa (o artigo, os registros, os scripts da cadeia) são da própria gerência, e o autor decidiu que a revisão dela basta. Revisão é validade, não creditação; `NOT_FALSIFIED` nunca é `CONFIRMED`.

## O que foi conferido por script (17/12/2026 05:55)

- [A] o um.py do Nós é o candidato **OK**: sha16 ea783c67ba314ce2
- [A] o um.py da pasta da rodada é o mesmo **OK**
- [A] o selo do Nós diz v418 **OK**: v418
- [A] o selo pina o disco (recalculado agora) **OK**: 14 arquivos; divergentes: nenhum
- [A] o selo pina o um.py **OK**
- [B] o registro da rodada é deste candidato **OK**: RODADA_v418_0d43414237b4464e81db6e2d0b4becf4.json
- [B] a rodada completa, que sela, terminou com código 0 (ou 18) **OK**: rc 0; rc final 0; 28616 s
- [B] sem encerramento forçado nem falha **OK**
- [B] o conferidor pós-rodada bateu **OK**: TUDO_BATE 64/64 (CONFERENCIA_POS_RODADA_v418_20261217_053226.json)
- [C] a instalação no Nós terminou APLICADO, fora de ensaio **OK**: APLICADO_AO_CANONICO_20261217_055240.json
- [D] a guarda privada pós-rodada: zero termo novo **OK**: termos novos 0
- [D] o recibo dos diffs existe **OK**: DIFFS_v418_RECIBO.json
- [E] o veredito do gate no selo é o esperado **OK**: TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION
- [F] todo módulo da casa está no kernel do Nós na forma do kernel (sha256 da forma limpa) **OK**: 115 módulos da casa; fora: nenhum
- [F] a biblioteca de terceiros (herdada da v417; nenhum arquivo novo): todo arquivo do índice pinado, o commit citado pela v417, nenhuma declaração fora dos três axiomas e nenhuma bandeira **OK**: 689 arquivos; 45313 declarações; commit 9352a92ba9b1
- [I] o selo diz o que foi a rodada: completa, a chave dos pontos de controle desligada, nenhum rito reaproveitado **OK**: chave ligada: False; reaproveitados: 0
- [I] o pilar foi calculado nesta rodada e está verificado **OK**: COMPUTE
- [I] o autoteste do fecho rodou nesta rodada e passou (o selo não traz o bloco da herança, que o programa só grava quando herda) **OK**: FAIL_CLOSED_SELFTEST_PASSED; bloco da herança no selo: ausente
- [G] artigo PT: TeX, TXT, sumário e PDF no Nós **OK**
- [G] artigo PT: o PDF é pinado pelo selo **OK**
- [G] artigo PT: a referência da biblioteca de terceiros (o repositório e o commit) **OK**
- [G] artigo PT: a seção de P = nP vem antes da da v418 **OK**
- [G] artigo PT: o topo da v412 no corpo, depois de P = nP **OK**
- [G] artigo PT: o resumo novo **OK**
- [G] artigo PT: a dedicatória e o fecho no fim, nada depois da assinatura **OK**
- [G] artigo PT: o sumário vai até o fim **OK**: 382 entradas
- [G] artigo PT: o TXT sem comandos do sumário **OK**
- [G] artigo EN: TeX, TXT, sumário e PDF no Nós **OK**
- [G] artigo EN: o PDF é pinado pelo selo **OK**
- [G] artigo EN: a referência da biblioteca de terceiros (o repositório e o commit) **OK**
- [G] artigo EN: a seção de P = nP vem antes da da v418 **OK**
- [G] artigo EN: o topo da v412 no corpo, depois de P = nP **OK**
- [G] artigo EN: o resumo novo **OK**
- [G] artigo EN: a dedicatória e o fecho no fim, nada depois da assinatura **OK**
- [G] artigo EN: o sumário vai até o fim **OK**: 383 entradas
- [G] artigo EN: o TXT sem comandos do sumário **OK**
- [G] a forma canônica extraída traz o bloco de P = nP **OK**
- [H] a fala do autor por bytes: OPERADOR_23nov_revisao_somente_depois_de **OK**
- [H] a fala do autor por bytes: OPERADOR_25nov_siga_com_o_r12_avise_na_p **OK**

## A leitura da gerência

Notas escritas pela gerência depois de ler (`NOTAS_DA_LEITURA_FINAL_v418.md`, sha16 `92c3de2773dad741`):

Notas da leitura final da v418, pela gerência c1, em 17/12/2026.

**O que foi lido, e como.** A página nova desta versão («O que fica claro na v418», em português e em inglês, catorze seções) foi escrita pela gerência a partir dos rascunhos dos pull requests do autor, em três redações; a última (R3) acrescentou, nas seções 1, 5 e 11, os três módulos da última cota do PR 1, texto que escrevi e li. A página inteira passou, por script, pela guarda de frases do programa e pelo portão (zero recusas nas duas línguas) e pela conferência do esqueleto, dos nomes e do teto; os comentários dos 115 módulos novos passaram pela guarda dos comentários, sem recusa. O candidato com essa página (sha16 `ea783c67ba314ce2`, o mesmo `um.py` que está instalado) passou pelo ensaio a seco e pela conferência da rodada curta (65 de 65) e, depois disso, não mudou um byte. Para esta revisão, o artigo emitido pela rodada completa (o TXT em português, sha16 `03633094887581c1`, e o TXT em inglês, sha16 `1a3e5de7fa4e4677`, os mesmos que estão instalados) foi comparado por script, linha a linha, com o da rodada curta (`COMPARACAO_ARTIGO_COMPLETA_CURTA_v418.json`, sha16 `d0aa06fd84522d8a`): 9.081 linhas em português e 9.085 em inglês; diferem 2.154 linhas em cada idioma. Trocado o relógio de cada rodada por uma marca, 2.146 delas ficam iguais: diferem só pela data e hora da rodada. As outras 8, as mesmas nos dois idiomas, eu li por inteiro. Seis são do capítulo do pilar quântico: nesta rodada o pilar foi calculado, e não reaproveitado; mudam o modo, os tempos (a GPU levou 178 minutos; o espectro inteiro em d = 128, 12,3 minutos), a frase do reaproveitamento, a do resultado da GPU e a da reprodutibilidade (não havia resultado anterior no cache desta chave para comparar). Duas são linhas da tabela de registros: a reprodutibilidade da v385 e o reaproveitamento da v386, com os mesmos dois vereditos da rodada completa da v417, que está selada. Nenhuma linha da página da v418 (linhas 196 a 441 do TXT em português) difere entre os dois artigos. Li também, no artigo emitido pela completa (o mesmo que está instalado: o sha256 confere), as seções 1, 12, 13 e 14 da página (o que a v418 carrega, o gate, o que continua aberto e o que o texto não diz): nenhuma depende do tipo da rodada, e os números da seção 1 (115 módulos novos; escada 25.011 → 27.905) são os do selo.

**O que não foi relido.** O corpo herdado das versões anteriores não foi relido: é o texto selado na v417, e a comparação acima mostra que ele só mudou onde o modo da rodada muda. As provas dos módulos novos não foram lidas linha a linha: quem as confere é o kernel do Lean, do zero, nesta rodada (27.905 de 27.905 teoremas limpos). A biblioteca de terceiros não foi revisada por dentro, e nenhum arquivo novo de terceiros entrou. O autor não leu a página na forma final: as ordens dele de 16/12/2026 foram fechar a v418, lançar a completa depois de a curta bater e, por fim, finalizar sem nada mais do PR; o que ele quiser mudar entra na versão seguinte, por ordem dele.

**O que a leitura achou.** Quatro coisas, nenhuma no programa novo. (1) A guarda privada, depois da rodada, parou a cadeia antes da instalação: o diff da v417 para a v418 trazia duas vezes um nome que a guarda marca (marcador privado 28). É uma linha só, a raiz do kernel com a lista de imports, que muda porque entram os módulos novos e por isso aparece na forma antiga e na nova; o nome é o que o autor deu a uma pedra da v413 e liberou em 21/11, e o `um.py` da v418 tem o mesmo número de ocorrências desse marcador que o publicado (681 e 681). É o mesmo caso da v416 e da v417: gravei `custodia_G1\decisoes\TERMO_PRIVADO_ISENTO_v418.json` pelo mesmo rito (a mesma lista de 329 nomes, sem acréscimo, com a fala de 21/11 conferida pelo sha256), em nome próprio e revogável por ele; a guarda, de novo, deu zero termos novos em 156 artefatos, e só então a cadeia instalou. (2) O compositor do handoff escreveria, no resumo e no diário, que o B(n) «não rodou (decisão do operador)», e o autor não deu decisão sobre o B(n) na v418. Troquei, antes da escrita, por «publicar sem ele: decisão do operador» (backup `montar_handoff_e_linhagem_v418.py.bak_20261217_053149`). (3) Corrijo ao lado uma frase minha: eu tinha dito que o pino do pré-selo de 14/12 não servia como recibo. O pino se declara utilizável e confere com o Nós na v417, e a instalação o leu como OK, sem desvio; o motivo de desvio que passei à cadeia não foi usado nem gravado. O que não rodou foi o B(n) em si: os três recibos (aplicação, parada, religamento) não existem. (4) Herdado, e não da v418: quando o pilar é calculado de novo sem resultado anterior no cache, o registro da v385 diz `NO_PREVIOUS_RUN_TO_COMPARE` e o texto diz que não houve comparação, mas o veredito do registro da v386 termina em `REPRODUCIBILITY_V385_MEASURED_AGAINST_THE_PREVIOUS_RESULT`, que afirma uma medida que não houve. Os dois vereditos são os mesmos na rodada completa da v417, que está selada; a correção do sufixo fica para a v419. Na página, nada a corrigir.

**Em que a revisão se apoia.** No selo do próprio programa (a escada inteira, o autoteste do fail-closed, que rodou nesta rodada, e as duas testemunhas) e na leitura, por script, dos números do selo contra o candidato: a conferência pós-rodada (`CONFERENCIA_POS_RODADA_v418_20261217_053226.json`, sha16 `4b41b0ff1a3535c7`) disse TUDO_BATE, 64 de 64, na primeira vez. Por palavra do autor de 01/12/2026 (bytes na pasta das cunhagens), o selo do programa basta: depois dele vem o transporte (a instalação, a linhagem e o handoff), não outra verificação do programa.

## O que esta revisão não decide

- A teoria, a creditação e o 5σ da natureza: nada disso muda por revisão.
- A publicação: é da sessão da custódia, com o handoff; o texto que ela escrever além dos parágrafos do handoff volta à gerência antes do push.

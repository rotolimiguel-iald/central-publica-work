VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
UM_PY: 087b2b3881d097a2bbe89d30ab1bbee42e6e41cdd7adc56f283426a09895c157

# Revisão final da v416, pela gerência

Por ordem do autor de 23/11/2026 (uma revisão, com tudo instalado e funcionando, antes de publicar; `OPERADOR_23nov_revisao_somente_depois_de_tudo_instalado_e_funcionando_pronto_para_publicar_verbatim.txt`, sha16 `3b9e5a3e8ad8b1a9`) e de 25/11/2026 (feita pela gerência, sem outro modelo; `OPERADOR_25nov_siga_com_o_r12_avise_na_pergunta_1_handoff_a_irma_revisao_final_por_vc_mesmo_verbatim.txt`, sha16 `8c258d2123253bcd`). As pedras finais vieram da oficina do Kimi e foram revisadas pela gerência; as mudanças do programa (o artigo, o gate, os scripts da cadeia) são da própria gerência, e o autor decidiu que a revisão dela basta. Revisão é validade, não creditação; `NOT_FALSIFIED` nunca é `CONFIRMED`.

## O que foi conferido por script (01/12/2026 09:43)

- [A] o um.py do Nós é o candidato **OK**: sha16 087b2b3881d097a2
- [A] o um.py da pasta da rodada é o mesmo **OK**
- [A] o selo do Nós diz v416 **OK**: v416
- [A] o selo pina o disco (recalculado agora) **OK**: 14 arquivos; divergentes: nenhum
- [A] o selo pina o um.py **OK**
- [B] o registro da rodada é deste candidato **OK**: RODADA_v416_528f918e13a2445e891ff10e73e86e46.json
- [B] a rodada terminou com código 0 (ou 18) **OK**: rc 0; rc final 0; 22127 s
- [B] sem encerramento forçado nem falha **OK**
- [B] o conferidor pós-rodada bateu **OK**: TUDO_BATE 55/55 (CONFERENCIA_POS_RODADA_v416_20261201_094019.json)
- [C] a instalação no Nós terminou APLICADO, fora de ensaio **OK**: APLICADO_AO_CANONICO_20261201_094311.json
- [D] a guarda privada pós-rodada: zero termo novo **OK**: termos novos 0
- [D] o recibo dos diffs existe **OK**: DIFFS_v416_RECIBO.json
- [E] o veredito do gate no selo é o esperado **OK**: TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION
- [F] toda pedra está no kernel do Nós na forma limpa **OK**: 102 pedras; fora: nenhuma
- [G] artigo PT: TeX, TXT, sumário e PDF no Nós **OK**
- [G] artigo PT: o PDF é pinado pelo selo **OK**
- [G] artigo PT: a seção de P = nP vem antes da da v416 **OK**
- [G] artigo PT: o topo da v412 no corpo, depois de P = nP **OK**
- [G] artigo PT: o resumo novo **OK**
- [G] artigo PT: a dedicatória e o fecho no fim, nada depois da assinatura **OK**
- [G] artigo PT: o sumário vai até o fim **OK**: 347 entradas
- [G] artigo PT: o TXT sem comandos do sumário **OK**
- [G] artigo EN: TeX, TXT, sumário e PDF no Nós **OK**
- [G] artigo EN: o PDF é pinado pelo selo **OK**
- [G] artigo EN: a seção de P = nP vem antes da da v416 **OK**
- [G] artigo EN: o topo da v412 no corpo, depois de P = nP **OK**
- [G] artigo EN: o resumo novo **OK**
- [G] artigo EN: a dedicatória e o fecho no fim, nada depois da assinatura **OK**
- [G] artigo EN: o sumário vai até o fim **OK**: 348 entradas
- [G] artigo EN: o TXT sem comandos do sumário **OK**
- [G] a forma canônica extraída traz o bloco de P = nP **OK**
- [H] a fala do autor por bytes: OPERADOR_23nov_revisao_somente_depois_de **OK**
- [H] a fala do autor por bytes: OPERADOR_25nov_siga_com_o_r12_avise_na_p **OK**

## A leitura da gerência

Notas escritas pela gerência depois de ler (`NOTAS_DA_LEITURA_FINAL_v416.md`, sha16 `b59bb9a1663845d5`):

Notas da leitura final da v416, pela gerência c1, em 01/12/2026.

**O que foi lido, e como.** O texto novo desta versão (a página «O que fica claro na v416», em português e em inglês, a página de P = nP, o resumo e os registros da v416) foi lido por inteiro na revisão R2 da gerência, antes da rodada, nas fontes do candidato cujo sha256 é o do `um.py` instalado; depois disso o candidato não mudou um byte. O artigo que esse candidato emite passou, por script, pelo ensaio a seco e pela conferência da rodada curta. Para esta revisão, o artigo emitido pela rodada completa (o TXT em português, sha16 `31f51fa43222b722`, e o TXT em inglês, sha16 `960cca40d5e7c1c3`) foi comparado por script, linha a linha, com o da rodada curta: 8.035 linhas em português e 8.039 em inglês; fora o relógio da rodada, diferem 9 linhas em cada idioma, as mesmas nos dois, e eu li as nove. Seis são do capítulo do pilar quântico: nesta rodada o pilar foi calculado de novo, e não reaproveitado; mudam o modo, os tempos da GPU e a frase da reprodutibilidade. Três são linhas da tabela de registros: o arquivo único da v414, conferido nesta rodada; a reprodutibilidade da v385; o reaproveitamento da v386. Nenhuma frase da v416 difere entre os dois artigos.

**O que não foi relido.** O corpo herdado das versões anteriores não foi relido: é o texto selado na v415, e a comparação acima mostra que ele só mudou onde o modo da rodada muda.

**O que a leitura achou.** Na página da v416 a palavra `provada` (`proved`) aparece em seis frases técnicas sem o estatuto na mesma frase. O artigo selado fica como está. Nos blocos públicos do handoff a palavra vai como `demonstrada` (`shown`), por troca exata, contada e declarada no próprio handoff. A página se alinha na versão seguinte. Nada mais a corrigir.

**Em que a revisão se apoia.** No selo do próprio programa (a escada inteira, o autoteste do fail-closed e as duas testemunhas) e na leitura, por script, dos números do selo contra o candidato. Por palavra do autor de 01/12/2026 (bytes na pasta das cunhagens, sha16 `cf91a8ea2d9093e8`), o selo do programa basta: depois dele vem o transporte (a instalação, a linhagem e o handoff), não outra verificação do programa.

## O que esta revisão não decide

- A teoria, a creditação e o 5σ da natureza: nada disso muda por revisão.
- A publicação: é da sessão da custódia, com o handoff; o texto que ela escrever além dos parágrafos do handoff volta à gerência antes do push.

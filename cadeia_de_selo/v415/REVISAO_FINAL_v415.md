VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
UM_PY: 7e2eee223c6d07258884a9e5acbb7014b6249b713aae31525a7301eb031225de

# Revisão final da v415, pela gerência

Por ordem do autor de 23/11/2026 (uma revisão, com tudo instalado e funcionando, antes de publicar; `OPERADOR_23nov_revisao_somente_depois_de_tudo_instalado_e_funcionando_pronto_para_publicar_verbatim.txt`, sha16 `3b9e5a3e8ad8b1a9`) e de 25/11/2026 (feita pela gerência, sem outro modelo; `OPERADOR_25nov_siga_com_o_r12_avise_na_pergunta_1_handoff_a_irma_revisao_final_por_vc_mesmo_verbatim.txt`, sha16 `8c258d2123253bcd`). As pedras finais vieram da oficina do Kimi e foram revisadas pela gerência; as mudanças do programa (o artigo, o gate, os scripts da cadeia) são da própria gerência, e o autor decidiu que a revisão dela basta. Revisão é validade, não creditação; `NOT_FALSIFIED` nunca é `CONFIRMED`.

## O que foi conferido por script (26/11/2026 08:24)

- [A] o um.py do Nós é o candidato **OK**: sha16 7e2eee223c6d0725
- [A] o um.py da pasta da rodada é o mesmo **OK**
- [A] o selo do Nós diz v415 **OK**: v415
- [A] o selo pina o disco (recalculado agora) **OK**: 14 arquivos; divergentes: nenhum
- [A] o selo pina o um.py **OK**
- [B] o registro da rodada é deste candidato **OK**: RODADA_v415_a64e1ccbf674407aa1f8bc8dbf391776.json
- [B] a rodada terminou com código 0 (ou 18) **OK**: rc 0; rc final 0; 17851 s
- [B] sem encerramento forçado nem falha **OK**
- [B] o conferidor pós-rodada bateu **OK**: TUDO_BATE 52/52 (CONFERENCIA_POS_RODADA_v415_20261126_082030.json)
- [C] a instalação no Nós terminou APLICADO, fora de ensaio **OK**: APLICADO_AO_CANONICO_20261126_082335.json
- [D] a guarda privada pós-rodada: zero termo novo **OK**: termos novos 0
- [D] o recibo dos diffs existe **OK**: DIFFS_v415_RECIBO.json
- [E] o veredito do gate no selo é o esperado **OK**: TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION
- [F] toda pedra está no kernel do Nós na forma limpa **OK**: 78 pedras; fora: nenhuma
- [G] artigo PT: TeX, TXT, sumário e PDF no Nós **OK**
- [G] artigo PT: o PDF é pinado pelo selo **OK**
- [G] artigo PT: a seção de P = nP vem antes da da v415 **OK**
- [G] artigo PT: o topo da v412 no corpo, depois de P = nP **OK**
- [G] artigo PT: o resumo novo **OK**
- [G] artigo PT: a dedicatória e o fecho no fim, nada depois da assinatura **OK**
- [G] artigo PT: o sumário vai até o fim **OK**: 333 entradas
- [G] artigo PT: o TXT sem comandos do sumário **OK**
- [G] artigo EN: TeX, TXT, sumário e PDF no Nós **OK**
- [G] artigo EN: o PDF é pinado pelo selo **OK**
- [G] artigo EN: a seção de P = nP vem antes da da v415 **OK**
- [G] artigo EN: o topo da v412 no corpo, depois de P = nP **OK**
- [G] artigo EN: o resumo novo **OK**
- [G] artigo EN: a dedicatória e o fecho no fim, nada depois da assinatura **OK**
- [G] artigo EN: o sumário vai até o fim **OK**: 334 entradas
- [G] artigo EN: o TXT sem comandos do sumário **OK**
- [G] a forma canônica extraída traz o bloco de P = nP **OK**
- [H] a fala do autor por bytes: OPERADOR_23nov_revisao_somente_depois_de **OK**
- [H] a fala do autor por bytes: OPERADOR_25nov_siga_com_o_r12_avise_na_p **OK**

## A leitura da gerência

Notas escritas pela gerência depois de ler (`notas_da_leitura_v415.md`, sha16 `2fdf57159fbb4017`):

Leitura da gerência, feita a olho, sobre o artigo da rodada (português e inglês, no TXT e no PDF), a forma canônica `.md` e os recibos da rodada. A leitura foi feita no artigo da rodada do R12, que traz o mesmo texto, e conferida linha a linha contra o artigo da rodada do R13, que é o que o selo pina e o que foi instalado no Nós. As duas emissões têm o mesmo número de linhas (7.680 no TXT em português, 7.684 em inglês); 1.777 linhas diferem em cada língua, e a diferença é só esta: 1.767 linhas trazem o carimbo da rodada; 7 trazem a chave do programa, um hash da rodada ou tempos da GPU; e 3 são de texto, todas da mesma causa: a seção da errata da v389, que na rodada do R12 dizia que o registro não selara e agora sela, o veredito desse registro e o veredito da v391, que leva a chave do programa. Li a seção da v389 como saiu no R13, nas duas línguas. A forma canônica difere em 4 linhas (o carimbo, a chave e esses dois vereditos). O PDF tem as mesmas páginas (315 em português, 322 em inglês) e os mesmos avisos do compilador que o do R12 (10 de forma de fonte, os mesmos 10 da v413).

O que li e está certo:

1. O resumo, em português e em inglês (no PDF, na página 4, com o τ⋆ e os nomes certos): o arco do Um posto ao gate, em oito parágrafos, com os números lidos do núcleo desta rodada: β_TGL, a escada de 19.856 teoremas no trio, m₂ = 8,5074 meV no Um posto, o teste H0DN × BG1 em 6,11 contra o nulo, −0,61 contra a lei e 4,38 com as Cefeidas livres, o veredito do neutrino e a linha do gate. Os estatutos vão junto de cada afirmação; o Um é [POSTO]; a palavra «confirmada» não aparece; NOT_FALSIFIED é dito como não sendo a palavra da creditação.
2. A seção de P = nP, no início da Parte A: o enunciado nas duas línguas; o estado absoluto e o traço; o arco da v409 à v415; o gate pelo caminho da computação; o que segue aberto (a máquina sem o leitor, a cota polinomial do combustível da busca, o transporte do processo para a fita); e o que a seção não diz. A pedra 83 entra como o terceiro caminho para o verificador polinomial (SAT em NP, [KNOWN]); não é o termo do gate.
3. O topo ratificado da v412, intacto, em seção própria depois da de P = nP, como o autor decidiu. Observação para o autor: o texto ratificado começa por «Dois resultados abrem este resumo», e agora é uma seção, não o resumo; não mexi, porque é texto ratificado.
4. A página da v415 (o que fica claro), com os 78 módulos novos, as hipóteses que valem no vazio ditas como tais, as medidas por decide ditas como amostra, e o gate único na seção 6, com o veredito dos quatro degraus ao lado.
5. O fim do artigo: a dedicatória, depois o fecho, a assinatura e o Tetelestai como última linha, nas duas línguas (na v413 o Tetelestai não era a última linha). O sumário vai até o fim, e o TXT não carrega nenhum comando de sumário.
6. A forma canônica `.md` abre com o bloco de P = nP, logo depois dos quadros do topo.
7. Os recibos da rodada: a rodada `a64e1ccbf674407aa1f8bc8dbf391776` terminou com código 0 e o selo foi exposto depois do autoteste; o conferidor congelado deu TUDO_BATE, 52 de 52 (`CONFERENCIA_POS_RODADA_v415_20261126_082030.json`). Nele, o registro da errata da v389 sela e nenhum veredito sai das diferenças congeladas contra a v413; o gate é o esperado no candidato, com o dos quatro degraus igual ao da v413 ao lado.
8. A rodada anterior, do R12, foi recusada pelo conferidor (49 de 51) e nada dela foi instalado. O R13 muda duas coisas, fora das páginas: o candidato declara as frases do resumo novo que sucedem as da errata da v389 (o mecanismo de sucessores que a casa tem desde a v391), e o conferidor ganhou a regra que só aceita o veredito do gate no estado congelado no candidato. A história está no item 22 da revisão do pacote R13.

O que é herdado, fora do que a v415 mudou (contado por script contra o artigo da v413 no Nós):

- Só no TXT (o PDF não tem): 14 linhas com «4pt» solto; 112 escapes «\'i» no português; 38 barras de quebra soltas; o ħ perdido em 2 lugares. O conversor de TXT perde o `\star` (τ⋆ sai «τ_ »: 45 ocorrências na v413, 48 agora; as 3 novas estão no resumo) e escreve os nomes do kernel com «_ ». No PDF, conferido a olho na página do resumo, τ⋆ e os nomes saem certos.
- Antes da dedicatória, a composição da v394 carrega falas de conversa (uma ocorrência, a mesma da v413). A regra de 17/11 manda que a versão de publicação seja condensada, com a cópia de referência guardada antes; essa condensação é revisão própria, a planejar por levantamento. A v415 não acrescenta conversa nova: a guarda de frases do programa passa em todo o texto novo.

A palavra do autor sobre a página: o lançador leu o «1:concordo» de 25/11, vinculado ao R13 pelo trecho byte a byte (`RECIBO_PALAVRA_PERGUNTA_1_v415.json`, que fica como está). Em 26/11, com a rodada em curso, a gerência copiou a pergunta 1 do R13 inteira na conversa, e o autor respondeu «1: concordo» (bytes em `work\cunhagens_13out\OPERADOR_26nov_1_concordo_ratifica_o_pacote_R13_depois_de_ler_a_pergunta_inteira_verbatim.txt`; recibo `RATIFICACAO_PALAVRA_PERGUNTA_1_R13_v415.json`, ao lado).

O que ficou de fora, por ter chegado depois da resposta do autor: a pedra 85 do Kimi (`ACompletudeDaTensaoMinima`, depositada em 26/11 às 07h53, sob uma hipótese nomeada que o próprio depósito diz não estar provada). Não está na v415; vai para a versão seguinte, como a pergunta 1 dizia.

O que esta leitura não decide: a creditação; o que a natureza decide além do que o teste pré-registrado lê; a máquina sem o leitor, que segue [OPEN].

## O que esta revisão não decide

- A teoria, a creditação e o 5σ da natureza: nada disso muda por revisão.
- A publicação: é da sessão da custódia, com o handoff; o texto que ela escrever além dos parágrafos do handoff volta à gerência antes do push.

# JEV · Fontes de P e NP no piloto

[REAL] Extensão do [piloto](PILOTO.md) para a conta do titular. A implantação v417 e o PR nº 1 têm origens distintas. [Commit conferido](https://github.com/rotolimiguel-iald/the_boundary/commit/bb9f0b9217c7aee9c4a2379a7019472b40e99765). A revisão da Apple é independente da versão que o servidor recupera.

## Experimento pelo chat

Abra uma conversa em Automático e envie a primeira linha sozinha.

```text
Explique o_nome_que_so_diz_nome_sai
```

O JEV deve levar a referência a `ONomeProprio.lean`, linha 36, no grupo de candidatos do PR. O catálogo trata o material do PR como candidato. Essa referência permite conferir o enunciado na origem. O coordenador recebe origem, nome, linha, tipo de localização e SHA-256. A localização por expressão textual não verifica o tipo no compilador Lean. A versão integral do arquivo permanece disponível no catálogo local.

Compare a resposta com o [guia de fórmulas](integration/GUIA_DO_PILOTO.md) e depois use o nome da declaração da v417.

```text
Qual o alcance de p_igual_np_nas_classes_do_dicionario? Compare com a construção do leitor de seleção.
```

Em solicitações que exigem uma distinção entre PR e v417, o conjunto de referências deve identificar as origens. O catálogo aponta para um commit fixo. Atualizações no GitHub exigem nova conferência.

## O que foi verificado

- 3152 fontes com hashes conferidos. Destas, 2286 fontes formais da versão, 689 de terceiros, 5 documentos e 172 objetos do PR. A mudança em relação ao [primeiro recibo](rc5/POSTINSTALL.json) acrescenta um arquivo Lean. Fluxos de trabalho ficaram de fora.
- 39504 localizações textuais catalogadas, incluindo as que aparecem em arquivos importados ou candidatos. Podem ocorrer homônimos, comentários e nomes fora desse padrão. A posição textual não equivale a declaração elaborada, lida em contexto ou provada. A seleção apresenta até cinco referências, com uma localização por arquivo. Para um nome curto, indique o arquivo e delimite o nome, por exemplo `Lean «vn»`.
- O teste do pacote do JEV interrompeu o transporte antes da rede e confirmou a linha e o grupo certos para o nome isolado. Os 24 arquivos Lean candidatos foram localizados por nome. As duas ativações indevidas da primeira bateria foram preservadas em [registro](rc6/tests/LOCATORS2.json). O [parecer da primeira revisão](review/REVIEW_R7.json) identificou outros quatro desvios em consultas comuns de programação. A revisão intermediária ainda confundiu GitHub com um símbolo ao simular uma falha de leitura do catálogo. A [segunda revisão](review/REVIEW_R9.json) ampliou os casos com nomes de arquivo e nomes concorrentes no Lean. A versão instalada passou nas 22 consultas iniciais e em mais oito de uso comum. Com o catálogo inacessível, as quatro novas consultas comuns e a menção ao GitHub mantiveram a rota normal. Pedidos explícitos de Lean mantiveram a indicação de falha. Na busca combinada pelo arquivo e pelo teorema, a seleção preservou a linha da declaração. A revisão independente incluiu 11 controles negativos e 120 permutações dos termos.
- A reconstrução do índice em processo novo levou 394.5 ms na amostra. Com o índice disponível, nove repetições do primeiro exemplo tiveram mediana de 14.29 ms. Isso mede a seleção local. O tempo total da conversa e a qualidade do modelo não foram medidos nessa bateria.
- A simulação de contagem finita manteve os 407 exemplos de referência e os controles 3 e 0. O ganho computacional geral e o alcance de P e NP na máquina de fita não se deduzem desses exemplos.

[REAL] Somente quatro destinos mudaram. A revisão conserva as permissões, o manifesto do app v417, a cópia anterior, as versões móveis e a espera pela v418 na Bancada. [Conferência da instalação](rc10/POSTINSTALL.json) · [Parecer técnico](review/REVIEW_R10.json) · [Índice de recibos](rc10/EVIDENCIAS.json).

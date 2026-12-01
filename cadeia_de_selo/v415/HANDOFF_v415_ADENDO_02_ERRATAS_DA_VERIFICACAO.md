# HANDOFF v415 — ADENDO 02 (26/11/2026 15:10, gerência c1): erratas ao lado, achadas na verificação independente da custódia

O handoff (`Nós\HANDOFF_v415_CUSTODIA.md`, sha16 `86b6d6fa65993e43`) e o adendo 01 (sha16 `79a645a7bec3ce92`) ficam como estão. Este adendo corrige ao lado, em nome próprio da gerência. Nada aqui muda o selo, o `um.py` nem o gate. A verificação: `work\custodia_v415_26nov\VERIFICACAO_INDEPENDENTE_v415\`.

## 1. A árvore da prova dizia que o gate não se move [REAL, medido]

- A árvore instalada com a v415 (`Nós\A_PROVA_DA_QG_TGL_arvore.md`, sha16 `a752ad65df3c9fe2`), na linha das pedras da v415 (l.212), termina com: `Validade no kernel não é creditação; o gate não se move.` É falso para a v415: a frase veio do molde da linha da v413 no gerador da gerência. A mesma árvore mostra o gate sem o veredito dos quatro degraus ao lado (achado V415-P05).
- O gerador está corrigido (`work\cadeia_de_selo\arvore_da_prova.py`, sha16 `f887b31a6601940e`): a tabela do estado traz os dois vereditos lidos do selo; a seção do gate traz o degrau da prova final, lido de `final_proof_v415`; a linha da v415 diz o que o core diz.
- A árvore corrigida está como candidata, gerada sem tocar no Nós: `work\cadeia_de_selo\v415\A_PROVA_DA_QG_TGL_arvore.CANDIDATA_v415_20261126_1505.md` (117046 B, sha256 `83a03f795decf797765093eedf022aabafdd71eda480ce88b731c58e97245dd7`). Entra no Nós, com esses bytes, quando a custódia avisar; depois vai ao espelho e ao `llms-full.txt` do site.

## 2. A re-âncora do Atlas dizia gate INTOCADO [REAL, medido]

- A re-âncora de 26/11 no cabeçalho do `TGL_ATLAS.md` trazia a palavra INTOCADO ao lado do veredito da prova final (achado L02). A palavra vinha do molde da ferramenta do índice. Corrigido ao lado no Atlas (marcador `errata_reancora_v415_gate_26nov`) e na ferramenta (`work\cadeia_de_selo\atlas_indice.py`, sha16 `7f4ce0a6e9760375`).
- A mesma ferramenta contava 75 módulos novos na v415. São 78 (e 9 na v414): três nomes do razonete do `um.py` estão escritos com o sublinhado escapado (`OSolverGF2_Parte2`, `OSolverGF2_Parte3`, `OSolverGF2_Parte4`) e o molde não os lia (achado L11). Corrigido ao lado no Atlas e na ferramenta; o índice vivo foi regenerado.

## 3. O bloco NOTA_EN_v415 do handoff [REAL, conferido no core]

- O bloco diz: `The reservation of v392 (15 computed + 3 literal gate flags; the unilateral V11 step) is [DECLARED by the audit] and F8.1 is open.` A parte das bandeiras envelheceu na v403. O core selado diz, em `bandeiras_do_gate_v403.verdict`: `TGL_BANDEIRAS_DO_GATE_V403__ALL_18_FLAGS_ARE_COMPUTED_NONE_IS_A_LITERAL__15_ARE_READ_BY_THE_VERDICT_6_5_4__THE_THREE_FORMERLY_LITERAL_ARE_RECOMPUTED_FROM_THEIR_SOURCES__THE_FOUR_EXPERIMENTAL_FLAGS_DERIVE_FROM_ONE_BOOLEAN_DECLARED_NOT_RESOLVED__THE_VERDICT_LETTER_IS_THE_V402_ONE__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`. Leitura vigente: as 18 bandeiras dos quatro degraus são calculadas e 15 entram no veredito; o degrau experimental segue lendo o rito V11, unilateral. O bloco é verbatim e não se edita.

## 4. A citação da resposta do operador [REAL, pelos bytes]

- O handoff cita a resposta da pergunta 1 como «1: concordo», pelos bytes do arquivo de 25/11 (`OPERADOR_25nov_1_concordo_pacote_R13_trecho_exato_da_mensagem_deixo_ja_registrado_verbatim.txt`, sha16 `c843bdb2cd5777cc`). Os bytes desse arquivo são `1:concordo`, sem o espaço. A grafia com espaço é a da mensagem de 26/11. Vale o que os bytes dizem.

## 5. O que fica para a v416 (o selado não se reescreve)

- [REAL, medido pela gerência] Os dois segmentos fixos de `quantum_pillar_reuse_v386` quando o pilar é calculado: o selo traz `reused` = false e o veredito `TGL_QUANTUM_PILLAR_REUSE_V386__COMPUTED_AGAIN_THIS_RUN_REUSE_REFUSED_NO_VALID_CACHE__VERDICT_SAME_AS_V385__REPRODUCIBILITY_V385_MEASURED_AGAINST_THE_PREVIOUS_RESULT__COMPUTED_NOT_MEASURED__GATE_UNTOUCHED`.
- [REAL, medido pela gerência] Três nomes do razonete com o sublinhado escapado (item 2).
- [DECLARADO pela verificação; a conferir pela gerência] O check de nome "o gate deste rito tem o mesmo veredito do gate da base", de `kh_n1_cobertura_v415` e `pedras_v415` compara com o literal dos quatro degraus e roda antes do passo da prova final (V415-RC-11). Os moldes dos registros da v415 perderam o sufixo que os da v414 têm (V415-RC-10). Literais dentro do selo que ainda leem o estado anterior do gate: `estatuto_da_prova_v391.verdict`, `a_regua`, `prova_1_kernel.gate` (V415-P07). O resumo em inglês cita a bandeira do caminho da computação e cala a da natureza (TX-10). Duas menções ao gate sem os quatro degraus ao lado, no ESTADO e no README (V415-P06).
- O enunciado árabe aprovado de P = nP diz que a versão v413 escreve a ponte: é fato histórico; tradução nova só com o operador.

## 6. O que a gerência entregou à custódia nesta data

- O commit `memoria(v415)` na Central, com o índice vivo e a memória central (o hash está no aviso à custódia e no diário da cadeia).
- O contrato da Torre para a v415 (`C:\IALD\TORRE_IALD\TORRE_v415.json`, sha16 `35b8b580c4cf2393`), com os dois vereditos do selo.
- As redações 1 a 7 da custódia, ratificadas ou corrigidas (frase do gate com a marca de validade; a camada dos dispositivos com `VALIDADE_NAO_CREDITACAO`; a negação do teste da natureza com as cinco frases obrigatórias do registro `h0dn_bg1_v411`).

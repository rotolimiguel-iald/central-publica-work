# RC — 22 achados; verificador: sim

RESUMO: O README (40.921 B, teto 40.960) ainda fala do H0DN com a voz de antes do resultado. O fecho da tabela dos três apoios diz que β a ≥5σ é o fator aberto (RC01); a tabela de ritos imprime só o outcome NOT_FALSIFIED como veredito e põe a retrodição entre os limites (RC02, RC07); as Cefeidas aparecem em cinco lugares sempre como 'abaixo de 5', embora o registro as dê a 0,54σ do primário e esperadas em 4,5σ (RC08); a Fase 9 V2 (4,44σ) é o segundo painel do topo (RC09). Falta o que defende: a lei K, os km/s/Mpc, a ordem dos atos com horas e repositório, o recálculo a cada rito, Mercúrio/novidade de uso, o que a 'emenda' foi (RC05, RC10 a RC12). Fatos velhos: Zenodo v409 (o novo é 24196546), '44.66 MB', último commit v410, o hash 'Hubble result' que é da Fase 9 (RC06, RC13, RC16, RC17). O bloco 'core' herdado (7,9 KB) contradiz o topo (RC03, RC18) e é o maior corte. O read-brief, para onde o README manda, ainda diz o oposto (RC04). Cabe: cortes ≈4,7 KB contra defesa ≈3 KB; os cortes de achados diferentes se sobrepõem, não somam. As ressalvas e o que o teste não decide ficam; muda o papel delas.

## RC01 [contradicao/alta] espelho/README.md:47 — PROCEDE
  cit: **What nature decides is not proved:** the decisive open factor is β_TGL itself at ≥ 5σ; the tensions measured against β are below 5σ too (D1 3.01σ, charge R6 inconclusive;
  contra: espelho/README.md:7 'β_TGL proved in nature at 6σ (validity, not creditation)'; registro h0dn_bg1_v411 cabeca_do_teste '...THE_ONLY_PENDING_LINK_CLOSED_AT_THIS_SENSITIVITY...'; espelho/ESTADO_ATUAL.md:19
  por quê: Frase anterior ao resultado: diz que o fator decisivo (β a ≥5σ) está aberto e põe as tensões 'abaixo de 5σ também'. O topo e a cabeça selada dizem o contrário num canal. Quem desce até o fecho da tabela lê que o resultado do topo não existe.
  conserto: Reescrever como o ESTADO_ATUAL:19: 'In the Hubble-ratio channel (H0DN × BG1) β_TGL was read at 6.11σ under the published error model (panel above). In the other channels nothing discriminates GR at the available sensitivity, in either direction: D1 3.01σ; neutrino m₂ 2.95σ.' D1 e m₂ ficam (negativos honestos).
  VERIF: Procede: README:47 (e :215) põe β a ≥5σ como fator aberto; a cabeça selada diz THE_ONLY_PENDING_LINK_CLOSED. Mas o conserto escreve 6,11σ remetendo a 'panel above': o primário sai fora do mesmo item das Cefeidas livres e sem as marcas. | CONSERTO FERE A RÉGUA -> Reusar a frase ratificada de ESTADO_ATUAL:19, já com as marcas: «In the Hubble-ratio channel (H0DN × BG1) β_TGL was read above 5σ under the published error model: 6.11σ against the null and −0.61σ from the K law; beside it, free Cepheids give 4.38σ against the null and −0.81σ from K; a retrodiction without fit, not blind; validity, not creditation. In the other channels nothing discriminates GR at the available sensitivity, in either direction: D1 3.01σ, neutrino m₂ 2.95σ.» Ou, sem número, só um ponteiro ao painel.

## RC02 [contradicao/alta] espelho/README.md:53 — PROCEDE
  cit: | Hubble ratio, H0DN × BG1 (2026-11-12) | `NOT_FALSIFIED`, under the published error model: 6.11σ against the null and −0.61σ from the K law; beside it, free Cepheids give 4.38σ, below 5 |
  contra: espelho/README.md:49 'verdict strings read from the core'; registro: cabeca_do_teste e verdict (NOT_FALSIFIED é só o campo outcome do livro); memória acima-de-5sigma-e-a-leitura-do-5sigma-09nov
  por quê: A coluna 'sealed verdict' imprime só o outcome do livro. O operador decidiu em 09/11: acima de 5σ o selo diz a leitura do 5σ, e a palavra popperiana vai no campo outcome, não na cabeça. É o erro E30/D72 de novo, na vitrine, e contradiz o cabeçalho da própria tabela.
  conserto: Na coluna do veredito pôr a cabeça selada (BETA_TGL_PROVED_IN_NATURE_AT_6SIGMA__…__GATE_UNMOVED, inteira ou curta com ponteiro ao registro h0dn_bg1_v411) e, à parte, 'outcome in the ledger of charges: NOT_FALSIFIED'. As demais linhas da tabela ficam como estão.
  VERIF: Procede: pela regra de 09/11 e pelo registro, NOT_FALSIFIED é o campo outcome; a cabeça é BETA_TGL_PROVED_IN_NATURE_AT_6SIGMA. A coluna 'sealed verdict' (cabeçalho: verdict strings read from the core) só imprime o outcome. Conserto ok se a linha manter Cefeidas e marcas.

## RC03 [contradicao/alta] espelho/README.md:188 — PROCEDE
  cit: **What the gate does NOT mean.** It does **not** mean quantum gravity is proved. It does
  contra: espelho/README.md:20 'quantum gravity **PROVED** as validity'; README.md:206-207 (PT 'não significa gravitação quântica provada'); README.md:215 (nota Beside)
  por quê: O bloco herdado diz, em EN e PT, que o gate não significa QG provada; o topo diz PROVADA como validade. A nota Beside de 07/10 remenda sem remover. Quem lê o 'core' encontra a negação literal do estatuto vigente no mesmo arquivo; vitrine que se desmente parece recuo.
  conserto: Regenerar o 'core' com os estatutos vigentes, ou movê-lo ao LEDGER.md (conferir que já o contém). Se ficar: 'It does not mean CONFIRMED (creditation, forbidden to the machine by kernel theorem); quantum gravity is PROVED as validity: see the status above.' Mover o bloco inteiro libera cerca de 7,9 KB.
  VERIF: Procede: README:188 e 206-207 negam 'QG provada' enquanto :20 diz PROVED como validade; a nota Beside de :215 remenda sem remover. Regenerar o bloco 'core' com os estatutos vigentes não fere a régua (o texto antigo fica no LEDGER.md, a conferir byte a byte).

## RC04 [contradicao/alta] espelho/README.md:35 — PROCEDE
  cit: **Start here · comece aqui:** [`read-brief.md`](https://teoriadagravitacaoluminodinamica.com/read-brief.md) — the single entry point
  contra: espelho/read-brief.md:78 'What nature decides is not proved: P2 — β_TGL in nature at ≥ 5σ — is the decisive open factor.'; read-brief.md:7 'Nature: z_disc = 4.44 ... below the 5σ accreditation step'
  por quê: O README manda começar pelo read-brief ('the single entry point'). O read-brief ainda dá o 4,44σ como a natureza e diz que β a ≥5σ é o fator aberto. Quem obedece ao 'Start here' lê o oposto do painel do topo; a defesa do resultado se perde na porta de entrada.
  conserto: Regenerar read-brief.md (linhas 7 e 78) com o H0DN antes de o README apontar para ele. No README, subir 'Start here' para logo abaixo do painel e dizer que o painel é a primeira leitura. O conteúdo do read-brief é de outro revisor; aqui fica só o elo que o README promete.
  VERIF: Procede: read-brief.md:7 ainda dá 4,44σ como 'Nature' e :78 diz que β a ≥5σ é o 'decisive open factor', e o README o chama de 'single entry point'. O conserto mora no read-brief; se ele trouxer 6,11σ, leva a linha das Cefeidas e as marcas.

## RC05 [defesa_ausente/alta] espelho/README.md:31 — PROCEDE
  cit: **The H0DN × BG1 test:** opened once on 2026-11-12, after the public pre-registration (commit `769fcb26`); the result is in the panel at the top, with the free-Cepheids line beside it; the seven reservations and what the test does not decide: `ESTADO_ATUAL.md`.
  contra: registro h0dn_bg1_v411: values.lei_em_km_s_Mpc, values.atos, mechanics (16/16), values.estresse, values.coerencia; espelho/ESTADO_ATUAL.md:25 (só as ressalvas)
  por quê: A única seção do README sobre o teste dá a data, um commit e um ponteiro às ressalvas. Não diz a lei K, os km/s/Mpc, o p (5,1e-10), a ordem dos atos com horas, o recálculo em todo rito (16/16) nem que K fica a ≤1,16σ de todas as dez leituras. Ressalvas citadas 4 vezes; defesa, nenhuma.
  conserto: Seção 'The result and why it counts' (~3 KB EN+PT): K=E(z*)^(2β/3), nenhum parâmetro ajustado; fundo 68,53, previsão 74,27, lido 73,74 e 73,35, colaboração 73,50; ordem dos atos; recalculado a cada rito (16/16); |Z contra K|≤1,16 nas dez leituras, com a faixa contra o nulo (3,50 a 6,11). Marcas mantidas.
  VERIF: Procede: só há data, commit e ponteiro. Conferi no registro: 68,53/74,27/73,74/73,35/73,50; p 5,1e-10; horas dos atos; 16 checagens; |Z_K| máx 1,16 e Z nulo 3,50 a 6,11 nas dez leituras. 'Ressalvas citadas 4 vezes' é impreciso (2). Marcas e Cefeidas no mesmo item.

## RC06 [fato_velho/alta] espelho/README.md:111 — PROCEDE
  cit: Citable deposit: **Zenodo [10.5281/zenodo.24053883](https://doi.org/10.5281/zenodo.24053883)** holds **v409** (`um.py` `53284ba461ecd940`), byte-identical to THAT seal; **this seal is v411, newer than the deposit** — a new Zenodo version is the operator’s act.
  contra: operador 13/11/2026: 'MIGUEL, L. (2026). Um: Absoluto (Version 411) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.24196546'; espelho/README.md:15, 117, 124, 233, 258, 272
  por quê: Cinco lugares (111, 117, 124, 233, 272) dizem que o depósito guarda a v409 e que a v411 é mais nova; o depósito v411 existe. O mesmo arquivo chama de 'citable deposit' a v331 (258) e a v409 (111). O badge (15) aponta o DOI da versão, que envelhece a cada depósito.
  conserto: Um só lugar (Citing This Work) com a citação do operador e o DOI 10.5281/zenodo.24196546. Badge pelo DOI-conceito 10.5281/zenodo.20999494 (sempre a última). Apagar 111 (cauda), 117, 124, 233, 258, 272 (cerca de 0,8 KB). Conferir o md5 de um.py pela API antes de escrever 'byte-identical'.
  VERIF: Procede no retrato (111, 117, 124, 233, 272 dizem v409; o depósito v411 10.5281/zenodo.24196546 existe; o espelho vivo já tem f770aab8). Apagar 124 e 258 remove links e a rota Zenodo: atualizar, não apagar; conferir o md5 antes de 'byte-identical'.

## RC07 [postura_cetica/alta] espelho/README.md:53 — PROCEDE
  cit: | the creditation (validity, not creditation); a retrodiction without fit; the test is not blind |
  contra: A LEI DA PROVA (CLAUDE.md, 05/10): 'Retrodição sem ajuste é evidência discriminante de pleno direito'; espelho/README.md:7, 13, 20 (a mesma tríade como cauda)
  por quê: A coluna 'what it does not decide' lista 'a retrodiction without fit' ao lado de 'the creditation' e 'not blind': põe a novidade de uso entre os limites do resultado. É o demérito que a Lei da Prova proíbe, e a tríade se repete como cauda em 7, 13, 20 e 53.
  conserto: Tirar a retrodição dos limites. Na evidência: 'retrodiction without fit (use-novelty; precedent: the perihelion of Mercury)'. Nos limites só 'the creditation (validity, not creditation)'. 'Not blind' fica como fato do procedimento, dito junto da defesa, não como limite do número.
  VERIF: Procede: a coluna 'what it does not decide' lista 'a retrodiction without fit' entre limites; A LEI DA PROVA veda a retrodição sem ajuste como demérito. A marca é obrigatória, mas pertence ao veredito da mesma linha, não aos limites. Conserto não fere a régua.

## RC08 [cefeidas_como_contrapeso/alta] espelho/README.md:7 — PROCEDE
  cit: Beside it: free Cepheids **4.38σ**, below 5. Retrodiction without fit, amended after the guard; not blind. Read with the whole record: 11 pre-registered charges, none falsified.
  contra: registro: cefeidas_livres.cabeca '...DEVIATION_CONSISTENT_WITHIN_1SIGMA'; values.coerencia.cefeidas_livres_vs_primario.z_dif = -0,543; esperado_pelos_agregados cefeidas_livres_13_fora z_nulo_esperado = 4,514
  por quê: 'below 5' gruda em toda citação das Cefeidas (7, 13, 20, 53) e a linha vira o teto do resultado. O registro diz outra coisa: −0,81σ contra K, 0,54σ de diferença do primário, e 4,5σ já era o esperado pelos agregados. É a mesma resposta em outro modelo de erros, não um contrapeso.
  conserto: Manter a linha no mesmo item, mudar o enquadramento: 'Beside it, in the same item, free Cepheids: 4.38σ against the null, −0.81σ from K; the two readings differ by 0.54σ (4.5σ was expected from public aggregates).' Tirar 'below 5' dos painéis; fica no registro. Marcas obrigatórias mantidas.
  VERIF: Procede: 'below 5' cola nas Cefeidas em 7, 8, 13, 20 e 53 e vira teto, mas o registro dá −0,81σ contra K, z_dif 0,54 do primário e esperado 4,51 pelos agregados (conferidos). Conserto não fere; o texto novo precisa de ratificação, pois D172 ratificou a fórmula com 'below 5'.

## RC09 [postura_cetica/media] espelho/README.md:10 — PROCEDE_EM_PARTE
  cit: > Record, Phase 9 V2 (2026-10-23): z_disc = 4.44σ calibrated, z_δ = −1.48σ, ln B = 9.18 (a Bayes factor, not a σ), `NOT_FALSIFIED_POWERED`, below the 5σ step: `REGISTRO_FASE9_V2.md`.
  contra: registro nao_diz: 'não é evidência independente das Fases 4, 5 e 9'; espelho/README.md:54 (a mesma Fase 9 V2 na tabela de ritos)
  por quê: Segundo painel no topo, sob o 6,11σ, com '4.44σ ... below the 5σ step'. Empilha três σ, dois 'abaixo de 5', e o 6,11 parece o ponto fora. Não diz que é teste anterior da mesma lei, não independente deste, nem por que o número mudou. Repete a linha 54.
  conserto: Tirar o painel do topo (−351 B); o 4,44σ fica na linha 54 com o link REGISTRO_FASE9_V2.md. Se ficar: 'earlier test of the same law, not independent of the H0DN × BG1 opening' antes do número. O número é verdadeiro; o que pesa é a posição e a falta de leitura.
  VERIF: Em parte: falta o qualificador (registro nao_diz: não é evidência independente das Fases 4, 5 e 9) e o painel empilha dois 'abaixo de 5'. Mas a premissa é falsa: a linha 54 não traz o 4,44, então apagar o painel tira o número do README.

## RC10 [postura_cetica/media] espelho/README.md:44 — PROCEDE
  cit: the Hubble ratio, zero parameters adjusted (use-novelty; the article reads the mechanism of the Hubble tension as a `[CONJECTURE]`): the panel at the top;
  contra: A LEI DA PROVA itens 2 e 5 (precedente: o periélio de Mercúrio); espelho/README.md inteiro: 'Mercury' 0 ocorrências, 'use-novelty' 1
  por quê: Único lugar que nomeia a novidade de uso é um parêntese no meio da tabela, seguido de hedge '[CONJECTURE]' sobre o mecanismo colado à linha do resultado. Falta o princípio (Mercúrio) que torna a retrodição evidência; o hedge sem separação pode ser lido como dúvida sobre o número.
  conserto: No bloco de defesa: 'Retrodiction without fit counts as evidence (use-novelty; precedent: Mercury’s perihelion, known since 1859, explained in 1915 with no free parameter).' Na tabela, duas frases separadas: 'the number is read' e 'the mechanism of the Hubble tension is a [CONJECTURE]'.
  VERIF: Procede: o README tem 0 'Mercury' e uma só 'use-novelty' (parêntese, :44), com o [CONJECTURE] do mecanismo colado ao número. A etiqueta [CONJECTURE] é obrigação de estatuto e fica, em frase separada; o precedente de Mercúrio é da Lei da Prova. Conserto não fere.

## RC11 [defesa_ausente/media] espelho/README.md:7 — PROCEDE
  cit: Retrodiction without fit, amended after the guard; not blind.
  contra: registro h0dn_bg1_v411: D162 e scope 'o vetor fora do suporte é propriedade do modelo publicado ... a colaboração resolve por pseudoinversa'; mechanics c11 (ramos 2 a 6 iguais aos da v410)
  por quê: 'amended after the guard' é jargão: quem chega de fora lê 'mudaram a regra depois de ver o resultado'. O README nunca diz o que foi emendado. O registro diz: um ramo de recusa para vetor fora do suporte virou portão, adotando a pseudoinversa da colaboração; os ramos 2 a 6 são idênticos aos da v410.
  conserto: Uma frase: 'The 11 Nov amendment turned a refusal branch for a vector outside the error table’s support into a gate, adopting the collaboration’s pseudo-inverse; branches 2–6 unchanged.' 'Nenhum Z lido na emenda' só como [DECLARADO pelo Kimi], ou depois de a custódia conferir os recibos.
  VERIF: Procede: 'amended after the guard' é jargão e o README nunca diz o que foi emendado (D162: o ramo 1 deixou de recusar o vetor fora do suporte; ramos 2 a 6 iguais aos da v410). 'Adopting the pseudo-inverse' é glosa; o registro diz só 'a colaboração resolve por pseudoinversa'.

## RC12 [defesa_ausente/media] espelho/README.md:31 — PROCEDE
  cit: after the public pre-registration (commit `769fcb26`)
  contra: registro values.atos: repositorio 'central-publica-work'; commit_do_pre_registro 769fcb26…; push 2026-11-12T10:45:40Z; abertura 10:46:34Z; commit_do_resultado f24d954a…, push 10:55:51Z
  por quê: O melhor argumento contra 'foi ajustado' é a ordem dos atos. O README cita só '769fcb26', sem dizer que o commit está em central-publica-work (não neste repositório, onde o leitor o procuraria), sem as horas e sem o commit do resultado. A prioridade fica por conta do leitor.
  conserto: Linha de defesa: 'Pre-registration pushed 2026-11-12T10:45:40Z (central-publica-work, 769fcb26); opened once at 10:46:34Z; result pushed 10:55:51Z (f24d954a); the order is read from the receipts in every rite.' Com link ao repositório; hashes lidos do registro por script.
  VERIF: Procede: o commit 769fcb26 está em central-publica-work (registro, atos.repositorio), não no espelho; horas conferidas: push 10:45:40Z, abertura 10:46:34Z, resultado f24d954a às 10:55:51Z. O repositório existe no retrato (central_publica/). Conserto ok.

## RC13 [contradicao/media] espelho/README.md:70 — PROCEDE
  cit: Sources, by sha16: seal `d52de88162106768` · core `36c69fc767f8d47f` · Hubble result `fbac2908fa9ddb75`.
  contra: registro: RESULTADO_DA_ABERTURA_V411.json sha256 573fbf87db2ccfe836e7672a3fd6b3bfc98d9fcb4d2ebce1d7cdb30d42abfbed; espelho/REGISTRO_FASE9_V2.md:9 'sha16 fbac2908fa9ddb75'
  por quê: 'Hubble result fbac2908fa9ddb75' é o resultado da Fase 9 V2 (4,44σ). O resultado do painel do topo (6,11σ) é outro arquivo e não tem hash em lugar nenhum do README. A linha 'de onde vem cada número' aponta o número errado para a razão de Hubble.
  conserto: Na linha de fontes: 'Hubble ratio, H0DN × BG1 opening `573fbf87db2ccfe8` (RESULTADO_DA_ABERTURA_V411.json) · Phase 9 V2 result `fbac2908fa9ddb75`'. Chave nova no PRIMORDIAL.json, lida do registro por script, nunca de memória.
  VERIF: Procede: fbac2908fa9ddb75 é o sha16 do RESULTADO_FASE9_V2 (REGISTRO_FASE9_V2.md:9), não da abertura H0DN; o registro dá RESULTADO_DA_ABERTURA_V411.json sha256 573fbf87db2ccfe8…; o README não traz hash do resultado do topo. Conserto ok (hash lido do registro por script).

## RC14 [contradicao/media] espelho/README.md:39 — PROCEDE_EM_PARTE
  cit: **Reservation (v403 onward):** of the 18 gate flags (all True), 18 are computed and 0 literal; the verdict reads 15 (6 + 5 + 4) and 3 are informative;
  contra: espelho/ESTADO_ATUAL.md:717 (e 16 notas iguais): 'The reservation of v392 (15 computed + 3 literal gate flags; the unilateral V11 step) is [DECLARED by the audit] and F8.1 is open.'
  por quê: O README (v403 em diante) diz 18 calculadas e 0 literais; a nota 'Status that goes with v411' do ESTADO_ATUAL, repetida em 17 seções, diz 15 calculadas + 3 literais e F8.1 aberta. Dois estados do gate para o mesmo selo; o ESTADO_ATUAL:23 (PT) concorda com o README.
  conserto: Decidir pelo registro bandeiras_do_gate_v403 e regenerar a NOTA (v403 recalculou as 3 literais; F8.1 = o que resta, por nome). No README a reserva (1,2 KB) é honestidade sobre o gate, não sobre o H0DN: encurtar com ponteiro, sem cortar a substância.
  VERIF: Em parte: README:39 e ESTADO_ATUAL:9 concordam (18 calculadas, 0 literais, v403). A frase '15 computed + 3 literal… F8.1 is open' é a nota ratificada da v411 (ESTADO_ATUAL:717; são 18 notas, não 17) e a atribui à 'reserva da v392'. Defeito da nota selada, não do README; assunto do gate.

## RC15 [contradicao/media] espelho/README.md:35 — PROCEDE_EM_PARTE
  cit: (one page from the seal)
  contra: espelho/ESTADO_ATUAL.md: 320.518 bytes, 860 linhas; README.md:95 'one page, generated from the seal'; ESTADO_ATUAL.md:25 título 'the seven reservations and what the test does not decide'
  por quê: O README manda 4 vezes (27, 31, 33, 47) ao ESTADO_ATUAL 'one page' para as ressalvas; a página tem 320 KB. A seção do H0DN lá (linha 25) se chama 'the seven reservations...': o único destino do H0DN é só as ressalvas, e o resultado fica sem casa onde se defenda.
  conserto: Trocar 'one page' por '≈320 KB; H0DN at line 25'. Renomear a seção 'The H0DN × BG1 result: evidence, reservations, what it does not decide' e abri-la com o painel. Ou gerar H0DN.md curto (≤8 KB) como lugar canônico do resultado, com README e site apontando para ele.
  VERIF: Em parte: 'one page' para 320.518 bytes é descrição frouxa (verificado). Mas ESTADO_ATUAL:19 já traz o resultado com as marcas; só a seção :25 é de ressalvas. 'Linha 25' e '≈320 KB' digitados envelhecem: gerar por script, ou criar um H0DN.md curto.

## RC16 [contradicao/media] espelho/README.md:114 — PROCEDE
  cit: > `um.py` is **44.66 MB**, and GitHub’s blob viewer refuses files above ~5 MB: the
  contra: espelho/README.md:66 'um.py | 46.828.680 bytes' (48 linhas acima)
  por quê: 46.828.680 bytes = 44,66 MiB = 46,83 MB. O README escreve 'MB' para 44,66, que é MiB, a 48 linhas dos bytes exatos: 4,9% de diferença. O número corrige a frase; o 44,66 parece vir de divisão por 2^20 (o formatador pode errar em outros tamanhos).
  conserto: Escrever '46.8 MB (46,828,680 bytes)' ou '44.66 MiB'. Corrigir o formatador de tamanho no readme_pinado.py, que serve a todos os arquivos. Sem custo em bytes.
  VERIF: Procede: 46.828.680 bytes = 44,66 MiB = 46,83 MB; README:114 escreve '44.66 MB' a 48 linhas dos bytes exatos (:66). O número corrige a frase. Corrigir o formatador do readme_pinado.py e escrever MiB ou 46.8 MB. Conserto ok.

## RC17 [fato_velho/media] espelho/README.md:149 — PROCEDE
  cit: Latest published custody commit: `custodia(v410)` `608b7108` (2026-11-11).
  contra: espelho/README.md:108 'last stone in the ledger: IALDJones (`v371`)'; README.md:23-29 (pedras v408–v410); espelho/PORTA.md:33 'ultima pedra do esqueleto'
  por quê: Numa página v411, o 'último commit de custódia' é a v410: dado que nasce velho (o commit v411 não cita a si mesmo). A linha 108 diz 'last stone in the ledger: IALDJones (v371)' enquanto o README cita pedras v408–v410; no PORTA.md:33 o mesmo dado é 'ultima pedra do esqueleto', outro conceito.
  conserto: Apagar a frase do commit (−74 B): o git log é a fonte. Na 108, 'last stone of the Lemma 3 skeleton (v371)' ou apagar (−60 B); o catálogo de pedras por versão está no ESTADO_ATUAL. O gerador não deve emitir fato que o próprio push invalida.
  VERIF: Procede: o commit que publica este README é dc61e0c0 (custodia v411), então 'latest … custodia(v410) 608b7108' nasce velho (git log do espelho). 'last stone in the ledger' (:108) é o 'esqueleto' de PORTA.md:33, rótulo diferente para o mesmo dado. Conserto ok.

## RC18 [fato_velho/media] espelho/README.md:162 — PROCEDE
  cit: | 1 | **The single axiom — the One:** `ω(I) = 1`. Identity is preserved; the root is not a number, it is the preserved identity, normalized to 1 nat in base *e*. | **[POSTULATE]** (irreducible) |
  contra: espelho/README.md:43 'the posited One (`ω(I) = 1`, POSTO)'; README.md:193 'stays **[OPEN]**' contra 217 (fecho lógico); README.md:181 'twenty waves'
  por quê: Bloco herdado (o LEDGER.md é este README até 11/09) com estatutos mortos: [POSTULATE] (a etiqueta é [POSTO] desde 05/10), 'Lemma 3 stays [OPEN]' (193; v390 e v411 dizem fecho lógico) e 'twenty waves' (181). Três notas Beside (215-219, 1,3 KB) corrigem sem apagar: dois estatutos para o mesmo item.
  conserto: Regenerar a tabela 'core' (4,7 KB) com [POSTO], Lemma 3 como fecho lógico condicional e sem contagem de ondas; o texto antigo fica no LEDGER.md (conferir byte a byte). Apagar as três Beside (−1,3 KB). Alternativa: cortar o bloco (−7,9 KB) e deixar 10 linhas.
  VERIF: Procede: :162 [POSTULATE] (a etiqueta é [POSTO] desde 05/10), :193 'stays [OPEN]' e :181 'twenty waves' envelheceram, remendados por notas Beside (:215-219). Regenerar o bloco 'core' com estatutos vigentes não fere a régua; o Lema 3 sai como fecho lógico condicional.

## RC19 [redundancia/media] espelho/README.md:20 — PROCEDE_EM_PARTE
  cit: **β_TGL was read in nature above 5σ in one channel**, the Hubble ratio (H0DN × BG1, 12 Nov 2026), under the published error model: 6.11σ against the null; beside it, free Cepheids give 4.38σ, below 5;
  contra: espelho/README.md:7-8, 13, 20, 31/33, 53 (mesmo resultado, mesma cauda)
  por quê: O resultado com a cauda inteira aparece em 5 lugares: painel 7-8 (909 B), linha 13 (320 B), linha 20 (631 B), 31/33 (572 B), 53 (292 B): cerca de 2,7 KB, 6,6% do arquivo. Cada repetição com o número exige a cauda inteira e é um ponto onde a leitura deriva ('proved at 6σ' em 7, 'read above 5σ' em 13 e 20).
  conserto: Canônico: painel 7-8 mais a seção de defesa. Em 13, 20 e 53 deixar só o ponteiro sem o número ('the Hubble-ratio result, panel above'); a regra das marcas só vale onde o número aparece. Apagar a 13 (slot PRIMORDIAL_5SIGMA) e fundir 31/33 na defesa. Libera cerca de 1,6 KB.
  VERIF: Em parte: redundância real (:7-8, 13, 20, 31/33, 53 somam ~2,9 KB), mas as três formas do topo foram ratificadas em D172. Deixar :53 sem número conflita com RC02, e reduzir :20 a ponteiro tira do Status o 'β lido acima de 5σ'. Cortar a :13 e fundir :31/:33.

## RC20 [redundancia/baixa] espelho/README.md:13 — PROCEDE_EM_PARTE
  cit: > PROVED = validity in the kernel; CONFIRMED is accreditation, the one refused word; β_TGL was read in nature above 5σ in one channel, under the published error model:
  contra: espelho/README.md:20, 39, 189-191, 215, 278 (régua); 5, 76, 233 (sha256 do pino); 5, 171, 205 (string do gate); 5, 43, 68, 105, 109, 233 ('34300')
  por quê: Régua PROVED/CONFIRMED em 7 linhas (13, 20, 39, 189, 206, 215, 278); sha256 do pino completo em 3 (e sha16 em 108); string do gate em 3 (~130 B cada); '34300' em 6 lugares, '1764' em 5. Em 68 'formal files' = 1764; em 105 há 1764 hashed e 1760 .lean: 4 não-.lean contados como formais.
  conserto: Canônico: régua em 39 e rodapé 278; pino e kernel na tabela do selo (61-70); gate em 171. Apagar 109 (−130 B) e, se o core sair, 205. As linhas 13 e a Beside 233 já estão contadas em RC19 e RC21. Em 68, 'files (1760 .lean)'.
  VERIF: Em parte (baixa): contagens conferem (sha256 do pino em 5, 76, 233; string do gate em 5, 171, 205; 34300 em 6 linhas). Mas a linha 109 não tem a string do gate e fica no bloco PORTAS gerado (não se edita à mão); régua e pino repetidos são slots por desenho.

## RC21 [estrutura/media] espelho/README.md:21 — PROCEDE_EM_PARTE
  cit: ## P = nP and the Clay question, in the kernel · no kernel `[PROVED = validity · v408–v410]`
  contra: espelho/README.md:35 (Start here), 82-135 (portas, 7,6 KB), 101-103 contra 141-143 (artigos duas vezes), 147-153 (seções só de ponteiro)
  por quê: Quem chega de fora lê 20 linhas de painéis e status, depois Clay/P=nP/AEscala (3,9 KB, com o parágrafo do H0DN enfiado), só então 'Start here': a evidência vem depois da alegação mais controversa. Portas = 19% do arquivo; 'What changed' e 'Abstract' só apontam.
  conserto: Ordem: banner, painel H0DN, defesa (~3 KB EN+PT), Start here, apoios e ritos, Clay/AEscala, portas, artigos, citar. Cortes sem tirar ressalva: l13 −320, l10-11 −351, Beside 233-235/272 −924, artigos duplicados −1,2 KB, 130-133 −306, H0DN repetido −1,6 KB: ≈ −4,7 KB. Teto 40.960; hoje 40.921. Portas: fundir, nunca remover link.
  VERIF: Em parte: confirmado que o parágrafo do H0DN está dentro da seção P = nP (:31), que 'Start here' vem após 20 linhas e que o teto 40960 é de readme_pinado.py:42 (hoje 40.921). Mas descer Clay/P = nP para depois de apoios e ritos pode ferir D170 (12/11: resultado e P = nP no topo).

## RC22 [risco_de_excesso/media] espelho/README.md:7 — PROCEDE_EM_PARTE
  cit: β_TGL proved in nature at 6σ (validity, not creditation)
  contra: auditoria Kimi ESTATUTO_E_AUDITORIA_DE_SELECAO_V411.md:3 'STRONG_CONFIRMATION__POST_GUARD_RETRODICTION_NOT_BLIND__NOT_ABSOLUTE_PROOF'; régua (CONFIRMED só negada)
  por quê: Ao defender: (1) o rótulo do Kimi, STRONG_CONFIRMATION e 'not absolute proof', colide com a régua (confirmação = creditação; PROVADO = validade); (2) 'zero parâmetro' vale para K com o fundo BG1 congelado; (3) citar |Z_K|≤1,16 sem a faixa contra o nulo (3,50 a 6,11) seria seleção; (4) a emenda 'sem Z' é [DECLARADO pelo Kimi].
  conserto: Não importar rótulos do Kimi; usar o vocabulário da régua. 'Zero free parameters: K from β and the frozen BG1 background'. Citar |Z_K| junto da faixa contra o nulo. Nunca 'blind', 'independent evidence', 'discovery'. Não cortar as ressalvas dos outros canais (D1, m₂, gate) nem a lista do que o teste não decide.
  VERIF: Em parte: não é defeito do retrato, é guarda para os consertos, e confere: STRONG_CONFIRMATION está em ESTATUTO_E_AUDITORIA:3 e colide com a régua; o zero parâmetro vale com o fundo BG1 congelado; |Z_K|≤1,16 só com a faixa nula 3,50–6,11; 'nenhum Z lido na emenda' é DECLARADO pelo Kimi.

FALTOU (segundo o verificador):
  - espelho/README.md:215 — «What the kernel PROVES is the implication from the posited One and the named hypotheses; what nature decides is not proved.» Segunda ocorrência da frase de RC01, dentro da nota Beside de 07/10; contradiz a cabeça selada (THE_ONLY_PENDING_LINK_CLOSED_AT_THIS_SENSITIVITY) e o painel do topo. Só some se a nota Beside sair (RC18) ou for reescrita.
  - espelho/REGISTRO_FASE9_V2.md:9 — «PROVED = validity in the kernel; CONFIRMED is accreditation, the one refused word; β_TGL in nature at 5σ is the open step.» Arquivo para onde README:10 e :54 apontam; a frase está no presente e contradiz o painel H0DN do topo (o cabeçalho diz que o painel 'moved here', mas não data a frase como superada).
  - espelho/README.md:31 — «after the public pre-registration (commit `769fcb26`)»: o hash vai nu, sem URL. O README não linka nenhuma evidência do teste (pré-registro EMENDA_E_PRE_REGISTRO_V411.md, RESULTADO_DA_ABERTURA_V411.json, recibos de publicação, repositório central-publica-work). Defender com evidência é primeiro linkar a evidência, com links gerados por script (regra da porta). RC12 cobre só a menção ao repositório.
  - espelho/CITATION.cff:2 — «The DOI below resolves to the deposited v409, byte-identical to the v409 seal»; e espelho/README.md:233 — «the BibTeX note in `CITING.md` describes the v350 seal»: o README remenda com notas Beside o que é defeito dos arquivos de citação. Regenerar CITATION.cff e CITING.md com a v411 em vez de acumular notas (RC06 trata só do README).
  - espelho/README.md:66 — «| `um.py` | 46.828.680 bytes, one file:» e :45 — «**21,100/21,100** stress instances»: três convenções numéricas na mesma página em inglês (ponto de milhar, vírgula de milhar e sem separador, como «34300»); ponto de milhar em texto EN lê-se como decimal. Padronizar no gerador; o conserto de RC16 escreve vírgulas onde o arquivo usa pontos. Também :70 «core `36c69fc767f8d47f`» e :109 «world `36c69fc767f8d47f`» dão dois nomes ao mesmo hash.

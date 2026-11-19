# Crítica do rascunho v2 — parecerista (24 pontos)

RESUMO: Nenhum número dos oito candidatos está errado: todos conferem com as chaves do registro selado h0dn_bg1_v411 e com o pré-registro (arredondamento e sinal certos), e o conferidor dá os oito LIMPOS sob a regra proposta. O que um parecerista hostil derruba são cinco frases da SECAO_DO_TESTE_EN: «as its authors publish it» (o desenho tira os 13); «gives them» e a conta de calculadora (que dá 5,76σ e −0,90σ, não 6,11 e −0,61, e pede o ± 0,30 do fundo, ausente); «the data fell in the branch…» (só o primário; as Cefeidas livres caíram no ramo 6); «one rule was amended» (eram duas cláusulas); e o push 54 s antes da abertura, sem dizer o que ele prova. Medido: o gatilho da F67 não casa o vocabulário novo («from ratio 1»), e o primário sozinho passa LIMPO. Regra: o X não traz o caminho das sete ressalvas; o termo de 13/11 aparece como palavra do selo. Faltam, e todas defendem o resultado: as linhas de estresse (|Z contra K| ≤ 1,16 nas dez leituras), o p unilateral, a definição do σ e o apontador da prova de novidade de uso. As reescritas foram medidas pelo conferidor: LIMPAS.

## P01 [EXCEDE/alta] SECAO_DO_TESTE_EN
  trecho: Six pre-registered branches, FALSIFIED among them; the data fell in the branch that reads the 5σ.
  fonte: values.primario.ramo = 4; values.cefeidas_livres.ramo = 6 e .cabeca; EMENDA_E_PRE_REGISTRO_V411.md:102, :115; values.esperado_pelos_agregados[0].prob_z_nulo_ge_5_dado_o_publicado
  por quê: A 1ª metade confere (seis ramos; o 2 é FALSIFIED). Mas só o primário caiu no ramo 4: as Cefeidas livres caíram no 6, e o bloco dá o desfecho do primário sem elas e sem as marcas. E o pré-registro diz que os agregados deixavam prever o ramo 4: «FALSIFIED among them» sugere risco que a abertura não corria.
  sugestão: Six pre-registered branches, FALSIFIED among them. The primary, under the published error model, fell in branch 4, which reads the 5σ; the free-Cepheid side line (free Cepheids: 4.38σ, the law within 1σ) fell in branch 6. Branch 4 was foreseeable from the public aggregates (reservation 2); a law with no parameter cannot be moved to meet them. A retrodiction, not blind.

## P02 [EXCEDE/alta] SECAO_DO_TESTE_EN
  trecho: The two cover numbers are public, and with them any reader can redo the sum on a calculator; no number is new: what is new is that the law, with no parameter, gives them.
  fonte: EMENDA_E_PRE_REGISTRO_V411.md:85 («5,76 contra o nulo e −0,90 contra K»), :48 (68,531 ± 0,301); ressalvas_secao8[1]; nao_diz[2]
  por quê: «No number is new» confere (ressalva 2). O resto não: a calculadora, com os dois agregados, dá 5,76σ e −0,90σ, não 6,11 e −0,61; e o ± 0,30 do fundo, sem o qual a conta não se refaz, não está em candidato nenhum. A lei não «dá» os dois números: leva o do fundo a 74,27, a menos de 1σ do local.
  sugestão: Public: 68.53 ± 0.30 (background), 73.50 ± 0.81 (local). A calculator gives 5.76σ from ratio 1 and −0.90σ from the law; the pre-registered design, 6.11σ and −0.61σ under the published error model (free Cepheids: 4.38σ, −0.81σ; retrodiction, not blind). No number is new: one law, with no parameter, takes the first to within 1σ of the second.

## P03 [REGRA/alta] CONFERIDOR (gatilho da F67)
  trecho: 6.11σ from ratio 1 (ΛCDM) and −0.61σ from the law
  fonte: tools/custodia_g1/h0dn.py:107 (_GATILHO); controle medido: C:/Users/rotol/AppData/Local/Temp/claude/b4ca26c934d2167f/f50b1d05-8292-4283-87ca-6534734053b5/scratchpad/critico_hostil/controle_gatilho.md (C1 a C5)
  por quê: [REAL, medido] O gatilho da F67 não casa o vocabulário novo («from ratio 1», «da razão 1», «link … closed», «branch that reads the 5σ»): o primário SOZINHO, sem Cefeidas nem marcas, sai LIMPO (C1 a C4); só o vocabulário antigo dispara (C5). O LIMPO de X_TEXTO, SECAO e ESTATUTO_TOPO não mede a F67.
  sugestão: Antes de instalar a regra do termo, estender _GATILHO (G1 e cadeia) a «from ratio 1», «da razão 1», ao Z arredondado do primário lido do registro, a «pending link … closed» / «elo … fechado» e a «branch that reads the 5σ»; e pôr os blocos C1 a C4 como controles negativos do conferidor (têm de REPROVAR).

## P04 [FRAGIL/alta] SECAO_DO_TESTE_EN
  trecho: On 11 Nov one rule was amended: branch 1 used to refuse a vector outside the support of the published error model, which the collaboration solves by pseudo-inverse; by the old rule the outcome would have been branch 1, inconclusive.
  fonte: EMENDA_E_PRE_REGISTRO_V411.md:20, :34, :36; values.a_emenda_as_claras.a.so_covariancia_aberta; erratas E44
  por quê: O que diz confere; o que cala é o ataque. O ramo (1) da v410 tinha DUAS cláusulas (covariância física não fechada pelas fontes OU vetor fora do suporte) e o desfecho antigo era o ramo 1 «pelas duas cláusulas». Falta ainda a melhor defesa do pré-registro: a emenda não toca peso, desvio nem limiar.
  sugestão: By the v410 rule branch 1 returned inconclusive while the physical covariance was not closed by the sources, or when the vector lay outside the support; on 11 Nov both clauses gave way to gate 1. The component no longer refused has zero weight in the collaboration’s weights; no weight, deviation or threshold was touched.

## P05 [EXCEDE/alta] SECAO_DO_TESTE_EN
  trecho: Local side: the H0 Distance Network (arXiv:2510.23823), as its authors publish it; background: BG1 (Planck compressed and DESI DR2, no supernovae).
  fonte: EMENDA_E_PRE_REGISTRO_V411.md:50 («com os 13 calibradores extras fora: 242 linhas»), :62; decisoes.D159; upstream/README.md:2
  por quê: arXiv e BG1 conferem. «As its authors publish it» não: o desenho testado tira os 13 calibradores extras (242 de 255 linhas). A seção que explica como se testou não cita os 13 nem uma vez; quem lê só ela atribui os 6,11σ à rede publicada, cujo número é 73,50 e não 73,74.
  sugestão: Local side: the H0 Distance Network (arXiv:2510.23823): its published data, covariance and solver weights, with its 13 extra supernova calibrators left out (242 of 255 rows, pre-registered); background: BG1 (Planck compressed and DESI DR2, no supernovae; 68.53 ± 0.30).

## P06 [FRAGIL/alta] PAINEL_EN / PAINEL_PT
  trecho: that is **6.11σ** from ratio 1 (ΛCDM) and **−0.61σ** from the law, under the error model published by the collaboration itself: β_TGL proved in nature at 6σ.
  fonte: limites[1]; o_que_o_teste_nao_decide[1]; values.primario.z_null, .z_tgl, .p_unilateral; cabeca_do_teste
  por quê: Números e cabeça conferem. É onde o parecerista bate primeiro: os 6,11σ medem a tensão de Hubble (o registro o diz), que qualquer lei de desvio parecido passaria; próprio da lei K é o tamanho, os −0,61σ. A cabeça é do operador e fica; falta a oração que diz qual dos dois números é da lei.
  sugestão: …the data sit **−0.61σ** from the law (the size is what is the law’s own), while ratio 1 (ΛCDM) stands **6.11σ** away (one-sided p = 5.1 × 10⁻¹⁰), under the error model published by the collaboration itself: β_TGL proved in nature at 6σ. PT: «o dado fica a −0,61σ da lei (o tamanho é o que é próprio dela), e a razão 1 (ΛCDM) fica a 6,11σ…»

## P07 [REGRA/alta] X_TEXTO_EN / X_TEXTO_PT
  trecho: the pre-registered design reads 73.74. Test H0DN × BG1, opened once (12 Nov 2026): 6.11σ from ratio 1 (ΛCDM) and −0.61σ from the law, under the published error model
  fonte: tools/custodia_g1/h0dn.py:237 (D195: «nenhuma SUPERFÍCIE mostra o primário sem o caminho para as sete ressalvas»); values.lei_em_km_s_Mpc.publicado_pela_colaboracao
  por quê: Números e marcas conferem. Mas o X é superfície própria e mostra o primário sem o caminho das sete ressalvas (D195). E dá só o 73,74 do desenho, que não é número publicado: sem o 73,50 ± 0,81 da colaboração ao lado, o leitor não sabe de quem é o dado e o parecerista lê escolha do número melhor.
  sugestão: …to 74.27 for the local one; the H0 Distance Network publishes 73.50 ± 0.81 and the pre-registered design (13 calibrators out) reads 73.74. […] Any reader can redo it. The seven reservations and what the test does not decide: `ESTADO_ATUAL.md`. PT: «…publica 73,50 ± 0,81 e o desenho pré-registrado (13 calibradores fora) lê 73,74 … As sete ressalvas…»

## P08 [EXCEDE/alta] RITOS_LINHA_H0DN
  trecho: a retrodiction without fit, declared not blind; a self-evident discovery in public data, lacking academic accreditation. Ledger word (outcome): `NOT_FALSIFIED`
  fonte: cabeca_do_teste (sem o termo; com POST_GUARD_AMENDMENT_V411 e PROVED_IS_VALIDITY_NOT_CREDITATION); ressalvas_secao8[1]; espelho/README.md:49-51 («sealed verdict», «verdict strings read from the core»)
  por quê: Números e 3ª coluna conferem. Mas a coluna é «sealed verdict … read from the core» e a célula abre com «sealed head:»: o termo de 13/11 não está na cabeça selada, e a paráfrase larga POST_GUARD_AMENDMENT e PROVED_IS_VALIDITY_NOT_CREDITATION. Atribui ao selo uma palavra que ele não tem.
  sugestão: sealed head, in prose: **β_TGL proved in nature at 6σ**, in the language of academic physics, zero free parameters, under the published error model, post-guard amendment, retrodiction not blind: 6.11σ […] −0.81σ. Status (the operator’s term, 13 Nov 2026): a self-evident discovery in public data, lacking academic accreditation. Outcome word of the registry: `NOT_FALSIFIED`

## P09 [FALTA/alta] SECAO_DO_TESTE_EN (falta)
  trecho: What the test does not decide (five items) and the seven reservations written before the opening: `ESTADO_ATUAL.md`.
  fonte: values.estresse.i_tau_por_linha, .ii_ancora_unica, .iii_vies_por_hospedeira; EMENDA_E_PRE_REGISTRO_V411.md:125 («publicadas junto»), :139
  por quê: O pré-registro manda as linhas de estresse saírem junto do resultado; nenhum candidato traz uma. É a 1ª pergunta de um físico, e a resposta defende: nas dez leituras |Z contra K| ≤ 1,16; a razão 1 fica de 3,50σ (só N4258, Cefeidas livres) a 6,11σ; com ruído por linha, 6,09σ; viés comum de 0,18 mag para forjar 5σ.
  sugestão: In the ten readings computed (two models; primary, per-row noise, each single anchor) the data stay within 1.2σ of the law, and the distance from ratio 1 runs from 3.50σ (N4258 alone, free Cepheids) to 6.11σ (the primary, under the published error model). A Cepheid bias common to all hosts would have to reach 0.18 mag to fake a 5σ.

## P10 [FALTA/alta] PAINEL_EN / SECAO_DO_TESTE_EN (falta)
  trecho: A retrodiction with nothing fitted to the data (the standard by which Mercury’s perihelion counted for general relativity), declared not blind.
  fonte: cabeca_do_teste (USE_NOVEL); EMENDA_E_PRE_REGISTRO_V411.md:49 («o valor congelado da Fase 9»), :153; mechanics c10; lei.form
  por quê: «Nothing fitted» é afirmado, não mostrado. O parecerista pergunta de onde saem o expoente 2β/3 e o z*, e desde quando, já que os agregados eram públicos antes do teste. Pela Lei da Prova (item 4) a novidade de uso prova-se do acervo, com data e trecho, nunca por quem escreve; nenhum candidato aponta para essa prova.
  sugestão: Acrescentar uma linha, com porta gerada por script: “The law is not new to this test: its value (log10 K = 0.034952) is the one frozen in Phase 9 and is recomputed from β at every run (check c10); where and when it was derived: <trecho datado do acervo>.”

## P11 [SUSTENTADO/media] SECAO_DO_TESTE_EN
  trecho: pinned by hash and pushed in public at 10:45:40 UTC on 12 Nov (`central-publica-work`, commit `769fcb26`); the test was opened once at 10:46:34 and the result pushed at 10:55:51.
  fonte: values.atos.push_do_pre_registro_utc, .inicio_da_abertura_utc, .push_do_resultado_utc, .commit_do_pre_registro, .repositorio; opened_once; mechanics c3
  por quê: Horas, commit, repositório e «once» conferem, lidos dos recibos. O ataque vem do próprio texto: 54 s entre o push público e a abertura; ninguém de fora leu antes. O commit prova a ORDEM dos bytes, não revisão prévia. Dito isso, com a regra da casa (pré-registra-se o teste, não a ignorância do dado), não pega.
  sugestão: …the result pushed at 10:55:51. The commit fixes the order of the acts (nothing could be touched after the number was seen); the pre-registration is of the test, not of ignorance of the data: the aggregates were public, and what they let foresee was written beforehand.

## P12 [REGRA/media] ESTATUTO_TOPO
  trecho: The one link that was pending, β_TGL in nature at 5σ, is closed at this sensitivity by the result above.
  fonte: cabeca_do_teste (…THE_ONLY_PENDING_LINK_CLOSED_AT_THIS_SENSITIVITY__UNDER_THE_PUBLISHED_MODEL…); p2_ao_lado_da_v387.rotulo (…IN_ONE_CHANNEL…) e .nota
  por quê: Sustentado pela cabeça selada, mas cortado um token antes de UNDER_THE_PUBLISHED_MODEL e sem o «in one channel» do rótulo ratificado do P2; a mesma página traz duas tensões de cerca de 3σ contra β noutros canais. O alcance (um canal, modelo publicado) é fato do registro, não ceticismo.
  sugestão: The one link that was pending, β_TGL in nature at 5σ, is closed at this sensitivity, in one channel and under the published error model, by the result above (a retrodiction, declared not blind; free Cepheids beside it). PT: «…está fechado a esta sensibilidade, num canal e sob o modelo de erros publicado, pelo resultado acima…»

## P13 [FRAGIL/media] PAINEL_EN / PAINEL_PT
  trecho: Beside it, with free Cepheids: **4.38σ** from ratio 1 and −0.81σ from the law; the law holds in both lines.
  fonte: values.cefeidas_livres.cabeca, .D, .ramo; values.esperado_pelos_agregados[1]; values.coerencia.cefeidas_livres_vs_primario.z_dif; EMENDA_E_PRE_REGISTRO_V411.md:51
  por quê: Números certos. «Holds» resume um ramo cuja cabeça selada é «not discriminated … consistent within 1σ», e BELOW_5SIGMA está no veredito de máquina: o parecerista dirá que a vitrine o calou. A defesa por evidência existe e é melhor: linha de menor poder (D 5,19), 4,5 esperado antes de abrir, z_dif −0,54.
  sugestão: Beside it, as a side line and not the verdict, with free Cepheids (a design with less power): **4.38σ** from ratio 1, where 4.5 was expected before the opening, and −0.81σ from the law; the data sit within 1σ of the law in both lines.

## P14 [REGRA/media] PAINEL_EN / PAINEL_PT
  trecho: **The result (seal v411): a self-evident discovery in public data, lacking academic accreditation.**
  fonte: OPERADOR_13nov_o_termo_…_verbatim.txt; nao_diz[2]; ressalvas_secao8[1]; work/cadeia_de_selo/v411/guarda_frases_v411.py:7, :47-48 (F65; D172/D173); conferidor: «hoje reprovaria: F65,F67»
  por quê: O termo é do operador, de 13/11, posterior ao selo. «(seal v411):» seguido dele lê-se como palavra do selo, e o selo diz «não descobre um número novo»; a F65 embutida no um.py da v411 recusa «discovery» dita do número do teste. Atribuir e datar, até a v412 selar o termo, tira a contradição da mão do leitor.
  sugestão: **The result (seal v411). Status, in the operator’s term of 13 Nov 2026: a self-evident discovery in public data, lacking academic accreditation.** PT: «**O resultado (selo v411). Estatuto, no termo do operador de 13/11/2026: descoberta autoevidente em dados públicos, carente de creditação acadêmica.**»

## P15 [SUSTENTADO/media] PAINEL_EN / PAINEL_PT
  trecho: under the error model published by the collaboration itself
  fonte: values.primario.modelo (published_baseline) e .rotulo; EMENDA_E_PRE_REGISTRO_V411.md:47, :48, :53; limites[2], limites[3]
  por quê: Vale para o lado local: rede e covariância publicadas, sem ruído acrescentado. Mas o desvio do Z leva também o ± 0,301 do fundo BG1 e a independência local–fundo, que não são da colaboração (hipótese nomeada). O parecerista pergunta «qual colaboração publicou esse erro?»; a seção deve responder.
  sugestão: Na seção: “The deviation combines the collaboration’s published local error model with the frozen background (68.53 ± 0.30), taken as independent: a named hypothesis, said beforehand.”

## P16 [FALTA/media] PAINEL_EN / SECAO_DO_TESTE_EN (falta)
  trecho: The code, the weights (those of the collaboration’s own solution) and the 5σ threshold were pinned by hash
  fonte: values.primario.p_unilateral, .D; values.cefeidas_livres.D; EMENDA_E_PRE_REGISTRO_V411.md:25, :50, :51, :73
  por quê: Nenhum candidato define o σ nem dá o p. Um físico quer: a estatística (t = log10 H0 local − log10 H0 fundo; Z = t/desvio), que o limiar de 5σ é unilateral, o p unilateral 5,1 × 10⁻¹⁰, a faixa de 95 % para K e o poder de desenho (95,6 %, D 6,71; Cefeidas livres 57,6 %, D 5,19). Está tudo nas fontes.
  sugestão: σ here is Z = t/s, t = log10 H0(local) − log10 H0(background), s its standard deviation under the published error model; threshold 5σ, one-sided; agreement band 95% (|Z| ≤ 1.96). Primary: one-sided p = 5.1 × 10⁻¹⁰, design power 95.6% (D = 6.71); free Cepheids 57.6% (D = 5.19), 4.5σ expected, 4.38σ observed.

## P17 [FRAGIL/media] PAINEL_EN / PAINEL_PT
  trecho: From one number, β = α√e, with no fitted parameter, the law K = E(z*)^(2β/3) takes the background Hubble constant (68.53 km/s/Mpc) to **74.27** for the local one
  fonte: lei.parametros_do_fundo_de; values.z_star, .Omega_m, .Omega_r, .E_zstar; values.lei_em_km_s_Mpc.H0_fundo, .previsao_de_K_para_o_local; EMENDA_E_PRE_REGISTRO_V411.md:48
  por quê: 68,53 e 74,27 conferem, e «no fitted parameter» também. Mas a lei não sai «de um só número»: E(z*) pede z*, Ω_m e Ω_r do fundo congelado. Não são ajustados ao dado local; basta dizê-lo, senão o parecerista conta os insumos. Falta o ± 0,30 do fundo, sem o qual o leitor não refaz a conta.
  sugestão: From one constant of the theory, β = α√e, with no fitted parameter (z* and the densities are those of the frozen background), the law K = E(z*)^(2β/3) takes the background Hubble constant (68.53 ± 0.30 km/s/Mpc) to **74.27** for the local one

## P18 [REDACAO/media] termo EN (proposta): PAINEL_EN, SECAO_DO_TESTE_EN, RITOS_LINHA_H0DN, X_TEXTO_EN
  trecho: **Self-evident, in public data.**
  fonte: OPERADOR_13nov_o_termo_…_verbatim.txt (só o PT fixado); conferir_texto_vitrine.py:44 (EN = proposta da gerência)
  por quê: Em inglês «self-evident» é «o que dispensa prova»: o parecerista responde que um resultado com modelo de erros, hipótese nomeada e sete ressalvas não é isso. A forma EN é do operador; qualquer que ele fixe, a seção deve defini-la na 1ª frase. E a página usa creditation, accreditation e crediting para a mesma coisa.
  sugestão: **Self-evident, in public data.** Self-evident here means that the evidence is the public data themselves and any reader can redo the sum; it does not mean that nothing is assumed: the seven reservations say what is.

## P19 [FRAGIL/baixa] SECAO_DO_TESTE_EN
  trecho: In ΛCDM the Hubble constant measured nearby equals the one inferred from the early universe: ratio 1.
  fonte: EMENDA_E_PRE_REGISTRO_V411.md:48 («Planck comprimido mais DESI DR2, sem supernovas»); DESENHO_RATIFICADO_H0DN_11nov.md:21
  por quê: O fundo BG1 não é só «early universe»: leva o BAO do DESI DR2, que é universo tardio, como a frase seguinte do mesmo bloco diz. Detalhe, mas é a imprecisão que um cosmólogo marca na primeira leitura e usa para duvidar do resto.
  sugestão: In ΛCDM the Hubble constant measured nearby equals the one inferred from the background expansion (CMB and BAO): ratio 1.

## P20 [SUSTENTADO/baixa] PAINEL_EN / PAINEL_PT / X_TEXTO_EN / X_TEXTO_PT
  trecho: the H0 Distance Network publishes 73.50 ± 0.81 for its complete network, and the pre-registered design (its 13 extra calibrators left out) reads **73.74**
  fonte: values.lei_em_km_s_Mpc (73,4988; 0,8088; 73,7380; 68,5311; 74,2745); values.primario (6,1058; −0,6052); values.cefeidas_livres (4,3796; −0,8124); EMENDA_E_PRE_REGISTRO_V411.md:32, :50; upstream/h0_constrainer/README.md:44
  por quê: Todos os números do painel e do X conferem com as chaves, com arredondamento e sinal certos: nenhum erro de fato numérico nos oito candidatos. Reparos: «complete network» é nome da casa (a colaboração chama a mesma análise de «baseline», 255 linhas) e falta o 73,35 lido com as Cefeidas livres.
  sugestão: the H0 Distance Network publishes 73.50 ± 0.81 for its baseline network (255 rows), and the pre-registered design (its 13 extra calibrators left out) reads **73.74** (73.35 with free Cepheids).

## P21 [SUSTENTADO/baixa] SECAO_DO_TESTE_EN
  trecho: Every run of `um.py` recomputes the result from those bytes (registry `h0dn_bg1_v411`, 16 checks).
  fonte: diz[0]; mechanics.n_checks = 16 (c1, c3, c6); values.K; lei.form; values.a_emenda_as_claras.c; EMENDA_E_PRE_REGISTRO_V411.md:25, :36, :48; upstream/README.md:2
  por quê: Conferem também, palavra por palavra: «K = E(z*)^(2β/3) = 1.0838»; «BG1 (Planck compressed and DESI DR2, no supernovae)»; «arXiv:2510.23823»; «the weights (those of the collaboration’s own solution)» (diferença máxima 9,6e-15 e 6,8e-15); «Branches 2 to 6 are those of v410»; cinco itens; sete ressalvas; 11 cobranças.
  sugestão: Manter. Precisão opcional: “the weights (those of the collaboration’s own solution, reproduced to 1e-14)”.

## P22 [SUSTENTADO/baixa] PAINEL_EN / PAINEL_PT
  trecho: (the standard by which Mercury’s perihelion counted for general relativity)
  fonte: cabeca_do_teste (USE_NOVEL); handoff/MARCADORES_v411.md:7 («KNOWN: o precedente do periélio de Mercúrio»); não é chave numérica do registro
  por quê: Precedente [KNOWN] usado como critério (novidade de uso), sem afirmar previsão anterior à medida: dentro da régua. O parecerista ataca o alcance da analogia (lá a anomalia era indisputada e o acerto, fino), não a lógica; a resposta é o apontador da prova de uso (P10), não mudar a frase.
  sugestão: Manter. Se couber, nomear o critério: “(use-novelty: the standard by which Mercury’s perihelion counted for general relativity)”.

## P23 [REDACAO/baixa] RITOS_LINHA_H0DN
  trecho: Ledger word (outcome): `NOT_FALSIFIED`
  fonte: outcome (registro h0dn_bg1_v411); selado/ledger_das_cobrancas.json → the_ledger_of_charges_v383.ledger (11 itens: R1, R2, R3, R4, R6, F1, F2, F3a, F3b, F3c, F4)
  por quê: O valor confere e a 3ª coluna repete as cinco chaves de o_que_o_teste_nao_decide. Mas o H0DN × BG1 não é uma das 11 cobranças do livro: «Ledger word» faz o leitor procurá-lo lá, ao lado da frase «11 pre-registered charges, none falsified».
  sugestão: Outcome word of the registry: `NOT_FALSIFIED`

## P24 [SUSTENTADO/baixa] APOIOS_FECHO / ESTATUTO_TOPO
  trecho: The tensions measured against β stay below the 5σ kill rule: D1 3.01σ (charge R6, inconclusive) and neutrino m₂ 2.95σ
  fonte: selado/ledger_das_cobrancas.json: R6 number_read 3,0125, outcome INCONCLUSIVE, in_rule false; F4 z_nufit_global 2,9529 e kill_rule; counts.FALSIFIED = 0 (11 cobranças)
  por quê: Confere com o livro selado, como o «0 of 11 charges falsified» do ESTATUTO_TOPO. Reparo: a «kill rule» de 5σ é a do neutrino; a R6 (D1) é inconclusiva por controle e está ao lado, fora da regra. «What nature answered … is the result at the top» só aponta: não mostra o primário.
  sugestão: The tensions measured against β stay below 5σ: D1 3.01σ (charge R6, inconclusive, beside the rule) and neutrino m₂ 2.95σ, below its 5σ kill rule (the ladder 1.64σ (2023) → 2.95σ (2025-12)).

EXTRA:
A. AS 18 FRASES PEDIDAS, UMA A UMA (fonte: o registro selado h0dn_bg1_v411; EMENDA = EMENDA_E_PRE_REGISTRO_V411.md)
1. «the H0 Distance Network publishes 73.50 ± 0.81 for its complete network»: SUSTENTADO (values.lei_em_km_s_Mpc.publicado_pela_colaboracao = 73,4988 e .desvio_publicado = 0,8088; EMENDA:32; upstream/h0_constrainer/README.md:44). «Complete network» é nome da casa; a colaboração diz «baseline».
2. «its 13 extra calibrators left out»: SUSTENTADO (EMENDA:50, :62; decisoes.D159; DESENHO_RATIFICADO_H0DN_11nov.md:23).
3. «reads 73.74»: SUSTENTADO (lido_primario = 73,7380).
4. «under the error model published by the collaboration itself»: SUSTENTADO no lado local (values.primario.modelo = published_baseline; EMENDA:47); o desvio leva também o ± 0,301 do fundo e a independência nomeada (P15).
5. «pinned by hash and pushed in public at 10:45:40 UTC on 12 Nov (central-publica-work, commit 769fcb26)»: SUSTENTADO (values.atos; mechanics c3). Foram 54,5 s antes da abertura (P11).
6. «opened once at 10:46:34 and the result pushed at 10:55:51»: SUSTENTADO (values.atos; opened_once = true).
7. «the weights (those of the collaboration’s own solution)»: SUSTENTADO (EMENDA:25, :36).
8. «Every run of um.py recomputes the result from those bytes (registry h0dn_bg1_v411, 16 checks)»: SUSTENTADO (diz[0]; mechanics.n_checks = 16; c6).
9. «branch 1 used to refuse a vector outside the support … Branches 2 to 6 are those of v410»: SUSTENTADO no que diz (scope; values.a_emenda_as_claras.c); FRAGIL no que cala: eram duas cláusulas (EMENDA:20, :34) (P04).
10. «Six pre-registered branches, FALSIFIED among them; the data fell in the branch that reads the 5σ»: 1ª metade SUSTENTADO (EMENDA:104 a :111); 2ª metade EXCEDE, só o primário (P01).
11. «BG1 (Planck compressed and DESI DR2, no supernovae)»: SUSTENTADO (EMENDA:48; DESENHO_RATIFICADO_H0DN_11nov.md:21).
12. «arXiv:2510.23823»: SUSTENTADO (upstream/README.md:2, bibcode 2025arXiv251023823H).
13. «K = E(z*)^(2β/3) = 1.0838»: SUSTENTADO (values.K = 1,0838072; lei.form).
14. «the law holds in both lines»: FRAGIL (P13).
15. «with them any reader can redo the sum on a calculator»: a conta existe (EMENDA:85), mas dá 5,76 e −0,90: EXCEDE como está escrito (P02).
16. «no number is new: what is new is that the law, with no parameter, gives them»: 1ª metade SUSTENTADO (ressalvas_secao8[1]; nao_diz[2]); «gives them» EXCEDE (P02).
17. «the standard by which Mercury’s perihelion counted for general relativity»: SUSTENTADO como precedente [KNOWN]; não é número do registro (P22).
18. «The one link that was pending … is closed at this sensitivity»: SUSTENTADO pela cabeça; REGRA: cortado antes de UNDER_THE_PUBLISHED_MODEL e sem «in one channel» (P12).
Nenhuma das 18 é ERRO_DE_FATO numérico.

B. AS TRÊS FRASES QUE O PARECERISTA HOSTIL ATACA PRIMEIRO, E A REESCRITA (candidatas do crítico, não ratificadas; medidas pelo conferidor: LIMPO sob a regra proposta; a postura fica, a cabeça do operador fica)
B1. PAINEL: «that is **6.11σ** from ratio 1 (ΛCDM) and **−0.61σ** from the law, under the error model published by the collaboration itself: β_TGL proved in nature at 6σ.» Ataque: os 6,11σ são a tensão de Hubble nesta combinação de dados; da lei é o tamanho. Reescrita EN: «In the test H0DN × BG1, pre-registered and opened once on 2026-11-12, the data sit **−0.61σ** from the law (the size is what is the law’s own), while ratio 1 (ΛCDM) stands **6.11σ** away (one-sided p = 5.1 × 10⁻¹⁰), under the error model published by the collaboration itself: β_TGL proved in nature at 6σ. Beside it, as a side line and not the verdict, with free Cepheids (a design with less power, reading 73.35): **4.38σ** from ratio 1, where 4.5 was expected before the opening, and −0.81σ from the law; the data sit within 1σ of the law in both lines.» PT: «No teste H0DN × BG1, pré-registrado e aberto uma vez em 12/11/2026, o dado fica a **−0,61σ** da lei (o tamanho é o que é próprio dela), e a razão 1 (ΛCDM) fica a **6,11σ** (p unilateral 5,1 × 10⁻¹⁰), sob o modelo de erros publicado pela própria colaboração: β_TGL provado na natureza a 6σ. Ao lado, como linha ao lado e não veredito, com as Cefeidas livres (desenho de menor poder, que lê 73,35): **4,38σ** da razão 1, onde se esperava 4,5 antes da abertura, e −0,81σ da lei; o dado fica a menos de 1σ da lei nas duas linhas.»
B2. SECAO: «The two cover numbers are public, and with them any reader can redo the sum on a calculator; no number is new: what is new is that the law, with no parameter, gives them.» Ataque: a calculadora dá 5,76 e −0,90; sem o ± do fundo dá 6,14 [conta feita aqui] e parece reproduzir o 6,11 por acaso; a lei não dá os dois números. Reescrita: «**Self-evident, in public data.** Self-evident here means that the evidence is the public data themselves and any reader can redo the sum; it does not mean that nothing is assumed: the seven reservations say what is. The two numbers are public (68.53 ± 0.30 background, 73.50 ± 0.81 local): with them alone a calculator gives 5.76σ from ratio 1 and −0.90σ from the law; the pre-registered design, with the collaboration’s own weights and its 13 extra calibrators left out, reads 6.11σ and −0.61σ under the published error model (free Cepheids beside it: 4.38σ and −0.81σ; a retrodiction, declared not blind). No number is new, and the rite finds none (reservation 2): what is new is that one law, with no parameter, takes the first number to within 1σ of the second.» Nota: 5,76 e −0,90 vêm do pré-registro, seção 5, embutido no um.py; não são chave de values. Se o README só aceitar chave do registro, usar o esperado de desenho de values.esperado_pelos_agregados[0], 5,83 e −0,88, sem a palavra «calculator».
B3. SECAO: «On 11 Nov one rule was amended: branch 1 used to refuse a vector outside the support of the published error model, which the collaboration solves by pseudo-inverse; by the old rule the outcome would have been branch 1, inconclusive.», com o push público 54 s antes da abertura. Ataque: mudou-se a regra depois de o dado a reprovar, calou-se a 2ª cláusula, e o «público» durou menos de um minuto. Reescrita: «**The amendment, in the open.** By the v410 rule, branch 1 returned inconclusive while the physical covariance was not closed by the sources, or when the vector lay outside the support of the published error model (which the collaboration solves by pseudo-inverse). On 11 Nov both clauses were replaced by gate 1: reproduce the collaboration’s published number and the fingerprint of the vector. By the old rule the outcome would have been branch 1, inconclusive, on both clauses. The amendment decides whether the test runs, not what it reads: the component it stops refusing has zero weight in the collaboration’s weights, and no weight, deviation or threshold was touched. Priced as extra noise on the 111 rows it touches (a size estimated from the vector itself, after the opening), it moves the primary from 6.11σ to 6.09σ from ratio 1, under the published error model (free Cepheids beside it: 4.38σ; a retrodiction). Branches 2 to 6 are those of v410. That, and the public aggregates in view on both sides, is why the test is declared not blind.» E, no bloco dos atos: «The weights are those of the collaboration’s own solution: the estimator was frozen on 6 Nov, and the primary design (the 13 extra calibrators out) was ratified on 11 Nov with the power table in view (reservation 6), before any Z was computed from the vector. Code, weights and the 5σ threshold were pinned by hash in a public commit at 10:45:40 UTC on 12 Nov (`central-publica-work`, commit `769fcb26`); the test was opened once at 10:46:34 and the result pushed at 10:55:51. The commit fixes the order of the acts (nothing could be touched after the number was seen); the pre-registration is of the test, not of ignorance of the data: the aggregates were public, and what they let foresee was written beforehand. Every run of `um.py` recomputes the result from those bytes (registry `h0dn_bg1_v411`, 16 checks).» Cuidado: «before any Z was computed from the vector» (EMENDA:33) só fica se a oração dos agregados públicos ficar junto; sozinha, fere a regra de não afirmar que nenhum Z era conhecido.

C. O QUE UM PARECERISTA SENTIRIA FALTA (tudo já nas fontes de fato; nada pede teste novo)
- o p unilateral 5,1 × 10⁻¹⁰ (values.primario.p_unilateral) e a definição do σ: Z = t/desvio, t = log10 H0 local − log10 H0 fundo, limiar unilateral, faixa de 95 % para K (EMENDA:25, :73);
- o ± do fundo: 68,531 ± 0,301 (EMENDA:48);
- o poder de desenho: D 6,71 (95,6 %) no primário e 5,19 (57,6 %) nas Cefeidas livres (EMENDA:50, :51);
- o esperado antes e o observado: primário 5,83 e 6,11; Cefeidas livres 4,51 (23 % de passar de 5) e 4,38 (values.esperado_pelos_agregados);
- a faixa das linhas de estresse (values.estresse). Contra a razão 1, modelo publicado: 6,11; 6,09 (ruído por linha, tamanho estimado depois de abrir); 5,59 (só MW); 5,54 (só LMC); 3,89 (só N4258). Com Cefeidas livres: 4,38; 4,37; 3,69; 3,82; 3,50. Contra K, nas dez: de −0,43 a −1,16. Envelope de viés por hospedeira no publicado: B = 0,02 mag, de 5,56 a 6,66; B = 0,05 mag, de 4,73 a 7,48. Viés comum para forjar sozinho um 5σ: 0,1816 mag. S1, S2 e S4 só têm esperado [DECLARADO pelo Kimi]: 4,77; 4,81; 3,81;
- a coerência entre as linhas: primário contra a rede completa, z_dif 1,49; Cefeidas livres contra o primário, −0,54 (values.coerencia);
- a leitura como medida do expoente da lei: t/log10 K = 0,910 ± 0,149 no primário e 0,844 ± 0,192 nas Cefeidas livres [DERIVED aqui das chaves t, z_tgl e log10K; não é chave do registro e não vai à vitrine sem chave nova]. É o número que responde ao ataque da especificidade;
- a prova da novidade de uso: onde e quando a lei K (o expoente 2β/3 e o nó z*) foi escrita, por trecho datado do acervo.

D. MEDIDAS E ARQUIVOS (só rascunho em pasta temporária; nada escrito sob C:/IALD)
- conferidor sobre CANDIDATOS_v2.md: 8 de 8 LIMPO sob a regra proposta, código 0; sob a regra instalada hoje ele mesmo imprime que PAINEL_EN, PAINEL_PT, RITOS_LINHA_H0DN e os dois X reprovariam (F65, F67);
- o buraco do gatilho (P03): C:/Users/rotol/AppData/Local/Temp/claude/b4ca26c934d2167f/f50b1d05-8292-4283-87ca-6534734053b5/scratchpad/critico_hostil/controle_gatilho.md (C1 a C4 LIMPO, C5 VIOLA);
- as reescritas medidas, EN e PT (painel, seção, ritos, X, estatuto): C:/Users/rotol/AppData/Local/Temp/claude/b4ca26c934d2167f/f50b1d05-8292-4283-87ca-6534734053b5/scratchpad/critico_hostil/propostas_final.md (20 blocos LIMPO; onde o conferidor imprime «gatilho F67: 0», o LIMPO não mede a F67);
- os 24 pontos em arquivo: C:/Users/rotol/AppData/Local/Temp/claude/b4ca26c934d2167f/f50b1d05-8292-4283-87ca-6534734053b5/scratchpad/critico_hostil/saida_final.json; este extra: C:/Users/rotol/AppData/Local/Temp/claude/b4ca26c934d2167f/f50b1d05-8292-4283-87ca-6534734053b5/scratchpad/critico_hostil/extra_final.md.
- Não rodei session_memory.py, custodiar.py, um.py nem git de escrita; não depositei na fila nem registrei no mapa de rotas (a sessão registra).

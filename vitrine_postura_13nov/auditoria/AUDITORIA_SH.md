# SH — 22 achados; verificador: sim

RESUMO: O site esconde o resultado e ainda o desmente. Na primeira dobra não há 6,11σ: o fecho do h2 do hero diz que o fator decisivo segue aberto a ≥ 5σ, e o HTML estático diz que a validação empírica externa segue aberta. O resultado só vive no JSON-LD (invisível) e num ledger recolhido de 47 KB. A porta de máquina (estado.json e estado.txt) dá como leitura corrente a Fase 9 V2, 4,44σ, degrau não alcançado; o cartão de Hubble das predições segue Inconclusive (v391); o index.md se contradiz (item 6 da cadeia contra a linha 26). Falta a defesa com evidência: nada de novidade de uso nem do periélio de Mercúrio, nada sobre o que a emenda mudou e não mudou, e as Cefeidas fecham a frase com abaixo de 5 sem o dado do próprio registro (0,54σ do primário, 4,51 esperado, lei a −0,81σ). Falta também o quadro em km/s/Mpc (68,53; 74,27; 73,50; 73,74). EN e PT dizem o mesmo; o atraso é simétrico. Zenodo v409 ainda em ao menos nove lugares. Nada disto exige mexer na régua.

## SH01 [contradicao/alta] site/index.html:120 — PROCEDE
  cit: What nature decides is not proved: the decisive factor still open is β<sub>TGL</sub> itself at ≥ 5σ.
  contra: selado/h0dn_bg1_v411_registro.json, cabeca_do_teste: '...THE_ONLY_PENDING_LINK_CLOSED_AT_THIS_SENSITIVITY...'; site/index.html:935 (JSON-LD): 'beta_TGL was read in nature above 5 sigma in one channel'; espelho/README.md:7
  por quê: O fecho do h2 do hero (i18n.js:33 EN, :273 PT, e o HTML) diz que o fator decisivo segue aberto a 5σ. É a primeira frase de estatuto que o visitante lê, e nega o resultado que o operador fixou como a cabeça do teste (o único elo pendente, fechado nesta sensibilidade).
  conserto: Trocar o fecho (HTML, i18n.js:33 e :273): «β_TGL foi lido na natureza a 6,11σ contra o nulo (razão de Hubble, H0DN × BG1, sob o modelo de erros publicado) e −0,61σ da lei K; ao lado, Cefeidas livres 4,38σ; retrodição sem ajuste, não cego; validade, não creditação.» Tirar «segue aberto».
  VERIF: Citação exata (index.html:120; PT em i18n.js:273). Contradiz a cabeça fixada em 09/11 (o único elo pendente, fechado nesta sensibilidade) e o JSON-LD da mesma página. O conserto traz Cefeidas, modelo publicado, retrodição, não cego e validade.

## SH02 [fato_velho/alta] site/estado.txt:8 — PROCEDE
  cit: current reading (Unique Word Test, Phase 9 V2): z_disc = 4.44 (calibrated; one-sided p 4.4e-06), below the 5-sigma step, not reached (4.44 < 5);
  contra: site/estado.json:35-46 (leitura_corrente, 'degrau_alcancado': false); espelho/README.md:7 (H0DN × BG1 6.11σ); selado/h0dn_bg1_v411_registro.json values.primario.z_null = 6.1057575347088955
  por quê: O cartão de estado, que o index.md anuncia como «leitura corrente com a linha dos 5σ», traz como leitura corrente a Fase 9 V2 e diz que o degrau de 5σ não foi alcançado. O H0DN × BG1 não existe nele; todo resumo feito por máquina sai com 4,44σ.
  conserto: Regerar por script: leitura_corrente = H0DN × BG1 (primário z_nulo 6,11, z_K −0,61, p unilateral 5,1e-10, ramo 4) com as Cefeidas livres (4,38; −0,81; ramo 6) no mesmo objeto e as quatro marcas; Fase 9 V2 para historico; zenodo para v411 (SH17).
  VERIF: Citação exata (estado.txt:8; estado.json:35-46 com degrau_alcancado false). O cartão de máquina dá a Fase 9 V2 como leitura corrente e omite o H0DN × BG1, que o espelho já traz (README:7). O conserto é correto: item único com primário e Cefeidas, Fase 9 vira histórico.

## SH03 [contradicao/alta] site/index.md:37 — PROCEDE
  cit: 6. **O elo pendente, dito:** `β_TGL` na natureza a 5σ. Enquanto não houver, **não se credita**
  contra: site/index.md:26 ('β_TGL was read in nature above 5σ in one channel'); site/index.md:12 ('o fator decisivo aberto é β_TGL na natureza a 5σ.'); selado: cabeca_do_teste
  por quê: Dentro do mesmo arquivo, a cadeia diz que o elo ainda não existe e liga a creditação à sua existência, e a linha 26 diz que foi lido a 6,11σ. Além de contradizer, mistura os planos: a creditação é ato de quem observa de fora, não função de o 5σ aparecer.
  conserto: Reescrever o item 6 e a linha 12: «O elo pendente foi lido: 6,11σ na razão de Hubble (H0DN × BG1), sob o modelo de erros publicado; validade, não creditação. Creditar é ato de quem observa de fora.» Manter «NOT_FALSIFIED nunca é CONFIRMED».
  VERIF: Citação exata (index.md:37). Item 6 e linha 12 dizem o elo ainda aberto; a linha 26 diz lido a 6,11σ. E atam a creditação ao aparecimento do 5σ, que o operador separou. Mas o conserto traz 6,11σ sem Cefeidas, sem retrodição e sem não cego: fere a régua. | CONSERTO FERE A RÉGUA -> Item 6 e linha 12 passam a levar o item inteiro: β_TGL foi lido na natureza acima de 5σ num canal, a razão de Hubble (H0DN × BG1, 12/11/2026), sob o modelo de erros publicado: 6,11σ contra o nulo e −0,61σ da lei K; ao lado, as Cefeidas livres dão 4,38σ; retrodição sem ajuste, não cego; validade, não creditação. Creditar é de quem observa de fora.

## SH04 [postura_cetica/alta] site/index.html:86 — PROCEDE
  cit: Tested through <strong>15 auditable computational protocols</strong> against public datasets (LIGO/Virgo, JWST, Planck, Pantheon+) and sealed internal checks; external empirical validation remains open.
  contra: site/i18n.js:21 (hero.sub EN, sem essa frase); site/index.html:935 (resultado só no JSON-LD) e :256 (resultado só dentro de um details fechado de 47 KB); selado: opened_once = true
  por quê: A primeira dobra não traz o resultado: nem selo de 6,11σ, nem cartão. O HTML estático, visto por quem tem idioma de navegador fora de en/pt, ainda diz que a validação empírica externa segue aberta. O resultado só vive no JSON-LD (invisível) e num ledger recolhido.
  conserto: Pôr no hero, acima do h2, um bloco do resultado: a linha de SH01, o plano em km/s/Mpc (SH12) e o link para ESTADO_ATUAL. Apagar «external empirical validation remains open» do HTML estático (hoje diverge do i18n.js:21). Selo de 6,11σ ao lado de 3 / 12 / +103k.
  VERIF: Citação exata (index.html:86, no hero.sub estático; o i18n.js:21 EN já não a traz). A primeira dobra não tem resultado; o 6,11σ só está no ledger recolhido (:256) e no JSON-LD. Conserto fere em parte: o 'selo de 6,11σ' solto entre 3/12/+103k é primário sem Cefeidas nem marcas. | CONSERTO FERE A RÉGUA -> Bloco do hero com o item completo (primário, Cefeidas ao lado, as quatro marcas) e link ao ESTADO_ATUAL; nenhum número do primário isolado entre as estatísticas; hero.sub estático regerado do i18n.

## SH05 [fato_velho/alta] site/index.html:609 — PROCEDE
  cit: Inconclusive (systematics)
  contra: selado: values.primario (ramo 4, NOT_FALSIFIED, z_nulo 6,11) e verdict TGL_H0DN_BG1_V411__OPENED_ONCE_AFTER_PUBLIC_PREREGISTRATION__...; site/index.md:23 repete o mesmo congelado
  por quê: O cartão «Hubble Constant» da seção de predições está rotulado Inconclusive, «Seal v391», com «veredito congelado INCONCLUSIVE_SYSTEMATICS até as fontes dos leitores por sha256»: é o estado anterior à abertura. É o único cartão de Hubble do site e fica dentro de um details recolhido.
  conserto: Reescrever pred.st.inconclusive e pred.s2 (i18n.js:104/119 EN, :343/358 PT) para o H0DN × BG1: rótulo «Lido a 6,11σ», 74,27 previsto contra 73,74 lido (primário) e 73,35 (Cefeidas livres, ao lado); marcas obrigatórias. Fase 9 V1/V2 vira linha histórica. Abrir o details por padrão.
  VERIF: Citação exata (index.html:609; pred.st.inconclusive e pred.s2 em i18n 104/119 e 343/358). O cartão fixa Inconclusiva e selo v391; o registro dá ramo 4 e Cefeidas no ramo 6. Conserto ok se o cartão inteiro leva as Cefeidas e as quatro marcas, sem rótulo numérico solto.

## SH06 [defesa_ausente/alta] site/index.html:935 — PROCEDE
  cit: It is a retrodiction without fit, with an amendment made after the guard, and the test is not blind.
  contra: CLAUDE.md, A LEI DA PROVA (itens 1 e 2: periélio de Mercúrio, novidade de uso); handoff/MARCADORES_v411.md, PARAGRAFO_H0DN: 'KNOWN: o precedente do periélio de Mercúrio, retrodição sem ajuste conta como evidência'; zero ocorrências de Mercury/Mercúrio em todos os arquivos do site
  por quê: A palavra «retrodição» aparece só como confissão, junto de «não cego». A outra metade, que a retrodição sem ajuste é evidência de pleno direito (novidade de uso; precedente do periélio de Mercúrio), não está em lugar nenhum do site. 'Use-novelty' aparece uma vez, num parêntese de tabela (index.md:23).
  conserto: Ao lado de «retrodição sem ajuste», uma frase: «Retrodição sem ajuste é evidência de pleno direito: o que conta é nenhum parâmetro ajustado ao dado (novidade de uso), como no periélio de Mercúrio, anomalia conhecida e explicada sem parâmetro livre.» Sem números novos; manter «não cego».
  VERIF: Citação exata (JSON-LD, :935). Zero ocorrências de Mercúrio ou periélio em todo o site, incluindo secoes/; 'use-novelty' só em index.md:23. A LEI DA PROVA e o parágrafo ratificado (KNOWN: Mercúrio) pedem a defesa. Conserto não fere se mantiver 'não cego' e não criar número.

## SH07 [defesa_ausente/alta] site/index.html:256 — PROCEDE_EM_PARTE
  cit: with an amendment made after the guard
  contra: selado: values.a_emenda_as_claras (b: 24 folhas, 2 mudam; c: ramos 2 a 6 iguais aos da v410), c6_max_dif.z_null = 0.0; ESTATUTO_E_AUDITORIA_DE_SELECAO_V411.md §4 (pesos e pseudoinversa anteriores ao dado; sem ajuste de centros ou variância)
  por quê: A emenda só aparece como admissão, sem dizer o que mudou: o ramo de recusa. Pesos, desvios e limiar são de antes do vetor e a emenda os preservou; código e pré-registro foram publicados antes da abertura, e o rito recalcula o resultado dos bytes. Sem isso, «emenda posterior à guarda» soa como ajuste do número.
  conserto: Acrescentar no mesmo item: «A emenda trocou a recusa pelo registro da projeção; não mudou peso, desvio nem limiar, anteriores ao vetor; os ramos 2 a 6 são os da v410; o resultado é recalculado a cada rito dos bytes embutidos, diferença zero.» Conferir contra a D162; manter a marca.
  VERIF: A emenda aparece só como confissão, e isso procede. Mas o conserto afirma 'não mudou peso, desvio nem limiar, anteriores ao vetor', que não está no registro (é do Kimi, DECLARADO) e tensiona a ressalva 6; e cala que pela função da v410 o desfecho era o ramo 1. | CONSERTO FERE A RÉGUA -> Só o que o registro diz: a emenda tirou o vetor fora do suporte do ramo de recusa (pela função da v410 o desfecho seria o ramo 1, inconclusivo por sistemática); o literal da v411 só difere do da v410 pela marca e os ramos 2 a 6 são os da v410; o vetor fora do suporte é propriedade do modelo publicado e do vetor publicado, que a colaboração resolve por pseudoinversa; o resultado é recalculado a cada rito, diferença zero; emenda posterior à guarda, não cego.

## SH08 [cefeidas_como_contrapeso/alta] site/index.html:935 — PROCEDE
  cit: beside it, free Cepheids give 4.38 sigma, below 5.
  contra: selado: values.coerencia.cefeidas_livres_vs_primario.z_dif = -0.543; values.esperado_pelos_agregados[1] (z_nulo esperado 4.514, observado 4.380); linha_ao_lado_cefeidas_livres.z_tgl = -0.812; site/index.md:26 repete 'below 5 (P2)'
  por quê: O «abaixo de 5» fecha a frase como contrapeso, em todo lugar onde aparece, sem o dado que o desfaz: as duas linhas diferem por 0,54σ entre si, as Cefeidas caíram onde os agregados públicos previam (4,51 esperado), e o tamanho da lei K segue a −0,81σ. É a mesma estimativa com menos poder, não uma refutação.
  conserto: Manter a linha e as marcas, que ficam, e trocar o fecho: «ao lado, no mesmo item (linha ao lado, não é veredito), as Cefeidas livres leem 4,38σ (ramo 6), a 0,54σ do primário, onde os agregados previam 4,51; a lei K segue a −0,81σ.» Nunca «abaixo de 5» sozinho.
  VERIF: Citação exata (:935; igual em index.md:26 e no ledger). O 'abaixo de 5' fecha a frase como contrapeso, contra a ordem de 13/11. Os números do conserto conferem: z_dif −0,543, esperado 4,514, z_K −0,812. Mantém marcas e 'não é veredito'.

## SH09 [fato_velho/media] site/index.html:256 — PROCEDE
  cit: the test will be opened only with the discriminating predictive power CERTIFIED, blind, under the physical covariance; today that certificate does not exist
  contra: site/index.html:256, na mesma linha, a entrada v411: 'the test is not blind'; i18n.js:33 (art.c.cl.arc410 e arc411, EN) e :273 (PT)
  por quê: A entrada da v410 do ledger recolhido, texto selado e histórico, diz que o teste só abriria certificado e às cegas, e a entrada v411 logo depois diz que abriu, não cego. Falta a nota ao lado: sem ela o visitante lê duas regras opostas e não sabe qual vale.
  conserto: Não reescrever a v410. Acrescentar, no padrão de art.c.cl.nota0710, um «Ao lado (13/11/2026)» depois da arc410: «superada na v411: o teste foi aberto uma vez, depois do pré-registro público, com a emenda de 11/11; ver a entrada seguinte.» EN e PT.
  VERIF: Citação exata (index.html:256). O ledger selado da v410 condiciona a abertura a certificado cego; a v411 abre sem ele; o site não traz a errata E44, que o registro já assina. Conserto não fere; melhor colar a E44, que diz que a condição foi substituída e que o teste não é cego.

## SH10 [fato_velho/media] site/index.html:265 — PROCEDE
  cit: physical measurement beyond order-of-magnitude consistency
  contra: selado: values.primario.z_null 6.11, z_tgl -0.61; site/index.html:935 ('read in nature above 5 sigma')
  por quê: O cartão «Open externally» lista como aberta a «medida física além de consistência de ordem de grandeza». Com 6,11σ contra o nulo e −0,61σ da lei sem parâmetro, isso é falso e dá ao cético a frase pronta. Fica no capítulo de artigos, visível.
  conserto: Reescrever co.l2 (i18n.js:33 EN, :273 PT): «Aberto externamente: replicação por terceiros · covariância física conjunta · independência entre local e fundo · réplicas mais profundas do piso (DES Y3/HSC/Euclid) · testes de neutrinos, relógios e NMC-Shapiro (armados) · a creditação.»
  VERIF: Citação exata (index.html:265, visível fora do details; co.l2 em i18n 33/273). Listar 'medida física além de ordem de grandeza' como aberta contradiz o 6,11σ lido. O conserto apaga também 'revisão independente' e 'mixing unitário forte', que seguem abertos.

## SH11 [contradicao/media] site/index.md:23 — PROCEDE_EM_PARTE
  cit: **current: the Unique Word Test** (V2): z_disc = 4.44 (calibrated; one-sided p 4.4e-6), below the 5σ step, not reached (4.44 < 5)
  contra: site/index.md:26 ('β_TGL was read in nature above 5σ in one channel, the Hubble ratio (H0DN × BG1...'); site/index.md:23 mesmo: 'Phase 9’s frozen verdict reads `INCONCLUSIVE_SYSTEMATICS`'
  por quê: A mesma tabela fala da razão de Hubble em dois estados: abaixo de 5σ, «não alcançado», e logo abaixo, acima de 5σ. São duas leituras de H₀ (leitores como declarados; rede H0DN no modelo publicado) e o texto não diz. Ainda carrega o veredito congelado da Fase 9 como vigente.
  conserto: Uma sequência só: «a lei K lida em sequência: Fase 9 V1/V2 (leitores como declarados) 4,28 → 4,44σ, z_δ −1,42 → −1,48; H0DN × BG1 (modelo publicado) 6,11σ, z_K −0,61. Dado abaixo da lei nas três, a menos de 1,5σ; não independentes.» Tirar o congelado.
  VERIF: Não é contradição lógica (leitores como declarados na Fase 9 contra rede H0DN no modelo publicado), mas 'current' e o veredito congelado ficaram velhos sem explicação. O conserto põe 6,11σ e −0,61 na sequência sem Cefeidas nem marcas: fere a régua. | CONSERTO FERE A RÉGUA -> Sequência das três leituras da mesma lei (Fase 9 V1 e V2; H0DN × BG1) seguida do item completo: sob o modelo de erros publicado, 6,11σ contra o nulo e −0,61σ da lei K; ao lado, as Cefeidas livres 4,38σ; retrodição sem ajuste, não cego; validade, não creditação; as leituras não são independentes.

## SH12 [defesa_ausente/media] site/index.md:23 — PROCEDE
  cit: local H₀ predicted 74.27 against the readers 72.88 ± 0.91 km/s/Mpc as declared
  contra: selado: values.lei_em_km_s_Mpc (H0_fundo 68.53; previsao 74.27; lido_primario 73.74; lido_cefeidas_livres 73.35; publicado_pela_colaboracao 73.50)
  por quê: Falta a imagem que um não especialista entende: fundo ΛCDM 68,53, lei sem parâmetro 74,27, colaboração 73,50, dado lido 73,74 (primário) e 73,35 (Cefeidas). O site traz só o 72,88 de outros leitores, sem o 73,50 publicado nem o 73,74 lido, e esconde que a lei cai ao lado do valor publicado.
  conserto: Um quadro de uma linha por superfície: «ΛCDM (fundo) 68,53 · lei K, zero parâmetro, 74,27 · publicado 73,50 · lido 73,74 (primário, sob o modelo publicado) e 73,35 (Cefeidas livres, ao lado) km/s/Mpc». Só números do registro; trocar o 72,88 no cartão e no index.md.
  VERIF: Citação exata. Nenhum de 73,50, 73,74, 73,35 ou 68,53 aparece em index.html, index.md ou i18n.js; 74,27 só no cartão velho e em index.md:23. Os números do conserto conferem. Acrescentar ao lado (o 72,88 é da Fase 9 selada) e manter o quadro dentro do item com as marcas.

## SH13 [postura_cetica/media] site/index.html:935 — PROCEDE_EM_PARTE
  cit: the earlier test of the same law stayed below the step and is not independent of this one
  contra: site/index.md:26 ('...and the tensions measured against β are also below 5σ (D1 3.01σ, charge R6 inconclusive; neutrino m₂ 2.95σ, rising)'); selado: o_que_o_teste_nao_decide[4] (não é evidência independente das Fases 4, 5 e 9)
  por quê: Depois do resultado vêm, no mesmo fôlego, o teste anterior «abaixo do degrau», as Cefeidas «abaixo de 5», as outras tensões «abaixo de 5σ» e «rising». O teste anterior é a mesma lei, lida antes com os leitores como declarados e dados que se sobrepõem: antecedente, não contrapeso. A não independência já está dita.
  conserto: Separar em dois blocos: o resultado com a evidência, e «o que segue aberto» em lista própria (D1, nêutrino, creditação, independência). Reenquadrar o teste anterior: «a mesma lei, lida antes com os leitores como declarados, saiu do mesmo lado (z_δ −1,42 e −1,48); não é independente.»
  VERIF: O empilhamento de 'abaixo de 5' pesa, mas 'não independente' e o degrau do teste anterior (regra do 4,44) são obrigações da régua, e o 'rising' do neutrino é negativo honesto que fica. Separar o resultado de 'o que segue aberto' vale; conserto não fere se mantiver 'não independente'.

## SH14 [defesa_ausente/media] site/index.md:18 — PROCEDE_EM_PARTE
  cit: the experimental step reads only the V11 void-floor feed, unilateral (the shallow ΛCDM also passes it)
  contra: selado: does_not_gate_core = True e 'o gate nao se move'; CLAUDE.md régua item 7 ('nenhum rito de natureza move o gate'); site/index.md:8 (gate NATURE_TEST_COMPLETED...MORE_SENSITIVE_DATA_COULD_REVISE)
  por quê: A reserva sobre as bandeiras do gate vem antes do resultado e só diz que o degrau experimental lê o piso dos vazios. Falta a frase que impede a leitura errada: o gate não se move por nenhum rito de natureza, por regra, então o 6,11σ não o mover é disciplina, não fraqueza do resultado.
  conserto: Mover a reserva para depois do resultado, encurtada, e acrescentar: «Nenhum rito de natureza move o gate, por regra da casa; o resultado da razão de Hubble é lido à parte, com as suas marcas, e não passa pelo gate.» Manter a reserva v403 como registro.
  VERIF: Procede que a reserva do gate antecede o resultado e que o index.md não diz que o H0DN não move o gate (só o ledger diz). Mas 'nenhum rito de natureza move o gate' colide com index.md:18, onde o degrau experimental lê o rito V11. Dizer só o que o registro diz.

## SH15 [postura_cetica/media] site/index.html:9 — PROCEDE
  cit: Gravidade Quântica Provada em Três Apoios — TGL (ainda não creditada; o kernel roda na sua máquina)
  contra: site/index.html:27 (og:description) termina em 'o que a natureza decide não se prova — os falsificadores estão publicados.'; i18n.js e JSON-LD:935 já trazem o resultado
  por quê: O og:title e o og:description são o que o mundo vê ao compartilhar o link. Abrem com «ainda não creditada» e fecham com «o que a natureza decide não se prova», sem o 6,11σ. A vitrine mais vista é a mais cética. O <title> também omite o resultado.
  conserto: og:title: «β_TGL lido a 6,11σ na razão de Hubble (H0DN × BG1, sob o modelo de erros publicado) · TGL». og:description: uma frase com 6,11σ, −0,61σ da lei K, Cefeidas livres 4,38σ ao lado, retrodição sem ajuste, não cego, validade, não creditação. Tirar «não se prova».
  VERIF: Citação exata (og:title, index.html:9). O <title>, o og:title e o og:description estão sem resultado e fecham em 'não se prova'. Mas o conserto põe 6,11σ no og:title sem Cefeidas, retrodição e não cego: primário solto, fere a régua. | CONSERTO FERE A RÉGUA -> og:title sem número isolado (ex.: '... TGL (β_TGL lido na natureza num canal; ainda não creditada)') e og:description com o item completo: 6,11σ, −0,61σ da lei K, Cefeidas livres 4,38σ ao lado, sob o modelo de erros publicado, retrodição sem ajuste, não cego, validade, não creditação; tirar 'não se prova'.

## SH16 [redundancia/media] site/index.html:52 — PROCEDE
  cit: what nature decides is not proved (NOT_FALSIFIED ≠ CONFIRMED)
  contra: site/index.html:7, :27, :120, :218 (video-um-rule, sob os filmes) repetem o mesmo estatuto; site/index.html:935, :973 e :998 repetem o mesmo parágrafo do resultado de ~700 caracteres no JSON-LD
  por quê: O mesmo aviso («provada em três apoios, ainda não confirmada, o que a natureza decide não se prova») sai cinco vezes antes de o resultado aparecer. E no JSON-LD o parágrafo do resultado é copiado três vezes, palavra por palavra. Muito aviso e nenhum dado na parte que se lê.
  conserto: Uma versão completa do estatuto (hero) e as demais por referência curta. No JSON-LD, abstract completo uma vez e description curta nos outros dois. Tirar o bloco do status de baixo do filme (:218). Reler «o que a natureza decide não se prova» à luz da cabeça de 09/11.
  VERIF: Citação exata (index.html:52). Contagem confere: o estatuto em :7, :27, :52, :120 e :218, e um parágrafo de 765 caracteres idêntico em :935, :973 e :998. Conserto não fere; o 'não se prova' tem de ser revisto junto com o SH01.

## SH17 [fato_velho/media] site/estado.json:56 — PROCEDE
  cit: "versao_depositada": "v409",
  contra: site/estado.txt:12 ('cite: Zenodo v409 (deposited 2026-11-08)'); site/index.html:53, :260, :276, :298, :861, :880, :903-906; site/index.md:63; DOI novo do operador: 10.5281/zenodo.24196546 (v411)
  por quê: O operador depositou a v411 (10.5281/zenodo.24196546). O site cita 24053883 (v409) como o DOI do artigo em ao menos nove lugares e declara 'v409 deposited; repository head at v411', com igual_ao_selo false, quando o depósito agora contém o resultado.
  conserto: Trocar por 10.5281/zenodo.24196546 com a citação «MIGUEL, L. (2026). Um: Absoluto (Version 411) [Dataset]. Zenodo.», em estado.json/txt, index.md, index.html (visível e JSON-LD); igual_ao_selo true. Data lida do Zenodo por script, sem digitar. DOI de conceito 20999494 fica.
  VERIF: Citação exata (a linha é 57, não 56). v409 em estado.json/txt, index.md:63 e index.html:53, 260, 276, 298, 861, 880, 903-906. O DOI 24196546 é o do pedido do operador. Conserto não fere; igual_ao_selo deve sair de script (sha do depositado contra o selo), não digitado.

## SH18 [estrutura/media] site/linhas-de-pesquisa.html:278 — PROCEDE_EM_PARTE
  cit: LINE 01 · THE DECISIVE TEST
  contra: site/linhas-de-pesquisa.html:298 ('The mature physical consequence of TGL is not a large cosmological deviation'); selado: lei_em_km_s_Mpc (K = 1,0838; 68,53 para 74,27); handoff/MARCADORES_v411.md ('O teste decisivo')
  por quê: «O teste decisivo» é aqui o desafio de derivar α sem entrada medida, enquanto a v411 chama de teste decisivo o H0DN × BG1: mesmo nome, dois testes. A página não tem linha para a razão de Hubble, e a linha 2 diz que a consequência madura da TGL não é um grande desvio cosmológico, quando K = 1,0838 move o H₀ de 68,53 a 74,27.
  conserto: Renomear a linha 1 («O desafio de α»). Abrir uma linha nova, no topo: «A razão de Hubble, H0DN × BG1», com o resultado, as marcas e a condição de falsificação copiada do pré-registro, não digitada. Reescrever a frase da linha 2: a lei K desloca o H₀ local por 1,0838.
  VERIF: 'O teste decisivo' é homônimo (a linha 1 é o desafio de α; a v411 usa o nome para o H0DN) e a página não tem a palavra Hubble: procede. Mas a frase da linha 2, 'não é um grande desvio cosmológico', fala do dephasing e não contradiz K = 1,0838 de modo direto.

## SH19 [fato_velho/baixa] site/linhas-de-pesquisa.html:315 — PROCEDE
  cit: The decisive test needs the raw bin-by-bin matter profile + covariance (author request stage).
  contra: site/index.md:23 (piso dos vazios: limite inferior de 5σ 0.0588 acima de β = 0.01203) e index.html:256 (V11 NOT_FALSIFIED_POWERED); linhas-de-pesquisa.html:356 ('um.py (v143 — 630 teoremas · 99 pedras)'), :367 (BBN a 0,0σ); CLAUDE.md, errata de 28/09 (evidence_audit)
  por quê: A página de linhas está parada em estados antigos: piso dos vazios «à espera do perfil bruto» (o rito V11 já rodou), link «um.py (v143 — 630 teoremas)», e a convergência da BBN a 0,0σ como evidência, que o core reclassificou. O cético acha aqui o que desmente o resto.
  conserto: Regerar a página a partir do selo v411 por script: piso dos vazios com NOT_FALSIFIED_POWERED, unilateral; rótulo do um.py com a versão e a escada lidas (12308/12308); BBN sob a reclassificação do core. Fora do escopo: reescrever a linha 4 (massa da GA) sem a ordem do operador.
  VERIF: Citação exata (:315). Conferem também :356 'um.py (v143 — 630 teoremas · 99 pedras)' e :367 'BBN centers on α√e at 0.0σ' como evidência, já reclassificada pelo core. O piso já tem rito V11 (index.md:23). Conserto não fere. O ponto da BBN é o mais grave, não baixo.

## SH20 [risco_de_excesso/media] site/index.html:597 — PROCEDE
  cit: 8 independent paths → 1 constant — no parameter fitting
  contra: site/index.html:462 ('it still wins the empirical χ² by >600× over the nearest rival'); site/index.html:616 (pred.s9: 'reclassified by the core from REAL to NOT CONSTRUCTED AS CONCEIVED (evidence_audit)')
  por quê: A seção de convergência ainda promete «8 caminhos independentes» e «vence o χ² por >600×», que o próprio core reclassificou. Ao defender o H0DN × BG1 com evidência, o cético ataca o elo mais fraco da página; o argumento antigo, retirado, gruda no novo e o enfraquece.
  conserto: Rebaixar conv.sub e fact.at.note para história («convergência abdutiva, reclassificada pelo core; ver o teste H0DN × BG1») ou pôr a nota da reclassificação junto. O 6,11σ não precisa da convergência: o vínculo que a teoria sustenta hoje é a lei K sem parâmetro livre.
  VERIF: Citação exata (index.html:597; o >600× está em :462 como &gt;600×). O cartão pred.s9 da própria página diz que a convergência foi reclassificada pelo core, e a seção ainda promete '8 caminhos independentes'. Conserto não fere.

## SH21 [risco_de_excesso/media] C:/IALD/Central de Patentes/work/h0dn_bg1_v410_09nov/kimi/ordem05/ESTATUTO_E_AUDITORIA_DE_SELECAO_V411.md:3 — PROCEDE
  cit: **Estatuto proposto:** `STRONG_CONFIRMATION__POST_GUARD_RETRODICTION_NOT_BLIND__NOT_ABSOLUTE_PROOF__GATE_UNMOVED`
  contra: regra do operador de 12-13/11 ('CONFIRMED/CONFIRMADA é a única palavra recusada'); mesmo arquivo, linhas 27 e 86 ('A linha Cefeida livre não discrimina'); selado: linha_ao_lado_cefeidas_livres.rotulo = 'LINHA AO LADO, NAO E VEREDITO'
  por quê: Ao consertar a vitrine, a auditoria do Kimi serve de argumento (retrodição não invalida; seleção sem ajuste ao número), mas não de redação: «STRONG_CONFIRMATION» e «evidência confirmatória» usam a palavra recusada, e as seções 2, 6 e 7 tratam as Cefeidas como robustez pendente, o contrário do que o operador pediu.
  conserto: Usar do Kimi só a cronologia (§3) e a lista «por que não é seleção de resultado» (§4), como evidência. Para o rótulo, a cabeça fixada em 09/11 (PROVED_IN_NATURE_AT_6SIGMA) e as fórmulas ratificadas. Nada de «confirmatória», «discrimina não», «robustez pendente».
  VERIF: Citação exata (linha 3; ver também 27 e 86). 'STRONG_CONFIRMATION' e 'evidência confirmatória' usam a palavra da régua e tratam as Cefeidas como robustez pendente, o oposto do pedido. Conserto não fere, mas a cronologia e o §4 do Kimi são [DECLARADO pelo Kimi] e entram marcados.

## SH22 [fato_velho/baixa] site/index.html:132 — PROCEDE_EM_PARTE
  cit: um.py (32.3 MB)
  contra: site/estado.json:9 (bytes 46828680; index.md:69 '44.66 MB'); site/index.md:81 '(3650 arquivos)' contra index.html:132 '2380 arquivos'; kernel '1216 arquivos' contra estado.json arquivos_formais 1764; index.html:123 '+103k' contra pub.p11 '113,160+' e proto.desc '159,610'
  por quê: Os cartões da porta (gerados) e o hero trazem contagens que não batem entre si nem com o selo: 32,3 MB contra 44,66 MB, 2380 contra 3650 arquivos, 1216 contra 1764 do kernel, +103k contra 113,160+ e 159,610 linhas. Pequenas, mas é onde o cético que lê com lupa começa.
  conserto: Regerar os cartões (gerar_cartoes_da_porta.py) e o hero a partir do selo e de PORTA.json; um só número de linhas de código, com a fonte lida por script. Cobrir com um teste de paridade index.html × index.md × estado.json.
  VERIF: Conferem 32,3 MB (index.html:132) contra 44,66 MB (index.md:69; estado.json 46.828.680 bytes) e +103k (:123) contra 113.160+ (:284). Já 2380 contra 3650 arquivos e 1216 contra 1764 podem ser escopos diferentes; sem PORTA.json no retrato, não confirmo.

FALTOU (segundo o verificador):
  - site/index.html:7 (meta description): «o que a natureza decide não se prova: o fator decisivo aberto é β_TGL a 5σ.» Mesma frase velha do SH01, fora de todo conserto, e é o trecho que os buscadores mostram.
  - site/index.html:52 (header#porta-texto, primeiro parágrafo do body, HTML estático lido por máquina): «what nature decides is not proved (NOT_FALSIFIED ≠ CONFIRMED)». Sem resultado; o revisor só o cita como redundância (SH16), mas é a primeira frase de estatuto do site.
  - site/index.md:14: «what nature decides is not proved.» Gêmeo EN da linha 12; o SH03 trata só as linhas 12 e 37.
  - site/index.md:93: «`CITATION.cff` no repositório: *Um: Absoluto — the sealed closure of the Theory of Luminodynamic Gravitation (TGL); um.py, one self-contained file*.» A seção 'Como citar' não traz DOI nem versão; o SH17 cobre só index.md:63.
  - site/index.html:256 (art.c.cl.nota0710, nota ao lado de 07/10): «what nature decides is not proved; the current status, on three supports each with its own status, is at the top of this page.» Manda o leitor ao topo, que hoje diz o elo aberto; pede um 'ao lado (13/11)' junto com a correção do SH01.

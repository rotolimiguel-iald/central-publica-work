# RP — 22 achados; verificador: sim

RESUMO: No topo, os três leitores leem o mesmo: «6,11σ num modelo, mas 4,38 e 4,44 abaixo de 5; retrodição, emendado, não cego». O físico não acha a lei K, a previsão contra o medido (74,27 e 73,74 km/s/Mpc), o p, a fonte do dado nem o pré-registro. O jornalista não tem a frase simples do que se mediu. A IA resume por frequência: «below 5» e «not blind» aparecem 6 vezes cada; a previsão, nenhuma. Dos três anúncios do topo (QG, P = nP, o teste), só o teste pode ser conferido por quem é de fora; é o que tem menos material. Na página toda piora: L47 diz que β a 5σ está em aberto; a tabela dos ritos dá `NOT_FALSIFIED` como veredito e põe «retrodição» e «não cego» no que o teste não decide; o teste não tem seção. A defesa já existe, selada: a lei, a ordem dos recibos, a emenda só no ramo 1, o ramo FALSIFIED que não saiu, as Cefeidas a −0,81σ de K. O conserto é de postura e de lugar, não de régua: o resultado uma vez, inteiro, com a evidência ao lado; as ressalvas ficam. O README está a 39 bytes do teto: a defesa entra cortando repetição. É texto novo sobre marcadores ratificados em 12/11: pede ratificação. Limite: nada de «confirmation», «blind», «independent», «discovery», «previu antes».

## RP1 [contradicao/alta] espelho/README.md:47 — PROCEDE
  cit: **What nature decides is not proved:** the decisive open factor is β_TGL itself at ≥ 5σ; the tensions measured against β are below 5σ too
  contra: espelho/README.md:7 «β_TGL proved in nature at 6σ (validity, not creditation)»; registro selado: cabeca_do_teste (…THE_ONLY_PENDING_LINK_CLOSED_AT_THIS_SENSITIVITY…) e erratas[3] (E44); espelho/ESTADO_ATUAL.md:19 já traz, neste mesmo lugar, a linha da v411
  por quê: Frase anterior à abertura que ficou na página: diz que β_TGL a 5σ é o fator em aberto e que as tensões estão «below 5σ too», 40 linhas depois de o topo dizer «proved in nature at 6σ». É a citação pronta para o cético («nem eles sustentam») e desmente o «decisive test … opened once» de L149.
  conserto: Reescrever sem repetir o número: «What nature decides: the Hubble-ratio test of β_TGL was opened on 12 Nov 2026 (the panel at the top, with the free-Cepheids line beside it). In the other channels nothing discriminates GR at the available sensitivity (D1 3.01σ; neutrino m₂ 2.95σ)». Sem «open factor» e sem «too».
  VERIF: L47 confere e contradiz o painel de L7 («proved in nature at 6σ») e o «decisive test» de L149; ESTADO_ATUAL:19 já traz a leitura da v411 no mesmo lugar. Conserto não fere a régua.

## RP2 [postura_cetica/alta] espelho/README.md:53 — PROCEDE
  cit: | Hubble ratio, H0DN × BG1 (2026-11-12) | `NOT_FALSIFIED`, under the published error model: 6.11σ against the null and −0.61σ from the K law;
  contra: espelho/ESTADO_ATUAL.md:703 «a palavra do livro de cobranças (NOT_FALSIFIED) vai em campo próprio e nunca é a cabeça nem a palavra da creditação»; registro selado: cabeca_do_teste, verdict e outcome; regra do operador de 09/11/2026 (memória acima-de-5sigma-e-a-leitura-do-5sigma-09nov.md)
  por quê: A coluna «sealed verdict» mostra a palavra do livro de cobranças (o campo outcome) no lugar do veredito selado: o mesmo erro que o operador corrigiu em 09/11 na função de veredito. A cabeça diz DISCRIMINATES_FROM_LCDM; a página não tem essa palavra nenhuma vez e diz duas vezes (L39, L55) que o ΛCDM também passa no piso dos vazios.
  conserto: Na célula, a string selada: o veredito de máquina `TGL_H0DN_BG1_V411__…`, que já traz as duas linhas e os tokens de todas as marcas, ou a cabeça (`BETA_TGL_PROVED_IN_NATURE_AT_6SIGMA__…__GATE_UNMOVED`) com a linha das Cefeidas ao lado, na mesma célula. `NOT_FALSIFIED` entra nomeado: «ledger word (outcome)».
  VERIF: Registro: outcome NOT_FALSIFIED é a palavra do livro; a cabeça é BETA_TGL_PROVED…6SIGMA (regra de 09/11; ESTADO_ATUAL:703). A coluna «sealed verdict» exibe o outcome. Conserto vale se a célula mantiver as marcas em palavras, não só tokens.

## RP3 [postura_cetica/alta] espelho/README.md:53 — PROCEDE
  cit: | the creditation (validity, not creditation); a retrodiction without fit; the test is not blind |
  contra: espelho/README.md:51 «| rite | sealed verdict | what it does not decide |»; registro selado: o_que_o_teste_nao_decide (5 itens; nenhum é «retrodição» nem «não cego»); CLAUDE.md, A LEI DA PROVA, item 1
  por quê: «Retrodiction without fit» e «not blind» descrevem o MÉTODO e estão na coluna do que o teste NÃO decide, como se fossem defeitos do resultado. Pela lei da casa, retrodição sem ajuste é evidência de pleno direito. A coluna ainda omite quatro dos cinco limites selados (especificidade, orçamento de erros, independência local/fundo, Fases 4, 5 e 9).
  conserto: Terceira coluna = a lista selada `o_que_o_teste_nao_decide`. «Retrodiction without fit (use-novelty); not blind» sobem para a célula do veredito, como descrição de como o teste foi feito; continuam na mesma linha (o mesmo item), com «under the published error model» e «validity, not creditation».
  VERIF: A célula lista 1 dos 5 itens de o_que_o_teste_nao_decide (a creditação); «retrodiction» e «not blind» são marcas de método (nao_diz), não limites. 'independent' tem zero ocorrências no README. Conserto não fere; as marcas ficam na mesma linha.

## RP4 [cefeidas_como_contrapeso/alta] espelho/README.md:7 — PROCEDE
  cit: Beside it: free Cepheids **4.38σ**, below 5.
  contra: registro selado: linha_ao_lado_cefeidas_livres.rotulo «LINHA AO LADO, NAO E VEREDITO (no mesmo item)», .z_tgl (−0,81) e .cabeca (…DEVIATION_CONSISTENT_WITHIN_1SIGMA…); values.coerencia.cefeidas_livres_vs_primario.z_dif (−0,54); ressalvas_secao8[2] (esperado 4,5)
  por quê: A linha ao lado vem em negrito, com o peso do 6,11σ, e definida só pela distância do degrau («below 5»). Em 6 menções a página nunca diz o que ela lê de próprio: fica a −0,81σ de K (zero ocorrências), difere do primário em 0,54 desvio e o esperado dela pelos agregados já era 4,5. Posta assim, funciona como contrapeso.
  conserto: Sem negrito e sem «below 5» como cauda fixa. Dizer uma vez, inteira, com o rótulo selado: «Beside it, in the same item (a stress line, not a verdict): free Cepheids read 4.38σ against the null and −0.81σ from K; its expected value from the public aggregates was 4.5». O ramo 6 fica dito na tabela dos ritos.
  VERIF: «−0.81» tem zero ocorrências; negrito igual ao do 6.11 e cauda «below 5» (4 EN + 2 PT) leem-se como contrapeso. Rótulo selado é «LINHA AO LADO, NAO E VEREDITO»; «stress line» do conserto colide com S1/S2/S4. 4,5 está na ressalva 3. Texto ratificado (D172): reratificar.

## RP5 [defesa_ausente/alta] espelho/README.md:7 — PROCEDE
  cit: **6.11σ** against ratio 1 (ΛCDM) and −0.61σ from the K law (β = α√e, no fitted parameter), under the published error model
  contra: registro selado: lei.form, values.K, values.lei_em_km_s_Mpc; handoff/MARCADORES_v411.md:11 «K = 1,0838; em km/s/Mpc, o fundo dá 68,53, a lei prevê 74,27 para o local, o dado lê 73,74 (primário) e 73,35 (Cefeidas livres), e a colaboração publica 73,50»
  por quê: A página nunca diz o que foi testado: H0DN, BG1, «ratio 1» e «the K law» aparecem sem definição (K = E(z*)^(2β/3) não está escrito) e a previsão contra o medido, em km/s/Mpc, tem zero ocorrências. Sem isso, 6,11σ contra a razão 1 lê-se como «a tensão de Hubble de sempre»; o que é próprio da lei, o tamanho sem parâmetro livre, fica invisível.
  conserto: Levar ao painel a frase «A lei» do PARAGRAFO_H0DN, já ratificada em português (a versão em inglês é tradução a conferir), e uma linha que diga o que são a rede H0DN, o fundo BG1 e a razão 1 (ΛCDM: local = fundo); z* e os Ω vêm do fundo congelado. Os números são os do registro, lidos por script.
  VERIF: Conferido: «km/s», «74.27», «73.74», «E(z» e «branch» com zero ocorrências; «K law» usada sem definição. Os números do conserto estão em values.lei_em_km_s_Mpc. O bloco «A lei» tem de trazer 73.74 e 73.35 juntos e as marcas no mesmo item.

## RP6 [postura_cetica/alta] espelho/README.md:7 — PROCEDE_EM_PARTE
  cit: Retrodiction without fit, amended after the guard; not blind.
  contra: registro selado: scope («A EMENDA (D162): o ramo (1) deixou de recusar o vetor fora do suporte e passou a ser o portao 1» … «a colaboração resolve por pseudoinversa»); mechanics.checks c11; values.a_emenda_as_claras
  por quê: «Amended after the guard» não se explica («guard» não é definido na página). De fora, soa a «mudaram a regra depois de ver o dado». O que o registro sela é mais estreito: a emenda mexeu só no ramo 1 (a recusa), o literal difere do da v410 só pela marca, os ramos 2 a 6 são os mesmos, FALSIFIED entre eles; e ele diz o que a regra antiga daria.
  conserto: Uma frase no lugar do jargão: «the amendment of 11 Nov touched only branch 1, which used to refuse a vector outside the support of the published error model (the collaboration solves it by pseudo-inverse); branches 2–6, FALSIFIED among them, are those of v410; the old rule would have returned branch 1 (inconclusive), as the record says».
  VERIF: «guard» sem definição (só L7) procede; a explicação estreita é do registro (scope, c11). Mas a ressalva 1 sela «depois de se saber que o vetor publicado o reprovava»: o conserto não pode omitir o QUANDO nem as marcas retrodiction/not blind.

## RP7 [defesa_ausente/alta] espelho/README.md:44 — PROCEDE
  cit: the Hubble ratio, zero parameters adjusted (use-novelty; the article reads the mechanism of the Hubble tension as a `[CONJECTURE]`): the panel at the top
  contra: CLAUDE.md, A LEI DA PROVA, item 4: a prova da novidade de uso vem do acervo «(datas e trechos: quando β e a lei foram escritos e de onde derivaram), nunca da afirmação de quem escreve»; espelho/ESTADO_ATUAL.md:147 «the derived kernel factor K = E(z*)^(2β/3) (`TGLExt.TheFlowLawContrast`» (v378); handoff/MARCADORES_v411.md:7 «KNOWN: o precedente do periélio de Mercúrio, retrodição sem ajuste conta como evidência»
  por quê: «Retrodiction without fit» aparece 6 vezes; «use-novelty», uma, como jargão, no parêntese do `[CONJECTURE]`. A página não explica por que isso é evidência (o precedente de Mercúrio) nem dá a prova que a lei da casa exige, pelo acervo: quando e de onde β e K foram escritos. K está no kernel desde a v378 e o «core on one page» não tem linha para ela.
  conserto: Uma frase, uma vez: «Retrodiction without fit is evidence by use-novelty: no parameter of the law was adjusted to these data; the precedent is Mercury’s perihelion [KNOWN]». E a prova: a linha de K no «core on one page» (forma, arquivo Lean, versão e data lidas do acervo por script) e a data de β. Sem esconder as tentativas anteriores (ressalva 7).
  VERIF: «Mercury» e «perihel» têm zero ocorrências; «use-novelty» só em L44, como jargão; o «core on one page» não tem linha de K (L149 do ESTADO_ATUAL traz K da v378). Conserto não fere ([KNOWN]; datas por script). Nunca «previu antes» (ressalva 2).

## RP8 [redundancia/alta] espelho/README.md:13 — PROCEDE
  cit: β_TGL was read in nature above 5σ in one channel, under the published error model: 6.11σ against the null; beside it, free Cepheids give 4.38σ, below 5; validity, not creditation; a retrodiction without fit; the test is not blind.
  contra: espelho/README.md:7, :8, :20 (em inglês e em português) e :53 dizem o mesmo; teto do README: espelho/ABSTRACT.md:45 «to keep the README under 40.960 bytes» (tools/custodia_g1/readme_pinado.py:42, TETO = 40960)
  por quê: O resultado é dito 6 vezes (L7, L8, L13, L20 nas duas línguas, L53) e cada repetição arrasta a cauda inteira: «below 5» e «not blind» aparecem 6 vezes cada; a previsão contra o medido, nenhuma. Quem resume por frequência, como uma IA, devolve a cauda. E a página tem 40.921 bytes para um teto de 40.960: a repetição ocupa o lugar da defesa.
  conserto: Dizer o resultado uma vez no topo (o painel) e uma na tabela dos ritos. Em L13 e L20, apontar para o painel sem número, como L31 e L44 já fazem. A regra «o primário nunca sem as Cefeidas e sem as marcas» continua cumprida, e os bytes liberados pagam a seção do teste.
  VERIF: Resultado em L7, L8, L13, L20 (EN+PT), L53; «not blind» 6x e cauda das Cefeidas 6x contando PT («below 5» EN são 6, mas 2 são de outro assunto). 40.921/40.960 bytes confere (readme_pinado TETO). L13/L20 são fórmula ratificada em 12/11 (D172): reratificar.

## RP9 [estrutura/alta] espelho/README.md:31 — PROCEDE
  cit: the result is in the panel at the top, with the free-Cepheids line beside it; the seven reservations and what the test does not decide: `ESTADO_ATUAL.md`.
  contra: espelho/README.md:21 «## P = nP and the Clay question, in the kernel · no kernel `[PROVED = validity · v408–v410]`»; handoff/MARCADORES_v411.md:5 «parágrafo pronto para o README do espelho e para o site»
  por quê: O resultado principal não tem seção. O único parágrafo sobre o teste mora sob o título de P = nP («in the kernel», «v408–v410»; o teste é da v411 e não é teorema de kernel) e só aponta para as ressalvas e para o que o teste não decide. «What changed» (L149) também remete ao ESTADO_ATUAL (320 KB). O parágrafo pronto para o README não está no README.
  conserto: Abrir, depois do painel e antes de P = nP, a seção «The decisive test: the local/background Hubble ratio (H0DN × BG1)»: o que foi testado, a lei e a previsão contra o medido, as duas linhas, como foi aberto, «it is / it is not» e, por último, o link das sete ressalvas. Cerca de 1,5 KB, pagos pelos cortes de repetição.
  VERIF: Confere: L31 está sob «P = nP … v408–v410»; «decisive» só em L47/L149; L149 remete ao ESTADO_ATUAL (320.518 bytes). Seção própria não fere se trouxer as duas linhas e as marcas no mesmo item.

## RP10 [defesa_ausente/alta] espelho/README.md:31 — PROCEDE
  cit: **The H0DN × BG1 test:** opened once on 2026-11-12, after the public pre-registration (commit `769fcb26`);
  contra: registro selado: values.atos (repositorio = https://github.com/rotolimiguel-iald/central-publica-work; push_do_pre_registro_utc 2026-11-12T10:45:40Z; inicio_da_abertura_utc 2026-11-12T10:46:34.502127Z; commit_do_resultado f24d954a…; push_do_resultado_utc 2026-11-12T10:55:51Z)
  por quê: A única prova de cronologia da página é um commit sem repositório e sem link. O registro diz que ele está no central-publica-work, que o README não cita nenhuma vez; quem o procurar no the_boundary, onde está lendo, não tem como achá-lo. Faltam também as três horas dos recibos (pré-registro, abertura, resultado), que mostram a ordem dos atos.
  conserto: Gerar por script, de `values.atos`: o link do commit do pré-registro no central-publica-work, as três horas UTC (10:45:40, 10:46:34, 10:55:51), o commit do resultado e o sha256 do resultado da abertura. A regra da porta vale aqui: URL nunca digitada.
  VERIF: «central-publica-work» tem zero ocorrências no README; values.atos traz repositório, commits e as três horas UTC (10:45:40, 10:46:34, 10:55:51); o repositório é público (llms.txt e site o linkam). Por script, não fere.

## RP11 [defesa_ausente/alta] espelho/README.md:263 — PROCEDE
  cit: The author acknowledges the LIGO/Virgo/KAGRA Collaboration (GWTC-3), the JWST NIRSpec team
  contra: handoff/MARCADORES_v411.md:29 «the published error model is the collaboration’s»; registro selado: values.portao_1.1b (reproduz = True) e values.lei_em_km_s_Mpc (publicado_pela_colaboracao 73,50; desvio_publicado 0,81)
  por quê: «Under the published error model» aparece 6 vezes e a página nunca diz de quem é o modelo. De fora soa a ressalva («sob um certo modelo»), e é o ponto mais forte do método: o primário usa a medida como os autores a publicaram, e o portão 1 reproduz o número deles. A colaboração não é nomeada nem agradecida: o dado principal fica sem fonte.
  conserto: Na primeira menção: «under the error model published by the collaboration itself (the measurement as its authors report it; gate 1 reproduces their 73.50 ± 0.81 km/s/Mpc)». Nomear a fonte do dado lendo-a do pré-registro embutido (não digitar) e incluí-la nos Acknowledgments.
  VERIF: «collaboration» só aparece nos Acknowledgments (Planck); o modelo «publicado» fica sem dono. Registro: portao_1.1b reproduz 73,4988±0,8088. Dizer só o que o registro sela; nome da fonte lido do pré-registro embutido.

## RP12 [risco_de_excesso/alta] espelho/README.md:39 — PROCEDE_EM_PARTE
  cit: **CONFIRMED is accreditation, the one refused word** (07/10/2026)
  contra: auditoria ESTATUTO_E_AUDITORIA_DE_SELECAO_V411.md:3 «STRONG_CONFIRMATION__POST_GUARD_RETRODICTION_NOT_BLIND__NOT_ABSOLUTE_PROOF__GATE_UNMOVED» e :61 «evidência confirmatória forte»; registro selado: ressalvas_da_gerencia[0], obrigatorias_en
  por quê: Subir o tom tem três armadilhas que ferem a régua: importar da auditoria «strong confirmation» ou «evidência confirmatória» (a palavra recusada); explicar o 5σ como «discovery threshold» ou citar Mercúrio como «first confirmation of GR»; e fazer manchete curta com o 6,11σ sem as Cefeidas no mesmo item e sem as cinco marcas.
  conserto: Vocabulário da defesa: «strong evidence», «evidence of full right (use-novelty)», «the 5σ convention of academic physics» (a cabeça diz IN_THE_LANGUAGE_OF_ACADEMIC_PHYSICS). Nunca «confirmation», «blind test», «independent evidence», «discovery». Passar a guarda de frases do registro (c16) em todo texto novo.
  VERIF: Citação e fatos conferem (a auditoria usa «STRONG_CONFIRMATION» e «evidência confirmatória forte»), mas o achado não aponta defeito presente no README: é guarda para os consertos. O vocabulário proposto não fere; «confirmation» só negada.

## RP13 [postura_cetica/media] espelho/README.md:7 — PROCEDE_EM_PARTE
  cit: β_TGL proved in nature at 6σ (validity, not creditation)
  contra: verbatim do operador de 13/11/2026: «Não creditar não significa que recuamos da postura séria do que a evidência permite ler»; espelho/README.md:39 (a definição existe, mas dita para o kernel)
  por quê: A marca obrigatória «validity, not creditation» acompanha todas as menções e nunca é dita em palavras simples para o teste. Para quem chega de fora, «not creditation» soa a recuo, ou a «sem crédito». É o contrário do que o operador quer dizer: a página sustenta o resultado pela evidência; creditar é ato da comunidade, que a página não reivindica.
  conserto: A marca fica. Na primeira vez, uma frase que a traduza: «Validity, not creditation: the result is stated and defended on its evidence; whether the scientific community credits it is the community’s act, which this page does not claim». Depois disso a marca volta a ser só marca.
  VERIF: A marca é obrigação da régua dita de modo neutro e não enfraquece sozinha; «nunca em palavras simples» exagera (L20 «Not yet accredited», L39). Mas L7 não a traduz e a fala de 13/11 pede isso. A frase proposta é segura; a marca literal fica.

## RP14 [cefeidas_como_contrapeso/media] espelho/README.md:20 — PROCEDE
  cit: **β_TGL was read in nature above 5σ in one channel**, the Hubble ratio (H0DN × BG1, 12 Nov 2026), under the published error model: 6.11σ against the null; beside it, free Cepheids give 4.38σ, below 5;
  contra: espelho/README.md:7 «β_TGL proved in nature at 6σ (validity, not creditation)»; registro selado: limites[1] («o que é próprio da lei K é o tamanho do desvio sem parâmetro livre, e isso é o Z contra K»)
  por quê: No parágrafo de estatuto (e em L13) a forma curta cortou o que é próprio da lei, os −0,61σ de K, e pôs no lugar a linha das Cefeidas com «below 5»: uma oração afirmativa e quatro restritivas. O verbo também recua: o topo diz «proved in nature at 6σ», o estatuto diz «read … in one channel». Dois tons para o mesmo fato, na mesma tela.
  conserto: No estatuto, apontar para o painel sem número, ou dizer tudo inteiro: a palavra do operador de 09/11, os −0,61σ de K, a linha das Cefeidas com o Z contra K dela e as marcas. Nunca cortar «−0.61σ from the K law». «Read … in one channel» fica como rótulo do P2, onde o P2 é tratado (ESTADO_ATUAL.md).
  VERIF: L13 e L20 não têm «−0.61σ from the K law» (só L7 e L53); registro limites[1]: o próprio da lei é o Z contra K. Os dois verbos são rótulos ratificados (cabeça «proved…6σ»; P2 «read…one channel»): unificar pede reratificação.

## RP15 [defesa_ausente/media] espelho/README.md:44 — PROCEDE
  cit: **0 of 11 charges FALSIFIED** — the theory stood;
  contra: registro selado: values.a_emenda_as_claras.c (o vetor esperado sob o nulo cai no ramo 2, FALSIFIED, na v410 e na v411); values.primario (p_unilateral 5,1 × 10⁻¹⁰; D 6,71; ramo 4); handoff/MARCADORES_v411.md:10
  por quê: A página diz que nada foi falsificado, mas não diz que ESTE teste podia falsificar: seis ramos pré-registrados, um deles FALSIFIED (o vetor esperado sob o nulo cai nele antes e depois da emenda); o dado caiu no ramo 4. A palavra «branch» tem zero ocorrências, e o p unilateral (5,1 × 10⁻¹⁰) também. Para o físico, é isso que separa teste de ajuste.
  conserto: Na linha do rito ou na seção do teste: «six pre-registered branches, FALSIFIED among them (branch 2); the data fell in branch 4; one-sided p = 5.1 × 10⁻¹⁰ under the published error model», com a linha das Cefeidas (ramo 6) e as marcas no mesmo item.
  VERIF: «branch» e o p unilateral têm zero ocorrências. Registro: ramo 2 FALSIFIED (esperado_nulo_baseline, v410 e v411), primário ramo 4, p 5,1e-10. Com o p do primário entram as Cefeidas (ramo 6) e as marcas no mesmo item, como o conserto diz.

## RP16 [estrutura/media] espelho/README.md:51 — PROCEDE
  cit: | rite | sealed verdict | what it does not decide |
  contra: registro selado: diz (5 itens) e nao_diz (6 itens); auditoria ESTATUTO_E_AUDITORIA_DE_SELECAO_V411.md:57–72 («É» / «Não é»); CLAUDE.md, regra do posto do assistente («o que o teste decide, o que não decide»)
  por quê: A tabela dos ritos tem coluna para o que cada rito NÃO decide e nenhuma para o que decide. Os ponteiros da página anunciam só listas negativas («what is not claimed», «the seven reservations», «what the test does not decide»). O registro traz os dois lados (`diz` e `nao_diz`); a página publica um.
  conserto: Coluna «what it decides» (H0DN: se a razão local/fundo fica em 1 ou em K, sem parâmetro livre, sob o modelo de erros publicado). Na seção do teste, o par «It is / It is not» lado a lado, tirado de `diz` e `nao_diz`; da auditoria aproveita-se a forma, sem «confirmatória».
  VERIF: A tabela L51 só tem coluna negativa; o registro traz diz (5) e nao_diz (6); a auditoria traz «É/Não é». Não há lista «o que decide» no registro: a frase do conserto é texto novo (de scope/limites) e pede ratificação.

## RP17 [defesa_ausente/media] espelho/README.md:77 — PROCEDE
  cit: echo 1 | python um.py      # the rite: builds the Lean kernel, audits every theorem, re-derives the chain, emits the article
  contra: registro selado: diz[0] («o resultado da abertura e' RECALCULADO a cada rito pela rotina pinada, a partir dos bytes embutidos»), mechanics.n_checks (16), values.n_caminhos_tocados (0); espelho/README.md:80 «`um.py` reads its results from `../cache` by hash»
  por quê: O argumento mais forte para quem duvida não está na página: qualquer pessoa refaz o 6,11σ na própria máquina. O rito recalcula o resultado dos bytes embutidos no um.py, pinados por sha256, e compara com o da abertura a 1e-9 (16 checagens). «Reproduce it» não fala do teste, e L80 dá a entender que os ritos de natureza só são relidos do cache.
  conserto: Acrescentar à seção: «the rite also recomputes the H0DN × BG1 result from bytes embedded in um.py and pinned by sha256 (registry `h0dn_bg1_v411`, 16 checks) and compares it with the opening’s result to 1e-9». Conferir no registro (zero caminhos tocados) antes de escrever que não depende do cache.
  VERIF: Registro: recálculo a cada rito dos bytes embutidos, 16 checagens, 1e-9, zero caminhos tocados; L80 só fala de ../cache. Escrever «recalcula e confere»; nunca «reprodução independente» (a auditoria a lista como o que falta).

## RP18 [estrutura/media] espelho/README.md:10 — PROCEDE_EM_PARTE
  cit: > Record, Phase 9 V2 (2026-10-23): z_disc = 4.44σ calibrated, z_δ = −1.48σ, ln B = 9.18 (a Bayes factor, not a σ), `NOT_FALSIFIED_POWERED`, below the 5σ step: `REGISTRO_FASE9_V2.md`.
  contra: espelho/REGISTRO_FASE9_V2.md:5 «This panel stood at the top of the README until the custody of v411» e :9 «β_TGL in nature at 5σ is the open step»; espelho/README.md:54 (a mesma linha já está na tabela dos ritos); registro selado: decisoes.D173
  por quê: O painel antigo saiu do topo, mas o resumo dele ficou como a segunda coisa que o leitor vê, logo abaixo do resultado: um 4,44σ «below the 5σ step», apontando para um arquivo que ainda diz que o degrau está aberto. Para quem lê só o topo, e para a IA que resume, vira um segundo resultado que discorda do primeiro. É o teste anterior da mesma lei.
  conserto: Tirar L10–11 do topo: a linha já está na tabela dos ritos (L54) e o painel inteiro em REGISTRO_FASE9_V2.md. Se a seção do teste contar a história, que seja com a regra do 4,44 inteira (o p calibrado e a linha dos 5σ) e com «same law, not independent of this one».
  VERIF: Citações conferem e REGISTRO_FASE9_V2.md:9 ainda diz que 5σ «is the open step». Mas L54 não repete os números, a linha foi ratificada (D173) e o 4,44 exige a regra inteira onde aparecer. Cortar do topo é decisão de posição, não correção de fato.

## RP19 [fato_velho/media] espelho/README.md:70 — PROCEDE
  cit: Sources, by sha16: seal `d52de88162106768` · core `36c69fc767f8d47f` · Hubble result `fbac2908fa9ddb75`.
  contra: espelho/REGISTRO_FASE9_V2.md:9 «Source: `RESULTADO_FASE9_V2_C1_20261023_122926.json` sha16 `fbac2908fa9ddb75`»; registro selado: insumos_pinados[RESULTADO_DA_ABERTURA_V411.json].sha256 (573fbf87…); espelho/README.md:44 «Phase 9 V2 frozen by hash `f8d927e3a38b3432` before it was opened»
  por quê: A linha «de onde vem cada número» chama de «Hubble result» o arquivo do teste antigo (Fase 9 V2, 4,44σ). O número do topo, 6,11σ, não tem fonte por hash na página. Em L44 acontece o mesmo: cita-se o congelamento da Fase 9 V2 antes de aberta, e não o pré-registro público do teste vigente. A proveniência exibida é a do teste anterior.
  conserto: Rotular «Phase 9 V2 result `fbac2908fa9ddb75`» e acrescentar a fonte do topo: o sha256 do resultado da abertura (registro `h0dn_bg1_v411`, lido por script). Em L44, pôr ao lado o commit do pré-registro do H0DN × BG1, publicado antes da abertura.
  VERIF: L70 rotula «Hubble result» o sha16 fbac2908fa9ddb75, que é o RESULTADO_FASE9_V2; o do topo é 573fbf87… (insumos_pinados). L44 também cita o congelamento da Fase 9 V2, não o pré-registro vigente. Conserto não fere.

## RP20 [contradicao/media] espelho/README.md:188 — PROCEDE
  cit: **What the gate does NOT mean.** It does **not** mean quantum gravity is proved. It does
  contra: espelho/README.md:20 «quantum gravity **PROVED** as validity»; espelho/README.md:278 «Generated by `tools/custodia_g1/readme_pinado.py` from `PRIMORDIAL.json`»; CLAUDE.md, errata de 07/10/2026: «Nenhuma superfície escreve que a TGL «não provou».»
  por quê: A página afirma no topo «quantum gravity PROVED as validity» e, no corpo, «It does not mean quantum gravity is proved» (L188; em português em L206), consertado 27 linhas abaixo por uma nota «Beside». A justificativa é o livro só de acréscimo, mas o README é página gerada e o texto antigo já mora no LEDGER.md (L223). O cético cita L188; a IA também.
  conserto: Reescrever L188–193 e L206 na régua vigente («It does not mean CONFIRMED: not accredited») e levar as frases antigas, com as notas «Beside», para LEDGER.md e ABSTRACT.md, onde o só-acréscimo vale. Em L215, «what nature decides is not proved» pede ao lado a leitura da v411 (errata E44 do registro).
  VERIF: L188, L206 e L215 conferem; o topo diz PROVED as validity e a nota «Beside» vem 27 linhas depois. O texto antigo já está no LEDGER.md (conferi). Como o README é gerado, mexe-se em readme_pinado.py e no pino. Conserto não fere.

## RP21 [fato_velho/media] espelho/README.md:111 — PROCEDE
  cit: holds **v409** (`um.py` `53284ba461ecd940`), byte-identical to THAT seal; **this seal is v411, newer than the deposit** — a new Zenodo version is the operator’s act.
  contra: pedido do operador de 13/11/2026: «MIGUEL, L. (2026). Um: Absoluto (Version 411) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.24196546»; espelho/README.md:258 «(v331, the citable deposit)»; espelho/CITATION.cff:2 (DOI de conceito 10.5281/zenodo.20999494)
  por quê: O ato do operador já aconteceu: a v411 está no Zenodo. A página ainda diz, em cinco lugares (L111, L117, L124, L233, L272) e no selo de DOI (L15), que o depósito é a v409 e que a versão nova depende dele; em L258 chama a v331 de «the citable deposit». São três depósitos «citáveis» diferentes na mesma página.
  conserto: Conferir o depósito novo como se fez na v409 (md5 do um.py pela API contra o selo) e regenerar por script: as cinco notas reduzidas a uma, L258 e o CITATION.cff, com 10.5281/zenodo.24196546; no selo, o DOI de conceito, que não envelhece. Até a conferência, o DOI novo entra como [INPUT do operador].
  VERIF: Contra o retrato (dc61e0c0) procede: L15, 111, 117, 124, 233, 272 dizem v409 e L258 chama a v331 «the citable deposit». O espelho já tem f770aab8 (zenodo v411, md5 conferido) cobrindo os seis primeiros; L258 segue velha no HEAD.

## RP22 [risco_de_excesso/media] espelho/README.md:7 — PROCEDE_EM_PARTE
  cit: (pre-registered; opened once on 2026-11-12)
  contra: registro selado: nao_diz[2] («o primario era previsivel por dois agregados publicos; o rito conferiu a conta»), nao_diz[3] e [4], limites[1], linha_ao_lado_cefeidas_livres.cabeca (NOT_DISCRIMINATED_…); auditoria ESTATUTO_E_AUDITORIA_DE_SELECAO_V411.md:50 (declarado pela auditoria, não conferido pelo registro)
  por quê: Quatro frases que a defesa não pode escrever: que a TGL previu o número antes da medida (o primário era previsível por dois agregados públicos); que explica a tensão de Hubble (o mecanismo é conjectura); que as Cefeidas ou a Fase 9 são segunda prova, ou somá-las ao 6,11; e que nenhum Z era conhecido antes da emenda (só a auditoria o declara).
  conserto: No presente e sem ordem temporal: «the law, with no parameter fitted to these data, gives 74.27; the data read 73.74 (primary) and 73.35 (free Cepheids)». Cefeidas: «a stress line, consistent with K (−0.81σ)». Fase 9: «same law, not independent». Cronologia só pelo que c3 e c11 conferem. Nenhum número derivado fora do registro.
  VERIF: As quatro frases a evitar conferem (nao_diz[2],[3]; limites[1]; só a auditoria diz que nenhum Z era conhecido), mas L7 não as contém: é guarda dos consertos, não defeito. No conserto, «stress line» é rótulo errado (é «linha ao lado»).

FALTOU (segundo o verificador):
  - espelho/README.md:162 «**[POSTULATE]** (irreducible)» (e L197 PT) contra L219 «where the axiom `ω(I) = 1` is tagged **[POSTULATE]** above, read **[POSTO]**»: a etiqueta decidida pelo operador em 05/10 é [POSTO]; o núcleo ainda imprime a antiga e corrige 57 linhas abaixo. Mesmo padrão de RP20.
  - espelho/README.md:193 «**unconditional** global lift (Lemma 3) stays **[OPEN]**.» contra L217 («Beside (v411)… is the reading before v390»): mesma contradição de RP20, que só cobre L188, L206 e L215.
  - espelho/README.md:39 «a unilateral step that the shallow ΛCDM also passes.» (e L176-177 «it moves only by kernel construction or by a pre-registered»): a página nunca diz que o rito H0DN, pré-registrado e aberto, não move o gate (zero ocorrências de «unmoved»/«does not move»); L39 lê-se como fraqueza do teste de natureza inteiro, e não só do piso dos vazios.
  - espelho/README.md:149 «Latest published custody commit: `custodia(v410)` `608b7108` (2026-11-11).»: o commit que traz este README é custodia(v411) (dc61e0c0, conferido por git log), logo a frase fica sempre um passo atrás. Ler do git por script ou apontar para PORTA.json.
  - espelho/README.md:13, :20, :39 «CONFIRMED is accreditation, the one refused word»: a fórmula da régua aparece 3 vezes, redundância que RP8 não contou; com o teto de 40.960 bytes, uma ocorrência basta no painel e outra na seção da prova.

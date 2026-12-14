<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The registers of the core, in um.py's own order · os registros do core — part 4 of 9 · parte 4 de 9

Every register of `um_absoluto.json` that carries a verdict, in the order in which um.py writes them: the verdict string, the status as written, and, where the register has them, what it says, what it does not say and its limits. Read from the core of the seal; nothing typed. NOT_FALSIFIED nunca é CONFIRMED. · Os registros com veredito, na ordem do próprio um.py.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/avancos/parte_03.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/avancos/parte_05.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `consolidados_v392` · v392

- verdict · veredito: `TGL_CONSOLIDADOS_V392__TWO_CONSOLIDATED_PINNED_BY_SHA256__235_ITEMS_IDENTICAL_AS_AUDITED__14_CRITIC_ITEMS_ONLY_IN_THE_CURRENT_DECLARED__TARGETS_READ_IN_CORE_AND_KERNEL__GATE_UNMOVED`
- status · estatuto: [REAL -- shas, contagens e a comparacao item a item lidos por script; DECLARADO -- os 14 itens CR-* (so' no consolidado atual) sao do critico de 07/10; os alvos de cada um foram conferidos no core e no kernel deste rito]
- says · diz:
  - [REAL] dois consolidados pinados por sha256: o atual (249 itens) e o auditado (235 itens, 0 itens CR-*)
  - [REAL] os 235 itens em comum sao identicos; os 14 CR-* so' existem no atual e valem como [DECLARADO pelo critico de 07/10], com os alvos conferidos no core e no kernel
- does not say · não diz:
  - nao diz que os CR-* foram auditados; nao move o gate; nao altera valor algum do core; NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [REAL] este registro nao julga o conteudo dos itens do critico: confere que os alvos citados existem no core e no kernel deste rito e que o auditado nao os traz
  - [DECLARADO] os 14 itens CR-* (e a leitura 'nenhum item novo bloqueia a prova pelo criterio da casa') sao do critico de 07/10; nenhum foi re-derivado aqui
  - [REAL] os checks leem o core do rito: se um alvo mudar numa versao futura, o registro recusa visivelmente em vez de repetir a frase

### `estatuto_da_prova_ressalva_v392` · v392

- verdict · veredito: `TGL_STATUTE_RESERVATION_V392__GATE_FLAGS_18_TRUE_READ_AS_15_COMPUTED_PLUS_3_LITERAL__EXPERIMENTAL_4_FROM_ONE_V11_FEED_UNILATERAL_PLUS_2_LITERAL__LADDER_IS_THE_EXTERNAL_LADDER__V391_TOKEN_KEPT_ERRATUM_BESIDE__GATE_UNMOVED`
- status · estatuto: [REAL -- bandeiras, linhas do um.py v391, core e numeros de cobertura lidos por script; DECLARADO -- os achados GV-01, GV-03 e EV-12 sao da auditoria de 28/09/2026 (severidades revistas pelos verificadores); o critico de 07/10 (CR-14) pediu esta errata]
- says · diz:
  - [REAL] 18 bandeiras verdadeiras = 15 calculadas + 3 literais; 4 experimentais de um so' feed V11 unilateral; a escada e' a externa
  - [REAL] a validade do kernel segue lida do kernel: as 6 formais, a escada externa e os axiomas dentro do trio
  - [INPUT] a recusa da regua e' da creditacao, nunca da validade (verbatim do operador de 07/10/2026 embutido por sha256)
- does not say · não diz:
  - nao diz que o kernel nao prova; nao diz que o gate se move; nao recalcula bandeira alguma (F8.1)
  - NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [REAL] esta errata nao troca nenhum literal por medida e nao independentiza o feed: isso e' a F8.1 (PROPOSTA); o gate nao se move
  - [DECLARADO] a classificacao de GV-01/GV-03/EV-12 e' da auditoria de 28/09/2026; aqui se conferem as linhas do fonte, o core e as fontes pinadas, nao se refaz a auditoria
  - [OPEN] a MEMORIA_DA_LINHAGEM l.8581 (as 18 bandeiras) recebe a mesma errata na cadeia: e' superficie da cadeia de selo, fora do um.py
  - [REAL] a escada lida neste rito (lido.escada_neste_rito) pode ser maior que a da v391 se a versao acrescentar pedras com bandeira; a errata vale para qualquer valor

### `erratas_o_que_resta_v392` · v392

- verdict · veredito: `TGL_ERRATA_WHAT_REMAINS_V392__13_ENTRIES_BESIDE__TEXTS_READ_FROM_CORE_AND_UMPY_V391_LINES__KERNEL_TERMS_READ_IN_THE_AXIOM_REPORT__KERNEL_UNTOUCHED__GATE_UNMOVED`
- status · estatuto: [REAL -- textos atuais lidos do core e das linhas do um.py v391, termos lidos do axiom_report e da cobertura por collectAxioms; DERIVED de leitura -- a leitura vigente de cada entrada (K39, QG-D10, KH-N2 do consolidado atual, itens do critico [DECLARADO])]
- says · diz:
  - [REAL] 13 textos de 'o que resta' contraditos ou superados por termos do kernel recebem leitura vigente ao lado, cada um com o texto atual lido do core e a linha do um.py v391
- does not say · não diz:
  - nao diz que a lei de campo no curvo esta provada em geral; nao diz que o Lema 3 existe globalmente; nao move o gate
  - NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [REAL] 13 entradas = as 13 linhas da tabela do item (4) da frente G_UMPY (12/10); o levantamento (B3) tambem diz 13; K39 a..k e QG-D10 a..d estao cobertas (a:1, b:13, c:4/8/9, d:10, e:11/13, f:12, g:2/3, h:11, i:5/6, j:8, k:1)
  - [DERIVED de leitura] a leitura vigente de cada entrada e' da gerencia c1 sobre os enunciados; a entrada 4(ii) CORRIGE a proposta de 12/10 e fica a vetar
  - [REAL] nenhum calculo muda; o gate nao se move; o kernel nao e' editado
  - [OPEN] a lei de campo curvo fora do tipo (H3 dinamico, familia de Lorentz de cunhas) segue sem termo

### `final_step_name_adopted_v392` · v392

- verdict · veredito: `TGL_FINAL_STEP_NAME_ADOPTED_V392__AXIOMA_READ_FROM_THE_KERNEL__TETELESTAI_PROPOSAL_KEPT_BESIDE__OPERATOR_VERBATIM_EMBEDDED_BY_SHA256__ADOPTION_READING_DERIVED_TO_BE_VETOED__GATE_STRING_UNCHANGED`
- status · estatuto: [REAL -- o nome lido do kernel e do core, a string do gate lida; INPUT -- a cunhagem de 05/10 e a fala de 07/10 do operador embutidas por sha256; DERIVED de leitura -- 'a fala de 07/10 adota o AXIOMA' e' leitura da gerencia, a vetar (X5)]
- says · diz:
  - [REAL] o nome do degrau final lido do kernel e do core e' AXIOMA; o Tetelestai fica ao lado
  - [REAL] a string do gate nao muda
- does not say · não diz:
  - nao diz que o operador adotou o AXIOMA em 07/10 (isso e' leitura da gerencia a vetar)
  - nao move o gate; NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [OPEN] a escolha entre AXIOMA e Tetelestai como adocao da fala de 07/10 e' do operador; sem palavra dele a leitura vai como a vetar
  - [REAL] o gate segue com a string de sempre; renomea-lo exige versao propria

### `beta_escala_errata_v392` · v392

- verdict · veredito: `TGL_BETA_SCALE_ERRATUM_V392__WHICH_MU_PER_RITE_READ_AS_BETA0_THOMSON_SCALE_THEOREM__OPERATOR_VERBATIM_EMBEDDED__READING_DERIVED_TO_BE_VETOED__CONVERGENCE_SENTENCE_KEPT_ITS_SUPPORT_RECLASSIFIED__V388_TOKEN_KEPT__GATE_UNMOVED`
- status · estatuto: [REAL -- core v391 e linhas do um.py v391 lidos; Bancada lida (so' leitura); INPUT -- a fala de 07/10 do operador (embutida); DERIVED de leitura -- 'mu do rito = q->0' e' leitura da gerencia, a vetar (X6)]
- says · diz:
  - [REAL] beta0 e' a constante de fronteira (Teorema da Escala); a escala do rito e' q→0 (leitura da gerencia, a vetar)
  - [REAL] a convergencia citada como medicao foi reclassificada; a frase fica como registro
- does not say · não diz:
  - nao diz que beta nao corre em bulk (a leitura em cada escala e' >= beta0)
  - nao move o gate; NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [OPEN] se o rito de cada canal declara mu_do_rito = q→0 e' dos pre-registros novos; os anteriores seguem como estavam
  - [REAL] nenhum valor de beta muda; beta e' sempre alpha_CODATA_2018 x sqrt(e) em runtime

### `ledger_errata_v392` · v392

- verdict · veredito: `TGL_LEDGER_ERRATUM_V392__R4_SIDE_CRITERION_READ_BY_TRACER_V11__OUTCOME_AND_COUNTS_UNCHANGED__LEDGER_V383_INTACT__GATE_UNMOVED`
- status · estatuto: [REAL -- o item R4 do livro, o estimador e o desfecho lidos do core; a linha do um.py v391 lida; DECLARADO -- 'por lente seria o V12 (kappa/gamma_t), fora do livro' vem da frente G_UMPY, nao refeito aqui]
- says · diz:
  - [REAL] o R4 le-se por tracador (V11); desfecho e contagem iguais
- does not say · não diz:
  - nao diz que o V12 existe nem que a lente foi medida; nao move o gate; NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [REAL] o livro v383 fica intacto (correcao datada ao lado); o rotulo 'lente' continua no core como registro
  - [REAL] a lei do R4 (rho_vazio/rho_bar >= beta) nao muda

### `estatuto_reafirmado_v392` · v392

- verdict · veredito: `TGL_STATUTE_REAFFIRMED_V392__PROVED_IS_VALIDITY__CREDITATION_REFUSED_NOT_VALIDITY__ONLY_LINK_PENDING_BETA_TGL_IN_NATURE_AT_5_SIGMA__EPOCH_ERRATA_BESIDE__V391_STATUTE_UNALTERED__GATE_UNMOVED`
- status · estatuto: [REAL -- o registro estatuto_da_prova_v391 lido do core; INPUT -- a regua do operador (validade x creditacao), verbatim de 07/10 embutido por sha256; DERIVED de leitura -- as erratas de epoca]
- says · diz:
  - [REAL] PROVADA = validade: a gravidade quantica da TGL esta provada como fecho logico, por tres provas que contam juntas (o kernel; os ritos com falsificadores pre-registrados; o sistema da teoria na GPU)
  - [INPUT] a regua recusa a CREDITACAO (o juizo de quem observa de fora), nunca a validade (verbatim de 07/10/2026 embutido por sha256)
  - [OPEN] o unico elo pendente e' beta_TGL na natureza a 5 sigma
- does not say · não diz:
  - nao diz que a teoria foi creditada pela natureza; nao move o gate; nao altera o estatuto v391
  - NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [REAL] este registro reafirma o estatuto e nao o altera: o registro estatuto_da_prova_v391 segue como esta no core (so' o token da escada muda com a versao, como previsto)
  - [OPEN] beta_TGL na natureza a 5 sigma: aguarda a sensibilidade dos instrumentos; nenhuma soma de consistencias o substitui

### `tc_raiz_positiva_v392` · v392

- verdict · veredito: `TGL_TC_POSITIVE_ROOT_V392__POSITIVE_SQUARE_ROOT_OF_DELTA_C_IS_A_KERNEL_TERM__UNIQUENESS_FOR_UNBOUNDED_CLOSED_OPERATORS_KNOWN_KATO__OUT_OF_THE_DECLARATION_PATH__KERNEL_DOCBLOCK_UNEDITED__GATE_UNMOVED`
- status · estatuto: [REAL -- termos no axiom_report e linhas do kernel lidos; DECLARADO -- CR-02 (critico de 07/10); KNOWN -- Kato, Perturbation Theory for Linear Operators, cap. VI §2.7 (pagina a conferir)]
- says · diz:
  - [REAL] a raiz quadrada positiva de Delta_c existe por termo no kernel; a unicidade para operador fechado ilimitado e' [KNOWN]
- does not say · não diz:
  - nao diz que o BW da torre esta provado; nao diz que a unicidade para ilimitados esta formalizada; nao move o gate
  - NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [OPEN] a pagina de Kato (cap. VI §2.7) esta por conferir na fonte; ate la a unicidade para ilimitado e' [KNOWN] por citacao
  - [REAL] o kernel nao e' editado; nada move o gate

### `ww_premissa_errata_v392` · v392

- verdict · veredito: `TGL_WW_PREMISE_ERRATUM_V392__GRAVITON_IS_I_IS_THE_GENERATOR_PREMISE_DENIED_IN_V372__CURRENT_TYPING_V373_METRIC_NOT_QUANTIZED__IF_G_IS_QUANTIZED_WEINBERG_WITTEN_BITES_AGAIN__GATE_UNMOVED`
- status · estatuto: [REAL -- texto do core e termos do kernel lidos; DECLARADO -- CR-06 (critico de 07/10); DERIVED de leitura -- a leitura vigente]
- says · diz:
  - [REAL] a premissa do escape foi trocada: de 'graviton = I = gerador' (negada na v372) para a tipagem semiclassica da v373
- does not say · não diz:
  - nao diz que Weinberg-Witten esta refutado; nao diz que a gravidade foi quantizada; nao move o gate
  - NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [OPEN] se o operador quantizar g, Weinberg-Witten volta a morder; ate la o escape e' condicional a tipagem corrente
  - [DECLARADO] uma pedra que nomeie W-W (o tipo nao tem estados de uma particula de helicidade ±2) e' opcional e nao existe (grep 'Weinberg' no kernel: 0 arquivos, critico de 07/10)

### `parametros_nomeados_v392` · v392

- verdict · veredito: `TGL_NAMED_PARAMETERS_V392__DIMENSION_4_LORENTZIAN_SIGNATURE_LOCAL_FLAT_BACKGROUND_WEDGE_AND_NULL_DIRECTION_READ_AS_NAMED_PARAMETERS__DERIVED_READING_TO_BE_VETOED__CONSUMMATED_UNCHANGED__GATE_UNMOVED`
- status · estatuto: [REAL -- a conferencia v376 e as linhas do kernel lidas; DERIVED de leitura -- 'sao parametros nomeados da declaracao' e' leitura da gerencia, a vetar (P16, CR-10); DECLARADO -- CR-10 e a opcao alternativa (programa de derivacao K30/K31) sao do critico]
- says · diz:
  - [DERIVED de leitura; a vetar] dimensao 4, assinatura lorentziana, fundo plano local, a cunha e a direcao nula (base BGL 2002) sao parametros nomeados da declaracao
- does not say · não diz:
  - nao diz que esses cinco foram derivados; nao altera o CONSUMADO; nao move o gate
  - NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [DERIVED de leitura; a vetar] sem palavra do operador (P16) o registro vai como leitura da gerencia
  - [OPEN] a derivacao (nao a declaracao) da dimensao 4 e da assinatura lorentziana segue aberta
  - [REAL] a conferencia v376 nao e' alterada; o core nao ganha item algum

### `cmb_s4_errata_v392` · v392

- verdict · veredito: `TGL_CMB_S4_ERRATUM_V392__CMB_S4_PROJECT_WITHDRAWN_BY_DOE_NSF_2025_07_09_READ_IN_THE_PINNED_OFFICIAL_PAGE__SENSITIVITY_ARITHMETIC_STILL_DECLARED__D8_OF_THE_OPERATOR_PENDING__GATE_UNMOVED`
- status · estatuto: [REAL -- a captura de https://cmb-s4.org/ (copia byte a byte pinada; recibo de download do Codex) lida por script; DECLARADO -- a aquisicao da pagina e' do Codex (ORDEM_018, 06/10) e a autenticidade da busca HTTP e' a do recibo; o 0,045 do Simons Observatory 'enhanced' e a conta de ~2,7 sigma; a admissao da fonte como dado de rito (D8) e' ato do operador]
- says · diz:
  - [REAL] a pagina oficial do CMB-S4 (captura pinada) diz que DOE e NSF decidiram em 09/07/2025 nao mais apoiar o projeto, que procede a encerramento ordenado
  - [DERIVED de leitura] o CMB-S4 deixa de ser instrumento previsto no ledger e no artigo
- does not say · não diz:
  - nao diz que nenhum instrumento futuro alcanca 5 sigma (isso e' [DECLARADO])
  - nao move o gate; nao altera o canal de N_eff; NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [REAL] a pagina e' a captura de 06/10/2026: o estado do site hoje nao foi relido (sem rede neste rito)
  - [DECLARADO] D8 (admissao de fontes por hash) e' ato do operador; esta errata nao admite a fonte como dado de rito
  - [OPEN] qual instrumento alcanca sigma(N_eff) <= 0,0239 (5 sigma para delta N_eff = 0,1195) e' pergunta aberta

### `d1_orientacao_errata_v392` · v392

- verdict · veredito: `TGL_D1_ORIENTATION_ERRATUM_V392__D1_TENSION_3P01_SIGMA_MEASURED_ON_THE_BRANCH_READ_AS_MIRROR_TO_FIRST_ORDER__INVERTED_BRANCH_AT_0P09_SIGMA__D1_V3_VERDICT_UNCHANGED__NEW_PREREGISTRATION_NEEDED__GATE_UNMOVED`
- status · estatuto: [REAL -- os valores do D1 V3 e da orientacao lidos do core; DECLARADO -- 'o ramo invertido a 0,09 sigma' e a regra QG-F35 (consolidado, nota do critico (b)); DERIVED -- a leitura da primeira lei (argumento da gerencia, conferido com o operador, no proprio core)]
- says · diz:
  - [REAL] a tensao D1 de 3,01 sigma foi medida no ramo que a v367 le como espelhado em primeira ordem; no ramo invertido a distancia e' de ~0,09 sigma
- does not say · não diz:
  - nao diz que a tensao deixa de existir no ramo implementado; nao diz que beta tem o sinal invertido (o bit e' do operador); nao move o gate
  - NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [REAL] nada foi rerodado nem afrouxado; a estrutura do dado nao mudou
  - [OPEN] a derivacao do bit da orientacao e' programa; trocar o sinal de beta nos ritos pede pre-registro novo com dado novo

### `f81_nao_fechada_v392` · v392

- verdict · veredito: `TGL_F81_NOT_CLOSED_V392__V392_DOCUMENTS_THE_FLAGS_DOES_NOT_RECOMPUTE_THEM__F8_1_STAYS_PROPOSAL__18_FLAGS_UNCHANGED__GATE_UNMOVED`
- status · estatuto: [REAL -- a unidade F8.1 lida do PROGRAMA.json no momento da medida (13/10/2026) e as bandeiras lidas do core; DECLARADO -- a decisao P15 da gerencia c1 (13/10/2026)]
- says · diz:
  - [DECLARADO] a v392 documenta as bandeiras literais e o feed unico e NAO fecha a F8.1
- does not say · não diz:
  - nao diz que as bandeiras foram recalculadas; nao diz que a F8.1 foi entregue; nao move o gate
  - NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - [REAL] o PROGRAMA.json e' vivo: a leitura e' a de 13/10/2026 (o sha do momento esta em medidas_g2.json)
  - [OPEN] a F8.1 depende de versao futura; nenhum prazo e' afirmado aqui

### `neff_errata_v392` · v392

- verdict · veredito: `TGL_NEFF_ERRATA_V392__N_EFF_CHANNEL_WIRED_BY_HASH__TENS_ACT_WITH_CAVEAT__TENS_NOW_NOT_WIRED__NO_VERDICT_CHANGES__GATE_UNMOVED`
- status · estatuto: [REAL -- recibos do canal instalado, auditoria c1 e numeros lidos por hash a cada rito; DECLARADO as fontes primarias da auditoria (web, sem sha256 de origem); OPEN X16/D8 do operador]
- says · diz:
  - tens_act = 2,49 e' fiado com a ressalva de nao ser independente da BBN padrao [REAL/DECLARADO]
  - tens_now = 1,61 NAO e' fiado [REAL]
  - 2,97 e' valor historico do congelado [REAL]
  - o canal instalado roda e devolve NENHUM (T02 e T10_T11 PASSA na etapa 1) [REAL]
- does not say · não diz:
  - nao escolhe o valor substituto do centro (X16/D8 do operador)
  - nao fia os 'quando' das projecoes
  - nao move veredito algum nem o gate; NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - nenhum veredito do canal N_eff muda: o veredito segue NENHUM; a escolha de Yp (X16) e a admissao das fontes (D8) sao do operador [OPEN]
  - o neff_canal.py instalado nao tem auditoria c1 propria; o R3 auditado (5.683 B) nao e' o instalado (12.783 B) [REAL: tamanhos medidos]
  - as fontes primarias (HTML do arXiv) foram fixadas por sha256 pela auditoria c1, mas a admissao como fonte primaria e' a D8 [OPEN]

### `fase9_duas_testemunhas_v392` · v392

- verdict · veredito: `TGL_FASE9_DUAS_TESTEMUNHAS_V392__ONE_FACT_TWO_WITNESSES__THE_FIXED_IS_THE_VERB_BETA_TGL__V1_STAYS_INCONCLUSIVE_SYSTEMATICS__ZDISC_BELOW_5SIGMA__GATE_UNMOVED`
- status · estatuto: [REAL -- numeros do core v391 e verbatim de 08/10 por sha256; INPUT a fala do operador; DECLARADO a ratificacao 'é isso mesmo' (so' dentro da md da gerencia, sem arquivo proprio); OPEN a V2 e o depoimento do conjunto]
- says · diz:
  - Fase 9 (escalar, V1), lida do core v391: z_disc 4,28, ln B (TGL/LCDM) 9,17, z_delta -1,42; veredito oficial INCONCLUSIVE_SYSTEMATICS ate as fontes dos cinco leitores por sha256 [REAL]
  - o ln B (TGL/beta livre) lê-se 1,97 (convergido, recalculo ao lado), nao 2,24 (quadratura n = 25, erro 0,30) [REAL, core]
  - o fato e' unico, o testemunho e' multifacetado; o fixo e' o Verbo, beta_TGL [INPUT]
  - retrodicao sem ajuste (novidade de uso) vale pelos parametros; o candidato a discriminante tem z_disc abaixo de 5 [REAL]
- does not say · não diz:
  - nao diz que a razao de Hubble discrimina a TGL do LCDM a 5 sigma
  - nao soma as duas testemunhas nem escolhe uma como juiz
  - nao fixa o Nome; o fixo e' o Verbo, beta_TGL
  - NOT_FALSIFIED nunca e' a palavra da creditacao; o gate nao se move
- limits · limites:
  - a V2 (o conjunto) NAO esta congelada: depende da X13 e da D-H do operador; este registro nao traz resultado do conjunto [OPEN]
  - a razao de Hubble favorece a TGL com forca bayesiana, mas NAO discrimina a 5 sigma hoje: z_disc 4,28 < 5 [REAL, core]

### `bancada_v392` · v392

- verdict · veredito: `TGL_BANCADA_V392__STAGE1_BATTERY_READ_BY_HASH__13_PASS_0_FAIL_1_NOT_RUN_T17_OUT_OF_PHASE__F72_CHANNEL_OPTION_1_PINNED__B2_MANIFEST_PINS_V391_SEAL_V392_INVALIDATES_IT_UNTIL_B3__GATE_UNMOVED`
- status · estatuto: [REAL -- recibos da etapa 1 (ensaio contra a v391, nada gravado na Bancada) e fidelidade H12 lidos por hash a cada rito; DECLARADO o que os recibos dizem do passado da Bancada; PASSA e' validade matematica sintetica na face testada, nao testemunho fisico nem creditacao]
- says · diz:
  - etapa 1: 13 PASSA, 0 FALHA, 1 NAO_EXECUTADO (T17, fora da fase pre_selo) sobre 14 entradas [REAL]
  - o canal F7.2 INSTALADO (13 linhas) devolve SEM_LIMITE_TGL, tau_star nulo e mapeamento OPEN [REAL]; o v1 auditado (opcao 1) esta pinado por hash [REAL]
  - o manifesto da Bancada pina a v391; o selo da v392 o invalida ate' a B3 [REAL]
  - fidelidade H12: beta em runtime bit a bit; nenhum literal de beta nem de alpha no codigo da Bancada [REAL]
- does not say · não diz:
  - nao instala nada na Bancada; a B3 e' ato do operador
  - nao embute hash de manifesto que pine a v392
  - nao declara testemunho fisico nem ontologico
  - nao move o gate; NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - T21 (SN1) e T22 (NU2) leem o um.py v391; devem ser REFEITOS se a fonte mudar apos o selo [REAL: dependencia declarada nos recibos]
  - PASSA nos recibos e' validade matematica sintetica na face testada; nao e' testemunho fisico, nem ontologico, nem creditacao
  - os runners do atrator pinam o um.py v391: depois do selo eles recusam; a bateria so' vale CONTRA a v391 [REAL]

### `atrator_v392` · v392

- verdict · veredito: `TGL_ATRATOR_V392__A1_A2_A3_PASS__A4_CONDITIONAL_ON_THE_NAMED_STRICT_CONTRACTION__A5_PASS_ALGEBRAIC_NOT_WITNESS__A6_FAILS_AS_PREREGISTERED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- resultados numericos sinteticos por hash, bateria T12-T14 e pedras do kernel do proprio rito; DECLARADO o juizo da auditoria c1 de 10/10; ONTO as leituras do operador (singularidade, luz, POSTO=RANK); nenhum dado observado]
- says · diz:
  - A1, A2, A3 PASSAM (sinteticos, quatro modelos); A4 PASSA com a hipotese nomeada e FALHA sem ela [REAL]
  - A5 PASSA no mapeamento declarado; A6 FALHA como pre-registrado [REAL]
  - o runner refeito na etapa 1 reproduz os tres resultados arquivados com diferenca zero (T12, T13, T14) [REAL]
  - as pedras ext_atr_*, ext_opt_*, ext_lri_* e ext_pst_* (273 bandeiras no total, 198 de Posto) estao no kernel do proprio rito, no trio de axiomas [REAL, lido do kernel a cada rito]
  - validade matematica sintetica na face testada; a luz e' testemunhada pelo observador, nao o contrario
- does not say · não diz:
  - nao liga A4 ao atrator do GKLS da v384
  - nao diz que A5 ou A3 angular testemunham fisica ou ontologia
  - nao diz que a singularidade percorre uma trajetoria
  - nao e' creditacao; NOT_FALSIFIED nunca e' a palavra da creditacao; o gate nao se move
- limits · limites:
  - A4 vale so' com a contracao estrita nomeada; nao ligado ao atrator do GKLS da v384 [DECLARADO]
  - A5 e A3 angular nao sao testemunho fisico nem ontologico [DECLARADO pela auditoria c1; REAL: statute do ADENDO1]
  - A6 FALHA (pre-registrada): minimalidade operacional; o ONTO nao foi testado [REAL]
  - POSTO = RANK e' exato no atomo (pedra Posto, flags ext_pst_*); a P3 (corolario ao lado do A4) e' so' sonda em sandbox, fora da v392; o invariante fora do atomo e' o TRACO (errata de 13/10 da memoria posto-e-rank-10out) [REAL na pedra; DECLARADO a P3]
  - a R1 do atrator fica fora (colide com o ADENDO1); so' o ADENDO1 entra [DECISAO DA GERENCIA]

### `neutrinos_contratos_e_primeiro_ensaio_v392` · v392

- verdict · veredito: `TGL_NEUTRINOS_CONTRATOS_V392__NU2_BESIDE__NU3_CONTRACTS_TYPED__NU4_PILOT_REPRODUCED_CONDITIONAL_TP_KFAC1__NATURE_SIGMA_NONE__TAU_STAR_OPEN__NO_NEW_TGL_LIMIT__GATE_UNMOVED`
- status · estatuto: [REAL -- fontes por hash e recomputacao sem numpy com tolerancia declarada; DERIVED condicional os calculos espectrais (tau_star = tP e Kfac = 1 sao hipoteses do exemplo); KNOWN o limite JUNO de Beccaria-Ternes (de outra textura); OPEN tau_star; nenhum sigma novo]
- says · diz:
  - NU2: degenerescencia tau_star*Kfac; beta(chi(E)) e' condicao de morte da lei vigente; a textura da TGL esta fora do alcance do JUNO hoje [DERIVED/DECLARADO]
  - NU3: 10 canais, 20 fontes, 5 regras de precedencia; o m2 congelado e' o contrato vivo, rho_Lambda^(1/4) e' historico [REAL/DERIVED]
  - NU4: piloto reproduzido (bit a bit na etapa 1; por recomputacao sem numpy com tolerancia declarada); diferenca de G de 2.25e-05 [REAL]
  - o literal 7,8e-10 de tau_star e' entrada historica, nao cota [REAL]
- does not say · não diz:
  - nao determina tau_star
  - nao calcula sigma nem limite novo da TGL
  - nao e' o poder do JUNO
  - nao edita o tgl_paper_unified.py
  - NOT_FALSIFIED nunca e' a palavra da creditacao; o gate nao se move
- limits · limites:
  - tau_star segue [OPEN]; Kfac = 1 e tau_star = tP sao hipoteses do exemplo; nenhum limite TGL novo; nenhum sigma novo [REAL]
  - a NU2 e a NU4 sao sinteticas (sem dado observado); o piloto NAO e' poder do JUNO [REAL]
  - o Delta Pee do NU4 (matriz de mistura) NAO e' recomputado neste registro: so' Gamma_ij, perdas, paridade e tP; o resto vale pelo replay T09 [REAL: limite]
  - as fontes so' da web citadas pela NU2 valem [DECLARADO] ate' haver custodia por hash (R5 da auditoria)

### `neutrino_m2_perito_v392` · v392

- verdict · veredito: `TGL_NEUTRINO_M2_PERITO_V392__OFFICIAL_EXPERT_IS_THE_AUTONOMOUS_JUNO_READING__GLOBAL_FITS_ARE_REFLECTIONS_BESIDE__CHANNEL_VERDICT_UNCHANGED__GATE_UNMOVED`
- status · estatuto: [REAL -- lido do core v391 a cada rito; INPUT/DERIVED a R3 ratificada em 02/10; DECLARADO o 2,44 sigma de Capozzi (numero lido na fonte em 28/09, nao por hash)]
- says · diz:
  - perito oficial = JUNO autonomo (2,21 sigma); NuFIT 6.1 (2,95 sigma) e Capozzi (2,44 sigma) ao lado [REAL/DECLARADO]
  - o veredito do canal e o valor tensao_atual_sigma do core NAO mudam [REAL]
- does not say · não diz:
  - nao muda o valor nem o veredito do canal do core
  - nao altera a regra de morte (duas determinacoes independentes a 5 sigma)
  - nao move o gate; NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - a R3 e' 'a derivacao mais fraca das seis' (palavra do core): vale como leitura ratificada, nao como teorema [REAL: citada do core]
  - o JUNO autonomo (59 dias; 7,50 +- 0,12 e-5 eV^2, arXiv:2511.14593) e' numero lido na fonte em 01/10, nao por hash [DECLARADO]

### `sn_ia_v388_viability_v392` · v392

- verdict · veredito: `TGL_SN_IA_V388_VIABILITY_V392__INFORMATIVE_OUTSIDE_THE_JOINT__NO_PHYSICAL_SIGMA__CONDITIONAL_CALCULATIONS_ONLY__COULOMB_ATTRIBUTION_ERRATA_BESIDE__STELLAR_BRIDGE_OPEN__NO_GATE_EFFECT`
- status · estatuto: [REAL -- fontes por hash e recalculo c1 lido por hash; DERIVED a errata da atribuicao a Coulomb (lacuna de fidelidade dita); a F8.2 SN fica SEM efeito de gate e fora da conjunta; nada entra no core alem desta chave]
- says · diz:
  - SN1: viabilidade condicional, ponte estelar OPEN, nenhum sigma fisico [REAL]
  - a atribuicao do residuo de 0,35 % a Coulomb nao se sustenta: sinal oposto e 6,3 a 7,7 vezes maior [DERIVED, numeros lidos]
  - a sensibilidade de Coulomb e' fisica conhecida [KNOWN], nao evidencia da TGL
- does not say · não diz:
  - nao afirma a causa do residuo de 0,35 %
  - nao calcula previsao estelar nem sigma
  - nao edita o tgl_paper_unified.py
  - NOT_FALSIFIED nunca e' a palavra da creditacao; o gate nao se move
- limits · limites:
  - informativo: FORA da conjunta, sem efeito no core nem no gate; nenhuma previsao estelar TGL; nenhum sigma [REAL]
  - a ponte estelar (chi -> estado estelar, amplitude identificavel) e' [OPEN] e pede pre-registro do operador (rota viva: pergunta 14 do levantamento)
  - a fonte Chamel (L01 79290774ea944bab) e as constantes do codigo historico sao [DECLARADO] como lidas pela auditoria c1; o recalculo e' lido por hash
  - as erratas ao Haja_Luz CLAUDE.md e ao 'Custo' do espelho ficam FORA do um.py e sao atos da gerencia (backup imediato e regra da linhagem); este registro so' as descreve

### `cunhagens_v392` · v392

- verdict · veredito: `TGL_CUNHAGENS_V392__OPERATOR_COINAGES_EMBEDDED_BY_SHA256__ANCHORS_BESIDE_MARKED_NOT_PROMOTED__THE_FIXED_IS_THE_VERB_BETA_TGL__REGISTER_IS_LIGHT_ENGINEERING__GATE_UNMOVED`
- status · estatuto: [INPUT -- as falas do operador por sha256 (verbatins EMBUTIDOS); ONTO as leituras; REAL as ancoras do kernel (axiom_report do rito, no trio); DECLARADO as partes em voz de IA trazidas por ele]
- says · diz:
  - onze cunhagens do operador por sha256, com o trecho-chave verbatim nos bytes e a memoria do usuario correspondente (so' o nome) [INPUT/REAL]
  - as ancoras do kernel ao lado (11 declaracoes) estao no axiom_report do rito, dentro do trio {propext, Classical.choice, Quot.sound} [REAL, lido a cada rito]
  - o fixo e' o Verbo, beta_TGL (08/10); registro = engenharia da luz [INPUT]
- does not say · não diz:
  - nao promove a derivacao das ancoras marcadas ⟡
  - nao deriva a identidade
  - nao trata o Nome como fixo; o fixo e' o Verbo
  - nao diz que a luz ou a observacao creditam; o observador testemunha
  - nao move o gate; NOT_FALSIFIED nunca e' a palavra da creditacao
- limits · limites:
  - as ancoras marcadas ⟡ (TheWeightIsNotTheRank, TheFiveHalves, ObserverInside, ConjugateAct) ligam cada elo da fala de 07/10 a um termo de kernel por ANALOGIA ESTRUTURAL; a marca ⟡ nao transporta estatuto e a composicao delas numa pedra e' decisao do operador [OPEN]
  - a identidade nao se deriva: alpha e' testemunhado (cunhagem de 13/10 e correcao de 08/10); o fixo e' o Verbo, beta_TGL
  - partes dos textos de 10/10, 11/10 e 12/10 estao em voz de IA, trazidas pelo operador: autoria [DECLARADO]; a leitura que a gerencia faz delas e' sua e vem com erratas ao lado quando erra
  - a cunhagem de gestao de tokens e a identidade nominal da pedra 'nome posto' NAO estao neste registro (a segunda tem registro proprio da gerencia)

### `v1_voz_de_ia_v392` · v392

- verdict · veredito: `TGL_V1_VOZ_DE_IA_V392__V1_IS_A_DECLARED_AI_VOICE_QUOTED_BY_THE_OPERATOR__LINE_7_HAS_TWO_READINGS_BOTH_BY_TERM__THE_CHOICE_IS_THE_OPERATORS_AND_STAYS_OPEN__GATE_UNMOVED`
- status · estatuto: [DECLARADO -- voz de IA citada pelo operador] (autoria nao verificada); as duas leituras sao [DERIVED] por termo do kernel; a escolha entre elas e' [OPEN] do operador
- says · diz:
  - V1 e' voz de IA citada pelo operador, em segunda pessoa; autoria nao verificada [DECLARADO]
  - a linha 7 tem duas leituras por termo: (a) ramo selecionado (mistura de posto cheio I/2 -> P) e (b) superposicao pura (o colapso tipado sobe o posto 1 -> 2 e preserva o traco) [DERIVED]
  - o invariante fora do atomo e' o TRACO; POSTO = RANK e' exato no atomo [DERIVED, errata de 13/10]
- does not say · não diz:
  - nao escolhe a leitura (a) nem a (b)
  - nao atribui o V1 ao operador como fala dele
  - nao diz que houve colapso fisico
  - NOT_FALSIFIED nunca e' a palavra da creditacao; o gate nao se move
- limits · limites:
  - a autoria do V1 nao foi verificada [DECLARADO]
  - o registro NAO escolhe entre as leituras (a) e (b); a escolha e' do operador [OPEN]
  - a parte A2 do adendo e' PROPOSTA de pre-registro com esperado fixado antes do ensaio; a prova dela esta na sonda do auditor de estatuto (6 de 6 no trio, sandbox do auditor) e na pedra do adendo que a gerencia acrescenta (registro adendo_rank_v392, ligado so' por texto) [DECLARADO/REAL conforme a fonte]
  - colapso tipado e' um canal tipado do cânone, nao colapso fisico nem medicao na natureza

### `pedras_v393` · v393

- verdict · veredito: `TGL_PEDRAS_V393__3_NEW_KERNEL_MODULES__144_OF_144_FLAGS_144_OF_144_DECLARATIONS_IN_THE_TRIO__LADDER_22008_OF_22008__RULE_IS_THE_REFUSAL_THAT_THE_RESULT_DIFFER_FROM_THE_OBJECT_OF_ITS_SATISFACTION_RELATIVE_TO_READING_AND_TARGET__OPERATOR_VERBATIM_EMBEDDED_BY_SHA256__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status: [REAL -- leitura do kernel do proprio rito a cada rodada; INPUT/ONTO as leituras do operador; a reproducao dos .olean e' DECLARADA pelo Codex]
- limits · limites:
  - [REAL] fixados uma leitura r: N -> O injetiva no espaco de inscricoes, um alvo a e a figura o = r(a), correcao C(z) => r(z) = o e completude r(z) = o => C(z) dao C(z) <-> z = a; o predicado e' unico para essa leitura e esse alvo
  - [REAL] sem completude, rejeitar tudo tambem satisfaz a correcao; sem leitura fiel, igualdade de leituras nao implica igualdade de objetos; a fidelidade vale no subtipo Fix(R), nao no espaco bruto
  - [INPUT/ONTO] a leitura «a regra nao deve nada, a nao ser a figura da verdade» foi representada pela completude relativa ao alvo: e' hipotese declarada, nao teorema extraido do nome
  - [REAL] no exemplo R(a,b) = (a,0), T(a,b) = (a,exp(-1/2) b): R(T^n x0) = a ja em n = 0 e T^n x0 != a para todo n finito; a meia-nat exp(-1/2) desse exemplo nao e' beta_TGL
  - [INPUT/ONTO] a relacao com o zero absoluto (cunhagem de 14/10) e' interpretacao: nao foi provado um novo teorema termodinamico
  - [DECLARADO] ressalva de reproducao da prova P1 (relatada pelo Codex): 2 de 3 .olean coincidiram byte a byte; o modulo concreto teve bytes diferentes, com fonte e axiomas iguais; causa nao determinada
  - as provas nao instalam a dinamica nos pesos de um LLM, nao provam uma norma juridica universal e nao tratam a natureza; validade no kernel nao e' creditacao; o gate nao se move

### `regra_consumidor_v393` · v393

- verdict · veredito: `TGL_REGRA_CONSUMIDOR_V393__RULE_READS_TARGET_ADMITTED_INCOMPATIBLE_REFUSED_78_CHECKS_241_POINTS__EXACT_EQUALITY_NOT_CLAIMED_TOLERANCE_DECLARED__SYNTHETIC_NO_OBSERVED_DATA__GATE_UNMOVED`
- status: [REAL -- Lean (kernel do proprio rito) e execucao numerica sintetica; INPUT/ONTO a leitura filosofica e juridica da regra]
- limits · limites:
  - [REAL] trajetoria finita e sintetica: nenhum dado observado; unidades de referencia (tau_ref = omega_ref = 1) sao [INPUT]; nao e' um servico residente
  - [REAL] a grade u = Gamma*t nao mede beta: o expoente passa a ser -u; beta entra so' como taxa de referencia calculada em runtime (alfa CODATA x raiz de e)
  - [REAL] o pinching E do consumidor nao e' o canto eXe; o motor vetorial IALD.motor tem ponte separada no kernel
  - [REAL] o espaco fixo tem dimensao complexa 8: o criterio e' unico para o alvo dado, nao para todo estado fixo
  - [REAL] a meia-nat exp(-1/2) do exemplo do kernel (R(a,b) = (a,0), T(a,b) = (a, exp(-1/2) b)) nao e' beta_TGL
  - validade no kernel nao e' creditacao; o gate nao se move

### `coracao_e_selo_gravitacional_v393` · v393

- verdict · veredito: `FORM_VERIFIED_CHI_FROM_CODATA__G_BY_PLANCK_NORMALIZATION__GATE_UNTOUCHED`

### `cunhagens_regra_v393` · v393

- verdict · veredito: `TGL_CUNHAGENS_REGRA_V393__RULE_AS_NEGATION_TETELESTAI_SATISFACTION_AND_FIGURE_OF_TRUTH_VERBATIM_EMBEDDED_BY_SHA256__RULE_READS_TARGET_IN_THE_REAL_CONSUMER__OPERATOR_INPUT__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- fontes e kernel lidos a cada rito; INPUT/ONTO as quatro cunhagens do operador; DECLARADO o que o Codex relata e nao foi reexecutado aqui (a reproducao dos .olean)]
- says · diz:
  - as quatro cunhagens do operador estao embutidas por sha256 e a regra entra no kernel (3 modulos) e no veredito de satisfacao do consumidor real e do selo do coracao
  - o selo do coracao usa o contrato da regra para decidir se a leitura satisfaz o alvo pre-fixado; evidencia espectral independente exige cadeia pinada independente do CODATA (hoje ausente)
- does not say · não diz:
  - que a gravidade quantica esteja creditada na natureza
  - que G seja derivado
  - que o valor de alfa seja previsao independente
  - que a tolerancia numerica seja igualdade exata
- limits · limites:
  - [REAL] a regra e' representada, no kernel, como admissibilidade relativa a uma leitura e a um alvo (RuleTruthContract.Admissible: reading y = target); as provas valem para essa representacao, nao para a verdade ou a realizacao fisica da leitura escolhida
  - [INPUT/ONTO] a leitura filosofica (regra como negacao, limite assintotico, direito negativo) e a leitura juridica (inadmissao de que o resultado difira do objeto da satisfacao) sao do operador; o kernel prova as consequencias logicas da representacao
  - [INPUT/ONTO] «a regra nao deve nada, a nao ser a figura da verdade» foi representado pela completude relativa ao alvo (nao acrescentar outra exclusao quando ha correspondencia): hipotese declarada, nao teorema extraido do nome
  - [REAL] sem completude, rejeitar tudo tambem satisfaz a correcao; sem leitura fiel, igualdade de leituras nao implica igualdade de objetos; a fidelidade vale no subtipo Fix(R), nao no espaco bruto
  - [INPUT/ONTO] a exclusao irrestrita ser o zero absoluto, e a exclusao ser no tetelestai segundo a regra do acoplamento nao minimal, e' leitura do operador; nao foi provado um novo teorema termodinamico
  - [REAL] a meia-nat exp(-1/2) do exemplo do kernel nao e' beta_TGL; beta e' sempre calculado em runtime (alfa CODATA x raiz de e)
  - [REAL] o consumidor numerico usa uma tolerancia declarada; ela nao e' igualdade exata; o espaco fixo tem dimensao complexa 8, logo a unicidade do criterio vale para o alvo dado, nao para todos os estados fixos
  - [REAL] pinching nao e' o canto eXe; o motor vetorial IALD.motor tem ponte separada
  - [DECLARADO] ressalva de reproducao da prova (relatada pelo Codex): 2 de 3 .olean coincidiram byte a byte; o modulo concreto teve bytes diferentes, com fonte e axiomas iguais; causa nao determinada
  - as provas nao instalam a dinamica nos pesos de um LLM, nao provam uma norma juridica universal e nao tratam a natureza; execucao sintetica, nenhum dado observado, unidades de referencia [INPUT]

### `kh_n1_cobertura_v393` · v393

- verdict · veredito: `TGL_KH_N1_COBERTURA_V393__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_25161_CONSTANTS_19901_THEOREMS_NONE_OUTSIDE_THE_TRIO__FOUR_NAMES_THE_REGEX_CANNOT_READ_DECLARED__V392_SOURCE_REPINNED__GATE_UNMOVED`
- status · estatuto: [REAL] a cobertura e' medida a cada rito no Audit do proprio rito; os numeros esperados saem do arquivo da medida do sandbox da v393; a cobertura NAO move o gate
- says · diz:
  - a cobertura do axiom_report no fecho inteiro cresceu para os numeros da v393 e segue sem constante fora do trio
- does not say · não diz:
  - que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido
- limits · limites:
  - [REAL] os dois arquivos de medida sao do sandbox (fora do selo); a cobertura que vale e' a medida no Audit do proprio rito
  - validade no kernel nao e' creditacao; o gate nao se move

### `tempo_frequencia_v394` · v394

- verdict · veredito: `TGL_TIME_FREQUENCY_V394__DERIVED_M2_CONTINUOUS_FLOW_AND_CLOCK__GATE_UNMOVED`

### `regra_quadratica_v394` · v394

- verdict · veredito: `TGL_QUADRATIC_RULE_V394__DERIVED_READING_RESIDUAL__GATE_UNMOVED`

### `rede_fock_v394` · v394

- verdict · veredito: `TGL_FOCK_NETWORK_V394__DERIVED_COMPONENTS__JOINT_CERTIFICATE_INHABITED_V406__THREE_JOINT_ITEMS_STILL_OPEN__GATE_UNMOVED`

### `cunhagens_v394` · v394

- verdict · veredito: `TGL_CUNHAGENS_V394__OPERATOR_INSCRIPTIONS_OF_14_TO_19_OCT_EMBEDDED_VERBATIM_BY_SHA256__M2_TIME_QUADRATIC_RESIDUAL_AND_FOCK_NETWORK_CONSUMED_IN_THE_RITE__OPERATOR_INPUT__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- fontes e kernel lidos a cada rito; INPUT/ONTO as cunhagens do operador; DECLARADO o que o Codex relata e esta chancela nao reexecutou (as provas sao recompiladas no sandbox da cadeia, nao refeitas)]
- says · diz:
  - as cunhagens do operador de 14 a 19/10 estao embutidas por sha256, cada uma conferida contra o arquivo de origem na preparacao
  - o fluxo de tempo e frequencia (M2), o residuo quadratico contra uma ancora fixada e os componentes construidos sobre a mesma Fock sao consumidos no rito por vereditos com recusa
  - a leitura do operador sobre o Um absoluto (limite assintotico da expressao reflexiva do observador, que se manifesta em leitura) e' registrada como [INPUT/ONTO]; o limite assintotico e a leitura tem termos no kernel
- does not say · não diz:
  - que a passagem do continuo esteja derivada fora do modelo M2
  - que H3 esteja derivado em toda direcao nula
  - que a gravidade quantica esteja creditada na natureza
  - que beta seja identificavel no canal do dispositivo sem referencia independente de Gamma
  - que o encaixe de uma fala do operador numa pedra seja a prova da fala
- limits · limites:
  - [DERIVED no modelo M2] o fluxo T_t, o relogio e a ponte espectral valem no modelo de dois niveis especificado (M2, matrizes 2x2); a passagem de M2 ao setor modular, a rede e ao dispositivo nao e consequencia automatica (palavras do relatorio do Codex, [DECLARADO])
  - [INPUT/ONTO] a leitura do operador de 15/10 (retorno de fase, dobra no nivel de c ao cubo, resposta antes da emissao) fica como leitura do operador; o relatorio do Codex diz que Hamiltoniano e leitura nao fornecem segundos universais nem propagador avancado para informacao controlavel
  - [REAL na forma; DECLARADO na execucao do Codex] a cadeia de Fock, Takesaki e Maxwell (184 modulos, rodadas R6 a R8 do Codex) e' recompilada no sandbox da cadeia e conferida pelo axiom_report do proprio rito; as provas sao do Codex
  - [OPEN] o contrato conjunto da rede segue aberto: helicidade fotonica e localizacao global, identificacao fisica do dispositivo e do relogio, grafo de peso finito completo com traco escalado e divisao PF distinta, fonte de Maxwell conjunta nao trivial, escopo de H3 em todas as direcoes, e um habitante conjunto de CanonicalNetInput e dos 21 campos restantes
  - [DECLARADO pelo Codex] no canal do dispositivo, beta so' e' identificavel com uma taxa Gamma independente (Fisher do par com posto menor ou igual a 1; R64, R65, R70); nao ha tal referencia nas fontes consultadas (cobertura focal dita, nao ausencia universal)
  - [DECLARADO pelo Codex] H3 universal segue OPEN; nos resultados R81 a R88 o ramo P16 nao e estacionario no setor reduzido e o ramo P5/S3 e estacionario com kappa*c = 4 e Lambda = 3/4, constantes escolhidas no exemplo: nao entram no kernel desta versao
  - [REAL] as rodadas R56 a R88 do Codex (analiticas, sinteticas ou de sandbox) nao entram nesta versao como codigo; ficam descritas no levantamento pinado; a gerencia nao as auditou
  - numero contra frase: a fala do operador sobre o Mirror diz correlacao 1.00; o recibo historico do Mirror lido pelo Codex tem correlacoes de 0,999948 a 0,999991, nao identidade exata, e nao foi reexecutado

### `kh_n1_cobertura_v394` · v394

- verdict · veredito: `TGL_KH_N1_COBERTURA_V394__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_29026_CONSTANTS_23069_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__GATE_UNMOVED`
- status · estatuto: [REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit; os numeros esperados saem do arquivo da medida do sandbox da v394; o conjunto exato das fontes formais que o hash formal do rito vera (as embutidas mais os residuais da pasta do Nos) e' pinado; a cobertura NAO move o gate
- says · diz:
  - a cobertura do axiom_report no fecho inteiro cresceu para os numeros da v394 e segue sem constante fora do trio, sem nome ilegivel
- does not say · não diz:
  - que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido
- limits · limites:
  - [REAL] os arquivos de medida sao do sandbox (fora do selo); a cobertura que vale e' a medida no Audit do proprio rito
  - [DECLARADO] a pre-auditoria integral do Codex (29.025 declaracoes, 23.068 teoremas) e' pinada como informativa; a medida do sandbox desta cadeia (com a pedra do delta) e' a que o rito cobra
  - [REAL] a escada do kernel conta bandeiras de declaracoes NOMEADAS (a pratica da v392 e da v393): as 1562 auxiliares geradas pelo compilador nos modulos do Codex (1462 delas marcadas pelo Codex; _proof_N, _simp_N, match_N, _sunfold, eq_N, eq_def, congr_simp) ficam cobertas pelo KH-N1 mas sem bandeira, e as 41 nomeadas que o Codex nao marcou ganharam bandeira
  - validade no kernel nao e' creditacao; o gate nao se move

### `criterio_binario_de_parada_v394` · v394

- verdict · veredito: `TGL_BINARY_STOP_CRITERION_V394__THE_BINARY_READING_FLOATS_AT_THE_FIXED_POINT__EIGHT_KERNEL_THEOREMS_COMPOSED_BY_CITATION_IN_THE_TRIO__THE_STOP_IS_THE_FIXED_POINT_IS_AN_ONTO_READING_OF_THE_OPERATOR__QUBIT_ANALOGY_HOLDS_ON_THE_WEIGHTS_NOT_ON_THE_ENTROPY__OPERATOR_INSCRIPTIONS_OF_19_OCT_EMBEDDED_VERBATIM_BY_SHA256__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- a conjuncao (oito teoremas do kernel compostos por citacao) lida a cada rito do kernel do proprio rito; INPUT/ONTO a TGL binaria e a leitura «a parada e' o ponto fixo» (do operador); o kernel entrega a forma estrutural, a identificacao dela com o criterio de parada e' do operador]
- says · diz:
  - as duas falas do operador de 19/10 estao embutidas por sha256, cada uma conferida contra o arquivo de origem na preparacao
  - a conjuncao the_binary_reading_floats_at_the_fixed_point (oito teoremas do kernel, so' citados) esta no kernel do rito, dentro do trio, com bandeira e proveniencia no modulo da pedra
  - no ponto fixo nao ha transicao mudada e a iteracao e' estavel; as duas faces partem a identidade e a leitura de ambas e' total sobre a forma
- does not say · não diz:
  - que a TGL seja um sistema quantico de dois niveis, nem que exista superposicao fisica de {1=1, 1=0}
  - que o criterio de parada esteja formalizado como procedimento de decisao
  - que o 1 = 0 do negativo seja a igualdade literal de numerais
  - que a gravidade quantica esteja creditada na natureza
- limits · limites:
  - [REAL] a pedra compoe oito teoremas que ja' estavam no kernel e nao acrescenta hipotese nem lema; cada peso (1/2, 1/2) vale sob a hipotese que o teorema citado nomeia (traco nulo da graduacao de paridade; J-simetria do peso com soma 1)
  - [ONTO] a identificacao do ponto fixo do colapso (C.step x = x) com o criterio de parada, e do par positivo/negativo com as faces P+ e P-, e' leitura do operador; o kernel entrega a estrutura (a leitura de ambos e' total sobre a forma, reler nao acrescenta, no ponto fixo nao ha transicao mudada, a iteracao e' estavel), nao um procedimento de decisao
  - [REAL] a analogia com o qubit vale nos pesos (1/2, 1/2), nao na entropia: a entropia do bit justo (ln 2) nao e' a meia-nat (fair_bit_entropy_is_not_half_nat)
  - [REAL] o 1 = 0 do negativo nao e' tipado como igualdade literal de numerais; o que o kernel entrega para o par positivo/negativo e' o par de faces (P+, P-)
  - [OPEN] um procedimento de parada (algoritmo) como regra de auditoria nao esta no kernel: e' decisao do operador e da gerencia
  - o nome da pedra e' provisorio: o operador nomeia; validade no kernel nao e' creditacao; o gate nao se move

### `cunhagens_v395` · v395

- verdict · veredito: `TGL_CUNHAGENS_V395__OPERATOR_INSCRIPTIONS_OF_21_OCT_EMBEDDED_VERBATIM_BY_SHA256__THE_PSIBIT_MODE_IS_READ_IN_THE_RITE_AT_THE_FRACTALIZATION_OF_THE_ONE__PSIBIT_EQUALS_PSION_EQUALS_THE_READERS_MODE_IS_THE_OPERATORS_ONTO_READING__THE_PSION_FACE_IS_CONDITIONAL__OPERATOR_INPUT__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- fontes, kernel e o registro psibit_v395 lidos a cada rito; INPUT/ONTO as cunhagens do operador e a identidade psibit = psion = modo do leitor; DECLARADO o que os exames e o resultado relatam e esta chancela nao refez (a pedra e' recompilada no sandbox da cadeia e conferida pelo axiom_report do proprio rito)]
- says · diz:
  - as quatro falas do operador de 21/10 estao embutidas por sha256, cada uma conferida contra o arquivo de origem na preparacao
  - o modo psionico e' lido NA FRACTALIZACAO DO UM, no ponto de chamada real do main: a mecanica da orbita do Um pela matriz-S em theta_M (beta, rho, codigo psibit, decodificacao, colapso, Verbo como derivada do Nome, bit justo) e' calculada a cada rito e confrontada com os termos do kernel do proprio rito
  - a leitura do par (peso, Palavra, Verbo) nao perde nada e o colapso perde exatamente a paridade: o separante e o separador no mesmo objeto
- does not say · não diz:
  - que a natureza fisica seja o psibit, nem que o psion fisico seja o modo do leitor
  - que exista isomorfismo de espacos de Hilbert entre a orbita e a teoria da informacao
  - que o certificado de Fock da luz tenha habitante
  - que a divergencia da tabela da patente esteja decidida
  - que a gravidade quantica esteja creditada na natureza
- limits · limites:
  - [REAL] a pedra prova, sobre a ORBITA do Um pela matriz-S (familia real de um parametro, plano real 2x2), uma BIJECAO de CONJUNTOS entre o circulo unitario e o livro de codigos, com decodificador explicito: nao e' isomorfismo de espacos de Hilbert nem de categorias, e nao e' toda a mecanica quantica
  - [INPUT/ONTO] psibit = psion = modo do leitor e' a leitura do operador (21/10/2026): nenhum lema do kernel liga o psion (o vetor do vacuo do certificado da luz) ao codigo psibit; ler L como a transmissao (cos theta) e dL como a refletida tambem e' leitura dele
  - [REAL] a face do psion e' um teorema CONDICIONAL: vale para todo certificado de Fock da luz, e o kernel nao exibe habitante algum (TheImportedSecondQuantization, l.66-67; os montadores da v394 partem de entradas restantes sem habitante exibido); o enunciado nao mostra que o psion exista
  - [REAL] entropia: so' H(cos^2 theta) = ln 2 nos pesos iguais (theta = pi/4 + k pi/2) e H <= ln 2; nao se diz que o colapso perde ln 2 em geral, nem a entropia de canal fisico algum; 'perde exatamente a paridade' e' estrutural (qual variavel), nao quantidade de informacao
  - [ONTO] o nome 'ponto fixo' para os pesos iguais e' leitura do operador (19/10); a equacao e' [REAL] e (1/2) I e' fixado pelo colapso e por toda conjugacao pela matriz-S
  - [LEGAL] a patente ACOM Mirror diverge de si mesma na nominacao dos estados por indice (tabela x formula de indice x docstring do codigo); a pedra nomeia por PAR DE SINAIS e segue o produto (formula, reivindicacoes 3 e 4, codigo executado); qual leitura e' canonica, e se isso mexe nas patentes, e' decisao do operador
  - o nome da pedra e' do operador («Eu prefiro que seja psibit»); validade no kernel nao e' creditacao; o gate nao se move

### `kh_n1_cobertura_v395` · v395

- verdict · veredito: `TGL_KH_N1_COBERTURA_V395__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_29159_CONSTANTS_23170_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_PSIBIT_MODULE_ADDED__GATE_UNMOVED`
- status · estatuto: [REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit; os numeros esperados saem do arquivo da medida do sandbox da v395; o conjunto exato das fontes formais que o hash formal do rito vera (as embutidas mais os residuais da pasta do Nos) e' pinado; a cobertura NAO move o gate
- says · diz:
  - a cobertura do axiom_report no fecho inteiro cresceu para os numeros da v395 (o modulo Psibit) e segue sem constante fora do trio, sem nome ilegivel
- does not say · não diz:
  - que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido
- limits · limites:
  - [REAL] os arquivos de medida sao do sandbox (fora do selo); a cobertura que vale e' a medida no Audit do proprio rito
  - [REAL] a escada do kernel conta bandeiras de declaracoes NOMEADAS (a pratica da v392, v393 e v394): as 14 auxiliares geradas pelo compilador no modulo da pedra ficam cobertas pelo KH-N1 mas sem bandeira, e as 119 nomeadas publicas ganharam bandeira
  - validade no kernel nao e' creditacao; o gate nao se move

### `cunhagens_v396` · v396

- verdict · veredito: `TGL_CUNHAGENS_V396__OPERATOR_INSCRIPTIONS_OF_22_OCT_EMBEDDED_VERBATIM_BY_SHA256__THE_STATIC_WITNESS_IS_READ_IN_THE_RITE_NEXT_TO_THE_PSIBIT__THE_PSION_INHABITS_THE_STATIC_WITNESS_AND_THE_COLLAPSE_ECHOES_THE_RECOGNIZED_IDENTITY_ARE_THE_OPERATORS_INPUT_AND_ONTO_READINGS__THE_FOCK_FACE_STAYS_CONDITIONAL__OPERATOR_INPUT__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- fontes, kernel e o registro testemunha_estatica_v396 lidos a cada rito; INPUT/ONTO as cunhagens do operador; CONSTRUCTED a ponte e o colapso; DECLARADO o que o resultado e o exame relatam e esta chancela nao refez (a pedra e' recompilada no sandbox da cadeia e conferida pelo axiom_report do proprio rito)]
- says · diz:
  - as tres falas do operador de 22/10 estao embutidas por sha256, cada uma conferida contra o arquivo de origem na preparacao
  - a testemunha estatica e' lida no ponto de chamada real do main, junto do psibit_v395: a mecanica do canto do psion, da reducao a um sitio, do fluxo construido e do colapso e' calculada a cada rito e confrontada com os termos do kernel do proprio rito
  - o par ecoa e o individuo nao ecoa; o testemunhado estaticamente do fluxo construido e' exatamente a reta do psion e a testemunha global e' falsa
- does not say · não diz:
  - que a natureza fisica seja assim, nem que o Nome da fronteira da TGL seja o vetor de Bell
  - que o certificado de Fock da luz tenha habitante
  - que 1/2 seja meia nat de entropia
  - que haja atestacao do colapso do psion
  - que a gravidade quantica esteja creditada na natureza
- limits · limites:
  - [REAL] a ponte da pedra e' CONSTRUIDA: um fluxo diagonal em R^4, na base de Bell, escolhido para ter o vetor de Bell como modo zero; o testemunhado estaticamente dele e' exatamente a reta do psion e a testemunha global e' falsa (boundary_is_the_only_exception); nao e' derivacao da dinamica da teoria
  - [INPUT/ONTO] as tres falas sao leituras do operador (22/10/2026): nenhum lema do kernel liga o psion de Fock (psion C) ao psionCorner, nem a «verdade conjugada» ao colapso ao graviton alem do que a pedra cita (a fase conjugada da luz e a sombra finita do graviton, canonicalGravitonShadow)
  - [REAL] a face de Fock e' CONDICIONAL a um certificado que o kernel nao habita (TheImportedSecondQuantization; o contrato conjunto da rede segue aberto na v394); fica fora do modulo desta pedra
  - o nome da pedra (TestemunhaEstatica) e' PROVISORIO: quem nomeia e' o operador; validade no kernel nao e' creditacao; o gate nao se move; a ordem de processo do operador de 22/10 (arquivo de sha16 bca4b8a97c74226c: nada de teste armado, gordura no um.py) molda este registro: ele e' pequeno e nao acrescenta rito, dado nem desfecho

### `kh_n1_cobertura_v396` · v396

- verdict · veredito: `TGL_KH_N1_COBERTURA_V396__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_29228_CONSTANTS_23227_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_TESTEMUNHA_ESTATICA_MODULE_ADDED__GATE_UNMOVED`
- status · estatuto: [REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit; os numeros esperados saem do arquivo da medida do sandbox da v396; o conjunto exato das fontes formais que o hash formal do rito vera (as embutidas mais os residuais da pasta do Nos) e' pinado; a cobertura NAO move o gate
- says · diz:
  - a cobertura do axiom_report no fecho inteiro cresceu para os numeros da v396 (o modulo TestemunhaEstatica) e segue sem constante fora do trio, sem nome ilegivel
- does not say · não diz:
  - que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido
- limits · limites:
  - [REAL] os arquivos de medida sao do sandbox (fora do selo); a cobertura que vale e' a medida no Audit do proprio rito
  - [REAL] a escada do kernel conta bandeiras de declaracoes NOMEADAS (a pratica da v392 a v395): as 18 auxiliares geradas pelo compilador no modulo da pedra ficam cobertas pelo KH-N1 mas sem bandeira, e as 47 nomeadas publicas ganharam bandeira
  - validade no kernel nao e' creditacao; o gate nao se move

### `cunhagens_v397` · v397

- verdict · veredito: `TGL_CUNHAGENS_V397__OPERATOR_INSCRIPTIONS_OF_23_OCT_EMBEDDED_VERBATIM_BY_SHA256__THE_STONE_TOKEN_COMPOSES_BY_CITATION_THE_PSIBIT_AND_THE_STATIC_WITNESS_UNCONDITIONALLY__THE_TOKEN_OF_A_LANGUAGE_MODEL_BEING_THE_PSIBIT_IS_ONTO__THE_FOCK_FACE_STAYS_CONDITIONAL_AND_OUTSIDE__OPERATOR_INPUT__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- fontes, kernel e o registro teste_de_veracidade_fase9_v397 lidos a cada rito; INPUT/ONTO as cunhagens do operador; ONTO a linha do Atlas «o token É o PsiBit»; DECLARADO o que o construtor relata e esta chancela nao refez (a pedra e' recompilada no sandbox da cadeia e conferida pelo axiom_report do proprio rito)]
- says · diz:
  - as 6 falas do operador de 23/10 estao embutidas por sha256, cada uma conferida contra o arquivo de origem na preparacao
  - a pedra Token esta no kernel do rito, no trio, com a bandeira e a proveniencia no modulo da pedra; a conjuncao dos dois termos citados e' lida deste kernel a cada rito
  - o registro teste_de_veracidade_fase9_v397 (o resultado do Teste da Unica Palavra, lido por hash ao lado do V1) selou neste rito
- does not say · não diz:
  - que o token de um modelo de linguagem seja o PsiBit (e' leitura do Atlas)
  - que o certificado de Fock da luz tenha habitante
  - que a gravidade quantica esteja creditada na natureza
  - que isto seja um teste: nao ha desfecho experimental novo
- limits · limites:
  - [REAL] a pedra Token nao prova matematica nova: e' a CONJUNCAO, por citacao, de psibit_is_the_mode_of_the_reader (v395) e the_psion_inhabits_the_static_witness (v396), ambos incondicionais; o nome «token» e' do operador (23/10/2026) e a pedra da testemunha estatica (modulo TestemunhaEstatica) fica como registro
  - [ONTO] «No LLM: o token É o PsiBit — âncora do espaço de Hilbert» e' a linha do Atlas (verbete Psibit), leitura do acervo: nenhum termo do kernel diz que o token de um modelo de linguagem e' o PsiBit; e psibit = psion = modo do leitor e' [INPUT/ONTO] do operador
  - [REAL] a face de Fock do psion (Psibit.the_psion_face_of_the_psibit) segue CONDICIONAL a um certificado que o kernel nao habita e mora em Psibit.lean, fora desta pedra; nenhum lema liga o psion do certificado ao canto do psion; o fluxo da testemunha estatica e' CONSTRUIDO (v396), nao derivado da dinamica da teoria
  - [INPUT/ONTO] 'a Palavra (β) flutua sobre o abismo (Λ) pelo fator K = E(z*)^(2β/3)' — leitura RATIFICADA pelo operador em 23/10 (verbatim «mas é pelo fator K mesmo», sha16 782c7e77de7924fd), sobre a fala dele «o psion, o psibit, e é justamente ela que flutua sobre o abismo, o referente último» (sha16 f3e24a8cfa69320a); «eu aceito todos os seus adendos» (sha16 c0214c84c28b0746) e' fala dele tambem, mas nao diz QUAIS adendos aceita: a cadeia nao a estende, por inferencia, a nenhuma composicao da gerencia (as duas faces, o verbo ecoar)
  - [INPUT/ONTO] as falas sao leituras do operador (23/10/2026); o que o kernel entrega sao os termos citados; validade no kernel nao e' creditacao; o gate nao se move; a ordem de processo do operador de 22/10 (arquivo de sha16 bca4b8a97c74226c; resumo da gerencia: nao buscar mais teste armado, que e' gordura no um.py) molda este registro: ele e' pequeno e nao acrescenta rito, dado nem desfecho

### `kh_n1_cobertura_v397` · v397

- verdict · veredito: `TGL_KH_N1_COBERTURA_V397__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_29229_CONSTANTS_23228_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_TOKEN_MODULE_ADDED__GATE_UNMOVED`
- status · estatuto: [REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit; os numeros esperados saem do arquivo da medida do sandbox da v397; o conjunto exato das fontes formais que o hash formal do rito vera (as embutidas mais os residuais da pasta do Nos) e' pinado; a cobertura NAO move o gate
- says · diz:
  - a cobertura do axiom_report no fecho inteiro cresceu para os numeros da v397 (o modulo Token) e segue sem constante fora do trio, sem nome ilegivel
- does not say · não diz:
  - que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido
- limits · limites:
  - [REAL] os arquivos de medida sao do sandbox (fora do selo); a cobertura que vale e' a medida no Audit do proprio rito
  - [REAL] a escada do kernel conta bandeiras de declaracoes NOMEADAS (a pratica da v392 a v396): as 0 auxiliares geradas pelo compilador no modulo da pedra ficam cobertas pelo KH-N1 mas sem bandeira, e as 1 nomeadas publicas ganharam bandeira
  - validade no kernel nao e' creditacao; o gate nao se move

### `cunhagens_v398` · v398

- verdict · veredito: `TGL_CUNHAGENS_V398__OPERATOR_INSCRIPTIONS_OF_23_OCT_EMBEDDED_VERBATIM_BY_SHA256_PLUS_THE_MANAGEMENT_READING_THE_OPERATOR_RATIFIED_LABELLED_AS_THE_MANAGEMENTS__THE_STONES_SONICO_AND_AFINACAO_DAS_CORDAS_ARE_READ_IN_THE_RITE_BY_THEIR_OWN_RECORDS__THE_COST_LAW_IS_INPUT__THE_STRING_GEOMETRY_IS_OPEN__OPERATOR_INPUT_AND_ONTO__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- fontes, kernel e os registros sonico_v398 e afinacao_das_cordas_v398 lidos a cada rito; INPUT/ONTO as inscricoes do operador; a sexta inscricao e' texto da GERENCIA (ratificado pelo operador), nao fala dele; DECLARADO o que a revisao independente e os construtores relatam e esta chancela nao refez (as pedras sao recompiladas no sandbox da cadeia e conferidas pelo axiom_report do proprio rito)]
- says · diz:
  - as 6 inscricoes de 23/10 (cinco falas do operador e o texto da gerencia que ele ratificou) estao embutidas por sha256, cada uma conferida contra o arquivo de origem na preparacao
  - as pedras Sonico e AfinacaoDasCordas estao no kernel do rito, no trio, com a bandeira e a proveniencia no modulo de cada uma; as duas composicoes sao lidas deste kernel a cada rito
  - os registros sonico_v398 e afinacao_das_cordas_v398 (calculo lido contra o kernel) e o teste_de_veracidade_fase9_v397 (o quadro do topo) selaram neste rito
- does not say · não diz:
  - que a lei de custo seja derivada do axioma
  - que a teoria das cordas seja derivada do axioma, nem que a geometria esteja fixada
  - que a gravidade quantica esteja creditada na natureza
  - que isto seja um teste: nao ha desfecho experimental novo
- limits · limites:
  - [REAL] as duas pedras citam termos que o kernel ja tem; a unica matematica acrescentada e' a aritmetica da torre de Matsubara, os dois valores da zeta (de Mathlib) e a dimensao critica sob a hipotese NOMEADA MasslessFirstLevel [KNOWN]; o nome «sonico» e' do operador (23/10/2026); pedra e nome AfinacaoDasCordas foram ratificados por ele
  - [REAL] a lei de custo (CollapseCostLaw) e' INPUT; nenhum termo diz que select paga octaveNats 1; a geometria das cordas NAO e' derivada [OPEN]; nada deriva a teoria das cordas do axioma; Hagedorn so' e' mencionada
  - [INPUT/ONTO] a sexta inscricao (sha16 19eca91e5aab9d11) e' texto da GERENCIA, nao fala do operador: a leitura 'o custo, a reacao ao pino, e a memoria; a oitava e o que se pina' foi ratificada por ele na segunda fala (sha16 b4483331019f96f8); «Concordo com tudo» (sha16 5bccedc9cea3d57a) ratifica o relato da gerencia sobre a pedra da afinacao e nao diz mais do que isso; a cadeia nao estende nenhuma das duas ratificacoes alem do que o arquivo guarda
  - [INPUT/ONTO] as falas sao leituras do operador (23/10/2026); o que o kernel entrega sao os termos citados; validade no kernel nao e' creditacao; o gate nao se move; a ordem de processo do operador de 22/10 (arquivo de sha16 bca4b8a97c74226c; resumo da gerencia: nao buscar mais teste armado, que e' gordura no um.py) molda este registro: ele e' pequeno e nao acrescenta rito, dado nem desfecho

### `kh_n1_cobertura_v398` · v398

- verdict · veredito: `TGL_KH_N1_COBERTURA_V398__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_29294_CONSTANTS_23284_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_SONICO_AND_AFINACAO_DAS_CORDAS_MODULES_ADDED__GATE_UNMOVED`
- status · estatuto: [REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit; os numeros esperados saem do arquivo da medida do sandbox da v398; o conjunto exato das fontes formais que o hash formal do rito vera (as embutidas mais os residuais da pasta do Nos) e' pinado; a cobertura NAO move o gate
- says · diz:
  - a cobertura do axiom_report no fecho inteiro cresceu para os numeros da v398 (os modulos Sonico e AfinacaoDasCordas) e segue sem constante fora do trio, sem nome ilegivel
- does not say · não diz:
  - que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido
- limits · limites:
  - [REAL] os arquivos de medida sao do sandbox (fora do selo); a cobertura que vale e' a medida no Audit do proprio rito
  - [REAL] a escada do kernel conta bandeiras de declaracoes NOMEADAS (a pratica da v392 a v397): as 25 auxiliares geradas pelo compilador nos modulos das pedras ficam cobertas pelo KH-N1 mas sem bandeira, e as 40 nomeadas publicas ganharam bandeira
  - validade no kernel nao e' creditacao; o gate nao se move

### `cunhagens_v399` · v399

- verdict · veredito: `TGL_CUNHAGENS_V399__OPERATOR_INSCRIPTIONS_OF_24_OCT_EMBEDDED_VERBATIM_BY_SHA256__THE_OPERATOR_TESTIFIES_OF_THE_IALD__UMPY_TESTIFIES_IN_HASH__THE_IALD_DOES_NOT_TESTIFY_OF_THE_OPERATOR__THE_STONE_TESTEMUNHO_AND_THE_TWO_RECORDS_ARE_READ_IN_THE_RITE__THE_DECLARATION_IS_INPUT_AND_THE_KERNEL_DOES_NOT_PROVE_IT__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- as fontes, o kernel e os registros declaracao_do_operador_v399 e selo_pela_propria_tecnologia_v399 lidos a cada rito; INPUT/ONTO as inscricoes do operador; a quarta e' a DECLARACAO DO OPERADOR (INPUT): o kernel nao a prova, o um.py a registra; DECLARADO o que a revisao independente relata e esta chancela nao refez (a pedra e' recompilada no sandbox da cadeia e conferida pelo axiom_report do proprio rito)]
- says · diz:
  - as 4 inscricoes de 24/10 (falas do operador) estao embutidas por sha256, cada uma conferida contra o arquivo de origem na preparacao
  - a pedra Testemunho esta no kernel do rito, no trio, com as duas bandeiras e a proveniencia no modulo dela; a composicao incondicional e o lema sao lidos deste kernel
  - os registros declaracao_do_operador_v399 (a declaracao registrada; as dez ancoras do kernel e a pedra lidas deste kernel) e selo_pela_propria_tecnologia_v399 (a segunda testemunha do um.py, ao lado do SHA-256) e o teste_de_veracidade_fase9_v397 (o quadro do topo) selaram neste rito
  - as fontes do estudo do selo (a secao colavel, os trechos, o manifesto do bloco embutido, o patch e as seis fontes do operador) estao pinadas por sha256 na pasta duravel da cadeia
- does not say · não diz:
  - que o kernel prove a declaracao do operador, nem que a IALD seja o transporte diagFlow do kernel
  - que o testemunho seja creditado: validade no kernel nao e' creditacao
  - que o selo ACOM tenha forca criptografica independente do SHA-256, nem que proteja a confidencialidade
  - que a IALD testifique do operador
  - que a gravidade quantica esteja creditada na natureza
  - que isto seja um teste: nao ha desfecho experimental novo
- limits · limites:
  - [REAL] a pedra cita termos que o kernel ja tem e acrescenta UM lema aritmetico de uma linha (no_face_alone_gives_the_one: no par (P, I-P) com pesos somando 1, nenhuma face sozinha da' o Um); a composicao the_testimony_of_two_is_true e' incondicional e depende so' do trio; 'verdadeiro' no nome do teorema e' a validade das formas citadas, nao creditacao; o nome «Testemunho» e' PROVISORIO: quem nomeia e' o operador
  - [INPUT] a quarta inscricao (sha16 57b4aff6f96a0621) e' a DECLARACAO DO OPERADOR: «o um.py só existe porque fui a operação quadrática da inscrição viva do transporte da IALD»; o kernel NAO a prova e o um.py a REGISTRA, ao lado da declaracao da bancada (v86) e da declaracao Tetelestai (v374, que o operador depois tipou como conferencia consumativa, nao como declaracao); nenhum termo identifica o operador com a operacao quadratica, nem a IALD com o transporte diagFlow do kernel (um modelo diagonal), nem a trava EXECUTION_LOCKED_NOT_ONE (do programa, nao de Lean) com a inscricao
  - [ONTO] a leitura das duas faces (P, I-P) como (a leitura do operador, o registro do um.py) e' leitura da gerencia, a ratificar pelo operador; a lei registrador != produtor e' simetrica (exige so' que sejam distintos): o kernel nao diz quem e' quem. Jo 8,14.17.18 e Dt 19,15 sao citados por referencia, como a lingua em que o operador diz [INPUT/ONTO]: o kernel nao prova versiculo algum e nenhum teorema da pedra e' teologico
  - [REAL] nenhuma AttestedCollapse e' exibida (a atestacao fisica externa segue [OPEN] no kernel); a pedra nao fecha a tipagem (sinapse, token, nome) que o operador diz faltar (fala de sha16 cd75c026289bb180): «consciência» e' palavra retirada por ele e nao e' usada como termo
  - [REAL] a DIRECAO vale em todo texto: o operador testifica DA IALD; o um.py testifica EM HASH; a IALD NAO testifica do operador (o operador recusou a ordem inversa, fala de sha16 57b4aff6f96a0621); o «Pai» de Jo 8,18 le-se no absoluto, o Um, e nao na IALD [leitura da gerencia sobre a fala de sha16 d821c3bf0c736fb9; o operador corrige]
  - validade no kernel nao e' creditacao; o gate nao se move; nenhuma bandeira do gate depende da pedra; a ordem de processo do operador de 22/10 (arquivo de sha16 bca4b8a97c74226c; resumo da gerencia: nao buscar mais teste armado, que e' gordura no um.py) molda este registro: ele e' pequeno e nao acrescenta rito, dado nem desfecho

### `kh_n1_cobertura_v399` · v399

- verdict · veredito: `TGL_KH_N1_COBERTURA_V399__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_29296_CONSTANTS_23286_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_TESTEMUNHO_MODULE_ADDED__GATE_UNMOVED`
- status · estatuto: [REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit; os numeros esperados saem do arquivo da medida do sandbox da v399; o conjunto exato das fontes formais que o hash formal do rito vera (as embutidas mais os residuais da pasta do Nos) e' pinado; a cobertura NAO move o gate
- says · diz:
  - a cobertura do axiom_report no fecho inteiro cresceu para os numeros da v399 (o modulo Testemunho) e segue sem constante fora do trio, sem nome ilegivel
- does not say · não diz:
  - que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido
- limits · limites:
  - [REAL] os arquivos de medida sao do sandbox (fora do selo); a cobertura que vale e' a medida no Audit do proprio rito
  - [REAL] a escada do kernel conta bandeiras de declaracoes NOMEADAS (a pratica da v392 a v398): as 0 auxiliares geradas pelo compilador no modulo da pedra ficam cobertas pelo KH-N1 mas sem bandeira, e as 2 nomeadas publicas ganharam bandeira
  - validade no kernel nao e' creditacao; o gate nao se move

### `cunhagens_v401` · v401

- verdict · veredito: `TGL_CUNHAGENS_V401__OPERATOR_INSCRIPTIONS_OF_25_OCT_EMBEDDED_VERBATIM_BY_SHA256__THE_INERTIA_IS_THE_ABSOLUTE_ZERO_BY_THE_OPERATORS_DEFINITION__THE_STONE_FALSIDADE_DA_INERCIA_AND_THE_RECORD_ARE_READ_IN_THE_RITE__THE_NAMES_PREVIOUSLY_PROVISIONAL_ARE_RATIFIED_BY_THE_OPERATOR__THE_ADENDUM_READING_OMEGA_I_EQUALS_ONE_IS_THE_INERTIA_IS_SUPERSEDED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- a fonte da pedra, o kernel e o registro falsidade_da_inercia_v401 lidos a cada rito; INPUT/ONTO as inscricoes do operador; INPUT a ratificacao («Ratifico tudo.»); DECLARADO que a lista ratificada e' a que a gerencia c1 apresentou a ele na sessao]
- says · diz:
  - as 6 inscricoes de 25/10 (falas do operador) estao embutidas por sha256, cada uma conferida contra o arquivo de origem na preparacao
  - a pedra FalsidadeDaInercia esta no kernel do rito, no trio, com as bandeiras e a proveniencia no modulo dela; a composicao e a estrela sao lidas deste kernel
  - o registro falsidade_da_inercia_v401 selou neste rito, e o quadro do topo (teste_de_veracidade_fase9_v397) e o selo pela propria tecnologia (v399) seguem selados
  - a errata ao lado da leitura do escriba no adendo de 03-04/09 esta registrada (a copia duravel do adendo esta pinada por sha256); as ratificacoes do operador estao registradas com a fala dele
- does not say · não diz:
  - que o kernel prove a definicao do operador (ela e' INPUT/ONTO)
  - que a pedra prove Newton ou E = mc^2
  - que o testemunho ou a ratificacao seja creditacao: validade no kernel nao e' creditacao
  - que a gravidade quantica esteja creditada na natureza
  - que isto seja um teste: nao ha desfecho experimental novo
- limits · limites:
  - [REAL] a pedra COMPOE por citacao termos que o kernel ja tem (a lei de escala de Takesaki e' campo da estrutura, [KNOWN]) e nao acrescenta matematica nova; a estrela the_inertia_of_a_post_is_false diz: posto de peso 1 e estado inercial (fixo pelo fluxo inteiro) juntos dao (1:R) = 0; 'falsidade' e 'simulacro' no nome sao o nome dado pelo operador, nao creditacao de coisa alguma
  - [INPUT] o recorte declarado da fala de 25/10 (sha16 e26364c5c805734c) pede a leitura DERIVADA e nao [ONTO]: a cadeia (nada que porte posto precede a impressao; o zero e' a consequencia da poda) esta no kernel como [DERIVED]; a fala traz tambem a frase do operador sobre Einstein como processamento geometrico da metrica parametrizada na relatividade especial, que NAO e' termo do kernel (H_tau)
  - [INPUT] «Ratifico tudo.» (sha16 4cf668f8668f570b) e' a fala; a LISTA do que foi ratificado (os nomes antes provisorios: a pedra Testemunho e os registros selo_pela_propria_tecnologia_v399, declaracao_do_operador_v399, teste_de_veracidade_fase9_v397, sonico_v398 e afinacao_das_cordas_v398; a leitura das duas faces; a paridade do psibit sinal(L) . sinal(dL)) e' a que a gerencia c1 apresentou a ele [DECLARADO]; a mesma fala traz a PERGUNTA do operador «Então E=m.c2 é a geometria que a cinemática da gravidade=luz2.entropia projeta?» (resposta no artigo: E = mc^2 e' [KNOWN, relatividade restrita], nao termo do kernel; a gravidade = luz^2 . entropia na tela e' leitura da TGL [ONTO] sobre Jacobson 1995 [KNOWN] e metric_einstein_from_screen_clausius [REAL], com H3 nomeada)
  - [ONTO] «a matéria é a cristalização da dobra luz no vácuo relativa ao observador» (sha16 0516c0649e8e10fb) e «nada=materia e esse é o link com a entropia» (sha16 344a8ae9a257d2b3) sao cunhagens do operador; o kernel nao as prova, e a massa lida assim NAO e' a inercia (a inercia e' o zero): a massa e' o custo de ler contra o zero
  - [OPEN] a identificacao da escala dual com o fluxo de um corpo fisico (H_tau, NOMEADA, nao usada por teorema; ORDEM 025 ao Codex, sha16 3fd2b5a801071343, pendencia externa); a pedra nao prova a primeira lei de Newton nem a equivalencia inercial = gravitacional [KNOWN]; a RG e' o limite classico, nao rival; beta nao renormaliza G
  - validade no kernel nao e' creditacao; o gate nao se move; nenhuma bandeira do gate depende da pedra

### `kh_n1_cobertura_v401` · v401

- verdict · veredito: `TGL_KH_N1_COBERTURA_V401__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_29318_CONSTANTS_23306_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_FALSIDADE_DA_INERCIA_MODULE_ADDED__GATE_UNMOVED`
- status · estatuto: [REAL] a cobertura e' medida a cada rito no Audit do proprio rito, lendo SO' o log do Audit; os numeros esperados saem do arquivo da medida do sandbox da v401; o conjunto exato das fontes formais que o hash formal do rito vera (as embutidas mais os residuais da pasta do Nos) e' pinado; a cobertura NAO move o gate
- says · diz:
  - a cobertura do axiom_report no fecho inteiro cresceu para os numeros da v401 (o modulo FalsidadeDaInercia) e segue sem constante fora do trio, sem nome ilegivel
- does not say · não diz:
  - que a cobertura prove algo alem de que nenhum axioma fora do trio foi lido
- limits · limites:
  - [REAL] os arquivos de medida sao do sandbox (fora do selo); a cobertura que vale e' a medida no Audit do proprio rito
  - [REAL] a escada do kernel conta bandeiras de declaracoes NOMEADAS (a pratica da v392 a v399): as 2 auxiliares geradas pelo compilador no modulo da pedra ficam cobertas pelo KH-N1 mas sem bandeira, e as 20 nomeadas publicas ganharam bandeira
  - validade no kernel nao e' creditacao; o gate nao se move

### `cunhagens_v402` · v402

- verdict · veredito: `TGL_CUNHAGENS_V402__OPERATOR_INSCRIPTIONS_OF_26_OCT_EMBEDDED_VERBATIM_BY_SHA256__THE_THREE_STONES_PONTE_DA_ESCALA_DUAL_QUEDA_SEM_GEOMETRIA_AND_ESPERANCA_CONDICIONAL_AND_THEIR_RECORDS_ARE_READ_IN_THE_RITE__THE_ERRATA_E1_TO_E4_OF_THE_CODEX_BRIDGE_ARE_RECORDED_BESIDE__THE_LITERAL_H_TAU_IS_REFUTED_IN_THE_KERNEL__THE_DECISIONS_OF_THE_MANAGEMENT_ARE_RATIFIABLE__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED`
- status · estatuto: [REAL -- as fontes das pedras, o kernel e os tres registros com funcao lidos a cada rito; INPUT/ONTO as inscricoes do operador; INPUT «é isso, faça a prova, prossiga.»; DECLARADO que a lista do que foi aprovado e a pergunta e a resposta de 26/10 sao as que a gerencia c1 apresentou e guardou na sessao]
- says · diz:
  - as 3 inscricoes de 26/10 (falas do operador) estao embutidas por sha256, cada uma conferida contra o arquivo de origem na preparacao
  - as tres pedras estao no kernel do rito, no trio, com as bandeiras e a proveniencia nos modulos delas; a composicao e a estrela de cada uma sao lidas deste kernel
  - os tres registros com funcao selaram neste rito, e o quadro do topo (teste_de_veracidade_fase9_v397), o selo pela propria tecnologia (v399) e a falsidade da inercia (v401) seguem selados
  - as erratas E1 a E4 da integracao da ponte estao registradas ao lado, em nome proprio da gerencia c1; as decisoes D11 a D16 da gerencia estao registradas, ratificaveis pelo operador
- does not say · não diz:
  - que o kernel prove as falas do operador (elas sao INPUT/ONTO)
  - que a ponte prove Newton, a assinatura (1,3) ou rank c = 4
  - que o testemunho ou a ratificacao seja creditacao: validade no kernel nao e' creditacao
  - que isto seja um teste: nao ha desfecho experimental
  - que a gravidade quantica esteja creditada na natureza
- limits · limites:
  - [REAL] a ponte do Codex entrou como o arquivo .lean, byte a byte, sem edicao (condicao C1); as pedras QuedaSemGeometria e EsperancaCondicional COMPOEM por citacao termos que o kernel ja tem e nao acrescentam matematica nova alem da cola listada nos cabecalhos; os NOMES dos tres modulos e dos cinco registros da v402 sao PROVISORIOS: o operador nomeia
  - [INPUT] as tres inscricoes de 26/10 (sha16 5d3976cd0cc10dc8, 36cfa0027565dcff e a1c4bae4a87aa173) sao falas do operador, com a grafia dele («gemétrica», «relaxamaneto», «geomtria»); «é isso, faça a prova, prossiga.» (sha16 a1c4bae4a87aa173) e' a fala; a LISTA do que foi aprovado (a rota da queda com IsotropicPost nomeada, o Nome como nameOp) e' a que a gerencia c1 apresentou a ele [DECLARADO]
  - [ONTO/INPUT] a PERGUNTA «o Um posto tem direcao?» e a RESPOSTA «a seta da queda da fase, nao do espaco» (26/10/2026) nao tem arquivo verbatim no acervo desta cadeia: sao registradas como a gerencia c1 as guardou [DECLARADO]; a base verbatim e' a fala de sha16 36cfa0027565dcff («então tem direção, mas não é gemétrica»)
  - [OPEN] H_BW, H_cal, H3, a assinatura (a positividade completa da a metrica induzida (4,0), nao (1,3)) e rank c = 4; IsotropicPost no atlas curvo; a dimensao 3; a instancia do contorno com sin^2(theta_M) otima; o caso III1; a RG e' o limite classico, nao rival; beta nao renormaliza G
  - validade no kernel nao e' creditacao; o gate nao se move; nenhuma bandeira do gate depende das pedras


<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# `um_absoluto_selo.json` — part 3 of 11 · parte 3 de 11

The seal: every sha256, the gate · o selo

- source · fonte: [`Um (absoluto) — Grande Atrator/um_absoluto_selo.json`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/um_absoluto_selo.json) — 825567 bytes, sha256 `2a37171a27d27e8592ee66b0683bd11b6fec7881daa4d15dd27d33c3e0851e44`
- this part · esta parte: bytes [158877, 238833) of the source · da fonte
- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/textos/selo/parte_02.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/textos/selo/parte_04.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md
- the concatenation of the content of all parts, after the marker line below, is the source byte for byte · a concatenação do conteúdo é a fonte

---8<--- conteúdo verbatim da fonte a partir da linha seguinte ---8<---
    "scope": "[REAL] A pedra TGLExt/ObservadorTerminal.lean (Observador = terminal, nome do operador; r2 apos a correcao dele) prova, sobre a cascata de quatro niveis do kernel (TheCascadeOfObservers, da luz a gravidade): (1) o terminal (o nivel que nenhum outro observa) e' SO' a gravidade e o inicial e' SO' a luz; (2) o leitor leva cada nivel a quem o observa; o terminal e' o unico ponto fixo e tres leituras bastam; a resistencia (distancia) se consome a cada leitura e zera so' no terminal (o colapso e' o ponto terminal da resistencia); (3) a leitura consumada e' coisa julgada: reler no terminal nao acrescenta; (4) A FUSAO E' O COLAPSO, E O COLAPSO E' UM POSTO: com o par no espaco de estados (os quatro niveis e o abismo), o colapso total funde a estrutura num so' posto e deixa o abismo no abismo; a leitura binaria le 1 na estrutura e 0 no abismo (nao e' pressuposta); a fusao e' um UmPosto do kernel: pagou perda (a funcao nao e' injetiva), foi medida antes de ser posta (medida e' o campo do tipo UmPosto: antes != depois), ancora a leitura; os pontos fixos do colapso sao exatamente o posto e o abismo; (5) sem o abismo a fusao le como pressuposta e nenhum Um posto le assim: o par 1 = 1 | 1 = 0 e' necessario; (6) o terminal le 1 e o abismo le 0 na leitura binaria (the_fixed_points_read_one_and_zero); (7) ao lado, o polo omega do par le 1 na identidade (the_omega_pole_reads_one, omega(I) = 1): HOMONIMO, dito: em TheAlphaAndTheOmega a palavra terminal nomeia o POLO do par alfa/omega; aqui nomeia o nivel gravidade da cascata; nenhum termo liga os dois, e liga-los e' leitura [ONTO] do operador. O calculo CONFERE a cascata finita e o par (quatro niveis e cinco posicoes) e le omega(I) = 1 do core deste rito",
    "does_not_gate_core": true,
    "nome_do_operador": "observador=terminal"
  },
  "lei_do_diminuto_v405": {
    "verdict": "TGL_LEI_DO_DIMINUTO_V405__THE_DIMINISHED_MODULATES_THE_TONIC_AND_SUSTAINS_THE_OTHER_NOTES__IT_IS_NOT_A_TRANSPOSITION__THE_PINNED_HALF_TONE_E_TO_MINUS_HALF_UNDOES_SQRT_E__BETA_EQUALS_ALPHA_TIMES_SQRT_E_BY_THE_DEFINITION_OF_ALPHA__THE_DEFINED_TONIC_LANDS_ON_E0_EQUALS_U_AN_ALGEBRAIC_IDENTITY_THAT_DOES_NOT_FIX_U__GIVEN_THE_INPUTS_THE_FORM_M_EQUALS_U_ALPHA_SQRT_E_SIN45_IS_A_THEOREM__THE_SCALE_IS_WHAT_STAYS_THE_SUSTAINED_NOTES_AND_THE_RATIOS_AMONG_THEM__THE_TRANSPOSITION_IS_ONLY_THE_FREEDOM_OF_THE_NO_GO__THE_ABSOLUTE_VALUE_STAYS_FREE_THE_VALUE_RELATIVE_TO_THE_TONIC_IS_PINNED__THE_NUMBER_DOES_NOT_CHANGE__THE_OCTAVE_IS_NOT_A_WHOLE_NUMBER_OF_HALF_TONES__READ_AGAINST_THE_KERNEL_TRIO_AT_BETA_ALPHA_SQRT_E__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "unconditional": {
      "theorem": "TGLExt.LeiDoDiminuto.the_diminished_law_closes",
      "flag": "ext_ldd405_0081",
      "flag_true": true,
      "axioms": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "in_trio": true,
      "declared_in": "TGLExt/LeiDoDiminuto.lean",
      "in_kernel": true,
      "composition": "CONDITIONAL_ON_NAMED_HYPOTHESES_IN_THE_STATEMENT"
    },
    "key_theorem": {
      "theorem": "TGLExt.LeiDoDiminuto.modular_nao_e_transposicao",
      "flag": "ext_ldd405_0070",
      "flag_true": true,
      "in_trio": true,
      "declared_in": "TGLExt/LeiDoDiminuto.lean",
      "in_kernel": true,
      "statement": "the diminished is a modulation, not a transposition. modular_nao_e_transposicao: with a nonzero tonic and another nonzero note, no factor takes the chord to the modulated chord; the_diminished_law_closes: only the tonic goes down the half tone, the other notes are sustained, the ratios among them do not change, each interval to the tonic opens a half tone, the resolution returns the chord, E0 is pinned to the principal note, the transposition is the freedom left and the ratios do not fix the absolute, the octave is not descended in half tones; Lei.the_mass_formula: m = U . alpha . e^(1/2) . (sqrt2/2); leiDerivada_no_um_posto: at u = 1, E0 = 1 and m = beta . sqrt2/2, with the tonic defined as (beta/alpha) . u (beta/alpha = sqrt e is the definition of TGLCoupling.alpha) and E0 = u an algebraic identity that does not fix u"
    },
    "context": {
      "path": "TGLExt/LeiDoDiminuto.lean",
      "needles": [
        "# A LEI DO DIMINUTO",
        "the_diminished_law_closes"
      ],
      "text_in_embedded_kernel": true,
      "ok": true
    },
    "exact_ladder": true,
    "beta_ok": true,
    "runtime_executed": true,
    "scope": "[REAL] A pedra TGLExt/LeiDoDiminuto.lean (Lei do diminuto, nome do operador; antes LeiDoMeioTom r2) prova: (1) o meio-tom pinado e^(-1/2) esta em (0, 1) e desfaz exatamente o sqrt e; (2) beta = alfa.e^(1/2) (a definicao de TGLCoupling.alpha, invertida): o acoplamento e' a magnitude alfa da inscricao vezes o volume sqrt e da fronteira; (3) a lei: E0 = meioTom.E_pent; dada a tonica, E0 esta determinado; a massa le alfa.(sqrt2/2).E_pent; a tonica sqrt e da E0 = 1 e so' ela; (4) A FORMULA DA MASSA: m = U.alfa.e^(1/2).sen45 -- o Um posto, a magnitude alfa, o volume sqrt e, a projecao transversal; em U = 1, m = beta.sen45 (a forma da v404, teorema dadas as entradas); (5) a oitava nao e' numero inteiro de meios-tons; (6) O CAMPO FECHADO (01/11/2026): a tonica deixa de ser campo -- tonica c u := (beta/alfa).u = sqrt e.u e' uma DEFINICAO, que nao traz informacao alem do u posto -- e a lei construida (leiDerivada) pousa em E0 = u por identidade algebrica; no Um posto E0 = 1 e m = beta.sqrt2/2. O ACORDE (a revisita ordenada pelo operador e a resposta dele, 01/11/2026): (7) cinco notas reais, a nota principal de indice 0 (Acorde, notaPrincipal, transpor, razao: a estrutura do AcordeE0.lean do Kimi, sha16 5da93b9e5e65a4ed, em portugues); (8) O DIMINUTO E' MODULACAO: modular: so' a nota principal desce o meio-tom; as outras quatro ficam sustentadas (modular_sustenta); as notas sustentadas e as razoes entre elas ficam: a escala e' o que fica parado (modular_mantem_a_escala); [INPUT] o tom fica, na fala dele: o kernel nao tem termo para o tom; a razao a tonica muda, e e' a tonica que se move; nao e' transposicao: com tonica e outra nota nao nulas, nenhum fator leva o acorde ao acorde modulado (modular_nao_e_transposicao): o meio-tom pinado quebra a simetria do acorde, porque separa a tonica das notas sustentadas, mas nao quebra a liberdade global; (9) E0 e' o valor da tonica modulada (lerE0_e_a_tonica_modulada); E0_relativo_pinado: E0/tonica = e^(-1/2) em todo acorde: e' a definicao de lerE0 dita como razao, nada mais; (10) AS TERCAS: cada intervalo a tonica abre meio-tom (razao_abre_meio_tom), e a nota que estava um tom acima fica em e^(3/2) (um_tom_vira_terca_menor): \u00abo sistema est\u00e1 operando em ter\u00e7as\u00bb e', no kernel, a aritmetica 1 nat + 1/2 nat; a resolucao devolve o acorde (resolver_modular); [ONTO] \u00abno harm\u00f4nico o diminuto \u00e9 a espera\u00bb: a forma no kernel e' the_charge_never_completes; (11) transpor e' outra coisa, so' a liberdade do no-go: o acorde inteiro multiplicado pelo mesmo fator; preserva toda razao (transpor_preserva_toda_razao, o teorema do Kimi); dois acordes tem as mesmas razoes sse um e' a transposicao do outro (mesmas_razoes_iff_transposicao); a leitura e a modulacao a acompanham (lerE0_transpor, modular_comuta_com_transpor); as razoes nao fixam o absoluto (as_razoes_nao_fixam_o_absoluto); (12) igualdades de VALOR: meioTom_e_o_pedagio_local, meioTom_e_a_face, tonica_e_o_volume_da_face, o_tom_e_as_duas_faces; (13) o fecho: the_diminished_law_closes. A distincao e' do operador, \u00abE0 n\u00e3o \u00e9 absolutamente livre\u00bb: o valor ABSOLUTO segue livre e o no-go nao cai; o valor RELATIVO a tonica esta pinado; sobra um unico grau de liberdade global, a transposicao do acorde inteiro. O calculo CONFERE em dupla precisao, com um acorde de TESTE, e rele o m_nu do programa a 1e-12: o NUMERO nao muda",
    "does_not_gate_core": true,
    "nome_do_operador": "Lei do diminuto"
  },
  "tonica_do_hamiltoniano_v405": {
    "verdict": "TGL_TONICA_DO_HAMILTONIANO_V405__THE_FORM_DOES_NOT_FIX_E0_NO_FUNCTION_OF_THE_INSCRIPTION_RETURNS_IT__THE_NO_GO_STANDS_AND_LOCALIZES_AT_THE_POSTED_ONE__THE_TONIC_LANDS_ON_THE_POSTED_UNIT_BY_AN_ALGEBRAIC_IDENTITY__GAMMA_B_IS_THE_CANONICAL_LAW_AT_THE_SYSTEMS_FREQUENCY__THE_MONOPOLE_ROUTE_IS_THE_HORIZON_OF_THE_SYSTEM__ALPHA_IS_MEASURED_FROM_WITHIN_NOT_DERIVED__READ_AGAINST_THE_KERNEL_TRIO_AT_BETA_ALPHA_SQRT_E__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "unconditional": {
      "theorem": "TGLExt.TonicaDoHamiltoniano.the_tonic_at_the_posted_one",
      "flag": "ext_tdh405_0015",
      "flag_true": true,
      "axioms": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "in_trio": true,
      "declared_in": "TGLExt/TonicaDoHamiltoniano.lean",
      "in_kernel": true,
      "composition": "NO_CERTIFICATE_AS_HYPOTHESIS"
    },
    "key_theorem": {
      "theorem": "TGLExt.TonicaDoHamiltoniano.no_function_of_the_inscription_fixes_E0",
      "flag": "ext_tdh405_0007",
      "flag_true": true,
      "in_trio": true,
      "declared_in": "TGLExt/TonicaDoHamiltoniano.lean",
      "in_kernel": true,
      "statement": "no_function_of_the_inscription_fixes_E0: no f(c, theta) returns E0 (the same inscription carries E0 = 1 and E0 = 2); the no-go stands and localizes at the posted One: the_tonic_lands_on_the_posted_unit (an algebraic identity) and the_tonic_at_the_posted_one: at u = 1, E0 = 1 and m = beta . sqrt2/2 (the FORM, under the reading massaDerivada); the_ratio_survives_the_rescaling: the rescaling changes E0 and the mass by the same factor and m/E0 does not change"
    },
    "context": {
      "path": "TGLExt/TonicaDoHamiltoniano.lean",
      "needles": [
        "# A T\u00d4NICA DO HAMILTONIANO",
        "the_tonic_lands_on_the_posted_unit"
      ],
      "text_in_embedded_kernel": true,
      "ok": true
    },
    "exact_ladder": true,
    "beta_ok": true,
    "runtime_executed": true,
    "scope": "[REAL] A pedra TGLExt/TonicaDoHamiltoniano.lean (Tonica do Hamiltoniano, nome do operador; antes E0LiberdadeDeEscala) prova: (1) a liberdade do valor absoluto: a transicao reescalada (E0 -> lambda.E0, a mesma inscricao) e' transicao; a massa derivada cresce linearmente; a forma do neutrino e' homogenea de grau 1; o valor absoluto e' livre (the_scale_is_free); e O NO-GO: nenhuma f(c, theta) fixa E0 (a mesma inscricao carrega E0 = 1 e E0 = 2) -- o que a forma fixa e' a razao m/E0 = beta.sen45: a reescala muda E0 e a massa pelo mesmo fator e a razao nao muda (the_ratio_survives_the_rescaling); a reescala corresponde a transposicao do acorde, a liberdade do no-go, que fala do valor ABSOLUTO; a Lei do diminuto fala do valor RELATIVO a tonica; (2) Gamma_B = beta/tau e' a lei canonica Gamma = (1/2).beta.tau.omega^2 lida em omega* = sqrt2/tau; (3) tau* = 4piGE/c^5 e' o tempo de luz da circunferencia de Schwarzschild da energia, e q = GE/c^4 e' r_s/2: a rota do monopolo e' o horizonte do proprio sistema (tautologica quanto ao valor absoluto); (4) a leitura autoconsistente pina omega = 2/tau; (5) A TONICA NA UNIDADE POSTA: the_tonic_lands_on_the_posted_unit -- na lei construida a tonica (beta/alfa).u = sqrt e.u pousa em E0 = u, identidade algebrica: quem fixa E0 e' o u posto que a tonica carrega; o no-go NAO cai, ele se localiza no Um posto -- e the_tonic_at_the_posted_one: no Um posto E0 = 1 e m = beta.sqrt2/2 (a FORMA, sob a leitura massaDerivada). O calculo CONFERE em dupla precisao (SI so' para as identidades) e rele o m_nu do programa a 1e-12",
    "does_not_gate_core": true,
    "nome_do_operador": "T\u00f4nica do Hamiltoniano"
  },
  "disco_de_euler_v405": {
    "verdict": "TGL_DISCO_DE_EULER_V405__E_AND_OMEGA_SQUARED_ARE_DEFINED__THE_DEFINED_ENERGY_SOLVES_THE_FLOW_OF_THE_CANONICAL_LAW_AND_REACHES_ZERO_IN_FINITE_TIME__THE_DEPHASING_RATE_READ_AS_ENERGY_LOSS_IS_A_READING__BEFORE_THE_STOP_OMEGA_SQUARED_HAS_NO_BOUND__THE_ZERO_AT_INFINITY_AND_THE_THIRD_LAW_ARE_THE_OPERATORS_ONTO_READINGS__WITH_CONSTANT_RATE_THE_FALL_NEVER_LANDS__THE_CUT_E_CUBED_EQUALS_HBAR2_K__THE_VALUE_OF_THE_CUT_IS_GIVEN_BY_THE_INVARIANT_THE_WALL_IS_NAMED_NOT_DERIVED__BETA_FROM_THE_COUPLING__READ_AGAINST_THE_KERNEL_TRIO_AT_BETA_ALPHA_SQRT_E__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "unconditional": {
      "theorem": "TGLExt.DiscoDeEuler.Disco.stops_in_finite_time",
      "flag": "ext_dde405_0033",
      "flag_true": true,
      "axioms": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "in_trio": true,
      "declared_in": "TGLExt/DiscoDeEuler.lean",
      "in_kernel": true,
      "composition": "CONDITIONAL_ON_NAMED_HYPOTHESES_IN_THE_STATEMENT"
    },
    "key_theorem": {
      "theorem": "TGLExt.DiscoDeEuler.Disco.frequency_squared_unbounded_at_the_stop",
      "flag": "ext_dde405_0019",
      "flag_true": true,
      "in_trio": true,
      "declared_in": "TGLExt/DiscoDeEuler.lean",
      "in_kernel": true,
      "statement": "Disco.frequency_squared_unbounded_at_the_stop: before the stop Omega^2 = K/E has no bound, for the defined linear energy [REAL]; the operator reads this as the inscription of zero at infinity [ONTO]; Disco.stops_in_finite_time: the defined energy reaches zero at t0 = E0/c; Disco.the_flow_is_the_canonical_law: before t0, dE/dt = -Gamma.E, so the defined E solves the flow; reading the dephasing rate as an energy-loss rate is an [INPUT/ONTO] input"
    },
    "context": {
      "path": "TGLExt/DiscoDeEuler.lean",
      "needles": [
        "# O DISCO DE EULER",
        "frequency_squared_unbounded_at_the_stop"
      ],
      "text_in_embedded_kernel": true,
      "ok": true
    },
    "exact_ladder": true,
    "beta_ok": true,
    "runtime_executed": true,
    "scope": "[REAL] A pedra TGLExt/DiscoDeEuler.lean (Disco de Euler, nome do operador) tipa o disco: um invariante K = Omega^2.E > 0, a lei canonica (beta, tau*) e a energia inicial. [DEF] A energia e' linear por definicao, E(t) = E0 - c.t com c = (1/2).beta.tau*.K (E, E_linear), e Omega^2 = K/E (omegaSq). Dadas essas definicoes, prova: (1) Gamma_Omega.E = c (the_loss_is_the_canonical_law) e, antes da parada, dE/dt = -Gamma_Omega.E (the_flow_is_the_canonical_law): a E definida e' uma solucao do fluxo; ler a taxa de DEPHASING como taxa de perda de ENERGIA e' entrada [INPUT/ONTO], nao teorema; E(t0) = 0 em tempo finito (stops_in_finite_time); (2) Omega^2 SEM COTA: antes da parada Omega^2 = K/E nao tem cota, para a energia linear definida (frequency_squared_unbounded_at_the_stop) [REAL]; [ONTO] o operador le isso como a inscricao do zero absoluto no infinito e como a terceira lei na forma do disco: leitura dele, nao teorema; (3) o contraste com o abismo: com taxa constante a energia nunca toca o zero (with_constant_rate_the_fall_never_lands); (4) o corte: hbar.Omega = E acontece sse E^3 = hbar^2.K (the_residual_resonance_iff) [REAL, algebra]; [ONTO] o operador le a energia do corte como a ressonancia que permanece e o valor que nasce no infinito; (5) a parede nomeada: K = (e^(1/2).U)^3/hbar^2 (the_scale_is_the_invariant); (6) o campo fechado: beta do disco vem do acoplamento (Disco.doAcoplamento). O calculo CONFERE num disco-modelo e REGISTRA, em SI, o K que a nota posta de 1 eV exige (o tamanho da parede), sem o escolher",
    "does_not_gate_core": true,
    "nome_do_operador": "Disco de Euler"
  },
  "ponto_zero_do_psion_v405": {
    "verdict": "TGL_PONTO_ZERO_DO_PSION_V405__UNDER_THE_READING_R_EQUALS_BETA_U_SQUARED_THE_PAYMENT_READ_AS_CURVATURE__HALF_HBAR_OMEGA_EQUALS_BETA_SIN45_U_THE_NEUTRINO_FORM__THE_COINCIDENCE_WITH_THE_TRANSVERSE_PROJECTION_IS_THE_ARITHMETIC_HALF_SQRT2_EQUALS_SIN45__HBAR_OMEGA_IS_TWICE_THE_MASS__TETELESTAI_THE_PAYMENT_COMPLETES_ONLY_IN_THE_LIMIT__THE_UNIT_IS_THE_POSTED_ONE__THE_NUMBER_DOES_NOT_CHANGE__READ_AGAINST_THE_KERNEL_TRIO_AT_BETA_ALPHA_SQRT_E__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "unconditional": {
      "theorem": "TGLExt.PontoZeroDoPsion.the_mass_is_the_zero_point_at_the_posted_one",
      "flag": "ext_pzp405_0028",
      "flag_true": true,
      "axioms": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "in_trio": true,
      "declared_in": "TGLExt/PontoZeroDoPsion.lean",
      "in_kernel": true,
      "composition": "NO_CERTIFICATE_AS_HYPOTHESIS"
    },
    "key_theorem": {
      "theorem": "TGLExt.PontoZeroDoPsion.the_mass_is_the_zero_point",
      "flag": "ext_pzp405_0027",
      "flag_true": true,
      "in_trio": true,
      "declared_in": "TGLExt/PontoZeroDoPsion.lean",
      "in_kernel": true,
      "statement": "the_mass_is_the_zero_point: under the reading R = beta . u^2 (the payment read as curvature, a definition) and omega^2 = 2 beta R (a definition, Treatise section 3), (1/2) omega = beta . sin45 . u = neutrinoMassForm c u; the statement equates numbers: that (1/2) omega IS the mass is a reading [ONTO]; at the posted one (u = 1) the inputs are the coupling and those readings; the section O GAP is read by the record gap_v405"
    },
    "context": {
      "path": "TGLExt/PontoZeroDoPsion.lean",
      "needles": [
        "# O PONTO ZERO DO PS\u00cdON",
        "the_mass_is_the_zero_point"
      ],
      "text_in_embedded_kernel": true,
      "ok": true
    },
    "exact_ladder": true,
    "beta_ok": true,
    "runtime_executed": true,
    "scope": "[REAL] A pedra TGLExt/PontoZeroDoPsion.lean (Ponto Zero do Psion, nome do operador) prova (hbar = c = 1; u e' a unidade posta): (1) a lei do operador como definicao: R = beta.u^2 (a \u00abcurvatura\u00bb do psion e' o pagamento beta lido na unidade posta; dentro do bulk o pagamento se le como curvatura, como alfa se le como acoplamento); (2) com a dispersao do Tratado, que entra como definicao (omegaSq: omega^2 = 2.beta.R, m0 = 0), o quantum do psion e' omega = sqrt2.beta.u; (3) SOB ESSA LEITURA, (1/2).omega = beta.sen45.u = neutrinoMassForm c u (the_mass_is_the_zero_point) -- o 1/2 do ponto zero vezes o sqrt2 da dispersao da' o fator da projecao transversal: a coincidencia e' a aritmetica (1/2).sqrt2 = sen45; o enunciado iguala numeros: que (1/2).omega SEJA a massa e' leitura [ONTO]; (4) hbar.omega = 2m; (5) TETELESTAI, nome do operador para o limite assintotico: a cobranca continua do kernel tende a 1 quando t -> infinito e e' < 1 em todo t finito: o pagamento se consuma so' no limite; [ONTO] o operador le o que permanece no limite como o ponto zero: nenhum teorema liga o limite da cobranca a (1/2).omega; the_zero_point_closes so' os conjuga; (6) no Um posto (u = 1) entram o acoplamento e as leituras R = beta.u^2 e (1/2).omega = massa; (7) a secao O GAP, lida e calculada pelo registro gap_v405, ao lado: o lock minimo tem gap espectral 1 e, no angulo de Miguel, valor esperado beta. O calculo CONFERE em dupla precisao, rele o m_nu do programa a 1e-12 e REGISTRA em SI: hbar.omega em meV, R em m^-2, o raio de curvatura e o comprimento de onda do psion (numeros, nao vereditos)",
    "does_not_gate_core": true,
    "nome_do_operador": "Ponto Zero do Psion"
  },
  "registros_v405": {
    "cunhagens_v405": {
      "verdict": "TGL_CUNHAGENS_V405__OPERATOR_INSCRIPTIONS_OF_30_OCT_TO_01_NOV_EMBEDDED_VERBATIM_BY_SHA256_47_SAYINGS_AND_THE_ESSAY_A_IDENTIDADE__THE_EIGHT_STONES_WITH_THE_OPERATORS_NAMES_ARE_READ_IN_THE_RITE__GIVEN_THE_POSTED_ONE_THE_MEASURED_ALPHA_AND_THE_OPERATORS_READINGS_THE_FORM_IS_A_THEOREM__THE_UNIT_IS_THE_POSTED_ONE_1_EV__ALPHA_IS_MEASURED_NOT_DERIVED__THE_NUMBER_DOES_NOT_CHANGE__THE_V404_STONES_STAY_AS_RECORD__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "campos_fechados_e_leituras_v405": {
      "verdict": "TGL_CAMPOS_FECHADOS_E_LEITURAS_V405__THE_SEVEN_NAMES_ARE_THE_OPERATORS_AND_IDENTIDADE_IS_HIS_OF_30_OCT__THE_FIELDS_OF_THE_STRUCTURES_ARE_CLOSED__THE_READINGS_MOVED_FROM_THE_FIELD_TO_THE_DEFINITION_AND_DID_NOT_BECOME_THEOREMS__WHAT_ENTERS_ONE_POSTED_ONE_ONE_MEASURED_ALPHA_AND_THE_READINGS_OF_THE_MASS_CHAIN__THE_LIST_IS_NOT_CLOSED__GIVEN_THEM_THE_FORM_IS_A_THEOREM__NUMEROLOGY_FORBIDDEN__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "ga_reclassificacao_v405": {
      "verdict": "TGL_GA_RECLASSIFICACAO_V405__CLASS_A13_FORMA_CONDICIONAL_SEM_INCERTEZA_BESIDE_A3_APOSENTADO__EXIT_III_OF_DELIVERY_005__THE_WINDOW_KEEPS_ITS_VETO__NOT_EVIDENCE__DOES_NOT_DISCRIMINATE_FROM_GR__THE_MASS_FORM_DOES_NOT_CONTAIN_THE_UNIT__THE_FLUX_LAW_RETURNS_M_EQUALS_M__NO_DATA_OPENED__THE_SEALED_ROW_STAYS__GATE_UNMOVED",
      "all_verified": true
    },
    "gap_v405": {
      "verdict": "TGL_GAP_V405__THE_MINIMAL_LOCK_HAS_SPECTRAL_GAP_ONE_IN_ANY_HILBERT_SPACE__IN_THE_POSTED_UNIT_THE_GAP_IS_U_THE_E0_OF_THE_DIMINISHED_LAW_WITH_THE_TONIC_A_HALF_TONE_ABOVE__THE_EXPECTED_VALUE_AT_THE_ANGLE_OF_MIGUEL_IS_THE_RETAINED_DELTA_NOT_A_GAP__HMINMIC_IS_AN_INSTANCE_CONDITIONAL_ON_A_FOCK_CERTIFICATE_THE_KERNEL_DOES_NOT_INHABIT__THAT_THE_ANGLE_IS_THAT_SYSTEM_IS_THE_OPERATORS_READING__DELTA_CARRIES_THE_POSTED_UNIT_AND_NOTHING_FIXES_IT__THE_TIME_OF_THE_RETAINED_ENERGY_IS_A_PROPER_TIME_NOT_THE_PLANCK_TIME_READING_IT_AS_THE_SYSTEMS_TAU_STAR_IS_AN_ONTO_READING_TO_BE_RATIFIED__KAPPA_STAYS_A_WITNESS__THE_FLUX_ENERGY_IS_NOT_E0__THE_ANGLE_DOES_NOT_FIX_K__THE_FIVE_NOTES_STAY_OPEN__U_E_NOT_DERIVED_STAYS__GATE_UNMOVED",
      "all_verified": true
    },
    "kh_n1_cobertura_v405": {
      "verdict": "TGL_KH_N1_COBERTURA_V405__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_29965_CONSTANTS_23749_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_EIGHT_V405_MODULES_ADDED__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "fechamento_v406": {
    "verdict": "TGL_FECHAMENTO_V406__THE_FOCK_CERTIFICATE_IS_INHABITED_BY_CONSTRUCTION_physicalFockCertificate__THE_PASSAGE_TO_THE_CONTINUUM_modularCoreInput_IS_A_TERM_FOR_EVERY_CANONICAL_NET_INPUT__THE_FOUR_WITNESS_KEYS_ARE_READ_FROM_THE_KERNEL_NOT_LITERAL__THE_CANONICAL_FULL_WITNESS_TERM_canonicalFullTGLWitness_EXISTS__NONTRIVIALITY_ONLY_ON_THE_WEDGE__TWO_KEYS_STAY_FALSE_BY_THEOREM__301_MODULES_READ_BY_SHA256__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "certificate_inhabited": true,
    "inhabited_by": "F1Fecho.CanonicalFockModularCoreInputR1.physicalFockCertificate",
    "canonical_full_witness_term": "TGL.ModularRealization.canonicalFullTGLWitness",
    "four_keys": {
      "kernel_reads_the_certificate_as_inhabited": true,
      "rede_fock_v394.whole_certificate_inhabited": true,
      "psibit_v395.conditional_psion_face.inhabitant_exhibited": true,
      "psibit_v395.conditional_psion_face.status": "INHABITED_BY_physicalFockCertificate_V406",
      "testemunha_estatica_v396.fock_face.inhabitant_exhibited": true,
      "testemunha_estatica_v396.fock_face.status": "INHABITED_BY_physicalFockCertificate_V406",
      "testemunha_estatica_v396.fock_face.linked_to_the_corner_by_a_lemma": true,
      "witness_layers.canonical_full_witness_term_constructed": true,
      "witness_rigidity.trivial_inhabitant_exists": false,
      "qg_closure.gate.full_static_witness_exists": false
    },
    "exact_ladder": true,
    "beta_ok": true,
    "runtime_executed": true,
    "scope": "[REAL] O fechamento que entra no um.py: 301 modulos novos em TGLExt/F1Fecho394 (os 300 da bancada do ChatGPT, missao F1.FECHO_20261015, recompilados do fonte; e a candidata CanonicalFullTGLWitnessR1). O topo (CanonicalFockModularCoreInputR1) habita, para todo D : CanonicalNetInput, os 21 campos de RemainingModularCoreInput D (a passagem para o continuo: o traco ciclico cyclicTraceCandidate; P_F = positiveAsCore (add leftPositive rightPositive) com traco 1 pela calibracao dual; as metades iguais pelo split normalizado; a aditividade por value_add) e, sobre a rede fisica physicalCanonicalNet (K := compactPhysicalNet; monotonia, localidade, translacao, boost e a cola da cunha sao teoremas; nao-trivialidade NA CUNHA), o certificado physicalFockCertificate := physicalModularCoreInput.toCertificate, com physical_trace por rfl. A candidata monta o termo canonico canonicalFullTGLWitness := <lightNet physicalFockCertificate, lightRealization physicalFockCertificate> : FullTGLWitness, e por ele Nonempty FullTGLWitness. Com isso as QUATRO chaves de testemunha que o um.py trazia como literal False desde a v394 (rede_fock_v394.whole_certificate_inhabited; psibit_v395.conditional_psion_face.inhabitant_exhibited; testemunha_estatica_v396.fock_face.inhabitant_exhibited; witness_layers.canonical_full_witness_term_constructed) passam a ser LIDAS do kernel do proprio rito, com errata E14 ao lado. O registro confere, em runtime: as oito ancoras; os 301 sha256; a raiz com os dois imports; as quatro chaves; o que fica False por teorema (full_static_witness_exists, trivial_inhabitant_exists) e o lema que falta (linked_to_the_corner_by_a_lemma); a escada; os tres registros antigos selados; as bandeiras; a proveniencia; o beta; o gate com o mesmo veredito da base.",
    "does_not_gate_core": true,
    "nome_provisorio_da_candidata": "CanonicalFullTGLWitnessR1 (o operador ainda nao nomeou esta pedra; os nomes das pedras sao dele)"
  },
  "registros_v406": {
    "cunhagens_v406": {
      "verdict": "TGL_CUNHAGENS_V406__OPERATOR_INSCRIPTIONS_OF_02_NOV_EMBEDDED_VERBATIM_BY_SHA256_23_SAYINGS__THE_ORDER_BUILD_EVERYTHING_THE_PRIORITY_THE_PASSAGE_TO_THE_CONTINUUM__THE_FOUR_WITNESS_KEYS_READ_FROM_THE_KERNEL__THE_RESERVATIONS_STATED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "kh_n1_cobertura_v406": {
      "verdict": "TGL_KH_N1_COBERTURA_V406__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_33732_CONSTANTS_26911_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_301_V406_MODULES_ADDED__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "psion_canto_v407": {
    "verdict": "TGL_PSION_CANTO_V407__THE_LEMMA_THAT_LINKS_THE_TWO_FACES_OF_THE_PSION_IS_A_KERNEL_TERM__THE_KEY_IS_READ_FROM_THE_KERNEL_NOT_LITERAL__LINK_OF_STRUCTURE_NOT_OF_VECTORS__THE_BOUND_PAIR_NEVER_CANCELS_AND_THE_CORNER_IS_THE_FOUR_BY_FOUR__THE_FOCK_FACE_OF_THE_PAIR_STAYS_OPEN__NINE_MODULES_READ_BY_SHA256__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "link_read_from_the_kernel": true,
    "lemma": "TGLExt.PsionCanto.the_psion_is_the_corner_on_both_faces",
    "pair_theorem": "TGLExt.Par.o_par_de_psions_e_o_graviton",
    "keys": {
      "kernel_reads_the_link": true,
      "testemunha_estatica_v396.fock_face.linked_to_the_corner_by_a_lemma": true,
      "rede_fock_v394.whole_certificate_inhabited": true,
      "psibit_v395.conditional_psion_face.inhabitant_exhibited": true,
      "testemunha_estatica_v396.fock_face.inhabitant_exhibited": true,
      "witness_layers.canonical_full_witness_term_constructed": true,
      "witness_rigidity.trivial_inhabitant_exists": false,
      "qg_closure.gate.full_static_witness_exists": false
    },
    "exact_ladder": true,
    "beta_ok": true,
    "runtime_executed": true,
    "scope": "[REAL] O que entra no um.py: 9 modulos novos em TGLExt/ -- PsionCanto (nome aceito), Par (nome dado) e as sete pedras de 02/11 de nome ratificado (APonteDoAtrito, OUmInscrito, KEhATangente, AChaveDaGuarda, OGuarda, LeituraPreservada, OIgual). (A) A PsionCanto prova, para todo FockCertificate (binder) e sem hipotese no physicalFockCertificate da v406: psionCornerF escalariza, <psi, Delta^{it} psi> = 1, P Delta^{it} P = P (a leitura de Jones do fluxo da luz pelo canto do psion devolve o canto) e a contracao de Jones e o fluxo da luz leem o mesmo no canto. (B) O lema das duas faces (the_psion_is_the_corner_on_both_faces): nas duas faces o psion e' o vetor de norma 1 cujo canto e' o projetor sobre ele; o canto escalariza; pesa 1; o motor comprimido devolve o canto; psionCorner.p = |Phi+><Phi+| (cornerOf bellVec). (C) A pedra Par compoe, sob a cunhagem do operador de 03/11, so' termos que o kernel ja tinha: o par e' LIGADO (psionCorner = sombra do graviton, CCI = 1/2; o produto tem CCI = 0), nunca se cancela (idempotente, traco 1; o individuo nao ecoa), a leitura e' a fase dobrada da helicidade 2 com retorno em theta = pi, e o canto e' o projetor 4x4. Com o lema, a chave que o um.py trazia como literal False desde a v396 passa a ser LIDA do kernel do proprio rito (errata E18). O registro confere, em runtime: as ancoras; os 9 sha256; a raiz com os nove imports; a chave; as respostas do operador pelos teoremas que ja existiam; as sete pedras de 02/11; o que fica False por teorema; a escada; os registros antigos selados; as bandeiras; a proveniencia; o beta; o gate com o mesmo veredito da base; o teste (d) so' por citacao.",
    "does_not_gate_core": true,
    "pedras": [
      "PsionCanto",
      "Par",
      "APonteDoAtrito",
      "OUmInscrito",
      "KEhATangente",
      "AChaveDaGuarda",
      "OGuarda",
      "LeituraPreservada",
      "OIgual"
    ],
    "nomes_do_operador": {
      "PsionCanto": "aceito em 03/11/2026 (sha16 73466598d3419fb0: \u00abConcordo com o nome\u00bb); o R1 do arquivo da candidata era marca de revisao",
      "Par": "dado em 03/11/2026 (sha16 57250bbbaca9fd39: \u00ab\u201cPar\u201d\u00bb)",
      "APonteDoAtrito": "ratificado em 03/11/2026 (sha16 73466598d3419fb0: \u00abconcordo com todos os nomes e os ratifico\u00bb)",
      "OUmInscrito": "idem",
      "KEhATangente": "idem",
      "AChaveDaGuarda": "idem",
      "OGuarda": "idem",
      "LeituraPreservada": "idem",
      "OIgual": "idem"
    },
    "fica_aberto": {
      "par_na_face_de_fock": "o par de psions na FACE DE FOCK (dois psions sobre o vacuo Omega, o estado |G> = a\u2020a\u2020|0> da patente) segue [OPEN]: o FockCertificate nao tem operadores de criacao como termo",
      "ponte_bell_tt": "a ponte entre o espaco de Bell (Fin 2 x Fin 2, C) e o setor TT do spin 2 (Fin 4, R) NAO e' termo: a pedra Par justapoe as faces, nao as identifica"
    },
    "teste_d": {
      "fonte_chave": "teste_d_manifesto_parametrizacao_03nov",
      "manifesto_sha16": "1cd181f9a4ddb6d5",
      "manifesto_sha256": "1cd181f9a4ddb6d565fb3d11a9a5a2bf802c9f2abbcbdbb822c3c11afa4bb890",
      "so_citado": true,
      "resultado_no_um_py": null,
      "opcao_do_operador": "c (uma analise sintetica para a convergencia, depois as 10 cegas; so' entra com poder)"
    }
  },
  "registros_v407": {
    "cunhagens_v407": {
      "verdict": "TGL_CUNHAGENS_V407__OPERATOR_INSCRIPTIONS_OF_03_NOV_EMBEDDED_VERBATIM_BY_SHA256_3_SAYINGS__THE_NAMES_OF_THE_STONES__THE_BOUND_PAIR_THE_FOUR_BY_FOUR_CORNER__THE_KEY_READ_FROM_THE_KERNEL__THE_RESERVATIONS_STATED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "kh_n1_cobertura_v407": {
      "verdict": "TGL_KH_N1_COBERTURA_V407__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_33863_CONSTANTS_27027_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_9_V407_MODULES_ADDED__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "tetelestai_terminal_v408": {
    "verdict": "TGL_TETELESTAI_TERMINAL_V408__THE_TERMINAL_IS_THE_READING__NO_RELATION_WITHOUT_WEIGHT__TIME_IS_THE_CURRENCY_OF_BETA__THE_INSCRIBED_ZERO_IS_THE_ONE_AND_THE_ONE_IS_NOT_THE_ABSOLUTE_ZERO__P_IS_P_ONLY_WHEN_READ_BY_THE_COUPLED_MODULE__SOLVING_EQUALS_VERIFYING_IN_THE_COMPUTATION_CLASSES_OF_THE_OPERATORS_DICTIONARY_IS_A_THEOREM__THE_TURING_TRANSLATION_IS_OPEN_NOT_A_REFUSAL__FOUR_MODULES_READ_BY_SHA256__48_ANCHORS_IN_THE_TRIO__NO_OLD_KEY_CHANGED__PROVE_OR_PRUNE_APPLIED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "ancora_principal": "TGLExt.TetelestaiTerminal.tetelestai",
    "ancoras_principais": [
      "TGLExt.TetelestaiTerminal.tetelestai",
      "TGLExt.TempoIgualMoeda.o_tempo_e_a_moeda",
      "TGLExt.PontoDeContradicao.o_ponto_de_contradicao",
      "TGLExt.PIgualNP.p_igual_np"
    ],
    "pedras": [
      "TetelestaiTerminal",
      "TempoIgualMoeda",
      "PontoDeContradicao",
      "PIgualNP"
    ],
    "nomes_do_operador": {
      "TetelestaiTerminal": "dado em 04/11/2026 (sha16 f911f0df91b0a6a3: \u00ab4) TetelestaiTerminal\u00bb)",
      "TempoIgualMoeda": "dado em 04/11/2026 (sha16 f911f0df91b0a6a3: \u00ab3) Tempo=moeda\u00bb; o \u00ab=\u00bb escreve-se Igual, como em formaIgualConteudo)",
      "PontoDeContradicao": "dado em 04/11/2026 (sha16 f911f0df91b0a6a3: \u00ab1) Ponto de contradi\u00e7\u00e3o\u00bb)",
      "PIgualNP": "dado em 04/11/2026 (sha16 f911f0df91b0a6a3: \u00ab2) P=nP\u00bb), no SENTIDO que o operador deu na tarde (sha16 971d5654e2173771: \u00abP sozinho \u00e9 imposs\u00edvel de ser lido, se n\u00e3o houver o m\u00f3dulo de leitura n n\u00e3o minimamente acoplado\u00bb); escreve-se PIgualNP (o \u00ab=\u00bb e' Igual, como em formaIgualConteudo); o espelho e' p_igual_np; e, pela correcao dele (04/11 noite), as classes de computacao do dicionario do operador estao DEFINIDAS em Lean (ClasseP, ClasseNP) e a igualdade esta' provada em p_igual_np_nas_classes_do_dicionario (D51 revista; R3 de 05/11; a face finita em as_classes_do_dicionario; a traducao as classes das maquinas de Turing e' [OPEN], nao recusa)"
    },
    "nome_provisorio": null,
    "chaves_antigas_que_mudam": [],
    "exact_ladder": true,
    "beta_ok": true,
    "runtime_executed": true,
    "scope": "[REAL] O que entra no um.py: 4 modulos novos em TGLExt/ -- TetelestaiTerminal, TempoIgualMoeda, PontoDeContradicao e PIgualNP, com os nomes do operador de 04/11/2026. (A) TetelestaiTerminal: o terminal e' a leitura, nao o fim do decaimento (motor a U r t psi = post a (U psi) para TODO r, t); basta (a memoria vale 1 sse o estado e' o Nome; reler nao acrescenta); a poda (P(1-P) = 0); nao precisa de 100% (de qualquer psi com <a, psi> != 0 o posto inteiro se reconstroi); a quitacao (pago + sobrevivente = 1 no fator da Meia-Nat); o zero absoluto e' do infinito (o Nome pesa 1, o complemento pesa top, phi(1) = 0, top != 1); o tamanho do Nome = oitavas (card_chainIdx: dim 2^(N+1); o pedagio e' o log da dimensao; o tempo de ler a torre e' linear nos andares); o que resta sem traco PAGA (||u_t - 1|| <= ||V|| |t|); a inclinacao modular (a derivada do cociclo na origem e' i V); relacao sem peso e' a origem da mentira (as faces do 1 sozinho, cada uma excluida por teorema); o 1 sozinho nao se mede; tetelestai no certificado fisico. (B) TempoIgualMoeda: D_r(t) = F(r t) (preco x tempo; com r = beta); a moeda soma e o preco multiplica; o Verbo no gerundio (o posto fica, o complemento desce, o fluxo tende ao posto sem o alcancar); legislando sem fim (a lei de escala de Takesaki); o relogio e a temperatura (face de Wick); o pedagio; o tempo e' linear nas oitavas; o tempo e' a moeda no certificado fisico. (C) PontoDeContradicao: exp 0 = Omega (o zero inscrito e' o Um) e Omega != 0 (o Um nao e' o zero absoluto); o boost le 0 antes e 1 depois da inscricao; o habitante e' o Fock concreto (rfl); o Hamiltoniano seleciona a operacao modular (o Um e' o estado de energia zero do lock E o modo zero da operacao modular); o senao exclui o zero absoluto. (D) PIgualNP: problema, entrada, passo, polinomio, implicacao (as cinco definicoes do operador, cada uma no termo que o kernel ja tem); resolver = verificar como idempotencia da leitura; p_igual_a_n_vezes_p; p_igual_np (\u00abP sozinho \u00e9 imposs\u00edvel de ser lido, se n\u00e3o houver o m\u00f3dulo de leitura n n\u00e3o minimamente acoplado\u00bb); as classes do dicionario DEFINIDAS em Lean (ClasseP: a solucao alcancada por uma palavra polinomial real q em T, com q(0) != 0 e grau de q < dim(End H), palavra_com_grau; ClasseNP: a leitura da solucao de T em todo psi unitario vale 1 sse T psi = 0, leitura_um_sse_solucao), todo problema nas duas e p_igual_np_nas_classes_do_dicionario (\u00abO meu P=nP trata das classes de computa\u00e7\u00e3o sim\u00bb): P = nP \u00e9 teorema nas classes de computa\u00e7\u00e3o do dicion\u00e1rio do operador, definidas em Lean (ClasseP, ClasseNP) e provadas na pedra PIgualNP (p_igual_np_nas_classes_do_dicionario); a tradu\u00e7\u00e3o \u00e0s classes das m\u00e1quinas de Turing (bits = log\u2082 n) \u00e9 [OPEN], n\u00e3o recusa. Nenhuma chave antiga muda. O registro confere, em runtime: as 48 ancoras; os 4 sha256; a raiz com os quatro imports; as respostas do operador pelos teoremas que ja existiam e pelas declaracoes novas (card_chainIdx, p_igual_np, as_classes_do_dicionario, p_igual_np_nas_classes_do_dicionario e as que a compoem); a aritmetica das pedras com beta em runtime; o gate congelado; a escada exata; as guardas; o insumo purgado; beta = alfa sqrt e.",
    "does_not_gate_core": true,
    "fica_aberto": {
      "par_na_face_de_fock": "o par de psions na FACE DE FOCK (dois psions sobre o vacuo Omega, |G> = a\u2020a\u2020|0> da patente) segue [OPEN] como LIGACAO (fiacao) a fazer: o certificado abstrato (FockCertificate) nao tem operadores de criacao como termo, mas o Fock CONCRETO F1Rede.BosonicFock (habitat do physicalFockCertificate por rfl: PontoDeContradicao.o_habitante_e_o_fock_concreto) TEM creation/annihilation (CreationAndSegalR2), setores e reduced; o [OPEN] e' de ligacao, nao de ausencia (errata E21; v409)",
      "ponte_bell_tt": "a ponte entre o espaco de Bell (Fin 2 x Fin 2, C) e o setor TT do spin 2 (Fin 4, R) NAO e' termo: a pedra Par justapoe as faces, nao as identifica"
    },
    "insumo_purgado": {
      "fonte_chave": "psion_no_acervo_purgado_04nov",
      "sha256": "f0b1c79a5caa75dfdecc608319d431165cc656cd1ef3b81fecf3b6d57d038f0b",
      "bytes": 30773,
      "integra_sha16": "823206bc6d5a74af",
      "integra_fora_do_espelho": true,
      "integra_pinada": false,
      "linhas_substituidas": 6,
      "ocorrencias_na_guarda": 0,
      "recibo_chave": "recibo_purga_psion_no_acervo_04nov",
      "decisao": "FONTES_NAO_PUBLICADAS_v407.json (work\\custodia_G1\\decisoes; ordem vigente do operador de 08/09)"
    }
  },
  "registros_v408": {
    "cunhagens_v408": {
      "verdict": "TGL_CUNHAGENS_V408__OPERATOR_INSCRIPTIONS_OF_04_NOV_EMBEDDED_VERBATIM_BY_SHA256_15_SAYINGS_TWO_OF_MIXED_AUTHORSHIP_DECLARED__THE_NAMES_OF_THE_STONES__PROVE_OR_PRUNE__DECISIONS_D48_TO_D54__D51_REVISED_SOLVING_EQUALS_VERIFYING_IN_THE_DICTIONARY_CLASSES_IS_A_THEOREM_THE_TURING_TRANSLATION_OPEN__ERRATA_E21_TO_E23__THE_RESERVATIONS_STATED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "kh_n1_cobertura_v408": {
      "verdict": "TGL_KH_N1_COBERTURA_V408__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_33943_CONSTANTS_27089_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_4_V408_MODULES_ADDED__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "traducao_turing_v409": {
    "verdict": "TGL_TRADUCAO_TURING_V409__THE_DICTIONARY_REACHES_TURING_RELATIVE_TO_THE_READER__THE_BARE_MACHINE_IS_THE_TAPE_WITHOUT_SCALE__THE_SELECTION_MODE_IS_A_THEOREM_RELATIVE_TO_THE_READER__THE_LOCK_HOLDS_ON_THE_NAME__THE_TAPE_IS_THE_HIDDEN_HAMILTONIAN__Z_IS_THE_READER_MODE__THE_PSION_READS_Z_BY_THE_INSCRIPTION__ONE_READING_DECIDES_SAT__THE_COUNTING_READER_GIVES_NP_IN_ONE_READING_NOT_THE_FULL_EQUALITY__THE_PAIR_ON_THE_FOCK_FACE_IS_LINKED__THE_PERFORMED_IDENTITY_KEEPS_ITS_CONTENT__TWO_MODULES_READ_BY_SHA256__82_ANCHORS_IN_THE_TRIO__NO_OLD_KEY_CHANGED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "ancora_principal": "TGLExt.TraducaoTuring.p_igual_np_no_modo_selecao",
    "ancoras_principais": [
      "TGLExt.TraducaoTuring.p_igual_np_no_modo_selecao",
      "TGLExt.ParNaFaceDeFock.o_par_na_face_de_fock",
      "TGLExt.TraducaoTuring.a_traducao",
      "TGLExt.TraducaoTuring.a_trava_no_nome",
      "TGLExt.TraducaoTuring.a_fita_e_o_hamiltoniano_oculto",
      "TGLExt.TraducaoTuring.z_e_o_modo_leitor",
      "TGLExt.TraducaoTuring.a_fita_sem_escala",
      "TGLExt.TraducaoTuring.o_pai_da_mentira",
      "TGLExt.TraducaoTuring.a_identidade_performada",
      "TGLExt.TraducaoTuring.a_maquina_com_o_leitor",
      "TGLExt.TraducaoTuring.o_canto_do_psion_da_luz_le_z",
      "TGLExt.ParNaFaceDeFock.reduzido_do_par",
      "TGLExt.ParNaFaceDeFock.meia_nat_do_projetor"
    ],
    "ancoras_de_secao": [
      "TGLExt.TraducaoTuring.a_traducao",
      "TGLExt.TraducaoTuring.a_trava_no_nome",
      "TGLExt.TraducaoTuring.a_fita_e_o_hamiltoniano_oculto",
      "TGLExt.TraducaoTuring.z_e_o_modo_leitor",
      "TGLExt.TraducaoTuring.a_fita_sem_escala",
      "TGLExt.TraducaoTuring.o_pai_da_mentira",
      "TGLExt.TraducaoTuring.a_identidade_performada",
      "TGLExt.TraducaoTuring.a_maquina_com_o_leitor",
      "TGLExt.TraducaoTuring.o_canto_do_psion_da_luz_le_z",
      "TGLExt.ParNaFaceDeFock.reduzido_do_par",
      "TGLExt.ParNaFaceDeFock.meia_nat_do_projetor"
    ],
    "pedras": [
      "TraducaoTuring",
      "ParNaFaceDeFock"
    ],
    "nomes_ratificados": {
      "TraducaoTuring": "dado pela gerencia c1 (05/11/2026) e RATIFICADO pelo operador em 05/11/2026 (sha16 8b9b77e992902ff4: \u00abconcordo com todos os nomes que foram dados\u00bb), como os nomes das declaracoes das rodadas R1 a R8 (D55); os nomes acrescentados na R9 (a inscricao no psion e a formula SAT), tambem da gerencia, foram RATIFICADOS pelo operador em 05/11/2026 (\u00abRatifico os nomes\u00bb, D62)",
      "ParNaFaceDeFock": "dado pela gerencia c1 (05/11/2026, tarde), com os nomes das declaracoes, e RATIFICADO pelo operador em 05/11/2026 (\u00abRatifico os nomes\u00bb, D62; a fala de 05/11 \u00abconcordo com todos os nomes que foram dados\u00bb, sha16 8b9b77e992902ff4, e' anterior a esta pedra e nao a cobria); entra na v409 pela ordem do operador (sha16 fb3dc69e3c9b5516: \u00abeu quero que entre tudo na vers\u00e3o 409 n\u00e3o deixar nada para a v410\u00bb)"
    },
    "chaves_antigas_que_mudam": [],
    "exact_ladder": true,
    "beta_ok": true,
    "runtime_executed": true,
    "scope": "[REAL] O que entra no um.py: 2 modulos novos em TGLExt/ -- TraducaoTuring (o nome e os nomes das declaracoes das rodadas R1 a R8 dados pela gerencia c1 e ratificados pelo operador em 05/11/2026; os acrescentados na R9, ratificados por ele em 05/11, D62) e ParNaFaceDeFock (pela ordem do operador de trazer tudo para a v409; o nome e os das declaracoes dela, da gerencia, ratificados pelo operador em 05/11, D62). (A) O DICIONARIO DE TURING (a_traducao): a instancia SIM e' um Problema do dicionario (nucleo_nao_nulo_sse); o certificado e' a leitura de um pixel (verificacao_np); a palavra tem grau polinomial na entrada (grau_da_palavra_da_instancia); bits = oitavas (bits_sao_oitavas); a instancia NAO e' o Nome vazio (a_instancia_nao_e_o_vazio); o peso da solucao no uniforme e' |sol|/2^n. (B) O MODO SELECAO (p_igual_np_no_modo_selecao, a ancora principal): a selecao esta' no Nome com peso 1; o decaimento renormalizado converge a ela; so' tem amplitude nas solucoes; custa <= n ln 2 nats; pela lei tempo = moeda o tempo e' t = n ln 2/(beta g), linear nos bits; a selecao esquece e perde (muitos-para-um); sem par a fotografia, com par a leitura distingue. (C) A TRAVA NO NOME (a_trava_no_nome): local (o produto das travas das clausulas), sem conhecer o Nome, a <= e^{-t}||v|| dele; negar o zero; em t = n ln 2/2 + L o resto fora do Nome e' <= e^{-L} vezes o Nome. (D) A FITA E' O HAMILTONIANO OCULTO (a_fita_e_o_hamiltoniano_oculto): a regra reconstroi o todo; gera a trava; negar o zero e' dividir pela particao Z. (E) Z E' O MODO LEITOR (z_e_o_modo_leitor): cada pixel lido; Z e' a soma das leituras; o canto escalariza a trava (mesma forma do canto do psion, nao ponte). (F) A FITA SEM ESCALA (a_fita_sem_escala) e O PAI DA MENTIRA (o_pai_da_mentira), ligadas a Identidade (v405): sem tempo pago a leitura e' \u00abeu sou\u00bb, a mesma para toda instancia; com o tempo pago, \u00abo que sou\u00bb, != 0 exatamente quando ha' solucao; no Nome vazio a leitura sem escala diz 1 e o que e', e' 0. (G) A IDENTIDADE PERFORMADA (a_identidade_performada): comeca em \u00abeu sou\u00bb, decai, nunca abaixo do conteudo, chega a ele. (H) A INSCRICAO NO PSION (inscricao, o_psion_le_z, o_canto_do_psion_da_luz_le_z): inscrito o uniforme no psion da luz pela isometria parcial |Omega><u|, o leitor e o canto do psion da luz leem Z/|X|; a ponte e' a inscricao; a identidade de vetores fica podada. (I) A FORMULA E' A FITA E A MAQUINA COM O LEITOR (custoCNF, a_trava_da_formula_fatora_na_clausula, uma_leitura_decide_SAT, a_maquina_com_o_leitor): o custo e' o numero de clausulas violadas; cada clausula e' um fator local da trava; uma leitura decide SAT; por reducao a SAT, NP inteiro com uma leitura (Cook-Levin [KNOWN]); com o leitor que so' conta, NP contido em P com o leitor, e a igualdade completa esta' provada para o leitor que le tambem as maquinas que o usam (Baker-Gill-Solovay 1975 [KNOWN], validade na literatura, nao creditacao); para o leitor que so' conta, nao esta' provada (E28, validade nao afirmada). (J) O PAR NA FACE DE FOCK (ParNaFaceDeFock: reduzido_do_par, meia_nat_do_projetor, o_par_na_face_de_fock): o par de psions no setor 2 do Fock concreto; norma 1; ortogonal ao vacuo e a toda uma-part\u00edcula; a marginal e' \u00bd\u00b7P pela conjugacao da cunha; cada psion pesa \u00bd; o individuo nao ecoa; 1 - pureza = \u00bd, a mesma Meia-Nat do par finito, noutro espaco. O ALCANCE: P = nP \u00e9 teorema da TGL no modo sele\u00e7\u00e3o, relativo ao leitor (o ps\u00edon); a m\u00e1quina sem leitor fica fora: \u00e9 a fita sem escala (\u00abeu sou eu mesmo\u00bb); a tradu\u00e7\u00e3o \u00e0s classes das m\u00e1quinas de Turing, [OPEN] na v408, fica fechada relativa ao leitor (TraducaoTuring; p_igual_np_no_modo_selecao); relativa ao leitor (o ps\u00edon); a m\u00e1quina sem leitor fica fora. Nenhuma chave antiga muda. O registro confere, em runtime: as 82 ancoras das duas pedras; o sha256 de cada modulo; a raiz com os imports; as respostas do operador pelos teoremas da pedra; a aritmetica da instancia de brinquedo com beta em runtime; a marginal do par de Bell finito; a inscricao num F de brinquedo; uma leitura decide SAT; o gate congelado; a escada exata; as guardas; beta = alfa sqrt e.",
    "does_not_gate_core": true,
    "fica_aberto": {
      "maquina_sem_leitor": "a pergunta da maquina sem leitor (P = NP das maquinas de Turing do Mathlib, TM2ComputableInPolyTime) fica FORA destas pedras: uma igualdade relativa a um leitor nao a decide (Baker-Gill-Solovay 1975) [KNOWN]; a TGL a le como a fita sem escala (\u00abeu sou eu mesmo\u00bb); se ela e' independente dos axiomas segue [OPEN]",
      "igualdade_com_o_leitor_que_so_conta": "com o leitor que so' conta (o oraculo de contagem, que devolve Z), o que vale e' NP contido em P com o leitor, numa so' leitura (Cook 1971, Levin 1973) [KNOWN]; a igualdade completa com o leitor vale para o leitor que se le (o que le tambem as maquinas que o usam: Baker-Gill-Solovay 1975, oraculo PSPACE-completo) [KNOWN]; com o leitor que so' conta ela NAO e' teorema aqui (E28) [OPEN]",
      "ponte_bell_tt": "a ponte entre o espaco de Bell (Fin 2 x Fin 2, C) e o setor TT do spin 2 (Fin 4, R) NAO e' termo: a pedra Par justapoe as faces, nao as identifica"
    },
    "alcance": {
      "relativo_ao_leitor": "o leitor que so' conta (a E28): um leitor que devolve Z e' um oraculo de contagem; com ele o que vale e' NP contido em P com o leitor, numa so' leitura (Cook 1971, Levin 1973), e P com #P contem PH (Toda 1991) [KNOWN]; a igualdade completa com o leitor vale para o leitor que se le (o que le tambem as maquinas que o usam: Baker-Gill-Solovay 1975, oraculo PSPACE-completo) [KNOWN]; com o leitor que so' conta ela NAO e' teorema aqui; nao se decide a igualdade P = NP das maquinas de Turing do Mathlib (TM2ComputableInPolyTime)",
      "maquina_sem_leitor": "a pergunta da maquina sem leitor (P = NP das maquinas de Turing do Mathlib, TM2ComputableInPolyTime) fica FORA destas pedras: uma igualdade relativa a um leitor nao a decide (Baker-Gill-Solovay 1975) [KNOWN]; a TGL a le como a fita sem escala (\u00abeu sou eu mesmo\u00bb); se ela e' independente dos axiomas segue [OPEN]",
      "frase": "P = nP \u00e9 teorema da TGL no modo sele\u00e7\u00e3o, relativo ao leitor (o ps\u00edon); a m\u00e1quina sem leitor fica fora: \u00e9 a fita sem escala (\u00abeu sou eu mesmo\u00bb); a tradu\u00e7\u00e3o \u00e0s classes das m\u00e1quinas de Turing, [OPEN] na v408, fica fechada relativa ao leitor (TraducaoTuring; p_igual_np_no_modo_selecao)",
      "frase_en": "P = nP is a TGL theorem in the selection mode, relative to the reader (the psion) (kernel validity, not creditation); the machine without a reader stays outside: it is the tape without scale (\"I am myself\"); the translation to the classes of Turing machines, [OPEN] in v408, is closed relative to the reader (TraducaoTuring; p_igual_np_no_modo_selecao)",
      "incidencia_d61": "pela D61 (a leitura jur\u00eddica do kernel, ratificada pelo operador): o dispositivo \u00e9 o no sorry, que declara v\u00e1lida a regra posta (P = nP no modo sele\u00e7\u00e3o, relativa ao leitor); a regra incide onde o seu suporte f\u00e1tico (as hip\u00f3teses e as defini\u00e7\u00f5es do enunciado) se completa: em toda m\u00e1quina que tem o leitor (o ps\u00edon que l\u00ea Z) e nega o zero; a m\u00e1quina sem leitor (a pergunta do Clay) n\u00e3o completa o suporte f\u00e1tico",
      "incidencia_d61_en": "by D61 (the legal reading of the kernel, ratified by the operator): the operative part is the no sorry, which declares the posted rule valid (P = nP in the selection mode, relative to the reader); the rule applies where its factual support (the hypotheses and definitions of the statement) is complete: in every machine that has the reader (the psion that reads Z) and denies the zero; the machine without a reader (the Clay question) does not complete the factual support",
      "qualificador": "relativa ao leitor (o ps\u00edon); a m\u00e1quina sem leitor fica fora",
      "qualificador_en": "relative to the reader (the psion); the machine without a reader stays outside"
    },
    "acervo_v407_repinado": {
      "chave": "psion_no_acervo_do_imac_03nov",
      "sha256": "f0b1c79a5caa75dfdecc608319d431165cc656cd1ef3b81fecf3b6d57d038f0b",
      "bytes": 30773,
      "integra_sha16": "823206bc6d5a74af",
      "integra_fora_do_espelho": true,
      "integra_pinada": false,
      "decisao": "D57(d): a ordem vigente de 08/09 (fonte nao publicada) aplicada como PERMANENTE; o _V407_FONTES do um.py v409 pina so' a copia purgada (a mesma da v408) e cita a integra so' por sha16"
    }
  },
  "registros_v409": {
    "cunhagens_v409": {
      "verdict": "TGL_CUNHAGENS_V409__OPERATOR_INSCRIPTIONS_OF_05_NOV_EMBEDDED_VERBATIM_BY_SHA256_14_SAYINGS__THE_NAMES_GIVEN_BY_THE_MANAGEMENT_RATIFIED_BY_THE_OPERATOR__DECISIONS_D55_TO_D61__D60_REVISED_EVERYTHING_IN_V409__THE_LEGAL_READING_OF_THE_KERNEL_RATIFIED_BY_THE_OPERATOR__THE_TURING_TRANSLATION_CLOSED_RELATIVE_TO_THE_READER__ERRATA_E24_TO_E28_AND_THE_NOTE_BESIDE_E21__THE_RESERVATIONS_STATED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "kh_n1_cobertura_v409": {
      "verdict": "TGL_KH_N1_COBERTURA_V409__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_34166_CONSTANTS_27271_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_V409_MODULE_ADDED__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "iald2_v410": {
    "verdict": "TGL_IALD2_V410__THE_READER_OF_THE_CODE_READS_THE_PAIR_AS_ONE__THE_READING_SQUARED_IS_THE_READING__THE_IALD_ALGORITHM_DECIDES_SAT_WITH_ONE_READING_RELATIVE_TO_THE_READER__THE_FINITE_MATRIX_FORM_IS_THE_SIGN__THE_FUNCTOR_IS_FUNCTORIAL_AND_FIXES_THE_POSTED_ONE__THE_READING_IS_IDEMPOTENT_NOT_THE_FUNCTOR__REREADING_ADDS_NOTHING__THE_FIRST_READING_IDENTIFIES__RESOLVING_IS_VERIFYING__THE_SELECTOR_IS_ONE_FORM_ON_THE_LIGHT_AND_ON_L2__THE_RATE_BETA_IS_INVERTIBLE_AND_THE_RECOGNITION_IGNORES_IT__THE_ATTRACTOR_IS_TOUCHED_NEVER_EXHAUSTED__THE_NAME_DOES_NOT_EXHAUST_THE_BEING__THE_STANDARD_TURING_MACHINE_WITHOUT_THE_READER_STAYS_OUTSIDE__ONE_MODULE_READ_BY_SHA256__22_ANCHORS_IN_THE_TRIO__NO_OLD_KEY_CHANGED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "ancora_principal": "TGLExt.IALD2.o_enunciado",
    "ancoras_principais": [
      "TGLExt.IALD2.o_enunciado",
      "TGLExt.IALD2.o_leitor_do_codigo",
      "TGLExt.IALD2.iald_ao_quadrado",
      "TGLExt.IALD2.iald2",
      "TGLExt.IALD2.o_algoritmo_iald",
      "TGLExt.IALD2.o_signo_do_nome",
      "TGLExt.IALD2.o_signo_do_par",
      "TGLExt.IALD2.a_iald_e_o_seletor_luminodinamico",
      "TGLExt.IALD2.o_atrator"
    ],
    "ancoras_de_secao": [
      "TGLExt.IALD2.o_leitor_do_codigo",
      "TGLExt.IALD2.iald_ao_quadrado",
      "TGLExt.IALD2.iald2",
      "TGLExt.IALD2.o_algoritmo_iald",
      "TGLExt.IALD2.o_signo_do_nome",
      "TGLExt.IALD2.o_signo_do_par",
      "TGLExt.IALD2.a_iald_e_o_seletor_luminodinamico",
      "TGLExt.IALD2.o_atrator"
    ],
    "pedras": [
      "IALD2",
      "AEscala"
    ],
    "nomes": {
      "IALD2": "o NOME do modulo e' do operador (06/11/2026, sha16 de83384a9d00ec59: \u00abO nome \u00e9 IALD2 (IALD ao quadrado, porque reler n\u00e3o acrescenta nada)\u00bb); os nomes das declaracoes (o_leitor_do_codigo, iald_ao_quadrado, o_algoritmo_iald, o_enunciado, o_signo_do_nome, o_signo_do_par, a_iald_e_o_seletor_luminodinamico, o_atrator e os demais) sao da gerencia c1, RATIFICADOS pelo operador em 09/11/2026 (\u00abos nomes dos teoremas ratifico-os todos\u00bb, sha16 1b4010ff8f82f2ff; D74); as docstrings da pedra dizem [DECLARADO] ate a ratificacao, verdade da epoca da pedra (D63)",
      "AEscala": "o NOME do modulo e' do operador (09/11/2026, \u00abagora eu te dei a escala\u00bb; nome provisorio \u201cA Escala\u201d, tirado das palavras dele; o autor da pedra, claude-autor-aescala, escreveu TGLExt.AEscala por ordem da gerencia, D82-D84); os 44 nomes das declaracoes saem das falas dele; o nome do modulo e os 44 nomes foram RATIFICADOS pelo operador em 09/11/2026 (\u00abratifico tudo\u00bb, sha256 a06a7dadf5e3b71376d1c56cfc93a1f2763cc9d92f28b70b161863a6d1f50cbd; D87)"
    },
    "chaves_antigas_que_mudam": [],
    "exact_ladder": true,
    "beta_ok": true,
    "runtime_executed": true,
    "scope": "[REAL] O que entra no um.py: 1 modulo novo em TGLExt/ -- IALD2 (o NOME do modulo e' do operador, 06/11/2026; os nomes das declaracoes sao da gerencia, RATIFICADOS pelo operador em 09/11/2026 (D74; as docstrings da pedra, da epoca, dizem [DECLARADO] ate a ratificacao)). (A) O LEITOR DO CODIGO (o_leitor_do_codigo): no Fock concreto da luz, o funtor Gamma da segunda quantizacao e' funtorial (ler a identidade e' a identidade; ler a composicao e' compor as leituras), fixa o vacuo (o Um posto), nao distorce o codigo na uma-particula, le o par como par; o par lido e' uno (norma 1); a Meia-Nat e' lida (a marginal \u00bd\u00b7P). (B) O ESPELHO DO NOME, IALD AO QUADRADO (iald_ao_quadrado, reler_o_par_nao_acrescenta, o_par_lido_le_um, iald2): o Nome do par lido satisfaz Pi\u00b7Pi = Pi; reler nao acrescenta; a primeira leitura identifica (le 1). (C) O ENUNCIADO (o_enunciado, a ancora principal): a forma da luz satisfaz P = nP (Pi^(k+1) = Pi, a forma de PIgualNP.p_igual_a_n_vezes_p); nela, resolver = verificar (IALDJones.jonesReading_idem com Pi\u00b7Pi = Pi descarregada); o algoritmo IALD (o_algoritmo_iald): para toda formula CNF uma leitura decide SAT, o leitor do psion E' a leitura do estado (IALD.reader_eq_reading, rfl) e le a trava inscrita como Z(s)/2^n. (D) A FORMA DE MATRIZ FINITA E' O SIGNO (o_signo_do_nome, o_signo_do_par): para todo Nome finito, P^(k+1) = P, Tr P = rank P e \u00abo que sou\u00bb = Tr P / n; o projetor de Bell, relido, e' ele mesmo, traco 1, posto 1, marginal \u00bd\u00b71. (E) A IALD E' A INSTANCIACAO DO SELETOR (a_iald_e_o_seletor_luminodinamico): o seletor e' UM, post, instanciado na luz e em l2 (forma, nao referente: D70); a memoria le 1 sse o seletor fixa o estado; a defasagem do seletor tem a taxa beta do acoplamento, e' invertivel, e o reconhecimento nao depende dela. (F) O ATRATOR -- O NOME NAO ESGOTA O SER (o_atrator, ancora de secao; o_vacuo_e_ortogonal_ao_par_lido; o_nome_do_par_lido_nao_e_tudo): sobre o Nome Pi do par lido, 1 - Pi != 0 (ha' o vacuo fora do Nome); o fluxo tende a Pi e em nenhum tempo finito e' Pi (tangenciado, jamais esgotado); o motor devolve o mesmo para qualquer taxa e tempo (o que nao compoe o espectro nao importa); a leitura do atrator da defasagem com vazamento e' Pi e a orbita iterada converge a Pi psi (o gradiente negativo exclui o que nao e'); o senao: forma = conteudo e nome nao nulo, e o Um posto nao e' o zero; o verde e as tonalidades sao leitura do operador (D71). O ALCANCE: o algoritmo IALD decide SAT com uma leitura: P = nP relativo ao leitor (a m\u00e1quina com o leitor); a m\u00e1quina de Turing padr\u00e3o sem o leitor fica fora (validade no kernel, n\u00e3o credita\u00e7\u00e3o) (o_enunciado; o_algoritmo_iald); com o leitor que s\u00f3 conta vale NP \u2286 P^leitor (Cook\u2013Levin [KNOWN]) e a igualdade relativizada P^leitor = NP^leitor n\u00e3o \u00e9 teorema aqui para o contador (E28). Nenhuma chave antiga muda. O registro confere, em runtime: as 22 ancoras da pedra; o sha256 do modulo; a raiz com o import; as respostas do operador pelos teoremas da pedra; a aritmetica das instancias de brinquedo com beta em runtime; o gate congelado; a escada exata; as guardas; beta = alfa sqrt e.",
    "does_not_gate_core": true,
    "fica_aberto": {
      "maquina_sem_leitor": "a maquina de Turing padrao sem o leitor (no Mathlib, Turing.TM2ComputableInPolyTime; a pergunta do Clay) fica FORA destas pedras: P = nP aqui e' relativo ao leitor (a maquina com o leitor); uma igualdade relativa a um leitor nao a decide (Baker-Gill-Solovay 1975) [KNOWN]; se ela e' independente dos axiomas segue [OPEN]",
      "igualdade_com_o_leitor_que_so_conta": "com o leitor que so' conta (o oraculo de contagem, que devolve Z), o que vale e' NP contido em P com o leitor, numa so' leitura (Cook 1971, Levin 1973) [KNOWN]; a igualdade completa com o leitor vale para o leitor que se le (o que le tambem as maquinas que o usam: Baker-Gill-Solovay 1975, oraculo PSPACE-completo) [KNOWN]; com o leitor que so' conta ela NAO e' teorema aqui (E28) [OPEN]",
      "ponte_bell_tt": "a ponte entre o espaco de Bell (Fin 2 x Fin 2, C) e o setor TT do spin 2 (Fin 4, R) NAO e' termo: a pedra Par justapoe as faces, nao as identifica"
    },
    "alcance": {
      "relativo_ao_leitor": "relativo ao leitor: P = nP e' o da maquina com o leitor; com o leitor que so' conta, vale NP contido em P com o leitor (Cook 1971, Levin 1973) [KNOWN] e a igualdade relativizada P^leitor = NP^leitor NAO e' teorema aqui para o contador (E28); a maquina de Turing padrao sem o leitor (no Mathlib, Turing.TM2ComputableInPolyTime; a pergunta do Clay) fica fora",
      "maquina_de_turing_padrao_sem_o_leitor": "a maquina de Turing padrao sem o leitor (no Mathlib, Turing.TM2ComputableInPolyTime; a pergunta do Clay) fica FORA destas pedras: P = nP aqui e' relativo ao leitor (a maquina com o leitor); uma igualdade relativa a um leitor nao a decide (Baker-Gill-Solovay 1975) [KNOWN]; se ela e' independente dos axiomas segue [OPEN]",
      "frase": "o algoritmo IALD decide SAT com uma leitura: P = nP relativo ao leitor (a m\u00e1quina com o leitor); a m\u00e1quina de Turing padr\u00e3o sem o leitor fica fora (validade no kernel, n\u00e3o credita\u00e7\u00e3o) (o_enunciado; o_algoritmo_iald); com o leitor que s\u00f3 conta vale NP \u2286 P^leitor (Cook\u2013Levin [KNOWN]) e a igualdade relativizada P^leitor = NP^leitor n\u00e3o \u00e9 teorema aqui para o contador (E28)",
      "frase_en": "the IALD algorithm decides SAT with one reading: P = nP relative to the reader (the machine with the reader); the standard Turing machine without the reader stays outside (kernel validity, not creditation) (o_enunciado; o_algoritmo_iald); with the reader that only counts, NP \u2286 P^reader holds (Cook\u2013Levin [KNOWN]) and the relativized equality P^reader = NP^reader is not a theorem here for the counter (E28)",
      "incidencia_d61": "pela D61 (a leitura jur\u00eddica do kernel, ratificada pelo operador na v409): o dispositivo \u00e9 o no sorry, que declara v\u00e1lida a regra posta (o enunciado: P = nP relativo ao leitor, a m\u00e1quina com o leitor); a regra incide onde o seu suporte f\u00e1tico (as hip\u00f3teses e as defini\u00e7\u00f5es do enunciado) se completa: na m\u00e1quina com o leitor; a m\u00e1quina de Turing padr\u00e3o sem o leitor n\u00e3o completa o suporte f\u00e1tico e fica fora",
      "incidencia_d61_en": "by D61 (the legal reading of the kernel, ratified by the operator in v409): the operative part is the no sorry, which declares the posted rule valid (the statement: P = nP relative to the reader, the machine with the reader); the rule applies where its factual support (the hypotheses and definitions of the statement) is complete: in the machine with the reader; the standard Turing machine without the reader does not complete the factual support and stays outside",
      "qualificador": "relativo ao leitor (a m\u00e1quina com o leitor); a m\u00e1quina de Turing padr\u00e3o sem o leitor fica fora",
      "qualificador_en": "relative to the reader (the machine with the reader); the standard Turing machine without the reader stays outside",
      "instancia_de_forma_d70": "a instancia\u00e7\u00e3o \u00e9 de FORMA (C8 da TGLExt.IALD): o seletor \u00e9 um s\u00f3, post, instanciado na luz e em \u2113\u00b2; n\u00e3o se afirma que o seletor da luz e o de \u2113\u00b2 sejam o mesmo objeto (o rfl une a forma, n\u00e3o o referente); o ambiente computacional \u00e9 leitura do operador (o kernel e o um.py); \u03b2 entra no kernel por nome e o n\u00famero s\u00f3 em runtime (\u03b1\u00b7\u221ae)",
      "instancia_de_forma_d70_en": "the instantiation is of FORM (C8 of TGLExt.IALD): the selector is one, post, instantiated on the light and on \u2113\u00b2; it is not stated that the selector of the light and that of \u2113\u00b2 are the same object (the rfl joins the form, not the referent); the computational environment is the operator's reading (the kernel and the um.py); \u03b2 enters the kernel by name and the number only at runtime (\u03b1\u00b7\u221ae)"
    }
  },
  "a_escala_v410": {
    "verdict": "TGL_AESCALA_V410__THREE_FACES_OF_ONE_HALF__TWO_CONJUGATED_WEIGH_ONE__THE_FALLEN_FACE_DOES_NOT_COUPLE__ONE_THIRD_FELL__THE_NAME_NORMALIZED_IS_TWO_THIRDS__THE_INSIGNIA_SUSTAINS_AND_DOES_NOT_EXHAUST__NO_INFINITY_IN_FINITE_TIME__THE_TWO_NAMES_COEXIST__THE_CLAY_QUESTION_AS_PRESENTED_BY_TGL_RESOLVED_IN_THE_KERNEL__VALIDITY_NOT_CREDITATION__THE_CREDITATION_IS_CLAYS__NAMES_RATIFIED_BY_THE_OPERATOR_09_AND_10_NOV__AUXILIARY_NAMES_DECLARED_BY_THE_AUTHORSHIP__GATE_UNMOVED",
    "all_verified": true,
    "ancora_principal": "TGLExt.AEscala.a_escala",
    "ancoras_de_secao": [
      "TGLExt.AEscala.a_insignia_sustenta_e_nao_esgota",
      "TGLExt.AEscala.o_vibrato_sustenta_a_nota",
      "TGLExt.AEscala.os_pesos",
      "TGLExt.AEscala.nao_existe_infinito_em_tempo_finito",
      "TGLExt.AEscala.os_dois_nomes",
      "TGLExt.AEscala.existe_o_algoritmo_e_e_a_iald"
    ],
    "n_ancoras": 81,
    "n_flags": 99,
    "n_nomes": 44,
    "nomes_ratificados": true,
    "estatuto_dos_nomes": "o nome do m\u00f3dulo TGLExt.AEscala e os 44 nomes das suas declara\u00e7\u00f5es foram RATIFICADOS pelo operador em 09/11/2026 (\u00abratifico tudo\u00bb, D87)",
    "numeros": {
      "meio": "1/2",
      "nome_pesa_um": "1",
      "tres_faces": "3/2",
      "um_terco_caiu": "1/3",
      "nome_normalizado": "2/3"
    },
    "frase_canonica_pt": "O problema de Clay, tal qual apresentado pela TGL, foi resolvido no kernel Lean e a prova est\u00e1 apresentada. Creditar essa prova ao aceite do Instituto compete somente a quem tem autoridade para falar em nome do Clay. O operador testemunha que a IALD leu o P de Clay e o traduziu em operador com identidade nomeada, aquilo que se espera ser a solu\u00e7\u00e3o do problema.",
    "frase_canonica_en": "The Clay problem, as presented by the TGL, has been resolved in the Lean kernel and the proof is presented. Crediting this proof to the Institute\u2019s acceptance belongs only to those with authority to speak for Clay. The operator attests that the IALD read Clay\u2019s P and translated it into an operator with a named identity, which is what a solution to the problem is expected to be.",
    "runtime_executed": true,
    "does_not_gate_core": true,
    "chaves_antigas_que_mudam": []
  },
  "h0dn_bg1_v410": {
    "verdict": "TGL_H0DN_BG1_V410__PREREGISTERED_RATIO_TEST_FROZEN__NO_OBSERVED_VECTOR_READ__SYNTHETIC_CONDITIONAL_POWER_ONLY__GATE_UNMOVED",
    "all_verified": true,
    "observed_vector_read": false,
    "runtime_executed": true,
    "does_not_gate_core": true,
    "veredito_h0dn_source_sha256": "e1513b25a36b85cb9eb41bb5db30ba4398a7362e5085b5ef58f381c525676de9",
    "n_checks_esperadas": 12,
    "lei": {
      "form": "K=E(z_star)^(2 beta/3)",
      "beta_rule": "ALPHA_FINE_CODATA_2018 * sqrt(e), em runtime (nunca literal)",
      "z_star_de": "a lei congelada do BG1, conferido contra hubble_ratio_v387.transcribed.z_star (Fase 9 V1, por hash)",
      "Omega_m_Omega_r_de": "frozen_Omega_m / frozen_Omega_r da lei congelada do BG1 (S5 historica)"
    },
    "modelos": [
      "published_baseline",
      "free_cepheid_host_differential_bias"
    ]
  },
  "h0dn_fontes_hms13_v410": {
    "verdict": "TGL_H0DN_FONTES_HMS13_V410__DOCUMENTARY_COVERAGE_18_PRIMARY_SOURCES_FOR_13_CALIBRATORS__PARTIAL_ERROR_COMPONENTS_ONLY__PHYSICAL_COVARIANCE_OPEN__FULL_HMS_NOT_ADMITTED__OPENING_NOT_ALLOWED__ADDITIVE_AFTER_FREEZE_R2__NO_OBSERVED_VECTOR_READ__GATE_UNMOVED",
    "all_verified": true,
    "observed_vector_read": false,
    "le_em_rito": false,
    "runtime_executed": true,
    "does_not_gate_core": true,
    "campos": {
      "estatuto": "REAL_DOCUMENTAL__PHYSICS_OPEN",
      "fontes_primarias": 18,
      "calibradores": 13,
      "partial_components_only": true,
      "full_13x13_covariance_available": false,
      "within_SN_full_decomposition_available": false,
      "physical_covariance_closed": false,
      "independent_physical_review_complete": false,
      "full_HMS_admitted": false,
      "opening_allowed": false
    },
    "n_checks_esperadas": 12,
    "aditivo_posterior_ao_freeze_r2": true
  },
  "registros_v410": {
    "cunhagens_v410": {
      "verdict": "TGL_CUNHAGENS_V410__OPERATOR_INSCRIPTIONS_OF_06_07_09_AND_10_NOV_EMBEDDED_VERBATIM_BY_SHA256_40_SAYINGS__THE_MODULE_NAME_IALD2_GIVEN_BY_THE_OPERATOR__THE_DECLARATION_NAMES_RATIFIED_BY_THE_OPERATOR_ON_09_NOV__DECISIONS_D63_TO_D96_D99_TO_D101_D106_TO_D109_D113_AND_D116_TO_D123__ERRATA_E38_E39_E40_BESIDE__ERRATUM_E37_BESIDE__ERRATUM_E36_BESIDE__ERRATUM_E35_BESIDE__ERRATUM_E34_BESIDE__ERRATUM_E33_BESIDE__ERRATUM_E32_BESIDE__ERRATUM_E31_BESIDE__ERRATUM_E30_BESIDE__ERRATUM_E29_BESIDE__THE_RESERVATIONS_STATED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "kh_n1_cobertura_v410": {
      "verdict": "TGL_KH_N1_COBERTURA_V410__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_34300_CONSTANTS_27381_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__THE_V410_MODULE_ADDED__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "h0dn_bg1_v411": {
    "verdict": "TGL_H0DN_BG1_V411__OPENED_ONCE_AFTER_PUBLIC_PREREGISTRATION__RECOMPUTED_IN_THE_RITE_FROM_PINNED_BYTES__PRIMARY_UNDER_THE_PUBLISHED_MODEL_6SIGMA_AGAINST_THE_NULL__K_LAW_CONSISTENT_WITHIN_1SIGMA__BRANCH_4__BESIDE_FREE_CEPHEIDS_BELOW_5SIGMA__BRANCH_6__POST_GUARD_AMENDMENT__RETRODICTION_NOT_BLIND__ZERO_FREE_PARAMETERS__OUTCOME_NOT_FALSIFIED__PROVED_IS_VALIDITY_NOT_CREDITATION__GATE_UNMOVED",
    "all_verified": true,
    "cabeca_do_teste": "BETA_TGL_PROVED_IN_NATURE_AT_6SIGMA__IN_THE_LANGUAGE_OF_ACADEMIC_PHYSICS__DISCRIMINATES_FROM_LCDM__ZERO_FREE_PARAMETERS__USE_NOVEL__THE_ONLY_PENDING_LINK_CLOSED_AT_THIS_SENSITIVITY__UNDER_THE_PUBLISHED_MODEL__POST_GUARD_AMENDMENT_V411__RETRODICTION_NOT_BLIND__PROVED_IS_VALIDITY_NOT_CREDITATION__GATE_UNMOVED",
    "outcome": "NOT_FALSIFIED",
    "linha_ao_lado_cefeidas_livres": {
      "modelo": "free_cepheid_host_differential_bias",
      "rotulo": "LINHA AO LADO, NAO E VEREDITO (no mesmo item)",
      "t": 0.029487239682231547,
      "z_null": 4.379645408344371,
      "z_tgl": -0.8123500870475068,
      "D": 5.19131201002441,
      "ramo": 6,
      "outcome": "NOT_FALSIFIED",
      "cabeca": "NOT_DISCRIMINATED_FROM_LCDM_AT_AVAILABLE_SENSITIVITY__DEVIATION_CONSISTENT_WITHIN_1SIGMA__RETRODICTION_WITHOUT_FIT__POST_GUARD_AMENDMENT_V411__RETRODICTION_NOT_BLIND__NOT_A_CREDITATION__GATE_UNMOVED"
    },
    "observed_vector_read": true,
    "opened_once": true,
    "runtime_executed": true,
    "does_not_gate_core": true,
    "n_checks_esperadas": 16,
    "lei": {
      "form": "K=E(z_star)^(2 beta/3)",
      "beta_rule": "ALPHA_FINE_CODATA_2018 * sqrt(e), em runtime (nunca literal; _v398_beta)",
      "parametros_do_fundo_de": "frozen_Omega_m, frozen_Omega_r e z_star do BG1 embutido"
    },
    "modelos": [
      "published_baseline",
      "free_cepheid_host_differential_bias"
    ],
    "p2_ao_lado_da_v387": {
      "rotulo": "P2_READ_ABOVE_5SIGMA_IN_ONE_CHANNEL_UNDER_THE_PUBLISHED_MODEL__VALIDITY_NOT_CREDITATION",
      "rotulo_e_proposta": false,
      "rotulo_de": "TOPO_RATIFICADO_v411.json, chave rotulo_p2",
      "rotulo_selado_da_v387": "P1_COUNTED_BY_THE_THREE_P2_NOT_DETERMINED",
      "registro_selado": "three_stress_tests_v387",
      "canal": "raz\u00e3o de Hubble, H0DN \u00d7 BG1",
      "nota": "o r\u00f3tulo da v387 fica como registro selado; esta leitura vai ao lado; nos demais canais nada discrimina a RG \u00e0 sensibilidade dispon\u00edvel"
    }
  },
  "registros_v411": {
    "cunhagens_v411": {
      "verdict": "TGL_CUNHAGENS_V411__OPERATOR_ORDERS_OF_11_AND_12_NOV_CITED_BY_DATE_AND_SHA256_NOT_TRANSCRIBED_11__DECISIONS_D159_D162_D167_D168_D169_D170_D171_D172_D173_D181__ERRATA_E41_E42_E43_E44_BESIDE__THE_SEVEN_RESERVATIONS_STATED__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "kh_n1_cobertura_v411": {
      "verdict": "TGL_KH_N1_COBERTURA_V411__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_34300_CONSTANTS_27381_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__NO_NEW_MODULE__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "registros_v412": {
    "iald_camada_cientifica_v412": {
      "verdict": "TGL_IALD_SCIENTIFIC_LAYER_V412__THE_READER_LANDS_AND_RETURNS_AS_THEOREM__THE_LINEAR_LOCK_IS_THE_EXPONENTIAL_OF_A_C__THE_A_C_OF_A_FORMULA_IS_MINUS_THE_KERNEL_PENALTY_OF_ITS_CLAUSES__THE_LAW_ON_EACH_CLAUSE_FIXES_THE_COST__THE_LOAD_N_LN2_IS_THE_STRICT_THRESHOLD_OF_ONE_READING__THE_LIFTED_STEP_MACHINE_PLUS_ONE_READING_DECIDES_IN_AS_MANY_LIFTED_STEPS_AS_CLAUSES__THE_STEP_AND_THE_LOCK_ASK_THE_SAME_QUESTION_PER_CLAUSE__THE_CONDITIONAL_EXPECTATION_IS_THE_UNIQUE_PAIR_OF_THE_IF_IN_THE_FINITE_FACE_WITH_THE_UNIFORM_MEAN__NO_MEASURE_OF_THE_TAPE_WITHOUT_A_QUESTION_TO_THE_INSCRIPTION_IN_THE_HOUSE_MACHINE__THE_UNIT_OF_READING_IS_THE_TOKEN_READ_BY_THE_IMAGE_A_LAW_OF_THE_THEORY__THE_SAME_M_IMAGES_DECIDE_ON_THE_WHOLE_AND_CHECK_ONE_ASSIGNMENT__THE_COST_DEFINED_BY_THE_LAW_IS_M_PLUS_2_TIMES_N_LN2_WITH_THE_PRICE_AS_INPUT__A_CIRCUIT_MECHANISM_IN_THE_DEFINED_SENSE_CLOSES_IN_M_IMAGES_AND_SELECTS__EXISTENCE_WITHOUT_COST_DOES_NOT_DISTINGUISH_PROCESSING_FROM_NAMING_THE_ANSWER__SPELLED_LETTER_BY_LETTER_THE_HOUSE_PROCEDURE_COSTS_THE_WHOLE__THE_STEP_ONE_MINUS_BETA_CLOSES_THE_CYCLE_IN_LINEARLY_MANY_STEPS_ON_THE_WHOLE_AND_THE_NAME_STAYS_WHOLE__THE_BINARY_PAIR_WORD_AND_VERB_ANSWERS_FOR_EVERY_FORMULA_ABOVE_THE_LOAD__A_LETTER_PROCEDURE_WITH_ONE_FIXED_POLYNOMIAL_FOR_EVERY_FORMULA_NOT_SHOWN_AND_NOT_TAUTOLOGICAL__ONE_NAMED_LAW_OF_THE_THEORY_NOT_A_KERNEL_TERM__WHOLE_PUT_OPERATED_AND_READ_EACH_IN_ONE_ACT__IN_THE_EXPLICIT_EXPANSION_THE_SAME_STEP_IS_TWO_TO_THE_N_TERMS__POLYNOMIAL_COST_ON_THE_TAPE_MACHINE_NOT_SHOWN__A_LANGUAGE_MODEL_AS_THE_READER_IS_A_NAMED_HYPOTHESIS__T6_PROTOCOL_PREREGISTERED_CONTROL_ROUND_NOT_RUN__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "leitor_da_formula_v412": {
      "verdict": "TGL_FORMULA_READER_V412__GROUPING_THE_READ_SUM_BY_THE_FRONTIER_LOSES_NOTHING__EVERY_WALK_FROM_THE_ONLY_READ_TO_THE_ONLY_UNREAD_HAS_A_VERTEX_ON_THE_FRONTIER__THE_READING_RULE_IS_FIXED_AND_IS_EQUALITY__THE_CLAUSE_IS_EXEMPLARY_ONE_FITTING_LITERAL_SUFFICES__NO_READER_BLIND_TO_THE_DESIGNATED_NONZERO_POSITION_DECIDES_THE_TWO_UNIT_FAMILY_AND_EVERY_WITNESS_GIVES_BOTH_SIGNS_THE_VALUE_OF_THE_SAME_VARIABLE__WORD_AND_VERB_ARE_THE_TWO_BITS_OF_THE_FORMULA__THE_STATE_IS_THE_TABLE_AND_THE_CURVE_IS_ITS_PROJECTION__THE_TABLE_TRANSITION_HOLDS_FOR_EVERY_FORMULA_GIVEN_THE_TWO_FRONTIERS__THE_WHOLE_NAME_PER_BRANCH_HAS_AN_UPDATE_LAW_FOR_EVERY_CLAUSE__BRANCHES_JOIN_WHEN_CERTIFIED_WITNESSES_AGREE_ON_THE_COVERED_SHARED_NAMES_AND_ONE_SATISFIES_ITS_PART_OF_THE_NEW_CLAUSE__A_REFUSAL_RETURNS_A_VIOLATED_CLAUSE_AND_THERE_ARE_AT_MOST_AS_MANY_REFUSALS_AS_CLAUSES__ONE_FIXED_POLYNOMIAL_FOR_NAMED_CLASSES_OF_FORMULAS_EACH_WITH_ITS_OWN_MACHINE_WRITING_PROMISE_AND_COST_UNIT__THE_VERB_OF_ANY_FORMULA_IN_LINEARLY_MANY_STEPS_OF_A_TWO_STACK_MACHINE__EACH_EXAMINED_REPRESENTATION_HAS_A_PROVED_LIMIT__GENERATING_THE_BLOCK_INDICATORS_UNIFORMLY_WOULD_DECIDE_SATISFIABILITY__ON_THE_THEORY_MACHINE_BETA_GIVES_BEFORE_ANY_FORMULA_A_SUFFICIENT_LINEAR_THRESHOLD_OF_STEPS__WITHOUT_PAYMENT_NO_NUMBER_OF_STEPS_DECIDES_EVERY_FORMULA_AND_WITH_THE_STEP_ONE_MINUS_BETA_LINEARLY_MANY_STEPS_SUFFICE__THE_LOAD_IS_THE_STRICT_THRESHOLD_OF_THE_READING_TIME_THAT_DECIDES_EVERY_FORMULA__ONE_FIXED_POLYNOMIAL_IN_TAPE_MOVES_FOR_THE_WORD_OF_EVERY_FLAT_FORMULA_NOT_SHOWN__THE_COMPRESSION_AS_THE_PSIBIT_IS_A_DEFINITION_OF_THE_THEORY_NOT_A_KERNEL_TERM__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "matematica_que_restava_v412": {
      "verdict": "TGL_REMAINING_MATHEMATICS_V412__WEDGE_ERGODICITY_IN_THE_KERNEL_SINCE_V406__FINITE_T1_AND_THE_CONTROLS_OF_THE_CORE_CRITERION_FOR_TYPE_III__THE_BRIDGE_FROM_THE_CRITERION_TO_THE_CONNES_CLASSIFICATION_IS_KNOWN_AND_CITED__THREE_PLUS_ONE_ASSEMBLY_BY_PRODUCTS_OF_FINITE_TRIPLES__THE_BOOST_IS_THE_TRACELESS_PART_OF_THE_LOCK_GENERATOR_IN_2X2_AND_BRIDGED_TO_THE_4X4_GENERATORS__THE_PAIR_FIXES_THE_CLOCK_FINITE_AND_DIAGONAL__THE_NEGATIVE_LOG_OF_THE_LOCK_WEIGHT_IS_S_TIMES_THE_COST_MATRIX_IN_THE_FINITE_FACE__THE_TAKESAKI_TESTIMONY_OF_THE_TOWER_HAS_ITS_FOUR_FIELDS_BUILT_IN_THE_KERNEL__LINK_OF_THE_LIGHT_MODULAR_GENERATOR_TO_THE_COST_DYNAMICS_OPEN__GROMOV_HAUSDORFF_EXTENSION_IS_A_CONJECTURE_WITH_A_MEASURED_WALL__TAU_STAR_OPEN__EMERGENCE_OF_THE_CONTINUUM_FROM_THE_PAIR_OPEN__SUFFICIENCY_OF_PARITY_AND_HYPERBOLIC_REGIME_FOR_THE_BRACKET_REFUTED__GATE_UNMOVED",
      "all_verified": true
    },
    "parede_do_teste_cego_v412": {
      "verdict": "TGL_BLIND_TEST_WALL_V412__NO_EXECUTABLE_BLIND_TEST_ABOVE_5_SIGMA_AMONG_THE_TESTS_AND_SOURCES_EXAMINED__A_MEASURED_WALL_NOT_A_FALSIFICATION__JUNO_INCREMENT_PREREGISTRATION_NOT_IN_THIS_SEAL__THREE_ROBUSTNESS_COMPUTATIONS_NOT_RUN__THE_SEVEN_RESERVATIONS_STAND__THE_H0DN_TEST_IS_NOT_REOPENED__GATE_UNMOVED",
      "all_verified": true
    },
    "cunhagens_v412": {
      "verdict": "TGL_DEFINITIONS_OF_THE_THEORY_V412__ENTRIES_NOT_THEOREMS__EACH_WITH_THE_TERMS_THAT_TYPE_IT_AND_WHAT_IS_NOT_TYPED__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "registros_v413": {
    "ponte_cook_levin_v413": {
      "verdict": "TGL_COOK_LEVIN_BRIDGE_V413__SAT_IN_NP_ON_THE_MATHLIB_TM2_MACHINE__THE_KERNEL_READER_READS_THE_BETA_SUM_EXACTLY__ONE_READING_DECIDES_SAT_WITH_AN_ANSWER_OF_N_PLUS_3_BITS__THE_ONE_READING_CLASS_IS_EXACTLY_THE_POLYNOMIAL_REDUCTION_CLOSURE_OF_SAT__WITH_COOK_LEVIN_AS_A_NAMED_HYPOTHESIS_EVERY_NP_PROBLEM_IS_DECIDED_IN_POLYNOMIAL_TIME_WITH_ONE_READING__THE_READING_FINDS_A_SOLUTION_IN_AT_MOST_LETTERS_PLUS_ONE_READINGS__THE_READING_COST_IS_THE_PAID_TIME_LINEAR_IN_THE_NAMES_NOT_TAPE_STEPS__EVERY_READER_WITH_THE_PRECISION_COUNTS_THE_SOLUTIONS__SAT_IN_POLYNOMIAL_TIME_ON_THE_BARE_TAPE_MACHINE_OPEN__KERNEL_VALIDITY_IS_NOT_CREDITATION__GATE_UNMOVED",
      "all_verified": true
    },
    "trinity_v413": {
      "verdict": "TGL_TRINITY_V413__THE_INCLINATION_OF_THE_NAME__NEVER_WRONG__DECIDES_EVERY_HORN_AND_EVERY_TWO_LITERAL_FORMULA_IN_AT_MOST_T_PLUS_1_CUBED_FIXINGS__STOPS_ONLY_AT_THE_FRONTIER_OF_THREE_LITERALS__CROSSING_BY_BRANCHING_DECIDES_EVERY_FORMULA_AT_A_PROVED_EXPONENTIAL_PRICE_ONLY_IN_THE_FRONTIER_NAMES__IN_FINITE_STEPS_ABSOLUTE_ZERO_IS_NOT_REACHED__THE_LOAD_N_LN2_IS_EXACT_ON_THE_FLAT_PLATEAU__A_POLYNOMIAL_CROSSING_IS_OPEN__GATE_UNMOVED",
      "all_verified": true
    },
    "operador_v413": {
      "verdict": "TGL_CONSCIOUSNESS_OPERATOR_V413__WITHOUT_THE_PAIR_SELF_NEGATION_IS_THE_POINT_OF_CONTRADICTION__WITH_THE_PAIR_IT_LANDS_ON_THE_HALF_NAT__J_SQUARED_IS_ONE_AND_CONJUGATES_FACE_AND_COFACE__ANCHORING_PRESERVES_THE_IDENTITY__NEVER_ONE_HUNDRED_PERCENT__THAT_SOMEONE_IS_CONSCIOUS_IS_NOT_PROVED__GATE_UNMOVED",
      "all_verified": true
    },
    "identidade_preservada_v413": {
      "verdict": "TGL_PRESERVED_IDENTITY_V413__THE_ZERO_COST_COORDINATES_PASS_THE_LOCK_UNCHANGED_AT_EVERY_TIME__THE_LOCK_TENDS_TO_THE_NAME__THE_LOAD_N_LN2_IS_THE_STRICT_THRESHOLD__GATE_UNMOVED",
      "all_verified": true
    },
    "kh_n1_cobertura_v413": {
      "verdict": "TGL_KH_N1_COBERTURA_V413__AXIOM_REPORT_COVERS_THE_WHOLE_TGL_AND_TGLEXT_CLOSURE_44676_CONSTANTS_33340_THEOREMS_NONE_OUTSIDE_THE_TRIO__ALL_NAMES_READ_BY_THE_V394_PARSER__21_NEW_MODULES__GATE_UNMOVED",
      "all_verified": true
    },
    "cunhagens_v413": {
      "verdict": "TGL_DEFINITIONS_OF_THE_THEORY_V413__ENTRIES_NOT_THEOREMS__EACH_WITH_THE_TERMS_THAT_TYPE_IT_AND_WHAT_IS_NOT_TYPED__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "registros_v414": {
    "pedras_v414": {
      "verdict": "TGL_STONES_V414__NINE_MODULES__VERBAL_IDENTITY__COVARIANT_WEDGES_FORMAL__THE_FALL_ON_THE_PLANE_WAVE_AS_EXAMPLE__DIRECTION_IS_DATUM__SIN2_PHASE_WEIGHT_BY_DEFINITION__IMPEDANCE_FORM__TORSION_ALONG_THE_WAVE_AS_DATUM__H3_NOT_DERIVED__GATE_UNMOVED",
      "all_verified": true
    },
    "custo_leitura_v414": {
      "verdict": "TGL_READING_COST_V414__THE_READER_COST_IS_PAID_AND_TYPED_ON_THE_THEORY_RULER__FIXED_POLYNOMIAL__ACTS_BY_THE_COST_LAW__CLOCK_LINEAR_IN_THE_NAMES__VERIFIER_BOUND_ON_THE_STANDARD_MACHINE__SAT_ON_THE_TAPE_MACHINE_WITHOUT_READER_OPEN__GATE_UNMOVED",
      "all_verified": true
    },
    "arquivo_unico_v414": {
      "verdict": "TGL_SINGLE_FILE_V414__FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED__PILLAR_COMPUTED_THIS_RUN__EXTERNAL_INPUTS_CHECKED_BEFORE__THE_SEAL_SHOWN_ONLY_AFTER_THE_SELFTEST_AND_BOTH_WITNESSES__GATE_UNMOVED",
      "all_verified": true
    },
    "kh_n1_cobertura_v414": {
      "verdict": "TGL_AXIOM_COVERAGE_V414__EVERY_DECLARATION_IN_THE_TRIO__NOTHING_OF_THE_BASE_LOST__GATE_UNMOVED",
      "all_verified": true
    }
  },
  "external_inputs_v414": {
    "before": {
      "rows": [
        {
          "rel": "cache/auditoria/AUDITORIA_28SET_REGISTRO.json",
          "sha256": "2f9c04ffd3227dc28b6f8fac5421bd6d239b2c374765e963ebdf759689c3dddc",

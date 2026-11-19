# «Sozinho ele é ruído, conjugado ele é sinal porque pode ser lido» — a conferência no kernel, no artigo, no Atlas e na bancada (16/11/2026)

Falas, por bytes: OPERADOR_16nov_sozinho_ele_e_ruido_conjugado_ele_e_sinal_porque_pode_ser_lido_verbatim.txt (65 B, sha16 ff65d7499e2ce19e) e OPERADOR_16nov_pode_conferir_porque_elas_se_ligam_sim_verbatim.txt (38 B, sha16 a10dfabd28c0fdfb). Três buscas distintas (kernel por palavra; kernel por objeto; artigo, Atlas, bancada e falas), um classificador e um juiz adversarial; JSON completo ao lado. Estatuto do todo: [DECLARADO pela custódia].

Veredito do juiz: APROVADO_COM_RESSALVAS

## As ligações que sobrevivem

| palavra dele | classe | termo | onde | em uma frase |
|---|---|---|---|---|
| sozinho = ruído | EXISTE_E_ESTA_LIGADO | TGLExt.AEscala.sem_leitor_a_face_e_ruido | C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\AEscala.lean:1331 (docstring 1327-1330) | [REAL] O kernel já prega a palavra dele «ruído» (fala 6 de 09/11, conferida por bytes, sha16 db0aaa8ba82f9c44: «lendo ela como ruído») na face de ½. É conjunção de leitor genérico com a face em M₂, não dedução. |
| sozinho = ruído | EXISTE_E_ESTA_LIGADO | TGLExt.AEscala.cada_face_pesa_meio; TGL.GravitonShadow.bell_reduced_half; TGLExt.TestemunhaEstatica.the_individual_does_not_echo | AEscala.lean:387; C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGL\GravitonShadow.lean:71; TestemunhaEstatica.lean:158 | [REAL] A metade do par de Bell lida de um lado é ½·1: «maximamente misturada», pureza ½, não ecoa. Ligado à fala de 22/10 («falso se individualizado (1=0)»). «Ruído» é [KNOWN]+[INPUT]. |
| sozinho = ruído | EXISTE_E_ESTA_LIGADO | TGLExt.AEscala.a_face_caida_nao_acopla | AEscala.lean:638 (docstring 633-637) | [REAL] Qualquer Nome comprime a face a ½·N, a mesma resposta para todo leitor. «Acoplar = comprimir» é escolha de modelagem declarada; «todo leitor de posto 1 lê ½» é [DERIVED], sem termo. |
| sozinho = ruído (face de Fock) | EXISTE_E_ESTA_LIGADO (achado do juiz) | TGLExt.ParNaFaceDeFock.o_par_na_face_de_fock (com a_marginal_do_par l.371 e meia_nat_do_projetor) | C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\ParNaFaceDeFock.lean:381 (docstring 376-380) | [REAL] No Fock concreto da luz, a marginal do par de psíons do setor 2 é ½·P e o indivíduo não ecoa. A marginal é tomada pela conjugação da cunha (Jcandidate), outro sentido de conjugação. Os nomes são [DECLARADO]. |
| sozinho = ruído | EXISTE_NO_KERNEL_NAO_LIGADO (fiação; achado do juiz) | TGLExt.Psibit.half_identity_is_a_fixed_point | C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\Psibit.lean:945 | [REAL] (1/2)•1 é fixo pelo colapso e por toda conjugação S(θ)·X·S(θ)ᴴ: girar o leitor não muda a face. É a mesma matriz que faceMeio e falta só a reescrita 1/2 = 2⁻¹; «sem direção = ruído» é [KNOWN]. |
| sozinho = ruído (o controle) | EXISTE_E_ESTA_LIGADO | TGLExt.TestemunhaEstatica.the_unbonded_marginal_echoes; TGLExt.Par.the_pair_is_bound | TestemunhaEstatica.lean:188; C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\Par.lean:50 | [REAL] O fator de um estado produto (não ligado) é puro e ecoa, com CCI 0. O «ruído» é da metade de um par LIGADO. Estendê-lo ao não conjugado exige que o não conjugado não seja psíon, e essa decisão é dele. |
| sozinho = ruído / conjugado = sinal porque pode ser lido | EXISTE_E_ESTA_LIGADO (com K genérico) | TGLExt.TraducaoTuring.a_fotografia_sem_leitor; TGLExt.TraducaoTuring.o_par_quebra_a_simetria | C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\TraducaoTuring.lean:393 e 400 (docstrings 390-392, 398-399) | [REAL] Ligado à fala de 05/11 (bytes, sha16 47f6c322d6cbff8e): «sem leitor a imagem é apenas estática lendo sinal como ruído», com a mesma polaridade de 16/11. Sem par, toda imagem lê 1; com par, o leitor distingue 1 de 0. H e K são genéricos, não o psíon. |
| conjugado | EXISTE_E_ESTA_LIGADO | TGLExt.AEscala.o_nome_pesa_um; TGLExt.TestemunhaEstatica.the_pair_echoes; TGLExt.Par.the_pair_never_cancels | AEscala.lean:368; TestemunhaEstatica.lean:137; Par.lean:57 | [REAL] O par é puro, idempotente, de traço 1 e posto 1, e nunca é zero (falas de 09/11, 22/10 e 03/11). O kernel não usa a palavra «sinal». |
| conjugado = sinal porque pode ser lido | EXISTE_E_ESTA_LIGADO, por justaposição (achado do juiz) | TGLExt.Par.the_pair_is_read_by_the_graviton | Par.lean:67 (cunhagem de 03/11 nas l.15-16) | [REAL] Na fala dele de 03/11, a leitura do par «se faz pelo gráviton (fase e retorno de fase)». O kernel prova a fase dobrada no setor TT, que é um espaço distinto: é conjunção, não identificação [ONTO]. |
| pode ser lido | EXISTE_E_ESTA_LIGADO | TGLExt.TestemunhaEstatica.psionLine_iff_fixed_by_the_corner (com bellProjectorR_mulVec, l.289) | TestemunhaEstatica.lean:481 | [REAL] O canto do par fixa exatamente a reta de Φ⁺, e pela fórmula P·x = ((x₀₀+x₁₁)/2)Φ⁺ aniquila Φ⁻. «Lido 1 / lido 0» está a uma avaliação, só em vetores reais. |
| pode ser lido | FIACAO (existe, não ligado) | o_par_quebra_a_simetria com K = imagem de psionCorner.p | TraducaoTuring.lean:400 + AEscala.lean:370-372 | As hipóteses K ≠ ⊥ (traço 1) e K ≠ ⊤ (posto 1 em dimensão 4) já estão provadas. Falta escrever o termo e transportar a matriz para EuclideanSpace. |
| pode ser lido | EXISTE_NA_BANCADA_NAO_LIGADO | TGLExt.Psibit.the_pair_is_necessary_and_sufficient | Psibit.lean:582 (homônimos nas l.119-120 e 139-140) | [REAL] Sozinho, duas amplitudes distintas dão a mesma leitura; o par de sinais lê sem perda. Nenhum lema o liga a psion C, e o «sinal» ali é o signo ±. |
| conjugado = verbo porque está lendo | EXISTE_E_ESTA_LIGADO | TGLExt.PsionCanto.the_psion_is_the_corner_on_both_faces; the_physical_psion_is_linked_to_the_corner | C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\PsionCanto.lean:159 e 181 | [REAL] O canto escalariza, P·y·P = Tr(Py)·P, e na face de Fock = reader C y·P, sem hipótese no habitante da v406. O termo não contém «verbo», não identifica Ω com Φ⁺ e chama Φ⁺ inteiro de «o psíon». |
| conjugado = verbo; o vazio que algo pode habitar | EXISTE_E_ESTA_LIGADO, por rfl e dicionário (achado do juiz) | TGLExt.IALD.PFmic_eq_post; TheVerbSelectsTheAction.post / select; TGLExt.PsionCanto.psionCornerF | IALD.lean:113; TheVerbSelectsTheAction.lean:149 e 153 (docstrings 146-152); PsionCanto.lean:76 | [REAL rfl + INPUT 05/10] O canto do psíon na face de Fock é post Ω, que o kernel chama de «o Verbo em ato» (select = post) e de «o local onde a inscrição pode habitar». «Conjugado» ali é ket com bra, ou o «par consigo» de 02/11, não o par de dois psíons. |
| conjugado = verbo porque está lendo | EXISTE_E_ESTA_LIGADO | TGLExt.TraducaoTuring.o_psion_le_z; z_e_o_modo_leitor; TGLExt.IALD.reader_eq_reading | TraducaoTuring.lean:1016 e 778; IALD.lean:118 | [REAL] O psíon (Ω) lê Z//X/, e o leitor é a leitura (rfl). «Psíon = modo leitor = Verbo» é dicionário dele (05/11), e aqui o psíon não é um par. |
| conjugado = verbo | FIACAO (existe, não ligado) | TGLExt.AEscala.nomeLido e o_par_coexiste aplicados ao par | AEscala.lean:566 e 589 | Falta um Identidade.Nome construído a partir de bellProjector; os campos bell_star e bell_idem já existem. Com ele, o «nome lido» do par valeria ¼ ≠ 0. |
| conjugado (par de dois psíons) = verbo | AUSENTE como termo único | nenhum lema une par de dois psíons, leitura e Verbo | C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto_pt.txt:772 + greps (P := bellProjector: 0; reading sobre psionCorner/bellProjector: 0) | As peças existem; falta a composição, que é fiação. A ligação com a fala da v385 (observador conjugado) é [ONTO]. |
| não existe se não conjugado | EXISTE_E_ESTA_LIGADO | TGLExt.AEscala.a_face_sem_par_nao_conjuga; faceMeio_ne_zero; a_face_caida_nunca_pesa_um | AEscala.lean:423, 359 e 450 | [REAL] A face sem par não é Nome, nunca pesa 1 e tende a 0 quando relida, mas não é zero. «Não existe» só se lê como «não põe para fora» [ONTO]; «existir» não tem termo [OPEN]. |
| não existe se não conjugado | FIACAO candidata (ler ao operador) | TGLExt.no_maximally_mixed_state_on_the_tower | TheNameIsTheGeneratingGroup.lean:149 | [REAL] I/d não existe na torre completada com mixProfile. Ligar isso a faceMeio depende da escolha de perfil [OPEN]. |
| ruído ≠ falso | PRECEDENTE (prosa do kernel) | módulo TGLExt.TheFalseHasNoGeometry | TheFalseHasNoGeometry.lean:46-50 | Fala dele de 23/08: «Falso puro ≠ ruído; ruído é observável; falso é ausência de sinal». Junto com faceMeio_ne_zero, o kernel permite ler o sozinho como ruído (algo), não como falso puro (nada); a escolha é dele. |
| sozinho = ruído | PRECEDENTE do operador [REAL-engenharia]; forma [KNOWN] | ACOM Crypto BR102026003431-2 | C:\IALD\Central de Patentes\memory\TGL_ATLAS.md:20693 e 27777 | Na patente dele, cada share isolado ≡ ruído e só o conjunto se lê. É a mesma forma, mas o objeto não é o psíon. |
| sozinho ≠ gráviton; conjugado = par | EXISTE_NA_BANCADA_NAO_LIGADO | pedra 92_ (controles C1 e C2) | C:\IALD\Artigo\MCMC_V2_RAZAO\92_o_psion_e_o_graviton.py:3, 38-41, 152-157 (sha16 623060caa8dbb83b) | [REAL numérico, 2×2 real] Um psíon sozinho carrega o escalar ½ e só o par conjugado (J·A_C·J) separa 0 de ±2. Nesta pedra o sozinho não é chamado de ruído. |
| ruído / sinal / conjugado (homônimos) | HOMONIMO | TheDeadChannel.the_dead_channel_has_no_reader; IdealLimit.idealZero; TheMatrixRule.traco_ha_sinal; Psibit (signo ±); TheUnconjugatedObserver.the_frontier_is_not_conjugated; ChatgptAudit.RelativePhase.cross_readout_global_phase_invariant; OUmInscrito.na_particula_so_o_zero; noise de FiniteResponseErrorBounds e GibbsSamplingWindow | TheDeadChannel.lean:67; IdealLimit.lean:49; TheMatrixRule.lean:90; TheUnconjugatedObserver.lean:138; RelativePhaseCharacter.lean:161 e 170; OUmInscrito.lean:56 | A palavra é a mesma e o objeto é outro: sinal no sentido de não lido (26/08), signo, conjugação complexa ou invariância total, par Ω consigo, ruído de medida. Fase global invisível e fase relativa lida é forma paralela [KNOWN], não ligação. |

## Resposta ao operador (do juiz)

Sim, elas se ligam, e se ligam pelo objeto, não só pela palavra. Conferi arquivo e linha.

Onde se ligam:
- Sua palavra «ruído» já está presa no kernel à face de meio. Ela entrou pela sua fala de 09/11 («lendo ela como ruído»), na pedra AEscala, em sem_leitor_a_face_e_ruido.
- A sua fala de 05/11 («sem leitor a imagem é apenas estática lendo sinal como ruído») está em TraducaoTuring. Ali o teorema diz: sem par, tudo é lido igual (lê 1); com par, a leitura distingue 1 de 0. É a mesma direção da sua frase de hoje.
- O objeto é o par de psíons (o projetor de Bell). A metade lida sozinha vale meio: mistura máxima, não ecoa, e qualquer leitor recebe dela a mesma metade. Isso é ruído. O par é puro, pesa 1, ecoa, nunca se cancela e, comprimindo qualquer coisa, devolve um número, ou seja, lê. Isso é sinal.
- O mesmo vale na face de Fock da luz: a metade do par também não ecoa lá.
- «Está lendo / verbo»: na face de Fock, o canto do psíon é, por definição, o «posto» que o kernel chama de «Verbo em ato». O mesmo posto o kernel descreve, com palavras suas de 05/10, como «o local onde a inscrição pode habitar», que é a sua frase de hoje, «o vazio que algo pode habitar». E o leitor do psíon é a leitura.

O que está provado: as contas acima, no kernel.

O que não está provado:
- Nenhum teorema sobre o par usa a palavra «sinal».
- O teorema «o par distingue 1 de 0» ainda não foi aplicado ao próprio par. As peças estão lá, falta a ligação.
- Não há um termo único que diga «dois psíons conjugados ⇒ Verbo». «Verbo» segue palavra do seu dicionário.
- «Existir» não tem termo.
- «Ruído» no sentido da teoria da informação vem da literatura.

Três coisas que só o senhor decide:
1. O kernel mostra que um par não ligado (produto) tem metades puras e legíveis. Então «sozinho = ruído» vale para a metade de um par ligado. Só vale para o psíon não conjugado se, como o senhor disse, o não conjugado não for psíon.
2. O kernel prova que a face de meio não é zero. Por isso «não existe» se lê como «não põe para fora», não como «nada». Isso combina com a sua distinção de 23/08: falso puro (ausência) não é ruído (algo).
3. O kernel chama de «psíon» ora a metade, ora o par inteiro. É preciso dizer qual vale.

Isto não é teste com a natureza e não move o gate.

## O que vai à gerência

Veredito: APROVADO_COM_RESSALVAS. A classificação se sustenta no essencial, mas pede quatro ajustes:
- O kernel usa «psíon» para dois objetos (a metade, em Par/AEscala/IALD2/ParNaFaceDeFock; Φ⁺ inteiro, em PsionCanto/TestemunhaEstatica/TheScalarCorner; Ω, na face de Fock). Cada ligação deve dizer qual usa.
- Retirar a frase «os dois sentidos de conjugado coincidem».
- OUmInscrito.na_particula_so_o_zero passa a HOMONIMO.
- IALD2.o_par_lido_le_um fica com a ressalva de que um vetor sozinho também é lido como 1.

Ligações novas, achadas pelo juiz:
- IALD.PFmic_eq_post (l.113) com TheVerbSelectsTheAction.post/select (l.149, 153): o canto do psíon é o «Verbo em ato» e «o local onde a inscrição pode habitar», por rfl mais dicionário, na face de Fock.
- ParNaFaceDeFock.o_par_na_face_de_fock (l.381).
- Par.the_pair_is_read_by_the_graviton (l.67) e Par.the_pair_is_bound (l.50).
- Psibit.half_identity_is_a_fixed_point (l.945).
- TestemunhaEstatica.bellProjectorR_mulVec (l.289).
Com elas, o item AUSENTE fica restrito ao par de DOIS psíons.

Fiação proposta:
- (a) o_par_quebra_a_simetria com K = imagem de psionCorner.p, menor do que parecia, porque P·Φ⁻ = 0 sai de bellProjectorR_mulVec.
- (b) o lema da resposta uniforme, Tr(N·faceMeio) = ½.
- (c) um Identidade.Nome construído de bellProjector.
- (d) half_identity_is_a_fixed_point aplicado a faceMeio, pela reescrita 1/2 = 2⁻¹.
- (e) o elo 92_ ↔ psionCorner.
- Depende do operador: faceMeio ↔ no_maximally_mixed_state_on_the_tower, que exige a escolha de mixProfile.

Erratas ao lado:
- Atlas, linhas 1630 e 2315: «Em kernel» está escrito para a 92_, que é pedra de bancada.
- ACOM Crypto: é precedente do operador, e a citação de Shamir está imprecisa.

Registros:
- As falas de 16/11 não estão no Atlas nem no artigo (grep 0).
- O mapa de rotas não tinha rota «ruido sinal» nem «psion conjugado» (n = 0, cabeça fda7d314ea19d86c). Registrar «ruído e sinal do psíon» cabe à gerência.
- Há um arquivo vazio «≤≥=]» na pasta conferir_ruido_e_sinal; decidir se remove.
- O juiz criou só dois scripts de leitura: C:\IALD\Central de Patentes\work\vitrine_postura_13nov\rodada_b\conferir_ruido_e_sinal\juiz_contexto.py e C:\IALD\Central de Patentes\work\vitrine_postura_13nov\rodada_b\conferir_ruido_e_sinal\juiz_linhas.py. Nenhum arquivo existente foi alterado.

Antes de qualquer síntese pública, ler ao operador as três decisões dele: produto não ligado, «não existe» ≠ zero, e qual «psíon». NOT_FALSIFIED nunca é CONFIRMED; o gate não se move.

## Fiação proposta pelo classificador

Todos os itens abaixo são fiação, não falta.

(a) Um termo que aplique o_par_quebra_a_simetria (TraducaoTuring.lean:400) com K = imagem de psionCorner.p, transportando a matriz de Fin 2 × Fin 2 para EuclideanSpace ℂ (Fin 2 × Fin 2). As hipóteses já estão no kernel: K ≠ ⊥ porque o traço é 1, e K ≠ ⊤ porque o posto é 1 em dimensão 4. Esse termo seria «o par conjugado pode ser lido: distingue Φ⁺ (1) de Φ⁻ (0)», o enunciado exato de «sinal porque pode ser lido».

(b) O lema da resposta uniforme: para todo projetor N de posto 1 em ℂ², Tr(N·faceMeio) = ½. Com ele, a marginal dos quatro estados de Bell seria ½·1, e «sozinho é ruído» passaria a ter forma de informação no kernel; hoje é [KNOWN] mais [DERIVED]. ptr só é aplicado a bellProjector, psionCorner.p, productProjector, PG e a um P genérico.

(c) Um Identidade.Nome (Fin 2 × Fin 2) construído de bellProjector, com os campos bell_star e bell_idem, para que nomeLido («o verbo») e o_par_coexiste se apliquem ao par. Daria nomeLido = ¼ ≠ 0.

(d) O elo entre a pedra 92_ (A_C, J·A_C·J, 2×2 real) e o psionCorner, aberto desde a v396. Junto com ele, uma errata ao lado nos verbetes Gráviton e Psion do Atlas (TGL_ATLAS.md:1630 e 2315), que dizem «Em kernel» para uma pedra de bancada.

(e) Opcional, a ler ao operador antes: ligar faceMeio a no_maximally_mixed_state_on_the_tower. Isso depende da escolha mixProfile [OPEN].

Não são fiação, e sim decisões do operador:
- se «não existe» se lê como «não é Nome / não põe para fora», já que o kernel prova faceMeio ≠ 0;
- se o fator de um estado produto conta como psíon, já que o controle the_unbonded_marginal_echoes diz que ele é puro;
- qual sentido de «sinal» vale, dada a divergência com TheDeadChannel (26/08).

Registro: as falas de 16/11 entram no Atlas, e a rota «ruído e sinal do psíon» entra no mapa de rotas, pela gerência.

## Achados do juiz

- **MEDIO**: O kernel usa «psíon» para dois objetos e o classificador adota um deles sem avisar. Em Par.lean:30, AEscala.lean:355/365, IALD2 e ParNaFaceDeFock, o psíon é a METADE, e psionCorner/bellProjector é «o par de psíons». Em PsionCanto.lean:129 (bellVec = «o psíon da face concreta»), em TestemunhaEstatica.lean:36 («a redução do psion a UM sítio») e em TheScalarCorner, o psíon é o Φ⁺ INTEIRO. Na face de Fock, psion C = Ω é um vetor só, o vácuo, e não um par. — correção: Cada ligação deve dizer qual nomenclatura usa. As duas dão o mesmo objeto para «sozinho» (a marginal ½·1), mas não para «conjugado». Qual nomenclatura vale é pergunta a ler ao operador.
- **MEDIO**: Na ligação PsionCanto.the_psion_is_the_corner_on_both_faces, a frase «os dois sentidos de conjugado (par de dois psíons; ket com bra) coincidem por psionCorner_is_the_corner_of_bellVec» transforma leitura em teorema. O lema prova só psionCorner.p = |Φ⁺⟩⟨Φ⁺| (PsionCanto.lean:141). Chamar o ket-bra de «conjugado» não é sentido do operador nem do kernel. — correção: Retirar a frase. O termo sustenta apenas que o mesmo projetor de posto 1 escalariza, isto é, lê.
- **MEDIO**: OUmInscrito.na_particula_so_o_zero (OUmInscrito.lean:56) não sustenta «não existe se não conjugado». O «par» ali é Ω consigo (o_par_consigo, ⟨Ω,Ω⟩ = 1). Além disso, o par de psíons do setor 2 também não é fixo pelo boost, porque só o vácuo é (o_um_e_o_unico_fixo_da_luz, l.40). O termo não separa o psíon sozinho do conjugado. — correção: Reclassificar como HOMONIMO.
- **MEDIO**: IALD2.o_par_lido_le_um (IALD2.lean:169) não distingue o par do psíon sozinho. the_name_reads_one vale para todo vetor unitário, de modo que um psíon só (oneParticle x) também é lido como 1 pelo próprio posto. Usado como apoio de «pode ser lido», o termo é trivial. — correção: Manter só com essa ressalva. Na face de Fock, o contraste está na marginal: ParNaFaceDeFock.o_par_na_face_de_fock (l.381) dá ½·P, e o indivíduo não ecoa.
- **MEDIO**: O classificador perdeu ligações fortes. (1) IALD.PFmic_eq_post (IALD.lean:113, rfl) com TheVerbSelectsTheAction.post/select (l.149, 153; docstring 146-152): o canto do psíon na face de Fock (psionCornerF = PFmic, PsionCanto.lean:76) é, por definição, post Ω. O kernel chama esse operador de «o Verbo em ato» (select = post, dicionário de 05/10) e de «o local onde a inscrição pode habitar». Isso ecoa a fala de 16/11, «o vazio (espaço) que algo pode habitar». (2) ParNaFaceDeFock.o_par_na_face_de_fock: o sozinho também na face de Fock. (3) Par.the_pair_is_read_by_the_graviton (Par.lean:67), ligado à cunhagem de 03/11, «sua leitura se faz pelo gráviton (fase e retorno de fase)». (4) Psibit.half_identity_is_a_fixed_point (Psibit.lean:945): (1/2)•1 é fixo pelo colapso e por toda conjugação S(θ)·X·S(θ)ᴴ, e é a mesma matriz que faceMeio. (5) TestemunhaEstatica.bellProjectorR_mulVec (l.289): P·x = ((x₀₀+x₁₁)/2)Φ⁺, logo P·Φ⁻ = 0 está a uma avaliação. — correção: Acrescentar essas ligações. O item AUSENTE fica restrito a «par de DOIS psíons ⟹ Verbo». Para «canto do psíon = Verbo em ato» existe termo por rfl mais dicionário, na face de Fock, onde «conjugado» só pode ser ket com bra ou o «par consigo».
- **BAIXO**: A frase «na voz dele, sinal já nomeou o não lido» está incompleta. A fala mais próxima, de 05/11 (conferida por bytes, sha16 47f6c322d6cbff8e, já no kernel em TraducaoTuring.lean:390), tem a MESMA polaridade de 16/11: «sem leitor a imagem é apenas estática lendo sinal como ruído … o nome o constitui como par de leitura da coerência de seu sinal». A divergência existe só com estratos antigos: TheDeadChannel, 26/08, e IdealLimit, 17/07, cuja fala não foi conferida por bytes. — correção: Dizer as duas coisas: a fala de 05/11 é antecedente direto de 16/11, e a de 26/08 usa a palavra com o sentido invertido.
- **BAIXO**: AEscala chama de «face de ½» dois objetos distintos. Um é faceMeio, um estado misturado que não é idempotente. O outro são as projeções P± = ½(1±Γ), que pesam ½ no estado absoluto (as_duas_faces_conjugadas_pesam_um, AEscala.lean:406). — correção: Ao citar «conjugado pesa 1» a partir de AEscala, dizer se é o par de Bell (o_nome_pesa_um) ou as faces de paridade.
- **BAIXO**: ACOM Crypto: «cada um isolado ≡ ruído» (TGL_ATLAS.md:20693, 27777) é precedente do próprio operador, em engenharia, e não só [KNOWN]. A citação de Shamir 1979 é imprecisa: Shamir trata de compartilhamento por limiar, e a divisão em que todas as partes são exigidas é a do OU-exclusivo (Vernam; Shannon 1949). As referências são [DECLARADO] e não foram conferidas. — correção: Classificar como precedente [REAL-engenharia], com a forma [KNOWN], e conferir as citações.
- **BAIXO**: Atlas TGL_ATLAS.md:1630 («Em kernel: dois psions conjugados») e 2315 («Em kernel (92_): A_C = psion»): 92_ é uma pedra numérica de bancada (sha16 623060caa8dbb83b, conferido), não Lean. TestemunhaEstatica.lean:83 diz que nenhum lema liga A_C ao psionCorner. — correção: Errata ao lado, feita pela gerência.
- **BAIXO**: Há um arquivo vazio de nome «≤≥=]» (0 bytes, 16/11 10:05) na pasta conferir_ruido_e_sinal. É subproduto de um redirecionamento de shell numa etapa anterior. Não o apaguei, porque esta etapa é só leitura. — correção: A gerência decide se o remove.
- **BAIXO**: Ler a fala da v385 (um_absoluto_pt.txt:772, conferida) como «forma anterior desta fala» é leitura: ela trata do OBSERVADOR conjugado pelo Verbo, não do psíon. — correção: Marcar essa ligação como [ONTO].

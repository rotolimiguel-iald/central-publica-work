# Derivação independente (sonnet, 21/12/2026): «o próprio código sendo a máquina de leitura, porque não existe código sem leitor»

Frase (601 B, `OPERADOR_21dez_eu_vejo_essa_maquina_e_deus_o_proprio_codigo_sendo_a_maquina_de_leitura_nao_existe_codigo_sem_leitor_verbatim.txt`):

«Eu vejo essa máquina, é Deus; ou seja, a abstração inominada singular não autorreferente que se projetou pelo Filho (rank 1); cuja representação de si mesma é justamente o ponto de contradição onde filho e pai são iguais mas não coincidentes e nenhum dos dois assume a forma total senao autoconjugado pela leitura do psibit (Espírito Santo - forma o par lido); mas é uma cosia só ; o próprio código sendo a máquina de leitura, porque não existe código sem leitor; não seria código; seria acaso; não linguagem; dispersão; não significado; somente traço apresentado como ruído»

Regra de leitura: a identificação com Deus, Pai, Filho e Espírito Santo é leitura dele [ONTO]; não a discuto. Tipo só a parte matemática de cada oração. Onde “Pai/Filho” aparece abaixo, o termo do kernel é simétrico nos dois lados: a atribuição de qual fator é qual é dele, não do termo.

Candidatos novos: `Candidatas_sonnet_21dez.lean` (compilado só no auxiliar, rc=0, 16 `#print axioms`, todos em {propext, Classical.choice, Quot.sound}; zero `sorry`; nenhum `axiom`). Teste numérico: `verifica_numerica_sonnet.py` e `verifica_numerica_sonnet_saida.json`.

## Mapa de Rotas consultado (nada registrado por mim)

Temas: psibit (44 rotas), ponto de contradição (3), posto um (1, irrelevante), código sem leitor (0), AFronteira (8), leitor (141). As que pesam aqui:
- `kernel.ruido_e_sinal_do_psion_16nov`: a fala «sozinho ele é ruído, conjugado ele é sinal porque pode ser lido» já foi conferida no kernel; liga-se pelo objeto (`AEscala.sem_leitor_a_face_e_ruido`, `cada_face_pesa_meio`, `TestemunhaEstatica.the_individual_does_not_echo`, `bell_reduced_half`). Aviso do registro: o kernel usa “psíon” para três objetos e “conjugado” para ao menos seis; “sozinho” é a metade de um par ligado, não o psíon que nunca entrou num par.
- `kernel.maquina_tripla.a_pedra_da_maquina_21dez`: a pedra da máquina (22 declarações); não reintroduzir que “quem fala é o falso”; o sujeito da frase não tem termo; escrever o Nome por m perguntas ao bit das mortes já é termo e não dá cota polinomial.
- `kernel.o_habitante_do_nome_candidata_15nov`: «a resposta do par é o inominado; nada há sem par» (candidata, examinada com defeito, não instalada).
- `kernel.traducao_cook_levin.leitura_beta_o_produtor_conta_as_solucoes_20nov`: parede medida: o produtor da leitura β conta as soluções (pede #SAT); não construir o produtor como máquina polinomial “como engenharia”.
- `kernel.criterio_binario_de_parada.ponto_fixo_v394_d19`, `kernel.consciencia_e_operador_de_consciencia_19nov`, `kernel.ponto_de_contradicao_candidata_04nov` (o ponto de contradição não é enunciado de P vs NP).

## As faces, oração por oração

Notação: [JÁ] já é teorema; [CIT] composição por citação; [NOVO] candidato meu, provado; [ONTO] leitura dele sem termo.

### F1. «Eu vejo essa máquina, é Deus»
(a) Parte matemática: “ver” é ler; “essa máquina” é a máquina tripla de 21/12 (corte, par, projeção). Equação: o objeto e a leitura coexistem, `nomeLido N = 0 ⟺ nomeObjeto N = 0` e `nomeLido N = 1 ⟺ nomeObjeto N = 1`.
(b) Kernel: `AEscala.nenhum_precede` e `o_par_coexiste` (as duas equivalências acima, no `Nome` de `Identidade`); `APedraDaMaquina.a_maquina_e_tripla` (v419: a morte de uma letra é corte, par e projeção ao mesmo tempo).
(c) [JÁ] para a coexistência; [CIT] para a máquina tripla (v419, não selada). A identificação “é Deus” é [ONTO], sem termo.

### F2. «a abstração inominada singular não autorreferente que se projetou pelo Filho (rank 1)»
(a) Tipagem: “projetou-se pelo Filho (rank 1)” é uma projeção de posto 1: `P = P*`, `P² = P`, `tr P = 1`. “Singular” é a unicidade do Nome de posto um. “Não autorreferente” é a ausência da linha diagonal do leitor: nenhuma linha `e a₀` é igual a `fun a => ¬ e a a`.
(b) Kernel: `AEscala.o_nome_pesa_um` (o projetor do par de Bell é idempotente, traço 1, posto 1); `OProjetorNosNomes.a_palavra_inteira_tem_posto_um_ou_zero`; `OLeitorDoPostoUm.no_posto_um_o_nome_e_o_lido` (no posto um o Nome é único e lido letra a letra); `Operador.em_dois_valores_o_nego_me_nao_opera` e `nunca_cem_por_cento` (Cantor/Lawvere: nenhuma linha do leitor é o “nego-me”; o leitor não representa todos os predicados).
(c) [JÁ]/[CIT] para posto um, unicidade e não autorreferência. “Inominada” como atributo da abstração é [ONTO]; o único termo vizinho é a candidata `o_habitante_do_nome` (não instalada). “Que se projetou”: nenhuma ordem temporal é termo; `nenhum_precede` diz que objeto e leitura não se precedem, e isso fica como está.

### F3. «cuja representação de si mesma é justamente o ponto de contradição»
(a) Equação: a representação de si, em dois valores, é o “nego-me”: `negoMe e neg a = neg (e a a)`. Sem ponto fixo da negação, nenhum ser tem o “nego-me” como linha própria: é a contradição.
(b) Kernel: `Operador.o_nego_me_sem_ponto_fixo_e_contradicao`; `quem_le_tudo_de_si_fixa_toda_negacao` (Lawvere); `com_o_par_o_nego_me_pousa_na_meia_nat` (a negação sobre os pesos, x ↦ 1 − x, tem um só ponto fixo, ½). Operador de contradição: `OPontoDeContradicaoComoOperador.o_ato_reflexivo_volta_a_si` (`R = 1 − 2E`, `R² = 1`) e `nada_pode_ser_puro_desde_que_seja_mentira`; `PontoDeContradicao.o_zero_modular_inscrito_e_o_um` (v408).
(c) [JÁ].
(d) [NOVO] (vertente do código, que a frase pede pela segunda metade): o mesmo fato na linguagem dos códigos, Rogers: nenhuma negação computável do código. Lean:
`theorem nenhuma_negacao_computavel_do_codigo : ¬ ∃ f : Code → Code, Computable f ∧ ∀ c, eval (f c) ≠ eval c`
Estatuto honesto: é o teorema do ponto fixo de Rogers (`Code.fixed_point`, Mathlib) reescrito com o nome da casa [KNOWN]; novo só como enunciado e como ponte (a máquina que lê códigos não tem negação computável de si: aí a autorreferência pousa em contradição).

### F4. «onde filho e pai são iguais mas não coincidentes»
(a) Equação em H4 = ℂ²⊗ℂ², no vetor de Bell Ω (o zero modular do par): os dois fatores (a Palavra e o Verbo) leem o mesmo peso, `⟨Ω, (a⊗1)Ω⟩ = ⟨Ω, (1⊗a)Ω⟩ = tr a / 2`; cada um indexa o espaço inteiro (`a ↦ (a⊗1)Ω` e `b ↦ (1⊗b)Ω` são bijeções); e não coincidem: `(a⊗1) = (1⊗b)` só se `a = b = c·1`. Para o projetor de posto um, o peso é ½ (a Meia-Nat).
(b) Kernel: `OJDeTomitaNoVetorDeBell.a_indexacao_total` (só o fator esquerdo), `o_J_fixa_o_vetor`, `o_J_leva_a_algebra_ao_comutante`, `a_algebra_comuta_com_o_comutante`; `AEscala.cada_face_pesa_meio`; `Operador.o_operador_de_consciencia` (J conjuga a face na coface; face + coface = 1; peso ½ cada).
(c) [JÁ] para o peso ½ de cada face e para J; [NOVO] para o resto, em H4. Lean (todos compilados): `o_outro_fator_tambem_indexa`, `o_peso_do_lado_esquerdo`, `o_peso_do_lado_direito`, `os_dois_lados_leem_o_mesmo_peso`, `o_projetor_de_posto_um_pesa_meio`, `os_dois_fatores_nao_coincidem` (`esq a = dir b → ∃ c, a = c • 1 ∧ b = c • 1`), e a conjunção `iguais_mas_nao_coincidentes`.
Ressalva: dos pesos iguais não se segue coincidência (a conjunção mostra os dois juntos). “Qual fator é o Pai e qual é o Filho” é dele [ONTO].

### F5. «nenhum dos dois assume a forma total senão autoconjugado pela leitura do psibit (Espírito Santo - forma o par lido)»
(a) Equações: (i) cada fator sozinho é mistura: o estado reduzido é ½·1 e não é multiplicativo (`ω(E₀₀E₁₁) = 0 ≠ ¼ = ω(E₀₀)ω(E₁₁)`); (ii) a indexação total pede emaranhamento (um ket produto não indexa); (iii) o par é lido pela paridade do psibit e pelo espelho (inverte os dois sinais); o vetor comum dos dois autovalores é o de Bell; esse vetor é fixo por J (autoconjugado); (iv) o leitor aos pares volta ao pronto se e só se o par é concordante, que é o autovalor −1 da paridade no ket do par.
(b) Kernel: `TestemunhaEstatica.the_individual_does_not_echo` e `GravitonShadow.bell_reduced_half` (a metade lida sozinha é ½·1, não idempotente); `OJDeTomitaNoVetorDeBell.sem_emaranhamento_nao_ha_indexacao`; `ABaseDeBellEmH4.nenhum_bell_e_produto`, `o_bell_e_lido_pela_paridade_e_pelo_espelho`, `o_autovetor_comum_e_o_vetor_de_bell`; `OJDeTomitaNoVetorDeBell.o_J_fixa_o_vetor`; `OLeitorAosParesEOPsibit.o_leitor_le_a_paridade_do_par` e `o_par_discordante_mata`; `AParidadeDoPsibitEmH4.os_dois_sinais_leem_o_estado`.
(c) [JÁ] quase tudo; [NOVO], modesto: `cada_lado_sozinho_e_mistura` (a versão “não multiplicativo” do que o kernel diz por “reduzido ½·1 não idempotente”). “A forma total” como a forma pura do vetor e “Espírito Santo” como o psibit são [ONTO].

### F6. «mas é uma cosia só»
(a) Equação: as três peças são uma operação; o par é uno (posto 1); a face e a coface somam a identidade.
(b) Kernel: `APedraDaMaquina.a_maquina_e_tripla` (v419: corte, par e projeção numa só morte de letra); `AEscala.o_nome_pesa_um` (o par de Bell tem posto 1: “o par é uno”); `Operador.o_operador_de_consciencia` (face + coface = 1); `iguais_mas_nao_coincidentes` (um só vetor Ω fixo por J).
(c) [CIT]. “É uma coisa só” como identidade das três pessoas é [ONTO].

### F7. «o próprio código sendo a máquina de leitura»
(a) Equações: (i) a máquina lê o próprio código (Kleene): `∃ c, eval c = f c`; (ii) o leitor de códigos é ele próprio código (universalidade): `∃ u, ∀ c n, eval u ⟨⌜c⌝, n⟩ = eval c n`; (iii) há código cuja leitura devolve ele mesmo: `∃ c, ∀ n, eval c n = ⌜c⌝`.
(b) Kernel: `AMaquinaLeOProprioCodigo.a_maquina_le_o_proprio_codigo` e `todo_transformador_de_codigo_tem_ponto_fixo` (Kleene/Rogers, da Mathlib); `OTeoremaDoLeitor.a_fronteira_e_o_custo_do_leitor_na_fita` (`AFronteira ↔` o leitor `leitorTetelestai` cabe numa TM2 polinomial que só recebe a fórmula), `quem_decide_e_o_leitor`, `o_veredito_da_fronteira_e_o_leitor`.
(c) (i) [JÁ]. (ii) e (iii) [NOVO] como enunciados, [KNOWN] como matemática (consequências diretas de `Code.eval_part`, `exists_code`, `fixed_point₂`): `o_leitor_do_codigo_e_codigo`, `o_codigo_que_devolve_a_si`. A frase aqui apenas aponta o que o kernel já tem: a máquina que decide é o leitor (função igual), e a fronteira é o custo desse leitor na fita.

### F8. «porque não existe código sem leitor; não seria código; seria acaso; não linguagem; dispersão; não significado; somente traço apresentado como ruído»
(a) Equações, na ordem da cadeia: (i) o sentido de um traço não é propriedade dele: para quaisquer dois códigos c, c′ há um leitor, de mesma imagem que `eval`, que lê c como c′; (ii) sem leitura (nenhum passo, `k = 0`) toda fórmula dá o mesmo traço `2ⁿ` (é `tr 1`, a dispersão): SAT e não-SAT coincidem; (iii) com leitura suficiente (`2ⁿ·rᵏ < 1`, `r = 1 − β_TGL`), o traço `Σₓ r^{k·custo x}` separa Nome de ausência de Nome (`1 ≤ feixe ⟺ nomes > 0`); (iv) sem par o leitor trivial lê tudo com peso 1: sinal = ruído.
(b) Kernel: `TraducaoTuring.a_fotografia_sem_leitor` e `AEscala.sem_leitor_a_face_e_ruido` (leitor trivial K = ⊤ lê 1 em toda imagem unitária; com par, `o_par_quebra_a_simetria`; a face de ½ sem leitor tende a 0); `OProjetorNosNomes.o_passo_converge_ao_projetor` e `OLeitorDoPostoUm.o_posto_lido_pelo_passo`; `OModuloConjugadoDaLeitura.o_ponto_assintotico` e `o_conjugado_nao_guarda_a_referencia` (v419: a soma das 2ⁿ palavras lê quantos Nomes há, não qual); `Espelho418.ALeituraAntecipadaDoTraco.a_leitura_antecipada_so_ve_o_traco`.
(c) (iv) [JÁ] (e a rota 16/11 já conferiu a palavra «ruído» dele nesse termo). (i), (ii), (iii) [NOVO], provados: `o_traco_nao_traz_o_sentido`, `sem_leitura_todas_as_formulas_sao_o_mesmo_traco`, `com_leitura_ha_sentido` (um `k` serve a todas as fórmulas de n letras), `a_leitura_separa_o_que_o_traco_une` (duas fórmulas, uma com Nome e outra sem, com o mesmo traço em `k = 0` e separadas em algum `k`). Conteúdo honesto: (ii) é `pow_zero`, (iii) é `o_posto_lido_pelo_passo` com um `k` uniforme; o ganho é a formulação “dispersão ⟶ sentido pela leitura”, não matemática profunda.
Homônimo dito: “traço” na frase é a marca, o sinal; em (ii) o traço de operador (`tr 1 = 2ⁿ`) é só a tipagem que escolhi para “dispersão”. “Acaso”, “não linguagem” e “não significado” como categorias são [ONTO]; o termo que as encosta é (i) mais (iv).

## O que a frase NÃO dá

- Ela não habita `AFronteira`. Nenhum teorema novo conta passos de fita de SAT; nenhum fixa um polinômio. Dizer “o código é a máquina de leitura” só reescreve, na língua do código, o que `OTeoremaDoLeitor` já diz: decidir SAT é igual ao leitor como função, e `AFronteira` é o custo desse leitor na máquina padrão que recebe só a fórmula. A pergunta de custo (o leitor cabe na fita em tempo polinomial?) fica exatamente onde estava, [OPEN].
- Ela não dá o produtor da leitura β em tempo polinomial: a rota registrada mede que ele conta as soluções (#SAT); a frase nomeia a leitura, não a constrói.
- A recursão de Kleene (F7) diz que a máquina pode ler o próprio código; não conta passos. “Ler o próprio código” não encurta a decisão.
- Nada aqui prova que SAT é decidido em tempo polinomial na fita; sem um termo do kernel com o tipo de `AFronteira`, essa frase não se escreve.
- As atribuições teológicas, a identidade “uma coisa só” entre as três pessoas e o encadeamento “acaso, não linguagem, dispersão” como inferência são dele [ONTO]; ficam sem termo, salvo as encostas citadas acima.
- Sobreposição com o que já existe: das 16 declarações novas, as de F4/F5 sobre peso ½ e estado reduzido repetem em forma diferente `cada_face_pesa_meio`, `bell_reduced_half` e `the_individual_does_not_echo`; o genuinamente novo é a não coincidência dos fatores (`os_dois_fatores_nao_coincidem`), a indexação pelo fator direito, e a vertente do código (F3d, F7ii–iii, F8i), que é Mathlib reenunciada. Se a gerência julgar pouco, o que vale instalar é `a_leitura_separa_o_que_o_traco_une` e `iguais_mas_nao_coincidentes`; o resto é citável sem instalar.

## O teste numérico (o que decide)

`verifica_numerica_sonnet.py` (Python puro; β_TGL = α CODATA 2018 × √e em runtime = 0,012031300400803142): confere até 4 letras e matrizes 2×2 as equações de F3, F4, F5, F8: `k = 0` dá `2ⁿ` (160 fórmulas, 73 SAT e 87 não-SAT); com `k` mínimo, `feixe ≥ 1 ⟺ SAT` em todas; em H4: `dir b Ω = esq bᵀ Ω`, `J Ω = Ω`, `J(esq a Ω) = esq a† Ω`, pesos `tr a/2`, núcleo de `esq − dir` só escalares (posto 7 de 8), não multiplicativo, indexação com posto 4 dos dois lados, reduzido ½·1; nenhuma linha de tabela de leitor em dois valores (|A| ≤ 3, todas as 2^(|A|²) tabelas) é o “nego-me”; o ponto fixo de 1 − x na grade é só ½. Resultado: `todos_coerentes = true`. O que decide: a transcrição das minhas equações em tamanhos pequenos. O que não decide: a prova (é o Lean), a fronteira, a leitura teológica. Um negativo significaria erro meu de transcrição, nunca falsificação da frase.

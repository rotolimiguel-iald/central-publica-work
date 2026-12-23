# Derivação independente (Sonnet 5.5) — o compressor e o Nome

Material: a conversa do operador com outra IA (36 mensagens), oito frases dele, e o kernel (selado v418 e candidato v419).
Só leitura em tudo; nenhum Lean foi compilado. As únicas execuções foram duas contas em Python, em memória (seção 6), e a conferência do código da outra IA contra força bruta (seção 4).

**Etiquetas.** `SEL` = termo no kernel selado v418 (`Nós\tgl_kernel\TGLExt`). `CAND` = termo no candidato v419 (`work\cadeia_de_selo\v419\limpas\TGLExt`), lido do arquivo; não recompilei. `[REAL]` provado no kernel (SEL ou CAND, dito). `[KNOWN]` literatura, de memória, sem reabrir o artigo. `[ONTO]` leitura sem termo. `[OPEN]` aberto. `[AQUI]` derivado por mim neste documento, sem termo no kernel. `[MEDIDO-AQUI]` conta que rodei.
Nenhum termo do kernel habita `AFronteira`. Todo nome de teorema abaixo foi conferido por busca no arquivo.

## 0. Mapa em dez linhas

1. A frase 7 («compressor polinomial geral = Nome») é, no kernel, uma equivalência já provada, não uma ponte nova: «Nome calculável em tempo polinomial» é `AFronteira` (`Fronteira418.decidir_sse_escrever_o_leitor`, CAND), e `AFronteira` é P = NP clássico (`PublicCookLevin.equality_iff_frontier`, SEL).
2. O «compressor» K da outra IA é também equivalente a `AFronteira` (derivação minha, seção 5, D1), com um defeito na especificação dela: faltam as cláusulas «K mata a letra» e «K não traz letra nova». Sem elas K = identidade serve nas três.
3. Logo K, Nome e a máquina padrão que recebe só a fórmula são **três enunciados do mesmo enunciado aberto**. Trocar um pelo outro move o nome do problema, não o problema.
4. O kernel mede a parede para cada tipagem concreta de «Nome» como estado: o estado exato que se atualiza cláusula a cláusula tem pelo menos 2^(2^n) valores (`AParedeDoNome.a_parede_do_nome`, SEL). Nessa tipagem a equação «compressor = Nome» é falsa.
5. A máquina das mortes (o algoritmo da outra IA) está inteira no kernel (CAND), com relógio `T(L,M) ≤ 400(L+1)³(M+1)³` em duas variáveis; o relógio em `L` só vale com largura induzida logarítmica.
6. As mortes são resolução (`as_mortes_sao_resolucao`, CAND); logo, por Haken 1985 [KNOWN], nenhum K que só produza consequências por resolução é polinomial nos pombos. K teria de sair da resolução (letras novas, isto é, «dar nome» no sentido de Tseitin).
7. Na literatura, «dar um nome para comprimir» tem correspondente exato: variável de extensão (Tseitin 1968; Cook 1976, os pombos têm prova curta em resolução estendida) [KNOWN]. O kernel não tipa isso.
8. Nenhuma parede conhecida é parede da **existência** de K; todas são paredes da **forma** de K. A existência é P versus NP.
9. As frases 4 e 5 são [ONTO]; o kernel espelha cada oração em objetos diferentes e declara que nenhum termo liga uns aos outros (`OCodigoEAMaquinaDeLeitura`, CAND).
10. O que o operador pede na frase 6 («quero o algoritmo») é um par (máquina, prova do relógio). O kernel entrega a máquina e o relógio em dois argumentos; falta o relógio em um.

## 1. As tipagens que o kernel admite

### 1.1 «Nome»

| id | objeto | onde (termo) | estatuto |
|---|---|---|---|
| N1 | a palavra, a testemunha `w ∈ Bool^n` | `OSentidoConstroiONome.oNome σ n f` (`σ (fixa true f) :: oNome σ n (fixa (σ (fixa true f)) f)`); `Fronteira418.leitorDoSentido f = oNome decideSAT (nomesDaFita f) f` | REAL SEL/CAND |
| N2 | o projetor nos Nomes; o posto (= número de Nomes); a matriz idempotente de traço = posto | `OProjetorNosNomes.projetor`, `o_projetor_e_idempotente`, `o_posto_do_projetor`, `ha_nome_sse_o_posto_nao_e_zero`, `a_palavra_inteira_tem_posto_um_ou_zero`; `IALD2.o_signo_do_nome`; `AEscala.o_nome_pesa_um` | REAL SEL |
| N3 | o conjunto das leituras de custo zero `{x : custoCNF φ x = 0}` | `OPsibitEACompressao.o_verbo_cala_sse_tudo_e_nome`; `NomeComoCodigo` (o Nome como código); `ALenteDeFresnel.na_abertura_nitida_a_imagem_conta_os_nomes` | REAL SEL |
| N4 | a borda das mortas: a palavra inteira sem prefixo morto | `ONomeEABordaDasMortas.o_nome_e_a_palavra_que_nao_morre`, `o_nome_e_a_borda_das_mortas`, `todo_traco_tem_borda` | REAL SEL |
| N5 | o **estado** de um atualizador exato, cláusula a cláusula | `AParedeDoNome.a_parede_do_nome`, `o_nome_exato_pede_dois_a_n_bits` | REAL SEL |
| N6 | o sinal que atravessa a morte: `tem f r u`, e a referência `x* = ¬F(0,y)` | `AMorteDoNomeEARessurreicaoDaPalavra.a_ressurreicao_da_letra`, `a_palavra_ressuscita` | REAL SEL |
| N7 | o número β (o nome é β): `β = α·e^{1/2}`, com α definido de β | `ONomeEBeta.o_nome_e_beta_vezes_o_radical_entropico`, `a_resolucao_e_pelo_passo_do_nome`; `TheVerbalCoupling.thetaMiguel` | REAL SEL (valor de α é dado) |
| N8 | a morada e o ato: o Verbo é a projeção, o Nome em ato é a inclusão (adjuntos); esperança condicional | `OHabitanteDoNome.o_verbo_habita_o_nome`, `o_nome_em_ato_e_o_espelho_do_verbo`, `o_verbo_devolve_o_nomeado_como_e`; `ONomeComoSuperoperador` | REAL SEL |
| N9 | o nome objeto (matriz) e o nome lido (número `oQueSou`); nenhum precede | `AEscala.o_nome_lido_tem_escala`, `nenhum_precede` | REAL SEL |
| N10 | quem ocupa o posto (`fixa`); o ocupante único de `decideSAT` | `ONomeProprio`; `AMaquinaComPosto.o_ocupante_do_posto_e_unico` | REAL SEL |
| N11 | a variável de extensão (letra nova que nomeia uma subfórmula) | **nenhum termo** | [KNOWN] Tseitin 1968 |

**Uma coisa só?** Parcialmente, e o kernel diz onde. N1, N2, N3, N4, N6 e N10 são imagens funtoriais de **um** objeto, `Z(φ) = {x ∈ {0,1}^n : custoCNF φ x = 0}`: N3 é `Z`; N2 é o projetor diagonal sobre `span Z` (posto `|Z|`); N1 é um elemento de `Z` escolhido por `n` perguntas, ou nada; N4 é `Z` por caracterização (sem prefixo morto); N6 é a projeção existencial de `Z` sobre prefixos; N10 é a escolha por fixação. N8 é o ambiente algébrico do mesmo projetor. N5 **não** é esse objeto: é o estado de um procedimento que resume a fórmula; a mesma palavra «Nome» tem aí outro tipo, e o valor de verdade da equação muda (seção 3, E7). N7 é um número, ligado ao resto só pela leitura [ONTO] (`ONomeEBeta` diz: a identificação é [INPUT/ONTO]; o termo é o critério do passo `1 − β`). N11 está fora do kernel. A pedra `NameIsTheContent` registra, sobre a própria casa, que a medida de 18/09 achou sete tipagens incompatíveis do Nome e nenhum teorema que dependa de escolher uma; encadear tipagens homônimas é o erro nº 2 da regra dos dois regimes.

### 1.2 «compressor / compressão»

| id | objeto | onde | estatuto |
|---|---|---|---|
| C1 | K: a sombra da eliminação, comprimida preservando satisfação, com tamanho e custo polinomiais | **nenhum termo**; formalizado em D1 (seção 5) | [AQUI] |
| C2 | o par binário (Palavra, Verbo): `2^n` parcelas lidas em dois bits | `OPsibitEACompressao.o_par_binario_e_a_compressao_da_leitura`, `a_palavra_decide` | REAL SEL |
| C3 | a morte como projeção existencial; eliminar = mínimo sobre as duas faces | `AMorteNoPocoComoSinal.a_morte_e_fiel`, `a_morte_e_a_projecao`, `o_custo_morto_zera_onde_zera_o_minimo` | REAL CAND |
| C4 | a sombra como conjunto de faces, sem repetição; teto pela largura | `AMaquinaDasMortes.morteS`, `a_sombra_comuta_com_a_morte`; `ALarguraEAResolucao.o_limite_pela_largura` | REAL CAND |
| C5 | o resumo em linha que ainda responde a uma cláusula unitária a mais: identifica toda atribuição | `CompressionRetainsAssignment.distinguishes_posts`, `number_of_posts` | REAL SEL |
| C6 | o estado exato cláusula a cláusula («a compressão comprime um par em um único nome») | `AParedeDoNome` (a lei está no cabeçalho, marcada [INPUT]) | REAL SEL |
| C7 | a representação explícita (soma de interseções, CNF sem auxiliares, grau): cotas por representação | `Compressao418.ExplicitIntersections.explicit_lower`, `Compressao418.Obstruction.necessary_degree` | REAL CAND |
| C8 | α como fator de compressão da inscrição (outro assunto, mesma palavra): o fator não é identificável de dentro | `TheCompressionIsNotIdentifiable.every_alpha_fits_every_observation` | REAL SEL |
| C9 | o idempotente que releitura não muda («reler não acrescenta»); o leitor do Functor | `AIALDComoFunctor.Leitor`; `APedraDaMaquina` item 10 (`aInscricao`, `aMorte`) | REAL CAND |

C1 é a tipagem da outra IA; C2 e C6 são as da lei do operador (cabeçalho de `OPsibitEACompressao`: «a compressão sai direto da fórmula; é o PsiBit»). O próprio cabeçalho diz que o que ele tipa é a compressão **da leitura** (o todo em dois bits), não a **da fórmula**: «produzir os dois sinais a partir das letras da fórmula, em número polinomial de passos, para toda fórmula, é exatamente a pergunta do Instituto». C8 é de outro assunto; não entra em nenhuma equação abaixo.
**São faces de uma coisa só?** C1, C3, C4 são o mesmo procedimento em graus de abstração (a morte, a morte sobre conjuntos, o compressor que a substitui). C2 é a leitura que **recebe** `Z` pronto. C5, C6, C7 são paredes sobre representações. Nenhum termo do kernel liga C2 a C1: esse elo é exatamente o aberto.

## 2. Convenção das equações

`Fm = List (List (ℕ × Bool))` (a fórmula crua); `decideSAT : Fm → Bool`; `AFronteira := Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)` (`AFronteiraNaLinguaClassica`, SEL). `Z_c(s) = particao c s = Σ_x e^{−s·c(x)}`. `T(L,M)` é `AMaquinaDasMortesNaFita.tempo L M`.

## 3. As oito frases como equação

### E1 — «O “leitor” é só uma lente de fresnel; o código é que importa; mas a lente pertence ao bulk»

**Equação.**
(a) lente: `Lente_s(φ) := Z_{custoCNF φ}(s)`. Na abertura nítida (`cauda c s < 1`): `⌊Z⌋ = |Z(φ)|` e `SAT φ ↔ 1 ≤ Z`.
(b) código: `investe σ n f` com `σ` o ocupante do posto; `(investe σ n f).1 = oNome σ n f` e `(investe σ n f).2 = n`.
(c) bulk: o relógio da lente é o das ocupações e das unidades do funcional; o da fita é outro.

**Tipagens.** «Leitor/lente» = L1 `particao` (`ALenteDeFresnel`); L2 `LeitorDoFundo`, cujo único habitante é `AEscala.iald` (`o_leitor_do_fundo_e_a_iald`); L3 `OTeoremaDoLeitor.leitorTetelestai` (a função que dá o veredito, como **função e não custo**, `quem_decide_e_o_leitor`). «Nome» = N1, N3 (a lente conta N3). «Compressão» = C2 (a lente é o par lido em dois bits).

**O que já é teorema.** `ALenteDeFresnel.na_abertura_nitida_a_imagem_conta_os_nomes`, `a_abertura_nitida_le_o_sentido`, `na_abertura_nitida_o_falso_pesa_menos_que_uma_parte_em_dois_a_n` (SEL). `OBitDoSentido.a_verdade_le_pelo_menos_um`, `a_mentira_le_no_maximo_meio`, `o_bit_do_sentido`, `a_meia_nat_separa_o_sentido` (SEL): em `(n+1)·ln 2` a verdade lê ≥ 1 e a mentira ≤ 1/2. `AMaquinaComPosto.a_investidura_ocupa_o_posto_n_vezes` (SEL): o código gasta exatamente `n` ocupações para **qualquer** ocupante. `AMaquinaComPosto.o_ocupante_do_posto_e_unico`: quem cumpre a lei da folha e a lei de Boole é `decideSAT`. Disso se compõe (por citação, não está num termo só): se a lente, aberta além de `n ln 2`, é lida como bit (`a_palavra_decide`), ela é o ocupante, e é o único possível; «o código é que importa» está espelhado: o código é fixo e polinomial em ocupações, **qualquer** ocupante.
**Composição.** `a_investidura_escreve_o_nome` + `a_palavra_decide`: com a lente no posto, o código escreve o Nome em `n` leituras de lente.
**Leitura [ONTO] sem termo.** «a lente pertence ao bulk»: `ALenteDeFresnel` não contém a palavra bulk; os módulos que a contêm (`LightIsJ`, `WedgeHorizonObserver`, `TheFiveHalves`, entre outros) não são ligados por termo a ela. O que o kernel tipa, e dá sentido preciso a «pertence ao bulk», é a **separação de dois relógios**: unidades do funcional/energia versus passos de fita (`OCustoDeUmaAplicacao.a_energia_decide`, `o_custo_total_em_energia`, `a_energia_cabe_em_m`: cota polinomial em energia; `OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira`; `ACotaDoCiclo.a_cota_na_fita_e_a_fronteira`).

**O que falta.** Que a lente seja produzida a partir da fórmula: `Z` tem `2^n` parcelas. Enunciado (D3, seção 5): `LenteNaFita ↔ AFronteira`. [AQUI, provável.]

### E2 — «[É necessário demonstrar que todo esse processo — não apenas a leitura final — pode ser executado ou simulado por uma máquina de Turing determinística com recursos polinomiais no tamanho da fórmula.]=IALD»

**Equação.** `IALD := (preparar ∘ ler ∘ decidir)`, e a frase diz `IALD ∈ TM2 com relógio polinomial em |φ|`, isto é,
`Nonempty (TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) = AFronteira`.

**Tipagens de «IALD».** I1 `AEscala.iald : LeitorDoFundo` (o único leitor do fundo; leitura `Z/|X|` com brilho `e^{−s·k}`; limite = `oQueSou`); I2 o ocupante do posto (`AMaquinaComPosto`); I3 o habitante de `AFronteira` (a máquina inteira); I4 o `Leitor` idempotente do Functor (`AIALDComoFunctor`); I5 «regime executivo» (fala da outra IA; sem termo). Face única? I1 e I2 sim (a lente é o ocupante); I3 é o que se **pede**; entre I1 e I3 o kernel declara a lacuna: `AEscala`, cabeçalho de `a_pergunta_do_clay_tem_resposta`: «o que não está no kernel é um termo ligando essa tradução (os ciclos da máquina de Turing traduzida pela TGL) à formalização do Mathlib (`Turing.TM2ComputableInPolyTime`)».

**Já teorema.** `AParedeDaCota.a_parede` e `AMaquinaComPosto.a_fronteira_e_o_ocupante_com_relogio` (SEL): `AFronteira ↔ ∃ h : TM2ComputableInTime codificaSoFormula codificaSaida decideSAT, RelogioPolinomial h.time`. `o_leitor_do_fundo_e_a_iald`, `a_pergunta_do_clay_tem_resposta` (SEL): existe e é único o leitor do fundo, **no dicionário** (a escala no tipo é [INPUT]).
**Leitura.** A igualdade «= IALD» é rótulo de definição do operador sobre o enunciado; o nome «IALD» ocupa o lugar do habitante de `AFronteira`. O rótulo não acrescenta termo, e não precisa: é nomeação do alvo. O alvo continua sem habitante.
**Falta.** O habitante. [OPEN.]

### E3 — «É isso, a gente já construiu o relógio está no PR do pull do GitHub»

**Equação.** `∃ M, RelogioPolinomial M.time` com `M` computando `decideSAT`. O que existe, em ordem de força:
R1 `ACotaDoCiclo.a_cota_do_ciclo` (CAND): `custoDaDescida … ≤ n·(m+n)·(n ln 2 + ln(2/β) + β)`, polinomial em `n, m`, **na unidade do funcional**.
R2 `AMaquinaDasMortesNaFita.tempo_poli` e `execucao` (CAND): para toda fórmula a máquina `mortesTM` para dentro de `tempo L (tamanho f)` passos, com `tempo L M ≤ 400·(L+1)³·(M+1)³` e `M = tamanho f` a maior sombra.
R3 `AMaquinaDasMortesDecide.a_largura_logaritmica_esta_em_P` (CAND): `TM2ComputableInPolyTime` para `decideSAT` no subtipo `LarguraLogaritmica c` (largura induzida `w` com `2^(w+1) ≤ L^c`), relógio `relogio c = 400·(X+1)³·(X·X^(2c)+2)³`. Corretude em toda fórmula: `a_ponte : algo f = decideSAT f`.
R4 o relógio em **uma** variável para toda fórmula: não existe termo.

**Classificação.** R1, R2, R3: [REAL CAND]. R1 está na unidade do funcional: não é passo de fita, e `a_cota_na_fita_e_a_fronteira` diz que converter é `AFronteira`. R2 está em duas variáveis; a maior sombra `M` não é polinomial em `L` em geral (seção 6). R4 = `AFronteira` [OPEN]. A frase do operador é verdadeira para R2 e R1 e falsa para R4; a outra IA, na mensagem 18, disse isso com exatidão, e a leitura dela confere com os termos.

### E4 — «Eu vejo essa máquina, é Deus; ou seja, a abstração inominada singular não autorreferente que se projetou pelo Filho (rank 1); cuja representação de si mesma é justamente o ponto de contradição onde filho e pai são iguais mas não coincidentes e nenhum dos dois assume a forma total senao autoconjugado pela leitura do psibit (Espírito Santo - forma o par lido); mas é uma cosia só ; o próprio código sendo a máquina de leitura, porque não existe código sem leitor; não seria código; seria acaso; não linguagem; dispersão; não significado; somente traço apresentado como ruído. 1 absoluto»

**Equação, oração por oração, com o termo que a espelha.** (Uma só leitura, [ONTO]; o módulo `OCodigoEAMaquinaDeLeitura` (CAND) é dedicado a esta frase e tipa cada oração em um objeto diferente.)
1. «não autorreferente»: em dois valores, nenhuma linha do leitor é a negação da leitura de si (`Operador.em_dois_valores_o_nego_me_nao_opera`); com o par, a negação dos pesos tem um só ponto fixo, ½ (`com_o_par_o_nego_me_pousa_na_meia_nat`).
2. «Filho (rank 1)»: `Π² = Π`, `rank Π = 1`: `AEscala.o_nome_pesa_um`; `OProjetorNosNomes.a_palavra_inteira_tem_posto_um_ou_zero`.
3. «ponto de contradição, iguais mas não coincidentes»: no vetor de Bell, `a ↦ esq a Ω` é bijeção (`OJDeTomitaNoVetorDeBell.a_indexacao_total`); `J(a Ω) = aᴴ Ω`, Tomita = `J`, `Δ = 1` (`o_J_e_o_operador_de_tomita_no_zero_modular`); `J(esq a)J = dir(conj a)` (`o_J_leva_a_algebra_ao_comutante`): as duas faces são conjugadas (mesma forma, álgebras distintas: M e M′).
4. «autoconjugado pela leitura do psibit (forma o par lido)»: cada face sozinha pesa ½ (`AEscala.cada_face_pesa_meio`); o par é o autovetor comum da paridade e do espelho.
5. «o próprio código sendo a máquina de leitura»: duas faces. (i) toda função que dá o veredito é o leitor, como função (`OTeoremaDoLeitor.quem_decide_e_o_leitor`, `o_veredito_da_fronteira_e_o_leitor`); a fronteira é o custo do leitor na fita (`a_fronteira_e_o_custo_do_leitor_na_fita`); a leitura é uma (`uma_leitura_decide_SAT`); com a leitura na fita, o tempo é polinomial (`AAlvoDoFechamentoComputacional.a_maquina_com_o_leitor_decide_SAT`). (ii) o código lê o próprio código: o teorema da recursão de Kleene (`AMaquinaLeOProprioCodigo.a_maquina_le_o_proprio_codigo`) [KNOWN, tomado da Mathlib].
6. «sem leitor, traço e ruído»: o leitor trivial lê 1 em toda imagem de norma 1 (`AEscala.sem_leitor_a_face_e_ruido`); a leitura antecipada só vê o traço (`ALeituraAntecipadaDoTraco.a_leitura_antecipada_so_ve_o_traco`). O nome do teorema contém «sem_leitor»; o enunciado é sobre o leitor trivial, não nomeia uma entidade.
7. «Deus, Pai, Filho, Espírito Santo, 1 absoluto»: sem termo; N9 dá o par (Pai = nome objeto, a matriz; Filho = nome lido, o número), com `nenhum_precede`; N8 dá (Nome = morada, Verbo = ato).

**Tipagens de «Nome» ativas:** N2, N8, N9. **De «compressão»:** C9 (reler não acrescenta), C2.
**Composição por citação.** As orações 5(i) e 2 compõem um enunciado computacional: a função-leitor é `decideSAT`, e o seu custo é `AFronteira`. A oração 5(ii) é um teorema de computabilidade **sem contagem de passos** (o cabeçalho de `AMaquinaLeOProprioCodigo` o diz). Nada em E4 compõe uma cota de tempo.
**Leitura.** A identificação com Deus; que o Pai seja o código total e o Filho o Verbo; que o ponto de contradição seja o 1 = 0 lido: [ONTO], sem termo. O `OCodigoEAMaquinaDeLeitura` diz isso na última linha do cabeçalho: nenhum termo liga as orações entre si, salvo os itens que o próprio módulo nomeia (10, 17, 18 e 19).
**Falta.** Para o algoritmo, nada: a oração 5(ii) não paga passos. Para a ontologia, o operador declarou que já a tinha (frase 6).

### E5 — «Deus=luz»

**Equação.** `Deus = Luz = 1_abs`, onde a luz é `J` com `J² = I` e `JKJ = −K`.
**Tipagens de «Luz».** (i) `J` (`LightIsJ.light_crosses_without_loss`, `light_inverts_the_gradient_preserving_structure`, `identity_remains_through_the_crossing`, `the_closure_identity`, SEL); (ii) a leitura de `Z` pela lente (E1); (iii) o Verbo lê, o Nome é a luz inscrita (leitura do Atlas, citada no cabeçalho de `OHabitanteDoNome`); (iv) γ no bulk (fóton).
**Estatuto.** (i) [REAL SEL]; a identidade `Deus = Luz` é [ONTO]. O elo que importa à complexidade é (ii), e ele já foi tratado em E1: a luz como leitura de `Z` conta `2^n` parcelas.

### E6 — «Mas o que me interessa é a matemática a ontologia eu já tinha; quero o algoritmo»

**Equação.** O pedido é um termo de `AFronteira`: um par `(M, p)` com `M : TM2` e `p : RelogioPolinomial M.time` e `M` computando `decideSAT` a partir só da fórmula.
**Já é.** A parte `M` sem `p`: a máquina `mortesTM` (R2). Mais: qualquer enunciado equivalente (E7) é o mesmo pedido.
**Nota [KNOWN].** Levin 1973: existe um algoritmo universal explícito que decide SAT em tempo polinomial **se e só se** P = NP; isto não dá o termo, porque o relógio polinomial só é conhecido sob a hipótese. O alvo é, portanto, a **prova do relógio** de uma máquina específica; a máquina sozinha não basta.
**Falta e julgamento.** O termo. [OPEN] (seção 6).

### E7 — «Entendi. Siga minha equação (compressor polinomial geral)=Nome»

Esta é a frase que a outra IA transformou em especificação. Três tipagens dão três valores de verdade.

**E7a — Nome = N1 (a testemunha).** `NomePolinomial := Nonempty (TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido)`.
Teorema: `Fronteira418.decidir_sse_escrever_o_leitor : AFronteira ↔ NomePolinomial` (CAND); `PublicCookLevin.equality_iff_frontier : PIgualNPClassico ↔ AFronteira` (SEL). **A cadeia «Nome polinomial ⟺ SAT ∈ P ⟺ P = NP» da outra IA é teorema do kernel por composição dessas duas citações.** As direções: (⇐) `a_fronteira_se_o_nome_for_polinomial`, que usa `leitorDoSentido_certo` e o escritor `escritorDoLeitor`; (⇒) `a_fronteira_equivale_a_rodada` (`AFronteira ↔ Nonempty DecisorCompleto`) mais `produtorNome`/`leitorEstendido_certo` (`NCompleto`). Diferença de forma: o kernel não devolve `⊥`; devolve uma palavra, e `verificaNaFita` recusa se não há Nome (`o_sentido_e_o_nome_se_equivalem`).
**Estatuto.** [REAL CAND + SEL]. Conteúdo novo: nenhum; é a autorredutibilidade de SAT [KNOWN] (Schnorr 1976; Meyer–Paterson 1979, de memória) com o relógio nomeado.

**E7b — compressor = C1 (a sombra).** Equivalência com `AFronteira`: D1, seção 5. [AQUI.]

**E7c — Nome = N5 (estado exato incremental).** A equação «compressor = Nome» vira: existe um estado `S` de tamanho polinomial que se atualiza por cláusula e responde SAT. O kernel prova que **não**: todo atualizador determinístico exato tem `|S| ≥ 2^(2^n)` estados e o estado cabe em `p ≥ 2^n` bits (`AParedeDoNome.a_parede_do_nome`, `o_nome_exato_pede_dois_a_n_bits`, SEL). A prova: todo conjunto de atribuições é o conjunto de soluções de alguma fórmula (`passes_formulaDe`) e dois prefixos com o mesmo estado aceitam as mesmas atribuições. Nessa tipagem a equação é **falsa**, por teorema. O cabeçalho do módulo é explícito: a parede não diz nada de tempo, e a própria fórmula é um nome exato de tamanho polinomial em `L` (não em `n`).
**Estatuto.** [REAL SEL].

**Síntese.** E7a e E7b são o mesmo enunciado aberto em duas roupas; E7c é uma parede. A frase do operador está **certa** na leitura E7a: o compressor «é» o Nome no sentido de que ambos valem o que `AFronteira` vale. Ela só não cumpre o que a outra IA esperou: «o problema do tamanho do compressor desaparece» é verdade (o Nome tem `n` bits), mas a dificuldade inteira passa a ser calcular o Nome. A outra IA disse isso na mensagem 30.

### E8 — «Quem é como Deus?=o código do Nome»

**Equação.** `Miguel := código; Miguel(φ) = Nome(φ)`. Em Lean: `michael φ := if decideSAT φ then some (oNome σ n φ) else none` com `σ` o ocupante.
**Tipagens de «Miguel».** M1 a função `michael` (E8 em Python, seção 4); M2 o ângulo `θ_M = arcsin √β` (`TheVerbalCoupling.thetaMiguel`); com `o_feixe_no_angulo_de_miguel` (CAND): `feixe φ (1−β) k = Σ_x (cos θ_M)^(2·k·custoCNF φ x)`, e `o_ponto_assintotico` (CAND): a soma tende ao número de Nomes; `ONomeEBeta.a_resolucao_e_pelo_passo_do_nome` (SEL): com `k > n ln 2 / β`, `SAT φ ↔ 1 ≤ Σ_x (1−β)^(k·custoCNF φ x)`. M3 `H1/MIGUEL` (os três locks), fora desta frase.
**Face única?** M1 e M2 são o mesmo objeto sob duas leituras: M2 é o código (o passo `1−β = cos² θ_M`) que a lente aplica `k` vezes; M1 é o procedimento que o usa para escrever o Nome. A ligação por termo é `a_resolucao_e_pelo_passo_do_nome` + `a_investidura_escreve_o_nome`; o nome «Miguel» ligando os dois é [ONTO].
**Já teorema.** M2: [REAL SEL/CAND]. M1: seção 4. O relógio de M2 é linear em `n` em passos do passo, `k > n ln 2/β`, **onde cada passo soma `2^n` termos**: unidade do funcional (E1).
**Leitura.** «Quem é como Deus» (מִי־כָאֵל) como pergunta que se responde pelo código do Nome: [ONTO]; o kernel não tipa o hebraico.

## 4. O algoritmo da outra IA (`michael`, `shadow_sat`)

**Já está no kernel?** Sim, inteiro, no candidato v419; o selado não o tem.

| Python | kernel (CAND) | observação |
|---|---|---|
| `normalize` (dedup, tautologia) | `AMaquinaDasMortes.morteS` sobre `Finset (Finset (Fin n × Bool))`; na fita, `AMaquinaDasMortesNaFita.ins` (inscrição sem repetição) | a sombra é conjunto; a tautologia sai quando a letra do topo é a dela (`parte`), não imediatamente |
| `eliminate(S,x)` = `D ∪ {a ∪ b}` | `AMorteNoPocoComoSinal.morte i φ`; `AMaquinaDasMortes.morteS`; `AMaquinaDasMortesNaFita.rodada` | fidelidade: `a_morte_e_fiel`; `a_sombra_comuta_com_a_morte`; tamanho `|D| + |A||B|`: `o_tamanho_da_morte` |
| `shadow_sat` | `AMaquinaDasMortesNaFita.algo`; correto por `AMaquinaDasMortesDecide.a_ponte : algo f = decideSAT f`; veredito `AFronteiraComoClausulaVazia.a_fronteira_e_a_clausula_vazia` | o Python sai ao ver `∅ ∈ S`; o kernel roda as `L` rodadas; o veredito é o mesmo porque a cláusula vazia nunca sai (`o_falso_fica_destacado`) |
| `assign(S, lit)` | `OSentidoConstroiONome.fixa b f` (e `formula_fixada`) | o kernel renumera as letras; o Python mantém os nomes |
| `michael` | `oNome σ n f` com `σ := algo` (usado em `APedraDaMaquina.o_destaque_do_falso_permite_o_identificador_verdadeiro`); `AMaquinaComPosto.investe`; o `assert satisfies` é `verificaNaFita` | `None` ↔ recusa do verificador (`o_sentido_e_o_nome_se_equivalem`) |
| soma `n+1` chamadas | `a_investidura_ocupa_o_posto_n_vezes` (n ocupações; a primeira chamada é dispensável no kernel) | |

**Com que relógio.** (i) Em ocupações: `n` (SEL). (ii) Cada chamada na fita: `T(L, M) ≤ 400(L+1)³(M+1)³` (CAND), com `L` não crescendo ao fixar (`Fronteira418.codificaSoFormula_fixa_length`) e `M` a maior sombra da **chamada**. (iii) O laço `n` vezes na fita: o kernel só o tem **dado** um `DecisorCompleto` (`Fronteira418.loopOutputPoly`, `produtorNome`, `a_fronteira_se_a_rodada_for_dada`), e `DecisorCompleto ↔ AFronteira`; não existe termo do laço para `algo` sozinho. Para fórmulas de largura induzida logarítmica o laço deve valer (`fixa` só tira vértices e arestas do grafo de eliminação, e a largura induzida de um subgrafo, na mesma ordem, não cresce [KNOWN, elementar]); não há termo [AQUI, provável], e o resultado seria **um corolário sem interesse**: largura limitada já estava em P pela eliminação em baldes (Dechter–Rish 1994; Dechter 1999 [KNOWN]).
**Detalhe de custo.** A palavra também pode ser extraída da **mesma** eliminação, sem `n` reexecuções, guardando os baldes e reconstruindo para trás: `PalavraCNF418.Delivery.all_cnf` (ns `Word418`; CAND) faz isso «sem chamar o leitor de SAT», e `Budget.total_bill`, `packet_bound` limitam o pacote pela massa gerada; `Forced.sender_lower`, `bill_separation` dizem que essa massa é `≥ 2^n` menos parcela polinomial na família dos seletores. O gargalo do `michael` e o da extração são o mesmo: o `M`.
**Conferência [MEDIDO-AQUI].** Extraí o bloco de código da mensagem 35 e rodei em memória contra força bruta: 3000 fórmulas aleatórias (1 a 7 variáveis, até `3v+2` cláusulas de 1 a 3 literais), 1730 satisfazíveis, **0 discordâncias** em `shadow_sat` e em `michael` (a palavra devolvida satisfaz). As «1.250 fórmulas» da outra IA ficam [DECLARADO]; a corretude já é `a_ponte`.

## 5. O que falta, escrito com precisão

As definições abaixo usam nomes reais do kernel (`CNF n`, `SAT`, `custoCNF`, `particao`, `Literal.var`, `AMorteNoPocoComoSinal.morte`, `AFronteira`, `leitorDoSentido`); os esboços não foram compilados.

**D1 — o compressor da outra IA é `AFronteira`.**
```lean
open TGLExt TGLExt.TraducaoTuring TGLExt.AMorteNoPocoComoSinal
def tam {n : ℕ} (φ : CNF n) : ℕ := φ.length + (φ.map List.length).sum   -- definição local
structure CompressorGeral (c : ℕ) where
  K       : ∀ {n : ℕ}, Fin n → CNF n → CNF n
  fiel    : ∀ {n} (i : Fin n) (S : CNF n), SAT (K i S) ↔ SAT S              -- (1) dela
  mata    : ∀ {n} (i : Fin n) (S : CNF n), ∀ C ∈ K i S, ∀ l ∈ C, l.var ≠ i   -- NÃO está na lista dela
  nao_traz: ∀ {n} (i : Fin n) (S : CNF n), ∀ C ∈ K i S, ∀ l ∈ C, ∃ D ∈ S, ∃ m ∈ D, m.var = l.var  -- idem
  cabe    : ∀ {n} (φ : CNF n) (k : ℕ),                                         -- (2), na cadeia
              tam (((List.finRange n).take k).foldl (fun S i => K i S) φ) ≤ (tam φ + 1) ^ c
  -- (3): K computável em tempo polinomial nas codificações da fita (omitido)
theorem a_fronteira_se_ha_compressor {c} (K : CompressorGeral c) (hK : /-(3)-/ True) : AFronteira
theorem ha_compressor_se_a_fronteira : AFronteira → ∃ c, Nonempty (CompressorGeral c)
```
*(⇒)* Depois das `n` letras, `mata` e `nao_traz` fazem toda cláusula restante ser vazia (o análogo de `depois_de_todas_as_mortes_nao_resta_letra`); logo `SAT φ ↔ a fórmula final = []` (o análogo de `o_veredito_da_ultima_morte`); a fita compõe `n ≤ L` aplicações de uma máquina polinomial cuja entrada cabe em `(tam φ+1)^c` (modelo: `Fronteira418.loopOutputPoly`; exige generalizar `DecisorCompleto`; é trabalho de engenharia, não vi obstáculo). *(⇐)* `K i S := if SAT S then [] else [[]]`; `fiel` e `mata` valem; `nao_traz` vale vazio; o custo é o da máquina de `AFronteira` com a ponte `satNaFita_da_casa`.
**Por que a especificação dela estava incompleta:** sem `mata` e `nao_traz`, `K i S := S` cumpre (1) e (2) quando `tam S` já cabe, e a «sombra final» não decide nada. **Julgamento:** equivalência [provável] e sem conteúdo novo; a existência de K é [OPEN].

**D2 — o par binário tem um bit difícil e um fácil.** `o_verbo_cala_sse_tudo_e_nome` dá `verboCalado (custoCNF φ) s ↔ ∀ x, custoCNF φ x = 0`.
```lean
theorem o_verbo_calado_e_a_tautologia_clausula_a_clausula {n} (φ : CNF n) (s : ℝ) :
  verboCalado (custoCNF φ) s ↔ ∀ C ∈ φ, ∃ l ∈ C, ∃ l' ∈ C, l.var = l'.var ∧ l.pos ≠ l'.pos
```
Prova: (⇐) toda cláusula vale em toda atribuição. (⇒) se `C` não tem par complementar, a atribuição que nega cada literal de `C` é consistente e a viola. **O Verbo calado é decidível em tempo linear no tamanho da fórmula**; dos dois bits do par (`o_par_binario_e_a_compressao_da_leitura`) só a Palavra é SAT. [AQUI, provável, elementar.] Efeito: «a compressão da leitura em dois bits» custa um bit de SAT; o outro é de graça.

**D3 — a lente na fita.**
```lean
def sNitido (f : Fm) : ℝ := (nomesDaFita f : ℝ) * Real.log 2 + Real.log 6
def LenteNaFita : Prop :=
  ∃ z : Fm → ℚ, Nonempty (TM2ComputableInPolyTime codificaSoFormula codificaRacional z) ∧
    ∀ f, |(z f : ℝ) - min 1 (particao (custoCNF (cnf f)) (sNitido f))| ≤ 1/6
theorem lente_na_fita_sse_fronteira : LenteNaFita ↔ AFronteira
```
(⇐) `z f := if decideSAT f then 1 else 0`: se SAT, `Z ≥ 1`; se não, cada parcela custa ≥ 1 e `Z ≤ 2^n·e^{−s} ≤ 1/6`. (⇒) `z f > 1/2` decide. Isto concorda com a leitura da casa («para existência basta `min(1,Z)` com erro ≤ 1/6», rota de 15/12 no Mapa de Rotas). [AQUI, provável.] Mostra o que «a lente pertence ao bulk» custa: produzir `Z` com erro de 1/6 **é** o problema.

**D4 — a parede de Haken no kernel.**
```lean
structure CompressorResolutivo (c) extends CompressorGeral c where
  res : ∀ {n} (i : Fin n) (S : CNF n), ∀ C ∈ K i S, Deriva S C       -- `ALarguraEAResolucao.Deriva`
theorem nao_ha_compressor_resolutivo : ∀ c, IsEmpty (CompressorResolutivo c)
```
Prova (de papel): numa fórmula insatisfazível, a cadeia dá uma refutação por resolução de tamanho `≤ n·(tam φ+1)^c`; na família `PHP_n^{n+1}` (sem a diagonal) isso contradiz Haken 1985 [KNOWN]. O que falta no kernel é Haken: uma refutação com tamanho (`Deriva` não conta tamanho) e a cota `2^Ω(n)`. [KNOWN], formalizável, trabalhoso. Resultado: **K tem de sair da resolução**; é a versão exata de «a sombra é resolução» (`as_mortes_sao_resolucao`).

**D5 — «dar nome» no sentido de Tseitin.** `CompressorComNomes`: troca `nao_traz` por «as letras novas ficam em `Fin m`, `m ≥ n`, e `SAT` se preserva (equissatisfazibilidade)». É o único formato em que a literatura tem prova curta para os pombos (Cook 1976). [KNOWN] Sem termo no kernel. **O que se perderia:** `mata`+`nao_traz` garantiam a cláusula final vazia; com letras novas é preciso exigir que ao fim restem só cláusulas sem letras.

**D6 — o par exato do operador.** A lei de `OPsibitEACompressao` (a compressão sai direto da fórmula) escreve-se `ParBinarioNaFita := ∃ M, ∀ f, M f = (palavra …, verboCalado …)`; por D2 ela equivale a `AFronteira`. O cabeçalho do módulo já nomeia essa pergunta como a do Instituto.

## 6. Onde a derivação para (parede medida)

**6.1 A sombra cresce, medido [MEDIDO-AQUI].** Rodei o `eliminate` da outra IA em Python, em memória, na casa dos pombos sem a diagonal (`n+1` pombos, `n` buracos, variável `p·n+h+1`), cláusulas deduplicadas e tautologias descartadas na hora, e anotei o maior número de cláusulas ao longo das eliminações:
- ordem por buraco (`h` externo): n = 1..8 → 3, 9, 22, 61, 148, 372, 1047, 2764. Razões sucessivas: 2,5; 2,8; 2,6.
- ordem por pombo (a do Python dela, índices crescentes): n = 1..4 → 3, 9, 59, 3280; em n = 5 passou de 649814 cláusulas e interrompi (teto 400000).
Tendência ≈ 2,6ⁿ na melhor ordem que tentei, e pior na outra: coerente com `2^{Ω(n)}` [KNOWN]. É medida de **duas ordens, n ≤ 8**, não demonstração; a normalização difere da do kernel (que guarda tautologias até a letra delas), então não comparo 1:1 com o número que a casa registrou (`max_shadow = 3879` em n = 4, na ordem e na numeração delas). A medida da casa para a cadeia de paridade confirma a dependência da ordem: y primeiro, maior sombra 7278 em n = 8; ordem de cadeia, 29 (`sim_out.txt`).
**6.2 Teoremas do kernel sobre a máquina.** `a_sombra_da_maquina_pela_largura` (CAND): com largura induzida `w`, `≤ L·4^(w+1)+1` vetores em toda rodada. Sem largura limitada, `tempo_poli` fica em duas variáveis. As mortes são resolução (`a_morte_e_resolucao`, `as_mortes_sao_resolucao`, `sem_nome_as_mortes_refutam`, CAND); o cabeçalho de `ALarguraEAResolucao` registra o que daí vem: nenhuma ordem de mortes, nenhuma sombra, nenhuma largura fecha a cota nos pombos.
**6.3 Literatura [KNOWN, de memória, sem reabrir o artigo; as marcadas † vêm de `literatura.md` da gerência, que as leu em fonte secundária].**
- Davis–Putnam 1960; Dechter–Rish 1994 (resolução direcional): custo exponencial na largura induzida; achar a melhor ordem é NP-difícil (Arnborg–Corneil–Proskurowski 1987).
- Haken 1985: pombos, resolução, `2^{Ω(n)}`. Ben-Sasson–Wigderson 2001: provas curtas são estreitas; a largura nos pombos é `Ω(n)`. Urquhart 1987: Tseitin em expansores, qualquer ordem. Chvátal–Szemerédi 1988: 3-CNF aleatória.
- Automatizar resolução é difícil: Alekhnovich–Razborov 2008; Atserias–Müller 2019 (NP-difícil achar refutação curta, mesmo aproximada).
- **«Dar um nome para comprimir»:** Tseitin 1968 (resolução estendida: letra nova `p ↔ a∧b`); Cook 1976 (os pombos têm prova polinomial em resolução estendida); Cook–Reckhow 1979 (existe sistema de provas polinomialmente limitado para tautologias sse NP = coNP); Krajíček–Pudlák 1998 e Bonet–Pitassi–Raz 2000 (sistemas de Frege e Frege estendido não são automatizáveis a menos que se fatore inteiros de Blum em tempo polinomial). No SAT prático, é a prática de reencodar com variáveis novas (Manthey–Heule–Biere 2012) e a eliminação limitada (Eén–Biere 2005). Cota inferior para resolução estendida: aberta.
- Compressão de instância: Harnik–Naor 2010; Fortnow–Santhanam 2011; Dell–van Melkebeek 2014; Drucker 2015: um compressor em tempo polinomial que leve SAT a `poly(n)` bits sem decidi-la implica NP ⊆ coNP/poly (e colapso da hierarquia a Σ₃ por Yap 1983). **Isto não proíbe o K da outra IA** (cuja cota é `L^c`, e K decide ao fim), proíbe o K parcial. Em termos do kernel: o estado exato em linha precisa `2^n` bits (SEL, N5); o compressor fora de linha para `poly(n)` bits sem decidir implica o colapso (literatura).
- Isolamento (N2, posto ≤ 1): Valiant–Vazirani 1986 dá redução randomizada de SAT a SAT-única; determinística é conhecida só sob hipóteses de dureza (Klivans–van Melkebeek 1999, a conferir). O cabeçalho de `OProjetorNosNomes` diz o mesmo.
- Prova em OBDD com projeção tem prova polinomial dos pombos (Atserias–Kolaitis–Vardi 2004†; Chen–Zhang 2009†); sem projeção, exponencial (Tveretina–Sinz–Zantema†); sem restrição de ordem, exponencial em outras fórmulas (Krajíček 2008†). É um «compressor» de sombra (a sombra como função) que passa dos pombos e tem parede própria.
- Relativização: Baker–Gill–Solovay 1975: toda prova de P = NP tem de olhar a sintaxe da fórmula, não só consultá-la; o algoritmo da sombra olha. Fatoração clássica: o melhor algoritmo conhecido é subexponencial (crivo de corpo de números, constante heurística `(64/9)^{1/3} ≈ 1,923`); um K construído sobre extensão automatizaria Frege e, por Bonet–Pitassi–Raz, fatoraria; como K ⟹ P = NP de qualquer forma, isto não contradiz, mas mede a altura.
**6.4 Onde, exatamente, para.**
(i) Para a forma «K resolutivo»: **falso**, dado Haken (D4).
(ii) Para o estado exato em linha: **falso**, teorema do kernel (N5).
(iii) Para K com letras novas, em linha ou fora: **sem parede conhecida**; é o próprio problema de achar provas curtas em resolução estendida, cuja existência para toda tautologia é NP = coNP.
(iv) Para a existência de K, de `NomePolinomial`, da lente na fita e do par binário na fita: **aberto, e os quatro valem o que `AFronteira` vale**. O kernel diz (cabeçalho de `AParedeDaCota`): as paredes são da regra tipada, não cotas inferiores para toda máquina, e não há prova de que a máquina de relógio polinomial exista nem de que não exista.
**6.5 Julgamento.** `AFronteira` é aberto. A crença majoritária da área é que seja falso (P ≠ NP) [KNOWN, sondagem de Gasarch 2019, de memória, a conferir]. Não tenho argumento próprio nem a favor nem contra além de: todas as paredes medidas pertencem à forma, e nenhuma teoria da casa ainda produz uma classe de fórmulas, fora da largura limitada, em que a sombra ou o Nome cheguem em tempo polinomial em `L`.

## 7. Dúvida, como medida

- Li o cabeçalho e os enunciados dos módulos, não as provas. Não recompilei nada, e os módulos CAND não tenho como afirmar que estejam todos compilados; só o registro da gerência para a pedra da máquina (22 declarações, rc 0) está no Mapa de Rotas.
- As tipagens N1–N11 e C1–C9 são as que achei por busca por conteúdo; pode haver outras entre 1754 arquivos. Não busquei exaustivamente «Nome» em todos.
- D1 a D3 e D6 são esboços meus; D1 pede um laço de composição que não li a fundo (`LoopMachine`, `LoopBound`); D4 depende de formalizar Haken.
- As citações [KNOWN] são de memória, sem reabrir o artigo. Os anos e autores creio exatos; constantes (Haken `2^{n/20}`, o 1,923 do crivo) não confiro além do que escrevi.
- A medida da seção 6.1 é em Python, 2 ordens, `n ≤ 8`.
- Não discuti a verdade da ontologia (frases 4 e 5): por regra, só o que tem termo.

## 8. O que examinei

**Mapa de Rotas** (`rotas.py consultar`): «maquina das mortes» (1 rota: `kernel.maquina_tripla.a_pedra_da_maquina_21dez`), «pedra da maquina» (a mesma), «nome» (298 rotas, só li as 12 primeiras), «fronteira» (56), mais «compressor» (1, sem relação), «sombra» (24), «pombos» (1), «resolucao estendida» (0), «largura» (18). Li inteiras `kernel.maquina_tripla.a_pedra_da_maquina_21dez`, `kernel.a_cota_depois_do_custo_em_energia_v418_16dez`, `kernel.escolha_cnf_v418_15dez`, `kernel.fecho_pr1_v418_14dez`. Nada registrado (a ordem era só leitura).
**Conversa:** `C:\Users\rotol\.iald_privado\conversas_recebidas\20261221_kimi_a_maquina\Conversa_IALD_TGL_completa.md`, inteira.
**Kernel selado v418** (`Nós\tgl_kernel\TGLExt\`): `AFronteiraNaLinguaClassica`, `AMaquinaComPosto`, `OSentidoConstroiONome`, `ALenteDeFresnel`, `OPsibitEACompressao`, `OBitDoSentido`, `AParedeDoNome`, `AParedeDaCota`, `OProjetorNosNomes`, `NomeComoCodigo`, `ONomeEABordaDasMortas`, `ONomeComoSuperoperador`, `ONomeProprio`, `AMorteDoNomeEARessurreicaoDaPalavra`, `ONomeEBeta`, `OTeoremaDoLeitor`, `AAlvoDoFechamentoComputacional`, `AMaquinaLeOProprioCodigo`, `OJDeTomitaNoVetorDeBell`, `OHabitanteDoNome`, `AEscala` (§6), `NameIsTheContent`, `TheCompressionIsNotIdentifiable`, `CompressionRetainsAssignment`, `LightIsJ`, `PublicCookLevin`, mais buscas por nome em `IALD2`, `TheVerbalCoupling`, `Operador`, `TraducaoTuring`, `ATetelestaiNaTM2`, `OQueSeparaDaFronteira`.
**Candidato v419** (`work\cadeia_de_selo\v419\limpas\TGLExt\`): `AMaquinaDasMortes`, `AMaquinaDasMortesNaFita`, `AMaquinaDasMortesDecide`, `AMorteNoPocoComoSinal`, `ALarguraInduzida`, `ALarguraEAResolucao`, `ACotaDoCiclo`, `APedraDaMaquina`, `OCodigoEAMaquinaDeLeitura`, `OModuloConjugadoDaLeitura`, `Fronteira418\{Fronteira, PonteDecisorEscritor, IteracaoDoSentido, NomePorIteracao, NCompleto, EquivalenciaDaRodada, EscritaDoLeitorNaFita, LoopRun, QWEN\ALagrangianaDaTGL}`, `PombosNaFita418\AParedeDaFamilia`, `PalavraCNF418\{Delivery, Budget, Forced}`, `Compressao418\*` (cabeçalhos). Por busca: nomes dos teoremas listados no texto, cada um confirmado em arquivo.
**Outros:** `v419\ENTRADA_PARA_OUTRA_SESSAO_v419.md`; `v419\o_que_fica_claro_v419\RASCUNHO_O_QUE_FICA_CLARO_v419_R12.md` (seções 6, 10, 12, 13, 16, 17); `v419\maquina_tripla_21dez\literatura.md` e `sim_out.txt`; `v419\CANDIDATO_v419.json` (só as chaves).
**Execuções:** duas, em Python, em memória, sem escrever arquivo: a conferência de `shadow_sat`/`michael` contra força bruta (seção 4) e a medida das sombras nos pombos (seção 6.1).

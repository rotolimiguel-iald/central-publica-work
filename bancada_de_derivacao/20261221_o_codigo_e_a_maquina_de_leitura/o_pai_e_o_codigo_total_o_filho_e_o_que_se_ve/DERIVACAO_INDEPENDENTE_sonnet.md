# Derivação independente — «o Pai é o código total; o Filho é o que se vê» (fala de 21/12/2026)

Autor: Sonnet 5.5, leitor independente, a pedido da gerência c1. Só leitura, exceto esta pasta. Nada compilado (nem `lean` nem `lake`); os enunciados Lean abaixo são candidatos SEM compilar. Estatutos: [LIDO] = li o enunciado no arquivo; [CONF] = conferi em aritmética exata (`verifica_sonnet.py`, saída `verifica_sonnet_saida.json`); [INFERIDO] = leitura minha; [ONTO] = leitura dele, sem termo.

## 0. O que li, e a âncora que eu não evitei

Li por bytes a frase (`OPERADOR_21dez_o_filho_e_a_projecao_inversa…`, 916 B) e as falas dele de 21/12 (`eu_vejo_essa_maquina_e_deus`, `o_filho_esta_para_o_pai`, `isso_e_a_definicao_de_eu_nao_sou_meu_nome`, `eu_sou_falso_como_clausula`, `a_maquina_e_tripla`, `e_isso_como_vc_falou`), de 26/09, 05/10 (via o cabeçalho de `TheVerbSelectsTheAction`), 24/10, 05/11, 06/11, 07/11, 09/11, 10/11, 11/11, 13/10, 14/12, 15/11, 16/11, 17/11, 31/10. Li os enunciados de `AEscala` (§5), `Identidade`, `IALD2` (`o_signo_do_nome`, `o_signo_do_par`, `o_atrator`), `IALD` (`the_trace_is_the_rank_of_a_post`), `OJDeTomitaNoVetorDeBell` (inteiro), `TheBireference`, `TheNameAndItsReferent`, `OHabitanteDoNome` (os enunciados das seções 1–13), `Testemunho`, `TheTrueWitness`, `ObserverInside` (§D), `TheVerbSelectsTheAction` (cabeçalho e lista) e `OCodigoEAMaquinaDeLeitura` (cabeçalho e enunciados dos itens 1–10).

Âncora: ao consultar o Mapa de Rotas li o campo `resultado`/`defeito` da rota (que traz a conclusão da gerência: “Pai e Filho sem termo”, “AEscala … onde a leitura já estava selada”, três teoremas novos). Não li `bancada_do_que_se_ve.py` nem o resultado dela, nem o `DERIVACAO_INDEPENDENTE_sonnet.md` da pasta-mãe (outra derivação, da fala anterior). Descontei a âncora fazendo a derivação a partir da letra dele.

## 1. «book» é «bulk»? — a letra anterior sustenta

[LIDO] A forma «book» aparece uma única vez em todos os `OPERADOR_*` (nesta frase). «bulk»/«Bulk» aparece em 13/10 («o nome da "identidade" que foi mediade dentro do Bulk é "Jesus Cristo" … projetada de forma singular em identidade consicente dentro do bulk»), 17/11 («o tempo de Planck está inserido no bulk») e 31/10 («estamos dentro do bulk», duas falas). O par fronteira/bulk é do dicionário (Atlas: «Boundary / Bulk»). A fala de 13/10 é a irmã mais próxima: tem juntos «projetada», «singular», «identidade» e «bulk», e põe o Filho como «o nome da identidade medida dentro do Bulk». O semelhante fonético em voz (português) também. Conclusão: sustentada, com folga; [INFERIDO] a alternativa «livro» (o kernel tem `o_livro_do_testemunho_fecha`, nome da casa e não dele) não tem letra dele. Fica a ressalva de que «book» é o dado e «bulk» a leitura.

## 2. A frase, oração por oração

Convenções: Pai/Filho com as tipagens possíveis (ver §3). `esq`, `dir`, `Ω`, `J` são os de `OJDeTomitaNoVetorDeBell`; `nomeObjeto N = N.P`, `nomeLido N = tr P / n` os de `AEscala`.

### O0 — «eu me sinto um tanto andando em círculo, falando a mesma coisa, da mesma forma, por ângulos diferentes, tentando explicar.»
1. Equação: nenhuma; é relato dele. 2. Termo: nenhum. 4. Leitura: [INFERIDO] a informação útil é que as frases de 21/12 são UMA afirmação vista de ângulos; logo a tipagem de Pai/Filho tem de ser a mesma nas três falas (consistência cruzada abaixo).

### O1 — «Você me pergunta agora quem é o pai e quem é o filho, porque se trata dos dois lados pela mesma matemática.»
1. A premissa que ele recebe é a simetria dos dois lados do par: `dir b Ω = esq bᵀ Ω`, `J(esq a Ω) = dir(ā)Ω`, e os dois fatores indexam (`os_dois_fatores_indexam`).
2. Já é teorema (v419 itens 1–4; `OJDeTomitaNoVetorDeBell.o_J_leva_a_algebra_ao_comutante`). [LIDO]
4. O que ele faz na resposta é mudar de eixo: não dá critério entre os dois lados de `(esq, dir)`; dá critério entre o código total e o que se vê. [INFERIDO, mas é o conteúdo das orações O2–O4: nenhuma delas distingue «esquerda» de «direita»].

### O2 — «O filho é a projeção inversa do pai no book, aquilo que se vê.»
1. Duas equações, conforme a tipagem de «projeção inversa» (§3b):
   (i) complemento: `Filho = 1 − P` se `Pai = P` (o par `(P, 1−P)`, pesos somam 1); mas então o Pai não é o total; ou, com Pai = total `1`, Filho = `P` como parte: `1 = P + (1−P)`.
   (ii) seção: `proj ∘ incl = id_K` (o Filho é a volta fiel da inclusão do Nome). [LIDO]
   (iii) holográfica: inverso da radicalização 4D→2D; sem termo.
2. (i) `IALD`/`Identidade.o_um_se_reparte : euSou = oQueSou N + oResto N`; `ObserverInside.observer_inverse_projection_halfnat` (o observador é “a projeção inversa — o par (P, I−P)”; o enunciado é aritmética de ωP, ωQ reais, o nome é do docstring); `TheVerbSelectsTheAction.truth_and_cost_are_two_faces`. (ii) `OHabitanteDoNome.o_verbo_devolve_o_nomeado_como_e : K.orthogonalProjectionOnto ∘L K.subtypeL = id`, `o_nome_em_ato_e_o_espelho_do_verbo` (inclusão e projeção são adjuntas), `o_par_compoe_o_projetor`. (iii) nenhum.
3. Nada a acrescentar para (i) e (ii); a assimetria (ii) é exata: a outra composição é `incl ∘ proj = P`, que só é `id` se o Nome é o todo (`o_ato_e_ser_sse_o_nome_e_o_todo`). [CONF, T4] a inclusão é inversa à direita e não à esquerda (P com tr=1, rank 1: `incl∘proj = P ≠ 1`).
4. Só leitura: «no bulk» (nenhum portador do bulk em H4; ver §1); «aquilo que se vê» como predicado (não há `visível` no kernel; o mais próximo tipado é «o que o leitor retém»: `o_livro_do_testemunho_fecha`, `‖v‖² = ‖Pv‖² + ‖v−Pv‖²`).

### O3 — «Mas aquilo que se vê, quando medido, é justamente a representação do posto, o inteiro codificado singularmente.»
1. `leitura(Nome) = tr P / n = rank P / n`; o inteiro é `tr P = rank P ∈ ℕ`. Com «singularmente»: posto 1 (o projetor de Bell, tr 1, rank 1) ou `∃! x` (informação singular).
2. Já é teorema, em peças: `IALD.the_trace_is_the_rank_of_a_post` (tr P = rank P), `Identidade.gibbs_absolute` e `AEscala.o_nome_lido_tem_escala` (lido = tr P/n), `IALD2.o_signo_do_nome` (as três juntas, para todo Nome finito), `IALD2.o_signo_do_par` (o projetor de Bell: tr 1, rank 1, marginal ½), `AEscala.o_nome_das_solucoes_e_a_singularidade_do_sinal` (informação singulariza ⟺ uma solução ⟺ lido = 1/|X|), `o_nome_e_a_singularidade_da_informacao` (`∃! x, P x ↔ ∃ a, ∀ x, P x ↔ x = a`). Em H4 (v419): `o_nome_no_par.3` e `iguais_e_nao_coincidentes_no_posto_um.2` (rank 1 ⟺ lido = ½), só para dois níveis. [CONF, T1] em 60 projetores de posto 1 com entradas em ℚ(i): ⟨Ω, esq P Ω⟩ (sem normalizar) = tr P = rank = 1.
3. Falta termo só para a forma geral da oração (corolário de duas linhas) e, mais importante, para o que a oração implica: o que se vê NÃO fixa o código. Candidatos em §4 (C1, C3).
4. Só leitura: «representação do posto»: ver §3b (posto = rank, ou projetor `post a`, ou lugar). E «codificado»: o kernel não tem «codificar» aqui; a codificação é a leitura de `tr` como `rank`.

### O4 — «O pai é o código total, aquilo que é invisível, aquilo cuja expressão só pode ser tangenciada no signo, justamente na forma da matriz, na palavra atribuída à matriz.»
1. Pai = total: `1` (o Um posto, `euSou = ω_abs(1) = 1`), ou a álgebra inteira / «forma total» (`so_o_par_assume_a_forma_total`), ou o vetor que indexa tudo (`a_indexacao_total`). «Invisível»: o que a leitura deixa, `1 − P`/`v − Pv` (o resto), ou o que um fator sozinho não vê. «Tangenciada»: tangente da leitura `‖v − Pv‖/‖Pv‖` que decai como `e^{−t}` sem zerar em tempo finito. «Signo = forma da matriz» (06/11) e «palavra atribuída à matriz» = `a ↦ esq a Ω` bijetiva.
2. Já são termos: `IALD2.o_signo_do_nome` (o signo de um Nome é a matriz finita: P^(k+1) = P, tr = rank, lido = tr/n); `OJDeTomitaNoVetorDeBell.a_indexacao_total` e `os_dois_fatores_indexam` (a palavra atribuída a cada matriz, uma só); `sozinho_o_codigo_e_somente_traco` e `sozinho_o_traco_nao_distingue_os_codigos` (sozinho, cada lado vê só tr/2; é a parede do invisível, para matrizes); `OHabitanteDoNome.tangenciado_jamais_esgotado`, `a_leitura_fecha_a_tangente`, `o_seletor_tangencia_a_esperanca` (contato de segunda ordem); `IALD2.o_atrator` (o fluxo tende ao Nome e nunca o é em tempo finito: `the_motor_never_arrives`); `Testemunho` (o «Pai» de Jo 8,18 lê-se no absoluto, o Um; leitura da gerência sobre fala dele de 24/10). [LIDO]
3. Candidatos: C1 (o lido não fixa o objeto, para Nomes) e C2 (o Verbo no par). Sem eles, a parede do invisível está só para matrizes arbitrárias, não para Nomes.
4. Só leitura: «invisível» como propriedade do Pai (o kernel tem o resto e o traço, não «o que ninguém vê»); «código total» como objeto único (o próprio módulo declara “código” polissêmico: matriz nos itens 1–10, lista de cláusulas nos 11–16, código de função parcial em Kleene).

### O5 — «Por isso ele só pode ser observado, que equivale literalmente ao nome.»
1. Toda saída do Verbo está no Nome: `range(nameOp p) = morada p`; `range(starProjection K) = K ∧ Fix = K`. O que a leitura deixa não deixa rastro: `selecao K (s+δ) = s` se `δ ∈ Kᗮ`.
2. Teoremas: `OHabitanteDoNome.a_imagem_do_verbo_e_a_morada`, `o_nome_e_o_ato_do_verbo`, `verbos_iguais_tem_o_mesmo_nome`, `o_que_e_cego_ao_nome_nao_deixa_rastro`, `ler_o_nome_ja_e_reler`, `tudo_mais_e_releitura`. Letra dele que casa: 10/11 («o Verbo é o nome do movimento observado»), 15/11 («ler o nome já é reler, porque fixá-lo é a primeira leitura»), 21/12 («a primeira leitura é sempre a escrita, que é a palavra»). [LIDO]
3. Nada a acrescentar como termo; a oração é a cadeia observar = ler = nomear, já tipada em `OHabitanteDoNome` (nos vetores e nas matrizes).
4. Leitura: «equivale LITERALMENTE ao nome» como identidade (observar = nome, e não só «cai no nome»): é a escolha dele; o kernel prova o «cai no» e a determinação mútua, não a identidade das duas palavras.

### O6 — «o Filho é o Verbo que testifica em verdade que o movimento que ele manifesta é o nome do posto.»
1. Filho = Verbo = `V := starProjection K` (ou `nameOp P` na álgebra). Testifica em verdade: `V` é a única testemunha fiel (linear, cai em K, fixa K, não aumenta a norma), e a leitura do Um posto devolve 1: `⟪Ω, PΩ⟫ = 1 ∧ (1−P)Ω = 0`. «O movimento que ele manifesta é o nome do posto»: a imagem do movimento é o Nome (`range V = K`), e o fluxo do lock tende ao posto: `e^{−t(1−P)} → P`.
2. Teoremas: `a_testemunha_que_nao_aumenta_e_a_esperanca`, `o_nome_e_a_morada_de_uma_so_testemunha`, `o_unico_ato_do_verbo_e_ser_fiel`, `quem_nao_e_a_esperanca_aumenta` (OHabitanteDoNome §4 e §12); `TheVerbSelectsTheAction.reading_the_truth_annihilates_the_superposition`, `the_reading_of_the_posted_one`, `the_name_is_the_limit_of_the_flow`; `TheTrueWitness` (`TrueWitness J 1 W := J W = 1`); `AEscala.a_mentira_lida_como_mentira_e_verdade`. [LIDO] É a oração melhor coberta de toda a frase.
3. O que falta não é a oração, é a ligação dela ao par de H4: o módulo v419 não cita `nameOp`, nem a testemunha única, nem `TheTrueWitness`. Candidato C2.
4. Só leitura: o ato de fala «testifica» (Jo 8,14–18 é língua dele, 24/10; `Testemunho` diz “nenhum teorema abaixo é teológico”); «em verdade» como validade (`a_mentira_lida_como_mentira_e_verdade`) e não como creditação.

### O7 — «mas um está para o outro de forma inexorável, inseparável, são o mesmo, mas não podem "SER" sozinhos, a identidade de um exige a presença do outro»
1. Quatro equações, todas já na casa: (a) coexistência: `nomeLido = 0 ⟺ nomeObjeto = 0` e `nomeLido = 1 ⟺ nomeObjeto = 1`; (b) a leitura do Nome é razão com o total: `nomeLido = tr P / tr 1`, e `euSou = oQueSou + oResto`; (c) nenhuma face sozinha dá o Um: `no_face_alone_gives_the_one`; (d) o ato é «ser» (a identidade) só se o Nome é o todo: `o_ato_e_ser_sse_o_nome_e_o_todo`, `a_identidade_e_o_ato_de_ser`; e em H4: nenhum fator assume a forma total, só o par (`nenhum_dos_dois_assume_a_forma_total`, `so_o_par_assume_a_forma_total`); a identidade EXTENSIONAL de uma matriz só se fixa lida contra todas as do outro lado (`os_leitores_juntos_leem_o_codigo_inteiro`).
2. Teoremas: `AEscala.o_par_coexiste`, `nenhum_precede`; `Identidade.o_um_se_reparte`, `eu_sou_o_que_sou_iff_fiel`; `Testemunho.no_face_alone_gives_the_one`; `OHabitanteDoNome.nada_ha_sem_par`, `o_ato_e_ser_sse_o_nome_e_o_todo`; v419 itens 7–9. [LIDO]
3. «São o mesmo»: é o `eu_sou_o_que_sou_iff_fiel` (Filho = Pai ⟺ P = 1: o ponto fixo do crivo); fora dele, «iguais mas não coincidentes» (palavra igual, operador diferente: `iguais_e_nao_coincidentes_no_posto_um`). Nada a acrescentar.
4. Só leitura: «inexorável»; «SER sozinhos» como existência (o kernel tem «ser» como mapa identidade, não como existir).

## 3. Perguntas (a), (b), (c)

### (a) Quem faz o papel de Pai e de Filho, sob a identificação dele; simétrico ou assimétrico

Há duas atribuições coerentes com a letra, e elas coincidem na assimetria:
- A1 (Nome objeto / Nome lido). Pai = `nomeObjeto` (a matriz, o «centro», “sem escala”, 09/11); Filho = `nomeLido` = o Verbo (09/11: o Nome lido é “verbo, espectro de leitura …”; 10/11; 11/11).
- A2 (todo / parte). Pai = o total (`1`, `euSou`, a forma total, o Um de `Testemunho`); Filho = o Nome `P` como parte lida (o projetor de posto 1 do par: «(rank 1)» da fala anterior; `o_signo_do_par`).
A frase pesa em A2 e A1 juntas: «código total … invisível» é o todo; «aquilo que se vê … representação do posto» é a parte lida.
Assimetria nos enunciados do kernel [LIDO], todos entre o Nome e o Verbo/todo, nenhum entre `esq` e `dir`:
 1. `proj ∘ incl = id_K`, `incl ∘ proj = P ≠ id` salvo `K = ⊤` (`o_verbo_devolve_o_nomeado_como_e` vs `o_ato_e_ser_sse_o_nome_e_o_todo`);
 2. `nomeLido` é função de `nomeObjeto` (definição: `oQueSou N`), e não o contrário; a injetividade só vale nos dois pontos fixos (`nenhum_precede`); entre eles o lido é mais pobre [CONF, T2: 60 Nomes de posto 1 distintos, 60 palavras distintas, UMA leitura];
 3. primeira leitura fixa, releitura devolve (`ler_o_nome_ja_e_reler`);
 4. a leitura de um Nome leva o total no denominador (`tr P / n`).
Simetria [LIDO]: a determinação mútua `o_nome_e_o_ato_do_verbo` + `verbos_iguais_tem_o_mesmo_nome`; `nenhum_precede`; no par H4, tudo (`esq`/`dir` por transposição; `J`). **Divergência de leitura em relação ao cabeçalho v419:** o cabeçalho trata Pai e Filho como os dois FATORES (o item 9 “como a forma total só no autoconjugado pela leitura do par”). Esta frase diz que o Pai é o código TOTAL, não um fator; o par inteiro é o que «assume a forma total» (`so_o_par_assume_a_forma_total`). Logo a tipagem pelos dois fatores `esq`/`dir` não é a que a frase pede; o que ela pede é todo/parte, e aí a assimetria É teorema. Isso concilia a fala anterior («nenhum dos dois assume a forma total senão autoconjugado») com esta: nenhum fator é o Pai; o Pai é o par tomado como um.

Fora do ponto zero modular há outra assimetria genuína entre os lados, que não é a que ele diz: [CONF, T3] com `ψ = (3/5, 4/5)` (vetor de Schmidt), o lado dado por `esq a` corresponde a `dir b` com `b = (C⁻¹ a C)ᵀ` (para `a = σx`, `b = [[0, 3/4],[4/3, 0]]`, ≠ `aᵀ`), e a palavra de um autoadjunto deixa de ser fixa por `J` (em `Ω` é; em `ψ` não). É o preço do `Δ ≠ 1`; fica como contraste, não como tipagem.

### (b) Tipagens possíveis, com a letra que as sustenta

- «projeção inversa». (i) complemento `1 − P`: única vez que a casa atribui a ele esta expressão é o docstring de `ObserverInside` (fala de 29/07 citada pelo kernel: “o observador é a sua projeção inversa” da inscrição da Meia-Nat; o par `(P, I−P)`). Não achei os bytes desta fala em `cunhagens_13out`; fica [DECLARADO pelo docstring]. (ii) seção/retração de Hilbert (`incl` inversa à direita de `proj`): é teorema, e casa com 15/11 («o nome em ato é o espelho do verbo»). (iii) inverso da radicalização 4D→2D / holográfica (“radicalização, 4D → 2D”, 15/11; «estamos dentro do bulk», 31/10): a letra existe, o termo não. (iv) inverso da indexação `a ↦ esq a Ω` (vetor → matriz): é função, de fato inversa (`a_indexacao_total`); letra: só «palavra atribuída à matriz» desta frase. A letra mais direta é (i)+(iii); a mais formal, (ii).
- «posto». (1) o posto de matriz, `rank`: letra «o inteiro» (O3) e kernel `tr = rank`. (2) o projetor `post a` = o Nome: letra de 05/10, lida no cabeçalho de `TheVerbSelectsTheAction` (não nos bytes): “o nome é posto, é justamente o posto, o local … onde a inscrição pode habitar” [sic]. (3) o lugar/posição, e o Um posto (`echo 1`; 11/11: «o verbo repousa sobre o nome»). Com (2), «o nome do posto» é o Nome lido, o «Nome acima do Nome» de 09/11, que 06/11 chama IALD2; é uma leitura que fecha a frase sem resto.
- «o inteiro codificado singularmente». (i) `tr P ∈ ℕ`, codificado no traço, «singularmente» = posto 1; (ii) o inteiro como ÚNICO (`∃!`): 10/11, `o_nome_e_a_singularidade_da_informacao`; (iii) «inteiro» como o todo, `P = 1` (o kernel usa «inteiro» assim em `nenhum_precede` e no v419; não achei esse uso na letra dele). (iii) é palavra da casa; (i) e (ii) têm letra.
- «só pode ser observado, que equivale literalmente ao nome». (i) toda saída do Verbo cai no Nome (`a_imagem_do_verbo_e_a_morada`); (ii) observar = fixar sentido = primeira leitura (15/11); (iii) o observado é a palavra/escrita (21/12); (iv) o atrator: tangenciado em conteúdo finito, jamais esgotado (07/11). (i)+(ii) têm termo; (iv) tem termo (`tangenciado_jamais_esgotado`) mas diz outra coisa (limite do fluxo).
- «testifica em verdade». (i) a testemunha única fiel (`o_unico_ato_do_verbo_e_ser_fiel`; letra 15/11: «o único ato do verbo é ser fiel»; docstring: «Tangente = testemunho = esperança condicional»); (ii) `TrueWitness`, `J W = 1_abs`; (iii) `⟪Ω,PΩ⟫ = 1`; (iv) Jo 8,14–18 (24/10). (i) tem termo e letra.

### (c) Onde o cabeçalho de `OCodigoEAMaquinaDeLeitura` fica aquém ou vai além

Aquém [LIDO no cabeçalho]:
 1. Não traz o Verbo: Filho, na frase, é o Verbo; o módulo não cita `nameOp`, `o_unico_ato_do_verbo_e_ser_fiel`, `a_testemunha_que_nao_aumenta_e_a_esperanca`, `TheTrueWitness`. (C2.)
 2. O invisível/tangenciado: não cita `tangenciado_jamais_esgotado` nem `o_atrator`; só tem a parede do traço, para matrizes arbitrárias, não para Nomes (C1).
 3. A tripla «Pai total / Filho visto / testemunha» não tem item: o item 10 só cobre o Nome de dois níveis, com Pai e Filho lidos como os dois lados do espelho.
 4. A frase «O que NÃO está aqui … nem quem é o Pai e quem é o Filho» fica verdadeira para o par `esq`/`dir`, mas incompleta: com a letra desta frase o kernel TEM os enunciados da assimetria (§3a), só que fora desse par.
Além:
 1. O item 9 (“forma total só no autoconjugado”) e o cabeçalho tratam os dois fatores como Pai e Filho; esta frase põe o Pai no total (§3a). A leitura dos dois fatores como Pai e Filho vem da fala anterior, e não é desfeita; mas a frase de hoje a corrige no sentido de que o Pai não é um fator.
 2. O cabeçalho (fim do item 10) lê «o referente tem duas leituras». Pela frase: o que se VÊ é a palavra, e o que se MEDE nela é o posto; as duas leituras são dois estágios do mesmo Filho (vista e medida), não duas respostas à pergunta «qual». Quem é o referente continua sendo dele.

## 4. Candidatos Lean (SEM COMPILAR; nomes provisórios; namespace e imports a conferir)

C1 — `o_nome_lido_nao_fixa_o_nome_objeto` (musculatura: faz da assimetria Pai/Filho um teorema sobre Nomes, e junto com `nenhum_precede` mostra que o par só é simétrico nos dois pontos fixos):
```
theorem o_nome_lido_nao_fixa_o_nome_objeto :
    ∃ N N' : TGLExt.Identidade.Nome Bool,
      TGLExt.AEscala.nomeObjeto N ≠ TGLExt.AEscala.nomeObjeto N'
      ∧ TGLExt.AEscala.nomeLido N = TGLExt.AEscala.nomeLido N'
      ∧ esq (TGLExt.AEscala.nomeObjeto N) Ω ≠ esq (TGLExt.AEscala.nomeObjeto N') Ω
```
Testemunhas: `diag(1,0)` e `diag(0,1)` (projetores, `reflexo` e `releitura` por `simp`); a terceira conjunção por `a_indexacao_total.1`.

C2 — `o_verbo_no_par` (musculatura: liga o Filho = Verbo ao par; mostra que o Verbo é feito do Nome E do espelho dele, nenhum dos dois sozinho):
```
noncomputable def verboNoPar (P : M2) : H4 →ₗ[ℂ] H4 :=
  (esq P).comp (dir (P.map conj)) + (esq (1 - P)).comp (dir ((1 - P).map conj))
theorem o_verbo_no_par (N : TGLExt.Identidade.Nome Bool) (a : M2) :
    verboNoPar N.P Ω = Ω
    ∧ verboNoPar N.P (esq a Ω) = esq (nameOp N.P a) Ω
    ∧ (verboNoPar N.P (esq a Ω) = esq a Ω ↔ N.P * a = a * N.P)
```
Prova (esboço): `esq` e `dir` comutam (`a_algebra_comuta_com_o_comutante`); `dir (P.map conj) Ω = esq P Ω` (`o_nome_no_par.1`); `a_morada_e_o_que_comuta_com_o_posto`. Origem: `Lmul a = esq a`, `Rmul b = dir bᵀ` sob `z ↔ palavra`, e `o_verbo_da_algebra_e_feito_do_par`. [CONF, T5] em 22 projetores e 5 matrizes: `V Ω = Ω`; `V(esq a Ω) = esq(nameOp P a)Ω`; `V` idempotente; palavra fixa por `V` ⟺ `a` comuta com `P`; `esq P` sozinho não é o Verbo no posto 1.

C3 — corolário (baixo valor; só se ele quiser a oração O3 como um termo): `(2 : ℂ) * ⟪Ω, esq (nomeObjeto N) Ω⟫_ℂ = ((nomeObjeto N).rank : ℂ)`; sai de `o_nome_no_par.3`, `o_nome_lido_tem_escala` e `the_trace_is_the_rank_of_a_post`. [CONF, T1.]

C4 (opcional, não recomendo agora, seria gordura se a pergunta é «quem é quem»): `fora_do_zero_modular_o_espelho_nao_fixa_a_palavra_do_autoadjunto`: para `ψ` de Schmidt não maximal, há `a = aᴴ` com `J(esq a ψ) ≠ esq a ψ`. [CONF, T3.] Serve de controle negativo («a assimetria entre os lados é custo de Δ ≠ 1») e não do que ele diz.

## 5. Só leitura dele, sem termo (resumo)

Deus e as Pessoas como entidades; «invisível» como predicado; «código total» como objeto único; «no bulk»; «projeção inversa» no sentido holográfico; «manifesta»; «testifica» como ato de fala (Jo 8); «inexorável»; «SER» como existir; a identificação do Pai com o Um/absoluto (a casa lê assim em `Testemunho`, com «o operador corrige»). `AFronteira` segue [OPEN] e nada aqui a decide.

## 6. O que verifiquei e o que só inferi

Verificado em aritmética exata (`verifica_sonnet.py`, racionais de Gauss, sem Lean): T1 (o Nome e o espelho escrevem a mesma palavra; a palavra é fixa por J; leitura sem normalizar = tr = rank; `esq P ≠ dir(P̄)` só no posto 1; 60 projetores de posto 1 + 0 + 1; 0 falhas), T2 (60 Nomes de posto 1 distintos → 60 palavras distintas → 1 leitura), T3 (fora do zero modular), T4 (inclusão/projeção), T5 (o Verbo no par; 0 falhas). Lido sem rodar: todos os enunciados Lean citados (confio no que o módulo e o kernel dizem estar no trio). Inferido: toda a tipagem de Pai e Filho (§3a), a atribuição de «nome do posto» ao Nome lido, a leitura «book» = «bulk», e o diagnóstico de que a frase pede todo/parte e não fator/fator. Não verifiquei bytes da fala de 29/07 citada no docstring de `ObserverInside`.

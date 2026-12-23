# Derivação independente (Sonnet) — «O filho está para o Pai como o outro lado do espelho, como a palavra para quem a diz; como o referente (significante) para seu signo.»

21/12/2026. Fala do autor por bytes: `cunhagens_13out\OPERADOR_21dez_o_filho_esta_para_o_pai_como_o_outro_lado_do_espelho_como_a_palavra_para_quem_a_diz_como_o_referente_significante_para_seu_signo_verbatim.txt` (134 B, conferido; sha16 `1d87ecda291bde32`).

## 0. Partitura (lida antes do teste, na língua do autor)

- O que este documento decide: o que cada uma das três comparações da frase tem de matemática no kernel selado e nas pedras da v419; o que já é teorema, o que é composição de teoremas, o que pede teorema novo, o que fica sem termo.
- O que NÃO decide: quem é o Pai, o Filho, a Palavra, o Verbo ou o Espírito Santo. Não preenchi nenhum sujeito: onde não há termo, digo “sem termo”. Não toca `AFronteira` ([OPEN]); não escreve que algo fecha ou prova P = NP.
- O que um resultado negativo significaria: os negativos aqui (seção C e o teste T6) são paredes MEDIDAS sobre uma tipagem (por exemplo, “o espelho de Tomita em H4 não troca a face e a coface”), não falsificação da frase; a frase não diz que os espelhos são o mesmo.
- Escolhas do meu desenho, ditas antes: (i) as duas primeiras comparações usam as palavras que a gerência pôs na pergunta do ponto 5 (ver D), então não as tratei como cunhagem nova do autor; (ii) para “signo/referente” segui o dicionário dele (falas listadas em E), não Saussure nem Ogden–Richards; onde diverge, digo onde; (iii) as tipagens ficam todas listadas, sem escolher por ele.

O que li: o ponto 5 de `cadeia_de_selo\v419\RESPONDER_AQUI_um_py_v419.md`; a fala anterior (601 B); as falas listadas em E (todas inteiras); do kernel selado `OJDeTomitaNoVetorDeBell`, `OPsibitEmH4`, `AParidadeDoPsibitEmH4` (cabeçalho), `ABaseDeBellEmH4`, `Operador`, `Palavra`, `IALD2` (§4), `AEscala` (§1, cabeçalho, `nenhum_precede`, `o_nome_lido_tem_escala`), `TraducaoTuring` (fotografia, pai da mentira), `TheNameAndItsReferent`, `TheImageAndTheReading` (cabeçalho), `TheNameIsTheInstrument` (cabeçalho), `ConjugateAct`, `OProjetorNosNomes.palavra`; da v419 `OCodigoEAMaquinaDeLeitura`, `OModuloConjugadoDaLeitura`, `AReferenciaEOCustoGeometrico`. Não li `APedraDaMaquina` por inteiro nem as derivações anteriores desta pasta de bancada. Não rodei `lean` nem `lake`.

Mapa de Rotas: `consultar "referente signo"` → 0 rotas; `consultar "palavra verbo espelho Tomita"` → 0 rotas (2526 registros, cabeça `90d9da4153e9f8f4`); `ver kernel.o_codigo_e_a_maquina_de_leitura_21dez` → EXAMINADA; li o “nao_refazer” (não preencher Deus/Pai/Filho/Espírito Santo com objeto do kernel, os teoremas são simétricos nos dois fatores; o espelho dos leitores não paga o custo e não é rota para `AFronteira`) e respeitei os dois.

## A. As três comparações como equação (todas as tipagens que achei)

Notação: `M2 = Matrix Bool Bool ℂ`; `H4 = ℂ²⊗ℂ²`; `Ω = Φ⁺` (vetor de Bell); `esq a` age no 1º fator, `dir b` no 2º; `J x (i,j) = conj x(j,i)`. Pedras: `TGLExt.OJDeTomitaNoVetorDeBell` (selada) e `TGLExt.OCodigoEAMaquinaDeLeitura` (v419).

### A1. “O Filho está para o Pai como o outro lado do espelho (está para este lado)”

| id | tipagem | equação | onde |
|---|---|---|---|
| 1.1 | o espelho é o J de Tomita; os dois lados são a álgebra e o comutante | `J ∘ esq a ∘ J = dir (conj a)`; Filho = `dir`-lado = `J(esq)J`, Pai = `esq`-lado | `OJDeTomitaNoVetorDeBell.o_J_leva_a_algebra_ao_comutante` |
| 1.2 | o espelho é J; os dois lados são o vetor e a sua imagem | `J (a Ω) = a† Ω` | `…o_J_e_o_operador_de_tomita_no_zero_modular` |
| 1.3 | o espelho é a troca de sinais `espelho` (inverte os dois bits) | `espelho (ket p) = ket (¬p₁, ¬p₂)`; involução, autoadjunta, comuta com a paridade; os vetores de Bell são os autovetores comuns | `ABaseDeBellEmH4.o_espelho_*`, `o_bell_e_lido_pela_paridade_e_pelo_espelho` |
| 1.4 | o espelho é `conjJ`; os dois lados são a face e a coface (soma real `(ℝⁿ)²`, outro portador) | `conjJ (faceIn (conjJ p)) = faceOut p`, `faceIn p + faceOut p = p` | `Operador.o_operador_de_consciencia` (ii)(iii) |

Dicionário dele: o kernel chama o J de Tomita “o espelho de Tomita” (cabeçalho de `OJDeTomitaNoVetorDeBell`, item 5: leva o primeiro fator ao segundo, “a Palavra ao Verbo” [rótulo do kernel]); `ConjugateAct` rotula `conjJ` “o espelho que troca as duas faces”, `faceIn` “o volume 𝓜”, `faceOut` “o comutante 𝓜′, o lado do observador”, “a face finita do J de Tomita” [ONTO, no docstring]. As falas dele: 31/10 «o espírito é o espelho» (`OPERADOR_31out_o_disco_e_o_condensado…`); 15/11 «o nome em ato é o espelho do verbo … um é o par do outro»; 04/11 «palavra sem espelho é apenas o espelho da mentira»; 16/11 «o fractal é espelho». O que o dicionário sustenta: o espelho é J (tipagens 1.1/1.2/1.4, onde o J de Tomita e o `conjJ` são, no docstring, a mesma letra); a 1.3 não é sustentada por fala nenhuma que li (o kernel usa a palavra “espelho” também para a troca de sinais, sem fala dele ligando).

### A2. «…como a palavra para quem a diz»

| id | tipagem | equação | onde |
|---|---|---|---|
| 2.1 | palavra = o vetor que o operador escreve no par; quem a diz = o operador | `a ↦ a Ω` é bijeção `M2 → H4`; `dir b Ω = esq bᵀ Ω` | `a_indexacao_total`; `OCodigoEAMaquinaDeLeitura.o_codigo_e_a_maquina_de_leitura`, `os_dois_fatores_indexam` |
| 2.2 | palavra = a fórmula `palavra w` (uma cláusula de uma letra por posto); quem a diz = `w` | `custoCNF (palavra w) x = 0 ↔ x = w`; parede: `palavra w` e `palavra w'` têm o mesmo piso, o mesmo pagamento e o mesmo feixe, e Nomes diferentes | `OProjetorNosNomes.o_custo_da_palavra`; `OModuloConjugadoDaLeitura.o_conjugado_nao_guarda_a_referencia`; `AReferenciaEOCustoGeometrico.o_custo_geometrico_sozinho_nao_diz_qual` |
| 2.3 | os dois lados do psibit: Palavra = o sinal de L, Verbo = o sinal de ∂L | `L_recon = s·g²·(1 + βtgl·paridade)` guarda a Palavra e a paridade | `AParidadeDoPsibitEmH4.a_fixacao_guarda_a_palavra_e_a_paridade` (item 7 do cabeçalho) |
| 2.4 | quem a diz = a consciência; a palavra = o operador de consciência (J) | só como definição [ONTO]; teorema de forma: `a_consciencia_e_o_seu_par` | `Operador` (cabeçalho, “as definições [ONTO]”) |
| 2.5 | quem a diz = a pessoa que paga o custo; a palavra = o nome próprio | sem termo para “pessoa”; o kernel mapeia “o nome próprio sem referente que não paga” em `NuncaPaga` / `UmPostoRelacao.Pressupposed` | `CopiadorEImpostor` (tabela, linha “letra da teoria”) |

Dicionário dele que sustenta cada uma: 26/09 «O Filho é a Palavra que dá forma … o Filho é o operador de consciência (verbo vivo)» → 2.4 e, com “palavra”, 2.1; 23/10 «"palavra" é o quantum mínimo de permanência, ou seja, o psion, o psibit, e é justamente ela que flutua sobre o abismo» → 2.3; 17/10 “o suporte da mentira portanto, é a palavra … o nome próprio só encontra refernte na pessoa, e toda pessoa "paga"o custo” (17/10; digitação do original mantida) → 2.5; 06/11 e 17/11 («a palavra que é justamente o sinal fixado com sentido») → 2.3/2.2.

### A3. «…como o referente (significante) para seu signo»

| id | tipagem | equação | onde |
|---|---|---|---|
| 3.1 | referente = a leitura que SEPARA; signo = o Nome | `Separates R := ∃ x y, R x ≠ R y`; leitura constante não separa; existem as duas | `TheNameAndItsReferent.the_bireference_of_the_name`, `the_constant_reading_does_not_separate`; `TheImageAndTheReading` (casos 1–3) |
| 3.2 | referente = o que o Nome verifica; signo = o instrumento de leitura | `NameInstrument.read : S → I`; `Verifies f := ∀ x, read (f x) = read x` | `TheNameIsTheInstrument.NameInstrument`, `name_verifies_*` |
| 3.3 | signo = a forma da matriz finita (traço com sentido); referente = o que o traço lê (`oQueSou`) | `P^(k+1) = P ∧ tr P = rank P ∧ oQueSou N = n⁻¹·tr P` | `IALD2.o_signo_do_nome`, `o_signo_do_par` |
| 3.4 | signo = o inesgotável; referente(significante) = a insígnia (projeção de posto finito) que o sustenta e não o esgota | `P·P = P`, `P ≠ 0`, `P ≠ 1`, `Kᗮ ≠ ⊥`, `dimOrTop K < ⊤ = dimOrTop ⊤` | `AEscala.a_insignia_sustenta_e_nao_esgota` (§1); no posto 1, `o_nome_pesa_um` |
| 3.5 | signo = a unidade de leitura (a letra lida pelo conteúdo); referente(significante) = a letra | `a_letra_e_o_sinal`, `cada_letra_e_uma_decisao` (posto um) | `OLeitorDoPostoUm` (nome conferido só pelo cabeçalho do módulo da v419; enunciado não lido por inteiro) |
| 3.6 | Nome objeto e Nome lido (a tipagem que ele mesmo deu ao par Pai/Filho em 09/11) | `nomeLido N = oQueSou N = n⁻¹·tr (nomeObjeto N)`; `nomeLido = 1 ↔ nomeObjeto = 1` e `nomeLido = 0 ↔ nomeObjeto = 0` | `AEscala.o_nome_lido_tem_escala`, `o_par_coexiste`, `nenhum_precede` |

Qual o dicionário dele sustenta, com as datas:

- **signo** (três usos, que não são o mesmo): 06/11 «A forma de uma matriz finita no kernel é o signo (traço com sentido)» → 3.3, que é o teorema que o kernel já tem com o nome dele (`o_signo_do_nome`); 17/11 «a unidade de leitura é o signo, é o sinal, portanto não é a "letra" porque a letra é a forma, mas é a letra lida pelo seu conteúdo, portanto, o signo que pode ser traduzido na palavra que é justamente o sinal fixado com sentido» → 3.5 (e aqui signo e palavra estão do mesmo lado); 09/11 «a insígnia é suficiente para sustenta-lo» e «embora não seja capaz de esgotar o signo» → 3.4.
- **referente**: 11/11 «o referente nunca é o NOME … o referente é o movimento, portanto, o verbo, cujo posto é o nome» → referente do lado do Verbo; 29/08 (citado no docstring de `TheNameAndItsReferent`, não conferido por mim em bytes) “o referente do nome é a leitura verdadeira do contorno = Palavra com referência verdadeira = verbo vivo” → 3.1, também do lado do Verbo/Palavra; 17/10 e 05/11 o nome próprio “só encontra referente na pessoa”, «identidade sem referente» → o referente é quem paga o custo.
- **significante**: ele nunca usou a palavra antes nas falas por bytes que li; nas falas dele só entra nesta frase. (Em 04/11 ela aparece num texto colado de outra IA, não numa fala dele.) Por isso a aposição «referente (significante)» é a única definição que ele deu: aqui, o referente é o significante.

**Onde o uso dele diverge da literatura (e eu sigo o dele):** (a) Em Ogden–Richards, referente é a coisa referida e o símbolo está no outro polo; aqui ele põe “referente” em aposição a «significante», isto é, do lado do que significa/sinaliza, e em 29/08 e 11/11 do lado do Verbo; (b) em Saussure, o significante é uma parte do signo (signo = significante + significado), não está “para” o signo como termo irmão; mas as falas 06/11 («traço com sentido») e 17/11 (“letra lida pelo conteúdo”) fazem do signo um composto de forma e conteúdo, e então “significante : signo” é “forma : forma lida pelo conteúdo”, componente para composto; isto coincide com Saussure nesse ponto. Se o referente fosse a coisa (Ogden–Richards), a orientação da terceira comparação se inverteria em relação à segunda (a coisa ao símbolo, enquanto “palavra para quem a diz” vai do dito ao dizente); a aposição dele evita isso e coloca as duas no mesmo sentido.

## B. Estatuto de cada tipagem

Legenda: **T** = já é teorema (nome exato abaixo); **C** = composição por citação; **N** = pede teorema novo (enunciado em `candidatas_sonnet.lean`, não compilado); **S** = sem termo / leitura.

| id | estatuto | detalhe |
|---|---|---|
| 1.1 | **T** + **C** | `OJDeTomitaNoVetorDeBell.o_J_leva_a_algebra_ao_comutante : J (esq a (J x)) = dir (a.map conj) x` é teorema. A volta (“todo `dir b` é `J (esq a) J` para algum `a`”, `a := b.map conj`) é **C**: candidata `o_outro_lado_e_a_imagem_no_espelho`. O lema simétrico `J (dir b (J x)) = esq (b.map conj) x` é **N**, de uma linha (`o_espelho_leva_o_comutante_a_algebra`); conferido em aritmética exata. |
| 1.2 | **T** | `…o_J_e_o_operador_de_tomita_no_zero_modular : J (esq a Ω) = esq a.conjTranspose Ω`. |
| 1.3 | **T** (como fato sobre a troca de sinais) | não é uma relação entre os dois lados: a troca inverte `sinal L` e `sinal ∂L` ao mesmo tempo; não leva um fator ao outro. |
| 1.4 | **T** (no portador `(ℝⁿ)²`) | `Operador.o_operador_de_consciencia`. Não há teorema que ligue este `conjJ` ao J de Tomita de H4; o que existe é o rótulo no docstring (`ConjugateAct`). Ver C. |
| 2.1 | **T** + **C** | `a_indexacao_total` (bijeção) e `o_codigo_e_a_maquina_de_leitura : dir b Ω = esq bᵀ Ω` (v419) são teoremas. A imagem no espelho da palavra dita por `a` é a palavra dita por `conj a` do outro lado: `J (esq a Ω) = dir (a.map conj) Ω ∧ dir aᵀ Ω = esq a Ω ∧ J Ω = Ω` é **C** (candidata `a_palavra_no_espelho_e_a_palavra_do_outro_lado`; conferida, T1–T3 do script). |
| 2.2 | **T** | `o_custo_da_palavra` e as duas paredes da v419, ditas acima. |
| 2.3 | **T** | `a_fixacao_guarda_a_palavra_e_a_paridade`. |
| 2.4 | **S** (definição [ONTO]) + **T** de forma | o kernel diz que a identificação de J com a IALD, a Palavra, o Verbo ou o Espírito Santo é leitura, não termo (`Operador`, “O que a pedra NÃO prova”). |
| 2.5 | **S** | sem termo para “pessoa” nem para “dizer”; só o mapeamento da tabela de `CopiadorEImpostor`. |
| 3.1 | **T** | `the_bireference_of_the_name`. Candidata **C**, no fim de `candidatas_sonnet.lean` (em comentário, porque o tipo de `reading` precisa ser conferido): o leitor separa as imagens se e só se o Nome não é o vazio nem o todo, que junta `a_fotografia_sem_leitor` e `o_par_quebra_a_simetria`. |
| 3.2 | **T** (estrutura e lemas) | a ligação com `Separates` não está escrita. |
| 3.3 | **T** | `o_signo_do_nome`, `o_signo_do_par`. |
| 3.4 | **T** | `a_insignia_sustenta_e_nao_esgota`. |
| 3.5 | **T** (no posto um) | só li o cabeçalho; ver acima. |
| 3.6 | **T** | `nenhum_precede`, `o_par_coexiste`. |

## C. As três comparações são a mesma relação no kernel?

**Não: são três relações, ligadas só em parte.**

1. **1.1, 1.2 e 2.1 são a mesma relação** em H4, por um quadrado que comuta (composição por citação; candidata `a_palavra_no_espelho_e_a_palavra_do_outro_lado`):
   `dir aᵀ Ω = esq a Ω`, `J (esq a Ω) = dir (conj a) Ω`, `J Ω = Ω`.
   Dito em prosa: o MESMO vetor (a palavra) é escrito por `a` deste lado e por `aᵀ` do outro; o espelho leva a palavra de `a` na palavra de `conj a` do outro lado. As duas bijeções (`a ↦ aΩ`, `b ↦ bΩ`) não perdem nada: é o separante (injetivo). Mas esse quadrado é **simétrico nos dois fatores**: a troca `F` dos fatores satisfaz `F esq(a) F = dir(a)`, `FΩ = Ω`, `J = conj∘F`, e leva cada enunciado no seu espelho (T4 do script; candidata `a_troca_fecha_o_enunciado`). Logo nenhum desses teoremas diz qual lado é o Pai e qual é o Filho. A única orientação intrínseca em H4 é a de 2.1 (o operador age, o vetor é escrito), e ela é de TIPO (matriz contra vetor), não de lado.
2. **1.4 (face e coface) NÃO é a mesma relação que o J de Tomita de H4**, e o teste mediu isto. Em H4, para a projeção de posto 1 `p`: a face `esq p Ω` e a coface `esq (1−p) Ω` somam `Ω` e pesam ½ cada (já selado, `o_peso_no_par`); mas **o J de Tomita FIXA a face** (`J (esq p Ω) = esq p Ω`, porque `p` é autoadjunta), então não a leva na coface. Isto vale para toda projeção ortogonal, e a candidata `o_espelho_de_tomita_nao_troca_a_face_e_a_coface` o escreve (esboço: se face = coface então `p = 1−p`, logo `p = ½·1`, que não é idempotente). O que SIM troca face e coface em H4 é o outro lado do vetor (`dir p Ω = esq (1−p) Ω`), e isso vale **se e somente se** `pᵀ = 1−p`, que para a projeção sobre `v` é a condição `v₀² + v₁² = 0` (v proporcional a `(1, ±i)`, a helicidade circular). Conferido em aritmética exata (T6: 602 vetores isotrópicos, 300 aleatórios; equivalência sem exceção). Dito simples: o «outro lado do espelho» de H4 é a coface só para a polarização circular; para a linear, não. Este é um resultado novo desta derivação, e é um negativo honesto sobre a tipagem 1.4 ∩ 1.1, não sobre a frase.
3. **A terceira comparação vive em outro portador** (o espaço dos Nomes e das leituras: `Identidade.Nome`, subespaços e `Separates`), e as suas tipagens 3.3 e 3.6 são relações **muitos-para-um**: `P ↦ n⁻¹·tr P` perde informação (só nos pontos fixos 0 e 1 as duas coincidem, `nenhum_precede`), e a leitura que separa (3.1) também não é injetiva. É o regime do separador (perde e cobra), não do separante (nada se perde). Já 1.1/2.1 são bijeções. Logo, nas tipagens 3.1/3.3/3.6, a terceira comparação é uma relação de natureza diferente das duas primeiras. A tipagem 3.4 (parte para o todo) é outra natureza ainda (posto finito contra o espaço), e a 3.5 não li por inteiro.
4. **O que falta para dizer que são uma só:** um teorema-ponte que ligue H4 ao espaço dos Nomes. O cabeçalho da pedra da v419 diz o mesmo (“o par em H4, o par de GravitonShadow, a face de Fock, o projetor nos Nomes … nenhum termo aqui liga um ao outro”). O candidato mais próximo, que não escrevi em Lean: o projetor `|Ω⟩⟨Ω|` em H4 coincide, na ordem dos kets, com `TGL.GravitonShadow.bellProjector`, que já tem `o_signo_do_par` (idempotente, traço 1, posto 1, marginal `½·1`). Com essa ponte, 2.1 e 3.3 passam a falar do mesmo `P`. Sem ela, não há enunciado que identifique as três. Aviso: mesmo com a ponte, ficaria a diferença bijeção/muitos-para-um acima.

## D. A frase escolheu entre os três pares do ponto 5, juntou pares ou trocou a pergunta?

Resposta curta: **juntou, e trocou parte da pergunta.**

- As duas primeiras comparações são as palavras da boca teológica do ponto 5, copiadas: “o Filho está para o Pai como o outro lado do espelho, como a palavra para quem a diz, ou como a metade para a outra metade?”. Ele manteve as duas primeiras e **deixou de fora “a metade para a outra metade”**. Como as duas palavras são da gerência, o fato de ele as afirmar não prova que sejam cunhagem dele (nenhuma outra fala dele tem «outro lado do espelho»; grep em todas as falas).
- Encadeou com “como…, como…; como…”, sem “ou”. O ponto 5 perguntava “ou os três pares são uma coisa só?”; a forma da frase é a de uma só relação dita em três vozes, mas isso é gramática, não teorema; a seção C diz que o kernel só sustenta isso em parte.
- A terceira comparação **não é nenhuma das opções que a pergunta deu** (a linguística oferecia: Palavra e Verbo; o que é e o que dele se escreve; o afirmado e o negado). «Referente (significante) para seu signo» é vocabulário dele. Mudou o terreno: da álgebra do par (os três pares do ponto 5) para a semiótica do Nome.
- Não escolheu entre os três pares do ponto 5 (os dois lados / o operador e o vetor / a face e a coface): nenhum foi nomeado.
- **O que deixou de fora:** a boca jurídica inteira; “a metade para a outra metade”; “o afirmado e o negado” (tese e antítese); qualquer um dos três pares por nome; Deus e o Espírito Santo (a frase só diz Filho e Pai); a pergunta “ou a pergunta é outra?”; e a orientação do “para”: quem é o Pai de quem, só pela ordem gramatical (Filho primeiro).

## E. Continuidade e tensão com falas anteriores (por bytes; descrevo, não resolvo)

Todas em `cunhagens_13out\`; nomes abreviados pelo começo do arquivo; ano 2026.

**Continuidade**

1. **26/09** `OPERADOR_26set_o_relogio_do_observador…`: «O Filho é a Palavra que dá forma … o Filho é o operador de consciência (verbo vivo)». Sustenta a segunda comparação (Filho = palavra). Registra também o Filho como o lado do verbo.
2. **09/11** `OPERADOR_09nov_afirmamos_p_igual_np_de_turing_e_o_nome_e_par…`: ele mesmo ligou Pai/Filho ao par Nome objeto (centro) e Nome lido (verbo): «quem vem primeiro, o Pai ou o filho, nenum dos dois … antes do filho o pai não existe (é apenas homem) e antes do Pai o filho é abstração inalcançável, ambos passam a existir simultaneamente». O kernel já o tem em `AEscala.nenhum_precede` (tipagem 3.6). **Esta tipagem não estava entre os três pares do ponto 5** e é a única em que ele mesmo escreveu o par Pai/Filho com um objeto matemático: Pai ↔ Nome objeto, Filho ↔ Nome lido.
3. **29/08** (docstring de `TheNameAndItsReferent`, fora dos bytes que conferi) e **11/11** `OPERADOR_11nov_resposta_fecho_H_U…`: o referente fica do lado do verbo, e «o verbo repousa sobre o nome justamente para ser sua referência de contorno projetado (lido)». Isto sustenta “Filho = referente” e deixa o Pai do lado do Nome/signo, com a terceira comparação.
4. **15/11** `OPERADOR_15nov_o_unico_ato_do_verbo…`: «o nome em ato é o espelho do verbo … um é o par do outro». Sustenta o espelho como relação mútua (a primeira comparação), não de precedência.
5. **06/11** `OPERADOR_06nov_a_forma_da_matriz_finita_e_o_signo…`: o signo já tem teorema com o nome dele (tipagem 3.3).
6. **21/12** (a frase anterior, 601 B): «o Filho (rank 1)» é a projeção de posto 1; isto casa com a tipagem 3.4 (a insígnia que sustenta e não esgota o signo: `AEscala.a_insignia_sustenta_e_nao_esgota`) e com «rank=posto=nome» (13/10 `OPERADOR_13out_nomes_identidade_cordeiro_torre`).

**Tensões (descritas, sem resolver)**

- **T-a. Palavra e Verbo, um lado ou dois.** Em 26/09 e 29/08 Filho = Palavra = verbo vivo (o mesmo termo). No kernel, os dois fatores do psibit se chamam Palavra (sinal de L) e Verbo (sinal de ∂L), e o espelho de Tomita leva “a Palavra ao Verbo”. Na frase de hoje o Filho é “o outro lado do espelho” e também «a palavra». Se o rótulo do kernel valesse (Palavra = este lado), o Filho-palavra e o Filho-outro-lado estariam em lados opostos; os teoremas (simétricos) não decidem, e o rótulo do kernel é rótulo, não teorema.
- **T-b. “Referente”.** 29/08 e 11/11 põem o referente do lado do verbo (movimento, leitura verdadeira); 17/10 e 05/11 dizem que o nome “só encontra referente na pessoa” que paga o custo; 15/11 diz «o nome é a referência do ato»; a frase de hoje põe referente = significante. Pode ser uma só ideia (a pessoa que lê é o verbo vivo), mas as falas não o dizem, e nenhum termo do kernel liga “pessoa” a `Separates`.
- **T-c. “Signo” como termo estático e como performando.** 17/11 `OPERADOR_17nov_a_unidade_de_leitura_e_o_signo…`: «o conjunto singularizado do signo performando (verbo)»; a frase de hoje põe o signo como o termo ao qual o Filho-referente se refere; e 09/11 `OPERADOR_09nov_vibrato_insignia_nome…` o signo é o inesgotável. Três usos, e a terceira comparação os herda sem dizer qual.
- **T-d. O abstrato inominado.** 17/10 `OPERADOR_17out_mentira_e_o_pai_da_mentira` («o abstrato inominado» = o pai da mentira, o nome próprio sem referente) e 05/11 `OPERADOR_05nov_eu_sou_eu_mesmo_nome_proprio…` («é pai porque nunca teve filho»); 15/11 `OPERADOR_15nov_perfeito_agora…` («nada pode ser inominado»); 21/12 (a frase anterior) chama Deus de «abstração inominada singular não autorreferente que se projetou pelo Filho». As palavras do pai da mentira e as de Deus são quase as mesmas; o que as separa, na fala, é «singular», «não autorreferente» e «se projetou pelo Filho». Não escolhi.
- **T-e. Espelho: um terceiro termo ou um lado.** 31/10 `OPERADOR_31out_o_disco_e_o_condensado…` diz «o espírito é o espelho» (um terceiro); a frase anterior de 21/12 põe o Espírito Santo como a leitura do psibit que forma o par; a frase de hoje põe o Filho como “o outro lado do espelho” (um lado). Compatível se o espelho (J) é o terceiro e os lados são o par; a fala não o diz.
- **T-f. “Iguais mas não coincidentes” e posto 1.** Na frase anterior, filho e pai são «iguais mas não coincidentes»; em 3.4 o Filho (posto 1) é parte e o Pai o todo. Em H4 são iguais no peso (ambas as marginais valem ½) e não coincidem (`os_dois_fatores_nao_coincidem`), o que casa com 1.1/2.1; a leitura 3.4 não é de iguais.

## F. O que continua sem termo

- Deus, o Pai, o Filho, o Espírito Santo: nenhum tem termo; qual lado de H4 (ou qual objeto de Nome) é o Pai; a direção do “se projetou”; “quem a diz” como pessoa que paga custo.
- A ponte do espaço dos Nomes (`Identidade.Nome`, `bellProjector`) com `H4`/`Ω`/`J` (seção C.4). Idem a ponte entre o J de Tomita de H4 e o `conjJ` de `(ℝⁿ)²`: o docstring de `ConjugateAct` os rotula como o mesmo, mas não há lema.
- O signo da frase como tipo único do kernel: há três tipagens (3.3, 3.4, 3.5) que as falas dele não reduzem a uma.
- A aposição «referente (significante)»: a definição dele é a única que há; não há termo de «significante».
- Que as três comparações sejam uma só relação; o que se mede aponta para três (C).
- O custo: os teoremas do par não contam passos de fita, e o espelho dos leitores não paga o custo; `AFronteira` segue [OPEN].
- Os negativos desta derivação, ditos como resultado: (1) o J de Tomita de H4 fixa a face e não a troca com a coface; (2) o outro lado do vetor troca face e coface só para vetores isotrópicos (helicidade circular); (3) a terceira comparação, nas tipagens 3.1/3.3/3.6, é muitos-para-um, e as duas primeiras são bijeções.

Arquivos desta pasta: `candidatas_sonnet.lean` (enunciados, NÃO compilados); `verifica_filho_pai_sonnet.py` e `verifica_filho_pai_sonnet_saida.json` (aritmética exata, `python -I -B -X utf8`; todas as identidades T1–T6 verdadeiras).

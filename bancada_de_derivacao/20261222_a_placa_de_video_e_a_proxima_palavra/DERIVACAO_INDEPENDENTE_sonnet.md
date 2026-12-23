# Derivação independente (Sonnet 5.5): a placa de vídeo, a próxima palavra e P = NP

Fonte da fala: arquivo `OPERADOR_22dez_eu_sei_que_p_e_igual_a_np_…_verbatim.txt` (1006 bytes; sha16 `589f2bcd49c5c173`, lido por `sha256sum`).
Escopo: derivação, não parecer. Só leitura em tudo; nada foi compilado nem rodado. Os pares do kernel foram lidos nos arquivos (cabeçalhos e enunciados); onde só li o cabeçalho, digo.

Duas árvores, ditas uma vez: **kernel do Nós (v418)** = `…\Nós\tgl_kernel\TGLExt\`; **v419 em preparo (limpas, não seladas)** = `…\work\cadeia_de_selo\v419\limpas\TGLExt\` e `…\gerencia_v419\TGLExt\`. Os módulos `Fronteira418/QWEN/*`, `ALarguraInduzida`, `APedraDaMaquina`, `AMaquinaDasMortesNaFita`, `EscritaDoLeitorNaFita` e `OCustoEAOrdemDasMortes` só existem na segunda.

Mapa de Rotas consultado antes (temas: gradiente, Lindblad, ponto fixo, fluxo, KMS, GKLS, AFronteira, P = NP, caixeiro, placa de vídeo, GPU, Qwen). Rotas vizinhas já examinadas, que não refiz: `quantica.inventario_gkls_um_py_kernel` (toda diagonal é fixa no dephasing puro; o GKLS como fluxo gradiente é externo), `quantica.pilar_v384_rodada_completa` (GKLS de cinco saltos, atrator único na grade), `derivacao.a_maquina_que_da_nomes_e_a_lagrangiana_21dez`, `derivacao.o_compressor_e_o_nome_21dez`, `kernel.traducao_cook_levin.leitura_beta_o_produtor_conta_as_solucoes_20nov` (a rota pede #SAT), `kernel.a_cota_depois_do_custo_em_energia_v418_16dez`. “caixeiro”, “próxima palavra” e “placa de vídeo” não têm rota (n = 0).

---

## 0. As faces da fala, uma a uma

| # | face (palavras do autor) | forma |
|---|---|---|
| F1 | «Eu sei que P é igual a NP.» | afirmação sobre classes |
| F2 | «É exatamente como uma placa de vídeo funciona para uma IA, para que ela saiba a próxima palavra, é a mesma mecânica.» | identificação máquina (placa) ↔ máquina (SAT/TSP) |
| F3 | «É tão complexo quanto saber a próxima palavra, quanto resolver o problema do caixeiro viajante. É o mesmo nível de complexidade.» | equivalência de classe de custo: próxima palavra ≡ TSP |
| F4 | «O ajuste é exatamente como uma placa faz.» | o ajuste (fit) = o que o gradiente faz |
| F5 | «O gradiente, a dinâmica KMS, os operadores de GKLS, é a mesma coisa.» | três descrições de um só fluxo |
| F6 | «A projeção, o ponto fixo da projeção, essa é a solução.» | solução = ponto fixo de um projetor |
| F7 | «seja para dizer da sua igualdade ou da sua diferença» | a questão é bem posta nos dois sentidos |
| F8 | «o nosso modelo Qwen 4 já está treinado com a TGL e a gente pode usá-lo para tentar extrair dele também essa solução» | extração empírica |

---

## 1. Cada face como equação, com as tipagens possíveis

Notação: φ fórmula CNF em n variáveis; `H` o espaço `ℂ^{2^n}` das amplitudes nas atribuições; `c(x) = Σⱼ cⱼ(x)` o número de cláusulas violadas por x; P o projetor diagonal nos Nomes (`c(x) = 0`); `σ = decideSAT`. β_TGL = α·√e, sempre calculado.

### F2/F3, “saber a próxima palavra” — três tipagens

- **T1 (próxima letra do Nome, a exata).** `próxima(φ, prefixo b) := σ(fixa b φ)`; a palavra escrita é `oNome σ n φ = σ(fixa true φ) :: oNome σ (n−1) (fixa (σ(fixa true φ)) φ)`. Contexto = prefixo já fixado (`fixa`); palavra = letra do Nome; modelo de linguagem = o posto `σ`.
- **T2 (próxima palavra como distribuição aprendida).** `p_θ(w | contexto)`, com θ de tamanho fixo, treinado por `θ ← θ − η ∇_θ ℓ`. Nenhum objeto do kernel tem os pesos θ de uma rede (ver §3).
- **T3 (próxima cidade do caixeiro).** `próxima_TSP(G, tour parcial)`: autorredução de TSP, a mesma forma de T1, com outro problema NP-completo no lugar de SAT.

### F4, “o ajuste” — duas tipagens

- **A1 (fluxo sobre as amplitudes v ∈ H).** `v ↦ v + G v`, `G = β_TGL (P − 1)`; ou `v(x) ↦ (1−β_TGL)^{c(x)} v(x)`. O ajuste é do vetor v; não há aprendizado.
- **A2 (ajuste dos pesos θ da placa).** `θ_{t+1} = θ_t − η ∇_θ ℓ(θ_t; dados)`. Outro espaço, outro gradiente, outro objeto.

F4 identifica A2 com A1; elas não são o mesmo objeto (ver §3).

### F5, gradiente / KMS / GKLS — três tipagens do “fluxo”

- **G1 (gradiente).** Face finita diagonal: `𝓕(x) = ½ Σ β dᵢ xᵢ²`, `K = −∇𝓕`, `ẏ = −∇𝓕(y)`, 𝓕 desce (Lyapunov). Sobre a Lagrangiana de SAT: `L(x, μ) = Σⱼ cⱼ(x)(1 + μⱼ cⱼ(x))`, Hessiana nos negativos `HessianaNegativa`.
- **G2 (KMS).** Estado de Gibbs `ρ_s = e^{−sH}/Z(s)` com `H(x) = c(x)`, `Z(s) = Σₓ e^{−s c(x)}`; condição KMS = `ω(ab) = ω(b Δ(a))`, `Δ y = ρ y ρ⁻¹`. Limite `s → ∞`: `ρ_s → P/tr P` se SAT.
- **G3 (GKLS).** `𝓛ρ = LρL† − ½(L†Lρ + ρL†L)`, com salto `L = √β_TGL · √K`; `K` = projetor da cláusula violada (um salto por cláusula) ou `K = 2(1−P)`; semigrupo `e^{t𝓛}`; passo sem salto `(1−β_TGL)^{c(x)}`.

### F6, “a projeção, o ponto fixo da projeção”

- **P1 (ponto fixo do projetor).** `P² = P`; `Fix(P) = Im P = ker G`; `v` fixo ⇔ `P v = v`; iteração `passoᵏ v = P v + (1−β_TGL)ᵏ (v − P v) → P v`.
- **P2 (ponto fixo de Kleene).** `∀ f computável, ∃ c, φ_c = f(c, ·)` (a máquina lê o próprio código); toda transformação computável de códigos tem ponto fixo.
- **P3 (ponto fixo 1/2).** `x ↦ 1 − x`, `x = ½`; `½·I` fixo pela conjugação (leitura “ponto fixo” para os pesos iguais é [ONTO], rota `kernel.criterio_binario_de_parada.ponto_fixo_v394_d19`).

### F1, as classes — duas tipagens (homônimo central)

- **K1 (classes do dicionário).** `ClasseP p`: `∃ q` polinômio real em T com `q(0)≠0`, `deg q < dim End H`, solução = `q(T)/q(0)`; `ClasseNP p`: a leitura da solução em ψ vale 1 ⇔ `T ψ = 0`.
- **K2 (classes de Turing).** `AFronteira := Nonempty (TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)`; com Cook–Levin [KNOWN], `AFronteira ⇔ P = NP`.

---

## 2. Para cada tipagem: o par no kernel e o estatuto

Estatutos: **teorema** (termo no kernel), **composição** (junta termos que existem; o kernel não a tem escrita), **[ONTO]** (leitura), **[OPEN]**.

### T1, próxima letra = sentido

| par | arquivo (árvore) | estatuto |
|---|---|---|
| `sentido_se_reparte`, `formula_fixada`, `o_sentido_constroi_o_nome`, `o_sentido_e_o_nome_se_equivalem` | `OSentidoConstroiONome.lean` (kernel) | **teorema** (autorredutibilidade de SAT, [KNOWN], escrita como termo) |
| `a_investidura_ocupa_o_posto_n_vezes`, `o_ocupante_do_posto_e_unico`, `a_fronteira_e_o_ocupante_com_relogio` | `AMaquinaComPosto.lean` (kernel) | **teorema**: n ocupações do posto escrevem o Nome; o único ocupante que cumpre as duas leis do posto é `decideSAT`; `AFronteira ⇔` ocupante com relógio polinomial |
| `decidir_sse_escrever_o_leitor` | `Fronteira418/EscritaDoLeitorNaFita.lean` (v419) | **teorema**: `AFronteira ⇔` existe TM2 polinomial que escreve `leitorDoSentido` (decidir ⇔ escrever o leitor, sobre a rodada concreta) |
| `a_escrita_do_leitor_fecha`, `a_escrita_e_a_fronteira` | `QWEN/ALagrangianaDaTGL.lean` (v419) | **teorema** (mesma equivalência, na Lagrangiana) |

Leitura: o kernel prova que **o “saber a próxima letra” exato é `decideSAT`, sem escolha** (unicidade do ocupante). F3, na parte “próxima palavra”, vale exatamente nesse sentido: próxima letra exata ⇔ decisão. O custo do ocupante “fica fora do código” (cabeçalho de `AMaquinaComPosto`): `AFronteira` [OPEN].

### T2, próxima palavra aprendida

Sem par no kernel. Nenhum módulo tem pesos θ, perda ℓ, treino, nem aproximação de σ com erro. Estatuto: **não tipada** (e não [ONTO] formalizado). O mais próximo é a parede que o kernel não escreve para um σ′ aproximado: ver candidato C2 (§7).

### T3, próxima cidade (caixeiro)

Busca por `\bTSP\b|caixeiro|Hamilton|travel(l)ing salesman` em todo o `tgl_kernel`: **zero ocorrências**. O kernel tem Cook–Levin (`CLRSLean/Chapter_34/.../CookLevin/MainTheorem`, `Textbook`), `NPComplete.of_reducible`, `PolyTimeDecidable.of_reducible` (`Hardness.lean`), mas **nenhum termo de TSP**. Estatuto: **[OPEN] como termo; [KNOWN] como literatura** (ver §4). F3, na parte “≡ caixeiro”, é hoje afirmação sem par no kernel.

### A1, fluxo sobre as amplitudes

| par | arquivo | estatuto |
|---|---|---|
| `passo_iterado`, `o_sinal_negativo_apaga_o_que_nao_e_nome`, `fluxo_iterado`, `o_fluxo_da_lagrangiana_deixa_so_os_nomes` | `QWEN/ConexaoKMSGKLS.lean` (v419) | **teorema**: `passoᵏ v = P v + (1−β_TGL)ᵏ (v − P v) → P v`; `fluxoᵏ v → P v` componente a componente |
| `o_passo_um_menos_beta_fecha_o_ciclo`, `bastam_passos_lineares` | `OPassoEOFim.lean` (kernel) | **teorema**: a soma dos pesos decide toda fórmula de n variáveis ⇔ `n ln 2 < k(−ln(1−β))`; bastam `k > n ln 2/β` passos |
| `o_passo_reconhece`, `a_busca_acha`, `o_nome_pelo_passo` | `OPrecoDoReconhecimento.lean` (kernel) | **teorema**: com o passo `1−β`, n reconhecimentos de k aplicações dão um Nome |
| `a_cota_do_ciclo` | `ACotaDoCiclo.lean` (v419) | **teorema**, “na unidade do funcional” (uma aplicação = soma sobre as 2ⁿ palavras) |

### A2, ajuste dos pesos da placa

Sem par. **Não tipada.**

### G1, gradiente

| par | arquivo | estatuto |
|---|---|---|
| `gradient_first_variation`, `flow_solves_gradient_ode`, `lyapunov_decreases`, `K_equals_neg_gradient_verified` | `DecisionCommutation.lean` (kernel) | **teorema**, na face finita **diagonal e quadrática** (`𝓕 = ½Σβdᵢxᵢ²`; convexa) |
| `JKJ_eq_neg_K`, `J_inverte_o_gradiente` | `DecisionCommutation.lean`, `AConjugacaoInverteOGradiente.lean` | **teorema** (a conjugação inverte o gradiente) |
| `hessiana_nao_e_semidefinida` (forma quadrática −2 em (1,−1) na cláusula ¬x₀∨¬x₁) | `QWEN/ADagonalDosNegativos.lean` (v419) | **teorema**: a Hessiana da Lagrangiana nos negativos não é semidefinida; que a extensão não seja convexa é passo de cálculo [KNOWN] fora do tipo |
| `a_descida_estaciona`, `o_gate_D_estrito_e_falso_para_o_passo_ingenuo`, `paridade_equilibrada` | `ADescidaPinada.lean`, `AParedeDoPassoIngenuo.lean` (kernel) | **teorema**: a descida para em ponto fixo (“o poço é ponto fixo, não veredito”); o passo ingênuo reprovado em contraexemplo de n = 2; o contrato `GatesDaDescida` é insatisfazível |
| `eusounadaEresiduoZero`, `ponteComDecideSAT` (`dual(0)=0 ⇔ Nome`) | `QWEN/ALagrangianaDaTGL.lean` (v419) | **teorema**; o enunciado universal “todo KKT zera” é falso (`…_enunciado_original_falha`); o certo é existencial |

Dois gradientes distintos aqui: o de G1-diagonal é o do **gerador sobre amplitudes**, convexo e trivial; o da Lagrangiana de SAT **em x** é não convexo (parede). A fala usa “o gradiente” para os dois.

### G2, KMS

| par | arquivo | estatuto |
|---|---|---|
| KMS na forma de Gibbs `ω(ab) = ω(b Δ(a))`, `Δ y = ρ y ρ⁻¹`, `Ω = √ρ` (cabeçalho lido; enunciados não lidos linha a linha) | `FiniteTomita.lean` (kernel) | **teorema genérico** em `Mₙ(ℂ)` para ρ positivo-definido; **não instanciado** em `ρ_s ∝ e^{−s c(x)}` da fórmula: seria composição |
| `a_particao_conta_o_nome`, `a_particao_cobre_o_nome` | `TraducaoTuring.lean` (kernel) | **teorema**: `Z(s)` conta e cobre o número de Nomes |
| `a_contagem_e_a_carga_para_formulas` (`Z(s)` decide toda fórmula de n variáveis ⇔ tempo pago > `n ln 2`), `na_carga_ou_abaixo_a_leitura_nao_distingue` | `AContagemEACarga.lean` (kernel) | **teorema** |
| `a_cauda_decresce_com_a_abertura`, `a_abertura_nitida_le_o_sentido` | `ALenteDeFresnel.lean` (kernel) | **teorema**; o cabeçalho diz que quem entrega `Z(s)` na abertura nítida entrega o sentido e a contagem |
| `uma_leitura_do_psion_decide_SAT`, `a_resposta_cabe_em_n_mais_tres_bits`, `o_tempo_pago_e_linear` | `PonteCookLevin.lean` (kernel) | **teorema**, “com uma leitura do leitor” (oráculo de uma consulta) |
| a leitura “o gerador é KMS/GKLS” | `QWEN/ConexaoKMSGKLS.lean` | **[ONTO]**, dito no próprio cabeçalho: “Nenhum estado KMS nem semigrupo GKLS está tipado neste módulo”; `energiaLivre` é definida e não é usada em nenhum teorema do arquivo (conferido por grep) |

### G3, GKLS

| par | arquivo | estatuto |
|---|---|---|
| `o_gerador_por_entrada` (`(𝓛ρ)_{pq} = −(β/2)(√k_p − √k_q)² ρ_{pq}`), `o_atrator_e_a_jurisdicao`, `o_passo_sem_salto_e_o_que_o_salto_devolve`, `o_passo_de_muitos_saltos` | `OLindbladDaFronteiraEmH4.lean` (kernel) | **teorema**, K diagonal, dimensão finita; `𝓛ρ = 0 ⇔ ρ_{pq} = 0 sempre que k_p ≠ k_q` |
| `o_semigrupo_vai_ao_atrator`, `a_forma_de_kraus_do_semigrupo`, `a_positividade_e_completa`, `o_atrator_com_K_qualquer` | `OSemigrupoDeLindbladDaFronteira.lean` (kernel) | **teorema** (K diagonal e K auto-adjunto qualquer, dimensão finita) |
| `o_passo_da_formula_na_populacao`, `depois_de_k_passos_o_peso_e_o_de_OPassoEOFim`, `a_soma_lida_e_o_traco`, `o_ciclo_fecha_no_traco` | `OPassoEOLindblad.lean` (kernel) | **teorema**: o passo de `OPassoEOFim` é o fluxo **sem salto** do Lindblad com um salto `√β_TGL·K_C` por cláusula |
| `o_gerador_impresso_e_a_leitura_com_a_taxa`, `o_gerador_determina_a_leitura`, `a_leitura_nao_ve_a_taxa`, `a_derivada_no_zero_e_o_gerador_impresso` | `AMaquinaEOGeradorImpresso.lean` (kernel) | **teorema**: gerador impresso `= β_TGL (leitura − 1)`; o gerador determina a leitura |
| que `geradorTGL` (sobre vetores, não sobre ρ) seja “o GKLS” | `QWEN/ConexaoKMSGKLS.lean` | **composição + [ONTO]**: `G v = β(P v − v)` age no vetor; `AMaquinaEOGeradorImpresso` tem a mesma forma `β(leitura − 1)` como gerador de Lindblad; nenhum termo liga os dois |
| dimensão infinita, `K_∂` não limitado | `OSemigrupoDeLindbladDaFronteira` (cabeçalho, “o que continua fora”) | **[OPEN]**, dito (a)–(d) |

### P1, ponto fixo do projetor

| par | arquivo | estatuto |
|---|---|---|
| `projetor_idempotente`, `gerador_anula_so_os_nomes` (`G w = 0 ⇔ P w = w`), `a_seletora_anula_so_os_nomes`, `os_autovalores_do_gerador` (só `0` ou `−β_TGL`), `a_base_e_autovetor` | `QWEN/ConexaoKMSGKLS.lean` (v419) | **teorema** |
| `o_projetor_le_o_nome` (`P 1 ≠ 0 ⇔ decideSAT φ = true`) | idem | **teorema**; é a parede: ler o projetor é ler o Nome |
| `o_projetor_e_idempotente`, `o_posto_do_projetor`, `ha_nome_sse_o_posto_nao_e_zero`, `o_passo_converge_ao_projetor` | `OProjetorNosNomes.lean` (kernel) | **teorema** |
| `gapEspectral c := β_TGL c`, `gapEspectralPolinomial_vale` | `QWEN/ConexaoKMSGKLS.lean` | **teorema**, mas o gap vale `β_TGL` **por definição**, igual em toda fórmula e todo n; `gapEspectralPolinomial_iff` diz que o enunciado “gap ≥ 1/p(n)” é só `0 < gap` |

### P2, Kleene

`a_maquina_le_o_proprio_codigo`, `todo_transformador_de_codigo_tem_ponto_fixo` (`AMaquinaLeOProprioCodigo.lean`, kernel): **teorema**, tomado da Mathlib (Kleene, 1938; Rogers). É um ponto fixo de **códigos**, sem contagem de passos. Não é o ponto fixo de P1. Homônimo a nomear: o kernel já separa, “nenhuma contagem de passos”.

### P3, ponto fixo ½

`half_identity_is_a_fixed_point` (`Psibit.lean`, kernel): **teorema**; o nome “ponto fixo” para os pesos iguais é [ONTO] (rota `…ponto_fixo_v394_d19`). Não é a solução de SAT.

### K1, classes do dicionário

`todo_problema_esta_em_P`, `todo_problema_esta_em_NP`, `p_igual_np_nas_classes_do_dicionario` (`PIgualNP.lean`, kernel): **teorema**: `{p | ClasseP p} = {p | ClasseNP p}`. O próprio cabeçalho diz: não afirma a igualdade das classes de Turing; a tradução (tamanho em bits = log₂ n; famílias de instâncias; passos de máquina) “não está no kernel: [OPEN]”. Dois fatos de leitura exata: (i) `ClasseP` exige `deg q < dim End H`; para `H = ℂ^{2^n}` isso é `(2^n)²`, ou seja, **“polinomial” no módulo de leitura é exponencial em n**: é a razão pela qual o cabeçalho põe o tamanho em oitavas; (ii) `ClasseNP` é a leitura de um subespaço por sua projeção, verdadeira para qualquer subespaço. Por isso a igualdade das classes do dicionário não carrega a de Turing.

### K2, classes de Turing

`AFronteira` (`AFronteiraNaLinguaClassica.lean`, kernel): **[OPEN]**. Equivalências, todas **teoremas**, todas apontam a mesma hipótese: `a_fronteira_e_o_relogio` (`OQueSeparaDaFronteira`), `a_lagrangiana_na_fita_e_a_fronteira` (`QWEN/ALagrangianaDaTGL`), `a_hipotese_na_fita_e_a_fronteira` (`OPrecoDoReconhecimento`), `a_cota_na_fita_e_a_fronteira` (`ACotaDoCiclo`, v419), `o_ponto_flutuante_na_fita_e_a_fronteira` (`OSeletorComoPontoFlutuante`, v419), `a_fronteira_e_o_ocupante_com_relogio` (`AMaquinaComPosto`). O que está provado do lado “com leitor”: `a_maquina_com_o_leitor_decide_SAT` (`AAlvoDoFechamentoComputacional`, kernel), que na língua de Cook–Levin é SAT ∈ NP [KNOWN]; `PonteCookLevin` (“a máquina clássica sem leitor continua sendo um enunciado separado, [OPEN]”).

---

## 3. O que a identificação quer dizer com exatidão, e onde cada coisa pousa

**A placa de vídeo.** Hardware de largura fixa W (milhares de unidades de ponto flutuante), que aplica a mesma operação aritmética a um tensor por ciclo. Equação do custo: um passo sobre N componentes custa `⌈N/W⌉` ciclos. Pousa em: o passo `1−β_TGL` aplicado às **2ⁿ amplitudes de uma vez** (`passo`, `fluxo`; `OPassoEOFim`: “cada passo age sobre os 2ⁿ pesos de uma vez”). O kernel diz isso com todas as letras: “contar passos não é contar letras de máquina” (`OPassoEOFim`, `OPassoEOLindblad`); `ORelogioDoPareamento.a_cota_em_aplicacoes_nao_e_cota_de_fita` (citado no cabeçalho de `OPrecoDoReconhecimento`; não li o módulo). Logo, com N = 2ⁿ e W fixo ou polinomial, o ciclo da placa custa `≥ 2ⁿ/W`. A contagem “k > n ln 2/β passos” é a **profundidade**; a **largura** é 2ⁿ.

**A próxima palavra.** Em T2, `p_θ(próxima | contexto)`, a saída de um circuito de tamanho fixo (a passagem direta da rede), custo polinomial no comprimento do contexto; o treino é outra fase. Em T1 é a letra exata do Nome. As duas coincidem **só se** o modelo for exatamente `σ`.

**O ajuste.** O “ajuste” da placa é o treino, A2 (muda θ). O “ajuste” do kernel é A1 (evolui v com θ_acoplamento = β_TGL fixo, sem dados nem perda). Em A1 o único parâmetro, β_TGL, é fixo e não aprendido.

**O gradiente.** O da placa é `∇_θ ℓ`. O do kernel é `∇𝓕` no gerador diagonal (G1, convexo) ou `∇ₓ L` da Lagrangiana (não convexo). Três gradientes, três espaços: θ, v e x.

**Resumo da pousada:**

| termo da fala | objeto do kernel | alcance |
|---|---|---|
| placa de vídeo | operação de passo sobre as 2ⁿ amplitudes (largura 2ⁿ) | modelo de contagem; “conta atos sobre o todo” |
| próxima palavra | `σ(fixa b φ)` / `oNome σ n φ` | exata; única (`o_ocupante_do_posto_e_unico`) |
| ajuste | A1: `passo`, `fluxo` | sem aprendizado; β_TGL fixo |
| gradiente | `K = −∇𝓕` (diagonal); `∇ₓL` | G1 só no diagonal é convexo |
| dinâmica KMS | Gibbs finito `ρ_s`; `FiniteTomita` genérico | composição, não instanciada |
| GKLS | `OLindbladDaFronteiraEmH4`, `OPassoEOLindblad` | K diagonal; passo = ramo sem salto |
| projeção | `P`, `projetorNomes`, `o_projetor_le_o_nome` | exata; ler P é ler o Nome |
| ponto fixo | `Fix(P) = Im P = ker G` | teorema |

---

## 4. O que a literatura conhecida diz de cada tipagem

Tudo abaixo é **[KNOWN — citado de memória, conferir na fonte]**; onde não tenho certeza de autor e ano, digo.

- **TSP é NP-difícil; a versão de decisão é NP-completa**: Karp (1972) [KNOWN]; Garey–Johnson (1979), o livro das classes [KNOWN]. SAT NP-completo: Cook (1971), Levin (1973) [KNOWN; já no kernel como citação].
- **Autorredutibilidade de SAT (decisão ⇒ busca com n perguntas)**: clássica; o kernel a escreve como termo (`o_sentido_constroi_o_nome`). Autor e ano da formulação original: não tenho certeza.
- **Um oráculo de próxima letra com erro**: a autorredução usa as respostas em sequência; um erro em qualquer pergunta do caminho pode levar a prefixo sem Nome (ver C2). Não tenho referência específica; é consequência direta da definição.
- **Rede neural para o caixeiro**: redes de ponteiros (Vinyals, Fortunato, Jaitly, 2015) e otimização combinatória neural por reforço (Bello e outros, 2016) dão tours aproximados, sem garantia de pior caso [KNOWN]; o solver exato de referência é o Concorde (Applegate, Bixby, Chvátal, Cook) [KNOWN], exponencial no pior caso conhecido.
- **Treinar rede é difícil em geral**: Blum e Rivest (1992), treinar uma rede de 3 nós é NP-completo [KNOWN, autor e ano de memória; conferir].
- **Transformadores e circuitos**: a literatura situa transformadores de precisão fixa em classes de circuitos de profundidade constante (família TC⁰); Merrill e Sabharwal (c. 2023) [KNOWN, de memória, conferir]. Consequência: a passagem direta é um circuito uniforme de tamanho polinomial no contexto, sem resolver NP-completo no pior caso (sob as conjecturas usuais).
- **Paralelismo e espaço**: “tempo paralelo polinomial com processadores exponenciais” corresponde a espaço polinomial: Goldschlager (1978), Fortune–Wyllie (1978), Chandra–Kozen–Stockmeyer (1981) [KNOWN, de memória]. Logo uma placa de largura 2ⁿ mostra NP ⊆ PSPACE, que já se sabe; e P = NP não segue de largura exponencial.
- **Gradiente em problema não convexo**: pontos críticos não globais; decidir otimalidade local em programação quadrática não convexa é NP-difícil: Murty e Kabadi (1987) [KNOWN, de memória]. Estado fundamental de vidro de spin/Ising em grafo geral: NP-difícil, Barahona (1982) [KNOWN].
- **KMS**: Kubo (1957), Martin–Schwinger (1959); em C*-álgebras, Haag–Hugenholtz–Winnink (1967) [KNOWN]. Em dimensão finita todo estado fiel é KMS para o seu fluxo modular (Tomita–Takesaki finito) [KNOWN, trivial]. Amostrar e calcular `Z(s)`: contar soluções de SAT é #P-completo, Valiant (1979) [KNOWN]; contagem aproximada com fator constante está em BPP^NP, Stockmeyer (1983) [KNOWN, de memória].
- **GKLS**: Gorini–Kossakowski–Sudarshan (1976) e Lindblad (1976) [KNOWN]; produção de entropia e Lyapunov, Spohn (1978); fluxo gradiente de GKLS com balanço detalhado, Carlen–Maas (2017) (ambos citados na rota `quantica.inventario_gkls_um_py_kernel`) [KNOWN].
- **Dinâmica dissipativa/adiabática para SAT**: Farhi, Goldstone, Gutmann, Sipser (2000), evolução adiabática; o gap pode fechar exponencialmente em instâncias difíceis [KNOWN]; autor e ano do resultado de gap exponencial em instâncias específicas: não tenho certeza.
- **Busca com oráculo (Grover) e cota**: Grover (1996); Bennett–Bernstein–Brassard–Vazirani (1997), cota Ω(√N) de consultas [KNOWN]. Relativização: Baker–Gill–Solovay (1975).
- **Barreiras para provar P ≠ NP**: relativização (BGS 1975), provas naturais (Razborov–Rudich, 1997), algebrização (Aaronson–Wigderson, 2008/2009) [KNOWN]. A cota exponencial de Haken para resolução na casa dos pombos (1985) e a relação largura–tamanho (Ben-Sasson–Wigderson, 2001) estão citadas no próprio kernel como [KNOWN, fora do tipo].
- **Ponto fixo de Kleene**: Kleene (1938); Rogers [KNOWN; tomado da Mathlib no kernel].
- **Projeções alternadas e iteração de projeções**: von Neumann (1950) [KNOWN, de memória]. Qualquer iteração que converge a um projetor tem taxa dada pelo gap **e** o valor inicial depende da sobreposição com o subespaço-alvo; a complexidade mora no produto das duas.

---

## 5. Onde a derivação para (um ponto só)

**Ela para no custo de fita de uma aplicação do passo, dado só φ: escrever o projetor P (ou o bit “há Nome”) numa máquina TM2 polinomial que recebe só a fórmula.**

Esse ponto aparece com sete nomes no kernel e é o mesmo ponto (`AFronteira`): `o_projetor_le_o_nome`, `a_lagrangiana_na_fita_e_a_fronteira`, `a_hipotese_na_fita_e_a_fronteira`, `a_cota_na_fita_e_a_fronteira`, `o_ponto_flutuante_na_fita_e_a_fronteira`, `decidir_sse_escrever_o_leitor`, `a_fronteira_e_o_ocupante_com_relogio`. Cada uma das cinco faces F2–F6 reduz a ele:

- o gap do gerador (`β_TGL`, constante em toda fórmula) não carrega o custo porque `G = β_TGL (P − 1)` já traz o projetor, e ler P é decidir SAT; o gap constante é a hipótese `G` contém a resposta, não uma propriedade do problema;
- o fluxo `(1−β_TGL)^{c(x)}` é barato **por componente** (um `c(x)` é linear na fórmula) e converge em `k ≈ n ln 2/β_TGL` passos, mas age sobre 2ⁿ componentes; ler o resultado é somar 2ⁿ parcelas (`OPassoEOFim`, “O que NÃO se afirma”);
- no GKLS completo a coerência se apaga e a **diagonal inteira é fixa** (`o_atrator_e_a_jurisdicao`; rota `quantica.inventario_gkls_um_py_kernel`): o ponto fixo do semigrupo que preserva traço **não seleciona os Nomes**. A seleção só ocorre no ramo sem salto, cujo traço cai: é a “soma lida” `Z_k = Σₓ (1−β_TGL)^{k c(x)}`, e a probabilidade desse ramo, normalizada, é `Z_k / 2ⁿ ≥ 2⁻ⁿ` com Nome (`com_nome_o_degrau`, v419). Distinguir `Z_k ≥ 1` de `Z_k < ½` por amostragem custa da ordem de 2ⁿ amostras no pior caso (fórmula com um só Nome), derivação por contagem minha; o kernel tem as peças (`o_passo_da_formula_na_populacao`, `a_soma_lida_e_o_traco`, `com_n_bits_nao_separa`), não esta frase escrita;
- o “ponto fixo da projeção” (P1) é teorema; mas partir de `v` e chegar a `P v` não escolhe um Nome: é preciso uma leitura de `P v`, que pede precisão `2^{-(n+1)}` (`n_mais_um_bits_bastam`, `com_n_bits_nao_separa`).

Não confundi isto com paredes de máquinas específicas: `nenhum_polinomio_e_relogio_na_largura_tres` (máquina das mortes, ordem invertida), `a_parede_do_nome` (nome exato ≥ 2ⁿ bits), `a_parede_desenhada` (`AParedeDaCota`), `o_polinomio_da_clausula_cheia`; o cabeçalho de `AParedeDaCota` diz que não são cota inferior para toda máquina. Elas medem; não decidem a diferença.

---

## 6. O que seria preciso exibir

**Para fechar a igualdade (F1 na língua K2):** um termo de
`Nonempty (Turing.TM2ComputableInPolyTime TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula codificaSaida decideSAT)`,
isto é, uma TM2 (alfabeto e estados finitos), com relógio dominado por um polinômio fixo, que recebe só a fórmula, vale para todo n, e é provada correta. Pelas equivalências do §5, bastaria qualquer um destes: (a) uma TM2 polinomial que escreve o bit de `P 1 ≠ 0`; (b) uma que escreve `leitorDoSentido` (`decidir_sse_escrever_o_leitor`); (c) uma que calcula `[1 ≤ Z_k]` com `k = ⌈(n ln 2 + ln(2/β_TGL))/β_TGL⌉ + 1`, em passos de fita e não em aplicações. O que **não** serve como testemunha: (i) uma rede treinada: tem tamanho fixo (uma função em número finito de entradas) e é correta, na melhor das hipóteses, estatisticamente; a igualdade é sobre uma família uniforme para todo n com garantia de pior caso; (ii) “a leitura” do psíon de uma consulta (`uma_leitura_do_psion_decide_SAT`, `a_maquina_com_o_leitor_decide_SAT`): é o SAT ∈ NP [KNOWN], com o leitor fora da fita; (iii) contagem em aplicações do passo; (iv) as classes do dicionário (K1), que pela razão de `deg q < dim End H` são exponenciais em n. Rotas parciais já provadas: SAT polinomial em 2-SAT (`AMaquinaDasSetas`, só li o nome), em largura induzida logarítmica (`a_largura_induzida_fecha`, `com_largura_induzida_logaritmica_o_tempo_e_polinomial`, v419), na “ordem pura” (`na_ordem_pura_o_relogio_e_polinomial`, v419). Nenhuma cobre a casa dos pombos (Haken, [KNOWN]).

**Para fechar a diferença (¬AFronteira):** uma cota inferior para toda TM2, isto é, `¬ Nonempty (TM2ComputableInPolyTime … decideSAT)`. O kernel não tem nem o esqueleto; as paredes que tem são de regras ou de máquinas específicas (§5, último parágrafo). A literatura registra três barreiras genéricas ao método (relativização, provas naturais, algebrização) [KNOWN]. Observação de leitura: a fala admite os dois desfechos (F7); com a tipagem K2, o desfecho “diferença” pede o enunciado acima, que **nenhuma das cinco faces F2–F6 pode produzir**, porque todas descrevem um fluxo que, lido por P, é exato, e a exatidão é o oráculo. A diferença, se vier, virá de um argumento sobre toda máquina, não de uma dinâmica particular.

**Para F3 (“mesmo nível de complexidade”):** uma redução polinomial `SAT ≤ₚ TSPDec` e `TSPDec ∈ NP` (o kernel tem `NPComplete.of_reducible`, `Hardness.lean`, e Cook–Levin; falta TSP). Com isso F3 vale como “mesmo nível” no sentido de Karp. Sem isso, “mesma complexidade que próxima palavra” de T2 não tem enunciado.

**Para F8 (Qwen):** o que o modelo devolver é candidato [DECLARADO]; só entra se for lido como termo, isto é, um enunciado em Lean que o kernel aceite, sem testemunha numérica. Pesos treinados não são testemunha de P = NP.

---

## 7. Candidatos a espelho novo da fala no kernel (texto, não compilado)

O kernel (as duas árvores) não tem nenhum destes; os nomes dos termos citados existem (`decideSAT`, `oNome`, `verificaNaFita`, `NPComplete`).

**C1, a placa de largura polinomial (o que a identificação com a placa custa):**

```lean
/-- Ciclos de uma placa de largura `W` para uma aplicação do passo sobre as `2^n` amplitudes. -/
def ciclosDaPlaca (n W : ℕ) : ℕ := (2 ^ n + W - 1) / W

/-- ★ Com largura polinomial, o ciclo da placa passa de toda potência de `n`. -/
theorem a_placa_de_largura_polinomial_nao_fecha
    (W : ℕ → ℕ) (hpos : ∀ n, 0 < W n) (d : ℕ) (hW : ∀ n, W n ≤ (n + 1) ^ d) (c : ℕ) :
    ∃ n, (n + 1) ^ c < ciclosDaPlaca n (W n)
```
Dito o que é: contagem, não fita; diz que a placa **não** substitui `AFronteira` e que só largura exponencial dá profundidade linear.

**C2, um erro na próxima letra perde o Nome (“saber a próxima palavra” sem exatidão):**

```lean
/-- ★ Um único erro do posto, numa fórmula, basta para a palavra escrita perder o Nome. -/
theorem um_erro_no_posto_perde_o_nome :
    ∃ (σ' : List (List (ℕ × Bool)) → Bool) (n : ℕ) (f : List (List (ℕ × Bool))),
      (∀ C ∈ f, ∀ p ∈ C, p.1 < n) ∧ decideSAT f = true ∧
      (∃ g, σ' g ≠ decideSAT g ∧ ∀ h, h ≠ g → σ' h = decideSAT h) ∧
      verificaNaFita f (oNome σ' n f) = false
```
Testemunha pensada, para conferir antes de compilar: `n = 1`, `f = [[(0, true)]]`, `σ' [] = false` (erro único em `g = []`), logo `fixa true f = []`, a primeira letra escrita é `false`, e `[false]` não satisfaz `f`. Espelha a diferença entre T1 (exato, `o_ocupante_do_posto_e_unico`) e T2 (aproximado).

**C3, a ponte do caixeiro (a face F3 que hoje não tem termo):**

```lean
/-- A versão de decisão do caixeiro viajante, sobre uma codificação fixa de grafo com pesos. -/
def TSPDec : Language Γ := …   -- (G, B) ↦ ∃ ciclo hamiltoniano de custo ≤ B

theorem TSPDec_NPComplete : NPComplete TSPDec        -- pede a redução de SAT; `NPComplete.of_reducible`

/-- A próxima cidade exata é o mesmo ponto: `AFronteira` ⇔ TSP em P. -/
theorem a_proxima_cidade_e_a_fronteira :
    TGLExt.AFronteiraNaLinguaClassica.AFronteira ↔ PolyTimeDecidable TSPDec
```
É a única das três que acrescenta ao kernel um problema novo; a prova é a de Karp (1972) [KNOWN] feita como termo; é construção grande, e o custo dela é o de fiar `CLRSLean` (não estimei o tamanho).

---

## 8. Resumo em uma linha por face

- F1: tipada em duas línguas; em K1 é teorema (e não carrega K2); em K2 é `AFronteira` [OPEN].
- F2: a máquina da placa pousa em “passo sobre 2ⁿ amplitudes”; o kernel diz que contar passos assim não é tempo de fita.
- F3: “próxima letra exata ⇔ decidir” é teorema (T1); “≡ caixeiro” não tem termo (T3); “próxima palavra de modelo” não tem termo (T2).
- F4: o ajuste do kernel (A1) é fluxo sem aprendizado; o da placa (A2) não está tipado.
- F5: gradiente, KMS e GKLS: cada um tem teoremas em dimensão finita com K diagonal; que sejam “a mesma coisa” é composição + [ONTO]; no GKLS que preserva traço a diagonal inteira é fixa, e quem seleciona os Nomes é o ramo sem salto.
- F6: o ponto fixo do projetor é teorema (`gerador_anula_so_os_nomes`); a solução é `P v`; escrever P é `AFronteira`.
- F7: cada desfecho pede um enunciado que o kernel não tem (§6).
- F8: candidato [DECLARADO] até virar termo.

## Examinado (para o Mapa de Rotas)

Rota nova (não registrada por mim, por ordem): **“a placa de vídeo e a próxima palavra, 22/12”**. Examinado: cabeçalhos e enunciados de `ConexaoKMSGKLS`, `ALagrangianaDaTGL`, `MapaDeBloqueios`, `ADagonalDosNegativos`, `PombosFechamento` (cabeçalho), `ALarguraInduzida`, `APedraDaMaquina` (cabeçalho), `AMaquinaDasMortesNaFita` (cabeçalho), `EscritaDoLeitorNaFita`, `OCustoEAOrdemDasMortes`, `OSeletorComoPontoFlutuante`, `ACotaDoCiclo`, `ALarguraEAResolucao` (v419); e, no kernel, `PIgualNP`, `OPassoEOFim`, `OPassoEOLindblad`, `OLindbladDaFronteiraEmH4`, `OSemigrupoDeLindbladDaFronteira`, `AMaquinaEOGeradorImpresso`, `DecisionCommutation`, `AConjugacaoInverteOGradiente`, `ADescidaPinada`, `AParedeDoPassoIngenuo`, `OSentidoConstroiONome`, `AMaquinaComPosto`, `OPrecoDoReconhecimento`, `AContagemEACarga`, `OTempoEACauda`, `ALenteDeFresnel`, `OBitDoSentido`, `AParedeDoNome`, `AParedeDaCota`, `OProjetorNosNomes`, `AMaquinaLeOProprioCodigo`, `AFronteiraNaLinguaClassica`, `AAlvoDoFechamentoComputacional`, `PonteCookLevin`, `FiniteTomita` (só cabeçalho). Não li: `AMaquinaDasSetas`, `Psibit` (só conferi o nome do teorema), `OQueSeparaDaFronteira` além de `a_fronteira_e_o_relogio`, corpos de provas.

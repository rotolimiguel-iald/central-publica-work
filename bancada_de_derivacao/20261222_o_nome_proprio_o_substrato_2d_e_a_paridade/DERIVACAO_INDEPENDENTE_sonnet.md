# Derivação independente (Sonnet 5.5) — «O estado comprimido e exato existe é o nome próprio da fórmula. A placa chega ajustada como substrato 2D os pesos como leitor a palavra a projeção. Não existe fórmula sem operação de paridade»

Estatuto deste documento: [DECLARADO pelo agente]. Todo nome de teorema abaixo foi aberto e conferido por leitura/grep no kernel selado (v418) ou nas pedras da v419 em preparo; a coluna “onde” diz qual. Nada foi compilado, rodado ou escrito fora deste arquivo. As referências de literatura são **de memória**.

Convenções: φ ∈ CNF n; X = (Fin n → Bool); c = `custoCNF φ`; N_φ = {x | c x = 0}; P_φ = `nomeDasSolucoes c` (diagonal de 1[c x = 0]); β = β_TGL (só como parâmetro 0 < β < 1; o valor α·√e fica em runtime e não é usado aqui). “Selado” = em `C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel\TGLExt\`; “v419” = em `C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\{limpas,gerencia_v419}\TGLExt\` (NÃO selado).

A fala 2 não tem pontuação entre as três frases internas. Leio a segunda como uma lista de papéis (placa · substrato 2D · pesos como leitor · palavra · projeção), não como uma única oração.

---

## 0. Antes das equações: homônimos que a fala toca (cada um vira tipagem diferente)

| palavra | referente no kernel | onde |
|---|---|---|
| **Nome** (N1) | projetor `P` com `Jconj P = P` e `P·P = P` (a estrutura `Nome`); o das soluções é `nomeDasSolucoes` | selado: `Identidade.lean` (`structure Nome`), `TraducaoTuring.lean:790` |
| **Nome** (N2) | uma palavra `w` com `custoCNF φ w = 0` (satisfaz); `nomes φ` = quantos | selado: `OProjetorNosNomes.lean` |
| **nome** (N3) | a letra nova que dá nome a um par (Tseitin): 3 cláusulas, `x_novo ↔ (l₁ ∧ l₂)` | v419: `APedraDaMaquina.lean` itens 25–32 |
| **Nome** (N4) | os quatro estados do Tratado COLAPSO/ASCENSÃO/EMERGÊNCIA/QUEDA = os 4 pares de sinais | selado: `AParidadeDoPsibitEmH4.lean` (`inductive Nome`, `os_nomes_sao_os_quatro_pares`) |
| **nome próprio** (N5) | o módulo `ONomeProprio`: a cláusula que traz a letra e a sua negação cai; a letra sem oposto é lida de graça | selado: `ONomeProprio.lean` (`o_nome_que_so_diz_nome_sai`, `a_letra_sem_oposto_e_lida_de_graca`) |
| **palavra** (W1) | a sequência de `n` bits escrita letra a letra (o Nome N2 escrito) | selado: `OSentidoConstroiONome.oNome`, `OPrecoDoReconhecimento.busca/a_busca_acha`, `OProjetorNosNomes.palavra w` |
| **Palavra** (W2) | o 1º bit do psibit da fórmula: “a soma lida alcança o um” = o veredito SAT | selado: `OPsibitEACompressao.palavra`, `OPsiBitDaFormula.palavraDaFormula` |
| **paridade** (Π1) | o operador `Π = diag(sL·sV)` em H4 (produto dos sinais; bits iguais ⇒ −1) | selado: `AParidadeDoPsibitEmH4.paridade` |
| **paridade** (Π2) | o XOR/GF(2) no cubo: `paridade2 x a`, `parity s x` | selado: `AMorteEARessurreicao`, `ADualidade`; v419: `ParityProjection418`, `Affine418` |
| **paridade** (Π3) | `ParityData.γ`, a paridade inversa linearizada (`J·J_ref`), e a média `E_Π = (x+γx)/2` | selado: `TGL/NameIndex.lean` |
| **paridade** (Π4) | a graduação γ do triplo espectral do sinal (`−Z⊗Z`) | v419: `OTriploEspectralDoPar.lean` |
| **espelho** | em H4 (`matEsp`, X⊗X), `J` de Tomita no vetor de Bell, e a troca afirmada↔negada nas cláusulas: três objetos | selado/v419 (aviso em `OCodigoEAMaquinaDeLeitura`, “Homônimos”) |

Sem esta tabela as três frases se encadeiam por homônimo — o erro nº 2 da regra dos dois regimes, em outra roupa.

---

## 1. As frases como equações

### Frase 1 — «O estado comprimido e exato existe é o nome próprio da fórmula.»

Duas partes: (E) existência de um estado S com [exato] e [comprimido]; (I) identificação S = Nome(φ).

Predicados que o enunciado deixa livres: *exato* = S determina (a) o conjunto N_φ inteiro, ou (b) só o veredito SAT φ (e o número |N_φ|); *comprimido* = |S| ≪ 2ⁿ (polinomial no comprimento da fórmula). A leitura de S (custo de fita) não é dita pela frase; os teoremas mostram que ela é o ponto (§6).

Tipagens que os enunciados sustentam:

- **T1-A, a fórmula é o próprio nome exato.** S := φ. `passes φ x = true ↔ x ∈ N_φ`; e todo subconjunto de X é N_φ de alguma φ (`formulaDe`, `passes_formulaDe`): a linguagem das fórmulas é uma descrição exata universal. O Nome-objeto é P_φ (N1). Comprimido: |φ| letras. Não é canônico (φ ↦ N_φ é sobrejetora, não injetora).
- **T1-D, o estado do fluxo tem código curto.** S := (φ, k), com estado `v_k(x) = (1−β)^(k·c x)`. Exato: reconstrói as 2ⁿ amplitudes (`a_regra_reconstroi_o_todo`, `a_soma_depois_de_k_passos`); `OPassoEOFim` diz textualmente que “o estado depois de k passos tem um código curto (a fórmula e o número k)”. É a mesma coisa que T1-A com um contador, não objeto novo.
- **T1-H, o estado lido (um número).** S := `oQueSou (nomeDasSolucoes c)` = |N_φ|/2ⁿ. Exato para o veredito e para a contagem; (n+1) bits; `uma_leitura_decide_SAT`, `o_tempo_cria_a_medida`, `AEscala.nomeLido`. Comprimido, mas calculá-lo é contar.
- **T1-E, o nome como letra nova (exatidão existencial).** S := fórmula estendida com nomes. Sem nome, a projeção exata de “OU de pares” nas variáveis originais pede ≥ 2ᵏ cláusulas; com um nome por par, 2k+1 e a equivalência vale “∃ z”: `auxiliary_free_lower`, `named_size`, `existential_bridge` (v419, `Fatoracao418/PairProjection.lean`). E toda fórmula é “setas e nomes” (`toda_formula_e_setas_e_nomes`, v419). Aqui “comprimido e exato” só coexistem **com nome**; é a tipagem que lê «nome» como o que paga a compressão.
- **T1-B, o estado de um atualizador cláusula a cláusula, independente de φ.** ∃ (S, init, step, read) com `read(foldl step init f) = true ↔ SAT f` para toda f. **Falso por teorema**: `a_parede_do_nome`: |S| ≥ 2^(2ⁿ); `o_nome_exato_pede_dois_a_n_bits`: p ≥ 2ⁿ. (Selado: `AParedeDoNome.lean`.) Esta tipagem NÃO pode ser a que a frase afirma existir.
- **T1-C, o resumo na fronteira (estado dependente de φ).** S_j = tabela sobre a fronteira da posição j. Exato (`a_leitura_pela_fronteira_e_exata`, `a_atualizacao_pela_clausula_seguinte`), tamanho 2^|fronteira| (`a_fronteira_tem_duas_elevado_as_celulas`), e 2ⁿ no pior caso (`a_parede_de_todas_as_variaveis`). (Selado: `OResumoEPsiBit.lean`.) Não contradiz T1-B: aqui o espaço de estados depende de φ.
- **T1-I, a identificação com N5.** O módulo `ONomeProprio` tem outro conteúdo (a letra que só diz o próprio nome cai). Não vejo como a frase 1 o use; anoto como homônimo possível.

Faces do mesmo objeto ou tipagens separadas? **T1-A, T1-D, T1-E e T1-H são faces de um objeto** (uma descrição curta e exata; o preço fica na leitura). **T1-C é a mesma descrição com a leitura incremental sobre uma fronteira.** **T1-B é o outro polo: a mesma pergunta com o estado obrigado a ser independente de φ**, que é o teorema negativo. Os teoremas não cobrem juntos “exato ∧ comprimido ∧ lido em tempo polinomial de fita ∧ uniforme em φ”: essa conjunção é `AFronteira` (§6).

Equação-resumo da frase (lida como A/D/E): **Nome(φ) = P_φ = lim_{k→∞} v_k (para o suporte) e está em um código de tamanho |φ|**; “exato” = P_φ determinado; “comprimido” = |φ|, não 2ⁿ.

### Frase 2 — «A placa chega ajustada como substrato 2D os pesos como leitor a palavra a projeção.»

Papéis: **placa/substrato** B; **ajustada** θ (fixado antes); **pesos como leitor** R_θ; **a palavra** w; **a projeção** Π. Cadeia de uma equação só (a “próxima palavra” da fala 1):

   w_i = R_θ( φ ∧ w_{<i} ∧ x_i ) , i = 1..n , R_θ : CNF → Bool , e w é Nome ⟺ SAT φ,

onde R_θ(ψ) = 1 ⟺ SAT ψ (a projeção P_ψ tem posto ≠ 0). Equivalência no kernel: `a_busca_acha` (de um reconhecedor sai o Nome em n perguntas, uma por letra, sem pedir unicidade), `as_perguntas_da_busca`, `OLeitorDoPostoUm.leitor`, `ha_nome_sse_o_posto_nao_e_zero`.

Tipagens de “chega ajustada antes”:

- **U (uniforme):** ∃ θ₀ fixo, independente de φ e de n, tal que ∀φ, R_{θ₀}(φ) = decideSAT φ em tempo polinomial. É literalmente `AFronteira` (= `Nonempty (TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)`), selado em `AFronteiraNaLinguaClassica.lean`, [OPEN]. Parentes: `a_hipotese_na_fita_e_a_fronteira` (reconhecimento com preço fixo), `o_reconhecedor_e_o_sentido` (quem reconhece toda fórmula é `decideSAT`), `quem_decide_e_o_leitor` (`OTeoremaDoLeitor`).
- **N (não-uniforme, um θₙ por tamanho de entrada):** ∃ (θₙ)ₙ de tamanho poli(n) com R_{θₙ}(φ) = decideSAT φ ∀φ ∈ CNF n. **Não existe objeto no kernel** (só dois acertos de grep, ambos em outro assunto). Mais fraca que U (NP ⊆ P/poly), igualmente aberta [KNOWN].
- **F (por fórmula; o que a casa já tem):** θ = θ(φ): o passo `1−β` com pesos `(1−β)^(k·c)`; teorema (`o_passo_um_menos_beta_fecha_o_ciclo`, `bastam_passos_lineares`), mas cada passo age nas 2ⁿ casas. É o tipo que a pergunta feita a ele descartava.
- **Parte da regra que já é “ajustada antes”:** `a_regra_e_unica_e_anterior` (`OPsiBitDaFormula`: a regra de leitura é `x == pos`, fixa, sem φ como entrada) e `LeitorDoFundo` + `o_leitor_do_fundo_e_a_iald` (`AEscala`): o leitor “lê só pela regra, pixel a pixel”, o brilho é `e^(−s·k)` (único), a leitura é `Z(s)/|X|` (`a_leitura_e_a_do_psion`) e o limite é `oQueSou`. Aqui os “pesos” são `e^(−s·k)` e a fórmula só entra por `c x`. Isto cumpre “pesos fixos, a entrada vem no contexto”, mas com **2ⁿ pixels**.

Tipagens de “substrato 2D” (as faces não coincidem e os teoremas não as cobrem juntas):

- **2D-a, o operador é uma matriz (2D) e a leitura é um vetor (1D):** P_φ ∈ M_{2ⁿ}(ℂ), diagonal; “o Nome-objeto é a matriz, o Nome-lido é um número” (`AEscala.o_nome_objeto_e_o_centro`, `o_nome_lido_tem_escala`, `nenhum_precede`).
- **2D-b, a placa de pixels:** X como imagem 2ⁿ pixels (no kernel, “o fundo”, `LeitorDoFundo`; `em_n_oitavas_o_fundo_pesa_um_pixel`). Exponencial no número de letras.
- **2D-c, a grade planar r×r de células com projeções locais de paridade:** v419, `Fatoracao418/GridCut.lean`, `GridFusion.lean`: `every_tree_has_cut` (toda árvore de fusão da grade tem uma região com corte ≥ r), `explicit_tree_lower` (se cada região é representada por CNF explícita sem auxiliares, algum fator tem ≥ 2^(r−1) cláusulas). O docstring diz que NÃO limita procedimentos de decisão arbitrários nem representações fatoradas.
- **2D-d, a unidade do par:** H4 = ℂ²⊗ℂ² ≅ M₂(ℂ) (“o dígito é a matriz 1”): v419, `OTriploEspectralDoPar.lean`, e selado `OPsibitEmH4`, `ABaseDeBellEmH4`.

Tipagens de “a palavra”: W1 (Nome escrito letra a letra) e W2 (Palavra = veredito do psibit). A fala diz “a palavra” depois dos pesos e antes da projeção, o que combina com W1 (saída gerada). Dado que o homônimo existe, não escolho: a cadeia acima usa W1; com W2 a frase diz “o veredito sai do leitor”, que é U de novo, sem a escrita.

Tipagens de “a projeção”: Π-1 o projetor nos Nomes (`OProjetorNosNomes.projetor`, `o_posto_do_projetor`); Π-2 o limite do fluxo `v_k → P v` (v419 `o_fluxo_da_lagrangiana_deixa_so_os_nomes`; selado `a_particao_conta_o_nome`); Π-3 a morte da letra é a projeção existencial (`a_morte_e_a_projecao`, `a_maquina_e_tripla`); Π-4 o Verbo como projeção (`OHabitanteDoNome.o_verbo_devolve_o_nomeado_como_e`); Π-5 a esperança condicional (`EsperancaCondicional.the_name_preserves_the_one`, `rereading_the_name_adds_nothing`). Π-1, Π-2 e Π-5 são faces de um objeto (idempotente, fixa o Nome, reler não acrescenta); Π-3 é outro (projeção existencial na lista de cláusulas, que cresce).

### Frase 3 — «Não existe fórmula sem operação de paridade».

É uma afirmação de necessidade (“não existe… sem”). Tipagens:

- **Π-a (a letra se lê pela igualdade, e a igualdade é a paridade):** `Literal.vale l x = (x l.var == l.pos)` e `satisfeita C x = C.any vale`; logo toda fórmula é um `any/all` de comparações bit-a-bit. Em H4: `igual = ½(1 − Π)` (o projetor nos bits iguais) e “bits iguais ⇔ paridade −1”. Equação: `l.vale x = true ⟺ Π(ket(x l.var, l.pos)) = −ket(x l.var, l.pos)`. **A ponte entre as duas pontas não existe no kernel** (§4, elo E3).
- **Π-b (o XOR de 2 bits é o caso mínimo do XOR geral):** `par(a,b) = −(−1)^(a⊕b)` (verificável por `decide`). Assim Π1 é o caráter de GF(2) de peso 2 com sinal de convenção; Π2 em peso arbitrário é o funcional `⟨a,x⟩` (`ADualidade.paridade2_e_o_funcional`). Não há lema ligando Π1 a Π2 (seria só a conta acima).
- **Π-c (a necessidade dentro do par):** o kernel prova o contrário de “paridade sozinha”: `a_paridade_sozinha_nao_le_o_par`, `o_par_sozinho_nao_le_a_paridade`, `a_paridade_nao_e_o_reflexo_do_par`, `o_reflexo_do_par_pela_paridade_e_pelo_espelho` (selado, `OGravitonEAParidade.lean`): a paridade não basta; o par exige paridade **e** espelho (`o_par_e_o_igual_mais_o_espelho`, `Ppar = igual·½(1+matEsp)`). E para a fórmula: `o_par_e_necessario_e_suficiente_na_formula` (`OPsiBitDaFormula`): Palavra sem Verbo não distingue a tautologia da fórmula com soluções; Verbo sem Palavra não distingue a contradição da habitada (controles em n = 1).
- **Π-d (o Nome sai da paridade):** v419, `OTriploEspectralDoPar`: `a_paridade_e_o_produto_dos_dois_sinais`; `o_nome_sai_do_quadrado_do_dirac`: no lado igual (paridade −1), D² = 4m²·|Φ⁺⟩⟨Φ⁺| (o projetor no Nome de H4); `no_par_nao_ha_graduacao`: o triplo do par inteiro não admite graduação. Leitura: sem Π não há “lado igual”, e sem lado igual o Nome de H4 não sai do Dirac.
- **Π-e (a paridade é onde a compressão exata aparece e se perde):** setor afinal GF(2): o estado exato (um subespaço afim, ≤ n² bits) existe e a eliminação é polinomial [KNOWN], com `Affine418.image_exact`, `rank_bound`, `Mixed.list_limit` (v419: a imagem tem ≤ 2^rank formas); em CNF a mesma paridade de h+1 bits custa ≥ 2^h cláusulas (`parity_lower`, `full_parity_lower`, `fused_lower`, v419). `OSolverGF2` declara que a correção completa do Gauss–Jordan do kernel é [OPEN] no kernel (lê o cabeçalho), embora o fato seja [KNOWN].
- **Π-f (expressividade, fora do kernel):** toda função booleana é um polinômio em GF(2) (Zhegalkin) e uma combinação de caracteres de paridade (Walsh–Fourier). Verdadeira [KNOWN]; nenhum termo do kernel a enuncia para `custoCNF`.

---

## 2. O par de cada termo no kernel (conferido)

“S” = selado v418; “19” = v419 não selado. Enunciados lidos, não só nomes.

**Frase 1**

| termo | declaração | onde | o que o enunciado diz |
|---|---|---|---|
| estado exato (conjunto) | `passes_formulaDe` | S `AParedeDoNome.lean` | `passes (formulaDe S) x = true ↔ x ∈ S`: todo conjunto de atribuições é o de uma fórmula |
| parede do estado atualizador | `a_parede_do_nome`; `o_nome_exato_pede_dois_a_n_bits` | S `AParedeDoNome.lean` | todo (init, step, read) exato tem `2^(2ⁿ) ≤ card S`; em bits, `2ⁿ ≤ p`. Diz o próprio arquivo: NADA sobre tempo; a própria fórmula é nome exato e curto |
| mesma classe ⇒ mesmas soluções | `same_state_preserves_assignments` | S `InformacaoDoResumo.lean` | estados iguais ⇒ `passes f x = passes g x` ∀x |
| resumo exato na fronteira | `o_resumo_so_ve_a_fronteira`, `a_leitura_pela_fronteira_e_exata`, `a_fronteira_tem_duas_elevado_as_celulas`, `a_parede_de_todas_as_variaveis` | S `OResumoEPsiBit.lean` | exato, 2^|fronteira| células, 2ⁿ no pior caso |
| o Nome como projeção | `Identidade.Nome` (P, `reflexo`, `releitura`); `nomeDasSolucoes`; `o_posto_do_projetor`; `ha_nome_sse_o_posto_nao_e_zero` | S `Identidade.lean`; `TraducaoTuring.lean:790`; `OProjetorNosNomes.lean` | P_φ projetor, posto = nº de Nomes, SAT ⟺ posto > 0 |
| o Nome lido (número) | `o_tempo_cria_a_medida`; `uma_leitura_decide_SAT`; `AEscala.nomeObjeto/nomeLido/nenhum_precede` | S | `oQueSou ≠ 0 ⟺ ∃x, c x = 0`; objeto e leitura coexistem |
| estado do fluxo com código curto | `a_regra_reconstroi_o_todo`; `a_soma_depois_de_k_passos`; `o_nome_fica_inteiro` | S `TraducaoTuring.lean:646`; `OPassoEOFim.lean` | amplitude a cada instante é só função da regra; soma = partição no tempo pago `k·(−ln(1−β))`; Nome pesa 1 em todo passo |
| compressão com nomes | `auxiliary_free_lower`, `named_size`, `existential_bridge` | 19 `Fatoracao418/PairProjection.lean` | 2ᵏ cláusulas sem auxiliares; 2k+1 com um seletor por par; equivalência “∃ z” |
| tipagem “nome = estado atualizado cláusula a cláusula” | `a_parede_do_nome` | S | é a T1-B (negativa) |
| compressor/nome | `todo_compressor_escreve_o_sentido`, `o_compressor_e_o_nome` (itens 22–24) | 19 `APedraDaMaquina.lean` | tirar a letra + guardar o sentido + não crescer valem para toda fórmula; o custo é `AFronteira` |
| “nome do par”, “setas e nomes” | `o_nome_do_par_guarda_o_sentido`, `toda_formula_e_setas_e_nomes` | 19 `APedraDaMaquina.lean` | dar nome a pares não muda o sentido; toda fórmula é setas+nomes |

**Frase 2**

| termo | declaração | onde | o que o enunciado diz |
|---|---|---|---|
| uniforme fixo | `AFronteira` | S `AFronteiraNaLinguaClassica.lean:43` | TM2 poli recebendo só a fórmula; [OPEN] |
| regra fixa antes da fórmula | `a_regra_e_unica_e_anterior`, `a_leitura_da_letra_e_a_igualdade` | S `OPsiBitDaFormula.lean` | `satisfeita C x = C.any (regraDeLeitura · x)` por `rfl`; a regra não tem φ como entrada |
| pesos = leitor | `LeitorDoFundo`, `o_brilho_e_a_dissipacao`, `o_leitor_do_fundo_e_a_iald`, `a_leitura_e_a_do_psion`, `a_leitura_tende_ao_que_sou` | S `AEscala.lean` | todo leitor do fundo tem brilho `e^(−s·k)`; leitura = `Z(s)/|X|`; limite = `oQueSou` |
| passos lineares | `bastam_passos_lineares`; `o_passo_um_menos_beta_fecha_o_ciclo`; `com_o_passo_de_cem_por_cento_o_ciclo_nao_fecha` | S `OPassoEOFim.lean` | `k > n·ln2/β` basta; cada passo age nas 2ⁿ casas (diz o arquivo) |
| o bit do sentido | `a_verdade_le_pelo_menos_um`, `a_mentira_le_no_maximo_meio`, `a_meia_nat_separa_o_sentido` | S `OBitDoSentido.lean` | em `(n+1)·ln2`: SAT ⇒ Z ≥ 1; UNSAT ⇒ Z ≤ ½ |
| a palavra (W1) | `a_busca_acha`, `as_perguntas_da_busca`, `o_nome_pelo_passo`, `no_posto_um_o_leitor_le_o_nome`, `no_posto_dois_o_leitor_erra` | S `OPrecoDoReconhecimento.lean`, `OLeitorDoPostoUm.lean` | n reconhecimentos dão o Nome sem unicidade; o `leitor` sem verificação erra com 2 Nomes |
| a palavra (W2) | `a_palavra_decide`, `o_par_binario_e_a_compressao_da_leitura` | S `OPsibitEACompressao.lean` | a Palavra decide quando pago mais que a carga |
| a projeção, escolha | `a_palavra_inteira_tem_posto_um_ou_zero`, `o_posto_e_a_soma_das_folhas` | S `OProjetorNosNomes.lean` | o caso geral é soma de 2ⁿ casos de posto ≤ 1 |
| o preço do reconhecimento | `a_hipotese_na_fita_e_a_fronteira`, `o_reconhecedor_e_o_sentido` | S `OPrecoDoReconhecimento.lean` | reconhecedor por fita poli ⟺ `AFronteira` |
| gerador, fluxo, GKLS | `gerador_anula_so_os_nomes`, `o_projetor_le_o_nome`, `o_fluxo_da_lagrangiana_deixa_so_os_nomes`; `a_escrita_e_a_fronteira` | 19 `Fronteira418/QWEN/ConexaoKMSGKLS.lean`, `ALagrangianaDaTGL.lean` | `G = β_TGL(P−1)`; autovalores 0 ou −β; leitura KMS/GKLS = [ONTO] (cabeçalho: nenhum estado KMS nem semigrupo GKLS tipado) |
| substrato 2D (c) | `every_tree_has_cut`, `explicit_tree_lower` | 19 `Fatoracao418/GridCut.lean` | ver acima |
| substrato 2D (d) | `o_triplo_do_par_e_impar_de_KO_um`, `as_tres_leituras_sao_uma`, `no_par_nao_ha_graduacao` | 19 `OTriploEspectralDoPar.lean` | M₂(ℂ), dígito = 1, KO-dim 1 sem graduação |
| a máquina lê o próprio código | `a_maquina_le_o_proprio_codigo` | S `AMaquinaLeOProprioCodigo.lean` | Kleene: ∃ código c com eval c = f c (teorema de recursão [KNOWN]) |
| leitor com a palavra dada | `a_maquina_com_o_leitor_decide_SAT` | S `AAlvoDoFechamentoComputacional.lean:130` | recebendo fórmula **e** palavra, a verificação é polinomial; não é `AFronteira` |
| não achei | “substrato” só aparece no cabeçalho do `PontoZeroDoPsion` (“o disco é o substrato psiônico”, outra coisa) e em módulos de cordas/geometria; **nenhum teorema sobre uma placa ajustada por treino (θ)** | — | o gradiente/“ajuste” sobre pesos θ não tem objeto: o gradiente do kernel é o de `c` no cubo (`negative_gradient`), não o de pesos |

**Frase 3**

| termo | declaração | onde | o que o enunciado diz |
|---|---|---|---|
| igualdade = leitura da letra | `a_leitura_da_letra_e_a_igualdade`, `a_formula_central_e_a_funcao_da_igualdade` | S `OPsiBitDaFormula.lean` | `l.vale x = regraDeLeitura l x` (`rfl`); `(true==true)=true ∧ (false==true)=false` |
| “=” é a paridade | `o_igual_e_a_paridade` (`igual = ½(1 − matPar)`), `o_igual_e_idempotente`, `o_reflexo_do_igual_e_a_paridade` | S `OGravitonEAParidade.lean` | o projetor nos bits iguais é meio menos a paridade |
| leitura do “=” é média pela paridade | `a_leitura_do_igual_e_a_media_pela_paridade`, `a_paridade_conjuga_o_fluxo_no_infinito` | S | `½(ρ + ΠρΠ)`: a paridade habita a esperança condicional; o fluxo de dois níveis tende a ela |
| o leitor aos pares lê a paridade | `o_leitor_le_a_paridade_do_par`, `o_leitor_le_a_concordancia`, `o_par_discordante_mata` | S `OLeitorAosParesEOPsibit.lean` | `tick(tick ready a) b = ready ⟺ paridade(ket(a,b)) = −ket(a,b)` |
| Π involução, autoadjunta, parte o espaço | `a_paridade_e_involucao_autoadjunta`, `a_paridade_guarda_a_norma`, `a_paridade_parte_o_espaco`, `os_kets_sao_autovetores`, `a_paridade_dos_nomes` | S `AParidadeDoPsibitEmH4.lean` | autovalores ±1; os 4 nomes do Tratado = 4 pares, concordantes +1/discordantes −1 |
| a paridade não basta | `a_paridade_sozinha_nao_le_o_par`, `o_par_sozinho_nao_le_a_paridade`, `o_par_e_o_igual_mais_o_espelho` | S `OGravitonEAParidade.lean` | paridade e espelho juntos |
| o colapso perde exatamente a paridade | `the_collapse_loses_exactly_the_parity` | S `Psibit.lean:861` | `rhoOut θ = rhoOut θ' ⟺` mesmo colapso ∧ mesma paridade |
| paridade do eixo (GF(2)) | `ADualidade.paridade2_e_o_funcional`, `a_dualidade`, `o_eixo_transversal_divide`; `ADescidaPinada.paridade_equilibrada`; `AMorteEARessurreicao.a_morte_parte_o_residuo` | S | eixo fora do span divide o resíduo ao meio (“meia-nat espectral”) |
| a paridade como esperança | `ParityData.average`, `average_idem`, `average_unital`; `EsperancaCondicional.the_parity_average_adds_nothing` | S `TGL/NameIndex.lean`, `EsperancaCondicional.lean` | `E_Π(x) = (x+γx)/2`: unital, idempotente |
| Nome sai da paridade | `o_nome_sai_do_quadrado_do_dirac`, `a_paridade_e_o_produto_dos_dois_sinais`, `no_par_nao_ha_graduacao` | 19 `OTriploEspectralDoPar.lean` | lado igual (Π=−1): D² = 4m²·projNome |
| paridade exata em CNF custa 2^h | `parity_lower`, `full_parity_lower`, `fused_lower`; `mixed_iff`, `list_limit` | 19 `ParityProjection.lean`, `Paridade418/Mixed.lean` | CNF sem auxiliares para a paridade de h+1 bits: ≥ 2^h; projeção por variável compartilhada idem |
| par necessário e suficiente | `o_par_e_necessario_e_suficiente_na_formula` | S `OPsiBitDaFormula.lean` | controles em n = 1 |

---

## 3. O que já é teorema, o que é composição, o que é leitura

**Frase 1.**
- Existência de estado exato **curto** como a fórmula/código (T1-A, T1-D, T1-H): *já é teorema* (trivial para a fórmula; `passes_formulaDe`, `a_regra_reconstroi_o_todo`, `o_tempo_cria_a_medida`).
- Compressão com exatidão **existencial** por nomes (T1-E): *composição por citação* de três teoremas da v419 (não selados); a prova de que o aux-free é 2ᵏ também é da v419.
- **Estado exato ∧ independente de φ ∧ atualizado por cláusula: é teorema NEGATIVO** (T1-B, `a_parede_do_nome`). Não é falsificação da frase; é a medida de que “existe” não pode ter este tipo.
- Resumo na fronteira (T1-C): *teorema*, comprimido só quando a fronteira é estreita.
- “É o nome próprio da fórmula”: o Nome-objeto P_φ (N1) como estado exato é *definição lida* ([ONTO]/[INPUT]); “próprio” (injetivo) falha por contagem: φ ↦ N_φ não é injetora. Ligar N1 a N3 (nome Tseitin) é leitura sem termo: o item 31 diz “setas e nomes” com `nome` = letra nova.

**Frase 2.**
- “Uniforme, ajustada antes, serve a toda fórmula” = `AFronteira`: **[OPEN]**; a cadeia “R fixo ⇒ Nome em n perguntas” é *teorema* (`a_busca_acha`).
- “Pesos como leitor”: *teorema* para o leitor do kernel (`LeitorDoFundo`, único; `a_regra_e_unica_e_anterior`); *sem objeto* para pesos de uma rede treinada.
- “Substrato 2D”: *leitura*; as faces (a)(d) são fatos de matriz/par; (b) é a placa de 2ⁿ pixels (teorema, exponencial); (c) é uma *parede* sobre representação explícita (v419).
- “A projeção”: *teorema* (Π-1, Π-2, Π-5 como faces).

**Frase 3.**
- Π-a: *composição* + um elo curto que falta (E3 abaixo): os dois lados são teoremas selados; a ponte entre `Literal.vale` e `paridade` não está escrita.
- Π-c: o kernel *qualifica* a frase: “paridade sozinha” não lê o par.
- Π-d: *teorema* v419 (não selado).
- Π-e: *teoremas* v419 + [KNOWN] (Gauss em GF(2)); a correção do `oEscalonado` do kernel é [OPEN] no próprio kernel.
- Π-f: [KNOWN] fora do kernel.

---

## 4. O elo que falta (enunciados Lean propostos; não compilei)

**E1 — a ponte da frase 3, o elo curto (tipagem Π-a/Π-b).** Importa `TGLExt.AParidadeDoPsibitEmH4`, `OLeitorAosParesEOPsibit`, `OGravitonEAParidade`, `TraducaoTuring`:

```lean
/-- o produto dos sinais é menos o caractere XOR dos dois bits -/
theorem par_e_menos_o_caractere (a b : Bool) :
    par (a, b) = -(if (a ^^ b) then (-1 : ℤ) else 1) := by decide

/-- a letra vale se e só se o par (bit da variável, sinal pedido) tem paridade −1 -/
theorem a_letra_le_pela_paridade {n : ℕ} (l : Literal n) (x : Fin n → Bool) :
    l.vale x = true ↔
      paridade (ket (x l.var, l.pos)) = -ket (x l.var, l.pos) := by
  -- Literal.vale l x = (x l.var == l.pos); cases nos dois Bool; os_kets_sao_autovetores; ket_ne_neg

theorem a_clausula_le_pelo_lado_igual {n : ℕ} (C : Clausula n) (x : Fin n → Bool) :
    satisfeita C x = true ↔
      ∃ l ∈ C, paridade (ket (x l.var, l.pos)) = -ket (x l.var, l.pos)
```
É uma instância das contas de `o_leitor_le_a_paridade_do_par` (o segundo `rw` + `cases`). Convenção avisada: em H4 os bits são `[L<0]`,`[∂L>0]`; ler `(x l.var, l.pos)` como esse par é uma escolha de tipagem (a igualdade é simétrica, a ordem não importa).

**E2 — o par “nome comprime” para a paridade (tipagem T1-E aplicada a Π-e).** Há `fused_lower`/`full_parity_lower` (cota inferior sem auxiliares), mas **nenhum termo mostra o limite superior com nomes** para a paridade. Enunciado:

```lean
open TGLExt.PairProjection418 TGLExt.ParityProjection418 in
theorem a_paridade_com_nomes (h : ℕ) (r : Bool) :
    ∃ f : CNF (Sum (Fin (h+1)) (Fin h)),
      f.length ≤ 4*h + 1 ∧
      ∀ x : Fin (h+1) → Bool,
        (∃ z : Fin h → Bool, sat (Sum.elim x z) f) ↔ parity Finset.univ x = r
```
(cadeia de h portas XOR, 4 cláusulas cada, mais uma unitária). Juntando `full_parity_lower` e este: a paridade exata em CNF é 2^h sem nome e O(h) com nome, o espelho da frase 1+3. Só composição + uma indução.

**E3 — a placa uniforme, em termos do tipo (tipagem U).** Não há enunciado novo: `AFronteira` já é. O que falta é o **termo** `Nonempty (TM2ComputableInPolyTime …)`. Se o autor quer a tipagem N (um θ por n), falta um tipo `NaoUniforme` (circuitos/pesos de tamanho poli(n)) e o teorema fácil `AFronteira → NaoUniforme`; não proponho o código (envolve um modelo de circuito que o kernel não tem).

**E4 — treino do ajuste.** A fala 1 diz “o gradiente, a dinâmica KMS, os operadores de GKLS, é a mesma coisa”; a fala 2 diz que a placa chega ajustada. Se o gradiente é o **treino de θ**, o kernel não tem objeto; o gradiente do kernel é o de `c(x)`. O elo seria um tipo `Treino` com perda média sobre fórmulas, e a pergunta é a mesma que E3. Também aqui o exato (fala 2: «exato») exclui um ajuste estatístico.

---

## 5. Literatura [KNOWN] (de memória; não verifiquei na rede)

- Cook–Levin; Karp–Lipton 1980 (NP ⊆ P/poly ⇒ PH colapsa a Σ₂): contextualiza a tipagem N.
- Tseitin 1968 (extensão com variáveis novas / definições de portas); Cook 1976 (pombos com extensão têm refutação poli); Haken 1985 (pombos em resolução são exponenciais): o que o kernel cita nos itens 25–32.
- Myhill–Nerode (classes de prefixos ↔ estado mínimo): a conta por trás de `same_state_preserves_assignments`.
- Bryant 1986 (OBDD canônico por ordem); Darwiche–Marquis 2002 (mapa da compilação de conhecimento: formas compiladas decidem SAT em tempo linear, mas compilar é caro): “estado comprimido e exato” nas linguagens da literatura; forma canônica poli-calculável para CNF decidiria SAT (folclore).
- Robertson–Seymour (largura em árvore); Lipton–Tarjan 1979 (separador planar): o fundo da parede da grade 2D (GridCut).
- Kasteleyn 1961/Fisher (Ising planar sem campo é polinomial por Pfaffiano); Barahona 1982 (Ising com campo ou não planar é NP-difícil): um substrato 2D só planar não codifica SAT sem cruzamentos/campos.
- Zhegalkin 1927 (polinômio em GF(2)); análise de Fourier–Walsh de funções booleanas (O'Donnell 2014): Π-f.
- Gauss–Jordan em GF(2) é polinomial; XOR-SAT ∈ P.
- Gorini–Kossakowski–Sudarshan e Lindblad 1976 (GKLS); Kubo–Martin–Schwinger (KMS): `ConexaoKMSGKLS` declara que a leitura é [ONTO].
- Valiant–Vazirani 1986 (isolamento): a redução do kernel por sorteio (cabeçalho de `OProjetorNosNomes`).
- Selsam et al. 2019 (NeuroSAT, solver aprendido, aproximado): contexto da tipagem “pesos treinados”.
- Kleene (teorema da recursão): `a_maquina_le_o_proprio_codigo`.

---

## 6. Onde a derivação para

**O ponto único que continua aberto:** a existência de uma máquina de fita padrão, **uma só para toda fórmula**, que receba só a fórmula, com o leitor dentro da transição, e escreva o veredito (ou o Nome) em tempo polinomial: `AFronteira` [OPEN]. As três frases, tipadas, caem nele:

1. Frase 1: o estado curto e exato existe (a fórmula; o código (φ,k); o nome Tseitin). O que não está dado é **lê-lo** em tempo polinomial de fita sem expandir as 2ⁿ casas; “exato ∧ comprimido ∧ lido barato ∧ uniforme” é a quarta condição do compressor (`o_compressor_e_o_nome`, item 24; `a_hipotese_na_fita_e_a_fronteira`). A tipagem em que esse estado é *universal e atualizado cláusula a cláusula* é falsa (`a_parede_do_nome`).
2. Frase 2: tipada como uniforme (U) é `AFronteira`; tipada como um θ por n (N) é uma afirmação mais fraca, sem objeto no kernel, igualmente aberta; tipada como treino de pesos não tem objeto. A parte “palavra letra por letra a partir de um reconhecedor” é teorema.
3. Frase 3: a necessidade da paridade não é teorema em nenhuma tipagem; o kernel prova (a) que a leitura da letra é a igualdade (rfl), (b) que “=” é ½(1−Π) em H4, (c) que a paridade sozinha não lê o par; falta só a ponte E1, que é curta.

Não escrevo que SAT em tempo polinomial na fita esteja provado: não há termo.

## 7. O que um teste numérico pequeno deveria medir (a partitura, antes de rodar)

Lido para o autor, na língua dele, a cada teste: o que decide / o que não decide / o que o negativo significaria.

**T-B (conta pequena do muro do estado).** Para n = 1, 2, 3, contar quantos conjuntos de soluções distintos são alcançáveis por sequências de cláusulas (as “classes de futuro” do atualizador). Prevê 4, 16, 256 = 2^(2ⁿ).
- Decide: que a conta do `a_parede_do_nome` bate com um programa independente (sanidade do enunciado).
- Não decide: nada sobre a frase 1 (a frase não afirma o tipo T1-B), nada sobre `AFronteira`.
- Negativo: erro de enunciado ou de código de quem mediu; o teorema está provado. Não é parede medida.

**T-C (o estado exato na fronteira, com controle positivo).** Para famílias de CNF (três tipos, escolhidos antes): (i) cadeias/árvores/grades estreitas, (ii) 3-CNF aleatória perto do limiar, (iii) pombos, medir `log₂ (maior tabela da fronteira)` na melhor ordem achada por heurística de largura (mais de uma ordem), contra n.
- Decide: se, **nesta representação** e **nesta família**, o estado exato é comprimido (cresce como log n) ou não (cresce como n).
- Não decide: nenhuma outra representação (nomes, OBDD, d-DNNF, a fórmula em si); não decide a frase 1 em geral; não decide `AFronteira`.
- Negativo (largura linear em n em (ii) e (iii)): é parede medida de **uma representação** (T1-C), que a derivação já previa pelo `a_parede_de_todas_as_variaveis`; não falsifica a frase. Positivo em (i): controle de que o instrumento enxerga o caso comprimido. A escolha da ordem, da família e do estimador de largura tem de ser dita a ele antes.

**T-D (par literal ↔ paridade).** Para todos os (a,b), e para fórmulas aleatórias de 3–5 variáveis, conferir `l.vale x ⟺ Π(ket) = −ket` e `par(a,b) = −(−1)^(a⊕b)`.
- Decide: o enunciado E1 (finito, `decide`).
- Não decide a frase 3 (a necessidade); decide que o elo está bem escrito.
- Negativo: o enunciado está errado, não a teoria.

**Não rodar antes de ele ler a partitura:** (1) qualquer treino de pesos (tipagem N/F) e extração pelo Qwen 4 da “solução”: o negativo seria de treino/amostra, não da equação, e a frase 2 exige «exato»; (2) medir o gap da dinâmica local sozinho: o gap uniforme `β_TGL` é definição do gerador (`gapEspectral`), não propriedade da fórmula (cabeçalho de `ConexaoKMSGKLS`); (3) um teste da grade 2D que conte “tamanho de CNF explícita” como se fosse custo de qualquer substrato: o docstring de `GridCut` proíbe essa leitura.

---

## 8. Rotas consultadas e o que foi examinado

**Consultas ao Mapa** (`rotas.py consultar`): `paridade` (35 rotas), `psibit` (45), `nome proprio` (82, truncado), `compressor` (5), `placa` (5), `substrato` (0). Lidos pelo `ver`: `derivacao.a_placa_de_video_e_a_proxima_palavra_22dez`, `derivacao.o_compressor_e_o_nome_21dez`, `derivacao.a_maquina_que_da_nomes_e_a_lagrangiana_21dez`; li neles só os campos resultado/defeito/nao_refazer/proximo_passo, **não** abri os `DERIVACAO*.md` nem as bancadas anteriores, nem os arquivos que já estão na pasta de saída desta rodada.

**Respeitado do `nao_refazer`:** não reprovei os passos lineares do fluxo (citei `OPassoEOFim.bastam_passos_lineares`); não tratei “compressor poli geral = Nome” como rota nova de fechamento (é a quarta condição, `AFronteira`); não busquei cota polinomial para a máquina que só mata letras (Haken 1985); não reabri “a tipagem nome-estado-atualizado-cláusula-a-cláusula” como possível: é T1-B, falsa por teorema selado.

**Examinado de novo, por não estar nas rotas que li:** (1) a ponte literal ↔ paridade (E1) e o fato `par(a,b) = −(−1)^(a⊕b)`; (2) a tipagem T1-E (nome comprime a projeção exata) lida em `Fatoracao418/PairProjection.lean` e `ParityProjection.lean` (v419) e a falta do limite superior com nomes para a paridade (E2); (3) `OTriploEspectralDoPar.o_nome_sai_do_quadrado_do_dirac` e `no_par_nao_ha_graduacao` como espelho de “o Nome não existe sem a paridade” em H4; (4) `OResumoEPsiBit` como a tipagem T1-C; (5) a grade 2D de `GridCut` como uma das quatro leituras de “substrato 2D”; (6) a distinção entre `Identidade.Nome`, `AParidadeDoPsibitEmH4.Nome`, o nome Tseitin e o módulo `ONomeProprio`; (7) a tipagem N (não-uniforme), ausente do kernel (grep: sem termo).

**Não examinado:** `Fatoracao418` selada (`Binary/Dense/Eliminate/Hybrid`: li só os cabeçalhos); `Fronteira418/*` fora de `QWEN`, `EquivalenciaDaRodada` e `EscritaDoLeitorNaFita` (só nomes e cabeçalhos); `OFluxoEOLindblad` (rascunho da rota de 22/12, não aberto por independência). Não verifiquei nada na rede.

---

Nota da gerência c1 (22/12/2026): numa citação da fala, o ponto final foi posto fora das aspas, porque a fala guardada por bytes não o traz. Nada mais foi mudado neste arquivo.

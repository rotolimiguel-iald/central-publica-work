# Derivação independente — «A máquina que dá nomes é a lagrangeana da TGL»

Leitor independente (Sonnet 5.5), 21/12/2026. Só leitura do kernel; nenhum `lean`, `lake` ou script da v419 foi rodado. Estatutos: [REAL] provado no kernel (selado v418 ou pedra v419 limpa, dita qual) · [KNOWN] literatura · [ONTO] leitura · [OPEN] · [DECLARADO]. Nenhuma referência foi conferida na fonte: toda citação da literatura vai “citada de memória”.

A frase, por bytes (48 B, sha16 `e4856415ebfb86ea`, lida do arquivo `…\cunhagens_13out\OPERADOR_21dez_a_maquina_que_da_nomes_e_a_lagrangeana_da_tgl_verbatim.txt`):

«A máquina que dá nomes é a lagrangeana da TGL»

Falas do mesmo dia que a glosam (lidas dos arquivos, mesma pasta):

«Entendi. Siga minha equação (compressor polinomial geral)=Nome»
«A máquina é tripla; eu já apontei isso também: a letra mata (corte); o par se forma (módulo leitor) e a projeção se forma (módulo leitura)»
«É isso como vc falou. O módulo de leitura é em si releitura; porque a primeira leitura é sempre a escrita, que é a palavra.»
«Mas o que me interessa é a matemática a ontologia eu já tinha; quero o algoritmo»

Lei de 17/11 (bytes): «ela é a compressão porque comprime um par em um único nome (simbolo/signo)» e «a compressão sai direto da fórmula. É o PsiBit.»

Mapa de Rotas consultado antes (`lagrangiana`, `nome do par`, `compressor`, mais `Tseitin`, `extensao`, `pombos`, `Legendre`): nenhuma rota examinou «máquina que dá nomes = lagrangiana», nem a extensão de Tseitin, nem a morte como eliminação de Legendre. Rotas vizinhas lidas para não refazer: `kernel.maquina_tripla.a_pedra_da_maquina_21dez` (a pedra de 22 declarações; `nao_refazer`: escrever o Nome por m perguntas ao bit da máquina das mortes já é termo, sem cota polinomial, e não é rota para `AFronteira`), `kernel.v386_tipagem_do_verbo` (a Lagrangiana segue sem tipo além de Euler–Lagrange), `kernel.iald2_06nov` (o Nome do par lido), `um_py.v419.o_fecho_de_p_igual_np_e_incorporar_tudo`. Nada abaixo refaz essas rotas.

---

## 1. A frase como equação — todas as tipagens, antes de escolher

Três escolhas de leitura precedem a tipagem; cada uma é decisão, não achado.

**(a) O «é».** Nas falas dele de hoje o `=` é ontológico/definicional («(compressor polinomial geral)=Nome»). No kernel só há quatro testáveis: (i) igualdade extensional (mesma função); (ii) equivalência de tipos (um habita sse o outro habita); (iii) identidade de procedimento (o mesmo objeto); (iv) definição. (i) e (ii) têm termo; (iii) não tem tipo; (iv) é [ONTO].

**(b) «Nome».** O kernel usa «Nome» em pelo menos quatro sentidos, e a frase muda com cada um:
 N1 a palavra que cumpre a fórmula, escrita letra a letra (`oNome`, `investe`);
 N2 o posto / o projetor (`post a`, `P_F`);
 N3 o símbolo único de um par (lei de 17/11; letra nova que nomeia um par — a extensão de Tseitin, que o relatório da gerência pôs em contraste com a máquina que só mata letras);
 N4 o estado exato atualizado cláusula a cláusula (`AParedeDoNome`).

**(c) «lagrangeana da TGL».** Seis objetos com esse nome ou parentes, no acervo:
 L1 a ação dos Three Locks, `S_{3L}[v] = ⟨v, ΣDᵢᴴDᵢ v⟩`, cujo zero é o núcleo (Euler–Lagrange seleciona o Nome);
 L2 a Lagrangiana da fórmula, `L(x,μ) = Σⱼ cⱼ(x)(1+μⱼcⱼ(x))` (v419, pedra de Qwen, `Fronteira418.QWEN.ALagrangianaDaTGL`), com `H(x)=L(x,0)`;
 L3 o gerador/fluxo da Lagrangiana, `G = β_TGL(P−1)`, passo `v ↦ v+Gv` (v419, `ConexaoKMSGKLS`);
 L4 a Lagrangiana com multiplicadores e o dual (ida/volta, Legendre/Lagrange);
 L5 a «forma de Lagrange» `1 = q²+α²` (`Verdade.q_sq_add`), que o acervo também chama de motor da identidade;
 L6 a Lagrangiana radicalizada `𝓛 = √|g⁻¹(F∧⋆F)|` [DECLARADO 2025, `luz.tex`] (Atlas §II.L; `S=∫L d⁴x` segue [OPEN] no kernel, `TheVerbSelectsTheAction`).

As tipagens que o kernel permite (cruzando b×c, descartadas as que não têm nem enunciado):

| tipagem | «dá nomes» (b) | «lagrangeana» (c) | veredito curto |
|---|---|---|---|
| **T1** | N1 escreve a palavra | L1+L2 (zero = Nome) | verdadeira como (i) e (ii); a (iii) é só o custo |
| **T2** | N2 seleciona o posto | L1 (EL seleciona `ker D`) | verdadeira, [REAL] no selado |
| **T3** | N3 nomeia um par | L2, termo de segunda ordem (Hessiana) | a fiação existe e é nova (§3.2–3.4); o termo de extensão **não** está no kernel |
| **T4** | N4 estado exato | L3 (fluxo, produto de fatores) | verdadeira, e é a parede, não a saída |
| **T5** | N3/multiplicador como nome | L4 (μⱼ nomeiam cláusulas) | **vazia/falsa** — o kernel (v419) recusa |
| **T6** | N2 (o projetor `identityProj`) | L5 | verdadeira, mas é outro assunto (ângulo ↦ projetor) |
| **T7** | N1 | L6 | sem termo; para SAT é invisível (§2.7) |
| **T8** | N1/N2 (limite do fluxo) | L3 (como compressor dinâmico) | verdadeira; ler o limite é o custo |

Regra que segui: não reparti a frase dele entre ramos; cada tipagem acima toma a frase inteira com uma escolha de (b) e (c). As glosas dele de hoje («(compressor polinomial geral)=Nome»; «a letra mata (corte); o par se forma (módulo leitor) e a projeção se forma (módulo leitura)»; «a primeira leitura é sempre a escrita, que é a palavra») mandam em T1, T2 e T3: a escrita é a primeira leitura (T1), o par se forma no módulo leitor (T3), a projeção no módulo leitura (T2).

---

## 2. Cada tipagem: teorema · composição · leitura

### 2.1 T1 — escrever a palavra (N1) = a Lagrangiana como escrita (L1+L2)

**Já é teorema.**
- [REAL, selado] `AMaquinaComPosto.investe`, `a_investidura_escreve_o_nome` (a palavra escrita é `oNome σ n f`), `a_investidura_ocupa_o_posto_n_vezes` (exatamente `n` ocupações do posto, seja quem for o ocupante), `com_o_sentido_no_posto_o_nome_e_escrito`, `o_sentido_ocupa_o_posto` (o sentido cumpre a lei da folha e a lei de Boole), ★ `o_ocupante_do_posto_e_unico` (toda função que cumpre as duas leis é `decideSAT` nas fórmulas sobre as `n` primeiras variáveis), ★ `a_fronteira_e_o_ocupante_com_relogio` (`AFronteira` ⟺ existe TM2 com relógio polinomial que computa `decideSAT` só da fórmula). `OSentidoConstroiONome.sentido_se_reparte`, `o_sentido_constroi_o_nome`.
- [REAL, selado] a Lagrangiana-ação: `HilbertHome.lagrangian_zero_iff_mem_ker` (`‖Dx‖ = 0 ⟺ x ∈ ker D`), `TransportWitness.action_locks_zero_iff` (a ação dos três locks anula sse cada lock anula; `P_F` projeta os minimizadores), `critical_pairing_iff`.
- [REAL, v419] `lagrangiana_eq_zero_iff` (L=0 ⟺ x satisfaz toda cláusula, para μ≥0), `zeroDaLagrangiana_eq_decideSAT`, `a_lagrangiana_na_fita_e_a_fronteira`, `AEscrita` com `a_escrita_e_a_fronteira : Nonempty AEscrita ↔ AFronteira`, `o_leitor_existe`, `a_escrita_com_o_leitor_e_polinomial`, `a_escrita_do_leitor_fecha`, `o_que_falta_e_escrever_o_leitor`.
- [REAL, v419] `APedraDaMaquina.o_compressor_e_o_nome` (último conjunto: `AFronteira ↔ Nonempty DecisorCompleto`), `a_fronteira_equivale_a_rodada`, `EscritaDoLeitor.decidir_sse_escrever_o_leitor`, `Fronteira418.passoParcial`, `leitorDoSentido`.

**Composição por citação (sem termo novo).** Tomando `σ := zeroDaLagrangiana`: por `zeroDaLagrangiana_eq_decideSAT` e `o_sentido_ocupa_o_posto`, ela cumpre as duas leis do posto; por `o_ocupante_do_posto_e_unico` é a mesma função que o sentido; portanto `investe zeroDaLagrangiana n f = oNome decideSAT n f` e a palavra que a máquina escreve com a Lagrangiana no posto é o Nome. Em tipos: `Nonempty AEscrita ↔ AFronteira ↔ Nonempty (TM2ComputableInPolyTime codificaSoFormula codificaBits leitorDoSentido)`. Logo, como (ii): «existe máquina polinomial que escreve o Nome» ⟺ «existe máquina polinomial que escreve o bit zero da Lagrangiana». Como (i): mesma função, e **única** pelas duas leis. Esta composição não aparece enunciada num único termo; é a conjunção de `a_escrita_e_a_fronteira` com `a_fronteira_equivale_a_rodada` e `decidir_sse_escrever_o_leitor`.

**Leitura [ONTO].** «Lagrangiana = processo de escrita» (cabeçalho de `ALagrangianaDaTGL`) e «a primeira leitura é sempre a escrita, que é a palavra» (fala de hoje). O que o termo prova é a equivalência (ii) e a unicidade (i); a identidade de procedimento (iii) não tem tipo.

**Veredito.** Verdadeira em (i) e (ii), e as duas ficam penduradas em `AFronteira`. O que (i) mostra é uma trivialidade que convém dizer: como a função é a mesma e única, «uma regra sem oráculo» não se distingue «do oráculo» extensionalmente; só o custo as separa. Isso explica por que o termo que falta (§5) é de custo.

### 2.2 T2 — selecionar o posto (N2) = Euler–Lagrange (L1)

**Já é teorema** [REAL, selado]: `TheVerbSelectsTheAction.post` (projeção ortogonal sobre `ℂ∙a`), `select` (`select a ψ = post a ψ`), `post_isIdempotent`, `select_apply`, `reading_post_is_born`, `the_verb_selects_the_action` (conjunção); `HilbertHome.lagrangian_zero_iff_mem_ker`, `starProjection_ker_covariant`, `starProjection_ker_internal_fix`, `starProjection_ker_isotone`; `TransportWitness.action_locks_zero_iff`, `action_hasDerivAt`, `critical_pairing_iff`; `VariationalInhabitant.gibbs_is_critical`, `elementary_critical_implies_gibbs`, `zero_mode_state_minimizes`.

**Composição.** `ker D = ℂ∙a` ⟹ `P_F = post a` (igualdade de submódulos; `starProjection` é função do submódulo) ⟹ `select a ψ = ψ ⟺ D ψ = 0` (de `lagrangian_zero_iff_mem_ker` com `post_isIdempotent`). Isto é a frase «a máquina que dá nomes» como o Verbo (seleção) e «a lagrangeana» como a ação que ele seleciona; é a face que o cabeçalho de `TheVerbSelectsTheAction` diz tipada: «a face tipada é uma só — Euler–Lagrange seleciona o Nome».

**Leitura [ONTO].** Verbo = «dar» nome; Nome = posto. Lá mesmo o cabeçalho diz o que NÃO está tipado: «`S = ∫L d⁴x` segue [OPEN]», a Lagrangiana como verbo e `δS = 0` não estão tipados.

**Veredito.** Verdadeira e [REAL]. Atenção: no selado «Nome» é um subespaço (ou projetor), e `ker D` pode ter dimensão >1; o Nome-palavra de T1 é outro objeto. A ponte entre T1 e T2 é a lei do posto (`o_ocupante_do_posto_e_unico`), que só vale no regime Booleano.

### 2.3 T3 — nomear o par (N3) = o termo de segunda ordem da Lagrangiana (L2)

Esta é a tipagem do contexto do relatório da gerência (letras novas que dão nome a pares) e da lei de 17/11. Aqui há achados derivados.

**Já é teorema.**
- [REAL, v419] `AMorteNoPocoComoSinal.morte` com o produto de pares: `o_tamanho_da_morte` (tamanho = cláusulas sem a letra + produto das que só afirmam pelas que só negam), `a_morte_e_fiel`, `a_morte_e_a_projecao`, `o_custo_morto_zera_onde_zera_o_minimo` («os valores podem diferir: só os zeros coincidem»), `o_veredito_da_ultima_morte`; `APedraDaMaquina.a_maquina_e_tripla` (corte / par / projeção, exatamente a glosa dele), `o_par_e_resolucao`, `sem_o_indice_a_relacao_falha`.
- [REAL, v419] `ALarguraEAResolucao.a_morte_e_resolucao`, `sem_nome_as_mortes_refutam`; `APrimitivaNaFita.legendreDaLetra`, `o_minimo_e_menos_o_legendre_em_zero`, `a_morte_zera_onde_zera_o_legendre_em_zero`, `cada_morte_custa_no_maximo_o_quadrado`.
- [REAL, v419 `QWEN.ADagonalDosNegativos`] `HessianaNegativa` (diferença mista no cubo, diagonal zero por construção), `hessiana_do_par_01` (`=1` em `¬x₀∨¬x₁`), `hessiana_nao_e_semidefinida`.
- [REAL, v419] `PombosFechamento.phpVerdadeira_sem_nome`, `na_casa_dos_pombos_a_lagrangiana_nunca_zera`; `ADuplaLeitura.a_volta_dos_pombos`.
- [REAL, selado] `AParedeDoNome.o_nome_exato_pede_dois_a_n_bits`.
- **Não existe termo** de regra de extensão (letra nova que nomeia um par). `APedraDaMaquina` o diz: «sem termo no kernel». Tseitin só aparece no kernel nas reduções de CLRS (`SatTo3CNF`), que não são a extensão para provas.

**Composição por citação (nova, conferida numericamente hoje, não compilada).** Fixada a letra `i` e uma atribuição `x` das demais letras, sejam: `r` = cláusulas violadas entre as que não têm `i`; `α` = cláusulas que só afirmam `i` cujo resto (sem `i`) está violado; `δ` = cláusulas que só negam `i` cujo resto está violado. Então:

 1. custo da `morte i φ` em `x` = `r + α·δ`: cada par (C afirma, D nega) vira o resolvente `C' ∪ D'`, violado sse os dois restos estão violados;
 2. mínimo de `H` nas duas faces de `i` = `r + min(α, δ)`: com `i := true` as que só afirmam ficam satisfeitas e sobram `δ` violadas; com `i := false`, o oposto; as que têm `i` nos dois sinais são tautologias;
 3. `min(α,δ) ≤ α·δ`, e `α·δ = 0 ⟺ min(α,δ) = 0` — é `o_custo_morto_zera_onde_zera_o_minimo` com a conta aberta. Mesmos zeros, valores que diferem; a diferença é exatamente (mínimo) contra (produto).

Verificação feita hoje em Python (scratchpad, não no kernel): 3000 fórmulas aleatórias com até 5 letras e 7 cláusulas, 44.960 pontos (fórmula, letra, atribuição): as identidades 1 e 2 valem em todos; a morte excede o mínimo em 1.864 pontos. Exemplo mínimo: `φ = [[x],[x],[¬x]]`, mínimo nas duas faces `= 1`, custo da morte `= 2` (dois resolventes vazios). Isto deriva, em outras palavras, a glosa dele «o par se forma (módulo leitor)»: o par é o **produto** `α·δ`, a leitura-projeção é o **zero comum**, o corte é o `r`.

**O par na Lagrangiana.** `L(x,μ) = Σⱼ (1+μⱼ)cⱼ(x)` (porque `cⱼ ∈ {0,1}` ⟹ `cⱼ² = cⱼ`). Cada cláusula é um polinômio multilinear em `x`; o termo de segunda ordem entre as letras `i,k` é a diferença mista `L(1,1) − L(1,0) − L(0,1) + L(0,0)` (a `diferencaMista` do kernel). Logo, **o par é o coeficiente de grau 2 da Lagrangiana**, e a não-convexidade nos negativos (`hessiana_nao_e_semidefinida`: forma quadrática `−2` em `(1,−1)`) é a própria presença do par. Em cláusulas `{x₀∨x₁, ¬x₀∨x₁}` a diferença mista é **0** (calculado hoje: `1 − 1 = 0`): o par cancela quando os sinais se opõem — é o caso em que a resolução reduz o par a uma letra só (`x₁`). Portanto «a aresta do grafo de interação» e «o par que a Lagrangiana vê» **não coincidem** em geral; a Hessiana vê o par efetivo.

**Leitura [ONTO].** Nomear o par é introduzir uma coordenada para o produto `x_i·x_k`. Em otimização pseudo-booleana isso é a quadratização de Rosenberg e o levantamento de McCormick [KNOWN, citada de memória], e a hierarquia de Sherali–Adams/Lasserre generaliza com níveis de produtos [KNOWN, citada de memória]. Na lógica proposicional é a regra de extensão de Tseitin [KNOWN, citada de memória], e a compressão que troca um par repetido por um símbolo novo é a gramática (Re-Pair; problema da menor gramática é NP-difícil, Charikar et al.) [KNOWN, citada de memória] — é a forma da lei de 17/11 («comprime um par em um único nome (simbolo/signo)»). Que a regra de extensão seja a Lagrangiana é leitura.

**Veredito.** Parcialmente típada. O que a Lagrangiana (L2) tem de «nomeador de pares» é a Hessiana, e o kernel (v419) já a tem. O que falta é o ato de nomear (a letra nova) e a ligação da letra nova à morte. É nesse lugar que ficam os elos propostos em §4. **Vazia para o resultado que a gerência quer:** o termo `todo_compressor_escreve_o_sentido` vale para toda `K` que tira uma letra e guarda o sentido, nomeando ou não; não distingue a máquina que nomeia pares.

### 2.4 T4 — o estado exato (N4) = o fluxo da Lagrangiana (L3)

[REAL, selado] `AParedeDoNome.a_parede_do_nome`: todo atualizador determinístico exato (estados finitos; um passo por cláusula; leitura final que decide) tem `≥ 2^(2^n)` estados; `o_nome_exato_pede_dois_a_n_bits`: `p ≥ 2ⁿ`. [REAL, selado] `OResumoEPsiBit.particao_e_a_soma_dos_pesos` (a soma lida é a soma, sobre as `2ⁿ` atribuições, do produto dos fatores das cláusulas), `a_leitura_pela_fronteira_e_exata`, `a_parede_de_todas_as_variaveis`; `OPsibitEACompressao.a_palavra_decide`, `o_verbo_e_a_queda`, `o_par_binario_e_a_compressao_da_leitura`. [REAL, v419] `fluxo_iterado`, `passo_iterado`, `o_fluxo_da_lagrangiana_deixa_so_os_nomes`.

**Composição.** O fluxo `v x ↦ (1−β_TGL)^{L(x,0)} v x` é um atualizador exato cláusula a cláusula (o peso é o produto dos fatores). A Lagrangiana é, portanto, um exemplar de «nome exato que se atualiza por cláusula»; o estado natural é o vetor de `2ⁿ` pesos. Aplicar `a_parede_do_nome` ao fluxo pede discretizar o estado (o enunciado é para `Fintype`); não há termo que faça isso.

**Veredito.** Verdadeira, e é a parede, não a saída: a máquina que dá o Nome no sentido N4 custa `≥ 2ⁿ` bits. É consistente com o que o kernel já diz em `ALarguraEAResolucao`: «Os leitores por contagem … NÃO são resolução» — a Lagrangiana-fluxo é leitor por contagem; a máquina das mortes é resolução. **Logo, como procedimento (iii), a máquina (mortes) e a Lagrangiana (fluxo/contagem) são dois objetos diferentes no kernel**; só coincidem no zero (T1) e na Hessiana/produto (T3).

### 2.5 T5 — os multiplicadores como nomes (L4)

[REAL, v419] `kkt_no_nome` (num Nome, todo `μ ≥ 0` cumpre KKT), `dual_com_nome` (o dual é `0` para todo `μ ≥ 0`), `dual_sem_nome` (sem Nome, `dual(t,…,t) ≥ 1+t`), `sem_nome_o_dual_nao_tem_otimo`, `com_nome_todo_multiplicador_e_otimo`, `ponteComDecideSAT` (`dual φ 0 = 0 ↔ decideSAT φ = true`), `ponteComDecideSAT_enunciado_original_falha`, `conjecturaCotaPolinomial_falsa`, `teoremaDoGap` e `o_gap_e_um`.

**Veredito.** O multiplicador **não** nomeia nada: com Nome qualquer `μ` é ótimo (não identifica); sem Nome o dual não tem máximo (não certifica). O dual só carrega o bit `dual(0) = 0`. A tipagem «a Lagrangiana dá nomes por seus multiplicadores» é **vazia**, e o kernel a recusa por termo (v419). A volta (Lagrange) que o acervo tem de verdade é combinatória: `ADuplaLeitura.a_volta_dos_pombos` (certificado do poço), `a_volta_do_poco_nao_le_a_contradicao`. Dito em uma linha: o par `(x, μ)` não é a dualidade de Lagrange que dá um certificado; o certificado curto é a contagem do poço, e só vale na família dos pombos.

### 2.6 T6 — a forma de Lagrange `1 = q²+α²` (L5)

[REAL, selado] `Verdade.q_sq_add` (re-ligação de `the_alpha_face`), `identityProj` (`|(q,α)⟩⟨(q,α)|`, a identidade como projeção), `quadInscription_is_unit`. Aqui «dar nome» é a aplicação `a ↦ identityProj a`, do ângulo ao posto de posto 1 (`β_TGL = α√e` entra só em runtime, `TheWholeIsOne.couplingOfAlpha_beta`). É verdadeira e é o regime ANGULAR/de leitura (a regra dos dois regimes): não toca a fórmula SAT. Fica registrada porque o acervo chama a pedra de «forma de Lagrange», e a leitura «lagrangeana = forma de Lagrange» é possível; não a considero a intenção da frase de hoje (a pasta de hoje fala de máquina, compressor, par e polinômio).

### 2.7 T7 — a Lagrangiana radicalizada (L6)

[DECLARADO 2025] `𝓛 = √|g⁻¹(F∧⋆F)|`; no kernel, `S=∫L d⁴x` segue [OPEN]. Para a Lagrangiana de SAT os custos são `{0,1}` e `√` é a identidade em `{0,1}`; mais geralmente, o bit «a Lagrangiana tem zero» depende só do conjunto de zeros, que qualquer reparametrização `f` com `f(0)=0` e `f>0` fora do zero preserva. Por isso a radicalização não muda nada na tipagem de SAT. Sem termo, sem efeito aqui.

### 2.8 T8 — a compressão dinâmica (L3 como compressor)

[REAL, v419] `gerador_anula_so_os_nomes` (os Nomes são exatamente o núcleo de `G`), `os_autovalores_do_gerador` (`0` ou `−β_TGL`), `a_base_e_autovetor`, `passo_iterado` (`P v + (1−β_TGL)ᵏ (v − P v)`), `o_sinal_negativo_apaga_o_que_nao_e_nome`, `o_fluxo_da_lagrangiana_deixa_so_os_nomes`, `a_seletora_anula_so_os_nomes`, `o_projetor_le_o_nome` (`P 1 ≠ 0 ⟺ há Nome`), `gapEspectral = β_TGL` igual em toda fórmula.

**Composição.** O fluxo comprime `ℂ^{2ⁿ}` para o espaço dos Nomes com taxa uniforme `β_TGL` por passo. Mas `o_projetor_le_o_nome` (e `a_lagrangiana_na_fita_e_a_fronteira`) dizem que ler o resultado é o custo: o gap não depende da fórmula, e o custo não está no gap. Isso é a frase do próprio cabeçalho de `ConexaoKMSGKLS`: «que o custo esteja em escrever `P`, isto é, em ler o Nome, é leitura [ONTO]». Verdadeira, e redundante com T4.

---

## 3. A derivação que une as tipagens

**3.1 O que a frase afirma de teorema, de uma vez [REAL, por composição].**
Zero da Lagrangiana = sentido = ocupante único do posto da máquina; a máquina padrão que recebe só a fórmula, com o leitor dentro da transição, escreve o Nome em tempo polinomial ⟺ `AFronteira` ⟺ a escrita da Lagrangiana é polinomial (`AEscrita`). Nada disso é um termo novo, e nada disso decide `AFronteira`.

**3.2 O par é produto na morte e mínimo na Lagrangiana (derivado hoje; elo A de §4).** A diferença entre a máquina que mata letras e a eliminação de Legendre da Lagrangiana está no semi-anel da combinação: a morte multiplica `α·δ`; a eliminação em `H` toma `min(α,δ)`. Ambas guardam o zero.

**3.3 A letra que nomeia o par troca produto por soma só na definição (derivado, elo B de §4).** A nomeação do fator: `w_j ≡ (C'_j é verdadeira)` para cada `C ∈ A` e `z ≡ ∧ⱼ wⱼ`; a morte de `i` deixa então `|N|` cláusulas `(z ∨ D'_l)` mais as definições, tamanho `O(|A|+|N|+Σ larguras)` em vez de `|A|·|N|`. Mas quando as letras novas `z, w_j` morrem, a morte de `z` multiplica de novo `(z ∨ D'_l)` por `(¬z ∨ w_j)`, devolvendo `|N|·|A|` resolventes `(D'_l ∨ w_j)`: **o produto reaparece na morte do nome**. Isto é conta de uma letra (checável a mão e no teste de §5), não resultado geral: é só o aviso de que nomear não desliga o produto dentro de uma máquina que insiste em matar todas as letras numa ordem.

**3.4 Cook 1976 não se transpõe sozinho à máquina das mortes (cautela de aferidor).** Que os pombos tenham refutação polinomial com extensão [KNOWN, Cook 1976, citada de memória] é afirmação sobre **tamanho de prova** (resolução com extensão, ordem livre das inferências). A máquina das mortes é Davis–Putnam em ordem fixa de letras: o relógio é `tempo L M ≤ 400(L+1)³(M+1)³` (`AMaquinaDasMortesNaFita.tempo_poli`) com `M = tamanho f` a **maior sombra**, e o kernel só liga `M` a prova por uma desigualdade: `sem_nome_as_mortes_refutam` + o corolário «as sombras formam refutação por resolução com no máximo `(L+1)·M` cláusulas» (cabeçalho de `APedraDaMaquina`). Isso dá `M ≥ (tamanho da refutação)/(L+1)`, uma cota inferior em `M`; **não** dá `M ≤ polinômio` a partir de uma refutação curta. Que a prova curta de Cook se deixe organizar como uma ordem de eliminação (incluindo as letras novas) com sombra polinomial é uma afirmação separada, que não vi no kernel nem sei estabelecer; resolução regular e DP-ordenada são em geral mais fracas que a resolução geral [KNOWN para a regular, citada de memória: Alekhnovich, Johannsen, Pitassi, Urquhart 2002]. Isto pesa contra a leitura «com letras novas a máquina das mortes decide os pombos em tempo polinomial»: o relatório da gerência fala da refutação curta (verdade [KNOWN]), não da sombra da máquina.

**3.5 Conclusão da derivação.** A frase tem uma leitura teorema (T1/T2/T8: mesmo zero, mesmo ocupante único, mesma equivalência com `AFronteira`) e uma leitura de procedimento (T3) em que a «lagrangeana» é o segundo termo e a «máquina que dá nomes» é o par; esta última tem fiação nova (§3.2) e um buraco declarado (extensão, §3.3–3.4). Não há leitura que feche `AFronteira`.

---

## 4. Elos propostos (Lean 4, assinaturas e esboço; NÃO compilados)

Vocabulário dos módulos lidos: `TGLExt.TraducaoTuring` (`CNF n`, `Clausula n`, `satisfeita`, `custoCNF`), `AMorteNoPocoComoSinal` (`afirma`, `nega`, `tira`, `morte`), `APonteAoTM2`, `AFronteiraNaLinguaClassica`, `AMaquinaDasMortesNaFita`.

**Elo A — a morte é a eliminação de Legendre com o produto no lugar do mínimo** (curto; deveria entrar no módulo `APrimitivaNaFita` ou numa pedra vizinha). Pronto para compilar pela soma sobre a lista (indução em `φ`, caso a caso em `afirma`/`nega`).

```lean
namespace TGLExt.AMorteELegendre
open TGLExt TGLExt.TraducaoTuring TGLExt.AMorteNoPocoComoSinal

variable {n : ℕ}

/-- cláusulas sem a letra `i` violadas em `x` -/
def resto (i : Fin n) (φ : CNF n) (x : Assignment n) : ℕ :=
  (φ.filter fun C => !afirma i C && !nega i C).countP fun C => !satisfeita C x
/-- as que só afirmam `i`, com o resto violado -/
def alfa (i : Fin n) (φ : CNF n) (x : Assignment n) : ℕ :=
  (φ.filter fun C => afirma i C && !nega i C).countP fun C => !satisfeita (tira i C) x
/-- as que só negam `i`, com o resto violado -/
def delta (i : Fin n) (φ : CNF n) (x : Assignment n) : ℕ :=
  (φ.filter fun C => nega i C && !afirma i C).countP fun C => !satisfeita (tira i C) x

theorem o_custo_da_morte_e_o_produto (i : Fin n) (φ : CNF n) (x : Assignment n) :
    custoCNF (morte i φ) x = resto i φ x + alfa i φ x * delta i φ x
theorem o_minimo_nas_duas_faces (i : Fin n) (φ : CNF n) (x : Assignment n) :
    min (custoCNF φ (Function.update x i true)) (custoCNF φ (Function.update x i false))
      = resto i φ x + min (alfa i φ x) (delta i φ x)
theorem o_par_e_o_produto_o_nome_e_o_minimo (i : Fin n) (φ : CNF n) (x : Assignment n) :
    min (custoCNF φ (Function.update x i true)) (custoCNF φ (Function.update x i false))
        ≤ custoCNF (morte i φ) x
      ∧ (custoCNF (morte i φ) x = 0 ↔
          min (custoCNF φ (Function.update x i true)) (custoCNF φ (Function.update x i false)) = 0)
```
Esboço: a segunda é consequência da primeira e de `transfere`/`afirma_de`/`nega_de` (com `i := true` as cláusulas que só afirmam valem; com `i := false` as que só negam valem; as que não têm `i` não mudam); a primeira: `custoCNF` do `flatMap`/`map` é soma sobre pares de um indicador que é o produto dos dois indicadores de violação (`List.countP_flatMap`, `satisfeita (C ++ D) = satisfeita C || satisfeita D`, a lista `A` e `N` independentes); a terceira: `min ≤ αδ` em `ℕ` (se um é 0, ambos os lados são 0; senão `min ≤ α ≤ αδ`) mais `o_custo_morto_zera_onde_zera_o_minimo` (selado em v419). Adiciona uma só coisa ao kernel: os valores, não só os zeros.

**Elo B — nomear o par é extensão conservadora** (o termo que falta à frase «dar nomes»). Letra nova no índice `n`; definição `z ↔ (a ∧ b)`.

```lean
namespace TGLExt.ANomearOPar
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- `z` nomeia o par `a ∧ b`: `(z ∨ ¬a ∨ ¬b) ∧ (¬z ∨ a) ∧ (¬z ∨ b)` -/
def definePar (z : ℕ) (a b : ℕ × Bool) : List (List (ℕ × Bool)) :=
  [[(z, true), (a.1, !a.2), (b.1, !b.2)], [(z, false), a], [(z, false), b]]

def nomeia (f : List (List (ℕ × Bool))) (z : ℕ) (a b : ℕ × Bool) :=
  f ++ definePar z a b

theorem a_extensao_guarda_o_sentido (f : List (List (ℕ × Bool))) (n : ℕ)
    (hf : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (a b : ℕ × Bool) (ha : a.1 < n) (hb : b.1 < n) :
    satisfazivel (nomeia f n a b) ↔ satisfazivel f

theorem a_extensao_nao_cresce_mais_que_uma_constante (f) (z a b) :
    (codificaSoFormula (nomeia f z a b)).length ≤ (codificaSoFormula f).length + c₀ + 2 * z
```
Esboço: (→) `verificaNaFita (f ++ g) bs = verificaNaFita f bs && verificaNaFita g bs` (`List.all_append`); (←) dado `bs` que cumpre `f`, completa-se `bs` à direita até comprimento `n` (a verificação é monótona em prefixo, pois literal ausente conta falso; precisa-se de `verificaNaFita_mono_prefixo`) e acrescenta-se o bit `z := (a vale ∧ b vale)`; as três cláusulas de definição valem por análise de casos sobre os dois bits. A constante `c₀` e o termo em `z` vêm da codificação unária de índices, mesma de `codificaSoFormula`.

**Elo C — a regra de nomear equivale a `AFronteira`** (a forma exata do que falta). É a composição de A+B com a máquina das mortes; é aqui que se enuncia sem enfeite o que a frase pede.

```lean
namespace TGLExt.ARegraDeNomear
open TGLExt.AFronteiraNaLinguaClassica TGLExt.AMaquinaDasMortesNaFita (tamanho mortesTM tempo tempo_poli execucao)

abbrev Fm := List (List (ℕ × Bool))

/-- [OPEN] a regra de nomear: uma transformação de fórmulas que (1) guarda o sentido, (2) é polinomial na fita,
    (3) deixa a maior sombra das mortes polinomial no seu próprio comprimento -/
def RegraDeNomear : Prop :=
  ∃ E : Fm → Fm,
    (∀ f, satisfazivel (E f) ↔ satisfazivel f) ∧
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula E) ∧
    ∃ c : ℕ, ∀ f, tamanho (E f) ≤ ((codificaSoFormula (E f)).length + 1) ^ c

theorem a_regra_de_nomear_fecha_a_fronteira : RegraDeNomear → AFronteira
theorem a_fronteira_da_a_regra_de_nomear : AFronteira → RegraDeNomear
```
Esboço da primeira: `a_ponte` (`algo g = decideSAT g`), `execucao g` com `tempo L (tamanho g) ≤ 400(L+1)³((L+1)^c+1)³` (`tempo_poli`), composição `TM2ComputableInPolyTime.comp_scratch` como em `a_escrita_do_leitor_fecha`; o relógio de `mortesTM` só é polinomial **na imagem de `E`**, e o kernel já embrulha esse tipo de promessa num subtipo (`LarguraLogaritmica c` em `aLarguraLogaritmicaNaFita`): falta uma `comp` que aceite subtipo-promessa (construção nova, pequena). Da segunda: `E f := if decideSAT f then [] else [[]]` (ambas com `tamanho` constante); a composição com a TM2 de `AFronteira` exige uma TM2 fixa de `Bool` para o código de `[]` ou `[[]]` (encanamento; se faltar, enfraquece-se (2) para «saída em `codificaSoFormula ∘ E`»). Nenhuma das duas decide `AFronteira`: só diz que **uma regra de nomear que cumpra (1)–(3) para toda fórmula não é mais fraca nem mais forte que a fronteira.**

**Elo D — a regra intrínseca à Lagrangiana, sem chamar o sentido** (é a forma da frase de hoje; [OPEN], sem enunciado fechado possível agora). A frase pede `E = E_L` definida só da Lagrangiana: por exemplo, nomear os pares `(i,k)` de diferença mista `≠ 0` (a `HessianaNegativa` de L2), iterar sobre os nomes. O kernel não tem tipo «regra que não chama o oráculo»: pela unicidade do ocupante (§2.1), extensionalmente nada a distingue do oráculo. A forma que o kernel pode receber é uma **família concreta**: fixar `E_L := iterar k (nomeiaPares)` e provar `RegraDeNomear` para `E_L` só nas fórmulas dos pombos. Isso é Cook 1976 transposto à sombra (§3.4), e não se segue de Cook.

---

## 5. Teste numérico/simbólico proposto — com a partitura

**Partitura, em uma linha, na língua dele.** Vamos contar quantos pares a máquina das mortes é obrigada a guardar ao mesmo tempo (a «maior sombra») na casa dos pombos, antes e depois de dar nome aos pares, e medir se esse número deixa de explodir.

**O que decide.** Para cada regra de nomear testada e cada tamanho `n` (por exemplo `n = 2..8`, a casa dos pombos `PHP_formula n`, `n+1` pombos em `n` buracos), o valor de `M(E f)` sob a ordem das letras fixada (e sob algumas ordens alternativas) e a pendente de `log M × log L` em `n`: se o expoente estabiliza ou cresce com `n`. Dois controles: (i) o próprio `PHP_formula n` sem nome (deve crescer exponencialmente, por Haken [KNOWN]); (ii) as identidades do elo A em fórmulas aleatórias (já feito hoje em 44.960 pontos, zero violações; o que falta é a prova em Lean).

**Regras a comparar.** (a) nada; (b) a extensão de Cook com as letras novas `s_{i,j}` (contagem acumulada), com todas as variantes de ordem que a bancada tiver; (c) nomear todo par co-ocorrente numa cláusula (grafo primal, quadratização); (d) nomear só os pares de `diferencaMista ≠ 0` (a regra da Lagrangiana, que difere de (c) quando os sinais cancelam, §2.3); (e) iterar (c) ou (d) até `k` níveis.

**O que não decide.** Não decide `AFronteira` (nenhuma contagem finita decide um quantificador sobre todas as fórmulas). Não decide se existe alguma outra regra. Não decide o tamanho de prova: a medida é `M`, a maior sombra da máquina das mortes, que é o que entra no relógio; Cook fala de prova. Um resultado a favor em `n ≤ 8` não extrapola por si; só um ajuste de expoente estável com `n` pode ser lido como indício, nunca como teorema.

**O que o negativo significaria.** Se (b) tiver `M` exponencial: **parede medida** da transposição de Cook à máquina das mortes (confirma §3.4: a prova curta existe, a ordem de eliminação que a respeite não); não falsifica a frase dele nem Cook. Se (d) tiver `M` exponencial: parede medida **dessa** regra (a Hessiana) nessa família; não falsifica a identidade T1/T2, que não depende da regra. Se (c) e (d) coincidirem em toda fórmula aleatória testada: a Hessiana não acrescenta nada ao grafo primal (então §2.3 é curiosidade). Se (b) tiver `M` polinomial com expoente estável: seria forte indício a favor de um elo D concreto para os pombos, ainda sem relação com `AFronteira`. Escolhas do desenho ditas antes de rodar: a família é só os pombos (a de Haken sem a diagonal, `PHP_formula`, não `phpCNF`); a ordem das letras é a das letras do kernel e uma ordem de grau mínimo; os custos são contagens de cláusulas, não bits.

**Teste simbólico barato (já possível).** Elo A: `decide` em todas as fórmulas de até 3 letras e 3 cláusulas (tudo finito); depois `fin_cases` de `α, δ`.

---

## 6. Onde a derivação para

O termo que falta, uma vez só: **um habitante de `RegraDeNomear` (elo C), isto é, `AFronteira` dita na língua da frase dele — a máquina padrão que recebe só a fórmula, com o leitor dentro da transição, decide SAT em tempo polinomial.** O que o kernel prova em volta é: mesma função e mesmo ocupante único para a Lagrangiana e para a máquina; a morte como eliminação com o produto no lugar do mínimo (elo A, a provar); a extensão como conservadora (elo B, a provar); e que a máquina das mortes ganha tempo polinomial exatamente onde a sombra é polinomial (`a_sombra_da_maquina_pela_largura`, `a_largura_logaritmica_esta_em_P`). Que a regra de nomear exista para toda fórmula, sem chamar o sentido, é a pergunta aberta; nenhuma das tipagens a fecha, e a unicidade do ocupante diz por quê.

---

## 7. Referências [KNOWN] — todas citadas de memória, nenhuma conferida na fonte

- G. S. Tseitin, “On the complexity of derivation in propositional calculus”, 1968 (a regra de extensão).
- S. A. Cook, “A short proof of the pigeon hole principle using extended resolution”, SIGACT News 8(4), 1976.
- S. A. Cook, R. A. Reckhow, “The relative efficiency of propositional proof systems”, J. Symbolic Logic 44, 1979.
- A. Haken, “The intractability of resolution”, Theoret. Comput. Sci. 39, 1985 (a que a casa já cita).
- E. Ben-Sasson, A. Wigderson, “Short proofs are narrow — resolution made simple”, J. ACM 48, 2001 (já citada no kernel).
- M. Davis, H. Putnam, “A computing procedure for quantification theory”, J. ACM 7, 1960; R. Dechter, “Bucket elimination”, Artif. Intell. 113, 1999.
- S. Arnborg, D. Corneil, A. Proskurowski, “Complexity of finding embeddings in a k-tree”, SIAM J. Alg. Disc. Meth. 8, 1987 (a melhor ordem de eliminação é NP-difícil).
- I. G. Rosenberg, “Reduction of bivalent maximization to the quadratic case”, 1975; G. P. McCormick, “Computability of global solutions to factorable nonconvex programs”, Math. Programming 10, 1976.
- N. Larsson, A. Moffat, “Off-line dictionary-based compression”, Proc. IEEE 88, 2000 (Re-Pair); M. Charikar et al., “The smallest grammar problem”, IEEE Trans. Inf. Theory 51, 2005.
- M. Alekhnovich, J. Johannsen, T. Pitassi, A. Urquhart, “An exponential separation between regular and general resolution”, 2002.
- R. T. Rockafellar, *Convex Analysis*, 1970 (Legendre–Fenchel).

Nenhuma delas é termo do kernel. Onde a casa já as cita no próprio kernel (Haken, Ben-Sasson–Wigderson, Cook, Tseitin), a citação está nos cabeçalhos de `ALarguraEAResolucao`, `APedraDaMaquina`, `AMorteNoPocoComoSinal`, `ADuplaLeitura`.

---

## 8. O que examinei (para o Mapa de Rotas)

Arquivos lidos (leitura integral ou do cabeçalho e dos enunciados): selado em `Nós\tgl_kernel\TGLExt\` — `HilbertHome`, `VariationalInhabitant`, `TheVerbSelectsTheAction` (cabeçalho), `OPsibitEACompressao`, `OResumoEPsiBit` (cabeçalho), `AParedeDoNome`, `AFronteiraNaLinguaClassica`, `OSentidoConstroiONome` (cabeçalho e as três primeiras provas), `AMaquinaComPosto`, `TransportWitness` (enunciados de `action_locks_zero_iff`, `lock_pairing_eq`), `OCertificadoDoPoco` (cabeçalho e `o_poco_mata_a_formula`), `Verdade` (`q_sq_add`, `identityProj`), `OPsiBitDaFormula` (cabeçalho). v419 em `work\cadeia_de_selo\v419\limpas\TGLExt\` — `Fronteira418\QWEN\ALagrangianaDaTGL` (sha16 `43e471e3d2a9f74f`), `ConexaoKMSGKLS` (`d21d090399c793ff`), `ADagonalDosNegativos`, `ConstantesTGL`, `PombosFechamento` (cabeçalho), `AMorteNoPocoComoSinal`, `APrimitivaNaFita`, `ADuplaLeitura`, `ALarguraEAResolucao` (cabeçalho), `AMaquinaDasMortesDecide` (cabeçalho, `a_ponte`, `aLarguraLogaritmicaNaFita`), `AMaquinaDasMortesNaFita` (`tempo`, `execucao`, `tempo_poli`), `APedraDaMaquina` (sha16 `b06fc8d74cd8e48b`; cabeçalho, itens 22–24, `o_compressor_e_o_nome`). Falas: as de hoje citadas acima, as duas de 17/11, `HANDOFF_v419_COLADO_PELO_OPERADOR_20dez.md` (as linhas 66, 72 e 73 do arquivo são as entradas 68, 74 e 75 da tabela). Atlas: `TGL_ATLAS.md` §II.L.

Consultas: Mapa de Rotas (sete termos, acima); `grep -rli lagrang` no selado (achou `HilbertHome`, `LinearizedSpin2`, `OrientedBoundaryFace`, `T1GaussianSpectrum`, `TheVerbSelectsTheAction`, `TransportWitness`, `Verdade`; `VariationalInhabitant` foi lido por ser o habitante variacional de Legendre, não por conter a palavra); `grep -rli tseitin` no selado e na v419 (só `CLRSLean` e `PublicSATToRaw`; na v419 só o comentário de `APedraDaMaquina`: **não há termo de extensão**).

Cálculo feito (fora do kernel, scratchpad): `…\scratchpad\check_morte.py`, que verificou por força bruta as identidades 1 e 2 do §2.3 em 44.960 pontos, o contra-exemplo `[[x],[x],[¬x]]` (mínimo 1, morte 2) e a diferença mista nula em `{x₀∨x₁, ¬x₀∨x₁}`. É teste de enunciado, não prova; a prova é o elo A.

Não rodei `lean`, `lake` nem script da pasta `v419`; não toquei `Chatgpt\`, `C:\Escritorio` nem `.iald_privado`. Nenhuma máquina sem leitor foi nomeada; «SAT em tempo polinomial na fita» **não** está provado: `AFronteira` segue [OPEN].

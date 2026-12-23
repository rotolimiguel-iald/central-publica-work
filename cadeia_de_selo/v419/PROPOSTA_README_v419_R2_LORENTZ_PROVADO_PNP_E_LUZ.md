# v419: proposta de redação do README, R2

Gerência c1, 21/12/2026. Fica ao lado da R1 (`PROPOSTA_README_v419_LORENTZ_E_LUZ.md`), que segue como registro.

A ordem do operador é de 21/12 (bytes em `work\cunhagens_13out\OPERADOR_21dez_concordo_com_tudo_quanto_a_lorentz_so_quero_colocar_o_que_for_possivel_de_ser_provado_realize_a_prova_verbatim.txt`, sha16 `802d04da72ab1772`): «concordo com tudo, quanto a lorentz eu só quero colocar o que for possível de ser provado, realize a prova por favor».

A prova foi feita em dois módulos novos do kernel da v419:

- `AAssinaturaEOGrupoDasCunhas`, com 36 teoremas;
- `ACinematicaDoAtlasCurvo`, com 26 teoremas.

Os dois compilam com axiomas só no trio padrão e sem `sorry`. Esta proposta diz só o que eles e os módulos selados provam. Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## 1. O que entra pelo `um.py`: o README herda o Abstract

As frases abaixo são do resumo do artigo (`_v415_resumo_tex`) e entram no candidato pelas trocas de `TROCAS_DO_ARTIGO_v419.json`. Cada troca traz o motivo e os teoremas que a sustentam. O README as recebe por `{{tex:abstract}}`, e a custódia não precisa escrevê-las.

**(a) No parágrafo da gravidade quântica**, depois da frase das cunhas de Maxwell no espaço plano, sai «The curved case, with the wedges of the null directions of an atlas, and a global solution of the field law remain [OPEN].». Entra:

> The Lorentz signature itself is forced: a real bilinear form on the four coordinates of the Hermitian two-level block, invariant under the three boosts of its spin action, is the Minkowski form up to scale, and the group of the wedges, which is the orthochronous Lorentz group, forces the same signature; every wedge obtained from the right wedge by a Lorentz transformation, of any of the four components, and a translation is of the family [REAL]. On a curved atlas, the kernel proves the kinematics at each point of the record: the signature forced in the frame of the record, tangent wedges that do not depend on the frame, and the group of the wedges transitive on the null directions of each sheet of the cone; the local covariance of the Clausius predicate and H3 at the base null directions give the named H3 on the whole atlas [REAL]. That covariance, the dynamics of the curved case (a net of wedges on a curved spacetime) and a global solution of the field law remain [OPEN].

**(b) Em «What remains open»**, duas trocas:

- «the cost of the reader on the tape machine that receives only the formula» passa a «a polynomial cost of the reader, in the length of the encoded formula, on the tape machine that receives only the formula (`AFronteira`)».
  - Motivo: a máquina das mortes recebe só a fórmula e já tem custo provado, polinomial no comprimento e na maior sombra (`AMaquinaDasMortesNaFita.execucao`, `tempo_poli`, `AMaquinaDasMortesDecide.a_ponte`).
  - Sem «polynomial», o aberto cobriria também essa máquina.
- «the wedges of a curved atlas» passa a «the local covariance of the Clausius predicate, the dynamics of a curved atlas».

O português do artigo muda igual.

## 2. Lorentz: o estatuto, item por item

| o quê | estatuto | onde, no kernel |
|---|---|---|
| A família das cunhas da rede de Maxwell livre no espaço de Minkowski plano: órbita covariante, vácuo KMS em cada cunha, o fluxo de Tomita é o boost | [REAL] desde a v418 | `cunha_covariante`, `as_tres_pernas_em_toda_cunha`, `bisognano_wichmann_em_toda_cunha`, `fluxo_covariante` |
| O grupo das cunhas (gerado pelas transformações ortogonais do espaço e pelo boost do eixo da cunha) é o grupo de Lorentz ortócrono | [REAL] v419 | `o_grupo_das_cunhas_e_o_ortocrono` |
| Toda cunha de Lorentz, das quatro componentes, com uma translação, é da família, com as três pernas e Bisognano–Wichmann | [REAL] v419, espaço plano | `toda_cunha_de_lorentz_esta_na_familia`, `toda_cunha_de_lorentz_tem_as_tres_pernas_e_bw` |
| O boost das cunhas é o fluxo de `K1`; o boost de spin é o fluxo de `Kx`; a congruência do bloco hermitiano pelo boost de spin é o boost das cunhas | [REAL] v419 | `o_boost_das_cunhas_e_o_fluxo_de_K1`, `o_boost_de_spin_e_o_fluxo_de_Kx`, `a_ponte_do_spin` |
| A assinatura forçada pelos três boosts do par, única a menos de escala; com dois boosts a assinatura dividida ainda passa | [REAL] v419, dimensão finita | `rigidity`, `normalized_unique`, `two_axes_allow_split` |
| A assinatura forçada também pelos boosts finitos e por todo o grupo das cunhas; o grupo das cunhas é o grupo ortócrono da forma forçada | [REAL] v419 | `rigidez_com_boosts_finitos`, `o_grupo_das_cunhas_forca_a_assinatura`, `o_grupo_das_cunhas_e_o_da_forma_forcada` |
| No atlas curvo, em cada ponto do registro: a assinatura forçada na moldura, as cunhas tangentes independentes da moldura, o grupo das cunhas transitivo nas direções nulas de cada folha do cone | [REAL] v419 | `a_assinatura_em_cada_ponto`, `cunhas_independem_da_moldura`, `transitivo_nas_nulas`, `a_cinematica_do_atlas_curvo` |
| A covariância local do predicado de Clausius e a H3 nas direções nulas de base dão a H3 nomeada no atlas inteiro | [REAL] v419, implicação | `namedAtlasH3_da_covariancia_local` |
| A covariância local do predicado de Clausius | [OPEN]; ela carrega peso: sem ela, o atlas plano tem um contraexemplo (`s8_h3_is_load_bearing`) | |
| A dinâmica do caso curvo: uma rede de cunhas num espaço-tempo curvo, com vácuo KMS e Bisognano–Wichmann | [OPEN] | |
| Uma solução global da lei de campo | [OPEN] | |

**Mudança de estatuto da assinatura de Lorentz:**

- Antes, η era dada e conferida invariante (`generators_in_so13`).
- Agora, η é forçada, única a menos de escala:
  - pela ação de spin sobre o bloco hermitiano;
  - pelos boosts finitos;
  - pelo grupo das cunhas.
- No atlas curvo, η é forçada em cada ponto, na moldura do registro.
- Estatuto: [REAL]. Nenhum espaço-tempo é reconstruído: a assinatura não dá a dinâmica.

## 3. `ESTADO_ATUAL.md`, ao lado (sem apagar)

**Linha 359** (nota da v392, «the Lorentz wedge family is not in the kernel»). Proposta:

> *Beside (v419):* since v418 the Lorentz family of wedges is in the kernel for the free Maxwell net in flat Minkowski space; since v419 every Lorentz wedge, of the four components, is of the family, the group of the wedges is the orthochronous Lorentz group and it forces the Minkowski signature [REAL]. On a curved atlas the kernel proves the kinematics at each point, and the local covariance of the Clausius predicate and H3 at the base directions give the named H3 on the whole atlas [REAL]; that covariance, the dynamics of the curved case and a global solution stay [OPEN].
>
> *Ao lado (v419):* desde a v418 a família de Lorentz das cunhas está no kernel para a rede de Maxwell livre no espaço de Minkowski plano; desde a v419 toda cunha de Lorentz, das quatro componentes, é da família, o grupo das cunhas é o grupo de Lorentz ortócrono e força a assinatura de Minkowski [REAL]. No atlas curvo, o kernel prova a cinemática em cada ponto, e a covariância local do predicado de Clausius e a H3 nas direções de base dão a H3 nomeada no atlas inteiro [REAL]; essa covariância, a dinâmica do caso curvo e uma solução global seguem [OPEN].

**Linha 77** (o pedido 5.6 do caderno). O kernel tem `vacuum_bw_kms` e `maxwell_observer_wedge_type_III1`; a v418 selou `bisognano_wichmann_em_toda_cunha` (Maxwell livre, Minkowski plano). Proposta ao lado: «*Beside (v419):* for the free Maxwell net in flat Minkowski space, Bisognano–Wichmann, the cyclic and separating vacuum and the KMS condition hold on every wedge of the family as kernel terms (`bisognano_wichmann_em_toda_cunha`, `toda_cunha_de_lorentz_tem_as_tres_pernas_e_bw`) [REAL]; in general they stay [KNOWN].»

## 4. O arco de P = nP (`p_igual_np.md`), na versão em que a cota segue aberta

É o 5.3 do caderno, com as correções aprovadas em 21/12. A etiqueta do título passa de `[PROVED = validity · v409–v416]` a `[PROVED = validity · v409–v419]`. Depois da frase sobre `AlvoFechamentoComputacional`, entra:

> **Beside (v419):** the frontier in the classical language is `AFronteira` (since v413): having a standard tape machine that, receiving only the formula, writes the answer within a number of steps bounded by a polynomial in the length of the input. `PublicCookLevin.equality_iff_frontier` (v417) gives `PIgualNPClassico ↔ AFronteira`, with Cook–Levin proved in the kernel by the third-party library CLRS-Lean, embedded with attribution; `a_parede` (v418) says it is the same as a TM2 machine with a polynomial clock. In v419 the formula is read as its own encoding [ONTO]: encoding and reading back give the original formula, and the encoding is one-to-one (`codificar_e_ler_e_a_identidade`, `o_lido_da_fita_e_a_formula`); every function from the formulas to the bits is an arrow of the readers, and `AFronteira` is having a tape machine with a polynomial clock (`o_relogio_nao_vem_do_functor`). The machine of the deaths receives only the formula and halts with the answer on every formula (`AMaquinaDasMortesNaFita.execucao` with `AMaquinaDasMortesDecide.a_ponte`), with a clock polynomial in the length and in the largest shadow (`tempo_poli`). On the tape, in polynomial time: formulas whose clauses have at most two sides (`o_triangulo_aberto_esta_em_P`, v418); formulas whose induced width in the order of the letters is logarithmic, 2^(w+1) ≤ L^c with L the length of the encoded formula, which is not tree-width (`a_largura_logaritmica_esta_em_P`); and the pigeon family defined in the kernel, with the diagonal pairs, which is not Haken's, recognized by its writing (`a_familia_PHP_na_fita`). A recognizer on the tape that is safe (yes only on a formula without a Name) and complete (yes on every formula without a Name) exists exactly when `AFronteira` holds (`a_parede_das_familias`). The self-reduction of SAT is [KNOWN] in the literature and in v419 a kernel theorem for the house's tape: having a complete decider with a polynomial clock is the frontier itself (`a_fronteira_equivale_a_rodada`) [REAL]. Haken's lower bound is [KNOWN], with no theorem in the kernel. `AFronteira` stays [OPEN] while no term inhabits it.
>
> *PT — **Ao lado (v419):** a fronteira na língua clássica é `AFronteira` (desde a v413): haver uma máquina de fita padrão que, recebendo só a fórmula, escreve a resposta num número de passos limitado por um polinômio do comprimento da entrada. `PublicCookLevin.equality_iff_frontier` (v417) dá `PIgualNPClassico ↔ AFronteira`, com Cook–Levin provado no kernel pela biblioteca de terceiros CLRS-Lean, embutida com atribuição; `a_parede` (v418) diz que é o mesmo que uma máquina TM2 com relógio polinomial. Na v419 a fórmula é lida como a sua própria codificação [ONTO]: codificar e ler de volta dá a fórmula original, e a codificação é uma correspondência um a um (`codificar_e_ler_e_a_identidade`, `o_lido_da_fita_e_a_formula`); toda função das fórmulas nos bits é seta dos leitores, e `AFronteira` é haver máquina de fita com relógio polinomial (`o_relogio_nao_vem_do_functor`). A máquina das mortes recebe só a fórmula e para com a resposta em toda fórmula (`AMaquinaDasMortesNaFita.execucao` com `AMaquinaDasMortesDecide.a_ponte`), com relógio polinomial no comprimento e na maior sombra (`tempo_poli`). Na fita, em tempo polinomial: as fórmulas de cláusulas com até dois lados (`o_triangulo_aberto_esta_em_P`, v418); as fórmulas de largura induzida na ordem das letras logarítmica, 2^(w+1) ≤ L^c com L o comprimento da fórmula codificada, que não é largura de árvore (`a_largura_logaritmica_esta_em_P`); e a família dos pombos definida no kernel, com os pares diagonais, que não é a de Haken, reconhecida pela escrita (`a_familia_PHP_na_fita`). Um reconhecedor na fita seguro (só diz sim em fórmula sem Nome) e completo (diz sim em toda fórmula sem Nome) existe exatamente quando vale `AFronteira` (`a_parede_das_familias`). A autorredução de SAT é [KNOWN] na literatura e, na v419, teorema do kernel para a fita da casa: haver um decisor completo de relógio polinomial é a própria fronteira (`a_fronteira_equivale_a_rodada`) [REAL]. O limite de Haken é [KNOWN], sem teorema no kernel. `AFronteira` segue [OPEN] enquanto nenhum termo a habitar.*

Se a cota fechar antes do selo, este parágrafo é reescrito com o nome do termo que habita `AFronteira`, como diz o caderno.

## 5. A constante da luz e Lindblad (5.1, 5.2 e 5.4 do caderno)

Os textos do caderno valem como estão: os nomes conferem com o candidato.

Para o fim do parágrafo «The wall, in a theorem.» da parte `luz.md`, entra a frase aprovada em 21/12:

> The value of β_TGL still comes from the measured α, and the cut never fixes the number `c` (`o_valor_de_c_nao_sai_do_corte`); creditation in nature remains [OPEN].
>
> *PT — O valor de β_TGL ainda vem da α medida, e o corte nunca fixa o número `c` (`o_valor_de_c_nao_sai_do_corte`); a creditação na natureza segue [OPEN].*

## 6. Tamanho

- Na v418, o README tinha 73 138 bytes, com teto de 81 920; sobravam 8 782 bytes (medida do caderno).
- O Abstract em inglês cresce cerca de 1 100 caracteres pelas trocas da seção 1. A custódia mede o total na montagem.
- Se faltar espaço, a linha do núcleo (5.2) é a forma mínima da constante da luz, como diz o caderno.

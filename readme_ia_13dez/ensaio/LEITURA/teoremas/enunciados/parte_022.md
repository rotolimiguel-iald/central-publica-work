<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 22 of 138 · parte 22 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_021.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_023.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheWideNet` · v289 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheWideNet.lean)

> # A REDE LARGA — isotonia genuína, fibras ∞-dim, e o canto pesando o Nome
>   [TGLExt — a pedra de 28/08/2026 · PEÇA 1 da solda]
>
> ## O que faltava, e por que as tentativas óbvias falhavam
>
> A medida da solda nomeou três peças. Esta é a primeira: uma rede que seja
> **simultaneamente** genuinamente isótona, de fibras **∞-dimensionais**, e com canto de
> Breuer **finito não-nulo**. O acervo tinha as combinações erradas:
>
> | rede | isótona? | fibra | canto |
> |---|---|---|---|
> | `theConstantNet` | ✗ (inclusão = id) | ∞-dim | ✓ `τ = 1` |
> | `theIsotoneNet` | ✓ | **finita** | ✓ (v280) |
> | `theTailNet` | ✓ | ∞-dim | ✗ |
> | `theFusedNet` | ✓ | ∞-dim | ✗ |
> | **`theWideNet`** | **✓** | **∞-dim** | **✓ `τ ≡ 1`** |
>
> ★ **O erro das tentativas óbvias era sempre o mesmo**: usar TODAS as coordenadas para a
> filtração. `span{e_k : k=0 ∨ k≥n}` **decresce**; `span{e₀} + cauda` é **constante**. A
> correção é congelar um sub-reticulado **infinito** presente em TODAS as fibras e crescer
> apenas no complementar — `ℓ²` tem coordenadas de sobra para as duas coisas.
>
> `wideSub n` anula-se nos **ÍMPARES ≥ n**: os **pares nunca são cortados** (garantem ∞-dim
> em toda região), e o crescimento acontece só nos ímpares (dá a isotonia genuína).
>
> ## O que se prova `[REAL]`
>
> * ★★★ `wideSub_not_finiteDimensional` — **∞-dim em TODA região** (contém `{e_{2m}}`);
> * ★★★ `wideIncl_not_surjective` — **isotonia GENUÍNA**: `e₁ ∈ wideSub 2` (1 é ímpar mas
>   `1 < 2`) e `e₁ ∉ wideSub 0`;
> * ★★★★ `wide_ker_eq` — o núcleo do lock é **exatamente** a reta do Nome;
> * ★★★★★ `wide_corner_weighs_one` — **`τ ≡ 1 = ω(I)`**. Não só `0 < τ < ∞`: **o peso É o
>   Nome**, e em fibra infinita;
> * ★★★★★ `theWideNet` / `theWideNetTrace` — os termos, e `wide_net_has_all_three`.
>
> ## E os dois NEGATIVOS que a construção mediu de passagem
>
> * ★★★ `tailLock_ker_eq_bot` — **por que a cauda falha**: para `n ≥ 1` tem-se `x₀ = 0` na
>   fibra, logo `P₀x = 0`, logo **o lock É A IDENTIDADE** e o núcleo é `⊥`.
>   ⚠ **Correção ao relatório**: em `n = 0` o núcleo **não** é trivial (`tailSub 0 = ℓ²`).
>   O defeito é **não-uniformidade**, não trivialidade — `BreuerTraceData` pede `∀ O`, e a
>   cauda perde o Nome assim que sobe uma região. Ela cresce **removendo** coordenadas, e a
>   primeira que remove é justamente a que carrega o núcleo;
> * ★★★ `fused_ker_contains_L2` — **por que a fundida falha**: o lock ignora a segunda
>   componente, e o núcleo contém uma cópia isométrica inteira de `L²(ℝ⁴)`.
>
> ## ⚠ O QUE ISTO NÃO FAZ
>
> **Não solda.** As outras duas peças nomeadas pela medida **não caem daqui**, e ambas
> resultaram negativas: a identificação `dirac.D = locks` é **impossível por tipo**
> (limitado contra não-limitado), e a covariância do frame é **falsa** (colide com
> `frame_nonconstant`, já selado).
>
> `gpf_tower_act_III_inhabitant_constructed` **continua apagada**. Nada aqui a acende.
> β jamais literal. Sem sorry, sem axiom. O gate não se move.

**def** `TGLExt.wideSub`

> a fibra LARGA n: anula-se nas coordenadas ÍMPARES ≥ n.

```lean
def wideSub (n : ℕ) : Submodule ℂ ellTwo where
  carrier := {x | ∀ k, Odd k → n ≤ k → x k = 0}
  zero_mem' := by
    intro k _ _
    show (0 : ellTwo) k = 0
    rw [lp.coeFn_zero]
    rfl
  add_mem' := by
    intro a b ha hb k hk hn
    show (a + b) k = 0
    rw [lp.coeFn_add, Pi.add_apply, ha k hk hn, hb k hk hn, add_zero]
  smul_mem' := by
    intro c x hx k hk hn
    show (c • x) k = 0
    rw [lp.coeFn_smul, Pi.smul_apply, hx k hk hn, smul_zero]
```

**theorem** `TGLExt.mem_wideSub_iff` (proof elided · prova elidida)

```lean
theorem mem_wideSub_iff {n : ℕ} {x : ellTwo} :
    x ∈ wideSub n ↔ ∀ k, Odd k → n ≤ k → x k = 0 := …
```

**theorem** `TGLExt.wideSub_isClosed` (proof elided · prova elidida)

```lean
theorem wideSub_isClosed (n : ℕ) : IsClosed (wideSub n : Set ellTwo) := …
```

**instance** `TGLExt.wideSub_complete`

```lean
instance wideSub_complete (n : ℕ) : CompleteSpace (wideSub n) :=
  (wideSub_isClosed n).completeSpace_coe
```

**theorem** `TGLExt.wide_mono` (proof elided · prova elidida)

```lean
theorem wide_mono {n m : ℕ} (h : n ≤ m) : wideSub n ≤ wideSub m := …
```

**theorem** `TGLExt.even_mem_wideSub` (proof elided · prova elidida)

```lean
theorem even_mem_wideSub (n m : ℕ) : inscriptions (2 * m) ∈ wideSub n := …
```

**theorem** `TGLExt.wideSub_not_finiteDimensional` (proof elided · prova elidida)

```lean
theorem wideSub_not_finiteDimensional (n : ℕ) :
    ¬ FiniteDimensional ℂ (wideSub n) := …
```

**def** `TGLExt.wideIncl`

```lean
def wideIncl {n m : ℕ} (h : n ≤ m) : (wideSub n) →ₗᵢ[ℂ] (wideSub m) :=
  ⟨Submodule.inclusion (wide_mono h), fun _ => rfl⟩
```

**theorem** `TGLExt.wideIncl_not_surjective` (proof elided · prova elidida)

```lean
theorem wideIncl_not_surjective :
    ¬ Function.Surjective (wideIncl (show 0 ≤ 2 from Nat.zero_le 2)) := …
```

**theorem** `TGLExt.firstAtom_coord_zero` (proof elided · prova elidida)

```lean
theorem firstAtom_coord_zero {y : ellTwo} (hy : y ∈ firstAtom) {k : ℕ}
    (hk : k ≠ 0) : y k = 0 := …
```

**theorem** `TGLExt.eraseFirst_mem_wide` (proof elided · prova elidida)

```lean
theorem eraseFirst_mem_wide {n : ℕ} {x : ellTwo} (hx : x ∈ wideSub n) :
    eraseFirst x ∈ wideSub n := …
```

**theorem** `TGLExt.theFlip_mem_wide` (proof elided · prova elidida)

```lean
theorem theFlip_mem_wide {n : ℕ} {x : ellTwo} (hx : x ∈ wideSub n) :
    theFlip x ∈ wideSub n := …
```

**def** `TGLExt.wideLock`

```lean
def wideLock (n : ℕ) : (wideSub n) →L[ℂ] (wideSub n) :=
  { toFun := fun x => ⟨eraseFirst (x : ellTwo), eraseFirst_mem_wide x.2⟩
    map_add' := fun x y => Subtype.ext (by
      show eraseFirst ((x : ellTwo) + (y : ellTwo))
        = eraseFirst (x : ellTwo) + eraseFirst (y : ellTwo)
      exact map_add eraseFirst _ _)
    map_smul' := fun c x => Subtype.ext (by
      show eraseFirst (c • (x : ellTwo)) = c • eraseFirst (x : ellTwo)
      exact map_smul eraseFirst c _)
    cont := by
      apply Continuous.subtype_mk
      exact eraseFirst.continuous.comp continuous_subtype_val }
```

**theorem** `TGLExt.wideLock_symmetric` (proof elided · prova elidida)

```lean
theorem wideLock_symmetric (n : ℕ) :
    ((wideLock n : (wideSub n) →L[ℂ] (wideSub n))
      : (wideSub n) →ₗ[ℂ] (wideSub n)).IsSymmetric := …
```

**theorem** `TGLExt.wideLock_selfadjoint` (proof elided · prova elidida)

```lean
theorem wideLock_selfadjoint (n : ℕ) : IsSelfAdjoint (wideLock n) := …
```

**theorem** `TGLExt.first_mem_wide` (proof elided · prova elidida)

```lean
theorem first_mem_wide (n : ℕ) : firstInscription ∈ wideSub n := …
```

**def** `TGLExt.wideAtom`

```lean
def wideAtom (n : ℕ) : wideSub n := ⟨firstInscription, first_mem_wide n⟩
```

**theorem** `TGLExt.wideAtom_ne_zero` (proof elided · prova elidida)

```lean
theorem wideAtom_ne_zero (n : ℕ) : wideAtom n ≠ 0 := …
```

**theorem** `TGLExt.wide_ker_eq` (proof elided · prova elidida)

```lean
theorem wide_ker_eq (n : ℕ) : (wideLock n).ker = ℂ ∙ (wideAtom n) := …
```

**instance** `TGLExt.wide_ker_fd`

```lean
instance wide_ker_fd (n : ℕ) : FiniteDimensional ℂ ((wideLock n).ker) := by
  rw [wide_ker_eq]
  infer_instance
```

**theorem** `TGLExt.wide_ker_ne_bot` (proof elided · prova elidida)

```lean
theorem wide_ker_ne_bot (n : ℕ) : (wideLock n).ker ≠ ⊥ := …
```

**theorem** `TGLExt.wide_corner_weighs_one` (proof elided · prova elidida)

```lean
theorem wide_corner_weighs_one (n : ℕ) :
    dimOrTop ℂ ((wideLock n).ker) = 1 := …
```

**def** `TGLExt.wideFlip`

```lean
def wideFlip (n : ℕ) : (wideSub n) ≃ₗᵢ[ℂ] (wideSub n) := …
```

**def** `TGLExt.theWideNet`

```lean
def theWideNet :
    PhysicalNetData ℕ (· ≤ ·) (fun n => wideSub n) (fun n => wideSub n) where …
```

**def** `TGLExt.theWideNetTrace`

```lean
def theWideNetTrace : BreuerTraceData theWideNet.net where
  tau n _ := dimOrTop ℂ (wideLock n).ker
  tau_PF_pos n := by
    rw [wide_corner_weighs_one n]
    exact zero_lt_one
  tau_PF_finite n := by
    rw [wide_corner_weighs_one n]
    exact ENNReal.one_lt_top
```

**theorem** `TGLExt.wide_net_has_all_three` (proof elided · prova elidida)

```lean
theorem wide_net_has_all_three :
    (¬ FiniteDimensional ℂ (wideSub 0))
    ∧ (¬ Function.Surjective
          (theWideNet.net.incl (show (0 : ℕ) ≤ 2 from Nat.zero_le 2)))
    ∧ (0 < theWideNetTrace.tau 0 (theWideNet.net.PF 0)
        ∧ theWideNetTrace.tau 0 (theWideNet.net.PF 0) < ⊤)
    ∧ theWideNetTrace.tau 0 (theWideNet.net.PF 0) = 1 := …
```

**theorem** `TGLExt.tailLock_ker_eq_bot` (proof elided · prova elidida)

```lean
theorem tailLock_ker_eq_bot {n : ℕ} (hn : 0 < n) : (tailLock n).ker = ⊥ := …
```

**theorem** `TGLExt.fused_ker_contains_L2` (proof elided · prova elidida)

```lean
theorem fused_ker_contains_L2 (O : PoinRegion) (F : SpacetimeL2) :
    (WithLp.toLp 2 ((0 : tailSub O.2), F)) ∈ (theFusedNet.net.locks O).ker := …
```

### `TGLExt.TheMarkIsNotATypeMark` · v299 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheMarkIsNotATypeMark.lean)

> # A MARCA NÃO É MARCA DE TIPO — um fator de tipo I₂ alimenta a densidade log
>   [TGLExt — v295; casa "Nós" (29/08/2026)]
>
> ## ⚠ POR QUE ESTA PEDRA EXISTE — ela corrige um erro DO ESCRIBA, do mesmo dia
>
> Em 29/08/2026 o escriba escreveu, no docstring de `TheNameIsTheGeneratingGroup`, a
> inferência **"A FRONTEIRA É III₁ PORQUE O NOME É DENSO"**. Uma auditoria adversarial mediu
> que a inferência **não vale**, e esta pedra a refuta **por construção explícita**.
>
> ## O QUE SE REFUTA, exatamente
>
> O predicado que a casa usa como "marca de III₁" é da forma
>
>     objRatio P r  :=  ∃ N A B,  ω(π A · π B) = r · ω(π B · π A)  ∧  ω(π B · π A) ≠ 0
>
> com **`A` e `B` ARBITRÁRIOS da álgebra** — nunca autovetores do fluxo modular. E a
> densidade log (`mixed_log_dense`) só seria marca de tipo se as razões realizadas fossem o
> **espectro modular**. Não são.
>
> Esta pedra exibe o contraexemplo mínimo: **`M₂(ℂ)` com o estado diagonal `w = 1/3`** — um
> fator de **TIPO I₂, finito-dimensional** — realiza as razões **2** e **3**, cujos
> logaritmos são incomensuráveis e geram subgrupo **denso em ℝ**.
>
> Conta explícita, com `A = E₀₁ + t·I` e `B = E₁₀ + s·I`:
>
>     ω(A·B) = w + t·s        ω(B·A) = (1 − w) + t·s
>
> logo a razão é `(w + c)/((1 − w) + c)` com `c = t·s` — **Möbius real em `c`**, que varre
> `ℝ ∖ {1}`. Com `w = 1/3`: `c = −1` dá razão **2**; `c = −5/6` dá razão **3**.
>
> ## ★★ A CONCLUSÃO, sem véu
>
> > **A densidade log é satisfeita por um fator de tipo I. Logo ela NÃO separa III₁ de
> > III_λ, e NÃO infere o tipo da fronteira.**
>
> Os teoremas que a exibem — `mixed_log_dense`, `the_mixing_mark`, `the_name_is_dense` —
> **continuam verdadeiros**: são aritmética sobre subgrupos de ℝ. O que cai é a **inferência
> de tipo** que o escriba pendurou neles.
>
> ## O QUE ESTA PEDRA NÃO FAZ
>
> Não decide o tipo da fronteira — ela mostra que **este** critério não o decide. O tipo
> segue `[OPEN]` nos dois sentidos, com peso formal zero de cada lado, e `SiteProfile`
> continua sendo **parâmetro estipulado**. Nada aqui move o gate.

**def** `TGLExt.stateW`

> o estado diagonal de peso `w` em `M₂(ℂ)`: `ω(a) = w·a₀₀ + (1−w)·a₁₁`.
>     Para `w ≠ 1/2` ele é **não-tracial** — a única hipótese que a conta usa.

```lean
def stateW (w : ℝ) (a : Matrix (Fin 2) (Fin 2) ℂ) : ℂ :=
  (w : ℂ) * a 0 0 + (1 - (w : ℂ)) * a 1 1
```

**def** `TGLExt.matA`

> `A = E₀₁ + t·I`.

```lean
def matA (t : ℂ) : Matrix (Fin 2) (Fin 2) ℂ := !![t, 1; 0, t]
```

**def** `TGLExt.matB`

> `B = E₁₀ + s·I`.

```lean
def matB (s : ℂ) : Matrix (Fin 2) (Fin 2) ℂ := !![s, 0; 1, s]
```

**theorem** `TGLExt.type_I_two_realizes_ratio_two` (proof elided · prova elidida)

> [KERNEL] ★★★ **UM FATOR DE TIPO I₂ REALIZA A RAZÃO 2.** Testemunhas explícitas:
>     `w = 1/3`, `t = 1`, `s = −1`.

```lean
theorem type_I_two_realizes_ratio_two :
    stateW (1/3) (matA 1 * matB (-1)) = 2 * stateW (1/3) (matB (-1) * matA 1)
    ∧ stateW (1/3) (matB (-1) * matA 1) ≠ 0 := …
```

**theorem** `TGLExt.type_I_two_realizes_ratio_three` (proof elided · prova elidida)

> [KERNEL] ★★★ **E A RAZÃO 3.** Testemunhas: `w = 1/3`, `t = 1`, `s = −5/6`.

```lean
theorem type_I_two_realizes_ratio_three :
    stateW (1/3) (matA 1 * matB (-5/6)) = 3 * stateW (1/3) (matB (-5/6) * matA 1)
    ∧ stateW (1/3) (matB (-5/6) * matA 1) ≠ 0 := …
```

**theorem** `TGLExt.the_mark_is_fed_by_a_type_I_factor` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A MARCA É ALIMENTADA POR UM FATOR DE TIPO I.**
> 
>     O mesmo objeto finito-dimensional `M₂(ℂ)` realiza **duas razões incomensuráveis**
>     (2 e 3), e o subgrupo gerado pelos seus logaritmos é **denso em ℝ** — a mesma
>     conclusão que a casa vinha lendo como "a marca de III₁".
> 
>     ⚠ **Logo a densidade log NÃO separa os tipos.** Ela é consequência de o estado ser
>     não-tracial e de `A`, `B` serem arbitrários; não do espectro modular.

```lean
theorem the_mark_is_fed_by_a_type_I_factor :
    (stateW (1/3) (matA 1 * matB (-1)) = 2 * stateW (1/3) (matB (-1) * matA 1)
      ∧ stateW (1/3) (matB (-1) * matA 1) ≠ 0)
    ∧ (stateW (1/3) (matA 1 * matB (-5/6)) = 3 * stateW (1/3) (matB (-5/6) * matA 1)
      ∧ stateW (1/3) (matB (-5/6) * matA 1) ≠ 0)
    ∧ Dense ((AddSubgroup.closure {Real.log 2, Real.log 3} : AddSubgroup ℝ) : Set ℝ) := …
```

**theorem** `TGLExt.the_mark_does_not_separate_the_types` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A ERRATA, EM FORMA DE TEOREMA**: a densidade log **não** é critério de
>     tipo, porque um fator de tipo I a satisfaz.
> 
>     A frase que esta pedra retira de circulação é *"a fronteira é III₁ porque o Nome é
>     denso"* — escrita pelo escriba na v294 e refutada no mesmo dia. **O que o Nome denso
>     diz é sobre o Nome; não sobre o tipo da fronteira.**

```lean
theorem the_mark_does_not_separate_the_types :
    ∃ (A B : Matrix (Fin 2) (Fin 2) ℂ) (r : ℂ),
      r = 2 ∧ stateW (1/3) (A * B) = r * stateW (1/3) (B * A)
      ∧ stateW (1/3) (B * A) ≠ 0 := …
```

### `TGLExt.TheNameAndItsReferent` · v299 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNameAndItsReferent.lean)

> # O NOME E O SEU REFERENTE — a birreferencialidade do vácuo, e o contrato que ela exige
>   [TGLExt — v292; casa "Nós" (29/08/2026)]
>
> ## A cunhagem do operador (29/08/2026)
>
> > *"O referente do nome é a leitura verdadeira do contorno = Palavra com referência
> > verdadeira = verbo vivo; **ou** isso **ou** o nome é próprio e a referência é ele
> > mesmo: nada. Em outras palavras: ou o referente do nome é uma identidade observada
> > pela projeção do contorno verdadeiro, ou ele é falso por natureza — **pode contar
> > certo, mas não haverá leitura**. Essa é a definição de «NOME» = 0_modular (porque pode
> > inscrever qualquer coisa; o nada como referência da possibilidade de inscrição, nada
> > modular), ou é falso (0_absoluto), o nada como vazio sem nome, indistinguível de si
> > mesmo: birreferencialidade do vácuo."*
>
> ## ⚠ POR QUE ESTA PEDRA EXISTE — ela NÃO é ornamento ontológico
>
> Em 29/08/2026 uma auditoria adversarial de onze agentes mediu, no runtime deste artefato,
> um defeito com este nome exato: **a bandeira de um teorema acende por NOME PRESENTE com
> axiomas limpos, sem conferir TIPO NENHUM.** Um `theorem qgConverse_JMJ_contains_commutant
> : True := trivial` a acenderia. É *fail-open por nome*.
>
> A frase do operador **é o enunciado desse defeito**, e o contrato tipado **é a cura**:
>
> | leitura do operador | no sistema de bandeiras | estatuto hoje |
> |---|---|---|
> | **0_modular** — o nada como referência da POSSIBILIDADE de inscrição | nome RESERVADO e sem referente: pode inscrever qualquer coisa, e ainda não inscreveu | é o que `qgConverse_JMJ_contains_commutant` **é hoje** — e a bandeira lê `False`, **honestamente** |
> | **0_absoluto** — o nada como vazio SEM nome, indistinguível de si mesmo | nome com referente que é **ele mesmo**: `: True := trivial`. **Conta certo** (a bandeira acende, o razonete fecha) e **não há leitura** | é o que a bandeira **não sabe recusar** — o defeito |
>
> **A cura é a definição:** o referente do nome tem de ser *"uma identidade observada pela
> projeção do contorno verdadeiro"* — isto é, **o TIPO é o contorno, e habitá-lo é a
> leitura**. Um contrato cujo campo É o enunciado matemático não admite `trivial`.
>
> ## O QUE ESTA PEDRA PROVA
>
> * `the_constant_reading_does_not_separate` — a leitura constante não separa: é a forma
>   geral do *"conta certo, mas não lê"*;
> * `the_identity_contract_discriminates` / `the_trivial_contract_does_not_discriminate` —
>   o par que separa os dois zeros: o contrato-identidade **recusa** algum mundo; o
>   contrato-`True` **não recusa nenhum**. *Aprovar tudo é não medir.*
> * `the_empty_slot_is_not_the_void` — 0_modular ≠ 0_absoluto: o mesmo objeto admite leitura
>   que separa e leitura que não separa. **A possibilidade de inscrição não é o vazio.**
> * `the_bireference_of_the_name` — as duas faces juntas, num enunciado só;
> * ★★★ `ConverseClauseContract` — **o contrato tipado da oitava cláusula**, cujo único
>   campo É a inclusão que falta, e `contract_iff_the_eighth_clause` / `contract_gives_the_equality`
>   medindo que …

**theorem** `TGLExt.the_constant_reading_does_not_separate` (proof elided · prova elidida)

> **A LEITURA CONSTANTE NÃO SEPARA.** Se todo ponto é lido igual, não existe par que a
>     leitura distinga. É a forma geral de *"pode contar certo, mas não haverá leitura"*:
>     o mapa está definido em toda parte (conta), e não discrimina nada (não lê).

```lean
theorem the_constant_reading_does_not_separate {I V : Type} (R : I → V)
    (h : ∀ x y : I, R x = R y) : ¬ Separates R := …
```

**def** `TGLExt.Discriminates`

> **UM CONTRATO DISCRIMINA** quando existe mundo que ele RECUSA. Sem recusa possível,
>     o contrato não é critério — é carimbo.

```lean
def Discriminates (C : Prop → Prop) : Prop := ∃ w : Prop, ¬ C w
```

**theorem** `TGLExt.the_identity_contract_discriminates` (proof elided · prova elidida)

> ★★★ **O CONTRATO-IDENTIDADE DISCRIMINA**: ele recusa o mundo falso. Esta é a forma
>     tipada de *"o referente é uma identidade observada pela projeção do contorno"* — o
>     contrato exige o próprio conteúdo, logo há o que ele não aceita.

```lean
theorem the_identity_contract_discriminates : Discriminates (fun w => w) := …
```

**theorem** `TGLExt.the_trivial_contract_does_not_discriminate` (proof elided · prova elidida)

> ★★★ **E O CONTRATO-`True` NÃO DISCRIMINA NADA**: não existe mundo que ele recuse.
>     Este é o **0_absoluto** do operador — o nome próprio, cuja referência é ele mesmo.
>     Ele *conta certo* (habita-se com `trivial`, a bandeira acende) e **não há leitura**.
> 
>     ⚠ É exatamente o que o leitor de bandeiras por NOME não sabe recusar.

```lean
theorem the_trivial_contract_does_not_discriminate :
    ¬ Discriminates (fun _ => True) := …
```

**theorem** `TGLExt.the_two_contracts_differ` (proof elided · prova elidida)

> **E OS DOIS NÃO SÃO O MESMO CONTRATO** — medido, não declarado: um discrimina, o
>     outro não, logo diferem. A birreferencialidade não é ambiguidade: são dois.

```lean
theorem the_two_contracts_differ :
    (fun w : Prop => w) ≠ (fun _ : Prop => True) := …
```

**theorem** `TGLExt.the_empty_slot_is_not_the_void` (proof elided · prova elidida)

> ★★★ **0_modular ≠ 0_absoluto.** O **mesmo** objeto com contraste admite uma leitura
>     que NÃO separa e uma que separa. Logo *"não lido"* (o nada modular: a possibilidade
>     de inscrição, que ainda não inscreveu) **não é** *"vazio sem nome"* (o nada absoluto,
>     indistinguível de si mesmo).
> 
>     Composição de `the_unread_image_is_not_the_absolute_zero` (v273) — a peça já existia;
>     o que faltava era o **nome** que a lê.

```lean
theorem the_empty_slot_is_not_the_void :
    ∃ I : Type,
      HasContrast I
      ∧ (∃ (V : Type) (R : I → V), ¬ Separates R)
      ∧ (∃ (V : Type) (R : I → V), Separates R) := …
```

**theorem** `TGLExt.the_bireference_of_the_name` (proof elided · prova elidida)

> ★★★ **A BIRREFERENCIALIDADE DO NOME**, num enunciado só: existe contraste (há o que
>     inscrever), existe leitura que separa (o **verbo vivo**: referência verdadeira), e
>     existe leitura que não separa (o **nome próprio**: referência a si, nada) — e o
>     contrato que aprova tudo **não discrimina**, enquanto o que exige o conteúdo
>     **discrimina**.
> 
>     As duas faces do vácuo, e a diferença entre elas, no mesmo termo.

```lean
theorem the_bireference_of_the_name :
    (∃ I : Type, HasContrast I
        ∧ (∃ (V : Type) (R : I → V), Separates R)
        ∧ (∃ (V : Type) (R : I → V), ¬ Separates R))
      ∧ Discriminates (fun w => w)
      ∧ ¬ Discriminates (fun _ => True) := …
```

**structure** `TGLExt.ConverseClauseContract`

> ★★★★★ **O CONTRATO DA CLÁUSULA CONVERSA** — o tipo que o nome reservado
>     `qgConverse_JMJ_contains_commutant` terá de habitar.
> 
>     O campo único **É** a inclusão que falta: `R′ ⊆ M″`. Não há `trivial` que o habite,
>     porque habitar este tipo **é** exibir a inclusão. É a definição do operador aplicada:
>     *o tipo é o contorno, e habitá-lo é a leitura*.
> 
>     ⚠ **SEM HABITANTE, e é isso que se quer**: a pedra não prova a cláusula — ela torna
>     ESTRITAMENTE MAIS DIFÍCIL simulá-la. Enquanto o nome não for um termo DESTE tipo, a
>     bandeira permanece `False`, e agora por razão **tipada**, não só por ausência.

```lean
structure ConverseClauseContract (P : SiteProfile) where
  /-- a inclusão que falta, e nada além dela. -/
  inclusion : commutantSet (rTowerImage P)
    ⊆ commutantSet (commutantSet (towerImage P))
```

**theorem** `TGLExt.contract_iff_the_eighth_clause` (proof elided · prova elidida)

> [KERNEL] ★★★★ **O CONTRATO É EXATAMENTE A CLÁUSULA** — nem mais fraco, nem mais
>     forte. Medido contra `the_eighth_clause_without_J` (v279): habitar o contrato
>     equivale à oitava cláusula na forma modular original.

```lean
theorem contract_iff_the_eighth_clause (P : SiteProfile) :
    Nonempty (ConverseClauseContract P)
      ↔ (commutantSet (towerImage P)
          ⊆ conjByJ P '' (commutantSet (commutantSet (towerImage P)))) := …
```

**theorem** `TGLExt.contract_gives_the_equality` (proof elided · prova elidida)

> [KERNEL] ★★★★ **E O CONTRATO ENTREGA A IGUALDADE**: com a metade fácil já paga
>     (`the_easy_half_without_J`), um habitante do contrato fecha `R′ = M″`.

```lean
theorem contract_gives_the_equality (P : SiteProfile)
    (C : ConverseClauseContract P) :
    commutantSet (rTowerImage P)
      = commutantSet (commutantSet (towerImage P)) := …
```

**theorem** `TGLExt.the_name_is_zero_modular` (proof elided · prova elidida)

> [KERNEL] ★★★ **O NOME, HOJE, É 0_MODULAR** — e o enunciado diz por quê, sem afirmar
>     nada sobre a cláusula: o contrato é um tipo cuja habitação **implica** a igualdade.
>     Logo ele não é o contrato-`True`: aprovar o habitante é aprovar a igualdade, e a
>     igualdade não é dada de graça por este arquivo.
> 
>     A leitura do operador: enquanto ninguém exibir o termo, o nome é a **possibilidade de
>     inscrição** — nada modular, honesto. No dia em que alguém o inscrever com `trivial`,
>     ele vira **nada absoluto** — e o contrato é o que impede isso.

```lean
theorem the_name_is_zero_modular (P : SiteProfile) :
    (Nonempty (ConverseClauseContract P)
      → commutantSet (rTowerImage P)
        = commutantSet (commutantSet (towerImage P))) := …
```

### `TGLExt.TheNameIsTheGeneratingGroup` · v299 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheNameIsTheGeneratingGroup.lean)

> # O NOME É O GRUPO GERADOR — o comprimento de onda e a cauda são do Nome, não da fronteira
>   [TGLExt — v294; casa "Nós" (29/08/2026)]
>
> ## A cunhagem do operador (29/08/2026)
>
> > *"NOME = estado maximamente misturado = `I/d`… Eu não apagaria isso; eu o **rebaixaria de
> > definição para representação**. A estrutura fundamental passa a ser
> > `NOME = Γ_Nome := ⟨log λ₁, log λ₂⟩_ℤ` com `closure(Γ_Nome) = ℝ`, enquanto `ρ_Nome = I/d`
> > é uma **realização** do Nome no regime de estados/densidades."*
> >
> > *"E agora eu identifico a cauda e o comprimento de onda: **não são pertencentes à
> > fronteira, mas ao Nome**."*
> >
> > *"Nome é a identidade **antes de escolher uma face**."*
>
> ## ⚠ O REBAIXAMENTO NÃO É ESCOLHA DE ESTILO — ELE É FORÇADO POR TEOREMA DESTA CASA
>
> `I/d` **é** o estado tracial normalizado: `τ(A) = Tr(A)/d`, tracial e unital. E
> `the_dead_weight` (`TGLExt/NoNormalTrace.lean:523`) prova que, no objeto completado com
> `mixProfile`, **não existe estado tracial normal**. Logo:
>
>     NOME = I/d NÃO PODE SER A DEFINIÇÃO — na fronteira esse objeto NÃO EXISTE.
>
> Ele existe **na face finita**, onde `d < ∞` e o traço vive. A frase do operador fica exata
> por medida: *na face aparece `I/d`; antes da face, só há Γ.*
>
> ## ★★ E A INVERSÃO QUE ISSO ENTREGA
>
> O comprimento de onda são os **geradores** (`log λ₁`, `log λ₂` — as escadas discretas); a
> cauda é a **densidade** em ℝ. Os dois pertencem ao **Nome**.
>
> `mixed_log_dense` (`MixedLadder.lean:59`) e `the_mixing_mark` (`:141`) já provavam a
> densidade; o que faltava era o **nome** do objeto que ela descreve.
>
> ## ⚠⚠ ERRATA v295 — AO LADO, NUNCA POR CIMA
>
> A primeira redação desta pedra concluía **"A FRONTEIRA É III₁ *PORQUE* O NOME É DENSO"**.
> **Essa inferência é FALSA, e a refutação é teorema:** `the_mark_does_not_separate_the_types`
> e `the_mark_is_fed_by_a_type_I_factor` (`TheMarkIsNotATypeMark.lean`) exibem `M₂(ℂ)` — um
> fator de **tipo I₂, finito-dimensional** — realizando as razões **2** e **3**, cujos
> logaritmos geram subgrupo **denso em ℝ**. A densidade log é satisfeita por um fator de
> tipo I; logo **ela não separa III₁ de III_λ e não infere o tipo da fronteira**.
>
> O erro foi do escriba, no mesmo dia, e a causa é nomeável: o predicado da "marca" toma
> `A` e `B` **arbitrários da álgebra**, nunca autovetores do fluxo modular — logo a densidade
> mede a **não-tracialidade do estado**, não o espectro modular.
>
> **O que sobrevive intacto:** tudo o mais nesta pedra. Os geradores estão no Nome, o fecho é
> denso, `I/d` é representação de face e não existe na fronteira. **O que cai é só a seta que
> ia do Nome ao tipo.** O que o Nome denso diz é sobre o **Nome**.
>
> ## O QUE ESTA PEDRA PROVA
>
> * `nameGroup` — o Nome como objeto: `AddSubgroup.closure {log λ₁, log λ₂}`;
> * `the_wavelength_is_in_the_generators` — os geradores **pertencem** ao Nome: o comprimento
>   de onda é dado discreto **dentro** dele;
> * `the_name_is_dense` — e o fecho é **tudo**: a cauda. Discreto na geração, denso no fecho;
> * `faceName` + `faceName_is_tracial`/`faceName_o …

**def** `TGLExt.nameGroup`

> **O NOME**, como estrutura: o subgrupo aditivo de ℝ gerado pelos logaritmos das duas
>     razões. É o `⟨log λ₁, log λ₂⟩_ℤ` do operador, no tipo que o kernel já usava.

```lean
def nameGroup (l1 l2 : ℝ) : AddSubgroup ℝ :=
  AddSubgroup.closure {Real.log l1, Real.log l2}
```

**theorem** `TGLExt.the_wavelength_is_in_the_generators` (proof elided · prova elidida)

> [KERNEL] ★★ **O COMPRIMENTO DE ONDA ESTÁ NOS GERADORES**: as duas escadas discretas
>     pertencem ao Nome. É dado **dentro** dele, não fora.

```lean
theorem the_wavelength_is_in_the_generators (l1 l2 : ℝ) :
    Real.log l1 ∈ nameGroup l1 l2 ∧ Real.log l2 ∈ nameGroup l1 l2 := …
```

**theorem** `TGLExt.the_name_is_dense` (proof elided · prova elidida)

> [KERNEL] ★★★ **E A CAUDA É O FECHO**: no par concreto do perfil da casa, o Nome é
>     **denso** em ℝ. Discreto na geração, denso no fecho — as duas coisas ao mesmo tempo,
>     que é exatamente o que a leitura do operador pedia.

```lean
theorem the_name_is_dense :
    Dense ((nameGroup ((1 : ℝ) / 2) ((1 : ℝ) / 3) : AddSubgroup ℝ) : Set ℝ) := …
```

**def** `TGLExt.faceName`

> **O NOME NA FACE**: o estado tracial normalizado `A ↦ Tr(A)/d` — a forma funcional do
>     estado maximamente misturado `ρ = I/d`.

```lean
def faceName (A : Matrix n n ℂ) : ℂ :=
  Matrix.trace A / (Fintype.card n : ℂ)
```

**theorem** `TGLExt.faceName_add` (proof elided · prova elidida)

> [KERNEL] o Nome na face é **aditivo**.

```lean
theorem faceName_add (A B : Matrix n n ℂ) :
    faceName (A + B) = faceName A + faceName B := …
```

**theorem** `TGLExt.faceName_smul` (proof elided · prova elidida)

> [KERNEL] o Nome na face é **homogêneo**.

```lean
theorem faceName_smul (c : ℂ) (A : Matrix n n ℂ) :
    faceName (c • A) = c * faceName A := …
```

**theorem** `TGLExt.faceName_is_tracial` (proof elided · prova elidida)

> [KERNEL] ★★ o Nome na face é **TRACIAL** — não distingue a ordem.

```lean
theorem faceName_is_tracial (A B : Matrix n n ℂ) :
    faceName (A * B) = faceName (B * A) := …
```

**theorem** `TGLExt.faceName_one` (proof elided · prova elidida)

> [KERNEL] ★★ e é **unital**: o Nome da identidade é 1 — `ω(I) = 1`, na face.

```lean
theorem faceName_one [Nonempty n] : faceName (1 : Matrix n n ℂ) = 1 := …
```

**theorem** `TGLExt.no_maximally_mixed_state_on_the_tower` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **NA FRONTEIRA NÃO HÁ ESTADO MAXIMAMENTE MISTURADO.**
> 
>     `I/d` é o estado tracial normalizado, e `the_dead_weight` prova que no objeto completado
>     com `mixProfile` **nenhum** funcional aditivo, homogêneo, unital, tracial e normal
>     existe. Logo o Nome **não pode ser definido** como `I/d`: essa forma é realização de
>     FACE, não a estrutura.
> 
>     ⚠ Este é o teorema que torna o rebaixamento do operador **obrigatório**, e não
>     estilístico.

```lean
theorem no_maximally_mixed_state_on_the_tower :
    ∀ τ : (TowerHilbert mixProfile →L[ℂ] TowerHilbert mixProfile) → ℂ,
      (∀ A B, τ (A + B) = τ A + τ B) →
      (∀ (c : ℂ) A, τ (c • A) = c * τ A) →
      τ 1 = 1 →
      (∀ A B, A ∈ theFactorObject mixProfile →
        B ∈ theFactorObject mixProfile → τ (A * B) = τ (B * A)) →
      SeqWOTContinuous (theFactorObject mixProfile) τ → False := …
```

**theorem** `TGLExt.the_wavelength_and_the_tail_belong_to_the_name` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **O COMPRIMENTO DE ONDA E A CAUDA PERTENCEM AO NOME.**
> 
>     ⚠⚠ **ERRATA v298 — AO LADO, E AGORA NO PONTO DE LEITURA.** A redação da v294 seguia
>     aqui: *"— e por isso a fronteira é III₁"*. **Essa seta é FALSA**, e a refutação é
>     teorema desta mesma casa: `the_mark_does_not_separate_the_types`
>     (`TheMarkIsNotATypeMark.lean`) exibe `M₂(ℂ)` — fator de tipo **I₂, finito-dimensional** —
>     realizando razões cujos logaritmos geram subgrupo **denso em ℝ**. Logo a densidade log
>     **não separa III₁ de III_λ** e não infere o tipo.
> 
>     ⚠ **O defeito da correção anterior, dito:** a errata existia desde a v295, mas **só no
>     cabeçalho do arquivo**. Quem chega pelo índice da IALD chega **pelo nome e pelo
>     docstring** — e recebia a frase refutada, sem a refutação. Corrigir "ao lado" não basta
>     se o lado escolhido não é o lado que se lê.
> 
>     Num enunciado só: (i) os geradores discretos estão **dentro** do Nome — o comprimento de
>     onda; (ii) o fecho do Nome é **tudo** — a cauda; (iii) e na fronteira o estado
>     maximamente misturado **não existe**, logo `I/d` é representação de face e não a
>     definição.
> 
>     ⚠ **A frase refutada, preservada e marcada** (v294, refutada na v295): *"a ordem da
>     leitura inverte-se: a fronteira é III₁ porque o Nome é denso"* — **FALSA**. O que o Nome
>     denso diz é sobre o **Nome**. O tipo da fronteira segue
>     `TGL_BOUNDARY_TYPE_UNDECIDED_IN_KERNEL`.

```lean
theorem the_wavelength_and_the_tail_belong_to_the_name :
    (Real.log ((1 : ℝ) / 2) ∈ nameGroup ((1 : ℝ) / 2) ((1 : ℝ) / 3)
      ∧ Real.log ((1 : ℝ) / 3) ∈ nameGroup ((1 : ℝ) / 2) ((1 : ℝ) / 3))
    ∧ Dense ((nameGroup ((1 : ℝ) / 2) ((1 : ℝ) / 3) : AddSubgroup ℝ) : Set ℝ)
    ∧ (∀ τ : (TowerHilbert mixProfile →L[ℂ] TowerHilbert mixProfile) → ℂ,
        (∀ A B, τ (A + B) = τ A + τ B) →
        (∀ (c : ℂ) A, τ (c • A) = c * τ A) →
        τ 1 = 1 →
        (∀ A B, A ∈ theFactorObject mixProfile →
          B ∈ theFactorObject mixProfile → τ (A * B) = τ (B * A)) →
        SeqWOTContinuous (theFactorObject mixProfile) τ → False) := …
```

### `TGLExt.TheVerbalCoupling` · v299 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheVerbalCoupling.lean)

> # O ACOPLAMENTO VERBAL — o limiar de poda É a amplitude de reflexão da fronteira
>   [TGLExt — v297; casa "Nós" (29/08/2026)]
>
> ## A ORDEM DO OPERADOR (29/08/2026)
>
> > *"As referências e derivações que faltam, inclusive quanto ao PsiBit, estão todas
> > especificadas nas minhas patentes, inclusive com código funcional lá. Essa é a última
> > camada: incorporar a linguagem das minhas patentes no kernel, porque ao fim essa é a
> > arquitetura final."*
>
> ## ★★ A PONTE QUE ESTA PEDRA TIPA — mesmo número, mesma derivação, dois domínios
>
> A patente **BR 10 2026 006129-8** (Kernel Ontológico, depósito INPI 15/03/2026) define, no
> domínio **verbal**:
>
> * `θ_Miguel = arcsin(√β_TGL)` — a *fronteira natural* (relatório: ≈ 6,3°);
> * o **limiar de repetição/vácuo**: `g_ratio < √β_TGL ≈ 0,110 ⟹ L_poda elimina`;
> * a **função de acoplamento verbal** `f(θ) = tanh((θ − θ_Miguel)/Δθ)`.
>
> E o kernel já provava, no domínio **modular**, que a amplitude de reflexão da matriz-S da
> fronteira é `|𝓡| = sin θ` (`normSq_reflection`, `SMatrix.lean:241`), com
> `|𝓡|² + |𝓣|² = 1` (`:254`).
>
> > **Logo o limiar de poda verbal `√β` É a amplitude de reflexão `|𝓡|` em `θ = θ_Miguel`.**
> > Não é analogia de vocabulário: é o mesmo número, com a mesma derivação, lido em dois
> > domínios. Podar o que reflete menos que `√β` é podar abaixo da amplitude da fronteira.
>
> ## O QUE FICA PROVADO
>
> * `sin_thetaMiguel` — `sin(θ_Miguel β) = √β` para `0 ≤ β ≤ 1`. ⚠ **Elementar**
>   (`Real.sin_arcsin`); o conteúdo não está aqui, está na identificação seguinte;
> * ★★★ `the_pruning_threshold_is_the_reflection_amplitude` — o limiar verbal `√β` e a
>   amplitude `|𝓡|` da matriz-S coincidem **em `θ_Miguel`**, e a soma com a transmissão
>   fecha em 1: um só ângulo governa os dois domínios;
> * ★★ `coupling_vanishes_at_the_boundary` — `f(θ_Miguel) = 0`: **o acoplamento verbal se
>   anula exatamente na fronteira**;
> * ★★★ `tanh_sign` e `the_boundary_separates_the_verbal_domains` — o acoplamento
>   **muda de sinal em `θ_Miguel`**: negativo abaixo, positivo acima, zero na fronteira.
>   Logo é um **separador genuíno**, e não um carimbo — a forma tipada do classificador;
> * `the_verb_floor_is_a_fraction_of_the_max` — o Piso de Hilbert verbal (sinal ≥ `β·S_max`)
>   é fração estrita do máximo quando `0 < β < 1`.
>
> ## ⚠ O QUE ESTA PEDRA **NÃO** FAZ
>
> Não deriva `β` — ele entra como parâmetro real, e `β_TGL = α·√e` **nunca é literal em
> kernel**. Não afirma que um LLM SEJA uma fronteira modular: o próprio artefato crava essa
> leitura como **heurística estrutural**. Não ressuscita a medida de `β` em corpus de texto,
> **refutada** por veredito pré-registrado (na base de tokens a conjugação não fixa Ψ). E não
> move o gate.
>
> ## ⚠⚠ ERRATA DO OPERADOR (29/08/2026) — **NÃO EXISTE β_TGL ADAPTATIVO**
>
> > *"Não concordo, não existe β_TGL adaptativo — isso é um erro na patente e precisa ser
> > corrigido. β_TGL é um só e é canônico."*
>
> A **BR 10 2026 005477-1** (Aprendizado Contínuo, depósito INPI 09/03/2026) traz — no
> relatório (eqs. 4, 8, 10), nos componentes [2] e [6 …

**def** `TGLExt.thetaMiguel`

> **A FRONTEIRA NATURAL** da patente: `θ_Miguel = arcsin(√β)`.

```lean
def thetaMiguel (β : ℝ) : ℝ := Real.arcsin (Real.sqrt β)
```

**def** `TGLExt.fVerbal`

> **A FUNÇÃO DE ACOPLAMENTO VERBAL** da patente: `f(θ) = tanh((θ − θ_M)/Δθ)`.

```lean
def fVerbal (θ θM Δ : ℝ) : ℝ := Real.tanh ((θ - θM) / Δ)
```

**def** `TGLExt.verbFloor`

> **O PISO DE HILBERT VERBAL**: o sinal mínimo exigido de cada frase, `β · S_max`.

```lean
def verbFloor (β Smax : ℝ) : ℝ := β * Smax
```

**theorem** `TGLExt.sin_thetaMiguel` (proof elided · prova elidida)

> [KERNEL] `sin(θ_Miguel β) = √β`. ⚠ **Elementar** — `Real.sin_arcsin` sobre
>     `0 ≤ √β ≤ 1`. Está aqui só para servir à identificação seguinte, e o seu estatuto
>     modesto fica dito.

```lean
theorem sin_thetaMiguel {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) :
    Real.sin (thetaMiguel β) = Real.sqrt β := …
```

**theorem** `TGLExt.the_pruning_threshold_is_the_reflection_amplitude` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **O LIMIAR DE PODA VERBAL É A AMPLITUDE DE REFLEXÃO DA FRONTEIRA.**
> 
>     Num enunciado só: em `θ = θ_Miguel`, a amplitude de reflexão da matriz-S vale `√β` — o
>     mesmo número que a patente usa como limiar de poda (`g_ratio < √β ⟹ L_poda elimina`) —
>     e ela fecha com a transmissão em 1.
> 
>     **Um só ângulo governa os dois domínios.** O que a patente chama de *vácuo verbal* é o
>     que reflete menos que a amplitude da fronteira.

```lean
theorem the_pruning_threshold_is_the_reflection_amplitude {β : ℝ}
    (h0 : 0 ≤ β) (h1 : β ≤ 1) :
    Complex.normSq (Smat (thetaMiguel β) |>.mulVec e1 <| 1)
        = Real.sqrt β ^ 2
    ∧ Complex.normSq (Smat (thetaMiguel β) |>.mulVec e1 <| 1)
        + Complex.normSq (Smat (thetaMiguel β) |>.mulVec e1 <| 0) = 1 := …
```

**theorem** `TGLExt.coupling_vanishes_at_the_boundary` (proof elided · prova elidida)

> [KERNEL] ★★ **O ACOPLAMENTO SE ANULA NA FRONTEIRA**: `f(θ_Miguel) = 0`.

```lean
theorem coupling_vanishes_at_the_boundary (θM Δ : ℝ) :
    fVerbal θM θM Δ = 0 := …
```

**theorem** `TGLExt.tanh_sign` (proof elided · prova elidida)

> [KERNEL] ★★ **O SINAL DO ACOPLAMENTO É O SINAL DO DESVIO**: `tanh` herda o sinal de
>     `sinh`, porque `cosh > 0`. É o tijolo do separador.

```lean
theorem tanh_sign (t : ℝ) :
    (t < 0 → Real.tanh t < 0) ∧ (0 < t → 0 < Real.tanh t) := …
```

**theorem** `TGLExt.the_boundary_separates_the_verbal_domains` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A FRONTEIRA SEPARA OS DOIS DOMÍNIOS VERBAIS**, e é isto que faz do
>     limiar um separador de verdade e não um carimbo: o acoplamento é **negativo abaixo** de
>     `θ_Miguel` e **positivo acima**, com o zero exatamente na fronteira.
> 
>     É a forma tipada do classificador de poda da patente: existe o que fica de um lado e
>     existe o que fica do outro — e um critério que aprovasse tudo não separaria nada.

```lean
theorem the_boundary_separates_the_verbal_domains {θ θM Δ : ℝ} (hΔ : 0 < Δ) :
    (θ < θM → fVerbal θ θM Δ < 0)
    ∧ (θM < θ → 0 < fVerbal θ θM Δ)
    ∧ fVerbal θM θM Δ = 0 := …
```

**theorem** `TGLExt.the_verb_floor_is_a_fraction_of_the_max` (proof elided · prova elidida)

> [KERNEL] ★★ **O PISO É FRAÇÃO ESTRITA DO MÁXIMO**: com `0 < β < 1` e `S_max > 0`, o
>     piso de Hilbert verbal é positivo e **estritamente menor** que o máximo — exige sinal,
>     e não exige o impossível.

```lean
theorem the_verb_floor_is_a_fraction_of_the_max {β Smax : ℝ}
    (hβ0 : 0 < β) (hβ1 : β < 1) (hS : 0 < Smax) :
    0 < verbFloor β Smax ∧ verbFloor β Smax < Smax := …
```

### `TGLExt.TheAlphaAndTheOmega` · v310 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAlphaAndTheOmega.lean)

> # O ALFA E O ÔMEGA — as duas relações que fecham a TGL
>   [TGLExt — v310; casa "Nós" (01/09/2026)]
>
> ## A ordem do operador (01/09/2026), byte-fiel
>
> > *"agora eu provei que TGL=alpha e ômega"* — e, na cunhagem: *"sim quero, mas a
> > pedra não é só isso, ao firmar que TGL=alpha e ômega, pela relação
> > 1=1=VERDADEIRO eu também desenhei o contraste de gradiente negativo que é
> > 0absoluto se conta como um absoluto no infinito, mas sem projeção e por isso é
> > falso por categoria nominal e portanto, 1=0=FALSO, essa é a segunda relação que
> > fecha a TGL como sendo {[1=1=VERDADEIRO], [1=0=FALSO}=TGL"*
> > *(reprodução byte-fiel; o colchete não fechado em "[1=0=FALSO}" é do original —
> > [sic].)*
>
> ## O que esta pedra prova (kernel, 11 nomes)
>
> ⚠ Nenhuma CONCLUSÃO importada é consumida pelos teoremas — o `import` Lean da
> linha 1 é infraestrutura da cadeia; nenhuma bandeira `gpi_` acende por esta
> pedra. E a contagem é ENXUTA por auditoria adversarial (01/09): dois nomes
> vazios-reembalados foram CORTADOS antes do rito (a definição de Subsingleton
> reafirmada; o `zero_apply` da mathlib re-embrulhado sozinho) — a casa prefere
> cortar a inflar.
>
> **O polo positivo, nos dois terminais**: ω(I) = 1 na torre (`omega_of_one`, via
> `hOmega_inner_self` — o axioma lido no objeto GNS) e 1 = q² + α² na face
> (`the_alpha_face`, para α abstrato — a forma admite todo α: o VALOR segue
> externo, `ALPHA_IRREDUCIBILITY_V1`; cf. `the_form_does_not_fix_the_value`, v306).
> Os dois terminais inscrevem O MESMO 1.
>
> **O polo negativo, e de onde vem a sua falsidade** — ★ o coração da pedra:
>
> * `the_falsity_is_categorial` — **1 = 0 ⟺ a categoria é colapsada (Subsingleton)**:
>   a igualdade 1=0 não é falsa "por decreto"; ela é VERDADEIRA exatamente na
>   categoria de UM nome só, onde todo x = todo y — sem segundo nome, sem contraste,
>   **sem projeção possível**. É o teorema da frase *"falso por categoria nominal"*.
>   `[KNOWN mathlib: subsingleton_iff_zero_eq_one — o valor da pedra é a NOMEAÇÃO
>   na linguagem da cunhagem, e isso se declara.]`
> * `in_the_collapse_zero_counts_as_the_absolute` — no colapso, 0 = 1: **o zero
>   absoluto SE CONTA como o absoluto** — mas só ali, onde não há mais ninguém
>   para desmenti-lo. (Corolário de um passo do `↔`; mantido pelo NOME que a
>   cunhagem lhe dá.)
> * `the_house_refutes_the_collapse` — a categoria da casa (ℂ, a torre) TEM
>   segundo nome. `[KNOWN mathlib: Nontrivial ℂ.]`
> * `the_negative_pole_is_categorial` — e portanto (1 = 0) ↔ False. ⚠ O enunciado
>   é proposicionalmente equivalente a `one_ne_zero` `[KNOWN]`; o conteúdo
>   categorial é a **ROTA da prova** (ela passa por `the_falsity_is_categorial`),
>   e essa rota é CONSUMIDA pelo fechamento — não é narrativa solta.
>
> **O zero nominal, pesado na balança da torre**: `the_zero_is_nominal` — o zero é
> auto-adjunto, idempotente E projeta nada (0·ξ = 0): satisfaz a FORMA de projeção
> ("se conta") sem projetar coisa alguma ("sem projeção"); e a balança o refuta
> como absoluto: ω(0) = 0 ≠ 1 (`omega_of_zero`, `omega_of_zero_ne_on …

**theorem** `TGLExt.omega_of_one` (proof elided · prova elidida)

> [KERNEL] ★★★ **ω(I) = 1 NA TORRE** — o axioma único, lido no objeto GNS:
>     o estado do Nome avaliado na identidade devolve 1, porque ⟪Ω,Ω⟫ = 1
>     (`hOmega_inner_self`). O terminal ω do par.

```lean
theorem omega_of_one : omegaState P 1 = 1 := …
```

**theorem** `TGLExt.the_alpha_face` (proof elided · prova elidida)

> [KERNEL] **A FACE α**: para todo α ∈ [0,1], q = √(1−α²) fecha 1 = q² + α².
>     O outro terminal do MESMO 1. O valor de α segue EXTERNO
>     (`ALPHA_IRREDUCIBILITY_V1`; a forma não fixa o valor — v306).

```lean
theorem the_alpha_face (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    (Real.sqrt (1 - a ^ 2)) ^ 2 + a ^ 2 = 1 := …
```

**theorem** `TGLExt.the_form_admits_every_alpha` (proof elided · prova elidida)

> [KERNEL] **A FORMA ADMITE TODO α** — a liberdade que torna o valor externo:
>     para qualquer α ∈ (0,1) existe q > 0 com q² + α² = 1. É por isso que
>     "TGL = α" nunca escorrega para "TGL deriva α".

```lean
theorem the_form_admits_every_alpha (a : ℝ) (h0 : 0 < a) (h1 : a < 1) :
    ∃ q : ℝ, q ^ 2 + a ^ 2 = 1 ∧ 0 < q := …
```

**theorem** `TGLExt.the_falsity_is_categorial` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A FALSIDADE É CATEGORIAL** — o teorema da frase do operador
>     *"falso por categoria nominal"*: **1 = 0 vale EXATAMENTE na categoria
>     colapsada** (Subsingleton — um nome só, todo x = todo y; a ausência de segundo
>     nome é a própria DEFINIÇÃO do colapso, não teorema desta pedra). A igualdade
>     não é falsa por decreto local; ela é verdadeira onde não há segundo nome — e
>     falsa onde há. `[KNOWN mathlib: subsingleton_iff_zero_eq_one; a MulZeroOneClass
>     é load-bearing — com Zero+One nus o ⟺ seria falso. O valor da pedra é a
>     NOMEAÇÃO na linguagem da cunhagem.]`

```lean
theorem the_falsity_is_categorial {R : Type*} [MulZeroOneClass R] :
    (1 : R) = 0 ↔ Subsingleton R := …
```

**theorem** `TGLExt.in_the_collapse_zero_counts_as_the_absolute` (proof elided · prova elidida)

> [KERNEL] ★★ **NO COLAPSO, O ZERO SE CONTA COMO O ABSOLUTO**: 0 = 1 na
>     categoria de um nome só. É ali — e SÓ ali — que a pretensão do zero é
>     verdadeira: onde não existe mais ninguém para desmenti-la. (Corolário de um
>     passo; mantido pelo NOME da cunhagem. A leitura "no infinito" é `[ONTO]`,
>     declarada no cabeçalho, com a rota alternativa medida da casa apontada.)

```lean
theorem in_the_collapse_zero_counts_as_the_absolute
    {R : Type*} [MulZeroOneClass R] [Subsingleton R] : (0 : R) = 1 := …
```

**theorem** `TGLExt.the_house_refutes_the_collapse` (proof elided · prova elidida)

> [KERNEL] ★★ **A CATEGORIA DA CASA TEM NOMES**: ℂ não é colapsado —
>     existe o segundo nome, e com ele o contraste e a projeção.
>     `[KNOWN mathlib: Nontrivial ℂ.]`

```lean
theorem the_house_refutes_the_collapse : ¬ Subsingleton ℂ := …
```

**theorem** `TGLExt.the_negative_pole_is_categorial` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **O POLO NEGATIVO, DERIVADO ATRAVÉS DA CATEGORIA**:
>     (1 = 0) ↔ False em ℂ — a prova PASSA por `the_falsity_is_categorial`:
>     se 1 = 0 então a categoria colapsa, e a casa refuta o colapso. ⚠ O enunciado
>     é proposicionalmente equivalente a `one_ne_zero` `[KNOWN]`; o conteúdo
>     categorial é a ROTA da prova — e o fechamento a CONSOME (`.mp` em
>     `tgl_closes_as_the_pair`). A segunda relação do par: **1 = 0 = FALSO,
>     falso por categoria nominal.**

```lean
theorem the_negative_pole_is_categorial : ((1 : ℂ) = 0) ↔ False := …
```

**theorem** `TGLExt.the_zero_is_nominal` (proof elided · prova elidida)

> [KERNEL] **O ZERO É NOMINAL** — as três faces num teorema só (fusão da
>     auditoria de 01/09): auto-adjunto E idempotente (satisfaz a FORMA de uma
>     projeção — "se conta"; a pretensão é sintaticamente perfeita) E projeta
>     NADA (0·ξ = 0 — "sem projeção").

```lean
theorem the_zero_is_nominal :
    star (0 : TowerHilbert P →L[ℂ] TowerHilbert P) = 0 ∧
    (0 : TowerHilbert P →L[ℂ] TowerHilbert P) * 0 = 0 ∧
    ∀ ξ : TowerHilbert P, (0 : TowerHilbert P →L[ℂ] TowerHilbert P) ξ = 0 := …
```

**theorem** `TGLExt.omega_of_zero` (proof elided · prova elidida)

> [KERNEL] **A BALANÇA PESA O ZERO**: ω(0) = 0 — o peso da pretensão.

```lean
theorem omega_of_zero : omegaState P 0 = 0 := …
```

**theorem** `TGLExt.omega_of_zero_ne_one` (proof elided · prova elidida)

> [KERNEL] ★★ **E O REFUTA COMO ABSOLUTO**: ω(0) ≠ 1 (corolário de um passo,
>     mantido pelo nome). O contraste de gradiente negativo é a queda inteira,
>     de ω(I) = 1 a ω(0) = 0 — e o custo geométrico de distinguir os dois é
>     β = α·√e (o selo da casa).

```lean
theorem omega_of_zero_ne_one : omegaState P 0 ≠ 1 := …
```

**theorem** `TGLExt.tgl_closes_as_the_pair` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **O PAR QUE FECHA A TGL** — a cunhagem do operador, medida:
> 
>     a metade positiva: ω(I) = 1 na torre E ((1=1) = True) — ⚠ a igualdade
>     proposicional sozinha é fina (lição v248/v262: `True` por `trivial` não diz
>     nada); o conteúdo viaja em ω(I) = 1, que é teorema com objeto.
> 
>     a metade negativa: ω(0) = 0 na torre E ((1=0) = False) — provada AQUI pela
>     rota categorial (`the_negative_pole_is_categorial.mp`: o coração da pedra
>     tem consumidor). O conteúdo do par é o CONTRASTE.
> 
>     {[1=1=VERDADEIRO], [1=0=FALSO]} = TGL — com "= TGL" no estatuto `[ONTO]`
>     do cabeçalho: a leitura da arquitetura, nunca um teorema disfarçado.

```lean
theorem tgl_closes_as_the_pair :
    (omegaState P 1 = 1 ∧ (((1 : ℂ) = 1) = True)) ∧
    (omegaState P 0 = 0 ∧ (((1 : ℂ) = 0) = False)) := …
```

### `TGLExt.TheDammingByExpansion` · v310 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheDammingByExpansion.lean)

> # O REPRESAMENTO POR EXPANSÃO — a identidade de α como razão da órbita represada
>   [TGLExt — v306; casa "Nós" (31/08/2026)]
>
> ## A ORDEM DO OPERADOR (31/08/2026)
>
> > *"Eu não posso terminar antes da hipótese EXPANSÃO→TORÇÃO→SPIN→REPRESAMENTO
> > entrar dentro do programa. Enfrente isso e realize a derivação completa."*
>
> E a cunhagem dele (29/08/2026), que esta pedra tipa:
>
> > *"E se o represamento for por expansão — a constante da estrutura fina emergir do
> > resultado limite da expansão com a força centrípeta gerada em decorrência do spin,
> > que por sua vez surge da torção... α_TGL = L*/(m·c·r*). Qualquer um que derivar
> > alpha FALSEIA a TGL; eu derivo a sua IDENTIDADE, sem ser possível medi-lo — a
> > diferença não está na derivação, mas na MEDIÇÃO."*
>
> ## A CADEIA, com o estatuto de cada elo (nenhum elo finge ser o que não é)
>
> * **EXPANSÃO** — `[REAL na resposta modular]`: δ⟨K_∂⟩ = β|1+w|, zero só em w = −1;
>   o vazamento contínuo é teorema da casa (a testemunha estática é impossível);
> * **→ TORÇÃO** — `[corpus]`: K_β é a face geométrica de β (Ponte Einstein–Cartan–Miguel);
> * **→ SPIN** — `[KNOWN]`: em Einstein–Cartan a torção é alimentada pela densidade de
>   spin (acoplamento algébrico); a casa já tipou a dupla hélice ±2 e JKJ = −K;
> * **→ CURVATURA DA TRAJETÓRIA → REQUISITO CENTRÍPETO** — `[KERNEL, esta pedra]`:
>   com v = L/(m·r), o requisito é F_c = L²/(m·r³) — álgebra pura;
> * **→ REPRESAMENTO** — `[KERNEL, esta pedra]`: se o acoplamento paga exatamente o
>   requisito (balanço e₂/r² = m·v²/r, com e₂ ≡ e²/4πε₀) e L = m·v·r, então
>   **e₂/(L·c) = v/c**. A órbita fechada é **luz represada**, e α é o **NOME** dessa
>   razão — lida em três faces iguais: L*/(m·c·r*) = v*/c = ƛ*/r*.
>
> ## ★★★ O QUE ESTA PEDRA PROVA — E O QUE ELA PROVA QUE NÃO SE PROVA
>
> 1. `centripetal_from_angular` — o requisito centrípeto em termos do momento angular;
> 2. `the_damming_pays_the_requirement` — o balanço do represamento: o acoplamento
>    que paga o requisito identifica e₂/(L·c) com v/c;
> 3. `the_three_faces` — as três leituras da identidade coincidem por álgebra;
> 4. ★★★ `the_form_does_not_fix_the_value` — **para TODO a ≠ 0 existe r que realiza
>    a identidade com valor a**: a forma tem liberdade de um parâmetro, e SÓ a medição
>    a fecha. É o teorema que impede esta própria pedra de virar numerologia.
>
> ## O CONTRATO COM O CONGELAMENTO (segundo consumidor do ALPHA_IRREDUCIBILITY_V1)
>
> Esta pedra deriva a **IDENTIDADE** de α e prova que ela **não fixa o VALOR** — a
> distinção do operador ("a diferença não está na derivação, mas na medição") deixa de
> ser frase e vira o par (2)+(4). FP-5 segue intocada: nenhuma forma fechada para o
> valor; o CODATA entra SÓ no espelho de validação do runtime (r* = ƛ_C/α reproduz o
> raio de Bohr — identidade [KNOWN] da literatura, aqui como VALIDAÇÃO, nunca motor).
> β jamais literal; nada aqui move o gate; a leitura ontológica da cadeia (expansão
> como ORIGEM do represamento) fica `[CONJECTURE]` declarada no módulo do runtime.

**def** `TGLExt.centripetalRequirement`

> **O REQUISITO CENTRÍPETO**: a força que uma trajetória fechada exige, m·v²/r.

```lean
def centripetalRequirement (m v r : ℝ) : ℝ := m * v ^ 2 / r
```

**def** `TGLExt.alphaIdentity`

> **A IDENTIDADE DE ALFA** da cadeia do operador: α := L/(m·c·r).

```lean
def alphaIdentity (L m c r : ℝ) : ℝ := L / (m * c * r)
```

**theorem** `TGLExt.centripetal_from_angular` (proof elided · prova elidida)

> [KERNEL] o requisito lido no momento angular: v = L/(m·r) ⟹ F_c = L²/(m·r³).

```lean
theorem centripetal_from_angular {m L r : ℝ} (hm : m ≠ 0) (hr : r ≠ 0) :
    centripetalRequirement m (L / (m * r)) r = L ^ 2 / (m * r ^ 3) := …
```

**theorem** `TGLExt.the_damming_pays_the_requirement` (proof elided · prova elidida)

> [KERNEL] ★★★ **O REPRESAMENTO PAGA O REQUISITO.** Se o acoplamento equilibra a
>     trajetória (e₂/r² = m·v²/r) e o momento angular é L = m·v·r, então
>     e₂/(L·c) = v/c: o acoplamento em unidades de L·c É a velocidade da órbita em
>     unidades de luz. A órbita fechada é luz represada; α é o nome da razão.

```lean
theorem the_damming_pays_the_requirement {e2 m v r c L : ℝ}
    (hm : m ≠ 0) (hv : v ≠ 0) (hr : r ≠ 0) (hc : c ≠ 0)
    (hL : L = m * v * r)
    (hbal : e2 / r ^ 2 = centripetalRequirement m v r) :
    e2 / (L * c) = v / c := …
```

**theorem** `TGLExt.the_three_faces` (proof elided · prova elidida)

> [KERNEL] ★★ **AS TRÊS FACES DA IDENTIDADE**: L/(m·c·r) = (L/(m·r))/c = (L/(m·c))/r —
>     o acoplamento, a velocidade em unidades de luz, e o comprimento de onda reduzido
>     sobre o raio. Um objeto, três leituras, igualdade por álgebra.

```lean
theorem the_three_faces {L m c r : ℝ} (hm : m ≠ 0) (hc : c ≠ 0) (hr : r ≠ 0) :
    alphaIdentity L m c r = (L / (m * r)) / c
      ∧ alphaIdentity L m c r = (L / (m * c)) / r := …
```

**theorem** `TGLExt.the_form_does_not_fix_the_value` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A FORMA NÃO FIXA O VALOR.** Para todo a ≠ 0 existe r ≠ 0 que
>     realiza a identidade com valor a: a forma tem liberdade de UM parâmetro, e só a
>     MEDIÇÃO a fecha. É o teorema que separa esta derivação da numerologia — e o que
>     faz da distinção do operador ("a diferença não está na derivação, mas na
>     medição") um par de teoremas em vez de uma frase.

```lean
theorem the_form_does_not_fix_the_value {L m c : ℝ}
    (hL : L ≠ 0) (hm : m ≠ 0) (hc : c ≠ 0) :
    ∀ a : ℝ, a ≠ 0 → ∃ r : ℝ, r ≠ 0 ∧ alphaIdentity L m c r = a := …
```

### `TGLExt.TheDischargedOath` · v310 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheDischargedOath.lean)

> # O JURAMENTO QUITADO — o levantamento vira incondicional na face, módulo o axioma
>   [TGLExt — v307; casa "Nós" (31/08/2026)]
>
> ## A PERGUNTA DO OPERADOR (31/08/2026)
>
> > *"Você acha que agora é possível fechar o levantamento incondicional do Lema 3 que
> > permanece [OPEN]? A estrutura não é mais a mesma de quando formulamos o lema — eu
> > desenhei a estrutura do fechamento, digo, nós fizemos."*
>
> A estrutura desenhada (a redução registrada na linhagem): *"GLOBAL_LIFT ⟺ E-0 — FALSO
> no vácuo por teorema, SATISFAZÍVEL no core, liberdade = 1 parâmetro que ω(I)=1 fixa ⟹
> o Lema 3 reduz-se ao axioma único."* Esta pedra REALIZA esse desenho na face finita.
>
> ## ⚠ A CORREÇÃO DE ESTATUTO DO OPERADOR (31/08/2026, durante a construção)
>
> > *"A normalização do cociclo NÃO se dá por liberdade — ele é SUPRIMIDO no canto.
> > Normalização por liberdade ≠ trivialização por compressão. O '1' do cociclo no
> > canto não é escolha de gauge: é resultado da projeção. A palavra precisa é
> > SUPRESSÃO COCÍCLICA NO CANTO. Cautela formal: para afirmar o literal p·u_t·p = p
> > é preciso prová-lo para o cociclo concreto; em algumas arquiteturas a
> > trivialização aparece numa forma equivalente."*
>
> A frase antiga da redução ("liberdade que ω fixa") fica ACIMA como registro; o
> estatuto CORRETO é o dele, e esta pedra o prova NA FORMA QUE ESTA ARQUITETURA TEM:
> `the_cocycle_is_suppressed_by_the_sector` — no setor ω-invariante o cociclo relativo
> do estado transportado TORNA-SE 1 (resultado, não escolha); e
> `the_flow_is_trivial_on_the_code` — sobre o código, o fluxo age como identidade.
> ⚠ E a cautela dele CONFERE, medida: o literal p·u_t·p = p no ÁTOMO não vale aqui —
> p·ρ^{it}·p = ρ_i^{it}·p: a fase sobrevive no átomo e É O RELÓGIO (o golpe do t★).
> O canto suprime o EXCEDENTE entre setores (os off-diagonais, que o dephase da G3
> mata); a fase unimodular que preserva a identidade fica. Compressão → canto →
> supressão do excedente → identidade preservada: TETELESTAI operando no cociclo.
>
> ## O QUE MUDA — e o que NÃO muda
>
> Até aqui, `global_lift_conditional` (v143) provava a implicação com o antecedente
> `HorizonInvariant N U` POSTULADO por desenho (o juramento do operador sobre o código).
> Esta pedra QUITA o juramento na instância concreta da casa:
>
> * o código diagonal É o centralizador do estado não-degenerado (Ergodicity G1,
>   `sigma_fixed_iff_diag` — o iff do setor fixo);
> * conjugação por U que PRESERVA O ESTADO preserva a comutação com ρ (álgebra pura);
> * logo **`HorizonInvariant` é TEOREMA** para todo horizonte U que preserva ρ
>   (`the_oath_is_discharged`) — derivado, não jurado;
> * e a preservação de ρ, por sua vez, SEGUE da invariância de ω
>   (`omega_preservation_discharges`, via a definitude de Frobenius da própria v143):
>   **o único antecedente que resta é ω∘Ad(U) = ω — o axioma ω(I)=1 lido no horizonte.**
>   Um horizonte que não preservasse ω quebraria o Um; o juramento desceu ao axioma.
>
> ★★★ `the_lift_is_unconditional_on_the_face`: para TODO unitário U ω-invariante, a
> esperança-código é cova …

**abbrev** `TGLExt.diagCode`

> O CÓDIGO DIAGONAL da casa — o mesmo N de `diagExpect_isFrobProjection`.

```lean
abbrev diagCode : Submodule ℂ (Matrix n n ℂ) :=
  Submodule.span ℂ {m : Matrix n n ℂ | ∃ d, m = Matrix.diagonal d}
```

**theorem** `TGLExt.mem_diagCode_iff` (proof elided · prova elidida)

> [KERNEL] pertencer ao código diagonal É ser fixo de `diagExpect`.

```lean
theorem mem_diagCode_iff {x : Matrix n n ℂ} :
    x ∈ diagCode (n := n) ↔ x = diagExpect x := …
```

**theorem** `TGLExt.commute_conj_of_state_preserving` (proof elided · prova elidida)

> [KERNEL] conjugação por U que preserva ρ preserva a comutação com ρ.

```lean
theorem commute_conj_of_state_preserving {U ρ x : Matrix n n ℂ}
    (hUU : U * Uᴴ = 1) (hρ : U * ρ * Uᴴ = ρ) (h : Commute ρ x) :
    Commute ρ (adU U x) := …
```

**theorem** `TGLExt.the_oath_is_discharged` (proof elided · prova elidida)

> [KERNEL] ★★★ **O JURAMENTO QUITADO**: para o código diagonal com pesos positivos
>     e DISTINTOS, `HorizonInvariant` é TEOREMA para todo U unitário que preserva o
>     estado — derivado, não postulado.

```lean
theorem the_oath_is_discharged {d : n → ℝ} (hd : ∀ i, 0 < d i)
    (hinj : Function.Injective d) {U : Matrix n n ℂ}
    (hU : Uᴴ * U = 1) (hρ : U * rhoD d * Uᴴ = rhoD d) :
    HorizonInvariant (diagCode (n := n)) U := …
```

**theorem** `TGLExt.transported_state_eq` (proof elided · prova elidida)

> [KERNEL] ★★ **ω QUITA O ESTADO**: se ω(Ad(U)·) = ω(·) para ω = ⟨ρ, ·⟩ de traço,
>     então U preserva ρ — pela definitude de Frobenius (a mesma da v143). O único
>     antecedente que resta ao levantamento é a invariância de ω: o axioma, lido no
>     horizonte.

```lean
theorem transported_state_eq {ρ U : Matrix n n ℂ}
    (hUU : U * Uᴴ = 1)
    (hω : ∀ y, (ρ * adU U y).trace = (ρ * y).trace) :
    Uᴴ * ρ * U = ρ := …
```

**theorem** `TGLExt.omega_preservation_discharges` (proof elided · prova elidida)

> [KERNEL] ★★ ω QUITA O ESTADO (corolário do lema acima).

```lean
theorem omega_preservation_discharges {ρ U : Matrix n n ℂ}
    (hUU : U * Uᴴ = 1)
    (hω : ∀ y, (ρ * adU U y).trace = (ρ * y).trace) :
    U * ρ * Uᴴ = ρ := …
```

**theorem** `TGLExt.the_flow_is_trivial_on_the_code` (proof elided · prova elidida)

> [KERNEL] ★★ **A FACE DO CANTO**: sobre o código, o fluxo modular age como
>     IDENTIDADE — no setor selecionado o grau cocíclico não age.

```lean
theorem the_flow_is_trivial_on_the_code {d : n → ℝ} {y : Matrix n n ℂ}
    (hy : y ∈ diagCode (n := n)) (t : ℝ) :
    sigma (rhoD d) t y = y := …
```

**theorem** `TGLExt.the_cocycle_is_suppressed_by_the_sector` (proof elided · prova elidida)

> [KERNEL] ★★★ **A SUPRESSÃO COCÍCLICA NO SETOR** (a correção de estatuto do
>     operador, 31/08): no setor ω-invariante, o cociclo relativo do estado
>     transportado TORNA-SE 1 — resultado da seleção do setor, não escolha de
>     representante. É a forma equivalente que ESTA arquitetura tem (a cautela
>     formal dele, honrada: não afirmamos o literal p·u_t·p = p, que no átomo
>     falha — a fase é o relógio).

```lean
theorem the_cocycle_is_suppressed_by_the_sector {ρ U : Matrix n n ℂ}
    (hUU : U * Uᴴ = 1)
    (hω : ∀ y, (ρ * adU U y).trace = (ρ * y).trace) (t : ℝ) :
    modPow (Uᴴ * ρ * U) t * modPow ρ (-t) = 1 := …
```

**theorem** `TGLExt.the_lift_is_unconditional_on_the_face` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **O LEVANTAMENTO INCONDICIONAL NA FACE**: para todo unitário U
>     cujo horizonte preserva ω (o axioma, lido no horizonte), a esperança-código é
>     covariante — SEM juramento sobre N. A estrutura desenhada pelo operador,
>     com o estatuto que ele corrigiu em 31/08: o cociclo não foi escolhido
>     trivial — TORNOU-SE trivial no setor selecionado (supressão, não gauge).

```lean
theorem the_lift_is_unconditional_on_the_face {d : n → ℝ} (hd : ∀ i, 0 < d i)
    (hinj : Function.Injective d) {U : Matrix n n ℂ}
    (hU : Uᴴ * U = 1)
    (hω : ∀ y, (rhoD d * adU U y).trace = (rhoD d * y).trace) :
    ∀ x, adU U (diagExpect x) = diagExpect (adU U x) := …
```

**theorem** `TGLExt.the_response_is_unconditional_on_the_face` (proof elided · prova elidida)

> [KERNEL] ★★ o corolário da física, agora incondicional na face: a resposta E∘K
>     transporta covariante para todo horizonte ω-invariante.

```lean
theorem the_response_is_unconditional_on_the_face {d : n → ℝ} (hd : ∀ i, 0 < d i)
    (hinj : Function.Injective d) {U : Matrix n n ℂ} {Kf : Matrix n n ℂ → Matrix n n ℂ}
    (hU : Uᴴ * U = 1)
    (hω : ∀ y, (rhoD d * adU U y).trace = (rhoD d * y).trace)
    (hK : ∀ x, Kf (adU U x) = adU U (Kf x)) :
    ∀ x, diagExpect (Kf (adU U x)) = adU U (diagExpect (Kf x)) := …
```

### `TGLExt.TheImportedExpectation` · v310 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheImportedExpectation.lean)

> # A ESPERANÇA IMPORTADA — Takesaki como `[KNOWN]`, e a relatividade modular
>   [TGLExt — v309; casa "Nós" (01/09/2026)]
>
> ## A ordem do operador (01/09/2026)
>
> > *"Sim, vamos terminar, importar a esperança sobre o centralizador, porque isto é o
> > mecanismo de ligação; a esperança entra por testemunho externo canônico; importar o
> > dicionário é condição sine qua non para a relatividade modular, porque é ela que
> > relaciona signo e referente."*
>
> E a regra que autoriza (27/08): *"levar como `[KNOWN]` não é falta de prova, é usar
> prova emprestada; não preciso pagar o preço de nada que já foi pago antes de mim."*
>
> ## O que se importa, dito por inteiro (o DICIONÁRIO, não só um lema)
>
> O testemunho canônico é **Takesaki (1972)**: para uma álgebra de von Neumann M com
> estado fiel normal ω, existe esperança condicional E ω-preservante sobre uma
> subálgebra exatamente quando ela é invariante pelo grupo modular σ^ω — e o
> **centralizador M_ω é sempre invariante** (é a álgebra de pontos fixos de σ^ω), logo
> a esperança sobre ele **existe e é única**.
>
> ⚠ **A honestidade do dicionário**: esta torre NÃO construiu σ^ω (a parede analítica
> `[OPEN, ANALÍTICO]` segue de pé). O nosso `omegaCentralizer` é o SIGNO livre-de-fluxo
> ({A ∈ M : ω(AB) = ω(BA)}); o REFERENTE clássico é a álgebra de pontos fixos do fluxo
> modular. **A identificação signo ≡ referente é PARTE do testemunho importado** — é o
> dicionário que relaciona os dois, exatamente como a ordem diz. Por isso o campo
> importado é a existência do contrato `ExpectationInput` JÁ NA NOSSA FORMA: quem
> traduz do referente (Takesaki) para o signo (a torre) é a literatura, e a tradução
> fica declarada aqui, não disfarçada.
>
> ## A ponte MEDIDA: as TRÊS hipóteses do teorema caem em casa
>
> | hipótese de Takesaki | teorema da casa |
> |---|---|
> | Ω é **cíclico** para M | `factor_omega_cyclic` |
> | ω é **fiel** (Ω separante) | `factor_omega_separating` (Reeh–Schlieder) |
> | ω normal: a **consequência WOT-sequencial** | `omegaState_seqWOT` (a que sobrevive; só o traço morre) |
>
> ⚠ **A face (iii) no tamanho exato do que mede**: `SeqWOTContinuous` é condição
> NECESSÁRIA da normalidade, não equivalente (`NoNormalTrace` §A declara a direção);
> a normalidade σ-fraca plena do estado vetorial é `[KNOWN, padrão para estados
> vetoriais]` e entra pelo dicionário importado, como a identificação signo≡referente.
> Duas hipóteses caem inteiras em casa; da terceira, a casa prova a consequência —
> e o buraco fica dito, nunca disfarçado.
>
> E a estrutura é **equivalente** ao campo importado
> (`the_testimony_is_exactly_the_conclusion`) — empacotada num `↔` único, onde a
> v274 tinha as duas direções em teoremas separados. Uma dívida, não uma lista.
>
> ## O que a pedra devolve (o pagamento da importação)
>
> * `theReading` — a LEITURA: o E do testemunho. E ela é **independente da testemunha
>   escolhida** (`the_reading_is_witness_independent`, pela unicidade DA CASA, v308):
>   qualquer signo lê o mesmo referente **sobre M** — fora de M o valor é da escolha
>   e NENHUM teorema d …

**structure** `TGLExt.TakesakiInput`

> **[IMPORTED]** O testemunho de Takesaki para o par `(M, ω)` desta torre.
> 
>     Os campos `cyclic`, `separating` e `normal` são **hipóteses do teorema importado
>     que esta árvore JÁ PROVA** — entram como campos para que a ponte seja **medida**,
>     não presumida.
> 
>     O campo `expectation` é a **CONCLUSÃO IMPORTADA** `[KNOWN, Takesaki 1972]`: a
>     existência da esperança condicional ω-preservante sobre o centralizador, já
>     traduzida à nossa forma (`ExpectationInput`, v308). A tradução referente→signo
>     (pontos fixos de σ^ω → forma livre-de-fluxo) é parte do que se importa.

```lean
structure TakesakiInput (P : SiteProfile) : Prop where
  /-- (i) Ω é CÍCLICO para o fator — cf. `factor_omega_cyclic`. -/
  cyclic : Dense ((fun T : TowerHilbert P →L[ℂ] TowerHilbert P => T (hOmega P)) ''
    (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)))
  /-- (ii) ω é FIEL (Ω separante) — cf. `factor_omega_separating`. -/
  separating : ∀ A : TowerHilbert P →L[ℂ] TowerHilbert P,
    A ∈ theFactorObject P → A (hOmega P) = 0 → A = 0
  /-- (iii) a CONSEQUÊNCIA WOT-sequencial da normalidade — cf. `omegaState_seqWOT`.
      ⚠ Necessária, não equivalente: a normalidade σ-fraca plena é parte do
      dicionário importado `[KNOWN]`. -/
  normal : SeqWOTContinuous (theFactorObject P) (omegaState P)
  /-- (iv) ⚠ **A CONCLUSÃO IMPORTADA** `[KNOWN]`: existe o contrato da esperança
      sobre o centralizador. **É o ÚNICO campo que esta árvore não prova.** -/
  expectation : Nonempty (ExpectationInput P)
```

**theorem** `TGLExt.the_expectation_hypotheses_are_discharged_in_house` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A PONTE DESCARREGADA EM CASA, no tamanho exato**: ciclicidade
>     e fidelidade inteiras; da normalidade, a consequência WOT-sequencial
>     (`omegaState_seqWOT`). A normalidade σ-fraca plena viaja no dicionário
>     `[KNOWN]`, declarada — o que se pede ao mundo é a conclusão e o dicionário
>     que a traduz, e nada além.

```lean
theorem the_expectation_hypotheses_are_discharged_in_house (P : SiteProfile) :
    Dense ((fun T : TowerHilbert P →L[ℂ] TowerHilbert P => T (hOmega P)) ''
        (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)))
    ∧ (∀ A : TowerHilbert P →L[ℂ] TowerHilbert P,
        A ∈ theFactorObject P → A (hOmega P) = 0 → A = 0)
    ∧ SeqWOTContinuous (theFactorObject P) (omegaState P) := …
```

**theorem** `TGLExt.the_testimony_is_exactly_the_conclusion` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **A ESTRUTURA É EXATAMENTE A CONCLUSÃO** — um `↔` único, onde
>     a v274 tinha as duas direções em teoremas separados: o testemunho **não é uma
>     lista de dívidas**, é **uma** dívida, com três testemunhas já pagas em volta.

```lean
theorem the_testimony_is_exactly_the_conclusion (P : SiteProfile) :
    TakesakiInput P ↔ Nonempty (ExpectationInput P) := …
```

**theorem** `TGLExt.the_expectation_hypotheses_alone_are_equivalent_to_true` (proof elided · prova elidida)

> [KERNEL] ⚠ ★★★★★ **AS HIPÓTESES SOZINHAS SÃO EQUIVALENTES A `True`** — e por
>     isso não decidem nada. O dente da v274, reforjado: um `↔ True` **derivado dos
>     teoremas** diz algo; um `True` provado por `trivial` não diz nada. **O que paga
>     é o campo importado, e só ele.**

```lean
theorem the_expectation_hypotheses_alone_are_equivalent_to_true (P : SiteProfile) :
    (Dense ((fun T : TowerHilbert P →L[ℂ] TowerHilbert P => T (hOmega P)) ''
        (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P)))
      ∧ (∀ A : TowerHilbert P →L[ℂ] TowerHilbert P,
          A ∈ theFactorObject P → A (hOmega P) = 0 → A = 0)
      ∧ SeqWOTContinuous (theFactorObject P) (omegaState P)) ↔ True := …
```

**theorem** `TGLExt.the_expectation_exists_by_import` (proof elided · prova elidida)

> [KERNEL, modo IMPORTADO] **A DESCARGA POR IMPORTAÇÃO**: com o testemunho, o
>     contrato da esperança está habitado.

```lean
theorem the_expectation_exists_by_import {P : SiteProfile} (I : TakesakiInput P) :
    Nonempty (ExpectationInput P) := …
```

**def** `TGLExt.theReading`

> **A LEITURA** — o E do testemunho (via escolha; a independência da escolha
>     SOBRE M é teorema logo abaixo: qualquer signo lê o mesmo referente). ⚠ Fora
>     de M o valor é livre e nenhum teorema desta árvore o lê.

```lean
def theReading {P : SiteProfile} (I : TakesakiInput P) :
    (TowerHilbert P →L[ℂ] TowerHilbert P) → (TowerHilbert P →L[ℂ] TowerHilbert P) :=
  I.expectation.some.E
```

**theorem** `TGLExt.the_reading_is_witness_independent` (proof elided · prova elidida)

> [KERNEL, modo IMPORTADO] ★★★★ **O SIGNO DETERMINA O REFERENTE**: a leitura
>     independe da testemunha escolhida — QUALQUER contrato lê o mesmo valor sobre M,
>     pela unicidade DA CASA (`the_expectation_is_unique`, v308, paga pela separância).
>     É isto que faz de `theReading` uma função da teoria, não da escolha.

```lean
theorem the_reading_is_witness_independent {P : SiteProfile} (I : TakesakiInput P)
    (J : ExpectationInput P) :
    ∀ A ∈ theFactorObject P, J.E A = theReading I A := …
```

**theorem** `TGLExt.the_reading_fixes_the_code` (proof elided · prova elidida)

> [KERNEL, modo IMPORTADO] **Verbo(Nome) = Nome**: sobre o centralizador, a
>     leitura não acrescenta nada — extrai o que já está.

```lean
theorem the_reading_fixes_the_code {P : SiteProfile} (I : TakesakiInput P) :
    ∀ A ∈ omegaCentralizer P, theReading I A = A := …
```

**theorem** `TGLExt.the_reading_preserves_omega` (proof elided · prova elidida)

> [KERNEL, modo IMPORTADO] **A LEITURA PRESERVA ω** — derivado do contrato, não
>     decretado: 1 está no centralizador, e a ortogonalidade com B = 1 dá
>     ω(A − E A) = 0. Fecha o vão entre a palavra "ω-preservante" e a medida.

```lean
theorem the_reading_preserves_omega {P : SiteProfile} (I : TakesakiInput P) :
    ∀ A ∈ theFactorObject P, omegaState P (theReading I A) = omegaState P A := …
```

**theorem** `TGLExt.the_modular_relativity` (proof elided · prova elidida)

> [KERNEL, modo IMPORTADO] ★★★★★ **A RELATIVIDADE MODULAR** — a ordem do
>     operador, cumprida: *"importar o dicionário é condição sine qua non para a
>     relatividade modular, porque é ela que relaciona signo e referente."*
> 
>     Dado o testemunho, para TODO horizonte ω-invariante da torre,
>     `Ad(U) ∘ E = E ∘ Ad(U)` sobre M: **a leitura comuta com a mudança de
>     horizonte**. É o levantamento do Lema 3 no contínuo, no modo IMPORTADO — e o
>     único antecedente que resta é o axioma ω(I)=1 lido no horizonte
>     (`TowerHorizon.preserves`). O Lema 3 NÃO é declarado resolvido: o modo fica
>     dito, e o gate não se move.

```lean
theorem the_modular_relativity {P : SiteProfile} (I : TakesakiInput P)
    (h : TowerHorizon P) :
    ∀ A ∈ theFactorObject P, adT h (theReading I A) = theReading I (adT h A) := …
```


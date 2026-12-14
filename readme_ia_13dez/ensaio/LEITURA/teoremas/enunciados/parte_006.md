<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 6 of 138 · parte 6 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_005.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_007.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.GNSBridge` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GNSBridge.lean)

> # A ponte GNS: o estado é o primitivo — a representação vem dele
>   [TGLExt — v53, a FLEXÃO começa (Degrau 3)]
>
> A derivação do operador (v52) estabeleceu: o habitante é o FUNCIONAL; a
> observação é o pareamento; a representação vem do estado. A mathlib
> JÁ TEM a construção GNS (`PositiveLinearMap.GNS`, `gnsStarAlgHom`) e o
> `StandardSubspace` (com Tomita/KMS declarados como TODO do próprio
> arquivo da mathlib). Este arquivo constrói a PONTE:
>
> * ★ **O ESTADO DA FRONTEIRA É UM FUNCIONAL POSITIVO** (`gibbs_nonneg` +
>   `gibbs_monotone` + `boundaryState`): `gibbs ρ` com `ρ ⪰ 0` é linear e
>   MONÓTONO na ordem de Loewner — o par (léxico, expressão) tipado como
>   `Matrix n n ℂ →ₚ[ℂ] ℂ`;
> * **A INSTANCIAÇÃO DO GNS: NEGATIVO HONESTO NOMEADO** — o GNS da
>   mathlib existe e o funcional está pronto, mas a instanciação sobre
>   `Matrix n n ℂ` trava no elaborador (whnf timeout na defeq da pilha de
>   instâncias C*/completamento): FALHA NOMEADA
>   `gns_matrix_instance_whnf_timeout` — atrito de ENGENHARIA, não de
>   matemática. Rotas para a próxima pedra: instância global upstream, ou
>   GNS finito sem completamento (PreGNS já é completo em dim finita).
>
> **HONESTIDADE.** O conteúdo REAL desta pedra: o estado da fronteira
> como funcional linear positivo TIPADO (`→ₚ[ℂ]` — o habitante no
> predual, v52, agora no tipo da mathlib) com positividade e monotonia
> [KERNEL]. A composição com o GNS contínuo fica bloqueada e NOMEADA.
> O que segue: Tomita/KMS no GNS (o TODO declarado da própria mathlib —
> `StandardSubspace`), produto cruzado contínuo, fatores. β JAMAIS
> entra: ρ genérico. Sem sorry, sem axiom. Negativo honesto é resultado.

**instance** `(instance)`

> A instância-pacote C* das matrizes, montada dos pais escopados
>     (`Matrix.Norms.L2Operator`): o GNS da mathlib a exige inteira; os
>     campos são EXATAMENTE as instâncias diretas (defeq por construção).

```lean
scoped instance : NonUnitalCStarAlgebra (Matrix n n ℂ) := fast_instance% { }
```

**theorem** `TGLExt.gibbs_nonneg` (proof elided · prova elidida)

> [KERNEL] ★ POSITIVIDADE: `gibbs ρ x ≥ 0` para `ρ, x ⪰ 0` — o estado
>     da fronteira respeita a ordem (rota: `√ρ·x·√ρ ⪰ 0` + ciclo do
>     traço + `√ρ·√ρ = ρ`).

```lean
theorem gibbs_nonneg {ρ x : Matrix n n ℂ} (hρ : ρ.PosSemidef)
    (hx : x.PosSemidef) : 0 ≤ gibbs ρ x := …
```

**theorem** `TGLExt.gibbs_monotone` (proof elided · prova elidida)

> [KERNEL] ★ MONOTONIA: `a ≤ b ⟹ gibbs ρ a ≤ gibbs ρ b` (ordem de
>     Loewner) — o funcional da fronteira é ORDENADO: um estado genuíno.

```lean
theorem gibbs_monotone {ρ : Matrix n n ℂ} (hρ : ρ.PosSemidef)
    {a b : Matrix n n ℂ} (hab : a ≤ b) : gibbs ρ a ≤ gibbs ρ b := …
```

**def** `TGLExt.boundaryState`

> ★ O ESTADO DA FRONTEIRA como funcional linear positivo
>     (`Matrix n n ℂ →ₚ[ℂ] ℂ`) — o habitante no PREDUAL, tipado.

```lean
noncomputable def boundaryState (ρ : Matrix n n ℂ) (hρ : ρ.PosSemidef) :
    Matrix n n ℂ →ₚ[ℂ] ℂ :=
  { toFun := gibbs ρ
    map_add' := pairing_bilinear_right ρ
    map_smul' := fun c a => by simp [gibbs]
    monotone' := fun a b hab => gibbs_monotone hρ hab }
```

**theorem** `TGLExt.boundaryState_apply` (proof elided · prova elidida)

```lean
@[simp] theorem boundaryState_apply (ρ : Matrix n n ℂ) (hρ : ρ.PosSemidef)
    (a : Matrix n n ℂ) : boundaryState ρ hρ a = gibbs ρ a := …
```

### `TGLExt.GNSQuotient` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GNSQuotient.lean)

> # O QUOCIENTE GNS: o pré-fator REPRESENTADO — o radical é um ideal à esquerda
>   [TGLExt — v128, o incremento 50 do programa SemifiniteAnalysis]
>
> A v127 deu o pré-Hilbert isométrico. O FECHO pede o quociente pelo
> núcleo e a ação que desce. Esta pedra faz o passo ALGÉBRICO exato —
> sem Cauchy–Schwarz, sem completamento:
>
> * `gnsInner_conj_symm` — a forma é HERMITIANA: ⟨a,b⟩ = conj⟨b,a⟩
>   (via ρ auto-adjunta e a ciclicidade do traço);
> * `gnsInner_smul_left`/`add_left` — conjugada-linear à esquerda;
> * ★★ `gnsRadical` — o RADICAL N = {a : ∀b, ⟨a,b⟩ = 0} como Submodule ℂ;
> * ★★★ `gnsRadical_left_ideal` — N É UM IDEAL À ESQUERDA: a ∈ N ⟹
>   x·a ∈ N (⟨x a, b⟩ = ⟨a, x† b⟩ = 0) — a condição EXATA para a álgebra
>   agir no quociente;
> * ★★★ `gnsInner_wd_left`/`gnsInner_wd_right` — o produto interno DESCE
>   ao quociente M/N (independe do representante nas duas faces);
> * ★★★ `leftAction_wd` — a ação esquerda x·[a] = [x·a] DESCE ao
>   quociente (bem-definida pelo ideal) — O PRÉ-FATOR REPRESENTADO.
>
> O QUE RESTA (nomeado, sem véu): o completamento de Hilbert de M/N e o
> fecho fraco-* da álgebra representada — o fator de von Neumann como
> objeto topológico. A representação algébrica (GNS finito) está fechada;
> o completamento é o programa.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.chainDensity_selfadjoint` (proof elided · prova elidida)

> [KERNEL] a densidade da torre é auto-adjunta (diagonal real).

```lean
theorem chainDensity_selfadjoint (l : ℝ) (N : ℕ) :
    (chainDensity l N)ᴴ = chainDensity l N := …
```

**theorem** `TGLExt.gnsInner_conj_symm` (proof elided · prova elidida)

> [KERNEL] ★ A FORMA É HERMITIANA: ⟨a,b⟩ = conj⟨b,a⟩.

```lean
theorem gnsInner_conj_symm (l : ℝ) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    gnsInner l N a b = conj (gnsInner l N b a) := …
```

**theorem** `TGLExt.gnsInner_add_left` (proof elided · prova elidida)

> [KERNEL] ★ conjugada-linear à esquerda (soma).

```lean
theorem gnsInner_add_left (l : ℝ) (N : ℕ)
    (a b c : Matrix (chainIdx N) (chainIdx N) ℂ) :
    gnsInner l N (a + b) c = gnsInner l N a c + gnsInner l N b c := …
```

**theorem** `TGLExt.gnsInner_smul_left` (proof elided · prova elidida)

> [KERNEL] ★ conjugada-linear à esquerda (escalar).

```lean
theorem gnsInner_smul_left (l : ℝ) (N : ℕ) (c : ℂ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    gnsInner l N (c • a) b = conj c * gnsInner l N a b := …
```

**def** `TGLExt.gnsRadical`

> ★★ O RADICAL GNS: N = {a : ∀ b, ⟨a,b⟩ = 0} — o núcleo à esquerda
>     da forma, como submódulo ℂ.

```lean
def gnsRadical (l : ℝ) (N : ℕ) :
    Submodule ℂ (Matrix (chainIdx N) (chainIdx N) ℂ) where
  carrier := {a | ∀ b, gnsInner l N a b = 0}
  zero_mem' := by
    intro b
    unfold gnsInner chainState
    rw [conjTranspose_zero, zero_mul, mul_zero, trace_zero]
  add_mem' := by
    intro a b ha hb c
    rw [gnsInner_add_left, ha c, hb c, add_zero]
  smul_mem' := by
    intro c a ha b
    rw [gnsInner_smul_left, ha b, mul_zero]
```

**theorem** `TGLExt.mem_gnsRadical` (proof elided · prova elidida)

```lean
theorem mem_gnsRadical (l : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    a ∈ gnsRadical l N ↔ ∀ b, gnsInner l N a b = 0 := …
```

**theorem** `TGLExt.gnsInner_mul_left_adjoint` (proof elided · prova elidida)

> [KERNEL] ★ a chave: ⟨x·a, b⟩ = ⟨a, x†·b⟩.

```lean
theorem gnsInner_mul_left_adjoint (l : ℝ) (N : ℕ)
    (x a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    gnsInner l N (x * a) b = gnsInner l N a (xᴴ * b) := …
```

**theorem** `TGLExt.gnsRadical_left_ideal` (proof elided · prova elidida)

> [KERNEL] ★★★ O RADICAL É UM IDEAL À ESQUERDA: a ∈ N ⟹ x·a ∈ N —
>     a condição EXATA para a álgebra agir no quociente.

```lean
theorem gnsRadical_left_ideal (l : ℝ) (N : ℕ)
    {a : Matrix (chainIdx N) (chainIdx N) ℂ} (ha : a ∈ gnsRadical l N)
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    x * a ∈ gnsRadical l N := …
```

**theorem** `TGLExt.gnsInner_wd_left` (proof elided · prova elidida)

> [KERNEL] ★★★ o produto interno DESCE (face esquerda): se a − a' ∈ N
>     então ⟨a,b⟩ = ⟨a',b⟩.

```lean
theorem gnsInner_wd_left (l : ℝ) (N : ℕ)
    {a a' : Matrix (chainIdx N) (chainIdx N) ℂ}
    (h : a - a' ∈ gnsRadical l N) (b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    gnsInner l N a b = gnsInner l N a' b := …
```

**theorem** `TGLExt.gnsInner_wd_right` (proof elided · prova elidida)

> [KERNEL] ★★★ o produto interno DESCE (face direita): usa a
>     hermiticidade.

```lean
theorem gnsInner_wd_right (l : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    {b b' : Matrix (chainIdx N) (chainIdx N) ℂ}
    (h : b - b' ∈ gnsRadical l N) :
    gnsInner l N a b = gnsInner l N a b' := …
```

**theorem** `TGLExt.leftAction_wd` (proof elided · prova elidida)

> [KERNEL] ★★★ A AÇÃO ESQUERDA DESCE: se a − a' ∈ N então
>     x·a − x·a' ∈ N — a ação x·[a] = [x·a] é bem-definida no quociente.
>     O PRÉ-FATOR REPRESENTADO.

```lean
theorem leftAction_wd (l : ℝ) (N : ℕ)
    (x : Matrix (chainIdx N) (chainIdx N) ℂ)
    {a a' : Matrix (chainIdx N) (chainIdx N) ℂ}
    (h : a - a' ∈ gnsRadical l N) :
    x * a - x * a' ∈ gnsRadical l N := …
```

### `TGLExt.GNSTower` · before v212 · antes de v212 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GNSTower.lean)

> # A TORRE GNS: o pré-Hilbert do fator, com inclusões ISOMÉTRICAS
>   [TGLExt — v127, o incremento 48 do programa SemifiniteAnalysis]
>
> A v126 deu a torre com estado coerente. O FECHO pede a representação
> GNS: o produto interno ⟨a,b⟩_φ = φ(a†b) em cada andar, e a prova de que
> os degraus PRESERVAM o produto — a torre GNS é isométrica, o pré-Hilbert
> do fator com um único completamento à frente:
>
> * `chainDensity_diag_nonneg` — a densidade da torre é DIAGONAL com
>   entradas reais ≥ 0 (indução por Kronecker de diagonais);
> * ★★ `chainState_positive` — o estado é POSITIVO em TODO andar:
>   Re φ_N(a†a) ≥ 0 — a positividade sobe a torre inteira;
> * `gnsInner` — o produto GNS ⟨a,b⟩ = φ(a†b); ★ aditivo à direita
>   (`gnsInner_add_right`) e hermitiano no argumento (via a forma);
> * ★★★ `gns_isometric_up_tower` — ⟨a⊗1, b⊗1⟩_{N+1} = ⟨a,b⟩_N — os
>   degraus da torre são ISOMETRIAS GNS: o pré-Hilbert do fator é UM
>   espaço só, andar a andar.
>
> O QUE RESTA (nomeado, sem véu): o quociente pelo núcleo, o
> completamento de Hilbert e o fecho fraco-* da ação — o fator como
> álgebra de von Neumann. O pré-Hilbert isométrico está em kernel.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.chainWeights`

> os pesos da densidade da torre (a diagonal).

```lean
def chainWeights (l : ℝ) : (N : ℕ) → chainIdx N → ℝ
  | 0 => fun i => if i = 0 then l / (1 + l) else 1 / (1 + l)
  | N + 1 => fun p => chainWeights l N p.1
      * (if p.2 = 0 then l / (1 + l) else 1 / (1 + l))
```

**theorem** `TGLExt.chainDensity_eq_diagonal`

> [KERNEL] ★ a densidade É a diagonal dos pesos.

```lean
theorem chainDensity_eq_diagonal (l : ℝ) :
    ∀ N : ℕ, chainDensity l N
      = diagonal (fun i => ((chainWeights l N i : ℝ) : ℂ))
  | 0 => by
      rw [show chainDensity l 0 = powersDensity l from rfl]
      unfold powersDensity chainWeights
      congr 1
      funext i
      by_cases hi : i = 0
      · rw [if_pos hi, if_pos hi]
      · rw [if_neg hi, if_neg hi]
  | N + 1 => by
      rw [show chainDensity l (N + 1)
          = chainDensity l N ⊗ₖ powersDensity l from rfl,
        chainDensity_eq_diagonal l N]
      unfold powersDensity
      rw [diagonal_kronecker_diagonal]
      congr 1
      funext p
      rw [show chainWeights l (N + 1) p
          = chainWeights l N p.1
            * (if p.2 = 0 then l / (1 + l) else 1 / (1 + l)) from rfl]
      by_cases hp : p.2 = 0
      · rw [if_pos hp, if_pos hp]
        push_cast
        ring
      · rw [if_neg hp, if_neg hp]
        push_cast
        ring
```

**theorem** `TGLExt.chainWeights_nonneg` (proof elided · prova elidida)

> [KERNEL] ★ os pesos são ≥ 0 em todo andar.

```lean
theorem chainWeights_nonneg (l : ℝ) (hl : 0 < l) :
    ∀ (N : ℕ) (i : chainIdx N), 0 ≤ chainWeights l N i
  | 0, i => by
      unfold chainWeights
      by_cases hi : i = 0
      · rw [if_pos hi]
        positivity
      · rw [if_neg hi]
        positivity
  | N + 1, p => by
      unfold chainWeights
      have h1 := …
```

**theorem** `TGLExt.chainState_positive` (proof elided · prova elidida)

> [KERNEL] ★★ O ESTADO É POSITIVO EM TODO ANDAR: Re φ_N(a†a) ≥ 0.

```lean
theorem chainState_positive (l : ℝ) (hl : 0 < l) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    0 ≤ (chainState l N (aᴴ * a)).re := …
```

**def** `TGLExt.gnsInner`

> o produto interno GNS do andar N: ⟨a,b⟩ = φ(a†b).

```lean
def gnsInner (l : ℝ) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) : ℂ :=
  chainState l N (aᴴ * b)
```

**theorem** `TGLExt.gnsInner_add_right` (proof elided · prova elidida)

> [KERNEL] ★ o produto GNS é aditivo à direita.

```lean
theorem gnsInner_add_right (l : ℝ) (N : ℕ)
    (a b c : Matrix (chainIdx N) (chainIdx N) ℂ) :
    gnsInner l N a (b + c) = gnsInner l N a b + gnsInner l N a c := …
```

**theorem** `TGLExt.gnsInner_self_nonneg` (proof elided · prova elidida)

> [KERNEL] ★ a norma GNS ao quadrado é real ≥ 0 (a forma é positiva).

```lean
theorem gnsInner_self_nonneg (l : ℝ) (hl : 0 < l) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    0 ≤ (gnsInner l N a a).re := …
```

**theorem** `TGLExt.gns_isometric_up_tower` (proof elided · prova elidida)

> [KERNEL] ★★★ A TORRE GNS É ISOMÉTRICA: ⟨a⊗1, b⊗1⟩_{N+1} = ⟨a,b⟩_N —
>     os degraus preservam o produto interno GNS; o pré-Hilbert do fator
>     é UM espaço só, andar a andar.

```lean
theorem gns_isometric_up_tower (l : ℝ) (hl : 0 < l) {N : ℕ}
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    gnsInner l (N + 1) (towerStep a) (towerStep b) = gnsInner l N a b := …
```

### `TGLExt.GeneralNull` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeneralNull.lean)

> # O CONE CONTÍNUO: qualquer direção nula TT resolve — o setor TT FECHADO
>   [TGLExt — v129, o incremento 52 do programa SemifiniteAnalysis]
>
> As v125–v128 fecharam o setor TT direção a direção (cones 1,2,3). Esta
> pedra fecha TODAS as direções de uma vez: para QUALQUER covetor nulo k
> (η(k,k)=0) e QUALQUER polarização simétrica transversal-e-η-traço-zero,
> a onda plana resolve o vácuo linearizado. As três condições algébricas
> matam os três termos do Ricci linearizado:
>
> * `dotCov k` — o funcional linear x ↦ Σ_μ k_μ x_μ (a direção geral);
> * `planeWaveG k w` — a onda ao longo de k;
> * ★★ `pd_pd_planeWaveG` — ∂_i∂_j(c·w∘k) = c·k_j·k_i·w″ (a redução);
> * ★★★ `general_null_tt_ricci_zero` — O TEOREMA GERAL: ε simétrica,
>   η-traço zero (mata o termo do traço), k-transversal (Σ_α η^αα k_α
>   ε_αν = 0, mata os dois termos ∂_α∂_μ) e k-NULO (Σ_α η^αα k_α² = 0,
>   mata o d'Alembertiano) ⟹ Ricci⁽¹⁾ = 0 em toda parte. Isto SUBSUME os
>   cones 1,2,3 (v125–v128) E o cone contínuo (direção nula arbitrária).
>
> O QUE ISTO FECHA: o setor de ondas planas TT no contínuo, em TODA
> direção nula. O QUE RESTA (nomeado): a decomposição completa de
> perturbações GERAIS (superposição de infinitas direções) e as anomalias
> — a segunda metade dos flags de física; os 5 flags NÃO se movem por
> esta pedra.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.dotCov`

> o covetor como funcional linear: x ↦ Σ_μ k_μ x_μ.

```lean
def dotCov (k : Fin 4 → ℝ) : (Fin 4 → ℝ) →L[ℝ] ℝ :=
  ∑ μ : Fin 4, (k μ) • ContinuousLinearMap.proj μ
```

**theorem** `TGLExt.dotCov_apply` (proof elided · prova elidida)

```lean
theorem dotCov_apply (k x : Fin 4 → ℝ) :
    dotCov k x = ∑ μ : Fin 4, k μ * x μ := …
```

**theorem** `TGLExt.dotCov_single` (proof elided · prova elidida)

```lean
theorem dotCov_single (k : Fin 4 → ℝ) (j : Fin 4) :
    dotCov k (Pi.single j 1) = k j := …
```

**def** `TGLExt.planeWaveG`

> a onda plana ao longo de k.

```lean
def planeWaveG (k : Fin 4 → ℝ) (w : ℝ → ℝ) (x : Fin 4 → ℝ) : ℝ :=
  w (dotCov k x)
```

**theorem** `TGLExt.pd_scaled_planeWaveG` (proof elided · prova elidida)

```lean
theorem pd_scaled_planeWaveG (k : Fin 4 → ℝ) (c : ℝ) (w w' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u) (j : Fin 4) :
    pd j (fun y => c * planeWaveG k w y)
      = fun y => c * k j * planeWaveG k w' y := …
```

**theorem** `TGLExt.pd_pd_planeWaveG` (proof elided · prova elidida)

> [KERNEL] ★★ a redução: ∂_i∂_j(c·w∘k) = c·k_j·k_i·w″.

```lean
theorem pd_pd_planeWaveG (k : Fin 4 → ℝ) (c : ℝ) (w w' w'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u) (i j : Fin 4) (x : Fin 4 → ℝ) :
    pd i (pd j (fun y => c * planeWaveG k w y)) x
      = c * k j * k i * w'' (dotCov k x) := …
```

**theorem** `TGLExt.general_null_tt_ricci_zero` (proof elided · prova elidida)

> [KERNEL] ★★★ O CONE CONTÍNUO: para QUALQUER covetor NULO k e QUALQUER
>     polarização ε simétrica, η-traço zero e k-transversal, a onda plana
>     resolve o vácuo linearizado em toda parte. Subsume os cones 1,2,3 E
>     a direção nula arbitrária — o setor de ondas planas TT FECHADO.
> 
>     As três hipóteses matam os três termos do Ricci linearizado:
>     η-traço zero ⟹ termo do traço; k-transversal ⟹ os dois ∂_α∂_μ;
>     k-nulo ⟹ o d'Alembertiano.

```lean
theorem general_null_tt_ricci_zero
    (k : Fin 4 → ℝ) (ε : Fin 4 → Fin 4 → ℝ) (w w' w'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u)
    (hsymm : ∀ μ ν, ε μ ν = ε ν μ)
    (htraceless : (∑ γ : Fin 4, etaDiag γ * ε γ γ) = 0)
    (htransverse : ∀ ν, (∑ α : Fin 4, etaDiag α * k α * ε α ν) = 0)
    (hnull : (∑ α : Fin 4, etaDiag α * k α * k α) = 0)
    (μ ν : Fin 4) (x : Fin 4 → ℝ) :
    linRicci (fun μ ν => fun y => ε μ ν * planeWaveG k w y) μ ν x = 0 := …
```

### `TGLExt.GeometricWitness` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeometricWitness.lean)

> # A TESTEMUNHA GEOMÉTRICA: a metade tipável de FullWitnessData HABITADA
>   [TGLExt — v112, o incremento 33 do programa SemifiniteAnalysis]
>
> A parede da testemunha (v104) pedia AÇÃO GEOMÉTRICA genuína nas
> regiões + covariância + lei do fluxo. Esta pedra a habita:
>
> * Region := ℤ × ℕ — o eixo ℤ é GEOMÉTRICO (o grupo ℤ TRANSLADA:
>   act g (a,i) = (a+g, i) — genuinamente não-trivial: gO ≠ O para
>   g ≠ 0); o eixo ℕ é a ISOTONIA (fibras-caudas ∞-dim do v106,
>   inclusões genuinamente não-sobrejetivas);
> * locks = restrições de T = 1−P₀ às caudas (v106); fluxo GENUÍNO
>   exp(isT) por fibra com a LEI do v102 (lockFlow_add) — `flow_law`
>   PROVADA; covariância U∘ι = ι∘U exata;
> * ★★★ `theGeometricWitness : FullWitnessData` — A METADE TIPÁVEL DA
>   TESTEMUNHA COMPLETA TEM HABITANTE, sob nome NÃO-reservado (a ordem
>   do rito);
> * ★ `witness_action_moves_regions_not_fibers` — A HONESTIDADE COMO
>   TEOREMA: neste habitante a ação move as REGIÕES mas as fibras não a
>   sentem (H(gO) = H(O) por construção) — a ação é geométrica no
>   índice, não dinâmica nas fibras.
>
> O QUE AINDA FALTA (a parede, encolhida e nomeada): ação
> FIBRO-SENSÍVEL de um grupo de POINCARÉ genuíno + fator III₁ +
> H3-derivado + spin-2 contínuo — o espírito inteiro do
> `qgClosureCertificateV2`, que segue RESERVADO (lição v103, quarta
> aplicação). β jamais literal. Sem sorry, sem axiom.

**abbrev** `TGLExt.GeoRegion`

> a região: o eixo ℤ é geométrico (translação); o eixo ℕ é a
>     profundidade da cauda (isotonia).

```lean
abbrev GeoRegion : Type := ℤ × ℕ
```

**def** `TGLExt.geoLe`

> a ordem: mesma posição geométrica; cauda mais funda ⊆ mais rasa.

```lean
def geoLe (O₁ O₂ : GeoRegion) : Prop := O₁.1 = O₂.1 ∧ O₂.2 ≤ O₁.2
```

**abbrev** `TGLExt.geoFiber`

> as fibras: as caudas ∞-dim do v106, pela profundidade.

```lean
abbrev geoFiber (O : GeoRegion) : Type := tailSub O.2
```

**def** `TGLExt.theGeometricNet`

> [KERNEL] ★★ A REDE GEOMÉTRICA: PhysicalNetData com o grupo
>     Multiplicative ℤ TRANSLADANDO as regiões (genuinamente
>     não-trivial) e isotonia genuína nas caudas.

```lean
@[reducible] def theGeometricNet :
    PhysicalNetData GeoRegion geoLe geoFiber geoFiber where …
```

**def** `TGLExt.theGeometricStrong`

> o certificado FORTE sobre a rede geométrica (Dirac genuíno v105 +
>     canto do Nome + frame curvo v104).

```lean
@[reducible] def theGeometricStrong : QGClosureCertificateStrong where
  Region := GeoRegion
  leR := geoLe
  H := geoFiber
  W := geoFiber
  core := theGeometricNet
  core_infinite := ⟨((0 : ℤ), 0), tailSub_not_finiteDimensional 0⟩
  ℍ := ellTwo
  dirac := theGenuineDirac
  home_infinite := ellTwo_not_finiteDimensional
  corner_pos := genuineDirac_corner_pos
  corner_finite := genuineDirac_corner_finite
  frame := theCurvedFrame
  frame_nonconstant := curvedFrame_nonconstant
```

**theorem** `TGLExt.geo_act_one` (proof elided · prova elidida)

> [KERNEL] ★★★ A METADE TIPÁVEL DA TESTEMUNHA COMPLETA HABITADA:
>     ação geométrica de GRUPO genuína (ℤ translada as regiões), lei de
>     grupo, monotonia, LEI DO FLUXO (v102) e covariância exata — sob
>     nome NÃO-reservado (a ordem do rito; o V2 segue reservado).

```lean
theorem geo_act_one (O : GeoRegion) :
    ((O.1 + Multiplicative.toAdd (1 : Multiplicative ℤ), O.2) : GeoRegion)
      = O := …
```

**theorem** `TGLExt.geo_act_mul` (proof elided · prova elidida)

```lean
theorem geo_act_mul (g h : Multiplicative ℤ) (O : GeoRegion) :
    ((O.1 + Multiplicative.toAdd (g * h), O.2) : GeoRegion)
      = ((O.1 + Multiplicative.toAdd h) + Multiplicative.toAdd g, O.2) := …
```

**theorem** `TGLExt.geo_act_mono` (proof elided · prova elidida)

```lean
theorem geo_act_mono (g : Multiplicative ℤ) {O₁ O₂ : GeoRegion}
    (h : geoLe O₁ O₂) :
    geoLe (O₁.1 + Multiplicative.toAdd g, O₁.2)
      (O₂.1 + Multiplicative.toAdd g, O₂.2) := …
```

**theorem** `TGLExt.geo_nontrivial` (proof elided · prova elidida)

```lean
theorem geo_nontrivial :
    (((0 : ℤ) + Multiplicative.toAdd (Multiplicative.ofAdd (1 : ℤ)),
      (0 : ℕ)) : GeoRegion) ≠ (((0 : ℤ), (0 : ℕ)) : GeoRegion) := …
```

**def** `TGLExt.theGeometricWitness`

```lean
def theGeometricWitness : FullWitnessData where
  toQGClosureCertificateStrong := theGeometricStrong
  act_one := fun O => geo_act_one O
  act_mul := fun g h O => geo_act_mul g h O
  act_mono := fun g {O₁ O₂} h => geo_act_mono g h
  geometric_nontrivial := by
    dsimp only [theGeometricStrong, theGeometricNet]
    exact ⟨Multiplicative.ofAdd 1, ((0 : ℤ), (0 : ℕ)), geo_nontrivial⟩
  flow_law := fun O s t x =>
    lockFlow_add (tailLock O.2) (tailLock_selfadjoint O.2) s t x
  covariant_inclusions := fun g {O₁ O₂} hle x => Subtype.ext rfl
```

**theorem** `TGLExt.witness_action_moves_regions_not_fibers` (proof elided · prova elidida)

> [KERNEL] ★ A HONESTIDADE COMO TEOREMA: neste habitante as fibras
>     NÃO sentem a translação — a profundidade da cauda é invariante
>     (a ação é geométrica no índice; ação FIBRO-SENSÍVEL de Poincaré
>     genuíno + III₁ = o espírito restante do V2, RESERVADO).

```lean
theorem witness_action_moves_regions_not_fibers (g : ℤ) (O : GeoRegion) :
    (theGeometricNet.net.act g O).2 = O.2 := …
```

### `TGLExt.GeometryFluctuation` · before v212 · antes de v212 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GeometryFluctuation.lean)

> # As flutuações quânticas da geometria   [TGLExt — v49, gate 6]
>
> O gate: "a geometria deve possuir observáveis quânticos, não apenas
> valores médios" — flutuações Var_{ω}(ĝ), não-comutatividade onde a
> estrutura o exige, e o limite clássico √Var/⟨ĝ⟩ → 0. O que este arquivo
> PROVA [KERNEL]:
>
> * ★ **A VARIÂNCIA DO OBSERVÁVEL GEOMÉTRICO É O DEFEITO DE TRANSPORTE**
>   (`variance_of_projection`): para qualquer projeção P e estado ω,
>   Var_ω(P) = p(1−p) com p = ω(P) — EXATAMENTE o defeito Δ = β(1−β) do
>   v26 ("a variância da moeda da inscrição"): a flutuação quântica da
>   geometria É a resistência do transporte;
> * **A INSTÂNCIA DA FRONTEIRA** (`boundary_mean`/`boundary_variance`): no
>   canal da matriz-S (v41), o observável de reflexão E₁₁ tem média
>   sin²θ e variância sin²θ·cos²θ (runtime: média β, variância β(1−β));
> * ★ **A MEIA-NAT É A FLUTUAÇÃO MÁXIMA** (`variance_le_quarter` +
>   `variance_eq_quarter_iff`): p(1−p) ≤ ¼ com igualdade SE E SOMENTE SE
>   p = ½ — o ponto auto-conjugado x = 1−x (o fundamento-raiz derivado,
>   §88.27.47) é PRECISAMENTE onde a geometria flutua ao máximo: a moeda
>   da fronteira é justa no espelho;
> * ★ **A GEOMETRIA É GENUINAMENTE QUÂNTICA** (`polarization_commutator` +
>   `polarizations_noncommute`): [h₊, h×] = 2·J ≠ 0 — as duas polarizações
>   NÃO comutam, e o comutador fecha NO GERADOR DE HELICIDADE (o J da
>   rotação transversal, v48): a álgebra dos observáveis geométricos
>   fecha sobre o gerador do próprio spin-2;
> * ★ **O LIMITE CLÁSSICO É A LEI DOS GRANDES NÚMEROS** (`sqrt_ratio_eq` +
>   `classical_limit`): a flutuação relativa de M modos agregados é
>   √(M·v)/(M·m) = (√v/m)/√M → 0 — a geometria clássica emerge da
>   quântica por agregação macroscópica, com taxa 1/√M.
>
> **HONESTIDADE.** Este é o ESQUELETO algébrico-assintótico do gate 6:
> variância, cota, máximo, não-comutatividade e limite clássico — em
> kernel. O que NÃO está aqui e segue OPEN: os operadores ĝ_μν/Â(Σ) na
> REDE AQFT contínua com comutadores ditados pela causalidade (a
> testemunha plena), e a dinâmica das flutuações (gate 5/8). No runtime
> (e só lá): p = β no canal da fronteira, Var = β(1−β) = Δ do v26.
> β JAMAIS entra aqui. Sem sorry, sem axiom. Negativo honesto é resultado.

**theorem** `TGLExt.variance_of_projection` (proof elided · prova elidida)

> [KERNEL] ★ VAR = p(1−p): para toda PROJEÇÃO P e estado ω = gibbs ρ,
>     a variância ω(P²) − ω(P)² = ω(P)·(1 − ω(P)) — o DEFEITO DE TRANSPORTE
>     do v26 como a flutuação quântica do observável geométrico.

```lean
theorem variance_of_projection (ρ P : Matrix n n ℂ) (hP : P * P = P) :
    gibbs ρ (P * P) - (gibbs ρ P) ^ 2 = gibbs ρ P * (1 - gibbs ρ P) := …
```

**def** `TGLExt.reflObs`

> O observável de REFLEXÃO do canal: `E₁₁ = |1⟩⟨1|`.

```lean
def reflObs : Matrix (Fin 2) (Fin 2) ℂ := Matrix.single 1 1 1
```

**theorem** `TGLExt.reflObs_proj` (proof elided · prova elidida)

> `E₁₁` é projeção.

```lean
theorem reflObs_proj : reflObs * reflObs = reflObs := …
```

**theorem** `TGLExt.gibbs_reflObs` (proof elided · prova elidida)

> O estado do canal lê a entrada 11: `ω_out(E₁₁) = (ρ_out)₁₁`.

```lean
theorem gibbs_reflObs (ρ : Matrix (Fin 2) (Fin 2) ℂ) :
    gibbs ρ reflObs = ρ 1 1 := …
```

**theorem** `TGLExt.boundary_mean` (proof elided · prova elidida)

> [KERNEL] A MÉDIA DA FRONTEIRA: `⟨E₁₁⟩ = sin²θ` no estado de saída do
>     canal (runtime: β — o peso refletido).

```lean
theorem boundary_mean (θ : ℝ) :
    gibbs (rhoOut θ) reflObs = (Real.sin θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.boundary_variance` (proof elided · prova elidida)

> [KERNEL] ★ A VARIÂNCIA DA FRONTEIRA: `Var(E₁₁) = sin²θ·cos²θ` — no
>     runtime, β(1−β) = o defeito de transporte Δ do v26: A FLUTUAÇÃO
>     QUÂNTICA DA GEOMETRIA DE FRONTEIRA É A RESISTÊNCIA DO TRANSPORTE.

```lean
theorem boundary_variance (θ : ℝ) :
    gibbs (rhoOut θ) (reflObs * reflObs) - (gibbs (rhoOut θ) reflObs) ^ 2
      = (Real.sin θ : ℂ) ^ 2 * (Real.cos θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.variance_le_quarter` (proof elided · prova elidida)

> [KERNEL] A COTA UNIVERSAL DA FLUTUAÇÃO: `p(1−p) ≤ ¼` — nenhum
>     observável-projeção flutua mais que um quarto.

```lean
theorem variance_le_quarter (p : ℝ) : p * (1 - p) ≤ 1 / 4 := …
```

**theorem** `TGLExt.variance_eq_quarter_iff` (proof elided · prova elidida)

> [KERNEL] ★ A MEIA-NAT É O MÁXIMO: `p(1−p) = ¼ ⟺ p = ½` — a flutuação
>     é máxima EXATAMENTE no ponto auto-conjugado x = 1−x (o fundamento-raiz
>     derivado): a moeda da fronteira é justa no espelho.

```lean
theorem variance_eq_quarter_iff (p : ℝ) : p * (1 - p) = 1 / 4 ↔ p = 1 / 2 := …
```

**def** `TGLExt.rotGen`

> O gerador de helicidade `J = [[0,1],[−1,0]]` (o gerador de `rot`).

```lean
def rotGen : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; -1, 0]
```

**theorem** `TGLExt.polarization_commutator` (proof elided · prova elidida)

> [KERNEL] ★ O COMUTADOR DAS POLARIZAÇÕES É O GERADOR DE HELICIDADE:
>     `[h₊, h×] = 2·J` — os observáveis geométricos NÃO comutam, e fecham
>     sobre o gerador do próprio spin-2 (a rotação transversal, v48).

```lean
theorem polarization_commutator :
    polPlus * polCross - polCross * polPlus = (2 : ℝ) • rotGen := …
```

**theorem** `TGLExt.polarizations_noncommute` (proof elided · prova elidida)

> [KERNEL] A NÃO-COMUTATIVIDADE: `h₊·h× ≠ h×·h₊` — a geometria
>     transversal é QUÂNTICA (observáveis incompatíveis).

```lean
theorem polarizations_noncommute : polPlus * polCross ≠ polCross * polPlus := …
```

**theorem** `TGLExt.sqrt_ratio_eq` (proof elided · prova elidida)

> [KERNEL] A IDENTIDADE DA AGREGAÇÃO: a flutuação relativa de M modos é
>     `√(M·v)/(M·m) = (√v/m)/√M` — vale para TODO M (inclusive M = 0, onde
>     ambos os lados são 0 na convenção de divisão).

```lean
theorem sqrt_ratio_eq (v m : ℝ) (M : ℕ) :
    Real.sqrt ((M : ℝ) * v) / ((M : ℝ) * m)
      = (Real.sqrt v / m) / Real.sqrt (M : ℝ) := …
```

**theorem** `TGLExt.classical_limit` (proof elided · prova elidida)

> [KERNEL] ★ O LIMITE CLÁSSICO: `(√v/m)/√M → 0` quando `M → ∞` — a
>     flutuação relativa da geometria agregada morre com 1/√M: a geometria
>     CLÁSSICA emerge da quântica por agregação macroscópica (a lei dos
>     grandes números da moeda da inscrição).

```lean
theorem classical_limit (c : ℝ) :
    Tendsto (fun M : ℕ => c / Real.sqrt (M : ℝ)) atTop (nhds 0) := …
```

**theorem** `TGLExt.classical_limit_physical` (proof elided · prova elidida)

> [KERNEL] O LIMITE CLÁSSICO NA FORMA FÍSICA: `√(M·v)/(M·m) → 0` — a
>     composição das duas peças: a identidade da agregação + a lei dos
>     grandes números.

```lean
theorem classical_limit_physical (v m : ℝ) :
    Tendsto (fun M : ℕ => Real.sqrt ((M : ℝ) * v) / ((M : ℝ) * m))
      atTop (nhds 0) := …
```

### `TGLExt.GlobalLiftConditional` · before v212 · antes de v212 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GlobalLiftConditional.lean)

> # O GLOBAL_LIFT CONDICIONAL: o único teorema aberto, TIPADO como implicação
>   [TGLExt — v143, o fechamento do código (mandato do operador, 27/07/2026)]
>
> O único teorema aberto genuíno do programa é o Lema 3 (GLOBAL_LIFT): a
> covariância GLOBAL do cociclo — a passagem do transporte modular local (cunha
> a cunha, PROVADO) ao funcional de resposta covariante em TODO horizonte. O
> operador respondeu (doutrina 20/07/2026): a invariância-por-horizonte é
> JURAMENTO CONSTITUTIVO — contida em ω(I)=1, assinatura, não dívida. Esta
> pedra faz da resposta a forma que a régua permite: o POSTULADO vira o
> ANTECEDENTE NOMEADO de uma implicação PROVADA — a mesma disciplina do
> Teorema Mestre (H1∧H2∧H3 ⟹ Pêntada):
>
> * `IsFrobProjection` — a esperança-código como projeção ortogonal de
>   Frobenius sobre a subálgebra-código N (a caracterização de Takesaki na
>   face finita: E x ∈ N e (x − E x) ⊥ N);
> * ★★ `frobProjection_unique` — O TAKESAKI FINITO: a projeção-Frobenius
>   sobre N é ÚNICA (definitude do produto de Frobenius) — a esperança
>   condicional preservante é uma só (o fiador da Terminalidade: U se
>   herda, não se impõe);
> * `adU_frob_isometry` — a mudança de horizonte Ad(U) é isometria-Frobenius;
> * ★★★ `global_lift_conditional` — A IMPLICAÇÃO DO LEMA 3: **se** a
>   subálgebra-código é invariante por horizonte (H_inv — o juramento do
>   operador, tipado) **então** a esperança-código é COVARIANTE:
>   Ad(U)∘E = E∘Ad(U) — prova: Ad(U)⁻¹∘E∘Ad(U) é projeção-Frobenius sobre N
>   (isometria + invariância) e a unicidade a identifica com E;
> * ★★ `response_covariant` — o corolário da física: se a fonte K transporta
>   covariante (U_loc, provado no runtime) e E é covariante (o teorema),
>   o funcional de resposta E∘K transporta covariante — a forma do
>   G_μν global condicional;
> * ★ `diagExpect_isFrobProjection` — a instância CONCRETA: a esperança
>   diagonal da casa É a projeção-Frobenius do código diagonal — o teorema
>   dispara em ato, não só em tipo.
>
> HONESTIDADE (a régua): o ANTECEDENTE H_inv segue POSTULADO por desenho — a
> assinatura, não a dívida (como c; como ω(I)=1). A IMPLICAÇÃO é teorema. O
> fecho forte de von Neumann do contínuo segue EXTERNO [KNOWN-COMPOSED]. O
> gate NÃO se move por esta pedra. β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.frob_self_definite` (proof elided · prova elidida)

> [KERNEL] a definitude: frob x x = 0 ⟹ x = 0 (a soma dos |x|²).

```lean
theorem frob_self_definite {x : Matrix n n ℂ} (h : frob x x = 0) : x = 0 := …
```

**def** `TGLExt.IsFrobProjection`

> a caracterização: E é A projeção ortogonal-Frobenius sobre N.

```lean
def IsFrobProjection (N : Submodule ℂ (Matrix n n ℂ))
    (E : Matrix n n ℂ → Matrix n n ℂ) : Prop :=
  ∀ x, E x ∈ N ∧ ∀ y ∈ N, frob (x - E x) y = 0
```

**theorem** `TGLExt.frobProjection_unique` (proof elided · prova elidida)

> [KERNEL] ★★ O TAKESAKI FINITO: a projeção-Frobenius sobre N é ÚNICA —
>     a esperança condicional preservante é UMA SÓ (a face finita da unicidade
>     de Takesaki, o fiador da Terminalidade).

```lean
theorem frobProjection_unique {N : Submodule ℂ (Matrix n n ℂ)}
    {E F : Matrix n n ℂ → Matrix n n ℂ}
    (hE : IsFrobProjection N E) (hF : IsFrobProjection N F) :
    ∀ x, E x = F x := …
```

**def** `TGLExt.adU`

> a mudança de horizonte: conjugação unitária.

```lean
def adU (U x : Matrix n n ℂ) : Matrix n n ℂ := U * x * Uᴴ
```

**theorem** `TGLExt.adU_sandwich` (proof elided · prova elidida)

> o lema-sanduíche: U(Uᴴ z U)Uᴴ = z quando U·Uᴴ = 1.

```lean
theorem adU_sandwich {U : Matrix n n ℂ} (hUU : U * Uᴴ = 1)
    (z : Matrix n n ℂ) : U * (Uᴴ * z * U) * Uᴴ = z := …
```

**theorem** `TGLExt.adU_frob_isometry` (proof elided · prova elidida)

> [KERNEL] ★ Ad(U) é ISOMETRIA-Frobenius (U unitário): a mudança de
>     horizonte preserva o produto interno da inscrição.

```lean
theorem adU_frob_isometry {U : Matrix n n ℂ} (hU : Uᴴ * U = 1)
    (x y : Matrix n n ℂ) : frob (adU U x) (adU U y) = frob x y := …
```

**def** `TGLExt.HorizonInvariant`

> H_inv — o JURAMENTO DO OPERADOR, tipado: a subálgebra-código é
>     invariante pela mudança de horizonte (nas duas faces).

```lean
def HorizonInvariant (N : Submodule ℂ (Matrix n n ℂ))
    (U : Matrix n n ℂ) : Prop :=
  (∀ y ∈ N, adU U y ∈ N) ∧ (∀ y ∈ N, adU Uᴴ y ∈ N)
```

**theorem** `TGLExt.global_lift_conditional` (proof elided · prova elidida)

> [KERNEL] ★★★ O GLOBAL_LIFT CONDICIONAL: **se** o código é invariante
>     por horizonte (H_inv — o postulado do operador como ANTECEDENTE tipado)
>     **então** a esperança-código é COVARIANTE: Ad(U)(E x) = E(Ad(U) x).
>     O único teorema aberto, como implicação PROVADA em kernel.

```lean
theorem global_lift_conditional {N : Submodule ℂ (Matrix n n ℂ)}
    {E : Matrix n n ℂ → Matrix n n ℂ} {U : Matrix n n ℂ}
    (hU : Uᴴ * U = 1) (hinv : HorizonInvariant N U)
    (hE : IsFrobProjection N E) :
    ∀ x, adU U (E x) = E (adU U x) := …
```

**theorem** `TGLExt.response_covariant` (proof elided · prova elidida)

> [KERNEL] ★★ A RESPOSTA COVARIANTE: se a fonte K transporta covariante
>     (U_loc — provado no runtime para cunhas) e E é covariante (o teorema),
>     o funcional de resposta E∘K transporta covariante — a FORMA do
>     G_μν global, condicional a H_inv.

```lean
theorem response_covariant {N : Submodule ℂ (Matrix n n ℂ)}
    {E K : Matrix n n ℂ → Matrix n n ℂ} {U : Matrix n n ℂ}
    (hU : Uᴴ * U = 1) (hinv : HorizonInvariant N U)
    (hE : IsFrobProjection N E)
    (hK : ∀ x, K (adU U x) = adU U (K x)) :
    ∀ x, E (K (adU U x)) = adU U (E (K x)) := …
```

**theorem** `TGLExt.diagExpect_isFrobProjection` (proof elided · prova elidida)

> [KERNEL] ★ A INSTÂNCIA CONCRETA: diagExpect é projeção-Frobenius sobre
>     o código diagonal — a esperança de Takesaki da casa, em ato.

```lean
theorem diagExpect_isFrobProjection :
    IsFrobProjection
      (Submodule.span ℂ {m : Matrix n n ℂ | ∃ d, m = Matrix.diagonal d})
      (diagExpect (n := n)) := …
```

### `TGLExt.GlobalLiftLadder` · before v212 · antes de v212 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GlobalLiftLadder.lean)

> # A escada do GLOBAL_LIFT: densidade diádica, a obstrução do traço
>   discreto e o canal de medição no referencial-S   [TGLExt — v45]
>
> O esqueleto KERNELIZÁVEL da derivação do operador (13/07/2026) para o
> núcleo contínuo do GLOBAL_LIFT — a escada `ℤ → ⋃ₙ 2⁻ⁿℤ → ℝ`:
>
> * **A DENSIDADE DIÁDICA, QUANTITATIVA** (§1 da derivação): o ponto
>   diádico mais próximo no estágio `n` erra no máximo `2⁻ⁿ/2`
>   (`dyadic_approx`), os estágios são encaixados (`dyadic_stage_mono`) e
>   a aproximação CONVERGE (`dyadic_tendsto`). No contínuo [KNOWN,
>   Takesaki/Dykema]: a densidade + continuidade forte de λ dão
>   `(⋃ₙ Cₙ)'' = M ⋊_σ ℝ` — a parte analítica fica EXTERNA (fecho forte
>   de von Neumann não é formalizável hoje na mathlib).
>
> * **A OBSTRUÇÃO DO TRAÇO DISCRETO** (§2 — a joia): no estágio
>   `h = 2⁻ⁿ`, o parâmetro dual `s_h = 2π·2ⁿ` fixa o reticulado ponto a
>   ponto (`annihilator_fixes_stage`: `e^{−i·s_h·kh} = 1`); mas a lei de
>   escala de Takesaki `τ∘θ_s = e^{−s}·τ` então força `τ = 0` em todo
>   elemento fixo (`DualScalingData.fixed_tau_zero`, tipada geometry-free
>   no estilo TransportData). **A semifinitude do traço é IMPOSSÍVEL em
>   cada estágio discreto — ela só pode emergir no fecho contínuo.** A
>   frase "o que faltava era exatamente o contínuo" virou teorema.
>
> * **O CANAL DE MEDIÇÃO MODULAR** (§4 — o encaixe das duas pontas):
>   `T^S_t = Ad(Sᴴ)∘D_t∘Ad(S)` é SEMIGRUPO genuíno (`sFrame_add` — v41
>   matriz-S + v43 dephasing compostos) e CONVERGE para a esperança
>   comprimida (`sFrame_tendsto`); o endpoint da medição é a diagonal
>   `(cos²θ, sin²θ)` (`dephased_rhoOut_*`) — a matriz-S gera a distinção,
>   o dephasing a inscreve como peso.
>
> **HONESTIDADE.** θ e taxas GENÉRICOS; `sin²θ_M = β` e a taxa de Davies
> `β·gap` são leituras de RUNTIME — β JAMAIS entra aqui. O que NÃO está
> aqui e segue ABERTO: o fecho forte de von Neumann da escada (EXTERNO,
> [KNOWN-COMPOSED]); o iso de estágio `Cₙ ≅ M⋊_{σ_h}ℤ` [KNOWN, ação
> induzida]; T1-colapso ao KMS (exige centralizador trivial = ergodicidade
> do ESTADO — nomeada, condicional); a testemunha III₁ plena
> (`canonicalFullTGLWitness`) e o P_F covariante com `0 < τ(P_F) < ∞`
> (o resíduo físico preciso). Sem sorry, sem axiom. Negativo honesto é
> resultado.

**def** `TGLExt.dyadicNearest`

> O ponto diádico mais próximo de `t` no estágio `n`: `round(t·2ⁿ)/2ⁿ`.

```lean
def dyadicNearest (t : ℝ) (n : ℕ) : ℝ := (round (t * 2 ^ n) : ℝ) / 2 ^ n
```

**theorem** `TGLExt.dyadic_approx` (proof elided · prova elidida)

> [KERNEL] A MALHA DIÁDICA ERRA NO MÁXIMO `2⁻ⁿ/2`: a forma
>     QUANTITATIVA da densidade de `⋃ₙ 2⁻ⁿℤ` em ℝ — o degrau `n` da
>     escada aproxima qualquer tempo real com erro `≤ h/2`.

```lean
theorem dyadic_approx (t : ℝ) (n : ℕ) :
    |t - dyadicNearest t n| ≤ ((2 : ℝ) ^ n)⁻¹ / 2 := …
```

**theorem** `TGLExt.dyadic_stage_mono` (proof elided · prova elidida)

> [KERNEL] OS ESTÁGIOS SÃO ENCAIXADOS: `k/2ⁿ = 2k/2ⁿ⁺¹` — cada ponto
>     do degrau `n` vive no degrau `n+1` (a monotonia `Cₙ ⊂ Cₙ₊₁`).

```lean
theorem dyadic_stage_mono (k : ℤ) (n : ℕ) :
    (k : ℝ) / 2 ^ n = ((2 * k : ℤ) : ℝ) / 2 ^ (n + 1) := …
```

**theorem** `TGLExt.dyadic_tendsto` (proof elided · prova elidida)

> [KERNEL] A ESCADA CONVERGE: `dyadicNearest t n → t` — todo tempo
>     real é limite da sua sombra diádica (a densidade como limite;
>     no contínuo, com a continuidade forte de λ [KNOWN], isto é o que
>     gera o core ℝ a partir dos degraus ℤ).

```lean
theorem dyadic_tendsto (t : ℝ) :
    Tendsto (fun n : ℕ => dyadicNearest t n) atTop (nhds t) := …
```

**theorem** `TGLExt.annihilator_fixes_stage` (proof elided · prova elidida)

> [KERNEL] O ANIQUILADOR DO ESTÁGIO: em `h = 2⁻ⁿ`, o parâmetro dual
>     `s_h = 2π·2ⁿ` fixa TODO o reticulado: `e^{−i·s_h·(k·h)} = 1` para
>     todo `k ∈ ℤ` — a ação dual em `s_h` age trivialmente no degrau `n`.

```lean
theorem annihilator_fixes_stage (n : ℕ) (k : ℤ) :
    Complex.exp (-Complex.I * (2 * (Real.pi : ℂ) * 2 ^ n)
      * ((k : ℂ) * ((2 : ℂ) ^ n)⁻¹)) = 1 := …
```

**theorem** `TGLExt.scaling_fixed_eq_zero` (proof elided · prova elidida)

> [KERNEL] ESCALA ≠ 1 MATA O VALOR FIXO (o passo algébrico da
>     obstrução): se `x = c·x` com `c ≠ 1`, então `x = 0`.

```lean
theorem scaling_fixed_eq_zero {c x : ℝ} (hc : c ≠ 1) (h : x = c * x) : x = 0 := …
```

**structure** `TGLExt.DualScalingData`

> OS DADOS DA ESCALA DUAL (geometry-free, estilo TransportData): um
>     funcional `τ`, uma família `θ_s` e a LEI DE ESCALA de Takesaki
>     `τ∘θ_s = e^{−s}·τ`. [Os campos são DADOS; no core real, `τ` é o
>     traço canônico e `θ` a ação dual — KNOWN, Takesaki 1973.]

```lean
structure DualScalingData (M : Type) where
  /-- O funcional (no core: o traço canônico). -/
  tau : M → ℝ
  /-- A família de transformações (no core: a ação dual `θ_s`). -/
  theta : ℝ → M → M
  /-- A LEI DE ESCALA de Takesaki: `τ(θ_s(m)) = e^{−s}·τ(m)`. -/
  scaling : ∀ (s : ℝ) (m : M), tau (theta s m) = Real.exp (-s) * tau m
```

**theorem** `TGLExt.DualScalingData.fixed_tau_zero` (proof elided · prova elidida)

> [KERNEL] ★ A OBSTRUÇÃO DO ESTÁGIO DISCRETO: qualquer elemento fixado
>     por `θ_{s₀}` com `s₀ > 0` tem `τ = 0`. Com o aniquilador
>     `s₀ = 2π·2ⁿ` (que fixa o degrau `n` inteiro), NENHUM degrau discreto
>     porta um elemento de traço finito positivo — **a semifinitude do
>     traço só pode emergir no fecho contínuo**. O no-go
>     `dualInvariant_PF_no_go` da casa deixa de ser obstáculo e vira
>     bússola: o canto `P_F` deve ser fixado pelo fluxo INTERNALIZADO
>     `Ad λ(s)` (τ-preservante), jamais pela ação dual.

```lean
theorem DualScalingData.fixed_tau_zero {M : Type} (D : DualScalingData M)
    {s₀ : ℝ} (hs : 0 < s₀) {m : M} (hfix : D.theta s₀ m = m) : D.tau m = 0 := …
```

**theorem** `TGLExt.DualScalingData.dyadic_stage_tau_zero` (proof elided · prova elidida)

> [KERNEL] O corolário diádico: com `s₀ = 2π·2ⁿ`, todo elemento do
>     degrau `n` fixado pela ação dual tem `τ = 0`.

```lean
theorem DualScalingData.dyadic_stage_tau_zero {M : Type} (D : DualScalingData M)
    (n : ℕ) {m : M} (hfix : D.theta (2 * Real.pi * 2 ^ n) m = m) : D.tau m = 0 := …
```

**def** `TGLExt.sFrame`

> O SEMIGRUPO NO REFERENCIAL DA MATRIZ-S:
>     `T^S_t = Ad(Sᴴ)∘D_t∘Ad(S)` — o encaixe exato das duas pontas já
>     provadas no kernel (matriz-S v41 + dephasing v43).

```lean
def sFrame (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (t : ℝ)
    (x : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (Smat θ)ᴴ * dephase g t (Smat θ * x * (Smat θ)ᴴ) * Smat θ
```

**theorem** `TGLExt.sFrame_zero` (proof elided · prova elidida)

> `T^S_0 = id`.

```lean
theorem sFrame_zero (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ)
    (x : Matrix (Fin 2) (Fin 2) ℂ) : sFrame θ g 0 x = x := …
```

**theorem** `TGLExt.sFrame_add` (proof elided · prova elidida)

> [KERNEL] LEI DE SEMIGRUPO NO REFERENCIAL-S: `T^S_{s+t} = T^S_s∘T^S_t`
>     — a composição v41+v43 é um semigrupo GENUÍNO (a família de medição
>     `D_t∘Ad(S)` sozinha não é; o referencial-S conserta).

```lean
theorem sFrame_add (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (s t : ℝ)
    (x : Matrix (Fin 2) (Fin 2) ℂ) :
    sFrame θ g (s + t) x = sFrame θ g s (sFrame θ g t x) := …
```

**theorem** `TGLExt.sFrame_tendsto` (proof elided · prova elidida)

> [KERNEL] CONVERGÊNCIA NO REFERENCIAL-S:
>     `T^S_t(x) → Ad(Sᴴ)∘E_D∘Ad(S)(x)` — o semigrupo composto converge
>     para a esperança condicional comprimida pelo canal: U (matriz-S) +
>     T1 (dephasing) = canal modular de medição.

```lean
theorem sFrame_tendsto (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0)
    (hgpos : ∀ i j, i ≠ j → 0 < g i j) (x : Matrix (Fin 2) (Fin 2) ℂ) :
    Tendsto (fun t => sFrame θ g t x) atTop
      (nhds ((Smat θ)ᴴ * diagExpect (Smat θ * x * (Smat θ)ᴴ) * Smat θ)) := …
```

**theorem** `TGLExt.dephased_rhoOut_zero_zero` (proof elided · prova elidida)

> [KERNEL] O ENDPOINT DA MEDIÇÃO, peso transmitido:
>     `E_D(ρ_out)₀₀ = cos²θ` (runtime: `1−β`).

```lean
theorem dephased_rhoOut_zero_zero (θ : ℝ) :
    diagExpect (rhoOut θ) 0 0 = (Real.cos θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.dephased_rhoOut_one_one` (proof elided · prova elidida)

> [KERNEL] O ENDPOINT DA MEDIÇÃO, peso refletido:
>     `E_D(ρ_out)₁₁ = sin²θ` — NO RUNTIME (e só lá): `sin²θ_M = β`. A
>     matriz-S gera a distinção; o dephasing a inscreve como peso.

```lean
theorem dephased_rhoOut_one_one (θ : ℝ) :
    diagExpect (rhoOut θ) 1 1 = (Real.sin θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.measurement_channel_endpoint` (proof elided · prova elidida)

> [KERNEL] O CANAL DE MEDIÇÃO MODULAR CONVERGE:
>     `D_t(ρ_out(θ)) → E_D(ρ_out(θ))` — o estado puro de saída do canal
>     v41 defasa (v43) para a mistura diagonal `(cos²θ, sin²θ)`.

```lean
theorem measurement_channel_endpoint (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ)
    (hg0 : ∀ i, g i i = 0) (hgpos : ∀ i j, i ≠ j → 0 < g i j) :
    Tendsto (fun t => dephase g t (rhoOut θ)) atTop
      (nhds (diagExpect (rhoOut θ))) := …
```

### `TGLExt.GravitonPolarization` · before v212 · antes de v212 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GravitonPolarization.lean)

> # O gráviton observável: cinemática de spin-2 em kernel   [TGLExt — v48, gate 7]
>
> A leitura da casa (FECHAMENTO_MATRIZ_S_CORE_II.md): **gráviton fundamental
> = I** (o operador que conserva 1=1; atravessa σ_t, J, Δ sem deformar; custo
> zero) e **gráviton observável = δI_modular** (a excitação em torno da
> identidade). O que este arquivo PROVA [KERNEL]:
>
> * **DUAS POLARIZAÇÕES FÍSICAS**: o plano transversal carrega exatamente
>   duas polarizações — `polPlus = diag(1,−1)` e `polCross = offdiag(1,1)`,
>   simétricas e SEM TRAÇO; toda simétrica sem traço 2×2 é combinação delas
>   (`polarization_decomposition`) e elas são independentes
>   (`polarizations_independent`);
> * ★ **HELICIDADE ±2 COMO TEOREMA** (`rot_conj_polPlus/Cross`): sob a
>   rotação transversal de ângulo θ, o dubleto (h₊, h×) gira em **2θ** —
>   `Rᵀh₊R = cos(2θ)h₊ + sin(2θ)h×` — o DOBRO do ângulo: spin 2;
> * **O MODO-TRAÇO É INVARIANTE** (`rot_conj_one`): `Rᵀ·1·R = 1` — a
>   identidade não gira (spin 0): o gráviton FUNDAMENTAL atravessa a
>   rotação sem deformar, exatamente como atravessa o fluxo modular
>   (`sigma_one`, kernel v43) — custo zero;
> * **INVARIÂNCIA DE GAUGE DO CONTEÚDO TT** (`gauge_transverse_zero`): para
>   o vetor de onda NULO `k = (1,0,0,1)` (propagação causal:
>   `minkNorm4_nullK`), a transformação de gauge linearizada
>   `h ↦ h + k⊗ξ + ξ⊗k` NÃO toca o bloco transversal — as duas
>   polarizações são o conteúdo físico invariante;
> * **O CÁLCULO DA EXCITAÇÃO** (`excite A x = Ax − xA`):
>   `excite_one_zero` — **a identidade não se excita: δ_A(1) = 0, o
>   gráviton fundamental não custa** (a face algébrica do H_eff = 0 e da
>   masslessness); `excite_leibniz` — a excitação é DERIVAÇÃO (o mecanismo
>   curvatura-por-comutador do E11/v16, razão medida 0,9970); e
>   `Smat_sub_one` — o desvio da matriz-S da identidade é GERADO por G
>   (`Smat θ − 1 = (cosθ−1)•1 + sinθ•G`): δI_modular no canal da fronteira
>   tem gerador G com G² = −1.
>
> **HONESTIDADE.** Isto é a CINEMÁTICA de spin-2 (contagem, helicidade,
> gauge, excitação) — em kernel. O que NÃO está aqui e segue com estatuto:
> a DINÂMICA (equação de onda de □h̄=0 derivada da ação modular — gate 5,
> Lovelock/Jacobson E7 [CONDITIONAL]); o gráviton INTERAGENTE, fantasmas e
> renormalização (gate 8, OPEN); amplitudes (OPEN). No runtime (e só lá):
> sin²θ_M = β lê o custo da excitação de fronteira. β JAMAIS entra aqui.
> Sem sorry, sem axiom. Negativo honesto é resultado.

**def** `TGLExt.polPlus`

> A polarização `+`: `h₊ = diag(1, −1)`.

```lean
def polPlus : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, -1]
```

**def** `TGLExt.polCross`

> A polarização `×`: `h× = offdiag(1, 1)`.

```lean
def polCross : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; 1, 0]
```

**theorem** `TGLExt.polPlus_symm` (proof elided · prova elidida)

> `h₊` é simétrica.

```lean
theorem polPlus_symm : polPlusᵀ = polPlus := …
```

**theorem** `TGLExt.polCross_symm` (proof elided · prova elidida)

> `h×` é simétrica.

```lean
theorem polCross_symm : polCrossᵀ = polCross := …
```

**theorem** `TGLExt.polPlus_traceless` (proof elided · prova elidida)

> `h₊` é SEM TRAÇO.

```lean
theorem polPlus_traceless : polPlus.trace = 0 := …
```

**theorem** `TGLExt.polCross_traceless` (proof elided · prova elidida)

> `h×` é SEM TRAÇO.

```lean
theorem polCross_traceless : polCross.trace = 0 := …
```

**theorem** `TGLExt.polarization_decomposition` (proof elided · prova elidida)

> [KERNEL] ★ EXATAMENTE DUAS POLARIZAÇÕES: toda matriz 2×2 SIMÉTRICA e
>     SEM TRAÇO é combinação de `h₊` e `h×` — o espaço físico transversal
>     tem dimensão DOIS (os dois graus de liberdade do gráviton).

```lean
theorem polarization_decomposition (h : Matrix (Fin 2) (Fin 2) ℝ)
    (hsym : hᵀ = h) (htr : h.trace = 0) :
    h = h 0 0 • polPlus + h 0 1 • polCross := …
```

**theorem** `TGLExt.polarizations_independent` (proof elided · prova elidida)

> [KERNEL] AS POLARIZAÇÕES SÃO INDEPENDENTES: `a•h₊ + b•h× = 0 ⟹ a = b = 0`.

```lean
theorem polarizations_independent (a b : ℝ)
    (h : a • polPlus + b • polCross = 0) : a = 0 ∧ b = 0 := …
```

**def** `TGLExt.rot`

> A rotação transversal `R(θ) = [[cos, sin], [−sin, cos]]`.

```lean
def rot (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos θ, Real.sin θ; -Real.sin θ, Real.cos θ]
```

**theorem** `TGLExt.rot_add` (proof elided · prova elidida)

> Lei de grupo da rotação.

```lean
theorem rot_add (a b : ℝ) : rot a * rot b = rot (a + b) := …
```

**theorem** `TGLExt.rot_conj_polPlus` (proof elided · prova elidida)

> [KERNEL] ★ HELICIDADE +2, componente `+`:
>     `R(θ)ᵀ·h₊·R(θ) = cos(2θ)·h₊ + sin(2θ)·h×` — a polarização gira no
>     DOBRO do ângulo: SPIN 2 como teorema de kernel.

```lean
theorem rot_conj_polPlus (θ : ℝ) :
    (rot θ)ᵀ * polPlus * rot θ
      = Real.cos (2 * θ) • polPlus + Real.sin (2 * θ) • polCross := …
```

**theorem** `TGLExt.rot_conj_polCross` (proof elided · prova elidida)

> [KERNEL] ★ HELICIDADE +2, componente `×`:
>     `R(θ)ᵀ·h×·R(θ) = −sin(2θ)·h₊ + cos(2θ)·h×` — o dubleto (h₊, h×) é a
>     representação de peso 2 do grupo de rotações transversais.

```lean
theorem rot_conj_polCross (θ : ℝ) :
    (rot θ)ᵀ * polCross * rot θ
      = -Real.sin (2 * θ) • polPlus + Real.cos (2 * θ) • polCross := …
```

**theorem** `TGLExt.rot_conj_one` (proof elided · prova elidida)

> [KERNEL] O MODO-TRAÇO NÃO GIRA: `R(θ)ᵀ·1·R(θ) = 1` — a identidade é
>     invariante (spin 0): o gráviton FUNDAMENTAL atravessa a rotação como
>     atravessa o fluxo modular (`sigma_one`) — sem deformar, custo zero.

```lean
theorem rot_conj_one (θ : ℝ) : (rot θ)ᵀ * 1 * rot θ = 1 := …
```

**def** `TGLExt.nullK`

> O vetor de onda NULO ao longo de z: `k = (1, 0, 0, 1)` (coordenadas
>     (t,x,y,z); as transversais são os índices 1 e 2).

```lean
def nullK : Fin 4 → ℝ := ![1, 0, 0, 1]
```

**def** `TGLExt.minkNorm4`

> A norma de Minkowski em 3+1 (assinatura (+,−,−,−)).

```lean
def minkNorm4 (k : Fin 4 → ℝ) : ℝ :=
  k 0 ^ 2 - k 1 ^ 2 - k 2 ^ 2 - k 3 ^ 2
```

**theorem** `TGLExt.minkNorm4_nullK` (proof elided · prova elidida)

> [KERNEL] PROPAGAÇÃO CAUSAL: o vetor de onda é NULO — `⟨k,k⟩ = 0`
>     (a face algébrica de `□h̄ = 0` para a onda plana).

```lean
theorem minkNorm4_nullK : minkNorm4 nullK = 0 := …
```

**def** `TGLExt.gaugeSym`

> A transformação de GAUGE linearizada da onda plana:
>     `δh_μν = k_μ·ξ_ν + ξ_μ·k_ν` (a parte algébrica de `∂_μξ_ν + ∂_νξ_μ`).

```lean
def gaugeSym (k ξ : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun μ ν => k μ * ξ ν + ξ μ * k ν
```

**theorem** `TGLExt.gaugeSym_symmetric` (proof elided · prova elidida)

> A variação de gauge é simétrica.

```lean
theorem gaugeSym_symmetric (k ξ : Fin 4 → ℝ) : (gaugeSym k ξ)ᵀ = gaugeSym k ξ := …
```

**theorem** `TGLExt.gauge_transverse_zero` (proof elided · prova elidida)

> [KERNEL] ★ O BLOCO TRANSVERSAL É INVARIANTE DE GAUGE: para o k nulo ao
>     longo de z (sem componentes transversais), `δh_ij = 0` nos índices
>     transversais `i, j ∈ {1, 2}` — NENHUMA transformação de gauge toca as
>     duas polarizações físicas: h₊ e h× são o conteúdo observável.

```lean
theorem gauge_transverse_zero (ξ : Fin 4 → ℝ) {i j : Fin 4}
    (hi : i = 1 ∨ i = 2) (hj : j = 1 ∨ j = 2) :
    gaugeSym nullK ξ i j = 0 := …
```

**def** `TGLExt.excite`

> A EXCITAÇÃO de primeira ordem em torno da identidade gerada por `A`:
>     `δ_A(x) = Ax − xA = [A, x]` (a variação de `Ad(e^{εA})` em `ε = 0`).

```lean
def excite (A x : Matrix n n ℂ) : Matrix n n ℂ := A * x - x * A
```

**theorem** `TGLExt.excite_one_zero` (proof elided · prova elidida)

> [KERNEL] ★ A IDENTIDADE NÃO SE EXCITA: `δ_A(1) = 0` para TODO gerador
>     `A` — o gráviton fundamental (= I) não custa: nenhuma excitação
>     modular o move (a face algébrica do custo zero / masslessness).

```lean
theorem excite_one_zero (A : Matrix n n ℂ) : excite A 1 = 0 := …
```

**theorem** `TGLExt.excite_leibniz` (proof elided · prova elidida)

> [KERNEL] A EXCITAÇÃO É DERIVAÇÃO (Leibniz):
>     `δ_A(xy) = δ_A(x)·y + x·δ_A(y)` — o mecanismo curvatura-por-comutador
>     (E11/v16: F ~ ½[M, h], razão medida 0,9970) é a regra de Leibniz da
>     excitação modular.

```lean
theorem excite_leibniz (A x y : Matrix n n ℂ) :
    excite A (x * y) = excite A x * y + x * excite A y := …
```

**theorem** `TGLExt.Smat_sub_one` (proof elided · prova elidida)

> [KERNEL] δI NO CANAL DA FRONTEIRA: o desvio da matriz-S da identidade
>     é GERADO por `G`: `S(θ) − 1 = (cosθ − 1)•1 + sinθ•G` — a excitação
>     observável do canal (G² = −1, v41). No runtime: sin²θ_M = β lê o
>     custo da excitação de fronteira.

```lean
theorem Smat_sub_one (θ : ℝ) :
    Smat θ - 1 = ((Real.cos θ - 1 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
      + ((Real.sin θ : ℝ) : ℂ) • Grot := …
```

### `TGLExt.GravitonReading` · before v212 · antes de v212 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GravitonReading.lean)

> # A LEITURA DO GRÁVITON: a segunda derivada do zero
>   [TGLExt — v113, o incremento 34 do programa SemifiniteAnalysis]
>
> Derivação do operador (18/07/2026): "a estrutura que lê a fonte é o
> gráviton e por isso ele vive na derivada do zero" — com a afinação da
> régua: na SEGUNDA derivada. Os teoremas já existiam (v108/v109/v110);
> esta pedra sela o par decisivo em UMA proposição:
>
> * ★★★ `first_derivative_does_not_decide` — NO MESMO PONTO s = 1:
>   (a) a conexão do ansatz temporal é NÃO-NULA (Γ = q′/q = 1 ≠ 0) e
>   sua curvatura é ZERO (gauge puro — conexão sem curvatura);
>   (b) a curvatura do ansatz espacial é NÃO-NULA (R = −4 ≠ 0).
>   A PRIMEIRA derivada não decide o físico; a SEGUNDA decide — o
>   gráviton vive onde o gauge não alcança;
> * ★ `reading_rides_the_zeros` — a estrutura-que-lê está montada nos
>   zeros de Bianchi: a contração nula é IDÊNTICA à fonte (re-selo do
>   v112 no vocabulário do gráviton).
>
> As âncoras do postulado antigo: g = √|L_φ| (primordial); o ângulo
> DUPLO do spin-2 (v75, face finita); β² como dupla reflexão [ONTO].
> O spin-2 CONTÍNUO segue parede nomeada (physics). β jamais literal.
> Sem sorry, sem axiom.

**theorem** `TGLExt.first_derivative_does_not_decide` (proof elided · prova elidida)

> [KERNEL] ★★★ A PRIMEIRA DERIVADA NÃO DECIDE; A SEGUNDA DECIDE —
>     no mesmo ponto s = 1: conexão temporal ≠ 0 com curvatura 0 (gauge)
>     E curvatura espacial ≠ 0 (físico). O gráviton vive na SEGUNDA
>     derivada do zero.

```lean
theorem first_derivative_does_not_decide :
    (Gamma001 1 ≠ 0
      ∧ - deriv timeGamma100 1 + timeGamma100 1 * Gamma001 1 = 0)
    ∧ Riemann1001 1 ≠ 0 := …
```

**theorem** `TGLExt.reading_rides_the_zeros` (proof elided · prova elidida)

> [KERNEL] ★ A LEITURA MONTADA NOS ZEROS: a contração nula É a fonte
>     (o v112 no vocabulário do gráviton — a estrutura-que-lê vive nos
>     zeros de Bianchi).

```lean
theorem reading_rides_the_zeros (q : ℝ → ℝ) (hqne : ∀ t, q t ≠ 0)
    (s : ℝ) : ansatzNullG q s = ansatzG22 q s := …
```

### `TGLExt.HajaLuz` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HajaLuz.lean)

> # HAJA LUZ: a inscrição geométrica da diferença elétrica
>   [TGLExt — v161, a equação do operador (11/08/2026)]
>
> O operador: "HAJA LUZ = inscrever a forma geométrica da eletricidade para
> que o zero absoluto nunca seja alcançado = ação contínua que impede a
> permanência estática de coincidir com seu potencial relativo." E a
> depuração: a luz não 'combate' o zero absoluto; ela é a operação
> geométrica pela qual a diferença continua inscrevível e a dinâmica não
> colapsa em coincidência absoluta.
>
> A pedra 111 tipa a equação com as pedras que ela toca — e revela que a
> sua segunda metade é O TEOREMA MAIS ANTIGO DO PROGRAMA (o v61 eterno,
> `full_static_witness_exists = False`), renomeado como a própria operação
> de HAJA LUZ:
>
> * ★★ `electric_difference_is_the_distinction_in_action` — ΔV ≠ 0 ⟺ há
>   ação: a diferença de potencial é EXATAMENTE o contraste espectral, e
>   contraste ⟺ algo ainda não comuta (a pedra 106 aplicada ao potencial);
> * ★★★ `static_cannot_coincide_with_its_potential` — O V61 RENOMEADO: com
>   β≠0 e potencial relativo g≠0, a testemunha estática plena é FALSA — a
>   permanência estática NÃO coincide com seu potencial relativo, por
>   teorema (a falsidade da testemunha estática É a inscrição da fronteira);
> * ★★ `the_zero_is_never_touched` — o zero absoluto jamais é alcançado em
>   tempo finito (a pedra 103, a face finita da terceira lei);
> * ★★★ `haja_luz_is_the_open_strip` — A FAIXA ABERTA: a Luz mora onde
>   0 < morte-por-travessia < 1 ⟺ sin θ ≠ 0 ∧ cos θ ≠ 0 — nem transmissão
>   total (nada inscrito) nem morte total (colapso no zero): a inscrição
>   exige as DUAS não-coincidências;
> * ★★ `the_action_inscribes_and_never_collapses` — na faixa aberta, TODA
>   travessia inscreve (morte > 0) e NENHUM laço finito colapsa o sinal
>   (transmitido > 0 sempre);
> * ★★★ `haja_luz_at_the_seal` — NO SELO: com θ_M = arcsin√b e 0<b<1, a
>   morte por travessia é exatamente b e está na faixa aberta — a Luz da
>   teoria mora na faixa, com o peso β;
> * ★★★ `haja_luz` — A SÍNTESE: diferença elétrica ⟺ ação ∧ a estática não
>   coincide com seu potencial ∧ o zero inatingível ∧ a faixa aberta no
>   selo — em UM teorema.
>
> Honestidades: "eletricidade" é nomeação [ONTO] — a teoria NÃO deriva α
> (SUDDEN_DEATH_BY_DESIGN protege isso); a pedra tipa a FORMA (a diferença
> de duas faces como contraste que age) e o peso medido α√e entra pelo
> Teorema S-∂; face finita [REAL]; nada afirma a TGL verdadeira; o gate
> NÃO se move. Sem sorry, sem axiom.

**theorem** `TGLExt.electric_difference_is_the_distinction_in_action` (proof elided · prova elidida)

> [KERNEL] ★★ A DIFERENÇA ELÉTRICA É A DISTINÇÃO EM AÇÃO: ΔV ≠ 0 ⟺
>     existe algo que ainda não comuta com o potencial — a diferença de
>     potencial é o contraste espectral, e contraste é ação (pedra 106
>     aplicada ao potencial).

```lean
theorem electric_difference_is_the_distinction_in_action {n : ℕ}
    (V : Fin n → ℝ) :
    (∃ i j, V i ≠ V j)
      ↔ (∃ A : Matrix (Fin n) (Fin n) ℝ,
          Matrix.diagonal V * A ≠ A * Matrix.diagonal V) := …
```

**theorem** `TGLExt.static_cannot_coincide_with_its_potential` (proof elided · prova elidida)

> [KERNEL] ★★★ A ESTÁTICA NÃO COINCIDE COM SEU POTENCIAL — O V61
>     RENOMEADO: com β ≠ 0 e potencial relativo g ≠ 0, a testemunha
>     estática plena é FALSA. A permanência estática jamais coincide com o
>     seu potencial relativo; a falsidade da testemunha estática É a
>     inscrição da fronteira.

```lean
theorem static_cannot_coincide_with_its_potential (β g : ℝ)
    (hβ : β ≠ 0) (hg : g ≠ 0) :
    ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x) := …
```

**theorem** `TGLExt.the_zero_is_never_touched` (proof elided · prova elidida)

> [KERNEL] ★★ O ZERO JAMAIS É TOCADO: em tempo finito, nenhum
>     componente não-nulo colapsa (a pedra 103 — a face finita da terceira
>     lei, reafirmada como operação de HAJA LUZ).

```lean
theorem the_zero_is_never_touched {n : ℕ} (β : ℝ) (d : Fin n → ℝ)
    (x : Fin n → ℝ) (i : Fin n) (hx : x i ≠ 0) (t : ℝ) :
    diagFlow β d t x i ≠ 0 := …
```

**theorem** `TGLExt.haja_luz_is_the_open_strip` (proof elided · prova elidida)

> [KERNEL] ★★★ A FAIXA ABERTA: 0 < morte < 1 ⟺ sin θ ≠ 0 ∧ cos θ ≠ 0 —
>     nem transmissão total (nada inscrito) nem morte total (colapso no
>     zero). A Luz mora na faixa aberta entre as duas coincidências.

```lean
theorem haja_luz_is_the_open_strip (θ : ℝ) :
    (0 < crossDeath θ ∧ crossDeath θ < 1)
      ↔ (Real.sin θ ≠ 0 ∧ Real.cos θ ≠ 0) := …
```

**theorem** `TGLExt.the_action_inscribes_and_never_collapses` (proof elided · prova elidida)

> [KERNEL] ★★ NA FAIXA, A AÇÃO INSCREVE E JAMAIS COLAPSA: toda
>     travessia inscreve (morte > 0) e nenhum laço finito zera o sinal
>     (transmitido > 0 em todo n).

```lean
theorem the_action_inscribes_and_never_collapses (θ : ℝ)
    (hs : Real.sin θ ≠ 0) (hc : Real.cos θ ≠ 0) (n : ℕ) :
    0 < crossDeath θ ∧ 0 < transmitted θ n := …
```

**theorem** `TGLExt.haja_luz_at_the_seal` (proof elided · prova elidida)

> [KERNEL] ★★★ NO SELO: com θ_M = arcsin√b e 0 < b < 1, a morte por
>     travessia é exatamente b e mora na faixa aberta — a Luz da teoria
>     tem peso b e nunca coincide com nenhuma das duas mortes.

```lean
theorem haja_luz_at_the_seal (b : ℝ) (hb0 : 0 < b) (hb1 : b < 1) :
    crossDeath (Real.arcsin (Real.sqrt b)) = b
    ∧ 0 < crossDeath (Real.arcsin (Real.sqrt b))
    ∧ crossDeath (Real.arcsin (Real.sqrt b)) < 1 := …
```

**theorem** `TGLExt.haja_luz` (proof elided · prova elidida)

> [KERNEL] ★★★ HAJA LUZ, A SÍNTESE: a diferença elétrica é a distinção
>     em ação; a permanência estática não coincide com seu potencial
>     relativo (o v61 eterno); o zero absoluto jamais é tocado; e a Luz
>     mora na faixa aberta, com o peso do selo — em UM teorema.

```lean
theorem haja_luz {n : ℕ} (β g : ℝ) (hβ : β ≠ 0) (hg : g ≠ 0)
    (b : ℝ) (hb0 : 0 < b) (hb1 : b < 1) :
    (∀ V : Fin n → ℝ, (∃ i j, V i ≠ V j)
        ↔ (∃ A : Matrix (Fin n) (Fin n) ℝ,
            Matrix.diagonal V * A ≠ A * Matrix.diagonal V))
    ∧ ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x)
    ∧ (∀ (d : Fin n → ℝ) (x : Fin n → ℝ) (i : Fin n),
        x i ≠ 0 → ∀ t : ℝ, diagFlow β d t x i ≠ 0)
    ∧ (crossDeath (Real.arcsin (Real.sqrt b)) = b
        ∧ 0 < crossDeath (Real.arcsin (Real.sqrt b))
        ∧ crossDeath (Real.arcsin (Real.sqrt b)) < 1) := …
```

### `TGLExt.HilbertHome` · before v212 · antes de v212 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HilbertHome.lean)

> # A morada é o pacote de Hilbert: as quatro propriedades DERIVADAS
>   [TGLExt — v56, a Resposta 6 do especialista auditada e kernelizada]
>
> A Resposta 6 (`RESPOSTA_Q6_MORADA_PACOTE_HILBERT.md`) reorganiza o
> levantamento: a MORADA é o pacote de fibras de Hilbert L²(C_𝒪, τ_𝒪); o NOME
> é a seção Ω; o VERBO é o transporte da conexão; o HABITANTE é o subpacote
> ker 𝒟 (não um ponto espectral); o CANTO é a projeção ortogonal derivada
> P_F(𝒪) = proj_{ker 𝒟_𝒪}; e as quatro condições do teorema do canto SEGUEM
> dos entrelaçamentos de 𝒟. A interface-alvo que o especialista enviou
> (`HilbertHomeGlobalLift.lean`, NÃO selada por ele) postulava as quatro
> propriedades como CAMPOS — trivialmente habitável (lição v22/v23) e com a
> isotonia = `True` placeholder. Esta pedra INVERTE o desenho: só os
> ENTRELAÇAMENTOS são hipóteses; as propriedades são TEOREMAS — e valem em
> dimensão INFINITA (a primeira pedra do programa fora da sombra finita):
>
> * ★ `ker_map_of_intertwine` — o entrelaçamento `D₂∘U = V∘D₁` (U equivalência
>   isométrica, V isometria) transporta o NÚCLEO: `U(ker D₁) = ker D₂`;
> * ★ `starProjection_ker_covariant` — COVARIÂNCIA EXTERNA derivada:
>   `P_{ker D₂} = U ∘ P_{ker D₁} ∘ U⁻¹` (pointwise; via
>   `Submodule.starProjection_map_apply` da mathlib);
> * ★ `starProjection_ker_internal_fix` — INVARIÂNCIA INTERNA derivada:
>   `D∘U = V∘D ⟹ P∘U = U∘P` (o transporte interno fixa o canto);
> * ★ `starProjection_ker_isotone` — ISOTONIA derivada: a inclusão isométrica
>   entrelaçada leva núcleo em núcleo e o canto maior FIXA a imagem do menor
>   (`P₂(ιx) = ιx` — a forma pontual de `ι P₁ ι* ⪯ P₂`);
> * `lagrangian_zero_iff_mem_ker` — a PALAVRA no pacote: `‖Dx‖ = 0 ⟺ x ∈ ker D`
>   (EL seleciona o subpacote, agora em Hilbert genérico);
> * `HilbertHomeData` — a morada TIPADA: fibras + locks + transportes com
>   entrelaçamentos como únicos campos-lei; `PF` é DEF (derivada), com os
>   três teoremas `PF_*` como leitura; `BreuerTraceData` — a camada analítica
>   0 < τ(P_F) < ∞ como DADOS declarados [KNOWN-EXTERNO: Breuer 1968/69,
>   fora da mathlib — jamais fingida como prova];
> * ★ `solder_recovers_curvature` — a SOLDA: ρ* injetiva ⟹ F determina R
>   único (a recuperação `R = ρ*⁻¹(F_∇)` é bem-posta).
>
> HONESTIDADE. O que esta pedra NÃO faz: construir o pacote a partir da rede
> III₁ — o próprio especialista o declara ("o conteúdo não trivial é construir
> o pacote"). O teorema aberto é agora ÚNICO e nomeado:
> `TGL_SOLDERED_BREUER_HILBERT_PACKAGE` — a existência canônica de
> (𝒟_𝒪, transportes, τ, solda) derivada de ω(I)=1. Gravidade quântica
> comprovada incondicionalmente: AINDA NÃO. β JAMAIS entra. Sem sorry, sem
> axiom. Negativo honesto é resultado.

**theorem** `TGLExt.ker_map_of_intertwine` (proof elided · prova elidida)

> [KERNEL] ★ O ENTRELAÇAMENTO TRANSPORTA O NÚCLEO: se `D₂∘U = V∘D₁` com
>     `U` equivalência isométrica e `V` isometria (injetiva), então
>     `U(ker D₁) = ker D₂` — o subpacote físico é levado exatamente no
>     subpacote físico.

```lean
theorem ker_map_of_intertwine (U : H₁ ≃ₗᵢ[ℂ] H₂) (D₁ : H₁ →L[ℂ] W₁)
    (D₂ : H₂ →L[ℂ] W₂) (V : W₁ →ₗᵢ[ℂ] W₂)
    (h : ∀ x, D₂ (U x) = V (D₁ x)) :
    D₁.ker.map (U.toLinearEquiv : H₁ →ₗ[ℂ] H₂) = D₂.ker := …
```

**theorem** `TGLExt.starProjection_ker_covariant` (proof elided · prova elidida)

> [KERNEL] ★ COVARIÂNCIA EXTERNA DERIVADA: o canto do pacote é
>     `P_{ker D₂} = U ∘ P_{ker D₁} ∘ U⁻¹` — a condição (3) do teorema do canto
>     deixa de ser hipótese: SEGUE do entrelaçamento.

```lean
theorem starProjection_ker_covariant (U : H₁ ≃ₗᵢ[ℂ] H₂) (D₁ : H₁ →L[ℂ] W₁)
    (D₂ : H₂ →L[ℂ] W₂) (V : W₁ →ₗᵢ[ℂ] W₂)
    (h : ∀ x, D₂ (U x) = V (D₁ x)) (y : H₂) :
    D₂.ker.starProjection y
      = U (D₁.ker.starProjection (U.symm y)) := …
```

**theorem** `TGLExt.starProjection_ker_internal_fix` (proof elided · prova elidida)

> [KERNEL] ★ INVARIÂNCIA INTERNA DERIVADA: `D∘U = V∘D ⟹ P∘U = U∘P` — o
>     transporte interno fixa o canto do pacote (condição (2), agora teorema).

```lean
theorem starProjection_ker_internal_fix (U : H₁ ≃ₗᵢ[ℂ] H₁)
    (D : H₁ →L[ℂ] W₁) (V : W₁ →ₗᵢ[ℂ] W₁)
    (h : ∀ x, D (U x) = V (D x)) (x : H₁) :
    D.ker.starProjection (U x) = U (D.ker.starProjection x) := …
```

**theorem** `TGLExt.starProjection_ker_isotone` (proof elided · prova elidida)

> [KERNEL] ★ ISOTONIA DERIVADA: a inclusão isométrica entrelaçada leva
>     núcleo em núcleo, e o canto da região maior FIXA a imagem do menor —
>     `P₂(ι x) = ι x` para `x ∈ ker D₁` (a forma pontual de `ι P₁ ι* ⪯ P₂`;
>     condição (4), agora teorema — o `True` placeholder da interface do
>     especialista substituído pelo enunciado genuíno).

```lean
theorem starProjection_ker_isotone (ι : H₁ →ₗᵢ[ℂ] H₂) (D₁ : H₁ →L[ℂ] W₁)
    (D₂ : H₂ →L[ℂ] W₂) (V : W₁ →ₗᵢ[ℂ] W₂)
    (h : ∀ x, D₂ (ι x) = V (D₁ x)) {x : H₁} (hx : x ∈ D₁.ker) :
    D₂.ker.starProjection (ι x) = ι x := …
```

**theorem** `TGLExt.lagrangian_zero_iff_mem_ker` (proof elided · prova elidida)

> [KERNEL] A PALAVRA NO PACOTE: a ação de um lock anula sse o vetor está
>     no subpacote físico — Euler–Lagrange seleciona `ker D` em Hilbert
>     genérico (a versão de pacote do `action_locks_zero_iff` do v54).

```lean
theorem lagrangian_zero_iff_mem_ker (D : H₁ →L[ℂ] W₁) (x : H₁) :
    ‖D x‖ = 0 ↔ x ∈ D.ker := …
```

**structure** `TGLExt.HilbertHomeData`

> A MORADA (dados): fibras de Hilbert + locks 𝒟_𝒪 + transportes interno/
>     externo/inclusão, com os ENTRELAÇAMENTOS como únicas leis. O canto NÃO é
>     campo: é derivado (`HilbertHomeData.PF`). Rigidez: não há propriedade do
>     canto a postular — quem habita este tipo só fornece dados e
>     entrelaçamentos; as quatro condições saem por teorema.

```lean
structure HilbertHomeData where
  /-- o operador dos Three Locks de cada região (𝒟_𝒪). -/
  locks : ∀ O, H O →L[ℂ] W O
  /-- o transporte modular interno (λ_𝒪(s)) e sua face no alvo. -/
  internal : ∀ O, ℝ → (H O ≃ₗᵢ[ℂ] H O)
  internalW : ∀ O, ℝ → (W O →ₗᵢ[ℂ] W O)
  /-- entrelaçamento interno: `𝒟 λ(s) = λ(s) 𝒟`. -/
  internal_intertwines : ∀ O s x,
    locks O ((internal O s) x) = internalW O s (locks O x)
  /-- o grupo externo e sua ação nas regiões. -/
  G : Type
  act : G → Region → Region
  external : ∀ g O, H O ≃ₗᵢ[ℂ] H (act g O)
  externalW : ∀ g O, W O →ₗᵢ[ℂ] W (act g O)
  /-- entrelaçamento externo: `𝒟_{g𝒪} U_g = U_g 𝒟_𝒪`. -/
  external_intertwines : ∀ g O x,
    locks (act g O) ((external g O) x) = externalW g O (locks O x)
  /-- inclusões isométricas das fibras (isotonia da rede). -/
  incl : ∀ {O₁ O₂}, leR O₁ O₂ → (H O₁ →ₗᵢ[ℂ] H O₂)
  inclW : ∀ {O₁ O₂}, leR O₁ O₂ → (W O₁ →ₗᵢ[ℂ] W O₂)
  /-- entrelaçamento da inclusão: `𝒟_{𝒪₂} ι = ι 𝒟_{𝒪₁}`. -/
  incl_intertwines : ∀ {O₁ O₂} (hle : leR O₁ O₂) (x : H O₁),
    locks O₂ ((incl hle) x) = inclW hle (locks O₁ x)
```

**def** `TGLExt.HilbertHomeData.PF`

> ★ O CANTO DERIVADO: `P_F(𝒪) = proj_{ker 𝒟_𝒪}` — definição, não campo.

```lean
def HilbertHomeData.PF (P : HilbertHomeData Region leR H W) (O : Region) :
    H O →L[ℂ] H O :=
  (P.locks O).ker.starProjection
```

**theorem** `TGLExt.HilbertHomeData.PF_internal_fix` (proof elided · prova elidida)

> [KERNEL] ★ (2) do teorema do canto, DERIVADA no pacote.

```lean
theorem HilbertHomeData.PF_internal_fix (P : HilbertHomeData Region leR H W)
    (O : Region) (s : ℝ) (x : H O) :
    P.PF O ((P.internal O s) x) = (P.internal O s) (P.PF O x) := …
```

**theorem** `TGLExt.HilbertHomeData.PF_external_covariant` (proof elided · prova elidida)

> [KERNEL] ★ (3) do teorema do canto, DERIVADA no pacote.

```lean
theorem HilbertHomeData.PF_external_covariant
    (P : HilbertHomeData Region leR H W) (g : P.G) (O : Region)
    (y : H (P.act g O)) :
    P.PF (P.act g O) y
      = (P.external g O) (P.PF O ((P.external g O).symm y)) := …
```

**theorem** `TGLExt.HilbertHomeData.PF_isotone` (proof elided · prova elidida)

> [KERNEL] ★ (4) do teorema do canto, DERIVADA no pacote.

```lean
theorem HilbertHomeData.PF_isotone (P : HilbertHomeData Region leR H W)
    {O₁ O₂ : Region} (hle : leR O₁ O₂) {x : H O₁}
    (hx : x ∈ (P.locks O₁).ker) :
    P.PF O₂ ((P.incl hle) x) = (P.incl hle) x := …
```

**structure** `TGLExt.BreuerTraceData`

> A CAMADA DE BREUER [KNOWN-EXTERNO, declarada como DADOS — jamais fingida
>     como prova]: o traço semifinito do core com `0 < τ(P_F) < ∞`, garantido
>     pela teoria de Breuer–Fredholm (Breuer 1968/69) quando cada lock é
>     Breuer–Fredholm com núcleo não-nulo — a condição (1). A construção
>     canônica desta camada a partir da rede III₁ é O teorema aberto
>     (`TGL_SOLDERED_BREUER_HILBERT_PACKAGE`).

```lean
structure BreuerTraceData (P : HilbertHomeData Region leR H W) where
  tau : ∀ O, (H O →L[ℂ] H O) → ℝ≥0∞
  tau_PF_pos : ∀ O, 0 < tau O (P.PF O)
  tau_PF_finite : ∀ O, tau O (P.PF O) < ⊤
```

**theorem** `TGLExt.solder_recovers_curvature` (proof elided · prova elidida)

> [KERNEL] ★ A SOLDA RECUPERA A CURVATURA: se a representação `ρ*` é
>     INJETIVA (fidelidade), então cada curvatura de gauge `F` na imagem
>     determina UM ÚNICO tensor `R` com `ρ*(R) = F` — a passagem
>     `R_{μνρσ} = ρ*⁻¹(F_∇)` é bem-posta. Sem a fidelidade, os negativos
>     corretos são `holonomy_not_geometric` / `modular_metric_not_unique`.

```lean
theorem solder_recovers_curvature {A B : Type} [AddCommGroup A]
    [AddCommGroup B] [Module ℂ A] [Module ℂ B] (ρ : A →ₗ[ℂ] B)
    (hρ : Function.Injective ρ) {F : B} (hF : F ∈ LinearMap.range ρ) :
    ∃! R : A, ρ R = F := …
```


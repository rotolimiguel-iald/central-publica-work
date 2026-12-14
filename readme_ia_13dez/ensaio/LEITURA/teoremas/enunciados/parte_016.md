<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 16 of 138 · parte 16 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_015.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_017.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TowerDefinite` · before v212 · antes de v212 · 77 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerDefinite.lean)

> # A PEDRA 83 — TowerDefinite: o colimite da torre é pré-Hilbert DEFINIDO
>   [TGLExt — v131, Bloco A do PLANO_ULTIMA_FLAG, pedra 1 de 5]
>
> O plano registrado (PLANO_ULTIMA_FLAG_O_FATOR_COMO_OBJETO.md) pede: o produto
> interno DEFINIDO no colimite da torre. Esta pedra o entrega, com um refinamento
> que o barateia por teorema: os pesos da torre são ESTRITAMENTE positivos
> (`towerW_pos`), logo a densidade é definida-positiva e o radical GNS é ZERO —
> o quociente da pedra 78 é trivial AQUI, e o colimite JÁ é o pré-Hilbert:
>
> * `SiteProfile` — o perfil de sítios (peso μ_n ∈ (0,1) em cada sítio): a
>   GENERALIZAÇÃO que dá o mesmo objeto para o perfil constante (III_λ) e o
>   alternado (III₁, a marca log-densa da pedra 72);
> * `towerW`/`tState`/`tInner` — pesos, estado e produto GNS por andar, em
>   FORMA DE SOMA explícita (sem traço-matriz: a positividade fica elementar);
> * ★★ `tState_towerStep` — a coerência de Araki–Woods no perfil geral;
> * ★★ `tPush` — o empurrão N ≤ M via `Nat.leRecOn`: aditivo, multiplicativo,
>   estrelado, INJETIVO, isométrico para o estado e o produto;
> * ★★★ `TowerPre P` — O COLIMITE como quociente do Σ-tipo pela relação de
>   empurrão comum; `tof`, `tof_towerStep`, `exists_tof`; instâncias
>   `AddCommGroup` + `Module ℂ` construídas à mão (andar comum);
> * ★★★ `towerPreCore : PreInnerProductSpace.Core ℂ (TowerPre P)` — o produto
>   interno DESCE ao colimite (hermitiano, positivo, sesquilinear) ⟹
>   instâncias `SeminormedAddCommGroup` + `InnerProductSpace ℂ` (o molde GNS
>   da mathlib, `InnerProductSpace.ofCore`);
> * ★★★ `towerPre_definite` — A FORMA É DEFINIDA: ⟪x,x⟫ = 0 ⟹ x = 0 — o
>   radical é zero no colimite INTEIRO (pesos positivos); a pedra 83 do plano;
> * `towerOmega` — Ω = [1] com ⟪Ω,Ω⟫ = 1.
>
> O QUE RESTA (as pedras 84–87): o completamento H_φ, a ação π estendida, o
> objeto M_TGL = (π(torre))'' e a assinatura no limite. β jamais literal.
> Sem sorry, sem axiom.

**structure** `TGLExt.SiteProfile`

> o perfil de sítios: o peso do estado base em cada sítio, em (0,1).

```lean
structure SiteProfile where
  w : ℕ → ℝ
  pos : ∀ n, 0 < w n
  lt_one : ∀ n, w n < 1
```

**def** `TGLExt.siteW`

> os dois pesos de um sítio: (t, 1−t).

```lean
def siteW (t : ℝ) : Fin 2 → ℝ := fun i => if i = 0 then t else 1 - t
```

**theorem** `TGLExt.siteW_pos` (proof elided · prova elidida)

```lean
theorem siteW_pos {t : ℝ} (h0 : 0 < t) (h1 : t < 1) (i : Fin 2) :
    0 < siteW t i := …
```

**theorem** `TGLExt.siteW_sum` (proof elided · prova elidida)

```lean
theorem siteW_sum (t : ℝ) : ∑ i, siteW t i = 1 := …
```

**def** `TGLExt.towerW`

> os pesos da torre no perfil P (produto dos pesos de sítio).

```lean
def towerW (P : SiteProfile) : (N : ℕ) → chainIdx N → ℝ
  | 0 => fun i => siteW (P.w 0) i
  | N + 1 => fun p => towerW P N p.1 * siteW (P.w (N + 1)) p.2
```

**theorem** `TGLExt.towerW_pos`

```lean
theorem towerW_pos (P : SiteProfile) : ∀ (N : ℕ) (i : chainIdx N), 0 < towerW P N i
  | 0, i => siteW_pos (P.pos 0) (P.lt_one 0) i
  | N + 1, p =>
      mul_pos (towerW_pos P N p.1) (siteW_pos (P.pos (N + 1)) (P.lt_one (N + 1)) p.2)
```

**theorem** `TGLExt.towerW_sum` (proof elided · prova elidida)

```lean
theorem towerW_sum (P : SiteProfile) : ∀ N : ℕ, ∑ i, towerW P N i = 1
  | 0 => siteW_sum (P.w 0)
  | N + 1 => by
      have key : (∑ p : chainIdx N × Fin 2,
          towerW P N p.1 * siteW (P.w (N + 1)) p.2) = 1 := …
```

**def** `TGLExt.tState`

> o estado da torre no andar N (forma de soma explícita).

```lean
def tState (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : ℂ :=
  ∑ k, ((towerW P N k : ℝ) : ℂ) * a k k
```

**def** `TGLExt.tInner`

> o produto GNS do andar: ⟨a,b⟩ = φ(a†b).

```lean
def tInner (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) : ℂ :=
  tState P N (aᴴ * b)
```

**theorem** `TGLExt.tState_add` (proof elided · prova elidida)

```lean
theorem tState_add (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tState P N (a + b) = tState P N a + tState P N b := …
```

**theorem** `TGLExt.tState_smul` (proof elided · prova elidida)

```lean
theorem tState_smul (P : SiteProfile) (N : ℕ) (c : ℂ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tState P N (c • a) = c * tState P N a := …
```

**theorem** `TGLExt.tState_one` (proof elided · prova elidida)

```lean
theorem tState_one (P : SiteProfile) (N : ℕ) :
    tState P N (1 : Matrix (chainIdx N) (chainIdx N) ℂ) = 1 := …
```

**theorem** `TGLExt.tInner_apply` (proof elided · prova elidida)

> a fórmula de coordenadas do produto GNS.

```lean
theorem tInner_apply (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N a b
      = ∑ k, ((towerW P N k : ℝ) : ℂ) * ∑ j, conj (a j k) * b j k := …
```

**theorem** `TGLExt.tInner_conj_symm` (proof elided · prova elidida)

```lean
theorem tInner_conj_symm (P : SiteProfile) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    conj (tInner P N b a) = tInner P N a b := …
```

**theorem** `TGLExt.tInner_add_left` (proof elided · prova elidida)

```lean
theorem tInner_add_left (P : SiteProfile) (N : ℕ)
    (a b c : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (a + b) c = tInner P N a c + tInner P N b c := …
```

**theorem** `TGLExt.tInner_add_right` (proof elided · prova elidida)

```lean
theorem tInner_add_right (P : SiteProfile) (N : ℕ)
    (a b c : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N a (b + c) = tInner P N a b + tInner P N a c := …
```

**theorem** `TGLExt.tInner_smul_left` (proof elided · prova elidida)

```lean
theorem tInner_smul_left (P : SiteProfile) (N : ℕ) (c : ℂ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N (c • a) b = conj c * tInner P N a b := …
```

**theorem** `TGLExt.tInner_smul_right` (proof elided · prova elidida)

```lean
theorem tInner_smul_right (P : SiteProfile) (N : ℕ) (c : ℂ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N a (c • b) = c * tInner P N a b := …
```

**theorem** `TGLExt.tInner_self_eq` (proof elided · prova elidida)

> a norma GNS ao quadrado, em coordenadas: soma pesada de |·|².

```lean
theorem tInner_self_eq (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P N a a
      = ((∑ k, towerW P N k * ∑ j, Complex.normSq (a j k) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.tInner_self_nonneg` (proof elided · prova elidida)

```lean
theorem tInner_self_nonneg (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    0 ≤ (tInner P N a a).re := …
```

**theorem** `TGLExt.tInner_self_definite` (proof elided · prova elidida)

> ★ A DEFINITUDE POR ANDAR: pesos positivos ⟹ radical zero.

```lean
theorem tInner_self_definite (P : SiteProfile) (N : ℕ)
    {a : Matrix (chainIdx N) (chainIdx N) ℂ}
    (h : tInner P N a a = 0) : a = 0 := …
```

**theorem** `TGLExt.tState_towerStep` (proof elided · prova elidida)

> ★★ A COERÊNCIA DE ARAKI–WOODS no perfil geral: φ_{N+1}(a⊗1) = φ_N(a).

```lean
theorem tState_towerStep (P : SiteProfile) {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tState P (N + 1) (towerStep a) = tState P N a := …
```

**theorem** `TGLExt.towerStep_add` (proof elided · prova elidida)

```lean
theorem towerStep_add {N : ℕ} (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerStep (a + b) = towerStep a + towerStep b := …
```

**theorem** `TGLExt.towerStep_smul` (proof elided · prova elidida)

```lean
theorem towerStep_smul {N : ℕ} (c : ℂ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerStep (c • a) = c • towerStep a := …
```

**theorem** `TGLExt.towerStep_zero` (proof elided · prova elidida)

```lean
theorem towerStep_zero (N : ℕ) :
    towerStep (0 : Matrix (chainIdx N) (chainIdx N) ℂ) = 0 := …
```

**def** `TGLExt.tNext`

> o degrau nomeado (constante de primeira ordem para a unificação).

```lean
def tNext {k : ℕ} (x : Matrix (chainIdx k) (chainIdx k) ℂ) :
    Matrix (chainIdx (k + 1)) (chainIdx (k + 1)) ℂ := towerStep x
```

**def** `TGLExt.tPush`

> o empurrão da torre: N ≤ M degraus de towerStep.

```lean
def tPush {N M : ℕ} (h : N ≤ M)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix (chainIdx M) (chainIdx M) ℂ :=
  Nat.leRecOn (C := fun m => Matrix (chainIdx m) (chainIdx m) ℂ) h
    (fun {k} => tNext (k := k)) a
```

**theorem** `TGLExt.tPush_self` (proof elided · prova elidida)

```lean
theorem tPush_self {N : ℕ} (h : N ≤ N) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tPush h a = a := …
```

**theorem** `TGLExt.tPush_succ` (proof elided · prova elidida)

```lean
theorem tPush_succ {N M : ℕ} (h1 : N ≤ M) (h2 : N ≤ M + 1)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tPush h2 a = towerStep (tPush h1 a) := …
```

**theorem** `TGLExt.tPush_trans` (proof elided · prova elidida)

```lean
theorem tPush_trans {N M K : ℕ} (h1 : N ≤ M) (h2 : M ≤ K)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tPush h2 (tPush h1 a) = tPush (h1.trans h2) a := …
```

**theorem** `TGLExt.tPush_add` (proof elided · prova elidida)

```lean
theorem tPush_add {N M : ℕ} (h : N ≤ M)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tPush h (a + b) = tPush h a + tPush h b := …
```

**theorem** `TGLExt.tPush_smul` (proof elided · prova elidida)

```lean
theorem tPush_smul {N M : ℕ} (h : N ≤ M) (c : ℂ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tPush h (c • a) = c • tPush h a := …
```

**theorem** `TGLExt.tPush_zero` (proof elided · prova elidida)

```lean
theorem tPush_zero {N M : ℕ} (h : N ≤ M) :
    tPush h (0 : Matrix (chainIdx N) (chainIdx N) ℂ) = 0 := …
```

**theorem** `TGLExt.tPush_neg` (proof elided · prova elidida)

```lean
theorem tPush_neg {N M : ℕ} (h : N ≤ M)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tPush h (-a) = - tPush h a := …
```

**theorem** `TGLExt.tPush_mul` (proof elided · prova elidida)

```lean
theorem tPush_mul {N M : ℕ} (h : N ≤ M)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tPush h (a * b) = tPush h a * tPush h b := …
```

**theorem** `TGLExt.tPush_star` (proof elided · prova elidida)

```lean
theorem tPush_star {N M : ℕ} (h : N ≤ M)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tPush h aᴴ = (tPush h a)ᴴ := …
```

**theorem** `TGLExt.tPush_one` (proof elided · prova elidida)

```lean
theorem tPush_one {N M : ℕ} (h : N ≤ M) :
    tPush h (1 : Matrix (chainIdx N) (chainIdx N) ℂ) = 1 := …
```

**theorem** `TGLExt.tPush_injective` (proof elided · prova elidida)

```lean
theorem tPush_injective {N M : ℕ} (h : N ≤ M) :
    Function.Injective (tPush (N := N) (M := M) h) := …
```

**theorem** `TGLExt.tState_tPush` (proof elided · prova elidida)

```lean
theorem tState_tPush (P : SiteProfile) {N M : ℕ} (h : N ≤ M)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tState P M (tPush h a) = tState P N a := …
```

**theorem** `TGLExt.tInner_tPush` (proof elided · prova elidida)

> ★★ A ISOMETRIA DO EMPURRÃO: o produto GNS é invariante ao subir.

```lean
theorem tInner_tPush (P : SiteProfile) {N M : ℕ} (h : N ≤ M)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tInner P M (tPush h a) (tPush h b) = tInner P N a b := …
```

**def** `TGLExt.TowerPt`

> um ponto da torre: um andar e uma matriz nele.

```lean
def TowerPt : Type := Σ N : ℕ, Matrix (chainIdx N) (chainIdx N) ℂ
```

**def** `TGLExt.towerEqv`

> a relação do colimite: empurrados a um andar comum, coincidem.

```lean
def towerEqv (x y : TowerPt) : Prop :=
  ∃ (K : ℕ) (hx : x.1 ≤ K) (hy : y.1 ≤ K), tPush hx x.2 = tPush hy y.2
```

**theorem** `TGLExt.towerEqv_refl` (proof elided · prova elidida)

```lean
theorem towerEqv_refl (x : TowerPt) : towerEqv x x := …
```

**theorem** `TGLExt.towerEqv_symm` (proof elided · prova elidida)

```lean
theorem towerEqv_symm {x y : TowerPt} (h : towerEqv x y) : towerEqv y x := …
```

**theorem** `TGLExt.towerEqv_iff` (proof elided · prova elidida)

> a caracterização em QUALQUER andar comum (usa a injetividade).

```lean
theorem towerEqv_iff {x y : TowerPt} {K : ℕ} (hx : x.1 ≤ K) (hy : y.1 ≤ K) :
    towerEqv x y ↔ tPush hx x.2 = tPush hy y.2 := …
```

**theorem** `TGLExt.towerEqv_trans` (proof elided · prova elidida)

```lean
theorem towerEqv_trans {x y z : TowerPt} (h1 : towerEqv x y)
    (h2 : towerEqv y z) : towerEqv x z := …
```

**instance** `TGLExt.towerSetoid`

```lean
instance towerSetoid : Setoid TowerPt :=
  ⟨towerEqv, towerEqv_refl, towerEqv_symm, towerEqv_trans⟩
```

**def** `TGLExt.TowerPre`

> ★★★ O COLIMITE DA TORRE (fantasma no perfil: o produto interno depende
>     de P; o espaço subjacente é o mesmo).

```lean
@[nolint unusedArguments]
```

**def** `TGLExt.tof`

> a inclusão do andar N no colimite.

```lean
def tof (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : TowerPre P :=
  Quotient.mk towerSetoid ⟨N, a⟩
```

**theorem** `TGLExt.tof_towerStep` (proof elided · prova elidida)

```lean
theorem tof_towerStep (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tof P (N + 1) (towerStep a) = tof P N a := …
```

**theorem** `TGLExt.tof_tPush` (proof elided · prova elidida)

```lean
theorem tof_tPush {N M : ℕ} (h : N ≤ M)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tof P M (tPush h a) = tof P N a := …
```

**theorem** `TGLExt.exists_tof` (proof elided · prova elidida)

```lean
theorem exists_tof (x : TowerPre P) :
    ∃ (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ), tof P N a = x := …
```

**theorem** `TGLExt.tof_eq_iff` (proof elided · prova elidida)

```lean
theorem tof_eq_iff {N M : ℕ} {K : ℕ} (hN : N ≤ K) (hM : M ≤ K)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (b : Matrix (chainIdx M) (chainIdx M) ℂ) :
    tof P N a = tof P M b ↔ tPush hN a = tPush hM b := …
```

**instance** `(instance)`

```lean
instance : Add (TowerPre P) := …
```

**instance** `(instance)`

```lean
instance : Neg (TowerPre P) :=
  ⟨Quotient.map (fun x => ⟨x.1, -x.2⟩)
    (by
      rintro x x' hx
      obtain ⟨K, h1, h2, e⟩ := hx
      exact ⟨K, h1, h2, by rw [tPush_neg, tPush_neg, e]⟩)⟩
```

**instance** `(instance)`

```lean
instance : Zero (TowerPre P) := ⟨tof P 0 0⟩
```

**instance** `(instance)`

```lean
instance : SMul ℂ (TowerPre P) :=
  ⟨fun c => Quotient.map (fun x => ⟨x.1, c • x.2⟩)
    (by
      rintro x x' hx
      obtain ⟨K, h1, h2, e⟩ := hx
      exact ⟨K, h1, h2, by rw [tPush_smul, tPush_smul, e]⟩)⟩
```

**theorem** `TGLExt.tof_add_hetero` (proof elided · prova elidida)

```lean
theorem tof_add_hetero (N M : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (b : Matrix (chainIdx M) (chainIdx M) ℂ) :
    tof P N a + tof P M b
      = tof P (N ⊔ M) (tPush le_sup_left a + tPush le_sup_right b) := …
```

**theorem** `TGLExt.tof_neg` (proof elided · prova elidida)

```lean
theorem tof_neg (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    - tof P N a = tof P N (-a) := …
```

**theorem** `TGLExt.tof_smul` (proof elided · prova elidida)

```lean
theorem tof_smul (c : ℂ) (N : ℕ) (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    c • tof P N a = tof P N (c • a) := …
```

**theorem** `TGLExt.tof_zero` (proof elided · prova elidida)

```lean
theorem tof_zero (N : ℕ) : tof P N 0 = (0 : TowerPre P) := …
```

**theorem** `TGLExt.tof_add_at` (proof elided · prova elidida)

> a soma em QUALQUER andar comum.

```lean
theorem tof_add_at {N M K : ℕ} (hN : N ≤ K) (hM : M ≤ K)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (b : Matrix (chainIdx M) (chainIdx M) ℂ) :
    tof P N a + tof P M b = tof P K (tPush hN a + tPush hM b) := …
```

**theorem** `TGLExt.tof_add_same` (proof elided · prova elidida)

```lean
theorem tof_add_same (N : ℕ) (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    tof P N a + tof P N b = tof P N (a + b) := …
```

**instance** `(instance)`

```lean
instance : AddCommGroup (TowerPre P) where …
```

**instance** `(instance)`

```lean
instance : Module ℂ (TowerPre P) where …
```

**def** `TGLExt.innerPre`

> o produto interno do colimite (andar comum mínimo).

```lean
def innerPre (P : SiteProfile) : TowerPre P → TowerPre P → ℂ := …
```

**theorem** `TGLExt.innerPre_tof_at` (proof elided · prova elidida)

> o produto interno em QUALQUER andar comum.

```lean
theorem innerPre_tof_at {N M K : ℕ} (hN : N ≤ K) (hM : M ≤ K)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (b : Matrix (chainIdx M) (chainIdx M) ℂ) :
    innerPre P (tof P N a) (tof P M b)
      = tInner P K (tPush hN a) (tPush hM b) := …
```

**theorem** `TGLExt.innerPre_tof_same` (proof elided · prova elidida)

```lean
theorem innerPre_tof_same (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    innerPre P (tof P N a) (tof P N b) = tInner P N a b := …
```

**instance** `(instance)`

```lean
instance : Inner ℂ (TowerPre P) := ⟨innerPre P⟩
```

**theorem** `TGLExt.towerPre_inner_def` (proof elided · prova elidida)

```lean
theorem towerPre_inner_def (x y : TowerPre P) :
    (inner ℂ x y : ℂ) = innerPre P x y := …
```

**def** `TGLExt.towerPreCore`

> ★★★ O CORE PRÉ-HILBERT DO COLIMITE (o molde GNS da mathlib).

```lean
@[reducible] def towerPreCore (P : SiteProfile) :
    PreInnerProductSpace.Core ℂ (TowerPre P) where …
```

**instance** `(instance)`

```lean
noncomputable instance : SeminormedAddCommGroup (TowerPre P) :=
  InnerProductSpace.Core.toSeminormedAddCommGroup (c := towerPreCore P)
```

**instance** `(instance)`

```lean
noncomputable instance : InnerProductSpace ℂ (TowerPre P) :=
  InnerProductSpace.ofCore (towerPreCore P)
```

**theorem** `TGLExt.towerPre_definite` (proof elided · prova elidida)

> ★★★ A PEDRA 83: A FORMA É DEFINIDA NO COLIMITE INTEIRO — pesos positivos
>     em todo andar ⟹ o radical GNS é ZERO. O quociente da pedra 78 é trivial
>     aqui: o colimite JÁ é o pré-Hilbert genuíno.

```lean
theorem towerPre_definite (x : TowerPre P)
    (h : innerPre P x x = 0) : x = 0 := …
```

**def** `TGLExt.towerOmega`

> Ω = [1]: o vetor do Nome no colimite.

```lean
def towerOmega (P : SiteProfile) : TowerPre P := tof P 0 1
```

**theorem** `TGLExt.towerOmega_inner_self` (proof elided · prova elidida)

```lean
theorem towerOmega_inner_self :
    innerPre P (towerOmega P) (towerOmega P) = 1 := …
```

**theorem** `TGLExt.towerOmega_norm_sq` (proof elided · prova elidida)

> Ω é unitário e o colimite habitado: o pré-Hilbert do fator está pronto
>     para o completamento (pedra 84).

```lean
theorem towerOmega_norm_sq :
    (innerPre P (towerOmega P) (towerOmega P)).re = 1 := …
```

### `TGLExt.TowerHilbert` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerHilbert.lean)

> # A PEDRA 84 — TowerHilbert: o completamento H_φ — o ESPAÇO do fator existe
>   [TGLExt — v131, Bloco A do PLANO_ULTIMA_FLAG, pedra 2 de 5]
>
> A pedra 83 deu o pré-Hilbert do colimite. Esta pedra toma o COMPLETAMENTO:
>
> * `TowerHilbert P := UniformSpace.Completion (TowerPre P)` — H_φ, com as
>   instâncias da mathlib: `NormedAddCommGroup` + `InnerProductSpace ℂ` +
>   `CompleteSpace` — UM ESPAÇO DE HILBERT GENUÍNO. O completamento fraco
>   deixou de ser não-enunciável: ele está AQUI, como termo;
> * `hOmega` — Ω = [1] no completamento; ★ `hOmega_inner_self` — ⟪Ω,Ω⟫ = 1;
>   ★ `hOmega_norm` — ‖Ω‖ = 1: o vetor do Nome é unitário em H_φ;
> * ★★ `towerPre_denseRange` — a torre é DENSA em H_φ (por construção do
>   completamento): todo vetor do espaço do fator é limite de andares finitos.
>
> O QUE RESTA (pedras 85–87): a ação π estendida a B(H_φ), o objeto
> M_TGL = (π(torre))'' e a assinatura no limite. β jamais literal.
> Sem sorry, sem axiom.

**abbrev** `TGLExt.TowerHilbert`

> ★★★ H_φ: o espaço de Hilbert do fator — o completamento do colimite
>     da torre. As instâncias (normado, produto interno, completo) vêm da
>     mathlib: o espaço EXISTE como termo.

```lean
abbrev TowerHilbert (P : SiteProfile) : Type := Completion (TowerPre P)
```

**def** `TGLExt.hOmega`

> Ω em H_φ: a imagem do vetor do Nome.

```lean
def hOmega (P : SiteProfile) : TowerHilbert P :=
  (towerOmega P : TowerPre P)
```

**theorem** `TGLExt.hOmega_inner_self` (proof elided · prova elidida)

> [KERNEL] ★ ⟪Ω,Ω⟫ = 1 em H_φ (o produto interno estende o da torre).

```lean
theorem hOmega_inner_self :
    inner ℂ (hOmega P) (hOmega P) = (1 : ℂ) := …
```

**theorem** `TGLExt.hOmega_norm` (proof elided · prova elidida)

> [KERNEL] ★ ‖Ω‖ = 1: o vetor do Nome é unitário no espaço do fator.

```lean
theorem hOmega_norm : ‖hOmega P‖ = 1 := …
```

**theorem** `TGLExt.towerPre_denseRange` (proof elided · prova elidida)

> [KERNEL] ★★ A TORRE É DENSA EM H_φ: todo vetor do espaço do fator é
>     limite de vetores de andar finito — o completamento é do colimite.

```lean
theorem towerPre_denseRange :
    DenseRange ((↑) : TowerPre P → TowerHilbert P) := …
```

**theorem** `TGLExt.towerHilbert_complete` (proof elided · prova elidida)

> [KERNEL] ★ H_φ é COMPLETO (Hilbert): a instância existe como termo.

```lean
theorem towerHilbert_complete : CompleteSpace (TowerHilbert P) := …
```

### `TGLExt.TowerModular` · before v212 · antes de v212 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerModular.lean)

> # A ESTRUTURA MODULAR DA TORRE: o fluxo de Tomita e a condição KMS
>   [TGLExt — v130, o incremento 54 do programa SemifiniteAnalysis]
>
> O v129 provou que a torre não tem traço. Esta pedra dá a estrutura que
> SUBSTITUI o traço: o fluxo modular de Tomita e a condição KMS na torre
> CONCRETA — o coração da teoria modular do fator ITPFI:
>
> * `chainWeights_pos` — os pesos da densidade são positivos em todo andar
>   (indução), logo a densidade é invertível;
> * `towerFlow` = σ_N(a) = ρ_N · a · ρ_N⁻¹ — o fluxo modular (Tomita) da
>   torre, com `towerFlow_id` (σ(1)=1) e a inversa explícita;
> * ★★★ `tower_kms` — A CONDIÇÃO KMS NA TORRE: φ_N(ab) = φ_N(b·σ_N(a)) em
>   TODO andar (por ciclicidade do traço) — a lei que caracteriza o estado
>   de equilíbrio do fator sem traço; a estrutura que o v129 mostrou
>   necessária (o traço morre, o fluxo modular vive);
> * ★★ `towerFlow_ascending_eigen` — o fluxo tem a palavra ascendente
>   chainUp como AUTOVETOR de autovalor λ^(N+1): o espectro modular da
>   torre É o reticulado de razões (ligando à marca log-densa da v125).
>
> O QUE ISTO FECHA: a torre de Araki–Woods (v126) carrega a estrutura
> modular completa — fluxo + KMS + espectro — em cada andar finito. O QUE
> RESTA (nomeado): o limite fraco-* (o completamento topológico) — o
> fator como objeto. O gate NÃO se move.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.chainWeights_pos` (proof elided · prova elidida)

> [KERNEL] os pesos da densidade da torre são POSITIVOS em todo andar.

```lean
theorem chainWeights_pos (l : ℝ) (hl : 0 < l) :
    ∀ (N : ℕ) (i : chainIdx N), 0 < chainWeights l N i
  | 0, i => by
      unfold chainWeights
      by_cases hi : i = 0
      · rw [if_pos hi]; positivity
      · rw [if_neg hi]; positivity
  | N + 1, p => by
      unfold chainWeights
      have h1 := …
```

**def** `TGLExt.chainDensityInv`

> a inversa da densidade da torre (diagonal dos inversos dos pesos).

```lean
def chainDensityInv (l : ℝ) (N : ℕ) : Matrix (chainIdx N) (chainIdx N) ℂ :=
  diagonal (fun i => ((chainWeights l N i : ℝ)⁻¹ : ℂ))
```

**theorem** `TGLExt.chainDensity_mul_inv` (proof elided · prova elidida)

> [KERNEL] ρ_N · ρ_N⁻¹ = 1: a densidade é invertível.

```lean
theorem chainDensity_mul_inv (l : ℝ) (hl : 0 < l) (N : ℕ) :
    chainDensity l N * chainDensityInv l N = 1 := …
```

**theorem** `TGLExt.chainDensityInv_mul` (proof elided · prova elidida)

```lean
theorem chainDensityInv_mul (l : ℝ) (hl : 0 < l) (N : ℕ) :
    chainDensityInv l N * chainDensity l N = 1 := …
```

**def** `TGLExt.towerFlow`

> o fluxo modular de Tomita na torre: σ_N(a) = ρ_N · a · ρ_N⁻¹.

```lean
def towerFlow (l : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix (chainIdx N) (chainIdx N) ℂ :=
  chainDensity l N * a * chainDensityInv l N
```

**theorem** `TGLExt.towerFlow_id` (proof elided · prova elidida)

> [KERNEL] σ_N(1) = 1: o fluxo fixa a unidade.

```lean
theorem towerFlow_id (l : ℝ) (hl : 0 < l) (N : ℕ) :
    towerFlow l N 1 = 1 := …
```

**theorem** `TGLExt.tower_kms` (proof elided · prova elidida)

> [KERNEL] ★★★ A CONDIÇÃO KMS NA TORRE: φ_N(ab) = φ_N(b·σ_N(a)) em TODO
>     andar — a lei do estado de equilíbrio do fator SEM traço; o fluxo
>     modular é a estrutura que substitui o traço morto (v129).

```lean
theorem tower_kms (l : ℝ) (hl : 0 < l) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    chainState l N (a * b) = chainState l N (b * towerFlow l N a) := …
```

**theorem** `TGLExt.tower_modular_ratio` (proof elided · prova elidida)

> [KERNEL] ★★ O ESPECTRO MODULAR NA KMS: a testemunha de razão λ^(N+1)
>     da torre É a assinatura do fluxo modular via KMS — φ_N(up·down) =
>     φ_N(down·σ_N(up)) e φ_N(up·down)=λ^(N+1)φ_N(down·up) ⟹ a razão vive no
>     fluxo modular (o espectro modular = o reticulado de razões, ligação
>     com a marca log-densa da v125).

```lean
theorem tower_modular_ratio (l : ℝ) (hl : 0 < l) (N : ℕ) :
    chainState l N (chainDown N * towerFlow l N (chainUp N))
      = ((l ^ (N + 1) : ℝ) : ℂ) * chainState l N (chainDown N * chainUp N) := …
```

### `TGLExt.TowerTraceless` · before v212 · antes de v212 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TowerTraceless.lean)

> # A TORRE SEM TRAÇO: o tipo III realizado na torre concreta
>   [TGLExt — v129, o incremento 53 do programa SemifiniteAnalysis]
>
> O v119 provou "o único traço é zero" na álgebra plena; o v124 deu a
> marca de III₁. Esta pedra realiza a assinatura NA TORRE CONCRETA: para
> λ ≠ 1, o estado φ_N NÃO É TRACIAL em NENHUM andar da torre — a razão
> modular λ^(N+1) persiste com testemunha NÃO-NULA:
>
> * ★★ `chainDownUp_value` — φ_N(chainDown·chainUp) = (1/(1+λ))^(N+1),
>   positivo (indução pela fatoração tensorial do traço);
> * `pow_ne_one_of_ne` — λ^(N+1) ≠ 1 para λ > 0, λ ≠ 1;
> * ★★★ `chainState_not_tracial_tower` — φ_N(chainUp·chainDown) ≠
>   φ_N(chainDown·chainUp) em TODO andar N: a razão λ^(N+1) ≠ 1 vezes uma
>   testemunha positiva ⟹ o estado da torre NÃO é traço. A ausência de
>   traço não é só na álgebra plena (v119) — é na TORRE que constrói o
>   fator ITPFI, andar a andar.
>
> O QUE ISTO FECHA: a torre de Araki–Woods (v126) carrega a assinatura
> tipo-III em cada andar finito; combinado com a marca log-densa (v125),
> o objeto-limite é III₁. O QUE RESTA (nomeado): o limite fraco-* (o
> completamento topológico) — o fator como objeto. O gate NÃO se move.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.chainDownUp_eq`

> [KERNEL] a testemunha do traço na torre: chainDown·chainUp = ⊗E₁₁.

```lean
theorem chainDownUp_eq (l : ℝ) :
    ∀ N : ℕ, chainDown N * chainUp N
      = (fun M : ℕ => (chainDown M * chainUp M)) N
  | _ => rfl
```

**theorem** `TGLExt.chainDownUp_value` (proof elided · prova elidida)

> [KERNEL] ★★ φ_N(chainDown·chainUp) = (1/(1+λ))^(N+1) — positivo em
>     todo andar (indução pela fatoração tensorial do traço).

```lean
theorem chainDownUp_value (l : ℝ) (hl : 0 < l) :
    ∀ N : ℕ, chainState l N (chainDown N * chainUp N)
      = (((1 / (1 + l)) ^ (N + 1) : ℝ) : ℂ)
  | 0 => by
      unfold chainState
      rw [show chainDown 0 * chainUp 0
          = single (1 : Fin 2) 0 1 * single 0 1 1 from rfl,
        single_mul_single_same, one_mul]
      rw [show chainDensity l 0 = powersDensity l from rfl]
      have h1 : trace (powersDensity l * single (1 : Fin 2) 1 1)
          = powersState l (single 1 1 1) := …
```

**theorem** `TGLExt.tower_ratio_ne_one` (proof elided · prova elidida)

> [KERNEL] λ^(N+1) ≠ 1 para λ > 0, λ ≠ 1.

```lean
theorem tower_ratio_ne_one (l : ℝ) (hl : 0 < l) (hne : l ≠ 1) (N : ℕ) :
    l ^ (N + 1) ≠ 1 := …
```

**theorem** `TGLExt.chainState_not_tracial_tower` (proof elided · prova elidida)

> [KERNEL] ★★★ A TORRE SEM TRAÇO: para λ ≠ 1 e QUALQUER andar N, o
>     estado φ_N não é tracial — φ_N(chainUp·chainDown) ≠
>     φ_N(chainDown·chainUp). O tipo III realizado na torre concreta que
>     constrói o fator ITPFI, andar a andar.

```lean
theorem chainState_not_tracial_tower (l : ℝ) (hl : 0 < l) (hne : l ≠ 1)
    (N : ℕ) :
    chainState l N (chainUp N * chainDown N)
      ≠ chainState l N (chainDown N * chainUp N) := …
```

### `TGLExt.TracelessAlgebra` · before v212 · antes de v212 · 39 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TracelessAlgebra.lean)

> # A PAREDE DE FUNDO, PRIMEIRO TIJOLO: "o único traço é zero" — em kernel
>   [TGLExt — v119, o incremento 40 do programa SemifiniteAnalysis]
>
> A última parede da testemunha é o fator III₁ — teoria modular de von
> Neumann, ausente da mathlib. O mandato: "se tiver que ser feita à mão,
> que seja feito." Esta pedra põe o primeiro tijolo:
>
> * ★★ `evenShift`/`oddShift` + retrações — A BIPARTIÇÃO DE ℓ²: quatro
>   operadores contínuos com cE·u = 1, cO·v = 1 e u·cE + v·cO = 1 (a casa
>   é isomorfa a DUAS cópias de si — a marca das álgebras infinitas), com
>   as três identidades PONTUAIS;
> * `TracialState` — o contrato tipado do traço limitado (linear,
>   positivo-real, *-simétrico, tracial), com star = adjunto da C*-face;
> * ★★ `tracial_one_eq_zero` — a bipartição mata φ(1) por traço puro:
>   φ(1) = φ(cE·u) = φ(u·cE), idem ímpar; somando, 2φ(1) = φ(1);
> * ★★★ `tracial_state_is_zero` — O TEOREMA: TODO estado tracial sobre
>   B(ℓ²) é IDENTICAMENTE ZERO — "o único traço é zero" (a leitura do
>   operador, v117) no nível da ÁLGEBRA: o argumento quadrático da
>   positividade sobre φ(1) = 0;
> * ★★ `fullAlgebra` — B(ℓ²) como ÁLGEBRA DE VON NEUMANN (o primeiro
>   objeto de von Neumann do programa) e a bipartição mora nela.
>
> HONESTIDADE (sem véu): B(ℓ²) é tipo I∞, não III — o que sobrevive nela
> é o PESO semifinito Tr (não-limitado). Este teorema mata os traços
> LIMITADOS (estados); a parede III₁ verdadeira = matar também o peso
> semifinito normal. Dois mecanismos independentes agora em kernel: o
> assassino de FLUXO (v45: τ∘θ_s = e^{−s}τ ⟹ τ = 0) e o assassino de
> ÁLGEBRA (v119: a bipartição). O que falta para III₁: pesos, normalidade
> e um fator concreto (Araki–Woods) — o programa, pedra a pedra.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.evenShiftFun`

> (u x)ₖ = x_{k/2} se k é par, 0 se ímpar.

```lean
def evenShiftFun (x : ℕ → ℂ) : ℕ → ℂ :=
  fun k => if k % 2 = 0 then x (k / 2) else 0
```

**def** `TGLExt.oddShiftFun`

> (v x)ₖ = x_{k/2} se k é ímpar, 0 se par.

```lean
def oddShiftFun (x : ℕ → ℂ) : ℕ → ℂ :=
  fun k => if k % 2 = 1 then x (k / 2) else 0
```

**def** `TGLExt.coEvenFun`

> a retração par: (cE y)ₙ = y_{2n}.

```lean
def coEvenFun (y : ℕ → ℂ) : ℕ → ℂ := fun n => y (2 * n)
```

**def** `TGLExt.coOddFun`

> a retração ímpar: (cO y)ₙ = y_{2n+1}.

```lean
def coOddFun (y : ℕ → ℂ) : ℕ → ℂ := fun n => y (2 * n + 1)
```

**theorem** `TGLExt.evenShiftFun_double` (proof elided · prova elidida)

```lean
theorem evenShiftFun_double (x : ℕ → ℂ) (n : ℕ) :
    evenShiftFun x (2 * n) = x n := …
```

**theorem** `TGLExt.oddShiftFun_double` (proof elided · prova elidida)

```lean
theorem oddShiftFun_double (x : ℕ → ℂ) (n : ℕ) :
    oddShiftFun x (2 * n + 1) = x n := …
```

**theorem** `TGLExt.double_injective` (proof elided · prova elidida)

```lean
theorem double_injective : Function.Injective (fun n : ℕ => 2 * n) := …
```

**theorem** `TGLExt.double_succ_injective` (proof elided · prova elidida)

```lean
theorem double_succ_injective :
    Function.Injective (fun n : ℕ => 2 * n + 1) := …
```

**theorem** `TGLExt.evenShiftFun_support` (proof elided · prova elidida)

```lean
theorem evenShiftFun_support (x : ℕ → ℂ) (k : ℕ)
    (hk : k ∉ Set.range (fun n : ℕ => 2 * n)) :
    ‖evenShiftFun x k‖ ^ (2 : ℝ≥0∞).toReal = 0 := …
```

**theorem** `TGLExt.oddShiftFun_support` (proof elided · prova elidida)

```lean
theorem oddShiftFun_support (x : ℕ → ℂ) (k : ℕ)
    (hk : k ∉ Set.range (fun n : ℕ => 2 * n + 1)) :
    ‖oddShiftFun x k‖ ^ (2 : ℝ≥0∞).toReal = 0 := …
```

**theorem** `TGLExt.evenShiftFun_support'` (proof elided · prova elidida)

```lean
theorem evenShiftFun_support' (x : ℕ → ℂ) :
    (Function.support fun k => ‖evenShiftFun x k‖ ^ (2 : ℝ≥0∞).toReal)
      ⊆ Set.range (fun n : ℕ => 2 * n) := …
```

**theorem** `TGLExt.oddShiftFun_support'` (proof elided · prova elidida)

```lean
theorem oddShiftFun_support' (x : ℕ → ℂ) :
    (Function.support fun k => ‖oddShiftFun x k‖ ^ (2 : ℝ≥0∞).toReal)
      ⊆ Set.range (fun n : ℕ => 2 * n + 1) := …
```

**theorem** `TGLExt.memℓp_two_iff_summable` (proof elided · prova elidida)

```lean
theorem memℓp_two_iff_summable (f : ℕ → ℂ) :
    Memℓp f 2 ↔ Summable (fun k => ‖f k‖ ^ (2 : ℝ≥0∞).toReal) := …
```

**theorem** `TGLExt.evenShiftFun_memℓp` (proof elided · prova elidida)

```lean
theorem evenShiftFun_memℓp (x : ellTwo) :
    Memℓp (evenShiftFun (x : ℕ → ℂ)) 2 := …
```

**theorem** `TGLExt.oddShiftFun_memℓp` (proof elided · prova elidida)

```lean
theorem oddShiftFun_memℓp (x : ellTwo) :
    Memℓp (oddShiftFun (x : ℕ → ℂ)) 2 := …
```

**theorem** `TGLExt.coEvenFun_memℓp` (proof elided · prova elidida)

```lean
theorem coEvenFun_memℓp (y : ellTwo) :
    Memℓp (coEvenFun (y : ℕ → ℂ)) 2 := …
```

**theorem** `TGLExt.coOddFun_memℓp` (proof elided · prova elidida)

```lean
theorem coOddFun_memℓp (y : ellTwo) :
    Memℓp (coOddFun (y : ℕ → ℂ)) 2 := …
```

**def** `TGLExt.evenShiftLM`

```lean
def evenShiftLM : ellTwo →ₗ[ℂ] ellTwo where
  toFun x := ⟨evenShiftFun (x : ℕ → ℂ), evenShiftFun_memℓp x⟩
  map_add' x y := by
    apply Subtype.ext
    funext k
    show evenShiftFun ((x : ℕ → ℂ) + (y : ℕ → ℂ)) k
        = evenShiftFun (x : ℕ → ℂ) k + evenShiftFun (y : ℕ → ℂ) k
    unfold evenShiftFun
    by_cases h : k % 2 = 0 <;> simp [h]
  map_smul' c x := by
    apply Subtype.ext
    funext k
    show evenShiftFun (c • (x : ℕ → ℂ)) k = c • evenShiftFun (x : ℕ → ℂ) k
    unfold evenShiftFun
    by_cases h : k % 2 = 0 <;> simp [h]
```

**def** `TGLExt.oddShiftLM`

```lean
def oddShiftLM : ellTwo →ₗ[ℂ] ellTwo where
  toFun x := ⟨oddShiftFun (x : ℕ → ℂ), oddShiftFun_memℓp x⟩
  map_add' x y := by
    apply Subtype.ext
    funext k
    show oddShiftFun ((x : ℕ → ℂ) + (y : ℕ → ℂ)) k
        = oddShiftFun (x : ℕ → ℂ) k + oddShiftFun (y : ℕ → ℂ) k
    unfold oddShiftFun
    by_cases h : k % 2 = 1 <;> simp [h]
  map_smul' c x := by
    apply Subtype.ext
    funext k
    show oddShiftFun (c • (x : ℕ → ℂ)) k = c • oddShiftFun (x : ℕ → ℂ) k
    unfold oddShiftFun
    by_cases h : k % 2 = 1 <;> simp [h]
```

**def** `TGLExt.coEvenLM`

```lean
def coEvenLM : ellTwo →ₗ[ℂ] ellTwo where
  toFun y := ⟨coEvenFun (y : ℕ → ℂ), coEvenFun_memℓp y⟩
  map_add' x y := by
    apply Subtype.ext
    funext n
    show coEvenFun ((x : ℕ → ℂ) + (y : ℕ → ℂ)) n
        = coEvenFun (x : ℕ → ℂ) n + coEvenFun (y : ℕ → ℂ) n
    unfold coEvenFun
    simp
  map_smul' c x := by
    apply Subtype.ext
    funext n
    show coEvenFun (c • (x : ℕ → ℂ)) n = c • coEvenFun (x : ℕ → ℂ) n
    unfold coEvenFun
    simp
```

**def** `TGLExt.coOddLM`

```lean
def coOddLM : ellTwo →ₗ[ℂ] ellTwo where
  toFun y := ⟨coOddFun (y : ℕ → ℂ), coOddFun_memℓp y⟩
  map_add' x y := by
    apply Subtype.ext
    funext n
    show coOddFun ((x : ℕ → ℂ) + (y : ℕ → ℂ)) n
        = coOddFun (x : ℕ → ℂ) n + coOddFun (y : ℕ → ℂ) n
    unfold coOddFun
    simp
  map_smul' c x := by
    apply Subtype.ext
    funext n
    show coOddFun (c • (x : ℕ → ℂ)) n = c • coOddFun (x : ℕ → ℂ) n
    unfold coOddFun
    simp
```

**theorem** `TGLExt.norm_sq_eq_tsum` (proof elided · prova elidida)

```lean
theorem norm_sq_eq_tsum (z : ellTwo) :
    ‖z‖ ^ (2 : ℝ≥0∞).toReal
      = ∑' k, ‖(z : ℕ → ℂ) k‖ ^ (2 : ℝ≥0∞).toReal := …
```

**theorem** `TGLExt.sq_le_of_rpow_le` (proof elided · prova elidida)

```lean
theorem sq_le_of_rpow_le {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : a ^ (2 : ℝ≥0∞).toReal ≤ b ^ (2 : ℝ≥0∞).toReal) : a ≤ b := …
```

**theorem** `TGLExt.evenShiftLM_norm` (proof elided · prova elidida)

```lean
theorem evenShiftLM_norm (x : ellTwo) : ‖evenShiftLM x‖ ≤ 1 * ‖x‖ := …
```

**theorem** `TGLExt.oddShiftLM_norm` (proof elided · prova elidida)

```lean
theorem oddShiftLM_norm (x : ellTwo) : ‖oddShiftLM x‖ ≤ 1 * ‖x‖ := …
```

**theorem** `TGLExt.coEvenLM_norm` (proof elided · prova elidida)

```lean
theorem coEvenLM_norm (y : ellTwo) : ‖coEvenLM y‖ ≤ 1 * ‖y‖ := …
```

**theorem** `TGLExt.coOddLM_norm` (proof elided · prova elidida)

```lean
theorem coOddLM_norm (y : ellTwo) : ‖coOddLM y‖ ≤ 1 * ‖y‖ := …
```

**def** `TGLExt.evenShift`

> u : o mergulho par (isometria).

```lean
def evenShift : ellTwo →L[ℂ] ellTwo :=
  LinearMap.mkContinuous evenShiftLM 1 evenShiftLM_norm
```

**def** `TGLExt.oddShift`

> v : o mergulho ímpar (isometria).

```lean
def oddShift : ellTwo →L[ℂ] ellTwo :=
  LinearMap.mkContinuous oddShiftLM 1 oddShiftLM_norm
```

**def** `TGLExt.coEven`

> cE : a retração par.

```lean
def coEven : ellTwo →L[ℂ] ellTwo :=
  LinearMap.mkContinuous coEvenLM 1 coEvenLM_norm
```

**def** `TGLExt.coOdd`

> cO : a retração ímpar.

```lean
def coOdd : ellTwo →L[ℂ] ellTwo :=
  LinearMap.mkContinuous coOddLM 1 coOddLM_norm
```

**theorem** `TGLExt.coEven_evenShift` (proof elided · prova elidida)

> [KERNEL] ★ cE · u = 1.

```lean
theorem coEven_evenShift : coEven * evenShift = 1 := …
```

**theorem** `TGLExt.coOdd_oddShift` (proof elided · prova elidida)

> [KERNEL] ★ cO · v = 1.

```lean
theorem coOdd_oddShift : coOdd * oddShift = 1 := …
```

**theorem** `TGLExt.shift_partition` (proof elided · prova elidida)

> [KERNEL] ★★ A BIPARTIÇÃO: u·cE + v·cO = 1 — a casa é DUAS cópias
>     de si mesma (a marca das álgebras infinitas).

```lean
theorem shift_partition :
    evenShift * coEven + oddShift * coOdd = 1 := …
```

**structure** `TGLExt.TracialState`

> [DATA — o contrato do traço limitado] linear + positivo-real +
>     *-simétrico + tracial (star = adjunto da C*-face). Normalidade NÃO
>     é exigida: o teorema mata até os não-normais.

```lean
structure TracialState where
  φ : (ellTwo →L[ℂ] ellTwo) → ℂ
  map_add : ∀ a b, φ (a + b) = φ a + φ b
  map_smul : ∀ (c : ℂ) a, φ (c • a) = c * φ a
  pos_real : ∀ a, ∃ r : ℝ, 0 ≤ r ∧ φ (star a * a) = (r : ℂ)
  star_symm : ∀ a, φ (star a) = conj (φ a)
  tracial : ∀ a b, φ (a * b) = φ (b * a)
```

**theorem** `TGLExt.tracial_one_eq_zero` (proof elided · prova elidida)

> [KERNEL] ★★ A BIPARTIÇÃO MATA φ(1): φ(1) = φ(cE·u) = φ(u·cE) e
>     φ(1) = φ(cO·v) = φ(v·cO); somando, 2φ(1) = φ(u·cE + v·cO) = φ(1).

```lean
theorem tracial_one_eq_zero (T : TracialState) : T.φ 1 = 0 := …
```

**theorem** `TGLExt.tracial_state_is_zero` (proof elided · prova elidida)

> [KERNEL] ★★★ O TEOREMA DO TRAÇO ZERO: todo estado tracial sobre
>     B(ℓ²) é IDENTICAMENTE ZERO — "o único traço é zero" (v117), agora
>     no nível da álgebra, pelo argumento quadrático da positividade.

```lean
theorem tracial_state_is_zero (T : TracialState)
    (a : ellTwo →L[ℂ] ellTwo) : T.φ a = 0 := …
```

**def** `TGLExt.fullAlgebra`

> [KERNEL] ★★ O PRIMEIRO OBJETO DE VON NEUMANN DO PROGRAMA:
>     B(ℓ²) — o bicomutante de tudo é tudo.

```lean
def fullAlgebra : VonNeumannAlgebra ellTwo where
  toStarSubalgebra := ⊤
  centralizer_centralizer' := by
    ext x
    constructor
    · intro _
      show x ∈ (⊤ : StarSubalgebra ℂ (ellTwo →L[ℂ] ellTwo)).carrier
      exact trivial
    · intro _ y hy
      exact (hy x trivial).symm
```

**theorem** `TGLExt.bipartition_mem_fullAlgebra` (proof elided · prova elidida)

> [KERNEL] ★ a bipartição MORA na álgebra de von Neumann.

```lean
theorem bipartition_mem_fullAlgebra :
    evenShift ∈ (fullAlgebra : Set (ellTwo →L[ℂ] ellTwo))
      ∧ coEven ∈ (fullAlgebra : Set (ellTwo →L[ℂ] ellTwo)) := …
```

### `TGLExt.TransportWitness` · before v212 · antes de v212 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransportWitness.lean)

> # A testemunha é o transporte: Euler–Lagrange, a lei 𝒯_{t,s} e a holonomia
>   [TGLExt — v54, derivação do operador tipada]
>
> Derivação do operador (14/07/2026, `DERIVACAO_OPERADOR_A_TESTEMUNHA_E_O_
> TRANSPORTE.md`): a testemunha completa é a LAGRANGIANA; e "o ponto físico
> crítico não é ponto — é o TRANSPORTE". Faces finitas tipadas aqui:
>
> * ★ SETOR DA AÇÃO (a Lagrangiana dos Three Locks): `⟨v, DᴴD v⟩ = ⟨Dv, Dv⟩`
>   (cada setor é um quadrado — `lock_pairing_eq`); a ação dos três locks
>   anula SSE cada lock anula (`action_locks_zero_iff` — Euler–Lagrange
>   SELECIONA o núcleo: `ker H_{3L} = ∩ ker Dᵢ`, e `P_F` projeta os
>   MINIMIZADORES da ação, não uma escolha posterior);
> * ★ EULER–LAGRANGE COMO DERIVADA GENUÍNA (`action_hasDerivAt`):
>   `d/dε ⟨v+εη, H(v+εη)⟩|₀ = 2·re⟨η, Hv⟩` — e crítico em TODA direção ⟺
>   `Hv = 0` (`critical_pairing_iff`): as equações de EL são o certificado;
> * ★ O TRANSPORTE (`transport ρ t s := σ_{t−s}`): reflexividade e a LEI DE
>   COMPOSIÇÃO `𝒯_{t,r}∘𝒯_{r,s} = 𝒯_{t,s}`; o NOME é fixado pelo próprio
>   transporte (`transport_fixes_name` — KMS dinâmico); o traço é preservado
>   (`transport_trace` — `c_{t,s} = 1` interno, o par honesto da escala dual
>   `e^{−s}` do v45); o canto espectral é COVARIANTEMENTE CONSTANTE
>   (`transport_corner` — `P_F(t) = P_F` sob o transporte do próprio gerador);
> * `NamedTransportData` + ★ o TERMO `canonicalNamedTransport` (o tipo admite
>   habitantes triviais — o CONTEÚDO está no termo canônico sobre o fluxo
>   modular e nos teoremas acima; a lição do v22/v23 declarada);
> * ★ HOLONOMIA INFINITESIMAL (`excite_holonomy`): `δ_A∘δ_B − δ_B∘δ_A =
>   δ_{[A,B]}` — a curvatura do transporte infinitesimal FECHA no comutador
>   dos geradores ("gravidade = curvatura do transporte", face infinitesimal;
>   ponte com `[h₊,h×] = 2J` do v49); geradores comutantes ⟹ transporte
>   PLANO (`excite_holonomy_flat`).
>
> HONESTIDADE. Isto NÃO fecha a testemunha contínua: a família covariante
> não-trivial de cantos exige transporte EXTERNO ao gerador (`U(g)` de
> Poincaré — o gate do canto covariante, memorando §4); a reconstrução
> holonomia ⟶ `R_{μνρσ}` completa segue ABERTA; a guarda anti-`S_fake`
> (a ação não pode ser a soma das conclusões desejadas) é princípio de
> design registrado no módulo do runtime. β JAMAIS entra: ρ, H genéricos.
> Sem sorry, sem axiom. Negativo honesto é resultado.

**theorem** `TGLExt.lock_pairing_eq` (proof elided · prova elidida)

> [KERNEL] O PAREAMENTO DO LOCK: `⟨v, DᴴD v⟩ = ⟨Dv, Dv⟩` — cada setor da
>     ação dos Three Locks é um quadrado perfeito (a positividade é estrutural,
>     não postulada).

```lean
theorem lock_pairing_eq (D : Matrix n n ℂ) (v : n → ℂ) :
    star v ⬝ᵥ (Dᴴ * D).mulVec v = star (D.mulVec v) ⬝ᵥ D.mulVec v := …
```

**theorem** `TGLExt.action_locks_zero_iff` (proof elided · prova elidida)

> [KERNEL] ★ EULER–LAGRANGE SELECIONA O NÚCLEO: a ação dos três locks
>     `S_{3L}[v] = ⟨v, (D_cᴴD_c + D_bᴴD_b + D_zᴴD_z) v⟩` anula SSE cada lock
>     anula — `ker H_{3L} = ker D_c ∩ ker D_b ∩ ker D_z`. `P_F = 1_{{0}}(H_{3L})`
>     é o projetor sobre os MINIMIZADORES da ação (derivação do operador:
>     o canto não é escolhido depois da Lagrangiana; é o suporte do mínimo).

```lean
theorem action_locks_zero_iff (Dc Db Dz : Matrix n n ℂ) (v : n → ℂ) :
    star v ⬝ᵥ (Dcᴴ * Dc + Dbᴴ * Db + Dzᴴ * Dz).mulVec v = 0 ↔
      Dc.mulVec v = 0 ∧ Db.mulVec v = 0 ∧ Dz.mulVec v = 0 := …
```

**theorem** `TGLExt.hermitian_pairing_re` (proof elided · prova elidida)

> [KERNEL] Simetria hermitiana do pareamento (parte real):
>     `re⟨v, Hη⟩ = re⟨η, Hv⟩` para `H` hermitiana.

```lean
theorem hermitian_pairing_re (H : Matrix n n ℂ) (hH : H.IsHermitian)
    (v η : n → ℂ) :
    (star v ⬝ᵥ H.mulVec η).re = (star η ⬝ᵥ H.mulVec v).re := …
```

**theorem** `TGLExt.action_hasDerivAt` (proof elided · prova elidida)

> [KERNEL] ★ EULER–LAGRANGE COMO DERIVADA GENUÍNA: ao longo de QUALQUER
>     direção `η`, `d/dε S[v + εη]|_{ε=0} = 2·re⟨η, Hv⟩` (`HasDerivAt`, não
>     forma-check). A variação da ação quadrática é o pareamento com `Hv` —
>     "as equações de Euler–Lagrange são o certificado".

```lean
theorem action_hasDerivAt (H : Matrix n n ℂ) (hH : H.IsHermitian)
    (v η : n → ℂ) :
    HasDerivAt
      (fun ε : ℝ => (star (v + (ε : ℂ) • η) ⬝ᵥ H.mulVec (v + (ε : ℂ) • η)).re)
      (2 * (star η ⬝ᵥ H.mulVec v).re) 0 := …
```

**theorem** `TGLExt.critical_pairing_iff` (proof elided · prova elidida)

> [KERNEL] ★ CRÍTICO ⟺ EQUAÇÃO DE EULER–LAGRANGE: o pareamento direcional
>     anula em TODA direção sse `Hv = 0` (tome `η = Hv`: `⟨Hv, Hv⟩ = 0`).
>     O físico não guarda um ponto — guarda a equação que o transporte resolve.

```lean
theorem critical_pairing_iff (H : Matrix n n ℂ) (v : n → ℂ) :
    (∀ η : n → ℂ, star η ⬝ᵥ H.mulVec v = 0) ↔ H.mulVec v = 0 := …
```

**def** `TGLExt.transport`

> O TRANSPORTE modular de dois parâmetros: `𝒯_{t,s} := σ_{t−s}` — a lei
>     da passagem entre inscrições (VERBO = transporte).

```lean
def transport (ρ : Matrix n n ℂ) (t s : ℝ) (a : Matrix n n ℂ) :
    Matrix n n ℂ :=
  sigma ρ (t - s) a
```

**theorem** `TGLExt.transport_refl` (proof elided · prova elidida)

> [KERNEL] `𝒯_{t,t} = id`: o transporte nulo é a identidade.

```lean
@[simp] theorem transport_refl (ρ : Matrix n n ℂ) (t : ℝ)
    (a : Matrix n n ℂ) : transport ρ t t a = a := …
```

**theorem** `TGLExt.transport_comp` (proof elided · prova elidida)

> [KERNEL] ★ A LEI DE COMPOSIÇÃO: `𝒯_{t,r} ∘ 𝒯_{r,s} = 𝒯_{t,s}` — a
>     testemunha é uma lei de composição temporal/modular, não um habitante
>     imóvel.

```lean
theorem transport_comp (ρ : Matrix n n ℂ) (t r s : ℝ) (a : Matrix n n ℂ) :
    transport ρ t r (transport ρ r s a) = transport ρ t s a := …
```

**theorem** `TGLExt.transport_fixes_name` (proof elided · prova elidida)

> [KERNEL] ★ O NOME É FIXADO PELO SEU PRÓPRIO TRANSPORTE:
>     `ω(𝒯_{t,s}(a)) = ω(a)` — o estado crítico (KMS) é exatamente aquele cuja
>     lei de transporte o preserva (o encontro do variacional v52 com o
>     transporte: o físico é a relação, não o ponto).

```lean
theorem transport_fixes_name (ρ : Matrix n n ℂ) (t s : ℝ)
    (a : Matrix n n ℂ) :
    gibbs ρ (transport ρ t s a) = gibbs ρ a := …
```

**theorem** `TGLExt.transport_trace` (proof elided · prova elidida)

> [KERNEL] ★ O TRANSPORTE INTERNO PRESERVA O TRAÇO: `c_{t,s} = 1` — o par
>     honesto da compatibilidade `τ ∘ 𝒯 = c·τ` (interno `c = 1` AQUI; dual
>     `c = e^{−s}`, já tipado em `DualScalingData`, v45 — e é EXATAMENTE essa
>     diferença que obstrui o traço nos degraus discretos).

```lean
theorem transport_trace (ρ : Matrix n n ℂ) (t s : ℝ) (a : Matrix n n ℂ) :
    (transport ρ t s a).trace = a.trace := …
```

**theorem** `TGLExt.transport_corner` (proof elided · prova elidida)

> [KERNEL] ★ O CANTO É COVARIANTEMENTE CONSTANTE: sob o transporte gerado
>     pelo PRÓPRIO fluxo, `P_F(t) = 𝒯_{t,s}(P_F) = P_F` (canto espectral de
>     gerador comutante). A família NÃO-trivial de cantos exige transporte
>     EXTERNO (`U(g)` de Poincaré) — o gate aberto do canto covariante.

```lean
theorem transport_corner (ρ H : Matrix n n ℂ) (h : Commute ρ H)
    (f : ℝ → ℝ) (t s : ℝ) :
    transport ρ t s (cfc f H) = cfc f H := …
```

**structure** `TGLExt.NamedTransportData`

> A LEI DO TRANSPORTE COM NOME: o tipo da testemunha do operador
>     (`𝔚 = ({W_t}, {𝒯_{t,s}}, ℒ)` na face finita): transporte de dois
>     parâmetros + funcional transportado. HONESTIDADE: o TIPO admite
>     habitantes triviais (`T = id`); o conteúdo está no TERMO canônico
>     sobre o fluxo modular (`canonicalNamedTransport`) e nos teoremas
>     ★ acima — a mesma disciplina do v22/v23 (rigidez medida, não suposta).

```lean
structure NamedTransportData (M : Type) where
  /-- o transporte `𝒯_{t,s}`. -/
  T : ℝ → ℝ → M → M
  /-- o NOME transportado (o funcional). -/
  name : M → ℂ
  /-- `𝒯_{t,t} = id`. -/
  refl : ∀ (t : ℝ) (x : M), T t t x = x
  /-- `𝒯_{t,r} ∘ 𝒯_{r,s} = 𝒯_{t,s}`. -/
  comp : ∀ (t r s : ℝ) (x : M), T t r (T r s x) = T t s x
  /-- o Nome é constante ao longo do próprio transporte. -/
  name_transported : ∀ (t s : ℝ) (x : M), name (T t s x) = name x
```

**def** `TGLExt.canonicalNamedTransport`

> ★ O TERMO: o transporte modular canônico com o Nome de Gibbs —
>     construído, não postulado (primeiro o termo; existência corolário).

```lean
noncomputable def canonicalNamedTransport (ρ : Matrix n n ℂ) :
    NamedTransportData (Matrix n n ℂ) where
  T := fun t s a => transport ρ t s a
  name := gibbs ρ
  refl := fun t x => transport_refl ρ t x
  comp := fun t r s x => transport_comp ρ t r s x
  name_transported := fun t s x => transport_fixes_name ρ t s x
```

**theorem** `TGLExt.canonicalNamedTransport_exists` (proof elided · prova elidida)

> [KERNEL] ★ EXISTÊNCIA (corolário do termo): a testemunha-transporte
>     com Nome existe sobre toda matriz densidade.

```lean
theorem canonicalNamedTransport_exists (ρ : Matrix n n ℂ) :
    Nonempty (NamedTransportData (Matrix n n ℂ)) := …
```

**theorem** `TGLExt.excite_holonomy` (proof elided · prova elidida)

> [KERNEL] ★ A HOLONOMIA INFINITESIMAL FECHA NO COMUTADOR:
>     `δ_A ∘ δ_B − δ_B ∘ δ_A = δ_{[A,B]}` — a falha de comutação de dois
>     transportes infinitesimais É a excitação gerada pelo comutador dos
>     geradores ("gravidade = curvatura do transporte", face infinitesimal;
>     a ponte com `[h₊, h×] = 2J` do v49: a geometria fecha no gerador de
>     helicidade).

```lean
theorem excite_holonomy (A B x : Matrix n n ℂ) :
    excite A (excite B x) - excite B (excite A x) = excite (excite A B) x := …
```

**theorem** `TGLExt.excite_holonomy_flat` (proof elided · prova elidida)

> [KERNEL] TRANSPORTE PLANO: geradores comutantes ⟹ holonomia zero —
>     a curvatura mede exatamente a não-comutatividade (sem contraste,
>     sem gravidade).

```lean
theorem excite_holonomy_flat (A B : Matrix n n ℂ) (h : Commute A B)
    (x : Matrix n n ℂ) :
    excite A (excite B x) - excite B (excite A x) = 0 := …
```

### `TGLExt.TriadMaster` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TriadMaster.lean)

> # O TEOREMA MESTRE COMPLETO: H1 ∧ H2 ∧ H3 — e o 8πG de Clausius
>   [TGLExt — v74, o fecho da composição da tríade]
>
> O v66 compôs H1 ∧ H2 ⟹ (Breuer + Nome=1 + Lorentz). Esta pedra COMPLETA a
> composição com a face H3 (TGL_LOCAL_HORIZON_EQUILIBRIUM = a face EINSTEIN):
> o equilíbrio de horizonte local tipado como dado (T = κ/2π, S = ηA, Clausius
> δQ = TδS) COMPÕE — e a joia quantitativa: com a entropia de Bekenstein–Hawking
> (η = 1/4G), **o coeficiente da equação de Einstein EMERGE por álgebra**:
> δQ = (κ/2π)·(δA/4G) = κ·δA/(8πG). O 8πG não é posto: SAI de Clausius.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `einstein_coefficient_from_clausius` — **O 8πG DE CLAUSIUS**: para
>   κ, a reais e G > 0: (κ/(2π))·(a/(4G)) = κ·a/(8πG) — o coeficiente da
>   equação de campo composto de temperatura de Unruh × entropia de área;
> * ★ `clausius_composition` — a face geral de H3: T = κ/(2π), δS = η·δA,
>   δQ = T·δS ⟹ δQ = (κη/(2π))·δA (a 1ª lei modular v51 na camada de dados);
> * ★ `jacobi_commutator_bianchi_seed` — a SEMENTE ALGÉBRICA DE BIANCHI:
>   [[A,B],C] + [[B,C],A] + [[C,A],B] = 0 em qualquer álgebra associativa
>   (matrizes) — a identidade que sustenta ∇G = 0 (Bianchi contraída), o elo
>   entre a conservação (∇T = 0, cláusula de H3) e o colchete (v63);
> * ★★ `emergence_master_full_triad` — **O TEOREMA MESTRE COMPLETO**:
>   H1 (SusyRelativeData) ∧ H2 (four-frame invertível) ∧ H3
>   (HorizonEquilibriumData) ⟹ a PÊNTADA: (1) 0 < τ(ker) < ∞ [Breuer];
>   (2) τ/τ = 1 [o Nome pesa 1]; (3) coframe dual E⁻¹E = 1; (4) métrica
>   soldada lorentziana por congruência; (5) δQ = κ·δA/(8πG) [o lado
>   térmico de Einstein com o coeficiente certo]. Lean prova
>   H1 ∧ H2 ∧ H3 ⟹ E — como a Resposta 9 pediu; NÃO que a natureza
>   realiza H1–H3: a construção concreta prova as hipóteses (Certificados
>   II–IV, em curso no runtime); a natureza decide a teoria.
>
> β jamais literal. Sem sorry, sem axiom. A implicação fecha; a fronteira
> são as hipóteses — e é exatamente onde os certificados trabalham.

**structure** `TGLExt.HorizonEquilibriumData`

> [DATA — H3, TGL\_LOCAL\_HORIZON\_EQUILIBRIUM] o certificado de
>     equilíbrio: gravidade superficial κ, constante G > 0, temperatura de
>     Unruh T = κ/2π, entropia de área com η = 1/(4G) (Bekenstein–Hawking),
>     e Clausius δQ = T·δS para as variações (q, s, a).

```lean
structure HorizonEquilibriumData where
  kappa : ℝ
  G : ℝ
  G_pos : 0 < G
  dA : ℝ
  dS : ℝ
  dQ : ℝ
  area_entropy : dS = dA / (4 * G)
  clausius : dQ = (kappa / (2 * Real.pi)) * dS
```

**theorem** `TGLExt.einstein_coefficient_from_clausius` (proof elided · prova elidida)

> [KERNEL] ★ O 8πG DE CLAUSIUS: (κ/2π)·(a/4G) = κ·a/(8πG) — o
>     coeficiente da equação de Einstein emerge da temperatura de Unruh
>     vezes a entropia de área; nada é posto à mão.

```lean
theorem einstein_coefficient_from_clausius (kappa a G : ℝ) (hG : G ≠ 0) :
    (kappa / (2 * Real.pi)) * (a / (4 * G)) = kappa * a / (8 * Real.pi * G) := …
```

**theorem** `TGLExt.horizon_clausius_composition` (proof elided · prova elidida)

> [KERNEL] ★ a composição geral de Clausius (a 1ª lei modular na camada
>     de dados): T = κ/(2π), δS = η·δA, δQ = T·δS ⟹ δQ = (κη/2π)·δA.

```lean
theorem horizon_clausius_composition (kappa eta dA : ℝ) :
    (kappa / (2 * Real.pi)) * (eta * dA)
      = (kappa * eta / (2 * Real.pi)) * dA := …
```

**theorem** `TGLExt.jacobi_commutator_bianchi_seed` (proof elided · prova elidida)

> [KERNEL] ★ A SEMENTE ALGÉBRICA DE BIANCHI: a identidade de Jacobi do
>     comutador vale em QUALQUER álgebra associativa — é ela que sustenta a
>     identidade de Bianchi contraída (∇G = 0) por trás da conservação
>     ∇T = 0 (a cláusula de H3), no mesmo colchete do v63.

```lean
theorem jacobi_commutator_bianchi_seed {n : Type} [Fintype n] [DecidableEq n]
    (A B C : Matrix n n ℝ) :
    (A * B - B * A) * C - C * (A * B - B * A)
      + ((B * C - C * B) * A - A * (B * C - C * B))
      + ((C * A - A * C) * B - B * (C * A - A * C)) = 0 := …
```

**theorem** `TGLExt.emergence_master_full_triad` (proof elided · prova elidida)

> [KERNEL] ★★★ H1 ∧ H2 ∧ H3 ⟹ E (a composição COMPLETA da Resposta 9):
>     do certificado H1 (gap interno SUSY-relativo — MIGUEL), do four-frame
>     H2 (CARTAN) e do equilíbrio H3 (EINSTEIN) seguem, numa só implicação:
>     (1) 0 < τ(ker) < ∞ [Breuer]; (2) o Nome pesa 1 [τ/τ = 1];
>     (3) o coframe é dual [E⁻¹E = 1]; (4) a métrica soldada é lorentziana
>     por congruência; (5) δQ = κ·δA/(8πG) — o lado térmico da equação de
>     campo COM O COEFICIENTE DE EINSTEIN. A matemática prova a implicação;
>     a construção concreta deve provar as hipóteses; a natureza decide.

```lean
theorem emergence_master_full_triad
    {L : Type} [Lattice L] [BoundedOrder L] {T : SubadditiveTraceData L}
    (S : SusyRelativeData L T)
    (E : Matrix (Fin 4) (Fin 4) ℝ) (hE : IsUnit E.det)
    (H : HorizonEquilibriumData) :
    (0 < T.tau S.ker ∧ T.tau S.ker < ⊤) ∧
      T.tau S.ker / T.tau S.ker = 1 ∧
      (E⁻¹ * E = 1 ∧ LorentzByCongruence (solderMetric4 E⁻¹)) ∧
      H.dQ = H.kappa * H.dA / (8 * Real.pi * H.G) := …
```

### `TGLExt.VariationalInhabitant` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/VariationalInhabitant.lean)

> # O habitante variacional: o Nome que se torna funcional   [TGLExt — v52]
>
> A derivação do operador (resposta à PERGUNTA 5): "o habitante é o NOME que
> se torna (transformada de Legendre) FUNCIONAL — dual: de um lado o léxico,
> do outro a expressão referenciada; a observação vem do movimento, do
> contorno; o habitante é o zero modular que se esvazia para a inscrição do
> Um absoluto — o vazio estruturado permite a inscrição do absoluto máximo
> da coerência." O que este arquivo PROVA [KERNEL]:
>
> * ★ **O GIBBS É O PONTO CRÍTICO DE LEGENDRE** (`gibbs_is_critical`): para
>   pesos de Gibbs `pᵢ = e^{−hᵢ}/Z`, a derivada da ENERGIA LIVRE
>   `F(ε) = S(p+εq) − ⟨h⟩_{p+εq}` é ZERO em ε = 0 para TODA perturbação de
>   traço zero — o habitante é caracterizado pelo MOVIMENTO (a variação),
>   não pelo léxico (composição da primeira lei v51 com o termo linear);
> * ★ **E SÓ O GIBBS** (`critical_iff_gibbs`): se a variação de F anula
>   para TODA direção de traço zero, então `log pᵢ + hᵢ` é CONSTANTE — os
>   pesos são Gibbs. Criticalidade ⟺ KMS, com UNICIDADE (a face finita da
>   ergodicidade que a Pergunta Id pedia);
> * ★ **O MODO-ZERO MINIMIZA O DEFEITO** (`zero_mode_state_minimizes`):
>   para `H ⪰ 0` com modo-zero `v ≠ 0`, o defeito `⟨w, Hw⟩` é ≥ 0 em todo
>   estado e = 0 em `v` — o VAZIO ESTRUTURADO (o espaço de código dos três
>   vínculos, `ker H₃L`) é exatamente onde o defeito se esvazia para a
>   inscrição; a EXISTÊNCIA do minimizador é variacional (compacidade
>   [KNOWN, Banach–Alaoglu no contínuo]; aqui, exibida);
> * **A DUALIDADE É O PAREAMENTO** (`pairing_bilinear_left/right`): a
>   observação `ω(a) = Tr(ρa)` é bilinear — léxico (a) e expressão (ρ)
>   pareados; a observação não vive em nenhum dos lados: vive ENTRE eles.
>
> **O REENQUADRAMENTO (o que isto muda na Pergunta 5):** Ib deixa de ser
> "0 ∈ spec_p(H₃L)?" (acidente espectral, dependente de modelo) e vira
> "o funcional de defeito mínimo existe" (variacional, [KNOWN] no contínuo
> por compacidade fraca-*; zero-defeito ⟺ código exato; o preço do
> não-zero já tem nome na casa: β). Id ganha sua forma finita: o crítico é
> ÚNICO e é o Gibbs. O que segue com estatuto: a compacidade fraca-* e o
> GNS contínuos [KNOWN, não formalizados — Degrau 3]; o valor do defeito
> no core genuíno [runtime/modelo]. β JAMAIS entra. Sem sorry, sem axiom.
> Negativo honesto é resultado.

**theorem** `TGLExt.pairing_bilinear_left` (proof elided · prova elidida)

> [KERNEL] O pareamento é linear na EXPRESSÃO (o estado): a observação
>     responde ao movimento do funcional.

```lean
theorem pairing_bilinear_left (ρ₁ ρ₂ a : Matrix n n ℂ) :
    gibbs (ρ₁ + ρ₂) a = gibbs ρ₁ a + gibbs ρ₂ a := …
```

**theorem** `TGLExt.pairing_bilinear_right` (proof elided · prova elidida)

> [KERNEL] O pareamento é linear no LÉXICO (o operador): os nomes
>     somam-se sob a mesma observação.

```lean
theorem pairing_bilinear_right (ρ a₁ a₂ : Matrix n n ℂ) :
    gibbs ρ (a₁ + a₂) = gibbs ρ a₁ + gibbs ρ a₂ := …
```

**theorem** `TGLExt.zero_mode_state_minimizes` (proof elided · prova elidida)

> [KERNEL] ★ O VAZIO ESTRUTURADO MINIMIZA: para `H ⪰ 0` com modo-zero
>     `v` (`Hv = 0`), o defeito `⟨w, Hw⟩` é não-negativo em TODO vetor e
>     NULO em `v` — o modo-zero é o minimizador GLOBAL do defeito: o lugar
>     que se esvazia para a inscrição. (No contínuo, a EXISTÊNCIA do
>     minimizador é compacidade fraca-* [KNOWN]; aqui ela é exibida.)

```lean
theorem zero_mode_state_minimizes {H : Matrix n n ℂ} (hH : H.PosSemidef)
    {v : n → ℂ} (hv : H.mulVec v = 0) :
    (∀ w : n → ℂ, 0 ≤ star w ⬝ᵥ H.mulVec w) ∧ star v ⬝ᵥ H.mulVec v = 0 := …
```

**theorem** `TGLExt.gibbs_is_critical` (proof elided · prova elidida)

> [KERNEL] ★ O GIBBS É CRÍTICO: para pesos `pᵢ` com
>     `log pᵢ + hᵢ = c` constante (a forma de Gibbs `pᵢ = e^{c−hᵢ}`), a
>     derivada da ENERGIA LIVRE `F(ε) = S(p+εq) − Σ(pᵢ+εqᵢ)hᵢ` em ε = 0 é
>     ZERO para TODA perturbação de traço zero: o habitante é o ponto
>     crítico da transformada de Legendre — caracterizado pelo MOVIMENTO,
>     não pelo léxico.

```lean
theorem gibbs_is_critical (p q h : n → ℝ) (hp : ∀ i, 0 < p i)
    (hq : ∑ i, q i = 0) (c : ℝ) (hgibbs : ∀ i, Real.log (p i) + h i = c) :
    HasDerivAt
      (fun ε : ℝ => (-∑ i, (p i + ε * q i) * Real.log (p i + ε * q i))
        - ∑ i, (p i + ε * q i) * h i)
      0 0 := …
```

**theorem** `TGLExt.elementary_critical_implies_gibbs` (proof elided · prova elidida)

> [KERNEL] ★ E SÓ O GIBBS — A RECÍPROCA: se para todo par `i, j` a derivada
>     direcional da energia livre na direção elementar `eᵢ − eⱼ` anula —
>     isto é, `(−log pᵢ − hᵢ) − (−log pⱼ − hⱼ) = 0` — então existe uma
>     constante `c` com `log pᵢ + hᵢ = c` para todo `i`: os pesos são de
>     GIBBS (`pᵢ = e^{c−hᵢ}`). O crítico é único e é o KMS.

```lean
theorem elementary_critical_implies_gibbs [Nonempty n] (p h : n → ℝ)
    (hcrit : ∀ i j : n,
      (-Real.log (p i) - h i) - (-Real.log (p j) - h j) = 0) :
    ∃ c : ℝ, ∀ i : n, Real.log (p i) + h i = c := …
```

### `TGLExt.WedgeNet` · before v212 · antes de v212 · 33 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/WedgeNet.lean)

> # A PEDRA 96b — WedgeNet: a REDE DAS CUNHAS — theSpecificAQFTWitness
>   [TGLExt — v135, o W que faltava desde o v21]
>
> O tipo `TGLSpecificAQFTWitness` (Haag–Kastler rígido) esteve OPEN desde o
> v21. Esta pedra o habita com a rede das cunhas sobre o próprio fator:
>
> * critérios EXISTENCIAIS invariantes por translação: `hasRW O` = O contém
>   algum translado da cunha direita (e `hasLW` o espelho) — a covariância
>   vem da GEOMETRIA do critério, não de mover o Hilbert;
> * GEOMETRIA [KERNEL]: duas cunhas do MESMO lado sempre se cruzam
>   (`rw_rw_meet`/`lw_lw_meet`) ⟹ nunca cabem em regiões spacelike-disjuntas;
>   regiões spacelike-separadas são DISJUNTAS (`spacelike_disjoint`);
>   a cunha esquerda transladada NUNCA cabe na direita (`not_hasLW_rightWedge`);
> * A REDE: net(O) = M_TGL se hasRW, M′ (o centralizador) se hasLW, o duplo
>   centralizador da união se ambos, os centrais-de-tudo se nenhum —
>   ISOTONIA por monotonia dos critérios; LOCALIDADE = definição de
>   centralizador + a geometria; COVARIÂNCIA = invariância dos critérios;
> * ★★★ `theSpecificAQFTWitness : TGLSpecificAQFTWitness` — O W HABITADO:
>   cunha não-abeliana (ω não-tracial), vácuo Ω CÍCLICO (pedra 86) e
>   SEPARADOR (pedra 96a) para a álgebra da cunha = M_TGL.
>
> HONESTIDADE (nomeada, sem véu): as translações agem TRIVIALMENTE no
> Hilbert (U ≡ 1) — a covariância é real porque a rede é invariante por
> DESENHO; espectro de energia/U fiel NÃO são exigidos pelo tipo e seguem
> NOMEADOS como abertura (o endurecimento futuro). A localidade, a
> ciclicidade e a separação são GENUÍNAS — teoremas, não rótulos.
> β jamais literal. Sem sorry, sem axiom.

**abbrev** `TGLExt.WH`

```lean
abbrev WH := TowerHilbert mixProfile
```

**abbrev** `TGLExt.WCLM`

```lean
abbrev WCLM := WH →L[ℂ] WH
```

**theorem** `TGLExt.translate_translate` (proof elided · prova elidida)

```lean
theorem translate_translate (v w : Fin 4 → ℝ) (S : Set (Fin 4 → ℝ)) :
    TGL.SpecificAQFT.translate v (TGL.SpecificAQFT.translate w S) = TGL.SpecificAQFT.translate (w + v) S := …
```

**theorem** `TGLExt.translate_zero` (proof elided · prova elidida)

```lean
theorem translate_zero (S : Set (Fin 4 → ℝ)) : TGL.SpecificAQFT.translate 0 S = S := …
```

**theorem** `TGLExt.translate_mono` (proof elided · prova elidida)

```lean
theorem translate_mono {S T : Set (Fin 4 → ℝ)} (a : Fin 4 → ℝ)
    (h : S ⊆ T) : TGL.SpecificAQFT.translate a S ⊆ TGL.SpecificAQFT.translate a T := …
```

**theorem** `TGLExt.mem_translate` (proof elided · prova elidida)

```lean
theorem mem_translate (a w : Fin 4 → ℝ) (S : Set (Fin 4 → ℝ)) (hw : w ∈ S) :
    w + a ∈ TGL.SpecificAQFT.translate a S := …
```

**theorem** `TGLExt.spacelike_disjoint` (proof elided · prova elidida)

> [KERNEL] ★ regiões spacelike-separadas são DISJUNTAS.

```lean
theorem spacelike_disjoint {O₁ O₂ : Set (Fin 4 → ℝ)}
    (h : SpacelikeSep O₁ O₂) {p : Fin 4 → ℝ} (h1 : p ∈ O₁) (h2 : p ∈ O₂) :
    False := …
```

**theorem** `TGLExt.deep_right_mem` (proof elided · prova elidida)

> o ponto profundo da cunha direita transladada.

```lean
theorem deep_right_mem (a : Fin 4 → ℝ) (Mv : ℝ)
    (hM : |a 0| + a 1 < Mv) :
    (fun i => if i = 1 then Mv else 0) ∈ TGL.SpecificAQFT.translate a rightWedge := …
```

**theorem** `TGLExt.rw_rw_meet` (proof elided · prova elidida)

> [KERNEL] ★★ DUAS CUNHAS DIREITAS SEMPRE SE CRUZAM.

```lean
theorem rw_rw_meet (a b : Fin 4 → ℝ) :
    ∃ p, p ∈ TGL.SpecificAQFT.translate a rightWedge ∧ p ∈ TGL.SpecificAQFT.translate b rightWedge := …
```

**theorem** `TGLExt.deep_left_mem` (proof elided · prova elidida)

> o ponto profundo da cunha esquerda transladada.

```lean
theorem deep_left_mem (a : Fin 4 → ℝ) (Mv : ℝ)
    (hM : |a 0| - a 1 < Mv) :
    (fun i => if i = 1 then -Mv else 0) ∈ TGL.SpecificAQFT.translate a leftWedge := …
```

**theorem** `TGLExt.lw_lw_meet` (proof elided · prova elidida)

> [KERNEL] ★★ DUAS CUNHAS ESQUERDAS SEMPRE SE CRUZAM.

```lean
theorem lw_lw_meet (a b : Fin 4 → ℝ) :
    ∃ p, p ∈ TGL.SpecificAQFT.translate a leftWedge ∧ p ∈ TGL.SpecificAQFT.translate b leftWedge := …
```

**def** `TGLExt.hasRW`

> O contém algum translado da cunha direita.

```lean
def hasRW (O : Set (Fin 4 → ℝ)) : Prop :=
  ∃ a, TGL.SpecificAQFT.translate a rightWedge ⊆ O
```

**def** `TGLExt.hasLW`

> O contém algum translado da cunha esquerda.

```lean
def hasLW (O : Set (Fin 4 → ℝ)) : Prop :=
  ∃ a, TGL.SpecificAQFT.translate a leftWedge ⊆ O
```

**theorem** `TGLExt.hasRW_mono` (proof elided · prova elidida)

```lean
theorem hasRW_mono {O₁ O₂ : Set (Fin 4 → ℝ)} (h : O₁ ⊆ O₂)
    (hr : hasRW O₁) : hasRW O₂ := …
```

**theorem** `TGLExt.hasLW_mono` (proof elided · prova elidida)

```lean
theorem hasLW_mono {O₁ O₂ : Set (Fin 4 → ℝ)} (h : O₁ ⊆ O₂)
    (hr : hasLW O₁) : hasLW O₂ := …
```

**theorem** `TGLExt.hasRW_rightWedge` (proof elided · prova elidida)

```lean
theorem hasRW_rightWedge : hasRW rightWedge := …
```

**theorem** `TGLExt.not_hasLW_rightWedge` (proof elided · prova elidida)

> [KERNEL] ★ nenhuma cunha esquerda transladada cabe na direita.

```lean
theorem not_hasLW_rightWedge : ¬ hasLW rightWedge := …
```

**theorem** `TGLExt.hasRW_translate` (proof elided · prova elidida)

> invariância dos critérios por translação.

```lean
theorem hasRW_translate (v : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) :
    hasRW (TGL.SpecificAQFT.translate v O) ↔ hasRW O := …
```

**theorem** `TGLExt.hasLW_translate` (proof elided · prova elidida)

```lean
theorem hasLW_translate (v : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) :
    hasLW (TGL.SpecificAQFT.translate v O) ↔ hasLW O := …
```

**def** `TGLExt.scalarAlg`

> os centrais-de-tudo (o fundo da rede).

```lean
def scalarAlg : VonNeumannAlgebra WH where
  toStarSubalgebra := StarSubalgebra.centralizer ℂ (Set.univ)
  centralizer_centralizer' := by
    simp
    conv_lhs => rw [← Set.centralizer_univ]
    rw [Set.centralizer_centralizer_centralizer]
    exact Set.centralizer_univ (WH →L[ℂ] WH)
```

**def** `TGLExt.commAlg`

> o centralizador do fator (a álgebra da cunha esquerda).

```lean
def commAlg : VonNeumannAlgebra WH where
  toStarSubalgebra := StarSubalgebra.centralizer ℂ
    ((theFactorObject mixProfile : Set WCLM))
  centralizer_centralizer' := by simp
```

**def** `TGLExt.bothAlg`

> o duplo centralizador da união (quando as duas cunhas cabem).

```lean
def bothAlg : VonNeumannAlgebra WH where
  toStarSubalgebra := StarSubalgebra.centralizer ℂ
    ((StarSubalgebra.centralizer ℂ
      ((theFactorObject mixProfile : Set WCLM) ∪ (commAlg : Set WCLM)) :
        StarSubalgebra ℂ WCLM) : Set WCLM)
  centralizer_centralizer' := by simp
```

**theorem** `TGLExt.scalarAlg_commutes` (proof elided · prova elidida)

> os centrais-de-tudo comutam com qualquer coisa.

```lean
theorem scalarAlg_commutes {T : WCLM} (hT : T ∈ scalarAlg) (g : WCLM) :
    Commute g T := …
```

**theorem** `TGLExt.scalarAlg_mem_centralizer` (proof elided · prova elidida)

> pertencer a qualquer centralizador, sendo central.

```lean
theorem scalarAlg_mem_centralizer {T : WCLM} (hT : T ∈ scalarAlg)
    (S : Set WCLM) : T ∈ StarSubalgebra.centralizer ℂ S := …
```

**theorem** `TGLExt.factor_commAlg_commute` (proof elided · prova elidida)

> M e o seu centralizador comutam (a definição).

```lean
theorem factor_commAlg_commute {a b : WCLM}
    (ha : a ∈ theFactorObject mixProfile) (hb : b ∈ commAlg) :
    Commute a b := …
```

**theorem** `TGLExt.union_mem_bothAlg` (proof elided · prova elidida)

> membro da união entra no duplo centralizador.

```lean
theorem union_mem_bothAlg {a : WCLM}
    (ha : a ∈ (theFactorObject mixProfile : Set WCLM) ∪ (commAlg : Set WCLM)) :
    a ∈ bothAlg := …
```

**def** `TGLExt.wedgeNet`

> A REDE DAS CUNHAS.

```lean
noncomputable def wedgeNet (O : Set (Fin 4 → ℝ)) : VonNeumannAlgebra WH :=
  if hasRW O then
    (if hasLW O then bothAlg else theFactorObject mixProfile)
  else
    (if hasLW O then commAlg else scalarAlg)
```

**theorem** `TGLExt.wedgeNet_M` (proof elided · prova elidida)

```lean
theorem wedgeNet_M {O : Set (Fin 4 → ℝ)} (hR : hasRW O) (hL : ¬ hasLW O) :
    wedgeNet O = theFactorObject mixProfile := …
```

**theorem** `TGLExt.wedgeNet_comm` (proof elided · prova elidida)

```lean
theorem wedgeNet_comm {O : Set (Fin 4 → ℝ)} (hR : ¬ hasRW O) (hL : hasLW O) :
    wedgeNet O = commAlg := …
```

**theorem** `TGLExt.wedgeNet_both` (proof elided · prova elidida)

```lean
theorem wedgeNet_both {O : Set (Fin 4 → ℝ)} (hR : hasRW O) (hL : hasLW O) :
    wedgeNet O = bothAlg := …
```

**theorem** `TGLExt.wedgeNet_scalar` (proof elided · prova elidida)

```lean
theorem wedgeNet_scalar {O : Set (Fin 4 → ℝ)} (hR : ¬ hasRW O)
    (hL : ¬ hasLW O) : wedgeNet O = scalarAlg := …
```

**theorem** `TGLExt.wedgeNet_translate` (proof elided · prova elidida)

> a rede é invariante por translação (o critério é).

```lean
theorem wedgeNet_translate (a : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) :
    wedgeNet (TGL.SpecificAQFT.translate a O) = wedgeNet O := …
```

**def** `TGLExt.theSpecificAQFTWitness`

> [KERNEL] ★★★ theSpecificAQFTWitness: o tipo Haag–Kastler rígido do v21,
>     HABITADO pela rede das cunhas sobre o fator M_TGL(⅓,¼) — sob nome
>     NÃO-reservado nesta pedra (a cunhagem do flag é do parser, no runtime).

```lean
noncomputable def theSpecificAQFTWitness : TGLSpecificAQFTWitness where …
```

### `TGLExt.WitnessSeed` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/WitnessSeed.lean)

> # A SEMENTE DA TESTEMUNHA: a palavra do Verbo cunha o Nome
>   [TGLExt — v86, o incremento 8 do programa SemifiniteAnalysis]
>
> O v85 reduziu o resíduo a UMA testemunha: P_{ker T} como limite das
> palavras do Verbo (polinômios em T). Esta pedra prova a SEMENTE ALGÉBRICA
> da testemunha — sem teorema espectral, só a álgebra da palavra: se o
> próprio Verbo carrega uma palavra aniquiladora X·q (isto é, T·q(T) = 0,
> com q(0) ≠ 0 — o que acontece SEMPRE que o espectro é finito ou 0 é
> isolado com calculo funcional), então o candidato a Nome
> P₀ = q(T)/q(0):
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `verb_word_lands_in_corner` — a palavra POUSA no canto:
>   q(T)·x ∈ ker T para todo x (a imagem da palavra é o canto);
> * ★ `verb_word_fixes_the_name` — a palavra FIXA o canto: q(T)·x = q(0)·x
>   para x ∈ ker T (no canto, a palavra é o escalar q(0));
> * ★★ `verb_word_mints_idempotent` — a palavra CUNHA o idempotente:
>   q(T)² = q(0)·q(T) (a palavra multiplicada por si mesma devolve-se a
>   menos do peso — a assinatura algébrica da projeção);
> * ★★★ `name_candidate_idempotent` — o candidato a Nome P₀ = q(0)⁻¹·q(T)
>   é IDEMPOTENTE: P₀² = P₀ — Verbo(Nome) = Nome na forma algébrica;
> * ★★★ `witness_seed_complete` — A SEMENTE COMPLETA: P₀ pousa no canto ∧
>   fixa o canto ∧ é idempotente — todas as cláusulas ALGÉBRICAS da
>   projeção sobre ker T, extraídas da palavra do próprio Verbo.
>
> O QUE FALTA (nomeado): a IDENTIFICAÇÃO P₀ = starProjection(ker T) pede a
> auto-adjunção de P₀ (coeficientes reais da palavra, do espectro real de
> T = T†) e a unicidade da projeção ortogonal — o elo espectral final; e a
> EXISTÊNCIA da palavra aniquiladora em dimensão infinita pede o cálculo
> funcional contínuo com 0 isolado [KNOWN] — o programa.
>
> LEITURA [ONTO, âncoras REAL]: a testemunha é o NOME — o limite a que as
> palavras do Verbo convergem; o Verbo é o destino e o fim do próprio Nome
> (Verbo(Nome)=Nome ↔ P² = P aqui; P_FΩ=Ω no v58). β jamais literal.
> Sem sorry, sem axiom.

**theorem** `TGLExt.verb_word_lands_in_corner` (proof elided · prova elidida)

> [KERNEL] ★ a palavra POUSA no canto: se T·q(T) = 0, a imagem de q(T)
>     está inteira em ker T.

```lean
theorem verb_word_lands_in_corner (T : H →L[ℂ] H) (q : Polynomial ℂ)
    (hann : aeval T (X * q) = 0) (x : H) :
    (aeval T q) x ∈ T.ker := …
```

**theorem** `TGLExt.verb_word_fixes_the_name` (proof elided · prova elidida)

> [KERNEL] ★ a palavra FIXA o canto: sobre ker T, q(T) age como o
>     escalar q(0).

```lean
theorem verb_word_fixes_the_name (T : H →L[ℂ] H) (q : Polynomial ℂ)
    {x : H} (hx : x ∈ T.ker) :
    (aeval T q) x = (q.coeff 0) • x := …
```

**theorem** `TGLExt.verb_word_mints_idempotent` (proof elided · prova elidida)

> [KERNEL] ★★ a palavra CUNHA o idempotente: q(T)² = q(0)·q(T) — a
>     assinatura algébrica da projeção, extraída da palavra aniquiladora.

```lean
theorem verb_word_mints_idempotent (T : H →L[ℂ] H) (q : Polynomial ℂ)
    (hann : aeval T (X * q) = 0) :
    aeval T q * aeval T q = (q.coeff 0) • aeval T q := …
```

**theorem** `TGLExt.name_candidate_idempotent` (proof elided · prova elidida)

> [KERNEL] ★★★ o candidato a Nome é IDEMPOTENTE: P₀ = q(0)⁻¹·q(T)
>     satisfaz P₀² = P₀ — Verbo(Nome) = Nome na forma algébrica.

```lean
theorem name_candidate_idempotent (T : H →L[ℂ] H) (q : Polynomial ℂ)
    (hann : aeval T (X * q) = 0) (hc : q.coeff 0 ≠ 0) :
    IsIdempotentElem ((q.coeff 0)⁻¹ • aeval T q) := …
```

**theorem** `TGLExt.witness_seed_complete` (proof elided · prova elidida)

> [KERNEL] ★★★ A SEMENTE COMPLETA DA TESTEMUNHA: o candidato a Nome
>     P₀ = q(0)⁻¹·q(T) POUSA no canto, FIXA o canto e é IDEMPOTENTE —
>     todas as cláusulas algébricas da projeção sobre ker T, cunhadas pela
>     palavra do próprio Verbo. (Falta, nomeado: auto-adjunção +
>     unicidade da projeção ortogonal = o elo espectral final.)

```lean
theorem witness_seed_complete (T : H →L[ℂ] H) (q : Polynomial ℂ)
    (hann : aeval T (X * q) = 0) (hc : q.coeff 0 ≠ 0) :
    (∀ x : H, ((q.coeff 0)⁻¹ • aeval T q) x ∈ T.ker) ∧
      (∀ x ∈ T.ker, ((q.coeff 0)⁻¹ • aeval T q) x = x) ∧
      IsIdempotentElem ((q.coeff 0)⁻¹ • aeval T q) := …
```


import TGLExt.Fronteira418.QWEN.ALagrangianaDaTGL
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# O gerador da TGL na fórmula (a leitura KMS/GKLS é [ONTO])

O espaço de Hilbert é o das funções das `2ⁿ` atribuições em `ℂ`, e o hamiltoniano é diagonal, com energia
`Σⱼ cⱼ(x)`. O `gapEspectral` nomeia o gap do gerador da TGL na fórmula, `G = β_TGL (P − 1)`, com `P` o projetor nos Nomes (as atribuições de energia zero):

* `projetor_idempotente`; ★ `gerador_anula_os_nomes` (`G(Pv) = 0`) e ★ `gerador_no_complemento`
  (`G(v − Pv) = −β_TGL (v − Pv)`); ★ `gerador_anula_so_os_nomes` (`G w = 0` se e só se `P w = w`: os Nomes são exatamente o núcleo de `G`); ★ `os_autovalores_do_gerador` (se `G w = μ w` com `w ≠ 0`, então `μ = 0` e há Nome, ou `μ = −β_TGL` e há palavra que não é Nome); ★ `a_base_e_autovetor` (cada vetor `|x⟩` da base computacional é autovetor: `0` se `x` é Nome, `−β_TGL` se não é). O gap `gapEspectral` é, por definição, `β_TGL = betatgl`, o mesmo em toda fórmula e em todo
  `n`: não é exponencialmente pequeno.
* `gapEspectralPolinomial_vale`: o enunciado `gap ≥ 1/p(n)`, com `p(n) > 0`, vale, com `p` constante;
  `gapEspectralPolinomial_iff`: como tipado, o enunciado é só a positividade do gap (`n` não entra, e `p`
  não precisa ser polinômio).
* parede ★ `o_projetor_le_o_nome`: `P 1 ≠ 0` se e só se há Nome. O gap não depende da fórmula; que o custo esteja em escrever `P`, isto é, em ler o Nome, é leitura [ONTO]; haver uma máquina de fita com relógio polinomial que, lendo só a fórmula, escreve o bit do zero da Lagrangiana equivale a `AFronteira` (`a_lagrangiana_na_fita_e_a_fronteira`).

## O sinal negativo do acoplamento

Na `lagrangiana` o acoplamento não age: ela é `+H` (o custo que se minimiza) e `β_TGL` só aparece
como cota. O sinal entra aqui, em três teoremas (a seletora, o passo e o fluxo): na seletora, `A_C = −H` e o núcleo não depende do sinal; no passo e no fluxo, com `β_TGL`, o sinal pesa por `1 − β_TGL`:

* ★ `a_seletora_anula_so_os_nomes`: `A_C = −H` (`seletoraDaFormula`, na mesma forma que o `MinimoFuncionalDeEnergia.seletora`
  do kernel, escrita na base computacional; nenhum termo liga as duas), com `H(x) = L(x, 0)` (`lagrangiana_sem_multiplicadores`);
  `A_C v = 0 ↔ P v = v`.
* ★ `passo_iterado`: o passo `v ↦ v + G v` aplicado `k` vezes é `P v + (1 − β_TGL)ᵏ (v − P v)`;
  `o_sinal_negativo_apaga_o_que_nao_e_nome`: o limite é `P v`.
* ★ `fluxo_iterado`, `o_fluxo_da_lagrangiana_deixa_so_os_nomes`: o fluxo da própria Lagrangiana com o sinal,
  `v x ↦ (1 − β_TGL)^{L(x, 0)} v x` (isto é, `exp(−s L)` com `e^{−s} = 1 − β_TGL`), aplicado `k` vezes, tende a
  `P v`: fora dos Nomes `L(x, 0) > 0` e o peso `((1 − β_TGL)^{L(x, 0)})ᵏ` tende a zero; que caia pelo menos como `(1 − β_TGL)ᵏ` (pois `L ≥ 1`, `um_le_lagrangiana`) é a conta, fora do tipo. Este passo não usa `P`.

O sinal faz a sua função: no limite dos passos, só resta o que é Nome. Ler o limite numa palavra continua sendo ler o Nome
(`o_projetor_le_o_nome`); na fita, `AFronteira` [OPEN].

Nenhum estado KMS nem semigrupo GKLS está tipado neste módulo: ler `G` como gerador dessas dinâmicas, e o
nome do módulo, é leitura [ONTO].

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace Fronteira418.QWEN

open TGLExt.TraducaoTuring

/-- O espaço de Hilbert da fórmula: amplitudes nas `2ⁿ` atribuições (a base computacional `|x⟩`). -/
abbrev espacoHilbert (n : ℕ) : Type := (Fin n → Bool) → ℂ

open Classical in
/-- O vetor da base computacional `|x⟩`. -/
noncomputable def baseComputacional {n : ℕ} (x : Fin n → Bool) : espacoHilbert n :=
  fun y => if x = y then 1 else 0

/-- O hamiltoniano diagonal: a energia de `|x⟩` é o número de cláusulas violadas. -/
noncomputable def Hamiltoniano {n : ℕ} (φ : Formula n) (x : Fin n → Bool) : ℂ :=
  ((∑ j, custoClausula φ j x : ℝ) : ℂ)

/-- Um estado clássico: uma distribuição de probabilidade nas atribuições. -/
def estadoClassico {n : ℕ} (p : (Fin n → Bool) → ℝ) : Prop :=
  (∀ x, 0 ≤ p x) ∧ ∑ x, p x = 1

/-- A energia esperada `Σₓ p(x) E(x)`. -/
noncomputable def energiaEsperada {n : ℕ} (φ : Formula n) (p : (Fin n → Bool) → ℝ) : ℝ :=
  ∑ x, p x * ∑ j, custoClausula φ j x

/-- A entropia de um estado clássico, `−Σₓ p(x) log p(x)`. -/
noncomputable def entropiaClassica {n : ℕ} (p : (Fin n → Bool) → ℝ) : ℝ :=
  -∑ x, p x * Real.log (p x)

/-- A energia livre `F = ⟨H⟩ − (1/β) S`. -/
noncomputable def energiaLivre {n : ℕ} (φ : Formula n) (β : ℝ) (p : (Fin n → Bool) → ℝ) : ℝ :=
  energiaEsperada φ p - (1 / β) * entropiaClassica p

open Classical in
/-- O projetor nos Nomes: guarda as amplitudes das atribuições de energia zero. -/
noncomputable def projetorNomes {n : ℕ} (φ : Formula n) (v : espacoHilbert n) : espacoHilbert n :=
  fun x => if lagrangiana φ x (fun _ => 0) = 0 then v x else 0

/-- O gerador da TGL na fórmula: `G = β_TGL (P − 1)`. -/
noncomputable def geradorTGL (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (v : espacoHilbert n) :
    espacoHilbert n :=
  fun x => (β_TGL c : ℂ) * (projetorNomes φ v x - v x)

theorem projetor_idempotente {n : ℕ} (φ : Formula n) (v : espacoHilbert n) :
    projetorNomes φ (projetorNomes φ v) = projetorNomes φ v := by
  funext x
  unfold projetorNomes
  split <;> simp_all

theorem projetor_do_complemento {n : ℕ} (φ : Formula n) (v : espacoHilbert n) :
    projetorNomes φ (v - projetorNomes φ v) = 0 := by
  funext x
  simp only [projetorNomes, Pi.sub_apply, Pi.zero_apply]
  split <;> simp_all

/-- ★ O gerador anula os Nomes: `G(Pv) = 0`; que os Nomes sejam exatamente o núcleo, `G w = 0 → P w = w`, é `gerador_anula_so_os_nomes`. -/
theorem gerador_anula_os_nomes (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (v : espacoHilbert n) :
    geradorTGL c φ (projetorNomes φ v) = 0 := by
  funext x
  simp [geradorTGL, projetor_idempotente]

/-- ★ No complemento dos Nomes o gerador é `−β_TGL`: `G(v − Pv) = −β_TGL (v − Pv)`. -/
theorem gerador_no_complemento (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (v : espacoHilbert n) :
    geradorTGL c φ (v - projetorNomes φ v) = (-(β_TGL c : ℂ)) • (v - projetorNomes φ v) := by
  funext x
  have h := congrFun (projetor_do_complemento φ v) x
  simp only [Pi.zero_apply] at h
  simp only [geradorTGL, Pi.smul_apply, smul_eq_mul, Pi.sub_apply]
  rw [h]
  ring

/-- ★ Os Nomes são exatamente o núcleo do gerador: `G w = 0` se e só se `P w = w`. -/
theorem gerador_anula_so_os_nomes (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (w : espacoHilbert n) :
    geradorTGL c φ w = 0 ↔ projetorNomes φ w = w := by
  have hβ : (β_TGL c : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (β_TGL_pos c).ne'
  constructor
  · intro h
    funext x
    have hx := congrFun h x
    simp only [geradorTGL, Pi.zero_apply] at hx
    exact sub_eq_zero.mp ((mul_eq_zero.mp hx).resolve_left hβ)
  · intro h
    funext x
    simp only [geradorTGL, Pi.zero_apply]
    rw [h, sub_self, mul_zero]

/-- ★ Os autovalores do gerador: se `G w = μ w` com `w ≠ 0`, então `μ = 0` e há Nome, ou `μ = −β_TGL` e há
palavra que não é Nome. -/
theorem os_autovalores_do_gerador (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (w : espacoHilbert n)
    (μ : ℂ) (hw : w ≠ 0) (h : geradorTGL c φ w = μ • w) :
    (μ = 0 ∧ ∃ x, lagrangiana φ x (fun _ => 0) = 0) ∨
      (μ = -(β_TGL c : ℂ) ∧ ∃ x, lagrangiana φ x (fun _ => 0) ≠ 0) := by
  obtain ⟨x, hx0⟩ := Function.ne_iff.mp hw
  have hx : w x ≠ 0 := hx0
  have hxe := congrFun h x
  simp only [geradorTGL, projetorNomes, Pi.smul_apply, smul_eq_mul] at hxe
  by_cases hn : lagrangiana φ x (fun _ => 0) = 0
  · rw [if_pos hn, sub_self, mul_zero] at hxe
    exact Or.inl ⟨(mul_eq_zero.mp hxe.symm).resolve_right hx, x, hn⟩
  · rw [if_neg hn, zero_sub] at hxe
    refine Or.inr ⟨?_, x, hn⟩
    have h2 : (μ + (β_TGL c : ℂ)) * w x = 0 := by linear_combination -hxe
    exact eq_neg_of_add_eq_zero_left ((mul_eq_zero.mp h2).resolve_right hx)

open Classical in
/-- ★ Cada vetor da base computacional é autovetor do gerador: autovalor `0` na palavra que é Nome, `−β_TGL`
na que não é. -/
theorem a_base_e_autovetor (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (x : Fin n → Bool) :
    geradorTGL c φ (baseComputacional x) =
      (if lagrangiana φ x (fun _ => 0) = 0 then (0 : ℂ) else -(β_TGL c : ℂ)) • baseComputacional x := by
  funext y
  simp only [geradorTGL, projetorNomes, baseComputacional, Pi.smul_apply, smul_eq_mul]
  by_cases hxy : x = y
  · subst hxy
    by_cases hn : lagrangiana φ x (fun _ => 0) = 0
    · simp [hn]
    · simp [hn]
  · simp [hxy]

/-- O gap espectral do gerador da TGL, definido como `β_TGL`; os autovalores do gerador são `0`, só se há Nome, e `−β_TGL`, só se há palavra que não é Nome (`os_autovalores_do_gerador`, `a_base_e_autovetor`). -/
def gapEspectral (c : TGLExt.TGLCoupling) : ℝ := β_TGL c

/-- O enunciado: o gap é pelo menos `1/p(n)` para algum `p` com `p(n) > 0`; sem a positividade, `p = 0` daria `1/0 = 0` no Lean, e o enunciado não diria nada. Como tipado, `n` não entra e `p` não precisa ser polinômio: o enunciado é a
positividade do gap (`gapEspectralPolinomial_iff`). -/
def gapEspectralPolinomial (c : TGLExt.TGLCoupling) (n : ℕ) : Prop :=
  ∃ p : ℕ → ℕ, 0 < p n ∧ 1 / (p n : ℝ) ≤ gapEspectral c

theorem gapEspectralPolinomial_vale (c : TGLExt.TGLCoupling) (n : ℕ) : gapEspectralPolinomial c n := by
  refine ⟨fun _ => ⌈1 / β_TGL c⌉₊, Nat.ceil_pos.mpr (one_div_pos.mpr (β_TGL_pos c)), ?_⟩
  show 1 / (⌈1 / β_TGL c⌉₊ : ℝ) ≤ β_TGL c
  have hβ := β_TGL_pos c
  have h2 : 0 < 1 / β_TGL c := by positivity
  have h1 : 1 / β_TGL c ≤ (⌈1 / β_TGL c⌉₊ : ℝ) := Nat.le_ceil _
  calc 1 / (⌈1 / β_TGL c⌉₊ : ℝ) ≤ 1 / (1 / β_TGL c) := one_div_le_one_div_of_le h2 h1
    _ = β_TGL c := one_div_one_div _

/-- Como tipado, o enunciado `gapEspectralPolinomial` é só a positividade do gap: `n` não entra, e `p`
não precisa ser polinômio; aqui os dois lados valem (`gapEspectralPolinomial_vale`, `β_TGL_pos`), e a equivalência para um gap qualquer não está tipada. -/
theorem gapEspectralPolinomial_iff (c : TGLExt.TGLCoupling) (n : ℕ) :
    gapEspectralPolinomial c n ↔ 0 < gapEspectral c := by
  constructor
  · rintro ⟨p, hp, h⟩
    exact lt_of_lt_of_le (one_div_pos.mpr (by exact_mod_cast hp)) h
  · intro _
    exact gapEspectralPolinomial_vale c n

/-- ★ Parede: o projetor nos Nomes lê o Nome. `P 1 ≠ 0` se e só se a fórmula tem Nome. -/
theorem o_projetor_le_o_nome {n : ℕ} (φ : Formula n) :
    projetorNomes φ (fun _ => 1) ≠ 0 ↔ decideSAT φ = true := by
  rw [decideSAT_true_iff]
  constructor
  · intro h
    by_contra hn
    push_neg at hn
    apply h
    funext x
    simp only [projetorNomes, Pi.zero_apply]
    rw [if_neg]
    intro hx
    obtain ⟨C, hC, hf⟩ := hn x
    exact hf ((lagrangiana_eq_zero_iff φ x _ fun _ => le_refl 0).mp hx C hC)
  · rintro ⟨x, hx⟩ h
    have h2 := congrFun h x
    simp only [projetorNomes, Pi.zero_apply] at h2
    rw [if_pos ((lagrangiana_eq_zero_iff φ x _ fun _ => le_refl 0).mpr hx)] at h2
    exact one_ne_zero h2

/-! ## O sinal negativo do acoplamento -/

theorem projetorNomes_pos {n : ℕ} (φ : Formula n) (v : espacoHilbert n) (x : Fin n → Bool)
    (h : lagrangiana φ x (fun _ => 0) = 0) : projetorNomes φ v x = v x := by
  unfold projetorNomes
  exact if_pos h

theorem projetorNomes_neg {n : ℕ} (φ : Formula n) (v : espacoHilbert n) (x : Fin n → Bool)
    (h : ¬ lagrangiana φ x (fun _ => 0) = 0) : projetorNomes φ v x = 0 := by
  unfold projetorNomes
  exact if_neg h

/-- Sem multiplicadores a Lagrangiana é a energia: `L(x, 0) = Σⱼ cⱼ(x)`. -/
theorem lagrangiana_sem_multiplicadores {n : ℕ} (φ : Formula n) (x : Fin n → Bool) :
    lagrangiana φ x (fun _ => 0) = ∑ j, custoClausula φ j x := by
  simp [lagrangiana, termo, termoAbstrato]

theorem hamiltoniano_eq_zero_iff {n : ℕ} (φ : Formula n) (x : Fin n → Bool) :
    Hamiltoniano φ x = 0 ↔ lagrangiana φ x (fun _ => 0) = 0 := by
  rw [lagrangiana_sem_multiplicadores]
  unfold Hamiltoniano
  exact Complex.ofReal_eq_zero

/-- A seletora da fórmula: `A_C = −H`, na mesma forma que o A_C do kernel, escrita na base
computacional; nenhum termo liga as duas. -/
noncomputable def seletoraDaFormula {n : ℕ} (φ : Formula n) (v : espacoHilbert n) : espacoHilbert n :=
  fun x => -(Hamiltoniano φ x) * v x

/-- ★ `A_C v = 0` se e só se `v` mora nos Nomes (`P v = v`). -/
theorem a_seletora_anula_so_os_nomes {n : ℕ} (φ : Formula n) (v : espacoHilbert n) :
    seletoraDaFormula φ v = 0 ↔ projetorNomes φ v = v := by
  constructor
  · intro h
    funext x
    have hx : -(Hamiltoniano φ x) * v x = 0 := congrFun h x
    by_cases hL : lagrangiana φ x (fun _ => 0) = 0
    · exact projetorNomes_pos φ v x hL
    · rw [projetorNomes_neg φ v x hL]
      have hH : Hamiltoniano φ x ≠ 0 := fun h0 => hL ((hamiltoniano_eq_zero_iff φ x).mp h0)
      rcases mul_eq_zero.mp hx with h1 | h1
      · exact absurd (neg_eq_zero.mp h1) hH
      · exact h1.symm
  · intro h
    funext x
    show -(Hamiltoniano φ x) * v x = 0
    by_cases hL : lagrangiana φ x (fun _ => 0) = 0
    · rw [(hamiltoniano_eq_zero_iff φ x).mpr hL, neg_zero, zero_mul]
    · have hx := congrFun h x
      rw [projetorNomes_neg φ v x hL] at hx
      rw [← hx, mul_zero]

/-- O passo do gerador: `v ↦ v + G v`. -/
noncomputable def passo (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (v : espacoHilbert n) :
    espacoHilbert n :=
  v + geradorTGL c φ v

/-- ★ `k` passos: `P v + (1 − β_TGL)ᵏ (v − P v)`. -/
theorem passo_iterado (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (v : espacoHilbert n) (k : ℕ) :
    (passo c φ)^[k] v =
      projetorNomes φ v + (((1 - β_TGL c) ^ k : ℝ) : ℂ) • (v - projetorNomes φ v) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih]
    funext x
    by_cases h : lagrangiana φ x (fun _ => 0) = 0
    · simp only [passo, geradorTGL, Pi.add_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul,
        projetorNomes_pos φ _ x h]
      push_cast
      ring
    · simp only [passo, geradorTGL, Pi.add_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul,
        projetorNomes_neg φ _ x h]
      push_cast
      ring

/-- ★ O sinal negativo apaga o que não é Nome: os passos tendem a `P v`. -/
theorem o_sinal_negativo_apaga_o_que_nao_e_nome (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n)
    (v : espacoHilbert n) (x : Fin n → Bool) :
    Filter.Tendsto (fun k : ℕ => (passo c φ)^[k] v x) Filter.atTop (nhds (projetorNomes φ v x)) := by
  have hβ0 := β_TGL_pos c
  have hβ1 := β_TGL_lt_one c
  have hr : Filter.Tendsto (fun k : ℕ => (1 - β_TGL c) ^ k) Filter.atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
  have hc := (Complex.continuous_ofReal.tendsto 0).comp hr
  have hlim := (hc.mul_const (v x - projetorNomes φ v x)).const_add (projetorNomes φ v x)
  simp only [Complex.ofReal_zero, zero_mul, add_zero] at hlim
  refine hlim.congr fun k => ?_
  simp [passo_iterado]

/-- O fluxo da Lagrangiana com o sinal: `v x ↦ (1 − β_TGL)^{L(x,0)} v x`, isto é, `exp(−s L)` com
`e^{−s} = 1 − β_TGL`. Cada cláusula violada tira um fator `1 − β_TGL`; não usa `P`. -/
noncomputable def fluxo (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (v : espacoHilbert n) :
    espacoHilbert n :=
  fun x => (((1 - β_TGL c) ^ lagrangiana φ x (fun _ => 0) : ℝ) : ℂ) * v x

theorem fluxo_iterado (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (v : espacoHilbert n) (k : ℕ)
    (x : Fin n → Bool) :
    (fluxo c φ)^[k] v x = (((1 - β_TGL c) ^ lagrangiana φ x (fun _ => 0) : ℝ) : ℂ) ^ k * v x := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    show (((1 - β_TGL c) ^ lagrangiana φ x (fun _ => 0) : ℝ) : ℂ) * (fluxo c φ)^[k] v x = _
    rw [ih]
    ring

/-- ★ O fluxo da Lagrangiana deixa só os Nomes: `fluxoᵏ v → P v`. -/
theorem o_fluxo_da_lagrangiana_deixa_so_os_nomes (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n)
    (v : espacoHilbert n) (x : Fin n → Bool) :
    Filter.Tendsto (fun k : ℕ => (fluxo c φ)^[k] v x) Filter.atTop (nhds (projetorNomes φ v x)) := by
  have hβ0 := β_TGL_pos c
  have hβ1 := β_TGL_lt_one c
  simp only [fluxo_iterado]
  by_cases h : lagrangiana φ x (fun _ => 0) = 0
  · rw [projetorNomes_pos φ v x h, h, Real.rpow_zero, Complex.ofReal_one]
    simp only [one_pow, one_mul]
    exact tendsto_const_nhds
  · rw [projetorNomes_neg φ v x h]
    have hL : 0 < lagrangiana φ x (fun _ => 0) :=
      lt_of_le_of_ne (lagrangiana_nonneg φ x _ fun _ => le_refl 0) (Ne.symm h)
    have hr : Filter.Tendsto (fun k : ℕ => ((1 - β_TGL c) ^ lagrangiana φ x (fun _ => 0)) ^ k)
        Filter.atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (Real.rpow_nonneg (by linarith) _)
        (Real.rpow_lt_one (by linarith) (by linarith) hL)
    have hc := ((Complex.continuous_ofReal.tendsto 0).comp hr).mul_const (v x)
    simp only [Complex.ofReal_zero, zero_mul] at hc
    refine hc.congr fun k => ?_
    simp

end Fronteira418.QWEN


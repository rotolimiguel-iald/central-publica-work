import TGLExt.Fronteira418.QWEN.TiposBase
import TGLExt.Fronteira418.QWEN.ConstantesTGL
import TGLExt.SimCompleta
import TGLExt.CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

/-!
# A Lagrangiana da TGL para SAT (QWEN, 20/12/2026), ligada à fórmula e à fita

Reescrita do `ALagrangianaDaTGL.lean` do Qwen com a integração no kernel. Correções de base:

* no original, a fórmula `φ` e as cláusulas `clauses : Fin m → Clause n` eram variáveis independentes, e
  então nenhum enunciado ligava a Lagrangiana a `decideSAT φ`; aqui as cláusulas são as de `φ`
  (`φ.get j`, `m = φ.length`);
* `λ` é palavra reservada do Lean 4: os multiplicadores chamam-se `μ`;
* `β_TGL` é o `betatgl` do acoplamento (`ConstantesTGL`), não um `sorry` com axiomas.

## O que fica provado

* `custoClausula φ j x ∈ {0, 1}`; `lagrangiana φ x μ = Σⱼ cⱼ(x)(1 + μⱼ cⱼ(x))`; `CondicoesKKT`.
* ★ `teoremaDoGap c φ`: com Nome há par KKT de resíduo zero; sem Nome, para todo `x` e todo `μ ≥ 0`,
  `β_TGL c ≤ L`. Mais forte: `o_gap_e_um` (sem Nome, `1 ≤ L`, para toda fórmula, uniforme). O gap não
  é o problema: o problema é o mínimo em `x`.
* `convergenciaDoDual c φ` [o enunciado do Qwen, provado]: com Nome, para todo `k` há `(x, μ)` com
  `L < β_TGL c + 1/(k+1)`. O enunciado é existencial e não conta iterações.
* O dual `dual φ μ = min_x L(x, μ)`: `dual_com_nome` (com Nome, `dual = 0` para todo `μ ≥ 0`),
  `dual_sem_nome` (sem Nome, `dual(t,…,t) ≥ 1 + t`), parede `sem_nome_o_dual_nao_tem_otimo` e
  `com_nome_todo_multiplicador_e_otimo`: o dual não tem multiplicador ótimo que sirva de certificado;
  ele só carrega o bit `dual(0) = 0`.
* ★ `ponteComDecideSAT φ`: `dual φ 0 = 0 ↔ decideSAT φ = true`. Parede
  `ponteComDecideSAT_enunciado_original_falha`: o enunciado do Qwen (cota polinomial de `Σ μ` nos pares
  KKT ↔ Nome) é falso em `[[x₀]]`, porque as condições KKT deixam livres os multiplicadores das cláusulas
  satisfeitas (`kkt_no_nome`). Pelo mesmo motivo, `conjecturaCotaPolinomial_falsa`.
* `eusounadaEresiduoZero φ`: `(∃ x μ, KKT ∧ L = 0) ↔ decideSAT φ = true`; `eusounada_ida`; parede
  `eusounadaEresiduoZero_enunciado_original_falha` (para todo par KKT, `L = 0 ↔ Nome` é falso: `x = 0`,
  `μ = 0` em `[[x₀]]`).
* `atualiza_no_dominio`, `atualiza_parado_no_nome`: o passo do gradiente projetado fica em `μ ≥ 0` e
  para no Nome.
* ★★ `a_lagrangiana_na_fita_e_a_fronteira`: na fita, o bit «a Lagrangiana tem zero»
  (`zeroDaLagrangiana`) é `decideSAT` (`zeroDaLagrangiana_eq_decideSAT`), então uma TM2 polinomial que o
  escreva existe se e só se `AFronteira`.

## A Lagrangiana como escrita (definição do operador, 20/12)

O operador: «Lagrangiana = processo de escrita; porque conjuga o verbo lendo o nome da palavra», «a escrita
em prazo polinomial na fita», «não existe máquina sem leitor». A definição fica tipada e o que se constrói
sobre ela:

* `AEscrita`: o tipo das TM2 com relógio polinomial que, lendo só a fórmula, escrevem o bit «a Lagrangiana
  tem zero». A definição existe (é um tipo); `a_escrita_e_a_fronteira`: ter um habitante ⇔ `AFronteira`.
* ★ `a_escrita_com_o_leitor_e_polinomial`: com o leitor na fita (a palavra ao lado da fórmula), a escrita
  `escritaComLeitor` é uma TM2 polinomial (a verificadora `SimTM2.verificacao_tm2_polinomial`).
* ★ `o_leitor_existe`: para toda fórmula há um leitor que torna a escrita certa (`leitorClassico`, o Nome
  quando há Nome).
* ★★ `a_escrita_do_leitor_fecha`: se uma TM2 polinomial escreve, da fórmula, a fórmula com um leitor certo,
  então `AEscrita` tem habitante (composição de máquinas, `TM2ComputableInPolyTime.comp_scratch`).

A parede exata: o leitor existe para cada fórmula (teorema), e a escrita com ele é polinomial (teorema); o que
segue [OPEN] é a máquina polinomial que escreve o leitor a partir da fórmula, a troca de «para toda fórmula
há leitor» por «há uma máquina que escreve o leitor de toda fórmula».

`AFronteira` segue [OPEN]. Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace Fronteira418.QWEN

open TGLExt.TraducaoTuring TGLExt.APonteAoTM2

/-! ## O termo de uma cláusula -/

/-- O termo abstrato `v(1 + μ v)` de uma cláusula com violação `v`. -/
def termoAbstrato (v μ : ℝ) : ℝ := v * (1 + μ * v)

theorem termoAbstrato_nonneg {v μ : ℝ} (hv : v = 0 ∨ v = 1) (hμ : 0 ≤ μ) : 0 ≤ termoAbstrato v μ := by
  unfold termoAbstrato
  rcases hv with h | h <;> rw [h] <;> nlinarith

theorem termoAbstrato_eq_zero_iff {v μ : ℝ} (hv : v = 0 ∨ v = 1) (hμ : 0 ≤ μ) :
    termoAbstrato v μ = 0 ↔ v = 0 := by
  unfold termoAbstrato
  rcases hv with h | h <;> rw [h]
  · simp
  · constructor
    · intro h1
      exfalso
      nlinarith
    · intro h1
      exfalso
      norm_num at h1

theorem termoAbstrato_um (μ : ℝ) : termoAbstrato 1 μ = 1 + μ := by
  unfold termoAbstrato
  ring

/-! ## A violação de uma cláusula na casa -/

/-- A violação da cláusula em `x`: `1 − max dos literais`; 0 se satisfeita, 1 se violada. -/
noncomputable def violacao {n : ℕ} (C : Clause n) (x : Fin n → Bool) : ℝ := 1 - Clause.maxLiteral C x

theorem violacao_eq_zero_iff {n : ℕ} (C : Clause n) (x : Fin n → Bool) :
    violacao C x = 0 ↔ satisfeita C x = true := by
  unfold violacao Clause.maxLiteral
  split
  · next h => exact ⟨fun _ => h, fun _ => by norm_num⟩
  · next h => exact ⟨fun h0 => absurd h0 (by norm_num), fun h1 => absurd h1 h⟩

theorem violacao_eq_one_iff {n : ℕ} (C : Clause n) (x : Fin n → Bool) :
    violacao C x = 1 ↔ satisfeita C x = false := by
  unfold violacao Clause.maxLiteral
  split
  · next h =>
    refine ⟨fun h0 => absurd h0 (by norm_num), fun h1 => ?_⟩
    rw [h] at h1
    exact absurd h1 (by decide)
  · next h => exact ⟨fun _ => by simpa using h, fun _ => by norm_num⟩

theorem violacao_mem {n : ℕ} (C : Clause n) (x : Fin n → Bool) :
    violacao C x = 0 ∨ violacao C x = 1 := by
  unfold violacao Clause.maxLiteral
  split <;> norm_num

/-! ## A Lagrangiana -/

/-- A violação da cláusula `j` de `φ` em `x`. -/
noncomputable def custoClausula {n : ℕ} (φ : Formula n) (j : Fin φ.length) (x : Fin n → Bool) : ℝ :=
  violacao (φ.get j) x

theorem custoClausula_mem {n : ℕ} (φ : Formula n) (j : Fin φ.length) (x : Fin n → Bool) :
    custoClausula φ j x = 0 ∨ custoClausula φ j x = 1 :=
  violacao_mem _ _

theorem custoClausula_naoNegativo {n : ℕ} (φ : Formula n) (j : Fin φ.length) (x : Fin n → Bool) :
    0 ≤ custoClausula φ j x := by
  rcases custoClausula_mem φ j x with h | h
  · rw [h]
  · rw [h]
    norm_num

/-- O termo da cláusula `j`: `cⱼ(x)(1 + μⱼ cⱼ(x))`. -/
noncomputable def termo {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ)
    (j : Fin φ.length) : ℝ :=
  termoAbstrato (custoClausula φ j x) (μ j)

/-- A Lagrangiana `L_f(x, μ) = Σⱼ cⱼ(x)(1 + μⱼ cⱼ(x))`. -/
noncomputable def lagrangiana {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ) : ℝ :=
  ∑ j, termo φ x μ j

/-- O domínio dos multiplicadores: `μ ≥ 0`. -/
def dominioMultiplicadores {n : ℕ} (φ : Formula n) : Set (Fin φ.length → ℝ) := {μ | ∀ j, 0 ≤ μ j}

theorem mem_dominio {n : ℕ} (φ : Formula n) (μ : Fin φ.length → ℝ) :
    μ ∈ dominioMultiplicadores φ ↔ ∀ j, 0 ≤ μ j := Iff.rfl

/-- As condições KKT: complementaridade, viabilidade primal e dual. -/
structure CondicoesKKT {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ) : Prop where
  complementaridade : ∀ j, μ j * custoClausula φ j x = 0
  viabilidadePrimal : ∀ j, 0 ≤ custoClausula φ j x
  viabilidadeDual : ∀ j, 0 ≤ μ j

theorem termo_nonneg {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ)
    (j : Fin φ.length) (hμ : 0 ≤ μ j) : 0 ≤ termo φ x μ j :=
  termoAbstrato_nonneg (custoClausula_mem φ j x) hμ

theorem lagrangiana_nonneg {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ)
    (hμ : ∀ j, 0 ≤ μ j) : 0 ≤ lagrangiana φ x μ :=
  Finset.sum_nonneg fun j _ => termo_nonneg φ x μ j (hμ j)

theorem termo_le_lagrangiana {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ)
    (hμ : ∀ j, 0 ≤ μ j) (j : Fin φ.length) : termo φ x μ j ≤ lagrangiana φ x μ := by
  unfold lagrangiana
  exact Finset.single_le_sum (f := termo φ x μ) (fun k _ => termo_nonneg φ x μ k (hμ k))
    (Finset.mem_univ j)

/-- O resíduo zero é o Nome na atribuição: `L = 0` se e só se `x` satisfaz toda cláusula. -/
theorem lagrangiana_eq_zero_iff {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ)
    (hμ : ∀ j, 0 ≤ μ j) : lagrangiana φ x μ = 0 ↔ ∀ C ∈ φ, satisfeita C x = true := by
  unfold lagrangiana
  rw [Finset.sum_eq_zero_iff_of_nonneg fun j _ => termo_nonneg φ x μ j (hμ j)]
  constructor
  · intro h C hC
    obtain ⟨j, rfl⟩ := List.mem_iff_get.mp hC
    exact (violacao_eq_zero_iff _ _).mp
      ((termoAbstrato_eq_zero_iff (custoClausula_mem φ j x) (hμ j)).mp (h j (Finset.mem_univ j)))
  · intro h j _
    exact (termoAbstrato_eq_zero_iff (custoClausula_mem φ j x) (hμ j)).mpr
      ((violacao_eq_zero_iff _ _).mpr (h _ (List.get_mem φ j)))

/-- Uma cláusula violada põe a Lagrangiana em pelo menos `1`. -/
theorem um_le_lagrangiana {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ)
    (hμ : ∀ j, 0 ≤ μ j) (hC : ∃ C ∈ φ, satisfeita C x = false) : 1 ≤ lagrangiana φ x μ := by
  obtain ⟨C, hC, hf⟩ := hC
  obtain ⟨j, rfl⟩ := List.mem_iff_get.mp hC
  have hj : custoClausula φ j x = 1 := (violacao_eq_one_iff _ _).mpr hf
  have hle := termo_le_lagrangiana φ x μ hμ j
  have ht : termo φ x μ j = 1 + μ j := by
    unfold termo
    rw [hj]
    exact termoAbstrato_um (μ j)
  have hμj := hμ j
  linarith

/-! ## KKT -/

/-- Com `μ = 0`, todo `x` cumpre as condições KKT. -/
theorem kkt_zero {n : ℕ} (φ : Formula n) (x : Fin n → Bool) : CondicoesKKT φ x (fun _ => 0) where
  complementaridade := fun _ => zero_mul _
  viabilidadePrimal := fun j => custoClausula_naoNegativo φ j x
  viabilidadeDual := fun _ => le_refl 0

/-- Parede: numa atribuição que satisfaz toda cláusula, TODO `μ ≥ 0` cumpre as condições KKT. As
condições KKT não fixam os multiplicadores. -/
theorem kkt_no_nome {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ)
    (hx : ∀ C ∈ φ, satisfeita C x = true) (hμ : ∀ j, 0 ≤ μ j) : CondicoesKKT φ x μ where
  complementaridade := fun j => by
    have h0 : custoClausula φ j x = 0 := (violacao_eq_zero_iff _ _).mpr (hx _ (List.get_mem φ j))
    rw [h0, mul_zero]
  viabilidadePrimal := fun j => custoClausula_naoNegativo φ j x
  viabilidadeDual := hμ

theorem com_nome_ha_kkt_de_residuo_zero {n : ℕ} (φ : Formula n) (h : decideSAT φ = true) :
    ∃ (x : Fin n → Bool) (μ : Fin φ.length → ℝ), CondicoesKKT φ x μ ∧ lagrangiana φ x μ = 0 := by
  obtain ⟨x, hx⟩ := (decideSAT_true_iff φ).mp h
  exact ⟨x, fun _ => 0, kkt_zero φ x, (lagrangiana_eq_zero_iff φ x _ fun _ => le_refl 0).mpr hx⟩

/-! ## O gap -/

/-- Sem Nome, a Lagrangiana vale pelo menos `1` em todo `x` e todo `μ ≥ 0`: o gap é `1`, uniforme em
toda fórmula. -/
theorem o_gap_e_um {n : ℕ} (φ : Formula n) (h : decideSAT φ = false) (x : Fin n → Bool)
    (μ : Fin φ.length → ℝ) (hμ : μ ∈ dominioMultiplicadores φ) : 1 ≤ lagrangiana φ x μ :=
  um_le_lagrangiana φ x μ ((mem_dominio φ μ).mp hμ) ((decideSAT_false_iff φ).mp h x)

/-- ★ O teorema do gap, com `β_TGL = betatgl` do acoplamento. -/
theorem teoremaDoGap (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) :
    (decideSAT φ = true → ∃ (x : Fin n → Bool) (μ : Fin φ.length → ℝ),
      CondicoesKKT φ x μ ∧ lagrangiana φ x μ = 0) ∧
    (decideSAT φ = false → ∀ (x : Fin n → Bool) (μ : Fin φ.length → ℝ),
      μ ∈ dominioMultiplicadores φ → β_TGL c ≤ lagrangiana φ x μ) := by
  refine ⟨com_nome_ha_kkt_de_residuo_zero φ, fun h x μ hμ => ?_⟩
  have h1 := o_gap_e_um φ h x μ hμ
  have h2 := β_TGL_lt_one c
  linarith

/-! ## O passo dos multiplicadores e a convergência -/

/-- O passo do gradiente projetado: `μⱼ ← max(0, μⱼ + α cⱼ(x))`. -/
noncomputable def atualizaMultiplicadores {n : ℕ} (φ : Formula n) (α : ℝ) (x : Fin n → Bool)
    (μ : Fin φ.length → ℝ) : Fin φ.length → ℝ :=
  fun j => max 0 (μ j + α * custoClausula φ j x)

theorem atualiza_no_dominio {n : ℕ} (φ : Formula n) (α : ℝ) (x : Fin n → Bool) (μ : Fin φ.length → ℝ) :
    atualizaMultiplicadores φ α x μ ∈ dominioMultiplicadores φ :=
  (mem_dominio φ _).mpr fun _ => le_max_left _ _

/-- No Nome o passo para: os multiplicadores não mudam. -/
theorem atualiza_parado_no_nome {n : ℕ} (φ : Formula n) (α : ℝ) (x : Fin n → Bool)
    (μ : Fin φ.length → ℝ) (hx : ∀ C ∈ φ, satisfeita C x = true) (hμ : ∀ j, 0 ≤ μ j) :
    atualizaMultiplicadores φ α x μ = μ := by
  funext j
  have h0 : custoClausula φ j x = 0 := (violacao_eq_zero_iff _ _).mpr (hx _ (List.get_mem φ j))
  unfold atualizaMultiplicadores
  rw [h0, mul_zero, add_zero]
  exact max_eq_right (hμ j)

/-- O enunciado do Qwen, provado: com Nome, para todo `k` há `(x, μ)` com `L < β_TGL + 1/(k+1)`. É
existencial: não conta iterações do passo. -/
theorem convergenciaDoDual (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (h_sat : decideSAT φ = true) :
    ∃ K : ℕ, ∀ k ≥ K, ∃ (x : Fin n → Bool) (μ : Fin φ.length → ℝ),
      lagrangiana φ x μ < β_TGL c + 1 / ((k : ℝ) + 1) := by
  obtain ⟨x, hx⟩ := (decideSAT_true_iff φ).mp h_sat
  refine ⟨0, fun k _ => ⟨x, fun _ => 0, ?_⟩⟩
  rw [(lagrangiana_eq_zero_iff φ x _ fun _ => le_refl 0).mpr hx]
  have h1 : (0 : ℝ) < 1 / ((k : ℝ) + 1) := by positivity
  have h2 := β_TGL_pos c
  linarith

/-! ## O dual -/

/-- A função dual: o mínimo da Lagrangiana sobre as `2ⁿ` atribuições. -/
noncomputable def dual {n : ℕ} (φ : Formula n) (μ : Fin φ.length → ℝ) : ℝ :=
  Finset.univ.inf' Finset.univ_nonempty fun x : Fin n → Bool => lagrangiana φ x μ

theorem dual_le {n : ℕ} (φ : Formula n) (μ : Fin φ.length → ℝ) (x : Fin n → Bool) :
    dual φ μ ≤ lagrangiana φ x μ := by
  unfold dual
  exact Finset.inf'_le _ (Finset.mem_univ x)

theorem le_dual_iff {n : ℕ} (φ : Formula n) (μ : Fin φ.length → ℝ) (a : ℝ) :
    a ≤ dual φ μ ↔ ∀ x : Fin n → Bool, a ≤ lagrangiana φ x μ := by
  unfold dual
  rw [Finset.le_inf'_iff]
  simp

/-- Com Nome, o dual é zero em todo `μ ≥ 0`. -/
theorem dual_com_nome {n : ℕ} (φ : Formula n) (h : decideSAT φ = true) (μ : Fin φ.length → ℝ)
    (hμ : ∀ j, 0 ≤ μ j) : dual φ μ = 0 := by
  obtain ⟨x, hx⟩ := (decideSAT_true_iff φ).mp h
  apply le_antisymm
  · have h1 := dual_le φ μ x
    rw [(lagrangiana_eq_zero_iff φ x μ hμ).mpr hx] at h1
    exact h1
  · exact (le_dual_iff φ μ 0).mpr fun y => lagrangiana_nonneg φ y μ hμ

/-- Sem Nome, o dual nos multiplicadores constantes `t ≥ 0` vale pelo menos `1 + t`. -/
theorem dual_sem_nome {n : ℕ} (φ : Formula n) (h : decideSAT φ = false) (t : ℝ) (ht : 0 ≤ t) :
    1 + t ≤ dual φ (fun _ => t) := by
  apply (le_dual_iff φ _ _).mpr
  intro x
  obtain ⟨C, hC, hf⟩ := (decideSAT_false_iff φ).mp h x
  obtain ⟨j, rfl⟩ := List.mem_iff_get.mp hC
  have hj : custoClausula φ j x = 1 := (violacao_eq_one_iff _ _).mpr hf
  have hle := termo_le_lagrangiana φ x (fun _ => t) (fun _ => ht) j
  have ht' : termo φ x (fun _ => t) j = 1 + t := by
    unfold termo
    rw [hj]
    exact termoAbstrato_um t
  linarith

/-- Parede: sem Nome, o dual não tem máximo em `μ ≥ 0` (cresce sem cota). -/
theorem sem_nome_o_dual_nao_tem_otimo {n : ℕ} (φ : Formula n) (h : decideSAT φ = false) :
    ¬ ∃ μ : Fin φ.length → ℝ, (∀ j, 0 ≤ μ j) ∧
      ∀ ν : Fin φ.length → ℝ, (∀ j, 0 ≤ ν j) → dual φ ν ≤ dual φ μ := by
  rintro ⟨μ, hμ, hmax⟩
  have h0 : 0 ≤ dual φ μ := (le_dual_iff φ μ 0).mpr fun x => lagrangiana_nonneg φ x μ hμ
  have h1 := dual_sem_nome φ h (dual φ μ) h0
  have h2 := hmax (fun _ => dual φ μ) fun _ => h0
  linarith

/-- Parede: com Nome, todo `μ ≥ 0` é ótimo no dual (o dual é constante zero). -/
theorem com_nome_todo_multiplicador_e_otimo {n : ℕ} (φ : Formula n) (h : decideSAT φ = true)
    (μ ν : Fin φ.length → ℝ) (hμ : ∀ j, 0 ≤ μ j) (hν : ∀ j, 0 ≤ ν j) : dual φ ν ≤ dual φ μ := by
  rw [dual_com_nome φ h μ hμ, dual_com_nome φ h ν hν]

/-! ## A ponte com `decideSAT` -/

/-- ★ A ponte: o zero do dual em `μ = 0` é o bit da fronteira. -/
theorem ponteComDecideSAT {n : ℕ} (φ : Formula n) : dual φ (fun _ => 0) = 0 ↔ decideSAT φ = true := by
  constructor
  · intro h
    by_contra hs
    have hf : decideSAT φ = false := by simpa using hs
    have h1 := dual_sem_nome φ hf 0 (le_refl 0)
    linarith
  · intro h
    exact dual_com_nome φ h _ fun _ => le_refl 0

/-- O exemplo mínimo: uma cláusula com um literal positivo, `[[x₀]]`. -/
def formulaUnitaria : Formula 1 := [[⟨0, true⟩]]

theorem formulaUnitaria_satisfeita : ∀ C ∈ formulaUnitaria, satisfeita C (fun _ => true) = true := by
  intro C hC
  simp only [formulaUnitaria, List.mem_singleton] at hC
  subst hC
  decide

theorem formulaUnitaria_tem_nome : decideSAT formulaUnitaria = true :=
  (decideSAT_true_iff _).mpr ⟨fun _ => true, formulaUnitaria_satisfeita⟩

/-- Parede: o enunciado original do Qwen para `ponteComDecideSAT` é falso. Em `[[x₀]]` há Nome, mas a soma
dos multiplicadores nos pares KKT não tem cota. -/
theorem ponteComDecideSAT_enunciado_original_falha :
    ¬ ((∃ poly : ℕ → ℕ, ∀ (x : Fin 1 → Bool) (μ : Fin formulaUnitaria.length → ℝ),
        CondicoesKKT formulaUnitaria x μ →
          (∑ j, μ j) ≤ ((poly (1 + formulaUnitaria.length) : ℕ) : ℝ)) ↔
      decideSAT formulaUnitaria = true) := by
  intro h
  obtain ⟨p, hp⟩ := h.mpr formulaUnitaria_tem_nome
  have hk := hp (fun _ => true) (fun _ => ((p (1 + formulaUnitaria.length) : ℕ) : ℝ) + 1)
    (kkt_no_nome formulaUnitaria _ _ formulaUnitaria_satisfeita fun _ => by positivity)
  simp [formulaUnitaria] at hk
  linarith

/-- A conjectura da cota polinomial (de `ConstantesTGL`), com a condição de otimalidade escrita: as
condições KKT. -/
def ConjecturaCotaPolinomial : Prop :=
  ∃ p : ℕ → ℕ, ∀ (n : ℕ) (φ : Formula n), decideSAT φ = true →
    ∀ (x : Fin n → Bool) (μ : Fin φ.length → ℝ), CondicoesKKT φ x μ →
      CotaIntegralDaRenuncia μ ≤ ((p (n + φ.length) : ℕ) : ℝ)

/-- Parede: assim enunciada, a conjectura é falsa (as condições KKT não fixam `μ`). -/
theorem conjecturaCotaPolinomial_falsa : ¬ ConjecturaCotaPolinomial := by
  rintro ⟨p, hp⟩
  have hk := hp 1 formulaUnitaria formulaUnitaria_tem_nome (fun _ => true)
    (fun _ => ((p (1 + formulaUnitaria.length) : ℕ) : ℝ) + 1)
    (kkt_no_nome formulaUnitaria _ _ formulaUnitaria_satisfeita fun _ => by positivity)
  simp [CotaIntegralDaRenuncia, formulaUnitaria] at hk
  linarith

/-! ## «Eu sou nada» e o resíduo zero -/

theorem eusounada_ida {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ)
    (hkkt : CondicoesKKT φ x μ) (h : lagrangiana φ x μ = 0) : decideSAT φ = true :=
  (decideSAT_true_iff φ).mpr ⟨x, (lagrangiana_eq_zero_iff φ x μ hkkt.viabilidadeDual).mp h⟩

/-- O resíduo zero num par KKT existe se e só se há Nome. -/
theorem eusounadaEresiduoZero {n : ℕ} (φ : Formula n) :
    (∃ (x : Fin n → Bool) (μ : Fin φ.length → ℝ), CondicoesKKT φ x μ ∧ lagrangiana φ x μ = 0) ↔
      decideSAT φ = true :=
  ⟨fun ⟨x, μ, hkkt, h⟩ => eusounada_ida φ x μ hkkt h, com_nome_ha_kkt_de_residuo_zero φ⟩

/-- Parede: o enunciado original (para todo par KKT, `L = 0 ↔ Nome`) é falso. -/
theorem eusounadaEresiduoZero_enunciado_original_falha :
    ¬ ∀ (x : Fin 1 → Bool) (μ : Fin formulaUnitaria.length → ℝ),
      CondicoesKKT formulaUnitaria x μ →
        (lagrangiana formulaUnitaria x μ = 0 ↔ decideSAT formulaUnitaria = true) := by
  intro h
  have h0 := (h (fun _ => false) (fun _ => 0) (kkt_zero _ _)).mpr formulaUnitaria_tem_nome
  have h1 := um_le_lagrangiana formulaUnitaria (fun _ => false) (fun _ => 0) (fun _ => le_refl 0)
    ⟨[⟨0, true⟩], by simp [formulaUnitaria], by decide⟩
  linarith

/-! ## A Lagrangiana na fita -/

/-- A violação de uma cláusula da fita nos bits `bs`. -/
noncomputable def violacaoNaFita (C : List (ℕ × Bool)) (bs : List Bool) : ℝ :=
  if (C.any fun p => (bs[p.1]? == some p.2)) = true then 0 else 1

theorem violacaoNaFita_mem (C : List (ℕ × Bool)) (bs : List Bool) :
    violacaoNaFita C bs = 0 ∨ violacaoNaFita C bs = 1 := by
  unfold violacaoNaFita
  split <;> norm_num

theorem violacaoNaFita_eq_zero_iff (C : List (ℕ × Bool)) (bs : List Bool) :
    violacaoNaFita C bs = 0 ↔ (C.any fun p => (bs[p.1]? == some p.2)) = true := by
  unfold violacaoNaFita
  split
  · next h => exact ⟨fun _ => h, fun _ => rfl⟩
  · next h => exact ⟨fun h0 => absurd h0 one_ne_zero, fun h1 => absurd h1 h⟩

/-- A Lagrangiana da fórmula escrita na fita. -/
noncomputable def lagrangianaNaFita (f : List (List (ℕ × Bool))) (bs : List Bool)
    (μ : Fin f.length → ℝ) : ℝ :=
  ∑ j, termoAbstrato (violacaoNaFita (f.get j) bs) (μ j)

theorem lagrangianaNaFita_eq_zero_iff (f : List (List (ℕ × Bool))) (bs : List Bool)
    (μ : Fin f.length → ℝ) (hμ : ∀ j, 0 ≤ μ j) :
    lagrangianaNaFita f bs μ = 0 ↔ verificaNaFita f bs = true := by
  unfold lagrangianaNaFita verificaNaFita
  rw [Finset.sum_eq_zero_iff_of_nonneg fun j _ => termoAbstrato_nonneg (violacaoNaFita_mem _ _) (hμ j),
    List.all_eq_true]
  constructor
  · intro h C hC
    obtain ⟨j, rfl⟩ := List.mem_iff_get.mp hC
    exact (violacaoNaFita_eq_zero_iff _ _).mp
      ((termoAbstrato_eq_zero_iff (violacaoNaFita_mem _ _) (hμ j)).mp (h j (Finset.mem_univ j)))
  · intro h j _
    exact (termoAbstrato_eq_zero_iff (violacaoNaFita_mem _ _) (hμ j)).mpr
      ((violacaoNaFita_eq_zero_iff _ _).mpr (h _ (List.get_mem f j)))

open Classical in
/-- O bit que a fita deve escrever: a Lagrangiana da fórmula tem zero (com `μ = 0`). -/
noncomputable def zeroDaLagrangiana (f : List (List (ℕ × Bool))) : Bool :=
  decide (∃ bs : List Bool, lagrangianaNaFita f bs (fun _ => 0) = 0)

theorem zeroDaLagrangiana_eq_decideSAT :
    zeroDaLagrangiana = TGLExt.AFronteiraNaLinguaClassica.decideSAT := by
  funext f
  unfold zeroDaLagrangiana TGLExt.AFronteiraNaLinguaClassica.decideSAT
    TGLExt.AFronteiraNaLinguaClassica.satisfazivel
  apply decide_eq_decide.mpr
  exact ⟨fun ⟨bs, h⟩ => ⟨bs, (lagrangianaNaFita_eq_zero_iff f bs _ fun _ => le_refl 0).mp h⟩,
    fun ⟨bs, h⟩ => ⟨bs, (lagrangianaNaFita_eq_zero_iff f bs _ fun _ => le_refl 0).mpr h⟩⟩

/-- ★★ A Lagrangiana na fita é a fronteira: uma TM2 polinomial que escreva o bit «a Lagrangiana tem zero»
existe se e só se `AFronteira`. -/
theorem a_lagrangiana_na_fita_e_a_fronteira :
    Nonempty (Turing.TM2ComputableInPolyTime TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula
      codificaSaida zeroDaLagrangiana) ↔ TGLExt.AFronteiraNaLinguaClassica.AFronteira := by
  rw [zeroDaLagrangiana_eq_decideSAT]
  exact Iff.rfl

/-! ## A Lagrangiana como escrita -/

open Classical in
/-- A escrita com o leitor: lendo a fórmula e a palavra `bs`, o bit «a Lagrangiana zera em `bs`». -/
noncomputable def escritaComLeitor (p : List (List (ℕ × Bool)) × List Bool) : Bool :=
  decide (lagrangianaNaFita p.1 p.2 (fun _ => 0) = 0)

theorem escritaComLeitor_eq : escritaComLeitor = fun p => verificaNaFita p.1 p.2 := by
  funext p
  apply Bool.eq_iff_iff.mpr
  unfold escritaComLeitor
  simp only [decide_eq_true_eq]
  exact lagrangianaNaFita_eq_zero_iff p.1 p.2 _ fun _ => le_refl 0

/-- ★ Com o leitor na fita, a escrita da Lagrangiana é uma TM2 polinomial. -/
theorem a_escrita_com_o_leitor_e_polinomial :
    Nonempty (Turing.TM2ComputableInPolyTime codificaEntrada codificaSaida escritaComLeitor) := by
  rw [escritaComLeitor_eq]
  exact TGLExt.SimTM2.verificacao_tm2_polinomial

/-- A Lagrangiana como escrita (definição do operador): as TM2 com relógio polinomial que, lendo só a
fórmula, escrevem o bit «a Lagrangiana tem zero». -/
noncomputable def AEscrita :=
  Turing.TM2ComputableInPolyTime TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula codificaSaida
    zeroDaLagrangiana

/-- Um habitante de `AEscrita` existe se e só se `AFronteira`. -/
theorem a_escrita_e_a_fronteira : Nonempty AEscrita ↔ TGLExt.AFronteiraNaLinguaClassica.AFronteira :=
  a_lagrangiana_na_fita_e_a_fronteira

/-- Um leitor certo dá a escrita certa: se o leitor acha um Nome sempre que há Nome, a escrita com ele é
`decideSAT`. -/
theorem verifica_do_leitor_certo (leitor : List (List (ℕ × Bool)) → List Bool)
    (certo : ∀ f, TGLExt.AFronteiraNaLinguaClassica.satisfazivel f → verificaNaFita f (leitor f) = true)
    (f : List (List (ℕ × Bool))) :
    verificaNaFita f (leitor f) = TGLExt.AFronteiraNaLinguaClassica.decideSAT f := by
  apply Bool.eq_iff_iff.mpr
  unfold TGLExt.AFronteiraNaLinguaClassica.decideSAT
  simp only [decide_eq_true_eq]
  constructor
  · intro hv
    exact ⟨leitor f, hv⟩
  · intro h
    exact certo f h

open Classical in
/-- O leitor: o Nome quando há Nome, a palavra vazia quando não há. -/
noncomputable def leitorClassico (f : List (List (ℕ × Bool))) : List Bool :=
  if h : TGLExt.AFronteiraNaLinguaClassica.satisfazivel f then Classical.choose h else []

theorem leitorClassico_certo (f : List (List (ℕ × Bool)))
    (h : TGLExt.AFronteiraNaLinguaClassica.satisfazivel f) : verificaNaFita f (leitorClassico f) = true := by
  unfold leitorClassico
  rw [dif_pos h]
  exact Classical.choose_spec h

/-- ★ O leitor existe: para toda fórmula há uma palavra com a qual a escrita é a da Lagrangiana. -/
theorem o_leitor_existe (f : List (List (ℕ × Bool))) :
    ∃ bs : List Bool, escritaComLeitor (f, bs) = zeroDaLagrangiana f := by
  refine ⟨leitorClassico f, ?_⟩
  rw [escritaComLeitor_eq, zeroDaLagrangiana_eq_decideSAT]
  exact verifica_do_leitor_certo leitorClassico leitorClassico_certo f

/-- ★★ A escrita do leitor fecha: uma TM2 polinomial que escreve, da fórmula, a fórmula com um leitor certo dá
um habitante de `AEscrita`. -/
theorem a_escrita_do_leitor_fecha (leitor : List (List (ℕ × Bool)) → List Bool)
    (certo : ∀ f, TGLExt.AFronteiraNaLinguaClassica.satisfazivel f → verificaNaFita f (leitor f) = true)
    (M : Turing.TM2ComputableInPolyTime TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula codificaEntrada
      (fun f => (f, leitor f))) :
    Nonempty AEscrita := by
  obtain ⟨V⟩ := TGLExt.SimTM2.verificacao_tm2_polinomial
  have hC := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch M V
  have hfun : ((fun p : List (List (ℕ × Bool)) × List Bool => verificaNaFita p.1 p.2) ∘
      fun f => (f, leitor f)) = zeroDaLagrangiana := by
    rw [zeroDaLagrangiana_eq_decideSAT]
    funext f
    exact verifica_do_leitor_certo leitor certo f
  rw [hfun] at hC
  exact hC

/-- O que falta, em teorema: escrever o leitor da fórmula numa TM2 polinomial dá `AFronteira`. -/
theorem o_que_falta_e_escrever_o_leitor
    (M : Turing.TM2ComputableInPolyTime TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula codificaEntrada
      (fun f => (f, leitorClassico f))) :
    TGLExt.AFronteiraNaLinguaClassica.AFronteira :=
  a_escrita_e_a_fronteira.mp (a_escrita_do_leitor_fecha leitorClassico leitorClassico_certo M)

end Fronteira418.QWEN

#print axioms Fronteira418.QWEN.termoAbstrato_nonneg
#print axioms Fronteira418.QWEN.termoAbstrato_eq_zero_iff
#print axioms Fronteira418.QWEN.violacao_eq_zero_iff
#print axioms Fronteira418.QWEN.violacao_eq_one_iff
#print axioms Fronteira418.QWEN.custoClausula_naoNegativo
#print axioms Fronteira418.QWEN.custoClausula_mem
#print axioms Fronteira418.QWEN.lagrangiana_nonneg
#print axioms Fronteira418.QWEN.lagrangiana_eq_zero_iff
#print axioms Fronteira418.QWEN.um_le_lagrangiana
#print axioms Fronteira418.QWEN.kkt_zero
#print axioms Fronteira418.QWEN.kkt_no_nome
#print axioms Fronteira418.QWEN.com_nome_ha_kkt_de_residuo_zero
#print axioms Fronteira418.QWEN.o_gap_e_um
#print axioms Fronteira418.QWEN.teoremaDoGap
#print axioms Fronteira418.QWEN.atualiza_no_dominio
#print axioms Fronteira418.QWEN.atualiza_parado_no_nome
#print axioms Fronteira418.QWEN.convergenciaDoDual
#print axioms Fronteira418.QWEN.dual_le
#print axioms Fronteira418.QWEN.le_dual_iff
#print axioms Fronteira418.QWEN.dual_com_nome
#print axioms Fronteira418.QWEN.dual_sem_nome
#print axioms Fronteira418.QWEN.sem_nome_o_dual_nao_tem_otimo
#print axioms Fronteira418.QWEN.com_nome_todo_multiplicador_e_otimo
#print axioms Fronteira418.QWEN.ponteComDecideSAT
#print axioms Fronteira418.QWEN.formulaUnitaria_tem_nome
#print axioms Fronteira418.QWEN.ponteComDecideSAT_enunciado_original_falha
#print axioms Fronteira418.QWEN.conjecturaCotaPolinomial_falsa
#print axioms Fronteira418.QWEN.eusounada_ida
#print axioms Fronteira418.QWEN.eusounadaEresiduoZero
#print axioms Fronteira418.QWEN.eusounadaEresiduoZero_enunciado_original_falha
#print axioms Fronteira418.QWEN.lagrangianaNaFita_eq_zero_iff
#print axioms Fronteira418.QWEN.zeroDaLagrangiana_eq_decideSAT
#print axioms Fronteira418.QWEN.a_lagrangiana_na_fita_e_a_fronteira
#print axioms Fronteira418.QWEN.escritaComLeitor_eq
#print axioms Fronteira418.QWEN.a_escrita_com_o_leitor_e_polinomial
#print axioms Fronteira418.QWEN.a_escrita_e_a_fronteira
#print axioms Fronteira418.QWEN.verifica_do_leitor_certo
#print axioms Fronteira418.QWEN.leitorClassico_certo
#print axioms Fronteira418.QWEN.o_leitor_existe
#print axioms Fronteira418.QWEN.a_escrita_do_leitor_fecha
#print axioms Fronteira418.QWEN.o_que_falta_e_escrever_o_leitor

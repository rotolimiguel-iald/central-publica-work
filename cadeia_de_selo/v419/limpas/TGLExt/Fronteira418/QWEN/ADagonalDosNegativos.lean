import TGLExt.Fronteira418.QWEN.ALagrangianaDaTGL

/-!
# A Hessiana nos negativos

A Hessiana é escrita como a da extensão multilinear da
Lagrangiana (a única extensão de `L` do cubo `{0,1}ⁿ` que é afim em cada variável), restrita às variáveis que
aparecem negadas, por diferenças mistas no cubo (que ela seja a das derivadas segundas da extensão é [KNOWN], fora do tipo):

* diagonal zero (`a_diagonal_e_zero`), posta na definição porque a extensão é afim em cada variável [KNOWN]; daí
  `diagonalNegativos_naoNegativa`;
* fora da diagonal, a diferença mista `L(1,1) − L(1,0) − L(0,1) + L(0,0)` nas duas variáveis;
* parede `hessiana_nao_e_semidefinida`: na cláusula `¬x₀ ∨ ¬x₁` a Hessiana é `[[0,1],[1,0]]` (`a_diagonal_e_zero`, `hessiana_do_par_01`, `hessiana_do_par_10`) e a forma
  quadrática, negativa em algum vetor, vale `−2` em `(1, −1)`. Que a extensão, por isso, não seja convexa nos negativos é o passo
  de cálculo [KNOWN], fora do tipo.

O par diagonal `(u, u)` dos negativos está em `PombosNaFita418.ADiagonalDosNegativos` e em
`QWEN.PombosFechamento`.

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace Fronteira418.QWEN

open TGLExt.TraducaoTuring TGLExt.APonteAoTM2

/-- A variável `i` aparece negada em alguma cláusula de `φ`. -/
def apareceNegada {n : ℕ} (φ : Formula n) (i : Fin n) : Prop :=
  ∃ C ∈ φ, ∃ l ∈ C, l.var = i ∧ l.pos = false

/-- Fixa a variável `i` no valor `b`. -/
def fixa {n : ℕ} (x : Fin n → Bool) (i : Fin n) (b : Bool) : Fin n → Bool := Function.update x i b

/-- A diferença mista de `L` nas variáveis `i, k`, lida como a derivada segunda mista da extensão multilinear [KNOWN]. -/
noncomputable def diferencaMista {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ)
    (i k : Fin n) : ℝ :=
  lagrangiana φ (fixa (fixa x i true) k true) μ - lagrangiana φ (fixa (fixa x i true) k false) μ
    - lagrangiana φ (fixa (fixa x i false) k true) μ + lagrangiana φ (fixa (fixa x i false) k false) μ

open Classical in
/-- A Hessiana, escrita como a da extensão multilinear de `L` [KNOWN], restrita às variáveis que aparecem negadas. -/
noncomputable def HessianaNegativa {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ) :
    Matrix (Fin n) (Fin n) ℝ :=
  fun i k => if i = k then 0 else
    if apareceNegada φ i ∧ apareceNegada φ k then diferencaMista φ x μ i k else 0

theorem a_diagonal_e_zero {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ) (i : Fin n) :
    HessianaNegativa φ x μ i i = 0 := by
  simp [HessianaNegativa]

/-- A diagonal dos negativos é não negativa (é zero). -/
theorem diagonalNegativos_naoNegativa {n : ℕ} (φ : Formula n) (x : Fin n → Bool) (μ : Fin φ.length → ℝ) :
    ∀ i, 0 ≤ HessianaNegativa φ x μ i i :=
  fun i => le_of_eq (a_diagonal_e_zero φ x μ i).symm

/-! ## A parede: a cláusula `¬x₀ ∨ ¬x₁` -/

theorem lagrangiana_em_zero {n : ℕ} (φ : Formula n) (x : Fin n → Bool) :
    lagrangiana φ x (fun _ => 0) = ∑ j, custoClausula φ j x := by
  unfold lagrangiana termo termoAbstrato
  simp

theorem lagrangiana_le_comprimento {n : ℕ} (φ : Formula n) (x : Fin n → Bool) :
    lagrangiana φ x (fun _ => 0) ≤ φ.length := by
  rw [lagrangiana_em_zero]
  calc ∑ j, custoClausula φ j x ≤ ∑ _j : Fin φ.length, (1 : ℝ) :=
        Finset.sum_le_sum fun j _ => by
          rcases custoClausula_mem φ j x with h | h <;> rw [h] <;> norm_num
    _ = φ.length := by simp

/-- A cláusula `¬x₀ ∨ ¬x₁`. -/
def formulaDoPar : Formula 2 := [[⟨0, false⟩, ⟨1, false⟩]]

theorem lagrangiana_do_par (y : Fin 2 → Bool) :
    lagrangiana formulaDoPar y (fun _ => 0) = if y 0 = true ∧ y 1 = true then 1 else 0 := by
  have hcl : ∀ C ∈ formulaDoPar, C = [⟨0, false⟩, ⟨1, false⟩] := by
    intro C hC
    simpa [formulaDoPar] using hC
  have hmem : ([⟨0, false⟩, ⟨1, false⟩] : Clause 2) ∈ formulaDoPar := by
    simp [formulaDoPar]
  by_cases h : y 0 = true ∧ y 1 = true
  · rw [if_pos h]
    apply le_antisymm
    · have hl := lagrangiana_le_comprimento formulaDoPar y
      have h1 : ((formulaDoPar.length : ℕ) : ℝ) = 1 := by simp [formulaDoPar]
      linarith
    · apply um_le_lagrangiana formulaDoPar y _ (fun _ => le_refl 0)
      refine ⟨_, hmem, ?_⟩
      simp [satisfeita, Literal.vale, h.1, h.2]
  · rw [if_neg h]
    apply (lagrangiana_eq_zero_iff formulaDoPar y _ (fun _ => le_refl 0)).mpr
    intro C hC
    rw [hcl C hC]
    cases h0 : y 0 <;> cases h1 : y 1 <;> simp_all [satisfeita, Literal.vale]

theorem diferencaMista_do_par (x : Fin 2 → Bool) :
    diferencaMista formulaDoPar x (fun _ => 0) 0 1 = 1 := by
  unfold diferencaMista
  simp only [lagrangiana_do_par, fixa]
  simp [Function.update_apply]

theorem diferencaMista_do_par' (x : Fin 2 → Bool) :
    diferencaMista formulaDoPar x (fun _ => 0) 1 0 = 1 := by
  unfold diferencaMista
  simp only [lagrangiana_do_par, fixa]
  simp [Function.update_apply]

theorem negadas_do_par : apareceNegada formulaDoPar 0 ∧ apareceNegada formulaDoPar 1 :=
  ⟨⟨_, List.mem_singleton_self _, ⟨0, false⟩, by simp, rfl, rfl⟩,
    ⟨_, List.mem_singleton_self _, ⟨1, false⟩, by simp, rfl, rfl⟩⟩

theorem hessiana_do_par_01 (x : Fin 2 → Bool) : HessianaNegativa formulaDoPar x (fun _ => 0) 0 1 = 1 := by
  simp only [HessianaNegativa]
  rw [if_neg (show ¬ ((0 : Fin 2) = 1) by decide), if_pos negadas_do_par]
  exact diferencaMista_do_par x

theorem hessiana_do_par_10 (x : Fin 2 → Bool) : HessianaNegativa formulaDoPar x (fun _ => 0) 1 0 = 1 := by
  simp only [HessianaNegativa]
  rw [if_neg (show ¬ ((1 : Fin 2) = 0) by decide), if_pos ⟨negadas_do_par.2, negadas_do_par.1⟩]
  exact diferencaMista_do_par' x

/-- Parede: a Hessiana nos negativos não é semidefinida positiva: a forma quadrática é negativa em algum vetor, e vale `−2` em `(1, −1)` (`hessiana_do_par_01`, `hessiana_do_par_10`). -/
theorem hessiana_nao_e_semidefinida :
    ∃ (x : Fin 2 → Bool) (v : Fin 2 → ℝ),
      ∑ i, ∑ k, v i * HessianaNegativa formulaDoPar x (fun _ => 0) i k * v k < 0 := by
  refine ⟨fun _ => false, fun i => if i = 0 then 1 else -1, ?_⟩
  simp only [Fin.sum_univ_two, a_diagonal_e_zero, hessiana_do_par_01, hessiana_do_par_10]
  norm_num

end Fronteira418.QWEN


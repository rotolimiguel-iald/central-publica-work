import TGLExt.Fronteira418.ParedeEusounada

/-!
# `Eusounada` corrigido: zero por atribuição e existência, sem unicidade
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OJNoZeroEOZeroDeZ
open BigOperators

/-- O custo elementar é zero ou um. -/
lemma custoElementar_mem {m : ℕ} (clauses : Fin m → List (ℕ × Bool))
    (j : Fin m) (x : List Bool) : custoElementar clauses j x = 0 ∨ custoElementar clauses j x = 1 := by
  have hle : energia [clauses j] x ≤ 1 := by
    unfold energia
    exact List.length_filter_le _ _
  cases h : energia [clauses j] x with
  | zero => simp [custoElementar, h]
  | succ k =>
      have hk : k = 0 := by omega
      subst k
      simp [custoElementar, h]

/-- O custo real é zero exatamente quando a cláusula é verificada. -/
lemma custoElementar_zero_iff {m : ℕ} (clauses : Fin m → List (ℕ × Bool))
    (j : Fin m) (x : List Bool) :
    custoElementar clauses j x = 0 ↔ verificaNaFita [clauses j] x = true := by
  simp only [custoElementar, Nat.cast_eq_zero]
  exact energia_zero [clauses j] x

/-- Se a soma é zero, todos os custos são zero; se todos são zero, a soma é zero. -/
theorem lagrange_zero_iff_verifica {m : ℕ} (clauses : Fin m → List (ℕ × Bool))
    (x : List Bool) (lam : Fin m → ℝ) (hdom : ∀ j, 0 ≤ lam j) :
    lagrangeElementar clauses x lam = 0 ↔ verificaNaFita (List.ofFn clauses) x = true := by
  constructor
  · intro hz
    have hnonneg : ∀ j ∈ Finset.univ, 0 ≤ custoElementar clauses j x *
        (1 + lam j * custoElementar clauses j x) := by
      intro j _
      have hm := custoElementar_mem clauses j x
      have hn := hdom j
      have he : 0 ≤ custoElementar clauses j x := by
        unfold custoElementar
        exact_mod_cast Nat.zero_le _
      rcases hm with h | h
      · rw [h]
        simp
      · rw [h]
        nlinarith
    have hzj : ∀ j ∈ Finset.univ, custoElementar clauses j x *
        (1 + lam j * custoElementar clauses j x) = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg hnonneg).mp hz
    unfold verificaNaFita
    rw [List.all_eq_true]
    intro C hC
    obtain ⟨j, rfl⟩ := List.mem_ofFn.mp hC
    have he : custoElementar clauses j x = 0 := by
      have hj := hzj j (Finset.mem_univ j)
      have hm := custoElementar_mem clauses j x
      have hn := hdom j
      rcases hm with h | h
      · exact h
      · exfalso
        rw [h] at hj
        nlinarith
    have hv := (custoElementar_zero_iff clauses j x).mp he
    simpa [verificaNaFita] using hv
  · intro hv
    have hc : ∀ j, custoElementar clauses j x = 0 := by
      intro j
      unfold custoElementar
      apply (custoElementar_zero_iff clauses j x).mpr
      unfold verificaNaFita
      rw [List.all_eq_true]
      have hsingle := List.all_eq_true.mp hv (clauses j) (List.mem_ofFn.mpr ⟨j, rfl⟩)
      simpa [verificaNaFita] using hsingle
    simp [lagrangeElementar, hc]

/-- Versão existencial correta do caso satisfatível. -/
theorem eusounada_existencial {m : ℕ} (clauses : Fin m → List (ℕ × Bool)) :
    satisfazivel (List.ofFn clauses) →
      ∃ x : List Bool, ∃ lam : Fin m → ℝ,
        KKTElementar clauses x lam ∧ lagrangeElementar clauses x lam = 0 := by
  rintro ⟨x, hx⟩
  refine ⟨x, fun _ => 0, ?_, (lagrange_zero_iff_verifica clauses x (fun _ => 0) (by simp)).mpr hx⟩
  constructor
  · intro j
    simp
  · intro j
    unfold custoElementar
    exact_mod_cast Nat.zero_le (energia [clauses j] x)
  · intro j
    simp

/-- O zero também produz `decideSAT = true`; não é necessária unicidade KKT. -/
theorem decideSAT_de_lagrange_zero {m : ℕ} (clauses : Fin m → List (ℕ × Bool))
    (x : List Bool) (lam : Fin m → ℝ) (hdom : ∀ j, 0 ≤ lam j)
    (hz : lagrangeElementar clauses x lam = 0) : decideSAT (List.ofFn clauses) = true := by
  classical
  unfold decideSAT
  apply decide_eq_true_eq.mpr
  exact ⟨x, (lagrange_zero_iff_verifica clauses x lam hdom).mp hz⟩

/-- Em sentido inverso, SAT fornece uma solução KKT com zero. -/
theorem lagrange_zero_de_decideSAT {m : ℕ} (clauses : Fin m → List (ℕ × Bool))
    (hs : decideSAT (List.ofFn clauses) = true) :
    ∃ x : List Bool, ∃ lam : Fin m → ℝ,
      KKTElementar clauses x lam ∧ lagrangeElementar clauses x lam = 0 := by
  classical
  apply eusounada_existencial
  exact decide_eq_true_eq.mp hs

end Fronteira418

#print axioms Fronteira418.lagrange_zero_iff_verifica
#print axioms Fronteira418.eusounada_existencial
#print axioms Fronteira418.decideSAT_de_lagrange_zero
#print axioms Fronteira418.lagrange_zero_de_decideSAT

import TGLExt.Fronteira418.PesoEstrela
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
# Contra-exemplo ao enunciado universal de `eusounadaEresiduoZero`
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OJNoZeroEOZeroDeZ
open BigOperators

/-- Custo booleano de uma cláusula, visto como real. -/
noncomputable def custoElementar {m : ℕ} (clauses : Fin m → List (ℕ × Bool))
    (j : Fin m) (x : List Bool) : ℝ :=
  (energia [clauses j] x : ℝ)

/-- A forma exata da Lagrangeana fornecida. -/
noncomputable def lagrangeElementar {m : ℕ} (clauses : Fin m → List (ℕ × Bool))
    (x : List Bool) (lam : Fin m → ℝ) : ℝ :=
  ∑ j, custoElementar clauses j x * (1 + lam j * custoElementar clauses j x)

/-- As três condições KKT usadas nos anexos. -/
structure KKTElementar {m : ℕ} (clauses : Fin m → List (ℕ × Bool))
    (x : List Bool) (lam : Fin m → ℝ) : Prop where
  complementaridade : ∀ j, lam j * custoElementar clauses j x = 0
  viabilidadePrimal : ∀ j, 0 ≤ custoElementar clauses j x
  viabilidadeDual : ∀ j, 0 ≤ lam j

/-- A unidade positiva, com `lam = 0` e a atribuição que a viola, é KKT. -/
theorem kkt_da_unidade_violada :
    KKTElementar (fun _ : Fin 1 => [(0, true)]) [false] (fun _ => 0) := by
  constructor
  · intro j
    simp
  · intro j
    unfold custoElementar
    exact_mod_cast Nat.zero_le (energia [[(0, true)]] [false])
  · intro j
    simp

/-- Essa solução KKT tem Lagrangeana `1`, não zero. -/
theorem unidade_violada_lagrangiana :
    lagrangeElementar (fun _ : Fin 1 => [(0, true)]) [false] (fun _ => 0) = 1 := by
  norm_num [lagrangeElementar, custoElementar, energia]

/-- A fórmula, porém, é satisfatória. -/
theorem unidade_decideSAT_verdadeira : decideSAT unidadePositiva = true := by
  classical
  unfold decideSAT
  exact decide_eq_true_eq.mpr unidadePositiva_nome

/-- Logo `L = 0 ↔ decideSAT = true` não vale para toda solução KKT. -/
theorem eusounada_universal_e_falso :
    ∃ (φ : List (List (ℕ × Bool))) (clauses : Fin 1 → List (ℕ × Bool))
      (x : List Bool) (lam : Fin 1 → ℝ),
      decideSAT φ = true ∧ KKTElementar clauses x lam ∧ lagrangeElementar clauses x lam ≠ 0 := by
  refine ⟨unidadePositiva, (fun _ : Fin 1 => [(0, true)]), [false], (fun _ => 0),
    unidade_decideSAT_verdadeira, kkt_da_unidade_violada, ?_⟩
  rw [unidade_violada_lagrangiana]
  exact one_ne_zero

end Fronteira418

#print axioms Fronteira418.kkt_da_unidade_violada
#print axioms Fronteira418.unidade_violada_lagrangiana
#print axioms Fronteira418.eusounada_universal_e_falso

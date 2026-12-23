import NewPR
import PairSignal
import CostSignal
import Directed

set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

open TGLExt.OGravitonEAImagemDaLeitura TGLExt.OGravitonDoKernelNoAtrator
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OEcoEOPisoDosVazios
open TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.OPassoEOLindblad
open Filter Topology

theorem same_coordinates (A : M) : lift2 A = esq (emBool A) Ω := rfl

theorem lift_one : lift2 1 = Ω := by
  ext ⟨i,j⟩
  cases i <;> cases j <;> simp [entry, ix, Matrix.one_apply, Omega_apply]

theorem lift_add (A B : M) : lift2 (A + B) = lift2 A + lift2 B := by
  ext ⟨i,j⟩
  simp [entry, mul_add]

theorem lift_scale (z : ℂ) (A : M) : lift2 (z • A) = z • lift2 A := by
  ext ⟨i,j⟩
  simp [entry, mul_left_comm]

theorem complement : projPlus + projMinus = (1 : M) := by
  rw [← o_outro_canto]
  abel

theorem mirror_is_the_other_corner : lift2 projMinus = espelho primitive := by
  apply (mirror_mate_unique _).mp
  change lift2 projPlus + lift2 projMinus = Ω
  rw [← lift_add, complement, lift_one]

def silent (a b : ℝ) (ρ : M) : Prop :=
  ∀ p q, HasDerivAt (fun s : ℝ => fluxoDe projPlus a b s ρ p q) 0 0

theorem silent_iff_reading (a b : ℝ) (hne : a ≠ b) (ρ : M) :
    silent a b ρ ↔ ρ = leituraDe projPlus ρ := by
  rw [a_leitura_pelos_cantos_no_kernel]
  exact a_derivada_no_zero_se_anula_no_graviton a b hne ρ

theorem balanced_at_rest (a b : ℝ) (hne : a ≠ b) (ρ : M) (h : silent a b ρ) :
    selectionCost readMirror (lift2 ρ) = 0 ↔
      (projPlus * ρ).trace = (projMinus * ρ).trace := by
  have decomp := (a_derivada_no_zero_se_anula_no_graviton a b hne ρ).mp h
  have hx := congrArg lift2 decomp
  rw [lift_add, lift_scale, lift_scale, mirror_is_the_other_corner] at hx
  rw [cost_iff_bound, hx]
  exact balanced_iff _ _

theorem sum_of_weights (ρ : M) :
    (projPlus * ρ).trace + (projMinus * ρ).trace = ρ.trace := by
  rw [← Matrix.trace_add, ← Matrix.add_mul, complement, one_mul]

theorem scalar_reading (c : ℂ) :
    leituraDe projPlus (c • (1 : M)) = c • (1 : M) := by
  unfold leituraDe
  have hq : (1 - projPlus) * (1 - projPlus) = 1 - projPlus := by
    rw [Matrix.sub_mul, one_mul, Matrix.mul_sub, mul_one, hP, sub_self, sub_zero]
  simp only [Matrix.mul_smul, Matrix.smul_mul, mul_one, hP, hq, ← smul_add]
  rw [show projPlus + (1 - projPlus) = 1 by abel]

/-- The stationary plane and the mirror image meet in exactly one line. -/
theorem intersection (a b : ℝ) (hne : a ≠ b) (ρ : M) :
    (silent a b ρ ∧ selectionCost readMirror (lift2 ρ) = 0) ↔
      ρ = (ρ.trace / 2) • (1 : M) := by
  constructor
  · rintro ⟨hs, hc⟩
    have eq := (balanced_at_rest a b hne ρ hs).mp hc
    have sum := sum_of_weights ρ
    have w : (projPlus * ρ).trace = ρ.trace / 2 := by linear_combination sum / 2 + eq / 2
    calc
      ρ = _ := (a_derivada_no_zero_se_anula_no_graviton a b hne ρ).mp hs
      _ = _ := by rw [← eq, w, ← smul_add, complement]
  · intro h
    generalize hc : ρ.trace / 2 = c at h
    rw [h, silent_iff_reading a b hne, scalar_reading, lift_scale, lift_one, cost_iff_bound]
    exact ⟨rfl, by
      unfold NoSetorDeLigacao
      rw [map_smul, show espelho Ω = Ω from os_bell_mais_estao_no_setor false]⟩

theorem return_weights (ρ : M) :
    (projPlus * ler ρ).trace = (ler ρ).trace / 2 ∧
    (projMinus * ler ρ).trace = (ler ρ).trace / 2 := by
  have hp : (projPlus * ler ρ).trace = (ler ρ).trace / 2 := by
    rw [projPlus_entries, ler_trace, Matrix.trace_fin_two]
    simp [ler, Pret, Matrix.mul_apply, Fin.sum_univ_two]
    <;> ring
  exact ⟨hp, by linear_combination sum_of_weights (ler ρ) - hp⟩

theorem returns_are_balanced (ρ : M) :
    leituraDe projPlus (ler ρ) = ((ler ρ).trace / 2) • (1 : M) := by
  rw [a_leitura_pelos_cantos_no_kernel, (return_weights ρ).1, (return_weights ρ).2,
    ← smul_add, complement]

theorem probe_convergence (a b : ℝ) (hne : a ≠ b) {β : ℝ} (h0 : 0 ≤ β)
    (h1 : β ≤ 1) (n : ℕ) (p q : Fin 2) :
    Tendsto (fun t : ℝ => fluxoDe projPlus a b t
      (ler^[n+1] (rhoOut (thetaMiguel β))) p q) atTop
      (𝓝 ((((β : ℂ) / 2) • (1 : M)) p q)) := by
  have hl := o_transporte_tende_ao_graviton a b hne (ler^[n+1] (rhoOut (thetaMiguel β))) p q
  rw [← a_leitura_pelos_cantos_no_kernel, ler_iterate, returns_are_balanced,
    show (ler (rhoOut (thetaMiguel β))).trace = (β : ℂ) from o_peso_da_sonda h0 h1] at hl
  rw [ler_iterate]
  exact hl

theorem same_reading (ρ : M) :
    lift2 (leituraDe projPlus (ler ρ)) = readMirror (lift2 (ler ρ)) := by
  rw [returns_are_balanced, lift_scale, lift_one, read_formula,
    show lift2 (ler ρ) + espelho (lift2 (ler ρ)) = _ from return_signal ρ, smul_smul,
    div_eq_mul_inv, mul_comm (ler ρ).trace]

theorem same_clock {n : ℕ} (φ : CNF n) (β : ℝ) (hb : 0 ≤ β) (k : ℕ) :
    ((passoDaFormula β φ)^[k] 1).trace = (signalSum φ β k : ℂ) := by
  rw [a_soma_lida_e_o_traco β hb, signal_sum_value φ β hb]

theorem separate_channel (x : H4) :
    driver (bellState x) = 0 ↔ selectionCost readMirror x = 0 := by
  rw [stationary_iff_bound, cost_iff_bound]

theorem no_second_jump : jump * jump = 0 ∧ jump * keep = 0 ∧ keep * jump = jump := by
  refine ⟨?_,?_,?_⟩ <;> ext ⟨a,b⟩ ⟨c,d⟩ <;>
    cases a <;> cases b <;> cases c <;> cases d <;>
    simp [Matrix.mul_apply, keep, jump, Fintype.sum_prod_type]

end
end Mirror418

#print axioms Mirror418.same_coordinates
#print axioms Mirror418.lift_one
#print axioms Mirror418.lift_add
#print axioms Mirror418.lift_scale
#print axioms Mirror418.complement
#print axioms Mirror418.mirror_is_the_other_corner
#print axioms Mirror418.silent_iff_reading
#print axioms Mirror418.balanced_at_rest
#print axioms Mirror418.sum_of_weights
#print axioms Mirror418.scalar_reading
#print axioms Mirror418.intersection
#print axioms Mirror418.return_weights
#print axioms Mirror418.returns_are_balanced
#print axioms Mirror418.probe_convergence
#print axioms Mirror418.same_reading
#print axioms Mirror418.same_clock
#print axioms Mirror418.separate_channel
#print axioms Mirror418.no_second_jump

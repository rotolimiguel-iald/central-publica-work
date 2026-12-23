import MirrorReader
import ProbePR
import Physics
import IndexPR

set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

/-- The computational frame is an explicit choice, not an identification of axes by name. -/
def ix (b : Bool) : Fin 2 := if b then 1 else 0

def lift2 (a : Matrix (Fin 2) (Fin 2) ℂ) : H4 :=
  esq (fun i j => a (ix i) (ix j)) Ω

theorem entry (a : Matrix (Fin 2) (Fin 2) ℂ) (i j : Bool) :
    lift2 a (i,j) = r * a (ix i) (ix j) := esq_Omega _ _ _

theorem lift_faithful : Function.Injective lift2 := by
  intro a b h
  have eq (i j : Bool) := congrArg (fun z : H4 => z (i,j)) h
  simp only [entry, mul_right_inj' r_ne_zero] at eq
  ext i j
  fin_cases i <;> fin_cases j
  · exact eq false false
  · exact eq false true
  · exact eq true false
  · exact eq true true

theorem lift_adjoint (a : Matrix (Fin 2) (Fin 2) ℂ) :
    J (lift2 a) = lift2 a.conjTranspose :=
  o_J_e_o_operador_de_tomita_no_zero_modular _

def primitive : H4 := lift2 lightJonesTower.eJones

theorem primitive_pair :
    primitive = lift2 ((1 / 2 : ℂ) • Matrix.vecMulVec lightPlus (fun i => star (lightPlus i))) := by
  rw [conjugation_exchanges_the_light_phases]
  change lift2 projPlus = _
  rw [projPlus_entries]
  apply congrArg lift2
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.vecMulVec, lightPlus, lightMinus, div_eq_mul_inv, Complex.I_mul_I] <;> ring

theorem primitive_ladder :
    primitive = lift2 ((1 / 4 : ℂ) • (rootPlus * rootMinus)) := by
  rw [the_ladder_factors_the_projections.1, smul_smul, show (1/4 : ℂ) * 4 = 1 by norm_num,
    one_smul]
  rfl

theorem J_keeps_the_pair : J primitive = primitive := by
  change J (lift2 projPlus) = lift2 projPlus
  rw [lift_adjoint]
  exact congrArg lift2 projPlus_star

theorem mirror_completes : primitive + espelho primitive = Ω := by
  change lift2 projPlus + espelho (lift2 projPlus) = Ω
  rw [projPlus_entries]
  ext ⟨i,j⟩
  cases i <;> cases j <;>
    simp [entry, ix, Omega_apply] <;> ring

theorem single_not_fixed : espelho primitive ≠ primitive := by
  change espelho (lift2 projPlus) ≠ lift2 projPlus
  rw [projPlus_entries]
  intro h
  have e := congrArg (fun z : H4 => z (false,true)) h
  simp [entry, ix] at e
  norm_num [Complex.ext_iff] at e
  apply r_ne_zero
  apply Complex.ext <;> simp <;> linarith [e.1, e.2]

theorem mirror_mate_unique (z : H4) :
    primitive + z = Ω ↔ z = espelho primitive := by
  rw [← mirror_completes, add_right_inj]

theorem balanced_iff (a b : ℂ) :
    NoSetorDeLigacao (a • primitive + b • espelho primitive) ↔ a = b := by
  unfold NoSetorDeLigacao
  rw [map_add, map_smul, map_smul, o_espelho_e_involucao]
  constructor
  · intro h
    have ht : (a-b) • (espelho primitive - primitive) = 0 := by
      rw [sub_smul, smul_sub, smul_sub]
      calc
        _ = (a • espelho primitive + b • primitive) -
          (a • primitive + b • espelho primitive) := by abel
        _ = 0 := sub_eq_zero.mpr h
    exact sub_eq_zero.mp ((smul_eq_zero.mp ht).resolve_right (sub_ne_zero.mpr single_not_fixed))
  · rintro rfl
    exact add_comm _ _

theorem unique_completion (b : ℂ) (β V : ℝ) (hV : V ≠ 0) :
    Hlig β V (primitive + b • espelho primitive) =
      (β : ℂ) • (primitive + b • espelho primitive) ↔ b = 1 := by
  rw [o_piso_so_e_atingido_no_setor_de_ligacao β V hV]
  simpa only [one_smul, eq_comm] using balanced_iff 1 b

theorem square_is_not_the_mixed_pair :
    J (lift2 rootPlus) = lift2 rootMinus ∧
    espelho (lift2 rootPlus) = -lift2 rootMinus ∧
    lift2 rootPlus - lift2 rootMinus = (2 * Complex.I) • bell (true,false) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [lift_adjoint, ← conjugation_exchanges_the_graviton_phases]
    apply congrArg lift2
    ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.conjTranspose_apply, rootPlus, hPlusC, hCrossC]
  · ext ⟨i,j⟩
    cases i <;> cases j <;> simp [entry, ix, rootPlus, rootMinus, hPlusC, hCrossC]
  · ext ⟨i,j⟩
    cases i <;> cases j <;> simp [entry, ix, rootPlus, rootMinus, hPlusC, hCrossC, bell, ket, sg] <;> ring

theorem primitive_and_phase_generate (x : H4) (hx : NoSetorDeLigacao x) :
    ∃ a b : ℂ, x = a • (primitive + espelho primitive) +
      b • (lift2 rootPlus - lift2 rootMinus) := by
  rw [mirror_completes, square_is_not_the_mixed_pair.2.2]
  refine ⟨⟪bell (false,false), x⟫_ℂ, ⟪bell (true,false), x⟫_ℂ / (2 * Complex.I), ?_⟩
  rw [smul_smul, div_mul_cancel₀ _ (by simp)]
  exact o_setor_de_ligacao_e_gerado_por_dois_bell x hx

end
end Mirror418
set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

open TGLExt.OEcoEOPisoDosVazios

def restore (x : H4) : H4 := x + espelho x

theorem restore_is_twice (x : H4) : restore x = (2 : ℂ) • readMirror x := by
  rw [read_formula, smul_smul, mul_inv_cancel₀ (by norm_num : (2:ℂ) ≠ 0), one_smul]
  rfl

theorem restore_again (x : H4) : restore (restore x) = (2 : ℂ) • restore x := by
  have h : espelho (restore x) = restore x := by
    unfold restore
    rw [map_add, o_espelho_e_involucao, add_comm]
  rw [show restore (restore x) = restore x + espelho (restore x) from rfl, h, two_smul]

theorem full_signal (A : Matrix (Fin 2) (Fin 2) ℂ) :
    restore (lift2 A) = A.trace • Ω + (A 0 1 + A 1 0) • bell (true,false) := by
  rw [Matrix.trace_fin_two]
  ext ⟨i,j⟩
  cases i <;> cases j <;>
    simp [restore, entry, ix, Omega_apply, bell, sg, ket] <;> ring

theorem only_trace_iff (A : Matrix (Fin 2) (Fin 2) ℂ) :
    restore (lift2 A) = A.trace • Ω ↔ A 0 1 + A 1 0 = 0 := by
  rw [full_signal, add_eq_left, smul_eq_zero, or_iff_left (bell_ne_zero _)]

theorem return_signal (ρ : Matrix (Fin 2) (Fin 2) ℂ) :
    restore (lift2 (ler ρ)) = (ler ρ).trace • Ω := by
  rw [only_trace_iff]
  simp [ler, Pret, Matrix.mul_apply, Fin.sum_univ_two]

theorem repeated_return (ρ : Matrix (Fin 2) (Fin 2) ℂ) (n : ℕ) :
    restore (lift2 (ler^[n+1] ρ)) = (ler^[n+1] ρ).trace • Ω := by
  rw [ler_iterate, return_signal]

def output (β : ℝ) (n : ℕ) : H4 :=
  restore (lift2 (ler^[n+1] (rhoOut (thetaMiguel β))))

theorem probe_to_pair {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) (n : ℕ) :
    output β n = (β : ℂ) • (primitive + espelho primitive) := by
  unfold output
  rw [repeated_return, a_sonda_lida_muitas_vezes h0 h1, mirror_completes]

theorem probe_to_Bell {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) (n : ℕ) :
    output β n = (β : ℂ) • Ω := by
  rw [probe_to_pair h0 h1, mirror_completes]

theorem probe_cost (β : ℝ) (n : ℕ) : selectionCost readMirror (output β n) = 0 := by
  rw [cost_iff_bound]
  unfold NoSetorDeLigacao output restore
  rw [map_add, o_espelho_e_involucao, add_comm]

theorem probe_reread {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) (n m : ℕ) :
    readMirror^[m+1] (output β n) = (β : ℂ) • Ω := by
  rw [read_many, (read_fixed _).mpr ((cost_iff_bound _).mp (probe_cost β n)),
    probe_to_Bell h0 h1]

theorem primitive_coefficient (x : H4) (h : selectionCost readMirror x = 0)
    (hP : paridade x = -x) (b : ℂ) : x (false,false) = b * r ↔ x = b • Ω := by
  have hx := fixed_line x h hP
  constructor
  · intro e
    have eq := congrArg (fun y : H4 => y (false,false)) hx
    simp only [PiLp.smul_apply, smul_eq_mul, Omega_apply, if_true, e] at eq
    exact hx.trans (congrArg (fun a : ℂ => a • Ω) (mul_right_cancel₀ r_ne_zero eq.symm))
  · intro hx'
    rw [hx']
    simp [Omega_apply]

end
end Mirror418

#print axioms Mirror418.entry
#print axioms Mirror418.lift_faithful
#print axioms Mirror418.lift_adjoint
#print axioms Mirror418.primitive_pair
#print axioms Mirror418.primitive_ladder
#print axioms Mirror418.J_keeps_the_pair
#print axioms Mirror418.mirror_completes
#print axioms Mirror418.single_not_fixed
#print axioms Mirror418.mirror_mate_unique
#print axioms Mirror418.balanced_iff
#print axioms Mirror418.unique_completion
#print axioms Mirror418.square_is_not_the_mixed_pair
#print axioms Mirror418.primitive_and_phase_generate
#print axioms Mirror418.restore_is_twice
#print axioms Mirror418.restore_again
#print axioms Mirror418.full_signal
#print axioms Mirror418.only_trace_iff
#print axioms Mirror418.return_signal
#print axioms Mirror418.repeated_return
#print axioms Mirror418.probe_to_pair
#print axioms Mirror418.probe_to_Bell
#print axioms Mirror418.probe_cost
#print axioms Mirror418.probe_reread
#print axioms Mirror418.primitive_coefficient

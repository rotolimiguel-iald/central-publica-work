import Primitive
import MirrorReader
import ProbePR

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

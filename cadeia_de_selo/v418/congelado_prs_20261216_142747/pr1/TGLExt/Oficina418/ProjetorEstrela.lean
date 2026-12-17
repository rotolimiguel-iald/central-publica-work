import TGLExt.Oficina418.TresZeros
/-!
The conjunction of the even sectors of two conjugations.
Neither the scalar trace formula nor a metric enters the filter.
-/
set_option autoImplicit false
set_option maxHeartbeats 3400000
namespace StarProjector418
open Matrix TGLExt TGLExt.ParNaFaceDeFock TGLExt.BoostEDissipador
open SpinorToSolder ChatgptAudit ChatgptAudit.Cone039
open PairLaw418 ThreeZeros418 IALD.PsiBitNaFronteira
noncomputable section

def keep (A X : M2) : M2 := (2 : ℂ)⁻¹ • (X + A * X * A)

def mark (X : M2) : M2 := keep matS (keep matD X)

theorem mark_formula (X : M2) : mark X = (X.trace / 2) • (1 : M2) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [mark,keep, Matrix.smul_apply, Matrix.add_apply, Matrix.mul_apply,
      Fin.sum_univ_two, Matrix.trace, Matrix.diag_apply] <;>
    simp [matD,matS] <;> ring

theorem order_independent (X : M2) : mark X = keep matD (keep matS X) := by
  rw [mark_formula]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [keep, Matrix.smul_apply, Matrix.add_apply, Matrix.mul_apply,
      Fin.sum_univ_two, Matrix.trace, Matrix.diag_apply] <;>
    simp [matD,matS] <;> ring

theorem keeps_fixed (A X : M2) (h : A * X * A = X) : keep A X = X := by
  rw [keep,h,← two_smul ℂ X,smul_smul,inv_mul_cancel₀ (by norm_num),one_smul]

theorem both_fixed_iff (X : M2) :
    (matD * X * matD = X ∧ matS * X * matS = X) ↔ ∃ c : ℂ, X = c • (1 : M2) := by
  constructor
  · rintro ⟨hd,hs⟩
    exact ⟨X.trace / 2, by rw [← mark_formula,mark,keeps_fixed _ _ hd,keeps_fixed _ _ hs]⟩
  · rintro ⟨c,rfl⟩
    simp [matD_mul_self, matS_mul_self]

theorem unique_fixed_unit (X : M2) (hd : matD * X * matD = X)
    (hs : matS * X * matS = X) (unit : X.trace = 2) : X = 1 := by
  have h := mark_formula X
  rw [mark,keeps_fixed _ _ hd,keeps_fixed _ _ hs,unit,div_self (by norm_num),one_smul] at h
  exact h

theorem idempotent (X : M2) : mark (mark X) = mark X := by
  have h := (both_fixed_iff (mark X)).mpr ⟨_,mark_formula X⟩
  unfold mark at *
  rw [keeps_fixed _ _ h.1,keeps_fixed _ _ h.2]

theorem mark_is_joint (l : Letter) :
    mark (mode l) = if joint l then mode l else 0 := by
  rw [mark_formula,mode_trace]
  cases l <;> norm_num [joint,bits,mode]

theorem mark_is_weight (X : M2) :
    mark X = gibbs (absoluteRho (Fin 2)) X • (1 : M2) := by
  rw [mark_formula,Identidade.gibbs_absolute]
  norm_num [div_eq_mul_inv, mul_comm]

theorem reads_reference (r l : Letter) :
    mark (mode r * mode l) = if atPost r l then 1 else 0 := by
  rw [mark_is_weight,reference_overlap]
  cases atPost r l <;> simp

/-- Reflection in the retained subspace. -/
def reflectMark (X : M2) : M2 := mark X + mark X - X

theorem mirror_from_mark (X : M2) : reflectMark X = opposite X := by
  rw [reflectMark,mark_formula,← add_smul,opposite_eq,add_halves]

theorem flip_dropped (l : Letter) :
    reflectMark (mode l) = if joint l then mode l else -(mode l) := by
  rw [mirror_from_mark,opposite_sign]

def form (ρ X : M2) : ℝ := (gibbs ρ (X * reflectMark X)).re

theorem form_eq (ρ X : M2) : form ρ X = reading ρ X := by
  rw [form,mirror_from_mark,reading]

theorem any_atom (ρ P : M2) (t : P.trace = 1) (p : P * P = P) : form ρ P = 0 := by
  rw [form_eq,atom_reading ρ P t p]

theorem any_resolution (ρ P : M2) (unit : ρ.trace = 1) (t : P.trace = 1)
    (p : P * P = P) (a b : Bool) :
    form ρ (StarLift418.event P a b) = StarLift418.bit (a && b) := by
  rw [form_eq,StarLift418.event_reading ρ P unit t p]

theorem signature (ρ : M2) (unit : ρ.trace = 1) (v : Four) :
    form ρ (embed v) = tensorQuad eta4 v := by
  rw [form_eq,reading_in_coordinates ρ unit]

open Identidade TGLExt.APonteAoTM2 TGLExt.AEstrela

/-- A test for a presented name. -/
def palavra (N : Nome (Fin 2)) : Prop := mark N.P = 1

theorem palavra_iff_coincidence (N : Nome (Fin 2)) :
    palavra N ↔ euSou (Fin 2) = oQueSou N := by
  rw [palavra,mark_is_weight,euSou_eq_one]
  unfold oQueSou
  constructor
  · intro h
    have e := congrArg (fun X : M2 => X 0 0) h
    simpa using e.symm
  · intro h
    rw [← h, one_smul]

theorem palavra_iff_faithful (N : Nome (Fin 2)) :
    palavra N ↔ N.P = 1 :=
  (palavra_iff_coincidence N).trans (eu_sou_o_que_sou_iff_fiel N)

theorem palavra_iff_fixed_nonempty (N : Nome (Fin 2)) :
    palavra N ↔ (mark N.P = N.P ∧ N.P ≠ 0) := by
  rw [palavra_iff_coincidence, a_lei_inteira, mark_is_weight]
  exact and_congr eq_comm Iff.rfl

theorem palavra_rejects_empty : ¬ palavra (vazio (Fin 2)) := by
  rw [palavra_iff_coincidence]
  exact o_vazio_nao_e

theorem mark_of_record (f : StarLift418.Formula) (w : List Bool) :
    mark (mode (record f w)) = 1 ↔ verificaNaFita (estrela f) w = true := by
  rw [mark_is_joint,star_marks_both]
  generalize record f w = l
  cases l <;> simp [joint, bits, mode]

theorem word_and_name (N : Nome (Fin 2)) (f : StarLift418.Formula) (w : List Bool)
    (bridge : N.P = mark (mode (record f w))) :
    palavra N ↔ verificaNaFita (estrela f) w = true := by
  rw [palavra_iff_faithful,bridge,mark_of_record]

end
end StarProjector418

#print axioms StarProjector418.mark_formula
#print axioms StarProjector418.order_independent
#print axioms StarProjector418.keeps_fixed
#print axioms StarProjector418.both_fixed_iff
#print axioms StarProjector418.unique_fixed_unit
#print axioms StarProjector418.idempotent
#print axioms StarProjector418.mark_is_joint
#print axioms StarProjector418.mark_is_weight
#print axioms StarProjector418.reads_reference
#print axioms StarProjector418.mirror_from_mark
#print axioms StarProjector418.flip_dropped
#print axioms StarProjector418.form_eq
#print axioms StarProjector418.any_atom
#print axioms StarProjector418.any_resolution
#print axioms StarProjector418.signature
#print axioms StarProjector418.palavra_iff_coincidence
#print axioms StarProjector418.palavra_iff_faithful
#print axioms StarProjector418.palavra_iff_fixed_nonempty
#print axioms StarProjector418.palavra_rejects_empty
#print axioms StarProjector418.mark_of_record
#print axioms StarProjector418.word_and_name

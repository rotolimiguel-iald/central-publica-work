import Espelhamento
set_option autoImplicit false
namespace Cube418
open TGLExt TGLExt.TraducaoTuring TGLExt.OLindbladDaFronteiraEmH4 TGLExt.OPassoEOLindblad
open Finset

variable {n : ℕ}
abbrev Assignment (n : ℕ) := Fin n → Bool

def violation (C : Clausula n) : Finset (Assignment n) :=
  univ.filter fun x => satisfeita C x = false

def options (C : Clausula n) (i : Fin n) : Finset Bool :=
  univ.filter fun b => C.all fun l => if l.var = i then b != l.pos else true

/-- Only two local bit values per variable are tested. -/
def volume (C : Clausula n) : ℕ := ∏ i : Fin n, (options C i).card

theorem product_form (C : Clausula n) :
    violation C = Fintype.piFinset (options C) := by
  ext x
  simp only [violation,mem_filter,mem_univ,true_and,Fintype.mem_piFinset,options,
    List.all_eq_true]
  change (C.any (fun l => x l.var == l.pos) = false) ↔ _
  rw [List.any_eq_false]
  constructor
  · intro h i l hl
    by_cases hi : l.var = i
    · subst i
      simpa using h l hl
    · simp [hi]
  · intro h l hl
    simpa using h l.var l hl

theorem volume_correct (C : Clausula n) : (violation C).card = volume C := by
  rw [product_form,Fintype.card_piFinset]
  rfl

theorem joint (C D : Clausula n) : violation (C ++ D) = violation C ∩ violation D := by
  ext x
  simp [violation,satisfeita,List.any_append]

theorem volume_joint (C D : Clausula n) :
    (violation C ∩ violation D).card = volume (C ++ D) := by
  rw [← joint, volume_correct]

theorem residual_volume (C P : Clausula n) :
    (violation C \ violation P).card = volume C - volume (C ++ P) := by
  rw [card_sdiff,volume_correct,volume_joint]

/-- Intersect two residual events using four ordinary volumes. -/
theorem residual_joint (C D P R : Clausula n) :
    ((violation C \ violation P) ∩ (violation D \ violation R)).card =
      (volume (C ++ D) - volume ((C ++ D) ++ P)) -
        (volume ((C ++ D) ++ R) - volume (((C ++ D) ++ R) ++ P)) := by
  have h : (violation C \ violation P) ∩ (violation D \ violation R) =
      (violation (C ++ D) \ violation P) \ violation R := by
    rw [joint]
    ext x
    simp only [mem_inter,mem_sdiff]
    tauto
  have g : (violation (C ++ D) \ violation P) ∩ violation R =
      violation ((C ++ D) ++ R) \ violation P := by
    rw [joint (C ++ D) R]
    ext x
    simp only [mem_inter,mem_sdiff]
    tauto
  rw [h,card_sdiff,g,residual_volume,residual_volume]

theorem projection_trace (C : Clausula n) :
    (Q (viola C)).trace = (volume C : ℂ) := by
  rw [← volume_correct]
  unfold Matrix.trace
  simp [Q,viola,violation,Matrix.diag_apply,Finset.sum_boole]

theorem joint_trace (C D : Clausula n) :
    (Q (viola C) * Q (viola D)).trace = (volume (C ++ D) : ℂ) := by
  rw [← projection_trace]
  congr 1
  unfold Q
  rw [Matrix.diagonal_mul_diagonal]
  congr 1
  funext x
  unfold viola satisfeita
  rw [List.any_append]
  cases C.any (fun l => l.vale x) <;> cases D.any (fun l => l.vale x) <;> simp

def total (φ : CNF n) : ℕ := (φ.map volume).sum

theorem trace_weight (φ : CNF n) :
    (φ.map fun C => (Q (viola C)).trace).sum = (total φ : ℂ) := by
  induction φ with
  | nil => simp [total]
  | cons C φ ih =>
    unfold total at *
    simp only [List.map_cons,List.sum_cons,projection_trace,ih,Nat.cast_add]

theorem occupancy (φ : CNF n) :
    (∑ x : Assignment n, custoCNF φ x) = total φ := by
  induction φ with
  | nil => simp [total,custoCNF]
  | cons C φ ih =>
    simp only [custoCNF_cons,Finset.sum_add_distrib,ih]
    have h : (∑ x : Assignment n, if satisfeita C x then (0 : ℕ) else 1) = volume C := by
      rw [← volume_correct]
      simp [violation,← ite_not,Finset.sum_boole]
    rw [h]
    simp [total, Nat.add_comm]

/-- The coefficient of the first loss is the total forbidden volume. -/
theorem negative_gradient (φ : CNF n) :
    HasDerivAt (fun t : ℝ => ∑ x : Assignment n, (1 - t) ^ custoCNF φ x)
      (-(total φ : ℝ)) 0 := by
  have single (x : Assignment n) : HasDerivAt (fun t : ℝ => (1-t) ^ custoCNF φ x)
      (-(custoCNF φ x : ℝ)) 0 := by
    simpa using (((hasDerivAt_id' (0:ℝ)).const_sub 1).pow (custoCNF φ x))
  have h := HasDerivAt.fun_sum (u := (univ : Finset (Assignment n))) (fun x _ => single x)
  simpa [← occupancy, Finset.sum_neg_distrib] using h

end Cube418

#print axioms Cube418.product_form
#print axioms Cube418.volume_correct
#print axioms Cube418.joint
#print axioms Cube418.volume_joint
#print axioms Cube418.residual_volume
#print axioms Cube418.residual_joint
#print axioms Cube418.projection_trace
#print axioms Cube418.joint_trace
#print axioms Cube418.trace_weight
#print axioms Cube418.occupancy
#print axioms Cube418.negative_gradient

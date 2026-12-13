import IntegralJonesSweep
import MaskSupportJones

set_option autoImplicit false
namespace GoalPNP.ProjectedJonesRead

open TGLExt.TraducaoTuring TGLExt.OResumoEPsiBit Codex.LabeledQueries
open GoalPNP.MaskSupportJones
variable {n : ℕ}

private theorem integer_factor (p : CNF n) (M : Mask n) :
    IntegralJonesSweep.read p M =
      outside (varsDas p) M * IntegralJonesSweep.read p (project (varsDas p) M) := by
  apply Int.cast_injective (α := ℝ)
  push_cast
  rw [IntegralJonesSweep.exact, IntegralJonesSweep.exact,
    read_factor (varsDas p) p M _ Finset.Subset.rfl]
  ring

/-- The second component counts terminal evaluations. The equality test and
the multiplicity test occur before descending into the second child. -/
def run : CNF n → Mask n → ℤ × ℕ
  | [], M => (volume M, 1)
  | c :: p, M =>
    let S := varsDas p
    let fail := miss M c
    let A := project S M
    let B := project S fail
    let u : ℤ := outside S M
    let v : ℤ := outside S fail
    let base : ℤ := 2^(n+1)
    if volume M = 0 then (0,1) else
    let a := run p A
    if volume fail = 0 then (base*u*a.1, a.2)
    else if A = B then ((base*(u-v)+v)*a.1, a.2)
    else
      let b := run p B
      (base*(u*a.1-v*b.1)+v*b.1, a.2+b.2)

theorem run_exact (p : CNF n) (M : Mask n) : (run p M).1 = IntegralJonesSweep.read p M := by
  induction p generalizing M with
  | nil => rfl
  | cons c p ih =>
    by_cases hu : volume M = 0
    · simp [run, hu, IntegralJonesSweep.empty_query _ _ hu]
    by_cases hv : volume (miss M c) = 0
    · rw [IntegralJonesSweep.step, IntegralJonesSweep.empty_query _ _ hv, integer_factor p M]
      simp [run, hu, hv, ih]
      ring
    rw [IntegralJonesSweep.step, integer_factor p M, integer_factor p (miss M c)]
    simp only [run, hu, hv, if_false]
    split
    · next eq => rw [← eq, ih]; ring
    · simp only [ih]

/-- Counts clauses that share at least one variable with a later clause. -/
def overlaps : CNF n → ℕ
  | [] => 0
  | c :: p => if Disjoint (varsDas p) (varsClausula c) then overlaps p else overlaps p + 1

theorem leaves_le (p : CNF n) (M : Mask n) : (run p M).2 ≤ 2 ^ overlaps p := by
  induction p generalizing M with
  | nil => simp [run, overlaps]
  | cons c p ih =>
    by_cases hd : Disjoint (varsDas p) (varsClausula c)
    · have eq := project_miss_disjoint p c M hd
      simp only [run, overlaps, hd, if_true, eq]
      split
      · exact Nat.one_le_two_pow
      · split <;> exact ih _
    · simp only [run, overlaps, hd, if_false, pow_succ]
      split
      · have pos := Nat.one_le_two_pow (n := overlaps p)
        omega
      · split
        · have h := ih (project (varsDas p) M)
          omega
        · split
          · have h := ih (project (varsDas p) M)
            omega
          · exact (Nat.add_le_add (ih _) (ih _)).trans (by omega)

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica

def decideRaw (f : FormulaCrua) : Bool :=
  decide ((2:ℤ)^ExactReturnInteger.places (nomesDaFita f) f.length ≤ (run (paraCNF f) free).1)

theorem output (f : FormulaCrua) : decideRaw f = decideSAT f := by
  simpa [decideRaw, run_exact, IntegralJonesSweep.decideRaw] using IntegralJonesSweep.output f

end GoalPNP.ProjectedJonesRead

#print axioms GoalPNP.ProjectedJonesRead.run_exact
#print axioms GoalPNP.ProjectedJonesRead.leaves_le
#print axioms GoalPNP.ProjectedJonesRead.output

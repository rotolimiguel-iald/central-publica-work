import ClauseJonesProduct
import HalfNatJonesContraction
import TGLExt.TetelestaiTerminal

set_option autoImplicit false
noncomputable section

namespace GoalPNP.JonesTerminalInscription

open TGLExt TraducaoTuring PsionCanto TheVerbSelectsTheAction IALD TetelestaiTerminal
open scoped InnerProductSpace

variable {L : ImportedSQ.LightOneParticle} (C : ImportedSQ.FockCertificate L)
variable {X : Type} [Fintype X] [DecidableEq X] [Nonempty X]

def weight (c : X → ℕ) (s : ℝ) : ℝ := particao c s / Fintype.card X

omit [DecidableEq X] in
theorem weight_pos (c : X → ℕ) (s : ℝ) : 0 < weight c s := by
  unfold weight particao
  exact div_pos (Finset.sum_pos (fun x _ => Real.exp_pos _) Finset.univ_nonempty)
    (by exact_mod_cast Fintype.card_pos)

omit [DecidableEq X] [Nonempty X] in
private theorem adjoint_at (w : C.F) :
    (inscricao (X := X) C).adjoint w = ⟪C.Ω, w⟫_ℂ • uniforme X := by
  apply ext_inner_right ℂ
  intro v
  rw [ContinuousLinearMap.adjoint_inner_left, inscricao_apply, inner_smul_right, inner_smul_left,
    inner_conj_symm, mul_comm]

omit [Nonempty X] in
/-- Inscription of the whole formula retains one scalar on the fixed Fock post. -/
theorem full_inscription (c : X → ℕ) (s : ℝ) :
    travaInscrita C c s = (weight c s : ℂ) • psionCornerF C := by
  apply ContinuousLinearMap.ext
  intro w
  simp only [travaInscrita, ContinuousLinearMap.comp_apply, adjoint_at, map_smul,
    inscricao_apply, travaOp_apply, o_psion_le_os_pixels, smul_apply,
    psionCornerF_apply, smul_smul]
  rw [mul_comm]
  rfl

omit [Nonempty X] in
theorem terminal_vector (c : X → ℕ) (s r t : ℝ) :
    motor C.Ω (travaInscrita C c s) r t C.Ω = (weight c s : ℂ) • C.Ω := by
  rw [(o_terminal_e_a_leitura_nao_o_fim_do_decaimento _ _ r t r t _).1,
    post_apply C.Ω_norm, full_inscription, smul_apply, psionCornerF_apply]
  simp [inner_self_eq_norm_sq_to_K, C.Ω_norm]

theorem terminal_post (c : X → ℕ) (s r t : ℝ) :
    post (motor C.Ω (travaInscrita C c s) r t C.Ω) = post C.Ω := by
  rw [(o_terminal_e_a_leitura_nao_o_fim_do_decaimento _ _ r t r t _).1]
  apply the_reading_reinscribes_the_post _ C.Ω_norm
  change TheKeyIsTheReader.reader C (travaInscrita C c s) ≠ 0
  rw [o_psion_le_z]
  exact_mod_cast (weight_pos c s).ne'

def unitClause (b : Bool) : Clausula 1 := [⟨0,b⟩]

private theorem sum_one_bit (f : (Fin 1 → Bool) → ℝ) :
    ∑ x, f x = f (fun _ => false) + f (fun _ => true) := by
  let e := Equiv.funUnique (Fin 1) Bool
  calc
    _ = ∑ b, f (e.symm b) := (e.symm.sum_comp f).symm
    _ = _ := by rw [Fintype.sum_bool]; ac_rfl

private theorem one_clause_weight (b : Bool) (s : ℝ) :
    weight (custoCNF [unitClause b]) s = (1 + Real.exp (-s)) / 2 := by
  unfold weight particao
  rw [sum_one_bit]
  cases b <;> simp [custoCNF, satisfeita, unitClause, Literal.vale, add_comm]

/-- Every finite load returns exactly the same one-clause Fock operator for either sign. -/
theorem opposite_inscriptions (s : ℝ) :
    travaInscrita C (custoCNF [unitClause true]) s =
      travaInscrita C (custoCNF [unitClause false]) s := by
  simp only [full_inscription, one_clause_weight]

theorem opposite_conjunction_verdicts :
    SAT [unitClause true, unitClause true] ∧ ¬ SAT [unitClause true, unitClause false] := by
  constructor
  · exact ⟨fun _ => true, by simp [unitClause, satisfeita, Literal.vale]⟩
  · rintro ⟨x,h⟩
    have hp := h (unitClause true) (by simp)
    have hn := h (unitClause false) (by simp)
    cases hv : x 0 <;> simp_all [unitClause, satisfeita, Literal.vale]

/-- A procedure seeing only the two individual inscriptions, even as functions
of every possible load, cannot determine the joint verdict for both signs. -/
theorem individual_inscriptions_insufficient :
    ¬ ∃ combine : (ℝ → (C.F →L[ℂ] C.F)) → (ℝ → (C.F →L[ℂ] C.F)) → Bool,
        ∀ a b : Bool,
          (combine (travaInscrita C (custoCNF [unitClause a]))
            (travaInscrita C (custoCNF [unitClause b])) = true ↔
            SAT [unitClause a, unitClause b]) := by
  rintro ⟨combine, h⟩
  have same := funext (opposite_inscriptions C)
  have yes := (h true true).2 opposite_conjunction_verdicts.1
  exact opposite_conjunction_verdicts.2 ((h true false).1 (by rwa [← same]))

/-- Multiplying the full clause factors before reading retains their shared assignment. -/
theorem joint_weight_gap (s : ℝ) :
    weight (custoCNF [unitClause true, unitClause true]) s -
      weight (custoCNF [unitClause true, unitClause false]) s = (1 - Real.exp (-s)) ^ 2 / 2 := by
  unfold weight particao
  rw [sum_one_bit, sum_one_bit]
  simp [custoCNF, satisfeita, unitClause, Literal.vale]
  rw [show -(s * 2) = (-s) + (-s) by ring, Real.exp_add]
  ring

/-- The Jones reading and the signed half-difference at a shared bit. -/
def pairRecord (t : ℝ) (lo hi : ℂ) : ℂ × ℂ :=
  (HalfNatJonesContraction.readPair t lo hi, (hi-lo)/2)

def mergeRecord (a b : ℂ × ℂ) : ℂ × ℂ :=
  (a.1*b.1 + a.2*b.2, a.1*b.2 + a.2*b.1)

/-- An exact two-coordinate update on a common bit, with arbitrary remaining
context. The first coordinate includes the correlation of the signed contrasts. -/
theorem merge_shared_bit (t : ℝ) (a₀ a₁ b₀ b₁ : ℂ) :
    mergeRecord (pairRecord t a₀ a₁) (pairRecord t b₀ b₁) =
      pairRecord t (a₀*b₀) (a₁*b₁) := by
  apply Prod.ext <;> simp [mergeRecord, pairRecord, HalfNatJonesContraction.readPair_mean] <;> ring

theorem recover_pair (t : ℝ) (lo hi : ℂ) :
    let z := pairRecord t lo hi
    (z.1 - z.2, z.1 + z.2) = (lo, hi) := by
  apply Prod.ext <;> simp [pairRecord, HalfNatJonesContraction.readPair_mean] <;> ring

end GoalPNP.JonesTerminalInscription

#print axioms GoalPNP.JonesTerminalInscription.full_inscription
#print axioms GoalPNP.JonesTerminalInscription.terminal_vector
#print axioms GoalPNP.JonesTerminalInscription.terminal_post
#print axioms GoalPNP.JonesTerminalInscription.opposite_inscriptions
#print axioms GoalPNP.JonesTerminalInscription.opposite_conjunction_verdicts
#print axioms GoalPNP.JonesTerminalInscription.individual_inscriptions_insufficient
#print axioms GoalPNP.JonesTerminalInscription.joint_weight_gap
#print axioms GoalPNP.JonesTerminalInscription.merge_shared_bit
#print axioms GoalPNP.JonesTerminalInscription.recover_pair

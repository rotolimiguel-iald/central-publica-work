import CookLevinMachineBridge
import CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.CookLevin.Configuration

set_option autoImplicit false

namespace GoalPNP.ClockedVerifierSemantics

open Turing
open CLRS.Chapter34.Turing.CookLevin (stutterStep tm2OutputsInTime_iff_stutter_haltList)

variable {Γ : Type} (D : TM2ComputableAux Γ Bool)

/-- Test the complete clean accepting configuration. Scratch stacks need only report
emptiness, including when their ambient alphabets do not have decidable equality. -/
def clean [DecidableEq D.tm.σ] (c : D.tm.Cfg) : Bool :=
  letI := D.tm.kFin
  c.l.isNone && decide (c.var = D.tm.initialState) &&
    decide ((c.stk D.tm.k₁).map D.outputAlphabet = [true]) &&
    decide (∀ k, k ≠ D.tm.k₁ → (c.stk k).isEmpty = true)

theorem clean_iff [DecidableEq D.tm.σ] (c : D.tm.Cfg) :
    clean D c = true ↔ c = haltList D.tm [D.outputAlphabet.symm true] := by
  simp only [clean, Bool.and_eq_true, decide_eq_true_eq, Option.isNone_iff_eq_none,
    List.isEmpty_iff]
  constructor
  · rintro ⟨⟨⟨hl, hv⟩, ho⟩, hrest⟩
    have ho' : c.stk D.tm.k₁ = [D.outputAlphabet.symm true] := by
      have h := congrArg (List.map D.outputAlphabet.symm) ho
      simpa [List.map_map, Function.comp_def] using h
    have hs : c.stk = (haltList D.tm [D.outputAlphabet.symm true]).stk := by
      funext k
      by_cases hk : k = D.tm.k₁
      · subst k; simpa [haltList] using ho'
      · simpa [haltList, hk] using hrest k hk
    cases c
    congr
  · rintro rfl
    simp [haltList]
    exact fun _ hk h => (hk h).elim

/-- A total word-level bit for every horizon, including zero. The imported transition
stutters at a halted configuration, preserving all its tape and register contents. -/
def runBit [DecidableEq D.tm.σ] (word : List Γ) (horizon : ℕ) : Bool :=
  clean D ((stutterStep D.tm)^[horizon]
    (initList D.tm (word.map D.inputAlphabet.symm)))

theorem runBit_iff [DecidableEq D.tm.σ] (word : List Γ) (horizon : ℕ) :
    runBit D word horizon = true ↔ Nonempty (TM2OutputsInTime D.tm
      (word.map D.inputAlphabet.symm) (some [D.outputAlphabet.symm true]) horizon) := by
  rw [runBit, clean_iff]
  exact (tm2OutputsInTime_iff_stutter_haltList D.tm _ _ _).symm

theorem bounded_language [DecidableEq D.tm.σ] (p q : Polynomial ℕ)
    (sep : Γ) (bit : Bool → Γ) (input : List Γ) :
    GoalPNP.CookLevinMachineBridge.boundedLanguage D p q sep bit input ↔
      ∃ w : List Bool, w.length ≤ p.eval input.length ∧
        let word := input ++ [sep] ++ w.map bit
        runBit D word (q.eval word.length) = true := by
  simp only [GoalPNP.CookLevinMachineBridge.boundedLanguage, runBit_iff]
  rfl

/-- On each valid abstract pair, the totalized word bit agrees with the original
verifier on both accepted and rejected inputs, including any collisions of the encoding. -/
theorem on_encoding {α : Type} {ea : α → List Γ} {sep : Γ} {bit : Bool → Γ}
    {V : α × List Bool → Bool}
    (P : TM2ComputableInPolyTime (TGLExt.PonteCookLevin.juntaNaFita ea sep bit)
      (fun b : Bool => [b]) V) [DecidableEq P.tm.σ] (a : α × List Bool) :
    let word := TGLExt.PonteCookLevin.juntaNaFita ea sep bit a
    runBit P.toTM2ComputableAux word (P.time.eval word.length) = V a := by
  dsimp only
  cases hv : V a with
  | true => apply (runBit_iff _ _ _).2; exact ⟨by simpa [hv] using P.outputsFun a⟩
  | false =>
    apply Bool.eq_false_iff.mpr
    intro ha
    obtain ⟨yes⟩ := (runBit_iff _ _ _).mp ha
    have eq := GoalPNP.CookLevinMachineBridge.output_unique P.tm (P.outputsFun a) yes
    simp [hv] at eq

end GoalPNP.ClockedVerifierSemantics

#print axioms GoalPNP.ClockedVerifierSemantics.clean_iff
#print axioms GoalPNP.ClockedVerifierSemantics.runBit_iff
#print axioms GoalPNP.ClockedVerifierSemantics.bounded_language
#print axioms GoalPNP.ClockedVerifierSemantics.on_encoding

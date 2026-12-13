import IgnoreCertificateClass
import AppendSeparatorTM2
import FixedUnitEquivalence
import CookLevinMachineBridge
import CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false

namespace GoalPNP.ClassicalFrontierBridge

open Turing TGLExt.AFechoCompletoIALD TGLExt.AFronteiraNaLinguaClassica
open TGLExt.PonteCookLevin TGLExt.APonteAoTM2
open TGLExt.ATetelestaiNaTM2 (satisfazivel_iff_satcru)
open Turing.TM2Comp.TM2ComputableInPolyTime (comp_scratch)

/-- The composition proof used here is the CLRS-Lean Composition module,
    upstream commit 9352a92ba9b1d44ad1349f9e57ac31c858ec81b8, built on Lean 4.31. -/
theorem formula_encoding_admissible :
    CodificacaoAdmissivel codificaFormula .sep bitNaFita := by
  refine ⟨?_, by decide, by decide, by decide⟩
  intro p
  have hl (l : ℕ × Bool) : Simbolo.sep ∉ codificaLiteral l := by
    rcases l with ⟨i, b⟩
    cases b <;> simp [codificaLiteral]
  have hc (c : List (ℕ × Bool)) : Simbolo.sep ∉ codificaClausula c := by
    simp [codificaClausula, hl]
  simp [codificaFormula, hc]

private theorem sat_iff_bit (p : FormulaCrua) : SATcru p ↔ decideSAT p = true := by
  classical
  rw [decideSAT, decide_eq_true_eq, satisfazivel_iff_satcru]

theorem sat_on_formula_iff_frontier : EmP codificaFormula SATcru ↔ AFronteira := by
  constructor
  · rintro ⟨d, ⟨D⟩, correct⟩
    have hd : d = decideSAT := by
      funext p
      exact Bool.eq_iff_iff.mpr ((correct p).symm.trans (sat_iff_bit p))
    subst d
    let V := IgnoreCertificate.verifier codificaFormula (fun b : Bool => [b]) Simbolo.sep
      bitNaFita decideSAT formula_encoding_admissible.1 D
    refine ⟨{ tm := V.tm, inputAlphabet := V.inputAlphabet, outputAlphabet := V.outputAlphabet,
              time := V.time, outputsFun := ?_ }⟩
    intro p
    exact V.outputsFun (p, [])
  · rintro ⟨D⟩
    exact ⟨decideSAT, comp_scratch Ordem011.AppendSeparator.formulaConversion D, sat_iff_bit⟩

theorem NP_subset_P_of_frontier (cl : CookLevin) (front : AFronteira)
    {α Γ : Type} (ea : α → List Γ) (sep : Γ) (bit : Bool → Γ) (A : α → Prop) :
    EmNP ea sep bit A → EmP ea A := by
  intro hn
  obtain ⟨g, ⟨G⟩, hg⟩ := cl α Γ ea sep bit A hn
  obtain ⟨d, ⟨D⟩, hd⟩ := sat_on_formula_iff_frontier.mpr front
  exact ⟨d ∘ g, comp_scratch G D, fun a => (hg a).trans (hd (g a))⟩

theorem frontier_of_equality (h : PIgualNPClassico) : AFronteira := by
  have equiv := h FormulaCrua Simbolo codificaFormula .sep bitNaFita SATcru
    formula_encoding_admissible
  exact sat_on_formula_iff_frontier.mp (equiv.mpr sat_em_np)

/-- Only Cook-Levin is taken as a hypothesis about reductions. All machine compositions
and the easy inclusion are implemented for these exact encodings. -/
theorem equality_iff_frontier (cl : CookLevin) : PIgualNPClassico ↔ AFronteira := by
  refine ⟨frontier_of_equality, ?_⟩
  intro front α Γ ea sep bit A h
  exact ⟨EmP_em_NP ea sep bit A h, NP_subset_P_of_frontier cl front ea sep bit A⟩

theorem equality_iff_fixed_unit_reader (cl : CookLevin) :
    PIgualNPClassico ↔ Nonempty GuardedComposition.FixedUnitReader :=
  (equality_iff_frontier cl).trans FixedUnitEquivalence.frontier_iff_fixedUnitReader

theorem equality_from_machines (writer : CookLevinMachineBridge.BoundedTableauConstruction)
    (reader : GuardedComposition.FixedUnitReader) : PIgualNPClassico :=
  (equality_iff_fixed_unit_reader (CookLevinMachineBridge.cookLevin_of_boundedTableau writer)).2
    ⟨reader⟩

end GoalPNP.ClassicalFrontierBridge

#print axioms GoalPNP.ClassicalFrontierBridge.formula_encoding_admissible
#print axioms GoalPNP.ClassicalFrontierBridge.sat_on_formula_iff_frontier
#print axioms GoalPNP.ClassicalFrontierBridge.frontier_of_equality
#print axioms GoalPNP.ClassicalFrontierBridge.equality_iff_fixed_unit_reader
#print axioms GoalPNP.ClassicalFrontierBridge.equality_from_machines

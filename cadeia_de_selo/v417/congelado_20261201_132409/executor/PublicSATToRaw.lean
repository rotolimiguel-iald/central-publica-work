import PublicCNFToRaw
import CookLevinMachineBridge
import CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.SatTo3CNFMachine

set_option autoImplicit false

namespace GoalPNP.PublicSATToRaw

open CLRS.Chapter34 TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open CLRS.Chapter34.Turing.TM3CNF

def tseitin (x : List FormulaSym) : CNF := to3CNF_len (decode x) x.length

/-- The public machine already writes the exact encoding of this structured CNF. -/
noncomputable def publicWriter : _root_.Turing.TM2ComputableInPolyTime id encCNF tseitin :=
  let m := satTo3CNFComputableInPolyTime
  { tm := m.tm, inputAlphabet := m.inputAlphabet, outputAlphabet := m.outputAlphabet,
    time := m.time, outputsFun := fun x => m.outputsFun x }

def formula (x : List FormulaSym) : FormulaCrua := PublicCNFToRaw.formula (tseitin x)

open _root_.Turing.TM2Comp in
noncomputable def machine : _root_.Turing.TM2ComputableInPolyTime id codificaFormula formula where
  tm := compMachine publicWriter PublicCNFToRaw.writer
  inputAlphabet := compInputAlphabet publicWriter PublicCNFToRaw.writer
  outputAlphabet := compOutputAlphabet publicWriter PublicCNFToRaw.writer
  time := compTime publicWriter PublicCNFToRaw.writer
  outputsFun := comp_outputsFun publicWriter PublicCNFToRaw.writer

set_option maxRecDepth 100000 in
set_option maxHeartbeats 4000000 in
private theorem four_pushes : _root_.Turing.TM2Comp.maxPushCount₁ publicWriter = 4 := by
  change Finset.univ.sup (fun l : Label => _root_.Turing.TM2Comp.pushCount (prog l)) = 4
  rfl

open _root_.Turing.TM2Comp in
/-- The bound for both writers is quadratic, including the intermediate tape. -/
theorem machine_time (n : ℕ) : machine.time.eval n =
    7200 * n ^ 2 + 27002 * n + 18002 := by
  change (satTo3CNFTime + (2 * Polynomial.X + 2).comp
    (Polynomial.X + (maxPushCount₁ publicWriter : Polynomial ℕ) * satTo3CNFTime)).eval n = _
  simp only [Polynomial.eval_add, Polynomial.eval_comp, Polynomial.eval_mul,
    Polynomial.eval_X, Polynomial.eval_natCast, Polynomial.eval_ofNat, satTo3CNFTime_eval, four_pushes]
  ring

theorem writer : Nonempty (_root_.Turing.TM2ComputableInPolyTime id codificaFormula formula) :=
  ⟨machine⟩

theorem correct (x : List FormulaSym) : x ∈ CLRS.Chapter34.SAT ↔ SATcru (formula x) := by
  change Formula.Satisfiable (decode x) ↔ SATcru (PublicCNFToRaw.formula (tseitin x))
  rw [PublicCNFToRaw.preserves_sat]
  exact (cnfSatisfiable_to3CNF_len_iff (decode x) x.length (numVars_decode_le x)).symm

theorem width_three (x : List FormulaSym) : ∀ c ∈ formula x, c.length ≤ 3 :=
  PublicCNFToRaw.preserves_width_three (tseitin x) (isThreeCNF_to3CNF_len _ _)

/-- Compose a physical writer into public formula-SAT with the physical local encoder. -/
theorem reduce {α Γ : Type} {ea : α → List Γ} {A : α → Prop} {g : α → List FormulaSym}
    (m : _root_.Turing.TM2ComputableInPolyTime ea id g)
    (hg : ∀ a, A a ↔ g a ∈ CLRS.Chapter34.SAT) : ReduzASAT ea A := by
  obtain ⟨w⟩ := writer
  exact ⟨formula ∘ g, _root_.Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch m w,
    fun a => (hg a).trans (correct (g a))⟩

/-- The source encoding need only represent the language on its actual inputs. -/
theorem of_public_reduction {α Γ : Type} (ea : α → List Γ) (A : α → Prop)
    (L : CLRS.Chapter34.Language Γ) (represents : ∀ a, A a ↔ ea a ∈ L)
    (r : PolyTimeReducible L CLRS.Chapter34.SAT) : ReduzASAT ea A := by
  obtain ⟨g, ⟨m⟩, hg⟩ := r
  exact reduce (CookLevinMachineBridge.restrictInput ea m)
    (fun a => (represents a).trans (hg (ea a)))

end GoalPNP.PublicSATToRaw

#print axioms GoalPNP.PublicSATToRaw.writer
#print axioms GoalPNP.PublicSATToRaw.machine_time
#print axioms GoalPNP.PublicSATToRaw.correct
#print axioms GoalPNP.PublicSATToRaw.width_three
#print axioms GoalPNP.PublicSATToRaw.reduce
#print axioms GoalPNP.PublicSATToRaw.of_public_reduction

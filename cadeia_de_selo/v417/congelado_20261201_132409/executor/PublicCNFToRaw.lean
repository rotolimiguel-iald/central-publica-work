import UnaryCNFWriterTM2
import ClauseContinuation
import CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.SatTo3CNFSat

set_option autoImplicit false

namespace GoalPNP.PublicCNFToRaw

open CLRS.Chapter34 TGLExt.APonteAoTM2 TGLExt.PonteCookLevin Turing

def symbol : CNFSym → Option Simbolo
  | .clauseMark => some .fimC
  | .posMark => some .litT
  | .negMark => some .litF
  | .varMark => none
  | .endMark => some .tick

def literal : Literal → ℕ × Bool
  | .pos i => (i+1,true)
  | .neg i => (i+1,false)

/-- Reserve variable zero for the leading unit. Every assignment extends by setting it true. -/
def formula (f : CNF) : FormulaCrua := [(0,true)] :: f.map (List.map literal)

private theorem literal_word (l : Literal) :
    (encLit l).filterMap symbol = codificaLiteral (literal l) := by
  cases l with
  | pos i | neg i =>
    simp [encLit, litSym, litIndex, literal, symbol, codificaLiteral]

private theorem clause_word (c : CLRS.Chapter34.Clause) :
    (encClause c).filterMap symbol = .fimC :: (c.map literal).flatMap codificaLiteral := by
  have h : (c.flatMap encLit).filterMap symbol = (c.map literal).flatMap codificaLiteral := by
    induction c with
    | nil => rfl
    | cons l ls ih => simp [List.filterMap_append, literal_word, ih]
  simpa [encClause, symbol] using congrArg (List.cons Simbolo.fimC) h

private theorem clause_boundaries (f : CNF) (s : List Simbolo) :
    (encCNF f).filterMap symbol ++ (.fimC :: s) =
      .fimC :: ((f.map (List.map literal)).flatMap codificaClausula ++ s) := by
  induction f with
  | nil => rfl
  | cons c cs ih =>
    change ((encClause c ++ encCNF cs).filterMap symbol) ++ _ = _
    rw [List.filterMap_append, clause_word, List.append_assoc, ih]
    simp [codificaClausula, List.append_assoc]

theorem encoded (f : CNF) :
    UnaryCNFWriter.translate symbol (encCNF f) = codificaFormula (formula f) := by
  unfold UnaryCNFWriter.translate
  rw [clause_boundaries f [.fimF]]
  simp [codificaFormula, codificaClausula, codificaLiteral, formula]

private theorem reads_literal (a : ℕ → Bool) (l : Literal) :
    a (literal l).1 = (literal l).2 ↔ evalLit (fun i => a (i+1)) l := by
  cases l <;> rfl

private theorem reads_clause (a : ℕ → Bool) (c : CLRS.Chapter34.Clause) :
    ClauseContinuation.holds a (c.map literal) ↔ evalClause (fun i => a (i+1)) c := by
  constructor
  · rintro ⟨v,hv,h⟩
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hv
    exact ⟨l,hl,(reads_literal a l).mp h⟩
  · rintro ⟨l,hl,h⟩
    exact ⟨literal l,List.mem_map.mpr ⟨l,hl,rfl⟩,(reads_literal a l).mpr h⟩

theorem preserves_sat (f : CNF) : SATcru (formula f) ↔ CnfSatisfiable f := by
  constructor
  · rintro ⟨a,h⟩
    refine ⟨fun i => a (i+1),fun c hc => (reads_clause a c).mp ?_⟩
    exact h _ (List.mem_cons_of_mem _ (List.mem_map.mpr ⟨c,hc,rfl⟩))
  · rintro ⟨a,h⟩
    let b : ℕ → Bool := Nat.rec true (fun i _ => a i)
    refine ⟨b,?_⟩
    intro c hc
    rcases List.mem_cons.mp hc with rfl | hc
    · exact ⟨(0,true),List.mem_cons_self,rfl⟩
    · obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
      exact (reads_clause b d).mpr (h d hd)

theorem preserves_width_three (f : CNF) (w : IsThreeCNF f) :
    ∀ c ∈ formula f, c.length ≤ 3 := by
  intro c hc
  rcases List.mem_cons.mp hc with rfl | hc
  · decide
  · obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
    simpa using w d hd

/-- Uses the original public input encoding and the unmodified output encoding of the order. -/
noncomputable def writer : TM2ComputableInPolyTime encCNF codificaFormula formula where
  tm := UnaryCNFWriter.machine symbol
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2*Polynomial.X+2
  outputsFun f := by
    change TM2OutputsInTime (UnaryCNFWriter.machine symbol) ((encCNF f).map id)
      (some ((codificaFormula (formula f)).map id)) _
    simpa [encoded] using UnaryCNFWriter.outputs symbol (encCNF f)

end GoalPNP.PublicCNFToRaw

#print axioms GoalPNP.PublicCNFToRaw.encoded
#print axioms GoalPNP.PublicCNFToRaw.preserves_sat
#print axioms GoalPNP.PublicCNFToRaw.preserves_width_three
#print axioms GoalPNP.PublicCNFToRaw.writer

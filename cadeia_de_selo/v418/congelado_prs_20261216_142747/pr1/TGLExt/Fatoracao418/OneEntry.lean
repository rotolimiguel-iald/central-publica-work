import TGLExt.Fatoracao418.Trap

/-! A globally feasible CNF. The support of ONE prescribed pair encodes
    arbitrary SAT. Preprocessing cannot be charged as a single table lookup. -/
set_option autoImplicit false
namespace Factored418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open PaidCut418

def guardRow (c : Cl) : Cl :=
  (0,false) :: (1,false) :: liftRow (liftRow c)

def guarded (f : Fm) := f.map guardRow

theorem guarded_read (f : Fm) (a b : Bool) (w : List Bool) :
    verificaNaFita (guarded f) (a::b::w) =
      (!a || !b || verificaNaFita f w) := by
  have row (c : Cl) :
      clauseOK (a::b::w) (guardRow c) = (!a || !b || clauseOK w c) := by
    cases a <;> cases b <;> simp [clauseOK,guardRow,liftRow,List.any_map,Function.comp_def]
  change (f.map guardRow).all (clauseOK (a::b::w)) = (!a || !b || f.all (clauseOK w))
  induction f with
  | nil => simp
  | cons c f ih =>
    rw [List.map_cons,List.all_cons,ih,row,List.all_cons]
    cases a <;> cases b <;> simp

def pairEntry (g : Fm) (a b : Bool) : Prop :=
  ∃ w : List Bool, verificaNaFita g (a::b::w) = true

theorem pair_support (f : Fm) (a b : Bool) :
    pairEntry (guarded f) a b ↔ a = false ∨ b = false ∨ satisfazivel f := by
  unfold pairEntry satisfazivel
  cases a <;> cases b <;> simp [guarded_read]

theorem guarded_feasible (f : Fm) : satisfazivel (guarded f) :=
  ⟨[false,false], by simpa using guarded_read f false false []⟩

theorem pair_decides (f : Fm) :
    pairEntry (guarded f) true true ↔ decideSAT f = true := by
  simp [pair_support,decideSAT]

theorem guard_charge (c : Cl) : (codificaClausula (guardRow c)).length =
    (codificaClausula c).length + 2*c.length + 3 := by
  have h₁ := lift_charge c
  have h₂ := lift_charge (liftRow c)
  have hl : (liftRow c).length = c.length := by simp [liftRow]
  unfold guardRow codificaClausula at *
  simp only [List.flatMap_cons,List.length_append,List.length_cons] at *
  have e : (codificaLiteral (0,false)).length = 1 := by simp [codificaLiteral]
  have d : (codificaLiteral (1,false)).length = 2 := by simp [codificaLiteral]
  omega

theorem guard_mass (f : Fm) :
    mass (guarded f) = mass f + 2*f.flatten.length + 3*f.length := by
  induction f with
  | nil => simp [mass,guarded]
  | cons c f ih =>
    have h := guard_charge c
    unfold mass guarded at *
    simp only [List.map_cons,List.flatten_cons,List.flatMap_cons,List.length_append,
      List.length_cons] at *
    omega

theorem input_symbols (f : Fm) : f.flatten.length + f.length ≤ mass f := by
  have row (c : Cl) : c.length + 1 ≤ (codificaClausula c).length := by
    induction c with
    | nil => simp [codificaClausula]
    | cons p c ih =>
      have h : 1 ≤ (codificaLiteral p).length := by simp [codificaLiteral]
      unfold codificaClausula at *
      simp only [List.flatMap_cons,List.length_append,List.length_cons] at *
      omega
  induction f with
  | nil => simp [mass]
  | cons c f ih =>
    have h := row c
    unfold mass at *
    simp only [List.flatten_cons,List.flatMap_cons,List.length_append,List.length_cons] at *
    omega

theorem guarded_linear (f : Fm) : size (guarded f) ≤ 4*size f := by
  rw [size_mass,size_mass,guard_mass]
  have h := input_symbols f
  omega

theorem one_entry_reduction (f : Fm) :
    satisfazivel (guarded f) ∧ size (guarded f) ≤ 4 * size f ∧
    (pairEntry (guarded f) true true ↔ decideSAT f = true) :=
  ⟨guarded_feasible f,guarded_linear f,pair_decides f⟩

end Factored418

#print axioms Factored418.guarded_read
#print axioms Factored418.pair_support
#print axioms Factored418.guarded_feasible
#print axioms Factored418.pair_decides
#print axioms Factored418.guard_charge
#print axioms Factored418.guard_mass
#print axioms Factored418.input_symbols
#print axioms Factored418.guarded_linear
#print axioms Factored418.one_entry_reduction

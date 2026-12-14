import UnaryColumns

set_option autoImplicit false
namespace GoalPNP.UnaryColumnBudget
open TGLExt.PonteCookLevin TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open UnaryColumns

/-- Number of literal markers and unary index ticks still present. -/
def clauseMass : Clause → ℕ
  | [] => 0
  | (i,_) :: ls => i+1 + clauseMass ls

def mass : FormulaCrua → ℕ
  | [] => 0
  | c::cs => clauseMass c + mass cs

private theorem peel_clause (c : Clause) :
    clauseMass (peelClause c) + c.length = clauseMass c := by
  induction c with
  | nil => rfl
  | cons l ls ih =>
    rcases l with ⟨i,b⟩
    cases i <;> simp only [peelClause,peelLit,List.length_cons,
      List.filterMap,clauseMass] at ih ⊢ <;> omega

theorem peel_mass (p : FormulaCrua) : mass (peel p) + p.flatten.length = mass p := by
  induction p with
  | nil => rfl
  | cons c cs ih =>
    have row := peel_clause c
    change clauseMass (peelClause c) + mass (peel cs) + (c ++ cs.flatten).length = _
    rw [List.length_append]
    change _ = clauseMass c + mass cs
    omega

theorem peel_smaller (p : FormulaCrua) (live : p.flatten.isEmpty = false) :
    mass (peel p) < mass p := by
  have len : p.flatten.length ≠ 0 := by
    intro hz
    have he := List.length_eq_zero_iff.mp hz
    rw [he] at live
    contradiction
  have := peel_mass p
  omega

private theorem clause_letters (c : Clause) :
    (c.flatMap codificaLiteral).length = clauseMass c := by
  induction c with
  | nil => rfl
  | cons l ls ih =>
    rcases l with ⟨i,b⟩
    simp [codificaLiteral,clauseMass,ih]
    omega

theorem tape_length (p : FormulaCrua) :
    (codificaSoFormula p).length = mass p + p.length + 2 := by
  have rows : (p.flatMap codificaClausula).length = mass p + p.length := by
    induction p with
    | nil => rfl
    | cons c cs ih =>
      simp only [List.flatMap_cons,List.length_append,codificaClausula,List.length_nil,
        clause_letters,List.length_cons,mass] at ih ⊢
      omega
  simp [codificaSoFormula,codificaEntrada,codificaFormula,codificaBits,rows]

end GoalPNP.UnaryColumnBudget

#print axioms GoalPNP.UnaryColumnBudget.peel_mass
#print axioms GoalPNP.UnaryColumnBudget.peel_smaller
#print axioms GoalPNP.UnaryColumnBudget.tape_length

import TGLExt.PonteCookLevin
import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false
namespace GoalPNP.UnaryColumns
open TGLExt.PonteCookLevin

abbrev Clause := List (ℕ × Bool)

def peelLit : ℕ × Bool → Option (ℕ × Bool)
  | (0, _) => none
  | (i+1, b) => some (i,b)

def peelClause (c : Clause) : Clause := c.filterMap peelLit
def peel (p : FormulaCrua) : FormulaCrua := p.map peelClause

def hits (m : ℕ) (p : FormulaCrua) (b : Bool) : Finset (Fin m) :=
  Finset.univ.filter fun i => ((p[i.val]?).getD []).contains (0,b)

@[simp] theorem mem_hits {m : ℕ} (p : FormulaCrua) (b : Bool) (i : Fin m) :
    i ∈ hits m p b ↔ (0,b) ∈ (p[i.val]?).getD [] := by simp [hits]
end GoalPNP.UnaryColumns

#print axioms GoalPNP.UnaryColumns.mem_hits

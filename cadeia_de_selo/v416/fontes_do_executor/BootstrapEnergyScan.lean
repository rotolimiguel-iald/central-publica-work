import BootstrapPenaltyBridge
import BootstrapReachableDepth
import TGLExt.AFamiliaProfunda

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Finite diagnostic only.  Printed traces are used to locate a small reachable
counterexample to strict decrease of the local penalty/cost.  Absence from
these samples would not establish monotonicity.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro TGLExt.OPassoFiel
open TGLExt.AMorteEARessurreicao TGLExt.ODentroOuMorto
open TGLExt.OMapaDosMuros TGLExt.AFamiliaProfunda

def readCost {n : ℕ} (φ : CNF n) (c : Config n) : ℕ :=
  custoCNF φ (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2

def costTrace {n : ℕ} (φ : CNF n) : ℕ → Config n → List (ℕ × ℕ × ℕ)
  | 0, c => [(readCost φ c, c.pilha.length, c.livro.length)]
  | fuel + 1, c =>
      (readCost φ c, c.pilha.length, c.livro.length) ::
        match readStep φ c with
        | .inl next => costTrace φ fuel next
        | .inr _ => []

#eval costTrace phiTrap 20 (initialConfig phiTrap)
#eval costTrace phiTrap2 40 (initialConfig phiTrap2)
#eval costTrace phiTrap3 60 (initialConfig phiTrap3)

def trapStateOne : Config 4 :=
  match readRun phiTrap (initialConfig phiTrap) 1 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap

def trapStateTwo : Config 4 :=
  match readRun phiTrap (initialConfig phiTrap) 2 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap

/-- Reachable counterexample to strict decrease of the local penalty: after a
    dead child is popped, the visited cost rises from one to two. -/
theorem phiTrap_reachable_penalty_increases :
    readRun phiTrap (initialConfig phiTrap) 1 = .inl trapStateOne ∧
    readRun phiTrap (initialConfig phiTrap) 2 = .inl trapStateTwo ∧
    readStep phiTrap trapStateOne = .inl trapStateTwo ∧
    readCost phiTrap trapStateOne < readCost phiTrap trapStateTwo := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rfl
  · rfl
  · rfl
  · decide

def trap2StateOne : Config 6 :=
  match readRun phiTrap2 (initialConfig phiTrap2) 1 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap2

def trap2StateTwo : Config 6 :=
  match readRun phiTrap2 (initialConfig phiTrap2) 2 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap2

theorem phiTrap2_reachable_penalty_increases :
    readRun phiTrap2 (initialConfig phiTrap2) 1 = .inl trap2StateOne ∧
    readRun phiTrap2 (initialConfig phiTrap2) 2 = .inl trap2StateTwo ∧
    readStep phiTrap2 trap2StateOne = .inl trap2StateTwo ∧
    readCost phiTrap2 trap2StateOne < readCost phiTrap2 trap2StateTwo := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rfl
  · rfl
  · rfl
  · decide

def trap3StateOne : Config 8 :=
  match readRun phiTrap3 (initialConfig phiTrap3) 1 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap3

def trap3StateTwo : Config 8 :=
  match readRun phiTrap3 (initialConfig phiTrap3) 2 with
  | .inl c => c
  | .inr _ => initialConfig phiTrap3

theorem phiTrap3_reachable_penalty_increases :
    readRun phiTrap3 (initialConfig phiTrap3) 1 = .inl trap3StateOne ∧
    readRun phiTrap3 (initialConfig phiTrap3) 2 = .inl trap3StateTwo ∧
    readStep phiTrap3 trap3StateOne = .inl trap3StateTwo ∧
    readCost phiTrap3 trap3StateOne < readCost phiTrap3 trap3StateTwo := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rfl
  · rfl
  · rfl
  · decide

#print axioms phiTrap_reachable_penalty_increases
#print axioms phiTrap2_reachable_penalty_increases
#print axioms phiTrap3_reachable_penalty_increases

end TGLExt.BootstrapReadStep

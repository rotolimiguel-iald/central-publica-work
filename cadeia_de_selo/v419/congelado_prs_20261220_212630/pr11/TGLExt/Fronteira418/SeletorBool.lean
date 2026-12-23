import TGLExt.CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false

/-! Um mux booleano elementar, executado por uma `FinTM2` de uma pilha. -/

namespace Fronteira418

open Turing Turing.TM2.Stmt StateTransition

/-- Guarda, ramo verdadeiro e ramo falso. -/
abbrev EntradaMux := Bool × Bool × Bool

/-- Os três bits em sequência na pilha de entrada. -/
def codificaMux (p : EntradaMux) : List Bool := [p.1, p.2.1, p.2.2]

/-- Seleção booleana. -/
def mux (p : EntradaMux) : Bool := if p.1 then p.2.1 else p.2.2

/-- Máquina de uma pilha: lê três bits, escolhe o ramo e o devolve. -/
abbrev muxTM : FinTM2 where
  K := Unit
  k₀ := ()
  k₁ := ()
  Γ _ := Bool
  Λ := Unit
  main := ()
  σ := Bool × Bool × Bool
  initialState := (false, false, false)
  m _ :=
    pop () (fun v x => (x.getD false, v.2))
      (pop () (fun v x => (v.1, x.getD false, v.2.2))
        (pop () (fun v x => (v.1, v.2.1, x.getD false))
          (branch (fun v => v.1)
            (push () (fun v => v.2.1)
              (load (fun _ => (false, false, false)) halt))
            (push () (fun v => v.2.2)
              (load (fun _ => (false, false, false)) halt)))))

def muxInputAlphabet : muxTM.Γ muxTM.k₀ ≃ Bool := Equiv.refl _
def muxOutputAlphabet : muxTM.Γ muxTM.k₁ ≃ Bool := Equiv.refl _

/-- O mux booleano é computado em tempo constante. -/
noncomputable def muxComputableInPolyTime :
    Turing.TM2ComputableInPolyTime codificaMux Turing.TM2Comp.boolEncoding mux where
  tm := muxTM
  inputAlphabet := muxInputAlphabet
  outputAlphabet := muxOutputAlphabet
  time := 1
  outputsFun := fun p => by
    obtain ⟨g, l, r⟩ := p
    simp [TM2OutputsInTime, codificaMux, Turing.TM2Comp.boolEncoding,
      muxInputAlphabet, muxOutputAlphabet]
    refine ⟨⟨1, ?_⟩, Nat.le_refl 1⟩
    cases g <;> cases l <;> cases r <;> rfl

end Fronteira418

#print axioms Fronteira418.muxComputableInPolyTime

import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false

namespace TGLExt.TM2ExactConstructor

open TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- The exact data still required to inhabit the ORDEM-011 classical target. -/
def exactTM2Witness
    (tm : Turing.FinTM2)
    (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool)
    (time : Polynomial ℕ)
    (outputsFun : ∀ φf : List (List (ℕ × Bool)),
      Turing.TM2OutputsInTime tm
        (List.map inputAlphabet.invFun (codificaSoFormula φf))
        (some (List.map outputAlphabet.invFun (codificaSaida (decideSAT φf))))
        (time.eval (codificaSoFormula φf).length)) :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT where
  tm := tm
  inputAlphabet := inputAlphabet
  outputAlphabet := outputAlphabet
  time := time
  outputsFun := outputsFun

/-- No additional logical bridge is hidden between the concrete witness and `AFronteira`. -/
theorem frontierOfExactOutputs
    (tm : Turing.FinTM2)
    (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool)
    (time : Polynomial ℕ)
    (outputsFun : ∀ φf : List (List (ℕ × Bool)),
      Turing.TM2OutputsInTime tm
        (List.map inputAlphabet.invFun (codificaSoFormula φf))
        (some (List.map outputAlphabet.invFun (codificaSaida (decideSAT φf))))
        (time.eval (codificaSoFormula φf).length)) : AFronteira :=
  ⟨exactTM2Witness tm inputAlphabet outputAlphabet time outputsFun⟩

end TGLExt.TM2ExactConstructor

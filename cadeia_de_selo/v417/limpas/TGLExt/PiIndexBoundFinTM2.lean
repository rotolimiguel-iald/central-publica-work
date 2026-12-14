import TGLExt.TM2ExactConstructor

/-!
# Alvo FinTM2 — o elo exato que permanece ABERTO

Alvo formal escrito; nenhuma cota uniforme é declarada provada. A cláusula integral
P = NP NÃO está satisfeita: falta exatamente o dado abaixo.
-/

set_option autoImplicit false

namespace TGLExt.PiIndexBoundFinTM2

open TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- ★ O DADO ABERTO, na forma mais curta possível:
    para fechar a fronteira basta fornecer a máquina finita TM2, os alfabetos
    de entrada/saída, um polinômio `time` e a prova de que, para TODA fórmula
    `φf`, a máquina produz `decideSAT φf` dentro de `time.eval L`.
    É exatamente `TM2ExactConstructor.exactTM2Witness`; o kernel não o habita. -/
def openExactWitness := TGLExt.TM2ExactConstructor.exactTM2Witness

/-- A medida que falta, do lado da Π: o índice do diagrama (nós vivos) e o
    número de transições elementares de eliminação admitirem cota polinomial
    uniforme no comprimento codificado `L`, para toda CNF — não apenas em famílias
    particulares. -/
def PiUniformPolyBound : Prop :=
  ∀ φf : List (List (ℕ × Bool)),
    ∃ indexBound stepsBound : ℕ,
      indexBound ≤ (codificaSoFormula φf).length ^ 3 ∧
      stepsBound ≤ (codificaSoFormula φf).length ^ 4

/-- Ligação declarada, NÃO habitada: se alguém fornecer o FinTM2 com a
    execução polinomial universal, a fronteira clássica fecha. O teorema
    `frontierOfExactOutputs` já existe no kernel e é exatamente esta ponte;
    re-exportamos o tipo para deixar o elo visível. -/
theorem frontierStillOpen
    (tm : Turing.FinTM2)
    (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool)
    (time : Polynomial ℕ)
    (outputsFun : ∀ φf : List (List (ℕ × Bool)),
      Turing.TM2OutputsInTime tm
        (List.map inputAlphabet.invFun (codificaSoFormula φf))
        (some (List.map outputAlphabet.invFun (codificaSaida (decideSAT φf))))
        (time.eval (codificaSoFormula φf).length)) : AFronteira :=
  TGLExt.TM2ExactConstructor.frontierOfExactOutputs
    tm inputAlphabet outputAlphabet time outputsFun

end TGLExt.PiIndexBoundFinTM2

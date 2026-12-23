import TGLExt.Fronteira418.PombosModuloTick
import TGLExt.Fronteira418.ListaIgualdadeTM2

/-!
# Comparação do candidato PHP com a fórmula recebida
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- O comparador polinomial concreto no alfabeto da fita. -/
noncomputable def comparadorFita_TM2 :
    Turing.TM2ComputableInPolyTime (fun p : List Simbolo × List Simbolo =>
      parListas Simbolo p.1 p.2) (fun b : Bool => [b])
      (fun p : List Simbolo × List Simbolo => decide (p.1 = p.2)) :=
  listEq_computableInPolyTime Simbolo

/-- A igualdade das codificações é a igualdade das fórmulas crua. -/
theorem decide_codificaSoFormula (f g : List (List (ℕ × Bool))) :
    decide (codificaSoFormula f = codificaSoFormula g) = decide (f = g) := by
  apply decide_eq_decide.mpr
  constructor
  · exact fun h => codificaSoFormula_injetiva h
  · exact congrArg codificaSoFormula

/-- Depois da montagem, o bit do comparador é a igualdade com o candidato cru. -/
theorem comparador_montagem (q : ℕ × ℕ) (f : List (List (ℕ × Bool))) :
    decide ((positivosPar q ++ negativosComFinal q) = codificaSoFormula f) =
      decide (aFormulaNaFita (phpCNF q.1 q.2) = f) := by
  rw [montagem_serial, decide_codificaSoFormula]

end Fronteira418

#print axioms Fronteira418.comparadorFita_TM2
#print axioms Fronteira418.decide_codificaSoFormula
#print axioms Fronteira418.comparador_montagem

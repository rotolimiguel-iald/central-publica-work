import TGLExt.Fronteira418.RodadaDoSentido
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.ListMap

set_option autoImplicit false

/-!
# Consulta com preservação do estado

Duas máquinas leem a mesma entrada: a consulta e a identidade do estado. A
saída é o bit da consulta seguido do estado intacto, pronto para a coleta.
-/

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open CLRS.Chapter34.Turing.PolyBuilder

/-- O decisor com sua saída vista apenas como uma lista de booleanos. -/
noncomputable def decisorComoLista
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => codificaSaida (decideSAT f)) :=
  { tm := D.tm
    inputAlphabet := D.inputAlphabet
    outputAlphabet := D.outputAlphabet
    time := D.time
    outputsFun := fun f => by simpa only [id_eq] using D.outputsFun f }

/-- Converte o bit do decisor para o alfabeto finito escolhido para o estado. -/
noncomputable def decisorComoSimbolos {Ω : Type} [Fintype Ω] (bitSymbol : Bool → Ω)
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => (codificaSaida (decideSAT f)).map bitSymbol) := by
  let B := decisorComoLista D
  let M := listMap_computableInPolyTime bitSymbol
  exact
    { tm := Turing.TM2Comp.compMachine B M
      inputAlphabet := Turing.TM2Comp.compInputAlphabet B M
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet B M
      time := Turing.TM2Comp.compTime B M
      outputsFun := Turing.TM2Comp.comp_outputsFun B M }

/-- A identidade de um estado codificado como palavra. -/
noncomputable def identidadeComoPalavra {S Ω : Type} [Fintype Ω] (eS : S → List Ω) :
    Turing.TM2ComputableInPolyTime eS id eS := by
  let I := Turing.idComputableInPolyTime eS
  exact
    { tm := I.tm
      inputAlphabet := I.inputAlphabet
      outputAlphabet := I.outputAlphabet
      time := I.time
      outputsFun := fun s => by simpa only [id_eq] using I.outputsFun s }

/-- Executa a consulta e preserva o estado, produzindo `bit ‖ estado`. -/
noncomputable def consultaComEstado {S Ω : Type} [Fintype Ω]
    (eS : S → List Ω) {consulta : S → FormulaCrua}
    (P : Turing.TM2ComputableInPolyTime eS codificaSoFormula consulta)
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (bitSymbol : Bool → Ω)
    (encode : Ω → UnaryFrameSym × UnaryFrameSym)
    (decode : UnaryFrameSym → UnaryFrameSym → Ω)
    (hleft : ∀ symbol, decode (encode symbol).1 (encode symbol).2 = symbol) :
    Turing.TM2ComputableInPolyTime eS id
      (fun s => (codificaSaida (decideSAT (consulta s))).map bitSymbol ++ eS s) := by
  let Q := decisorComoSimbolos bitSymbol D
  let C : Turing.TM2ComputableInPolyTime eS id
      (fun s => (codificaSaida (decideSAT (consulta s))).map bitSymbol) :=
    { tm := Turing.TM2Comp.compMachine P Q
      inputAlphabet := Turing.TM2Comp.compInputAlphabet P Q
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet P Q
      time := Turing.TM2Comp.compTime P Q
      outputsFun := Turing.TM2Comp.comp_outputsFun P Q }
  exact fixedPairSameInputConcat_computableInPolyTime
    encode decode hleft C (identidadeComoPalavra eS)

/-- O bit da fronteira no alfabeto da fita. -/
def bitParaSimbolo : Bool → Simbolo
  | false => .zero
  | true => .um

/-- A consulta afirmativa preservando a fórmula original: `bit ‖ fórmula`. -/
noncomputable def consultaTrueComFormula
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (F : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula (fixa true)) :
    Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => (codificaSaida (decideSAT (fixa true f))).map bitParaSimbolo ++
        codificaSoFormula f) :=
  consultaComEstado codificaSoFormula F D bitParaSimbolo
    encodeSimbolo decodeSimbolo decode_encodeSimbolo

/-- Execução da consulta com a fórmula preservada e o relógio da máquina montada. -/
noncomputable def consultaTrueComFormula_run
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (F : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula (fixa true))
    (f : FormulaCrua) :=
  (consultaTrueComFormula D F).outputsFun f

end Fronteira418

#print axioms Fronteira418.consultaTrueComFormula_run

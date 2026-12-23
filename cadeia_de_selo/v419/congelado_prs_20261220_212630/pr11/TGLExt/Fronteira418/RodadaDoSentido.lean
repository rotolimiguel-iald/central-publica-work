import TGLExt.Fronteira418.IteracaoDoSentido
import TGLExt.CLRSLean.Chapter_34.Section_34_1_Polynomial_Time.Composition

set_option autoImplicit false

/-!
# A primeira fase da rodada

`consultaTrue` executa a transformação `fixa true` e depois o decisor `D`.
O teorema de execução é o `outputsFun` da máquina composta, com seu polinômio
explícito; nenhuma consulta é contada como se fosse um passo elementar.
-/

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome

/-- A máquina concreta da consulta afirmativa, `D ∘ fixa true`. -/
noncomputable def consultaTrue
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (F : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula (fixa true)) :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida
      (fun f => decideSAT (fixa true f)) :=
  { tm := Turing.TM2Comp.compMachine F D
    inputAlphabet := Turing.TM2Comp.compInputAlphabet F D
    outputAlphabet := Turing.TM2Comp.compOutputAlphabet F D
    time := Turing.TM2Comp.compTime F D
    outputsFun := Turing.TM2Comp.comp_outputsFun F D }

/-- Execução da consulta afirmativa, com saída e relógio na própria máquina. -/
noncomputable def consultaTrue_run
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (F : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula (fixa true))
    (f : FormulaCrua) :
    Turing.TM2OutputsInTime (consultaTrue D F).tm
      (List.map (consultaTrue D F).inputAlphabet.invFun (codificaSoFormula f))
      (some (List.map (consultaTrue D F).outputAlphabet.invFun
        (codificaSaida (decideSAT (fixa true f)))))
      ((consultaTrue D F).time.eval (codificaSoFormula f).length) :=
  (consultaTrue D F).outputsFun f

/-- A consulta residual nunca custa ao decisor mais que sua execução na fórmula inicial. -/
theorem custo_decisor_da_consulta
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (f : FormulaCrua) :
    D.time.eval (codificaSoFormula (fixa true f)).length ≤
      D.time.eval (codificaSoFormula f).length :=
  Turing.TM2Comp.Polynomial.eval_mono_nat (codificaSoFormula_fixa_length true f)

end Fronteira418

#print axioms Fronteira418.consultaTrue_run
#print axioms Fronteira418.custo_decisor_da_consulta

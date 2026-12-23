import TGLExt.Fronteira418.GuardaResposta
import TGLExt.Fronteira418.FixaOnTape

set_option autoImplicit false

/-!
# A coleta condicional concreta

A resposta e a fórmula são recuperadas por filtros. As duas máquinas `fixa`
são executadas, a seleção usa o bit decidido por `D`, e a saída termina com a
testemunha ampliada. O único oráculo computacional restante é o decisor `D`.
-/

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open CLRS.Chapter34.Turing.PolyBuilder

/-- A fórmula de uma entrada comum, sem a testemunha. -/
noncomputable def formulaDaEntrada :
    Turing.TM2ComputableInPolyTime codificaEntrada codificaSoFormula Prod.fst := by
  let B := boundedLoop_computableInPolyTime corpoSoFormula
  exact
    { tm := B.tm
      inputAlphabet := B.inputAlphabet
      outputAlphabet := B.outputAlphabet
      time := B.time
      outputsFun := fun p => by
        simpa only [corpoSoFormula, soFormula_entrada, id_eq] using
          B.outputsFun (codificaEntrada p) }

/-- A fórmula da resposta no domínio semântico exigido por `fixaOnTape`. -/
noncomputable def formulaDaRespostaCodificada :
    Turing.TM2ComputableInPolyTime codificaRespostaParcial codificaSoFormula
      (fun p => p.2.1) :=
  { tm := formulaDaResposta.tm
    inputAlphabet := formulaDaResposta.inputAlphabet
    outputAlphabet := formulaDaResposta.outputAlphabet
    time := formulaDaResposta.time
    outputsFun := formulaDaResposta.outputsFun }

/-- Uma face da fórmula residual, pronta para a seleção. -/
noncomputable def ramoDaResposta (b : Bool) :
    Turing.TM2ComputableInPolyTime codificaRespostaParcial id
      (fun p => codificaSoFormula (fixa b p.2.1)) := by
  let F := fixaOnTape b
  let Q : Turing.TM2ComputableInPolyTime codificaRespostaParcial codificaSoFormula
      (fun p => fixa b p.2.1) :=
    { tm := Turing.TM2Comp.compMachine formulaDaRespostaCodificada F
      inputAlphabet := Turing.TM2Comp.compInputAlphabet formulaDaRespostaCodificada F
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet formulaDaRespostaCodificada F
      time := Turing.TM2Comp.compTime formulaDaRespostaCodificada F
      outputsFun := Turing.TM2Comp.comp_outputsFun formulaDaRespostaCodificada F }
  exact
    { tm := Q.tm
      inputAlphabet := Q.inputAlphabet
      outputAlphabet := Q.outputAlphabet
      time := Q.time
      outputsFun := fun p => by simpa only [id_eq] using Q.outputsFun p }

/-- A coleta concreta: fórmula escolhida pela guarda seguida da testemunha ampliada. -/
noncomputable def coletaOnTape :
    Turing.TM2ComputableInPolyTime codificaRespostaParcial codificaEntrada coletaParcial := by
  let S := selecaoEntreMaquinas guardaDaResposta
    (ramoDaResposta true) (ramoDaResposta false)
    encodeSimbolo decodeSimbolo decode_encodeSimbolo
  let J := fixedPairSameInputConcat_computableInPolyTime
    encodeSimbolo decodeSimbolo decode_encodeSimbolo S bitsDaResposta
  exact
    { tm := J.tm
      inputAlphabet := J.inputAlphabet
      outputAlphabet := J.outputAlphabet
      time := J.time
      outputsFun := fun p => by
        have run := J.outputsFun p
        simp only [id_eq] at run
        cases h : p.1 <;>
          simpa [coletaParcial, codificaEntrada, codificaSoFormula, codificaBits,
            List.append_assoc, List.map_nil, List.append_nil, List.nil_append, h] using run }

/-- A preparação da consulta afirmativa a partir de uma entrada comum. -/
noncomputable def preparacaoDaConsulta :
    Turing.TM2ComputableInPolyTime codificaEntrada codificaSoFormula consultaParcial := by
  let F := fixaOnTape true
  exact
    { tm := Turing.TM2Comp.compMachine formulaDaEntrada F
      inputAlphabet := Turing.TM2Comp.compInputAlphabet formulaDaEntrada F
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet formulaDaEntrada F
      time := Turing.TM2Comp.compTime formulaDaEntrada F
      outputsFun := Turing.TM2Comp.comp_outputsFun formulaDaEntrada F }

/-- A rodada completa depende apenas do decisor polinomial `D`. -/
noncomputable def maquinaDaRodadaConcreta
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    Turing.TM2ComputableInPolyTime codificaEntrada codificaEntrada
      (passoParcial decideSAT) :=
  maquinaDaRodada D preparacaoDaConsulta coletaOnTape

/-- Execução da rodada concreta, com saída e relógio explícitos. -/
noncomputable def round_run_concreto
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (s : EstadoParcial) :=
  (maquinaDaRodadaConcreta D).outputsFun s

end Fronteira418

#print axioms Fronteira418.coletaOnTape
#print axioms Fronteira418.round_run_concreto

import TGLExt.Fronteira418.ConsultaComEstado

set_option autoImplicit false

/-!
# A rodada completa, reduzida à coleta condicional

A consulta produz `(bit, estado)`; a coleta escolhe `fixa bit` e acrescenta o
bit à pilha. Com uma máquina polinomial para essa coleta, `round_run` é a
execução direta da composição das duas fases.
-/

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome

/-- Fórmula residual e bits já escritos; o contador pertence ao controlador do laço. -/
abbrev EstadoParcial := FormulaCrua × List Bool

/-- A consulta afirmativa sobre a fórmula do estado parcial. -/
def consultaParcial (s : EstadoParcial) : FormulaCrua := fixa true s.1

/-- A resposta da consulta acompanhada de todo o estado preservado. -/
abbrev RespostaParcial := Bool × EstadoParcial

/-- A palavra `bit ‖ fórmula ‖ bits`, exatamente a saída de `consultaComEstado`. -/
def codificaRespostaParcial (p : RespostaParcial) : List Simbolo :=
  (codificaSaida p.1).map bitParaSimbolo ++ codificaEntrada p.2

/-- A atualização funcional da rodada: escolher a face e acumular a letra. -/
def coletaParcial (p : RespostaParcial) : EstadoParcial :=
  (fixa p.1 p.2.1, p.1 :: p.2.2)

/-- O passo parcial executado pela composição consulta–coleta. -/
def passoParcial (σ : FormulaCrua → Bool) (s : EstadoParcial) : EstadoParcial :=
  let b := σ (consultaParcial s)
  (fixa b s.1, b :: s.2)

/-- Consulta afirmativa preservando fórmula e pilha. -/
noncomputable def consultaParcialComEstado
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (P : Turing.TM2ComputableInPolyTime codificaEntrada codificaSoFormula consultaParcial) :
    Turing.TM2ComputableInPolyTime codificaEntrada codificaRespostaParcial
      (fun s => (decideSAT (consultaParcial s), s)) := by
  let Q := consultaComEstado codificaEntrada P D bitParaSimbolo
    encodeSimbolo decodeSimbolo decode_encodeSimbolo
  exact
    { tm := Q.tm
      inputAlphabet := Q.inputAlphabet
      outputAlphabet := Q.outputAlphabet
      time := Q.time
      outputsFun := fun s => by
        have run := Q.outputsFun s
        simp only [id_eq] at run
        exact run }

/-- A máquina da rodada: consulta preservadora seguida da coleta condicional. -/
noncomputable def maquinaDaRodada
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (P : Turing.TM2ComputableInPolyTime codificaEntrada codificaSoFormula consultaParcial)
    (C : Turing.TM2ComputableInPolyTime codificaRespostaParcial codificaEntrada coletaParcial) :
    Turing.TM2ComputableInPolyTime codificaEntrada codificaEntrada
      (passoParcial decideSAT) := by
  let Q := consultaParcialComEstado D P
  exact
    { tm := Turing.TM2Comp.compMachine Q C
      inputAlphabet := Turing.TM2Comp.compInputAlphabet Q C
      outputAlphabet := Turing.TM2Comp.compOutputAlphabet Q C
      time := Turing.TM2Comp.compTime Q C
      outputsFun := fun s => by
        have run := Turing.TM2Comp.comp_outputsFun Q C s
        simpa [passoParcial, coletaParcial, consultaParcial, Function.comp_def] using run }

/-- Execução de uma rodada inteira, com a saída e o relógio da máquina composta. -/
noncomputable def round_run
    (D : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
    (P : Turing.TM2ComputableInPolyTime codificaEntrada codificaSoFormula consultaParcial)
    (C : Turing.TM2ComputableInPolyTime codificaRespostaParcial codificaEntrada coletaParcial)
    (s : EstadoParcial) :=
  (maquinaDaRodada D P C).outputsFun s

/-- O passo parcial é a parte de dados do passo com contador positivo. -/
theorem passoParcial_eq_passoSentido (σ : FormulaCrua → Bool) (n : ℕ) (s : EstadoParcial) :
    (passoSentido σ (n + 1, s.1, s.2)).2 = passoParcial σ s := by
  rfl

end Fronteira418

#print axioms Fronteira418.round_run
#print axioms Fronteira418.passoParcial_eq_passoSentido

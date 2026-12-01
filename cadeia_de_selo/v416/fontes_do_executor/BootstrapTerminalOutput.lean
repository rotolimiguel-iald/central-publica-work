import BootstrapBookEncoding
import TGLExt.AMaquinaVerificaHabitante
import TGLExt.AFronteiraNaLinguaClassica

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
The terminal-output block for the ORDEM-011 r2 bootstrap.

This is a fixed finite TM2 component, intended to be entered only after the
bootstrap has produced a Boolean signal.  The signal lives on a private stack;
it is not smuggled into the formula input and the machine is not parameterized
by the answer.  The block clears every stack of the concrete bootstrap, writes
exactly `codificaSaida b`, resets its finite controller, and halts in the exact
`Turing.haltList` configuration used by Mathlib.

Consequently this file proves a compositional transition, not an `outputsFun`
from `codificaSoFormula` to `decideSAT`: arrival of a signal, and the cost of
the preceding search, remain separate obligations.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica
open TGLExt.TraducaoTuring
open TGLExt.AMorteEARessurreicao
open TGLExt.ODentroOuMorto
open TGLExt.BootstrapReadStep
open TGLExt.AVerificadoraTM2
open TGLExt.AMaquinaVerifica
open Turing Turing.TM2.Stmt

/-- The seven stacks of `maquinaSubida`, plus a private Boolean signal stack. -/
inductive PilhaTerminal where
  | entrada | saida | espectro | ponto | espectrosSalvos | pontosSalvos | livro | sinal
  deriving DecidableEq, Fintype

/-- One finite label for each cleanup, then write/halt and a malformed sink. -/
inductive FaseTerminal where
  | limpaSaida | limpaEntrada | limpaEspectro | limpaPonto
  | limpaEspectrosSalvos | limpaPontosSalvos | limpaLivro
  | escreve | para | falha
  deriving DecidableEq, Fintype

/-- Only a Boolean head and an emptiness flag are cached outside the stacks. -/
structure ControleTerminal where
  lido : Option Bool
  temTopo : Bool
  deriving DecidableEq, Fintype

def controleTerminalInicial : ControleTerminal := ⟨none, false⟩

/-- The fixed terminal writer.  Its definition is independent of every input
    formula, execution depth, history and terminal bit. -/
def maquinaTerminal : Turing.FinTM2 where
  K := PilhaTerminal
  k₀ := PilhaTerminal.entrada
  k₁ := PilhaTerminal.saida
  Γ := fun k => match k with
    | PilhaTerminal.entrada => Simbolo
    | PilhaTerminal.saida => Bool
    | PilhaTerminal.sinal => Bool
    | _ => CelulaB
  Λ := FaseTerminal
  main := FaseTerminal.limpaSaida
  σ := ControleTerminal
  initialState := controleTerminalInicial
  m := fun l =>
    match l with
    | FaseTerminal.limpaSaida =>
      pop PilhaTerminal.saida (fun s x => { s with temTopo := x.isSome })
        (branch (fun s => s.temTopo)
          (goto fun _ => FaseTerminal.limpaSaida)
          (goto fun _ => FaseTerminal.limpaEntrada))
    | FaseTerminal.limpaEntrada =>
      pop PilhaTerminal.entrada (fun s x => { s with temTopo := x.isSome })
        (branch (fun s => s.temTopo)
          (goto fun _ => FaseTerminal.limpaEntrada)
          (goto fun _ => FaseTerminal.limpaEspectro))
    | FaseTerminal.limpaEspectro =>
      pop PilhaTerminal.espectro (fun s x => { s with temTopo := x.isSome })
        (branch (fun s => s.temTopo)
          (goto fun _ => FaseTerminal.limpaEspectro)
          (goto fun _ => FaseTerminal.limpaPonto))
    | FaseTerminal.limpaPonto =>
      pop PilhaTerminal.ponto (fun s x => { s with temTopo := x.isSome })
        (branch (fun s => s.temTopo)
          (goto fun _ => FaseTerminal.limpaPonto)
          (goto fun _ => FaseTerminal.limpaEspectrosSalvos))
    | FaseTerminal.limpaEspectrosSalvos =>
      pop PilhaTerminal.espectrosSalvos (fun s x => { s with temTopo := x.isSome })
        (branch (fun s => s.temTopo)
          (goto fun _ => FaseTerminal.limpaEspectrosSalvos)
          (goto fun _ => FaseTerminal.limpaPontosSalvos))
    | FaseTerminal.limpaPontosSalvos =>
      pop PilhaTerminal.pontosSalvos (fun s x => { s with temTopo := x.isSome })
        (branch (fun s => s.temTopo)
          (goto fun _ => FaseTerminal.limpaPontosSalvos)
          (goto fun _ => FaseTerminal.limpaLivro))
    | FaseTerminal.limpaLivro =>
      pop PilhaTerminal.livro (fun s x => { s with temTopo := x.isSome })
        (branch (fun s => s.temTopo)
          (goto fun _ => FaseTerminal.limpaLivro)
          (goto fun _ => FaseTerminal.escreve))
    | FaseTerminal.escreve =>
      pop PilhaTerminal.sinal (fun s x => { s with lido := x, temTopo := x.isSome })
        (branch (fun s => s.temTopo)
          (push PilhaTerminal.saida (fun s => s.lido.getD false)
            (load (fun _ => controleTerminalInicial)
              (goto fun _ => FaseTerminal.para)))
          (goto fun _ => FaseTerminal.falha))
    | FaseTerminal.para => halt
    | FaseTerminal.falha => halt

/-- All dependent stack types are displayed in one constructor. -/
def pilhasTerminal (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (sinal : List Bool) : ∀ k : PilhaTerminal, List (maquinaTerminal.Γ k)
  | PilhaTerminal.entrada => entrada
  | PilhaTerminal.saida => saida
  | PilhaTerminal.espectro => espectro
  | PilhaTerminal.ponto => ponto
  | PilhaTerminal.espectrosSalvos => espectrosSalvos
  | PilhaTerminal.pontosSalvos => pontosSalvos
  | PilhaTerminal.livro => livro
  | PilhaTerminal.sinal => sinal

def configTerminal (l : Option FaseTerminal) (v : ControleTerminal)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (sinal : List Bool) : maquinaTerminal.Cfg :=
  ⟨l, v, pilhasTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos livro sinal⟩

/-- The finite-control cardinalities are fixed, hence independent of input. -/
theorem controle_terminal_finito :
    Fintype.card PilhaTerminal = 8 ∧
      Fintype.card FaseTerminal = 10 ∧
      Fintype.card ControleTerminal = 6 := by
  decide

/-- The auxiliary alphabet contract, deliberately without an `outputsFun`. -/
def auxiliarTerminal : Turing.TM2ComputableAux Simbolo Bool where
  tm := maquinaTerminal
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _

theorem passo_limpaSaida_cons (v : ControleTerminal) (b : Bool)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaSaida) v entrada (b :: saida)
        espectro ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaSaida) { v with temTopo := true }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaSaida_nil (v : ControleTerminal) (entrada : List Simbolo)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaSaida) v entrada []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEntrada) { v with temTopo := false }
        entrada [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaEntrada_cons (v : ControleTerminal) (s : Simbolo)
    (entrada : List Simbolo) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEntrada) v (s :: entrada) []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEntrada) { v with temTopo := true }
        entrada [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaEntrada_nil (v : ControleTerminal)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEntrada) v [] []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEspectro) { v with temTopo := false }
        [] [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal]
  congr
  funext k
  cases k <;> rfl

theorem passo_terminal_limpaEspectro_cons (v : ControleTerminal) (x : CelulaB)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEspectro) v [] [] (x :: espectro)
        ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEspectro) { v with temTopo := true }
        [] [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_terminal_limpaEspectro_nil (v : ControleTerminal)
    (ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEspectro) v [] [] []
        ponto espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaPonto) { v with temTopo := false }
        [] [] [] ponto espectrosSalvos pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal]
  congr
  funext k
  cases k <;> rfl

theorem passo_terminal_limpaPonto_cons (v : ControleTerminal) (x : CelulaB)
    (ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaPonto) v [] [] [] (x :: ponto)
        espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaPonto) { v with temTopo := true }
        [] [] [] ponto espectrosSalvos pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_terminal_limpaPonto_nil (v : ControleTerminal)
    (espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaPonto) v [] [] [] []
        espectrosSalvos pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEspectrosSalvos)
        { v with temTopo := false } [] [] [] [] espectrosSalvos pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaEspectrosSalvos_cons (v : ControleTerminal) (x : CelulaB)
    (espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEspectrosSalvos) v [] [] [] []
        (x :: espectrosSalvos) pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaEspectrosSalvos)
        { v with temTopo := true } [] [] [] [] espectrosSalvos pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaEspectrosSalvos_nil (v : ControleTerminal)
    (pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaEspectrosSalvos) v [] [] [] [] []
        pontosSalvos livro sinal) =
      some (configTerminal (some FaseTerminal.limpaPontosSalvos)
        { v with temTopo := false } [] [] [] [] [] pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaPontosSalvos_cons (v : ControleTerminal) (x : CelulaB)
    (pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaPontosSalvos) v [] [] [] [] []
        (x :: pontosSalvos) livro sinal) =
      some (configTerminal (some FaseTerminal.limpaPontosSalvos)
        { v with temTopo := true } [] [] [] [] [] pontosSalvos livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaPontosSalvos_nil (v : ControleTerminal)
    (livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaPontosSalvos) v [] [] [] [] [] [] livro sinal) =
      some (configTerminal (some FaseTerminal.limpaLivro) { v with temTopo := false }
        [] [] [] [] [] [] livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaLivro_cons (v : ControleTerminal) (x : CelulaB)
    (livro : List CelulaB) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaLivro) v [] [] [] [] [] []
        (x :: livro) sinal) =
      some (configTerminal (some FaseTerminal.limpaLivro) { v with temTopo := true }
        [] [] [] [] [] [] livro sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaLivro_nil (v : ControleTerminal) (sinal : List Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.limpaLivro) v [] [] [] [] [] [] [] sinal) =
      some (configTerminal (some FaseTerminal.escreve) { v with temTopo := false }
        [] [] [] [] [] [] [] sinal) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal]
  congr
  funext k
  cases k <;> rfl

theorem passo_escreve_sinal (v : ControleTerminal) (b : Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.escreve) v [] [] [] [] [] [] [] [b]) =
      some (configTerminal (some FaseTerminal.para) controleTerminalInicial
        [] (codificaSaida b) [] [] [] [] [] []) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal, pilhasTerminal, controleTerminalInicial, codificaSaida,
    List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_para_halt (b : Bool) :
    maquinaTerminal.step
      (configTerminal (some FaseTerminal.para) controleTerminalInicial
        [] (codificaSaida b) [] [] [] [] [] []) =
      some (configTerminal none controleTerminalInicial
        [] (codificaSaida b) [] [] [] [] [] []) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaTerminal, Turing.TM2.stepAux,
    configTerminal]
  rfl

/-- One step per old output cell, plus the empty-stack observation. -/
theorem limpaSaida_fecha (v : ControleTerminal) (entrada : List Simbolo)
    (saida : List Bool) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaSaida) v entrada saida
        espectro ponto espectrosSalvos pontosSalvos livro sinal) (saida.length + 1) =
      some (configTerminal (some FaseTerminal.limpaEntrada) { v with temTopo := false }
        entrada [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := by
  induction saida generalizing v with
  | nil =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaSaida) v entrada []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) 1 = _
    rw [correr, passo_limpaSaida_nil]
    rfl
  | cons b saida ih =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaSaida) v entrada (b :: saida)
        espectro ponto espectrosSalvos pontosSalvos livro sinal) (saida.length + 1 + 1) = _
    rw [correr, passo_limpaSaida_cons]
    simpa using ih { v with temTopo := true }

theorem limpaEntrada_fecha (v : ControleTerminal) (entrada : List Simbolo)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEntrada) v entrada []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) (entrada.length + 1) =
      some (configTerminal (some FaseTerminal.limpaEspectro) { v with temTopo := false }
        [] [] espectro ponto espectrosSalvos pontosSalvos livro sinal) := by
  induction entrada generalizing v with
  | nil =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEntrada) v [] []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) 1 = _
    rw [correr, passo_limpaEntrada_nil]
    rfl
  | cons s entrada ih =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEntrada) v (s :: entrada) []
        espectro ponto espectrosSalvos pontosSalvos livro sinal) (entrada.length + 1 + 1) = _
    rw [correr, passo_limpaEntrada_cons]
    simpa using ih { v with temTopo := true }

theorem limpaEspectro_fecha_terminal (v : ControleTerminal) (espectro ponto
    espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEspectro) v [] [] espectro
        ponto espectrosSalvos pontosSalvos livro sinal) (espectro.length + 1) =
      some (configTerminal (some FaseTerminal.limpaPonto) { v with temTopo := false }
        [] [] [] ponto espectrosSalvos pontosSalvos livro sinal) := by
  induction espectro generalizing v with
  | nil =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEspectro) v [] [] []
        ponto espectrosSalvos pontosSalvos livro sinal) 1 = _
    rw [correr, passo_terminal_limpaEspectro_nil]
    rfl
  | cons x espectro ih =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEspectro) v [] [] (x :: espectro)
        ponto espectrosSalvos pontosSalvos livro sinal) (espectro.length + 1 + 1) = _
    rw [correr, passo_terminal_limpaEspectro_cons]
    simpa using ih { v with temTopo := true }

theorem limpaPonto_fecha_terminal (v : ControleTerminal) (ponto
    espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaPonto) v [] [] [] ponto
        espectrosSalvos pontosSalvos livro sinal) (ponto.length + 1) =
      some (configTerminal (some FaseTerminal.limpaEspectrosSalvos)
        { v with temTopo := false } [] [] [] [] espectrosSalvos pontosSalvos livro sinal) := by
  induction ponto generalizing v with
  | nil =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaPonto) v [] [] [] []
        espectrosSalvos pontosSalvos livro sinal) 1 = _
    rw [correr, passo_terminal_limpaPonto_nil]
    rfl
  | cons x ponto ih =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaPonto) v [] [] [] (x :: ponto)
        espectrosSalvos pontosSalvos livro sinal) (ponto.length + 1 + 1) = _
    rw [correr, passo_terminal_limpaPonto_cons]
    simpa using ih { v with temTopo := true }

theorem limpaEspectrosSalvos_fecha (v : ControleTerminal)
    (espectrosSalvos pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEspectrosSalvos) v [] [] [] []
        espectrosSalvos pontosSalvos livro sinal) (espectrosSalvos.length + 1) =
      some (configTerminal (some FaseTerminal.limpaPontosSalvos)
        { v with temTopo := false } [] [] [] [] [] pontosSalvos livro sinal) := by
  induction espectrosSalvos generalizing v with
  | nil =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEspectrosSalvos) v [] [] [] [] []
        pontosSalvos livro sinal) 1 = _
    rw [correr, passo_limpaEspectrosSalvos_nil]
    rfl
  | cons x espectrosSalvos ih =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaEspectrosSalvos) v [] [] [] []
        (x :: espectrosSalvos) pontosSalvos livro sinal) (espectrosSalvos.length + 1 + 1) = _
    rw [correr, passo_limpaEspectrosSalvos_cons]
    simpa using ih { v with temTopo := true }

theorem limpaPontosSalvos_fecha (v : ControleTerminal)
    (pontosSalvos livro : List CelulaB) (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaPontosSalvos) v [] [] [] [] []
        pontosSalvos livro sinal) (pontosSalvos.length + 1) =
      some (configTerminal (some FaseTerminal.limpaLivro) { v with temTopo := false }
        [] [] [] [] [] [] livro sinal) := by
  induction pontosSalvos generalizing v with
  | nil =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaPontosSalvos) v [] [] [] [] [] []
        livro sinal) 1 = _
    rw [correr, passo_limpaPontosSalvos_nil]
    rfl
  | cons x pontosSalvos ih =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaPontosSalvos) v [] [] [] [] []
        (x :: pontosSalvos) livro sinal) (pontosSalvos.length + 1 + 1) = _
    rw [correr, passo_limpaPontosSalvos_cons]
    simpa using ih { v with temTopo := true }

theorem limpaLivro_fecha (v : ControleTerminal) (livro : List CelulaB)
    (sinal : List Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaLivro) v [] [] [] [] [] [] livro sinal)
      (livro.length + 1) =
      some (configTerminal (some FaseTerminal.escreve) { v with temTopo := false }
        [] [] [] [] [] [] [] sinal) := by
  induction livro generalizing v with
  | nil =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaLivro) v [] [] [] [] [] [] [] sinal) 1 = _
    rw [correr, passo_limpaLivro_nil]
    rfl
  | cons x livro ih =>
    show correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaLivro) v [] [] [] [] [] []
        (x :: livro) sinal) (livro.length + 1 + 1) = _
    rw [correr, passo_limpaLivro_cons]
    simpa using ih { v with temTopo := true }

/-- Reading the singleton signal, writing it, resetting the state, and executing
    the halt label take exactly two TM2 steps. -/
theorem escreve_e_para_fecha (v : ControleTerminal) (b : Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.escreve) v [] [] [] [] [] [] [] [b]) 2 =
      some (configTerminal none controleTerminalInicial
        [] (codificaSaida b) [] [] [] [] [] []) := by
  simp only [correr, passo_escreve_sinal, passo_para_halt]

/-- Exact local fuel: one step per cleared cell, seven empty observations,
    one write step and one halt step. -/
def custoTerminal (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) : ℕ :=
  (saida.length + 1) + ((entrada.length + 1) + ((espectro.length + 1) +
    ((ponto.length + 1) + ((espectrosSalvos.length + 1) +
      ((pontosSalvos.length + 1) + ((livro.length + 1) + 2))))))

theorem custoTerminal_exato (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    custoTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos livro =
      saida.length + entrada.length + espectro.length + ponto.length +
        espectrosSalvos.length + pontosSalvos.length + livro.length + 9 := by
  unfold custoTerminal
  omega

/-- Mathlib's final configuration has initial state, no label, only the output
    stack populated, and every other stack empty. -/
theorem configTerminal_final_eq_haltList (b : Bool) :
    configTerminal none controleTerminalInicial
      [] (codificaSaida b) [] [] [] [] [] [] =
      Turing.haltList maquinaTerminal (codificaSaida b) := by
  simp [Turing.haltList, configTerminal, maquinaTerminal,
    controleTerminalInicial]
  congr
  funext k
  cases k <;> rfl

/-- Exact compositional run from a produced signal to Mathlib's `haltList`. -/
theorem terminal_fecha (v : ControleTerminal) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (b : Bool) :
    correr maquinaTerminal
      (configTerminal (some FaseTerminal.limpaSaida) v entrada saida
        espectro ponto espectrosSalvos pontosSalvos livro [b])
      (custoTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos livro) =
      some (Turing.haltList maquinaTerminal (codificaSaida b)) := by
  unfold custoTerminal
  rw [correr_add, limpaSaida_fecha]
  simp only [Option.bind_some]
  rw [correr_add, limpaEntrada_fecha]
  simp only [Option.bind_some]
  rw [correr_add, limpaEspectro_fecha_terminal]
  simp only [Option.bind_some]
  rw [correr_add, limpaPonto_fecha_terminal]
  simp only [Option.bind_some]
  rw [correr_add, limpaEspectrosSalvos_fecha]
  simp only [Option.bind_some]
  rw [correr_add, limpaPontosSalvos_fecha]
  simp only [Option.bind_some]
  rw [correr_add, limpaLivro_fecha]
  simp only [Option.bind_some]
  rw [escreve_e_para_fecha, configTerminal_final_eq_haltList]

/-- The exact Mathlib evaluation contract for this composition boundary.  It
    intentionally starts from an explicit internal configuration, not
    `initList`, because `initList` has no produced signal stack. -/
def TerminalBlockOutputsInTime (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (b : Bool) : Prop :=
  Nonempty (StateTransition.EvalsToInTime maquinaTerminal.step
    (configTerminal (some FaseTerminal.limpaSaida) controleTerminalInicial entrada saida
      espectro ponto espectrosSalvos pontosSalvos livro [b])
    (some (Turing.haltList maquinaTerminal (codificaSaida b)))
    (custoTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos livro))

theorem terminal_block_outputs_in_time (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) (b : Bool) :
    TerminalBlockOutputsInTime entrada saida espectro ponto
      espectrosSalvos pontosSalvos livro b := by
  have hrun := terminal_fecha controleTerminalInicial entrada saida
    espectro ponto espectrosSalvos pontosSalvos livro b
  obtain ⟨k, hk, hiter⟩ := ponte_correr_para maquinaTerminal
    (configTerminal (some FaseTerminal.limpaSaida) controleTerminalInicial entrada saida
      espectro ponto espectrosSalvos pontosSalvos livro [b])
    (custoTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos livro)
  exact ⟨⟨⟨k, hiter.trans hrun⟩, hk⟩⟩

/-- The book contributes its full serialized size to cleanup.  Reachability
    bounds each record, but this theorem deliberately leaves `book.length`. -/
theorem custoTerminal_livro_alcancavel_le {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (h : readRun φ (initialConfig φ) k = .inl c)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos : List CelulaB) :
    custoTerminal entrada saida espectro ponto espectrosSalvos pontosSalvos
        (encodeBook c.livro) ≤
      saida.length + entrada.length + espectro.length + ponto.length +
        espectrosSalvos.length + pontosSalvos.length +
          c.livro.length * (n * (n + 2) + n + 2) + 9 := by
  rw [custoTerminal_exato]
  have hb := reachable_book_encoding_bound φ k c h
  omega

/-- Any signal reached by the real bootstrap is semantically exact, and the
    fixed block then writes that same bit.  No arrival bound is asserted. -/
theorem readRun_signal_feeds_terminal {n : ℕ} (φ : CNF n) (k : ℕ) (b : Bool)
    (saida : List Bool) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (h : readRun φ (initialConfig φ) k = .inr b) :
    (b = true ↔ SAT φ) ∧
      TerminalBlockOutputsInTime (codificaSoFormula (aFormulaNaFita φ)) saida
        espectro ponto espectrosSalvos pontosSalvos livro b := by
  exact ⟨first_signal_is_exact φ k b h,
    terminal_block_outputs_in_time (codificaSoFormula (aFormulaNaFita φ)) saida
      espectro ponto espectrosSalvos pontosSalvos livro b⟩

theorem readStep_true_feeds_terminal {n : ℕ} (φ : CNF n) (c : Config n)
    (saida : List Bool) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (h : readStep φ c = .inr true) :
    SAT φ ∧ TerminalBlockOutputsInTime (codificaSoFormula (aFormulaNaFita φ)) saida
      espectro ponto espectrosSalvos pontosSalvos livro true := by
  exact ⟨readStep_true_is_sound φ c h,
    terminal_block_outputs_in_time (codificaSoFormula (aFormulaNaFita φ)) saida
      espectro ponto espectrosSalvos pontosSalvos livro true⟩

/-- A reached `false` signal is therefore a correct negative terminal and the
    fixed block writes exactly `false`.  This remains conditional on arrival. -/
theorem readRun_false_feeds_terminal {n : ℕ} (φ : CNF n) (k : ℕ)
    (saida : List Bool) (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB)
    (h : readRun φ (initialConfig φ) k = .inr false) :
    ¬ SAT φ ∧ TerminalBlockOutputsInTime (codificaSoFormula (aFormulaNaFita φ)) saida
      espectro ponto espectrosSalvos pontosSalvos livro false := by
  constructor
  · intro hs
    have hf : false = true := (first_signal_is_exact φ k false h).2 hs
    cases hf
  · exact terminal_block_outputs_in_time (codificaSoFormula (aFormulaNaFita φ)) saida
      espectro ponto espectrosSalvos pontosSalvos livro false

#print axioms controle_terminal_finito
#print axioms custoTerminal_exato
#print axioms configTerminal_final_eq_haltList
#print axioms terminal_fecha
#print axioms terminal_block_outputs_in_time
#print axioms custoTerminal_livro_alcancavel_le
#print axioms readRun_signal_feeds_terminal
#print axioms readStep_true_feeds_terminal
#print axioms readRun_false_feeds_terminal

end TGLExt.BootstrapTM2Realization

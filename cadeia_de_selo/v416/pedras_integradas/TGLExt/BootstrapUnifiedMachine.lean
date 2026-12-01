import TGLExt.BootstrapSaveRoundTrip
import TGLExt.BootstrapTerminalOutput

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
A single fixed `FinTM2` containing the proved save/restore block and the proved
terminal writer.  The union has both private stacks: `auxiliar` is used only by
the save/restore phase and `sinal` is preserved until the terminal phase.

This is an internal composition boundary.  It does not start at `initList`,
does not construct the Boolean signal, and is not a complete SAT machine.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open Turing Turing.TM2.Stmt

inductive PilhaUnified where
  | entrada | saida | espectro | ponto | espectrosSalvos | pontosSalvos
  | livro | auxiliar | sinal
  deriving DecidableEq, Fintype

@[reducible] def alfabetoUnified : PilhaUnified → Type
  | .entrada => Simbolo
  | .saida => Bool
  | .sinal => Bool
  | _ => CelulaB

inductive FaseUnified where
  | save : FaseSave → FaseUnified
  | terminal : FaseTerminal → FaseUnified
  deriving DecidableEq, Fintype

structure ControleUnified where
  save : ControleSave
  terminal : ControleTerminal
  deriving DecidableEq, Fintype

def controleSaveRetorno : ControleSave := ⟨some CelulaB.fimQuadro⟩

def controleUnifiedInicial : ControleUnified :=
  ⟨controleSaveRetorno, controleTerminalInicial⟩

def injSaveStack : PilhaSave → PilhaUnified
  | .entrada => .entrada
  | .saida => .saida
  | .espectro => .espectro
  | .ponto => .ponto
  | .espectrosSalvos => .espectrosSalvos
  | .pontosSalvos => .pontosSalvos
  | .livro => .livro
  | .auxiliar => .auxiliar

def injTerminalStack : PilhaTerminal → PilhaUnified
  | .entrada => .entrada
  | .saida => .saida
  | .espectro => .espectro
  | .ponto => .ponto
  | .espectrosSalvos => .espectrosSalvos
  | .pontosSalvos => .pontosSalvos
  | .livro => .livro
  | .sinal => .sinal

@[reducible] def equivSaveCell (k : PilhaSave) :
    maquinaSave.Γ k ≃ alfabetoUnified (injSaveStack k) := by
  cases k <;> exact Equiv.refl _

@[reducible] def equivTerminalCell (k : PilhaTerminal) :
    maquinaTerminal.Γ k ≃ alfabetoUnified (injTerminalStack k) := by
  cases k <;> exact Equiv.refl _

def liftSaveStmt :
    Turing.TM2.Stmt maquinaSave.Γ FaseSave ControleSave →
      Turing.TM2.Stmt alfabetoUnified FaseUnified ControleUnified
  | .push k f q =>
      match k with
      | .entrada => push .entrada (fun u => f u.save) (liftSaveStmt q)
      | .saida => push .saida (fun u => f u.save) (liftSaveStmt q)
      | .espectro => push .espectro (fun u => f u.save) (liftSaveStmt q)
      | .ponto => push .ponto (fun u => f u.save) (liftSaveStmt q)
      | .espectrosSalvos =>
          push .espectrosSalvos (fun u => f u.save) (liftSaveStmt q)
      | .pontosSalvos => push .pontosSalvos (fun u => f u.save) (liftSaveStmt q)
      | .livro => push .livro (fun u => f u.save) (liftSaveStmt q)
      | .auxiliar => push .auxiliar (fun u => f u.save) (liftSaveStmt q)
  | .peek k f q =>
      match k with
      | .entrada => peek .entrada (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .saida => peek .saida (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .espectro =>
          peek .espectro (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .ponto => peek .ponto (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .espectrosSalvos =>
          peek .espectrosSalvos (fun u x => { u with save := f u.save x })
            (liftSaveStmt q)
      | .pontosSalvos =>
          peek .pontosSalvos (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .livro => peek .livro (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .auxiliar =>
          peek .auxiliar (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
  | .pop k f q =>
      match k with
      | .entrada => pop .entrada (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .saida => pop .saida (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .espectro => pop .espectro (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .ponto => pop .ponto (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .espectrosSalvos =>
          pop .espectrosSalvos (fun u x => { u with save := f u.save x })
            (liftSaveStmt q)
      | .pontosSalvos =>
          pop .pontosSalvos (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .livro => pop .livro (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
      | .auxiliar => pop .auxiliar (fun u x => { u with save := f u.save x }) (liftSaveStmt q)
  | .load f q =>
      load (fun u => { u with save := f u.save }) (liftSaveStmt q)
  | .branch f q₁ q₂ =>
      branch (fun u => f u.save) (liftSaveStmt q₁) (liftSaveStmt q₂)
  | .goto f => goto (fun u => .save (f u.save))
  | .halt => halt

def liftTerminalStmt :
    Turing.TM2.Stmt maquinaTerminal.Γ FaseTerminal ControleTerminal →
      Turing.TM2.Stmt alfabetoUnified FaseUnified ControleUnified
  | .push k f q =>
      match k with
      | .entrada => push .entrada (fun u => f u.terminal) (liftTerminalStmt q)
      | .saida => push .saida (fun u => f u.terminal) (liftTerminalStmt q)
      | .espectro => push .espectro (fun u => f u.terminal) (liftTerminalStmt q)
      | .ponto => push .ponto (fun u => f u.terminal) (liftTerminalStmt q)
      | .espectrosSalvos =>
          push .espectrosSalvos (fun u => f u.terminal) (liftTerminalStmt q)
      | .pontosSalvos =>
          push .pontosSalvos (fun u => f u.terminal) (liftTerminalStmt q)
      | .livro => push .livro (fun u => f u.terminal) (liftTerminalStmt q)
      | .sinal => push .sinal (fun u => f u.terminal) (liftTerminalStmt q)
  | .peek k f q =>
      match k with
      | .entrada =>
          peek .entrada (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .saida =>
          peek .saida (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .espectro =>
          peek .espectro (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .ponto =>
          peek .ponto (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .espectrosSalvos =>
          peek .espectrosSalvos (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .pontosSalvos =>
          peek .pontosSalvos (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .livro =>
          peek .livro (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .sinal =>
          peek .sinal (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
  | .pop k f q =>
      match k with
      | .entrada =>
          pop .entrada (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .saida =>
          pop .saida (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .espectro =>
          pop .espectro (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .ponto => pop .ponto (fun u x => { u with terminal := f u.terminal x })
          (liftTerminalStmt q)
      | .espectrosSalvos =>
          pop .espectrosSalvos (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .pontosSalvos =>
          pop .pontosSalvos (fun u x => { u with terminal := f u.terminal x })
            (liftTerminalStmt q)
      | .livro =>
          pop .livro (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
      | .sinal =>
          pop .sinal (fun u x => { u with terminal := f u.terminal x }) (liftTerminalStmt q)
  | .load f q =>
      load (fun u => { u with terminal := f u.terminal }) (liftTerminalStmt q)
  | .branch f q₁ q₂ =>
      branch (fun u => f u.terminal) (liftTerminalStmt q₁) (liftTerminalStmt q₂)
  | .goto f => goto (fun u => .terminal (f u.terminal))
  | .halt => halt

/-- One fixed transition table.  `save retorno` is the sole bridge between
    the two already proved components. -/
@[reducible] def maquinaUnified : Turing.FinTM2 where
  K := PilhaUnified
  k₀ := .entrada
  k₁ := .saida
  Γ := alfabetoUnified
  Λ := FaseUnified
  main := .save .marcaEspectro
  σ := ControleUnified
  initialState := controleUnifiedInicial
  m := fun l =>
    match l with
    | .save .retorno => goto (fun _ => .terminal .limpaSaida)
    | .save l => liftSaveStmt (maquinaSave.m l)
    | .terminal l => liftTerminalStmt (maquinaTerminal.m l)

def pilhasUnified (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB)
    (sinal : List Bool) : ∀ k : PilhaUnified, List (maquinaUnified.Γ k)
  | .entrada => entrada
  | .saida => saida
  | .espectro => espectro
  | .ponto => ponto
  | .espectrosSalvos => espectrosSalvos
  | .pontosSalvos => pontosSalvos
  | .livro => livro
  | .auxiliar => auxiliar
  | .sinal => sinal

def configUnified (l : Option FaseUnified) (v : ControleUnified)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB)
    (sinal : List Bool) : maquinaUnified.Cfg :=
  ⟨l, v, pilhasUnified entrada saida espectro ponto espectrosSalvos
    pontosSalvos livro auxiliar sinal⟩

@[reducible] def embedSaveStacks (S : ∀ k, List (maquinaSave.Γ k)) (sinal : List Bool) :
    ∀ k, List (maquinaUnified.Γ k)
  | .entrada => S .entrada
  | .saida => S .saida
  | .espectro => S .espectro
  | .ponto => S .ponto
  | .espectrosSalvos => S .espectrosSalvos
  | .pontosSalvos => S .pontosSalvos
  | .livro => S .livro
  | .auxiliar => S .auxiliar
  | .sinal => sinal

@[reducible] def embedSaveCfg (c : maquinaSave.Cfg) (sinal : List Bool) : maquinaUnified.Cfg :=
  ⟨c.l.map .save, ⟨c.var, controleTerminalInicial⟩, embedSaveStacks c.stk sinal⟩

@[reducible] def embedTerminalStacks (S : ∀ k, List (maquinaTerminal.Γ k))
    (auxiliar : List CelulaB) : ∀ k, List (maquinaUnified.Γ k)
  | .entrada => S .entrada
  | .saida => S .saida
  | .espectro => S .espectro
  | .ponto => S .ponto
  | .espectrosSalvos => S .espectrosSalvos
  | .pontosSalvos => S .pontosSalvos
  | .livro => S .livro
  | .auxiliar => auxiliar
  | .sinal => S .sinal

@[reducible] def embedTerminalCfg (c : maquinaTerminal.Cfg) (auxiliar : List CelulaB) :
    maquinaUnified.Cfg :=
  ⟨c.l.map .terminal, ⟨controleSaveRetorno, c.var⟩,
    embedTerminalStacks c.stk auxiliar⟩

def auxiliarUnified : Turing.TM2ComputableAux Simbolo Bool where
  tm := maquinaUnified
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _

theorem controle_unified_finito :
    Fintype.card PilhaUnified = 9 ∧
      Fintype.card FaseUnified = 28 := by
  decide

end TGLExt.BootstrapTM2Realization

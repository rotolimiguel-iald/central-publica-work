import BootstrapUpFrames

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Concrete finite-control machine that materializes the two frames consumed by
`maquinaSubida`.

For each current payload the machine first pushes an unambiguous delimiter on
the corresponding saved stack.  It then pops every current cell, copies it to
the saved stack and to a shared auxiliary stack, and finally restores the
current stack from that auxiliary stack.  Input, output, book, and old saved
tails are never inspected or rewritten.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open Turing Turing.TM2.Stmt

inductive PilhaSave where
  | entrada | saida | espectro | ponto | espectrosSalvos | pontosSalvos | livro | auxiliar
  deriving DecidableEq, Fintype

inductive FaseSave where
  | marcaEspectro
  | leEspectro
  | guardaAuxEspectro
  | guardaFrameEspectro
  | restauraEspectro
  | repoeEspectro
  | marcaPonto
  | lePonto
  | guardaAuxPonto
  | guardaFramePonto
  | restauraPonto
  | repoePonto
  | limpaEspectroUp
  | restauraEspectroUp
  | limpaPontoUp
  | restauraPontoUp
  | retorno
  | falha
  deriving DecidableEq, Fintype

structure ControleSave where
  lido : Option CelulaB
  deriving DecidableEq, Fintype

/-- Fixed finite TM2 block that creates both delimited frames. -/
def maquinaSave : Turing.FinTM2 where
  K := PilhaSave
  k₀ := PilhaSave.entrada
  k₁ := PilhaSave.saida
  Γ := fun k => match k with
    | PilhaSave.entrada => Simbolo
    | PilhaSave.saida => Bool
    | _ => CelulaB
  Λ := FaseSave
  main := FaseSave.marcaEspectro
  σ := ControleSave
  initialState := ⟨none⟩
  m := fun l =>
    match l with
    | FaseSave.marcaEspectro =>
      push PilhaSave.espectrosSalvos (fun _ => CelulaB.fimQuadro)
        (goto fun _ => FaseSave.leEspectro)
    | FaseSave.leEspectro =>
      pop PilhaSave.espectro (fun s x => { s with lido := x })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => FaseSave.guardaAuxEspectro)
          (goto fun _ => FaseSave.restauraEspectro))
    | FaseSave.guardaAuxEspectro =>
      push PilhaSave.auxiliar (fun s => s.lido.getD CelulaB.fimQuadro)
        (goto fun _ => FaseSave.guardaFrameEspectro)
    | FaseSave.guardaFrameEspectro =>
      push PilhaSave.espectrosSalvos (fun s => s.lido.getD CelulaB.fimQuadro)
        (goto fun _ => FaseSave.leEspectro)
    | FaseSave.restauraEspectro =>
      pop PilhaSave.auxiliar (fun s x => { s with lido := x })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => FaseSave.repoeEspectro)
          (goto fun _ => FaseSave.marcaPonto))
    | FaseSave.repoeEspectro =>
      push PilhaSave.espectro (fun s => s.lido.getD CelulaB.fimQuadro)
        (goto fun _ => FaseSave.restauraEspectro)
    | FaseSave.marcaPonto =>
      push PilhaSave.pontosSalvos (fun _ => CelulaB.fimQuadro)
        (goto fun _ => FaseSave.lePonto)
    | FaseSave.lePonto =>
      pop PilhaSave.ponto (fun s x => { s with lido := x })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => FaseSave.guardaAuxPonto)
          (goto fun _ => FaseSave.restauraPonto))
    | FaseSave.guardaAuxPonto =>
      push PilhaSave.auxiliar (fun s => s.lido.getD CelulaB.fimQuadro)
        (goto fun _ => FaseSave.guardaFramePonto)
    | FaseSave.guardaFramePonto =>
      push PilhaSave.pontosSalvos (fun s => s.lido.getD CelulaB.fimQuadro)
        (goto fun _ => FaseSave.lePonto)
    | FaseSave.restauraPonto =>
      pop PilhaSave.auxiliar (fun s x => { s with lido := x })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => FaseSave.repoePonto)
          (goto fun _ => FaseSave.limpaEspectroUp))
    | FaseSave.repoePonto =>
      push PilhaSave.ponto (fun s => s.lido.getD CelulaB.fimQuadro)
        (goto fun _ => FaseSave.restauraPonto)
    | FaseSave.limpaEspectroUp =>
      pop PilhaSave.espectro (fun s x => { s with lido := x })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => FaseSave.limpaEspectroUp)
          (goto fun _ => FaseSave.restauraEspectroUp))
    | FaseSave.restauraEspectroUp =>
      pop PilhaSave.espectrosSalvos (fun s x => { s with lido := x })
        (branch (fun s => match s.lido with
          | some CelulaB.fimQuadro => true
          | _ => false)
          (goto fun _ => FaseSave.limpaPontoUp)
          (branch (fun s => s.lido.isSome)
            (push PilhaSave.espectro (fun s => s.lido.getD CelulaB.fimQuadro)
              (goto fun _ => FaseSave.restauraEspectroUp))
            (goto fun _ => FaseSave.falha)))
    | FaseSave.limpaPontoUp =>
      pop PilhaSave.ponto (fun s x => { s with lido := x })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => FaseSave.limpaPontoUp)
          (goto fun _ => FaseSave.restauraPontoUp))
    | FaseSave.restauraPontoUp =>
      pop PilhaSave.pontosSalvos (fun s x => { s with lido := x })
        (branch (fun s => match s.lido with
          | some CelulaB.fimQuadro => true
          | _ => false)
          (goto fun _ => FaseSave.retorno)
          (branch (fun s => s.lido.isSome)
            (push PilhaSave.ponto (fun s => s.lido.getD CelulaB.fimQuadro)
              (goto fun _ => FaseSave.restauraPontoUp))
            (goto fun _ => FaseSave.falha)))
    | FaseSave.retorno => halt
    | FaseSave.falha => halt

def pilhasSave (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    ∀ k : PilhaSave, List (maquinaSave.Γ k)
  | PilhaSave.entrada => entrada
  | PilhaSave.saida => saida
  | PilhaSave.espectro => espectro
  | PilhaSave.ponto => ponto
  | PilhaSave.espectrosSalvos => espectrosSalvos
  | PilhaSave.pontosSalvos => pontosSalvos
  | PilhaSave.livro => livro
  | PilhaSave.auxiliar => auxiliar

def configSave (l : Option FaseSave) (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) : maquinaSave.Cfg :=
  ⟨l, v, pilhasSave entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar⟩

theorem passo_marcaEspectro (v : ControleSave) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.marcaEspectro) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.leEspectro) v entrada saida espectro ponto
        (CelulaB.fimQuadro :: espectrosSalvos) pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_leEspectro_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.leEspectro) v entrada saida (x :: espectro) ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.guardaAuxEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_leEspectro_nil (v : ControleSave) (entrada : List Simbolo) (saida : List Bool)
    (ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.leEspectro) v entrada saida [] ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraEspectro) { v with lido := none }
        entrada saida [] ponto espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_guardaAuxEspectro (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.guardaAuxEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.guardaFrameEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro (x :: auxiliar)) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_guardaFrameEspectro (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.guardaFrameEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.leEspectro) { v with lido := some x }
        entrada saida espectro ponto (x :: espectrosSalvos) pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraEspectro_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraEspectro) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro (x :: auxiliar)) =
      some (configSave (some FaseSave.repoeEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraEspectro_nil (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraEspectro) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro []) =
      some (configSave (some FaseSave.marcaPonto) { v with lido := none }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro []) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_repoeEspectro (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.repoeEspectro) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraEspectro) { v with lido := some x }
        entrada saida (x :: espectro) ponto espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_marcaPonto (v : ControleSave) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.marcaPonto) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.lePonto) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.fimQuadro :: pontosSalvos) livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_lePonto_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.lePonto) v entrada saida espectro (x :: ponto)
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.guardaAuxPonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_lePonto_nil (v : ControleSave) (entrada : List Simbolo) (saida : List Bool)
    (espectro espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.lePonto) v entrada saida espectro []
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraPonto) { v with lido := none }
        entrada saida espectro [] espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_guardaAuxPonto (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.guardaAuxPonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.guardaFramePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro (x :: auxiliar)) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_guardaFramePonto (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.guardaFramePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.lePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos (x :: pontosSalvos) livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraPonto_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraPonto) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro (x :: auxiliar)) =
      some (configSave (some FaseSave.repoePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraPonto_nil (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraPonto) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro []) =
      some (configSave (some FaseSave.limpaEspectroUp) { v with lido := none }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro []) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_repoePonto (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.repoePonto) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraPonto) { v with lido := some x }
        entrada saida espectro (x :: ponto) espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaEspectroUp_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida (x :: espectro) ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.limpaEspectroUp) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaEspectroUp_nil (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.limpaEspectroUp) v entrada saida [] ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraEspectroUp) { v with lido := none }
        entrada saida [] ponto espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraEspectroUp_dado (v : ControleSave) (s : Simbolo)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto resto pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraEspectroUp) v entrada saida espectro ponto
        (CelulaB.dado s :: resto) pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraEspectroUp)
        { v with lido := some (CelulaB.dado s) } entrada saida
        (CelulaB.dado s :: espectro) ponto resto pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraEspectroUp_fim (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto resto pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraEspectroUp) v entrada saida espectro ponto
        (CelulaB.fimQuadro :: resto) pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.limpaPontoUp)
        { v with lido := some CelulaB.fimQuadro } entrada saida
        espectro ponto resto pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaPontoUp_cons (v : ControleSave) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro (x :: ponto)
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.limpaPontoUp) { v with lido := some x }
        entrada saida espectro ponto espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaPontoUp_nil (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.limpaPontoUp) v entrada saida espectro []
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave (some FaseSave.restauraPontoUp) { v with lido := none }
        entrada saida espectro [] espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraPontoUp_dado (v : ControleSave) (s : Simbolo)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos resto livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.dado s :: resto) livro auxiliar) =
      some (configSave (some FaseSave.restauraPontoUp)
        { v with lido := some (CelulaB.dado s) } entrada saida espectro
        (CelulaB.dado s :: ponto) espectrosSalvos resto livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraPontoUp_fim (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos resto livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.restauraPontoUp) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.fimQuadro :: resto) livro auxiliar) =
      some (configSave (some FaseSave.retorno)
        { v with lido := some CelulaB.fimQuadro } entrada saida espectro ponto
        espectrosSalvos resto livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

/-- `retorno` carries the halt statement.  One additional TM2 step changes
    the label to `none`; the runtime theorems below deliberately stop before
    charging that step. -/
theorem passo_retorno_para (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave (some FaseSave.retorno) v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) =
      some (configSave none v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSave, Turing.TM2.stepAux,
    configSave, pilhasSave]
  rfl

theorem passo_halt_none (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro auxiliar : List CelulaB) :
    Turing.FinTM2.step maquinaSave
      (configSave none v entrada saida espectro ponto
        espectrosSalvos pontosSalvos livro auxiliar) = none := by
  rfl

#print axioms passo_marcaEspectro
#print axioms passo_leEspectro_cons
#print axioms passo_leEspectro_nil
#print axioms passo_guardaAuxEspectro
#print axioms passo_guardaFrameEspectro
#print axioms passo_restauraEspectro_cons
#print axioms passo_restauraEspectro_nil
#print axioms passo_repoeEspectro
#print axioms passo_marcaPonto
#print axioms passo_lePonto_cons
#print axioms passo_lePonto_nil
#print axioms passo_guardaAuxPonto
#print axioms passo_guardaFramePonto
#print axioms passo_restauraPonto_cons
#print axioms passo_restauraPonto_nil
#print axioms passo_repoePonto
#print axioms passo_limpaEspectroUp_cons
#print axioms passo_limpaEspectroUp_nil
#print axioms passo_restauraEspectroUp_dado
#print axioms passo_restauraEspectroUp_fim
#print axioms passo_limpaPontoUp_cons
#print axioms passo_limpaPontoUp_nil
#print axioms passo_restauraPontoUp_dado
#print axioms passo_restauraPontoUp_fim
#print axioms passo_retorno_para
#print axioms passo_halt_none

end TGLExt.BootstrapTM2Realization

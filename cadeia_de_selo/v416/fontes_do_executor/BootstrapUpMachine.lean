import BootstrapReadStep
import TGLExt.AMaquinaVerificaFinal

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Concrete TM2 block for the `subida` branch of ORDEM-011 r2.

The controller is finite and input-independent.  Variable data live only on
stacks.  A saved frame is transferred back to the current spectrum and point
stacks, while the book stack is never selected by any statement.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open Turing Turing.TM2.Stmt

/-- The input/output stacks retain the alphabets fixed by `AFronteira`; all
    variable bootstrap data use the finite internal alphabet `CelulaB`. -/
inductive PilhaB where
  | entrada | saida | espectro | ponto | espectrosSalvos | pontosSalvos | livro
  deriving DecidableEq, Fintype

/-- A frame delimiter is outside the payload alphabet, so restoration never
    guesses whether a data symbol is structural. -/
inductive CelulaB where
  | dado (s : Simbolo)
  | fimQuadro
  deriving DecidableEq, Fintype

/-- Five effective phases plus an explicit malformed-frame sink. -/
inductive FaseB where
  | limpaEspectro | restauraEspectro | limpaPonto | restauraPonto | retorno | falha
  deriving DecidableEq, Fintype

/-- The internal state is finite; the current symbol is the only data cached
    outside the stacks. -/
structure ControleB where
  lido : Option CelulaB
  deriving DecidableEq, Fintype

/-- A concrete, fixed `FinTM2` implementing the upward restoration block. -/
def maquinaSubida : Turing.FinTM2 where
  K := PilhaB
  k₀ := PilhaB.entrada
  k₁ := PilhaB.saida
  Γ := fun k => match k with
    | PilhaB.entrada => Simbolo
    | PilhaB.saida => Bool
    | _ => CelulaB
  Λ := FaseB
  main := FaseB.limpaEspectro
  σ := ControleB
  initialState := ⟨none⟩
  m := fun l =>
    match l with
    | FaseB.limpaEspectro =>
      pop PilhaB.espectro (fun s x => { s with lido := x })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => FaseB.limpaEspectro)
          (goto fun _ => FaseB.restauraEspectro))
    | FaseB.restauraEspectro =>
      pop PilhaB.espectrosSalvos (fun s x => { s with lido := x })
        (branch (fun s => match s.lido with
          | some CelulaB.fimQuadro => true
          | _ => false)
          (goto fun _ => FaseB.limpaPonto)
          (branch (fun s => s.lido.isSome)
            (push PilhaB.espectro (fun s => s.lido.getD CelulaB.fimQuadro)
              (goto fun _ => FaseB.restauraEspectro))
            (goto fun _ => FaseB.falha)))
    | FaseB.limpaPonto =>
      pop PilhaB.ponto (fun s x => { s with lido := x })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => FaseB.limpaPonto)
          (goto fun _ => FaseB.restauraPonto))
    | FaseB.restauraPonto =>
      pop PilhaB.pontosSalvos (fun s x => { s with lido := x })
        (branch (fun s => match s.lido with
          | some CelulaB.fimQuadro => true
          | _ => false)
          (goto fun _ => FaseB.retorno)
          (branch (fun s => s.lido.isSome)
            (push PilhaB.ponto (fun s => s.lido.getD CelulaB.fimQuadro)
              (goto fun _ => FaseB.restauraPonto))
            (goto fun _ => FaseB.falha)))
    | FaseB.retorno => halt
    | FaseB.falha => halt

/-- Named stacks for exact configuration statements. -/
def pilhasB (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    ∀ k : PilhaB, List (maquinaSubida.Γ k)
  | PilhaB.entrada => entrada
  | PilhaB.saida => saida
  | PilhaB.espectro => espectro
  | PilhaB.ponto => ponto
  | PilhaB.espectrosSalvos => espectrosSalvos
  | PilhaB.pontosSalvos => pontosSalvos
  | PilhaB.livro => livro

/-- A configuration with every stack visible in the statement. -/
def configB (l : Option FaseB) (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) : maquinaSubida.Cfg :=
  ⟨l, v, pilhasB entrada saida espectro ponto espectrosSalvos pontosSalvos livro⟩

theorem passo_limpaEspectro_cons (v : ControleB) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida (x :: espectro) ponto
        espectrosSalvos pontosSalvos livro) =
      some (configB (some FaseB.limpaEspectro) { v with lido := some x } entrada saida
        espectro ponto espectrosSalvos pontosSalvos livro) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSubida, Turing.TM2.stepAux,
    configB, pilhasB, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaEspectro_nil (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.limpaEspectro) v entrada saida [] ponto
        espectrosSalvos pontosSalvos livro) =
      some (configB (some FaseB.restauraEspectro) { v with lido := none } entrada saida
        [] ponto espectrosSalvos pontosSalvos livro) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSubida, Turing.TM2.stepAux,
    configB, pilhasB]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraEspectro_dado (v : ControleB) (s : Simbolo)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto resto pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.restauraEspectro) v entrada saida espectro ponto
        (CelulaB.dado s :: resto) pontosSalvos livro) =
      some (configB (some FaseB.restauraEspectro) { v with lido := some (CelulaB.dado s) }
        entrada saida (CelulaB.dado s :: espectro) ponto resto pontosSalvos livro) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSubida, Turing.TM2.stepAux,
    configB, pilhasB, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraEspectro_fim (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto resto pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.restauraEspectro) v entrada saida espectro ponto
        (CelulaB.fimQuadro :: resto) pontosSalvos livro) =
      some (configB (some FaseB.limpaPonto) { v with lido := some CelulaB.fimQuadro }
        entrada saida espectro ponto resto pontosSalvos livro) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSubida, Turing.TM2.stepAux,
    configB, pilhasB, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaPonto_cons (v : ControleB) (x : CelulaB)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro (x :: ponto)
        espectrosSalvos pontosSalvos livro) =
      some (configB (some FaseB.limpaPonto) { v with lido := some x } entrada saida
        espectro ponto espectrosSalvos pontosSalvos livro) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSubida, Turing.TM2.stepAux,
    configB, pilhasB, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_limpaPonto_nil (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro espectrosSalvos pontosSalvos livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.limpaPonto) v entrada saida espectro []
        espectrosSalvos pontosSalvos livro) =
      some (configB (some FaseB.restauraPonto) { v with lido := none } entrada saida
        espectro [] espectrosSalvos pontosSalvos livro) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSubida, Turing.TM2.stepAux,
    configB, pilhasB]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraPonto_dado (v : ControleB) (s : Simbolo)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos resto livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.restauraPonto) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.dado s :: resto) livro) =
      some (configB (some FaseB.restauraPonto) { v with lido := some (CelulaB.dado s) }
        entrada saida espectro (CelulaB.dado s :: ponto) espectrosSalvos resto livro) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSubida, Turing.TM2.stepAux,
    configB, pilhasB, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

theorem passo_restauraPonto_fim (v : ControleB) (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto espectrosSalvos resto livro : List CelulaB) :
    Turing.FinTM2.step maquinaSubida
      (configB (some FaseB.restauraPonto) v entrada saida espectro ponto
        espectrosSalvos (CelulaB.fimQuadro :: resto) livro) =
      some (configB (some FaseB.retorno) { v with lido := some CelulaB.fimQuadro }
        entrada saida espectro ponto espectrosSalvos resto livro) := by
  simp [Turing.FinTM2.step, Turing.TM2.step, maquinaSubida, Turing.TM2.stepAux,
    configB, pilhasB, List.head?_cons]
  congr
  funext k
  cases k <;> rfl

#print axioms passo_limpaEspectro_cons
#print axioms passo_limpaEspectro_nil
#print axioms passo_restauraEspectro_dado
#print axioms passo_restauraEspectro_fim
#print axioms passo_limpaPonto_cons
#print axioms passo_limpaPonto_nil
#print axioms passo_restauraPonto_dado
#print axioms passo_restauraPonto_fim

end TGLExt.BootstrapTM2Realization

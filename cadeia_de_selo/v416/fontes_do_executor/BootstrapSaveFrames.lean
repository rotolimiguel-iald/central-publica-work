import BootstrapSaveMachine

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Exact closure and local cost of the concrete frame-production phase.

No frame is assumed: the live spectrum and point are copied into fresh
delimited prefixes, restored byte for byte, and the shared auxiliary stack is
empty when the integrated upward phase begins.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.APonteAoTM2
open TGLExt.AVerificadoraTM2
open TGLExt.AMaquinaVerifica

private theorem correr_one_of_step (tm : Turing.FinTM2) (c c' : tm.Cfg)
    (h : Turing.FinTM2.step tm c = some c') :
    correr tm c 1 = some c' := by
  rw [correr, h]
  rfl

private theorem correr_two_of_steps (tm : Turing.FinTM2) (c₀ c₁ c₂ : tm.Cfg)
    (h₀₁ : Turing.FinTM2.step tm c₀ = some c₁)
    (h₁₂ : Turing.FinTM2.step tm c₁ = some c₂) :
    correr tm c₀ 2 = some c₂ := by
  rw [show 2 = 1 + 1 by decide, correr_add,
    correr_one_of_step tm c₀ c₁ h₀₁]
  simp only [Option.bind_some]
  exact correr_one_of_step tm c₁ c₂ h₁₂

private theorem correr_three_of_steps (tm : Turing.FinTM2)
    (c₀ c₁ c₂ c₃ : tm.Cfg)
    (h₀₁ : Turing.FinTM2.step tm c₀ = some c₁)
    (h₁₂ : Turing.FinTM2.step tm c₁ = some c₂)
    (h₂₃ : Turing.FinTM2.step tm c₂ = some c₃) :
    correr tm c₀ 3 = some c₃ := by
  rw [show 3 = 1 + 2 by decide, correr_add,
    correr_one_of_step tm c₀ c₁ h₀₁]
  simp only [Option.bind_some]
  exact correr_two_of_steps tm c₁ c₂ c₃ h₁₂ h₂₃

theorem copiaEspectro_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto savedE savedP livro aux : List CelulaB) :
    ∀ xs : List CelulaB,
      correr maquinaSave
        (configSave (some FaseSave.leEspectro) v entrada saida xs ponto
          savedE savedP livro aux)
        (3 * xs.length + 1) =
        some (configSave (some FaseSave.restauraEspectro) { v with lido := none }
          entrada saida [] ponto (xs.reverse ++ savedE) savedP livro
          (xs.reverse ++ aux)) := by
  intro xs
  induction xs generalizing v savedE aux with
  | nil =>
    show correr maquinaSave
      (configSave (some FaseSave.leEspectro) v entrada saida [] ponto
        savedE savedP livro aux) 1 = _
    rw [correr, passo_leEspectro_nil]
    rfl
  | cons x xs ih =>
    rw [show 3 * (x :: xs).length + 1 = 3 + (3 * xs.length + 1) by
      simp only [List.length_cons]
      omega]
    rw [correr_add]
    have hprefix : correr maquinaSave
        (configSave (some FaseSave.leEspectro) v entrada saida (x :: xs) ponto
          savedE savedP livro aux) 3 =
        some (configSave (some FaseSave.leEspectro) { v with lido := some x }
          entrada saida xs ponto (x :: savedE) savedP livro (x :: aux)) := by
      apply correr_three_of_steps
      · exact passo_leEspectro_cons v x entrada saida xs ponto savedE savedP livro aux
      · exact passo_guardaAuxEspectro v x entrada saida xs ponto savedE savedP livro aux
      · exact passo_guardaFrameEspectro v x entrada saida xs ponto savedE savedP livro (x :: aux)
    rw [hprefix]
    simp only [Option.bind_some]
    simpa [List.reverse_cons, List.append_assoc] using
      ih { v with lido := some x } (x :: savedE) (x :: aux)

theorem restauraEspectroSave_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (ponto savedE savedP livro acc : List CelulaB) :
    ∀ xs : List CelulaB,
      correr maquinaSave
        (configSave (some FaseSave.restauraEspectro) v entrada saida acc ponto
          savedE savedP livro xs)
        (2 * xs.length + 1) =
        some (configSave (some FaseSave.marcaPonto) { v with lido := none }
          entrada saida (xs.reverse ++ acc) ponto savedE savedP livro []) := by
  intro xs
  induction xs generalizing v acc with
  | nil =>
    show correr maquinaSave
      (configSave (some FaseSave.restauraEspectro) v entrada saida acc ponto
        savedE savedP livro []) 1 = _
    rw [correr, passo_restauraEspectro_nil]
    rfl
  | cons x xs ih =>
    rw [show 2 * (x :: xs).length + 1 = 2 + (2 * xs.length + 1) by
      simp only [List.length_cons]
      omega]
    rw [correr_add]
    have hprefix : correr maquinaSave
        (configSave (some FaseSave.restauraEspectro) v entrada saida acc ponto
          savedE savedP livro (x :: xs)) 2 =
        some (configSave (some FaseSave.restauraEspectro) { v with lido := some x }
          entrada saida (x :: acc) ponto savedE savedP livro xs) := by
      apply correr_two_of_steps
      · exact passo_restauraEspectro_cons v x entrada saida acc ponto savedE savedP livro xs
      · exact passo_repoeEspectro v x entrada saida acc ponto savedE savedP livro xs
    rw [hprefix]
    simp only [Option.bind_some]
    simpa [List.reverse_cons, List.append_assoc] using
      ih { v with lido := some x } (x :: acc)

def custoSaveEspectro (xs : List CelulaB) : ℕ := 5 * xs.length + 3

theorem salvaEspectro_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (xs ponto savedE savedP livro : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.marcaEspectro) v entrada saida xs ponto
        savedE savedP livro [])
      (custoSaveEspectro xs) =
      some (configSave (some FaseSave.marcaPonto) { v with lido := none }
        entrada saida xs ponto
        (xs.reverse ++ CelulaB.fimQuadro :: savedE) savedP livro []) := by
  unfold custoSaveEspectro
  rw [show 5 * xs.length + 3 = 1 + ((3 * xs.length + 1) + (2 * xs.length + 1)) by omega]
  rw [correr_add]
  have hmark : correr maquinaSave
      (configSave (some FaseSave.marcaEspectro) v entrada saida xs ponto
        savedE savedP livro []) 1 =
      some (configSave (some FaseSave.leEspectro) v entrada saida xs ponto
        (CelulaB.fimQuadro :: savedE) savedP livro []) := by
    rw [correr, passo_marcaEspectro]
    rfl
  rw [hmark]
  simp only [Option.bind_some]
  rw [correr_add, copiaEspectro_fecha]
  simp only [Option.bind_some]
  simpa using restauraEspectroSave_fecha { v with lido := none }
    entrada saida ponto (xs.reverse ++ CelulaB.fimQuadro :: savedE) savedP livro [] xs.reverse

theorem copiaPonto_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro savedE savedP livro aux : List CelulaB) :
    ∀ xs : List CelulaB,
      correr maquinaSave
        (configSave (some FaseSave.lePonto) v entrada saida espectro xs
          savedE savedP livro aux)
        (3 * xs.length + 1) =
        some (configSave (some FaseSave.restauraPonto) { v with lido := none }
          entrada saida espectro [] savedE (xs.reverse ++ savedP) livro
          (xs.reverse ++ aux)) := by
  intro xs
  induction xs generalizing v savedP aux with
  | nil =>
    show correr maquinaSave
      (configSave (some FaseSave.lePonto) v entrada saida espectro []
        savedE savedP livro aux) 1 = _
    rw [correr, passo_lePonto_nil]
    rfl
  | cons x xs ih =>
    rw [show 3 * (x :: xs).length + 1 = 3 + (3 * xs.length + 1) by
      simp only [List.length_cons]
      omega]
    rw [correr_add]
    have hprefix : correr maquinaSave
        (configSave (some FaseSave.lePonto) v entrada saida espectro (x :: xs)
          savedE savedP livro aux) 3 =
        some (configSave (some FaseSave.lePonto) { v with lido := some x }
          entrada saida espectro xs savedE (x :: savedP) livro (x :: aux)) := by
      apply correr_three_of_steps
      · exact passo_lePonto_cons v x entrada saida espectro xs savedE savedP livro aux
      · exact passo_guardaAuxPonto v x entrada saida espectro xs savedE savedP livro aux
      · exact passo_guardaFramePonto v x entrada saida espectro xs savedE savedP livro (x :: aux)
    rw [hprefix]
    simp only [Option.bind_some]
    simpa [List.reverse_cons, List.append_assoc] using
      ih { v with lido := some x } (x :: savedP) (x :: aux)

theorem restauraPontoSave_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro savedE savedP livro acc : List CelulaB) :
    ∀ xs : List CelulaB,
      correr maquinaSave
        (configSave (some FaseSave.restauraPonto) v entrada saida espectro acc
          savedE savedP livro xs)
        (2 * xs.length + 1) =
        some (configSave (some FaseSave.limpaEspectroUp) { v with lido := none }
          entrada saida espectro (xs.reverse ++ acc) savedE savedP livro []) := by
  intro xs
  induction xs generalizing v acc with
  | nil =>
    show correr maquinaSave
      (configSave (some FaseSave.restauraPonto) v entrada saida espectro acc
        savedE savedP livro []) 1 = _
    rw [correr, passo_restauraPonto_nil]
    rfl
  | cons x xs ih =>
    rw [show 2 * (x :: xs).length + 1 = 2 + (2 * xs.length + 1) by
      simp only [List.length_cons]
      omega]
    rw [correr_add]
    have hprefix : correr maquinaSave
        (configSave (some FaseSave.restauraPonto) v entrada saida espectro acc
          savedE savedP livro (x :: xs)) 2 =
        some (configSave (some FaseSave.restauraPonto) { v with lido := some x }
          entrada saida espectro (x :: acc) savedE savedP livro xs) := by
      apply correr_two_of_steps
      · exact passo_restauraPonto_cons v x entrada saida espectro acc savedE savedP livro xs
      · exact passo_repoePonto v x entrada saida espectro acc savedE savedP livro xs
    rw [hprefix]
    simp only [Option.bind_some]
    simpa [List.reverse_cons, List.append_assoc] using
      ih { v with lido := some x } (x :: acc)

def custoSavePonto (xs : List CelulaB) : ℕ := 5 * xs.length + 3

theorem salvaPonto_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro xs savedE savedP livro : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.marcaPonto) v entrada saida espectro xs
        savedE savedP livro [])
      (custoSavePonto xs) =
      some (configSave (some FaseSave.limpaEspectroUp) { v with lido := none }
        entrada saida espectro xs savedE
        (xs.reverse ++ CelulaB.fimQuadro :: savedP) livro []) := by
  unfold custoSavePonto
  rw [show 5 * xs.length + 3 = 1 + ((3 * xs.length + 1) + (2 * xs.length + 1)) by omega]
  rw [correr_add]
  have hmark : correr maquinaSave
      (configSave (some FaseSave.marcaPonto) v entrada saida espectro xs
        savedE savedP livro []) 1 =
      some (configSave (some FaseSave.lePonto) v entrada saida espectro xs
        savedE (CelulaB.fimQuadro :: savedP) livro []) := by
    rw [correr, passo_marcaPonto]
    rfl
  rw [hmark]
  simp only [Option.bind_some]
  rw [correr_add, copiaPonto_fecha]
  simp only [Option.bind_some]
  simpa using restauraPontoSave_fecha { v with lido := none }
    entrada saida espectro savedE (xs.reverse ++ CelulaB.fimQuadro :: savedP)
      livro [] xs.reverse

def custoSaveFrames (espectro ponto : List CelulaB) : ℕ :=
  custoSaveEspectro espectro + custoSavePonto ponto

/-- Both exact frames are produced from the live stacks, without a frame
    precondition.  All passive stacks and both live payloads are literal on
    both sides. -/
theorem salvaFrames_fecha (v : ControleSave)
    (entrada : List Simbolo) (saida : List Bool)
    (espectro ponto : List Simbolo)
    (tailE tailP livro : List CelulaB) :
    correr maquinaSave
      (configSave (some FaseSave.marcaEspectro) v entrada saida
        (celulas espectro) (celulas ponto) tailE tailP livro [])
      (custoSaveFrames (celulas espectro) (celulas ponto)) =
      some (configSave (some FaseSave.limpaEspectroUp) { v with lido := none }
        entrada saida (celulas espectro) (celulas ponto)
        (quadroEspectro espectro tailE) (quadroPonto ponto tailP) livro []) := by
  unfold custoSaveFrames
  rw [correr_add, salvaEspectro_fecha]
  simp only [Option.bind_some]
  simpa [quadroEspectro, quadroPonto, celulas, List.map_reverse] using
    salvaPonto_fecha { v with lido := none } entrada saida
      (celulas espectro) (celulas ponto)
      ((celulas espectro).reverse ++ CelulaB.fimQuadro :: tailE) tailP livro

theorem custoSaveFrames_exato (espectro ponto : List Simbolo) :
    custoSaveFrames (celulas espectro) (celulas ponto) =
      5 * espectro.length + 5 * ponto.length + 6 := by
  simp [custoSaveFrames, custoSaveEspectro, custoSavePonto, celulas]
  omega

theorem salvaFrames_contratos (espectro ponto : List Simbolo)
    (tailE tailP : List CelulaB) :
    FrameEspectro espectro tailE (quadroEspectro espectro tailE) ∧
      FramePonto ponto tailP (quadroPonto ponto tailP) := by
  exact ⟨rfl, rfl⟩

#print axioms copiaEspectro_fecha
#print axioms restauraEspectroSave_fecha
#print axioms salvaEspectro_fecha
#print axioms copiaPonto_fecha
#print axioms restauraPontoSave_fecha
#print axioms salvaPonto_fecha
#print axioms salvaFrames_fecha
#print axioms custoSaveFrames_exato
#print axioms salvaFrames_contratos

end TGLExt.BootstrapTM2Realization

import ADescidaPinadaEmMemoria

set_option autoImplicit false
set_option maxHeartbeats 800000

open TGLExt.TraducaoTuring TGLExt.ADescidaPinadaEmMemoria TGLExt.APodaFechaOContorno
open TGLExt.OPassoFiel TGLExt.AMorteEARessurreicao

example {n : ℕ} (φ : CNF n) (f : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (pilha : List (Espectro2 n × List (Literal n))) (mem : List (Literal n))
    (S' : Espectro2 n) (mem' : List (Literal n)) (e₀ : Espectro2 n × List (Literal n))
    (hmem : e₀ ∈ pilha)
    (h : lacoComPodaM φ (f + 1) S x pilha mem = (none, S', mem')) : True := by
  unfold lacoComPodaM at h
  dsimp only [] at h
  split at h
  · trivial
  · split at h
    · trivial
    · split at h
      · split at h
        · trivial
        · -- o ramo cons da pilha: o vínculo sobrevive?
          trace_state
          trivial
      · split at h
        · trivial
        · trivial

-- a alternativa: casar a pilha ANTES
example {n : ℕ} (φ : CNF n) (f : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (pilha : List (Espectro2 n × List (Literal n))) (mem : List (Literal n))
    (S' : Espectro2 n) (mem' : List (Literal n)) (e₀ : Espectro2 n × List (Literal n))
    (hmem : e₀ ∈ pilha)
    (h : lacoComPodaM φ (f + 1) S x pilha mem = (none, S', mem')) : True := by
  cases pilha with
  | nil => trivial
  | cons e1 pilha₁ =>
    obtain ⟨S₁, rest⟩ := e1
    unfold lacoComPodaM at h
    dsimp only [] at h
    split at h
    · trivial
    · split at h
      · trivial
      · split at h
        · -- limpas = []: a pilha é cons — o match reduz sozinho?
          trace_state
          trivial
        · split at h
          · trivial
          · trivial

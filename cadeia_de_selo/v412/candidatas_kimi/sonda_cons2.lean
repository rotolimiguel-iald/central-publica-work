import ODentroOuMorto

set_option autoImplicit false
open TGLExt.ODentroOuMorto TGLExt.OLivroConsultado TGLExt.TraducaoTuring

example {n : ℕ} (φ : CNF n) (c : Config n) (w : Fin n → Bool) (C : Clausula n) :
    (match limpasNoveisDe φ c.livro c.esp C with
     | [] => match c.pilha with
       | [] => (0 : ℕ)
       | S₁ :: pilha₁ => 1
     | novas => 2) = 1 → True := by
  intro h
  split at h
  · split at h
    · trivial
    · trace_state
      trivial
  · simp at h

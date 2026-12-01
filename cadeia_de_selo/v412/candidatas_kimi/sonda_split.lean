import ADescidaPinadaEmMemoria

set_option autoImplicit false
set_option maxHeartbeats 800000

open TGLExt.TraducaoTuring TGLExt.ADescidaPinadaEmMemoria TGLExt.APodaFechaOContorno

-- calibrar a forma das hipóteses do split no match de lista com catch-all
example {n : ℕ} (φ : CNF n) (C : Clausula n) (S : Espectro2 n) :
    (match limpasDe φ S C with | [] => (0 : ℕ) | limpas => 1) = 1 → limpasDe φ S C ≠ [] := by
  intro h
  split at h
  · rename_i hv
    trace_state
    simp at h
  · rename_i hnn
    trace_state
    intro hvazio
    rw [hvazio] at hnn
    simp at hnn

-- calibrar o match do Option com valor nomeado
example {n : ℕ} (φ : CNF n) (S : Espectro2 n) (ls : List (Literal n)) :
    (match oMelhorDe φ S ls with | some r => (0 : ℕ) | none => 1) = 0 →
      ∃ r, oMelhorDe φ S ls = some r := by
  intro h
  split at h
  · rename_i r hr
    trace_state
    exact ⟨r, hr⟩
  · simp at h

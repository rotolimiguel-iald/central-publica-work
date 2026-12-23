import TGLExt.AEstrela

/-!
# A estrela não preserva satisfação

Contra-exemplo mínimo para qualquer uso de `estrela` como redução SAT-preservadora.
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.AEstrela

/-- Uma única cláusula positiva. -/
def unidadePositiva : List (List (ℕ × Bool)) := [[(0, true)]]

/-- A fórmula unitária tem Nome. -/
theorem unidadePositiva_nome : satisfazivel unidadePositiva := by
  exact ⟨[true], by decide⟩

/-- Sua estrela exige a variável nas duas polaridades, logo não tem Nome. -/
theorem unidadePositiva_estrela_sem_nome : ¬ satisfazivel (estrela unidadePositiva) := by
  rintro ⟨bs, h⟩
  rw [ler_a_estrela] at h
  cases bs with
  | nil => simp [unidadePositiva, verificaNaFita] at h
  | cons b t => cases b <;> simp [unidadePositiva, verificaNaFita] at h

/-- A operação não pode ser usada, sem outra prova, como redução que preserve SAT. -/
theorem estrela_nao_preserva_satisfacao :
    ∃ f : List (List (ℕ × Bool)), satisfazivel f ∧ ¬ satisfazivel (estrela f) :=
  ⟨unidadePositiva, unidadePositiva_nome, unidadePositiva_estrela_sem_nome⟩

end Fronteira418

#print axioms Fronteira418.unidadePositiva_nome
#print axioms Fronteira418.unidadePositiva_estrela_sem_nome
#print axioms Fronteira418.estrela_nao_preserva_satisfacao

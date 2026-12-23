import TGLExt.Fronteira418.ParedeEstrela

/-!
# A soma ingênua de pesos não é uma dualidade SAT
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OEspelhoPreservaOSentido TGLExt.OJNoZeroEOZeroDeZ

/-- Energia original acrescida das violações espelhadas ponderadas. -/
def energiaPonderada (ω : List (ℕ × Bool) → ℕ)
    (f : List (List (ℕ × Bool))) (x : List Bool) : ℕ :=
  energia f x + (espelho f).foldr (fun C acc => ω C * energia [C] x + acc) 0

/-- O zero da soma implica que a fórmula original tem Nome. -/
theorem nome_de_energiaPonderada_zero (ω : List (ℕ × Bool) → ℕ)
    (f : List (List (ℕ × Bool))) (x : List Bool)
    (h : energiaPonderada ω f x = 0) : satisfazivel f := by
  have he : energia f x = 0 := by
    unfold energiaPonderada at h
    omega
  exact ⟨x, (energia_zero f x).mp he⟩

/-- Na testemunha da unidade positiva, o espelho falha e a soma com peso um é positiva. -/
theorem unidadePositiva_ponderada_positiva :
    energiaPonderada (fun _ => 1) unidadePositiva [true] = 1 := by
  decide

/-- A recíproca universal é falsa: satisfação não força o zero da soma ponderada. -/
theorem ponderada_nao_tem_zero_universal :
    ¬ ∀ (ω : List (ℕ × Bool) → ℕ) (f : List (List (ℕ × Bool))) (x : List Bool),
      satisfazivel f → energiaPonderada ω f x = 0 := by
  intro h
  have hz := h (fun _ => 1) unidadePositiva [true] unidadePositiva_nome
  rw [unidadePositiva_ponderada_positiva] at hz
  exact Nat.one_ne_zero hz

end Fronteira418

#print axioms Fronteira418.nome_de_energiaPonderada_zero
#print axioms Fronteira418.unidadePositiva_ponderada_positiva
#print axioms Fronteira418.ponderada_nao_tem_zero_universal

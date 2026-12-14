import TGLExt.AContagemEACarga

/-!
# O observador no ponto de contradição — certificado explícito de UNSAT

A leitura negativa não pode ser o silêncio de uma busca que ainda não terminou.
Ela precisa trazer uma prova: nenhuma atribuição tem custo zero. O certificado
é esse objeto de prova; sua existência não é afirmada nem produzida por este
módulo. A produção polinomial desse objeto é a dívida computacional restante.

ESTATUTO: candidato para compilação integral; ainda não selado.
-/

set_option autoImplicit false

namespace TGLExt.ContradictionCertificate

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga

/-- Um observador inscrito no ponto de contradição: toda atribuição falha. -/
structure ContradictionCertificate {n : ℕ} (φ : CNF n) where
  /-- A refutação cobre toda a fronteira; não é uma busca inconclusa. -/
  no_zero_cost : ∀ x : Fin n → Bool, custoCNF φ x ≠ 0

/-- O certificado produz a leitura negativa: a fórmula não tem solução. -/
theorem certificate_gives_unsat {n : ℕ} {φ : CNF n}
    (C : ContradictionCertificate φ) : ¬ SAT φ := by
  intro hs
  obtain ⟨x, hx⟩ := (sat_e_existir_custo_zero φ).mp hs
  exact C.no_zero_cost x hx

/-- Reciprocamente, a não satisfatibilidade fornece a refutação ponto a ponto. -/
theorem certificate_of_unsat {n : ℕ} {φ : CNF n}
    (h : ¬ SAT φ) : ContradictionCertificate φ := by
  refine ⟨?_⟩
  intro x hx
  apply h
  exact (sat_e_existir_custo_zero φ).mpr ⟨x, hx⟩

/-- A leitura negativa e o certificado são logicamente equivalentes. -/
theorem certificate_iff_unsat {n : ℕ} (φ : CNF n) :
    Nonempty (ContradictionCertificate φ) ↔ ¬ SAT φ := by
  constructor
  · rintro ⟨C⟩
    exact certificate_gives_unsat C
  · intro h
    exact ⟨certificate_of_unsat h⟩

#print axioms certificate_gives_unsat
#print axioms certificate_of_unsat
#print axioms certificate_iff_unsat

end TGLExt.ContradictionCertificate

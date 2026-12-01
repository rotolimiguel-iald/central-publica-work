import FamilyLength

set_option autoImplicit false

/-!
Local structural lemmas for the family recurrence.

This file proves only context separation.  It does not prove the recurrence,
an asymptotic lower bound, a TM2 cost bound, or any complexity-class result.
-/

namespace TGLExt.BootstrapFamilyContext

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro TGLExt.AMorteEARessurreicao
open TGLExt.OSinalDeRetorno
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado

/-- The equation recorded by one literal. -/
def literalEquation {n : ℕ} (l : Literal n) : (Fin n → Bool) × ZMod 2 :=
  (mascaraDeLiteral l, valorDeLiteral l)

/-- A spectrum avoids a coordinate when every equation has a zero coefficient there. -/
def avoidsCoordinate {n : ℕ} (S : Espectro2 n) (j : Fin n) : Prop :=
  ∀ e ∈ S, e.1 j = false

theorem conteudoDe_none_of_avoids {n : ℕ} (S : Espectro2 n) (j : Fin n)
    (h : avoidsCoordinate S j) :
    conteudoDe S j = none := by
  unfold conteudoDe
  have hf : S.find? (fun e => e.1 j) = none := by
    rw [List.find?_eq_none]
    intro e he
    simp [h e he]
  rw [hf]
  rfl

theorem literalEquation_avoids {n : ℕ} (l : Literal n) (j : Fin n)
    (h : j ≠ l.var) :
    (literalEquation l).1 j = false := by
  simp [literalEquation, mascaraDeLiteral, h]

theorem avoidsCoordinate_cons_literal {n : ℕ} (l : Literal n) (S : Espectro2 n)
    (j : Fin n) (hl : j ≠ l.var) (hS : avoidsCoordinate S j) :
    avoidsCoordinate (literalEquation l :: S) j := by
  intro e he
  rcases List.mem_cons.mp he with rfl | he
  · exact literalEquation_avoids l j hl
  · exact hS e he

/-- The first recorded equation fixes its own variable in `conteudoDe`. -/
theorem conteudoDe_cons_literal_self {n : ℕ} (l : Literal n) (S : Espectro2 n) :
    conteudoDe (literalEquation l :: S) l.var = some (valorDeLiteral l) := by
  simp [conteudoDe, literalEquation, mascaraDeLiteral]

theorem mesmoPonto_false_of_conteudo_ne {n : ℕ} (S₁ S₂ : Espectro2 n) (j : Fin n)
    (h : conteudoDe S₁ j ≠ conteudoDe S₂ j) :
    mesmoPonto S₁ S₂ = false := by
  cases hm : mesmoPonto S₁ S₂ with
  | false => rfl
  | true =>
      exfalso
      exact h ((mesmoPonto_sse S₁ S₂).mp hm j)

/-- AC and BD contexts cannot be the same point when the suffix avoids `a`. -/
theorem ac_bd_contexts_are_distinct {n : ℕ}
    (a b c d : Literal n) (tailAC tailBD : Espectro2 n)
    (hab : a.var ≠ b.var) (had : a.var ≠ d.var)
    (hTail : avoidsCoordinate tailBD a.var) :
    mesmoPonto
        (literalEquation a :: literalEquation c :: tailAC)
        (literalEquation b :: literalEquation d :: tailBD) = false := by
  apply mesmoPonto_false_of_conteudo_ne _ _ a.var
  rw [conteudoDe_cons_literal_self]
  have hbd : avoidsCoordinate
      (literalEquation b :: literalEquation d :: tailBD) a.var := by
    apply avoidsCoordinate_cons_literal b _ a.var hab
    apply avoidsCoordinate_cons_literal d _ a.var had
    exact hTail
  rw [conteudoDe_none_of_avoids _ _ hbd]
  simp

theorem mesmaLiteral_false_of_var_ne {n : ℕ} (l r : Literal n)
    (h : l.var ≠ r.var) :
    mesmaLiteral l r = false := by
  simp [mesmaLiteral, h]

theorem prefix_literal_does_not_match_shifted {n : ℕ} (pfx shifted : Literal n)
    (hprefix : pfx.var.val < 4) (hshifted : 4 ≤ shifted.var.val) :
    mesmaLiteral pfx shifted = false := by
  apply mesmaLiteral_false_of_var_ne
  intro h
  have := congrArg Fin.val h
  omega

#print axioms conteudoDe_none_of_avoids
#print axioms ac_bd_contexts_are_distinct
#print axioms prefix_literal_does_not_match_shifted

end TGLExt.BootstrapFamilyContext

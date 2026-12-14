import TGLExt.AContagemEACarga
import TGLExt.TetelestaiTerminal

/-!
# Seleção produtiva — correção da poda e a fronteira de custo

Uma regra produtiva deve conservar toda inscrição que ainda tem continuação
válida e podar somente as que não têm nenhuma. A releitura é idempotente: não
acrescenta informação nem deve ser cobrada como nova inscrição.

O teorema `productive_test_is_sat` impede a circularidade oculta: quando o
"fruto" é uma atribuição de custo zero de uma CNF, testar sua existência é
exatamente SAT. Uma prova polinomial precisa fornecer a implementação desse
teste, não apenas nomear a regra.

ESTATUTO: candidato para compilação integral; ainda não selado. Nenhuma
alegação de P=NP ou P!=NP é feita aqui.
-/

set_option autoImplicit false

namespace TGLExt.ProductiveSelection

open TGLExt TGLExt.TraducaoTuring
open TGLExt.AContagemEACarga
open TGLExt.TetelestaiTerminal

/-- Uma regra de seleção produtiva, com sua correção dada pelo próprio tipo. -/
structure ProductiveRule (State : Type*) where
  /-- O predicado de fruto: existe uma continuação válida. -/
  productive : State → Prop
  /-- A decisão executável de conservar. -/
  retain : State → Bool
  /-- Conservar e ter produto coincidem em toda inscrição. -/
  retain_iff_productive : ∀ s : State, retain s = true ↔ productive s

/-- A regra nunca poda uma inscrição que ainda tem fruto. -/
theorem keeps_every_productive {State : Type*} (R : ProductiveRule State)
    (s : State) (h : R.productive s) : R.retain s = true :=
  (R.retain_iff_productive s).mpr h

/-- A poda atinge somente o que não tem fruto. -/
theorem prunes_only_unproductive {State : Type*} (R : ProductiveRule State)
    (s : State) (h : R.retain s = false) : ¬ R.productive s := by
  intro hp
  have hk := keeps_every_productive R s hp
  rw [hk] at h
  contradiction

/-- Toda inscrição conservada tem de fato produto. -/
theorem retained_is_productive {State : Type*} (R : ProductiveRule State)
    (s : State) (h : R.retain s = true) : R.productive s :=
  (R.retain_iff_productive s).mp h

/-- A leitura fiel é idempotente: reler não acrescenta informação. -/
theorem faithful_rereading_adds_nothing
    {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a ψ : H) :
    TGLExt.TheVerbSelectsTheAction.post a (TGLExt.TheVerbSelectsTheAction.post a ψ) =
      TGLExt.TheVerbSelectsTheAction.post a ψ := by
  unfold TGLExt.TheVerbSelectsTheAction.post
  exact (Submodule.span ℂ {a}).starProjection_eq_self_iff.mpr
    ((Submodule.span ℂ {a}).starProjection_apply_mem ψ)

/-- ★ O TESTE DO FRUTO É SAT: não pode ser invocado como oráculo gratuito. -/
theorem productive_test_is_sat {n : ℕ} (φ : CNF n) :
    (∃ x : Fin n → Bool, custoCNF φ x = 0) ↔ SAT φ := by
  exact (sat_e_existir_custo_zero φ).symm

/-- A forma negativa equivalente: não ter fruto é exatamente UNSAT. -/
theorem no_productive_extension_is_unsat {n : ℕ} (φ : CNF n) :
    (¬ ∃ x : Fin n → Bool, custoCNF φ x = 0) ↔ ¬ SAT φ := by
  rw [productive_test_is_sat]

#print axioms keeps_every_productive
#print axioms prunes_only_unproductive
#print axioms retained_is_productive
#print axioms faithful_rereading_adds_nothing
#print axioms productive_test_is_sat
#print axioms no_productive_extension_is_unsat

end TGLExt.ProductiveSelection

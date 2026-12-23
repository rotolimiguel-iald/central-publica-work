import TGLExt.AMaquinaDasMortes


set_option autoImplicit false

/-!
# As mortes não preservam cláusulas de até três lados

Uma cota polinomial baseada somente no número de cláusulas de tamanho ≤ 3
não pode ser usada para a sombra: a primeira resolução já pode produzir
quatro lados.
-/

namespace Fronteira418.MortesEmTresLados

open TGLExt.AMaquinaDasMortes

/-- Duas cláusulas de três lados com a primeira letra em faces opostas. -/
def inicial : Finset (Finset (Fin 5 × Bool)) :=
  { {(0, true), (1, true), (2, true)},
    {(0, false), (3, true), (4, true)} }

/-- A união das duas cláusulas depois da morte da primeira letra. -/
def quatro : Finset (Fin 5 × Bool) :=
  {(1, true), (2, true), (3, true), (4, true)}

/-- A entrada tem somente cláusulas de até três lados. -/
theorem inicial_tem_ate_tres : ∀ c ∈ inicial, c.card ≤ 3 := by
  decide +kernel

/-- A primeira morte produz concretamente uma cláusula de quatro lados. -/
theorem a_primeira_morte_produz_quatro_lados :
    quatro ∈ morteS (0 : Fin 5) inicial ∧ quatro.card = 4 := by
  decide +kernel

/-- Logo, a sombra depois da morte não está contida nas cláusulas de até três lados. -/
theorem a_sombra_nao_permanece_em_tres_lados :
    ∃ c ∈ morteS (0 : Fin 5) inicial, ¬ c.card ≤ 3 := by
  exact ⟨quatro, a_primeira_morte_produz_quatro_lados.1, by decide⟩

end Fronteira418.MortesEmTresLados

#print axioms Fronteira418.MortesEmTresLados.inicial_tem_ate_tres
#print axioms Fronteira418.MortesEmTresLados.a_primeira_morte_produz_quatro_lados
#print axioms Fronteira418.MortesEmTresLados.a_sombra_nao_permanece_em_tres_lados

import TGLExt.Fronteira418.ParesUnariosCota

/-!
# Da entrada PHP marcada à corrente completa de pares
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open CLRS.Chapter34.Turing.PolyBuilder

/-- Produto do relógio PHP seguido do enumerador polinomial. -/
def paresPHP (input : List Bool) : List UnaryFrameSym :=
  paresUnariosOutput (relogioProdutoPHP input)

/-- Uma única TM2 polinomial produz todos os pares da entrada marcada. -/
noncomputable def paresPHP_TM2 : Turing.TM2ComputableInPolyTime id id paresPHP := by
  let composed := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    relogioProdutoPHP_TM2 paresUnarios_TM2
  change Turing.TM2ComputableInPolyTime id id
    (fun input => paresUnariosOutput (relogioProdutoPHP input))
  exact Classical.choice composed

/-- `blocoPares` é a dupla corrente de ranges, com índices naturais. -/
theorem blocoPares_eq_ranges (n start p : ℕ) :
    blocoPares n start p =
      (List.range p).flatMap fun u =>
        (List.range n).flatMap fun v => parUnario (start + u) v := by
  simp [blocoPares, linhaPares]

/-- A saída completa é a codificação do produto cartesiano na ordem original. -/
theorem paresUnariosOutput_eq_product (n : ℕ) :
    paresUnariosOutput (List.replicate n ()) =
      ((List.range n) ×ˢ (List.range n)).flatMap fun uv => parUnario uv.1 uv.2 := by
  simp [paresUnariosOutput, blocoPares_eq_ranges, SProd.sprod, List.product,
    List.flatMap_assoc, List.flatMap_map]

/-- Na entrada PHP, a corrente contém exatamente os pares de `0` a `p·b-1`. -/
theorem paresPHP_marcadosPHP (p b : ℕ) :
    paresPHP (marcadosPHP p b) =
      ((List.range (p * b)) ×ˢ (List.range (p * b))).flatMap fun uv =>
        parUnario uv.1 uv.2 := by
  unfold paresPHP paresUnariosOutput
  rw [relogioProdutoPHP_marcadosPHP]
  simpa [paresUnariosOutput] using paresUnariosOutput_eq_product (p * b)

end Fronteira418

#print axioms Fronteira418.paresPHP_TM2
#print axioms Fronteira418.blocoPares_eq_ranges
#print axioms Fronteira418.paresUnariosOutput_eq_product
#print axioms Fronteira418.paresPHP_marcadosPHP

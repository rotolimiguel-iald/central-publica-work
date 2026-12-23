import TGLExt.Fronteira418.PombosPositivosCota

/-!
# Forma serial dos pares negativos PHP

Os pares são percorridos em `List.range (p·b)` nas duas coordenadas. Um par
entra exatamente quando os restos módulo `b` coincidem. A prova preserva a
ordem e a saída crua de `phpCNF`.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2

/-- Os índices de `Fin n`, vistos como naturais, são `List.range n`. -/
theorem finRange_val (n : ℕ) : (List.finRange n).map Fin.val = List.range n := by
  apply List.ext_getElem
  · simp
  · intro i hi₁ hi₂
    simp

/-- O produto de listas comuta com o mapa das duas coordenadas. -/
theorem map_product {α β γ δ : Type} (f : α → γ) (g : β → δ) :
    ∀ (xs : List α) (ys : List β),
      (xs ×ˢ ys).map (Prod.map f g) = (xs.map f) ×ˢ (ys.map g) := by
  intro xs ys
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [List.map_map, ih]

/-- O resto da componente de buraco é o resto do índice na fita. -/
theorem compPHP_val_mod {p b : ℕ} (x : Fin (p * b)) :
    (compPHP x).val = x.val % b := by
  rfl

/-- Pares negativos sobre índices naturais, com restos comparados. -/
def paresNegativosSerial (n b : ℕ) : List (List (ℕ × Bool)) :=
  ((List.range n) ×ˢ (List.range n)).filterMap fun uv =>
    if uv.1 % b = uv.2 % b then some [(uv.1, false), (uv.2, false)] else none

/-- A forma serial é literalmente a parte negativa crua original. -/
theorem negativosPHPSerial_eq (p b : ℕ) :
    negativosPHPSerial p b = paresNegativosSerial (p * b) b := by
  let n := p * b
  let vals : Fin n × Fin n → ℕ × ℕ := Prod.map Fin.val Fin.val
  have hvals : ((List.finRange n) ×ˢ (List.finRange n)).map vals =
      (List.range n) ×ˢ (List.range n) := by
    dsimp [vals]
    rw [map_product, finRange_val]
  unfold negativosPHPSerial negativosPHP aFormulaNaFita paresNegativosSerial
  change ((List.finRange n ×ˢ List.finRange n).filterMap _).map _ = _
  rw [List.map_filterMap]
  rw [← hvals, List.filterMap_map]
  apply List.filterMap_congr
  intro uv huv
  by_cases h : compPHP uv.1 = compPHP uv.2
  · have hm : uv.1.val % b = uv.2.val % b := by
      rw [← compPHP_val_mod uv.1, ← compPHP_val_mod uv.2, h]
    simp [h, hm, parNegativoPHP, vals]
  · have hm : ¬ uv.1.val % b = uv.2.val % b := by
      intro he
      apply h
      apply Fin.ext
      simpa [compPHP_val_mod] using he
    simp [h, hm, vals]

end Fronteira418

#print axioms Fronteira418.finRange_val
#print axioms Fronteira418.map_product
#print axioms Fronteira418.compPHP_val_mod
#print axioms Fronteira418.negativosPHPSerial_eq

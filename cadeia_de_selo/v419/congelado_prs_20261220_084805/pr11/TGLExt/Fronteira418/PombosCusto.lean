import TGLExt.Fronteira418.PombosDetector

/-!
# O tamanho dos candidatos PHP

Cada cláusula de `phpCNF p b` tem no máximo `b+2` literais, e há no máximo
`p + (p·b)²` cláusulas. A fórmula crua tem, portanto, tamanho polinomial em
`p` e `b`. Isto mede os dados produzidos por cada candidato, não os passos de
uma TM2.
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- Cada cláusula PHP tem no máximo `b+2` literais. -/
theorem clausula_php_length (p b : ℕ) :
    ∀ C ∈ phpCNF p b, C.length ≤ b + 2 := by
  intro C hC
  unfold phpCNF at hC
  rw [List.mem_append] at hC
  rcases hC with hpos | hneg
  · obtain ⟨i, rfl⟩ := List.mem_ofFn.mp hpos
    simp [blocoPHP]
  · obtain ⟨uv, huv, he⟩ := List.mem_filterMap.mp hneg
    by_cases hc : compPHP uv.1 = compPHP uv.2
    · rw [if_pos hc] at he
      have hCe := Option.some.inj he
      rw [← hCe]
      simp [parNegativoPHP]
    · simp [hc] at he

/-- A fórmula PHP tem no máximo `p + (p·b)²` cláusulas. -/
theorem phpCNF_length_le (p b : ℕ) :
    (phpCNF p b).length ≤ p + (p * b) ^ 2 := by
  unfold phpCNF
  rw [List.length_append, List.length_ofFn]
  have h := List.length_filterMap_le
    (fun uv : Fin (p * b) × Fin (p * b) =>
      if compPHP uv.1 = compPHP uv.2 then some (parNegativoPHP uv.1 uv.2) else none)
    ((List.finRange (p * b)) ×ˢ (List.finRange (p * b)))
  have hprod : ((List.finRange (p * b)) ×ˢ (List.finRange (p * b))).length =
      (p * b) * (p * b) := by
    simpa using (List.length_product (List.finRange (p * b)) (List.finRange (p * b)))
  rw [hprod] at h
  simpa [pow_two] using Nat.add_le_add_left h p

/-- Uma lista com cláusulas de tamanho `c` tem no máximo `|φ|·c` literais. -/
theorem flatten_length_le {n : ℕ} (φ : CNF n) (c : ℕ)
    (h : ∀ C ∈ φ, C.length ≤ c) : φ.flatten.length ≤ φ.length * c := by
  induction φ with
  | nil => simp
  | cons C φ ih =>
    have hC := h C List.mem_cons_self
    have hrest := ih (fun D hD => h D (List.mem_cons_of_mem C hD))
    calc
      (C :: φ).flatten.length = C.length + φ.flatten.length := by simp
      _ ≤ c + φ.length * c := Nat.add_le_add hC hrest
      _ = (C :: φ).length * c := by simp; ring

/-- A fórmula crua preserva o número total de literais. -/
theorem flatten_aFormulaNaFita {n : ℕ} (φ : CNF n) :
    (aFormulaNaFita φ).flatten.length = φ.flatten.length := by
  induction φ with
  | nil => rfl
  | cons C φ ih =>
    simp only [aFormulaNaFita, List.map_cons, List.flatten_cons,
      List.length_append, List.length_map]
    exact congrArg (fun t => C.length + t) ih

/-- O tamanho da fórmula crua produzida por um candidato é polinomial em `p,b`. -/
theorem php_raw_flatten_le (p b : ℕ) :
    (aFormulaNaFita (phpCNF p b)).flatten.length ≤ (p + (p * b) ^ 2) * (b + 2) := by
  calc
    (aFormulaNaFita (phpCNF p b)).flatten.length = (phpCNF p b).flatten.length :=
      flatten_aFormulaNaFita _
    _ ≤ (phpCNF p b).length * (b + 2) :=
      flatten_length_le _ _ (clausula_php_length p b)
    _ ≤ (p + (p * b) ^ 2) * (b + 2) :=
      Nat.mul_le_mul_right _ (phpCNF_length_le p b)

/-- A mesma cota escrita no comprimento da entrada que limita `p,b`. -/
theorem php_raw_flatten_le_L (p b L : ℕ) (hp : p ≤ L) (hb : b ≤ L) :
    (aFormulaNaFita (phpCNF p b)).flatten.length ≤ (L + L ^ 4) * (L + 2) := by
  have h := php_raw_flatten_le p b
  have hpb : p * b ≤ L * L := Nat.mul_le_mul hp hb
  have hpb2 : (p * b) ^ 2 ≤ (L * L) ^ 2 := Nat.pow_le_pow_left hpb 2
  have hpb4 : (L * L) ^ 2 = L ^ 4 := by ring
  have hleft : p + (p * b) ^ 2 ≤ L + L ^ 4 := by rw [← hpb4]; omega
  have hright : b + 2 ≤ L + 2 := by omega
  exact h.trans (Nat.mul_le_mul hleft hright)

end Fronteira418

#print axioms Fronteira418.clausula_php_length
#print axioms Fronteira418.phpCNF_length_le
#print axioms Fronteira418.flatten_length_le
#print axioms Fronteira418.flatten_aFormulaNaFita
#print axioms Fronteira418.php_raw_flatten_le
#print axioms Fronteira418.php_raw_flatten_le_L

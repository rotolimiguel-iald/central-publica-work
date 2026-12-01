import AMaquinaVerificaFinal

set_option autoImplicit false

example (l : List ℕ) (n : ℕ) : l.drop n = [] ↔ l.length ≤ n := by exact List.drop_eq_nil_iff_le
example (a b : ℕ) : a < b ∨ a ≥ b := lt_or_ge a b
example (a b : ℕ) (h : a ≤ b) : a = b ∨ a < b := Nat.eq_or_lt_of_le h
example (l : List ℕ) : l.drop l.length = [] := List.drop_length l
example (l : List ℕ) (n : ℕ) (h : l.length ≤ n) : l.drop n = [] := by
  rw [List.drop_eq_nil_iff_le]
  exact h

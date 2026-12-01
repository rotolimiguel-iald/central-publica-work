import io

p = "OSolverGF2.lean"
s = io.open(p, encoding="utf-8").read()

a = """/-- [DEF] O bit de pivô: o primeiro bit aceso da máscara. -/
def bitPivo {n : ℕ} (a : Fin n → Bool) : Option (Fin n) :=
  (List.finRange n).find? fun i => a i

/-- O bit de pivô está aceso na máscara. (Auxiliar do solver.) -/
theorem bitPivo_spec {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    a i = true :=
  List.find?_some h

/-- Sem bit de pivô, a máscara é a zero. (Auxiliar do solver.) -/
theorem bitPivo_none_spec {n : ℕ} (a : Fin n → Bool) (h : bitPivo a = none) :
    ∀ i : Fin n, a i = false := by
  intro i
  unfold bitPivo at h
  have h2 := (List.find?_eq_none.mp h) i (List.mem_finRange i)
  cases ha : a i with
  | false => rfl
  | true => exact absurd ha h2"""

b = """/-- [DEF] O bit de pivô: o menor bit aceso da máscara (o mínimo do conjunto dos bits acesos). -/
def bitPivo {n : ℕ} (a : Fin n → Bool) : Option (Fin n) :=
  if h : (Finset.univ.filter fun i => a i = true).Nonempty then
    some ((Finset.univ.filter fun i => a i = true).min' h)
  else none

/-- O bit de pivô está aceso na máscara. (Auxiliar do solver.) -/
theorem bitPivo_spec {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    a i = true := by
  unfold bitPivo at h
  split at h
  · have h2 := Option.some.inj h
    have hmem := Finset.min'_mem _ _
    rw [← h2] at hmem
    rw [Finset.mem_filter] at hmem
    exact hmem.2
  · simp at h

/-- ★ O bit de pivô é o MENOR aceso: todo bit aceso fica nele ou além. (Auxiliar do invariante.) -/
theorem bitPivo_minimal {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    ∀ j : Fin n, a j = true → i ≤ j := by
  unfold bitPivo at h
  split at h
  · rename_i hne
    have h2 := Option.some.inj h
    intro j hj
    have hmem : j ∈ Finset.univ.filter (fun k => a k = true) := by
      rw [Finset.mem_filter]
      exact ⟨Finset.mem_univ j, hj⟩
    have hle := Finset.min'_le _ j hmem
    rw [← h2] at hle
    exact hle
  · simp at h

/-- Sem bit de pivô, a máscara é a zero. (Auxiliar do solver.) -/
theorem bitPivo_none_spec {n : ℕ} (a : Fin n → Bool) (h : bitPivo a = none) :
    ∀ i : Fin n, a i = false := by
  intro i
  unfold bitPivo at h
  split at h
  · simp at h
  · rename_i hne
    by_contra hc
    have hmem : i ∈ Finset.univ.filter (fun k => a k = true) := by
      rw [Finset.mem_filter]
      exact ⟨Finset.mem_univ i, hc⟩
    exact hne (Finset.nonempty_of_mem hmem)"""

assert s.count(a) == 1
s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

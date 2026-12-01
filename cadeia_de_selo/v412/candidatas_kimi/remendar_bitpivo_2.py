import io

p = "OSolverGF2.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. a definição com o tipo pinado
("""def bitPivo {n : ℕ} (a : Fin n → Bool) : Option (Fin n) :=
  if h : (Finset.univ.filter fun i => a i = true).Nonempty then
    some ((Finset.univ.filter fun i => a i = true).min' h)
  else none""",
"""def bitPivo {n : ℕ} (a : Fin n → Bool) : Option (Fin n) :=
  if h : ((Finset.univ : Finset (Fin n)).filter fun i => a i = true).Nonempty then
    some (((Finset.univ : Finset (Fin n)).filter fun i => a i = true).min' h)
  else none"""),
# 2. o spec
("""theorem bitPivo_spec {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    a i = true := by
  unfold bitPivo at h
  split at h
  · have h2 := Option.some.inj h
    have hmem := Finset.min'_mem _ _
    rw [← h2] at hmem
    rw [Finset.mem_filter] at hmem
    exact hmem.2
  · simp at h""",
"""theorem bitPivo_spec {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    a i = true := by
  unfold bitPivo at h
  split at h
  · rename_i hne
    have h2 := Option.some.inj h
    have hmem : ((Finset.univ : Finset (Fin n)).filter fun k => a k = true).min' hne ∈
        (Finset.univ : Finset (Fin n)).filter (fun k => a k = true) := Finset.min'_mem _ _
    rw [h2] at hmem
    rw [Finset.mem_filter] at hmem
    exact hmem.2
  · simp at h"""),
# 3. o minimal com o have afirmado
("""  · rename_i hne
    have h2 := Option.some.inj h
    intro j hj
    have hmem : j ∈ Finset.univ.filter (fun k => a k = true) := by
      rw [Finset.mem_filter]
      exact ⟨Finset.mem_univ j, hj⟩
    have hle := Finset.min'_le _ j hmem
    rw [← h2] at hle
    exact hle
  · simp at h""",
"""  · rename_i hne
    have h2 := Option.some.inj h
    intro j hj
    have hmem : j ∈ (Finset.univ : Finset (Fin n)).filter (fun k => a k = true) := by
      rw [Finset.mem_filter]
      exact ⟨Finset.mem_univ j, hj⟩
    have hle : ((Finset.univ : Finset (Fin n)).filter (fun k => a k = true)).min' hne ≤ j :=
      Finset.min'_le j hmem
    rw [h2] at hle
    exact hle
  · simp at h"""),
# 4. o none_spec com a Nonempty por par
("""  · rename_i hne
    by_contra hc
    have hmem : i ∈ Finset.univ.filter (fun k => a k = true) := by
      rw [Finset.mem_filter]
      exact ⟨Finset.mem_univ i, hc⟩
    exact hne (Finset.nonempty_of_mem hmem)""",
"""  · rename_i hne
    by_contra hc
    have hbit : a i = true := by
      cases ha : a i with
      | false => exact absurd ha hc
      | true => rfl
    have hmem : i ∈ (Finset.univ : Finset (Fin n)).filter (fun k => a k = true) := by
      rw [Finset.mem_filter]
      exact ⟨Finset.mem_univ i, hbit⟩
    exact hne ⟨i, hmem⟩"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

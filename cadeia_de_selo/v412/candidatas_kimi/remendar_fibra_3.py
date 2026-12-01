import io

p = "AFibraECoclasse.lean"
s = io.open(p, encoding="utf-8").read()

a = """    refine ⟨xorPonto x x₀, ?_, ?_⟩
    · simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀"""
b = """    refine ⟨xorPonto x x₀, ?_, ?_⟩
    · have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀"""
assert s.count(a) == 1
s = s.replace(a, b)

a2 = """    obtain ⟨k, hk, hkx⟩ := h
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hk
    have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀"""
b2 = """    obtain ⟨k, hk, hkx⟩ := h
    have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀"""
assert s.count(a2) == 1
s = s.replace(a2, b2)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

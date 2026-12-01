import io

p = "OSolverGF2_Parte3.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. find?_de_unico: o match no lugar do if
("""    rw [List.find?_cons]
    by_cases ha : p a = true
    · rw [if_pos ha]
      exact congrArg some (huni a (List.mem_cons_self) ha)
    · rw [if_neg ha]
      apply ih""",
"""    rw [List.find?_cons]
    by_cases ha : p a = true
    · rw [ha]
      exact congrArg some (huni a (List.mem_cons_self) ha)
    · have haf : p a = false := by simp [ha]
      rw [haf]
      apply ih"""),
# 2. o absurd com os argumentos certos
("""  rw [Finset.sum_eq_single i houtros (fun h => absurd h (Finset.mem_univ i))]""",
"""  rw [Finset.sum_eq_single i houtros (fun h => absurd (Finset.mem_univ i) h)]"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

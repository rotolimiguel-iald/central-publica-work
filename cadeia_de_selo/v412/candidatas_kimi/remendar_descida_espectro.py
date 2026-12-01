import io

p = "ADescidaComEspectro.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
("Or.inl ⟨k, le_refl k, hpark⟩", "Or.inl ⟨k, Nat.le_succ k, hpark⟩"),
("exact List.mem_map_of_mem sombraDe hmem", "exact List.mem_map_of_mem hmem"),
("""            exact ⟨hnd, List.nodup_singleton _, List.disjoint_singleton_right.mpr hfora⟩""",
"""            refine ⟨hnd, List.nodup_singleton _, ?_⟩
            intro sombra hs1 hs2
            rw [List.mem_singleton] at hs2
            subst hs2
            exact hfora hs1"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n >= 1, f"remendo {i} ausente"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

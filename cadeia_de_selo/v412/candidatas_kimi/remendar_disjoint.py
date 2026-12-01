import io

p = "ADescidaComEspectro.lean"
s = io.open(p, encoding="utf-8").read()

a = """            refine ⟨hnd, List.nodup_singleton _, ?_⟩
            intro sombra hs1 hs2
            rw [List.mem_singleton] at hs2
            subst hs2
            exact hfora hs1"""
b = """            refine ⟨hnd, List.nodup_singleton _, ?_⟩
            intro sombra hs1 sombra2 hmem2
            rw [List.mem_singleton] at hmem2
            subst hmem2
            intro hcontra
            subst hcontra
            exact hfora hs1"""

assert s.count(a) == 1, f"alvo ausente: {s.count(a)}"
s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

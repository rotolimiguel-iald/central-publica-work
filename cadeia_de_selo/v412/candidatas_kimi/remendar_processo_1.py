import io

p = "OProcessoDaLuz.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
("""    obtain ⟨h1, h2⟩ := append_snod_inj hdec
    subst h1
    subst h2
    exact hdiv""",
"""    obtain ⟨h1, h2⟩ := append_snod_inj hdec
    rw [Prod.mk.injEq] at h2
    obtain ⟨haa, hvv⟩ := h2
    subst haa
    subst hvv
    subst h1
    exact hdiv"""),
("""      | cons u R => exact ⟨R.reverse, u, by rw [← hr]; simp⟩""",
"""      | cons u R => exact ⟨R.reverse, u, by rw [← List.reverse_reverse S₁, hr]; simp⟩"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

import io

p = "ADualidade.lean"
s = io.open(p, encoding="utf-8").read()

# A. a docstring órfã
aA = """/-- O xor dobrado com início: dobrar a partir de `b` é o xor de `b` com a dobra pura. (Auxiliar da
extração.) -/
/-- O ponto zero é neutro no xor. (Auxiliar da extração.) -/"""
bA = """/-- O ponto zero é neutro no xor; o xor dobrado com início é o xor com a dobra pura. (Auxiliares da
extração.) -/"""
assert s.count(aA) == 1, "A"
s = s.replace(aA, bA)

# B. o cons do xorComb_de_iniciado com o show
aB = """  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    simp only [xorPonto]
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> decide"""
bB = """  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    show ((b i != a i) != (ax.foldl xorPonto (fun _ => false)) i)
      = (b i != ((false != a i) != (ax.foldl xorPonto (fun _ => false)) i))
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> decide"""
assert s.count(aB) == 1, "B"
s = s.replace(aB, bB)

# C. a injeção: rw + simp at h2
aC = """    · rfl
    · exact absurd h2 (by decide)
    · exact absurd h2 (by decide)
    · rfl"""
bC = """    · rfl
    · rw [hm2, ha2] at h2; simp at h2
    · rw [hm2, ha2] at h2; simp at h2
    · rfl"""
assert s.count(aC) == 1, "C"
s = s.replace(aC, bC)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

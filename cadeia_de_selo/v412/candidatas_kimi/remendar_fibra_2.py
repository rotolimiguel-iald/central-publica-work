import io

p = "AFibraECoclasse.lean"
s = io.open(p, encoding="utf-8").read()

# o lema de comprimento antes do teorema da fibra
a = """/-- ★ **A FIBRA É A COCLASSE**: os pontos com leitura `vals` são as translações, pelo ponto que serve, dos
pontos do núcleo. (O resíduo é afim: a estrutura que a dualidade lê.) -/"""
b = """/-- O comprimento da leitura é o número de eixos. (Auxiliar da coclasse.) -/
theorem leitura2_length {n : ℕ} (axes : List (Fin n → Bool)) (x : Fin n → Bool) :
    (leitura2 axes x).length = axes.length := by
  unfold leitura2
  rw [List.length_map]

/-- ★ **A FIBRA É A COCLASSE**: os pontos com leitura `vals` são as translações, pelo ponto que serve, dos
pontos do núcleo. (O resíduo é afim: a estrutura que a dualidade lê.) -/"""
assert s.count(a) == 1
s = s.replace(a, b)

# os dois hlen pelo lema
a2 = """      have hlen : vals.length = axes.length := by rw [← hx₀]; simp [leitura2]"""
b2 = """      have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀"""
a3 = """    have hlen : vals.length = axes.length := by rw [← hx₀]; simp [leitura2]"""
b3 = """    have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀"""
assert s.count(a2) == 1
s = s.replace(a2, b2)
assert s.count(a3) == 1
s = s.replace(a3, b3)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

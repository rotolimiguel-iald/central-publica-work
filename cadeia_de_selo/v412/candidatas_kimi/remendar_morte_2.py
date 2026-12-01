import io

p = "AMorteEARessurreicao.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. zipAdd_cancel, caso nil
("""  | nil =>
    intro v₂ hl
    simp [List.length_eq_zero] at hl
    subst hl
    rfl
  | cons a ax ih =>
    intro v₂ hl
    cases v₂ with
    | nil => simp at hl
    | cons b bx =>
      have hhead : a + (a + b) = b := by
        rw [← add_assoc, CharTwo.add_self_eq_zero, zero_add]""",
"""  | nil =>
    intro v₂ hl
    cases v₂ with
    | nil => rfl
    | cons c cs => simp at hl
  | cons a ax ih =>
    intro v₂ hl
    cases v₂ with
    | nil => simp at hl
    | cons b bx =>
      have hhead : a + (a + b) = b := by
        rw [← add_assoc, CharTwo.add_self_eq_zero, zero_add]"""),
# 2. zipAdd_cancel_esq, caso nil + cadeia da cabeça
("""  | nil =>
    intro v₂ hl
    simp [List.length_eq_zero] at hl
    subst hl
    rfl
  | cons a ax ih =>
    intro v₂ hl
    cases v₂ with
    | nil => simp at hl
    | cons b bx =>
      have hhead : b + (a + b) = a := by
        rw [← add_assoc, add_comm b a, ← add_assoc, CharTwo.add_self_eq_zero, add_zero]""",
"""  | nil =>
    intro v₂ hl
    cases v₂ with
    | nil => rfl
    | cons c cs => simp at hl
  | cons a ax ih =>
    intro v₂ hl
    cases v₂ with
    | nil => simp at hl
    | cons b bx =>
      have hhead : b + (a + b) = a := by
        rw [add_comm b (a + b), add_assoc, CharTwo.add_self_eq_zero, add_zero]"""),
# 3. fibras_iguais: o comprimento para os cancelamentos
("""    rw [leitura2_xor, x.2, hd, zipAdd_cancel]
  · have hd : leitura2 axes (xorPonto x₁ x₂) = List.zipWith (· + ·) v₁ v₂ := by
      rw [leitura2_xor, h1, h2]
    rw [leitura2_xor, y.2, hd, zipAdd_cancel_esq]""",
"""    rw [leitura2_xor, x.2, hd, zipAdd_cancel v₁ v₂ hlen]
  · have hd : leitura2 axes (xorPonto x₁ x₂) = List.zipWith (· + ·) v₁ v₂ := by
      rw [leitura2_xor, h1, h2]
    rw [leitura2_xor, y.2, hd, zipAdd_cancel_esq v₁ v₂ hlen]"""),
# 3b. o hlen antes do refine
("""  simp only [← Fintype.card_subtype]
  apply Fintype.card_congr
  refine ⟨fun x => ⟨xorPonto x.1 (xorPonto x₁ x₂), ?_⟩, fun y => ⟨xorPonto y.1 (xorPonto x₁ x₂), ?_⟩,
    ?_, ?_⟩""",
"""  have hlen : v₁.length = v₂.length := by
    rw [← h1, ← h2]
    simp [leitura2, List.length_map]
  simp only [← Fintype.card_subtype]
  apply Fintype.card_congr
  refine ⟨fun x => ⟨xorPonto x.1 (xorPonto x₁ x₂), ?_⟩, fun y => ⟨xorPonto y.1 (xorPonto x₁ x₂), ?_⟩,
    ?_, ?_⟩"""),
# 4. serveEspectro2_leitura2: o hcons na forma reduzida
("""    have hcons : leitura2 (((a, v) :: S').map Prod.fst) x
        = paridade2 x a :: leitura2 (S'.map Prod.fst) x := by
      simp [leitura2, List.map_cons]""",
"""    have hcons : leitura2 (a :: S'.map Prod.fst) x
        = paridade2 x a :: leitura2 (S'.map Prod.fst) x := by
      simp [leitura2]"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

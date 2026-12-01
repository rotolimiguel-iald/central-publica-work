import io

p = "AMorteEARessurreicao.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. xorPonto_invol: show antes do cases
("""theorem xorPonto_invol {n : ℕ} (x d : Fin n → Bool) : xorPonto (xorPonto x d) d = x := by
  ext i
  cases x i <;> cases d i <;> rfl""",
"""theorem xorPonto_invol {n : ℕ} (x d : Fin n → Bool) : xorPonto (xorPonto x d) d = x := by
  ext i
  show ((x i != d i) != d i) = x i
  cases hx : x i <;> cases hd : d i <;> rfl"""),
# 2. zipAdd_cancel: com a hipótese de comprimentos iguais
("""/-- O cancelamento do eco, à esquerda: `v₁ ⊞ (v₁ ⊞ v₂) = v₂`. (Auxiliar da homogeneidade.) -/
theorem zipAdd_cancel : ∀ (v₁ v₂ : List (ZMod 2)),
    List.zipWith (· + ·) v₁ (List.zipWith (· + ·) v₁ v₂) = v₂ := by
  intro v₁
  induction v₁ with
  | nil => intro v₂; cases v₂ <;> rfl
  | cons a ax ih =>
    intro v₂
    cases v₂ with
    | nil => rfl
    | cons b bx =>
      have hhead : a + (a + b) = b := by
        rw [add_assoc, CharTwo.add_self_eq_zero, zero_add]
      simp [List.zipWith_cons_cons, hhead, ih]""",
"""/-- O cancelamento do eco, à esquerda: `v₁ ⊞ (v₁ ⊞ v₂) = v₂`, com os dois ecos do mesmo comprimento.
(Auxiliar da homogeneidade.) -/
theorem zipAdd_cancel : ∀ (v₁ v₂ : List (ZMod 2)), v₁.length = v₂.length →
    List.zipWith (· + ·) v₁ (List.zipWith (· + ·) v₁ v₂) = v₂ := by
  intro v₁
  induction v₁ with
  | nil =>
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
        rw [← add_assoc, CharTwo.add_self_eq_zero, zero_add]
      have hll : ax.length = bx.length := by simpa using hl
      simp [List.zipWith_cons_cons, hhead, ih bx hll]"""),
# 3. zipAdd_cancel_esq: idem, com a comutação
("""/-- O cancelamento do eco, cruzado: `v₂ ⊞ (v₁ ⊞ v₂) = v₁`. (Auxiliar da homogeneidade.) -/
theorem zipAdd_cancel_esq : ∀ (v₁ v₂ : List (ZMod 2)),
    List.zipWith (· + ·) v₂ (List.zipWith (· + ·) v₁ v₂) = v₁ := by
  intro v₁
  induction v₁ with
  | nil => intro v₂; cases v₂ <;> rfl
  | cons a ax ih =>
    intro v₂
    cases v₂ with
    | nil => rfl
    | cons b bx =>
      have hhead : b + (a + b) = a := by
        rw [add_comm b (a + b), add_assoc, CharTwo.add_self_eq_zero, zero_add]
      simp [List.zipWith_cons_cons, hhead, ih]""",
"""/-- O cancelamento do eco, cruzado: `v₂ ⊞ (v₁ ⊞ v₂) = v₁`, com os dois ecos do mesmo comprimento.
(Auxiliar da homogeneidade.) -/
theorem zipAdd_cancel_esq : ∀ (v₁ v₂ : List (ZMod 2)), v₁.length = v₂.length →
    List.zipWith (· + ·) v₂ (List.zipWith (· + ·) v₁ v₂) = v₁ := by
  intro v₁
  induction v₁ with
  | nil =>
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
        rw [← add_assoc, add_comm b a, ← add_assoc, CharTwo.add_self_eq_zero, add_zero]
      have hll : ax.length = bx.length := by simpa using hl
      simp [List.zipWith_cons_cons, hhead, ih bx hll]"""),
# 4. append_snod_inj: singleton_append antes do cons.injEq
("""  have hr := congrArg List.reverse h
  simp only [List.reverse_append, List.reverse_singleton] at hr
  rw [List.cons.injEq] at hr
  exact ⟨List.reverse_injective hr.2, hr.1⟩""",
"""  have hr := congrArg List.reverse h
  simp only [List.reverse_append, List.reverse_singleton, List.singleton_append] at hr
  rw [List.cons.injEq] at hr
  exact ⟨List.reverse_injective hr.2, hr.1⟩"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

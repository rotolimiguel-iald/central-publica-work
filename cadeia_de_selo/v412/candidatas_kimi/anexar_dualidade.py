import io

p = "ADualidade.lean"
s = io.open(p, encoding="utf-8").read()

marcador = "/-- O xor da lista iniciada: dobrar com início. (Auxiliar da extração.) -/"
idx = s.find(marcador)
assert idx > 0
s = s[:idx]

resto = """/-- O xor dobrado com início: dobrar a partir de `b` é o xor de `b` com a dobra pura. (Auxiliar da
extração.) -/
theorem xorComb_de_iniciado {n : ℕ} (b : Fin n → Bool) (l : List (Fin n → Bool)) :
    l.foldl xorPonto b = xorPonto b (l.foldl xorPonto (fun _ => false)) := by
  induction l generalizing b with
  | nil =>
    ext i
    unfold xorPonto
    cases hb : b i <;> decide
  | cons a ax ih =>
    simp only [List.foldl_cons]
    rw [ih, ih]
    ext i
    unfold xorPonto
    cases hb : b i <;> cases ha : a i <;> cases hF : (ax.foldl xorPonto (fun _ => false)) i <;> decide

/-- O xor da lista composta é o xor das dobras. (Auxiliar da extração.) -/
theorem xorComb_append {n : ℕ} (s₁ s₂ : List (Fin n → Bool)) :
    xorComb (s₁ ++ s₂) = xorPonto (xorComb s₁) (xorComb s₂) := by
  unfold xorComb
  rw [List.foldl_append]
  exact xorComb_de_iniciado _ _

/-- O xor de um eixo só é o próprio eixo. (Auxiliar da extração.) -/
theorem xorComb_un {n : ℕ} (m : Fin n → Bool) : xorComb [m] = m := by
  unfold xorComb
  ext i
  unfold xorPonto
  simp

/-- A leitura zero sse cada eixo lê zero. (Auxiliar da ponte do núcleo.) -/
theorem leitura2_zeros_sse {n : ℕ} (axes : List (Fin n → Bool)) (x : Fin n → Bool) :
    leitura2 axes x = List.replicate axes.length 0 ↔ ∀ a ∈ axes, paridade2 x a = 0 := by
  unfold leitura2
  induction axes with
  | nil => simp
  | cons a ax ih =>
    rw [List.map_cons, List.replicate_succ, List.cons.injEq, List.forall_mem_cons]
    constructor
    · intro h
      exact ⟨h.1, ih.mp h.2⟩
    · intro h
      exact ⟨h.1, ih.mpr h.2⟩

/-- ★ A extração: o funcional no span dos funcionais dos eixos dá o eixo no span dos eixos. (O último
quilômetro da dualidade: a leitura da base.) -/
theorem o_funcional_no_span_extrai_o_eixo {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool)
    (h : funcDe (comoVetor a)
      ∈ Submodule.span (ZMod 2) ((fun m => funcDe (comoVetor m)) '' {m | m ∈ axes})) :
    eixoNoSpan axes a := by
  have hP : ∃ m : Fin n → Bool,
      (∃ sub : List (Fin n → Bool), sub ⊆ axes ∧ xorComb sub = m)
        ∧ funcDe (comoVetor a) = funcDe (comoVetor m) := by
    refine Submodule.span_induction (p := fun φ (_ : φ ∈ Submodule.span (ZMod 2) _) =>
      ∃ m : Fin n → Bool, (∃ sub : List (Fin n → Bool), sub ⊆ axes ∧ xorComb sub = m)
        ∧ φ = funcDe (comoVetor m)) ?_ ?_ ?_ ?_ h
    · intro φ hφ
      obtain ⟨m0, hm0, hφ0⟩ := hφ
      exact ⟨m0, ⟨[m0], by simpa using hm0, xorComb_un m0⟩, hφ0.symm⟩
    · exact ⟨fun _ => false, ⟨[], List.nil_subset _, rfl⟩, by
        show (0 : Module.Dual (ZMod 2) (Fin n → ZMod 2)) = funcDe (comoVetor fun _ => false)
        have h0 : comoVetor (fun _ => false) = (0 : Fin n → ZMod 2) := by
          ext i
          simp [comoVetor]
        rw [h0, funcDe_zero]⟩
    · intro φ₁ φ₂ _ _ hφ₁ hφ₂
      obtain ⟨m₁, ⟨sub1, hsub1, hx1⟩, hφ1⟩ := hφ₁
      obtain ⟨m₂, ⟨sub2, hsub2, hx2⟩, hφ2⟩ := hφ₂
      refine ⟨xorPonto m₁ m₂, ⟨sub1 ++ sub2, ?_, ?_⟩, ?_⟩
      · intro s hs
        rw [List.mem_append] at hs
        cases hs with
        | inl h1 => exact hsub1 h1
        | inr h2 => exact hsub2 h2
      · rw [xorComb_append, hx1, hx2]
      · rw [hφ1, hφ2]
        show funcDe (comoVetor m₁) + funcDe (comoVetor m₂) = funcDe (comoVetor (xorPonto m₁ m₂))
        rw [funcDe_xorPonto]
        exact (funcDeMap.map_add _ _).symm
    · intro r φ _ hφ
      obtain ⟨m₀, hsub0, hφ0⟩ := hφ
      cases zmod2_exaustivo r with
      | inl hr =>
        refine ⟨fun _ => false, ⟨[], List.nil_subset _, rfl⟩, ?_⟩
        rw [hr]
        show (0 : ZMod 2) • φ = funcDe (comoVetor fun _ => false)
        rw [zero_smul]
        have h0 : comoVetor (fun _ => false) = (0 : Fin n → ZMod 2) := by
          ext i
          simp [comoVetor]
        rw [h0, funcDe_zero]
      | inr hr =>
        rw [hr]
        exact ⟨m₀, hsub0, by rw [one_smul]; exact hφ0⟩
  obtain ⟨m, hsub, hfunc⟩ := hP
  have hm : m = a := by
    have h1 : comoVetor m = comoVetor a := funcDe_inj _ _ hfunc
    ext i
    have h2 := congrFun h1 i
    unfold comoVetor at h2
    cases m i <;> cases a i <;> simp_all
  obtain ⟨sub, hsub, hxor⟩ := hsub
  exact ⟨sub, hsub, by rw [hxor]; exact hm⟩

/-- ★★ **A DUALIDADE** — a aniquilação do núcleo é o span das linhas: o eixo que se anula no núcleo da
leitura está no span dos eixos. (O teorema do aniquilador duplo do Mathlib, trazido ao vocabulário da
casa.) -/
theorem a_dualidade {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool)
    (h : ∀ k : Fin n → Bool, leitura2 axes k = List.replicate axes.length 0 → paridade2 k a = 0) :
    eixoNoSpan axes a := by
  classical
  set Φ : Subspace (ZMod 2) (Module.Dual (ZMod 2) (Fin n → ZMod 2)) :=
    Submodule.span (ZMod 2) ((fun m => funcDe (comoVetor m)) '' {m | m ∈ axes}) with hΦ
  have hfin : FiniteDimensional (ZMod 2) Φ := by
    apply Module.Finite.span_of_finite
    exact (Set.finite_mem_list axes).image _
  have hmem : funcDe (comoVetor a) ∈ Φ.dualCoannihilator.dualAnnihilator := by
    rw [Submodule.mem_dualAnnihilator]
    intro v hv
    rw [Submodule.mem_dualCoannihilator] at hv
    have hk : leitura2 axes (comoPonto v) = List.replicate axes.length 0 := by
      rw [leitura2_zeros_sse]
      intro a0 ha0
      rw [paridade2_e_o_funcional, comoPonto_ida_e_volta]
      exact hv _ (Submodule.subset_span ⟨a0, by simpa using ha0, rfl⟩)
    have h0 := h (comoPonto v) hk
    rw [paridade2_e_o_funcional, comoPonto_ida_e_volta] at h0
    exact h0
  rw [Subspace.dualCoannihilator_dualAnnihilator_eq] at hmem
  exact o_funcional_no_span_extrai_o_eixo axes a (hΦ ▸ hmem)

/-- ★★ **O EIXO TRANSVERSAL DIVIDE SEMPRE** — o G2′ fechado: o eixo fora do span, com o resíduo habitado,
toma os dois valores dentro do resíduo. A morte realiza a poda; a leitura divide sempre. -/
theorem o_eixo_transversal_divide {n : ℕ} (axes : List (Fin n → Bool)) (vals : List (ZMod 2))
    (a : Fin n → Bool) (hfora : ¬ eixoNoSpan axes a)
    (x₀ : Fin n → Bool) (hx₀ : leitura2 axes x₀ = vals) :
    (∃ x : Fin n → Bool, leitura2 axes x = vals ∧ paridade2 x a = 0)
      ∧ (∃ x : Fin n → Bool, leitura2 axes x = vals ∧ paridade2 x a = 1) := by
  cases zmod2_exaustivo (paridade2 x₀ a) with
  | inl hv0 =>
    refine ⟨⟨x₀, hx₀, hv0⟩, ?_⟩
    by_contra hnao
    push_neg at hnao
    have hzero : ∀ k : Fin n → Bool, leitura2 axes k = List.replicate axes.length 0 →
        paridade2 k a = 0 := by
      intro k hk
      have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀
      have hcom : leitura2 axes (xorPonto k x₀) = vals := by
        rw [leitura2_xor, hk, hx₀, zipAdd_zero_esq _ _ hlen]
      have hpar := hnao (xorPonto k x₀) hcom
      have hpar0 : paridade2 (xorPonto k x₀) a = 0 := by
        cases zmod2_exaustivo (paridade2 (xorPonto k x₀) a) with
        | inl h1 => exact h1
        | inr h1 => exact absurd h1 hpar
      rw [paridade2_add, hv0, add_zero] at hpar0
      exact hpar0
    exact hfora (a_dualidade axes a hzero)
  | inr hv1 =>
    refine ⟨?_, ⟨x₀, hx₀, hv1⟩⟩
    by_contra hnao
    push_neg at hnao
    have hzero : ∀ k : Fin n → Bool, leitura2 axes k = List.replicate axes.length 0 →
        paridade2 k a = 0 := by
      intro k hk
      have hlen : vals.length = axes.length := by rw [← hx₀]; exact leitura2_length axes x₀
      have hcom : leitura2 axes (xorPonto k x₀) = vals := by
        rw [leitura2_xor, hk, hx₀, zipAdd_zero_esq _ _ hlen]
      have hpar := hnao (xorPonto k x₀) hcom
      have hpar1 : paridade2 (xorPonto k x₀) a = 1 := by
        cases zmod2_exaustivo (paridade2 (xorPonto k x₀) a) with
        | inl h1 => exact absurd h1 hpar
        | inr h1 => exact h1
      rw [paridade2_add, hv1] at hpar1
      have h2 : paridade2 k a + 1 = 1 := hpar1
      have h3 : paridade2 k a = 0 := by
        cases zmod2_exaustivo (paridade2 k a) with
        | inl hh => exact hh
        | inr hh => rw [hh] at h2; simp at h2
      exact h3
    exact hfora (a_dualidade axes a hzero)

end TGLExt.ADualidade

#print axioms TGLExt.ADualidade.a_dualidade
#print axioms TGLExt.ADualidade.o_eixo_transversal_divide
#print axioms TGLExt.ADualidade.o_funcional_no_span_extrai_o_eixo
"""

s = s + resto
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK, tamanho:", len(s))

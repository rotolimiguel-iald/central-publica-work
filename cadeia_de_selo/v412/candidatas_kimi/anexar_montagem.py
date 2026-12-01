import io

p = "OSolverGF2_Parte4.lean"
s = io.open(p, encoding='utf-8').read()

ancora = "end TGLExt.OSolverGF2_Parte4"
assert s.count(ancora) == 1

novo = """/-- ★ A inserção preserva a forma isolada. -/
theorem inserirEscalonado_preserva_isolada {n : ℕ} (pivots : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (hiso : formaIsolada pivots) :
    formaIsolada (inserirEscalonado e pivots) := by
  unfold inserirEscalonado
  dsimp only []
  obtain ⟨hiso1, hiso2, hiso3⟩ := hiso
  set av := reduzirNova e.1 e.2 pivots with hav
  cases hb : bitPivo av.1 with
  | none =>
    dsimp only []
    exact hiso
  | some q =>
    dsimp only []
    have livre : ∀ j : Fin n, (∃ p ∈ pivots, bitPivo p.1 = some j) → av.1 j = false :=
      fun j hj => reduzirNova_livre pivots hiso _ _ j hj
    -- F2: o pivô da mapeada é o da original
    have hpiv : ∀ p₀ ∈ pivots, ∀ i₀ : Fin n, bitPivo p₀.1 = some i₀ →
        bitPivo (if p₀.1 q = true then (xorPonto p₀.1 av.1, p₀.2 + av.2) else p₀).1 = some i₀ := by
      intro p₀ hp₀ i₀ hi₀
      by_cases hf : p₀.1 q = true
      · rw [if_pos hf]
        show bitPivo (xorPonto p₀.1 av.1) = some i₀
        apply bitPivo_xor_preserva p₀.1 av.1 i₀ q hi₀ hb
        have hle := bitPivo_minimal p₀.1 i₀ hi₀ q hf
        have hne : i₀ ≠ q := by
          intro heq
          cases heq
          have h1 : av.1 i₀ = false := livre i₀ ⟨p₀, hp₀, hi₀⟩
          have h2 : av.1 i₀ = true := bitPivo_spec av.1 i₀ hb
          rw [h1] at h2
          simp at h2
        have hle' : (i₀ : ℕ) ≤ (q : ℕ) := hle
        have hne' : (i₀ : ℕ) ≠ (q : ℕ) := fun h => hne (Fin.ext h)
        show (i₀ : Fin n) < q
        omega
      · rw [if_neg hf]
        exact hi₀
    -- F3: o q é fresco
    have hfresco : ∀ p₀ ∈ pivots, ∀ i₀ : Fin n, bitPivo p₀.1 = some i₀ → i₀ ≠ q := by
      intro p₀ hp₀ i₀ hi₀ heq
      cases heq
      have h1 : av.1 i₀ = false := livre i₀ ⟨p₀, hp₀, hi₀⟩
      have h2 : av.1 i₀ = true := bitPivo_spec av.1 i₀ hb
      rw [h1] at h2
      simp at h2
    refine ⟨?_, ?_, ?_⟩
    · -- toda equação tem pivô
      intro p hp
      rw [List.mem_cons, List.mem_map] at hp
      cases hp with
      | inl h =>
        subst h
        exact ⟨q, hb⟩
      | inr h =>
        obtain ⟨p₀, hp₀, hpeq⟩ := h
        subst hpeq
        obtain ⟨i₀, hi₀⟩ := hiso1 p₀ hp₀
        exact ⟨i₀, hpiv p₀ hp₀ i₀ hi₀⟩
    · -- o mesmo bit é a mesma equação
      intro p₁ hp₁ p₂ hp₂ i hb1 hb2
      rw [List.mem_cons, List.mem_map] at hp₁ hp₂
      cases hp₁ with
      | inl h1 =>
        subst h1
        have hiq : i = q := Option.some.inj (hb1.trans hb)
        cases hiq
        cases hp₂ with
        | inl h2 =>
          subst h2
          rfl
        | inr h2 =>
          obtain ⟨p₀₂, hp₀₂, hpeq₂⟩ := h2
          subst hpeq₂
          obtain ⟨i₂, hi₂⟩ := hiso1 p₀₂ hp₀₂
          have hb2' := hpiv p₀₂ hp₀₂ i₂ hi₂
          rw [hb2'] at hb2
          have hii : i₂ = q := Option.some.inj hb2
          exact absurd hii (hfresco p₀₂ hp₀₂ i₂ hi₂)
      | inr h1 =>
        obtain ⟨p₀₁, hp₀₁, hpeq₁⟩ := h1
        subst hpeq₁
        obtain ⟨i₁, hi₁⟩ := hiso1 p₀₁ hp₀₁
        have hb1' := hpiv p₀₁ hp₀₁ i₁ hi₁
        rw [hb1'] at hb1
        have hi1 : i₁ = i := Option.some.inj hb1
        subst hi1
        cases hp₂ with
        | inl h2 =>
          subst h2
          have hiq : i = q := Option.some.inj (hb2.trans hb)
          subst hiq
          exact absurd hi1 (hfresco p₀₁ hp₀₁ i₁ hi₁)
        | inr h2 =>
          obtain ⟨p₀₂, hp₀₂, hpeq₂⟩ := h2
          subst hpeq₂
          obtain ⟨i₂, hi₂⟩ := hiso1 p₀₂ hp₀₂
          have hb2' := hpiv p₀₂ hp₀₂ i₂ hi₂
          rw [hb2'] at hb2
          have hi2 : i₂ = i := Option.some.inj hb2
          subst hi2
          have hpar : p₀₁ = p₀₂ := hiso2 p₀₁ hp₀₁ p₀₂ hp₀₂ i₁ hi₁ hb1' hb2'
          subst hpar
          rfl
    · -- o isolamento
      intro p₁ hp₁ p₂ hp₂ i j hb1 hb2 hij
      rw [List.mem_cons, List.mem_map] at hp₁ hp₂
      -- a forma de cada um: a cabeça ou uma mapeada
      cases hp₁ with
      | inl h1 =>
        subst h1
        -- p₁ é a cabeça: o seu pivô é q; o bit j é de p₂ — e o av é livre nos pivôs da lista
        have hiq : i = q := Option.some.inj (hb1.trans hb)
        cases hp₂ with
        | inl h2 =>
          subst h2
          exact absurd (hij) (by simp [hiq])
        | inr h2 =>
          obtain ⟨p₀₂, hp₀₂, hpeq₂⟩ := h2
          subst hpeq₂
          obtain ⟨j₂, hj₂⟩ := hiso1 p₀₂ hp₀₂
          have hb2' := hpiv p₀₂ hp₀₂ j₂ hj₂
          rw [hb2'] at hb2
          have hjj : j₂ = j := Option.some.inj hb2
          subst hjj
          exact livre j₂ ⟨p₀₂, hp₀₂, hj₂⟩
      | inr h1 =>
        obtain ⟨p₀₁, hp₀₁, hpeq₁⟩ := h1
        subst hpeq₁
        obtain ⟨i₁, hi₁⟩ := hiso1 p₀₁ hp₀₁
        have hb1' := hpiv p₀₁ hp₀₁ i₁ hi₁
        rw [hb1'] at hb1
        have hi1 : i₁ = i := Option.some.inj hb1
        subst hi1
        cases hp₂ with
        | inl h2 =>
          subst h2
          -- p₂ é a cabeça: j = q; o bit q da mapeada p₁ é morto (ou ela não o tinha, ou o xor o matou)
          have hjq : j = q := Option.some.inj (hb2.trans hb)
          subst hjq
          by_cases hf : p₀₁.1 q = true
          · rw [if_pos hf]
            show (xorPonto p₀₁.1 av.1) q = false
            show (p₀₁.1 q != av.1 q) = false
            rw [hf, bitPivo_spec av.1 q hb]
          · rw [if_neg hf]
            cases h : p₀₁.1 q <;> simp_all
        | inr h2 =>
          obtain ⟨p₀₂, hp₀₂, hpeq₂⟩ := h2
          subst hpeq₂
          obtain ⟨j₂, hj₂⟩ := hiso1 p₀₂ hp₀₂
          have hb2' := hpiv p₀₂ hp₀₂ j₂ hj₂
          rw [hb2'] at hb2
          have hjj : j₂ = j := Option.some.inj hb2
          subst hjj
          -- a mapeada p₀₁ no bit j₂ (o pivô de p₀₂): ou disparou (o xor) ou não
          by_cases hf : p₀₁.1 q = true
          · rw [if_pos hf]
            show (xorPonto p₀₁.1 av.1) j₂ = false
            show (p₀₁.1 j₂ != av.1 j₂) = false
            have h1 : p₀₁.1 j₂ = false :=
              hiso3 p₀₁ hp₀₁ p₀₂ hp₀₂ i₁ j₂ hi₁ hj₂ (by
                intro h; exact hij (by rw [← h]; exact hi1 ▸ rfl))
            have h2 : av.1 j₂ = false := livre j₂ ⟨p₀₂, hp₀₂, hj₂⟩
            rw [h1, h2]
          · rw [if_neg hf]
            exact hiso3 p₀₁ hp₀₁ p₀₂ hp₀₂ i₁ j₂ hi₁ hj₂ (by
              intro h; exact hij (by rw [← h]; exact hi1 ▸ rfl))

/-- ★ O escalonado do espectro é isolado. -/
theorem oEscalonado_isolada {n : ℕ} (S : Espectro2 n) : formaIsolada (oEscalonado S) := by
  unfold oEscalonado
  suffices h : ∀ (S' : Espectro2 n) (acc : Espectro2 n), formaIsolada acc →
      formaIsolada (List.foldl (fun ps e => inserirEscalonado e ps) acc S') by
    exact h S [] formaIsolada_nil
  intro S'
  induction S' with
  | nil => intro acc hacc; simpa using hacc
  | cons e S'' ih =>
    intro acc hacc
    rw [List.foldl_cons]
    exact ih (inserirEscalonado e acc) (inserirEscalonado_preserva_isolada acc e hacc)

/-- ★ O escalonado preserva o servir. -/
theorem oEscalonado_preserva {n : ℕ} (S : Espectro2 n) (x : Fin n → Bool)
    (hcons : ∃ y : Fin n → Bool, serveEspectro2 y S = true) :
    serveEspectro2 x (oEscalonado S) = true ↔ serveEspectro2 x S = true := by
  unfold oEscalonado
  suffices h : ∀ (S' : Espectro2 n) (acc : Espectro2 n),
      (∃ y : Fin n → Bool, serveEspectro2 y acc = true ∧ serveEspectro2 y S' = true) →
      (serveEspectro2 x (List.foldl (fun ps e => inserirEscalonado e ps) acc S') = true ↔
        (serveEspectro2 x acc = true ∧ serveEspectro2 x S' = true)) by
    have h1 := h S [] (by obtain ⟨y, hy⟩ := hcons; exact ⟨y, by simp [serveEspectro2], hy⟩)
    have h2 : serveEspectro2 x ([] : Espectro2 n) = true := by simp [serveEspectro2]
    rw [h2, true_and] at h1
    exact h1
  intro S'
  induction S' with
  | nil =>
    intro acc hcon
    rw [List.foldl_nil]
    have h2 : serveEspectro2 x ([] : Espectro2 n) = true := by simp [serveEspectro2]
    rw [h2]
    simp
  | cons e S'' ih =>
    intro acc hcon
    rw [List.foldl_cons]
    obtain ⟨y, hyacc, hycons⟩ := hcon
    rw [serveEspectro2_cons'] at hycons
    have hcon' : ∃ y : Fin n → Bool, serveEspectro2 y acc = true ∧ serveEq y e := ⟨y, hyacc, hycons.1⟩
    have hins := inserirEscalonado_preserva acc e x hcon'
    have hcon'' : ∃ y : Fin n → Bool, serveEspectro2 y (inserirEscalonado e acc) = true ∧
        serveEspectro2 y S'' = true :=
      ⟨y, (inserirEscalonado_preserva acc e y hcon').mpr ⟨hyacc, hycons.1⟩, hycons.2⟩
    rw [ih (inserirEscalonado e acc) hcon'']
    rw [hins]
    constructor
    · intro hh
      obtain ⟨⟨h1, h2⟩, h3⟩ := hh
      exact ⟨h1, (serveEspectro2_cons' x e S'').mpr ⟨h2, h3⟩⟩
    · intro hh
      obtain ⟨h1, h2⟩ := hh
      rw [serveEspectro2_cons'] at h2
      exact ⟨⟨h1, h2.1⟩, h2.2⟩

/-- ★★ **A CORREÇÃO DO SOLVER** (o G1 construtivo): com o espectro consistente, o ponto construído do
escalonado serve o espectro original — a ressurreição construtiva é fiel. -/
theorem o_solver_serve {n : ℕ} (S : Espectro2 n)
    (hcons : ∃ y : Fin n → Bool, serveEspectro2 y S = true) :
    serveEspectro2 (ressurreicaoConstrutiva S) S = true := by
  unfold ressurreicaoConstrutiva
  have hiso := oEscalonado_isolada S
  have hserve := pontoConstruido_serve (oEscalonado S) hiso
  have h1 : serveEspectro2 (pontoConstruido (oEscalonado S)) (oEscalonado S) = true := by
    unfold serveEspectro2
    rw [List.all_eq_true]
    intro e he
    exact (beq_iff_eq).mpr (hserve e he)
  exact (oEscalonado_preserva S _ hcons).mp h1

"""

s = s.replace(ancora, novo + ancora)

# atualizar o cabeçalho
a = """2. `reduzirNova_preserva_bit` e `reduzirNova_livre` — a redução não acende os bits de pivô alheios e deixa
   a máscara nova livre dos pivôs da lista.

(A preservação do invariante pela inserção, o escalonado isolado, a preservação do servir pela eliminação
inteira e a correção final ficam para a parte 5 — nomeadas, não admitidas.)"""
b = """2. `reduzirNova_preserva_bit` e `reduzirNova_livre` — a redução não acende os bits de pivô alheios e deixa
   a máscara nova livre dos pivôs da lista.
3. ★ `inserirEscalonado_preserva_isolada` e `oEscalonado_isolada` — o invariante preservado.
4. ★ `oEscalonado_preserva` — a eliminação preserva o servir.
5. ★★ `o_solver_serve` — **a correção do solver** (o G1 construtivo): com o espectro consistente, o ponto
   construído serve o espectro original."""
assert s.count(a) == 1, "cabecalho"
s = s.replace(a, b)

# os prints
a2 = """#print axioms TGLExt.OSolverGF2_Parte4.bitPivo_xor_preserva
#print axioms TGLExt.OSolverGF2_Parte4.reduzirNova_livre"""
b2 = """#print axioms TGLExt.OSolverGF2_Parte4.bitPivo_xor_preserva
#print axioms TGLExt.OSolverGF2_Parte4.reduzirNova_livre
#print axioms TGLExt.OSolverGF2_Parte4.oEscalonado_isolada
#print axioms TGLExt.OSolverGF2_Parte4.oEscalonado_preserva
#print axioms TGLExt.OSolverGF2_Parte4.o_solver_serve"""
assert s.count(a2) == 1, "prints"
s = s.replace(a2, b2)

io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('OK')

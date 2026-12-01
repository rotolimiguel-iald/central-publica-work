import io

p = "anexar_montagem.py"
s = io.open(p, encoding='utf-8').read()

# o bloco da cláusula 2 inteiro, sem buracos
a = s[s.find("    · -- o mesmo bit é a mesma equação"):s.find("    · -- o isolamento")]

b = """    · -- o mesmo bit é a mesma equação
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
"""

assert s.count(a) == 1, "clausula2"
s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('OK')

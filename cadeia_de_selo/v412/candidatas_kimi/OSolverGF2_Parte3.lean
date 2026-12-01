import OSolverGF2_Parte2

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O solver GF(2) (o transporte T, parte 3): a forma isolada e o ponto servido

[do Kimi, 23/11/2026, R0 — o ponto construído serve a forma isolada]

## De onde vem

A parte 2 provou a preservação do servir pela redução. A parte 3 prova o teorema da leitura direta: na
forma ISOLADA (toda equação com pivô; o mesmo bit de pivô é a mesma equação; o bit de pivô de uma não entra
na máscara de outra), o ponto construído — o bit de cada pivô é o valor da sua equação, os demais falso —
serve cada equação.

## O que fica provado nesta pedra

1. `formaIsolada` — o invariante da forma escalonada; `formaIsolada_nil` — a base.
2. `pontoConstruido_no_bit_de_nao_pivo`, `find?_de_unico`, `pontoConstruido_no_bit_de_pivo` — a leitura do
   ponto bit a bit.
3. ★★ `pontoConstruido_serve` — **o ponto construído serve cada equação da forma isolada**.

## O que NÃO se afirma

* A preservação do invariante pela inserção e a montagem final são a parte 4 — nomeadas, não admitidas.
* Nada sobre a natureza. O gate do Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.OSolverGF2_Parte3

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2

variable {n : ℕ}

/-- [DEF] A forma isolada: toda equação tem pivô; o mesmo bit de pivô é a mesma equação; e o bit de pivô
de uma não entra na máscara de outra. -/
def formaIsolada {n : ℕ} (pivots : Espectro2 n) : Prop :=
  (∀ p ∈ pivots, ∃ i : Fin n, bitPivo p.1 = some i)
    ∧ (∀ p₁ ∈ pivots, ∀ p₂ ∈ pivots, ∀ i : Fin n, bitPivo p₁.1 = some i → bitPivo p₂.1 = some i → p₁ = p₂)
    ∧ (∀ p₁ ∈ pivots, ∀ p₂ ∈ pivots, ∀ i j : Fin n,
        bitPivo p₁.1 = some i → bitPivo p₂.1 = some j → i ≠ j → p₁.1 j = false)

/-- A base vazia é isolada. (Auxiliar do invariante.) -/
theorem formaIsolada_nil : formaIsolada ([] : Espectro2 n) := by
  refine ⟨?_, ?_, ?_⟩
  · intro p hp
    exact absurd hp (List.not_mem_nil)
  · intro p₁ hp₁
    exact absurd hp₁ (List.not_mem_nil)
  · intro p₁ hp₁
    exact absurd hp₁ (List.not_mem_nil)

/-- O ponto construído num bit que não é pivô de ninguém é falso. (Auxiliar da leitura.) -/
theorem pontoConstruido_no_bit_de_nao_pivo {n : ℕ} (pivots : Espectro2 n) (j : Fin n)
    (h : ∀ p ∈ pivots, bitPivo p.1 ≠ some j) :
    pontoConstruido pivots j = false := by
  unfold pontoConstruido
  have hnone : pivots.find? (fun p => decide (bitPivo p.1 = some j)) = none := by
    rw [List.find?_eq_none]
    intro p hp
    simp [h p hp]
  rw [hnone]

/-- O find? do único: acha o único que satisfaz. (Auxiliar da leitura.) -/
theorem find?_de_unico {α : Type} (l : List α) (p : α → Bool) (e : α)
    (he : e ∈ l) (hp : p e = true) (huni : ∀ a ∈ l, p a = true → a = e) :
    l.find? p = some e := by
  induction l with
  | nil => exact absurd he (List.not_mem_nil)
  | cons a as ih =>
    rw [List.find?_cons]
    by_cases ha : p a = true
    · rw [ha]
      exact congrArg some (huni a (List.mem_cons_self) ha)
    · have haf : p a = false := by simp [ha]
      rw [haf]
      apply ih
      · cases List.mem_cons.mp he with
        | inl h1 =>
          subst h1
          exact absurd hp ha
        | inr h2 => exact h2
      · intro b hb
        exact huni b (List.mem_cons_of_mem _ hb)

/-- O ponto construído no bit de pivô de uma equação é o valor dela. (Auxiliar da leitura.) -/
theorem pontoConstruido_no_bit_de_pivo {n : ℕ} (pivots : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (j : Fin n) (he : e ∈ pivots) (hb : bitPivo e.1 = some j)
    (hdist : ∀ p ∈ pivots, bitPivo p.1 = some j → p = e) :
    pontoConstruido pivots j = decide (e.2 = 1) := by
  unfold pontoConstruido
  have hfind : pivots.find? (fun p => decide (bitPivo p.1 = some j)) = some e := by
    apply find?_de_unico pivots _ e he (by simp [hb])
    intro p hp hpiv
    exact hdist p hp (of_decide_eq_true hpiv)
  rw [hfind]

/-- ★★ **O PONTO CONSTRUÍDO SERVE A FORMA ISOLADA**: na forma escalonada, o ponto lido direto serve cada
equação — a paridade dele na máscara é o valor da equação. -/
theorem pontoConstruido_serve {n : ℕ} (pivots : Espectro2 n) (hiso : formaIsolada pivots) :
    ∀ e ∈ pivots, serveEq (pontoConstruido pivots) e := by
  intro e he
  obtain ⟨i, hb⟩ := hiso.1 e he
  show paridade2 (pontoConstruido pivots) e.1 = e.2
  unfold paridade2
  have houtros : ∀ j ∈ Finset.univ, j ≠ i →
      (if e.1 j && pontoConstruido pivots j then (1 : ZMod 2) else 0) = 0 := by
    intro j _ hji
    by_cases hbit : e.1 j = true
    · have hnao : ∀ p ∈ pivots, bitPivo p.1 ≠ some j := by
        intro p hp hpiv
        have hzero : e.1 j = false := hiso.2.2 e he p hp i j hb hpiv (Ne.symm hji)
        rw [hzero] at hbit
        simp at hbit
      rw [pontoConstruido_no_bit_de_nao_pivo pivots j hnao]
      simp
    · simp [hbit]
  rw [Finset.sum_eq_single i houtros (fun h => absurd (Finset.mem_univ i) h)]
  have hxi : pontoConstruido pivots i = decide (e.2 = 1) :=
    pontoConstruido_no_bit_de_pivo pivots e i he hb (fun p hp hpiv => hiso.2.1 p hp e he i hpiv hb)
  have hbit : e.1 i = true := bitPivo_spec e.1 i hb
  rw [hbit, hxi]
  simp only [Bool.true_and]
  cases zmod2_exaustivo e.2 with
  | inl h0 => rw [h0]; simp
  | inr h1 => rw [h1]; simp

end TGLExt.OSolverGF2_Parte3

#print axioms TGLExt.OSolverGF2_Parte3.pontoConstruido_serve

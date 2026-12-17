import TGLExt.OPocoEAFronteira
import TGLExt.ALigacaoComORelogio

/-!
# O Nome como superoperador (candidato v418, fora do selo)

[INPUT] «então o nome é o único superoperador… e a cota do tempo seria o próprio 1 e 0?»

O objeto é a leitura linear relida igual (`E ∘ E = E`): a esperança condicional, a projeção sobre os pontos fixos.

1. `o_espectro_e_um_e_zero`: todo valor próprio de `E` é `0` ou `1`.
2. ★ `idempotente_sse_um_e_zero`: `E ∘ E = E` se e somente se todo vetor é soma de um fixo (`E a = a`) e de um
   apagado (`E b = 0`).
3. `uma_aplicacao_basta`: o poço com `q = 0` aplicado qualquer número positivo de vezes é `E`.
4. ★ `o_que_nao_esquece_e_a_identidade`: o idempotente que não confunde dois vetores é a identidade: o caso que
   toma a si por referente não separa nada.
5. `a_esperanca_e_unica`: o idempotente é determinado pelos seus fixos e pelos seus apagados.
6. ★ PAREDE `o_custo_nao_sai_do_espectro`: duas máquinas com a mesma leitura (o mesmo idempotente) param uma em
   um passo e a outra só depois de `k`. O `1` e o `0` dizem que a leitura termina em uma aplicação; não dizem
   quanto custa realizá-la na fita.

O que NÃO está aqui: a unicidade de Takesaki (esperança condicional que preserva o estado, invariante pelo grupo
modular) não está tipada. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.ONomeComoSuperoperador

open TGLExt.OPocoEAFronteira TGLExt.ALigacaoComORelogio

section

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Todo valor próprio da leitura relida igual é `0` ou `1`. -/
theorem o_espectro_e_um_e_zero (E : V →ₗ[K] V) (hE : ∀ x, E (E x) = E x) (μ : K) (x : V)
    (hx : x ≠ 0) (h : E x = μ • x) : μ = 0 ∨ μ = 1 := by
  have e := hE x
  rw [h, map_smul, h, smul_smul] at e
  have e2 : (μ * μ - μ) • x = 0 := by
    rw [sub_smul]
    exact sub_eq_zero.mpr e
  rcases smul_eq_zero.mp e2 with h0 | h0
  · have t : μ * (μ - 1) = 0 := by
      rw [mul_sub, mul_one]
      exact h0
    rcases mul_eq_zero.mp t with a | a
    · exact Or.inl a
    · exact Or.inr (sub_eq_zero.mp a)
  · exact absurd h0 hx

/-- ★ Relida igual se e somente se tudo é soma de um fixo e de um apagado. -/
theorem idempotente_sse_um_e_zero (E : V →ₗ[K] V) :
    (∀ x, E (E x) = E x) ↔ ∀ x, ∃ a b, x = a + b ∧ E a = a ∧ E b = 0 := by
  constructor
  · intro h x
    exact ⟨E x, x - E x, by abel, h x, by rw [map_sub, h, sub_self]⟩
  · intro h x
    obtain ⟨a, b, hx, ha, hb⟩ := h x
    have e : E x = a := by rw [hx, map_add, ha, hb, add_zero]
    rw [e, ha]

/-- Uma aplicação basta. -/
theorem uma_aplicacao_basta (E : V →ₗ[K] V) (hE : ∀ x, E (E x) = E x) (k : ℕ) (x : V) :
    (poco E 0)^[k + 1] x = E x := by
  rw [k_pocos E hE, zero_pow (Nat.succ_ne_zero k), o_poco_zero_e_a_leitura]

/-- ★ O idempotente que não confunde é a identidade. -/
theorem o_que_nao_esquece_e_a_identidade (E : V →ₗ[K] V) (hE : ∀ x, E (E x) = E x)
    (inj : ∀ x y, E x = E y → x = y) (x : V) : E x = x :=
  inj _ _ (hE x)

/-- O idempotente é determinado pelos fixos e pelos apagados. -/
theorem a_esperanca_e_unica (E F : V →ₗ[K] V) (hE : ∀ x, E (E x) = E x)
    (fixos : ∀ x, E x = x → F x = x) (nucleo : ∀ x, E x = 0 → F x = 0) (x : V) :
    F x = E x := by
  have a := fixos (E x) (hE x)
  have b := nucleo (x - E x) (by rw [map_sub, hE, sub_self])
  rw [map_sub, a, sub_eq_zero] at b
  exact b

end

/-- ★ **PAREDE.** A mesma leitura, dois relógios. -/
theorem o_custo_nao_sai_do_espectro :
    (∀ x : ℕ, atoUnico.e x = contagem.e x) ∧
    (∀ x : ℕ, atoUnico.p (atoUnico.p^[1] x) = atoUnico.p^[1] x) ∧
    (∀ k n : ℕ, contagem.p (contagem.p^[n] k) = contagem.p^[n] k → k ≤ n) :=
  o_leitor_esquece_o_relogio

end TGLExt.ONomeComoSuperoperador

#print axioms TGLExt.ONomeComoSuperoperador.o_espectro_e_um_e_zero
#print axioms TGLExt.ONomeComoSuperoperador.idempotente_sse_um_e_zero
#print axioms TGLExt.ONomeComoSuperoperador.uma_aplicacao_basta
#print axioms TGLExt.ONomeComoSuperoperador.o_que_nao_esquece_e_a_identidade
#print axioms TGLExt.ONomeComoSuperoperador.a_esperanca_e_unica
#print axioms TGLExt.ONomeComoSuperoperador.o_custo_nao_sai_do_espectro

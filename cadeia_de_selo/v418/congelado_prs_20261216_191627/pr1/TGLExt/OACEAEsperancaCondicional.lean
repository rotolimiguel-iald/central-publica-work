import Mathlib
import TGLExt.OCustoDeUmaAplicacao

/-!
# O A_C e a esperança condicional (candidato v418)

Fala do operador (16/12/2026): «então o funcional mínimo de energia é o operador da esperança condicional».

`H` é o operador do custo (`A_C = −H`, kernel selado `MinimoFuncionalDeEnergia`); `E` é a esperança condicional,
o projetor nos Nomes (`OProjetorNosNomes.projetor`). Os dois são diagonais na mesma base; os enunciados abaixo
são sobre as suas diagonais, `custo(x)` e `[custo(x) = 0]`.

**Derivado.**

1. `o_a_c_anula_a_esperanca`: `H·E = 0`: a energia é zero em tudo o que a esperança guarda.
2. ★ `o_passo_tende_a_esperanca`: em cada palavra, `0 ≤ r^(k·custo) − E ≤ rᵏ`: a esperança é o limite do passo
   que o `A_C` gera.
3. ★ `a_identificacao_exata`: `H = 1 − E` (isto é, `A_C = E − 1`) se e só se nenhuma palavra viola mais de uma
   cláusula. `o_a_c_fica_abaixo`: em geral `1 − E ≤ H`.
4. ★ `onde_o_a_c_e_a_esperanca_a_energia_local_decide`: onde a identificação é exata, `posto + derivada no
   zero = 2ⁿ`, e há Nome se e só se a soma por cláusula é menor que `2ⁿ`: a leitura local decide.
   `num_grupo_so_a_derivada_no_zero_decide`: condição lida do traço (cláusulas duas a duas com uma letra em
   faces opostas).
5. ★ `a_esperanca_e_polinomio_do_custo`: em geral, `E = ∏_{j=1..J} (1 − H/j)` sempre que nenhuma palavra viola
   mais de `J` cláusulas: a esperança é um polinômio de grau `J` no `A_C`.

**Onde para.** ★ PAREDE `fora_da_identificacao_a_energia_local_erra`: numa fórmula em que uma palavra viola
duas cláusulas, a soma por cláusula chega a `2ⁿ` e há Nome. O grau do polinômio do item 5 é o maior número de
cláusulas violadas por uma palavra, e o traço da potência `j` de `H` tem `mʲ` parcelas.

`AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OACEAEsperancaCondicional

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.ADerivadaNoZeroELocal TGLExt.AsOrdensDoCorte TGLExt.OProjetorNosNomes

variable {n : ℕ}

/-- O operador do custo, na base das palavras (`A_C = −H`). -/
noncomputable def H (φ : CNF n) : Matrix (Assignment n) (Assignment n) ℝ :=
  Matrix.diagonal fun x => (custoCNF φ x : ℝ)

/-- `H·E = 0`. -/
theorem o_a_c_anula_a_esperanca (φ : CNF n) : H φ * projetor φ = 0 := by
  unfold H projetor
  rw [Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_zero]
  congr 1
  funext x
  split <;> simp [*]

/-- ★ **O PASSO TENDE À ESPERANÇA**, palavra a palavra. -/
theorem o_passo_tende_a_esperanca (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) (k c : ℕ) :
    0 ≤ r ^ (k * c) - (if c = 0 then (1 : ℝ) else 0) ∧
    r ^ (k * c) - (if c = 0 then (1 : ℝ) else 0) ≤ r ^ k := by
  by_cases h : c = 0
  · have : (0 : ℝ) ≤ r ^ k := pow_nonneg h0 k
    simp [h, this]
  · have a : (0 : ℝ) ≤ r ^ (k * c) := pow_nonneg h0 _
    have b : r ^ (k * c) ≤ r ^ k :=
      pow_le_pow_of_le_one h0 h1 (Nat.le_mul_of_pos_right k (Nat.pos_of_ne_zero h))
    simp [h, a, b]

/-- Em geral, `1 − E ≤ H`. -/
theorem o_a_c_fica_abaixo (c : ℕ) : 1 - (if c = 0 then (1 : ℝ) else 0) ≤ (c : ℝ) := by
  by_cases h : c = 0
  · simp [h]
  · have : (1 : ℝ) ≤ (c : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero h
    simp [h, this]

/-- ★ **A IDENTIFICAÇÃO EXATA.** `H = 1 − E` se e só se nenhuma palavra viola mais de uma cláusula. -/
theorem a_identificacao_exata (φ : CNF n) :
    (∀ x : Assignment n,
      (custoCNF φ x : ℝ) = 1 - (if custoCNF φ x = 0 then (1 : ℝ) else 0)) ↔
    ∀ x : Assignment n, custoCNF φ x ≤ 1 := by
  constructor
  · intro h x
    have a := h x
    by_cases h0 : custoCNF φ x = 0
    · omega
    · rw [if_neg h0] at a
      have b : (custoCNF φ x : ℝ) = 1 := by linarith
      have c : custoCNF φ x = 1 := by exact_mod_cast b
      omega
  · intro h x
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp (h x) with h0 | h0 <;> simp [h0]

/-- ★ **ONDE O A_C É A ESPERANÇA, A ENERGIA LOCAL DECIDE.** -/
theorem onde_o_a_c_e_a_esperanca_a_energia_local_decide (φ : CNF n)
    (h : ∀ x : Assignment n, custoCNF φ x ≤ 1) :
    nomes φ + total φ = 2 ^ n ∧ (SAT φ ↔ total φ < 2 ^ n) := by
  have e : (∑ x : Assignment n, ((if custoCNF φ x = 0 then 1 else 0) + custoCNF φ x)) =
      ∑ _x : Assignment n, 1 :=
    Finset.sum_congr rfl (fun x _ => by
      have := h x
      split <;> omega)
  rw [Finset.sum_add_distrib, occupancy] at e
  have e2 : (∑ _x : Assignment n, 1) = 2 ^ n := by simp [Assignment]
  have hn : nomes φ + total φ = 2 ^ n := by
    unfold nomes
    rw [e]
    exact e2
  refine ⟨hn, ?_⟩
  rw [ha_nome_sse_nomes]
  omega

/-- Condição lida do traço: cláusulas duas a duas com uma letra em faces opostas. -/
theorem num_grupo_so_a_derivada_no_zero_decide (φ : CNF n) (hg : φ.Pairwise conflitam) :
    SAT φ ↔ total φ < 2 ^ n :=
  (onde_o_a_c_e_a_esperanca_a_energia_local_decide φ (fun x => o_grupo_custa_um x φ hg)).2

/-- ★ **A ESPERANÇA É UM POLINÔMIO DO CUSTO**, de grau o maior número de cláusulas violadas. -/
theorem a_esperanca_e_polinomio_do_custo (J c : ℕ) (h : c ≤ J) :
    (∏ j ∈ range J, (1 - (c : ℝ) / ((j : ℝ) + 1))) = if c = 0 then 1 else 0 := by
  by_cases h0 : c = 0
  · rw [if_pos h0, h0]
    simp
  · rw [if_neg h0]
    apply Finset.prod_eq_zero (i := c - 1) (Finset.mem_range.mpr (by omega))
    have e : ((c - 1 : ℕ) : ℝ) + 1 = (c : ℝ) := by
      have := Nat.sub_add_cancel (Nat.pos_of_ne_zero h0)
      exact_mod_cast this
    have ne : (c : ℝ) ≠ 0 := by exact_mod_cast h0
    rw [e, div_self ne, sub_self]

/-- ★ **PAREDE.** Fora da identificação a energia local erra: a soma por cláusula chega a `2ⁿ` e há Nome. -/
theorem fora_da_identificacao_a_energia_local_erra :
    SAT ORelogioDoPareamento.comPar ∧ ¬ total ORelogioDoPareamento.comPar < 2 ^ 2 :=
  ⟨ORelogioDoPareamento.com_par_tem_nome, by decide +kernel⟩

end TGLExt.OACEAEsperancaCondicional

#print axioms TGLExt.OACEAEsperancaCondicional.o_a_c_anula_a_esperanca
#print axioms TGLExt.OACEAEsperancaCondicional.o_passo_tende_a_esperanca
#print axioms TGLExt.OACEAEsperancaCondicional.a_identificacao_exata
#print axioms TGLExt.OACEAEsperancaCondicional.onde_o_a_c_e_a_esperanca_a_energia_local_decide
#print axioms TGLExt.OACEAEsperancaCondicional.num_grupo_so_a_derivada_no_zero_decide
#print axioms TGLExt.OACEAEsperancaCondicional.a_esperanca_e_polinomio_do_custo
#print axioms TGLExt.OACEAEsperancaCondicional.fora_da_identificacao_a_energia_local_erra

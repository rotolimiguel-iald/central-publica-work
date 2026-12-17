import Mathlib
import TGLExt.AsOrdensDoCorte

/-!
# O projetor nos Nomes e o caso de posto um (candidato v418)

Fala do operador (16/12/2026): «é o projetor de rank 1»; «esse é o meu um absoluto e já distinguimos se ele é
um ou zero podendo ser o espectro dos dois».

A decisão, na fita, é: o posto do projetor nos Nomes da fórmula é zero ou não.

1. `projetor φ`: a matriz diagonal que guarda as palavras de custo zero. ★ `o_projetor_e_idempotente`,
   `o_traco_do_projetor`, `o_posto_do_projetor` (posto = número de Nomes), `ha_nome_sse_o_posto_nao_e_zero`.
2. ★ `o_passo_converge_ao_projetor`: o feixe de `k` passos fica entre o posto e o posto mais `2ⁿ·rᵏ`.
3. `o_posto_mais_a_derivada_cobrem_o_cubo`: `2ⁿ ≤ posto + derivada no zero`.
4. **Redução determinística ao posto ≤ 1.** `o_posto_se_reparte_pela_letra` (o posto é a soma dos postos das
   duas faces da letra); `palavra w` (a fórmula que escreve `w`); ★ `a_palavra_inteira_tem_posto_um_ou_zero`
   (escrita a palavra inteira, o posto é exatamente `1` ou `0`, e é `1` se e só se `w` é Nome);
   ★ `o_posto_e_a_soma_das_folhas` (o caso geral é a soma de `2ⁿ` casos de posto ≤ 1).
5. **O caso de posto ≤ 1.** `no_posto_um_a_regra_impar_pede_a_ordem_exata`; ★ PAREDE
   `no_posto_um_o_corte_espera_o_custo_maximo`: com posto ≤ 1 a regra pelas ordens não corta antes do maior
   número de cláusulas violadas por uma palavra; ★ `na_palavra_escrita_o_corte_so_vem_em_m`: na fórmula que
   escreve o seu Nome (posto um, `m = n` cláusulas) o corte pelas ordens só vem na ordem `m`.

O que NÃO está aqui: redução do caso geral ao de posto ≤ 1 sem percorrer as folhas. A que existe na literatura
é por sorteio (isolamento, [KNOWN] fora do kernel); determinística e polinomial não é conhecida.
`AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OProjetorNosNomes

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.ADerivadaNoZeroELocal TGLExt.AsOrdensDoCorte

variable {n : ℕ}

/-- O projetor nos Nomes. -/
noncomputable def projetor (φ : CNF n) : Matrix (Assignment n) (Assignment n) ℝ :=
  Matrix.diagonal fun x => if custoCNF φ x = 0 then 1 else 0

/-- ★ O projetor é idempotente. -/
theorem o_projetor_e_idempotente (φ : CNF n) : projetor φ * projetor φ = projetor φ := by
  unfold projetor
  rw [Matrix.diagonal_mul_diagonal]
  congr 1
  funext x
  split <;> simp

theorem o_traco_do_projetor (φ : CNF n) : (projetor φ).trace = (nomes φ : ℝ) := by
  unfold projetor nomes
  rw [Matrix.trace_diagonal, Nat.cast_sum]
  refine Finset.sum_congr rfl (fun x _ => ?_)
  split <;> simp [*]

/-- ★ O posto do projetor é o número de Nomes. -/
theorem o_posto_do_projetor (φ : CNF n) : (projetor φ).rank = nomes φ := by
  unfold projetor nomes
  rw [Matrix.rank_diagonal, Fintype.card_subtype, ← Finset.card_filter]
  congr 1
  ext x
  simp

/-- A decisão: há Nome se e só se o posto do projetor não é zero. -/
theorem ha_nome_sse_o_posto_nao_e_zero (φ : CNF n) : SAT φ ↔ 0 < (projetor φ).rank := by
  rw [o_posto_do_projetor]
  exact ha_nome_sse_nomes φ

/-- ★ **O PASSO CONVERGE AO PROJETOR.** -/
theorem o_passo_converge_ao_projetor (φ : CNF n) (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ) :
    (nomes φ : ℝ) ≤ AMargemEOAcoplamento.feixe φ r k ∧
    AMargemEOAcoplamento.feixe φ r k ≤ (nomes φ : ℝ) + (2 : ℝ) ^ n * r ^ k := by
  have p : ∀ x : Assignment n,
      ((if custoCNF φ x = 0 then 1 else 0 : ℕ) : ℝ) ≤ r ^ (k * custoCNF φ x) ∧
      r ^ (k * custoCNF φ x) ≤ ((if custoCNF φ x = 0 then 1 else 0 : ℕ) : ℝ) + r ^ k := by
    intro x
    by_cases h : custoCNF φ x = 0
    · have : (0 : ℝ) ≤ r ^ k := pow_nonneg h0 k
      simp [h, this]
    · have a : (0 : ℝ) ≤ r ^ (k * custoCNF φ x) := pow_nonneg h0 _
      have b : r ^ (k * custoCNF φ x) ≤ r ^ k :=
        pow_le_pow_of_le_one h0 h1 (Nat.le_mul_of_pos_right k (Nat.pos_of_ne_zero h))
      simp [h, a, b]
  have s : (∑ _x : Assignment n, r ^ k) = (2 : ℝ) ^ n * r ^ k := by
    simp [Assignment]
  unfold AMargemEOAcoplamento.feixe nomes
  rw [Nat.cast_sum]
  refine ⟨Finset.sum_le_sum (fun x _ => (p x).1), ?_⟩
  rw [← s, ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum (fun x _ => (p x).2)

/-- O posto e a derivada no zero cobrem o cubo. -/
theorem o_posto_mais_a_derivada_cobrem_o_cubo (φ : CNF n) : 2 ^ n ≤ nomes φ + total φ := by
  have h : (∑ _x : Assignment n, 1) ≤
      ∑ x : Assignment n, ((if custoCNF φ x = 0 then 1 else 0) + custoCNF φ x) :=
    Finset.sum_le_sum (fun x _ => by split <;> omega)
  have e : (∑ _x : Assignment n, 1) = 2 ^ n := by simp [Assignment]
  rw [e, Finset.sum_add_distrib, occupancy] at h
  exact h

/-- O posto é a soma dos postos das duas faces da letra. -/
theorem o_posto_se_reparte_pela_letra (φ : CNF n) (i : Fin n) :
    nomes ([⟨i, true⟩] :: φ) + nomes ([⟨i, false⟩] :: φ) = nomes φ := by
  unfold nomes
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun x _ => ?_)
  rw [custoCNF_cons, custoCNF_cons]
  cases h : x i <;> simp [satisfeita, Literal.vale, h]

/-- A fórmula que escreve a palavra `w`: uma cláusula de uma letra por posto. -/
def palavra (w : Assignment n) : CNF n := (List.finRange n).map fun i => [⟨i, w i⟩]

theorem o_custo_da_palavra (w x : Assignment n) : custoCNF (palavra w) x = 0 ↔ x = w := by
  unfold custoCNF palavra
  rw [List.countP_eq_zero]
  constructor
  · intro h
    funext i
    have a := h [⟨i, w i⟩] (List.mem_map.mpr ⟨i, List.mem_finRange i, rfl⟩)
    simpa [satisfeita, Literal.vale] using a
  · rintro rfl C hC
    obtain ⟨i, _, rfl⟩ := List.mem_map.mp hC
    simp [satisfeita, Literal.vale]

theorem o_custo_soma (a b : CNF n) (x : Assignment n) :
    custoCNF (a ++ b) x = custoCNF a x + custoCNF b x := by
  unfold custoCNF
  rw [List.countP_append]

/-- ★ **ESCRITA A PALAVRA INTEIRA, O POSTO É UM OU ZERO.** -/
theorem a_palavra_inteira_tem_posto_um_ou_zero (φ : CNF n) (w : Assignment n) :
    nomes (palavra w ++ φ) = if custoCNF φ w = 0 then 1 else 0 := by
  have key : ∀ x : Assignment n, (if custoCNF (palavra w ++ φ) x = 0 then 1 else 0 : ℕ) =
      if x = w then (if custoCNF φ w = 0 then 1 else 0) else 0 := by
    intro x
    by_cases hx : x = w
    · subst hx
      have a := (o_custo_da_palavra x x).mpr rfl
      simp [o_custo_soma, a]
    · have a : custoCNF (palavra w) x ≠ 0 := fun h => hx ((o_custo_da_palavra w x).mp h)
      simp [o_custo_soma, hx, a]
  unfold nomes
  simp only [key]
  simp

/-- ★ **O CASO GERAL É A SOMA DAS FOLHAS DE POSTO ≤ 1.** -/
theorem o_posto_e_a_soma_das_folhas (φ : CNF n) :
    nomes φ = ∑ w : Assignment n, nomes (palavra w ++ φ) := by
  simp only [a_palavra_inteira_tem_posto_um_ou_zero]
  rfl

/-- Com posto ≤ 1, a regra só corta em ordem ímpar quando a ordem é exata. -/
theorem no_posto_um_a_regra_impar_pede_a_ordem_exata (φ : CNF n) (h1 : nomes φ ≤ 1) (J : ℕ)
    (ho : Odd J) (hp : 0 < parcial φ J) : ∀ x : Assignment n, custoCNF φ x ≤ J := by
  have := (a_regra_impar φ J ho).mp hp
  exact (o_resto_e_zero_sse φ J).mp (by omega)

open Classical in
/-- ★ **PAREDE.** Com posto ≤ 1 (Nome único ou nenhum) a regra pelas ordens não corta antes do maior número
de cláusulas violadas por uma palavra. -/
theorem no_posto_um_o_corte_espera_o_custo_maximo (φ : CNF n) (h1 : nomes φ ≤ 1)
    (x : Assignment n) : custoCNF φ x ≤ corteDasOrdens φ := by
  have hp : para φ (corteDasOrdens φ) := Nat.find_spec (para_em_m φ)
  rcases (a_regra_para_sse φ _).mp hp with ⟨_, h⟩ | ⟨_, _, h⟩ | h
  · exact (o_resto_e_zero_sse φ _).mp (by omega) x
  · exact (o_resto_e_zero_sse φ _).mp h x
  · rw [h]
    exact o_custo_cabe φ x

theorem o_tamanho_da_palavra (w : Assignment n) : (palavra w).length = n := by
  unfold palavra
  rw [List.length_map, List.length_finRange]

theorem o_avesso_viola_tudo (w : Assignment n) :
    custoCNF (palavra w) (fun j => !w j) = n := by
  have a : custoCNF (palavra w) (fun j => !w j) = (palavra w).length := by
    unfold custoCNF
    rw [List.countP_eq_length]
    intro C hC
    unfold palavra at hC
    obtain ⟨i, _, rfl⟩ := List.mem_map.mp hC
    simp only [satisfeita, List.any_cons, List.any_nil, Literal.vale, Bool.or_false]
    cases w i <;> rfl
  rw [a, o_tamanho_da_palavra]

theorem a_palavra_escrita_tem_posto_um (w : Assignment n) : nomes (palavra w) = 1 := by
  have a := a_palavra_inteira_tem_posto_um_ou_zero ([] : CNF n) w
  rw [List.append_nil] at a
  rw [a]
  simp [custoCNF]

open Classical in
/-- ★ **PAREDE: NA FÓRMULA QUE ESCREVE O SEU NOME O CORTE PELAS ORDENS SÓ VEM EM `m`.** -/
theorem na_palavra_escrita_o_corte_so_vem_em_m (w : Assignment n) :
    (palavra w).length = n ∧ nomes (palavra w) = 1 ∧ corteDasOrdens (palavra w) = n := by
  refine ⟨o_tamanho_da_palavra w, a_palavra_escrita_tem_posto_um w, ?_⟩
  have a := no_posto_um_o_corte_espera_o_custo_maximo (palavra w)
    (by rw [a_palavra_escrita_tem_posto_um]) (fun j => !w j)
  rw [o_avesso_viola_tudo] at a
  have b := o_corte_das_ordens_cabe_em_m (palavra w)
  rw [o_tamanho_da_palavra] at b
  omega

end TGLExt.OProjetorNosNomes

#print axioms TGLExt.OProjetorNosNomes.o_projetor_e_idempotente
#print axioms TGLExt.OProjetorNosNomes.o_posto_do_projetor
#print axioms TGLExt.OProjetorNosNomes.ha_nome_sse_o_posto_nao_e_zero
#print axioms TGLExt.OProjetorNosNomes.o_passo_converge_ao_projetor
#print axioms TGLExt.OProjetorNosNomes.o_posto_mais_a_derivada_cobrem_o_cubo
#print axioms TGLExt.OProjetorNosNomes.o_posto_se_reparte_pela_letra
#print axioms TGLExt.OProjetorNosNomes.a_palavra_inteira_tem_posto_um_ou_zero
#print axioms TGLExt.OProjetorNosNomes.o_posto_e_a_soma_das_folhas
#print axioms TGLExt.OProjetorNosNomes.no_posto_um_o_corte_espera_o_custo_maximo
#print axioms TGLExt.OProjetorNosNomes.na_palavra_escrita_o_corte_so_vem_em_m

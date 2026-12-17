import TGLExt.ADerivadaNoZeroELocal

/-!
# As ordens do corte: entre a primeira e as `m` (candidato v418)

Continuação de `ADerivadaNoZeroELocal`. O que fica entre «a primeira ordem não basta» e «`m` ordens bastam».

**A medida exata.**

1. ★ `o_resto_e_zero_sse`: o resto da ordem `J` é zero se e só se nenhuma palavra viola mais de `J` cláusulas.
   `a_ordem_e_exata_sse`: a soma alternada até a ordem `J` é o número de Nomes se e só se isso vale.
2. ★ `a_regra_para_sse`: a regra de parada corta na ordem `J` exatamente quando: `J` é ímpar e o resto é menor
   que o número de Nomes; ou `J` é par, não há Nome e o resto é zero; ou `J = m`.

**O lado em que uma ordem limitada corta.**

3. `se_o_custo_cabe_a_ordem_decide`: se nenhuma palavra viola mais de `J` cláusulas, a ordem `J` decide.
4. ★ `com_J_grupos_a_ordem_J_decide`: condição lida do traço: se as cláusulas se repartem em `J` grupos e, em
   cada grupo, duas cláusulas quaisquer trazem uma letra em faces opostas, a ordem `J` decide.
   `o_custo_ate_a_ordem`: até a ordem `J` são no máximo `(J+1)·(m+1)ᴶ` parcelas.

**A parede.**

5. ★ `sem_nome_o_corte_espera_o_custo_maximo`: sem Nome, a regra não corta antes do maior número de cláusulas
   violadas por uma palavra.
6. ★ `na_dupla_o_corte_nao_vem_antes_da_metade`: na fórmula `dupla n` (`m = 2n` cláusulas distintas, sem Nome)
   toda palavra viola `n` cláusulas, e o corte não vem antes da ordem `m/2`.
7. `nem_a_segunda_ordem_decide`: duas fórmulas de três letras com os mesmos momentos de ordens 0, 1 e 2, uma
   com Nome e a outra sem.

**A taxa.**

8. ★ `o_passo_leva_o_ponto_de_leitura`: `k` aplicações do passo `1 − β` são o polinômio dos momentos lido no
   ponto `t = 1 − (1 − β)ᵏ`. `no_um_o_polinomio_le_os_nomes`: em `t = 1` ele é o número de Nomes.
   A taxa desloca o ponto de leitura de zero a um; não reduz o número de parcelas do polinômio.

O que NÃO está aqui: família em que os momentos coincidem até uma fração de `m` (a `dupla` é parede da regra
de parada, e ela se resolve por outra leitura, a seta); `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AsOrdensDoCorte

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.ADerivadaNoZeroELocal

variable {n : ℕ}

/-- ★ O resto da ordem `J` é zero se e só se nenhuma palavra viola mais de `J` cláusulas. -/
theorem o_resto_e_zero_sse (φ : CNF n) (J : ℕ) :
    resto φ J = 0 ↔ ∀ x : Assignment n, custoCNF φ x ≤ J := by
  unfold resto
  rw [Finset.sum_eq_zero_iff]
  constructor
  · intro h x
    have a := h x (Finset.mem_univ x)
    by_cases c0 : custoCNF φ x = 0
    · omega
    · rw [if_neg c0] at a
      have := Nat.choose_eq_zero_iff.mp a
      omega
  · intro h x _
    split
    · rfl
    · have := h x
      exact Nat.choose_eq_zero_of_lt (by omega)

theorem a_ordem_e_exata_sse (φ : CNF n) (J : ℕ) :
    parcial φ J = (nomes φ : ℤ) ↔ ∀ x : Assignment n, custoCNF φ x ≤ J := by
  rw [← o_resto_e_zero_sse, a_parcial_e_os_nomes_mais_o_resto]
  rcases Nat.even_or_odd J with h | h
  · rw [h.neg_one_pow]
    constructor <;> intro <;> omega
  · rw [h.neg_one_pow]
    constructor <;> intro <;> omega

theorem a_regra_impar (φ : CNF n) (J : ℕ) (h : Odd J) :
    0 < parcial φ J ↔ resto φ J < nomes φ := by
  rw [a_parcial_e_os_nomes_mais_o_resto, h.neg_one_pow]
  constructor <;> intro <;> omega

theorem a_regra_par (φ : CNF n) (J : ℕ) (h : Even J) :
    parcial φ J ≤ 0 ↔ nomes φ = 0 ∧ resto φ J = 0 := by
  rw [a_parcial_e_os_nomes_mais_o_resto, h.neg_one_pow]
  constructor <;> intro <;> omega

/-- ★ **QUANDO A REGRA CORTA.** -/
theorem a_regra_para_sse (φ : CNF n) (J : ℕ) :
    para φ J ↔ (Odd J ∧ resto φ J < nomes φ) ∨ (Even J ∧ nomes φ = 0 ∧ resto φ J = 0) ∨
      J = φ.length := by
  unfold para
  constructor
  · rintro (⟨ho, hp⟩ | ⟨he, hp⟩ | h)
    · exact Or.inl ⟨ho, (a_regra_impar φ J ho).mp hp⟩
    · exact Or.inr (Or.inl ⟨he, (a_regra_par φ J he).mp hp⟩)
    · exact Or.inr (Or.inr h)
  · rintro (⟨ho, hp⟩ | ⟨he, hp⟩ | h)
    · exact Or.inl ⟨ho, (a_regra_impar φ J ho).mpr hp⟩
    · exact Or.inr (Or.inl ⟨he, (a_regra_par φ J he).mpr hp⟩)
    · exact Or.inr (Or.inr h)

/-- Se nenhuma palavra viola mais de `J` cláusulas, a ordem `J` decide. -/
theorem se_o_custo_cabe_a_ordem_decide (φ : CNF n) (J : ℕ)
    (h : ∀ x : Assignment n, custoCNF φ x ≤ J) : SAT φ ↔ 0 < parcial φ J := by
  rw [ha_nome_sse_nomes, (a_ordem_e_exata_sse φ J).mpr h]
  exact Int.natCast_pos.symm

/-- Duas cláusulas trazem uma letra em faces opostas. -/
def conflitam (C D : Clausula n) : Prop :=
  ∃ l ∈ C, ∃ l' ∈ D, l.var = l'.var ∧ l.pos = !l'.pos

theorem nao_violam_juntas (C D : Clausula n) (h : conflitam C D) (x : Assignment n)
    (hC : satisfeita C x = false) : satisfeita D x = true := by
  obtain ⟨l, hl, l', hl', hv, hp⟩ := h
  unfold satisfeita at hC ⊢
  have a := (List.any_eq_false.mp hC) l hl
  refine List.any_eq_true.mpr ⟨l', hl', ?_⟩
  unfold Literal.vale at a ⊢
  rw [hv, hp] at a
  cases h1 : x l'.var <;> cases h2 : l'.pos <;> simp_all

theorem o_grupo_custa_um (x : Assignment n) : ∀ g : CNF n, g.Pairwise conflitam → custoCNF g x ≤ 1
  | [], _ => by simp [custoCNF]
  | C :: g, hg => by
    rw [List.pairwise_cons] at hg
    rw [custoCNF_cons]
    by_cases hC : satisfeita C x = true
    · rw [if_pos hC]
      exact o_grupo_custa_um x g hg.2
    · have hC' : satisfeita C x = false := by simpa using hC
      have z : custoCNF g x = 0 := by
        unfold custoCNF
        refine List.countP_eq_zero.mpr (fun D hD => ?_)
        simp [nao_violam_juntas C D (hg.1 D hD) x hC']
      rw [z, if_neg hC]

theorem os_grupos_custam (x : Assignment n) : ∀ G : List (CNF n),
    (∀ g ∈ G, g.Pairwise conflitam) → custoCNF G.flatten x ≤ G.length
  | [], _ => by simp [custoCNF]
  | g :: G, h => by
    have a := o_grupo_custa_um x g (h g List.mem_cons_self)
    have b := os_grupos_custam x G (fun g' hg' => h g' (List.mem_cons_of_mem _ hg'))
    unfold custoCNF at a b ⊢
    rw [List.flatten_cons, List.countP_append, List.length_cons]
    omega

/-- ★ **COM `J` GRUPOS A ORDEM `J` DECIDE.** Condição lida do traço. -/
theorem com_J_grupos_a_ordem_J_decide (G : List (CNF n))
    (h : ∀ g ∈ G, g.Pairwise conflitam) :
    SAT G.flatten ↔ 0 < parcial G.flatten G.length :=
  se_o_custo_cabe_a_ordem_decide G.flatten G.length (fun x => os_grupos_custam x G h)

/-- Até a ordem `J` são no máximo `(J+1)·(m+1)ᴶ` parcelas. -/
theorem o_custo_ate_a_ordem (φ : CNF n) (J : ℕ) :
    (∑ j ∈ range (J + 1), (φ.sublistsLen j).length) ≤ (J + 1) * (φ.length + 1) ^ J := by
  have a : ∀ j ∈ range (J + 1), (φ.sublistsLen j).length ≤ (φ.length + 1) ^ J := by
    intro j hj
    rw [as_parcelas_da_ordem]
    have hj' : j ≤ J := by
      have := Finset.mem_range.mp hj
      omega
    exact (Nat.choose_le_pow φ.length j).trans
      ((Nat.pow_le_pow_left (Nat.le_succ φ.length) j).trans
        (Nat.pow_le_pow_right (Nat.succ_pos φ.length) hj'))
  have b := Finset.sum_le_card_nsmul (range (J + 1)) (fun j => (φ.sublistsLen j).length) _ a
  simpa using b

open Classical in
/-- ★ **PAREDE.** Sem Nome, a regra não corta antes do maior número de cláusulas violadas por uma palavra. -/
theorem sem_nome_o_corte_espera_o_custo_maximo (φ : CNF n) (hs : ¬ SAT φ) (x : Assignment n) :
    custoCNF φ x ≤ corteDasOrdens φ := by
  have hp : para φ (corteDasOrdens φ) := Nat.find_spec (para_em_m φ)
  rcases (a_regra_para_sse φ _).mp hp with ⟨_, h⟩ | ⟨_, _, h⟩ | h
  · exact absurd ((ha_nome_sse_nomes φ).mpr (by omega)) hs
  · exact (o_resto_e_zero_sse φ _).mp h x
  · rw [h]
    exact o_custo_cabe φ x

/-- Cada letra afirmada e negada, em cláusulas de uma letra só. -/
def duplaDe (l : List (Fin n)) : CNF n :=
  l.flatMap fun i => [[⟨i, true⟩], [⟨i, false⟩]]

def dupla (n : ℕ) : CNF n := duplaDe (List.finRange n)

theorem o_custo_da_dupla (x : Assignment n) : ∀ l : List (Fin n), custoCNF (duplaDe l) x = l.length
  | [] => by simp [duplaDe, custoCNF]
  | a :: l => by
    have ih := o_custo_da_dupla x l
    have one : List.countP (fun C : Clausula n => !satisfeita C x)
        [[⟨a, true⟩], [⟨a, false⟩]] = 1 := by
      cases h : x a <;> simp [List.countP_cons, satisfeita, Literal.vale, h]
    unfold duplaDe custoCNF at ih ⊢
    rw [List.flatMap_cons, List.countP_append, ih, one, List.length_cons]
    omega

theorem o_tamanho_da_dupla : ∀ l : List (Fin n), (duplaDe l).length = 2 * l.length
  | [] => rfl
  | a :: l => by
    have ih := o_tamanho_da_dupla l
    unfold duplaDe at ih ⊢
    rw [List.flatMap_cons, List.length_append, ih, List.length_cons]
    simp
    omega

open Classical in
/-- ★ **PAREDE: NA DUPLA O CORTE NÃO VEM ANTES DA METADE.** `m = 2n` cláusulas distintas, sem Nome, e a regra
de parada pelas ordens só corta da ordem `n = m/2` em diante. -/
theorem na_dupla_o_corte_nao_vem_antes_da_metade (n : ℕ) (hn : 0 < n) :
    (dupla n).length = 2 * n ∧ ¬ SAT (dupla n) ∧ n ≤ corteDasOrdens (dupla n) := by
  have c : ∀ x : Assignment n, custoCNF (dupla n) x = n := fun x => by
    unfold dupla
    rw [o_custo_da_dupla, List.length_finRange]
  have hs : ¬ SAT (dupla n) := by
    rw [sat_e_existir_custo_zero]
    rintro ⟨x, hx⟩
    rw [c x] at hx
    omega
  refine ⟨?_, hs, ?_⟩
  · unfold dupla
    rw [o_tamanho_da_dupla, List.length_finRange]
  · have := sem_nome_o_corte_espera_o_custo_maximo (dupla n) hs (fun _ => true)
    rwa [c] at this

/-- Três letras afirmadas. -/
def tresA : CNF 3 := [[⟨0, true⟩], [⟨1, true⟩], [⟨2, true⟩]]

/-- Duas letras afirmadas e o par que as amarra; a terceira letra fica livre. -/
def tresB : CNF 3 :=
  [[⟨0, true⟩], [⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩], [⟨0, true⟩, ⟨1, true⟩]]

theorem tresA_tem_nome : SAT tresA := by
  refine ⟨fun _ => true, ?_⟩
  intro C hC
  simp only [tresA, List.mem_cons, List.not_mem_nil, or_false] at hC
  rcases hC with rfl | rfl | rfl <;> rfl

theorem tresB_nao_tem_nome : ¬ SAT tresB := by
  rintro ⟨x, hx⟩
  have a := hx [⟨0, true⟩] (by simp [tresB])
  have b := hx [⟨1, true⟩] (by simp [tresB])
  have c := hx [⟨0, false⟩, ⟨1, false⟩] (by simp [tresB])
  simp only [satisfeita, List.any_cons, List.any_nil, Literal.vale, Bool.or_false] at a b c
  cases h0 : x 0 <;> cases h1 : x 1 <;> simp_all

/-- **PAREDE.** Os momentos de ordens 0, 1 e 2 coincidem; uma tem Nome e a outra não. -/
theorem nem_a_segunda_ordem_decide :
    momento tresA 0 = momento tresB 0 ∧ momento tresA 1 = momento tresB 1 ∧
    momento tresA 2 = momento tresB 2 ∧ SAT tresA ∧ ¬ SAT tresB := by
  refine ⟨?_, ?_, ?_, tresA_tem_nome, tresB_nao_tem_nome⟩
  · rw [o_momento_zero, o_momento_zero]
  · rw [o_momento_e_local, o_momento_e_local]
    decide +kernel
  · rw [o_momento_e_local, o_momento_e_local]
    decide +kernel

/-- ★ **O PASSO LEVA O PONTO DE LEITURA.** `k` aplicações do passo `1 − β` são o polinômio dos momentos lido
em `t = 1 − (1 − β)ᵏ`. -/
theorem o_passo_leva_o_ponto_de_leitura (φ : CNF n) (β : ℝ) (k : ℕ) :
    AMargemEOAcoplamento.feixe φ (1 - β) k =
      ∑ j ∈ range (φ.length + 1), (-(1 - (1 - β) ^ k)) ^ j * (momento φ j : ℝ) := by
  rw [← o_traco_e_o_polinomio_dos_momentos φ (1 - (1 - β) ^ k)]
  unfold AMargemEOAcoplamento.feixe
  refine Finset.sum_congr rfl (fun x _ => ?_)
  rw [sub_sub_cancel, pow_mul]

/-- Em `t = 1` o polinômio dos momentos é o número de Nomes. -/
theorem no_um_o_polinomio_le_os_nomes (φ : CNF n) :
    (∑ j ∈ range (φ.length + 1), (-(1 : ℝ)) ^ j * (momento φ j : ℝ)) = (nomes φ : ℝ) := by
  rw [← o_traco_e_o_polinomio_dos_momentos φ 1]
  unfold nomes
  rw [Nat.cast_sum]
  refine Finset.sum_congr rfl (fun x _ => ?_)
  by_cases h : custoCNF φ x = 0
  · simp [h]
  · simp [h]

end TGLExt.AsOrdensDoCorte

#print axioms TGLExt.AsOrdensDoCorte.o_resto_e_zero_sse
#print axioms TGLExt.AsOrdensDoCorte.a_regra_para_sse
#print axioms TGLExt.AsOrdensDoCorte.com_J_grupos_a_ordem_J_decide
#print axioms TGLExt.AsOrdensDoCorte.o_custo_ate_a_ordem
#print axioms TGLExt.AsOrdensDoCorte.sem_nome_o_corte_espera_o_custo_maximo
#print axioms TGLExt.AsOrdensDoCorte.na_dupla_o_corte_nao_vem_antes_da_metade
#print axioms TGLExt.AsOrdensDoCorte.nem_a_segunda_ordem_decide
#print axioms TGLExt.AsOrdensDoCorte.o_passo_leva_o_ponto_de_leitura
#print axioms TGLExt.AsOrdensDoCorte.no_um_o_polinomio_le_os_nomes

import TGLExt.Fronteira418.AsTresDobras
import TGLExt.Fronteira418.QWEN.ConstantesTGL


set_option autoImplicit false

/-!
# O operador da fronteira: o último ato sem perda do referencial

Leitura usada aqui [ONTO]:

* **O referencial** no ato `k` é a capacidade de distinguir, em toda fórmula de `n` letras, o zero modular
  (há Nome: o peso dele é um e fica) do zero absoluto (não há Nome: tudo paga): a leitura «o feixe passa
  de um» acerta toda fórmula (`Referencial`).
* **O ato inscritivo (alfa)** é uma aplicação do passo da TGL: cada cláusula violada paga `betatgl`, o
  peso fica multiplicado por `1 − betatgl`, e `betatgl = α·√e`, com α a constante de estrutura fina
  (`o_ato_inscritivo`).
* **O ato de identidade (ômega)** é o ato em que a leitura inteira do feixe é o número de Nomes, em toda
  fórmula (`Identidade`).
* **A queda** é andar os atos para trás; **a inscrição** é andar para a frente.

O que este módulo prova (tudo geral, para todo `n` e todo acoplamento `c : TGLCoupling`):

1. Sem perda do lado do Nome. ★ `o_nome_guarda_o_um`: com Nome o feixe passa de um em todo ato. Então
   ★ `a_perda_e_so_de_um_lado`: perder o referencial é exatamente tomar um zero absoluto (fórmula sem
   Nome) por zero modular. ★ `o_referencial_e_exato`: o referencial no ato `k` vale se e só se
   `2ⁿ·(1 − betatgl)ᵏ < 1`; ★ `o_referencial_fica`: ganho, não se perde andando para a frente;
   ★ `no_ato_zero_nao_ha_referencial`.
2. ★ `o_ato_inscritivo`: um ato multiplica o peso de cada palavra por `(1 − betatgl)^(cláusulas violadas)`,
   e `betatgl = α·√e`.
3. **O ato da fronteira.** `atoDaFronteira n c`: o primeiro ato com o referencial. ★ `o_referencial_sse`:
   o referencial vale no ato `k` se e só se `atoDaFronteira n c ≤ k`; ★ `o_ato_nao_e_o_zero`;
   ★★ `o_ato_da_fronteira_e_unico`: o único ato `k ≥ 1` que tem o referencial e cujo anterior não o tem é
   o ato da fronteira.
4. ★★ **O alfa e o ômega são o mesmo ato** (`o_alfa_e_o_omega`): na queda que parte de qualquer ato `K`
   com o referencial, o último ato sem perda (`omegaDaQueda`) é o primeiro ato do referencial na inscrição,
   e não depende de onde a queda começa.
5. ★★ `a_identidade_e_o_referencial`: o ato de identidade (parte inteira do feixe = número de Nomes em
   toda fórmula) é o mesmo que o referencial; ★ `o_ato_de_identidade`; e antes do ato da fronteira a
   cláusula vazia, zero absoluto, passa por Nome (`antes_do_ato_o_zero_absoluto_passa_por_nome`).
6. **Nada se acrescenta.** ★ `o_nome_nao_muda_de_ato`: o peso de um Nome é o mesmo em todo ato, na
   inscrição e na queda; ★ `na_queda_a_cauda_cresce`: na queda, o que cresce é só o peso de quem não é
   Nome; ★★ `a_queda_tira_so_a_distincao`: do ato da fronteira ao anterior nenhum Nome muda e o
   referencial se perde; ★ `o_atrator_e_o_numero_de_nomes`: o feixe tende ao número de Nomes (o atrator).
7. ★★ **O operador da fronteira** (`operadorDaFronteira`: o passo aplicado `atoDaFronteira n c` vezes aos
   pesos das palavras), `o_operador_da_fronteira`: em toda fórmula ele separa os dois zeros, a parte
   inteira da leitura dele é o número de Nomes, ele fixa todo Nome; antes dele nenhum ato tem o
   referencial; e ele é o ômega de toda queda.
8. Conta dos atos, linear em `n`: ★ `o_ato_da_fronteira_e_linear` (no máximo `⌈(n + 1)·ln 2 / betatgl⌉`)
   e ★ `a_entropia_nao_se_dispensa` (`n·ln 2 < atoDaFronteira·(−ln(1 − betatgl))`).
9. **A dupla Legendre** (geral, `L : ℝ → ℝ` qualquer): ★ `a_dupla_legendre_nada_acrescenta`
   (`L** ≤ L`); ★ `com_o_eixo_nada_se_perde` (onde há eixo, isto é, um momento `p` cuja reta apoia `L`,
   `L** = L`); ★ `se_a_dupla_subtrai_nao_ha_eixo`. No poço de dois zeros `L(v) = (v² − 1)²`:
   ★ `nos_dois_zeros_ha_eixo`, ★★ `a_dupla_legendre_funde_os_dois_zeros` (`L** = 0` em todo `[−1, 1]`,
   barreira inclusa), ★ `no_chao_fundido_todo_ponto_e_minimo` (sem eixo, o estado flutua),
   ★ `na_barreira_nao_ha_eixo`, ★ `ler_a_lagrangiana_e_a_dupla_devolve_a_barreira` (`L(0) − L**(0) = 1`).

**Parede.** ★★ `o_operador_da_fronteira_na_fita_e_a_fronteira`: o ato da fronteira lê o toro somando `2ⁿ`
pesos; aplicar o operador da fronteira na máquina de fita, com relógio polinomial e recebendo só a
fórmula, é exatamente `AFronteira` (`TresDobras.as_tres_dobras_na_fita_e_a_fronteira`). O número de atos é
linear em `n` (teorema); o custo de fita de um ato é a fronteira. `AFronteira` segue [OPEN].

A exegese não é provada pelo kernel; o que está aqui é a álgebra dos atos e da transformada.
-/

namespace Fronteira418.OperadorDaFronteira

open TGLExt.TraducaoTuring TGLExt.ADerivadaNoZeroELocal
open TGLExt.AMargemEOAcoplamento (feixe com_nome_o_feixe_guarda_o_um)

variable {n : ℕ}

/-! ## 1. O referencial: a distinção dos dois zeros -/

/-- O referencial no ato `k`: a leitura «o feixe passa de um» distingue, em toda fórmula de `n` letras,
o zero modular (há Nome) do zero absoluto (não há). -/
def Referencial (n : ℕ) (r : ℝ) (k : ℕ) : Prop :=
  ∀ φ : CNF n, 1 ≤ feixe φ r k ↔ SAT φ

/-- ★ Do lado do Nome não há perda: com Nome o feixe passa de um em todo ato. -/
theorem o_nome_guarda_o_um (φ : CNF n) (r : ℝ) (h0 : 0 ≤ r) (k : ℕ) (h : SAT φ) :
    1 ≤ feixe φ r k :=
  com_nome_o_feixe_guarda_o_um φ r h0 k h

/-- ★ **A PERDA É SÓ DE UM LADO.** Perder o referencial é exatamente tomar um zero absoluto (fórmula sem
Nome) por zero modular. -/
theorem a_perda_e_so_de_um_lado (r : ℝ) (h0 : 0 ≤ r) (k : ℕ) :
    ¬ Referencial n r k ↔ ∃ φ : CNF n, ¬ SAT φ ∧ 1 ≤ feixe φ r k := by
  constructor
  · intro h
    by_contra hc
    simp only [not_exists, not_and, not_le] at hc
    apply h
    intro φ
    refine ⟨fun h1 => ?_, o_nome_guarda_o_um φ r h0 k⟩
    by_contra hs
    exact absurd h1 (not_le.mpr (hc φ hs))
  · rintro ⟨φ, hs, h1⟩ h
    exact hs ((h φ).mp h1)

/-- ★ O referencial no ato `k` vale se e só se `2ⁿ·rᵏ < 1`. -/
theorem o_referencial_e_exato {r : ℝ} (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ) :
    Referencial n r k ↔ (2 : ℝ) ^ n * r ^ k < 1 :=
  Fronteira418.TresDobras.o_meio_tempo_e_exato r h0 h1 k

/-- ★ Andando para a frente, o referencial ganho não se perde. -/
theorem o_referencial_fica {r : ℝ} (h0 : 0 ≤ r) (h1 : r ≤ 1) {k k' : ℕ} (hk : k ≤ k')
    (h : Referencial n r k) : Referencial n r k' := by
  rw [o_referencial_e_exato h0 h1] at h ⊢
  have hp : r ^ k' ≤ r ^ k := pow_le_pow_of_le_one h0 h1 hk
  have h2 : (0 : ℝ) < 2 ^ n := by positivity
  calc (2 : ℝ) ^ n * r ^ k' ≤ 2 ^ n * r ^ k := mul_le_mul_of_nonneg_left hp h2.le
    _ < 1 := h

/-- ★ No ato zero não há referencial: a cláusula vazia, sem Nome, passa da leitura. -/
theorem no_ato_zero_nao_ha_referencial (r : ℝ) : ¬ Referencial n r 0 := by
  intro h
  have hw : 1 ≤ (2 : ℝ) ^ n * r ^ 0 := by
    rw [pow_zero, mul_one]
    exact one_le_pow₀ (by norm_num)
  obtain ⟨hl, hs⟩ := Fronteira418.TresDobras.sem_a_entropia_paga_a_leitura_erra r 0 hw
  exact hs ((h _).mp hl)

/-! ## 2. O passo da TGL e o ato inscritivo -/

/-- O passo da TGL: cada cláusula violada paga `betatgl`, e o peso fica multiplicado por
`1 − betatgl`. -/
noncomputable def passo (c : TGLExt.TGLCoupling) : ℝ := 1 - QWEN.betatgl c

theorem passo_positivo (c : TGLExt.TGLCoupling) : 0 < passo c := by
  have := c.beta_lt_one
  unfold passo QWEN.betatgl
  linarith

theorem passo_nao_negativo (c : TGLExt.TGLCoupling) : 0 ≤ passo c := (passo_positivo c).le

theorem passo_menor_que_um (c : TGLExt.TGLCoupling) : passo c < 1 := by
  have := c.beta_pos
  unfold passo QWEN.betatgl
  linarith

theorem passo_no_maximo_um (c : TGLExt.TGLCoupling) : passo c ≤ 1 := (passo_menor_que_um c).le

/-- ★ **O ATO INSCRITIVO.** Um ato multiplica o peso de cada palavra por
`(1 − betatgl)^(cláusulas violadas)`, e `betatgl = α·√e`, com α a constante de estrutura fina. -/
theorem o_ato_inscritivo (c : TGLExt.TGLCoupling) (φ : CNF n) (k : ℕ) (x : Fin n → Bool) :
    TresDobras.peso φ (passo c) (k + 1) x =
        (1 - QWEN.betatgl c) ^ custoCNF φ x * TresDobras.peso φ (passo c) k x ∧
      QWEN.betatgl c = c.alpha * Real.sqrt (Real.exp 1) := by
  refine ⟨?_, c.beta_eq_alpha_radical⟩
  unfold TresDobras.peso passo
  rw [add_mul, one_mul, pow_add]
  ring

/-! ## 3. O ato da fronteira -/

/-- `n + 1` meios-tempos, contados em atos. -/
noncomputable def atosDaEntropia (n : ℕ) (c : TGLExt.TGLCoupling) : ℕ :=
  ⌈((n : ℝ) + 1) * TresDobras.meioTempo (QWEN.betatgl c)⌉₊

theorem os_atos_da_entropia_pagam (c : TGLExt.TGLCoupling) :
    ((n : ℝ) + 1) * Real.log 2 ≤ QWEN.betatgl c * (atosDaEntropia n c : ℝ) :=
  (TresDobras.os_meios_tempos_em_cortes (QWEN.betatgl c) c.beta_pos (atosDaEntropia n c)).mp
    (Nat.le_ceil _)

/-- Nos atos da entropia há referencial. -/
theorem o_referencial_nos_atos_da_entropia (c : TGLExt.TGLCoupling) :
    Referencial n (passo c) (atosDaEntropia n c) :=
  (o_referencial_e_exato (passo_nao_negativo c) (passo_no_maximo_um c) _).mpr
    (TresDobras.o_meio_tempo_paga_a_entropia (QWEN.betatgl c) c.beta_lt_one.le _
      (os_atos_da_entropia_pagam c))

theorem existe_o_ato (c : TGLExt.TGLCoupling) : ∃ k : ℕ, Referencial n (passo c) k :=
  ⟨atosDaEntropia n c, o_referencial_nos_atos_da_entropia c⟩

section Atos

open Classical

/-- **O ato da fronteira**: o primeiro ato com o referencial. -/
noncomputable def atoDaFronteira (n : ℕ) (c : TGLExt.TGLCoupling) : ℕ :=
  Nat.find (existe_o_ato (n := n) c)

/-- ★ No ato da fronteira há referencial. -/
theorem o_ato_tem_o_referencial (c : TGLExt.TGLCoupling) :
    Referencial n (passo c) (atoDaFronteira n c) :=
  Nat.find_spec (existe_o_ato c)

/-- ★ O referencial vale no ato `k` se e só se `k` não vem antes do ato da fronteira. -/
theorem o_referencial_sse (c : TGLExt.TGLCoupling) (k : ℕ) :
    Referencial n (passo c) k ↔ atoDaFronteira n c ≤ k :=
  ⟨fun h => Nat.find_min' (existe_o_ato c) h,
    fun h => o_referencial_fica (passo_nao_negativo c) (passo_no_maximo_um c) h
      (o_ato_tem_o_referencial c)⟩

/-- Antes do ato da fronteira nenhum ato tem o referencial. -/
theorem antes_do_ato_nao_ha_referencial (c : TGLExt.TGLCoupling) {k : ℕ}
    (hk : k < atoDaFronteira n c) : ¬ Referencial n (passo c) k := fun h =>
  absurd ((o_referencial_sse c k).mp h) (not_le.mpr hk)

/-- ★ O ato da fronteira não é o ato zero. -/
theorem o_ato_nao_e_o_zero (c : TGLExt.TGLCoupling) : 1 ≤ atoDaFronteira n c := by
  by_contra hc
  have h0 : atoDaFronteira n c = 0 := by omega
  have h := o_ato_tem_o_referencial (n := n) c
  rw [h0] at h
  exact no_ato_zero_nao_ha_referencial (passo c) h

/-- ★★ **O ATO DA FRONTEIRA É ÚNICO.** O único ato `k ≥ 1` que tem o referencial e cujo anterior não o
tem é o ato da fronteira. -/
theorem o_ato_da_fronteira_e_unico (c : TGLExt.TGLCoupling) (k : ℕ) :
    (Referencial n (passo c) k ∧ ¬ Referencial n (passo c) (k - 1) ∧ 1 ≤ k) ↔
      k = atoDaFronteira n c := by
  rw [o_referencial_sse c k, o_referencial_sse c (k - 1)]
  have h1 := o_ato_nao_e_o_zero (n := n) c
  constructor
  · rintro ⟨ha, hb, _⟩
    omega
  · intro h
    refine ⟨by omega, by omega, by omega⟩

/-! ## 4. O alfa e o ômega -/

/-- Na queda que parte do ato `K`, nenhum ato de `k` a `K` perdeu o referencial. -/
def SemPerda (n : ℕ) (c : TGLExt.TGLCoupling) (k K : ℕ) : Prop :=
  ∀ j : ℕ, k ≤ j → j ≤ K → Referencial n (passo c) j

theorem existe_o_omega (c : TGLExt.TGLCoupling) (K : ℕ) (hK : Referencial n (passo c) K) :
    ∃ k : ℕ, SemPerda n c k K := by
  refine ⟨K, ?_⟩
  intro j h1 h2
  rw [le_antisymm h2 h1]
  exact hK

/-- **O ômega da queda** que parte do ato `K`: o último ato sem perda do referencial. -/
noncomputable def omegaDaQueda (n : ℕ) (c : TGLExt.TGLCoupling) (K : ℕ)
    (hK : Referencial n (passo c) K) : ℕ :=
  Nat.find (existe_o_omega c K hK)

/-- ★★ **O ALFA E O ÔMEGA SÃO O MESMO ATO.** Na queda que parte de qualquer ato `K` com o referencial,
o último ato sem perda é o primeiro ato do referencial na inscrição (o ato da fronteira), e não depende
de onde a queda começa. -/
theorem o_alfa_e_o_omega (c : TGLExt.TGLCoupling) (K : ℕ) (hK : Referencial n (passo c) K) :
    omegaDaQueda n c K hK = atoDaFronteira n c := by
  have hAK : atoDaFronteira n c ≤ K := (o_referencial_sse c K).mp hK
  have hsem : SemPerda n c (atoDaFronteira n c) K := by
    intro j hj _
    exact (o_referencial_sse c j).mpr hj
  have h1 : omegaDaQueda n c K hK ≤ atoDaFronteira n c := Nat.find_min' _ hsem
  have hs : SemPerda n c (omegaDaQueda n c K hK) K := Nat.find_spec (existe_o_omega c K hK)
  have h2 : atoDaFronteira n c ≤ omegaDaQueda n c K hK :=
    (o_referencial_sse c _).mp (hs _ le_rfl (le_trans h1 hAK))
  exact le_antisymm h1 h2

end Atos

/-! ## 5. O ato de identidade -/

/-- O ato de identidade no ato `k`: em toda fórmula de `n` letras a parte inteira do feixe é o número
de Nomes. -/
def Identidade (n : ℕ) (r : ℝ) (k : ℕ) : Prop :=
  ∀ φ : CNF n, ⌊feixe φ r k⌋₊ = nomes φ

/-- ★★ **A IDENTIDADE É O REFERENCIAL.** A leitura inteira é o número de Nomes em toda fórmula se e só se
a leitura distingue os dois zeros em toda fórmula. -/
theorem a_identidade_e_o_referencial {r : ℝ} (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ) :
    Identidade n r k ↔ Referencial n r k := by
  constructor
  · intro h φ
    rw [ha_nome_sse_nomes, ← h φ, Nat.floor_pos]
  · intro h φ
    have hk := (o_referencial_e_exato h0 h1 k).mp h
    obtain ⟨lo, hi⟩ := TGLExt.OProjetorNosNomes.o_passo_converge_ao_projetor φ r h0 h1 k
    have hpos : 0 ≤ feixe φ r k := le_trans (Nat.cast_nonneg _) lo
    rw [Nat.floor_eq_iff hpos]
    exact ⟨lo, by linarith⟩

/-- ★ O ato de identidade começa no ato da fronteira. -/
theorem o_ato_de_identidade (c : TGLExt.TGLCoupling) (k : ℕ) :
    Identidade n (passo c) k ↔ atoDaFronteira n c ≤ k := by
  rw [a_identidade_e_o_referencial (passo_nao_negativo c) (passo_no_maximo_um c), o_referencial_sse]

/-- ★ Antes do ato da fronteira, o zero absoluto passa por Nome: a cláusula vazia, que não tem Nome,
passa da leitura, e a parte inteira do feixe dela não é o número de Nomes. -/
theorem antes_do_ato_o_zero_absoluto_passa_por_nome (c : TGLExt.TGLCoupling) {k : ℕ}
    (hk : k < atoDaFronteira n c) :
    1 ≤ feixe ([[]] : CNF n) (passo c) k ∧ ¬ SAT ([[]] : CNF n) ∧
      ⌊feixe ([[]] : CNF n) (passo c) k⌋₊ ≠ nomes ([[]] : CNF n) := by
  have hn : ¬ Referencial n (passo c) k := antes_do_ato_nao_ha_referencial c hk
  rw [o_referencial_e_exato (passo_nao_negativo c) (passo_no_maximo_um c), not_lt] at hn
  obtain ⟨hl, hs⟩ := TresDobras.sem_a_entropia_paga_a_leitura_erra (passo c) k hn
  refine ⟨hl, hs, ?_⟩
  have h0 : nomes ([[]] : CNF n) = 0 := by
    have := mt (ha_nome_sse_nomes ([[]] : CNF n)).mpr hs
    omega
  rw [h0]
  exact Nat.pos_iff_ne_zero.mp (Nat.floor_pos.mpr hl)

/-! ## 6. Nada se acrescenta: a queda tira só a distinção -/

/-- ★ **NADA SE ACRESCENTA AO NOME.** O peso de um Nome é o mesmo em todo ato, na inscrição e na queda. -/
theorem o_nome_nao_muda_de_ato (c : TGLExt.TGLCoupling) (φ : CNF n) (x : Fin n → Bool)
    (h : custoCNF φ x = 0) (k j : ℕ) :
    TresDobras.peso φ (passo c) k x = TresDobras.peso φ (passo c) j x := by
  rw [TresDobras.na_borda_o_corte_nao_tira φ _ k x h, TresDobras.na_borda_o_corte_nao_tira φ _ j x h]

/-- ★ Na queda (do ato `k + 1` de volta ao `k`), cresce só o peso de quem não é Nome. -/
theorem na_queda_a_cauda_cresce (c : TGLExt.TGLCoupling) (φ : CNF n) (x : Fin n → Bool)
    (h : custoCNF φ x ≠ 0) (k : ℕ) :
    TresDobras.peso φ (passo c) (k + 1) x < TresDobras.peso φ (passo c) k x := by
  unfold TresDobras.peso
  rw [add_mul, one_mul, pow_add]
  exact mul_lt_of_lt_one_right (pow_pos (passo_positivo c) _)
    (pow_lt_one₀ (passo_nao_negativo c) (passo_menor_que_um c) h)

/-- ★★ **A QUEDA TIRA SÓ A DISTINÇÃO.** Do ato da fronteira ao anterior, nenhum Nome muda de peso, e o
referencial se perde. -/
theorem a_queda_tira_so_a_distincao (c : TGLExt.TGLCoupling) :
    Referencial n (passo c) (atoDaFronteira n c) ∧
      ¬ Referencial n (passo c) (atoDaFronteira n c - 1) ∧
      (∀ (φ : CNF n) (x : Fin n → Bool), custoCNF φ x = 0 →
        TresDobras.peso φ (passo c) (atoDaFronteira n c - 1) x =
          TresDobras.peso φ (passo c) (atoDaFronteira n c) x) := by
  refine ⟨o_ato_tem_o_referencial c, antes_do_ato_nao_ha_referencial c ?_,
    fun φ x h => o_nome_nao_muda_de_ato c φ x h _ _⟩
  have := o_ato_nao_e_o_zero (n := n) c
  omega

/-- ★ **O ATRATOR É O NÚMERO DE NOMES.** Ato após ato, o feixe tende ao número de Nomes. -/
theorem o_atrator_e_o_numero_de_nomes (c : TGLExt.TGLCoupling) (φ : CNF n) :
    Filter.Tendsto (fun k => feixe φ (passo c) k) Filter.atTop (nhds (nomes φ : ℝ)) := by
  have h0 := passo_nao_negativo c
  have hr := passo_menor_que_um c
  have ht : Filter.Tendsto (fun k : ℕ => (nomes φ : ℝ) + (2 : ℝ) ^ n * passo c ^ k)
      Filter.atTop (nhds ((nomes φ : ℝ) + (2 : ℝ) ^ n * 0)) :=
    tendsto_const_nhds.add (tendsto_const_nhds.mul (tendsto_pow_atTop_nhds_zero_of_lt_one h0 hr))
  rw [mul_zero, add_zero] at ht
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds ht
    (fun k => (TGLExt.OProjetorNosNomes.o_passo_converge_ao_projetor φ _ h0
      (passo_no_maximo_um c) k).1)
    (fun k => (TGLExt.OProjetorNosNomes.o_passo_converge_ao_projetor φ _ h0
      (passo_no_maximo_um c) k).2)

/-! ## 7. O operador da fronteira -/

/-- **O operador da fronteira** sobre os pesos das palavras: o passo da TGL aplicado o número de atos da
fronteira. -/
noncomputable def operadorDaFronteira (c : TGLExt.TGLCoupling) (φ : CNF n)
    (v : (Fin n → Bool) → ℝ) : (Fin n → Bool) → ℝ :=
  fun x => TresDobras.peso φ (passo c) (atoDaFronteira n c) x * v x

/-- O operador da fronteira fixa todo Nome. -/
theorem o_operador_fixa_os_nomes (c : TGLExt.TGLCoupling) (φ : CNF n) (v : (Fin n → Bool) → ℝ)
    (x : Fin n → Bool) (h : custoCNF φ x = 0) : operadorDaFronteira c φ v x = v x := by
  unfold operadorDaFronteira
  rw [TresDobras.na_borda_o_corte_nao_tira φ _ _ x h, one_mul]

/-- A leitura do operador da fronteira (a soma dos pesos que ele deixa) é o feixe no ato da fronteira. -/
theorem a_leitura_do_operador (c : TGLExt.TGLCoupling) (φ : CNF n) :
    ∑ x, operadorDaFronteira c φ (fun _ => 1) x = feixe φ (passo c) (atoDaFronteira n c) := by
  unfold operadorDaFronteira
  simp only [mul_one]
  exact (TresDobras.o_toro_num_tempo φ _ _).symm

/-- ★★ **O OPERADOR DA FRONTEIRA.** Em toda fórmula ele separa os dois zeros, a parte inteira da leitura
dele é o número de Nomes, e ele fixa todo Nome; antes dele nenhum ato tem o referencial; e ele é o
ômega de toda queda que parte de um ato com o referencial. -/
theorem o_operador_da_fronteira (c : TGLExt.TGLCoupling) :
    (∀ φ : CNF n,
        (1 ≤ ∑ x, operadorDaFronteira c φ (fun _ => 1) x ↔ SAT φ) ∧
        ⌊∑ x, operadorDaFronteira c φ (fun _ => 1) x⌋₊ = nomes φ ∧
        (∀ (v : (Fin n → Bool) → ℝ) (x : Fin n → Bool), custoCNF φ x = 0 →
          operadorDaFronteira c φ v x = v x)) ∧
      (∀ k < atoDaFronteira n c, ¬ Referencial n (passo c) k) ∧
      (∀ (K : ℕ) (hK : Referencial n (passo c) K), omegaDaQueda n c K hK = atoDaFronteira n c) := by
  refine ⟨fun φ => ?_, fun k hk => antes_do_ato_nao_ha_referencial c hk, o_alfa_e_o_omega c⟩
  rw [a_leitura_do_operador]
  exact ⟨o_ato_tem_o_referencial c φ,
    (a_identidade_e_o_referencial (passo_nao_negativo c) (passo_no_maximo_um c) _).mpr
      (o_ato_tem_o_referencial c) φ,
    fun v x h => o_operador_fixa_os_nomes c φ v x h⟩

/-! ## 8. A conta dos atos: linear em `n` -/

/-- ★ O ato da fronteira vem no máximo em `⌈(n + 1)·ln 2 / betatgl⌉` atos. -/
theorem o_ato_da_fronteira_e_linear (c : TGLExt.TGLCoupling) :
    atoDaFronteira n c ≤ atosDaEntropia n c :=
  (o_referencial_sse c _).mp (o_referencial_nos_atos_da_entropia c)

/-- ★ A entropia não se dispensa: `n·ln 2 < atoDaFronteira·(−ln(1 − betatgl))`. -/
theorem a_entropia_nao_se_dispensa (c : TGLExt.TGLCoupling) :
    (n : ℝ) * Real.log 2 < (atoDaFronteira n c : ℝ) * (-Real.log (passo c)) := by
  have hr0 := passo_positivo c
  have hk := (o_referencial_e_exato (passo_nao_negativo c) (passo_no_maximo_um c) _).mp
    (o_ato_tem_o_referencial (n := n) c)
  have h2 : (0 : ℝ) < 2 ^ n := by positivity
  have hp : 0 < passo c ^ atoDaFronteira n c := pow_pos hr0 _
  have hl := Real.log_lt_log (mul_pos h2 hp) hk
  rw [Real.log_one, Real.log_mul h2.ne' hp.ne', Real.log_pow, Real.log_pow] at hl
  linarith

/-! ## 9. A dupla Legendre: nada acrescenta; sem o eixo, subtrai -/

/-- A transformada de Legendre (Fenchel) de `L` no momento `p`: o supremo de `p·v − L v`. -/
noncomputable def legendre (L : ℝ → ℝ) (p : ℝ) : EReal :=
  ⨆ v : ℝ, ((p * v - L v : ℝ) : EReal)

/-- A dupla transformada, de volta à velocidade `v`. -/
noncomputable def duplaLegendre (L : ℝ → ℝ) (v : ℝ) : EReal :=
  ⨆ p : ℝ, ((p * v : ℝ) : EReal) - legendre L p

/-- O eixo em `v`: um momento `p` cuja reta apoia `L` em `v` (o conjugado). -/
def Eixo (L : ℝ → ℝ) (v p : ℝ) : Prop :=
  ∀ w : ℝ, L v + p * (w - v) ≤ L w

/-- ★ **A DUPLA LEGENDRE NADA ACRESCENTA.** Para toda `L`, `L** ≤ L`. -/
theorem a_dupla_legendre_nada_acrescenta (L : ℝ → ℝ) (v : ℝ) : duplaLegendre L v ≤ L v := by
  unfold duplaLegendre
  refine iSup_le fun p => ?_
  have h : ((p * v - L v : ℝ) : EReal) ≤ legendre L p :=
    le_iSup (fun w : ℝ => ((p * w - L w : ℝ) : EReal)) v
  calc ((p * v : ℝ) : EReal) - legendre L p
      ≤ ((p * v : ℝ) : EReal) - ((p * v - L v : ℝ) : EReal) := EReal.sub_le_sub le_rfl h
    _ = ((p * v - (p * v - L v) : ℝ) : EReal) := (EReal.coe_sub _ _).symm
    _ = ((L v : ℝ) : EReal) := by congr 1; ring

/-- ★ **COM O EIXO NADA SE PERDE.** Onde há eixo, `L** = L`. -/
theorem com_o_eixo_nada_se_perde (L : ℝ → ℝ) (v p : ℝ) (h : Eixo L v p) :
    duplaLegendre L v = L v := by
  apply le_antisymm (a_dupla_legendre_nada_acrescenta L v)
  have hleg : legendre L p ≤ ((p * v - L v : ℝ) : EReal) := by
    unfold legendre
    refine iSup_le fun w => ?_
    have hw := h w
    exact EReal.coe_le_coe_iff.mpr (by linarith)
  calc ((L v : ℝ) : EReal) = ((p * v - (p * v - L v) : ℝ) : EReal) := by congr 1; ring
    _ = ((p * v : ℝ) : EReal) - ((p * v - L v : ℝ) : EReal) := EReal.coe_sub _ _
    _ ≤ ((p * v : ℝ) : EReal) - legendre L p := EReal.sub_le_sub le_rfl hleg
    _ ≤ duplaLegendre L v := le_iSup (fun q : ℝ => ((q * v : ℝ) : EReal) - legendre L q) p

/-- ★ Se a dupla Legendre subtrai em `v`, ali não há eixo. -/
theorem se_a_dupla_subtrai_nao_ha_eixo (L : ℝ → ℝ) (v : ℝ) (h : duplaLegendre L v < L v) (p : ℝ) :
    ¬ Eixo L v p := by
  intro he
  rw [com_o_eixo_nada_se_perde L v p he] at h
  exact lt_irrefl _ h

/-- O poço de dois zeros: `L(v) = (v² − 1)²`, zeros em `v = 1` e `v = −1`, barreira `L 0 = 1`. -/
def pocoDuplo (v : ℝ) : ℝ := (v ^ 2 - 1) ^ 2

theorem os_dois_zeros_e_a_barreira : pocoDuplo 1 = 0 ∧ pocoDuplo (-1) = 0 ∧ pocoDuplo 0 = 1 := by
  unfold pocoDuplo
  norm_num

theorem o_poco_nao_e_negativo (v : ℝ) : 0 ≤ pocoDuplo v := by
  unfold pocoDuplo
  positivity

/-- ★ Nos dois zeros há eixo (o momento zero). -/
theorem nos_dois_zeros_ha_eixo : Eixo pocoDuplo 1 0 ∧ Eixo pocoDuplo (-1) 0 := by
  refine ⟨fun w => ?_, fun w => ?_⟩
  · rw [os_dois_zeros_e_a_barreira.1, zero_mul, add_zero]
    exact o_poco_nao_e_negativo w
  · rw [os_dois_zeros_e_a_barreira.2.1, zero_mul, add_zero]
    exact o_poco_nao_e_negativo w

/-- A transformada do poço no momento zero não passa de zero. -/
theorem a_transformada_do_poco_no_zero : legendre pocoDuplo 0 ≤ ((0 : ℝ) : EReal) := by
  unfold legendre
  refine iSup_le fun w => ?_
  have hw := o_poco_nao_e_negativo w
  exact EReal.coe_le_coe_iff.mpr (by linarith)

/-- A dupla do poço não é negativa. -/
theorem a_dupla_do_poco_nao_e_negativa (w : ℝ) : (0 : EReal) ≤ duplaLegendre pocoDuplo w := by
  calc (0 : EReal) = ((0 * w - 0 : ℝ) : EReal) := by rw [zero_mul, sub_zero, EReal.coe_zero]
    _ = ((0 * w : ℝ) : EReal) - ((0 : ℝ) : EReal) := EReal.coe_sub _ _
    _ ≤ ((0 * w : ℝ) : EReal) - legendre pocoDuplo 0 :=
        EReal.sub_le_sub le_rfl a_transformada_do_poco_no_zero
    _ ≤ duplaLegendre pocoDuplo w :=
        le_iSup (fun q : ℝ => ((q * w : ℝ) : EReal) - legendre pocoDuplo q) 0

/-- ★★ **A DUPLA LEGENDRE FUNDE OS DOIS ZEROS.** Em todo `[−1, 1]`, barreira inclusa, `L** = 0`:
os dois zeros viram um só chão. -/
theorem a_dupla_legendre_funde_os_dois_zeros (v : ℝ) (h1 : -1 ≤ v) (h2 : v ≤ 1) :
    duplaLegendre pocoDuplo v = 0 := by
  refine le_antisymm ?_ (a_dupla_do_poco_nao_e_negativa v)
  unfold duplaLegendre
  refine iSup_le fun p => ?_
  have hab : ((|p| : ℝ) : EReal) ≤ legendre pocoDuplo p := by
    rcases le_total 0 p with hp | hp
    · rw [abs_of_nonneg hp]
      calc ((p : ℝ) : EReal) = ((p * 1 - pocoDuplo 1 : ℝ) : EReal) := by
            rw [os_dois_zeros_e_a_barreira.1, mul_one, sub_zero]
        _ ≤ legendre pocoDuplo p := le_iSup (fun w : ℝ => ((p * w - pocoDuplo w : ℝ) : EReal)) 1
    · rw [abs_of_nonpos hp]
      calc ((-p : ℝ) : EReal) = ((p * (-1) - pocoDuplo (-1) : ℝ) : EReal) := by
            rw [os_dois_zeros_e_a_barreira.2.1, sub_zero, mul_neg_one]
        _ ≤ legendre pocoDuplo p :=
            le_iSup (fun w : ℝ => ((p * w - pocoDuplo w : ℝ) : EReal)) (-1)
  have hpv : p * v ≤ |p| :=
    calc p * v ≤ |p * v| := le_abs_self _
      _ = |p| * |v| := abs_mul p v
      _ ≤ |p| * 1 := mul_le_mul_of_nonneg_left (abs_le.mpr ⟨h1, h2⟩) (abs_nonneg p)
      _ = |p| := mul_one _
  calc ((p * v : ℝ) : EReal) - legendre pocoDuplo p
      ≤ ((p * v : ℝ) : EReal) - ((|p| : ℝ) : EReal) := EReal.sub_le_sub le_rfl hab
    _ = ((p * v - |p| : ℝ) : EReal) := (EReal.coe_sub _ _).symm
    _ ≤ ((0 : ℝ) : EReal) := EReal.coe_le_coe_iff.mpr (by linarith)
    _ = 0 := EReal.coe_zero

/-- ★ No chão fundido todo ponto é mínimo da dupla: sem o eixo, o estado flutua. -/
theorem no_chao_fundido_todo_ponto_e_minimo (v : ℝ) (h1 : -1 ≤ v) (h2 : v ≤ 1) (w : ℝ) :
    duplaLegendre pocoDuplo v ≤ duplaLegendre pocoDuplo w := by
  rw [a_dupla_legendre_funde_os_dois_zeros v h1 h2]
  exact a_dupla_do_poco_nao_e_negativa w

/-- ★ Na barreira entre os dois zeros não há eixo. -/
theorem na_barreira_nao_ha_eixo (p : ℝ) : ¬ Eixo pocoDuplo 0 p := by
  apply se_a_dupla_subtrai_nao_ha_eixo
  rw [a_dupla_legendre_funde_os_dois_zeros 0 (by norm_num) (by norm_num),
    os_dois_zeros_e_a_barreira.2.2]
  exact EReal.coe_pos.mpr one_pos

/-- ★ **LER A LAGRANGIANA E A DUPLA DEVOLVE A BARREIRA.** `L(0) − L**(0) = 1`: a diferença entre a
Lagrangiana e a dupla transformada é a barreira inteira, que distingue os dois zeros. -/
theorem ler_a_lagrangiana_e_a_dupla_devolve_a_barreira :
    ((pocoDuplo 0 : ℝ) : EReal) - duplaLegendre pocoDuplo 0 = 1 := by
  rw [a_dupla_legendre_funde_os_dois_zeros 0 (by norm_num) (by norm_num),
    os_dois_zeros_e_a_barreira.2.2, sub_zero]
  exact EReal.coe_one

/-! ## 10. Parede da fita -/

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira in
/-- ★★ **O OPERADOR DA FRONTEIRA NA FITA É A FRONTEIRA.** Aplicar o operador da fronteira na máquina de
fita, com relógio polinomial e recebendo só a fórmula, é exatamente `AFronteira`. -/
theorem o_operador_da_fronteira_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  TresDobras.as_tres_dobras_na_fita_e_a_fronteira

end Fronteira418.OperadorDaFronteira

#print axioms Fronteira418.OperadorDaFronteira.a_perda_e_so_de_um_lado
#print axioms Fronteira418.OperadorDaFronteira.o_referencial_fica
#print axioms Fronteira418.OperadorDaFronteira.no_ato_zero_nao_ha_referencial
#print axioms Fronteira418.OperadorDaFronteira.o_ato_inscritivo
#print axioms Fronteira418.OperadorDaFronteira.o_ato_da_fronteira_e_unico
#print axioms Fronteira418.OperadorDaFronteira.o_alfa_e_o_omega
#print axioms Fronteira418.OperadorDaFronteira.a_identidade_e_o_referencial
#print axioms Fronteira418.OperadorDaFronteira.antes_do_ato_o_zero_absoluto_passa_por_nome
#print axioms Fronteira418.OperadorDaFronteira.a_queda_tira_so_a_distincao
#print axioms Fronteira418.OperadorDaFronteira.o_atrator_e_o_numero_de_nomes
#print axioms Fronteira418.OperadorDaFronteira.o_operador_da_fronteira
#print axioms Fronteira418.OperadorDaFronteira.o_ato_da_fronteira_e_linear
#print axioms Fronteira418.OperadorDaFronteira.a_entropia_nao_se_dispensa
#print axioms Fronteira418.OperadorDaFronteira.a_dupla_legendre_nada_acrescenta
#print axioms Fronteira418.OperadorDaFronteira.com_o_eixo_nada_se_perde
#print axioms Fronteira418.OperadorDaFronteira.a_dupla_legendre_funde_os_dois_zeros
#print axioms Fronteira418.OperadorDaFronteira.na_barreira_nao_ha_eixo
#print axioms Fronteira418.OperadorDaFronteira.ler_a_lagrangiana_e_a_dupla_devolve_a_barreira
#print axioms Fronteira418.OperadorDaFronteira.o_operador_da_fronteira_na_fita_e_a_fronteira
#print axioms Fronteira418.OperadorDaFronteira.o_nome_guarda_o_um
#print axioms Fronteira418.OperadorDaFronteira.o_referencial_e_exato
#print axioms Fronteira418.OperadorDaFronteira.passo_positivo
#print axioms Fronteira418.OperadorDaFronteira.passo_nao_negativo
#print axioms Fronteira418.OperadorDaFronteira.passo_menor_que_um
#print axioms Fronteira418.OperadorDaFronteira.passo_no_maximo_um
#print axioms Fronteira418.OperadorDaFronteira.os_atos_da_entropia_pagam
#print axioms Fronteira418.OperadorDaFronteira.o_referencial_nos_atos_da_entropia
#print axioms Fronteira418.OperadorDaFronteira.existe_o_ato
#print axioms Fronteira418.OperadorDaFronteira.o_ato_tem_o_referencial
#print axioms Fronteira418.OperadorDaFronteira.o_referencial_sse
#print axioms Fronteira418.OperadorDaFronteira.antes_do_ato_nao_ha_referencial
#print axioms Fronteira418.OperadorDaFronteira.o_ato_nao_e_o_zero
#print axioms Fronteira418.OperadorDaFronteira.existe_o_omega
#print axioms Fronteira418.OperadorDaFronteira.o_ato_de_identidade
#print axioms Fronteira418.OperadorDaFronteira.o_nome_nao_muda_de_ato
#print axioms Fronteira418.OperadorDaFronteira.na_queda_a_cauda_cresce
#print axioms Fronteira418.OperadorDaFronteira.o_operador_fixa_os_nomes
#print axioms Fronteira418.OperadorDaFronteira.a_leitura_do_operador
#print axioms Fronteira418.OperadorDaFronteira.se_a_dupla_subtrai_nao_ha_eixo
#print axioms Fronteira418.OperadorDaFronteira.os_dois_zeros_e_a_barreira
#print axioms Fronteira418.OperadorDaFronteira.o_poco_nao_e_negativo
#print axioms Fronteira418.OperadorDaFronteira.nos_dois_zeros_ha_eixo
#print axioms Fronteira418.OperadorDaFronteira.a_transformada_do_poco_no_zero
#print axioms Fronteira418.OperadorDaFronteira.a_dupla_do_poco_nao_e_negativa
#print axioms Fronteira418.OperadorDaFronteira.no_chao_fundido_todo_ponto_e_minimo

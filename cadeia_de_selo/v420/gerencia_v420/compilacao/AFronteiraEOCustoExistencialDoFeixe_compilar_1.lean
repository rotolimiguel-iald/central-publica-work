import TGLExt.Fronteira418.AsTresDobras
import TGLExt.Fronteira418.QWEN.ConstantesTGL
import TGLExt.AReferenciaEOCustoGeometrico
import TGLExt.OSeparadorEAsDuasPresencas
import TGLExt.LightIsJ
import TGLExt.AContagemEACarga
import TGLExt.OCustoGeometricoDoZeroAbsoluto
import TGLExt.OResumoEPsiBit
import TGLExt.ODecisorExaustivo
import TGLExt.OQueSeparaDaFronteira
import TGLExt.JonesCountDigit
import TGLExt.IntegralJonesSweep
import TGLExt.ATetelestaiNaTM2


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



/-!
# A ponte da Legendre com a conjugação do psion, e o relógio do operador da fronteira

Leitura usada aqui [ONTO]: a conjugação do psion é o `J` do kernel (`conjJ`, a troca das duas faces do par;
`reflexo`, a dobra em torno do par ligado de `H4`); a leitura do psion é `leituraDe` (a média da dobra);
o módulo é o modular (`Δ`, com `JKJ = −K` para `K = −log Δ`; no par de Bell `Δ = 1`). O relógio do
operador da fronteira (`OOperadorDaFronteira`) é contado em atos do passo `1 − betatgl`.

**A ponte, em teorema.**

1. `conjugada F` (Legendre–Fenchel em `EReal`). ★★ `a_tripla_e_a_conjugada`: `F*** = F*`.
   ★★ `a_dupla_e_idempotente`: `F**** = F**`. `a_dupla_le_por_baixo`: `F** ≤ F`.
   `a_dupla_fixa_so_a_imagem`: `F** = F` se e só se `F` é uma conjugada; nessa imagem a conjugada é
   involução. A dupla é uma LEITURA: idempotente, por baixo, fixa a imagem da conjugação.
   ★★ `a_dupla_e_a_leitura_da_conjugacao`: lado a lado com o psion em `H4`, onde a leitura é idempotente
   e é a média da dobra, e a dobra é involução.
2. ★★ `a_legendre_espelha_o_eixo`: para toda `L`, `p` é eixo de `L` em `v` se e só se `v` é eixo de
   `L*` em `p` e a dupla nada subtrai em `v`. A Legendre troca as faces `(v, p) ↦ (p, v)`: é o `conjJ`
   do kernel (`o_J_troca_o_par`), onde há eixo.
3. O módulo: `formaDoModulo a v = a·v²/2`. ★★ `a_legendre_inverte_o_modulo`: `L_a* = L_{1/a}`.
   ★★ `a_legendre_inverte_o_modulo_como_o_J_inverte_K`: no logaritmo do módulo a Legendre troca o sinal,
   como `JKJ = −K` (`JKJ_eq_neg_K`). ★★ `a_unica_lagrangiana_autoconjugada`: `L* = L` se e só se
   `L = L_1`. ★★ `o_contato_do_modulo_um_e_o_invariante_de_J`: o eixo de `L_1` é exatamente o invariante
   de `J` (a diagonal `v = p`). ★★ `o_modulo_um_e_o_do_par_de_bell`: o ponto fixo da Legendre tem
   módulo um, `log 1 = 0`, o mesmo `Δ = 1` do par de Bell (`o_modular_e_trivial`), pesos `½`.

**Parede da ponte.** ★★ `a_dupla_nao_e_o_J_duas_vezes`: `J∘J = 1` e a dobra do psion volta a si
(`M(MρM)M = ρ`), enquanto a dupla Legendre do poço não devolve a barreira (`L**(0) = 0 ≠ 1 = L(0)`).
A dupla não é a conjugação aplicada duas vezes: é a LEITURA da conjugação. A identificação de `L*` com o
`J` de Tomita de um estado de `H4` que não seja o par de Bell não está tipada aqui.

**O relógio, em teorema.**

4. ★★ `o_relogio_de_bell_e_o_passo_da_fita`: no par de Bell o resíduo depois de `k` atos é
   `(1 − betatgl)ᵏ`, o mesmo peso que a fita dá à palavra que viola uma cláusula.
5. ★★ `o_piso_de_bell_nao_tem_relogio`: o piso de Bell (a leitura no par) não chega em ato finito, é o
   limite, e nele nenhum ato move nada. `o_piso_da_fita_nao_e_tocado`: na fita, o feixe nunca toca o
   número de Nomes se alguma palavra paga.
6. `relogioDoPiso n c`: o primeiro ato com `2ⁿ(1 − betatgl)ᵏ < betatgl`, o peso da sonda.
   ★★ `o_relogio_do_piso_decide`: desse ato em diante, em toda fórmula, há Nome se e só se o pagamento
   desce de betatgl. `o_relogio_do_piso_vem_depois_do_ato`: ele não vem antes do ato da fronteira.
   ★★ `o_relogio_do_piso_e_linear`: ele vem no máximo em `atosDaEntropia (n + folga)`, com a folga
   `⌈log₂(1/betatgl)⌉` fixa em `n`.
7. ★★ `o_relogio_do_operador`: tudo junto. O piso é assintótico e não tem relógio; o relógio do operador
   é o primeiro ato em que a distância ao piso cai abaixo da folga (o um, para a identidade; betatgl,
   para a sonda), e esse ato é linear em `n`.

**Parede do relógio.** ★★ `o_relogio_na_fita_e_a_fronteira`: com relógio polinomial na máquina de fita,
recebendo só a fórmula, é exatamente `AFronteira`. O número de atos é linear; o custo de fita de cada
ato (a soma das 2ⁿ palavras) é o que segue [OPEN].

Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace Fronteira418.PonteDaLegendre

open TGLExt.TraducaoTuring TGLExt.ADerivadaNoZeroELocal
open TGLExt.AMargemEOAcoplamento (feixe razao)
open TGLExt.OGravitonEAImagemDaLeitura (leituraDe a_leitura_pelos_cantos_e_idempotente)
open TGLExt.OParLigadoEOSuperoperadorDeLeitura (reflexo a_leitura_e_a_media_da_dobra
  o_reflexo_e_involucao)
open TGLExt.AResolucaoDoPsibitEmH4 (Ppar Ppar_idempotente Ppar_autoadjunto)
open Fronteira418.OperadorDaFronteira

variable {n : ℕ}

/-! ## 1. A conjugada: a dupla é uma leitura -/

/-- A conjugada (Legendre–Fenchel) de uma função a valores em `EReal`. -/
noncomputable def conjugada (F : ℝ → EReal) (p : ℝ) : EReal :=
  ⨆ v : ℝ, ((p * v : ℝ) : EReal) - F v

/-- A Legendre da Lagrangiana é a conjugada. -/
theorem a_legendre_e_a_conjugada (L : ℝ → ℝ) :
    legendre L = conjugada (fun v => ((L v : ℝ) : EReal)) := by
  funext p
  unfold legendre conjugada
  exact iSup_congr fun v => EReal.coe_sub _ _

/-- A dupla Legendre é a conjugada da conjugada. -/
theorem a_dupla_e_a_conjugada_da_conjugada (L : ℝ → ℝ) :
    duplaLegendre L = conjugada (conjugada (fun v => ((L v : ℝ) : EReal))) := by
  funext v
  unfold duplaLegendre
  rw [a_legendre_e_a_conjugada]
  refine iSup_congr fun p => ?_
  rw [mul_comm p v]

/-- A conjugada inverte a ordem. -/
theorem a_conjugada_inverte_a_ordem {F G : ℝ → EReal} (h : ∀ v, F v ≤ G v) (p : ℝ) :
    conjugada G p ≤ conjugada F p :=
  iSup_mono fun v => EReal.sub_le_sub le_rfl (h v)

/-- `x − (x − y) ≤ y` em `EReal`, para `x` real. -/
theorem sub_sub_le (x : ℝ) (y : EReal) : (x : EReal) - ((x : EReal) - y) ≤ y := by
  induction y with
  | bot => exact le_of_eq (by rw [EReal.coe_sub_bot, EReal.sub_top])
  | coe y =>
    rw [← EReal.coe_sub, ← EReal.coe_sub]
    exact EReal.coe_le_coe_iff.mpr (by linarith)
  | top => exact le_top

/-- ★ **A DUPLA LÊ POR BAIXO.** `F** ≤ F`. -/
theorem a_dupla_le_por_baixo (F : ℝ → EReal) (v : ℝ) : conjugada (conjugada F) v ≤ F v := by
  show (⨆ p : ℝ, ((v * p : ℝ) : EReal) - conjugada F p) ≤ F v
  refine iSup_le fun p => ?_
  have h : ((p * v : ℝ) : EReal) - F v ≤ conjugada F p :=
    le_iSup (fun w : ℝ => ((p * w : ℝ) : EReal) - F w) v
  calc ((v * p : ℝ) : EReal) - conjugada F p
      ≤ ((v * p : ℝ) : EReal) - (((p * v : ℝ) : EReal) - F v) := EReal.sub_le_sub le_rfl h
    _ = ((p * v : ℝ) : EReal) - (((p * v : ℝ) : EReal) - F v) := by rw [mul_comm v p]
    _ ≤ F v := sub_sub_le (p * v) (F v)

/-- ★★ **A TRIPLA É A CONJUGADA.** `F*** = F*`. -/
theorem a_tripla_e_a_conjugada (F : ℝ → EReal) :
    conjugada (conjugada (conjugada F)) = conjugada F := by
  funext p
  exact le_antisymm (a_dupla_le_por_baixo (conjugada F) p)
    (a_conjugada_inverte_a_ordem (a_dupla_le_por_baixo F) p)

/-- ★★ **A DUPLA É IDEMPOTENTE.** Ler duas vezes é ler uma: `F**** = F**`. -/
theorem a_dupla_e_idempotente (F : ℝ → EReal) :
    conjugada (conjugada (conjugada (conjugada F))) = conjugada (conjugada F) := by
  rw [a_tripla_e_a_conjugada F]

/-- ★ A dupla fixa exatamente a imagem da conjugada; nessa imagem a conjugada é involução. -/
theorem a_dupla_fixa_so_a_imagem (F : ℝ → EReal) :
    conjugada (conjugada F) = F ↔ ∃ G : ℝ → EReal, F = conjugada G := by
  constructor
  · intro h
    exact ⟨conjugada F, h.symm⟩
  · rintro ⟨G, rfl⟩
    exact a_tripla_e_a_conjugada G

/-- ★ Na Lagrangiana: a dupla Legendre é uma leitura (idempotente e por baixo). -/
theorem a_dupla_legendre_e_uma_leitura (L : ℝ → ℝ) :
    conjugada (conjugada (duplaLegendre L)) = duplaLegendre L ∧
      ∀ v, duplaLegendre L v ≤ L v := by
  refine ⟨?_, a_dupla_legendre_nada_acrescenta L⟩
  rw [a_dupla_e_a_conjugada_da_conjugada]
  exact a_dupla_e_idempotente _

/-- ★★ **A DUPLA É A LEITURA DA CONJUGAÇÃO.** Do lado da Lagrangiana: a dupla é idempotente, lê por baixo
e fixa só a imagem da conjugada. Do lado do psion, no par ligado de `H4`: a leitura é idempotente e é a
média da dobra, e a dobra é involução. -/
theorem a_dupla_e_a_leitura_da_conjugacao :
    (∀ F : ℝ → EReal,
        conjugada (conjugada (conjugada (conjugada F))) = conjugada (conjugada F) ∧
        (∀ v, conjugada (conjugada F) v ≤ F v) ∧
        (conjugada (conjugada F) = F ↔ ∃ G : ℝ → EReal, F = conjugada G)) ∧
      (∀ ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ,
        leituraDe Ppar (leituraDe Ppar ρ) = leituraDe Ppar ρ ∧
        leituraDe Ppar ρ = (1 / 2 : ℂ) • (ρ + reflexo Ppar * ρ * reflexo Ppar)) ∧
      reflexo Ppar * reflexo Ppar = 1 :=
  ⟨fun F => ⟨a_dupla_e_idempotente F, a_dupla_le_por_baixo F, a_dupla_fixa_so_a_imagem F⟩,
    fun ρ => ⟨a_leitura_pelos_cantos_e_idempotente Ppar Ppar_idempotente ρ,
      a_leitura_e_a_media_da_dobra Ppar ρ⟩,
    o_reflexo_e_involucao Ppar Ppar_idempotente⟩

/-! ## 2. O eixo e o espelho -/

/-- O eixo da conjugada em `p`: `L*` é finita em `p` e `v` apoia `L*` em `p`. -/
def EixoDaConjugada (L : ℝ → ℝ) (p v : ℝ) : Prop :=
  ∃ c : ℝ, legendre L p = (c : EReal) ∧ ∀ q : ℝ, ((c + v * (q - p) : ℝ) : EReal) ≤ legendre L q

/-- ★★ **A LEGENDRE ESPELHA O EIXO.** `p` é eixo de `L` em `v` se e só se `v` é eixo de `L*` em `p` e
a dupla nada subtrai em `v`. -/
theorem a_legendre_espelha_o_eixo (L : ℝ → ℝ) (v p : ℝ) :
    Eixo L v p ↔ EixoDaConjugada L p v ∧ duplaLegendre L v = L v := by
  constructor
  · intro h
    have hleg : legendre L p = ((p * v - L v : ℝ) : EReal) := by
      apply le_antisymm
      · unfold legendre
        refine iSup_le fun w => EReal.coe_le_coe_iff.mpr ?_
        have hw := h w
        linarith
      · exact le_iSup (fun w : ℝ => ((p * w - L w : ℝ) : EReal)) v
    refine ⟨⟨p * v - L v, hleg, fun q => ?_⟩, com_o_eixo_nada_se_perde L v p h⟩
    calc ((p * v - L v + v * (q - p) : ℝ) : EReal) = ((q * v - L v : ℝ) : EReal) := by
          congr 1
          ring
      _ ≤ legendre L q := le_iSup (fun w : ℝ => ((q * w - L w : ℝ) : EReal)) v
  · rintro ⟨⟨c, hc, hsub⟩, hd⟩
    intro w
    have h1 : ((L v : ℝ) : EReal) ≤ ((p * v - c : ℝ) : EReal) := by
      rw [← hd]
      unfold duplaLegendre
      refine iSup_le fun q => ?_
      calc ((q * v : ℝ) : EReal) - legendre L q
          ≤ ((q * v : ℝ) : EReal) - ((c + v * (q - p) : ℝ) : EReal) :=
            EReal.sub_le_sub le_rfl (hsub q)
        _ = ((q * v - (c + v * (q - p)) : ℝ) : EReal) := (EReal.coe_sub _ _).symm
        _ = ((p * v - c : ℝ) : EReal) := by
            congr 1
            ring
    have h2 : ((p * w - L w : ℝ) : EReal) ≤ (c : EReal) := by
      rw [← hc]
      exact le_iSup (fun w : ℝ => ((p * w - L w : ℝ) : EReal)) w
    have h1' := EReal.coe_le_coe_iff.mp h1
    have h2' := EReal.coe_le_coe_iff.mp h2
    linarith

/-- O par `(v, p)` na face finita do kernel. -/
def par (v p : ℝ) : (Fin 1 → ℝ) × (Fin 1 → ℝ) := (fun _ => v, fun _ => p)

/-- O `J` do kernel troca as faces do par. -/
theorem o_J_troca_o_par (v p : ℝ) : TGLExt.conjJ (par v p) = par p v := rfl

/-! ## 3. O módulo: a Legendre é o `J` -/

/-- A Lagrangiana quadrática de módulo `a`. -/
noncomputable def formaDoModulo (a : ℝ) (v : ℝ) : ℝ := a * v ^ 2 / 2

/-- ★★ **A LEGENDRE INVERTE O MÓDULO.** `L_a* = L_{1/a}`. -/
theorem a_legendre_inverte_o_modulo (a : ℝ) (ha : 0 < a) (p : ℝ) :
    legendre (formaDoModulo a) p = ((formaDoModulo a⁻¹ p : ℝ) : EReal) := by
  have hinv : a * a⁻¹ = 1 := mul_inv_cancel₀ ha.ne'
  apply le_antisymm
  · refine iSup_le fun v => EReal.coe_le_coe_iff.mpr ?_
    unfold formaDoModulo
    have key : a⁻¹ * p ^ 2 / 2 - (p * v - a * v ^ 2 / 2) = (a * v - p) ^ 2 * a⁻¹ / 2 := by
      linear_combination (p * v - a * v ^ 2 / 2) * hinv
    have hpos : 0 ≤ (a * v - p) ^ 2 * a⁻¹ / 2 :=
      div_nonneg (mul_nonneg (sq_nonneg _) (inv_nonneg.mpr ha.le)) (by norm_num)
    linarith
  · calc ((formaDoModulo a⁻¹ p : ℝ) : EReal)
        = ((p * (a⁻¹ * p) - formaDoModulo a (a⁻¹ * p) : ℝ) : EReal) := by
          congr 1
          unfold formaDoModulo
          linear_combination (a⁻¹ * p ^ 2 / 2) * hinv
      _ ≤ legendre (formaDoModulo a) p :=
          le_iSup (fun v : ℝ => ((p * v - formaDoModulo a v : ℝ) : EReal)) (a⁻¹ * p)

/-- O módulo um é ponto fixo da Legendre. -/
theorem o_modulo_um_e_o_ponto_fixo (p : ℝ) :
    legendre (formaDoModulo 1) p = ((formaDoModulo 1 p : ℝ) : EReal) := by
  rw [a_legendre_inverte_o_modulo 1 one_pos, inv_one]

/-- A Legendre inverte a ordem das Lagrangianas. -/
theorem a_legendre_e_antitona {G L : ℝ → ℝ} (h : ∀ v, G v ≤ L v) (p : ℝ) :
    legendre L p ≤ legendre G p :=
  iSup_mono fun v => EReal.coe_le_coe_iff.mpr (by linarith [h v])

/-- ★★ **A ÚNICA LAGRANGIANA AUTOCONJUGADA É A DE MÓDULO UM.** -/
theorem a_unica_lagrangiana_autoconjugada (L : ℝ → ℝ) :
    (∀ p, legendre L p = ((L p : ℝ) : EReal)) ↔ L = formaDoModulo 1 := by
  constructor
  · intro h
    have hge : ∀ v, formaDoModulo 1 v ≤ L v := by
      intro v
      have h1 : ((v * v - L v : ℝ) : EReal) ≤ legendre L v :=
        le_iSup (fun w : ℝ => ((v * w - L w : ℝ) : EReal)) v
      rw [h v] at h1
      have h2 := EReal.coe_le_coe_iff.mp h1
      have e : formaDoModulo 1 v = v * v / 2 := by
        unfold formaDoModulo
        ring
      rw [e]
      linarith
    funext v
    refine le_antisymm ?_ (hge v)
    have h3 := a_legendre_e_antitona hge v
    rw [h v, a_legendre_inverte_o_modulo 1 one_pos, inv_one] at h3
    exact EReal.coe_le_coe_iff.mp h3
  · rintro rfl p
    exact o_modulo_um_e_o_ponto_fixo p

/-- O eixo da Lagrangiana de módulo `a` em `v` é o momento `a·v`. -/
theorem o_eixo_do_modulo (a : ℝ) (ha : 0 < a) (v p : ℝ) :
    Eixo (formaDoModulo a) v p ↔ p = a * v := by
  have hinv : a * a⁻¹ = 1 := mul_inv_cancel₀ ha.ne'
  constructor
  · intro h
    have hw := h (v + (p - a * v) * a⁻¹)
    unfold formaDoModulo at hw
    have key : a * (v + (p - a * v) * a⁻¹) ^ 2 / 2
        - (a * v ^ 2 / 2 + p * (v + (p - a * v) * a⁻¹ - v))
        = -((p - a * v) ^ 2 * a⁻¹ / 2) := by
      linear_combination ((p - a * v) ^ 2 * a⁻¹ / 2) * hinv
    have hpos : 0 < a⁻¹ := inv_pos.mpr ha
    have hsq : (p - a * v) ^ 2 * a⁻¹ ≤ 0 := by linarith
    have hsq' : (p - a * v) ^ 2 ≤ 0 := by
      by_contra hc
      push Not at hc
      have := mul_pos hc hpos
      linarith
    have h0 : p - a * v = 0 :=
      (pow_eq_zero_iff two_ne_zero).mp (le_antisymm hsq' (sq_nonneg _))
    linarith
  · intro hp w
    subst hp
    unfold formaDoModulo
    nlinarith [mul_nonneg ha.le (sq_nonneg (w - v))]

/-- ★ No módulo, a Legendre leva o eixo de `L_a` no eixo de `L_{1/a}` com as faces trocadas. -/
theorem a_legendre_espelha_o_eixo_do_modulo (a : ℝ) (ha : 0 < a) (v p : ℝ) :
    Eixo (formaDoModulo a) v p ↔ Eixo (formaDoModulo a⁻¹) p v := by
  rw [o_eixo_do_modulo a ha, o_eixo_do_modulo a⁻¹ (inv_pos.mpr ha)]
  constructor
  · intro h
    rw [h, ← mul_assoc, inv_mul_cancel₀ ha.ne', one_mul]
  · intro h
    rw [h, ← mul_assoc, mul_inv_cancel₀ ha.ne', one_mul]

/-- ★★ **O CONTATO DO MÓDULO UM É O INVARIANTE DE J.** O eixo da Lagrangiana autoconjugada é exatamente
o que o `J` do kernel deixa fixo: a diagonal `v = p`. -/
theorem o_contato_do_modulo_um_e_o_invariante_de_J (v p : ℝ) :
    Eixo (formaDoModulo 1) v p ↔ TGLExt.conjJ (par v p) = par v p := by
  rw [o_eixo_do_modulo 1 one_pos, one_mul, TGLExt.J_invariant_iff_diagonal]
  constructor
  · intro h
    subst h
    rfl
  · intro h
    exact (congrFun h 0).symm

/-- ★★ **A LEGENDRE INVERTE O MÓDULO COMO O J INVERTE K.** No logaritmo do módulo a Legendre troca o
sinal, e o `J` do kernel troca o sinal de `K`. -/
theorem a_legendre_inverte_o_modulo_como_o_J_inverte_K (a : ℝ) (ha : 0 < a) :
    (∀ p, legendre (formaDoModulo a) p = ((formaDoModulo a⁻¹ p : ℝ) : EReal)) ∧
      Real.log a⁻¹ = -Real.log a ∧
      ∀ q : (Fin 1 → ℝ) × (Fin 1 → ℝ),
        TGLExt.conjJ (TGLExt.pairK (fun _ => Real.log a) (TGLExt.conjJ q)) =
          -(TGLExt.pairK (fun _ => Real.log a) q) :=
  ⟨a_legendre_inverte_o_modulo a ha, Real.log_inv a, fun q => TGLExt.JKJ_eq_neg_K _ q⟩

/-- ★★ **O MÓDULO UM É O DO PAR DE BELL.** O ponto fixo da Legendre é a Lagrangiana de módulo um
(`log 1 = 0`); no par de Bell o modular é trivial (`Δ = 1`) e os pesos são `½`. -/
theorem o_modulo_um_e_o_do_par_de_bell :
    (∀ L : ℝ → ℝ, (∀ p, legendre L p = ((L p : ℝ) : EReal)) ↔ L = formaDoModulo 1) ∧
      Real.log 1 = 0 ∧
      (∀ a : TGLExt.OJDeTomitaNoVetorDeBell.M2,
        ‖TGLExt.OJDeTomitaNoVetorDeBell.esq a.conjTranspose TGLExt.OJDeTomitaNoVetorDeBell.Ω‖ =
          ‖TGLExt.OJDeTomitaNoVetorDeBell.esq a TGLExt.OJDeTomitaNoVetorDeBell.Ω‖) ∧
      TGLExt.ABaseDeBellEmH4.r * TGLExt.ABaseDeBellEmH4.r = 1 / 2 :=
  ⟨a_unica_lagrangiana_autoconjugada, Real.log_one,
    TGLExt.OJDeTomitaNoVetorDeBell.o_modular_e_trivial, TGLExt.ABaseDeBellEmH4.r_mul_r⟩

/-! ## 4. Parede da ponte -/

/-- ★★ **PAREDE: A DUPLA NÃO É O J DUAS VEZES.** O `J` do kernel e a dobra do psion voltam a si; a dupla
Legendre do poço não devolve a barreira. -/
theorem a_dupla_nao_e_o_J_duas_vezes :
    (∀ q : (Fin 1 → ℝ) × (Fin 1 → ℝ), TGLExt.conjJ (TGLExt.conjJ q) = q) ∧
      (∀ ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ,
        reflexo Ppar * (reflexo Ppar * ρ * reflexo Ppar) * reflexo Ppar = ρ) ∧
      duplaLegendre pocoDuplo 0 ≠ ((pocoDuplo 0 : ℝ) : EReal) := by
  refine ⟨TGLExt.J_squared_is_one, fun ρ => ?_, ?_⟩
  · have h := o_reflexo_e_involucao Ppar Ppar_idempotente
    calc reflexo Ppar * (reflexo Ppar * ρ * reflexo Ppar) * reflexo Ppar
        = (reflexo Ppar * reflexo Ppar) * ρ * (reflexo Ppar * reflexo Ppar) := by
          simp only [Matrix.mul_assoc]
      _ = ρ := by rw [h, Matrix.one_mul, Matrix.mul_one]
  · rw [a_dupla_legendre_funde_os_dois_zeros 0 (by norm_num) (by norm_num),
      os_dois_zeros_e_a_barreira.2.2]
    exact (EReal.coe_pos.mpr one_pos).ne

/-! ## 5. O relógio do operador: o piso assintótico -/

/-- ★★ **O RELÓGIO DE BELL E O PASSO DA FITA TÊM A MESMA UNIDADE.** No par de Bell o resíduo depois de
`k` atos é `(1 − betatgl)ᵏ`; na fita esse é o peso da palavra que viola uma cláusula. -/
theorem o_relogio_de_bell_e_o_passo_da_fita (c : TGLExt.TGLCoupling)
    (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) (k : ℕ) :
    (TGLExt.OSeparadorEAsDuasPresencas.passo Ppar (QWEN.betatgl c))^[k] ρ
        = leituraDe Ppar ρ + ((passo c ^ k : ℝ) : ℂ) • (ρ - leituraDe Ppar ρ) ∧
      ∀ (φ : CNF n) (x : Fin n → Bool), custoCNF φ x = 1 →
        TresDobras.peso φ (passo c) k x = passo c ^ k :=
  ⟨TGLExt.OSeparadorEAsDuasPresencas.o_passo_iterado Ppar Ppar_idempotente Ppar_autoadjunto _
      c.beta_pos.le ρ k,
    fun φ x h => by
      unfold TresDobras.peso
      rw [h, mul_one]⟩

/-- ★★ **O PISO DE BELL NÃO TEM RELÓGIO.** A leitura no par não chega em ato finito, é o limite, e nela
nenhum ato move nada. -/
theorem o_piso_de_bell_nao_tem_relogio (c : TGLExt.TGLCoupling)
    (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) (hρ : leituraDe Ppar ρ ≠ ρ) :
    (∀ k : ℕ, (TGLExt.OSeparadorEAsDuasPresencas.passo Ppar (QWEN.betatgl c))^[k] ρ ≠
        leituraDe Ppar ρ) ∧
      (∀ p q, Filter.Tendsto
        (fun k : ℕ => ((TGLExt.OSeparadorEAsDuasPresencas.passo Ppar (QWEN.betatgl c))^[k] ρ) p q)
        Filter.atTop (nhds (leituraDe Ppar ρ p q))) ∧
      (∀ k : ℕ, (TGLExt.OSeparadorEAsDuasPresencas.passo Ppar (QWEN.betatgl c))^[k]
        (leituraDe Ppar ρ) = leituraDe Ppar ρ) :=
  TGLExt.OSeparadorEAsDuasPresencas.as_duas_presencas_no_par _ c.beta_pos c.beta_lt_one ρ hρ

/-- ★ **O PISO DA FITA NÃO É TOCADO.** Se alguma palavra paga, em nenhum ato o feixe chega ao número de
Nomes. -/
theorem o_piso_da_fita_nao_e_tocado (c : TGLExt.TGLCoupling) (φ : CNF n) (x : Fin n → Bool)
    (hx : custoCNF φ x ≠ 0) (k : ℕ) : (nomes φ : ℝ) < feixe φ (passo c) k := by
  have h0 := passo_positivo c
  unfold feixe nomes
  rw [Nat.cast_sum]
  refine Finset.sum_lt_sum (fun y _ => ?_) ⟨x, Finset.mem_univ x, ?_⟩
  · by_cases h : custoCNF φ y = 0
    · simp [h]
    · rw [if_neg h, Nat.cast_zero]
      exact (pow_pos h0 _).le
  · rw [if_neg hx, Nat.cast_zero]
    exact pow_pos h0 _

section Relogio

open Classical

theorem existe_o_relogio_do_piso (c : TGLExt.TGLCoupling) :
    ∃ k : ℕ, (2 : ℝ) ^ n * passo c ^ k < QWEN.betatgl c := by
  have hb : 0 < QWEN.betatgl c := c.beta_pos
  have h2 : (0 : ℝ) < 2 ^ n := by positivity
  obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one (div_pos hb h2) (passo_menor_que_um c)
  refine ⟨k, ?_⟩
  rw [lt_div_iff₀ h2] at hk
  linarith

/-- **O relógio do piso**: o primeiro ato em que a cauda do feixe, `2ⁿ(1 − betatgl)ᵏ`, cai abaixo de
betatgl, o peso da sonda. -/
noncomputable def relogioDoPiso (n : ℕ) (c : TGLExt.TGLCoupling) : ℕ :=
  Nat.find (existe_o_relogio_do_piso (n := n) c)

theorem o_relogio_do_piso_paga (c : TGLExt.TGLCoupling) :
    (2 : ℝ) ^ n * passo c ^ relogioDoPiso n c < QWEN.betatgl c :=
  Nat.find_spec (existe_o_relogio_do_piso c)

theorem depois_do_relogio_paga (c : TGLExt.TGLCoupling) {k : ℕ} (hk : relogioDoPiso n c ≤ k) :
    (2 : ℝ) ^ n * passo c ^ k < QWEN.betatgl c :=
  lt_of_le_of_lt (mul_le_mul_of_nonneg_left
    (pow_le_pow_of_le_one (passo_nao_negativo c) (passo_no_maximo_um c) hk) (by positivity))
    (o_relogio_do_piso_paga c)

/-- ★★ **O RELÓGIO DO PISO DECIDE.** Do relógio do piso em diante, em toda fórmula, há Nome se e só se o
pagamento desce de betatgl. -/
theorem o_relogio_do_piso_decide (c : TGLExt.TGLCoupling) {k : ℕ} (hk : relogioDoPiso n c ≤ k)
    (φ : CNF n) : SAT φ ↔ 1 - razao φ (passo c) k < QWEN.betatgl c := by
  have hp : passo c = 1 - QWEN.betatgl c := rfl
  have h2 := depois_do_relogio_paga c hk
  rw [hp] at h2
  rw [hp]
  constructor
  · intro hs
    have h1 := TGLExt.OCustoGeometricoDoZeroAbsoluto.com_nome_o_pagamento_esfria φ hs
      (QWEN.betatgl c) c.beta_pos c.beta_lt_one k
    linarith
  · intro h
    by_contra hs
    have h1 := TGLExt.OCustoGeometricoDoZeroAbsoluto.sem_nome_o_pagamento_sobrevive φ hs
      (QWEN.betatgl c) c.beta_pos c.beta_lt_one k
    linarith

/-- ★ O relógio do piso não vem antes do ato da fronteira. -/
theorem o_relogio_do_piso_vem_depois_do_ato (c : TGLExt.TGLCoupling) :
    atoDaFronteira n c ≤ relogioDoPiso n c :=
  (o_referencial_sse c _).mp
    ((o_referencial_e_exato (passo_nao_negativo c) (passo_no_maximo_um c) _).mpr
      (lt_trans (o_relogio_do_piso_paga c) c.beta_lt_one))

theorem existe_a_folga (c : TGLExt.TGLCoupling) : ∃ m : ℕ, 1 ≤ (2 : ℝ) ^ m * QWEN.betatgl c := by
  have hb : 0 < QWEN.betatgl c := c.beta_pos
  obtain ⟨m, hm⟩ := pow_unbounded_of_one_lt (QWEN.betatgl c)⁻¹ (by norm_num : (1 : ℝ) < 2)
  refine ⟨m, ?_⟩
  have h := mul_lt_mul_of_pos_right hm hb
  rw [inv_mul_cancel₀ hb.ne'] at h
  exact h.le

/-- A folga do piso: as letras que o peso da sonda custa, `⌈log₂ (1/betatgl)⌉`; não depende de `n`. -/
noncomputable def folgaDoPiso (c : TGLExt.TGLCoupling) : ℕ := Nat.find (existe_a_folga c)

theorem a_folga_paga (c : TGLExt.TGLCoupling) : 1 ≤ (2 : ℝ) ^ folgaDoPiso c * QWEN.betatgl c :=
  Nat.find_spec (existe_a_folga c)

/-- ★★ **O RELÓGIO DO PISO É LINEAR.** Ele vem no máximo nos atos da entropia de `n + folga` letras. -/
theorem o_relogio_do_piso_e_linear (c : TGLExt.TGLCoupling) :
    relogioDoPiso n c ≤ atosDaEntropia (n + folgaDoPiso c) c := by
  apply Nat.find_min' (existe_o_relogio_do_piso c)
  have h1 := (o_referencial_e_exato (n := n + folgaDoPiso c) (passo_nao_negativo c)
    (passo_no_maximo_um c) _).mp (o_referencial_nos_atos_da_entropia c)
  have hf := a_folga_paga c
  rw [pow_add] at h1
  have h2 : (0 : ℝ) < 2 ^ folgaDoPiso c := by positivity
  have e : (2 : ℝ) ^ folgaDoPiso c *
      ((2 : ℝ) ^ n * passo c ^ atosDaEntropia (n + folgaDoPiso c) c)
      < (2 : ℝ) ^ folgaDoPiso c * QWEN.betatgl c := by
    linarith
  exact lt_of_mul_lt_mul_left e h2.le

/-- ★★ **O RELÓGIO DO OPERADOR DA FRONTEIRA.** O piso é assintótico: o feixe tende ao número de Nomes e
não o toca se alguma palavra paga. O relógio é lido dele: o referencial vem no ato da fronteira; do
relógio do piso em diante o pagamento decide contra betatgl, que é o peso que a sonda devolve em toda
leitura; e o relógio do piso vem depois do ato e no máximo nos atos da entropia de `n + folga` letras. -/
theorem o_relogio_do_operador (c : TGLExt.TGLCoupling) :
    (∀ φ : CNF n, Filter.Tendsto (fun k => feixe φ (passo c) k) Filter.atTop
        (nhds (nomes φ : ℝ))) ∧
      (∀ (φ : CNF n) (x : Fin n → Bool), custoCNF φ x ≠ 0 → ∀ k : ℕ,
        (nomes φ : ℝ) < feixe φ (passo c) k) ∧
      (∀ k : ℕ, Referencial n (passo c) k ↔ atoDaFronteira n c ≤ k) ∧
      (∀ k : ℕ, relogioDoPiso n c ≤ k → ∀ φ : CNF n,
        (SAT φ ↔ 1 - razao φ (passo c) k < QWEN.betatgl c)) ∧
      (∀ m : ℕ, (TGLExt.OEcoEOPisoDosVazios.ler^[m + 1]
        (TGLExt.rhoOut (TGLExt.thetaMiguel (QWEN.betatgl c)))).trace = ((QWEN.betatgl c : ℝ) : ℂ)) ∧
      atoDaFronteira n c ≤ relogioDoPiso n c ∧
      relogioDoPiso n c ≤ atosDaEntropia (n + folgaDoPiso c) c :=
  ⟨o_atrator_e_o_numero_de_nomes c, fun φ x hx k => o_piso_da_fita_nao_e_tocado c φ x hx k,
    o_referencial_sse c, fun _ hk φ => o_relogio_do_piso_decide c hk φ,
    fun m => TGLExt.OEcoEOPisoDosVazios.a_sonda_lida_muitas_vezes c.beta_pos.le c.beta_lt_one.le m,
    o_relogio_do_piso_vem_depois_do_ato c, o_relogio_do_piso_e_linear c⟩

end Relogio

/-! ## 6. Parede do relógio -/

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira in
/-- ★★ **PAREDE: O RELÓGIO NA FITA É A FRONTEIRA.** O número de atos é linear; ler cada ato na máquina
de fita com relógio polinomial, recebendo só a fórmula, é exatamente `AFronteira`. -/
theorem o_relogio_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  o_operador_da_fronteira_na_fita_e_a_fronteira

end Fronteira418.PonteDaLegendre

#print axioms Fronteira418.PonteDaLegendre.a_tripla_e_a_conjugada
#print axioms Fronteira418.PonteDaLegendre.a_dupla_e_idempotente
#print axioms Fronteira418.PonteDaLegendre.a_dupla_e_a_leitura_da_conjugacao
#print axioms Fronteira418.PonteDaLegendre.a_legendre_espelha_o_eixo
#print axioms Fronteira418.PonteDaLegendre.a_legendre_inverte_o_modulo
#print axioms Fronteira418.PonteDaLegendre.a_unica_lagrangiana_autoconjugada
#print axioms Fronteira418.PonteDaLegendre.o_contato_do_modulo_um_e_o_invariante_de_J
#print axioms Fronteira418.PonteDaLegendre.a_legendre_inverte_o_modulo_como_o_J_inverte_K
#print axioms Fronteira418.PonteDaLegendre.o_modulo_um_e_o_do_par_de_bell
#print axioms Fronteira418.PonteDaLegendre.a_dupla_nao_e_o_J_duas_vezes
#print axioms Fronteira418.PonteDaLegendre.o_relogio_de_bell_e_o_passo_da_fita
#print axioms Fronteira418.PonteDaLegendre.o_piso_de_bell_nao_tem_relogio
#print axioms Fronteira418.PonteDaLegendre.o_relogio_do_piso_decide
#print axioms Fronteira418.PonteDaLegendre.o_relogio_do_piso_e_linear
#print axioms Fronteira418.PonteDaLegendre.o_relogio_do_operador
#print axioms Fronteira418.PonteDaLegendre.o_relogio_na_fita_e_a_fronteira



set_option autoImplicit false

/-!
# A fronteira é o custo existencial do feixe referencial do Nome

Leitura usada aqui [ONTO]: o **feixe referencial do Nome** é o feixe lido num ato que tem o referencial (a
leitura “o feixe passa de um” distingue, em toda fórmula, o zero modular, onde há Nome, do zero absoluto,
onde não há); a **leitura existencial** é esse bit; a **leitura de identidade** é a parte inteira do feixe;
o **custo existencial** é o que a leitura existencial custa: em atos, a carga das `n` letras (`n·ln 2`, o
logaritmo do número de palavras sobre as quais o “existe” corre), paga em quanta de `−ln(1 − betatgl)`; na
fita, o relógio da máquina que recebe só a fórmula.

O que este módulo prova, para todo acoplamento `c : TGLCoupling`:

**Em atos.**

1. `o_feixe_e_a_soma_lida`: o feixe de passo `r` no ato `k` é a soma lida `Z(s)` no tempo
   `s = k·(−ln r)`. ★★ `o_referencial_e_a_carga_paga`: o ato `k` tem o referencial se e só se a carga das
   `n` letras é menor que `k·(−ln r)`; é o critério de `AContagemEACarga.a_contagem_e_a_carga_para_formulas`
   escrito no feixe.
2. ★★ `o_ato_da_fronteira_e_a_carga_existencial`: o ato da fronteira é a carga em quanta do passo: com
   `a = −ln(1 − betatgl)`, vale `(ato − 1)·a ≤ n·ln 2 < ato·a`.

**Na fita.**

3. ★ `a_leitura_existencial_e_a_resposta`: a leitura existencial do feixe referencial é, em toda fórmula
   crua, a resposta que a fronteira pede (`decideSAT`).
4. ★★ `o_feixe_referencial_existe_na_fita`: a leitura existencial do feixe referencial EXISTE na máquina
   de fita que recebe só a fórmula: a máquina escrita da casa (`oDecisorExaustivo`) a computa, com o
   relógio `2^L·(6L + 4) + 7L + 8`.
5. ★★ `a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`: `AFronteira` vale se e só se essa
   mesma leitura existe na fita com relógio dominado por um polinômio. A existência está provada; a
   fronteira é o custo dela. É `OQueSeparaDaFronteira.a_fronteira_e_o_relogio` com o feixe no tipo: a
   mesma proposição das paredes `…_na_fita_e_a_fronteira`, não um termo a mais.

**A existência e a identidade.**

6. ★ `a_leitura_existencial_tem_margem`: do relógio do piso em diante, o feixe de toda fórmula sem Nome
   fica abaixo de betatgl e o de toda fórmula com Nome não desce de um; quem lê o feixe com erro menor
   que `(1 − betatgl)/2` decide. A leitura existencial não pede o valor exato do feixe.
7. ★ `a_leitura_de_identidade_conta_os_nomes` e ★★ `o_avaliador_exato_le_a_identidade`: a parte inteira
   do feixe referencial é o número de Nomes de `paraCNF f`, e é isso que o registro inteiro do avaliador
   exato (`GoalPNP.IntegralJonesSweep.read`) entrega depois de uma divisão.
   ★ `a_existencia_sai_da_identidade`: a leitura existencial é o teste “a identidade é ao menos um”. O
   avaliador exato lê a identidade, que é mais do que a fronteira pede.
8. ★ `o_passo_meio_tem_o_referencial` e ★★ `o_registro_inteiro_e_o_feixe_de_passo_meio`: o registro
   inteiro do avaliador exato é, exatamente, o feixe de passo um meio lido no ato `n + 1`, na escala
   `2^casas`; e esse ato tem o referencial. O avaliador exato lê um feixe referencial do Nome.

**Pelo corte.**

9. ★ `o_feixe_atravessa_o_corte`: depois de `j` cláusulas lidas, o feixe é a soma, sobre as células do
   corte `OResumoEPsiBit.fronteira φ j` (as letras que ligam o lido ao que falta), das fibras do peso
   lido vezes o peso por ler. As células são `2^(letras do corte)`
   (`OResumoEPsiBit.a_fronteira_tem_duas_elevado_as_celulas`). O corte `fronteira φ j` e a proposição
   `AFronteira` são dois objetos: este item liga o feixe ao primeiro e nada afirma sobre relógio de fita.

**Parede.** Nada aqui habita `AFronteira`. O número de atos é linear em `n`
(`OperadorDaFronteira.o_ato_da_fronteira_e_linear`); o relógio da máquina escrita passa de `2^L`
(`ODecisorExaustivo.o_relogio_passa_de_dois_a_L`); o avaliador exato tem família explícita com `2^k`
folhas em fita de comprimento `k² + 3k + 2` (`GoalPNP.ProjectedReadGrowth.raw_leaf_count`, `tape_length`)
e cota geral `2^sobreposições` (`GoalPNP.ProjectedJonesRead.leaves_le`); há fórmula cujo corte é o
universo das letras (`OResumoEPsiBit.a_parede_de_todas_as_variaveis`). Contar os Nomes de uma fórmula é
#P-completo [KNOWN, Valiant 1979]; decidir não exige contar. `AFronteira` segue [OPEN].

Sem sorry, sem axiom.
-/

namespace TGLExt.AFronteiraEOCustoExistencialDoFeixe

open TGLExt.TraducaoTuring TGLExt.ADerivadaNoZeroELocal
open TGLExt.AMargemEOAcoplamento (feixe)
open TGLExt.AContagemEACarga (carga a_carga_de_n_variaveis a_contagem_e_a_carga_para_formulas)
open TGLExt.OResumoEPsiBit (fronteira leituraDaFronteira pesoDas a_leitura_pela_fronteira_e_exata)
open TGLExt.APonteAoTM2 TGLExt.PonteCookLevin TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OQueSeparaDaFronteira
open Fronteira418.OperadorDaFronteira
open Fronteira418.PonteDaLegendre (relogioDoPiso depois_do_relogio_paga)

variable {n : ℕ}

/-! ## 1. Em atos: o custo existencial é a carga das letras -/

/-- O feixe de passo `r` no ato `k` é a soma lida no tempo `k·(−ln r)`. -/
theorem o_feixe_e_a_soma_lida {r : ℝ} (h0 : 0 < r) (φ : CNF n) (k : ℕ) :
    feixe φ r k = particao (custoCNF φ) ((k : ℝ) * (-Real.log r)) := by
  unfold feixe particao
  apply Finset.sum_congr rfl
  intro x _
  rw [TGLExt.OCustoGeometricoDoZeroAbsoluto.a_temperatura_do_passo r h0, neg_mul]

/-- ★★ **O REFERENCIAL É A CARGA PAGA.** O ato `k` tem o referencial se e só se a carga das `n` letras é
menor que `k·(−ln r)`. -/
theorem o_referencial_e_a_carga_paga {r : ℝ} (h0 : 0 < r) (k : ℕ) :
    Referencial n r k ↔ carga (Fin n → Bool) < (k : ℝ) * (-Real.log r) := by
  rw [a_carga_de_n_variaveis]
  refine Iff.trans ?_ (a_contagem_e_a_carga_para_formulas n ((k : ℝ) * (-Real.log r)))
  unfold Referencial
  constructor
  · intro h φ
    rw [← o_feixe_e_a_soma_lida h0]
    exact (h φ).symm
  · intro h φ
    rw [o_feixe_e_a_soma_lida h0]
    exact (h φ).symm

/-- ★★ **O ATO DA FRONTEIRA É A CARGA EXISTENCIAL, EM QUANTA DO PASSO.** Com `a = −ln(1 − betatgl)`, o ato
da fronteira é o único ato com `(ato − 1)·a ≤ n·ln 2 < ato·a`. -/
theorem o_ato_da_fronteira_e_a_carga_existencial (c : TGLExt.TGLCoupling) :
    ((atoDaFronteira n c - 1 : ℕ) : ℝ) * (-Real.log (passo c)) ≤ carga (Fin n → Bool) ∧
      carga (Fin n → Bool) < (atoDaFronteira n c : ℝ) * (-Real.log (passo c)) := by
  have h1 : 1 ≤ atoDaFronteira n c := o_ato_nao_e_o_zero c
  have hn : ¬ Referencial n (passo c) (atoDaFronteira n c - 1) :=
    antes_do_ato_nao_ha_referencial c (by omega)
  rw [o_referencial_e_a_carga_paga (passo_positivo c)] at hn
  exact ⟨not_lt.mp hn,
    (o_referencial_e_a_carga_paga (passo_positivo c) _).mp (o_ato_tem_o_referencial c)⟩

/-! ## 2. O feixe referencial e as suas duas leituras -/

/-- O feixe referencial do Nome na fórmula crua: o feixe lido no ato da fronteira. -/
noncomputable def feixeReferencial (c : TGLExt.TGLCoupling) (f : FormulaCrua) : ℝ :=
  feixe (paraCNF f) (passo c) (atoDaFronteira (nomesDaFita f) c)

open Classical in
/-- A leitura existencial do feixe referencial: “o feixe passa de um”. -/
noncomputable def leituraExistencial (c : TGLExt.TGLCoupling) (f : FormulaCrua) : Bool :=
  decide (1 ≤ feixeReferencial c f)

/-- A leitura de identidade do feixe referencial: a parte inteira do feixe. -/
noncomputable def leituraDeIdentidade (c : TGLExt.TGLCoupling) (f : FormulaCrua) : ℕ :=
  ⌊feixeReferencial c f⌋₊

/-- O feixe referencial passa de um se e só se a fórmula crua é satisfazível. -/
theorem o_feixe_referencial_passa_de_um_sse (c : TGLExt.TGLCoupling) (f : FormulaCrua) :
    1 ≤ feixeReferencial c f ↔ satisfazivel f := by
  rw [TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru, sat_cru_sse_sat]
  exact o_ato_tem_o_referencial c (paraCNF f)

/-- ★ **A LEITURA EXISTENCIAL É A RESPOSTA.** Em toda fórmula crua, a leitura existencial do feixe
referencial é a resposta que a fronteira pede. -/
theorem a_leitura_existencial_e_a_resposta (c : TGLExt.TGLCoupling) :
    leituraExistencial c = decideSAT := by
  funext f
  apply Bool.eq_iff_iff.mpr
  simp only [leituraExistencial, decideSAT, decide_eq_true_eq]
  exact o_feixe_referencial_passa_de_um_sse c f

/-! ## 3. Na fita: a existência e o custo -/

/-- ★★ **O FEIXE REFERENCIAL EXISTE NA FITA.** A máquina escrita da casa computa, recebendo só a fórmula,
a leitura existencial do feixe referencial; o relógio dela é `2^L·(6L + 4) + 7L + 8`. -/
theorem o_feixe_referencial_existe_na_fita (c : TGLExt.TGLCoupling) :
    ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida (leituraExistencial c),
      ∀ L : ℕ, h.time L = 2 ^ L * (6 * L + 4) + 7 * L + 8 := by
  rw [a_leitura_existencial_e_a_resposta c]
  exact ⟨TGLExt.ODecisorExaustivo.oDecisorExaustivo, TGLExt.ODecisorExaustivo.o_relogio_do_decisor⟩

/-- ★★ **A FRONTEIRA É O CUSTO EXISTENCIAL DO FEIXE REFERENCIAL DO NOME.** `AFronteira` vale se e só se a
leitura existencial do feixe referencial existe na máquina de fita, recebendo só a fórmula, com relógio
dominado por um polinômio. -/
theorem a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome (c : TGLExt.TGLCoupling) :
    AFronteira ↔
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida (leituraExistencial c),
        RelogioPolinomial h.time := by
  rw [a_leitura_existencial_e_a_resposta c]
  exact a_fronteira_e_o_relogio

/-! ## 4. A margem: a leitura existencial não pede o valor exato -/

/-- ★ **A LEITURA EXISTENCIAL TEM MARGEM.** Do relógio do piso em diante, o feixe de toda fórmula sem Nome
fica abaixo de betatgl e o de toda fórmula com Nome não desce de um: quem lê o feixe com erro menor que
`(1 − betatgl)/2` decide. -/
theorem a_leitura_existencial_tem_margem (c : TGLExt.TGLCoupling) {k : ℕ}
    (hk : relogioDoPiso n c ≤ k) (φ : CNF n) (z : ℝ)
    (h : |z - feixe φ (passo c) k| < (1 - Fronteira418.QWEN.betatgl c) / 2) :
    SAT φ ↔ (1 + Fronteira418.QWEN.betatgl c) / 2 < z := by
  obtain ⟨lo, hi⟩ := abs_lt.mp h
  have cauda := depois_do_relogio_paga c hk
  obtain ⟨_, ph⟩ := TGLExt.OProjetorNosNomes.o_passo_converge_ao_projetor φ (passo c)
    (passo_nao_negativo c) (passo_no_maximo_um c) k
  constructor
  · intro hs
    have h1 : 1 ≤ feixe φ (passo c) k := o_nome_guarda_o_um φ (passo c) (passo_nao_negativo c) k hs
    linarith
  · intro hz
    by_contra hn
    have h0 : nomes φ = 0 := by
      have := mt (ha_nome_sse_nomes φ).mpr hn
      omega
    rw [h0, Nat.cast_zero, zero_add] at ph
    linarith

/-! ## 5. A identidade lê mais que a existência -/

/-- ★ A leitura de identidade do feixe referencial é o número de Nomes de `paraCNF f`. -/
theorem a_leitura_de_identidade_conta_os_nomes (c : TGLExt.TGLCoupling) (f : FormulaCrua) :
    leituraDeIdentidade c f = nomes (paraCNF f) := by
  unfold leituraDeIdentidade feixeReferencial
  exact (o_ato_de_identidade (n := nomesDaFita f) c (atoDaFronteira (nomesDaFita f) c)).mpr le_rfl
    (paraCNF f)

/-- Os Nomes são as soluções que a sonda conta. -/
theorem os_nomes_sao_a_contagem (φ : CNF n) : nomes φ = TGLExt.SondaContagem.contaSolucoes φ := by
  unfold nomes TGLExt.SondaContagem.contaSolucoes
  rw [Finset.card_filter]

/-- ★★ **O AVALIADOR EXATO LÊ A IDENTIDADE.** O registro inteiro do avaliador exato, dividido pela casa
mais alta, é a leitura de identidade do feixe referencial: o número de Nomes de `paraCNF f`. -/
theorem o_avaliador_exato_le_a_identidade (c : TGLExt.TGLCoupling) (f : FormulaCrua) :
    GoalPNP.IntegralJonesSweep.read (paraCNF f) Codex.LabeledQueries.free /
        (2 : ℤ) ^ GoalPNP.ExactReturnInteger.places (nomesDaFita f) (paraCNF f).length =
      (leituraDeIdentidade c f : ℤ) := by
  rw [GoalPNP.IntegralJonesSweep.full, a_leitura_de_identidade_conta_os_nomes,
    os_nomes_sao_a_contagem, ← GoalPNP.JonesCountDigit.model_count]
  norm_cast

/-- ★ **A EXISTÊNCIA SAI DA IDENTIDADE.** A leitura existencial é o teste “a identidade é ao menos um”. -/
theorem a_existencia_sai_da_identidade (c : TGLExt.TGLCoupling) (f : FormulaCrua) :
    leituraExistencial c f = decide (1 ≤ leituraDeIdentidade c f) := by
  apply Bool.eq_iff_iff.mpr
  simp only [leituraExistencial, decide_eq_true_eq]
  rw [o_feixe_referencial_passa_de_um_sse, TGLExt.ATetelestaiNaTM2.satisfazivel_iff_satcru,
    sat_cru_sse_sat, ha_nome_sse_nomes, a_leitura_de_identidade_conta_os_nomes]
  constructor <;> intro h <;> omega

/-! ## 6. O avaliador exato lê um feixe referencial -/

/-- ★ O passo um meio tem o referencial no ato `n + 1`: a cauda `2ⁿ·(1/2)ⁿ⁺¹` é um meio. -/
theorem o_passo_meio_tem_o_referencial (n : ℕ) : Referencial n (1 / 2 : ℝ) (n + 1) := by
  rw [o_referencial_e_exato (r := 1 / 2) (by norm_num) (by norm_num) (n + 1)]
  have h : (2 : ℝ) ^ n * (1 / 2) ^ (n + 1) = 1 / 2 := by
    rw [pow_succ, ← mul_assoc, ← mul_pow]
    norm_num
  rw [h]
  norm_num

/-- ★★ **O REGISTRO INTEIRO É O FEIXE DE PASSO UM MEIO.** O registro inteiro do avaliador exato é o feixe de
passo um meio lido no ato `n + 1`, multiplicado por `2^casas`. -/
theorem o_registro_inteiro_e_o_feixe_de_passo_meio (φ : CNF n) :
    (GoalPNP.ExactReturnInteger.numerator φ : ℝ) =
      (2 : ℝ) ^ GoalPNP.ExactReturnInteger.places n φ.length * feixe φ (1 / 2) (n + 1) := by
  unfold GoalPNP.ExactReturnInteger.numerator feixe
  rw [Finset.mul_sum]
  push_cast
  apply Finset.sum_congr rfl
  intro x _
  have hk : custoCNF φ x ≤ φ.length := List.countP_le_length ..
  have split : GoalPNP.ExactReturnInteger.places n φ.length =
      GoalPNP.ExactReturnInteger.places n (φ.length - custoCNF φ x) + (n + 1) * custoCNF φ x := by
    unfold GoalPNP.ExactReturnInteger.places
    rw [← Nat.mul_add, Nat.sub_add_cancel hk]
  rw [split, pow_add, mul_assoc, ← mul_pow]
  norm_num

/-! ## 7. Pelo corte -/

/-- ★ **O FEIXE ATRAVESSA O CORTE.** Depois de `j` cláusulas lidas, o feixe é a soma, sobre as células do
corte, das fibras do peso lido vezes o peso por ler. -/
theorem o_feixe_atravessa_o_corte {r : ℝ} (h0 : 0 < r) (φ : CNF n) (k j : ℕ) :
    feixe φ r k =
      ∑ v : (↥(fronteira φ j) → Bool),
        ∑ x ∈ Finset.univ.filter (fun x => leituraDaFronteira φ j x = v),
          pesoDas (φ.take j) ((k : ℝ) * (-Real.log r)) x *
            pesoDas (φ.drop j) ((k : ℝ) * (-Real.log r)) x := by
  rw [o_feixe_e_a_soma_lida h0]
  exact a_leitura_pela_fronteira_e_exata φ _ j

end TGLExt.AFronteiraEOCustoExistencialDoFeixe

#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_feixe_e_a_soma_lida
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_referencial_e_a_carga_paga
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_ato_da_fronteira_e_a_carga_existencial
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_feixe_referencial_passa_de_um_sse
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_leitura_existencial_e_a_resposta
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_feixe_referencial_existe_na_fita
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_leitura_existencial_tem_margem
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_leitura_de_identidade_conta_os_nomes
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.os_nomes_sao_a_contagem
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_avaliador_exato_le_a_identidade
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.a_existencia_sai_da_identidade
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_passo_meio_tem_o_referencial
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_registro_inteiro_e_o_feixe_de_passo_meio
#print axioms TGLExt.AFronteiraEOCustoExistencialDoFeixe.o_feixe_atravessa_o_corte

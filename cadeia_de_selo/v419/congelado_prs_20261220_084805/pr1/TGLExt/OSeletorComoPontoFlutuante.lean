import Mathlib
import TGLExt.AFronteiraComoClausulaVazia

/-!
# O seletor como ponto flutuante

Leitura [ONTO] (operador, 17/12/2026), sobre o custo do seletor na fita: «O custo de calcular um ponto
flutuante».

`densidade φ = nomes φ / 2ⁿ`: o traço do projetor nos Nomes, normalizado. É o número que o seletor
calcula.

**Derivado.**

1. ★ `sem_nome_a_densidade_e_zero` e ★ `com_nome_o_degrau`: sem Nome o número é `0`; com Nome é
   pelo menos `2⁻ⁿ`. O degrau entre vazia e nominada é `2⁻ⁿ`.
2. ★ `n_mais_um_bits_bastam`: qualquer leitura com erro absoluto menor que `2^-(n+1)` decide
   (há Nome ⇔ a leitura passa de `2^-(n+1)`). Precisão absoluta de `n + 1` bits basta.
3. ★ `a_mantissa_de_um_bit_basta`: com erro RELATIVO menor que um (o que o ponto flutuante dá, com um bit de
   mantissa), o sinal da leitura decide. O expoente tem de descer até `−n`.

**Parede.** ★ `com_n_bits_nao_separa`: com precisão absoluta `2⁻ᵖ` e `p ≤ n`, a leitura `0` serve tanto
para uma fórmula com Nome (`palavra`, um Nome só) quanto para uma sem Nome (`[[]]`). Abaixo de `n` bits
não há separação. ★ `o_ponto_flutuante_na_fita_e_a_fronteira`: produzir esses bits só da fórmula, na fita
com relógio polinomial, é o seletor, e o seletor é `AFronteira` (`OPrecoDoReconhecimento`). O número é
pequeno (n + 1 bits); o custo está em calculá-lo. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OSeletorComoPontoFlutuante

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418
open TGLExt.ADerivadaNoZeroELocal TGLExt.OProjetorNosNomes

variable {n : ℕ}

/-- O número que o seletor calcula. -/
noncomputable def densidade (φ : CNF n) : ℝ := (nomes φ : ℝ) / 2 ^ n

theorem sem_nome_a_densidade_e_zero (φ : CNF n) (h : ¬ SAT φ) : densidade φ = 0 := by
  have h0 : nomes φ = 0 := by
    by_contra hne
    exact h ((ha_nome_sse_nomes φ).mpr (Nat.pos_of_ne_zero hne))
  simp [densidade, h0]

theorem com_nome_o_degrau (φ : CNF n) (h : SAT φ) : 1 / 2 ^ n ≤ densidade φ := by
  have h1 : 1 ≤ nomes φ := (ha_nome_sse_nomes φ).mp h
  have h1' : (1 : ℝ) ≤ nomes φ := by exact_mod_cast h1
  unfold densidade
  gcongr

/-- ★ **n + 1 BITS BASTAM.** -/
theorem n_mais_um_bits_bastam (φ : CNF n) (r : ℝ) (hr : |r - densidade φ| < 1 / 2 ^ (n + 1)) :
    SAT φ ↔ 1 / 2 ^ (n + 1) < r := by
  have hp : (1 : ℝ) / 2 ^ n = 2 * (1 / 2 ^ (n + 1)) := by rw [pow_succ]; ring
  have hpos : (0 : ℝ) < 1 / 2 ^ (n + 1) := by positivity
  rw [abs_lt] at hr
  constructor
  · intro h
    have := com_nome_o_degrau φ h
    linarith
  · intro h
    by_contra hs
    have := sem_nome_a_densidade_e_zero φ hs
    linarith

/-- ★ **A MANTISSA DE UM BIT BASTA** (erro relativo menor que um). -/
theorem a_mantissa_de_um_bit_basta (φ : CNF n) (r ε : ℝ) (hε : ε < 1)
    (hr : |r - densidade φ| ≤ ε * densidade φ) : SAT φ ↔ 0 < r := by
  have hpos : (0 : ℝ) < 1 / 2 ^ n := by positivity
  rw [abs_le] at hr
  constructor
  · intro h
    have hd := com_nome_o_degrau φ h
    have hm : 0 < (1 - ε) * densidade φ := mul_pos (sub_pos.mpr hε) (lt_of_lt_of_le hpos hd)
    nlinarith
  · intro h
    by_contra hs
    have h0 := sem_nome_a_densidade_e_zero φ hs
    rw [h0] at hr
    simp only [mul_zero, sub_zero, neg_zero] at hr
    linarith

theorem o_vazio_nao_tem_nome : ¬ SAT ([[]] : CNF n) := by
  rintro ⟨x, hx⟩
  have := hx [] (by simp)
  simp [satisfeita] at this

/-- ★ **PAREDE: COM n BITS NÃO SE SEPARA.** -/
theorem com_n_bits_nao_separa (p : ℕ) (hp : p ≤ n) :
    ∃ φ ψ : CNF n, SAT φ ∧ ¬ SAT ψ ∧
      |densidade φ - 0| ≤ 1 / 2 ^ p ∧ |densidade ψ - 0| ≤ 1 / 2 ^ p := by
  refine ⟨palavra (fun _ => true), [[]], ?_, o_vazio_nao_tem_nome, ?_, ?_⟩
  · exact (ha_nome_sse_nomes _).mpr (by rw [a_palavra_escrita_tem_posto_um]; norm_num)
  · rw [sub_zero, abs_of_nonneg (by unfold densidade; positivity)]
    unfold densidade
    rw [a_palavra_escrita_tem_posto_um]
    push_cast
    exact one_div_le_one_div_of_le (by positivity) (pow_le_pow_right₀ (by norm_num) hp)
  · rw [sem_nome_a_densidade_e_zero _ o_vazio_nao_tem_nome]
    simp only [sub_zero, abs_zero]
    positivity

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- ★ **PAREDE: CALCULAR O NÚMERO NA FITA É A FRONTEIRA.** -/
theorem o_ponto_flutuante_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  AFronteiraComoClausulaVazia.o_seletor_na_fita_e_a_fronteira

end Fita

end TGLExt.OSeletorComoPontoFlutuante

#print axioms TGLExt.OSeletorComoPontoFlutuante.com_nome_o_degrau
#print axioms TGLExt.OSeletorComoPontoFlutuante.n_mais_um_bits_bastam
#print axioms TGLExt.OSeletorComoPontoFlutuante.a_mantissa_de_um_bit_basta
#print axioms TGLExt.OSeletorComoPontoFlutuante.com_n_bits_nao_separa
#print axioms TGLExt.OSeletorComoPontoFlutuante.o_ponto_flutuante_na_fita_e_a_fronteira

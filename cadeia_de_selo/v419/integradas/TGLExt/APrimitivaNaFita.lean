import Mathlib
import TGLExt.AFronteiraEONaoTrivial

/-!
# A primitiva na fita: o par como involução de Legendre

Leitura [ONTO] (operador, 17/12/2026): «Faça isso na fita com relógio polinomial»; o par
`{[1=1=V][1=0=F]}` é a transformada de Legendre na forma primitiva (involução `ℤ₂`, `T² = id`), e
`betatgl` é o preço da diferenciação.

**Derivado.**

1. ★ `a_troca_e_involucao` (`T² = id`), `a_troca_nao_tem_ponto_fixo`; ★ `o_par_e_invariante`: trocar as duas
   faces não muda a primitiva (`primitiva (T a) (T b) = primitiva a b`); `a_troca_de_uma_face_troca_o_valor`.
   O par é a operação de troca, e ela é gratuita.
2. ★ `a_morte_e_o_legendre_da_letra` (do 68): aplicar a primitiva a uma letra é a morte, a eliminação pelo
   mínimo das duas faces.
3. ★ `cada_morte_custa_no_maximo_o_quadrado`: uma aplicação (uma morte) produz no máximo `m²` cláusulas a
   partir de `m`. Cada diferenciação é polinomial.
4. ★ `as_mortes_custam_no_maximo`: `k` aplicações produzem no máximo `m^(2^k)`; com as `n` letras,
   `m^(2ⁿ)`.

**Parede.** `o_quadrado_e_atingido` (`leque`, do 69): a morte de `2k` cláusulas tem `k·k`, então o quadrado
de cada passo é real, e a composição de `n` quadrados não é polinomial. Uma cota polinomial ao longo das `n`
mortes não está provada (casa dos pombos: falsa [KNOWN, Haken]). ★ `a_primitiva_na_fita_e_a_fronteira`: a
separação do 73 na fita com relógio polinomial é `AFronteira`, que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.APrimitivaNaFita

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 TGLExt.AMorteNoPocoComoSinal
open TGLExt.AFormulaPrimitiva

variable {n : ℕ}

/-- A troca das faces do par. -/
def troca : Bool → Bool := not

/-- ★ `T² = id`. -/
theorem a_troca_e_involucao : Function.Involutive troca := fun b => by cases b <;> decide

theorem a_troca_nao_tem_ponto_fixo (b : Bool) : troca b ≠ b := by cases b <;> decide

/-- ★ Trocar as duas faces não muda a primitiva. -/
theorem o_par_e_invariante (a b : Bool) : primitiva (troca a) (troca b) = primitiva a b := by
  cases a <;> cases b <;> decide

theorem a_troca_de_uma_face_troca_o_valor (a b : Bool) :
    primitiva a (troca b) = troca (primitiva a b) := by
  cases a <;> cases b <;> decide

/-- O conjugado de Legendre–Fenchel do custo de uma letra nas suas duas faces (`true ↦ 1`, `false ↦ 0`):
`f*(y) = max (y·1 − f(true)) (y·0 − f(false))`. -/
noncomputable def legendreDaLetra (f : Bool → ℝ) (y : ℝ) : ℝ := max (y * 1 - f true) (y * 0 - f false)

/-- ★ O mínimo nas duas faces é menos o conjugado de Legendre–Fenchel da letra na inclinação zero:
`min f(true) f(false) = −f*(0)`. -/
theorem o_minimo_e_menos_o_legendre_em_zero (f : Bool → ℝ) :
    min (f true) (f false) = -legendreDaLetra f 0 := by
  simp only [legendreDaLetra, zero_mul, zero_sub, max_neg_neg, neg_neg]

/-- ★ A primitiva aplicada à letra é a morte: eliminação pelo mínimo das faces. -/
theorem a_morte_zera_onde_zera_o_legendre_em_zero (i : Fin n) (φ : CNF n) (x : Assignment n) :
    custoCNF (morte i φ) x = 0 ↔
      legendreDaLetra (fun b => (custoCNF φ (Function.update x i b) : ℝ)) 0 = 0 := by
  have h : legendreDaLetra (fun b => (custoCNF φ (Function.update x i b) : ℝ)) 0 =
      -((min (custoCNF φ (Function.update x i true)) (custoCNF φ (Function.update x i false)) : ℕ) : ℝ) := by
    simp only [legendreDaLetra, zero_mul, zero_sub, max_neg_neg, Nat.cast_min]
  rw [h, neg_eq_zero, Nat.cast_eq_zero]
  exact o_custo_morto_zera_onde_zera_o_minimo i φ x

theorem as_tres_partes (i : Fin n) : ∀ φ : CNF n,
    (φ.filter fun C => !afirma i C && !nega i C).length +
      (φ.filter fun C => afirma i C && !nega i C).length +
        (φ.filter fun D => nega i D && !afirma i D).length ≤ φ.length
  | [] => by simp
  | C :: φ => by
    have ih := as_tres_partes i φ
    cases ha : afirma i C <;> cases hn : nega i C <;>
      simp only [List.filter_cons, ha, hn, Bool.not_true, Bool.not_false, Bool.and_true,
        Bool.and_false, Bool.true_and, Bool.false_and, Bool.false_eq_true, eq_self_iff_true,
        if_true, if_false, ↓reduceIte, List.length_cons] <;> omega

/-- ★ **CADA MORTE CUSTA NO MÁXIMO O QUADRADO.** -/
theorem cada_morte_custa_no_maximo_o_quadrado (i : Fin n) (φ : CNF n) :
    (morte i φ).length ≤ φ.length ^ 2 := by
  rw [o_tamanho_da_morte]
  have h := as_tres_partes i φ
  generalize (φ.filter fun C => !afirma i C && !nega i C).length = a at h ⊢
  generalize (φ.filter fun C => afirma i C && !nega i C).length = b at h ⊢
  generalize (φ.filter fun D => nega i D && !afirma i D).length = c at h ⊢
  generalize φ.length = L at h ⊢
  nlinarith [Nat.le_mul_self a, Nat.mul_le_mul h h, Nat.zero_le (b * c)]

/-- ★ **AS MORTES CUSTAM NO MÁXIMO `m^(2^k)`.** -/
theorem as_mortes_custam_no_maximo : ∀ (l : List (Fin n)) (φ : CNF n),
    (mortes l φ).length ≤ φ.length ^ (2 ^ l.length)
  | [], φ => by simp [mortes]
  | i :: l, φ => by
    have h1 := as_mortes_custam_no_maximo l (morte i φ)
    have h2 := cada_morte_custa_no_maximo_o_quadrado i φ
    calc (mortes (i :: l) φ).length = (mortes l (morte i φ)).length := rfl
      _ ≤ (morte i φ).length ^ (2 ^ l.length) := h1
      _ ≤ (φ.length ^ 2) ^ (2 ^ l.length) := Nat.pow_le_pow_left h2 _
      _ = φ.length ^ (2 ^ (i :: l).length) := by
        rw [← pow_mul, List.length_cons, pow_succ, mul_comm]

/-- Com as `n` letras: `m^(2ⁿ)`. -/
theorem as_n_mortes_custam_no_maximo (φ : CNF n) :
    (mortes (List.finRange n) φ).length ≤ φ.length ^ (2 ^ n) := by
  have h := as_mortes_custam_no_maximo (List.finRange n) φ
  rwa [List.length_finRange] at h

/-- O quadrado é atingido: `2k` cláusulas, morte com `k·k`. -/
theorem o_quadrado_e_atingido (k : ℕ) :
    (OTempoEAIrreversibilidade.leque k).length = 2 * k ∧
      (morte 0 (OTempoEAIrreversibilidade.leque k)).length = k * k :=
  ⟨OTempoEAIrreversibilidade.o_tamanho_do_leque k, OTempoEAIrreversibilidade.a_morte_do_leque k⟩

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- ★ **PAREDE.** A separação na fita com relógio polinomial é `AFronteira`. -/
theorem a_primitiva_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  AFronteiraEONaoTrivial.o_nao_trivial_na_fita_e_a_fronteira

end Fita

end TGLExt.APrimitivaNaFita


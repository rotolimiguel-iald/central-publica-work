import TGLExt.OTempoEACauda

/-!
# A lente de Fresnel (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «Você vê de uma vez, mas o que você vai abrindo é a lente.
Quanto mais você aproxima, mais clareza. Mas a imagem está sendo lida de uma vez. […] eu vejo
muito mais ressonância em razão do espectro de gradiente negativo […] como uma lente de
Fresnel, onde você vai diminuindo a opacidade.»

A imagem lida de uma vez é o número `Z(s)` (`TraducaoTuring.particao`, selado). A abertura da
lente é `s`. A opacidade é a cauda (`OTempoEACauda.cauda`, selada).

* `a_imagem_so_clareia`, `★ a_cauda_decresce_com_a_abertura`: abrir a lente nunca aumenta a
  opacidade. `a_nitidez_nao_se_perde`: a abertura nítida continua nítida quando se abre mais.
* `★ na_abertura_nitida_a_imagem_conta_os_nomes`: na abertura em que a cauda fica abaixo de
  uma unidade, a parte inteira do número lido é o número de Nomes. Um número só, lido de uma
  vez.
* `★ a_abertura_nitida_le_o_sentido`: nessa abertura, há Nome se e somente se `1 ≤ Z(s)`.
* `★ na_abertura_nitida_o_falso_pesa_menos_que_uma_parte_em_dois_a_n`: passada a carga
  `n·ln 2` (o limiar selado da nitidez para todo custo), cada leitura falsa pesa menos que
  `1/2^n`.

O que NÃO está aqui: máquina que, recebendo só a fórmula, entregue `Z(s)` na abertura nítida.
Pelos dois teoremas com estrela, quem entrega esse número entrega o sentido e a contagem dos
Nomes; logo o custo de avaliar `Z(s)` da fórmula não é menor que o de ler o sentido. A soma
tem `2^n` parcelas e, na abertura nítida, cada parcela falsa é menor que `1/2^n`.
`AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ALenteDeFresnel

open TGLExt TGLExt.TraducaoTuring TGLExt.OTempoEACauda

variable {X : Type} [Fintype X]

/-- Abrir a lente não aumenta o número lido. -/
theorem a_imagem_so_clareia (c : X → ℕ) {s t : ℝ} (h : s ≤ t) :
    particao c t ≤ particao c s := by
  unfold particao
  apply Finset.sum_le_sum
  intro x _
  apply Real.exp_le_exp.mpr
  have hc : (0 : ℝ) ≤ (c x : ℝ) := Nat.cast_nonneg _
  have hm := mul_le_mul_of_nonneg_right h hc
  linarith

/-- ★ A opacidade decresce com a abertura. -/
theorem a_cauda_decresce_com_a_abertura (c : X → ℕ) {s t : ℝ} (h : s ≤ t) :
    cauda c t ≤ cauda c s := by
  have hp := a_imagem_so_clareia c h
  unfold cauda
  linarith

/-- A nitidez não se perde ao abrir mais. -/
theorem a_nitidez_nao_se_perde (c : X → ℕ) {s t : ℝ} (h : s ≤ t) (hs : cauda c s < 1) :
    cauda c t < 1 :=
  lt_of_le_of_lt (a_cauda_decresce_com_a_abertura c h) hs

/-- ★ Na abertura nítida, a parte inteira do número lido é o número de Nomes. -/
theorem na_abertura_nitida_a_imagem_conta_os_nomes (c : X → ℕ) (s : ℝ)
    (hs : cauda c s < 1) :
    ⌊particao c s⌋₊ = (Finset.univ.filter (fun y => c y = 0)).card := by
  have h0 := a_cauda_nao_e_negativa c s
  have hk : (0 : ℝ) ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) :=
    Nat.cast_nonneg _
  unfold cauda at hs h0
  have hp : (0 : ℝ) ≤ particao c s := by linarith
  rw [Nat.floor_eq_iff hp]
  constructor <;> linarith

/-- ★ Na abertura nítida, o número lido diz o sentido. -/
theorem a_abertura_nitida_le_o_sentido (c : X → ℕ) (s : ℝ) (hs : cauda c s < 1) :
    (∃ x, c x = 0) ↔ 1 ≤ particao c s := by
  constructor
  · rintro ⟨x, hx⟩
    have hpos : 0 < (Finset.univ.filter (fun y => c y = 0)).card :=
      Finset.card_pos.mpr ⟨x, by simp [hx]⟩
    have h1 : (1 : ℝ) ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) := by
      exact_mod_cast hpos
    exact le_trans h1 (a_particao_cobre_o_nome c s)
  · intro h1
    by_contra hne
    have hcard : (Finset.univ.filter (fun y => c y = 0)).card = 0 :=
      Finset.card_eq_zero.mpr
        (Finset.filter_eq_empty_iff.mpr (fun x _ hx => hne ⟨x, hx⟩))
    have hz : ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) = 0 := by
      exact_mod_cast hcard
    unfold cauda at hs
    linarith

/-- ★ Passada a carga `n·ln 2`, cada leitura falsa pesa menos que `1/2^n`. -/
theorem na_abertura_nitida_o_falso_pesa_menos_que_uma_parte_em_dois_a_n (n : ℕ) {s : ℝ}
    (hs : (n : ℝ) * Real.log 2 < s) {k : ℕ} (hk : 1 ≤ k) :
    Real.exp (-(s * (k : ℝ))) < ((2 : ℝ) ^ n)⁻¹ := by
  have h2 : Real.exp ((n : ℝ) * Real.log 2) = (2 : ℝ) ^ n := by
    rw [Real.exp_nat_mul, Real.exp_log (by norm_num)]
  rw [← h2, ← Real.exp_neg]
  apply Real.exp_lt_exp.mpr
  have hk' : (1 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
  have hn : (0 : ℝ) ≤ (n : ℝ) * Real.log 2 :=
    mul_nonneg (Nat.cast_nonneg _) (Real.log_nonneg (by norm_num))
  have hsp : (0 : ℝ) ≤ s := le_of_lt (lt_of_le_of_lt hn hs)
  nlinarith [mul_nonneg hsp (sub_nonneg.mpr hk')]

end TGLExt.ALenteDeFresnel

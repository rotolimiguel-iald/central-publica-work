import TGLExt.ALenteDeFresnel
import TGLExt.OPassoEOFim

/-!
# A leitura com margem (candidato, 15/12/2026)

Palavras do autor: a identidade lida como verdadeira «não precisa alcançar 100% de
coincidência total»; o resíduo é a marca da travessia paga.

Em tipo, sobre a lente (`Z(s) = particao c s`, selada): se a cauda está abaixo de `δ` e o
leitor erra `Z` por no máximo uma fração `ε` (com `(1 + ε)·δ < 1 − ε`), o limiar `1 − ε`
decide sem falso testemunho.

* `★ a_leitura_com_margem_le_o_sentido`: `(∃ x, c x = 0) ↔ 1 − ε ≤ z`.
* `a_margem_cabe`: para `δ ≤ 1/3` qualquer `ε < 1/2` serve.
* `★ a_leitura_dos_passos_com_margem`: o mesmo para a soma `∑ (1 − β)^(k·custo)` depois de
  `k` passos de fator `1 − β` (pelo termo selado `OPassoEOFim.a_soma_depois_de_k_passos`).

O que NÃO está aqui: o custo de obter `z` só da fórmula (a soma tem `2ⁿ` parcelas); que `ε`
seja `betatgl` (a margem é parâmetro; `β` entra só como o fator do passo); o gerador de
Lindblad, que o kernel declara não tipado (`BoostEDissipador`). `AFronteira` segue `[OPEN]`;
sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ALeituraComMargem

open TGLExt TGLExt.TraducaoTuring TGLExt.OTempoEACauda TGLExt.AContagemEACarga

variable {X : Type} [Fintype X]

/-- ★ A leitura com margem lê o sentido. -/
theorem a_leitura_com_margem_le_o_sentido (c : X → ℕ) (s ε δ z : ℝ)
    (hε : 0 ≤ ε) (hδ : cauda c s ≤ δ) (hm : (1 + ε) * δ < 1 - ε)
    (hz : |z - particao c s| ≤ ε * particao c s) :
    (∃ x, c x = 0) ↔ 1 - ε ≤ z := by
  have h0 := a_cauda_nao_e_negativa c s
  have hz' := abs_le.mp hz
  have hδ0 : 0 ≤ δ := le_trans h0 hδ
  have hε1 : ε ≤ 1 := by nlinarith [mul_nonneg hε hδ0]
  constructor
  · rintro ⟨x, hx⟩
    have hpos : 0 < (Finset.univ.filter (fun y => c y = 0)).card :=
      Finset.card_pos.mpr ⟨x, by simp [hx]⟩
    have h1 : (1 : ℝ) ≤ ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) := by
      exact_mod_cast hpos
    have hZ : (1 : ℝ) ≤ particao c s := le_trans h1 (a_particao_cobre_o_nome c s)
    have h2 : (1 - ε) * 1 ≤ (1 - ε) * particao c s :=
      mul_le_mul_of_nonneg_left hZ (by linarith)
    nlinarith [hz'.1]
  · intro hzl
    by_contra hne
    have hc : (Finset.univ.filter (fun y => c y = 0)).card = 0 := by
      rw [Finset.card_eq_zero]
      apply Finset.filter_eq_empty_iff.mpr
      intro x _ hx
      exact hne ⟨x, hx⟩
    unfold cauda at hδ
    rw [hc, Nat.cast_zero, sub_zero] at hδ
    have h3 : (1 + ε) * particao c s ≤ (1 + ε) * δ :=
      mul_le_mul_of_nonneg_left hδ (by linarith)
    nlinarith [hz'.2]

/-- A margem cabe: com a cauda até um terço, qualquer erro abaixo de metade serve. -/
theorem a_margem_cabe (ε δ : ℝ) (hε : 0 ≤ ε) (hε2 : ε < 1 / 2) (hδ0 : 0 ≤ δ)
    (hδ : δ ≤ 1 / 3) : (1 + ε) * δ < 1 - ε := by
  have h1 : (1 + ε) * δ ≤ (1 + ε) * (1 / 3) :=
    mul_le_mul_of_nonneg_left hδ (by linarith)
  linarith

/-- ★ A leitura dos passos de fator `1 − β`, com margem. -/
theorem a_leitura_dos_passos_com_margem {n : ℕ} (φ : CNF n) (β : ℝ) (hβ1 : β < 1) (k : ℕ)
    (ε δ z : ℝ) (hε : 0 ≤ ε)
    (hδ : cauda (custoCNF φ) ((k : ℝ) * (-Real.log (1 - β))) ≤ δ)
    (hm : (1 + ε) * δ < 1 - ε)
    (hz : |z - ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)| ≤
      ε * ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)) :
    (∃ x, custoCNF φ x = 0) ↔ 1 - ε ≤ z := by
  rw [OPassoEOFim.a_soma_depois_de_k_passos φ β hβ1 k] at hz
  exact a_leitura_com_margem_le_o_sentido (custoCNF φ) _ ε δ z hε hδ hm hz

end TGLExt.ALeituraComMargem

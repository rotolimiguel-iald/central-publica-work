import TGLExt.OTetoDoCorte

/-!
# O corte da janela (candidato, 14/12/2026)

Uma classe geral de fórmulas em que a largura do corte está provada limitada, e por isso o
relógio do leitor por camadas (`OTetoDoCorte.relogio`) tem cota.

`janela w f`: em toda cláusula de `f`, dois postos quaisquer distam menos que `w`.

* `conta_janela`: a máscara que só marca postos a menos de `w` do corte marca no máximo `w`.
* `★ a_janela_limita_a_largura`: se `f` é de janela `w`, todo corte tem largura no máximo `w`.
* `★ o_relogio_da_janela`: se `f` é de janela `w`, o relógio é no máximo `(n + 1)·(1 + 2^w)`,
  para toda fórmula da classe e todo `n`.
* `na_janela_o_leitor_por_camadas_le_o_sentido`: e esse leitor devolve `decideSAT f`.
* `toda_formula_e_janela_do_seu_tamanho`: toda fórmula sobre `n` letras é de janela `n`.
  A classe só dá cota polinomial quando `w` é limitado (ou logarítmico em `n`).

O que NÃO está aqui: que toda fórmula tenha janela pequena (não tem: o último teorema é o
melhor que vale em geral nesta ordem de leitura); máquina de fita. O relógio conta restos
distintos, não passos de fita. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OCorteDaJanela

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OTetoDoCorte

local notation "Fm" => List (List (ℕ × Bool))

/-- Em toda cláusula, dois postos quaisquer distam menos que `w`. -/
def janela (w : ℕ) (f : Fm) : Prop := ∀ C ∈ f, ∀ p ∈ C, ∀ q ∈ C, q.1 < p.1 + w

theorem conta_janela : ∀ (k : ℕ) (M : ℕ → Bool) (w : ℕ),
    (∀ i, i < k → M i = true → k < i + w) → conta M k ≤ w
  | 0, _, _, _ => Nat.zero_le _
  | k + 1, M, w, h => by
      have ih := conta_janela k (fun i => M (i + 1)) w (fun i hi hm => by
        have h1 := h (i + 1) (by omega) hm
        omega)
      have hle := conta_le k (fun i => M (i + 1))
      show (bif M 0 then 1 else 0) + conta (fun i => M (i + 1)) k ≤ w
      by_cases h0 : M 0 = true
      · have hw := h 0 (Nat.succ_pos k) h0
        rw [h0]
        show 1 + conta (fun i => M (i + 1)) k ≤ w
        omega
      · have h0' : M 0 = false := by simpa using h0
        rw [h0']
        show 0 + conta (fun i => M (i + 1)) k ≤ w
        omega

/-- ★ A janela limita a largura de todo corte. -/
theorem a_janela_limita_a_largura (f : Fm) (w : ℕ) (hj : janela w f) (k : ℕ) :
    largura f k ≤ w := by
  apply conta_janela
  intro i _ hm
  have hm' : ((vivo k f).any fun C => C.any fun p => p.1 == i) = true := hm
  obtain ⟨C, hC, hq⟩ := List.any_eq_true.mp hm'
  obtain ⟨p, hpC, hpi⟩ := List.any_eq_true.mp hq
  have hC' : C ∈ f.filter (Pk k) := hC
  have hCf := List.mem_filter.mp hC'
  have hP : (C.any fun p => decide (k ≤ p.1)) = true := hCf.2
  obtain ⟨q, hqC, hqk⟩ := List.any_eq_true.mp hP
  have hk : k ≤ q.1 := of_decide_eq_true hqk
  have hpi' : p.1 = i := beq_iff_eq.mp hpi
  have hw := hj C hCf.1 p hpC q hqC
  omega

/-- ★ O relógio da janela. -/
theorem o_relogio_da_janela (f : Fm) (w : ℕ) (hj : janela w f) (n : ℕ) :
    relogio f n ≤ (n + 1) * (1 + 2 ^ w) :=
  o_relogio_cabe_na_largura f w n (fun k _ => a_janela_limita_a_largura f w hj k)

/-- Na janela, o leitor por camadas lê o sentido dentro da cota. -/
theorem na_janela_o_leitor_por_camadas_le_o_sentido (f : Fm) (w n : ℕ) (hj : janela w f)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    decideSAT f = decide (([] : Fm) ∈ camada f n) ∧ relogio f n ≤ (n + 1) * (1 + 2 ^ w) :=
  ⟨o_leitor_por_camadas_le_o_sentido f n hlim, o_relogio_da_janela f w hj n⟩

/-- Toda fórmula sobre `n` letras é de janela `n`. -/
theorem toda_formula_e_janela_do_seu_tamanho (f : Fm) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : janela n f := by
  intro C hC p _ q hq
  have h := hlim C hC q hq
  omega

end TGLExt.OCorteDaJanela

import TGLExt.ARegraDeBooleNoPsibit

/-!
# O resíduo é o relógio (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «O que resta agora é tão somente o relógio. A instância
é o traço, a linha é a fita, o código é a máquina e a expressão é a luz; o resíduo é o
relógio.»

Este módulo tipa a frase para a regra de Boole com poda, sobre toda fórmula.

* `podada n f`: a regra de Boole executada com poda. Devolve o sentido, o número de passos
  (nós visitados: o relógio) e o número de falsos apagados (o resíduo). Para no primeiro
  Nome; apaga o ramo assim que nele aparece a cláusula vazia.
* `a_regra_podada_le_o_sentido`: numa fórmula sobre as `n` primeiras variáveis, o sentido
  devolvido é `decideSAT f`.
* `★ o_residuo_e_o_relogio`: para TODA fórmula e todo `n`,
  `resíduo ≤ relógio ≤ 2·resíduo + n + 1`. O relógio da regra é o resíduo, a menos do fator
  dois e de uma descida de `n + 1` passos.
* `cota_do_residuo_e_cota_do_relogio`: toda cota `B` para o resíduo dá a cota `2·B + n + 1`
  para o relógio, e toda cota para o relógio é cota para o resíduo.

O que NÃO está aqui: cota polinomial para o resíduo. O teorema transfere a pergunta, inteira,
do relógio para o resíduo: a regra tem relógio polinomial se e somente se apaga um número
polinomial de falsos, e isso não está provado nem refutado aqui. `podada` é um procedimento
contado em nós, não uma `Turing.FinTM2`; a sua execução em fita com custo polinomial por nó
não está tipada. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OResiduoEORelogio

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open TGLExt.ARegraDeBooleNoPsibit

/-- A fórmula já traz a cláusula vazia: o falso está à vista. -/
def temVazia (f : List (List (ℕ × Bool))) : Bool := decide (([] : List (ℕ × Bool)) ∈ f)

theorem vazia_nao_tem_nome (f : List (List (ℕ × Bool))) (h : temVazia f = true) :
    ¬ satisfazivel f := by
  have hm : ([] : List (ℕ × Bool)) ∈ f := of_decide_eq_true h
  rintro ⟨bs, hb⟩
  unfold verificaNaFita at hb
  have hc := List.all_eq_true.mp hb [] hm
  simp at hc

/-- A regra de Boole com poda: (sentido, passos, falsos apagados). -/
def podada : ℕ → List (List (ℕ × Bool)) → Bool × ℕ × ℕ
  | 0, f => bif verificaNaFita f [] then (true, 1, 0) else (false, 1, 1)
  | n + 1, f =>
      bif temVazia f then (false, 1, 1)
      else bif (podada n (fixa true f)).1 then
        (true, (podada n (fixa true f)).2.1 + 1, (podada n (fixa true f)).2.2)
      else
        ((podada n (fixa false f)).1,
          (podada n (fixa true f)).2.1 + (podada n (fixa false f)).2.1 + 1,
          (podada n (fixa true f)).2.2 + (podada n (fixa false f)).2.2)

/-- A regra podada lê o sentido. -/
theorem a_regra_podada_le_o_sentido :
    ∀ (n : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < n) →
      (podada n f).1 = decideSAT f
  | 0, f, hlim => by
      have h := folha_le_o_sentido f hlim
      rw [podada, ← h]
      cases verificaNaFita f [] <;> rfl
  | n + 1, f, hlim => by
      have ht := a_regra_podada_le_o_sentido n (fixa true f) (lim_fixa n true f hlim)
      have hf := a_regra_podada_le_o_sentido n (fixa false f) (lim_fixa n false f hlim)
      have hb := bit_se_reparte f
      rw [podada]
      cases hv : temVazia f with
      | true =>
          have hn : ¬ satisfazivel f := vazia_nao_tem_nome f hv
          have hd : decideSAT f = false := by simpa [decideSAT] using hn
          rw [hd]
          rfl
      | false =>
          rw [hb, ← ht, ← hf]
          cases (podada n (fixa true f)).1 <;> cases (podada n (fixa false f)).1 <;> rfl

/-- O invariante: falso apagado é passo; se o veredito é falso, os passos são menos que duas
vezes os falsos; em geral somam-se no máximo `n + 1` passos de descida. -/
theorem invariante :
    ∀ (n : ℕ) (f : List (List (ℕ × Bool))),
      ((podada n f).1 = false → (podada n f).2.1 + 1 ≤ 2 * (podada n f).2.2) ∧
      (podada n f).2.1 ≤ 2 * (podada n f).2.2 + n + 1 ∧
      (podada n f).2.2 ≤ (podada n f).2.1
  | 0, f => by
      rw [podada]
      cases verificaNaFita f [] <;> simp
  | n + 1, f => by
      have a := invariante n (fixa true f)
      have b := invariante n (fixa false f)
      rw [podada]
      generalize podada n (fixa true f) = R at a ⊢
      generalize podada n (fixa false f) = S at b ⊢
      obtain ⟨r, Nr, Zr⟩ := R
      obtain ⟨s, Ns, Zs⟩ := S
      obtain ⟨a1, a2, a3⟩ := a
      obtain ⟨b1, b2, b3⟩ := b
      cases temVazia f <;> cases r <;> cases s <;> simp at * <;> omega

/-- ★ O resíduo é o relógio: para toda fórmula,
`falsos ≤ passos ≤ 2·falsos + n + 1`. -/
theorem o_residuo_e_o_relogio (n : ℕ) (f : List (List (ℕ × Bool))) :
    (podada n f).2.2 ≤ (podada n f).2.1 ∧
      (podada n f).2.1 ≤ 2 * (podada n f).2.2 + n + 1 :=
  ⟨(invariante n f).2.2, (invariante n f).2.1⟩

/-- Cota do resíduo é cota do relógio, e vice-versa. -/
theorem cota_do_residuo_e_cota_do_relogio (n : ℕ) (f : List (List (ℕ × Bool))) (B : ℕ) :
    ((podada n f).2.2 ≤ B → (podada n f).2.1 ≤ 2 * B + n + 1) ∧
      ((podada n f).2.1 ≤ B → (podada n f).2.2 ≤ B) := by
  have h := o_residuo_e_o_relogio n f
  constructor
  · intro hB
    omega
  · intro hB
    omega

end TGLExt.OResiduoEORelogio

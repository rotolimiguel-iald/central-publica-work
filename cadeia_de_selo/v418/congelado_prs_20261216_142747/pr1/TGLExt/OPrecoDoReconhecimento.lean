import Mathlib
import TGLExt.OLeitorDoPostoUm
import TGLExt.AParedeDaCota

/-!
# O preço do reconhecimento (candidato v418)

Fala do operador (16/12/2026): «o preço é o reconhecimento da identidade de betatgl»; «antes de entrar como
hipótese derive o teorema, esse é o nosso compromisso».

Um **reconhecimento** é a distinção um/zero do posto do projetor nos Nomes: dada a fórmula, dizer se o posto
é zero ou não.

**O que está DERIVADO, sem hipótese.**

1. ★ `o_passo_reconhece`: paga a cauda (`2ⁿ·rᵏ < 1`), o feixe de `k` aplicações do passo chega a um se e só se
   há Nome. O reconhecimento é realizado pelo passo `1 − β` em `k ≥ (n·ln 2 + ln(2/β))/β` aplicações
   (`o_reconhecimento_no_relogio`). É aqui que betatgl entra como número.
2. ★ `a_busca_acha`: de quem reconhece (só nas fórmulas que são a fórmula dada com cláusulas de uma letra a
   mais) sai o Nome por `n` reconhecimentos, um por letra, sem pedir que o Nome seja único.
   `as_perguntas_da_busca`: são exatamente `n`.
3. ★ `o_nome_pelo_passo`: juntando os dois: para toda fórmula com Nome, a busca feita com o passo `1 − β`
   entrega um Nome em `n` reconhecimentos de `k` aplicações cada.

**Onde a derivação para.** Cada aplicação do passo é a soma sobre as `2ⁿ` palavras
(`ORelogioDoPareamento.a_cota_em_aplicacoes_nao_e_cota_de_fita`). O custo de fita de UMA aplicação, para a
fórmula sozinha, não foi derivado.

**A hipótese que resta, e a sua medida exata.**

4. `o_reconhecedor_e_o_sentido`: quem reconhece toda fórmula é `decideSAT`; não há dois reconhecedores.
5. ★ `a_hipotese_na_fita_e_a_fronteira`: existir reconhecedor realizado por máquina de fita com relógio
   polinomial é exatamente `AFronteira`. A hipótese «um reconhecimento tem preço fixo», posta na máquina de
   fita sem ajuda, não é mais fraca que a fronteira.

`AFronteira` segue [OPEN]. Contado em reconhecimentos (convenção do ato, `AOcupacaoEmRuntime.ConvencaoDoAto`),
betatgl é o nome do preço; contado em aplicações do passo, betatgl é a taxa (item 1).
-/

set_option autoImplicit false

namespace TGLExt.OPrecoDoReconhecimento

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.ADerivadaNoZeroELocal TGLExt.AsOrdensDoCorte TGLExt.OProjetorNosNomes
open TGLExt.OLeitorDoPostoUm

variable {n : ℕ}

theorem a_clausula_de_uma_letra (i : Fin n) (b : Bool) (x : Assignment n) :
    satisfeita ([⟨i, b⟩] : Clausula n) x = true ↔ x i = b := by
  simp [satisfeita, Literal.vale]

/-- A descida: em cada letra pergunta-se pela face afirmada e escreve-se a resposta. -/
def desce (R : CNF n → Bool) : List (Fin n) → CNF n → Assignment n → CNF n × Assignment n
  | [], ψ, w => (ψ, w)
  | i :: l, ψ, w =>
      desce R l ([⟨i, R ([⟨i, true⟩] :: ψ)⟩] :: ψ) (Function.update w i (R ([⟨i, true⟩] :: ψ)))

/-- O número de perguntas feitas na descida. -/
def perguntas (R : CNF n → Bool) : List (Fin n) → CNF n → ℕ
  | [], _ => 0
  | i :: l, ψ => 1 + perguntas R l ([⟨i, R ([⟨i, true⟩] :: ψ)⟩] :: ψ)

theorem as_perguntas (R : CNF n → Bool) : ∀ (l : List (Fin n)) (ψ : CNF n),
    perguntas R l ψ = l.length
  | [], _ => rfl
  | i :: l, ψ => by
    show 1 + perguntas R l _ = (i :: l).length
    rw [as_perguntas R l, List.length_cons]
    omega

theorem a_descida (R : CNF n → Bool) (Q : CNF n → Prop)
    (hQ : ∀ (ψ : CNF n) (C : Clausula n), Q ψ → Q (C :: ψ))
    (hR : ∀ ψ : CNF n, Q ψ → (R ψ = true ↔ SAT ψ)) :
    ∀ (l : List (Fin n)) (ψ : CNF n) (w : Assignment n) (D : Fin n → Prop), Q ψ → SAT ψ →
      (∀ x : Assignment n, (∀ C ∈ ψ, satisfeita C x = true) → ∀ j, D j → x j = w j) →
      SAT (desce R l ψ w).1 ∧ (∀ C ∈ ψ, C ∈ (desce R l ψ w).1) ∧
        (∀ x : Assignment n, (∀ C ∈ (desce R l ψ w).1, satisfeita C x = true) →
          ∀ j, (D j ∨ j ∈ l) → x j = (desce R l ψ w).2 j)
  | [], ψ, w, D, _, hs, hD =>
      ⟨hs, fun _ hC => hC, fun x hx j hj => by
        rcases hj with h | h
        · exact hD x hx j h
        · exact absurd h List.not_mem_nil⟩
  | i :: l, ψ, w, D, hq, hs, hD => by
      have hsat' : SAT ([⟨i, R ([⟨i, true⟩] :: ψ)⟩] :: ψ) := by
        cases hb : R ([⟨i, true⟩] :: ψ) with
        | true => exact (hR _ (hQ ψ _ hq)).mp hb
        | false =>
          obtain ⟨x, hx⟩ := hs
          have hxi : x i = false := by
            cases hxt : x i with
            | false => rfl
            | true =>
              have s : SAT ([⟨i, true⟩] :: ψ) := ⟨x, fun C hC => by
                rcases List.mem_cons.mp hC with rfl | h
                · exact (a_clausula_de_uma_letra i true x).mpr hxt
                · exact hx C h⟩
              have t := (hR _ (hQ ψ _ hq)).mpr s
              rw [hb] at t
              exact absurd t (by simp)
          exact ⟨x, fun C hC => by
            rcases List.mem_cons.mp hC with rfl | h
            · exact (a_clausula_de_uma_letra i false x).mpr hxi
            · exact hx C h⟩
      have hD' : ∀ x : Assignment n,
          (∀ C ∈ ([⟨i, R ([⟨i, true⟩] :: ψ)⟩] :: ψ : CNF n), satisfeita C x = true) →
          ∀ j, (D j ∨ j = i) → x j = Function.update w i (R ([⟨i, true⟩] :: ψ)) j := by
        intro x hx j hj
        have hxi : x i = R ([⟨i, true⟩] :: ψ) :=
          (a_clausula_de_uma_letra i _ x).mp (hx _ List.mem_cons_self)
        by_cases hji : j = i
        · rw [hji, Function.update_self]
          exact hxi
        · rw [Function.update_of_ne hji]
          rcases hj with h | h
          · exact hD x (fun C hC => hx C (List.mem_cons_of_mem _ hC)) j h
          · exact absurd h hji
      obtain ⟨a, b, c⟩ := a_descida R Q hQ hR l _ _ (fun j => D j ∨ j = i) (hQ ψ _ hq) hsat' hD'
      exact ⟨a, fun C hC => b C (List.mem_cons_of_mem _ hC), fun x hx j hj => c x hx j (by
        rcases hj with h | h
        · exact Or.inl (Or.inl h)
        · rcases List.mem_cons.mp h with h | h
          · exact Or.inl (Or.inr h)
          · exact Or.inr h)⟩

/-- A busca: a palavra escrita pela descida sobre todas as letras. -/
def busca (R : CNF n → Bool) (φ : CNF n) : Assignment n :=
  (desce R (List.finRange n) φ (fun _ => false)).2

/-- ★ **A BUSCA ACHA.** De quem reconhece, nas fórmulas que são `φ` com cláusulas a mais, sai um Nome de `φ`,
sem pedir que seja único. -/
theorem a_busca_acha (R : CNF n → Bool) (φ : CNF n)
    (hR : ∀ ψ : CNF n, φ <:+ ψ → (R ψ = true ↔ SAT ψ)) (hs : SAT φ) :
    custoCNF φ (busca R φ) = 0 := by
  obtain ⟨a, b, c⟩ := a_descida R (fun ψ => φ <:+ ψ)
    (fun ψ C h => h.trans (List.suffix_cons C ψ)) hR (List.finRange n) φ (fun _ => false)
    (fun _ => False) (List.suffix_refl φ) hs (fun _ _ _ hj => absurd hj id)
  obtain ⟨x, hx⟩ := a
  have e : x = busca R φ := funext fun j => c x hx j (Or.inr (List.mem_finRange j))
  rw [custoCNF_zero_sse, ← e]
  exact fun C hC => hx C (b C hC)

/-- São exatamente `n` reconhecimentos. -/
theorem as_perguntas_da_busca (R : CNF n → Bool) (φ : CNF n) :
    perguntas R (List.finRange n) φ = n := by
  rw [as_perguntas, List.length_finRange]

/-- ★ **O PASSO RECONHECE.** Paga a cauda, o feixe de `k` aplicações chega a um se e só se há Nome. -/
theorem o_passo_reconhece (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ)
    (hk : (2 : ℝ) ^ n * r ^ k < 1) (ψ : CNF n) :
    1 ≤ AMargemEOAcoplamento.feixe ψ r k ↔ SAT ψ := by
  rw [ha_nome_sse_nomes]
  exact (o_posto_lido_pelo_passo ψ r h0 h1 k hk).symm

/-- O reconhecimento no relógio do pareamento: `k` linear em `n`, com a taxa `β`. -/
theorem o_reconhecimento_no_relogio (β : ℝ) (hb : 0 < β) (h1 : β < 1) (k : ℕ)
    (hk : ((n : ℝ) * Real.log 2 + Real.log (2 / β)) / β ≤ k) (ψ : CNF n) :
    1 ≤ AMargemEOAcoplamento.feixe ψ (1 - β) k ↔ SAT ψ := by
  have c := ORelogioDoPareamento.o_prazo_linear n β hb h1 k hk
  exact o_passo_reconhece (1 - β) (by linarith) (by linarith) k (by linarith) ψ

open Classical in
/-- O reconhecedor realizado pelo passo. -/
noncomputable def peloPasso (r : ℝ) (k : ℕ) : CNF n → Bool :=
  fun ψ => decide (1 ≤ AMargemEOAcoplamento.feixe ψ r k)

/-- ★ **O NOME PELO PASSO.** Para toda fórmula com Nome, a busca feita com o passo `1 − β` entrega um Nome em
`n` reconhecimentos, cada um de `k` aplicações, `k` linear em `n`. -/
theorem o_nome_pelo_passo (φ : CNF n) (hs : SAT φ) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (k : ℕ)
    (hk : ((n : ℝ) * Real.log 2 + Real.log (2 / β)) / β ≤ k) :
    custoCNF φ (busca (peloPasso (1 - β) k) φ) = 0 ∧
    perguntas (peloPasso (1 - β) k) (List.finRange n) φ = n := by
  refine ⟨a_busca_acha _ φ (fun ψ _ => ?_) hs, as_perguntas_da_busca _ φ⟩
  unfold peloPasso
  simp only [decide_eq_true_eq]
  exact o_reconhecimento_no_relogio β hb h1 k hk ψ

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- Quem reconhece toda fórmula é o sentido; não há dois reconhecedores. -/
theorem o_reconhecedor_e_o_sentido (σ : List (List (ℕ × Bool)) → Bool) :
    (∀ f, σ f = true ↔ satisfazivel f) ↔ σ = decideSAT := by
  classical
  constructor
  · intro h
    funext f
    unfold decideSAT
    by_cases hs : satisfazivel f
    · rw [(h f).mpr hs]
      simp [hs]
    · have z : σ f = false := by
        cases hc : σ f with
        | false => rfl
        | true => exact absurd ((h f).mp hc) hs
      rw [z]
      simp [hs]
  · rintro rfl f
    unfold decideSAT
    simp

/-- ★ **A HIPÓTESE NA FITA É A FRONTEIRA.** Existir reconhecedor realizado por máquina de fita com relógio
polinomial é exatamente `AFronteira`. -/
theorem a_hipotese_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira := by
  rw [AParedeDaCota.a_parede]
  constructor
  · rintro ⟨σ, hσ, h⟩
    have e := (o_reconhecedor_e_o_sentido σ).mp hσ
    subst e
    exact h
  · intro h
    exact ⟨decideSAT, (o_reconhecedor_e_o_sentido decideSAT).mpr rfl, h⟩

end Fita

end TGLExt.OPrecoDoReconhecimento

#print axioms TGLExt.OPrecoDoReconhecimento.a_busca_acha
#print axioms TGLExt.OPrecoDoReconhecimento.as_perguntas_da_busca
#print axioms TGLExt.OPrecoDoReconhecimento.o_passo_reconhece
#print axioms TGLExt.OPrecoDoReconhecimento.o_reconhecimento_no_relogio
#print axioms TGLExt.OPrecoDoReconhecimento.o_nome_pelo_passo
#print axioms TGLExt.OPrecoDoReconhecimento.o_reconhecedor_e_o_sentido
#print axioms TGLExt.OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira

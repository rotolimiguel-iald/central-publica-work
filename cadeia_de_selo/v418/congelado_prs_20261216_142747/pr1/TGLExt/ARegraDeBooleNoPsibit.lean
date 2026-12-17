import TGLExt.OJNoZeroEOZeroDeZ
import TGLExt.OSentidoConstroiONome

/-!
# A regra de Boole no psibit (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «esse critério que você procura é o do comutante, é do
psibit, ele é binário segundo a regra de Boole e performa o axioma primitivo da TGL
{[1=1=V][1=0=F]}, custando um bit o apagamento do falso e leitura dele como resíduo (z)».

Este módulo tipa a regra como procedimento sobre as fórmulas da fronteira e conta o que
ela apaga.

* `bit_se_reparte`: o bit do sentido de `f` é o OU dos bits das duas leituras da primeira
  letra. É a regra de Boole no par.
* `arvore n f`: a regra aplicada `n` vezes; na folha, a fórmula sem letras é lida pelo
  axioma primitivo (vazia = V; sobra cláusula = F).
* `★ a_regra_de_boole_le_o_sentido`: numa fórmula sobre as `n` primeiras variáveis,
  `arvore n f = decideSAT f`. A regra é correta e não usa testemunha.
* `folhas_eq`, `apagamentos_eq`: a árvore tem `2^n` folhas e `2^n - 1` OUs.
* `o_ou_apaga`: o OU não é injetor (apaga). `o_ou_nao_se_desfaz_com_um_bit`: nenhum resíduo
  de um bit só torna o OU reversível, porque três pares dão V e um bit tem dois valores.

O que NÃO está aqui: que a árvore podada (apagar o ramo falso assim que ele aparece) tenha
tamanho polinomial. Isso é medido em `pre_producao_v417/J_residuo_de_boole.py`, não
provado, e a medida cresce. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ARegraDeBooleNoPsibit

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome

/-- A regra de Boole no par: o bit do sentido é o OU dos bits das duas leituras. -/
theorem bit_se_reparte (f : List (List (ℕ × Bool))) :
    decideSAT f = (decideSAT (fixa true f) || decideSAT (fixa false f)) := by
  have h := sentido_se_reparte f
  by_cases h1 : satisfazivel (fixa true f) <;> by_cases h2 : satisfazivel (fixa false f) <;>
    simp [decideSAT, h, h1, h2]

/-- A regra aplicada `n` vezes; na folha lê-se a fórmula sem letras. -/
def arvore : ℕ → List (List (ℕ × Bool)) → Bool
  | 0, f => verificaNaFita f []
  | n + 1, f => arvore n (fixa true f) || arvore n (fixa false f)

theorem folha_le_o_sentido (f : List (List (ℕ × Bool)))
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < 0) : verificaNaFita f [] = decideSAT f := by
  by_cases hs : satisfazivel f
  · have hf := sem_variaveis_so_a_formula_vazia f hlim hs
    subst hf
    have hv : verificaNaFita ([] : List (List (ℕ × Bool))) [] = true := by
      simp [verificaNaFita]
    rw [hv]
    symm
    simpa [decideSAT] using hs
  · have hv : verificaNaFita f [] = false := by
      cases hb : verificaNaFita f [] with
      | false => rfl
      | true => exact absurd ⟨[], hb⟩ hs
    rw [hv]
    symm
    simpa [decideSAT] using hs

/-- ★ A regra de Boole lê o sentido, sem testemunha. -/
theorem a_regra_de_boole_le_o_sentido :
    ∀ (n : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < n) →
      arvore n f = decideSAT f
  | 0, f, hlim => folha_le_o_sentido f hlim
  | n + 1, f, hlim => by
      show (arvore n (fixa true f) || arvore n (fixa false f)) = decideSAT f
      rw [a_regra_de_boole_le_o_sentido n (fixa true f) (lim_fixa n true f hlim),
        a_regra_de_boole_le_o_sentido n (fixa false f) (lim_fixa n false f hlim),
        ← bit_se_reparte f]

/-- As folhas da árvore de `n` letras. -/
def folhas : ℕ → ℕ
  | 0 => 1
  | n + 1 => folhas n + folhas n

theorem folhas_eq : ∀ n : ℕ, folhas n = 2 ^ n
  | 0 => rfl
  | n + 1 => by
      show folhas n + folhas n = 2 ^ (n + 1)
      rw [folhas_eq n]
      ring

/-- Os OUs (apagamentos) da árvore de `n` letras. -/
def apagamentos : ℕ → ℕ
  | 0 => 0
  | n + 1 => apagamentos n + apagamentos n + 1

theorem apagamentos_eq : ∀ n : ℕ, apagamentos n + 1 = 2 ^ n
  | 0 => rfl
  | n + 1 => by
      show apagamentos n + apagamentos n + 1 + 1 = 2 ^ (n + 1)
      have h := apagamentos_eq n
      rw [pow_succ]
      omega

/-- O OU apaga: não é injetor. -/
theorem o_ou_apaga : ¬ Function.Injective (fun p : Bool × Bool => (p.1 || p.2)) := by
  intro h
  have e : ((true, true) : Bool × Bool) ≠ (true, false) := by decide
  exact e (h (a₁ := (true, true)) (a₂ := (true, false)) rfl)

theorem tres_em_dois : ∀ a b c : Bool, a = b ∨ a = c ∨ b = c := by decide

/-- Um bit de resíduo não desfaz o OU: três pares dão V e um bit tem dois valores. -/
theorem o_ou_nao_se_desfaz_com_um_bit :
    ¬ ∃ r : Bool × Bool → Bool,
      Function.Injective (fun p : Bool × Bool => ((p.1 || p.2), r p)) := by
  rintro ⟨r, hr⟩
  have e12 : ((true, true) : Bool × Bool) ≠ (true, false) := by decide
  have e13 : ((true, true) : Bool × Bool) ≠ (false, true) := by decide
  have e23 : ((true, false) : Bool × Bool) ≠ (false, true) := by decide
  rcases tres_em_dois (r (true, true)) (r (true, false)) (r (false, true)) with h | h | h
  · exact e12 (hr (a₁ := (true, true)) (a₂ := (true, false)) (by simp [h]))
  · exact e13 (hr (a₁ := (true, true)) (a₂ := (false, true)) (by simp [h]))
  · exact e23 (hr (a₁ := (true, false)) (a₂ := (false, true)) (by simp [h]))

end TGLExt.ARegraDeBooleNoPsibit

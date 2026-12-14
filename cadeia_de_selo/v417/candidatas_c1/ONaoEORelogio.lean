import Mathlib
import TGLExt.ABuscaQueLeOsCodigos

/-!
# O não é o relógio

A busca que lê os códigos só devolve palavra conferida. Este módulo diz o que isso faz do «não»:

* `a_busca_cala_na_formula_sem_solucao`: na fórmula sem solução a busca não devolve palavra,
  com orçamento nenhum.
* `o_orcamento_maior_nao_perde_a_palavra`: se a busca acha a palavra com um orçamento, acha com
  todo orçamento maior.
* `o_sim_sempre_chega`: toda fórmula satisfazível recebe a sua palavra com algum orçamento.
* `★ o_nao_e_o_relogio`: se `B` é um relógio do «sim» (toda fórmula satisfazível recebe a palavra
  dentro de `B`), então o veredito é falso exatamente quando a busca cala dentro de `B`.
* `se_algum_codigo_acha_depressa_o_silencio_e_o_nao`: se algum código acha depressa, o silêncio
  da busca dentro de `p + (número do código) + 1` é o veredito falso.

O «não» não pede outra máquina: pede o relógio do «sim». Sem relógio, o silêncio não é veredito.
O que NÃO está aqui: nenhum relógio polinomial. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.ONaoEORelogio

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.ABuscaQueLeOsCodigos
open Nat.Partrec

/-- Na fórmula sem solução a busca cala, com orçamento nenhum. -/
theorem a_busca_cala_na_formula_sem_solucao {f : Formula} (h : ¬ satisfazivel f) (K : ℕ) :
    buscaUniversal f K = Option.none := by
  cases hb : buscaUniversal f K with
  | none => rfl
  | some bs => exact absurd (a_busca_so_responde_na_formula_satisfazivel hb) h

/-- Se a busca acha a palavra com um orçamento, acha com todo orçamento maior. -/
theorem o_orcamento_maior_nao_perde_a_palavra {f : Formula} {K K' : ℕ} (hK : K ≤ K')
    (h : (buscaUniversal f K).isSome = true) : (buscaUniversal f K').isSome = true := by
  unfold buscaUniversal at h ⊢
  rw [List.findSome?_isSome_iff] at h ⊢
  obtain ⟨i, hi, h2⟩ := h
  rw [List.findSome?_isSome_iff] at h2
  obtain ⟨k, hk, h3⟩ := h2
  refine ⟨i, List.mem_range.mpr (lt_of_lt_of_le (List.mem_range.mp hi) hK), ?_⟩
  rw [List.findSome?_isSome_iff]
  exact ⟨k, List.mem_range.mpr (lt_of_lt_of_le (List.mem_range.mp hk) hK), h3⟩

/-- O código que escreve uma palavra dada devolve essa palavra, conferida, com algum combustível. -/
theorem o_codigo_que_escreve_a_palavra {f : Formula} {bs : List Bool}
    (h : verificaNaFita f bs = true) :
    ∃ k, palavraConferida f (Code.const (Encodable.encode bs)) k = Option.some bs := by
  have hmem : Encodable.encode bs ∈ Code.eval (Code.const (Encodable.encode bs)) (Encodable.encode f) := by
    rw [Code.eval_const]
    exact Part.mem_some _
  obtain ⟨k, hk⟩ := Code.evaln_complete.mp hmem
  refine ⟨k, ?_⟩
  have hk' : Code.evaln k (Code.const (Encodable.encode bs)) (Encodable.encode f)
      = Option.some (Encodable.encode bs) := hk
  unfold palavraConferida
  simp [hk', Encodable.encodek, h]

/-- O sim sempre chega: toda fórmula satisfazível recebe a sua palavra com algum orçamento. -/
theorem o_sim_sempre_chega {f : Formula} (h : satisfazivel f) :
    ∃ K, (buscaUniversal f K).isSome = true := by
  obtain ⟨bs, hbs⟩ := h
  obtain ⟨k, hk⟩ := o_codigo_que_escreve_a_palavra hbs
  exact ⟨max (Encodable.encode (Code.const (Encodable.encode bs))) k + 1,
    a_busca_alcanca_todo_codigo hk (by omega) (by omega)⟩

/-- ★ O não é o relógio: se toda fórmula satisfazível recebe a palavra dentro de `B`, o veredito
    é falso exatamente quando a busca cala dentro de `B`. -/
theorem o_nao_e_o_relogio (B : Formula → ℕ)
    (hB : ∀ f : Formula, satisfazivel f → (buscaUniversal f (B f)).isSome = true) (f : Formula) :
    decideSAT f = false ↔ buscaUniversal f (B f) = Option.none := by
  classical
  constructor
  · intro hd
    apply a_busca_cala_na_formula_sem_solucao
    intro hs
    have : decideSAT f = true := by
      unfold decideSAT
      exact decide_eq_true hs
    rw [this] at hd
    exact absurd hd (by simp)
  · intro hn
    unfold decideSAT
    apply decide_eq_false
    intro hs
    have := hB f hs
    rw [hn] at this
    exact absurd this (by simp)

/-- Se algum código acha depressa, o silêncio da busca dentro do orçamento
    `p + (número do código) + 1` é o veredito falso. -/
theorem se_algum_codigo_acha_depressa_o_silencio_e_o_nao {c : Code} {p : ℕ → ℕ}
    (h : AchaDepressa c p) (f : Formula) :
    decideSAT f = false ↔
      buscaUniversal f (p (codificaSoFormula f).length + Encodable.encode c + 1) = Option.none := by
  apply o_nao_e_o_relogio (fun g => p (codificaSoFormula g).length + Encodable.encode c + 1)
  intro g hg
  obtain ⟨bs, hbs, _⟩ := se_algum_codigo_acha_depressa_a_busca_tambem h g hg
  rw [hbs]
  rfl

end TGLExt.ONaoEORelogio

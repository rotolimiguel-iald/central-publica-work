import TGLExt.OFechoDaJanela
import TGLExt.OTerceiroLadoNaoFecha
import TGLExt.PalavraCNF418.Updated

/-!
# O leitor fiel (candidato, 15/12/2026)

Condição do autor: chamar de mentira um ato verdadeiro é o que não se admite. O leitor tem
três saídas. Diz «verdade» só com a palavra proposta conferida contra a fórmula; diz
«mentira» só com a cláusula vazia inscrita na sucessão; onde não leu, cala.

* `le σ k n t f`: `σ` propõe a palavra, `k` é a largura, `t` o número de sucessões.
* `★ nunca_chama_de_verdade_a_mentira`, `★ nunca_chama_de_mentira_a_verdade`: para todo `σ`,
  `k`, `n`, `t` e toda fórmula. Não há falso testemunho em nenhum dos dois sentidos.
* `so_cala_onde_nao_leu`.
* Onde a mentira é sempre lida em prazo contado: `no_triangulo_aberto_a_mentira_e_lida`,
  `na_janela_a_mentira_e_lida`.
* Onde a verdade é sempre lida: `com_a_palavra_erguida_a_verdade_e_lida` (o proponente é a
  ressurreição; cada referência é uma decisão sobre o resto, sem custo provado).

O que NÃO está aqui: que o leitor nunca cale em prazo polinomial para toda fórmula. Isso é a
cota, e segue aberta. A ligação com `1 − betatgl` não entra em enunciado booleano.
`AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OLeitorFiel

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.ODoisLadosEmPrazo TGLExt.OFechoDaJanela
open TGLExt.AMorteDoNomeEARessurreicaoDaPalavra

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

inductive Saida where
  | verdade | mentira | naoLido
  deriving DecidableEq

/-- O leitor fiel. -/
def le (σ : Fm → List Bool) (k n t : ℕ) (f : Fm) : Saida :=
  if verificaNaFita f (σ f) = true then Saida.verdade
  else if ([] : Cl) ∈ sucK k n t f then Saida.mentira
  else Saida.naoLido

theorem le_verdade (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (hv : verificaNaFita f (σ f) = true) : le σ k n t f = Saida.verdade := by
  unfold le
  rw [if_pos hv]

theorem le_mentira (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (hv : ¬ verificaNaFita f (σ f) = true) (hm : ([] : Cl) ∈ sucK k n t f) :
    le σ k n t f = Saida.mentira := by
  unfold le
  rw [if_neg hv, if_pos hm]

theorem le_cala (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (hv : ¬ verificaNaFita f (σ f) = true) (hm : ([] : Cl) ∉ sucK k n t f) :
    le σ k n t f = Saida.naoLido := by
  unfold le
  rw [if_neg hv, if_neg hm]

/-- ★ Nunca chama de verdade a mentira. -/
theorem nunca_chama_de_verdade_a_mentira (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (h : le σ k n t f = Saida.verdade) : satisfazivel f := by
  by_cases hv : verificaNaFita f (σ f) = true
  · exact ⟨σ f, hv⟩
  · by_cases hm : ([] : Cl) ∈ sucK k n t f
    · rw [le_mentira σ k n t f hv hm] at h
      cases h
    · rw [le_cala σ k n t f hv hm] at h
      cases h

/-- ★ Nunca chama de mentira a verdade. -/
theorem nunca_chama_de_mentira_a_verdade (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (h : le σ k n t f = Saida.mentira) : ¬ satisfazivel f := by
  by_cases hv : verificaNaFita f (σ f) = true
  · rw [le_verdade σ k n t f hv] at h
    cases h
  · by_cases hm : ([] : Cl) ∈ sucK k n t f
    · exact o_fecho_truncado_e_correto k n t f hm
    · rw [le_cala σ k n t f hv hm] at h
      cases h

/-- Só cala onde não leu. -/
theorem so_cala_onde_nao_leu (σ : Fm → List Bool) (k n t : ℕ) (f : Fm)
    (h : le σ k n t f = Saida.naoLido) :
    ¬ verificaNaFita f (σ f) = true ∧ ([] : Cl) ∉ sucK k n t f := by
  by_cases hv : verificaNaFita f (σ f) = true
  · rw [le_verdade σ k n t f hv] at h
    cases h
  · by_cases hm : ([] : Cl) ∈ sucK k n t f
    · rw [le_mentira σ k n t f hv hm] at h
      cases h
    · exact ⟨hv, hm⟩

/-- No triângulo aberto a mentira é sempre lida, em prazo contado. -/
theorem no_triangulo_aberto_a_mentira_e_lida (σ : Fm → List Bool) (n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hw : ∀ C ∈ f, C.length ≤ 2)
    (hns : ¬ satisfazivel f) :
    le σ 2 n (f.length + (2 * n + 1) ^ 2 + 1) f = Saida.mentira :=
  le_mentira σ 2 n _ f (fun hv => hns ⟨σ f, hv⟩)
    ((o_triangulo_aberto_em_prazo_contado n f hlim hw).mpr hns)

/-- Na janela a mentira é sempre lida, em prazo contado. -/
theorem na_janela_a_mentira_e_lida (σ : Fm → List Bool) (w n : ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hj : ∀ C ∈ f, janelaC w C)
    (hns : ¬ satisfazivel f) :
    le σ (4 * w) n (f.length + (2 * n + 1) ^ (4 * w) + 1) f = Saida.mentira :=
  le_mentira σ (4 * w) n _ f (fun hv => hns ⟨σ f, hv⟩)
    ((a_janela_em_prazo_contado w n f hlim hj).mpr hns)

/-- Com a palavra erguida a verdade é sempre lida. -/
theorem com_a_palavra_erguida_a_verdade_e_lida (k n t : ℕ) (f : Fm) (h : tem f n []) :
    le (fun g => ergue g n []) k n t f = Saida.verdade :=
  le_verdade _ k n t f (a_palavra_ressuscita f n [] h)

end TGLExt.OLeitorFiel

#print axioms TGLExt.OLeitorFiel.le_verdade
#print axioms TGLExt.OLeitorFiel.le_mentira
#print axioms TGLExt.OLeitorFiel.le_cala
#print axioms TGLExt.OLeitorFiel.nunca_chama_de_verdade_a_mentira
#print axioms TGLExt.OLeitorFiel.nunca_chama_de_mentira_a_verdade
#print axioms TGLExt.OLeitorFiel.so_cala_onde_nao_leu
#print axioms TGLExt.OLeitorFiel.no_triangulo_aberto_a_mentira_e_lida
#print axioms TGLExt.OLeitorFiel.na_janela_a_mentira_e_lida
#print axioms TGLExt.OLeitorFiel.com_a_palavra_erguida_a_verdade_e_lida

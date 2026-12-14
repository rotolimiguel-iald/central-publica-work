import Mathlib
import TGLExt.AFronteiraNaLinguaClassica

/-!
# A busca que lê os códigos

Uma só busca, escrita: com orçamento `K`, ela lê os códigos de número menor que `K`, roda cada
um sobre a fórmula com combustível menor que `K`, e só devolve a palavra que conferiu na fita.

* `a_busca_so_devolve_palavra_conferida`: toda palavra que a busca devolve satisfaz a fórmula.
* `a_busca_so_responde_na_formula_satisfazivel`: se a busca devolve palavra, a fórmula é
  satisfazível.
* `a_busca_alcanca_todo_codigo`: se um código acha a palavra com combustível `k`, a busca a
  acha com qualquer orçamento acima do número do código e de `k`.
* `★ se_algum_codigo_acha_depressa_a_busca_tambem`: se algum código acha a palavra de toda
  fórmula satisfazível com combustível coberto por `p` no comprimento da fita, esta busca a
  acha com orçamento `p + (número do código) + 1`. O número do código não depende da fórmula.

É a busca universal de Levin (1973) [KNOWN], no modelo de códigos da biblioteca matemática. O
combustível é o da avaliação limitada dessa biblioteca, não o passo da máquina de fita da casa;
a ponte entre os dois modelos não está aqui. A fórmula sem solução não recebe resposta desta
busca. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.ABuscaQueLeOsCodigos

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open Nat.Partrec

/-- A fórmula crua da casa. -/
abbrev Formula := List (List (ℕ × Bool))

/-- O que um código devolve sobre a fórmula com combustível `k`, lido como palavra de bits e
    conferido na fita: só fica a palavra que satisfaz a fórmula. -/
def palavraConferida (f : Formula) (c : Code) (k : ℕ) : Option (List Bool) :=
  match Code.evaln k c (Encodable.encode f) with
  | Option.none => Option.none
  | Option.some w =>
    match (Encodable.decode (α := List Bool) w) with
    | Option.none => Option.none
    | Option.some bs => if verificaNaFita f bs = true then Option.some bs else Option.none

/-- A busca que lê os códigos, com orçamento `K`: os códigos de número menor que `K`, cada um
    com combustível menor que `K`; devolve a primeira palavra conferida. -/
def buscaUniversal (f : Formula) (K : ℕ) : Option (List Bool) :=
  (List.range K).findSome? fun i =>
    (List.range K).findSome? fun k => palavraConferida f (Denumerable.ofNat Code i) k

/-- A palavra que fica foi conferida. -/
theorem a_palavra_que_fica_foi_conferida {f : Formula} {c : Code} {k : ℕ} {bs : List Bool}
    (h : palavraConferida f c k = some bs) : verificaNaFita f bs = true := by
  unfold palavraConferida at h
  split at h
  · simp at h
  · split at h
    · simp at h
    · split at h
      · rename_i hv
        simp at h
        rw [← h]
        exact hv
      · simp at h

/-- Toda palavra que a busca devolve satisfaz a fórmula. -/
theorem a_busca_so_devolve_palavra_conferida {f : Formula} {K : ℕ} {bs : List Bool}
    (h : buscaUniversal f K = some bs) : verificaNaFita f bs = true := by
  unfold buscaUniversal at h
  obtain ⟨i, _, hi⟩ := List.exists_of_findSome?_eq_some h
  obtain ⟨k, _, hk⟩ := List.exists_of_findSome?_eq_some hi
  exact a_palavra_que_fica_foi_conferida hk

/-- Se a busca devolve palavra, a fórmula é satisfazível. -/
theorem a_busca_so_responde_na_formula_satisfazivel {f : Formula} {K : ℕ} {bs : List Bool}
    (h : buscaUniversal f K = some bs) : satisfazivel f :=
  ⟨bs, a_busca_so_devolve_palavra_conferida h⟩

/-- Se um código acha a palavra com combustível `k`, a busca a acha com qualquer orçamento acima
    do número do código e de `k`. -/
theorem a_busca_alcanca_todo_codigo {f : Formula} {c : Code} {k : ℕ} {bs : List Bool}
    (h : palavraConferida f c k = some bs) {K : ℕ} (hc : Encodable.encode c < K) (hk : k < K) :
    (buscaUniversal f K).isSome = true := by
  unfold buscaUniversal
  rw [List.findSome?_isSome_iff]
  refine ⟨Encodable.encode c, List.mem_range.mpr hc, ?_⟩
  rw [List.findSome?_isSome_iff]
  refine ⟨k, List.mem_range.mpr hk, ?_⟩
  rw [Denumerable.ofNat_encode, h]
  rfl

/-- Um código acha depressa: para toda fórmula satisfazível, devolve uma palavra conferida com
    combustível coberto por `p` no comprimento da fita da fórmula. -/
def AchaDepressa (c : Code) (p : ℕ → ℕ) : Prop :=
  ∀ f : Formula, satisfazivel f →
    ∃ k, k ≤ p (codificaSoFormula f).length ∧ ∃ bs, palavraConferida f c k = some bs

/-- ★ Se algum código acha depressa, a busca que lê os códigos também: com o orçamento
    `p + (número do código) + 1` ela devolve uma palavra conferida em toda fórmula satisfazível. -/
theorem se_algum_codigo_acha_depressa_a_busca_tambem {c : Code} {p : ℕ → ℕ}
    (h : AchaDepressa c p) (f : Formula) (hf : satisfazivel f) :
    ∃ bs, buscaUniversal f (p (codificaSoFormula f).length + Encodable.encode c + 1) = some bs
      ∧ verificaNaFita f bs = true := by
  obtain ⟨k, hk, bs, hbs⟩ := h f hf
  have hs := a_busca_alcanca_todo_codigo hbs
    (K := p (codificaSoFormula f).length + Encodable.encode c + 1) (by omega) (by omega)
  obtain ⟨bs', hbs'⟩ := Option.isSome_iff_exists.mp hs
  exact ⟨bs', hbs', a_busca_so_devolve_palavra_conferida hbs'⟩

end TGLExt.ABuscaQueLeOsCodigos

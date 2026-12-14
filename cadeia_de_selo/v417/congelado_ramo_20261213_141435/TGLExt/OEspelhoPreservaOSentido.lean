import Mathlib
import TGLExt.AFronteiraNaLinguaClassica

/-!
# O espelho preserva o sentido; bijetora ou injetiva (oficina, 12/12/2026)

Pergunta do operador: «A TGL é bijetora: 1=1=V, 1=0=F. Será que está assim em P=NP? Ou só
injetiva?» Este módulo responde sobre as fórmulas da fronteira, e põe nelas a conjugação
(o espelho de paridade: troca o sinal de todo literal; no Nome, troca toda letra).

Bijetora ou injetiva:
* `as_duas_leis`: o sentido obedece às duas leis nos dois sentidos da seta
  (`decideSAT f = true ↔ satisfazivel f`, `decideSAT f = false ↔ ¬ satisfazivel f`).
* `o_sentido_e_sobrejetor` e `o_sentido_nao_e_injetor`: como mapa das fórmulas nos dois
  valores, o sentido é sobrejetor e NÃO é injetor; logo não é bijetor.
* `o_nome_nao_e_unico`: a mesma fórmula pode ter dois Nomes distintos; a seta
  sentido → Nome é uma escolha, não uma bijeção.

A conjugação nas fórmulas:
* `espelho_involucao`, `espelho_e_bijecao`, `espelho_nao_e_a_identidade`.
* `formula_espelhada`: o Nome conjugado lê a fórmula conjugada.
* `★ espelho_preserva_o_sentido`: `decideSAT (espelho f) = decideSAT f`.

Leitura: a conjugação é bijetora e é simetria DO sentido; por ser simetria dele, não o
distingue. Nenhuma contagem de passos aqui. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.OEspelhoPreservaOSentido

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- As duas leis, nos dois sentidos da seta. -/
theorem as_duas_leis (f : List (List (ℕ × Bool))) :
    (decideSAT f = true ↔ satisfazivel f) ∧ (decideSAT f = false ↔ ¬ satisfazivel f) := by
  constructor
  · simp [decideSAT]
  · simp [decideSAT]

theorem formula_vazia_e_verdadeira : decideSAT [] = true := by
  have h : satisfazivel [] := ⟨[], rfl⟩
  simpa [decideSAT] using h

theorem clausula_vazia_e_falsa : decideSAT [[]] = false := by
  have h : ¬ satisfazivel [[]] := by
    rintro ⟨bs, hb⟩
    simp [verificaNaFita] at hb
  simpa [decideSAT] using h

/-- O sentido alcança os dois valores. -/
theorem o_sentido_e_sobrejetor : Function.Surjective decideSAT := by
  intro b
  cases b with
  | true => exact ⟨[], formula_vazia_e_verdadeira⟩
  | false => exact ⟨[[]], clausula_vazia_e_falsa⟩

/-- O sentido não é injetor: fórmulas distintas têm o mesmo sentido. -/
theorem o_sentido_nao_e_injetor : ¬ Function.Injective decideSAT := by
  intro hinj
  have h1 : decideSAT [[(0, true)]] = true := by
    have h : satisfazivel [[(0, true)]] := ⟨[true], by simp [verificaNaFita]⟩
    simpa [decideSAT] using h
  have h2 : ([[(0, true)]] : List (List (ℕ × Bool))) = [] :=
    hinj (h1.trans formula_vazia_e_verdadeira.symm)
  cases h2

/-- O Nome não é único: uma fórmula, dois Nomes distintos do mesmo comprimento. -/
theorem o_nome_nao_e_unico :
    ∃ (f : List (List (ℕ × Bool))) (bs bs' : List Bool),
      bs ≠ bs' ∧ bs.length = bs'.length ∧
        verificaNaFita f bs = true ∧ verificaNaFita f bs' = true :=
  ⟨[], [true], [false], by decide, rfl, rfl, rfl⟩

/-- O espelho de paridade: troca o sinal de todo literal. -/
def espelho (f : List (List (ℕ × Bool))) : List (List (ℕ × Bool)) :=
  f.map fun C => C.map fun p => (p.1, !p.2)

theorem espelhoC_involucao :
    ∀ C : List (ℕ × Bool), (C.map fun p => (p.1, !p.2)).map (fun p => (p.1, !p.2)) = C
  | [] => rfl
  | p :: C => by
      have ih := espelhoC_involucao C
      rw [List.map_cons, List.map_cons, ih]
      simp

theorem espelho_involucao : ∀ f : List (List (ℕ × Bool)), espelho (espelho f) = f
  | [] => rfl
  | C :: f => by
      have ih := espelho_involucao f
      unfold espelho at ih ⊢
      rw [List.map_cons, List.map_cons, ih, espelhoC_involucao]

/-- O espelho é bijetor. -/
theorem espelho_e_bijecao : Function.Bijective espelho :=
  Function.Involutive.bijective espelho_involucao

/-- O espelho não é a identidade. -/
theorem espelho_nao_e_a_identidade : espelho ≠ id := by
  intro h
  have h1 : espelho [[(0, true)]] = [[(0, true)]] := by rw [h]; rfl
  have h2 : espelho [[(0, true)]] = [[(0, false)]] := rfl
  rw [h2] at h1
  simp at h1

theorem clausula_espelhada (bs : List Bool) :
    ∀ C : List (ℕ × Bool),
      ((C.map fun p => (p.1, !p.2)).any fun p => ((bs.map not)[p.1]? == some p.2)) =
        (C.any fun p => (bs[p.1]? == some p.2))
  | [] => rfl
  | (k, s) :: C => by
      have ih := clausula_espelhada bs C
      rw [List.map_cons, List.any_cons, List.any_cons, ih]
      congr 1
      show ((bs.map not)[k]? == some (!s)) = (bs[k]? == some s)
      rw [List.getElem?_map]
      rcases bs[k]? with _ | b
      · rfl
      · cases b <;> cases s <;> rfl

/-- O Nome conjugado lê a fórmula conjugada. -/
theorem formula_espelhada (bs : List Bool) :
    ∀ f : List (List (ℕ × Bool)),
      verificaNaFita (espelho f) (bs.map not) = verificaNaFita f bs
  | [] => rfl
  | C :: f => by
      have ih := formula_espelhada bs f
      unfold verificaNaFita espelho at ih ⊢
      rw [List.map_cons, List.all_cons, List.all_cons, ih, clausula_espelhada]

theorem satisfazivel_espelho (f : List (List (ℕ × Bool))) :
    satisfazivel (espelho f) ↔ satisfazivel f := by
  have ida : ∀ g : List (List (ℕ × Bool)), satisfazivel g → satisfazivel (espelho g) := by
    rintro g ⟨bs, h⟩
    exact ⟨bs.map not, by rw [formula_espelhada]; exact h⟩
  constructor
  · intro h
    have h2 := ida (espelho f) h
    rw [espelho_involucao] at h2
    exact h2
  · exact ida f

/-- ★ O espelho preserva o sentido. -/
theorem espelho_preserva_o_sentido (f : List (List (ℕ × Bool))) :
    decideSAT (espelho f) = decideSAT f := by
  have h := satisfazivel_espelho f
  by_cases hs : satisfazivel f
  · have h1 : decideSAT f = true := by simpa [decideSAT] using hs
    have h2 : decideSAT (espelho f) = true := by simpa [decideSAT] using h.mpr hs
    rw [h1, h2]
  · have hs' : ¬ satisfazivel (espelho f) := fun hh => hs (h.mp hh)
    have h1 : decideSAT f = false := by simpa [decideSAT] using hs
    have h2 : decideSAT (espelho f) = false := by simpa [decideSAT] using hs'
    rw [h1, h2]

end TGLExt.OEspelhoPreservaOSentido

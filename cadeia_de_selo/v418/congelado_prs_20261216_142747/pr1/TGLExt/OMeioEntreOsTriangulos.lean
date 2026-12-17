import TGLExt.ODoisLadosEmPrazo

/-!
# O meio entre os triângulos abertos (candidato, 15/12/2026)

Um meio é uma lista `S` de letras. Ocupá-lo é escolher uma face para cada letra (`ocup S`,
`2 ^ |S|` ocupações). Ocupado o meio por `τ`, a fórmula se reduz (`reduz τ f`: saem as
cláusulas já cumpridas e as faces negadas) e as faces ocupadas ficam inscritas como cláusulas
de um lado (`comMeio τ f`).

* `no_meio_ocupado_as_leituras_coincidem`: para a palavra que concorda com `τ`, ler `f` e ler
  `reduz τ f` é o mesmo.
* `com_o_meio`: `comMeio τ f` tem Nome ⇔ `f` tem Nome que concorda com `τ`.
* `as_ocupacoes_sao_duas_a_s`: `(ocup S).length = 2 ^ S.length`.
* `a_decisao_pelo_meio`: `f` tem Nome ⇔ alguma ocupação do meio deixa fórmula com Nome.
* `★ o_meio_que_abre_os_triangulos`: se toda ocupação do meio deixa só cláusulas de até dois
  lados, então `f` não tem Nome ⇔ em cada uma das `2 ^ |S|` ocupações a cláusula vazia está
  na sucessão de largura 2 de número `|g| + (2n+1)² + 1` (`g = comMeio τ f`).

O que NÃO está aqui: que exista meio pequeno; a medida pela cauda projetada (restos distintos
no corte), que pode ser muito menor que `2 ^ |S|`. O prazo conta sucessões, não passos de
fita. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OMeioEntreOsTriangulos

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.ODoisLadosEmPrazo

local notation "Cl" => List (ℕ × Bool)
local notation "Fm" => List (List (ℕ × Bool))

/-- A palavra `w` concorda com a ocupação `τ`. -/
def concorda (w : List Bool) (τ : Cl) : Prop := ∀ p ∈ τ, w[p.1]? = some p.2

/-- A fórmula com o meio ocupado por `τ`. -/
def reduz (τ : Cl) (f : Fm) : Fm :=
  (f.filter fun C => !(C.any fun p => decide (p ∈ τ))).map fun C =>
    C.filter fun p => !decide ((p.1, !p.2) ∈ τ)

/-- A redução mais as faces ocupadas, inscritas como cláusulas de um lado. -/
def comMeio (τ : Cl) (f : Fm) : Fm := reduz τ f ++ τ.map fun p => [p]

/-- As ocupações do meio `S`. -/
def ocup : List ℕ → List Cl
  | [] => [[]]
  | i :: S => ((ocup S).map fun τ => (i, true) :: τ) ++ ((ocup S).map fun τ => (i, false) :: τ)

theorem as_ocupacoes_sao_duas_a_s : ∀ S : List ℕ, (ocup S).length = 2 ^ S.length
  | [] => rfl
  | i :: S => by
      show (((ocup S).map fun τ => (i, true) :: τ) ++
        ((ocup S).map fun τ => (i, false) :: τ)).length = 2 ^ (S.length + 1)
      rw [List.length_append, List.length_map, List.length_map, as_ocupacoes_sao_duas_a_s S,
        Nat.pow_succ]
      omega

theorem as_letras_da_ocupacao : ∀ S : List ℕ, ∀ τ ∈ ocup S, ∀ p ∈ τ, p.1 ∈ S
  | [] => by
      intro τ hτ p hp
      rw [List.mem_singleton.mp hτ] at hp
      cases hp
  | i :: S => by
      intro τ hτ p hp
      have hτ' : τ ∈ ((ocup S).map fun τ => (i, true) :: τ) ++
          ((ocup S).map fun τ => (i, false) :: τ) := hτ
      rcases List.mem_append.mp hτ' with h | h
      · obtain ⟨τ0, h0, rfl⟩ := List.mem_map.mp h
        rcases List.mem_cons.mp hp with rfl | hp'
        · exact List.mem_cons_self
        · exact List.mem_cons_of_mem _ (as_letras_da_ocupacao S τ0 h0 p hp')
      · obtain ⟨τ0, h0, rfl⟩ := List.mem_map.mp h
        rcases List.mem_cons.mp hp with rfl | hp'
        · exact List.mem_cons_self
        · exact List.mem_cons_of_mem _ (as_letras_da_ocupacao S τ0 h0 p hp')

/-- Toda palavra longa o bastante concorda com uma ocupação. -/
theorem ha_ocupacao (w : List Bool) :
    ∀ S : List ℕ, (∀ i ∈ S, i < w.length) → ∃ τ, τ ∈ ocup S ∧ concorda w τ
  | [], _ => ⟨[], List.mem_singleton.mpr rfl, fun p hp => by cases hp⟩
  | i :: S, hS => by
      obtain ⟨τ', hτ', hc⟩ := ha_ocupacao w S (fun j hj => hS j (List.mem_cons_of_mem _ hj))
      obtain ⟨b, hb⟩ : ∃ b, w[i]? = some b :=
        ⟨_, List.getElem?_eq_getElem (hS i List.mem_cons_self)⟩
      refine ⟨(i, b) :: τ', ?_, ?_⟩
      · cases b with
        | true =>
            have h : ((i, true) :: τ') ∈ ((ocup S).map fun τ => (i, true) :: τ) ++
                ((ocup S).map fun τ => (i, false) :: τ) :=
              List.mem_append_left _ (List.mem_map.mpr ⟨τ', hτ', rfl⟩)
            exact h
        | false =>
            have h : ((i, false) :: τ') ∈ ((ocup S).map fun τ => (i, true) :: τ) ++
                ((ocup S).map fun τ => (i, false) :: τ) :=
              List.mem_append_right _ (List.mem_map.mpr ⟨τ', hτ', rfl⟩)
            exact h
      · intro p hp
        rcases List.mem_cons.mp hp with rfl | hp'
        · exact hb
        · exact hc p hp'

theorem nao_as_duas_faces (w : List Bool) (i : ℕ) (b : Bool) (h1 : w[i]? = some b)
    (h2 : w[i]? = some (!b)) : False := by
  rw [h1] at h2
  have e : b = !b := Option.some.inj h2
  revert e
  cases b <;> intro e <;> cases e

/-- ★ No meio ocupado as leituras coincidem. -/
theorem no_meio_ocupado_as_leituras_coincidem (τ : Cl) (f : Fm) (w : List Bool)
    (hc : concorda w τ) :
    verificaNaFita f w = true ↔ verificaNaFita (reduz τ f) w = true := by
  constructor
  · intro h
    refine (ver_sse _ w).mpr ?_
    intro C' hC'
    obtain ⟨C, hCf, rfl⟩ := List.mem_map.mp hC'
    have hC := (List.mem_filter.mp hCf).1
    obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w C ((ver_sse f w).mp h C hC)
    have hn : (q.1, !q.2) ∉ τ := fun hm =>
      nao_as_duas_faces w q.1 q.2 hqw (hc (q.1, !q.2) hm)
    refine cumpre_de_letra w _ q (List.mem_filter.mpr ⟨hq, ?_⟩) hqw
    rw [decide_eq_false hn]
    rfl
  · intro h
    refine (ver_sse f w).mpr ?_
    intro C hC
    cases hany : C.any (fun p => decide (p ∈ τ)) with
    | true =>
        obtain ⟨p, hp, hpt⟩ := List.any_eq_true.mp hany
        exact cumpre_de_letra w C p hp (hc p (of_decide_eq_true hpt))
    | false =>
        have hm : (C.filter fun p => !decide ((p.1, !p.2) ∈ τ)) ∈ reduz τ f :=
          List.mem_map.mpr ⟨C, List.mem_filter.mpr ⟨hC, by rw [hany]; rfl⟩, rfl⟩
        obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w _ ((ver_sse _ w).mp h _ hm)
        exact cumpre_de_letra w C q (List.mem_filter.mp hq).1 hqw

/-- A fórmula com o meio tem Nome ⇔ a fórmula tem Nome que concorda com o meio. -/
theorem com_o_meio (τ : Cl) (f : Fm) :
    satisfazivel (comMeio τ f) ↔ ∃ w, concorda w τ ∧ verificaNaFita f w = true := by
  constructor
  · rintro ⟨w, hw⟩
    have hall := (ver_sse _ w).mp hw
    have hc : concorda w τ := by
      intro p hp
      have hm : [p] ∈ comMeio τ f :=
        List.mem_append_right _ (List.mem_map.mpr ⟨p, hp, rfl⟩)
      obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w [p] (hall [p] hm)
      rw [List.mem_singleton.mp hq] at hqw
      exact hqw
    have hr : verificaNaFita (reduz τ f) w = true :=
      (ver_sse _ w).mpr (fun C hC => hall C (List.mem_append_left _ hC))
    exact ⟨w, hc, (no_meio_ocupado_as_leituras_coincidem τ f w hc).mpr hr⟩
  · rintro ⟨w, hc, hv⟩
    refine ⟨w, (ver_sse _ w).mpr ?_⟩
    intro C hC
    have hC' : C ∈ reduz τ f ++ τ.map (fun p => [p]) := hC
    rcases List.mem_append.mp hC' with h | h
    · exact (ver_sse _ w).mp ((no_meio_ocupado_as_leituras_coincidem τ f w hc).mp hv) C h
    · obtain ⟨p, hp, rfl⟩ := List.mem_map.mp h
      exact cumpre_de_letra w [p] p List.mem_cons_self (hc p hp)

theorem a_letra_fica (w l : List Bool) (i : ℕ) (b : Bool) (h : w[i]? = some b) :
    (w ++ l)[i]? = some b := by
  have hlt : i < w.length := by
    by_contra hcn
    rw [List.getElem?_eq_none (Nat.le_of_not_lt hcn)] at h
    cases h
  rw [List.getElem?_append_left hlt]
  exact h

theorem a_palavra_alongada_ainda_le (f : Fm) (w l : List Bool)
    (h : verificaNaFita f w = true) : verificaNaFita f (w ++ l) = true := by
  refine (ver_sse f _).mpr ?_
  intro C hC
  obtain ⟨q, hq, hqw⟩ := letra_de_cumpre w C ((ver_sse f w).mp h C hC)
  exact cumpre_de_letra _ C q hq (a_letra_fica w l q.1 q.2 hqw)

/-- A decisão pelo meio. -/
theorem a_decisao_pelo_meio (n : ℕ) (S : List ℕ) (f : Fm) (hS : ∀ i ∈ S, i < n) :
    satisfazivel f ↔ ∃ τ, τ ∈ ocup S ∧ satisfazivel (comMeio τ f) := by
  constructor
  · rintro ⟨w, hw⟩
    have hw' := a_palavra_alongada_ainda_le f w (List.replicate n false) hw
    have hlen : ∀ i ∈ S, i < (w ++ List.replicate n false).length := by
      intro i hi
      have := hS i hi
      rw [List.length_append, List.length_replicate]
      omega
    obtain ⟨τ, hτ, hc⟩ := ha_ocupacao _ S hlen
    exact ⟨τ, hτ, (com_o_meio τ f).mpr ⟨_, hc, hw'⟩⟩
  · rintro ⟨τ, _, hs⟩
    obtain ⟨w, _, hv⟩ := (com_o_meio τ f).mp hs
    exact ⟨w, hv⟩

theorem as_letras_da_reducao (τ : Cl) (f : Fm) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) : ∀ C ∈ reduz τ f, ∀ p ∈ C, p.1 < n := by
  intro C' hC' p hp
  obtain ⟨C, hCf, rfl⟩ := List.mem_map.mp hC'
  exact hlim C (List.mem_filter.mp hCf).1 p (List.mem_filter.mp hp).1

/-- ★ O meio que abre os triângulos. -/
theorem o_meio_que_abre_os_triangulos (n : ℕ) (S : List ℕ) (f : Fm)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) (hS : ∀ i ∈ S, i < n)
    (hab : ∀ τ ∈ ocup S, ∀ C ∈ reduz τ f, C.length ≤ 2) :
    ¬ satisfazivel f ↔ ∀ τ ∈ ocup S,
      ([] : Cl) ∈ sucK 2 n ((comMeio τ f).length + (2 * n + 1) ^ 2 + 1) (comMeio τ f) := by
  have tri : ∀ τ ∈ ocup S,
      (([] : Cl) ∈ sucK 2 n ((comMeio τ f).length + (2 * n + 1) ^ 2 + 1) (comMeio τ f) ↔
        ¬ satisfazivel (comMeio τ f)) := by
    intro τ hτ
    apply o_triangulo_aberto_em_prazo_contado n (comMeio τ f)
    · intro C hC p hp
      have hC' : C ∈ reduz τ f ++ τ.map (fun p => [p]) := hC
      rcases List.mem_append.mp hC' with h | h
      · exact as_letras_da_reducao τ f n hlim C h p hp
      · obtain ⟨q, hq, rfl⟩ := List.mem_map.mp h
        rw [List.mem_singleton.mp hp]
        exact hS q.1 (as_letras_da_ocupacao S τ hτ q hq)
    · intro C hC
      have hC' : C ∈ reduz τ f ++ τ.map (fun p => [p]) := hC
      rcases List.mem_append.mp hC' with h | h
      · exact hab τ hτ C h
      · obtain ⟨q, _, rfl⟩ := List.mem_map.mp h
        exact Nat.le_succ 1
  have hC := a_decisao_pelo_meio n S f hS
  constructor
  · intro h τ hτ
    exact (tri τ hτ).mpr (fun hs => h (hC.mpr ⟨τ, hτ, hs⟩))
  · intro h hs
    obtain ⟨τ, hτ, hs'⟩ := hC.mp hs
    exact (tri τ hτ).mp (h τ hτ) hs'

end TGLExt.OMeioEntreOsTriangulos

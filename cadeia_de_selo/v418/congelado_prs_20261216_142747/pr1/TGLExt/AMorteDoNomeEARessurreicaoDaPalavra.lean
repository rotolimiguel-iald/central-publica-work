import TGLExt.AFronteiraNaLinguaClassica
import Mathlib.Tactic

/-!
# A morte do Nome e a ressurreição da Palavra (candidato, 15/12/2026)

Formulação do autor: o Nome morre no posto para tornar-se sinal relativo; a Palavra
ressuscita como integral da reconstrução do sinal. Em tipo, para TODA fórmula `f`:

* `tem f r u`: lidas as letras de `u`, ainda há `r` letras que completam um Nome. É o sinal
  que atravessa (a projeção `P(y)`).
* `a_morte_da_letra`: `tem f (r+1) u ↔ tem f r (u ++ [false]) ∨ tem f r (u ++ [true])`, isto
  é, `P(y) = F(0,y) ∨ F(1,y)`.
* `referencia f r u`: a letra reconstruída, `x* = ¬F(0,y)`.
  `★ a_ressurreicao_da_letra`: se o sinal passa, a letra reconstruída o conserva.
* `ergue f r u`: a reconstrução das `r` letras, uma referência por letra.
  `★ a_palavra_ressuscita`: se `tem f r u`, a palavra erguida passa na verificação.
  `a_identidade_atravessa_uma_vez`: a palavra erguida é `u` seguida de exatamente `r` letras.
* O posto: `onde_as_faces_diferem_o_ocupante_e_a_referencia`,
  `onde_as_faces_coincidem_qualquer_ocupacao_serve`,
  `★ toda_regra_que_conserva_o_sinal_e_a_referencia` (o ocupante do posto é função das
  sobreviventes, forçado onde as faces não vivem juntas).
* A estrela: `o_nada_da_diferenca_comporta_dois` (diferença nula em `(0,0)` e em `(1,1)`,
  com estrelas distintas), `a_estrela_e_a_coincidencia_afirmada`.

O que NÃO está aqui: o custo de cada referência. Cada `referencia` é uma decisão sobre o
resto; são `r` ressurreições, e o preço está em calcular as referências, não em contá-las.
A leitura do colapso físico não é tipada. `AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AMorteDoNomeEARessurreicaoDaPalavra

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

local notation "Fm" => List (List (ℕ × Bool))

/-- O sinal que atravessa: lidas as letras de `u`, restam `r` que completam um Nome. -/
def tem (f : Fm) (r : ℕ) (u : List Bool) : Prop :=
  ∃ v : List Bool, v.length = r ∧ verificaNaFita f (u ++ v) = true

theorem tem_zero (f : Fm) (u : List Bool) : tem f 0 u ↔ verificaNaFita f u = true := by
  constructor
  · rintro ⟨v, hv, h⟩
    rw [List.eq_nil_of_length_eq_zero hv, List.append_nil] at h
    exact h
  · intro h
    exact ⟨[], rfl, by rw [List.append_nil]; exact h⟩

/-- A morte da letra: o sinal é a disjunção das duas faces. -/
theorem a_morte_da_letra (f : Fm) (r : ℕ) (u : List Bool) :
    tem f (r + 1) u ↔ tem f r (u ++ [false]) ∨ tem f r (u ++ [true]) := by
  constructor
  · rintro ⟨v, hv, h⟩
    cases v with
    | nil => exact absurd hv (Nat.succ_ne_zero r).symm
    | cons b v' =>
        have hv' : v'.length = r := Nat.succ.inj hv
        have h' : verificaNaFita f ((u ++ [b]) ++ v') = true := by
          rw [List.append_assoc]
          exact h
        cases b with
        | false => exact Or.inl ⟨v', hv', h'⟩
        | true => exact Or.inr ⟨v', hv', h'⟩
  · rintro (⟨v, hv, h⟩ | ⟨v, hv, h⟩)
    · rw [List.append_assoc] at h
      exact ⟨false :: v, congrArg Nat.succ hv, h⟩
    · rw [List.append_assoc] at h
      exact ⟨true :: v, congrArg Nat.succ hv, h⟩

open Classical in
/-- A referência: a letra reconstruída, `x* = ¬F(0,y)`. -/
noncomputable def referencia (f : Fm) (r : ℕ) (u : List Bool) : Bool :=
  if tem f r (u ++ [false]) then false else true

theorem referencia_pos (f : Fm) (r : ℕ) (u : List Bool) (h : tem f r (u ++ [false])) :
    referencia f r u = false := by
  unfold referencia
  exact if_pos h

theorem referencia_neg (f : Fm) (r : ℕ) (u : List Bool) (h : ¬ tem f r (u ++ [false])) :
    referencia f r u = true := by
  unfold referencia
  exact if_neg h

/-- ★ A ressurreição da letra: se o sinal passa, a letra reconstruída o conserva. -/
theorem a_ressurreicao_da_letra (f : Fm) (r : ℕ) (u : List Bool) (h : tem f (r + 1) u) :
    tem f r (u ++ [referencia f r u]) := by
  by_cases h0 : tem f r (u ++ [false])
  · rw [referencia_pos f r u h0]
    exact h0
  · rw [referencia_neg f r u h0]
    rcases (a_morte_da_letra f r u).mp h with h1 | h1
    · exact absurd h1 h0
    · exact h1

/-- A reconstrução das `r` letras, uma referência por letra. -/
noncomputable def ergue (f : Fm) : ℕ → List Bool → List Bool
  | 0, u => u
  | r + 1, u => ergue f r (u ++ [referencia f r u])

/-- ★ A Palavra ressuscita: se o sinal passa, a palavra erguida passa na verificação. -/
theorem a_palavra_ressuscita (f : Fm) :
    ∀ (r : ℕ) (u : List Bool), tem f r u → verificaNaFita f (ergue f r u) = true
  | 0, u, h => (tem_zero f u).mp h
  | r + 1, u, h =>
      a_palavra_ressuscita f r (u ++ [referencia f r u]) (a_ressurreicao_da_letra f r u h)

/-- A identidade atravessa uma vez: a palavra erguida é `u` seguida de exatamente `r`
letras, uma por referência. -/
theorem a_identidade_atravessa_uma_vez (f : Fm) :
    ∀ (r : ℕ) (u : List Bool), ∃ v : List Bool, ergue f r u = u ++ v ∧ v.length = r
  | 0, u => ⟨[], (List.append_nil u).symm, rfl⟩
  | r + 1, u => by
      obtain ⟨v, e, hl⟩ := a_identidade_atravessa_uma_vez f r (u ++ [referencia f r u])
      refine ⟨referencia f r u :: v, ?_, congrArg Nat.succ hl⟩
      show ergue f r (u ++ [referencia f r u]) = u ++ referencia f r u :: v
      rw [e, List.append_assoc]
      rfl

/-- Do Nome inteiro: se há Nome de `n` letras, as `n` ressurreições o escrevem. -/
theorem do_sinal_ao_nome (f : Fm) (n : ℕ) (h : tem f n []) :
    verificaNaFita f (ergue f n []) = true ∧ (ergue f n []).length = n := by
  refine ⟨a_palavra_ressuscita f n [] h, ?_⟩
  obtain ⟨v, e, hl⟩ := a_identidade_atravessa_uma_vez f n []
  rw [e, List.nil_append]
  exact hl

/-! ## O posto só guarda sinal relativo -/

/-- Onde as faces diferem, o ocupante do posto é forçado: é a referência. -/
theorem onde_as_faces_diferem_o_ocupante_e_a_referencia (f : Fm) (r : ℕ) (u : List Bool)
    (b : Bool) (h : tem f r (u ++ [b])) (hn : ¬ tem f r (u ++ [!b])) :
    referencia f r u = b := by
  cases b with
  | false => exact referencia_pos f r u h
  | true => exact referencia_neg f r u hn

/-- Onde as faces coincidem e vivem, qualquer ocupação serve. -/
theorem onde_as_faces_coincidem_qualquer_ocupacao_serve (f : Fm) (r : ℕ) (u : List Bool)
    (h0 : tem f r (u ++ [false])) (h1 : tem f r (u ++ [true])) :
    ∀ b : Bool, tem f r (u ++ [b]) := by
  intro b
  cases b with
  | false => exact h0
  | true => exact h1

/-- ★ O ocupante do posto é relativo: toda regra que conserva o sinal é função das letras
sobreviventes e coincide com a referência onde as duas faces não vivem juntas. -/
theorem toda_regra_que_conserva_o_sinal_e_a_referencia (f : Fm) (r : ℕ)
    (ρ : List Bool → Bool) (hρ : ∀ u, tem f (r + 1) u → tem f r (u ++ [ρ u]))
    (u : List Bool) (h : tem f (r + 1) u)
    (hnd : ¬ (tem f r (u ++ [false]) ∧ tem f r (u ++ [true]))) :
    ρ u = referencia f r u := by
  have h1 := hρ u h
  have h2 := a_ressurreicao_da_letra f r u h
  cases hr : ρ u with
  | false =>
      cases hx : referencia f r u with
      | false => rfl
      | true =>
          rw [hr] at h1
          rw [hx] at h2
          exact absurd ⟨h1, h2⟩ hnd
  | true =>
      cases hx : referencia f r u with
      | false =>
          rw [hr] at h1
          rw [hx] at h2
          exact absurd ⟨h2, h1⟩ hnd
      | true => rfl

/-! ## A estrela -/

/-- O nada da diferença comporta `(0,0)` e `(1,1)`; a estrela os distingue. -/
theorem o_nada_da_diferenca_comporta_dois :
    (false ^^ false) = (true ^^ true) ∧ (false && false) ≠ (true && true) := by decide

/-- A estrela é a coincidência afirmada: as faces coincidem e a face é 1. -/
theorem a_estrela_e_a_coincidencia_afirmada :
    ∀ a b : Bool, (a && b) = true ↔ ((a ^^ b) = false ∧ a = true) := by decide

end TGLExt.AMorteDoNomeEARessurreicaoDaPalavra

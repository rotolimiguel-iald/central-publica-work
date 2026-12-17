import TGLExt.Psibit
import TGLExt.AParidadeDoPsibitEmH4

/-!
# O psibit da órbita, em H4 (candidato, 15/12/2026)

A ponte entre `TGLExt.Psibit` (v395: o código `(peso, sign v₀, sign v₁)` da órbita do Um pela
matriz-S, «bijeção de conjuntos, não isomorfismo de Hilbert») e `H4`.

* `estado`: os dois sinais do código, como par de bits na convenção do código executável
  (`[L<0]`, `[∂L>0]`); `ketDoCodigo c := ket (estado c)`.
* `os_sinais_do_codigo`: fora dos eixos, os sinais `sL`, `sV`, `par` do par de bits são a
  Palavra, o Verbo e o produto deles no código.
* `★ a_orbita_visita_os_quatro_kets`: todo ket de `H4` é o ket do código de algum ângulo
  (fora dos eixos).
* `★ a_paridade_da_orbita_e_o_autovalor`: fora dos eixos, o ket do código de `θ` é
  autovetor do operador `paridade` com autovalor `rhoParity θ` (a paridade da densidade,
  `sign(v₀·v₁)`, que o colapso perde em `Psibit.the_collapse_loses_exactly_the_parity`).
* `o_ket_esquece_o_peso`: o ket só guarda os dois sinais; o peso (a parte contínua do
  código) fica fora de `H4`.

O QUE ISTO É E O QUE NÃO É: é a parte DISCRETA do código (2 bits) posta como base ortonormal
de um espaço de Hilbert, com a paridade como operador. NÃO é um isomorfismo de Hilbert
entre a órbita (um círculo real) e `H4`: a órbita não é espaço vetorial e o peso não entra.
A frase do cabeçalho de `Psibit.lean` continua valendo para a órbita inteira.

Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OPsibitDaOrbitaEmH4

open TGLExt.Psibit TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4

/-- Os dois sinais do código como par de bits: `[palavra < 0]`, `[verbo > 0]`. -/
def estado (c : Code) : Bool × Bool := (decide (c.word = -1), decide (c.verb = 1))

/-- O ket do código. -/
noncomputable def ketDoCodigo (c : Code) : H4 := ket (estado c)

theorem os_sinais_aux : ∀ a b : SignType, a ≠ 0 → b ≠ 0 →
    ((a : ℤ) = sL (decide (a = -1), decide (b = 1)))
    ∧ ((b : ℤ) = sV (decide (a = -1), decide (b = 1)))
    ∧ (((a * b : SignType) : ℤ) = par (decide (a = -1), decide (b = 1))) := by
  decide

/-- Fora dos eixos, os sinais do par de bits são a Palavra, o Verbo e o produto. -/
theorem os_sinais_do_codigo (c : Code) (hw : c.word ≠ 0) (hv : c.verb ≠ 0) :
    ((c.word : ℤ) = sL (estado c)) ∧ ((c.verb : ℤ) = sV (estado c))
    ∧ (((c.word * c.verb : SignType) : ℤ) = par (estado c)) :=
  os_sinais_aux c.word c.verb hw hv

/-- ★ A órbita visita os quatro kets. -/
theorem a_orbita_visita_os_quatro_kets (p : Bool × Bool) :
    ∃ θ : ℝ, (codeAmp θ).word ≠ 0 ∧ (codeAmp θ).verb ≠ 0 ∧ ketDoCodigo (codeAmp θ) = ket p := by
  rcases p with ⟨a, b⟩
  obtain ⟨θ, h1, h2⟩ := the_orbit_visits_all_four_states
    (if a then -1 else 1) (if b then 1 else -1)
    (by cases a <;> decide) (by cases b <;> decide)
  refine ⟨θ, ?_, ?_, ?_⟩
  · rw [h1]; cases a <;> decide
  · rw [h2]; cases b <;> decide
  · unfold ketDoCodigo estado
    rw [h1, h2]
    cases a <;> cases b <;> rfl

theorem cast_sign_int (s : SignType) : ((s : ℤ) : ℂ) = (s : ℂ) := by
  cases s <;> simp

/-- ★ Fora dos eixos, o ket do código é autovetor da paridade com autovalor `rhoParity θ`. -/
theorem a_paridade_da_orbita_e_o_autovalor (θ : ℝ)
    (hw : (codeAmp θ).word ≠ 0) (hv : (codeAmp θ).verb ≠ 0) :
    paridade (ketDoCodigo (codeAmp θ)) = ((rhoParity θ : SignType) : ℂ) • ketDoCodigo (codeAmp θ) := by
  unfold ketDoCodigo
  rw [(os_kets_sao_autovetores _).2.2, rhoParity_eq_product,
    ← (os_sinais_do_codigo (codeAmp θ) hw hv).2.2, cast_sign_int]

/-- O ket só guarda os dois sinais: códigos de pesos diferentes com os mesmos sinais têm o
    mesmo ket. -/
theorem o_ket_esquece_o_peso (c d : Code) (hw : c.word = d.word) (hv : c.verb = d.verb) :
    ketDoCodigo c = ketDoCodigo d := by
  unfold ketDoCodigo estado
  rw [hw, hv]

end TGLExt.OPsibitDaOrbitaEmH4

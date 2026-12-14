import TGLExt.XorPsibit

/-!
# Condição de contorno {[1=1=Verdadeiro][1=0=Falso]} e sinal do ponto de retorno

Tipagem sem contradição aritmética:
- `verdadeiro` corresponde à coincidência `a = b` (`XOR = false`, ângulo `+π/4`, `returnSign = +1`);
- `falso` corresponde ao contraste `a ≠ b` (`XOR = true`, ângulo `-π/4`, `returnSign = -1`),
  que aciona o ponto de retorno sob a reflexão controlada.

CORREÇÃO DE SINAL: `returnSign` é uma convenção nova para o retorno. Na órbita de
`Psibit`, `rhoParity(+π/4) = −1` e `rhoParity(−π/4) = +1`; logo `returnSign` é
`-rhoParity` nos representantes, não `rhoParity`. A inversão de sinal provada aqui
não é, sozinha, uma prova do anticomutador físico `{Z_∂, R} = 0`.
-/

set_option autoImplicit false

namespace TGLExt.BoundaryReturnSignal

open TGLExt.Psibit
open TGLExt.XorPsibit

/-- Os dois ramos da condição de contorno lidos pelo psibit. -/
inductive BoundaryVerdict
  | verdadeiro
  | falso
  deriving DecidableEq, Repr

/-- Leitura de contorno: `XOR = false` (coincidência) ↦ `verdadeiro`;
    `XOR = true` (contraste / retorno) ↦ `falso`. -/
noncomputable def boundaryRead (a b : Bool) : BoundaryVerdict :=
  if readVerb (codeAmp (transportedAngle a b)) then .falso else .verdadeiro

/-- Sinal do ponto de retorno: `+1` na coincidência, `-1` no contraste.
    Não confundir com `rhoParity`: nos representantes, `returnSign = -rhoParity`. -/
def returnSign : BoundaryVerdict → Int
  | .verdadeiro => 1
  | .falso => -1

/-- Ramo `[1=1=Verdadeiro]`: ocorre exatamente quando `a = b`. -/
theorem boundaryRead_verdadeiro_iff (a b : Bool) :
    boundaryRead a b = .verdadeiro ↔ a = b := by
  unfold boundaryRead
  rw [xor_read_by_psibit]
  cases a <;> cases b <;> simp

/-- Ramo `[1=0=Falso]`: ocorre exatamente quando `a ≠ b` (contraste). -/
theorem boundaryRead_falso_iff (a b : Bool) :
    boundaryRead a b = .falso ↔ a ≠ b := by
  unfold boundaryRead
  rw [xor_read_by_psibit]
  cases a <;> cases b <;> simp

/-- ★ PARTIÇÃO DE CONTORNO `{[1=1=Verdadeiro][1=0=Falso]}`:
    exaustiva e mutuamente exclusiva. -/
theorem boundary_partition (a b : Bool) :
    (boundaryRead a b = .verdadeiro ∧ a = b) ∨
    (boundaryRead a b = .falso ∧ a ≠ b) := by
  cases a <;> cases b <;> simp [boundaryRead, xor_read_by_psibit]

/-- ★ SINAL DO PONTO DE RETORNO (anticomutação sob reflexão):
    inverter o controle troca os dois colchetes e inverte o sinal (`±1 ↦ ∓1`). -/
theorem return_sign_flips_under_reflection (a b : Bool) :
    returnSign (boundaryRead a (!b)) = - returnSign (boundaryRead a b) := by
  cases a <;> cases b <;> simp [boundaryRead, xor_read_by_psibit, returnSign]

/-- Os dois ramos da condição de contorno carregam o mesmo peso `1/2`. -/
theorem boundary_weight_is_half (a b : Bool) :
    (codeAmp (transportedAngle a b)).weight = 1 / 2 := by
  rw [transportedAngle_eq, weight_bit]

/-- ★ SEM LEITOR A CONDIÇÃO DE CONTORNO DESAPARECE:
    o colapso diagonal (`diagExpect`) apaga a distinção entre `verdadeiro` e `falso`. -/
theorem collapse_erases_boundary_condition :
    ¬ ∃ M : Matrix (Fin 2) (Fin 2) ℂ → BoundaryVerdict, ∀ a b : Bool,
      M (diagExpect (rhoOut (transportedAngle a b))) = boundaryRead a b := by
  rintro ⟨M, hM⟩
  have h0 := hM false false
  have h1 := hM true false
  rw [transportedAngle_eq] at h0 h1
  simp [boundaryRead, xor_read_by_psibit] at h0 h1
  have heq := congrArg M collapse_bits_collapse_together
  rw [h0, h1] at heq
  cases heq

#print axioms boundaryRead_verdadeiro_iff
#print axioms boundaryRead_falso_iff
#print axioms boundary_partition
#print axioms return_sign_flips_under_reflection
#print axioms boundary_weight_is_half
#print axioms collapse_erases_boundary_condition

end TGLExt.BoundaryReturnSignal

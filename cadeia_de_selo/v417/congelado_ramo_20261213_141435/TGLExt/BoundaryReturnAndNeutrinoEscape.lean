import TGLExt.XorPsibit
import TGLExt.AndToffoliPsibit

/-!
# BoundaryReturnAndNeutrinoEscape — dualidade da luz e escape neutrínico

Este módulo compõe, sem novos axiomas, a leitura XOR, a condição de contorno,
a suficiência de identidade e a porta Toffoli já apresentadas na v417.

No canal neutrínico, a matemática é apenas a de três matrizes 4×4:
`Zpar = Z⊗I`, `Qem = I⊗Z` e `Lν = X⊗I`. A identificação física de UNSAT com
o neutrino é [ONTO/CONJECTURE], não um teorema sobre a natureza.

Correção de sinal: `returnSign` é a convenção do retorno. Nos representantes,
`returnSign = -rhoParity`; ele não é identificado com `rhoParity`.

Nenhum enunciado aqui afirma P=NP, uma cota polinomial para SAT ou CONFIRMED.
-/

set_option autoImplicit false

namespace TGLExt.BoundaryReturnAndNeutrinoEscape

open TGLExt TGLExt.Psibit TGLExt.XorPsibit
open TGLExt.AndToffoliPsibit

/-- Os dois ramos da condição de contorno. -/
inductive BoundaryVerdict where
  | verdadeiro | falso
  deriving DecidableEq, Repr

/-- XOR falso lê coincidência; XOR verdadeiro lê contraste. -/
noncomputable def boundaryRead (a b : Bool) : BoundaryVerdict :=
  if readVerb (codeAmp (transportedAngle a b)) then .falso else .verdadeiro

/-- O sinal de retorno é uma convenção própria, distinta de `rhoParity`. -/
def returnSign : BoundaryVerdict → Int
  | .verdadeiro => 1
  | .falso => -1

/-- O ramo verdadeiro ocorre exatamente quando `a = b`. -/
theorem boundaryRead_verdadeiro_iff (a b : Bool) :
    boundaryRead a b = .verdadeiro ↔ a = b := by
  unfold boundaryRead
  rw [xor_read_by_psibit]
  cases a <;> cases b <;> simp

/-- O ramo falso ocorre exatamente quando `a ≠ b`. -/
theorem boundaryRead_falso_iff (a b : Bool) :
    boundaryRead a b = .falso ↔ a ≠ b := by
  unfold boundaryRead
  rw [xor_read_by_psibit]
  cases a <;> cases b <;> simp

/-- A partição de contorno é exaustiva e exclusiva. -/
theorem boundary_partition (a b : Bool) :
    (boundaryRead a b = .verdadeiro ∧ a = b) ∨
      (boundaryRead a b = .falso ∧ a ≠ b) := by
  cases a <;> cases b <;> simp [boundaryRead, xor_read_by_psibit]

/-- Inverter o controle troca os ramos e inverte o sinal de retorno. -/
theorem return_sign_flips_under_reflection (a b : Bool) :
    returnSign (boundaryRead a (!b)) = -returnSign (boundaryRead a b) := by
  cases a <;> cases b <;> simp [boundaryRead, xor_read_by_psibit, returnSign]

/-- Os dois ramos carregam o mesmo peso `1/2`. -/
theorem boundary_weight_is_half (a b : Bool) :
    (codeAmp (transportedAngle a b)).weight = 1 / 2 := by
  rw [transportedAngle_eq, weight_bit]

/-- Nenhuma função apenas pós-colapso recupera XOR. -/
theorem no_post_collapse_xor_machine :
    ¬ ∃ M : Matrix (Fin 2) (Fin 2) ℂ → Bool, ∀ a b : Bool,
      M (diagExpect (rhoOut (transportedAngle a b))) = Bool.xor a b := by
  rintro ⟨M, hM⟩
  have h0 := hM false false
  have h1 := hM true false
  rw [transportedAngle_eq] at h0 h1
  simp only [Bool.xor_false] at h0 h1
  have heq := congrArg M collapse_bits_collapse_together
  rw [h0, h1] at heq
  cases heq

/-- Nenhuma função apenas do peso recupera XOR. -/
theorem no_weight_only_xor_machine :
    ¬ ∃ M : ℝ → Bool, ∀ a b : Bool,
      M (codeAmp (transportedAngle a b)).weight = Bool.xor a b := by
  rintro ⟨M, hM⟩
  have h0 := hM false false
  have h1 := hM true false
  rw [transportedAngle_eq] at h0 h1
  simp only [Bool.xor_false] at h0 h1
  have hw : (codeAmp (bitAngle false)).weight = (codeAmp (bitAngle true)).weight := by
    rw [weight_bit false, weight_bit true]
  have heq := congrArg M hw
  rw [h0, h1] at heq
  cases heq

/-- O colapso apaga a condição de contorno: não há leitor apenas pós-colapso. -/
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

/-- Uma redução é suficiente para a identidade se o leitor a recupera exatamente. -/
structure IdentityPreservingChannel (State Boundary Id : Type) where
  ident : State → Id
  compress : State → Boundary
  read : Boundary → Id
  preserves_identity : ∀ s : State, read (compress s) = ident s

/-- A instância XOR preserva a identidade sem reconstruir o par de entrada. -/
noncomputable def xorIdentityChannel : IdentityPreservingChannel (Bool × Bool) Code Bool where
  ident p := Bool.xor p.1 p.2
  compress p := codeAmp (transportedAngle p.1 p.2)
  read c := readVerb c
  preserves_identity p := xor_read_by_psibit p.1 p.2

/-- A redução não é injetiva: `(0,0)` e `(1,1)` têm o mesmo código e a mesma identidade. -/
theorem xorIdentityChannel_not_injective :
    ¬ Function.Injective xorIdentityChannel.compress := by
  intro hinj
  have h : xorIdentityChannel.compress (false, false) =
           xorIdentityChannel.compress (true, true) := by
    simp [xorIdentityChannel, transportedAngle_eq]
  have heq := hinj h
  cases heq

/-- Suficiência sem pureza: identidade exata apesar de compressão não injetiva. -/
theorem reductive_yet_identity_preserving :
    (∀ p : Bool × Bool,
      xorIdentityChannel.read (xorIdentityChannel.compress p) = xorIdentityChannel.ident p) ∧
      ¬ Function.Injective xorIdentityChannel.compress :=
  ⟨xorIdentityChannel.preserves_identity, xorIdentityChannel_not_injective⟩

/-- Reexportação da porta não-linear AND, lida antes do colapso. -/
theorem and_read_here (a b : Bool) :
    readVerb (codeAmp (andAngle a b)) = Bool.and a b :=
  and_read_by_psibit a b

/-- Reexportação da Toffoli: `c XOR (a AND b)`. -/
theorem toffoli_read_here (a b c : Bool) :
    readVerb (codeAmp (toffoliAngle a b c)) = Bool.xor c (Bool.and a b) :=
  toffoli_read_by_psibit a b c

/-- A Toffoli restaura o peso `1/2` no alvo. -/
theorem toffoli_weight_here (a b c : Bool) :
    (codeAmp (toffoliAngle a b c)).weight = 1 / 2 :=
  weight_toffoli a b c

/-- A norma do alvo permanece unitária. -/
theorem toffoli_unit_here (a b c : Bool) :
    (v (toffoliAngle a b c)).1 ^ 2 + (v (toffoliAngle a b c)).2 ^ 2 = 1 :=
  toffoli_is_unit a b c

/-! ## O canal neutrínico: álgebra 4×4, sem identificação física no kernel -/

/-- Matriz de Pauli X sobre dois níveis. -/
def pauliX : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; 1, 0]

/-- Matriz de Pauli Z sobre dois níveis. -/
def pauliZ : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, -1]

/-- O canal `Lν = X⊗I`. -/
def Lnu : Matrix (Fin 4) (Fin 4) ℝ := !![0, 0, 1, 0; 0, 0, 0, 1; 1, 0, 0, 0; 0, 1, 0, 0]

/-- A paridade `Z⊗I`. -/
def Zpar : Matrix (Fin 4) (Fin 4) ℝ := !![1, 0, 0, 0; 0, 1, 0, 0; 0, 0, -1, 0; 0, 0, 0, -1]

/-- A carga `I⊗Z`. -/
def Qem : Matrix (Fin 4) (Fin 4) ℝ := !![1, 0, 0, 0; 0, -1, 0, 0; 0, 0, 1, 0; 0, 0, 0, -1]

/-- O canal é ímpar na paridade: `{Zpar, Lν} = 0`. -/
theorem L_nu_anticommutes_parity : Zpar * Lnu + Lnu * Zpar = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Zpar, Lnu, Matrix.mul_apply, Fin.sum_univ_four]

/-- O canal é neutro na carga: `[Qem, Lν] = 0`. -/
theorem L_nu_commutes_charge : Qem * Lnu - Lnu * Qem = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Qem, Lnu, Matrix.mul_apply, Fin.sum_univ_four]

/-- `LνᵀLν = I ≠ 0`: o dissipador associado não é o operador nulo. -/
theorem L_nu_involution_dissipative : Lnu.transpose * Lnu = 1 ∧ Lnu.transpose * Lnu ≠ 0 := by
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Lnu, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_four, Matrix.one_apply] <;>
      norm_num
  · intro h
    have h00 := congrFun (congrFun h 0) 0
    simp [Lnu, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_four] at h00

/-- Síntese algébrica do escape: contraste, paridade ímpar e neutralidade de carga.
    A leitura física UNSAT ↔ neutrino permanece [ONTO/CONJECTURE]. -/
theorem unsat_escape_coupling :
    (returnSign .falso = -1)
      ∧ (Zpar * Lnu + Lnu * Zpar = 0)
      ∧ (Qem * Lnu - Lnu * Qem = 0)
      ∧ (Lnu.transpose * Lnu ≠ 0) :=
  ⟨rfl, L_nu_anticommutes_parity, L_nu_commutes_charge, L_nu_involution_dissipative.2⟩

#print axioms no_post_collapse_xor_machine
#print axioms no_weight_only_xor_machine
#print axioms collapse_erases_boundary_condition
#print axioms reductive_yet_identity_preserving
#print axioms and_read_here
#print axioms toffoli_read_here
#print axioms L_nu_anticommutes_parity
#print axioms L_nu_commutes_charge
#print axioms L_nu_involution_dissipative
#print axioms unsat_escape_coupling

end TGLExt.BoundaryReturnAndNeutrinoEscape

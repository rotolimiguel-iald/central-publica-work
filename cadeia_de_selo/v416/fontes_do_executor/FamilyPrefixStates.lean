import FamilyInitialField
import BootstrapDescentShift
import BootstrapPointRead

set_option autoImplicit false

/-! Concrete low-coordinate spectra used by the two branches of the family.
These lemmas establish local invariants; reachability and recurrence are not
asserted by the prefix definitions. -/

namespace TGLExt.BootstrapFamilyPrefixStates

open TGLExt.TraducaoTuring TGLExt.AparedeDoPassoIngenuo
open TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyInitialField
open TGLExt.BootstrapDescentShift TGLExt.BootstrapLowPrefixShift

variable {m : ℕ}

theorem inserir_literal_nil (l : Literal m) :
    inserirEscalonado (literalEquation l) [] = [literalEquation l] := by
  simp [inserirEscalonado, reduzirNova, literalEquation, bitPivo_literal]

theorem reduzir_literal_singleton (a b : Literal m) (hne : a.var ≠ b.var) :
    reduzirNova (mascaraDeLiteral b) (valorDeLiteral b) [literalEquation a] =
      literalEquation b := by
  simp [reduzirNova, literalEquation, bitPivo_literal, mascaraDeLiteral, hne]

theorem inserir_literal_singleton (a b : Literal m) (hne : a.var ≠ b.var) :
    inserirEscalonado (literalEquation b) [literalEquation a] =
      [literalEquation b, literalEquation a] := by
  unfold inserirEscalonado
  change (match bitPivo
      (reduzirNova (mascaraDeLiteral b) (valorDeLiteral b) [literalEquation a]).1 with
    | none => [literalEquation a]
    | some q =>
      reduzirNova (mascaraDeLiteral b) (valorDeLiteral b) [literalEquation a] ::
        [literalEquation a].map (fun p : (Fin m → Bool) × ZMod 2 =>
          if p.1 q then
            (xorPonto p.1
              (reduzirNova (mascaraDeLiteral b) (valorDeLiteral b) [literalEquation a]).1,
             p.2 + (reduzirNova (mascaraDeLiteral b) (valorDeLiteral b)
               [literalEquation a]).2) else p)) = _
  rw [reduzir_literal_singleton a b hne]
  simp [literalEquation, bitPivo_literal, mascaraDeLiteral, Ne.symm hne]

theorem oEscalonado_pair_literals (a b : Literal m) (hne : a.var ≠ b.var) :
    oEscalonado [literalEquation a, literalEquation b] =
      [literalEquation b, literalEquation a] := by
  simp only [oEscalonado, List.foldl_cons, List.foldl_nil]
  rw [inserir_literal_nil, inserir_literal_singleton a b hne]

theorem resurrection_pair_literals (a b : Literal m) (hne : a.var ≠ b.var)
    (j : Fin m) :
    ressurreicaoConstrutiva [literalEquation a, literalEquation b] j =
      if j = b.var then b.pos else if j = a.var then a.pos else false := by
  unfold ressurreicaoConstrutiva
  rw [oEscalonado_pair_literals a b hne]
  by_cases hbj : j = b.var
  · subst j
    cases hp : b.pos <;>
      simp [pontoConstruido, literalEquation, bitPivo_literal, valorDeLiteral, hp]
  · by_cases haj : j = a.var
    · subst j
      cases hp : a.pos <;>
        simp [pontoConstruido, literalEquation, bitPivo_literal, valorDeLiteral,
          hbj, Ne.symm hbj, hp]
    · simp [pontoConstruido, literalEquation, bitPivo_literal,
        hbj, Ne.symm hbj, haj, Ne.symm haj]

def lowIndex (hm : 4 ≤ m) (i : Fin 4) : Fin m :=
  ⟨i.val, Nat.lt_of_lt_of_le i.isLt hm⟩

def lowLiteral (hm : 4 ≤ m) (i : Fin 4) (positive : Bool) : Literal m :=
  ⟨lowIndex hm i, positive⟩

def prefixCNF (hm : 4 ≤ m) : CNF m :=
  [[lowLiteral hm 0 true, lowLiteral hm 1 true],
   [lowLiteral hm 0 false, lowLiteral hm 2 true],
   [lowLiteral hm 1 false, lowLiteral hm 3 true]]

def prefixAC (hm : 4 ≤ m) : Espectro2 m :=
  [literalEquation (lowLiteral hm 0 true), literalEquation (lowLiteral hm 2 true)]

def prefixBD (hm : 4 ≤ m) : Espectro2 m :=
  [literalEquation (lowLiteral hm 1 true), literalEquation (lowLiteral hm 3 true)]

theorem lowIndex_ne (hm : 4 ≤ m) (i j : Fin 4) (hij : i ≠ j) :
    lowIndex hm i ≠ lowIndex hm j := by
  intro h
  apply hij
  exact Fin.ext (congrArg (fun x : Fin m => x.val) h)

theorem resurrection_AC (hm : 4 ≤ m) (j : Fin m) :
    ressurreicaoConstrutiva (prefixAC hm) j =
      (decide (j = lowIndex hm 2) || decide (j = lowIndex hm 0)) := by
  rw [prefixAC, resurrection_pair_literals _ _
    (lowIndex_ne hm 0 2 (by decide))]
  simp only [lowLiteral]
  by_cases h2 : j = lowIndex hm 2 <;>
    by_cases h0 : j = lowIndex hm 0 <;> simp_all

theorem resurrection_BD (hm : 4 ≤ m) (j : Fin m) :
    ressurreicaoConstrutiva (prefixBD hm) j =
      (decide (j = lowIndex hm 3) || decide (j = lowIndex hm 1)) := by
  rw [prefixBD, resurrection_pair_literals _ _
    (lowIndex_ne hm 1 3 (by decide))]
  simp only [lowLiteral]
  by_cases h3 : j = lowIndex hm 3 <;>
    by_cases h1 : j = lowIndex hm 1 <;> simp_all

end TGLExt.BootstrapFamilyPrefixStates

#print axioms TGLExt.BootstrapFamilyPrefixStates.oEscalonado_pair_literals
#print axioms TGLExt.BootstrapFamilyPrefixStates.resurrection_AC
#print axioms TGLExt.BootstrapFamilyPrefixStates.resurrection_BD

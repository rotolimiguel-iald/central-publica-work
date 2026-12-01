import FamilyPrefixStates

set_option autoImplicit false

namespace TGLExt.BootstrapFamilyPrefixInvariants

open TGLExt.TraducaoTuring TGLExt.AparedeDoPassoIngenuo
open TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyInitialField
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapDescentShift
open TGLExt.BootstrapLowPrefixShift

variable {m : ℕ}

@[simp] theorem lowIndex_eq_iff (hm : 4 ≤ m) (i j : Fin 4) :
    lowIndex hm i = lowIndex hm j ↔ i = j := by
  constructor
  · intro h
    exact Fin.ext (congrArg (fun x : Fin m => x.val) h)
  · intro h; rw [h]

theorem reducao_pair_free (a b l : Literal m) (hab : a.var ≠ b.var)
    (hla : l.var ≠ a.var) (hlb : l.var ≠ b.var) :
    reducaoLiteral [literalEquation a, literalEquation b] l = literalEquation l := by
  unfold reducaoLiteral
  rw [oEscalonado_pair_literals a b hab]
  simp only [reduzirNova, List.foldl_cons, List.foldl_nil,
    literalEquation, bitPivo_literal]
  simp [mascaraDeLiteral, Ne.symm hla, Ne.symm hlb]

theorem reducao_pair_first (a b : Literal m) (hab : a.var ≠ b.var) :
    reducaoLiteral [literalEquation a, literalEquation b] a =
      ((fun _ => false), 0) := by
  unfold reducaoLiteral
  rw [oEscalonado_pair_literals a b hab]
  simp only [reduzirNova, List.foldl_cons, List.foldl_nil,
    literalEquation, bitPivo_literal]
  have hv : valorDeLiteral a + valorDeLiteral a = 0 := by
    cases hp : a.pos <;> norm_num [valorDeLiteral, hp] <;> decide
  simp [mascaraDeLiteral, hab, Ne.symm hab, TGLExt.AInvarianciaDaLeitura.xorPonto_self, hv]

theorem reducao_pair_second (a b : Literal m) (hab : a.var ≠ b.var) :
    reducaoLiteral [literalEquation a, literalEquation b] b =
      ((fun _ => false), 0) := by
  unfold reducaoLiteral
  rw [oEscalonado_pair_literals a b hab]
  simp only [reduzirNova, List.foldl_cons, List.foldl_nil,
    literalEquation, bitPivo_literal]
  have hv : valorDeLiteral b + valorDeLiteral b = 0 := by
    cases hp : b.pos <;> norm_num [valorDeLiteral, hp] <;> decide
  simp [mascaraDeLiteral, hab, Ne.symm hab, TGLExt.AInvarianciaDaLeitura.xorPonto_self, hv]

theorem implicada_pair_first (a b : Literal m) (hab : a.var ≠ b.var) :
    literalImplicada [literalEquation a, literalEquation b] a = true := by
  unfold literalImplicada
  rw [reducao_pair_first a b hab]
  simp [bitPivo]

theorem implicada_pair_second (a b : Literal m) (hab : a.var ≠ b.var) :
    literalImplicada [literalEquation a, literalEquation b] b = true := by
  unfold literalImplicada
  rw [reducao_pair_second a b hab]
  simp [bitPivo]

theorem implicada_pair_free (a b l : Literal m) (hab : a.var ≠ b.var)
    (hla : l.var ≠ a.var) (hlb : l.var ≠ b.var) :
    literalImplicada [literalEquation a, literalEquation b] l = false := by
  unfold literalImplicada
  rw [reducao_pair_free a b l hab hla hlb]
  simp [literalEquation, bitPivo_literal]

theorem proibida_pair_free (a b l : Literal m) (hab : a.var ≠ b.var)
    (hla : l.var ≠ a.var) (hlb : l.var ≠ b.var) :
    literalProibida [literalEquation a, literalEquation b] l = false := by
  unfold literalProibida
  rw [reducao_pair_free a b l hab hla hlb]
  simp [literalEquation, bitPivo_literal]

theorem lowLiteral_support (hm : 4 ≤ m) (i : Fin 4) (p : Bool) :
    lowMask (literalEquation (lowLiteral hm i p)).1 := by
  intro j hj
  have hne : j ≠ lowIndex hm i := by
    intro h
    have heq := congrArg (fun x : Fin m => x.val) h
    have hi := i.isLt
    simp only [lowIndex] at heq
    omega
  simp [literalEquation, lowLiteral, mascaraDeLiteral, hne]

theorem prefixAC_low (hm : 4 ≤ m) : lowSpectrum (prefixAC hm) := by
  intro e he
  rcases (by simpa [prefixAC] using he) with rfl | rfl <;>
    apply lowLiteral_support

theorem prefixBD_low (hm : 4 ≤ m) : lowSpectrum (prefixBD hm) := by
  intro e he
  rcases (by simpa [prefixBD] using he) with rfl | rfl <;>
    apply lowLiteral_support

theorem prefixCNF_low (hm : 4 ≤ m) : lowCNF (prefixCNF hm) := by
  intro C hC l hl
  simp only [prefixCNF, List.mem_cons, List.not_mem_nil, or_false] at hC
  rcases hC with rfl | rfl | rfl <;>
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hl <;>
    rcases hl with rfl | rfl <;> norm_num [lowLiteral, lowIndex]

theorem prefixAC_satisfies (hm : 4 ≤ m) :
    prefixSatisfied (prefixCNF hm) (ressurreicaoConstrutiva (prefixAC hm)) := by
  intro C hC
  simp only [prefixCNF, List.mem_cons, List.not_mem_nil, or_false] at hC
  rcases hC with rfl | rfl | rfl <;>
    simp [satisfeita, Literal.vale, lowLiteral, resurrection_AC]

theorem prefixBD_satisfies (hm : 4 ≤ m) :
    prefixSatisfied (prefixCNF hm) (ressurreicaoConstrutiva (prefixBD hm)) := by
  intro C hC
  simp only [prefixCNF, List.mem_cons, List.not_mem_nil, or_false] at hC
  rcases hC with rfl | rfl | rfl <;>
    simp [satisfeita, Literal.vale, lowLiteral, resurrection_BD]

end TGLExt.BootstrapFamilyPrefixInvariants

#print axioms TGLExt.BootstrapFamilyPrefixInvariants.reducao_pair_first
#print axioms TGLExt.BootstrapFamilyPrefixInvariants.reducao_pair_second
#print axioms TGLExt.BootstrapFamilyPrefixInvariants.proibida_pair_free
#print axioms TGLExt.BootstrapFamilyPrefixInvariants.prefixAC_satisfies
#print axioms TGLExt.BootstrapFamilyPrefixInvariants.prefixBD_satisfies

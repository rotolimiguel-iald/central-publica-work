import FamilyPrefixInvariants
import BootstrapLowLiteralShift

set_option autoImplicit false

namespace TGLExt.BootstrapFamilyPrefixField

open TGLExt.TraducaoTuring TGLExt.AparedeDoPassoIngenuo
open TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.OSinalDeRetorno TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyInitialField
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixInvariants
open TGLExt.BootstrapDescentShift TGLExt.BootstrapLowPrefixShift

variable {m : ℕ}

theorem pair_resurrection_serves (a b : Literal m) (hab : a.var ≠ b.var) :
    serveEspectro2 (ressurreicaoConstrutiva [literalEquation a, literalEquation b])
      [literalEquation a, literalEquation b] = true := by
  have ha : ressurreicaoConstrutiva [literalEquation a, literalEquation b] a.var =
      a.pos := by simp [resurrection_pair_literals a b hab, hab]
  have hb : ressurreicaoConstrutiva [literalEquation a, literalEquation b] b.var =
      b.pos := by simp [resurrection_pair_literals a b hab]
  change ((paridade2 (ressurreicaoConstrutiva [literalEquation a, literalEquation b])
      (mascaraDeLiteral a) == valorDeLiteral a) &&
    ((paridade2 (ressurreicaoConstrutiva [literalEquation a, literalEquation b])
      (mascaraDeLiteral b) == valorDeLiteral b) && true)) = true
  rw [paridade2_mascaraLiteral, paridade2_mascaraLiteral, ha, hb]
  simp [valorDeLiteral]

theorem prefixAC_serves (hm : 4 ≤ m) :
    serveEspectro2 (ressurreicaoConstrutiva (prefixAC hm)) (prefixAC hm) = true :=
  pair_resurrection_serves _ _ (lowIndex_ne hm 0 2 (by decide))

theorem prefixBD_serves (hm : 4 ≤ m) :
    serveEspectro2 (ressurreicaoConstrutiva (prefixBD hm)) (prefixBD hm) = true :=
  pair_resurrection_serves _ _ (lowIndex_ne hm 1 3 (by decide))

theorem proibida_pair_second (a b : Literal m) (hab : a.var ≠ b.var) :
    literalProibida [literalEquation a, literalEquation b] b = false := by
  unfold literalProibida
  rw [reducao_pair_second a b hab]
  simp [bitPivo]

theorem prefixAC_free (hm : 4 ≤ m) (i : Fin 4) (hi0 : i ≠ 0) (hi2 : i ≠ 2)
    (pos : Bool) :
    literalImplicada (prefixAC hm) (lowLiteral hm i pos) = false ∧
      literalProibida (prefixAC hm) (lowLiteral hm i pos) = false := by
  have hab := lowIndex_ne hm 0 2 (by decide)
  have hia := lowIndex_ne hm i 0 hi0
  have hib := lowIndex_ne hm i 2 hi2
  exact ⟨implicada_pair_free _ _ _ hab hia hib,
    proibida_pair_free _ _ _ hab hia hib⟩

theorem prefixBD_free (hm : 4 ≤ m) (i : Fin 4) (hi1 : i ≠ 1) (hi3 : i ≠ 3)
    (pos : Bool) :
    literalImplicada (prefixBD hm) (lowLiteral hm i pos) = false ∧
      literalProibida (prefixBD hm) (lowLiteral hm i pos) = false := by
  have hab := lowIndex_ne hm 1 3 (by decide)
  have hia := lowIndex_ne hm i 1 hi1
  have hib := lowIndex_ne hm i 3 hi3
  exact ⟨implicada_pair_free _ _ _ hab hia hib,
    proibida_pair_free _ _ _ hab hia hib⟩

theorem prefixAC_field_stopped (hm : 4 ≤ m) :
    passoDePropagacaoEm (prefixAC hm) (prefixCNF hm) = none := by
  have ha : literalImplicada (prefixAC hm) (lowLiteral hm 0 true) = true :=
    implicada_pair_first _ _ (lowIndex_ne hm 0 2 (by decide))
  have hc : literalImplicada (prefixAC hm) (lowLiteral hm 2 true) = true :=
    implicada_pair_second _ _ (lowIndex_ne hm 0 2 (by decide))
  have hb := prefixAC_free hm 1 (by decide) (by decide) false
  have hd := prefixAC_free hm 3 (by decide) (by decide) true
  simp [prefixCNF, passoDePropagacaoEm, passoDePropagacao, ha, hc,
    hb.1, hb.2, hd.1, hd.2]

theorem prefixBD_field_stopped (hm : 4 ≤ m) :
    passoDePropagacaoEm (prefixBD hm) (prefixCNF hm) = none := by
  have hb : literalImplicada (prefixBD hm) (lowLiteral hm 1 true) = true :=
    implicada_pair_first _ _ (lowIndex_ne hm 1 3 (by decide))
  have hd : literalImplicada (prefixBD hm) (lowLiteral hm 3 true) = true :=
    implicada_pair_second _ _ (lowIndex_ne hm 1 3 (by decide))
  have ha := prefixBD_free hm 0 (by decide) (by decide) false
  have hc := prefixBD_free hm 2 (by decide) (by decide) true
  simp [prefixCNF, passoDePropagacaoEm, passoDePropagacao, hb, hd,
    ha.1, ha.2, hc.1, hc.2]

theorem prefixAC_not_condemned (hm : 4 ≤ m) :
    campoCondena (prefixCNF hm) (prefixAC hm) = false := by
  have hbp := (prefixAC_free hm 1 (by decide) (by decide) true).2
  have hbn := (prefixAC_free hm 1 (by decide) (by decide) false).2
  have hc : literalProibida (prefixAC hm) (lowLiteral hm 2 true) = false :=
    proibida_pair_second _ _ (lowIndex_ne hm 0 2 (by decide))
  simp [campoCondena, prefixCNF, clausulaCondenada, hbp, hbn, hc]

theorem prefixBD_not_condemned (hm : 4 ≤ m) :
    campoCondena (prefixCNF hm) (prefixBD hm) = false := by
  have hap := (prefixBD_free hm 0 (by decide) (by decide) true).2
  have han := (prefixBD_free hm 0 (by decide) (by decide) false).2
  have hd : literalProibida (prefixBD hm) (lowLiteral hm 3 true) = false :=
    proibida_pair_second _ _ (lowIndex_ne hm 1 3 (by decide))
  simp [campoCondena, prefixCNF, clausulaCondenada, hap, han, hd]

end TGLExt.BootstrapFamilyPrefixField

#print axioms TGLExt.BootstrapFamilyPrefixField.prefixAC_serves
#print axioms TGLExt.BootstrapFamilyPrefixField.prefixBD_serves
#print axioms TGLExt.BootstrapFamilyPrefixField.prefixAC_field_stopped
#print axioms TGLExt.BootstrapFamilyPrefixField.prefixBD_field_stopped
#print axioms TGLExt.BootstrapFamilyPrefixField.prefixAC_not_condemned
#print axioms TGLExt.BootstrapFamilyPrefixField.prefixBD_not_condemned

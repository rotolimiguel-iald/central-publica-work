import FamilyPrefixField
import BootstrapCanonicalDescentShift

set_option autoImplicit false
set_option maxHeartbeats 1200000

/-! Exact faithful descents before entering either disjoint suffix context.
The suffix CNF is arbitrary. No bound on complete bootstrap executions is asserted. -/
namespace TGLExt.BootstrapFamilyPrefixDescent

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.ADescidaComEspectro
open TGLExt.AparedeDoPassoIngenuo TGLExt.AMorteEARessurreicao
open TGLExt.OPassoFiel TGLExt.OSolverGF2 TGLExt.OSinalDeRetorno
open TGLExt.BootstrapFamilyContext TGLExt.BootstrapFamilyInitialField
open TGLExt.BootstrapFamilyPrefixStates TGLExt.BootstrapFamilyPrefixInvariants
open TGLExt.BootstrapCanonicalDescentShift

variable {m : ℕ}

def singlePoint (hm : 4 ≤ m) (i : Fin 4) : Fin m → Bool :=
  fun j => decide (j = lowIndex hm i)

def singleSpectrum (hm : 4 ≤ m) (i : Fin 4) : Espectro2 m :=
  [literalEquation (lowLiteral hm i true)]

theorem resurrection_single (hm : 4 ≤ m) (i : Fin 4) :
    ressurreicaoConstrutiva (singleSpectrum hm i) = singlePoint hm i := by
  funext j
  simp only [singleSpectrum, ressurreicaoConstrutiva, oEscalonado,
    List.foldl_cons, List.foldl_nil, inserir_literal_nil]
  by_cases hj : j = lowIndex hm i
  · subst j
    simp [pontoConstruido, literalEquation, bitPivo_literal, lowLiteral,
      valorDeLiteral, singlePoint]
  · simp [pontoConstruido, literalEquation, bitPivo_literal, lowLiteral,
      valorDeLiteral, singlePoint, hj, Ne.symm hj]

theorem first_at_zero (hm : 4 ≤ m) (F : CNF m) :
    primeiraSemPar (prefixCNF hm ++ F) (fun _ => false) =
      some [lowLiteral hm 0 true, lowLiteral hm 1 true] := by
  simp [primeiraSemPar, prefixCNF, satisfeita, Literal.vale, lowLiteral]

theorem first_at_a (hm : 4 ≤ m) (F : CNF m) :
    primeiraSemPar (prefixCNF hm ++ F) (singlePoint hm 0) =
      some [lowLiteral hm 0 false, lowLiteral hm 2 true] := by
  simp [primeiraSemPar, prefixCNF, satisfeita, Literal.vale, lowLiteral, singlePoint]

theorem first_at_b (hm : 4 ≤ m) (F : CNF m) :
    primeiraSemPar (prefixCNF hm ++ F) (singlePoint hm 1) =
      some [lowLiteral hm 1 false, lowLiteral hm 3 true] := by
  simp [primeiraSemPar, prefixCNF, satisfeita, Literal.vale, lowLiteral, singlePoint]

theorem flip_zero_single (hm : 4 ≤ m) (i : Fin 4) :
    virar (lowIndex hm i) (fun _ => false) = singlePoint hm i := by
  funext j
  by_cases hj : j = lowIndex hm i
  · subst j; simp [virar, singlePoint]
  · simp [virar, singlePoint, hj, Ne.symm hj]

theorem flip_single_zero (hm : 4 ≤ m) (i : Fin 4) :
    virar (lowIndex hm i) (singlePoint hm i) = (fun _ => false) := by
  rw [← flip_zero_single, virar_duplo]

theorem zero_does_not_serve_single (hm : 4 ≤ m) (i : Fin 4) :
    serveEspectro2 (fun _ => false) (singleSpectrum hm i) = false := by
  change ((paridade2 (fun _ => false) (mascaraDeLiteral (lowLiteral hm i true)) ==
    valorDeLiteral (lowLiteral hm i true)) && true) = false
  rw [paridade2_mascaraLiteral]
  simp [valorDeLiteral, lowLiteral]

theorem step_at_a_fixed (hm : 4 ≤ m) (F : CNF m) (L : List (List (Fin m))) :
    passoFiel (prefixCNF hm ++ F) (singleSpectrum hm 0) L (singlePoint hm 0) =
      (L, singlePoint hm 0) := by
  rw [passoFiel, first_at_a]
  by_cases hs : sombraDe [lowLiteral hm 0 false, lowLiteral hm 2 true] ∈ L
  · simp [hs]
  · simp only [hs, ↓reduceIte, lowLiteral]
    rw [flip_single_zero, zero_does_not_serve_single]
    simp

theorem step_at_b_fixed (hm : 4 ≤ m) (F : CNF m) (L : List (List (Fin m))) :
    passoFiel (prefixCNF hm ++ F) (singleSpectrum hm 1) L (singlePoint hm 1) =
      (L, singlePoint hm 1) := by
  rw [passoFiel, first_at_b]
  by_cases hs : sombraDe [lowLiteral hm 1 false, lowLiteral hm 3 true] ∈ L
  · simp [hs]
  · simp only [hs, ↓reduceIte, lowLiteral]
    rw [flip_single_zero, zero_does_not_serve_single]
    simp

theorem descent_at_a_fixed (hm : 4 ≤ m) (F : CNF m) (fuel : ℕ) :
    descerGenerico passoFiel (prefixCNF hm ++ F) (singleSpectrum hm 0)
      fuel ([], singlePoint hm 0) = ([], singlePoint hm 0) :=
  pinado_persiste_generico passoFiel _ _ _ (step_at_a_fixed hm F []) fuel

theorem descent_at_b_fixed (hm : 4 ≤ m) (F : CNF m) (fuel : ℕ) :
    descerGenerico passoFiel (prefixCNF hm ++ F) (singleSpectrum hm 1)
      fuel ([], singlePoint hm 1) = ([], singlePoint hm 1) :=
  pinado_persiste_generico passoFiel _ _ _ (step_at_b_fixed hm F []) fuel

theorem empty_descent_two (hm : 4 ≤ m) (F : CNF m) :
    descerGenerico passoFiel (prefixCNF hm ++ F) [] 2 ([], fun _ => false) =
      ([sombraDe [lowLiteral hm 0 false, lowLiteral hm 2 true],
        sombraDe [lowLiteral hm 0 true, lowLiteral hm 1 true]], fun _ => false) := by
  have hfirst : passoFiel (prefixCNF hm ++ F) [] [] (fun _ => false) =
      ([sombraDe [lowLiteral hm 0 true, lowLiteral hm 1 true]], singlePoint hm 0) := by
    rw [passoFiel, first_at_zero]
    simp only [List.not_mem_nil, ↓reduceIte, serveEspectro2, List.all_nil,
      Bool.true_eq, lowLiteral]
    rw [flip_zero_single]
  simp only [descerGenerico, hfirst]
  rw [passoFiel, first_at_a]
  have hs : sombraDe [lowLiteral hm 0 false, lowLiteral hm 2 true] ∉
      [sombraDe [lowLiteral hm 0 true, lowLiteral hm 1 true]] := by
    simp [sombraDe, lowLiteral]
  simp only [hs, ↓reduceIte, serveEspectro2, List.all_nil, lowLiteral]
  rw [flip_single_zero]
  simp [sombraDe]

theorem empty_descent_two_fixed (hm : 4 ≤ m) (F : CNF m) :
    passoFiel (prefixCNF hm ++ F) []
      [sombraDe [lowLiteral hm 0 false, lowLiteral hm 2 true],
       sombraDe [lowLiteral hm 0 true, lowLiteral hm 1 true]] (fun _ => false) =
      ([sombraDe [lowLiteral hm 0 false, lowLiteral hm 2 true],
        sombraDe [lowLiteral hm 0 true, lowLiteral hm 1 true]], fun _ => false) := by
  rw [passoFiel, first_at_zero]
  simp

theorem canonical_empty_descent_point (hm : 4 ≤ m) (F : CNF m) :
    (canonicalDescent (prefixCNF hm ++ F) [] (fun _ => false)).2 =
      (fun _ => false) := by
  have hlen : (prefixCNF hm ++ F).length = 2 + (1 + F.length) := by
    simp [prefixCNF]; omega
  unfold canonicalDescent
  rw [hlen, descer_add_generico, empty_descent_two]
  rw [pinado_persiste_generico passoFiel _ _ _ (empty_descent_two_fixed hm F)]

#print axioms resurrection_single
#print axioms descent_at_a_fixed
#print axioms descent_at_b_fixed
#print axioms canonical_empty_descent_point

end TGLExt.BootstrapFamilyPrefixDescent

import TGLExt.Oficina418.ProjetorEstrela
/-!
A name built from the two evaluations before the conjunction is read.
Any proper, nonempty projection may be used as the reference.
-/
set_option autoImplicit false
namespace Palavra418
open Matrix TGLExt TGLExt.Identidade TGLExt.APonteAoTM2 TGLExt.AEstrela
open TGLExt.Psibit TGLExt.AndToffoliPsibit TGLExt.XorPsibit
open ThreeZeros418 StarProjector418 StarLift418 IALD.PsiBitNaFronteira
noncomputable section

def pairName (N : Nome (Fin 2)) (a b : Bool) : Nome (Fin 2) where
  P := event N.P a b
  reflexo := event_hermitian N a b
  releitura := by
    have hp : (1 - N.P) * (1 - N.P) = 1 - N.P := by
      rw [sub_mul, one_mul, mul_sub, mul_one, N.releitura, sub_self, sub_zero]
    cases a <;> cases b <;> simp [event, hp, N.releitura]

theorem oracle_pair (N : Nome (Fin 2)) (ne : N.P ≠ 0) (proper : N.P ≠ 1)
    (a b : Bool) : palavra (pairName N a b) ↔ (a && b) = true := by
  rw [palavra_iff_faithful]
  have hc : (1 : Matrix (Fin 2) (Fin 2) ℂ) - N.P ≠ 1 := by
    intro h
    exact ne (sub_eq_self.mp h)
  cases a <;> cases b <;> simp [pairName,event,hc,proper]

def wordName (N : Nome (Fin 2)) (f : Formula) (w : List Bool) : Nome (Fin 2) :=
  pairName N (verificaNaFita f w) (verificaNaFita f (w.map not))

theorem oracle_word (N : Nome (Fin 2)) (ne : N.P ≠ 0) (proper : N.P ≠ 1)
    (f : Formula) (w : List Bool) :
    palavra (wordName N f w) ↔ verificaNaFita (estrela f) w = true := by
  rw [wordName,oracle_pair N ne proper,ler_a_estrela]

theorem oracle_psibit (N : Nome (Fin 2)) (ne : N.P ≠ 0) (proper : N.P ≠ 1)
    (f : Formula) (w : List Bool) :
    palavra (wordName N f w) ↔
      readVerb (codeAmp (andAngle (verificaNaFita f w)
        (verificaNaFita f (w.map not)))) = true := by
  rw [psibit_reads_star,oracle_word N ne proper]

theorem oracle_independent (N M : Nome (Fin 2)) (ne : N.P ≠ 0) (proper : N.P ≠ 1)
    (me : M.P ≠ 0) (mp : M.P ≠ 1) (f : Formula) (w : List Bool) :
    palavra (wordName N f w) ↔ palavra (wordName M f w) := by
  rw [oracle_word N ne proper, oracle_word M me mp]

theorem same_name_iff (N : Nome (Fin 2)) (ne : N.P ≠ 0) (proper : N.P ≠ 1)
    (f : Formula) (w : List Bool) :
    euSou (Fin 2) = oQueSou (wordName N f w) ↔ record f w = .both := by
  rw [← palavra_iff_coincidence,oracle_word N ne proper,star_marks_both]

theorem paired_words (N : Nome (Fin 2)) (ne : N.P ≠ 0) (proper : N.P ≠ 1)
    (f : Formula) (w : List Bool) (hw : w ≠ []) (h : palavra (wordName N f w)) :
    w.map not ≠ w ∧ palavra (wordName N f (w.map not)) := by
  refine ⟨o_nome_nao_e_o_proprio_espelho w hw, ?_⟩
  rw [oracle_word N ne proper,ler_a_estrela,oposta_da_oposta,Bool.and_comm]
  rw [oracle_word N ne proper,ler_a_estrela] at h
  exact h

end
end Palavra418

#print axioms Palavra418.oracle_pair
#print axioms Palavra418.oracle_word
#print axioms Palavra418.oracle_psibit
#print axioms Palavra418.oracle_independent
#print axioms Palavra418.same_name_iff
#print axioms Palavra418.paired_words

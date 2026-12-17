import TGLExt.PalavraCNF418.Lift
import TGLExt.AMorteDoNomeEARessurreicaoDaPalavra
import TGLExt.Existencia418.Link
/- The priority of false is part of the specification. The cheaper-wing
   scheme above gives a witness but need not break ties the same way.
   No decision oracle or classical choice is used in the decoder. -/
set_option autoImplicit false
set_option maxHeartbeats 2800000

namespace Word418
open Exist418 Basin418 TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.AMorteDoNomeEARessurreicaoDaPalavra

theorem prefix_bound (f : Formula) (u : Bits) (r : Nat)
    (h : below (u.length+(r+1)) f) (b : Bool) :
    below ((u++[b]).length+r) f := by
  rw [List.length_append,List.length_singleton,show u.length+1+r = u.length+(r+1) by omega]
  exact h

theorem meaning (f : Formula) (r : Nat) (u : Bits) (h : below (u.length+r) f) :
    tem f r u ↔ model (traceZero u.length r f).1 (readBits u) := by
  induction r generalizing u with
  | zero =>
    rw [tem_zero]
    exact at_leaf f u h
  | succ r ih =>
    rw [a_morte_da_letra,ih _ (prefix_bound f u r h false),ih _ (prefix_bound f u r h true)]
    simp only [List.length_append,List.length_singleton,extend,traceZero,advance,compact_ok,image_ok]

theorem reference_exact (f : Formula) (r : Nat) (u : Bits) (h : below (u.length+(r+1)) f)
    (t : tem f (r+1) u) :
    bitZero (wing u.length false (traceZero (u.length+1) r f).1) u = referencia f r u := by
  let g := (traceZero (u.length+1) r f).1
  have step (b : Bool) : tem f r (u++[b]) ↔
      model (freeAt u.length g) (readBits u) ∧ model (wing u.length b g) (readBits u) := by
    rw [meaning _ _ _ (prefix_bound f u r h b),extend,List.length_append,List.length_singleton,split_at]
  have common : model (freeAt u.length g) (readBits u) := by
    rcases (a_morte_da_letra f r u).mp t with e|e
    · exact ((step false).mp e).1
    · exact ((step true).mp e).1
  have iff0 : tem f r (u++[false]) ↔ valid (wing u.length false g) (readBits u) = true := by
    rw [step,valid_iff,and_iff_right common]
  change (!valid (wing u.length false g) (readBits u)) = _
  by_cases bit : tem f r (u++[false])
  · rw [referencia_pos f r u bit,iff0.mp bit]; rfl
  · have neg := Bool.eq_false_iff.mpr (mt iff0.mpr bit)
    rw [referencia_neg f r u bit,neg]; rfl

theorem same_word (f : Formula) (r : Nat) (u : Bits) (h : below (u.length+r) f)
    (t : tem f r u) :
    raiseZero (traceZero u.length r f).2 u = ergue f r u := by
  induction r generalizing u with
  | zero => rfl
  | succ r ih =>
    rw [traceZero,raiseZero,reference_exact f r u h t,ergue]
    have a := ih _ (prefix_bound f u r h _) (a_ressurreicao_da_letra f r u t)
    rw [List.length_append,List.length_singleton] at a
    exact a

theorem pr_packet (f : Formula) (r : Nat) (u : Bits) (h : below (u.length+r) f) :
    let b := openZero u (rawZero u.length r f u)
    (b = some none ↔ ¬ tem f r u) ∧
    (tem f r u → b = some (some (ergue f r u)) ∧ verificaNaFita f (ergue f r u) = true) := by
  have iffT := (meaning f r u h).trans (valid_iff _ _).symm
  dsimp only
  rw [intactZero]
  by_cases t : tem f r u
  · rw [if_pos (iffT.mp t),same_word f r u h t]
    simp [t,a_palavra_ressuscita f r u t]
  · rw [if_neg (mt iffT.mpr t)]
    simp [t]

theorem tem_all (f : Formula) : tem f (unary f) [] ↔ finiteSAT f := by
  constructor
  · rintro ⟨w,_,a⟩
    exact ⟨w,a⟩
  · intro e
    obtain ⟨x,hx⟩ := (name_iff f).mp e
    exact ⟨spell (unary f) x, by simp [spell],spelling _ _ _ (bound_index f) hx⟩

def encodePR (f : Formula) := rawZero 0 (unary f) f []

theorem all_pr (f : Formula) :
    (openZero [] (encodePR f) = some none ↔ ¬ satisfazivel f) ∧
    (satisfazivel f →
      openZero [] (encodePR f) = some (some (ergue f (unary f) [])) ∧
      verificaNaFita f (ergue f (unary f) []) = true) := by
  have a := pr_packet f (unary f) [] (by simpa using (show below (unary f) f from bound_index f))
  have b : tem f (unary f) [] ↔ satisfazivel f := (tem_all f).trans ((finite_iff f).symm.trans (on_pr f))
  simp only [b] at a
  exact a

end Word418
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.tem_zero
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_morte_da_letra
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.referencia_pos
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.referencia_neg
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_ressurreicao_da_letra
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_palavra_ressuscita
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_identidade_atravessa_uma_vez
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.do_sinal_ao_nome
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.o_nada_da_diferenca_comporta_dois
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.a_estrela_e_a_coincidencia_afirmada

#print axioms Word418.prefix_bound
#print axioms Word418.meaning
#print axioms Word418.reference_exact
#print axioms Word418.same_word
#print axioms Word418.pr_packet
#print axioms Word418.tem_all
#print axioms Word418.all_pr

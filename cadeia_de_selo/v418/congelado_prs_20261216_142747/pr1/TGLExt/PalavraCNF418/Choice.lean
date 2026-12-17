import TGLExt.PalavraCNF418.Lift
import TGLExt.PalavraCNF418.Updated
import TGLExt.PalavraCNF418.Shield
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


/- Every shielded formula has an explicit completion on the true branch.
   Deciding whether the other branch is also alive recovers arbitrary SAT. -/
theorem shield_right (f : Formula) : tem (shield f) (unary f) [true] :=
  ⟨List.replicate (unary f) false,List.length_replicate, easy f _⟩

theorem shield_lives (f : Formula) : tem (shield f) (unary f+1) [] :=
  (a_morte_da_letra _ _ _).mpr (Or.inr (shield_right f))

theorem shield_left (f : Formula) : tem (shield f) (unary f) [false] ↔ satisfazivel f := by
  have eqv : tem f (unary f) [] ↔ satisfazivel f :=
    (tem_all f).trans ((finite_iff f).symm.trans (on_pr f))
  rw [← eqv]
  constructor
  · rintro ⟨v,h,t⟩
    exact ⟨v,h,(hard f v).mp t⟩
  · rintro ⟨v,h,t⟩
    exact ⟨v,h,(hard f v).mpr t⟩

theorem tie_is_sat (f : Formula) :
    (tem (shield f) (unary f) [false] ∧ tem (shield f) (unary f) [true]) ↔
    satisfazivel f := by
  rw [and_iff_left (shield_right f),shield_left]

theorem first_is_sat (f : Formula) :
    referencia (shield f) (unary f) [] = false ↔ satisfazivel f := by
  by_cases a : tem (shield f) (unary f) [false]
  · exact iff_of_true (referencia_pos _ _ _ a) ((shield_left f).mp a)
  · have b := onde_as_faces_diferem_o_ocupante_e_a_referencia
      (shield f) (unary f) [] true (shield_right f) a
    rw [b]
    exact iff_of_false (by decide) (mt (shield_left f).mpr a)

theorem any_bit_on_tie (f : Formula) (a : satisfazivel f) (b : Bool) :
    tem (shield f) (unary f) [b] :=
  onde_as_faces_coincidem_qualquer_ocupacao_serve
    (shield f) (unary f) [] ((shield_left f).mpr a) (shield_right f) b

def firstBit (f : Formula) :=
  bitZero (wing 0 false (traceZero 1 (unary f) (shield f)).1) []

theorem executable_first (f : Formula) :
    firstBit f = false ↔ satisfazivel f := by
  have h : below (([] : Bits).length + (unary f + 1)) (shield f) := by
    simpa using shield_depth f
  exact (iff_of_eq (congrArg (fun b => b = false)
    (reference_exact _ _ [] h (shield_lives f)))).trans (first_is_sat f)

theorem bounded_reduction (f : Formula) :
    (codificaSoFormula (shield f)).length ≤ 2*(codificaSoFormula f).length ∧
    tem (shield f) (unary f+1) [] ∧
    (firstBit f = false ↔ satisfazivel f) := by
  refine ⟨?_,shield_lives f,executable_first f⟩
  rw [encoding_size,encoding_size]
  have q := twice_input f
  omega

/- A policy only owes a viable branch on live prefixes.
   No obligation to identify ties or to report failure on a dead prefix. -/
abbrev Policy := Formula → Nat → Bits → Bool
def keeps (p : Policy) := ∀ f r u, tem f (r+1) u → tem f r (u ++ [p f r u])

def buildWord (p : Policy) (f : Formula) : Nat → Bits → Bits
  | 0,u => u
  | r+1,u => buildWord p f r (u++[p f r u])

theorem must_agree (p : Policy) (hp : keeps p) (f : Formula) (r : Nat) (u : Bits)
    (t : tem f (r+1) u) (a : ¬ (tem f r (u++[false]) ∧ tem f r (u++[true]))) :
    p f r u = referencia f r u :=
  toda_regra_que_conserva_o_sinal_e_a_referencia f r (p f r) (hp f r) u t a

theorem policy_sound (p : Policy) (hp : keeps p) (f : Formula) (r : Nat) (u : Bits)
    (t : tem f r u) : verificaNaFita f (buildWord p f r u) = true := by
  induction r generalizing u with
  | zero => exact (tem_zero f u).mp t
  | succ r ih => exact ih _ (hp _ _ _ t)

theorem policy_decides (p : Policy) (hp : keeps p) (f : Formula) :
    verificaNaFita f (buildWord p f (unary f) []) = true ↔ satisfazivel f := by
  have a : finiteSAT f ↔ satisfazivel f := (finite_iff f).symm.trans (on_pr f)
  exact ⟨fun t => a.mp ⟨buildWord p f (unary f) [],t⟩,fun t => policy_sound p hp f _ _ ((tem_all f).mpr (a.mpr t))⟩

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
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.onde_as_faces_diferem_o_ocupante_e_a_referencia
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.onde_as_faces_coincidem_qualquer_ocupacao_serve
#print axioms TGLExt.AMorteDoNomeEARessurreicaoDaPalavra.toda_regra_que_conserva_o_sinal_e_a_referencia

#print axioms Word418.prefix_bound
#print axioms Word418.meaning
#print axioms Word418.reference_exact
#print axioms Word418.same_word
#print axioms Word418.pr_packet
#print axioms Word418.tem_all
#print axioms Word418.all_pr
#print axioms Word418.shield_right
#print axioms Word418.shield_lives
#print axioms Word418.shield_left
#print axioms Word418.tie_is_sat
#print axioms Word418.first_is_sat
#print axioms Word418.any_bit_on_tie
#print axioms Word418.executable_first
#print axioms Word418.bounded_reduction
#print axioms Word418.must_agree
#print axioms Word418.policy_sound
#print axioms Word418.policy_decides

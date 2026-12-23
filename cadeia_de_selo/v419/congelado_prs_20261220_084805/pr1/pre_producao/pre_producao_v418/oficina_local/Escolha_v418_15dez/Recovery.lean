import Lift
import BasePR
/- Recovery for the actual raw resolution step of the PR.
   The submitted word can be shorter than any of the original indices. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Relay418
open Exist418 Basin418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPesoEOGradienteNegativo
open TGLExt.OTransporteDoDesenho

theorem as_model (f : Formula) (u : Bits) (h : verificaNaFita f u = true) :
    model f (readBits u) := by
  intro c hc
  obtain ⟨p,hp,e⟩ := letra_de_cumpre u c ((ver_sse f u).mp h c hc)
  exact List.any_eq_true.mpr ⟨p,hp,by simp [readBits,e]⟩

theorem not_hit (i : Nat) (b : Bool) (c : Clause) (x : Word)
    (h : litOK (put x i b) c ≠ true) : (i,b) ∉ c := by
  intro e
  exact h (List.any_eq_true.mpr ⟨(i,b),e,by simp [put]⟩)

theorem misses_tail (i : Nat) (b : Bool) (c : Clause) (x : Word)
    (h : litOK (put x i b) c ≠ true) (p : Nat × Bool) (hp : p ∈ tira i (!b) c) :
    x p.1 ≠ p.2 := by
  obtain ⟨m,t⟩ := mem_tira _ _ _ _ hp
  intro e
  by_cases eq : p.1 = i
  · have a : p.2 = b := by
      by_contra ne
      exact t ⟨eq,bool_ne _ _ ne⟩
    exact not_hit i b c x h (by rw [← show p = (i,b) from Prod.ext eq a]; exact m)
  · exact h (List.any_eq_true.mpr ⟨p,m,by simp [put,eq,e]⟩)

theorem obstruction (i : Nat) (b : Bool) (f : Formula) (x : Word)
    (a : model (morre i f) x) (h : ¬ model f (put x i b)) :
    ∃ c ∈ f, (i,!b) ∈ c ∧ litOK (put x i b) c ≠ true := by
  obtain ⟨c,hc,hb⟩ : ∃ c ∈ f, litOK (put x i b) c ≠ true := by
    by_contra ne
    exact h (fun c hc => Classical.byContradiction fun m => ne ⟨c,hc,m⟩)
  refine ⟨c,hc,?_,hb⟩
  by_contra missing
  have fresh (p : Nat × Bool) (hp : p ∈ c) : p.1 ≠ i := by
    intro eq
    have ne : p.2 ≠ b := fun e => not_hit i b c x hb
      (by rw [← show p = (i,b) from Prod.ext eq e]; exact hp)
    have inv : p.2 = !b := bool_ne _ _ ne
    exact missing (by rw [← show p = (i,!b) from Prod.ext eq inv]; exact hp)
  have left : c ∈ morre i f := by
    apply List.mem_append_left
    refine List.mem_filter.mpr ⟨hc,?_⟩
    simp [List.any_eq_true,fresh]
  obtain ⟨p,hp,e⟩ := List.any_eq_true.mp (a c left)
  exact hb (List.any_eq_true.mpr ⟨p,hp,by simpa [put,fresh p hp] using e⟩)

theorem one_viable (i : Nat) (f : Formula) (x : Word) (a : model (morre i f) x) :
    model f (put x i false) ∨ model f (put x i true) := by
  by_cases l : model f (put x i false)
  · exact Or.inl l
  right
  by_contra r
  obtain ⟨c,hc,u,bc⟩ := obstruction i false f x a l
  obtain ⟨d,hd,v,bd⟩ := obstruction i true f x a r
  have m : resolvente i c d ∈ morre i f := by
    apply List.mem_append_right
    exact List.mem_flatMap.mpr ⟨c,List.mem_filter.mpr ⟨hc,decide_eq_true u⟩,
      List.mem_map.mpr ⟨d,List.mem_filter.mpr ⟨hd,decide_eq_true v⟩,rfl⟩⟩
  obtain ⟨p,hp,e⟩ := List.any_eq_true.mp (a _ m)
  rcases List.mem_append.mp (List.mem_dedup.mp hp) with t|t
  · exact misses_tail i false c x bc p t (beq_iff_eq.mp e)
  · exact misses_tail i true d x bd p t (beq_iff_eq.mp e)

def raiseLetter (i : Nat) (f : Formula) (w : Bits) :=
  spell (unary f) (restore (post i f) (readBits w))

theorem back (i : Nat) (f : Formula) (w : Bits) (a : verificaNaFita (morre i f) w = true) :
    verificaNaFita f (raiseLetter i f w) = true :=
  spelling _ _ _ (bound_index f) ((transfer _ _ _).mp
    ((image_ok _ _ _).mpr (one_viable i f _ (as_model _ _ a))))

def byDeath (i : Nat) (f : Formula) : Transporte f (morre i f) where
  ergue := raiseLetter i f
  ida := fun ⟨w,h⟩ => ⟨w,a_morte_guarda_o_sinal i f w h⟩
  volta := back i f

theorem death_iff (i : Nat) (f : Formula) : satisfazivel f ↔ satisfazivel (morre i f) :=
  o_transporte_guarda_o_sentido (byDeath i f)

theorem written_once (i : Nat) (f : Formula) (w : Bits) :
    (raiseLetter i f w).length = unary f := by simp [raiseLetter,spell]

theorem untouched (i : Nat) (f : Formula) (w : Bits) (j : Nat)
    (h : j < unary f) (d : j ≠ i) :
    (raiseLetter i f w)[j]? = some (readBits w j) := by
  rw [List.getElem?_eq_getElem (by rw [written_once]; exact h)]
  simp [raiseLetter,spell,restore,put,d]

/- A tautological pivot may survive raw resolution. -/
theorem raw_again :
    morre 0 [[(0,true),(0,false)]] = [[(0,false),(0,true)]] := by decide

end Relay418
/- Remove tautologies and redundant rows under total readings, then
   rebuild a finite witness. In particular short input words are safe. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Relay418
open Exist418 Basin418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPesoEOGradienteNegativo
open TGLExt.OTransporteDoDesenho

theorem pass_up (c d : Clause) (x : Word) (h : sub c d = true)
    (a : litOK x c = true) : litOK x d = true := by
  obtain ⟨p,hp,t⟩ := List.any_eq_true.mp a
  exact List.any_eq_true.mpr ⟨p,of_decide_eq_true (List.all_eq_true.mp h p hp),t⟩

theorem opposite (c : Clause) (x : Word) (a : taut c = true) : litOK x c = true := by
  obtain ⟨p,hp,t⟩ := List.any_eq_true.mp a
  by_cases e : x p.1 = p.2
  · exact List.any_eq_true.mpr ⟨p,hp,beq_iff_eq.mpr e⟩
  · exact List.any_eq_true.mpr ⟨(p.1,!p.2),of_decide_eq_true t,beq_iff_eq.mpr (bool_ne _ _ e)⟩

def addRow (c : Clause) (g : Formula) : Formula :=
  if (taut c || g.any fun d => sub d c) = true then g
  else c :: g.filter fun d => !sub c d

theorem add_cases (c : Clause) (f : Formula) :
    enxuga (c::f) = addRow c (enxuga f) := rfl

theorem insertion (c : Clause) (g : Formula) (x : Word) :
    model (addRow c g) x ↔ litOK x c = true ∧ model g x := by
  unfold addRow
  split
  · rename_i h
    refine ⟨fun t => ⟨?_,t⟩,And.right⟩
    rcases Bool.or_eq_true.mp h with a|a
    · exact opposite c x a
    · obtain ⟨q,hq,s⟩ := List.any_eq_true.mp a
      exact pass_up q c x s (t q hq)
  · constructor
    · intro h
      have a := h c (List.mem_cons_self ..)
      refine ⟨a,fun q hq => ?_⟩
      cases e : sub c q
      · exact h q (List.mem_cons_of_mem _ (List.mem_filter.mpr ⟨hq,by simp [e]⟩))
      · exact pass_up c q x e a
    · rintro ⟨a,b⟩ q h
      rcases List.mem_cons.mp h with rfl | h
      · exact a
      · exact b q (List.mem_filter.mp h).1

theorem cleaned (f : Formula) (x : Word) : model (enxuga f) x ↔ model f x := by
  induction f with
  | nil => rfl
  | cons c f ih =>
    rw [add_cases,insertion,ih]
    simp only [model,List.forall_mem_cons]

theorem survivor (f : Formula) (c : Clause) (h : c ∈ enxuga f) :
    c ∈ f ∧ taut c = false := by
  induction f with
  | nil => cases h
  | cons d f ih =>
    rw [add_cases,addRow] at h
    have next (v : c ∈ enxuga f) : c ∈ d::f ∧ taut c = false :=
      ⟨List.mem_cons_of_mem _ (ih v).1,(ih v).2⟩
    split at h
    · exact next h
    · rename_i he
      rcases List.mem_cons.mp h with rfl|h
      · exact ⟨List.mem_cons_self ..,Bool.eq_false_iff.mpr (fun a => he (by simp [a]))⟩
      · exact next (List.mem_filter.mp h).1

def byClean (f : Formula) : Transporte f (enxuga f) where
  ergue w := spell (unary f) (readBits w)
  ida := fun ⟨w,t⟩ => ⟨_,spelling _ _ _ (bound_index _) ((cleaned _ _).mpr (as_model _ _ t))⟩
  volta := fun w t => spelling _ _ _ (bound_index _) ((cleaned _ _).mp (as_model _ _ t))

def retire (i : Nat) (f : Formula) := enxuga (morre i f)
def byRetire (i : Nat) (f : Formula) : Transporte f (retire i f) :=
  (byDeath i f).comp (byClean _)

def freshRows (f : Formula) := ∀ c ∈ f, taut c = false

theorem after_clean (f : Formula) : freshRows (enxuga f) :=
  fun c h => (survivor _ c h).2

theorem no_return (c : Clause) (i : Nat) (b : Bool) (hc : taut c = false)
    (u : (i,b) ∈ c) (p : Nat × Bool) (h : p ∈ tira i b c) : p ∈ c ∧ p.1 ≠ i := by
  obtain ⟨m,d⟩ := mem_tira _ _ _ _ h
  refine ⟨m,fun e => ?_⟩
  have a : p = (i,!b) := Prod.ext e (bool_ne _ _ (fun s => d ⟨e,s⟩))
  have t : taut c = true := List.any_eq_true.mpr
    ⟨(i,b),u,decide_eq_true (show (i,!b) ∈ c from a ▸ m)⟩
  exact Bool.false_ne_true (hc.symm.trans t)

theorem decreases_support (f : Formula) (i : Nat) (hf : freshRows f)
    (c : Clause) (hc : c ∈ retire i f) (p : Nat × Bool) (hp : p ∈ c) :
    p.1 ≠ i ∧ ∃ d ∈ f, p ∈ d := by
  have m := (survivor _ _ hc).1
  rcases List.mem_append.mp m with t|t
  · obtain ⟨a,b⟩ := List.mem_filter.mp t
    refine ⟨?_,c,a,hp⟩
    intro e
    have v : c.any (fun q => q.1 == i) = true :=
      List.any_eq_true.mpr ⟨p,hp,beq_iff_eq.mpr e⟩
    simp [v] at b
  · obtain ⟨l,hl,s⟩ := List.mem_flatMap.mp t
    obtain ⟨r,hr,rfl⟩ := List.mem_map.mp s
    obtain ⟨u,ul⟩ := List.mem_filter.mp hl
    obtain ⟨v,vr⟩ := List.mem_filter.mp hr
    rcases List.mem_append.mp (List.mem_dedup.mp hp) with q|q
    · obtain ⟨s,e⟩ := no_return l i true (hf _ u) (of_decide_eq_true ul) p q
      exact ⟨e,l,u,s⟩
    · obtain ⟨s,e⟩ := no_return r i false (hf _ v) (of_decide_eq_true vr) p q
      exact ⟨e,r,v,s⟩
end Relay418
#print axioms Relay418.as_model
#print axioms Relay418.not_hit
#print axioms Relay418.misses_tail
#print axioms Relay418.obstruction
#print axioms Relay418.one_viable
#print axioms Relay418.back
#print axioms Relay418.death_iff
#print axioms Relay418.written_once
#print axioms Relay418.untouched
#print axioms Relay418.raw_again
#print axioms Relay418.pass_up
#print axioms Relay418.opposite
#print axioms Relay418.add_cases
#print axioms Relay418.insertion
#print axioms Relay418.cleaned
#print axioms Relay418.survivor
#print axioms Relay418.after_clean
#print axioms Relay418.no_return
#print axioms Relay418.decreases_support

import TGLExt.TM2Ativa418.Machine
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Slot
theorem back_laco (l : List Slot) : ∀ (bi : Option Slot) (d : List Slot) (sg c o : Bool)
    (e r : List Simbolo),
    Runs (l.length + 1) (cf .back none bi sg c o e r l d)
      (cf .survey none none sg c o e r [] (l.reverse ++ d)) := by
  induction l with
  | nil =>
    intro bi d sg c o e r
    exact um rfl rfl (fun q => by cases q <;> rfl)
  | cons b t ih =>
    intro bi d sg c o e r
    have h1 : Runs 1 (cf .back none bi sg c o e r (b :: t) d)
        (cf .back none (some b) sg c o e r t (b :: d)) :=
      um rfl rfl (fun q => by cases q <;> rfl)
    exact (h1.trans (ih (some b) (b :: d) sg c o e r)).conv rfl
      (cf_congr rfl rfl rfl rfl rfl (rev_passa b t d).symm)
      (by rw [List.length_cons]; omega)



abbrev scan (e r : List Simbolo) (d : List Slot) := cf .survey none none false false true e r [] d
def sign (s : Bool) := if s then Simbolo.litT else Simbolo.litF

theorem seek (i : ℕ) (s : Bool) :
    ∀ (sy : Option Simbolo) (bi : Option Slot) (e r : List Simbolo) (l d : List Slot),
    Runs (2*i+l.length+2)
      (cf .survey sy bi false false true e (List.replicate i Simbolo.tick ++ sign s::r) l d)
      (scan ((sign s :: List.replicate i Simbolo.tick) ++ e) r (l.reverse ++ adjust d (i,s))) := by
  induction i with
  | zero =>
    intro sy bi e r l d
    have st : Runs 1 (cf .survey sy bi false false true e (sign s::r) l d)
        (cf .back none none false false true (sign s::e) r l (adjust d (0,s))) := by
      cases s <;> cases d <;> exact um rfl rfl (fun q => by cases q <;> rfl)
    exact (st.trans (back_laco l none _ false false true _ r)).mono (by omega)
  | succ i ih =>
    intro sy bi e r l d
    rw [List.replicate_succ, List.cons_append]
    cases d with
    | nil =>
      have st : Runs 1 (cf .survey sy bi false false true e
          (Simbolo.tick :: (List.replicate i Simbolo.tick ++ sign s :: r)) l [])
          (cf .survey (some .tick) none false false true (.tick::e)
            (List.replicate i Simbolo.tick ++ sign s :: r) l []) :=
        um rfl rfl (fun q => by cases q <;> rfl)
      exact (st.trans (ih _ _ _ _ _ _)).conv rfl
        (cf_congr rfl rfl (by simp only [List.cons_append,← rep_passa i Simbolo.tick e,List.replicate_succ]) rfl rfl rfl) (by omega)
    | cons b d =>
      have st : Runs 1 (cf .survey sy bi false false true e
          (Simbolo.tick :: (List.replicate i Simbolo.tick ++ sign s :: r)) l (b::d))
          (cf .survey (some .tick) (some b) false false true (.tick::e)
            (List.replicate i Simbolo.tick ++ sign s :: r) (b::l) d) :=
        um rfl rfl (fun q => by cases q <;> rfl)
      exact (st.trans (ih _ _ _ _ _ _)).conv rfl
        (cf_congr rfl rfl (by simp only [List.cons_append,← rep_passa i Simbolo.tick e,List.replicate_succ]) rfl rfl
          (by simp [adjust,List.reverse_cons])) (by simp only [List.length_cons]; omega)

def Block (w : List Simbolo) (f : List Slot → List Slot) :=
  ∀ e r d, Runs (2*w.length) (scan e (w.reverse ++ r) d) (scan (w++e) r (f d))

theorem splice {w v : List Simbolo} {f g : List Slot → List Slot}
    (h : Block w f) (k : Block v g) : Block (w++v) (fun d => f (g d)) := by
  intro e r d
  exact ((k e (w.reverse ++ r) d).trans (h (v++e) r (g d))).conv
    (cf_congr rfl rfl rfl (by simp) rfl rfl)
    (cf_congr rfl rfl (by simp) rfl rfl rfl) (by rw [List.length_append]; omega)

theorem skip_symbol (s : Simbolo) (hs : s = .fimC ∨ s = .fimF ∨ s = .sep) :
    Block [s] id := by
  intro e r d
  have st : Runs 1 (scan e (s::r) d) (scan (s::e) r d) := by
    rcases hs with rfl | rfl | rfl <;> exact um rfl rfl (fun q => by cases q <;> rfl)
  exact st.mono (by simp)

theorem single (p : Lit) : Block (codificaLiteral p) (fun d => adjust d p) := by
  rcases p with ⟨i,s⟩
  intro e r d
  exact (seek i s none none e r [] d).conv
    (cf_congr rfl rfl rfl (by cases s <;> simp [codificaLiteral,sign]) rfl rfl)
    (cf_congr rfl rfl (by cases s <;> simp [codificaLiteral,sign]) rfl rfl rfl)
    (by simp [codificaLiteral]; omega)

def applyAll (ps : List Lit) (d : List Slot) := ps.foldr (fun p t => adjust t p) d

theorem literals (ps : List Lit) : Block (ps.flatMap codificaLiteral) (applyAll ps) := by
  induction ps with
  | nil => intro e r d; exact Runs.refl _
  | cons p ps ih => have h := splice (single p) ih; exact h

theorem clauses (F : Raw) : Block (F.flatMap codificaClausula) (applyAll F.flatten) := by
  induction F with
  | nil => intro e r d; exact Runs.refl _
  | cons C F ih =>
    have hc : Block (codificaClausula C) (applyAll C) :=
      splice (literals C) (skip_symbol .fimC (Or.inl rfl))
    intro e r d
    simpa only [List.flatMap_cons,List.flatten_cons,applyAll,List.foldr_append] using splice hc ih e r d

theorem survey_result (F : Raw) :
    Runs (2*(codificaSoFormula F).length+1)
      (scan [] (codificaSoFormula F).reverse (List.replicate (codificaSoFormula F).length blank))
      (cf .lit none none false false true (codificaSoFormula F) [] [] (table F)) := by
  have block : Block (codificaSoFormula F) (applyAll F.flatten) := by
    have h := splice (splice (clauses F) (skip_symbol .fimF (Or.inr (Or.inl rfl))))
      (skip_symbol .sep (Or.inr (Or.inr rfl)))
    simpa [codificaSoFormula,codificaEntrada,codificaBits,codificaFormula] using h
  have h := block [] [] (List.replicate (codificaSoFormula F).length blank)
  rw [List.append_nil,List.append_nil] at h
  have st : Runs 1 (scan (codificaSoFormula F) [] (table F))
      (cf .lit none none false false true (codificaSoFormula F) [] [] (table F)) :=
    um rfl rfl (fun q => by cases q <;> rfl)
  exact h.trans st

end Active418
#print axioms Active418.back_laco
#print axioms Active418.seek
#print axioms Active418.splice
#print axioms Active418.skip_symbol
#print axioms Active418.single
#print axioms Active418.literals
#print axioms Active418.clauses
#print axioms Active418.survey_result

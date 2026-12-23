import TGLExt.TM2Ativa418.Reader
import TGLExt.TM2Ativa418.Lower
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Slot

abbrev deciding (F : Raw) (d : List Slot) (sg : Bool) :=
  cf .dec none none sg false (verificaNaFita F (d.map value)) [Simbolo.sep]
    (codificaFormula F).reverse [] d

def early (F : Raw) (u : ℕ) : Prop :=
  2^width F ≤ u ∨ ∃ x : List Slot, x.map reset = table F ∧
    rank x < u ∧ verificaNaFita F (x.map value) = true

theorem advance (F : Raw) (d : List Slot) (sg : Bool)
    (hl : d.length = lengthOf F) (hr : rank d + 1 < 2^count d)
    (bad : verificaNaFita F (d.map value) = false) :
    ∃ v : List Slot, ∃ sg' : Bool, v.map reset = d.map reset ∧ rank v = rank d + 1 ∧
      Runs (6*lengthOf F+4) (deciding F d sg) (deciding F v sg') ∧
      ∀ n, Prefix (deciding F v sg') n → Prefix (deciding F d sg) (n+1) := by
  have h0 := dec_nao sg false [Simbolo.sep] (codificaFormula F).reverse [] d
  rcases carry d [] none sg false false [Simbolo.sep] (codificaFormula F).reverse with
    ⟨a,t,v,ha,h1,he,hm,hv⟩ | ⟨a,_,_,hv⟩
  · have h2 := vol2_laco a (some lo) t sg false false [Simbolo.sep] (codificaFormula F).reverse
    simp only [List.reverse_nil,List.nil_append] at he
    rw [he] at h2
    obtain ⟨sg1,h3⟩ := rodada F v sg false false [Simbolo.sep] (codificaFormula F).reverse (by simp)
    refine ⟨v,sg1,hm,hv,?_,?_⟩
    · unfold deciding
      rw [bad]
      refine (h0.trans (h1.trans (h2.trans h3))).mono ?_
      have hw : lengthOf F = (codificaFormula F).length+1 := by rw [lengthOf,wire,List.length_append];rfl
      rw [List.length_reverse]
      simp only [List.length_nil] at ha
      omega
    · intro n pr
      unfold deciding
      rw [bad]
      exact charge h0 (by change (some DΛ.dec : Option DΛ) ≠ some DΛ.inc; decide)
        (join h1 (join h2 (join h3 pr)))
  · omega

theorem near (F : Raw) (x : List Slot) (hit : verificaNaFita F (x.map value) = true) (n : ℕ) :
    ∀ (d : List Slot) (sg : Bool), d.length = lengthOf F → x.map reset = d.map reset →
      rank d + n = rank x →
      Runs ((n+1)*(6*lengthOf F+4)+2*lengthOf F+5)
        (deciding F d sg) (Turing.haltList decTM [true]) := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro d sg hl hm hr
    cases hv : verificaNaFita F (d.map value) with
    | true =>
      unfold deciding
      rw [hv,halt_eq]
      have h0 := dec_sim sg false [Simbolo.sep] (codificaFormula F).reverse [] d
      refine (h0.trans (limpeza _ _ _ _ _ _ _)).mono ?_
      have hw : lengthOf F = (codificaFormula F).length+1 := by rw [lengthOf,wire,List.length_append];rfl
      rw [List.length_reverse,List.length_singleton,List.length_nil,Nat.add_one_mul]
      omega
    | false =>
      have hn : 0 < n := by
        by_contra! e
        rw [rank_id x d hm (by omega),hv] at hit
        contradiction
      have hc := congrArg count hm
      rw [count_reset,count_reset] at hc
      have hxl := rank_lt x
      rw [hc] at hxl
      obtain ⟨v,sg',he,eq,h1,_⟩ := advance F d sg hl (by omega) hv
      have hlv := congrArg List.length he
      simp only [List.length_map] at hlv
      have h2 := ih (n-1) (by omega) v sg' (hlv.trans hl) (hm.trans he.symm) (by omega)
      rw [show n-1+1=n by omega] at h2
      exact (h1.trans h2).mono (by rw [Nat.add_one_mul n (6*lengthOf F+4)];omega)

def work (L u : ℕ) := u*(6*L+4)+8*L+10

theorem early_upper (F : Raw) (u : ℕ) (h : early F u) :
    (solver.outputsFun F).toEvalsTo.steps ≤ work (lengthOf F) u := by
  rcases h with h | ⟨x,hm,hr,hit⟩
  · apply (clock_upper F).trans
    exact Nat.add_le_add_right (Nat.add_le_add_right (Nat.mul_le_mul_right _ h) _) _
  obtain ⟨sg,h1⟩ := first_scan F
  obtain ⟨id0,z⟩ := ready _ (no_high F)
  have h2 := near F x hit (rank x) _ sg (table_length F) (hm.trans id0.symm) (by rw [z,Nat.zero_add])
  obtain ⟨r⟩ := h1.trans h2
  have prefixRun : Prefix (Turing.initList decTM (codificaSoFormula F))
      (solver.outputsFun F).toEvalsTo.steps := by
    have e : Prefix (Turing.initList decTM (List.map id (codificaSoFormula F)))
        (solver.outputsFun F).toEvalsTo.steps :=
      ⟨_,(instanceRun F).toEvalsTo,le_rfl⟩
    rwa [List.map_id] at e
  refine (prefix_le_halt prefixRun rfl r.toEvalsTo).trans (r.steps_le_m.trans ?_)
  have := Nat.mul_le_mul_right (6*lengthOf F+4) (show rank x+1 ≤ u by omega)
  unfold work
  omega

theorem late (F : Raw) (u : ℕ) (h : ¬early F u) (n : ℕ) :
    ∀ (d : List Slot) (sg : Bool), d.map reset = table F → rank d+n = u →
      Prefix (deciding F d sg) n := by
  induction n with
  | zero => exact fun _ _ _ _ => start _
  | succ n ih =>
    intro d sg hm hr
    have large : u < 2^width F := Nat.lt_of_not_ge (fun e => h (Or.inl e))
    have hc := congrArg count hm
    rw [count_reset,count_eq] at hc
    have hl := congrArg List.length hm
    rw [List.length_map,table_length] at hl
    have hv : verificaNaFita F (d.map value) = false :=
      Bool.eq_false_iff.mpr (fun hit => h (Or.inr ⟨d,hm,by omega,hit⟩))
    obtain ⟨v,sg',he,eq,_,pr⟩ := advance F d sg hl (by rw [hc];exact lt_of_le_of_lt (by omega) large) hv
    exact pr n (ih v sg' (he.trans hm) (by omega))

theorem early_necessary (F : Raw) :
    early F ((solver.outputsFun F).toEvalsTo.steps+1) := by
  by_contra h
  obtain ⟨sg,h1⟩ := first_scan F
  obtain ⟨id0,z⟩ := ready _ (no_high F)
  have long := join h1 (late F _ h ((solver.outputsFun F).toEvalsTo.steps+1) _ sg id0
    (by rw [z,Nat.zero_add]))
  have pre : Prefix (Turing.initList decTM (List.map id (codificaSoFormula F)))
      ((solver.outputsFun F).toEvalsTo.steps+1) := by rwa [List.map_id]
  exact (Nat.not_succ_le_self _) (prefix_le_halt
    (b := Turing.haltList decTM (List.map id (codificaSaida (decideSAT F)))) pre rfl
    (instanceRun F).toEvalsTo)

end Active418
#print axioms Active418.advance
#print axioms Active418.near
#print axioms Active418.early_upper
#print axioms Active418.late
#print axioms Active418.early_necessary

import ClockedVerifierTM2

set_option autoImplicit false

namespace GoalPNP.CleanClockedOutput

noncomputable section

open Turing Turing.TM2.Stmt
open CLRS.Chapter34.Turing.CookLevin (stutterStep maxPushesPerStep stack_length_at_horizon_le)

variable (M : FinTM2)
attribute [local instance] FinTM2.kFin FinTM2.ΛFin FinTM2.σFin

private abbrev Banks := (k : M.K) → List (M.Γ k)
private abbrev Reg := Bool × Bool × M.σ
private abbrev Phase := Option (Option M.Λ)
private abbrev Stmt := TM2.Stmt M.Γ (Phase M) (Reg M)
private abbrev Config := TM2.Cfg M.Γ (Phase M) (Reg M)

private def lift : M.Stmt → Stmt M
  | .push k f q => push k (fun r => f r.2.2) (lift q)
  | .pop k f q => pop k (fun r x => (false, false, f r.2.2 x)) (lift q)
  | .peek k f q => peek k (fun r x => (false, false, f r.2.2 x)) (lift q)
  | .load f q => load (fun r => (false, false, f r.2.2)) (lift q)
  | .branch b q t => branch (fun r => b r.2.2) (lift q) (lift t)
  | .goto f => goto (fun r => some (some (f r.2.2)))
  | .halt => goto (fun _ => some none)

def embed (c : M.Cfg) : Config M := ⟨some (some c.l), (false,false,c.var), c.stk⟩

variable (out : M.Γ M.k₁ ≃ Bool) (ready : M.σ → Bool)

private def drain : List M.K → Stmt M
  | [] => push M.k₁ (fun r => out.symm r.2.1)
      (load (fun _ => (false,false,M.initialState)) halt)
  | k :: ks => pop k (fun r a => (a.isSome,r.2))
      (branch Prod.fst (load (fun _ => (false,false,M.initialState)) (goto fun _ => none))
          (drain ks))

/-- Each cleanup jump removes one symbol from the first nonempty bank. A complete
scan of empty banks writes the verdict and resets the finite register. -/
noncomputable def machine : FinTM2 where
  K := M.K
  k₀ := M.k₀
  k₁ := M.k₁
  Γ := M.Γ
  Γk₀Fin := M.Γk₀Fin
  Λ := Phase M
  main := some (some M.main)
  σ := Reg M
  initialState := (false,false,M.initialState)
  m
    | some (some l) => lift M (M.m l)
    | some none => pop M.k₁
        (fun r a => (false, ready r.2.2 && (a.map out == some true), M.initialState))
        (goto fun _ => none)
    | none => drain M out (Finset.univ : Finset M.K).toList

private def tick (c : Option (Config M)) := c.bind (machine M out ready).step

private theorem lift_aux (q : M.Stmt) (v : M.σ) (s : Banks M) :
    TM2.stepAux (lift M q) (false,false,v) s = embed M (TM2.stepAux q v s) := by
  induction q generalizing v s with
  | push k f q ih => exact ih _ _
  | pop k f q ih => exact ih _ _
  | peek k f q ih => exact ih _ _
  | load f q ih => exact ih _ _
  | branch f q r ih ir => cases h : f v <;> simp [lift, TM2.stepAux, h, ih, ir]
  | goto => rfl
  | halt => rfl

private theorem sim_step {c d : M.Cfg} (h : M.step c = some d) :
    tick M out ready (some (embed M c)) = some (embed M d) := by
  rcases c with ⟨_ | l,v,s⟩
  · cases h
  · change some (TM2.stepAux (M.m l) v s) = some d at h
    cases Option.some.inj h
    exact congrArg some (lift_aux M (M.m l) v s)

private theorem sim_run (n : ℕ) (c d : M.Cfg)
    (h : (fun z : Option M.Cfg => z.bind M.step)^[n] (some c) = some d) :
    (tick M out ready)^[n] (some (embed M c)) = some (embed M d) := by
  induction n generalizing c with
  | zero => exact congrArg (Option.map (embed M)) h
  | succ n ih =>
    rw [Function.iterate_succ_apply] at h ⊢
    cases e : M.step c with
    | some v =>
      exact (congrArg ((tick M out ready)^[n]) (sim_step M out ready e)).trans
        (ih v (by simpa only [Option.bind_some, e] using h))
    | none =>
      have dead : ∀ i, (fun z : Option M.Cfg => z.bind M.step)^[i] none = none := by
        intro i
        induction i with
        | zero => rfl
        | succ i hi => simpa only [Function.iterate_succ_apply, Option.bind_none] using hi
      simp only [Option.bind_some, e, dead] at h
      contradiction

private def banksMass (s : Banks M) : ℕ := ∑ k, (s k).length

private def popFirst : List M.K → Banks M → Option (Banks M)
  | [], _ => none
  | k :: ks, s => if (s k).isEmpty then popFirst ks s
      else some (Function.update s k (s k).tail)

private theorem popFirst_none (ks : List M.K) (s : Banks M) :
    popFirst M ks s = none ↔ ∀ k ∈ ks, s k = [] := by
  induction ks with
  | nil => simp [popFirst]
  | cons k ks ih => cases e : s k <;> simp [popFirst,e,ih]

private theorem mass_strict {ks : List M.K} {s t : Banks M} (h : popFirst M ks s = some t) :
    banksMass M t < banksMass M s := by
  induction ks with
  | nil => cases h
  | cons k ks ih =>
    cases e : s k with
    | nil => apply ih; simpa [popFirst,e] using h
    | cons a w =>
      simp only [popFirst,e,List.isEmpty_cons, Bool.false_eq_true, ↓reduceIte, List.tail_cons,
        Option.some.injEq] at h
      subst t
      apply Finset.sum_lt_sum
      · intro j _
        by_cases eq : j = k
        · subst j; simp [e]
        · simp [Function.update_of_ne eq]
      · exact ⟨k, Finset.mem_univ _, by simp [e]⟩

private def cleaning (b : Bool) (s : Banks M) : Config M :=
  ⟨some none,(false,b,M.initialState),s⟩

private def written (b : Bool) (s : Banks M) : Config M :=
  ⟨none,(false,false,M.initialState),Function.update s M.k₁ (out.symm b :: s M.k₁)⟩

private theorem drain_spec (ks : List M.K) (b : Bool) (s : Banks M) :
    TM2.stepAux (drain M out ks) (false,b,M.initialState) s =
      match popFirst M ks s with
      | none => written M out b s
      | some t => cleaning M false t := by
  induction ks with
  | nil => rfl
  | cons k ks ih =>
    cases e : s k with
    | nil =>
      have hu : Function.update s k [] = s := by rw [← e]; exact Function.update_eq_self _ _
      simpa only [drain,TM2.stepAux,e,List.head?_nil,List.tail_nil,hu,popFirst,List.isEmpty_nil,
        Option.isSome_none,cond_false,↓reduceIte] using ih
    | cons a w => simp [drain, TM2.stepAux, popFirst,e,cleaning]

private def keys := (Finset.univ : Finset M.K).toList

private theorem none_iff (s : Banks M) : popFirst M (keys M) s = none ↔ ∀ k, s k = [] := by
  simp [keys,popFirst_none]

private def allEmpty (s : Banks M) : Bool := (keys M).all (fun k => (s k).isEmpty)

private theorem empty_iff (s : Banks M) : allEmpty M s = true ↔ ∀ k, s k = [] := by
  simp [allEmpty,keys,List.all_eq_true]

private theorem written_clean (s : Banks M) (b : Bool) (h : ∀ k, s k = []) :
    written M out b s = haltList (machine M out ready) [out.symm b] := by
  have hh : s = fun _ => [] := funext h
  subst s
  unfold written haltList
  congr 1
  funext k
  by_cases he : k = M.k₁
  · subst k; simp [machine]
  · simp [machine,he]

private theorem drain_run (b : Bool) (s : Banks M) :
    ∃ n ≤ banksMass M s + 1, (tick M out ready)^[n] (some (cleaning M b s)) =
      some (haltList (machine M out ready) [out.symm (b && allEmpty M s)]) := by
  induction hmass : banksMass M s using Nat.strong_induction_on generalizing b s with
  | h m ih =>
    have hstep := congrArg some (drain_spec M out (keys M) b s)
    change tick M out ready (some (cleaning M b s)) = _ at hstep
    cases hp : popFirst M (keys M) s with
    | none =>
      have emp := (none_iff M s).mp hp
      rw [hp] at hstep
      rw [(empty_iff M s).mpr emp, Bool.and_true]
      exact ⟨1,by omega,hstep.trans (congrArg some (written_clean M out ready s b emp))⟩
    | some t =>
      have dec := mass_strict M hp
      have no : allEmpty M s = false := by
        apply Bool.eq_false_iff.mpr
        intro he
        rw [(none_iff M s).mpr ((empty_iff M s).mp he)] at hp
        contradiction
      obtain ⟨n,hn,steps⟩ := ih (banksMass M t) (by omega) false t rfl
      refine ⟨n + 1, by omega, ?_⟩
      rw [Function.iterate_succ_apply, hstep, hp]
      simpa [no] using steps

private def remaining (s : Banks M) := Function.update s M.k₁ (s M.k₁).tail

private def before (v : M.σ) (s : Banks M) := ready v && ((s M.k₁).head?.map out == some true)

/-- Read the status register, test the output head, then drain *all* banks.
A stray work symbol or output tail flips the verdict to false. -/
theorem cleanup (v : M.σ) (s : Banks M) :
    ∃ n ≤ banksMass M (remaining M s) + 2,
      (tick M out ready)^[n] (some (embed M ⟨none,v,s⟩)) =
        some (haltList (machine M out ready)
          [out.symm (before M out ready v s && allEmpty M (remaining M s))]) := by
  obtain ⟨n,hn,h⟩ := drain_run M out ready (before M out ready v s) (remaining M s)
  exact ⟨n+1,by omega,by rw [Function.iterate_succ_apply]; exact h⟩

private theorem banks_legal (s : Banks M) (v : M.σ) :
    (before M out ready v s && allEmpty M (remaining M s)) = true ↔
      ready v = true ∧ s = (haltList M [out.symm true]).stk := by
  rw [Bool.and_eq_true, empty_iff]
  simp only [before,Bool.and_eq_true,beq_iff_eq]
  constructor
  · rintro ⟨⟨good,head⟩,rest⟩
    refine ⟨good,funext fun k => ?_⟩
    by_cases h : k = M.k₁
    · subst k
      have tail := rest M.k₁
      simp only [remaining,Function.update_self] at tail
      have he : s M.k₁ = [out.symm true] := by
        cases hs : s M.k₁ with
        | nil => simp [hs] at head
        | cons a as =>
          have ha : out a = true := by simpa [hs] using head
          have hv : a = out.symm true := out.injective (by simpa using ha)
          have hn : as = [] := by simpa [hs] using tail
          rw [hv,hn]
      simpa [haltList] using he
    · have := rest k
      simpa [remaining,Function.update_of_ne h,haltList,h] using this
  · rintro ⟨hv, rfl⟩
    refine ⟨⟨hv, by simp [haltList]⟩, fun k => ?_⟩
    by_cases e : k = M.k₁
    · subst k; simp [remaining,haltList]
    · simp [remaining,haltList,e]

private theorem remaining_le (s : Banks M) (k : M.K) :
    ((remaining M s) k).length ≤ (s k).length := by
  by_cases e : k = M.k₁
  · subst k; simp [remaining]
  · simp [remaining,Function.update_of_ne e]

private theorem mass_le (s : Banks M) (h : ℕ) (hs : ∀ k, (s k).length ≤ h) :
    banksMass M (remaining M s) ≤ Fintype.card M.K * h := by
  calc
    _ ≤ ∑ _ : M.K, h := Finset.sum_le_sum (fun k _ => (remaining_le M s k).trans (hs k))
    _ = _ := by simp

section ClosedClock

variable {Γ : Type} (D : TM2ComputableAux Γ Bool) [DecidableEq D.tm.σ]

abbrev clock := ClockedVerifierTM2.machine D.tm

def readyClock (v : (clock D).σ) : Bool :=
  v.1 && decide (v.2 = D.tm.initialState)

noncomputable def totalMachine := machine (clock D) D.outputAlphabet (readyClock D)

/-- The loader fills only the distinguished unary bank besides the ordinary input.
All finite control fields equal the entry point of the total machine. -/
def loaded (input : List Γ) (fuel : ℕ) : (totalMachine D).Cfg :=
  embed (clock D) (ClockedVerifierTM2.prepared D.tm (List.replicate fuel ())
    (initList D.tm (input.map D.inputAlphabet.symm)))

private def atDeadline (c : D.tm.Cfg) : (clock D).Cfg :=
  ⟨none, (c.l.isNone,c.var),fun k => match k with | .inl _ => [] | .inr i => c.stk i⟩

omit [DecidableEq D.tm.σ] in
private theorem raw_deadline (fuel : ℕ) (c : D.tm.Cfg) :
    (ClockedVerifierTM2.tick D.tm)^[fuel+1]
      (some (ClockedVerifierTM2.prepared D.tm (List.replicate fuel ()) c)) =
      some (atDeadline D ((stutterStep D.tm)^[fuel] c)) := by
  induction fuel generalizing c with
  | zero =>
    rcases c with ⟨l,v,s⟩
    apply congrArg some
    change (⟨none,(l.isNone,v),_⟩ : (clock D).Cfg) = ⟨none,(l.isNone,v),_⟩
    congr 1
    funext k
    rcases k with ⟨⟩ | i <;> rfl
  | succ n ih =>
    rw [List.replicate_succ,Function.iterate_succ_apply,ClockedVerifierTM2.fuel_step,ih]
    rfl

private theorem correct_bit (c : D.tm.Cfg) :
    (before (clock D) D.outputAlphabet (readyClock D) (atDeadline D c).var (atDeadline D c).stk
      && allEmpty (clock D) (remaining (clock D) (atDeadline D c).stk)) =
        ClockedVerifierSemantics.clean D c := by
  apply Bool.eq_iff_iff.mpr
  rw [banks_legal,ClockedVerifierSemantics.clean_iff]
  constructor
  · rintro ⟨hr,hs⟩
    change (c.l.isNone && decide (c.var = D.tm.initialState)) = true at hr
    rw [Bool.and_eq_true,Option.isNone_iff_eq_none,decide_eq_true_eq] at hr
    have hb : c.stk = (haltList D.tm [D.outputAlphabet.symm true]).stk := by
      funext k
      have h := congrFun hs (Sum.inr k)
      by_cases e : k = D.tm.k₁
      · subst k
        simp [atDeadline,clock,ClockedVerifierTM2.machine,haltList] at h ⊢
        exact h
      · simpa [atDeadline,clock,ClockedVerifierTM2.machine,haltList,e] using h
    rcases c with ⟨l,v,s⟩
    congr
    · exact hr.1
    · exact hr.2
  · rintro rfl
    refine ⟨by simp [readyClock,atDeadline,haltList],?_⟩
    funext k
    cases k with
    | inl u => rfl
    | inr i =>
      by_cases e : i = D.tm.k₁
      · subst i; simp [atDeadline,clock,ClockedVerifierTM2.machine,haltList]; rfl
      · simp [atDeadline,clock,ClockedVerifierTM2.machine,haltList,e]

/-- Total physical output, for a preloaded input, on every byte word including
unhalted, malformed, or dirty verifier runs. The cleanup budget counts every bank. -/
theorem total_from_loaded (input : List Γ) (fuel : ℕ) :
    ∃ steps ≤ fuel + 3 + Fintype.card (clock D).K * (input.length + fuel * maxPushesPerStep D.tm),
      (fun z : Option (totalMachine D).Cfg => z.bind (totalMachine D).step)^[steps]
        (some (loaded D input fuel)) = some (haltList (totalMachine D)
          [D.outputAlphabet.symm (ClockedVerifierSemantics.runBit D input fuel)]) := by
  let initial := initList D.tm (input.map D.inputAlphabet.symm)
  let c := (stutterStep D.tm)^[fuel] initial
  let d := atDeadline D c
  have sim := sim_run (clock D) D.outputAlphabet (readyClock D) (fuel+1) _ _ (raw_deadline D fuel initial)
  obtain ⟨n,hn,stop⟩ := cleanup (clock D) D.outputAlphabet (readyClock D) d.var d.stk
  have hmass : banksMass (clock D) (remaining (clock D) d.stk) ≤
      Fintype.card (clock D).K * (input.length + fuel * maxPushesPerStep D.tm) := by
    apply mass_le
    intro k
    cases k with
    | inl u => exact Nat.zero_le _
    | inr i =>
      have hh := stack_length_at_horizon_le D.tm (input.map D.inputAlphabet.symm) (le_refl fuel) i
      rw [List.length_map] at hh
      exact hh
  refine ⟨n + (fuel+1), by omega, ?_⟩
  change (tick (clock D) D.outputAlphabet (readyClock D))^[_] _ = _
  rw [Function.iterate_add_apply]
  have hbit := correct_bit D c
  change (before _ _ _ d.var d.stk && allEmpty _ (remaining _ d.stk)) = _ at hbit
  rw [hbit] at stop
  exact (congrArg ((tick (clock D) D.outputAlphabet (readyClock D))^[n]) sim).trans stop

end ClosedClock

end

end GoalPNP.CleanClockedOutput

#print axioms GoalPNP.CleanClockedOutput.cleanup
#print axioms GoalPNP.CleanClockedOutput.total_from_loaded

import GuardedPruningCost
import GuardedUnit

set_option autoImplicit false

namespace ComponentUnitReader

open TGLExt.PonteCookLevin ClauseContinuation

def vars (c : Clause) : Finset Nat := (c.map Prod.fst).toFinset
def varsOf (p : FormulaCrua) : Finset Nat := p.toFinset.biUnion vars
def touches (c : Clause) (s : Finset Nat) : Bool := decide (¬Disjoint (vars c) s)

def project (p : FormulaCrua) (s : Finset Nat) := p.filter (touches · s)

def expand (p : FormulaCrua) (s : Finset Nat) : Finset Nat := s ∪ varsOf (project p s)

def rounds (p : FormulaCrua) (s : Finset Nat) : Nat → Finset Nat
  | 0 => s
  | t+1 => let v := expand p s
           if v = s then s else rounds p v t

def component (p : FormulaCrua) (z : Nat) : Finset Nat :=
  rounds p {z} (varsOf p).card

def Closed (p : FormulaCrua) (s : Finset Nat) : Prop :=
  ∀ c ∈ p, touches c s = true → vars c ⊆ s

private theorem var_mem {c : Clause} {l : Nat × Bool} (hl : l ∈ c) : l.1 ∈ vars c := by
  exact List.mem_toFinset.mpr (List.mem_map.mpr ⟨l,hl,rfl⟩)

private theorem vars_mem {p : FormulaCrua} {c : Clause} (hc : c ∈ p) : vars c ⊆ varsOf p :=
  fun _ hi => Finset.mem_biUnion.mpr ⟨c,List.mem_toFinset.mpr hc,hi⟩

private theorem grows (p : FormulaCrua) (s : Finset Nat) : s ⊆ expand p s := Finset.subset_union_left

private theorem expand_bounds {p : FormulaCrua} {s u : Finset Nat} (hs : s ⊆ u)
    (hp : varsOf p ⊆ u) : expand p s ⊆ u := by
  intro x hx
  rcases Finset.mem_union.mp hx with h | h
  · exact hs h
  · obtain ⟨c,hc,hi⟩ := Finset.mem_biUnion.mp h
    exact hp (vars_mem (List.mem_filter.mp (List.mem_toFinset.mp hc)).1 hi)

theorem fixed_closed {p : FormulaCrua} {s : Finset Nat} (h : expand p s = s) : Closed p s := by
  intro c hc ht i hi
  rw [← h]
  exact Finset.mem_union_right _ (vars_mem (p := project p s) (List.mem_filter.mpr ⟨hc,ht⟩) hi)

theorem closed_fixed {p : FormulaCrua} {s : Finset Nat} (h : Closed p s) : expand p s = s := by
  apply Finset.Subset.antisymm _ (grows p s)
  intro i hi
  rcases Finset.mem_union.mp hi with hi | hi
  · exact hi
  · obtain ⟨c,hc,hl⟩ := Finset.mem_biUnion.mp hi
    obtain ⟨hc,ht⟩ := List.mem_filter.mp (List.mem_toFinset.mp hc)
    exact h c hc ht hl

private theorem rounds_closed (p : FormulaCrua) (u : Finset Nat) (hp : varsOf p ⊆ u)
    (n : Nat) (s : Finset Nat) (hs : s ⊆ u) (hn : u.card ≤ s.card+n) :
    Closed p (rounds p s n) := by
  induction n generalizing s with
  | zero =>
    apply fixed_closed
    change expand p s = s
    by_contra h
    have lt := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨grows p s, Ne.symm h⟩)
    have le := Finset.card_le_card (expand_bounds hs hp)
    omega
  | succ n ih =>
    rw [rounds]
    split
    next he => exact fixed_closed he
    next he =>
      have lt := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨grows p s, Ne.symm he⟩)
      exact ih _ (expand_bounds hs hp) (by omega)

theorem component_closed (p : FormulaCrua) (z : Nat) : Closed p (component p z) := by
  let u := insert z (varsOf p)
  apply rounds_closed p u (Finset.subset_insert _ _)
  · exact Finset.singleton_subset_iff.mpr (Finset.mem_insert_self _ _)
  · have h := Finset.card_insert_le z (varsOf p)
    simpa [u, Nat.add_comm] using h

private theorem rounds_extend (p : FormulaCrua) (s : Finset Nat) (n : Nat) : s ⊆ rounds p s n := by
  induction n generalizing s with
  | zero => exact Finset.Subset.rfl
  | succ n ih =>
    rw [rounds]; split
    · exact Finset.Subset.rfl
    · exact (grows p s).trans (ih _)

theorem seed_mem (p : FormulaCrua) (i : Nat) : i ∈ component p i :=
  rounds_extend p {i} _ (Finset.mem_singleton_self _)

private theorem restrict_model {p : FormulaCrua} {s : Finset Nat} {a : Assignment} (h : models a p) :
    models a (project p s) := fun c hc => h c (List.mem_filter.mp hc).1

theorem veto_local {p : FormulaCrua} (hp : SATcru p) (l : Nat × Bool) {s : Finset Nat}
    (hz : l.1 ∈ s) (cut : Closed p s) :
    SATcru (p ++ veto [l]) ↔ SATcru (project p s ++ veto [l]) := by
  rw [sat_append_veto, sat_append_veto]
  constructor
  · rintro ⟨a,ha,hn⟩
    exact ⟨a, restrict_model ha, hn⟩
  · rintro ⟨a,ha,hn⟩
    obtain ⟨b,hb⟩ := hp
    let glued : Assignment := fun i => if i ∈ s then a i else b i
    refine ⟨glued, ?_, ?_⟩
    · intro c hc
      cases ht : touches c s with
      | true =>
        obtain ⟨x,hx,hv⟩ := ha c (List.mem_filter.mpr ⟨hc,ht⟩)
        exact ⟨x,hx,by simpa [glued, cut c hc ht (var_mem hx)] using hv⟩
      | false =>
        have hdis : Disjoint (vars c) s := by simpa [touches] using ht
        obtain ⟨x,hx,hv⟩ := hb c hc
        have hnot := Finset.disjoint_left.mp hdis (var_mem hx)
        exact ⟨x,hx,by simpa [glued,hnot] using hv⟩
    · simpa [holds,glued,hz] using hn

def unitReader (p : FormulaCrua) (l : Nat × Bool) : Bool :=
  redundant (project p (component p l.1)) [l]

theorem unitReader_correct {p : FormulaCrua} (hp : SATcru p) (l : Nat × Bool) :
    unitReader p l = redundant p [l] := by
  apply Bool.eq_iff_iff.mpr
  rw [unitReader, redundant_correct, redundant_correct]
  exact not_congr (veto_local hp l (seed_mem p l.1) (component_closed p l.1)).symm

#print axioms ComponentUnitReader.unitReader_correct

private theorem stays {p : FormulaCrua} {s t : Finset Nat} (h : s ⊆ t) (ht : Closed p t) :
    expand p s ⊆ t := by
  intro i hi
  rcases Finset.mem_union.mp hi with hi | hi
  · exact h hi
  · obtain ⟨c,hc,hl⟩ := Finset.mem_biUnion.mp hi
    obtain ⟨hc,hit⟩ := List.mem_filter.mp (List.mem_toFinset.mp hc)
    apply ht c hc _ hl
    simp only [touches, decide_eq_true_eq] at hit ⊢
    exact fun d => hit (d.mono_right h)

private theorem rounds_stay {p : FormulaCrua} {t : Finset Nat} (ht : Closed p t)
    (n : Nat) {s : Finset Nat} (hs : s ⊆ t) : rounds p s n ⊆ t := by
  induction n generalizing s with
  | zero => exact hs
  | succ n ih =>
    rw [rounds]; split
    · exact hs
    · exact ih (stays hs ht)

theorem component_least {p : FormulaCrua} {z : Nat} {t : Finset Nat}
    (ht : Closed p t) (hz : z ∈ t) : component p z ⊆ t :=
  rounds_stay ht _ (Finset.singleton_subset_iff.mpr hz)

private abbrev seed : Nat × Bool := (0,true)
private abbrev cutSet : Finset Nat := {0,1}
private abbrev base : FormulaCrua := [[seed,(1,false)],[seed,(1,true)]]
private def prefixAt (k : Nat) := pruneFrom [] (GuardedPruningCost.stream k)
private def fresh (k : Nat) : Clause := [(2*k+2,true),(2*k+3,true)]

private theorem pref_zero : prefixAt 0 = base := by
  rw [prefixAt, GuardedPruningCost.prefix_kept]; rfl

private theorem pref_succ (k : Nat) : prefixAt (k+1) = fresh k :: prefixAt k := by
  unfold prefixAt
  rw [GuardedPruningCost.prefix_kept, GuardedPruningCost.prefix_kept]
  rfl

private theorem freshMiss (k : Nat) : touches (fresh k) cutSet = false := by
  have hd : Disjoint (vars (fresh k)) cutSet := by
    apply Finset.disjoint_left.mpr
    intro i hi hc
    simp [vars,fresh] at hi
    simp [cutSet] at hc
    omega
  simp [touches,hd]

private theorem pref_cut (k : Nat) : Closed (prefixAt k) cutSet := by
  induction k with
  | zero =>
    rw [pref_zero]
    intro c hc
    rcases List.mem_cons.mp hc with rfl | hc
    · decide
    · obtain rfl := List.mem_singleton.mp hc
      decide
  | succ k ih =>
    rw [pref_succ]
    intro c hc ht
    rcases List.mem_cons.mp hc with rfl | hc
    · rw [freshMiss] at ht
      contradiction
    · exact ih c hc ht

private theorem anchor_mem (k : Nat) : [seed,(1,true)] ∈ prefixAt k := by
  induction k with
  | zero => rw [pref_zero]; decide
  | succ k ih => rw [pref_succ]; exact List.mem_cons_of_mem _ ih

private theorem pref_component (k : Nat) : component (prefixAt k) 0 = cutSet := by
  apply Finset.Subset.antisymm (component_least (pref_cut k) (by decide))
  let s := component (prefixAt k) 0
  have hz : 0 ∈ s := seed_mem _ _
  have hit : touches [seed,(1,true)] s = true := by
    simp only [touches, decide_eq_true_eq]
    intro hd
    exact Finset.disjoint_left.mp hd (by decide : 0 ∈ vars [seed,(1,true)]) hz
  have h₁ : 1 ∈ s := component_closed _ _ _ (anchor_mem k) hit (by decide)
  intro i hi
  simp only [cutSet,Finset.mem_insert, Finset.mem_singleton] at hi
  rcases hi with rfl | rfl
  · exact hz
  · exact h₁

theorem projected_family (k : Nat) :
    project (pruneFrom [] (GuardedPruningCost.stream k))
      (component (pruneFrom [] (GuardedPruningCost.stream k)) 0) =
      [[(0,true),(1,false)],[(0,true),(1,true)]] := by
  change project (prefixAt k) (component (prefixAt k) 0) = base
  rw [pref_component]
  induction k with
  | zero => rw [pref_zero]; decide
  | succ k ih => simpa [pref_succ, project, freshMiss] using ih

/-- Checks in the expensive final query, after the incidence projection has been computed. -/
theorem projected_family_checks (k : Nat) :
    GuardedPruningCost.clauseChecks
      (project (pruneFrom [] (GuardedPruningCost.stream k))
        (component (pruneFrom [] (GuardedPruningCost.stream k)) 0)) [(0,true)] = 10 := by
  rw [projected_family]
  decide

#print axioms ComponentUnitReader.projected_family_checks

/-- Every guarded clause meets the distinguished variable even before closure. -/
theorem project_guarded (p : FormulaCrua) :
    project (GuardedUnit.guarded p) (component (GuardedUnit.guarded p) 0) =
      GuardedUnit.guarded p := by
  apply List.filter_eq_self.mpr
  intro c hc
  obtain ⟨d, _, rfl⟩ := List.mem_map.mp hc
  simp only [touches, decide_eq_true_eq]
  intro hd
  have h : GuardedUnit.guardLit ∈ GuardedUnit.guardClause d :=
    List.mem_append.mpr (.inr List.mem_cons_self)
  exact Finset.disjoint_left.mp hd (var_mem h) (seed_mem _ _)

#print axioms ComponentUnitReader.project_guarded

end ComponentUnitReader

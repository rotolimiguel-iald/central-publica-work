import TGLExt.PonteCookLevin

set_option autoImplicit false

namespace ClauseContinuation

open TGLExt.PonteCookLevin

abbrev Assignment := Nat → Bool
abbrev Clause := List (Nat × Bool)

def holds (a : Assignment) (c : Clause) : Prop :=
  ∃ l ∈ c, a l.1 = l.2

def models (a : Assignment) (p : FormulaCrua) : Prop :=
  ∀ c ∈ p, holds a c

/-- A suffix of unit clauses fixing every literal of the given clause to false. -/
def veto (c : Clause) : FormulaCrua :=
  c.map fun l => [(l.1, !l.2)]

theorem models_append (a : Assignment) (p s : FormulaCrua) :
    models a (p ++ s) ↔ models a p ∧ models a s := by
  simp [models, List.mem_append, or_imp, forall_and]

theorem models_veto (a : Assignment) (c : Clause) :
    models a (veto c) ↔ ¬ holds a c := by
  simp only [veto, models, holds, List.mem_map, forall_exists_index,
    and_imp, forall_apply_eq_imp_iff₂, List.mem_singleton,
    exists_eq_left, not_exists, not_and]
  constructor <;> intro h l hl <;> have e := h l hl <;>
    cases ha : a l.1 <;> cases hb : l.2 <;> simp_all

theorem sat_append_veto (p : FormulaCrua) (c : Clause) :
    SATcru (p ++ veto c) ↔ ∃ a, models a p ∧ ¬ holds a c := by
  change (∃ a, models a (p ++ veto c)) ↔ _
  simp_rw [models_append, models_veto]

theorem member_veto_unsat {p : FormulaCrua} {c : Clause} (hc : c ∈ p) :
    ¬ SATcru (p ++ veto c) := by
  rintro hs
  obtain ⟨a, ha, hc'⟩ := (sat_append_veto p c).mp hs
  exact hc' (ha c hc)

/-- Queries only use clauses literally present in the opposite prefix. -/
def impliesEachClause (p q : FormulaCrua) : Prop :=
  ∀ c ∈ q, ¬ SATcru (p ++ veto c)

theorem impliesEachClause_iff (p q : FormulaCrua) :
    impliesEachClause p q ↔ ∀ a, models a p → models a q := by
  constructor
  · intro h a ha c hc
    by_contra hf
    exact h c hc ((sat_append_veto p c).mpr ⟨a, ha, hf⟩)
  · intro h c hc hs
    obtain ⟨a, ha, hf⟩ := (sat_append_veto p c).mp hs
    exact hf (h a ha c hc)

/-- Exactly when a pruning decision preserves the SAT bit after every continuation. -/
theorem context_equivalence (p q : FormulaCrua) :
    (∀ s, SATcru (p ++ s) ↔ SATcru (q ++ s)) ↔
      impliesEachClause p q ∧ impliesEachClause q p := by
  constructor
  · intro h
    exact ⟨fun c hc hs => member_veto_unsat hc ((h (veto c)).mp hs),
           fun c hc hs => member_veto_unsat hc ((h (veto c)).mpr hs)⟩
  · rintro ⟨hp, hq⟩ s
    change (∃ a, models a (p ++ s)) ↔ (∃ a, models a (q ++ s))
    simp_rw [models_append]
    exact ⟨fun ⟨a, ha, hs⟩ => ⟨a, (impliesEachClause_iff p q).mp hp a ha, hs⟩,
           fun ⟨a, ha, hs⟩ => ⟨a, (impliesEachClause_iff q p).mp hq a ha, hs⟩⟩

/-- For width-three CNF every observable distinction has a suffix of at most
three unit clauses. Empty clauses, tautologies and repetitions are allowed. -/
theorem three_unit_suffixes_suffice (p q : FormulaCrua)
    (wp : ∀ c ∈ p, c.length ≤ 3) (wq : ∀ c ∈ q, c.length ≤ 3) :
    (∀ s, SATcru (p ++ s) ↔ SATcru (q ++ s)) ↔
    (∀ s : FormulaCrua, s.length ≤ 3 → (∀ u ∈ s, u.length = 1) →
      (SATcru (p ++ s) ↔ SATcru (q ++ s))) := by
  constructor
  · exact fun h s _ _ => h s
  · intro h
    have hv (c : Clause) (w : c.length ≤ 3) :
        SATcru (p ++ veto c) ↔ SATcru (q ++ veto c) := by
      apply h (veto c) (by simpa [veto] using w)
      intro u hu
      obtain ⟨l, _, rfl⟩ := List.mem_map.mp hu
      rfl
    exact (context_equivalence p q).mpr
      ⟨fun c hc hs => member_veto_unsat hc ((hv c (wq c hc)).mp hs),
       fun c hc hs => member_veto_unsat hc ((hv c (wp c hc)).mpr hs)⟩

/-- This exact specification already contains the decision problem for the
empty clause. A veto profile is useful only with a costed way to produce it. -/
theorem empty_clause_query (p : FormulaCrua) :
    impliesEachClause p [[]] ↔ ¬ SATcru p := by
  simp [impliesEachClause, veto]

end ClauseContinuation

#print axioms ClauseContinuation.context_equivalence
#print axioms ClauseContinuation.three_unit_suffixes_suffice
#print axioms ClauseContinuation.empty_clause_query

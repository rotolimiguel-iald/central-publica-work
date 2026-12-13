import ClauseContinuation

set_option autoImplicit false

namespace ClauseContinuation

open TGLExt.PonteCookLevin

/-- The literal alphabet is obtained by reading the two prefixes. Repeated
symbols only enlarge this upper bound, so deduplication is optional. -/
def probeWords (literals : List (Nat × Bool)) : Nat → List Clause
  | 0 => [[]]
  | k + 1 => literals.flatMap fun l => (probeWords literals k).map (l :: ·)

private theorem length_prepend_all (xs : List (Nat × Bool)) (ws : List Clause) :
    (xs.flatMap fun l => ws.map (l :: ·)).length = xs.length * ws.length := by
  induction xs with
  | nil => simp
  | cons a xs ih => simp [ih, Nat.succ_mul, Nat.add_comm]

theorem probeWords_length (xs : List (Nat × Bool)) (k : Nat) :
    (probeWords xs k).length = xs.length ^ k := by
  induction k with
  | zero => simp [probeWords]
  | succ k ih => rw [probeWords, length_prepend_all, ih, pow_succ, Nat.mul_comm]

private theorem in_probeWords (xs : List (Nat × Bool)) (c : Clause)
    (hc : ∀ l ∈ c, l ∈ xs) : c ∈ probeWords xs c.length := by
  induction c with
  | nil => simp [probeWords]
  | cons a cs ih =>
    exact List.mem_flatMap.mpr ⟨a, hc _ List.mem_cons_self,
      List.mem_map.mpr ⟨cs, ih (fun l hl => hc l (List.mem_cons_of_mem _ hl)), rfl⟩⟩

def profileQueries (xs : List (Nat × Bool)) : List Clause :=
  probeWords xs 0 ++ probeWords xs 1 ++ probeWords xs 2 ++ probeWords xs 3

theorem profile_size (xs : List (Nat × Bool)) :
    (profileQueries xs).length = 1 + xs.length + xs.length^2 + xs.length^3 := by
  simp [profileQueries, probeWords_length, Nat.add_assoc]

private theorem in_profile (xs : List (Nat × Bool)) (c : Clause)
    (h : ∀ l ∈ c, l ∈ xs) (w : c.length ≤ 3) : c ∈ profileQueries xs := by
  have hc := in_probeWords xs c h
  have casesLength : c.length = 0 ∨ c.length = 1 ∨ c.length = 2 ∨ c.length = 3 := by omega
  rcases casesLength with h0 | h1 | h2 | h3 <;> simp_all [profileQueries]

/-- Equality of the answers to a polynomial number of explicitly listed
queries is necessary and sufficient for universal continuation equivalence.
Producing the answers has its own cost. -/
theorem profile_exact (p q : FormulaCrua)
    (wp : ∀ c ∈ p, c.length ≤ 3) (wq : ∀ c ∈ q, c.length ≤ 3) :
    (∀ s, SATcru (p ++ s) ↔ SATcru (q ++ s)) ↔
    (∀ c ∈ profileQueries (p ++ q).flatten, SATcru (p ++ veto c) ↔ SATcru (q ++ veto c)) := by
  constructor
  · exact fun h c _ => h (veto c)
  · intro h
    have inside (c : Clause) (hc : c ∈ p ++ q) (w : c.length ≤ 3) :
        c ∈ profileQueries (p ++ q).flatten :=
      in_profile _ c (fun l hl => List.mem_flatten.mpr ⟨c, hc, hl⟩) w
    exact (context_equivalence p q).mpr
      ⟨fun c hc hs => member_veto_unsat hc
         ((h c (inside c (List.mem_append.mpr (Or.inr hc)) (wq c hc))).mp hs),
       fun c hc hs => member_veto_unsat hc
         ((h c (inside c (List.mem_append.mpr (Or.inl hc)) (wp c hc))).mpr hs)⟩

end ClauseContinuation

#print axioms ClauseContinuation.profile_size
#print axioms ClauseContinuation.profile_exact

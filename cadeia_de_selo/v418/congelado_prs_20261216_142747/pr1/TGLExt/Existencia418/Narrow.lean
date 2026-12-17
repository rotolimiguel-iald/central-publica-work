import TGLExt.Existencia418.DenseWall

/- Sign-independent upper bounds for a family of ordered graphs.
   A high pivot has only the two lower neighbors of its edge.
   A spine pivot has at most its predecessor. -/
set_option autoImplicit false
set_option maxHeartbeats 2200000
namespace Exist418

def down : Nat → List Nat
  | 0 => []
  | k+1 => k::down k

theorem down_length (k : Nat) : (down k).length = k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [down,ih]

theorem down_mem (i k : Nat) : i ∈ down k ↔ i < k := by
  induction k with
  | zero => simp [down]
  | succ k ih => rw [down,List.mem_cons,ih]; omega

theorem uniq_nodup (s : List Nat) : (uniq s).Nodup := by
  induction s with
  | nil => simp [uniq]
  | cons i s ih =>
    rw [uniq]
    split
    · exact ih
    · rename_i hn
      exact List.nodup_cons.mpr ⟨fun h => hn (List.contains_iff_mem.mpr ((mem_uniq _ _).mp h)),ih⟩

def edgeIndex (n i : Nat) := (i - (n+1))/2
def lower (n i j : Nat) : Prop :=
  if i ≤ n then i = j+1
  else j ≤ n ∧ (j = edgeIndex n i ∨ j = edgeIndex n i + 1)

def aligned (n k : Nat) (d : DB) : Prop :=
  (∀ j ∈ support d, j < k) ∧
  ∀ c ∈ d, ∀ i ∈ c.scope, ∀ j ∈ c.scope, j < i → lower n i j

theorem neighbors (n i : Nat) (d : DB) (h : aligned n (i+1) d)
    (j : Nat) (hj : j ∈ boundary i d) : lower n i j := by
  obtain ⟨a,ne⟩ := (boundary_mem _ _ _).mp hj
  obtain ⟨c,hc,hj⟩ := List.mem_flatMap.mp a
  obtain ⟨hc,hi⟩ := List.mem_filter.mp hc
  have q := h.1 j (List.mem_flatMap.mpr ⟨c,hc,hj⟩)
  exact h.2 c hc i (List.contains_iff_mem.mp hi) j hj (by omega)

theorem alignment_step (n i : Nat) (d : DB) (h : aligned n (i+1) d) :
    aligned n i (step i d) := by
  constructor
  · intro j hj
    obtain ⟨a,b⟩ := removed _ _ _ hj
    have := h.1 _ a
    omega
  · intro c hc a ha b hb lt
    rcases List.mem_cons.mp hc with rfl|hr
    · have p := neighbors n i d h a ha
      have q := neighbors n i d h b hb
      unfold lower at *
      split at p
      · rename_i t; rw [if_pos t] at q; omega
      · rename_i t; rw [if_neg t] at q
        rw [if_pos p.1]; omega
    · exact h.2 c (List.mem_filter.mp hr).1 a ha b hb lt

theorem width_two (n k : Nat) (d : DB) (h : aligned n k d) :
    width (down k) d ≤ 2 := by
  induction k generalizing d with
  | zero => exact Nat.zero_le _
  | succ i ih =>
    rw [down,width,Nat.max_le]
    refine ⟨?_,ih _ (alignment_step n i d h)⟩
    have a := neighbors n i d h
    by_cases hi : i ≤ n
    · apply subset_len (boundary i d) [i-1,i] (uniq_nodup _)
      intro j hj
      have p := a j hj
      rw [lower, if_pos hi] at p
      simp; omega
    · apply subset_len (boundary i d) [edgeIndex n i,edgeIndex n i + 1] (uniq_nodup _)
      intro j hj
      have p := a j hj
      rw [lower,if_neg hi] at p
      simpa using p.2

theorem linear_volume (n k : Nat) (d : DB) (h : aligned n k d) :
    volume (down k) d ≤ 2*k + 2*(k-(n+1)) - 1 := by
  induction k generalizing d with
  | zero => exact Nat.zero_le _
  | succ i ih =>
    have v := ih _ (alignment_step n i d h)
    rw [down,volume,count,keys_count]
    have a := neighbors n i d h
    by_cases hi : i ≤ n
    · by_cases z : i = 0
      · have l := subset_len (boundary i d) [] (uniq_nodup _) (by
          intro j hj
          have p := a j hj
          rw [lower,if_pos hi] at p
          omega)
        have g : (boundary i d).length = 0 := Nat.eq_zero_of_le_zero l
        rw [g]; omega
      · have l := subset_len (boundary i d) [i-1] (uniq_nodup _) (by
          intro j hj
          have p := a j hj
          rw [lower, if_pos hi] at p
          simp; omega)
        have g : 2 ^ (boundary i d).length ≤ 2 ^ 1 := Nat.pow_le_pow_right (by decide) l
        omega
    · have l := width_two n (i+1) d h
      rw [down,width,Nat.max_le] at l
      have g : 2 ^ (boundary i d).length ≤ 2 ^ 2 := Nat.pow_le_pow_right (by decide) l.1
      omega

def localChain (n : Nat) : Formula :=
  [(0,true)] :: [(n,false)] ::
    (List.range n).flatMap (fun i =>
      let c := fun (s : Bool) =>
        [(i,false),(n+1+2*i+s.toNat,true),(i+1,true)]
      [c false,c true])

theorem chain_aligned (n : Nat) : aligned n (3*n+1) ((localChain n).map encode) := by
  have pat (c : Factor) (hc : c ∈ (localChain n).map encode) :
      c.scope = [0] ∨ c.scope = [n] ∨
      ∃ t < n, ∃ u, (u=0 ∨ u=1) ∧ c.scope = [t,n+1+2*t+u,t+1] := by
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
    rcases List.mem_cons.mp hl with rfl|ht
    · exact Or.inl rfl
    rcases List.mem_cons.mp ht with rfl|ht
    · exact Or.inr (Or.inl rfl)
    obtain ⟨t,ht,ht'⟩ := List.mem_flatMap.mp ht
    refine Or.inr (Or.inr ⟨t,List.mem_range.mp ht,?_⟩)
    rcases List.mem_cons.mp ht' with rfl|h
    · exact ⟨0,Or.inl rfl,rfl⟩
    rw [List.mem_singleton] at h
    subst l
    exact ⟨1,Or.inr rfl,rfl⟩
  constructor
  · intro j hj
    obtain ⟨c,hc,hj⟩ := List.mem_flatMap.mp hj
    rcases pat c hc with e|e|⟨t,lt,u,hu,e⟩ <;> simp [e] at hj <;> omega
  · intro c hc i hi j hj lt
    rcases pat c hc with e|e|⟨t,ht,u,hu,e⟩ <;> simp [e] at hi hj
    · omega
    · omega
    · unfold lower edgeIndex
      split <;> omega

theorem same_chain (n : Nat) :
    width (down (3*n+1)) ((localChain n).map encode) ≤ 2 ∧
    volume (down (3*n+1)) ((localChain n).map encode) ≤ 10*n+1 ∧
    (check (down (3*n+1)) ((localChain n).map encode) = true ↔ finiteSAT (localChain n)) := by
  have a := chain_aligned n
  have h := linear_volume _ _ _ a
  refine ⟨width_two _ _ _ a,by omega,?_⟩
  rw [check_iff _ _ (fun j hj => (down_mem _ _).mpr (a.1 j hj)),← finite_iff]
  unfold answer schedule
  rw [check_iff _ _ (fun j hj => (mem_uniq _ _).mpr hj)]

end Exist418

#print axioms Exist418.down_length
#print axioms Exist418.down_mem
#print axioms Exist418.uniq_nodup
#print axioms Exist418.neighbors
#print axioms Exist418.alignment_step
#print axioms Exist418.width_two
#print axioms Exist418.linear_volume
#print axioms Exist418.chain_aligned
#print axioms Exist418.same_chain

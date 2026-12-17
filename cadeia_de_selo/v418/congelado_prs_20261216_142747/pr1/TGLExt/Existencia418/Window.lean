import TGLExt.Existencia418.Narrow

/- Every input has its own effective window. The search order is fixed
   by the unary tape; no decomposition oracle or promise is executed. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Exist418

def Window (w : Nat) (f : Formula) :=
  ∀ c ∈ f, ∀ p ∈ c, ∀ q ∈ c, q.1 < p.1 + w
def Live (w k : Nat) (d : DB) : Prop :=
  (∀ j ∈ support d, j < k) ∧
  ∀ c ∈ d, ∀ a ∈ c.scope, ∀ b ∈ c.scope, b < a + w

theorem ready (w : Nat) (f : Formula) (h : Window w f) :
    Live w (unary f) (f.map encode) := by
  constructor
  · intro j hj
    obtain ⟨c,hc,hj⟩ := List.mem_flatMap.mp hj
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
    obtain ⟨p,hp,rfl⟩ := List.mem_map.mp hj
    exact bound_index f l hl p hp
  · intro c hc a ha b hb
    obtain ⟨l,hl,rfl⟩ := List.mem_map.mp hc
    obtain ⟨p,hp,rfl⟩ := List.mem_map.mp ha
    obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hb
    exact h l hl p hp q hq

theorem near (w i : Nat) (d : DB) (h : Live w (i+1) d)
    (j : Nat) (hj : j ∈ boundary i d) : j < i ∧ i < j+w := by
  obtain ⟨a,ne⟩ := (boundary_mem _ _ _).mp hj
  obtain ⟨c,hc,hj⟩ := List.mem_flatMap.mp a
  obtain ⟨hc,hi⟩ := List.mem_filter.mp hc
  have q := h.1 j (List.mem_flatMap.mpr ⟨c,hc,hj⟩)
  exact ⟨by omega,h.2 c hc j hj i (List.contains_iff_mem.mp hi)⟩

theorem live_step (w i : Nat) (d : DB) (h : Live w (i+1) d) :
    Live w i (step i d) := by
  constructor
  · intro j hj
    obtain ⟨a,b⟩ := removed _ _ _ hj
    have := h.1 _ a
    omega
  · intro c hc a ha b hb
    rcases List.mem_cons.mp hc with rfl|hr
    · have p := near w i d h a ha
      have q := near w i d h b hb
      omega
    · exact h.2 c (List.mem_filter.mp hr).1 a ha b hb

theorem window_width (w k : Nat) (d : DB) (h : Live w k d) :
    width (down k) d ≤ w-1 := by
  induction k generalizing d with
  | zero => exact Nat.zero_le _
  | succ i ih =>
    rw [down,width,Nat.max_le]
    refine ⟨?_,ih _ (live_step _ _ _ h)⟩
    let a := i+1-w
    have q := subset_len (boundary i d) ((List.range (w-1)).map (· + a)) (uniq_nodup _) (by
      intro j hj
      have t := near w i d h j hj
      refine List.mem_map.mpr ⟨j-a, List.mem_range.mpr ?_, ?_⟩ <;> unfold a <;> omega)
    rwa [List.length_map,List.length_range] at q

def windowAnswer (f : Formula) := check (down (unary f)) (f.map encode)
def windowCost (f : Formula) :=
  let d := f.map encode
  (loadDB d)^2 + bill (down (unary f)) d

theorem down_exact (f : Formula) : windowAnswer f = true ↔ finiteSAT f := by
  have h : Window (unary f) f := by
    intro c hc p hp q hq
    have := bound_index f c hc q hq
    omega
  have a := ready _ _ h
  rw [← finite_iff,windowAnswer, check_iff _ _ (fun j hj => (down_mem _ _).mpr (a.1 j hj)),
      answer, schedule, check_iff _ _ (fun j hj => (mem_uniq _ _).mpr hj)]

theorem window_volume (w : Nat) (f : Formula) (h : Window w f) :
    volume (down (unary f)) (f.map encode) ≤ unary f * 2^(w-1) := by
  have a := volume_width (down (unary f)) (f.map encode)
  rw [down_length] at a
  exact Nat.le_trans a (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide)
    (window_width _ _ _ (ready w f h))))

theorem by_keys (f : Formula) (t : Nat)
    (h : volume (down (unary f)) (f.map encode) ≤ t) :
    windowCost f ≤ poly (unary f) t := by
  let b := 1+2*unary f+2*t
  have z := initial_load f
  have u := budget (down (unary f)) (f.map encode) b (by unfold b; omega)
  rw [down_length] at u
  have v : loadDB (f.map encode) ^ 2 ≤ b^2 := Nat.pow_le_pow_left (by unfold b; omega) _
  have e : (2*unary f+2)*b^2 = b^2 + (2*unary f+1)*b^2 := by
    rw [show 2*unary f+2 = (2*unary f+1)+1 by omega,
        Nat.succ_mul (2*unary f+1) (b^2),Nat.add_comm _ (b^2)]
  change _ ≤ (2*unary f+2)*b^2
  rw [e]
  exact Nat.add_le_add v u

theorem log_window (w a : Nat) (f : Formula) (h : Window w f)
    (hw : 2^(w-1) ≤ (unary f+1)^a) :
    windowCost f ≤ poly (unary f) (unary f * (unary f+1)^a) :=
  by_keys f _ (Nat.le_trans (window_volume w f h) (Nat.mul_le_mul_left _ hw))

end Exist418

#print axioms Exist418.ready
#print axioms Exist418.near
#print axioms Exist418.live_step
#print axioms Exist418.window_width
#print axioms Exist418.down_exact
#print axioms Exist418.window_volume
#print axioms Exist418.by_keys
#print axioms Exist418.log_window

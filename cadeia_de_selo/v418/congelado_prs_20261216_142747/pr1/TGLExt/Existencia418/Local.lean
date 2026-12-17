import Std

/- A table is data, never a delayed call to a previous solver.
   An input clause is one forbidden row, including the empty clause. -/
set_option autoImplicit false
set_option maxHeartbeats 1600000
namespace Exist418
abbrev Word := Nat → Bool
abbrev Clause := List (Nat × Bool)
abbrev Formula := List Clause
abbrev Row := List Bool
structure Factor where
  scope : List Nat
  rows : List Row
  allow : Bool
  deriving Repr

abbrev DB := List Factor
def holds (c : Factor) (x : Word) : Bool := c.rows.contains (c.scope.map x) == c.allow
def reads (d : DB) (x : Word) := d.all (fun c => holds c x)
def encode (c : Clause) : Factor := ⟨c.map Prod.fst, [c.map (fun p => !p.2)], false⟩
def litOK (x : Word) (c : Clause) := c.any fun p => x p.1 == p.2

theorem mismatch (x : Word) (c : Clause) :
    (c.map Prod.fst).map x = c.map (fun p => !p.2) ↔ litOK x c = false := by
  induction c with
  | nil => simp [litOK]
  | cons p c ih =>
    have e : litOK x (p::c) = ((x p.1 == p.2) || litOK x c) := rfl
    rw [e, List.map_cons, List.map_cons, List.map_cons, List.cons.injEq, ih]
    cases h : x p.1 <;> cases hb : p.2 <;> simp

theorem encode_ok (x : Word) (c : Clause) : holds (encode c) x = litOK x c := by
  have a : [c.map (fun p => !p.2)].contains ((c.map Prod.fst).map x) = !(litOK x c) := by
    apply Bool.eq_iff_iff.mpr
    rw [List.contains_iff_mem, List.mem_singleton, mismatch]
    simp
  unfold holds encode
  dsimp only
  rw [a]
  cases litOK x c <;> rfl

def keys : List Nat → List Row
  | [] => [[]]
  | _::vs => let r := keys vs; r.map (false :: ·) ++ r.map (true :: ·)

theorem keys_count (s : List Nat) : (keys s).length = 2 ^ s.length := by
  induction s with
  | nil => rfl
  | cons i s ih => simp [keys, ih, Nat.pow_succ, Nat.mul_two]

theorem keys_complete (s : List Nat) (x : Word) : s.map x ∈ keys s := by
  induction s with
  | nil => simp [keys]
  | cons i s ih =>
    rw [List.map_cons]
    cases x i
    · exact List.mem_append_left _ (List.mem_map.mpr ⟨_, ih, rfl⟩)
    · exact List.mem_append_right _ (List.mem_map.mpr ⟨_, ih, rfl⟩)

def put (x : Word) (i : Nat) (b : Bool) : Word := fun j => if j = i then b else x j
def unpack : List Nat → Row → Word
  | i::s, b::r => put (unpack s r) i b
  | _, _ => fun _ => false

theorem recover (s : List Nat) (x : Word) (j : Nat) (hj : j ∈ s) :
    unpack s (s.map x) j = x j := by
  induction s with
  | nil => simp at hj
  | cons i s ih =>
    simp only [List.map_cons, unpack, put]
    split
    · subst j; rfl
    · exact ih ((List.mem_cons.mp hj).resolve_left (by assumption))

def uniq : List Nat → List Nat
  | [] => []
  | i::s => if s.contains i then uniq s else i :: uniq s

theorem mem_uniq (s : List Nat) (j : Nat) : j ∈ uniq s ↔ j ∈ s := by
  induction s with
  | nil => simp [uniq]
  | cons i s ih =>
    rw [uniq]
    split
    · rename_i h
      rw [ih, List.mem_cons]
      exact ⟨Or.inr, fun t => t.elim (fun e => e.symm ▸ List.contains_iff_mem.mp h) id⟩
    · simp [ih]

def support (d : DB) := d.flatMap Factor.scope
def bucket (i : Nat) (d : DB) := d.filter fun c => c.scope.contains i
def rest (i : Nat) (d : DB) := d.filter fun c => !(c.scope.contains i)
def boundary (i : Nat) (d : DB) := uniq ((support (bucket i d)).filter fun j => j != i)
def localTest (i : Nat) (d : DB) (x : Word) :=
  reads (bucket i d) (put x i false) || reads (bucket i d) (put x i true)
def collect (i : Nat) (d : DB) : Factor :=
  let s := boundary i d
  ⟨s, (keys s).filter (fun r => localTest i d (unpack s r)), true⟩
def step (i : Nat) (d : DB) := collect i d :: rest i d

theorem boundary_mem (i j : Nat) (d : DB) :
    j ∈ boundary i d ↔ j ∈ support (bucket i d) ∧ j ≠ i := by
  simp [boundary, mem_uniq]

theorem local_reads (d : DB) (x y : Word) (h : ∀ j ∈ support d, x j = y j) :
    reads d x = reads d y := by
  apply Bool.eq_iff_iff.mpr
  simp only [reads, List.all_eq_true]
  have e : ∀ c ∈ d, holds c x = holds c y := by
    intro c hc
    have eq : c.scope.map x = c.scope.map y :=
      List.map_congr_left (fun j hj => h j (List.mem_flatMap.mpr ⟨c,hc,hj⟩))
    rw [holds, holds, eq]
  exact ⟨fun a c hc => (e c hc) ▸ a c hc, fun a c hc => (e c hc).symm ▸ a c hc⟩

theorem restore_local (i : Nat) (d : DB) (x : Word) :
    localTest i d (unpack (boundary i d) ((boundary i d).map x)) = localTest i d x := by
  have e (b : Bool) : reads (bucket i d)
      (put (unpack (boundary i d) ((boundary i d).map x)) i b) =
      reads (bucket i d) (put x i b) := by
    apply local_reads
    intro j hj
    by_cases q : j = i
    · simp [put,q]
    · simp [put,q,recover _ _ _ ((boundary_mem i j d).mpr ⟨hj,q⟩)]
  rw [localTest, localTest, e, e]

theorem collect_ok (i : Nat) (d : DB) (x : Word) :
    holds (collect i d) x = localTest i d x := by
  apply Bool.eq_iff_iff.mpr
  simp only [holds, collect, beq_iff_eq, List.contains_iff_mem, List.mem_filter,
    keys_complete, true_and, restore_local]

end Exist418

#print axioms Exist418.mismatch
#print axioms Exist418.encode_ok
#print axioms Exist418.keys_count
#print axioms Exist418.keys_complete
#print axioms Exist418.recover
#print axioms Exist418.mem_uniq
#print axioms Exist418.boundary_mem
#print axioms Exist418.local_reads
#print axioms Exist418.restore_local
#print axioms Exist418.collect_ok

import TGLExt.Fatoracao418.PairProjection
import Mathlib.Data.Fintype.Powerset

/-!
# Exact parity projections and elimination of one shared bit

The support is any finite set of variables. A formula may use signed
literals. Equivalence here is pointwise on every assignment, with no
existentially hidden inputs. The bound does not concern SAT decision time.
-/

set_option autoImplicit false
namespace TGLExt.ParityProjection418
open TGLExt.PairProjection418

variable {A : Type} [DecidableEq A]

def bit (n : ℕ) : Bool := decide (n % 2 = 1)

def parity (s : Finset A) (x : A → Bool) : Bool :=
  bit (∑ i ∈ s, (x i).toNat)

theorem bit_add (m n : ℕ) : bit (m+n) = (bit m ^^ bit n) := by
  have hm : m % 2 = 0 ∨ m % 2 = 1 := by omega
  have hn : n % 2 = 0 ∨ n % 2 = 1 := by omega
  unfold bit
  rw [Nat.add_mod]
  rcases hm with hm | hm <;> rcases hn with hn | hn <;> rw [hm, hn] <;> decide

theorem bit_bool (b : Bool) : bit b.toNat = b := by cases b <;> rfl

theorem split_at {s : Finset A} {i : A} (hi : i ∈ s) (x : A → Bool) :
    parity s x = (x i ^^ parity (s.erase i) x) := by
  unfold parity
  rw [← Finset.add_sum_erase s (fun j => (x j).toNat) hi, bit_add, bit_bool]

theorem update_at {s : Finset A} {i : A} (hi : i ∈ s) (x : A → Bool) (v : Bool) :
    parity s (Function.update x i v) = (v ^^ parity (s.erase i) x) := by
  rw [split_at hi, Function.update_self]
  have e : parity (s.erase i) (Function.update x i v) = parity (s.erase i) x := by
    unfold parity
    apply congrArg bit
    refine Finset.sum_congr rfl ?_
    intro j hj
    rw [Function.update_of_ne (Finset.mem_erase.mp hj).1]
  rw [e]

theorem change_bit {s : Finset A} {i : A} (hi : i ∈ s) (x : A → Bool) (v : Bool)
    (ne : x i ≠ v) : parity s (Function.update x i v) = !(parity s x) := by
  rw [update_at hi, split_at hi x]
  have h : v = !(x i) := by
    cases e : x i <;> cases v <;> simp [e] at ne ⊢
  rw [h, Bool.not_xor]

/-- Mixing one coordinate cannot make a signed clause true if both endpoints fail it. -/
theorem mix_hit (x y : A → Bool) (C : Clause A) (i : A)
    (h : hit (Function.update x i (y i)) C) : hit x C ∨ hit y C := by
  obtain ⟨p,hp,e⟩ := h
  by_cases he : p.1 = i
  · right
    refine ⟨p,hp,?_⟩
    rw [he, Function.update_self] at e
    rw [he, e]
  · left
    rw [Function.update_of_ne he] at e
    exact ⟨p,hp,e⟩

/-- A clause which is valid at the requested parity can miss at most one
assignment on the active support. -/
theorem one_rejection {s : Finset A} {r : Bool} {C : Clause A}
    (valid : ∀ x, parity s x = r → hit x C)
    (x y : A → Bool) (hx : parity s x = !r) (mx : ¬ hit x C) (my : ¬ hit y C) :
    ∀ i ∈ s, x i = y i := by
  intro i hi
  by_contra ne
  have ok := change_bit hi x (y i) ne
  rw [hx, Bool.not_not] at ok
  exact my ((mix_hit x y C i (valid _ ok)).resolve_left mx)

def fill (s : Finset A) (u : (↑s : Type) → Bool) : A → Bool :=
  fun j => if h : j ∈ s then u ⟨j,h⟩ else false

/-- An arbitrary assignment on all but the pivot bit has a unique parity completion.
This definition chooses the rejecting completion. -/
def rejected (s : Finset A) (pivot : A) (r : Bool)
    (u : (↑(s.erase pivot) : Type) → Bool) : A → Bool :=
  let x := fill (s.erase pivot) u
  Function.update x pivot ((!r) ^^ parity (s.erase pivot) x)

theorem rejected_parity (s : Finset A) (pivot : A) (hp : pivot ∈ s) (r : Bool)
    (u : (↑(s.erase pivot) : Type) → Bool) : parity s (rejected s pivot r u) = !r := by
  unfold rejected
  rw [update_at hp, Bool.xor_assoc, Bool.xor_self, Bool.xor_false]

theorem rejected_reads (s : Finset A) (pivot : A) (r : Bool)
    (u : (↑(s.erase pivot) : Type) → Bool) (i : (↑(s.erase pivot) : Type)) :
    rejected s pivot r u i.val = u i := by
  have h := (Finset.mem_erase.mp i.property).1
  simp [rejected, Function.update_of_ne h, fill, i.property]

/-- Every auxiliary-free CNF for either parity on h+1 active bits has ≥ 2^h clauses. -/
theorem parity_lower (s : Finset A) (r : Bool) (f : CNF A) (h : ℕ)
    (card : s.card = h + 1) (spec : ∀ x, sat x f ↔ parity s x = r) :
    2^h ≤ f.length := by
  classical
  obtain ⟨p,hp⟩ := Finset.card_pos.mp (show 0 < s.card by omega)
  let U := (↑(s.erase p) : Type) → Bool
  have reject (u : U) : ∃ j : Fin f.length, ¬ hit (rejected s p r u) (f.get j) := by
    by_contra! all
    have pass : sat (rejected s p r u) f := by
      intro C hc
      obtain ⟨j,rfl⟩ := List.mem_iff_get.mp hc
      exact all j
    have impossible := (spec _).mp pass
    rw [rejected_parity s p hp r u] at impossible
    cases r <;> contradiction
  let key := fun u : U => Classical.choose (reject u)
  have miss (u : U) : ¬ hit (rejected s p r u) (f.get (key u)) :=
    Classical.choose_spec (reject u)
  have inj : Function.Injective key := by
    intro u v eq
    have mv : ¬ hit (rejected s p r v) (f.get (key u)) := by rw [eq]; exact miss v
    have agree := one_rejection (s := s) (r := r) (C := f.get (key u))
      (fun x hx => (spec x).mpr hx _ (List.get_mem _ _))
      _ _ (rejected_parity s p hp r u) (miss u) mv
    funext i
    have same := agree i.val (Finset.mem_erase.mp i.property).2
    rwa [rejected_reads, rejected_reads] at same
  have size : (s.erase p).card = h := by rw [Finset.card_erase_of_mem hp, card]; omega
  simpa [U, Fintype.card_fun, Fintype.card_bool, size] using Fintype.card_le_of_injective key inj

theorem full_parity_lower (h : ℕ) (r : Bool) (f : CNF (Fin (h+1)))
    (spec : ∀ x, sat x f ↔ parity Finset.univ x = r) : 2^h ≤ f.length :=
  parity_lower Finset.univ r f h (by simp) spec

/-! Shared-bit fusion. Other common variables cancel as well. -/

def survivors (s t : Finset A) : Finset A := (s ∪ t) \ (s ∩ t)

theorem survivors_parity (s t : Finset A) (x : A → Bool) :
    parity (survivors s t) x = (parity s x ^^ parity t x) := by
  have hi : s ∩ t ⊆ s ∪ t := fun _ h => Finset.mem_union.mpr (Or.inl (Finset.mem_inter.mp h).1)
  have hs : (∑ i ∈ survivors s t, (x i).toNat) + (∑ i ∈ s ∩ t, (x i).toNat) =
      ∑ i ∈ s ∪ t, (x i).toNat := Finset.sum_sdiff hi
  unfold parity
  rw [← bit_add, ← Finset.sum_union_inter, ← hs, Nat.add_assoc, bit_add, bit_add,
    Bool.xor_self, Bool.xor_false]

theorem erase_shared {s t : Finset A} {i : A} (hs : i ∈ s) (ht : i ∈ t) :
    survivors (s.erase i) (t.erase i) = survivors s t := by
  ext j
  by_cases e : j = i
  · simp [e, survivors, hs, ht]
  · simp [survivors, e]

theorem fuse_bits (a b r q : Bool) :
    (∃ z : Bool, (z ^^ a) = r ∧ (z ^^ b) = q) ↔ (a ^^ b) = (r ^^ q) := by
  cases a <;> cases b <;> cases r <;> cases q <;> decide

/-- Eliminate the shared variable by existential projection. -/
theorem fuse_shared {s t : Finset A} {i : A} (hs : i ∈ s) (ht : i ∈ t)
    (x : A → Bool) (r q : Bool) :
    (∃ z : Bool, parity s (Function.update x i z) = r ∧
      parity t (Function.update x i z) = q) ↔ parity (survivors s t) x = (r ^^ q) := by
  simp only [update_at hs, update_at ht]
  rw [fuse_bits, ← survivors_parity, erase_shared hs ht]

/-- The projection cannot be replaced pointwise by a shorter signed CNF. -/
theorem fused_lower {s t : Finset A} {i : A} (hs : i ∈ s) (ht : i ∈ t)
    (r q : Bool) (f : CNF A) (h : ℕ) (card : (survivors s t).card = h+1)
    (spec : ∀ x, sat x f ↔ ∃ z : Bool, parity s (Function.update x i z) = r ∧
       parity t (Function.update x i z) = q) :
    2^h ≤ f.length :=
  parity_lower _ (r ^^ q) f h card (fun x => (spec x).trans (fuse_shared hs ht x r q))

end TGLExt.ParityProjection418

#print axioms TGLExt.ParityProjection418.bit_add
#print axioms TGLExt.ParityProjection418.bit_bool
#print axioms TGLExt.ParityProjection418.split_at
#print axioms TGLExt.ParityProjection418.update_at
#print axioms TGLExt.ParityProjection418.change_bit
#print axioms TGLExt.ParityProjection418.mix_hit
#print axioms TGLExt.ParityProjection418.one_rejection
#print axioms TGLExt.ParityProjection418.rejected_parity
#print axioms TGLExt.ParityProjection418.rejected_reads
#print axioms TGLExt.ParityProjection418.parity_lower
#print axioms TGLExt.ParityProjection418.full_parity_lower
#print axioms TGLExt.ParityProjection418.survivors_parity
#print axioms TGLExt.ParityProjection418.erase_shared
#print axioms TGLExt.ParityProjection418.fuse_bits
#print axioms TGLExt.ParityProjection418.fuse_shared
#print axioms TGLExt.ParityProjection418.fused_lower


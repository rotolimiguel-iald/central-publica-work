import TGLExt.Fecho418.NoCut
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.List.FinRange
set_option autoImplicit false
namespace NoCut418
open TGLExt.OFechoTruncado
variable {k : ℕ}

/-- Omitted indices are padded with the seed 0, so all words are realized
    in the same round and have distinct sets of positive literals. -/
def choices {m : ℕ} (x : Fin m → Bool) : List ℕ :=
  (List.finRange m).map fun i => if x i then i.val+1 else 0

theorem choices_mem {m : ℕ} (x : Fin m → Bool) (i : Fin m) :
    i.val+1 ∈ choices x ↔ x i = true := by
  constructor
  · intro h
    obtain ⟨j,_,hj⟩ := List.mem_map.mp h
    split at hj
    · have eq : j = i := Fin.ext (Nat.succ.inj hj)
      subst j
      assumption
    · omega
  · intro h
    exact List.mem_map.mpr ⟨i,by simp,by simp [h]⟩

theorem many_supports (m : ℕ) (h : NoCut k (m+1) (units (m+1))) :
    2^m ≤ (sucK k (m+1) (m+1) (units (m+1))).toFinset.card := by
  classical
  let pool := (sucK k (m+1) (m+1) (units (m+1))).toFinset
  have ex : ∀ x : Fin m → Bool, ∃ c : ↥pool, ∀ i : Fin m,
      (i.val+1,true) ∈ c.val ↔ x i = true := by
    intro x
    have hs : ∀ i ∈ choices x, i < m+1 := by
      intro i hi
      obtain ⟨j,_,rfl⟩ := List.mem_map.mp hi
      split <;> omega
    obtain ⟨c,hc,_,eq⟩ := realize (unit_at (m+1)) h 0 (Nat.zero_lt_succ _) (choices x) hs
    have len : (choices x).length = m := by simp [choices]
    rw [len] at hc
    refine ⟨⟨c,List.mem_toFinset.mpr hc⟩,?_⟩
    intro i
    change (i.val+1,true) ∈ c ↔ _
    rw [eq,choices_mem]
    simp
  let key : (Fin m → Bool) → ↥pool := fun x => Classical.choose (ex x)
  have hk (x : Fin m → Bool) (i : Fin m) : (i.val+1,true) ∈ (key x).val ↔ x i = true :=
    Classical.choose_spec (ex x) i
  have inj : Function.Injective key := by
    intro x y e
    funext i
    apply Bool.eq_iff_iff.mpr
    rw [← hk x i,← hk y i,e]
  have hh := Fintype.card_le_of_injective key inj
  rw [Fintype.card_coe pool,Fintype.card_fun,Fintype.card_bool,Fintype.card_fin] at hh
  exact hh

end NoCut418

#print axioms NoCut418.choices_mem
#print axioms NoCut418.many_supports

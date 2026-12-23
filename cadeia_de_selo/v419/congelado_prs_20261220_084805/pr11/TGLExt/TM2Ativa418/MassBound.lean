import TGLExt.ODecisorExaustivo

/- Each index that occurs in both polarities pays for two distinct
   sign markers and two unary strings on the formula input tape. -/
set_option autoImplicit false

namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

def signedIndices (b : Bool) : List (ℕ × Bool) → Finset ℕ
  | [] => ∅
  | (i,c)::xs => if c = b then insert i (signedIndices b xs) else signedIndices b xs

theorem mem_signedIndices (b : Bool) (xs : List (ℕ × Bool)) (i : ℕ) :
    i ∈ signedIndices b xs ↔ (i,b) ∈ xs := by
  induction xs with
  | nil => simp [signedIndices]
  | cons p xs ih =>
    rcases p with ⟨j,c⟩
    cases b <;> cases c <;> simp [signedIndices, ih]

def mixedSet (F : List (List (ℕ × Bool))) : Finset ℕ :=
  signedIndices true F.flatten ∩ signedIndices false F.flatten

theorem mem_mixed (F : List (List (ℕ × Bool))) (i : ℕ) :
    i ∈ mixedSet F ↔ (i,true) ∈ F.flatten ∧ (i,false) ∈ F.flatten := by
  rw [mixedSet, Finset.mem_inter, mem_signedIndices, mem_signedIndices]

def indexMass (s : Finset ℕ) : ℕ := ∑ i ∈ s, (i+1)

theorem indexMass_mono {s t : Finset ℕ} (h : s ⊆ t) : indexMass s ≤ indexMass t :=
  Finset.sum_le_sum_of_subset_of_nonneg h (fun _ _ _ => Nat.zero_le _)

theorem indexMass_insert (i : ℕ) (s : Finset ℕ) :
    indexMass (insert i s) ≤ i + 1 + indexMass s := by
  by_cases hi : i ∈ s
  · rw [Finset.insert_eq_of_mem hi]
    omega
  · unfold indexMass
    rw [Finset.sum_insert hi]

theorem signed_mass (xs : List (ℕ × Bool)) :
    indexMass (signedIndices true xs) + indexMass (signedIndices false xs) ≤
      (xs.map Prod.fst).sum + xs.length := by
  induction xs with
  | nil => simp [signedIndices, indexMass]
  | cons p xs ih =>
    rcases p with ⟨i,b⟩
    have t := indexMass_insert i (signedIndices true xs)
    have f := indexMass_insert i (signedIndices false xs)
    cases b <;> simp [signedIndices] <;> omega

theorem triangular_mass (s : Finset ℕ) :
    s.card * (s.card + 1) ≤ 2 * indexMass s := by
  induction s using Finset.induction_on_max with
  | empty => simp
  | insert i s hi ih =>
    have ne : i ∉ s := fun h => (Nat.lt_irrefl i) (hi i h)
    have sub : s ⊆ Finset.range i := fun j h => Finset.mem_range.mpr (hi j h)
    have small : s.card ≤ i := by simpa using Finset.card_le_card sub
    have add : indexMass (insert i s) = i + 1 + indexMass s := by
      unfold indexMass
      rw [Finset.sum_insert ne]
    rw [Finset.card_insert_of_notMem ne, add]
    nlinarith

theorem mixed_weight (F : List (List (ℕ × Bool))) :
    (mixedSet F).card * ((mixedSet F).card + 1) ≤ (codificaSoFormula F).length := by
  have t : mixedSet F ⊆ signedIndices true F.flatten :=
    fun _ h => (Finset.mem_inter.mp h).1
  have f : mixedSet F ⊆ signedIndices false F.flatten :=
    fun _ h => (Finset.mem_inter.mp h).2
  have paid := Nat.add_le_add (indexMass_mono t) (indexMass_mono f)
  have raw := signed_mass F.flatten
  have bound := triangular_mass (mixedSet F)
  rw [codificaSoFormula, comprimento_exato]
  omega

end Active418

#print axioms Active418.mem_signedIndices
#print axioms Active418.mem_mixed
#print axioms Active418.indexMass_mono
#print axioms Active418.indexMass_insert
#print axioms Active418.signed_mass
#print axioms Active418.triangular_mass
#print axioms Active418.mixed_weight

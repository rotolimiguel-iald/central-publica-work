import TGLExt.Espelho418.Espelhamento
set_option autoImplicit false
namespace Exclusion418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open Finset

section Sets
variable {X : Type} [DecidableEq X]
abbrev Family (X : Type) := List (Finset X)

def cover : Family X → Finset X
  | [] => ∅
  | B :: T => B ∪ cover T

def weight : Family X → ℕ
  | [] => 0
  | B :: T => B.card + weight T

theorem cover_mem (T : Family X) (x : X) :
    x ∈ cover T ↔ ∃ B ∈ T, x ∈ B := by
  induction T with
  | nil => simp [cover]
  | cons B T ih => simp [cover, ih]

theorem weight_bound (T : Family X) : (cover T).card ≤ weight T := by
  induction T with
  | nil => simp [cover, weight]
  | cons B T ih => exact (card_union_le B (cover T)).trans (Nat.add_le_add_left ih B.card)

theorem exact_iff_disjoint (T : Family X) :
    (cover T).card = weight T ↔ T.Pairwise Disjoint := by
  induction T with
  | nil => simp [cover, weight]
  | cons B T ih =>
    have hd : Disjoint B (cover T) ↔ ∀ C ∈ T, Disjoint B C := by
      simp only [Finset.disjoint_left, cover_mem]
      constructor
      · intro h C hc x hx hy
        exact h hx ⟨C,hc,hy⟩
      · rintro h x hx ⟨C,hC,hxC⟩
        exact h C hC hx hxC
    rw [cover,weight,List.pairwise_cons,← hd,← ih,← card_union_eq_card_add_card]
    have := card_union_le B (cover T)
    have := weight_bound T
    omega

/-- A child can discard a block already accounted for by any later parent.
    Order makes cycles impossible. These are occurrences, not distinct clauses. -/
inductive Forest : Family X → Family X → Prop where
  | nil : Forest [] []
  | root {T U : Family X} (B : Finset X) (rest : Forest T U) :
      Forest (B :: T) (B :: U)
  | child {T U : Family X} (B P : Finset X) (parent : P ∈ T) (rest : Forest T U) :
      Forest (B :: T) ((B \ P) :: U)

theorem unchanged (T : Family X) : Forest T T := by
  induction T with
  | nil => exact .nil
  | cons B _ ih => exact .root B ih

theorem forest_cover {T U : Family X} (plan : Forest T U) :
    cover U = cover T := by
  induction plan with
  | nil => rfl
  | root B rest ih => rw [cover,cover,ih]
  | @child T U B P hp rest ih =>
    rw [cover,cover,ih]
    ext x
    have h : x ∈ P → x ∈ cover T := fun hx => (cover_mem T x).mpr ⟨P,hp,hx⟩
    simp only [mem_union, mem_sdiff]
    tauto

theorem forest_discount {T U : Family X} (plan : Forest T U) :
    weight U ≤ weight T := by
  induction plan with
  | nil => exact le_rfl
  | root B rest ih => exact Nat.add_le_add_left ih B.card
  | child B P hp rest ih =>
    rw [weight,weight,card_sdiff]
    omega

theorem overlap_credit (B P : Finset X) :
    (B \ P).card + (B ∩ P).card = B.card := card_sdiff_add_card_inter B P

theorem double_debit (T : Family X) (h : ¬ T.Pairwise Disjoint) :
    ∃ U, Forest T U ∧ weight U < weight T := by
  induction T with
  | nil => simp at h
  | cons B T ih =>
    by_cases ht : T.Pairwise Disjoint
    · rw [List.pairwise_cons] at h
      have hbad : ¬ ∀ C ∈ T, Disjoint B C := fun hp => h ⟨hp,ht⟩
      push Not at hbad
      obtain ⟨C,hc,hbc⟩ := hbad
      refine ⟨(B \ C) :: T, .child B C hc (unchanged T), ?_⟩
      have hs := overlap_credit B C
      have hpos : 0 < (B ∩ C).card := by
        rw [Finset.disjoint_iff_inter_eq_empty] at hbc
        exact Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr hbc)
      rw [weight,weight]
      omega
    · obtain ⟨U,hu,hw⟩ := ih ht
      exact ⟨B :: U, .root B hu, Nat.add_lt_add_left hw B.card⟩

def charge (T : Family X) (D : Finset X) : ℕ := weight (T.map fun B => B ∩ D)

theorem charge_split (T : Family X) (D : Finset X) (f : X → Bool) :
    charge T (D.filter fun x => f x = false) + charge T (D.filter fun x => f x = true)
      = charge T D := by
  induction T with
  | nil => simp [charge,weight]
  | cons B T ih =>
    have hb : (B ∩ (D.filter fun x => f x = false)).card +
        (B ∩ (D.filter fun x => f x = true)).card = (B ∩ D).card := by
      rw [← card_union_of_disjoint (by simp only [Finset.disjoint_left,mem_inter,mem_filter]; grind)]
      congr 1
      ext x
      simp only [mem_union,mem_inter,mem_filter]
      cases f x <;> simp
    unfold charge at *
    simp only [List.map_cons,weight]
    omega

def descend (T : Family X) (f : X → Bool) (D : Finset X) : Finset X :=
  let L := D.filter fun x => f x = false
  let R := D.filter fun x => f x = true
  if charge T L + R.card ≤ charge T R + L.card then L else R

theorem step (T : Family X) (f : X → Bool) (D : Finset X) (h : charge T D < D.card) :
    charge T (descend T f D) < (descend T f D).card := by
  have hs := charge_split T D f
  have hd : (D.filter fun x => f x = false).card + (D.filter fun x => f x = true).card =
      D.card := by
    rw [← card_union_of_disjoint (by simp only [Finset.disjoint_left, mem_filter]; grind)]
    congr 1
    ext x
    simp only [mem_union,mem_filter]
    cases f x <;> simp
  unfold descend
  dsimp only
  split <;> omega

def walk (T : Family X) (fs : List (X → Bool)) (D : Finset X) : Finset X :=
  fs.foldl (fun A f => descend T f A) D

theorem walk_margin (T : Family X) (fs : List (X → Bool)) (D : Finset X)
    (h : charge T D < D.card) : charge T (walk T fs D) < (walk T fs D).card := by
  induction fs generalizing D with
  | nil => exact h
  | cons f fs ih => exact ih _ (step T f D h)

theorem walk_fiber (T : Family X) (fs : List (X → Bool)) (D : Finset X)
    (x y : X) (hx : x ∈ walk T fs D) (hy : y ∈ walk T fs D) :
    x ∈ D ∧ y ∈ D ∧ ∀ f ∈ fs, f x = f y := by
  induction fs generalizing D with
  | nil => exact ⟨hx,hy, by simp⟩
  | cons f fs ih =>
    obtain ⟨h1,h2,h3⟩ := ih (descend T f D) hx hy
    simp only [List.forall_mem_cons]
    unfold descend at h1 h2
    dsimp only at h1 h2
    split at h1 <;> simp_all only [if_pos, mem_filter] <;> grind

theorem escape (T : Family X) (D : Finset X) (hm : charge T D < D.card) :
    ∃ x ∈ D, x ∉ cover T := by
  by_contra! h
  have hsub : D ⊆ cover (T.map fun B => B ∩ D) := by
    intro x hx
    obtain ⟨B,hB,hxB⟩ := (cover_mem _ _).mp (h x hx)
    exact (cover_mem _ _).mpr ⟨B ∩ D,List.mem_map.mpr ⟨B,hB,rfl⟩,mem_inter.mpr ⟨hxB,hx⟩⟩
  exact (not_le.mpr hm) ((card_le_card hsub).trans (weight_bound _))
end Sets

variable {n : ℕ}
abbrev Word (n : ℕ) := Fin n → Bool

def bad (C : Clausula n) : Finset (Word n) := univ.filter fun x => satisfeita C x = false
def blocks (φ : CNF n) : Family (Word n) := φ.map bad

theorem name (φ : CNF n) (x : Word n) :
    x ∉ cover (blocks φ) ↔ ∀ C ∈ φ, satisfeita C x = true := by
  simp [cover_mem,blocks,bad]

theorem sat_iff_gap (φ : CNF n) :
    SAT φ ↔ (cover (blocks φ)).card < 2^n := by
  have size : (univ : Finset (Word n)).card = 2^n := by simp [Word]
  rw [← size]
  constructor
  · rintro ⟨x,hx⟩
    exact card_lt_card ⟨subset_univ _, fun h => (name φ x).mpr hx (h (mem_univ x))⟩
  · intro h
    by_contra hno
    have ht : (univ : Finset (Word n)) ⊆ cover (blocks φ) := by
      intro x _
      by_contra hx
      exact hno ⟨x,(name φ x).mp hx⟩
    exact (not_le.mpr h) (card_le_card ht)

theorem at_one (φ : CNF n) (T : Family (Word n)) (same : cover T = cover (blocks φ))
    (h : weight T = 2^n) : SAT φ ↔ ¬ T.Pairwise Disjoint := by
  rw [sat_iff_gap,← same,← h,← exact_iff_disjoint]
  have := weight_bound T
  omega

theorem exact_forest (φ : CNF n) {T : Family (Word n)} (plan : Forest (blocks φ) T)
    (hd : T.Pairwise Disjoint) : SAT φ ↔ weight T < 2^n := by
  rw [sat_iff_gap,← forest_cover plan,exact_iff_disjoint T |>.mpr hd]

def coordinates (n : ℕ) : List (Word n → Bool) := (List.finRange n).map fun i x => x i

theorem constructive (φ : CNF n) (T : Family (Word n)) (same : cover T = cover (blocks φ))
    (h : weight T < 2^n) :
    ∃ x, walk T (coordinates n) univ = {x} ∧ ∀ C ∈ φ, satisfeita C x = true := by
  have init : charge T univ < (univ : Finset (Word n)).card := by
    simpa [charge,Word,Function.id_def] using h
  obtain ⟨x,hx,he⟩ := escape T _ (walk_margin T (coordinates n) _ init)
  refine ⟨x,?_,(name φ x).mp (by rw [← same];exact he)⟩
  ext y
  rw [mem_singleton]
  constructor
  · intro hy
    funext i
    exact (walk_fiber _ _ _ _ _ hy hx).2.2 (fun z => z i)
      (List.mem_map.mpr ⟨i,List.mem_finRange i,rfl⟩)
  · rintro rfl
    exact hx

theorem construct_at_one (φ : CNF n) (T : Family (Word n))
    (same : cover T = cover (blocks φ)) (h : weight T = 2^n) (hd : ¬ T.Pairwise Disjoint) :
    ∃ U x, Forest T U ∧ weight U < 2^n ∧ walk U (coordinates n) univ = {x} ∧
      ∀ C ∈ φ, satisfeita C x = true := by
  obtain ⟨U,plan,hu⟩ := double_debit T hd
  have ht := hu.trans_eq h
  obtain ⟨x,hx,hv⟩ := constructive φ U ((forest_cover plan).trans same) ht
  exact ⟨U,x,plan,ht,hx,hv⟩
end Exclusion418

set_option autoImplicit false
namespace Cube418
open TGLExt TGLExt.TraducaoTuring TGLExt.OLindbladDaFronteiraEmH4 TGLExt.OPassoEOLindblad
open Finset

variable {n : ℕ}
abbrev Assignment (n : ℕ) := Fin n → Bool

def violation (C : Clausula n) : Finset (Assignment n) :=
  univ.filter fun x => satisfeita C x = false

def options (C : Clausula n) (i : Fin n) : Finset Bool :=
  univ.filter fun b => C.all fun l => if l.var = i then b != l.pos else true

/-- Only two local bit values per variable are tested. -/
def volume (C : Clausula n) : ℕ := ∏ i : Fin n, (options C i).card

theorem product_form (C : Clausula n) :
    violation C = Fintype.piFinset (options C) := by
  ext x
  simp only [violation,mem_filter,mem_univ,true_and,Fintype.mem_piFinset,options,
    List.all_eq_true]
  change (C.any (fun l => x l.var == l.pos) = false) ↔ _
  rw [List.any_eq_false]
  constructor
  · intro h i l hl
    by_cases hi : l.var = i
    · subst i
      simpa using h l hl
    · simp [hi]
  · intro h l hl
    simpa using h l.var l hl

theorem volume_correct (C : Clausula n) : (violation C).card = volume C := by
  rw [product_form,Fintype.card_piFinset]
  rfl

theorem joint (C D : Clausula n) : violation (C ++ D) = violation C ∩ violation D := by
  ext x
  simp [violation,satisfeita,List.any_append]

theorem volume_joint (C D : Clausula n) :
    (violation C ∩ violation D).card = volume (C ++ D) := by
  rw [← joint, volume_correct]

theorem residual_volume (C P : Clausula n) :
    (violation C \ violation P).card = volume C - volume (C ++ P) := by
  rw [card_sdiff,inter_comm,volume_correct,volume_joint]

/-- Intersect two residual events using four ordinary volumes. -/
theorem residual_joint (C D P R : Clausula n) :
    ((violation C \ violation P) ∩ (violation D \ violation R)).card =
      (volume (C ++ D) - volume ((C ++ D) ++ P)) -
        (volume ((C ++ D) ++ R) - volume (((C ++ D) ++ R) ++ P)) := by
  have h : (violation C \ violation P) ∩ (violation D \ violation R) =
      (violation (C ++ D) \ violation P) \ violation R := by
    rw [joint]
    ext x
    simp only [mem_inter,mem_sdiff]
    tauto
  have g : (violation (C ++ D) \ violation P) ∩ violation R =
      violation ((C ++ D) ++ R) \ violation P := by
    rw [joint (C ++ D) R]
    ext x
    simp only [mem_inter,mem_sdiff]
    tauto
  rw [h,card_sdiff,inter_comm,g,residual_volume,residual_volume]

theorem projection_trace (C : Clausula n) :
    (Q (viola C)).trace = (volume C : ℂ) := by
  rw [← volume_correct]
  unfold Matrix.trace
  simp [Q,viola,violation,Matrix.diag_apply,Finset.sum_boole]

theorem joint_trace (C D : Clausula n) :
    (Q (viola C) * Q (viola D)).trace = (volume (C ++ D) : ℂ) := by
  rw [← projection_trace]
  congr 1
  unfold Q
  rw [Matrix.diagonal_mul_diagonal]
  congr 1
  funext x
  unfold viola satisfeita
  rw [List.any_append]
  cases C.any (fun l => l.vale x) <;> cases D.any (fun l => l.vale x) <;> simp

def total (φ : CNF n) : ℕ := (φ.map volume).sum

theorem trace_weight (φ : CNF n) :
    (φ.map fun C => (Q (viola C)).trace).sum = (total φ : ℂ) := by
  induction φ with
  | nil => simp [total]
  | cons C φ ih =>
    unfold total at *
    rw [List.map_cons,List.sum_cons,ih,projection_trace,List.map_cons,List.sum_cons,Nat.cast_add]

theorem occupancy (φ : CNF n) :
    (∑ x : Assignment n, custoCNF φ x) = total φ := by
  induction φ with
  | nil => simp [total,custoCNF]
  | cons C φ ih =>
    simp only [custoCNF_cons,Finset.sum_add_distrib,ih]
    have h : (∑ x : Assignment n, if satisfeita C x then (0 : ℕ) else 1) = volume C := by
      rw [← volume_correct]
      calc
        _ = ∑ x : Assignment n, if satisfeita C x = false then (1 : ℕ) else 0 := by
          apply Finset.sum_congr rfl
          intro x _
          cases satisfeita C x <;> rfl
        _ = _ := by simp [violation,Finset.sum_boole]
    rw [h]
    simp [total, Nat.add_comm]

/-- The coefficient of the first loss is the total forbidden volume. -/
theorem negative_gradient (φ : CNF n) :
    HasDerivAt (fun t : ℝ => ∑ x : Assignment n, (1 - t) ^ custoCNF φ x)
      (-(total φ : ℝ)) 0 := by
  have single (x : Assignment n) : HasDerivAt (fun t : ℝ => (1-t) ^ custoCNF φ x)
      (-(custoCNF φ x : ℝ)) 0 := by
    simpa using (((hasDerivAt_id' (0:ℝ)).const_sub 1).fun_pow' (custoCNF φ x))
  have h := HasDerivAt.fun_sum (u := (univ : Finset (Assignment n))) (fun x _ => single x)
  simpa [← occupancy, Finset.sum_neg_distrib] using h

end Cube418

namespace Exclusion418
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.OPassoEOLindblad TGLExt.OLindbladDaFronteiraEmH4
open Finset
variable {n : ℕ}

theorem trace_is_charge (φ : CNF n) : weight (blocks φ) = Cube418.total φ := by
  induction φ with
  | nil => rfl
  | cons C φ ih =>
    unfold blocks Cube418.total at *
    simp only [List.map_cons,weight,List.sum_cons,ih]
    exact congrArg (fun z => z + _) (Cube418.volume_correct C)

theorem blocks_are_a_gradient (φ : CNF n) :
    HasDerivAt (fun t : ℝ => ∑ x : Word n, (1 - t) ^ custoCNF φ x)
      (-(weight (blocks φ) : ℝ)) 0 := by
  rw [trace_is_charge]
  exact Cube418.negative_gradient φ

theorem read_overlap (C D : Clausula n) :
    (Q (viola C) * Q (viola D)).trace = ((bad C ∩ bad D).card : ℂ) := by
  rw [Cube418.joint_trace,← Cube418.volume_joint]
  rfl

theorem complete_at_one (φ : CNF n) (h : Cube418.total φ = 2^n) :
    SAT φ ↔ ¬ (blocks φ).Pairwise Disjoint :=
  at_one φ _ rfl ((trace_is_charge φ).trans h)

theorem less_than_one (φ : CNF n) (h : Cube418.total φ < 2^n) :
    ∃ x, walk (blocks φ) (coordinates n) univ = {x} ∧ ∀ C ∈ φ, satisfeita C x = true :=
  constructive φ _ rfl (by rw [trace_is_charge]; exact h)

theorem forest_at_one (φ : CNF n) {T : Family (Word n)} (hF : Forest (blocks φ) T)
    (h : weight T = 2^n) :
    SAT φ ↔ ¬ T.Pairwise Disjoint := at_one φ T (forest_cover hF) h

theorem no_name_certificate (φ : CNF n) {T : Family (Word n)}
    (same : cover T = cover (blocks φ)) (h : weight T = 2^n)
    (hd : T.Pairwise Disjoint) : ¬ SAT φ := by
  intro hs
  exact (at_one φ T same h).mp hs hd

/-- A strict surplus forces an overlap. Each successful discount removes at least one unit. -/
theorem further_discount (φ : CNF n) {T : Family (Word n)}
    (_same : cover T = cover (blocks φ)) (h : 2^n < weight T) :
    ∃ U, Forest T U ∧ weight U < weight T := by
  apply double_debit
  intro hd
  have he := (exact_iff_disjoint T).mpr hd
  have cap := card_le_univ (cover T)
  simp only [Word, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at cap
  omega

end Exclusion418

#print axioms Exclusion418.cover_mem
#print axioms Exclusion418.weight_bound
#print axioms Exclusion418.exact_iff_disjoint
#print axioms Exclusion418.unchanged
#print axioms Exclusion418.forest_cover
#print axioms Exclusion418.forest_discount
#print axioms Exclusion418.overlap_credit
#print axioms Exclusion418.double_debit
#print axioms Exclusion418.charge_split
#print axioms Exclusion418.step
#print axioms Exclusion418.walk_margin
#print axioms Exclusion418.walk_fiber
#print axioms Exclusion418.escape
#print axioms Exclusion418.name
#print axioms Exclusion418.sat_iff_gap
#print axioms Exclusion418.at_one
#print axioms Exclusion418.exact_forest
#print axioms Exclusion418.constructive
#print axioms Exclusion418.construct_at_one
#print axioms Cube418.product_form
#print axioms Cube418.volume_correct
#print axioms Cube418.joint
#print axioms Cube418.volume_joint
#print axioms Cube418.residual_volume
#print axioms Cube418.residual_joint
#print axioms Cube418.projection_trace
#print axioms Cube418.joint_trace
#print axioms Cube418.trace_weight
#print axioms Cube418.occupancy
#print axioms Cube418.negative_gradient
#print axioms Exclusion418.trace_is_charge
#print axioms Exclusion418.blocks_are_a_gradient
#print axioms Exclusion418.read_overlap
#print axioms Exclusion418.complete_at_one
#print axioms Exclusion418.less_than_one
#print axioms Exclusion418.forest_at_one
#print axioms Exclusion418.no_name_certificate
#print axioms Exclusion418.further_discount

import Std
/-! Pair compression in all finite arities. Empty relations and zero variables
    have separate support via the explicit feasibility bit. -/
namespace Factored418

def majBit (a b c : Bool) := (a && b) || (a && c) || (b && c)

variable {I : Type}
abbrev Word (I : Type) := I → Bool

def vote (a b c : Word I) : Word I := fun i => majBit (a i) (b i) (c i)

def Closed3 (R : Word I → Prop) : Prop :=
  ∀ a b c, R a → R b → R c → R (vote a b c)

def shadow (R : Word I → Prop) (x : Word I) : Prop :=
  (∃ w, R w) ∧ ∀ i j, ∃ w, R w ∧ w i = x i ∧ w j = x j

theorem vote_rules : ∀ a b : Bool,
    majBit a a b = a ∧ majBit a b a = a ∧ majBit b a a = a := by decide

theorem shared_voter : ∀ a b c d e f : Bool,
    (a = majBit a b c ∧ d = majBit d e f) ∨
    (b = majBit a b c ∧ e = majBit d e f) ∨
    (c = majBit a b c ∧ f = majBit d e f) := by decide

theorem fits_pairs {R : Word I → Prop} {x : Word I} (h : R x) : shadow R x :=
  ⟨⟨x,h⟩,fun _ _ => ⟨x,h,rfl,rfl⟩⟩

theorem majority_fits {R : Word I → Prop} {a b c : Word I}
    (ha : R a) (hb : R b) (hc : R c) : shadow R (vote a b c) := by
  refine ⟨⟨_,ha⟩,?_⟩
  intro i j
  rcases shared_voter (a i) (b i) (c i) (a j) (b j) (c j) with h|h|h
  · exact ⟨_,ha,h⟩
  · exact ⟨_,hb,h⟩
  · exact ⟨_,hc,h⟩

theorem lift_agreement {R : Word I → Prop} {x : Word I} (h : Closed3 R)
    (hx : shadow R x) (n : Nat) (is : List I) (hn : is.length ≤ n) :
    ∃ w, R w ∧ ∀ i ∈ is, w i = x i := by
  induction n generalizing is with
  | zero =>
    have he : is = [] := List.length_eq_zero_iff.mp (by omega)
    obtain ⟨w,hw⟩ := hx.1
    exact ⟨w,hw,by simp [he]⟩
  | succ n ih =>
    cases is with
    | nil =>
      obtain ⟨w,hw⟩ := hx.1
      exact ⟨w,hw,by simp⟩
    | cons i tail =>
      cases tail with
      | nil =>
        obtain ⟨w,hw,hi,_⟩ := hx.2 i i
        exact ⟨w,hw,by simpa using hi⟩
      | cons j rest =>
        simp only [List.length_cons] at hn
        obtain ⟨a,ha,ea⟩ := ih (i::rest) (by simp; omega)
        obtain ⟨b,hb,eb⟩ := ih (j::rest) (by simp; omega)
        obtain ⟨c,hc,ei,ej⟩ := hx.2 i j
        refine ⟨_,h a b c ha hb hc,?_⟩
        intro k hk
        simp only [List.mem_cons] at hk
        unfold vote
        rcases hk with rfl|rfl|hm
        · rw [ea _ List.mem_cons_self,ei]
          exact (vote_rules _ _).2.1
        · rw [eb _ List.mem_cons_self,ej]
          exact (vote_rules _ _).2.2
        · rw [ea _ (List.mem_cons_of_mem _ hm),eb _ (List.mem_cons_of_mem _ hm)]
          exact (vote_rules _ _).1

theorem pair_exact_iff (R : Word I → Prop) (ids : List I) (all : ∀ i, i ∈ ids) :
    (∀ x, R x ↔ shadow R x) ↔ Closed3 R := by
  constructor
  · intro exactR a b c ha hb hc
    exact (exactR _).mpr (majority_fits ha hb hc)
  · intro h x
    refine ⟨fits_pairs,?_⟩
    intro hx
    obtain ⟨w,hw,eq⟩ := lift_agreement h hx ids.length ids (Nat.le_refl _)
    have he : w = x := funext fun i => eq i (all i)
    exact he ▸ hw

theorem positive_or_not_closed :
    ¬Closed3 (fun w : Word (Fin 3) => w 0 || w 1 || w 2) := by
  intro h
  have hf := h (fun i => i == 0) (fun i => i == 1) (fun i => i == 2) rfl rfl rfl
  exact Bool.false_ne_true hf

end Factored418

#print axioms Factored418.vote_rules
#print axioms Factored418.shared_voter
#print axioms Factored418.fits_pairs
#print axioms Factored418.majority_fits
#print axioms Factored418.lift_agreement
#print axioms Factored418.pair_exact_iff
#print axioms Factored418.positive_or_not_closed

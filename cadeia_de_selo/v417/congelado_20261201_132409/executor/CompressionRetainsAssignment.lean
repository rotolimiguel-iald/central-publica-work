import TGLExt.TraducaoTuring

set_option autoImplicit false

namespace GoalPNP.CompressionRetainsAssignment

open TGLExt.TraducaoTuring

variable {n : ℕ}

def unitClause (i : Fin n) (b : Bool) : Clausula n := [⟨i,b⟩]

def cube (a : Fin n → Bool) : CNF n := List.ofFn (fun i => unitClause i (a i))

private theorem reads (a : Fin n → Bool) (i : Fin n) (b : Bool) :
    satisfeita (unitClause i b) a = true ↔ a i = b := by
  simp [satisfeita,unitClause,Literal.vale]

theorem model_cube (a x : Fin n → Bool) :
    (∀ C ∈ cube a, satisfeita C x = true) ↔ x = a := by
  constructor
  · intro h
    funext i
    apply (reads x i (a i)).mp
    apply h
    exact List.mem_ofFn.mpr ⟨i,rfl⟩
  · rintro rfl C hc
    obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hc
    exact (reads x i (x i)).mpr rfl

theorem append_unit (a : Fin n → Bool) (i : Fin n) (b : Bool) :
    SAT (cube a ++ [unitClause i b]) ↔ a i = b := by
  constructor
  · rintro ⟨x,h⟩
    have hx := (model_cube a x).mp (fun c hc => h c (List.mem_append_left _ hc))
    subst x
    exact (reads a i b).mp (h _ (List.mem_append_right _ List.mem_cons_self))
  · intro good
    refine ⟨a,?_⟩
    intro c hc
    rcases List.mem_append.mp hc with old | added
    · exact (model_cube a a).mpr rfl c old
    · obtain rfl := List.mem_singleton.mp added
      exact (reads a i b).mpr good

/-- An online summary that can answer just one more unit clause already identifies
every completely specified assignment. The encoding and update rule are arbitrary. -/
theorem distinguishes_posts {S : Type} (save : CNF n → S) (read : S → Fin n → Bool → Bool)
    (correct : ∀ p i b, read (save p) i b = true ↔ SAT (p ++ [unitClause i b])) :
    Function.Injective (fun a => save (cube a)) := by
  intro a a' equal
  funext i
  have h := (correct (cube a) i (a i)).mpr ((append_unit a i (a i)).mpr rfl)
  change save (cube a) = save (cube a') at equal
  rw [equal] at h
  exact ((append_unit a' i (a i)).mp ((correct (cube a') i (a i)).mp h)).symm

theorem number_of_posts {S : Type} [Fintype S] (save : CNF n → S)
    (read : S → Fin n → Bool → Bool)
    (correct : ∀ p i b, read (save p) i b = true ↔ SAT (p ++ [unitClause i b])) :
    2^n ≤ Fintype.card S := by
  simpa using Fintype.card_le_of_injective _ (distinguishes_posts save read correct)

end GoalPNP.CompressionRetainsAssignment

#print axioms GoalPNP.CompressionRetainsAssignment.append_unit
#print axioms GoalPNP.CompressionRetainsAssignment.distinguishes_posts
#print axioms GoalPNP.CompressionRetainsAssignment.number_of_posts

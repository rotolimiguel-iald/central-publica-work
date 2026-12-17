import TGLExt.Existencia418.Local
set_option autoImplicit false
set_option maxHeartbeats 1200000
namespace Exist418

theorem separate (i : Nat) (d : DB) (x : Word) :
    reads d x = true ↔ reads (bucket i d) x = true ∧ reads (rest i d) x = true := by
  simp only [reads, List.all_eq_true, bucket, rest, List.mem_filter]
  constructor
  · intro h
    exact ⟨fun c hc => h c hc.1, fun c hc => h c hc.1⟩
  · rintro ⟨h,g⟩ c hc
    cases e : c.scope.contains i
    · exact g c ⟨hc,by rw [e]; rfl⟩
    · exact h c ⟨hc,e⟩

theorem untouched (i : Nat) (d : DB) (j : Nat) (h : j ∈ support (rest i d)) :
    j ∈ support d ∧ j ≠ i := by
  obtain ⟨c,hc,hj⟩ := List.mem_flatMap.mp h
  obtain ⟨hm,hn⟩ := List.mem_filter.mp hc
  exact ⟨List.mem_flatMap.mpr ⟨c,hm,hj⟩,fun e => by subst j; simp [hj] at hn⟩

theorem project (i : Nat) (d : DB) (x : Word) :
    reads (step i d) x = true ↔ ∃ b, reads d (put x i b) = true := by
  have e (b : Bool) : reads (rest i d) (put x i b) = reads (rest i d) x := by
    apply local_reads
    intro j hj
    simp [put,(untouched i d j hj).2]
  change (holds (collect i d) x && reads (rest i d) x) = true ↔ _
  rw [collect_ok, Bool.and_eq_true, localTest, Bool.or_eq_true]
  constructor
  · rintro ⟨hf|ht,hr⟩
    · exact ⟨false,(separate _ _ _).mpr ⟨hf,by rw [e]; exact hr⟩⟩
    · exact ⟨true,(separate _ _ _).mpr ⟨ht,by rw [e]; exact hr⟩⟩
  · rintro ⟨b,h⟩
    obtain ⟨hb,hr⟩ := (separate i _ _).mp h
    rw [e] at hr
    cases b
    · exact ⟨Or.inl hb,hr⟩
    · exact ⟨Or.inr hb,hr⟩

def hasName (d : DB) := ∃ x, reads d x = true

theorem exists_step (i : Nat) (d : DB) : hasName (step i d) ↔ hasName d := by
  constructor
  · rintro ⟨x,hx⟩
    obtain ⟨b,h⟩ := (project i d x).mp hx
    exact ⟨_,h⟩
  · rintro ⟨x,hx⟩
    have e : put x i (x i) = x := by
      funext j
      by_cases q : j = i <;> simp [put,q]
    exact ⟨x,(project i d x).mpr ⟨x i,by rw [e]; exact hx⟩⟩

theorem removed (i j : Nat) (d : DB) (h : j ∈ support (step i d)) :
    j ∈ support d ∧ j ≠ i := by
  change j ∈ (boundary i d ++ support (rest i d)) at h
  rcases List.mem_append.mp h with a|a
  · obtain ⟨h1,h2⟩ := (boundary_mem i j d).mp a
    obtain ⟨c,hc,hj⟩ := List.mem_flatMap.mp h1
    exact ⟨List.mem_flatMap.mpr ⟨c,(List.mem_filter.mp hc).1,hj⟩,h2⟩
  · exact untouched i d j a

def run : List Nat → DB → DB
  | [], d => d
  | i::s, d => run s (step i d)

theorem exists_run (s : List Nat) (d : DB) : hasName (run s d) ↔ hasName d := by
  induction s generalizing d with
  | nil => rfl
  | cons i s ih => rw [run, ih, exists_step]

theorem survivor (s : List Nat) (d : DB) (j : Nat) (h : j ∈ support (run s d)) :
    j ∈ support d ∧ j ∉ s := by
  induction s generalizing d with
  | nil => exact ⟨h,by simp⟩
  | cons i s ih =>
    obtain ⟨a,b⟩ := ih (step i d) h
    obtain ⟨g,k⟩ := removed i j d a
    exact ⟨g,by simp [k,b]⟩

def check (s : List Nat) (d : DB) := reads (run s d) (fun _ => false)

theorem check_iff (s : List Nat) (d : DB) (covers : ∀ j ∈ support d, j ∈ s) :
    check s d = true ↔ hasName d := by
  rw [← exists_run s d]
  constructor
  · exact fun h => ⟨_,h⟩
  · rintro ⟨x,h⟩
    have e : reads (run s d) x = check s d := by
      apply local_reads
      intro j hj
      obtain ⟨a,b⟩ := survivor s d j hj
      exact False.elim (b (covers j a))
    exact e ▸ h

def schedule (f : Formula) := uniq (support (f.map encode))
def answer (f : Formula) := check (schedule f) (f.map encode)

theorem answer_iff (f : Formula) :
    answer f = true ↔ ∃ x : Word, ∀ c ∈ f, litOK x c = true := by
  unfold answer schedule
  rw [check_iff _ _ (fun j hj => (mem_uniq _ _).mpr hj)]
  simp [hasName,reads,encode_ok]

end Exist418

#print axioms Exist418.separate
#print axioms Exist418.untouched
#print axioms Exist418.project
#print axioms Exist418.exists_step
#print axioms Exist418.removed
#print axioms Exist418.exists_run
#print axioms Exist418.survivor
#print axioms Exist418.check_iff
#print axioms Exist418.answer_iff

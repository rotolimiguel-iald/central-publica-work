import TGLExt.Fecho418.NoCut

/-! A sufficient finite closure test. Implicit upward closure includes all tautologies.
    It is used only in the proof. The concrete test scans the input pairs. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace Covered418
open NoCut418 TGLExt.OFechoCompleto TGLExt.OFechoTruncado TGLExt.OFechoComoProjecao
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

def raised (f : Form) : Set Row :=
  {c | (∃ a ∈ f, a ⊆ c) ∨ (∃ i : ℕ, (i,true) ∈ c ∧ (i,false) ∈ c)}

def covered (n : ℕ) (f : Form) : Prop :=
  ∀ i < n, ∀ a ∈ f, ∀ b ∈ f, (i,true) ∈ a → (i,false) ∈ b →
    resolvente i a b ∈ raised f

def bounded (n : ℕ) (f : Form) : Prop := ∀ a ∈ f, ∀ x ∈ a, x.1 < n

variable {f : Form} {i n : ℕ} {a b c d : Row}

theorem up (hc : c ∈ raised f) (sub : c ⊆ d) : d ∈ raised f := by
  rcases hc with ⟨e,he,s⟩|⟨j,hp,hm⟩
  · exact Or.inl ⟨e,he,fun _ h => sub (s h)⟩
  · exact Or.inr ⟨j,sub hp,sub hm⟩

theorem self (ha : a ∈ f) : a ∈ raised f :=
  Or.inl ⟨_,ha,fun _ h => h⟩

theorem keep_left {x : ℕ × Bool} (hx : x ∈ c) (hn : x ≠ (i,true)) :
    x ∈ resolvente i c d := by
  apply List.mem_dedup.mpr
  apply List.mem_append_left
  refine List.mem_filter.mpr ⟨hx,?_⟩
  rcases x with ⟨j,s⟩
  cases s <;> simp_all

theorem keep_right {x : ℕ × Bool} (hx : x ∈ d) (hn : x ≠ (i,false)) :
    x ∈ resolvente i c d := by
  apply List.mem_dedup.mpr
  apply List.mem_append_right
  refine List.mem_filter.mpr ⟨hx,?_⟩
  rcases x with ⟨j,s⟩
  cases s <;> simp_all

theorem monotone_resolve (i : ℕ) (ac : a ⊆ c) (bd : b ⊆ d) :
    resolvente i a b ⊆ resolvente i c d := by
  intro x hx
  rw [resolvente,List.mem_dedup,List.mem_append] at hx ⊢
  rcases hx with hx|hx
  · exact Or.inl (List.mem_filter.mpr ⟨ac (List.mem_filter.mp hx).1,(List.mem_filter.mp hx).2⟩)
  · exact Or.inr (List.mem_filter.mpr ⟨bd (List.mem_filter.mp hx).1,(List.mem_filter.mp hx).2⟩)

theorem base_resolve (h : covered n f) (hi : i < n) (ha : a ∈ f) (hb : b ∈ f) :
    resolvente i a b ∈ raised f := by
  by_cases hp : (i,true) ∈ a
  · by_cases hm : (i,false) ∈ b
    · exact h i hi a ha b hb hp hm
    · apply up (self hb)
      intro x hx
      exact keep_right hx (by intro e; rw [e] at hx; contradiction)
  · apply up (self ha)
    intro x hx
    exact keep_left hx (by intro e; rw [e] at hx; contradiction)

theorem raised_saturated (h : covered n f) : saturado n (raised f) := by
  intro j hj u hu v hv
  by_cases hm : (j,false) ∈ u
  · apply up hv
    intro x hx
    by_cases e : x = (j,false)
    · subst x; exact keep_left hm (by simp)
    · exact keep_right hx e
  by_cases hp : (j,true) ∈ v
  · apply up hu
    intro x hx
    by_cases e : x = (j,true)
    · subst x; exact keep_right hp (by simp)
    · exact keep_left hx e
  rcases hu with ⟨p,ha,hs⟩|⟨l,hl,hr⟩
  · rcases hv with ⟨q,hb,ht⟩|⟨l,hl,hr⟩
    · exact up (base_resolve h hj ha hb) (monotone_resolve j hs ht)
    · have ne : l ≠ j := by intro e; subst l; contradiction
      exact Or.inr ⟨l,keep_right hl (by simp),keep_right hr (by simp [ne])⟩
  · have ne : l ≠ j := by intro e; subst l; contradiction
    exact Or.inr ⟨l,keep_left hl (by simp [ne]),keep_left hr (by simp)⟩

theorem model_of_covered (hb : bounded n f) (h : covered n f) (hne : ([] : Row) ∉ f) :
    ∃ w : List Bool, w.length = n ∧ verificaNaFita f w = true := by
  have hem : ([] : Row) ∉ raised f := by
    rintro (⟨p,hp,s⟩|⟨j,hh,_⟩)
    · have he : p = [] := List.eq_nil_iff_forall_not_mem.mpr (fun x hx => by
        have : x ∈ ([] : Row) := s hx
        contradiction)
      subst p
      contradiction
    · contradiction
  obtain ⟨w,hw,ok⟩ := o_saturado_sem_vazia_tem_leitura n _ (raised_saturated h) hem
  exact ⟨w,hw,(ver_sse f w).mpr (fun a ha => ok a (self ha) (hb a ha))⟩

theorem decision (hb : bounded n f) (h : covered n f) :
    satisfazivel f ↔ ([] : Row) ∉ f := by
  constructor
  · rintro ⟨w,hw⟩ he
    have hh := (ver_sse f w).mp hw [] he
    simp [cumpre] at hh
  · intro he
    obtain ⟨w,_,hw⟩ := model_of_covered hb h he
    exact ⟨w,hw⟩

theorem units_covered (n : ℕ) : covered n (units n) := by
  intro j hj u hu v hv hp hm
  obtain ⟨l,_,rfl⟩ := List.mem_map.mp hv
  simp at hm

theorem positive_decided (n : ℕ) :
    ∃ w : List Bool, w.length = n ∧ verificaNaFita (units n) w = true := by
  apply model_of_covered _ (units_covered n)
  · intro e
    obtain ⟨j,_,hj⟩ := List.mem_map.mp e
    contradiction
  · intro p hp x hx
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hp
    rw [List.mem_singleton] at hx
    rw [hx]
    exact List.mem_range.mp hj

def checkRow (g : Form) (r : Row) : Bool :=
  (g.any fun p => p.all fun x => r.contains x) ||
  (r.any fun x => r.contains (x.1,true) && r.contains (x.1,false))

theorem row_spec : checkRow f c = true ↔ c ∈ raised f := by
  simp only [checkRow,Bool.or_eq_true,List.any_eq_true,List.all_eq_true,
    Bool.and_eq_true,List.contains_iff_mem]
  constructor
  · rintro (⟨p,hp,hs⟩|⟨x,_,hx⟩)
    · exact Or.inl ⟨p,hp,fun y hy => hs y hy⟩
    · exact Or.inr ⟨x.1,hx⟩
  · rintro (⟨p,hp,hs⟩|⟨j,hp,hm⟩)
    · exact Or.inl ⟨p,hp,fun _ hy => hs hy⟩
    · exact Or.inr ⟨(j,true),hp,hp,hm⟩

def check (m : ℕ) (g : Form) : Bool :=
  (List.range m).all fun j => g.all fun p => g.all fun q =>
    if (j,true) ∈ p ∧ (j,false) ∈ q then checkRow g (resolvente j p q) else true

theorem check_spec : check n f = true ↔ covered n f := by
  simp only [check,List.all_eq_true,List.mem_range]
  constructor
  · intro h j hj u hu v hv hp hm
    have hr := h j hj u hu v hv
    rw [if_pos ⟨hp,hm⟩] at hr
    exact row_spec.mp hr
  · intro h j hj u hu v hv
    split
    · next hh => exact row_spec.mpr (h j hj u hu v hv hh.1 hh.2)
    · rfl

theorem units_pass (n : ℕ) : check n (units n) = true :=
  check_spec.mpr (units_covered n)

end Covered418

#print axioms Covered418.up
#print axioms Covered418.self
#print axioms Covered418.keep_left
#print axioms Covered418.keep_right
#print axioms Covered418.monotone_resolve
#print axioms Covered418.base_resolve
#print axioms Covered418.raised_saturated
#print axioms Covered418.model_of_covered
#print axioms Covered418.decision
#print axioms Covered418.units_covered
#print axioms Covered418.positive_decided
#print axioms Covered418.row_spec
#print axioms Covered418.check_spec
#print axioms Covered418.units_pass

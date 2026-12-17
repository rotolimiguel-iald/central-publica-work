import TGLExt.Fecho418.ReadPR
/-! An invariant of the concrete width-three list operator on an inconsistent
    CNF with no empty clause. All four vertex constraints are parity checks. -/
set_option autoImplicit false
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096
namespace LocalPR418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoComoProjecao TGLExt.OFechoTruncado

abbrev Row := List (ℕ × Bool)
abbrev Formula := List Row

/-- Exclude four words. The charge chooses the required parity of the vertex. -/
def vertex (p : Bool) (i j k : ℕ) : Formula :=
  [[(i,true),(j,true),(k,p)],[(i,true),(j,false),(k,!p)],
   [(i,false),(j,true),(k,!p)],[(i,false),(j,false),(k,p)]]

def tetra (p : Bool) : Formula :=
  vertex p 0 1 2 ++ vertex false 0 3 4 ++ vertex false 1 3 5 ++ vertex false 2 4 5

def checkBit (s : Bool) (x y z : Option Bool) : Bool :=
  let row := fun (a b c : Bool) =>
    ((x == some a) || ((y == some b) || ((z == some c) || false)))
  row true true s && (row true false (!s) && (row false true (!s) &&
    (row false false s && true)))

theorem vertex_read (w : List Bool) (s : Bool) (i j k : ℕ) :
    verificaNaFita (vertex s i j k) w = checkBit s w[i]? w[j]? w[k]? := by
  rfl

theorem parity_bit : ∀ (s : Bool) (x y z : Option Bool), checkBit s x y z = true →
    ((x.getD false ^^ y.getD false) ^^ z.getD false) = s := by decide

theorem incompatible : ∀ a b c d e f : Bool,
    ((a ^^ b) ^^ c) = true → ((a ^^ d) ^^ e) = false →
    ((b ^^ d) ^^ f) = false → ((c ^^ e) ^^ f) = false → False := by decide

theorem tetra_unsat : ¬ satisfazivel (tetra true) := by
  rintro ⟨w,hw⟩
  unfold tetra verificaNaFita at hw
  simp only [List.all_append, Bool.and_eq_true] at hw
  obtain ⟨⟨⟨ha,hb⟩,hc⟩,hd⟩ := hw
  have rule (p : Bool) (i j k : ℕ) (h : verificaNaFita (vertex p i j k) w = true) :
      ((w[i]?.getD false ^^ w[j]?.getD false) ^^ w[k]?.getD false) = p :=
    parity_bit _ _ _ _ ((vertex_read _ _ _ _ _).symm.trans h)
  exact incompatible _ _ _ _ _ _ (rule true 0 1 2 ha) (rule false 0 3 4 hb)
    (rule false 1 3 5 hc) (rule false 2 4 5 hd)

theorem tetra_sat : satisfazivel (tetra false) :=
  ⟨[false,false,false,false,false,false],by decide⟩


def Taut (c : Row) : Prop := ∃ i : ℕ, (i,true) ∈ c ∧ (i,false) ∈ c

def Allowed (c : Row) : Prop :=
  (∃ a ∈ tetra true, a ⊆ c) ∨ Taut c

def hasPair (c : Row) : Bool :=
  c.any fun p => (c.contains (p.1,true)) && (c.contains (p.1,false))

/-- Check just the genuinely opposite pivots of the input. -/
def baseTest : Bool := (List.range 6).all fun i =>
  (tetra true).all fun a => !(a.contains (i,true)) ||
    (tetra true).all fun b => !(b.contains (i,false)) ||
      let r := resolvente i a b
      decide (3 < r.length) || hasPair r

theorem base_ok : baseTest = true := by decide

theorem base_pair {a b : Row} {i : ℕ} (hi : i ∈ List.range 6)
    (ha : a ∈ tetra true) (hb : b ∈ tetra true)
    (pa : (i,true) ∈ a) (pb : (i,false) ∈ b) :
    3 < (resolvente i a b).length ∨ Taut (resolvente i a b) := by
  have ai := List.all_eq_true.mp (List.all_eq_true.mp base_ok i hi) a ha
  have ax := List.contains_iff_mem.mpr pa
  have bx := List.contains_iff_mem.mpr pb
  rw [ax] at ai
  simp only [Bool.not_true, Bool.false_or] at ai
  have bi := List.all_eq_true.mp ai b hb
  rw [bx] at bi
  change (decide (3 < (resolvente i a b).length) || hasPair (resolvente i a b)) = true at bi
  rw [Bool.or_eq_true] at bi
  rcases bi with h|h
  · exact Or.inl (of_decide_eq_true h)
  · obtain ⟨p,_,hp⟩ := List.any_eq_true.mp h
    have hp' := Bool.and_eq_true_iff.mp hp
    exact Or.inr ⟨p.1,List.contains_iff_mem.mp hp'.1,List.contains_iff_mem.mp hp'.2⟩

theorem allowed_up {c d : Row} (h : Allowed c) (s : c ⊆ d) : Allowed d := by
  rcases h with ⟨a,ha,hs⟩|⟨i,hp,hn⟩
  · exact Or.inl ⟨a,ha,fun _ hx => s (hs hx)⟩
  · exact Or.inr ⟨i,s hp,s hn⟩

theorem left_kept {i : ℕ} {c d : Row} (x : ℕ × Bool)
    (hx : x ∈ c) (hne : x ≠ (i,true)) : x ∈ resolvente i c d := by
  apply List.mem_dedup.mpr
  apply List.mem_append_left
  apply List.mem_filter.mpr
  refine ⟨hx,?_⟩
  rcases x with ⟨j,b⟩
  cases b <;> simp_all

theorem right_kept {i : ℕ} {c d : Row} (x : ℕ × Bool)
    (hx : x ∈ d) (hne : x ≠ (i,false)) : x ∈ resolvente i c d := by
  apply List.mem_dedup.mpr
  apply List.mem_append_right
  apply List.mem_filter.mpr
  refine ⟨hx,?_⟩
  rcases x with ⟨j,b⟩
  cases b <;> simp_all

theorem recover_parent {c r : Row} {i : ℕ} {b : Bool}
    (hc : Allowed c) (hr : ¬Allowed r) (hn : (i,!b) ∉ c)
    (keep : ∀ x ∈ c, x ≠ (i,b) → x ∈ r) :
    ∃ a ∈ tetra true, a ⊆ c ∧ (i,b) ∈ a := by
  rcases hc with ⟨a,ha,hs⟩|⟨j,hp,hm⟩
  · refine ⟨a,ha,hs,?_⟩
    by_contra hn'
    apply hr
    refine Or.inl ⟨a,ha,?_⟩
    intro x hx
    exact keep x (hs hx) (by intro he; rw [he] at hx; contradiction)
  · by_cases e : j = i
    · subst j
      cases b
      · exact False.elim (hn hp)
      · exact False.elim (hn hm)
    · exact False.elim (hr (Or.inr ⟨j,keep _ hp (by simp [e]),keep _ hm (by simp [e])⟩))

theorem stays_allowed {c d : Row} {i : ℕ} (hi : i ∈ List.range 6)
    (hc : Allowed c) (hd : Allowed d) (hw : (resolvente i c d).length ≤ 3) :
    Allowed (resolvente i c d) := by
  by_contra h
  have nc : (i,false) ∉ c := by
    intro hfalse
    apply h
    apply allowed_up hd
    intro x hx
    by_cases he : x = (i,false)
    · subst x; exact left_kept _ hfalse (by simp)
    · exact right_kept _ hx he
  have nd : (i,true) ∉ d := by
    intro htrue
    apply h
    apply allowed_up hc
    intro x hx
    by_cases he : x = (i,true)
    · subst x; exact right_kept _ htrue (by simp)
    · exact left_kept _ hx he
  obtain ⟨a,ha,sa,pa⟩ := recover_parent (i:=i) (b:=true) hc h nc left_kept
  obtain ⟨b,hb,sb,pb⟩ := recover_parent (i:=i) (b:=false) hd h nd right_kept
  have sub : resolvente i a b ⊆ resolvente i c d := by
    intro x hx
    rw [resolvente,List.mem_dedup,List.mem_append] at hx ⊢
    rcases hx with hx|hx
    · exact Or.inl (List.mem_filter.mpr ⟨sa (List.mem_filter.mp hx).1,(List.mem_filter.mp hx).2⟩)
    · exact Or.inr (List.mem_filter.mpr ⟨sb (List.mem_filter.mp hx).1,(List.mem_filter.mp hx).2⟩)
  rcases base_pair hi ha hb pa pb with hl|ht
  · have hn : (resolvente i a b).Nodup := List.nodup_dedup _
    exact Nat.not_lt_of_ge ((hn.subperm sub).length_le.trans hw) hl
  · exact h (allowed_up (Or.inr ht) sub)

theorem invariant (t : ℕ) : ∀ c ∈ sucK 3 6 t (tetra true), Allowed c := by
  induction t with
  | zero =>
    intro c hc
    exact Or.inl ⟨c,hc,fun _ h => h⟩
  | succ t ih =>
    intro c hc
    rw [sucK,passoK,List.mem_append] at hc
    rcases hc with hm|hm
    · exact ih c hm
    obtain ⟨he,hw⟩ := List.mem_filter.mp hm
    obtain ⟨i,hi,hi'⟩ := List.mem_flatMap.mp he
    obtain ⟨a,ha,ha'⟩ := List.mem_flatMap.mp hi'
    obtain ⟨b,hb,rfl⟩ := List.mem_map.mp ha'
    exact stays_allowed hi (ih a ha) (ih b hb) (of_decide_eq_true hw)

theorem exact_gap :
    ([] : Row) ∈ fecho (inscrita (tetra true)) ∧
    (∀ t, ([] : Row) ∉ sucK 3 6 t (tetra true)) := by
  refine ⟨(a_resposta_esta_no_ponto_fixo _).mpr tetra_unsat,?_⟩
  intro t hm
  rcases invariant t [] hm with ⟨a,ha,hs⟩|⟨i,hi,_⟩
  · have he : a = [] := List.eq_nil_iff_forall_not_mem.mpr (fun x hx => by
      have : x ∈ ([] : Row) := hs hx
      contradiction)
    subst a
    exact (by decide : ([] : Row) ∉ tetra true) ha
  · contradiction

end LocalPR418

#print axioms LocalPR418.vertex_read
#print axioms LocalPR418.parity_bit
#print axioms LocalPR418.incompatible
#print axioms LocalPR418.tetra_unsat
#print axioms LocalPR418.tetra_sat
#print axioms LocalPR418.base_ok
#print axioms LocalPR418.base_pair
#print axioms LocalPR418.allowed_up
#print axioms LocalPR418.left_kept
#print axioms LocalPR418.right_kept
#print axioms LocalPR418.recover_parent
#print axioms LocalPR418.stays_allowed
#print axioms LocalPR418.invariant
#print axioms LocalPR418.exact_gap

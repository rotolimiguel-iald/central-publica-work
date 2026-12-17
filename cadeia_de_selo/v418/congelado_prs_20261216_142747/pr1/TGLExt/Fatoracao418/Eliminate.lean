import TGLExt.Cota418.RelogioPago

/-! Existential projection with shared clauses factored out.
    All input and output objects are raw formulas from the tape model.
    The counter counts row scans, generated rows and a reserved square of comparisons. -/
set_option autoImplicit false
set_option maxHeartbeats 1100000
namespace Factored418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open PaidCut418

abbrev Cl := List (ℕ × Bool)
abbrev Fm := List Cl

def hit (b : Bool) (c : Cl) : Bool := c.any fun p => p.1 == 0 && p.2 == b
def touched (c : Cl) : Bool := hit true c || hit false c
def keep (f : Fm) : Fm := (f.filter fun c => !(touched c)).map fixaC
def side (b : Bool) (f : Fm) : Fm :=
  (f.filter fun c => touched c && !(hit b c)).map fixaC

def clauseOK (w : List Bool) (c : Cl) : Bool :=
  c.any fun p => w[p.1]? == some p.2

def pairs (u v : Fm) : Fm :=
  u.flatMap fun a => v.map fun b => (a ++ b).dedup

def rows (f : Fm) : Fm := keep f ++ pairs (side true f) (side false f)
def project (f : Fm) : Fm := (rows f).dedup

theorem fixed_partition (b : Bool) (f : Fm) (w : List Bool) :
    verificaNaFita (fixa b f) w =
      (verificaNaFita (keep f) w && verificaNaFita (side b f) w) := by
  induction f with
  | nil => rfl
  | cons c f ih =>
    have hc : fixa b (c::f) =
        if hit b c then fixa b f else fixaC c :: fixa b f := by rfl
    rw [hc]
    unfold keep side at ih ⊢
    unfold verificaNaFita at ih ⊢
    cases b <;> cases ht : hit true c <;> cases hf : hit false c <;>
      simp [touched, ht, hf, ih, Bool.and_assoc, Bool.and_left_comm,
        Bool.and_comm]

theorem pairs_ok (u v : Fm) (w : List Bool) :
    verificaNaFita (pairs u v) w = (verificaNaFita u w || verificaNaFita v w) := by
  apply Bool.eq_iff_iff.mpr
  change (pairs u v).all (clauseOK w) = true ↔
    (u.all (clauseOK w) || v.all (clauseOK w)) = true
  simp only [pairs,List.all_eq_true,List.mem_flatMap,List.mem_map,
    Bool.or_eq_true]
  constructor
  · intro h
    by_cases hu : ∀ c ∈ u, clauseOK w c = true
    · exact Or.inl hu
    · push Not at hu
      obtain ⟨a,ha,hn⟩ := hu
      right
      intro b hb
      have hh := h (a ++ b).dedup ⟨a,ha,b,hb,rfl⟩
      simp only [clauseOK, List.any_eq_true,List.mem_dedup,List.mem_append] at hh ⊢
      obtain ⟨p,hp,hx⟩ := hh
      exact ⟨p,hp.resolve_left (fun hm => hn (List.any_eq_true.mpr ⟨p,hm,hx⟩)),hx⟩
  · rintro h _ ⟨a,ha,b,hb,rfl⟩
    simp only [clauseOK,List.any_eq_true,List.mem_dedup,List.mem_append] at h ⊢
    rcases h with hu | hv
    · obtain ⟨p,hp,hx⟩ := hu a ha
      exact ⟨p, Or.inl hp,hx⟩
    · obtain ⟨p,hp,hx⟩ := hv b hb
      exact ⟨p, Or.inr hp,hx⟩

theorem project_iff (f : Fm) (w : List Bool) :
    verificaNaFita (project f) w = true ↔
    verificaNaFita (fixa true f) w = true ∨ verificaNaFita (fixa false f) w = true := by
  have dedup (g : Fm) : verificaNaFita g.dedup w = true ↔ verificaNaFita g w = true := by
    simp only [verificaNaFita,List.all_eq_true,List.mem_dedup]
  rw [project, dedup,rows,fixed_partition,fixed_partition]
  change ((keep f ++ pairs (side true f) (side false f)).all (clauseOK w)) = true ↔ _
  rw [List.all_append]
  change (verificaNaFita (keep f) w && verificaNaFita (pairs (side true f) (side false f)) w) = true ↔ _
  rw [pairs_ok]
  simp only [Bool.and_eq_true,Bool.or_eq_true,and_or_left]

theorem preserves (f : Fm) : satisfazivel (project f) ↔ satisfazivel f := by
  rw [sentido_se_reparte f]
  unfold satisfazivel
  simp_rw [project_iff]
  exact exists_or

def Bounded (n : ℕ) (f : Fm) := ∀ c ∈ f, ∀ p ∈ c, p.1 < n

theorem lowers (n : ℕ) (f : Fm) (h : Bounded (n+1) f) : Bounded n (project f) := by
  have aux (g : Cl → Bool) (c : Cl) (hc : c ∈ (f.filter g).map fixaC) :
      ∀ p ∈ c, p.1 < n := by
    obtain ⟨c',hm,rfl⟩ := List.mem_map.mp hc
    exact lim_fixaC n c' (h c' (List.mem_filter.mp hm).1)
  intro c hc p hp
  rw [project,List.mem_dedup,rows,List.mem_append] at hc
  rcases hc with hk | hx
  · exact aux (fun a => !(touched a)) c hk p hp
  obtain ⟨a,ha,hm⟩ := List.mem_flatMap.mp hx
  obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hm
  rcases List.mem_append.mp (List.mem_dedup.mp hp) with he | he
  · exact aux (fun a => touched a && !(hit true a)) a ha p he
  · exact aux (fun a => touched a && !(hit false a)) b hb p he

def work (f : Fm) : ℕ := f.length + (rows f).length + (rows f).length^2
def run : ℕ → Fm → Bool × ℕ
  | 0, f => (f.isEmpty,1)
  | n+1, f =>
      let out := run n (project f)
      (out.1,work f + out.2)

theorem run_ok (n : ℕ) (f : Fm) (h : Bounded n f) :
    (run n f).1 = true ↔ satisfazivel f := by
  induction n generalizing f with
  | zero =>
    constructor
    · intro he
      have hn : f = [] := List.isEmpty_iff.mp he
      subst f
      exact ⟨[],rfl⟩
    · intro hs
      exact List.isEmpty_iff.mpr (sem_variaveis_so_a_formula_vazia f h hs)
  | succ n ih =>
    exact (ih (project f) (lowers n f h)).trans (preserves f)

def solve (f : Fm) := run (size f) f

theorem correct (f : Fm) : (solve f).1 = decideSAT f := by
  classical
  apply Bool.eq_iff_iff.mpr
  rw [decideSAT,decide_eq_true_eq]
  exact run_ok _ _ (enough_bits f)

theorem rows_count (f : Fm) :
    (rows f).length = (keep f).length + (side true f).length * (side false f).length := by
  have hp (u v : Fm) : (pairs u v).length = u.length * v.length := by
    induction u with
    | nil => simp [pairs]
    | cons c u ih =>
      change (v.map (fun b => (c ++ b).dedup) ++ pairs u v).length = _
      rw [List.length_append,List.length_map,ih,List.length_cons,Nat.add_mul,one_mul,add_comm]
  rw [rows,List.length_append,hp]

theorem partition_bound (f : Fm) :
    (keep f).length + (side true f).length + (side false f).length ≤ f.length := by
  induction f with
  | nil => exact le_rfl
  | cons c f ih =>
    unfold keep side at *
    simp only [touched] at ih
    cases ht : hit true c <;> cases hf : hit false c <;>
      simp only [List.filter_cons,touched,ht,hf,Bool.true_or,Bool.false_or,
        Bool.not_true,Bool.not_false,Bool.true_and,Bool.false_and,
        if_false,if_true,Bool.false_eq_true,List.map_cons,List.length_cons] <;> omega

def Cheap (f : Fm) := (side true f).length * (side false f).length ≤
  (side true f).length + (side false f).length

theorem nonexpanding (f : Fm) (h : Cheap f) : (rows f).length ≤ f.length := by
  rw [rows_count]
  exact (Nat.add_le_add_left h _).trans (by simpa [add_assoc] using partition_bound f)

def stable : ℕ → Fm → Prop
  | 0,_ => True
  | n+1,f => Cheap f ∧ stable n (project f)

theorem stable_paid (n m : ℕ) (f : Fm) (hm : f.length ≤ m) (hs : stable n f) :
    (run n f).2 ≤ 1 + n * (m + m + m^2) := by
  induction n generalizing f with
  | zero => simp [run]
  | succ n ih =>
    rw [stable] at hs
    have h := (nonexpanding f hs.1).trans hm
    have h2 : (project f).length ≤ m := (List.dedup_sublist _).length_le.trans h
    have h3 : work f ≤ m+m+m^2 :=
      Nat.add_le_add (Nat.add_le_add hm h) (Nat.pow_le_pow_left h _)
    simp only [run, Nat.succ_mul]
    exact (Nat.add_le_add h3 (ih _ h2 hs.2)).trans (by omega)

def extra (f : Fm) := (rows f).length - f.length

def excess : ℕ → Fm → ℕ
  | 0, _ => 0
  | n+1, f => extra f + excess n (project f)

theorem paid (n m : ℕ) (f : Fm) (h : f.length + excess n f ≤ m) :
    (run n f).2 ≤ 1 + n * (m+m+m^2) := by
  induction n generalizing f with
  | zero => simp [run]
  | succ n ih =>
    have proj : (project f).length ≤ (rows f).length :=
      (List.dedup_sublist _).length_le
    rw [excess,extra] at h
    have hr : (rows f).length ≤ m := by omega
    have hw : work f ≤ m+m+m^2 :=
      Nat.add_le_add (Nat.add_le_add (by omega) hr) (Nat.pow_le_pow_left hr _)
    simp only [run,Nat.succ_mul]
    have recCost := ih (project f) (by omega)
    omega

theorem paid_raw (f : Fm) :
    (solve f).1 = decideSAT f ∧
    (solve f).2 ≤ 1 + size f * ((f.length + excess (size f) f) +
      (f.length + excess (size f) f) + (f.length + excess (size f) f)^2) :=
  ⟨correct f, paid _ _ f le_rfl⟩

end Factored418

#print axioms Factored418.fixed_partition
#print axioms Factored418.pairs_ok
#print axioms Factored418.project_iff
#print axioms Factored418.preserves
#print axioms Factored418.lowers
#print axioms Factored418.run_ok
#print axioms Factored418.correct
#print axioms Factored418.rows_count
#print axioms Factored418.partition_bound
#print axioms Factored418.nonexpanding
#print axioms Factored418.stable_paid
#print axioms Factored418.paid
#print axioms Factored418.paid_raw

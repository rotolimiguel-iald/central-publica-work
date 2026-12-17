import TGLExt.Existencia418.Limits.ReadDeadline

/-! A support bound is not a bound on the length of the list.
    Here the two input clauses are distinct, binary and non-tautological. -/
set_option autoImplicit false
set_option maxHeartbeats 2500000
set_option maxRecDepth 4096
namespace Deadline418

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoTruncado TGLExt.OPrazoDoFecho TGLExt.ODoisLadosEmPrazo
abbrev Row := List (ℕ × Bool)
abbrev Formula := List Row

def pair : Formula := [[(1,true),(0,false)],[(1,false),(0,true)]]
def seed : Row := [(0,false),(0,true)]

theorem self_row : resolvente 0 seed seed = seed := by decide

def copies : Formula → ℕ
  | [] => 0
  | c::f => if c = seed then copies f + 1 else copies f

theorem copies_le (f : Formula) : copies f ≤ f.length := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons c f ih =>
    rw [copies,List.length_cons]
    split <;> omega

theorem copies_add (a b : Formula) : copies (a++b) = copies a + copies b := by
  induction a with
  | nil => simp [copies]
  | cons c a ih =>
    rw [List.cons_append,copies,copies,ih]
    split <;> omega

theorem copies_keep (p : Row → Bool) (hp : p seed = true) (a : Formula) :
    copies (a.filter p) = copies a := by
  induction a with
  | nil => rfl
  | cons c a ih =>
    by_cases e : c = seed
    · subst c; simp [copies,hp,ih]
    · cases he : p c <;> simp [copies,he,e,ih]

theorem inner (b : Formula) : copies b ≤ copies (b.map (resolvente 0 seed)) := by
  induction b with
  | nil => exact Nat.le_refl _
  | cons c b ih =>
    by_cases e : c = seed
    · subst c
      simp only [List.map_cons,self_row,copies,if_true]
      omega
    · rw [List.map_cons,copies,copies,if_neg e]
      split <;> omega

theorem outer (a b : Formula) :
    copies a * copies b ≤ copies (a.flatMap (fun c => b.map (resolvente 0 c))) := by
  induction a with
  | nil => simp [copies]
  | cons c a ih =>
    rw [List.flatMap_cons,copies_add,copies]
    by_cases e : c = seed
    · subst c
      rw [if_pos rfl,Nat.add_mul,one_mul,add_comm]
      exact Nat.add_le_add (inner b) ih
    · rw [if_neg e]
      exact ih.trans (Nat.le_add_left _ _)

theorem axis (f : Formula) :
    copies f * copies f ≤ copies (resolventes 2 f) := by
  let a := f.filter fun c => decide ((0,true) ∈ c)
  let b := f.filter fun c => decide ((0,false) ∈ c)
  have h := outer a b
  have ha : copies a = copies f := copies_keep (fun c => decide ((0,true) ∈ c)) (by decide) f
  have hb : copies b = copies f := copies_keep (fun c => decide ((0,false) ∈ c)) (by decide) f
  rw [ha,hb] at h
  unfold resolventes
  rw [show List.range 2 = [0,1] by rfl,List.flatMap_cons,copies_add]
  exact h.trans (Nat.le_add_right _ _)

theorem growth (f : Formula) :
    copies f + copies f * copies f ≤ copies (passoK 2 2 f) := by
  rw [passoK,copies_add,copies_keep (fun c => decide (c.length ≤ 2)) (by decide)]
  exact Nat.add_le_add (Nat.le_refl _) (axis f)

theorem positive_input : satisfazivel pair :=
  ⟨[false,false],by decide⟩

theorem raw_multiplicity (t : ℕ) :
    2^(2^t) ≤ copies (sucK 2 2 (t+2) pair) := by
  induction t with
  | zero => decide
  | succ t ih =>
    change 2^(2^(t+1)) ≤ copies (passoK 2 2 (sucK 2 2 (t+2) pair))
    rw [pow_succ,Nat.mul_two,pow_add]
    exact (Nat.mul_le_mul ih ih).trans ((Nat.le_add_left _ _).trans (growth _))

theorem raw_length (t : ℕ) :
    2^(2^t) ≤ (sucK 2 2 (t+2) pair).length :=
  (raw_multiplicity t).trans (copies_le _)

theorem two_indices : ∀ c ∈ pair, ∀ p ∈ c, p.1 < 2 := by
  simp [pair] <;> grind

theorem support_and_list (t : ℕ) :
    (sucK 2 2 (t+2) pair).toFinset.card ≤ 27 ∧
    2^(2^t) ≤ (sucK 2 2 (t+2) pair).length :=
  ⟨o_tamanho_do_fecho 2 2 pair two_indices _, raw_length t⟩

theorem at_deadline :
    (∃ j, j ≤ prazo 2 2 pair ∧ est 2 2 pair j) ∧
    2^(2^26) ≤ (sucK 2 2 (prazo 2 2 pair) pair).length :=
  ⟨a_sucessao_do_fecho_para 2 2 pair two_indices, raw_length 26⟩

/-- Deduplicate entire rows before issuing the next round. -/
def uniqueRun (k n : ℕ) (f : Formula) : ℕ → Formula
  | 0 => f.dedup
  | t+1 => (passoK k n (uniqueRun k n f t)).dedup

theorem same_rows (k n : ℕ) (f : Formula) (t : ℕ) (c : Row) :
    c ∈ uniqueRun k n f t ↔ c ∈ sucK k n t f := by
  induction t generalizing c with
  | zero => exact List.mem_dedup
  | succ t ih =>
    rw [uniqueRun,List.mem_dedup,sucK]
    exact ⟨passoK_sub _ _ _ _ (fun x => (ih x).mp) c,
      passoK_sub _ _ _ _ (fun x => (ih x).mpr) c⟩

theorem unique_bound (k n : ℕ) (f : Formula) (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) (t : ℕ) :
    (uniqueRun k n f t).length ≤ f.length + (2*n+1)^k := by
  have nd : (uniqueRun k n f t).Nodup := by
    cases t <;> rw [uniqueRun] <;> exact List.nodup_dedup _
  have e : (uniqueRun k n f t).toFinset = (sucK k n t f).toFinset := by
    ext c
    simp only [List.mem_toFinset,same_rows]
  rw [← List.toFinset_card_of_nodup nd,e]
  exact o_tamanho_do_fecho k n f lim t

theorem unique_binary (n : ℕ) (f : Formula) (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n)
    (hw : ∀ c ∈ f, c.length ≤ 2) :
    [] ∈ uniqueRun 2 n f (prazo 2 n f) ↔ ¬ satisfazivel f :=
  (same_rows _ _ _ _ _).trans (o_triangulo_aberto_em_prazo_contado n f lim hw)

theorem flat_bound {α β : Type} (a : List α) (g : α → List β) (m : ℕ)
    (h : ∀ x, (g x).length ≤ m) : (a.flatMap g).length ≤ a.length * m := by
  induction a with
  | nil => simp
  | cons x a ih =>
    rw [List.flatMap_cons,List.length_append,List.length_cons,Nat.add_mul,one_mul,add_comm]
    exact Nat.add_le_add ih (h x)

theorem pairs_bound (n : ℕ) (f : Formula) :
    (resolventes n f).length ≤ n * (f.length * f.length) := by
  unfold resolventes
  apply le_trans (flat_bound _ _ (f.length*f.length) ?_)
  · rw [List.length_range]
  · intro i
    apply le_trans (flat_bound _ _ f.length ?_)
    · exact Nat.mul_le_mul_right _ (List.length_filter_le _ _)
    · intro c
      rw [List.length_map]
      exact List.length_filter_le _ _

theorem one_round_bound (k n : ℕ) (f : Formula) (lim : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) (t : ℕ) :
    let q := f.length + (2*n+1)^k
    (resolventes n (uniqueRun k n f t)).length ≤ n * (q*q) := by
  have h := unique_bound k n f lim t
  exact (pairs_bound n _).trans (Nat.mul_le_mul_left _ (Nat.mul_le_mul h h))

end Deadline418

#print axioms Deadline418.self_row
#print axioms Deadline418.copies_le
#print axioms Deadline418.copies_add
#print axioms Deadline418.copies_keep
#print axioms Deadline418.inner
#print axioms Deadline418.outer
#print axioms Deadline418.axis
#print axioms Deadline418.growth
#print axioms Deadline418.positive_input
#print axioms Deadline418.raw_multiplicity
#print axioms Deadline418.raw_length
#print axioms Deadline418.two_indices
#print axioms Deadline418.support_and_list
#print axioms Deadline418.at_deadline
#print axioms Deadline418.same_rows
#print axioms Deadline418.unique_bound
#print axioms Deadline418.unique_binary
#print axioms Deadline418.flat_bound
#print axioms Deadline418.pairs_bound
#print axioms Deadline418.one_round_bound

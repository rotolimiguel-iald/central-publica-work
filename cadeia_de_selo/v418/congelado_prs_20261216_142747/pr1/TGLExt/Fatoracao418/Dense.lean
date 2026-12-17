import TGLExt.Fatoracao418.Hybrid
/-! A lower bound for the two-branch reader under every fixed variable order.
    Each triple forbids the six assignments which are not constant.
    The witness clauses may be in any row order. The last two entries may swap.
    This is a bound on paid enumeration, not a lower bound on SAT. -/
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Factored418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open PaidCut418

def forkRow (i j k : ℕ) (s : Bool) : Cl := [(i,s),(j,!s),(k,!s)]

def Dense (n : ℕ) (f : Fm) : Prop :=
  ∀ i j k : ℕ, i < n → j < n → k < n → i ≠ j → i ≠ k → j ≠ k →
  ∀ s : Bool, forkRow i j k s ∈ f ∨ forkRow i k j s ∈ f

def renameAll (e : ℕ ≃ ℕ) (f : Fm) : Fm :=
  f.map fun c => c.map fun p => (e p.1,p.2)

theorem dense_rename {n : ℕ} {f : Fm} (h : Dense n f)
    (e : ℕ ≃ ℕ) (he : ∀ i, i < n → e.symm i < n) : Dense n (renameAll e f) := by
  intro i j k hi hj hk ij ik jk s
  have aux (a b c : ℕ) (hx : forkRow (e.symm a) (e.symm b) (e.symm c) s ∈ f) :
      forkRow a b c s ∈ renameAll e f := by
    refine List.mem_map.mpr ⟨_,hx,?_⟩
    simp [forkRow]
  exact (h _ _ _ (he i hi) (he j hj) (he k hk) (e.symm.injective.ne ij)
    (e.symm.injective.ne ik) (e.symm.injective.ne jk) s).imp (aux i j k) (aux i k j)

theorem retain_fork (i j k : ℕ) (s b : Bool) (f : Fm)
    (hx : forkRow (i+1) (j+1) (k+1) s ∈ f) :
    forkRow i j k s ∈ fixa b f := by
  induction f with
  | nil => contradiction
  | cons c f ih =>
    rcases List.mem_cons.mp hx with rfl|hm
    · simp [forkRow,fixa,fixaC]
    · rw [fixa]
      split
      · exact ih hm
      · exact List.mem_cons_of_mem _ (ih hm)

theorem dense_down {n : ℕ} {f : Fm} (h : Dense (n+1) f) (b : Bool) :
    Dense n (fixa b f) := by
  intro i j k hi hj hk ij ik jk s
  exact (h (i+1) (j+1) (k+1) (by omega) (by omega) (by omega)
    (by omega) (by omega) (by omega) s).imp (retain_fork i j k s b f)
      (retain_fork i k j s b f)

def bucket (b : Bool) (f : Fm) := f.filter fun c => touched c && !(hit b c)

theorem three_rows {n : ℕ} {f : Fm} (hn : 4 ≤ n) (h : Dense n f) (b : Bool) :
    3 ≤ (side b f).length := by
  have pick (i j : ℕ) (hi : 0 < i) (hj : i < j) (hj' : j < n) :
      ∃ c ∈ bucket b f, c = forkRow 0 i j (!b) ∨ c = forkRow 0 j i (!b) := by
    have introRow (u v : ℕ) (hu : 0 < u) (hv : 0 < v)
        (hx : forkRow 0 u v (!b) ∈ f) : forkRow 0 u v (!b) ∈ bucket b f := by
      refine List.mem_filter.mpr ⟨hx,?_⟩
      cases b <;> simp [touched,hit,forkRow,Nat.ne_of_gt hu,Nat.ne_of_gt hv]
    rcases h 0 i j (by omega) (by omega) hj' (by omega) (by omega) (by omega) (!b) with hx|hx
    · exact ⟨_,introRow _ _ hi (by omega) hx, Or.inl rfl⟩
    · exact ⟨_,introRow _ _ (by omega) hi hx, Or.inr rfl⟩
  obtain ⟨x,hx,ex⟩ := pick 1 2 (by decide) (by decide) (by omega)
  obtain ⟨y,hy,ey⟩ := pick 1 3 (by decide) (by decide) (by omega)
  obtain ⟨z,hz,ez⟩ := pick 2 3 (by decide) (by decide) (by omega)
  have sub : [x,y,z] ⊆ bucket b f := by
    intro a ha
    simp at ha
    rcases ha with rfl|rfl|rfl <;> assumption
  have nd : [x,y,z].Nodup := by
    rcases ex with rfl|rfl <;> rcases ey with rfl|rfl <;> rcases ez with rfl|rfl <;>
      simp [forkRow]
  rw [side,List.length_map]
  exact (nd.subperm sub).length_le

theorem dense_forced (k : ℕ) (f : Fm) (h : Dense (k+3) f) : forced k f := by
  induction k generalizing f with
  | zero => trivial
  | succ k ih =>
    rw [forced]
    refine ⟨?_,?_,ih _ (dense_down h true),ih _ (dense_down h false)⟩
    · apply Bool.eq_false_iff.mpr
      intro hb
      have hbin := binary_pass _ hb
      rcases h 0 1 2 (by omega) (by omega) (by omega) (by decide) (by decide)
        (by decide) true with hm|hm <;> have hh := hbin _ hm <;> simp [forkRow] at hh
    · have ht := three_rows (by omega) h true
      have hf := three_rows (by omega) h false
      apply decide_eq_false
      nlinarith

theorem every_order_paid {k : ℕ} {f : Fm} (h : Dense (k+3) f)
    (e : ℕ ≃ ℕ) (he : ∀ i, i < k+3 → e.symm i < k+3) :
    let g := renameAll e f
    2^k ≤ (readRaw g).leaves ∧ 2^k ≤ (readRaw g).cost := by
  have hd := dense_rename h e he
  apply forced_cost _ _ _ (dense_forced k _ hd)
  rcases hd (k+2) 0 1 (by omega) (by omega) (by omega) (by omega) (by omega)
      (by decide) true with hm|hm <;>
    have hx := enough_bits _ _ hm (k+2,true) List.mem_cons_self <;>
    change k+2 < _ at hx <;> omega

end Factored418

#print axioms Factored418.dense_rename
#print axioms Factored418.retain_fork
#print axioms Factored418.dense_down
#print axioms Factored418.three_rows
#print axioms Factored418.dense_forced
#print axioms Factored418.every_order_paid

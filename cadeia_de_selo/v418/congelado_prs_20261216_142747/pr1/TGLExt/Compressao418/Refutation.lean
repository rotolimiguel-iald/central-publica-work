import TGLExt.AFronteiraNaLinguaClassica
import Mathlib.Tactic.Ring
set_option autoImplicit false
set_option maxHeartbeats 5000000
set_option maxRecDepth 6000
namespace Residual418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

def bitValue (w : List Bool) (i : ℕ) : ℤ := if w[i]? = some true then 1 else 0
def bad (x : ℕ → ℤ) : List (ℕ × Bool) → ℤ
  | [] => 1
  | (i,true) :: c => (1 - x i) * bad x c
  | (i,false) :: c => x i * bad x c

theorem vanish (w : List Bool) (c : List (ℕ × Bool))
    (h : c.any (fun p => w[p.1]? == some p.2) = true) : bad (bitValue w) c = 0 := by
  induction c with
  | nil => contradiction
  | cons p c ih =>
    rcases p with ⟨i,b⟩
    rw [List.any_cons,Bool.or_eq_true] at h
    rcases h with he | he
    · simp only [beq_iff_eq] at he
      cases b <;> simp [bad,bitValue,he]
    · cases b <;> simp [bad,ih he]

def control : List (List (ℕ × Bool)) := [[(0, false), (1, false), (2, true)],
  [(0, false), (1, true), (3, false)],
  [(0, true), (1, false), (4, true)],
  [(0, true), (1, false), (5, false)],
  [(0, false), (1, true), (6, false)],
  [(0, false), (1, false), (7, true)],
  [(0, true), (1, false), (8, true)],
  [(0, false), (2, false), (3, true)],
  [(0, false), (2, true), (4, true)],
  [(0, false), (2, true), (5, true)],
  [(0, true), (2, false), (6, true)],
  [(0, true), (2, true), (7, false)],
  [(0, false), (2, false), (8, false)],
  [(0, true), (3, true), (4, true)],
  [(0, true), (3, false), (5, true)],
  [(0, true), (3, true), (6, true)],
  [(0, false), (3, false), (7, true)],
  [(0, true), (3, true), (8, true)],
  [(0, false), (4, true), (5, false)],
  [(0, true), (4, false), (6, false)],
  [(0, false), (4, true), (7, true)],
  [(0, true), (4, true), (8, false)],
  [(0, true), (5, true), (6, false)],
  [(0, false), (5, false), (7, false)],
  [(0, false), (5, true), (8, true)],
  [(0, true), (6, false), (7, true)],
  [(0, false), (6, false), (8, false)],
  [(0, true), (7, false), (8, false)],
  [(1, false), (2, false), (3, false)],
  [(1, false), (2, false), (4, true)],
  [(1, false), (2, false), (5, false)],
  [(1, false), (2, true), (6, false)],
  [(1, true), (2, true), (7, true)],
  [(1, false), (2, true), (8, true)],
  [(1, true), (3, false), (4, false)],
  [(1, true), (3, false), (5, true)],
  [(1, false), (3, true), (6, false)],
  [(1, true), (3, true), (7, false)],
  [(1, true), (3, false), (8, false)],
  [(1, true), (4, true), (5, false)],
  [(1, false), (4, true), (6, true)],
  [(1, false), (4, true), (7, false)],
  [(1, true), (4, false), (8, false)],
  [(1, true), (5, false), (6, true)],
  [(1, true), (5, true), (7, false)],
  [(1, true), (5, true), (8, true)],
  [(1, true), (6, false), (7, false)],
  [(1, true), (6, true), (8, false)],
  [(1, true), (7, true), (8, false)],
  [(2, true), (3, false), (4, false)],
  [(2, false), (3, true), (5, true)],
  [(2, true), (3, false), (6, true)],
  [(2, true), (3, true), (7, false)],
  [(2, false), (3, false), (8, false)],
  [(2, true), (4, false), (5, false)],
  [(2, false), (4, true), (6, false)],
  [(2, false), (4, true), (7, false)],
  [(2, false), (4, true), (8, true)],
  [(2, true), (5, true), (6, false)],
  [(2, false), (5, true), (7, true)],
  [(2, true), (5, false), (8, false)],
  [(2, true), (6, true), (7, true)],
  [(2, true), (6, false), (8, true)],
  [(2, false), (7, true), (8, true)],
  [(3, true), (4, false), (5, true)],
  [(3, false), (4, false), (6, true)],
  [(3, true), (4, false), (7, false)],
  [(3, true), (4, false), (8, false)],
  [(3, false), (5, false), (6, true)],
  [(3, true), (5, false), (7, false)],
  [(3, false), (5, false), (8, false)],
  [(3, false), (6, true), (7, true)],
  [(3, false), (6, false), (8, false)],
  [(3, true), (7, true), (8, true)],
  [(4, false), (5, false), (6, true)],
  [(4, true), (5, false), (7, true)],
  [(4, true), (5, false), (8, false)],
  [(4, false), (6, false), (7, false)],
  [(4, true), (6, true), (8, true)],
  [(4, true), (7, false), (8, true)],
  [(5, true), (6, true), (7, true)],
  [(5, false), (6, false), (8, false)],
  [(5, true), (7, false), (8, true)],
  [(6, false), (7, false), (8, true)]]
def correction (x : ℕ → ℤ) : ℤ :=
  (-1) * x 0 * x 1 * x 6 +
  (-1) * x 0 * x 2 +
  (-1) * x 0 * x 2 * x 4 * x 5 +
  (1) * x 0 * x 2 * x 5 +
  (1) * x 0 * x 2 * x 6 +
  (1) * x 0 * x 3 +
  (-1) * x 0 * x 3 * x 6 +
  (1) * x 0 * x 6 * x 7 +
  (1) * x 1 +
  (-1) * x 1 * x 4 +
  (1) * x 1 * x 4 * x 6 +
  (-1) * x 1 * x 6 * x 7 +
  (1) * x 2 +
  (-1) * x 2 * x 3 +
  (1) * x 2 * x 3 * x 6 +
  (-1) * x 2 * x 6
theorem odd_sum (x : ℕ → ℤ) :
    bad x [(0, true), (1, false), (4, true)] +
    bad x [(0, false), (2, false), (3, true)] +
    bad x [(0, false), (2, true), (5, true)] +
    bad x [(0, true), (2, false), (6, true)] +
    bad x [(0, true), (3, true), (6, true)] +
    bad x [(0, false), (4, true), (5, false)] +
    bad x [(0, true), (6, false), (7, true)] +
    bad x [(1, false), (4, true), (6, true)] +
    bad x [(1, true), (6, false), (7, false)] +
    bad x [(2, true), (3, false), (6, true)] +
    x 0 * bad x [(1, false), (2, false), (3, false)] +
    x 0 * bad x [(1, false), (4, true), (6, true)] +
    x 0 * bad x [(1, true), (6, false), (7, false)] +
    x 0 * bad x [(2, true), (3, false), (6, true)] +
    x 0 * bad x [(2, true), (4, false), (5, false)] +
    x 1 * bad x [(0, true), (4, false), (6, false)] +
    x 1 * bad x [(0, true), (6, false), (7, true)] +
    x 2 * bad x [(0, false), (1, true), (3, false)] +
    x 2 * bad x [(0, true), (3, true), (6, true)] +
    x 2 * bad x [(0, false), (4, true), (5, false)] =
    1 + 2 * correction x := by
  simp only [bad, correction]
  ring
theorem impossible_control : decideSAT control = false := by
  classical
  apply Bool.eq_false_iff.mpr
  rw [Ne,decideSAT, decide_eq_true_eq]
  rintro ⟨w,hw⟩
  rw [verificaNaFita,List.all_eq_true] at hw
  have hh := odd_sum (bitValue w)
  have h1 := vanish w [(0, false), (1, true), (3, false)] (hw _ (by decide))
  have h2 := vanish w [(0, true), (1, false), (4, true)] (hw _ (by decide))
  have h7 := vanish w [(0, false), (2, false), (3, true)] (hw _ (by decide))
  have h9 := vanish w [(0, false), (2, true), (5, true)] (hw _ (by decide))
  have h10 := vanish w [(0, true), (2, false), (6, true)] (hw _ (by decide))
  have h15 := vanish w [(0, true), (3, true), (6, true)] (hw _ (by decide))
  have h18 := vanish w [(0, false), (4, true), (5, false)] (hw _ (by decide))
  have h19 := vanish w [(0, true), (4, false), (6, false)] (hw _ (by decide))
  have h25 := vanish w [(0, true), (6, false), (7, true)] (hw _ (by decide))
  have h28 := vanish w [(1, false), (2, false), (3, false)] (hw _ (by decide))
  have h40 := vanish w [(1, false), (4, true), (6, true)] (hw _ (by decide))
  have h46 := vanish w [(1, true), (6, false), (7, false)] (hw _ (by decide))
  have h51 := vanish w [(2, true), (3, false), (6, true)] (hw _ (by decide))
  have h54 := vanish w [(2, true), (4, false), (5, false)] (hw _ (by decide))
  simp only [h1, h2, h7, h9, h10, h15, h18, h19, h25, h28, h40, h46, h51, h54, mul_zero, add_zero] at hh
  omega
end Residual418

#print axioms Residual418.vanish
#print axioms Residual418.odd_sum
#print axioms Residual418.impossible_control

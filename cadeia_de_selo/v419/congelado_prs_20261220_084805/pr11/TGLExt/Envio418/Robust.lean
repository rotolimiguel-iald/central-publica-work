import TGLExt.Envio418.Packet
set_option autoImplicit false
set_option maxHeartbeats 3500000
noncomputable section
namespace Send418
open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open Fronteira418 Basin418
open scoped ComplexOrder

/-- Only the first diagonal entry is read. The second is its complement. -/
def amount (X : State) : ℝ := (X 0 0).re

theorem common_reading (f : Formula) :
    |(3/8:ℝ) - amount (diagExpect (send f))| ≤ 1/5 := by
  have h : amount (diagExpect (send f)) = 1/4 + bias f := by
    norm_num [amount,diagExpect,send,mark,weights,Matrix.vecMulVec,Complex.mul_re]
  rw [h,abs_le]
  constructor <;> linarith [(bias_range f).1,(bias_range f).2]

theorem packed_obstruction :
    ¬ ∃ D : ℝ → Bool, ∀ f : Formula, ∀ z : ℝ,
      |z-amount (diagExpect (send f))| ≤ 1/5 → D z = decideSAT f := by
  rintro ⟨D,h⟩
  have e := (h [] _ (common_reading [])).symm.trans (h [[]] _ (common_reading [[]]))
  rw [decideSAT_da_formula_vazia,decideSAT_da_clausula_vazia] at e
  contradiction

def vector (b : Bool) (i : Fin 2) : ℂ :=
  if (i = 0 ↔ b = true) then 5/6 else 1/2

def extra (b : Bool) (i : Fin 2) : ℂ :=
  if (i = 0 ↔ b = true) then ((1/18:ℝ):ℂ) else 0

def cell (b : Bool) : State :=
  Matrix.vecMulVec (vector b) (star (vector b)) + Matrix.diagonal (extra b)

def transmit (closed b : Bool) : State :=
  if closed then diagExpect (cell b) else cell b

theorem cell_positive (b : Bool) : (cell b).PosSemidef := by
  apply (Matrix.posSemidef_vecMulVec_self_star _).add
  apply Matrix.PosSemidef.diagonal
  intro i
  change (0:ℂ) ≤ extra b i
  unfold extra
  split
  · rw [Complex.zero_le_real]
    norm_num
  · exact le_rfl

theorem cell_trace (b : Bool) : (cell b).trace = 1 := by
  cases b <;> norm_num [Matrix.trace,Fin.sum_univ_two,cell,vector,extra,map_ofNat,Matrix.vecMulVec]

theorem density (s b : Bool) :
    (transmit s b).PosSemidef ∧ (transmit s b).trace = 1 := by
  cases s
  · exact ⟨cell_positive b,cell_trace b⟩
  · exact ⟨diagExpect_posSemidef (cell_positive b),(trace_diagExpect _).trans (cell_trace b)⟩

theorem values (s b : Bool) :
    amount (transmit s b) = (if b then 3/4 else 1/4) ∧
    (transmit s b 0 1).re = (if s then 0 else 5/12) := by
  cases b <;> cases s <;>
    norm_num [amount,transmit,diagExpect,cell,vector,extra,map_ofNat,Matrix.vecMulVec,Complex.mul_re]

theorem read_bit (s b : Bool) (z : ℝ) (e : |z-amount (transmit s b)| ≤ 1/5) :
    decide ((1/2:ℝ) < z) = b := by
  rw [(values s b).1,abs_le] at e
  cases b <;> simp at e ⊢ <;> linarith

theorem read_stage (s b : Bool) (z : ℝ) (e : |z-(transmit s b 0 1).re| ≤ 1/5) :
    decide (z < (5/24:ℝ)) = s := by
  rw [(values s b).2,abs_le] at e
  cases s <;> simp at e ⊢ <;> linarith

def bits (c : Simbolo) (i : Fin 3) : Bool := decide (digit c / (2^i.val) % 2 = 1)
def restore (x : Fin 3 → Bool) : Simbolo :=
  symbol ((x 0).toNat + 2*(x 1).toNat + 4*(x 2).toNat)

theorem restore_bits (c : Simbolo) : restore (bits c) = c := by cases c <;> decide

def decode (z : Fin 3 → ℝ) := restore (fun i => decide ((1/2:ℝ) < z i))

theorem robust_symbol (c : Simbolo) (s : Bool) (z : Fin 3 → ℝ)
    (h : ∀ i, |z i - amount (transmit s (bits c i))| ≤ 1/5) : decode z = c := by
  have e : (fun i => decide ((1/2:ℝ) < z i)) = bits c :=
    funext fun i => read_bit s (bits c i) (z i) (h i)
  rw [decode,e,restore_bits]

theorem robust_tape (f : Formula) (s : Bool) (samples : List (Fin 3 → ℝ))
    (h : List.Forall₂ (fun c z => ∀ i, |z i - amount (transmit s (bits c i))| ≤ 1/5)
      (codificaSoFormula f) samples) : samples.map decode = codificaSoFormula f := by
  generalize codificaSoFormula f = w at *
  induction h with
  | nil => rfl
  | cons step _ ih => rw [List.map_cons,robust_symbol _ s _ step,ih]

end Send418

#print axioms Send418.common_reading
#print axioms Send418.packed_obstruction
#print axioms Send418.cell_positive
#print axioms Send418.cell_trace
#print axioms Send418.density
#print axioms Send418.values
#print axioms Send418.read_bit
#print axioms Send418.read_stage
#print axioms Send418.restore_bits
#print axioms Send418.robust_symbol
#print axioms Send418.robust_tape

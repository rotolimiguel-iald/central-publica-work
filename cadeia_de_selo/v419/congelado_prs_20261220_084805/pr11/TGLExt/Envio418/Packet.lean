import TGLExt.Fronteira418.PsibitFonte
set_option autoImplicit false
set_option maxHeartbeats 3000000
noncomputable section
namespace Send418
open TGLExt TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open Fronteira418 Basin418
open scoped ComplexOrder
abbrev State := Matrix (Fin 2) (Fin 2) ℂ

def digit : Simbolo → ℕ
  | .tick => 0
  | .litT => 1
  | .litF => 2
  | .fimC => 3
  | .fimF => 4
  | .sep => 5
  | .um => 6
  | .zero => 7

def symbol : ℕ → Simbolo
  | 0 => .tick
  | 1 => .litT
  | 2 => .litF
  | 3 => .fimC
  | 4 => .fimF
  | 5 => .sep
  | 6 => .um
  | _ => .zero

def pack : List Simbolo → ℕ
  | [] => 1
  | c::cs => 8*pack cs + digit c

def unpack : ℕ → ℕ → List Simbolo
  | 0, _ => []
  | fuel+1, v =>
    if v < 8 then [] else symbol (v%8) :: unpack fuel (v/8)

theorem digit_limit (c : Simbolo) : digit c < 8 := by cases c <;> decide

theorem width (cs : List Simbolo) :
    8^cs.length ≤ pack cs ∧ pack cs < 2*8^cs.length := by
  induction cs with
  | nil => decide
  | cons c cs ih =>
    rw [List.length_cons,pack,pow_succ]
    have h := digit_limit c
    omega

theorem ample (cs : List Simbolo) : cs.length < pack cs := by
  induction cs with
  | nil => decide
  | cons c cs ih => rw [List.length_cons,pack]; omega

theorem unpack_pack (cs : List Simbolo) (fuel : ℕ) (hf : cs.length ≤ fuel) :
    unpack fuel (pack cs) = cs := by
  induction cs generalizing fuel with
  | nil => cases fuel <;> rfl
  | cons c cs ih =>
    cases fuel with
    | zero => simp at hf
    | succ fuel =>
      rw [List.length_cons] at hf
      have hd := digit_limit c
      have h := ample cs
      rw [pack,unpack,if_neg (by omega),
          show (8*pack cs + digit c)%8 = digit c by omega,
          show (8*pack cs + digit c)/8 = pack cs by omega,
          show symbol (digit c) = c by cases c <;> rfl,ih fuel (by omega)]

def address (f : Formula) := pack (codificaSoFormula f)
def bias (f : Formula) : ℝ := 1 / (4*(address f:ℝ))
def weights (f : Formula) (i : Fin 2) : ℂ :=
  if i = 0 then (bias f:ℂ) else ((1/2-bias f:ℝ):ℂ)

def mark : Fin 2 → ℂ := fun _ => 1/2
def send (f : Formula) : State :=
  Matrix.vecMulVec mark (star mark) + Matrix.diagonal (weights f)

theorem address_pos (f : Formula) : 0 < address f :=
  lt_of_le_of_lt (Nat.zero_le _) (ample (codificaSoFormula f))

theorem bias_range (f : Formula) : 0 < bias f ∧ bias f ≤ 1/4 := by
  have h : 1 ≤ (address f:ℝ) := by exact_mod_cast address_pos f
  unfold bias
  exact ⟨by positivity, (div_le_div_iff₀ (by positivity) (by norm_num)).mpr (by linarith)⟩

theorem positive (f : Formula) : (send f).PosSemidef := by
  apply (Matrix.posSemidef_vecMulVec_self_star mark).add
  apply Matrix.PosSemidef.diagonal
  intro i
  change (0:ℂ) ≤ weights f i
  unfold weights
  split <;> rw [Complex.zero_le_real] <;> linarith [(bias_range f).1,(bias_range f).2]

theorem unit_trace (f : Formula) : (send f).trace = 1 := by
  simp [Matrix.trace,Fin.sum_univ_two,send,mark,weights,Matrix.vecMulVec]
  ring

theorem closed_state (f : Formula) :
    (diagExpect (send f)).PosSemidef ∧ (diagExpect (send f)).trace = 1 :=
  ⟨diagExpect_posSemidef (positive f), (trace_diagExpect _).trans (unit_trace f)⟩

theorem before (f : Formula) : send f 0 1 = 1/4 := by
  norm_num [send,mark,Matrix.vecMulVec]

theorem after (X : State) : diagExpect X 0 1 = 0 := by simp [diagExpect]

def number (X : State) : ℕ := ⌊(4*(X 0 0).re - 1)⁻¹⌋₊
def tape (X : State) : List Simbolo := unpack (number X) (number X)

theorem number_send (f : Formula) : number (send f) = address f := by
  have entry : (send f 0 0).re = 1/4 + bias f := by
    norm_num [send,mark,weights,Matrix.vecMulVec,Complex.mul_re]
  have h : 4 * (1/4 + bias f) - 1 = (address f:ℝ)⁻¹ := by
    unfold bias
    ring
  rw [number,entry,h,inv_inv,Nat.floor_natCast]

theorem tape_send (f : Formula) : tape (send f) = codificaSoFormula f := by
  rw [tape, number_send, address]
  exact unpack_pack _ _ (ample _).le

theorem tape_stays (X : State) : tape (diagExpect X) = tape X := by
  simp [tape,number,diagExpect]

theorem name_kept : Function.Injective (fun f : Formula => diagExpect (send f)) := by
  intro f g h
  have e := congrArg tape h
  simp only [tape_stays,tape_send] at e
  exact codificaSoFormula_injetiva e

theorem linear_storage (f : Formula) :
    4*address f < 2^(3*lengthIn f+3) := by
  have h := (width (codificaSoFormula f)).2
  unfold address lengthIn
  rw [pow_add,pow_mul]
  norm_num
  omega

end Send418

#print axioms Send418.digit_limit
#print axioms Send418.width
#print axioms Send418.ample
#print axioms Send418.unpack_pack
#print axioms Send418.address_pos
#print axioms Send418.bias_range
#print axioms Send418.positive
#print axioms Send418.unit_trace
#print axioms Send418.closed_state
#print axioms Send418.before
#print axioms Send418.after
#print axioms Send418.number_send
#print axioms Send418.tape_send
#print axioms Send418.tape_stays
#print axioms Send418.name_kept
#print axioms Send418.linear_storage

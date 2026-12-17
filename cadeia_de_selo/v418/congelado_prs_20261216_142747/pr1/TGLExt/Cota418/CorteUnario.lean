import TGLExt.OTetoDoCorte
import Mathlib.Data.Nat.Sqrt

/-!
# Unary input bounds for the residual reader
Each occurrence of index i pays i ticks and one literal marker on the actual
input tape. The distinct indices crossing a cut have at least triangular cost.
These bounds count distinct residuals, not TM2 transitions.
-/

set_option autoImplicit false
set_option maxHeartbeats 800000
namespace TGLExt.CorteUnario

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OTetoDoCorte
local notation "Fm" => List (List (ℕ × Bool))

/-- Remove all zero indices and decrement the rest. Keep repeated occurrences. -/
def shift : List ℕ → List ℕ
  | [] => []
  | 0 :: xs => shift xs
  | (i + 1) :: xs => i :: shift xs

theorem shift_charge (xs : List ℕ) :
    (shift xs).sum + (shift xs).length = xs.sum := by
  induction xs with
  | nil => rfl
  | cons i xs ih =>
    cases i <;> simp only [shift, List.sum_cons, List.length_cons] <;> omega

theorem shift_length (xs : List ℕ) :
    (shift xs).length ≤ xs.length ∧ (0 ∈ xs → (shift xs).length < xs.length) := by
  induction xs with
  | nil => simp [shift]
  | cons i xs ih =>
    cases i with
    | zero =>
      exact ⟨Nat.le_succ_of_le ih.1, fun _ => Nat.lt_succ_of_le ih.1⟩
    | succ i =>
      refine ⟨Nat.succ_le_succ ih.1, fun h => Nat.succ_lt_succ (ih.2 ?_)⟩
      exact (List.mem_cons.mp h).resolve_left (by omega)

theorem shift_mem (i : ℕ) (xs : List ℕ) (h : i + 1 ∈ xs) : i ∈ shift xs := by
  induction xs with
  | nil => simp at h
  | cons j xs ih =>
    cases j with
    | zero => exact ih (by simpa using h)
    | succ j =>
      simp only [List.mem_cons, Nat.succ.injEq] at h
      exact List.mem_cons.mpr (h.imp_right ih)

/-- A covering list need not be sorted or duplicate-free. -/
theorem triangular_cover (k : ℕ) (M : ℕ → Bool) (xs : List ℕ)
    (covers : ∀ i, i < k → M i = true → i ∈ xs) :
    conta M k ≤ xs.length ∧
    conta M k * (conta M k + 1) ≤ 2 * (xs.sum + xs.length) := by
  induction k generalizing M xs with
  | zero => simp [conta]
  | succ k ih =>
    obtain ⟨short, paid⟩ := ih (fun i => M (i+1)) (shift xs)
      (fun i hi hm => shift_mem i xs (covers _ (Nat.succ_lt_succ hi) hm))
    rw [shift_charge] at paid
    obtain ⟨weak, strict⟩ := shift_length xs
    rw [conta]
    cases h : M 0 with
    | false =>
      simp only [cond_false, zero_add]
      exact ⟨short.trans weak, paid.trans (by omega)⟩
    | true =>
      have bound := strict (covers 0 (Nat.succ_pos _) h)
      simp only [cond_true]
      exact ⟨by omega, by nlinarith⟩

def indices (f : Fm) := f.flatten.map Prod.fst
def inputLength (f : Fm) := (codificaSoFormula f).length

theorem input_exact (f : Fm) :
    inputLength f = (indices f).sum + (indices f).length + f.length + 2 := by
  simp only [inputLength, codificaSoFormula, comprimento_exato, indices,
    List.length_map, List.length_nil, Nat.add_zero]

theorem index_present (f : Fm) (C : List (ℕ × Bool)) (p : ℕ × Bool)
    (hc : C ∈ f) (hp : p ∈ C) : p.1 ∈ indices f :=
  List.mem_map.mpr ⟨p, List.mem_flatten.mpr ⟨C, hc, hp⟩, rfl⟩

theorem live_present (f : Fm) (k i : ℕ) (h : viva k f i = true) : i ∈ indices f := by
  unfold viva oc at h
  obtain ⟨C,hC,hp⟩ := List.any_eq_true.mp h
  obtain ⟨p,hp,he⟩ := List.any_eq_true.mp hp
  rw [← (beq_iff_eq.mp he : p.1 = i)]
  exact index_present f C p (List.mem_filter.mp hC).1 hp

/-- The triangular cost is paid by literals alone, excluding all separators. -/
theorem triangular_width (f : Fm) (k : ℕ) :
    largura f k * (largura f k + 1) + 2 * (f.length + 2) ≤ 2 * inputLength f := by
  have paid := (triangular_cover k (viva k f) (indices f)
    (fun i _ h => live_present f k i h)).2
  rw [input_exact]
  unfold largura
  omega

theorem width_sqrt (f : Fm) (k : ℕ) :
    largura f k ≤ Nat.sqrt (2 * inputLength f) := by
  apply Nat.le_sqrt.mpr
  have h := triangular_width f k
  rw [Nat.mul_add, Nat.mul_one] at h
  omega

theorem residual_clock (f : Fm) (n : ℕ) :
    relogio f n ≤ (n + 1) * (1 + 2 ^ Nat.sqrt (2 * inputLength f)) :=
  o_relogio_cabe_na_largura f _ n (fun k _ => width_sqrt f k)

theorem member_le_sum (xs : List ℕ) (i : ℕ) (h : i ∈ xs) : i ≤ xs.sum := by
  induction xs with
  | nil => simp at h
  | cons j xs ih =>
    rw [List.sum_cons]
    rcases List.mem_cons.mp h with rfl | mem
    · omega
    · exact (ih mem).trans (by omega)

theorem input_covers (f : Fm) : ∀ C ∈ f, ∀ p ∈ C, p.1 < inputLength f := by
  intro C hc p hp
  have h := member_le_sum (indices f) _ (index_present f C p hc hp)
  rw [input_exact]
  omega

/-- The tape length itself is a valid horizon, without an external variable bound. -/
theorem decision_and_clock (f : Fm) :
    decideSAT f = decide (([] : Fm) ∈ camada f (inputLength f)) ∧
    relogio f (inputLength f) ≤ (inputLength f + 1) * (1 + 2 ^ Nat.sqrt (2 * inputLength f)) :=
  ⟨o_leitor_por_camadas_le_o_sentido f _ (input_covers f), residual_clock f _⟩

end TGLExt.CorteUnario

#print axioms TGLExt.CorteUnario.shift_charge
#print axioms TGLExt.CorteUnario.shift_length
#print axioms TGLExt.CorteUnario.shift_mem
#print axioms TGLExt.CorteUnario.triangular_cover
#print axioms TGLExt.CorteUnario.input_exact
#print axioms TGLExt.CorteUnario.index_present
#print axioms TGLExt.CorteUnario.live_present
#print axioms TGLExt.CorteUnario.triangular_width
#print axioms TGLExt.CorteUnario.width_sqrt
#print axioms TGLExt.CorteUnario.residual_clock
#print axioms TGLExt.CorteUnario.member_le_sum
#print axioms TGLExt.CorteUnario.input_covers
#print axioms TGLExt.CorteUnario.decision_and_clock


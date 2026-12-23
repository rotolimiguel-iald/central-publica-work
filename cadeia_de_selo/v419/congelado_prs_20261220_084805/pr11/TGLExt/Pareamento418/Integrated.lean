import TGLExt.Pareamento418.DigitalGuard
import TGLExt.Pareamento418.Compare
set_option autoImplicit false
set_option maxHeartbeats 2500000
namespace Pair418
open TGLExt TGLExt.TraducaoTuring TGLExt.AMargemEOAcoplamento
open TGLExt.PonteCookLevin TGLExt.TetelestaiStop TGLExt.AFronteiraNaLinguaClassica
open TGLExt.APonteAoTM2 PaidCut418

-- A ceiling for the proof only. The online gate does not compare against it.
theorem integer_ceiling (n D B : ℕ) (hb : 0 < B) (hd : B < D) (A : ℕ) :
    digital n (n*D) D B A ≠ none := by
  apply digital_stops n _ D B A hb hd
  have dp : (0:ℝ) < D := by exact_mod_cast (show 0 < D by omega)
  have h : Real.log 2 ≤ 1 := by
    linarith [Real.log_le_sub_one_of_pos (show (0:ℝ) < 2 by norm_num)]
  have bp : (1:ℝ) ≤ B := by exact_mod_cast hb
  have hn : (n:ℝ)*Real.log 2 ≤ n := by
    simpa only [mul_one] using mul_le_mul_of_nonneg_left h (Nat.cast_nonneg n)
  apply lt_of_le_of_lt hn
  rw [← mul_div_assoc,lt_div_iff₀ dp]
  push_cast
  exact lt_of_lt_of_le (lt_add_one _) (le_mul_of_one_le_right (by positivity) bp)

theorem one_index {n : ℕ} (φ : CNF n) (β : ℝ) (h0 : 0 < β) (h1 : β < 1)
    (D B A : ℕ) (hb : 0 < B) (hd : B < D) (gap : (B:ℝ)/D ≤ β/2)
    (lo : razao φ (1-β) (n*D) ≤ (A:ℝ)/D)
    (hi : (A:ℝ)/D ≤ razao φ (1-β) (n*D) + β/2) :
    SAT φ ↔ D < A+B := by
  have live := integer_ceiling n D B hb hd A
  have ok := digital_correct φ β h0 h1 (n*D) D B A (by omega) gap lo hi
  by_cases yes : D < A+B
  · exact iff_of_true ((ok true (by simp [digital,yes])).mp rfl) yes
  have no : digital n (n*D) D B A = some false := by
    unfold digital at live ⊢
    rw [if_neg yes] at live ⊢
    split <;> simp_all
  exact iff_of_false (fun h => Bool.false_ne_true ((ok false no).mpr h)) yes

-- A stream of calibrated readings suffices. In particular, the stopping rule
-- never requests a deadline as input, and may finish on a negative certificate.
theorem pairing_clock (f : FormulaCrua) {β δ : ℝ}
    (h0 : 0 < β) (hh : β ≤ 1/2) (hdlt : 0 < δ)
    (D B : ℕ) (hb : 0 < B) (hd : B < D) (gap : (B:ℝ)/D ≤ β/2)
    (A : ℕ → ℕ)
    (cal : ∀ k ≤ nomesDaFita f * D, let r := razao (paraCNF f) (1-β) k
      r ≤ (A k:ℝ)/D ∧ (A k:ℝ)/D ≤ r + β/2) :
    let n := nomesDaFita f
    let φ := paraCNF f
    let test := fun k => digital n k D B (A k)
    ∃ d, IsLeast {k | test k ≠ none} d ∧ d ≤ n*D ∧
      test d = readLive (runLive f (hit f)) ∧
      (test d = some true ↔ 1 ≤ particao (custoCNF φ) (stopTime n β δ)) ∧
      (test d = some false ↔ OPontoDeContradicao.PontoDeContradicao f (hit f)) := by
  intro n φ test
  have ok : test (n*D) ≠ none := integer_ceiling n D B hb hd _
  have ex : ∃ k, test k ≠ none := ⟨_,ok⟩
  let d := Nat.find ex
  have h : test d ≠ none := Nat.find_spec ex
  have le : d ≤ n*D := Nat.find_min' ex ok
  refine ⟨d,⟨h,fun k hk => Nat.find_min' ex hk⟩,le,?_⟩
  have tp := tape_partition f h0 hh hdlt
  have agree : test d = some (decideSAT f) := by
    cases a : test d with
    | none => contradiction
    | some b =>
      have e := digital_correct φ β h0 (by linarith) d D B (A d) (by omega) gap
        (cal d le).1 (cal d le).2 b a
      have link : b = true ↔ decideSAT f = true :=
        e.trans ((stop_decides n h0 hh hdlt φ).trans tp.symm)
      cases b <;> cases z : decideSAT f <;> simp_all
  have fixed := (first_fixed f (hit f)).mpr le_rfl
  have neg := (zero_one f (hit f) fixed).2
  rw [terminal_value] at neg
  rw [agree,live_read,if_pos le_rfl]
  exact ⟨rfl,(show some (decideSAT f) = some true ↔ decideSAT f = true by simp).trans tp,neg⟩
end Pair418
#print axioms Pair418.integer_ceiling
#print axioms Pair418.one_index
#print axioms Pair418.pairing_clock

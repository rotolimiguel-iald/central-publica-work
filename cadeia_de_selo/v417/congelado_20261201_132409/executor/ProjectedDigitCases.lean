import ProjectedDigitBounds
import CompactCappedWidth

set_option autoImplicit false
namespace GoalPNP.ProjectedDigitCases

open TGLExt.PonteCookLevin ProjectedDigitBounds

/-- Each opposed pair of units costs exactly one, for every assignment. -/
def withOpposed : ℕ → FormulaCrua → FormulaCrua
  | 0, p => p
  | j+1, p => [(0,true)] :: [(0,false)] :: withOpposed j p

private def misses (lit : ℕ × Bool → Bool) (p : FormulaCrua) :=
  p.countP (fun c => !(c.any lit))

private theorem pair_count (lit : ℕ × Bool → Bool) (b : Bool)
    (atZero : ∀ sign, lit (0,sign) = (b == sign)) (p : FormulaCrua) (j : ℕ) :
    misses lit (withOpposed j p) = misses lit p + j := by
  induction j with
  | zero => rfl
  | succ j ih =>
    unfold misses at ih ⊢
    cases b <;> simp [withOpposed,atZero,ih,Nat.add_assoc]

private theorem base_count (lit : ℕ × Bool → Bool) (k : ℕ) (positive : 0 < k)
    (zero : lit (0,false) = true) (one : lit (1,true) = true) :
    misses lit (CompactCappedWidth.family k) = 0 := by
  let col (sign : Bool) := (List.range (k+1)).map (fun i => (i,sign))
  have member (i : ℕ) (sign : Bool) (hi : i < k+1) : (i,sign) ∈ col sign :=
    List.mem_map.mpr ⟨i,List.mem_range.mpr hi,rfl⟩
  have pos := List.any_eq_true.mpr ⟨(1,true),member 1 true (by omega),one⟩
  have neg := List.any_eq_true.mpr ⟨(0,false),member 0 false (by omega),zero⟩
  change [col true,col false, [(0,false)]].countP _ = 0
  simp [pos,neg,zero]

private theorem pair_minimum (lit : Bool → ℕ × Bool → Bool)
    (atz : ∀ b sign, lit b (0,sign) = (b == sign))
    (one : lit false (1,true) = true) (k j : ℕ) (positive : 0 < k) :
    let p := withOpposed j (CompactCappedWidth.family k)
    min (tally (lit false) p) (tally (lit true) p) = min 4 j := by
  have f := pair_count (lit false) false (atz false) (CompactCappedWidth.family k) j
  have t := pair_count (lit true) true (atz true) (CompactCappedWidth.family k) j
  rw [base_count _ k positive ((atz false false).trans rfl) one] at f
  change min (min 4 (misses _ _)) (min 4 (misses _ _)) = _
  rw [f,t]
  omega

theorem reads_width_family (k j : ℕ) (positive : 0 < k) :
    sample (withOpposed j (CompactCappedWidth.family k)) =
      some (CappedPeakReturn.digit (min 4 j)) := by
  have lo := pair_minimum lowerLit (fun _ _ => rfl) rfl k j positive
  have hi := pair_minimum upperLit (fun _ _ => rfl) rfl k j positive
  simp [sample,lo,hi,certify]

theorem tape_length (k j : ℕ) :
    (TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula
      (withOpposed j (CompactCappedWidth.family k))).length = (k+1)*(k+2)+6+4*j := by
  induction j with
  | zero => simpa only [withOpposed,Nat.mul_zero,Nat.add_zero] using CompactCappedWidth.tape_length k
  | succ j ih =>
    have adjoin (p : FormulaCrua) :
        (TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula ([(0,true)] :: [(0,false)] :: p)).length =
        (TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula p).length + 4 := by
      simp [TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula,TGLExt.APonteAoTM2.codificaEntrada,
        TGLExt.APonteAoTM2.codificaFormula,TGLExt.APonteAoTM2.codificaClausula,
        TGLExt.APonteAoTM2.codificaLiteral,TGLExt.APonteAoTM2.codificaBits,Nat.add_assoc]
    rw [withOpposed,adjoin,ih]
    omega

end GoalPNP.ProjectedDigitCases

#print axioms GoalPNP.ProjectedDigitCases.reads_width_family
#print axioms GoalPNP.ProjectedDigitCases.tape_length

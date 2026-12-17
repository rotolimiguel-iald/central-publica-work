import TGLExt.SpinorToSolder
import TGLExt.EmergenceTriad

/-!
Finite rigidity test for the v417 spin actions.
Inputs: the Hermitian two-level block, its three Pauli tangents, one common
bilinear reading and a normalization. No metric or cone in the premises of
the normalized uniqueness theorem. No reconstruction of an atlas is claimed.
-/
set_option autoImplicit false
set_option maxHeartbeats 2400000

namespace ThreeBoostRigidity

open Matrix TGLExt TGLExt.BoostEDissipador SpinorToSolder
noncomputable section

abbrev Form := Matrix (Fin 4) (Fin 4) ℝ

/-- Invariance under the tangent induced on the four real coordinates.
The witnessing matrix is determined by its action on the Hermitian block. -/
def Preserved (G : Form) (A : M2) : Prop :=
  ∃ X : Form, (∀ v : Four, tangent A (embed v) = embed (X *ᵥ v)) ∧ InSOEta G X

def Common (G : Form) : Prop :=
  Preserved G Kx ∧ Preserved G Ky ∧ Preserved G Kz

theorem transport (G : Form) (i : Fin 6) :
    Preserved G (spinAxis i) ↔ InSOEta G (solderAxis i) := by
  constructor
  · rintro ⟨X, hx, inv⟩
    have eq : X = solderAxis i := by
      apply Matrix.ext_iff_mulVec.mpr
      intro v
      apply embed_injective
      exact (hx v).symm.trans (six_axes i v)
    exact eq ▸ inv
  · exact fun inv => ⟨solderAxis i, six_axes i, inv⟩

theorem common_iff (G : Form) :
    Common G ↔ InSOEta G K1 ∧ InSOEta G K2 ∧ InSOEta G K3 :=
  and_congr (transport G 0) (and_congr (transport G 1) (transport G 2))

/-- Symmetry is itself a consequence. No nondegeneracy assumption is used. -/
theorem rigidity (G : Form) (h : Common G) : G = G 0 0 • eta4 := by
  obtain ⟨hx, hy, hz⟩ := (common_iff G).mp h
  have entry (X : Form) (inv : InSOEta G X) (i j : Fin 4) :
      (Xᵀ * G + G * X) i j = 0 := congrArg (fun M : Form => M i j) inv
  have d1 := entry K1 hx 0 1
  have d2 := entry K2 hy 0 2
  have d3 := entry K3 hz 0 3
  have a01 := entry K2 hy 2 1
  have a02 := entry K1 hx 1 2
  have a03 := entry K1 hx 1 3
  have a10 := entry K2 hy 1 2
  have a20 := entry K1 hx 2 1
  have a30 := entry K1 hx 3 1
  have a12 := entry K1 hx 0 2
  have a13 := entry K1 hx 0 3
  have a21 := entry K1 hx 2 0
  have a31 := entry K1 hx 3 0
  have a23 := entry K2 hy 0 3
  have a32 := entry K2 hy 3 0
  simp [K1, K2, K3, Matrix.mul_apply, Fin.sum_univ_four] at
    d1 d2 d3 a01 a02 a03 a10 a20 a30 a12 a13 a21 a31 a23 a32
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [eta4, Matrix.diagonal_apply, a01, a02, a03, a10, a20, a30,
      a12, a13, a21, a31, a23, a32] <;> linarith

theorem normalized_unique : ∃! G : Form, Common G ∧ G 0 0 = 1 := by
  refine ⟨eta4, ⟨(common_iff eta4).mpr ?_, by simp [eta4]⟩, ?_⟩
  · exact ⟨generators_in_so13.1, generators_in_so13.2.1, generators_in_so13.2.2.1⟩
  · rintro G ⟨inv, norm⟩
    simpa only [norm, one_smul] using rigidity G inv

theorem positive_scale (G : Form) (h : Common G) (pos : 0 < G 0 0) :
    LorentzByCongruence G := by
  let c := Real.sqrt (G 0 0)
  have hc : 0 < c := Real.sqrt_pos.mpr pos
  have hc2 : c * c = G 0 0 := Real.mul_self_sqrt pos.le
  refine ⟨c • (1 : Form), ?_, ?_⟩
  · simp [Matrix.det_smul, isUnit_iff_ne_zero, hc.ne']
  · rw [Matrix.transpose_smul, Matrix.transpose_one, smul_mul_assoc, one_mul,
        mul_smul_comm, mul_one, smul_smul, hc2]
    exact rigidity G h

theorem on_any_coframe (G e : Form) (h : Common G) (pos : 0 < G 0 0) (he : IsUnit e.det) :
    LorentzByCongruence (eᵀ * G * e) :=
  lorentzByCongruence_congruent G e (positive_scale G h pos) he

/-- Two axes still admit the split form. The third removes that ambiguity. -/
def split : Form := Matrix.diagonal ![1,-1,-1,1]

theorem two_axes_allow_split :
    split 0 0 = 1 ∧ Preserved split Kx ∧ Preserved split Ky ∧
    ¬ Preserved split Kz ∧ split.det = 1 := by
  refine ⟨by simp [split], (transport split 0).mpr ?_, (transport split 1).mpr ?_, ?_, ?_⟩
  · change InSOEta split K1
    unfold InSOEta
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [K1, split, Matrix.mul_apply, Fin.sum_univ_four, Matrix.diagonal_apply]
  · change InSOEta split K2
    unfold InSOEta
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [K2, split, Matrix.mul_apply, Fin.sum_univ_four, Matrix.diagonal_apply]
  · intro hz
    have inv : InSOEta split K3 := (transport split 2).mp hz
    have h := congrArg (fun M : Form => M 0 3) (show K3ᵀ * split + split * K3 = 0 from inv)
    norm_num [K3, split, Matrix.mul_apply, Fin.sum_univ_four, Matrix.diagonal_apply] at h
  · simp [split, Matrix.det_diagonal, Fin.prod_univ_four]

end
end ThreeBoostRigidity

#print axioms ThreeBoostRigidity.transport
#print axioms ThreeBoostRigidity.common_iff
#print axioms ThreeBoostRigidity.rigidity
#print axioms ThreeBoostRigidity.normalized_unique
#print axioms ThreeBoostRigidity.positive_scale
#print axioms ThreeBoostRigidity.on_any_coframe
#print axioms ThreeBoostRigidity.two_axes_allow_split

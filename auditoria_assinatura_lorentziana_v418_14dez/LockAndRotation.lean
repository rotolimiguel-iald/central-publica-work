import ThreeBoostRigidity

/-!
One trace-free lock and one oblique rotation.
An independent conditional reduction on the same Hermitian block as v417.
The oblique generator is explicit so that one can test its provenance separately.
-/
set_option autoImplicit false
set_option maxHeartbeats 2400000

namespace ThreeBoostRigidity
open Matrix TGLExt TGLExt.BoostEDissipador SpinorToSolder
open ChatgptAudit.Observable035
noncomputable section

/-- Remove the scalar term of the no-jump generator at nomeZ. -/
def lockPart : M2 := -(1 - nomeZ) + (1 / 2 : ℂ) • (1 : M2)

theorem lockPart_eq : lockPart = Kz := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [lockPart, nomeZ, Kz, pauliZMatrix, Matrix.one_apply]

theorem oblique_iff (G : Form) :
    Preserved G (Jx + Jz) ↔ InSOEta G (J1 + J3) := by
  have action (v : Four) : tangent (Jx + Jz) (embed v) = embed ((J1 + J3) *ᵥ v) := by
    simpa [spin, lorentzRep] using
      all_generators ![0,0,0,1,0,1] v
  constructor
  · rintro ⟨X, hx, inv⟩
    have eq : X = J1 + J3 := by
      apply Matrix.ext_iff_mulVec.mpr
      intro v
      exact embed_injective ((hx v).symm.trans (action v))
    rw [← eq]
    exact inv
  · exact fun inv => ⟨_, action, inv⟩

theorem invariant_add {G X Y : Form} (hX : InSOEta G X) (hY : InSOEta G Y) :
    InSOEta G (X + Y) := by
  unfold InSOEta at *
  rw [Matrix.transpose_add, add_mul, mul_add, add_add_add_comm, hX, hY, add_zero]

theorem first_bracket : K3 * (J1 + J3) - (J1 + J3) * K3 = K2 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [K3, J1, J3, K2, Matrix.mul_apply, Fin.sum_univ_four]

theorem second_bracket : K2 * (J1 + J3) - (J1 + J3) * K2 + K3 = K1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [K1, K3, J1, J3, K2, Matrix.mul_apply, Fin.sum_univ_four]

theorem lock_rotation_generate (G : Form) (lock : Preserved G lockPart)
    (rot : Preserved G (Jx + Jz)) : Common G := by
  rw [lockPart_eq] at lock
  have hz : InSOEta G K3 := (transport G 2).mp lock
  have hr := (oblique_iff G).mp rot
  have hy := bracket_in_so_eta hz hr
  rw [first_bracket] at hy
  have hx := invariant_add (bracket_in_so_eta hy hr) hz
  rw [second_bracket] at hx
  exact (common_iff G).mpr ⟨hx,hy,hz⟩

theorem lock_rotation_unique :
    ∃! G : Form, Preserved G lockPart ∧ Preserved G (Jx + Jz) ∧ G 0 0 = 1 := by
  refine ⟨eta4, ⟨?_, ?_, by simp [eta4]⟩, ?_⟩
  · rw [lockPart_eq]
    exact (transport eta4 2).mpr generators_in_so13.2.2.1
  · exact (oblique_iff eta4).mpr
      (invariant_add generators_in_so13.2.2.2.1 generators_in_so13.2.2.2.2.2)
  · rintro G ⟨lock, rot, h⟩
    simpa only [h, one_smul] using rigidity G (lock_rotation_generate G lock rot)

theorem lock_rotation_signature (G : Form) (lock : Preserved G lockPart)
    (rot : Preserved G (Jx + Jz)) (pos : 0 < G 0 0) : LorentzByCongruence G :=
  positive_scale G (lock_rotation_generate G lock rot) pos

/-- With a coaxial rotation there are normalized invariant forms with
opposite signs on the transverse plane. -/
def oppositePlane : Form := Matrix.diagonal ![1,1,1,-1]

theorem axial_control :
    Preserved oppositePlane lockPart ∧ Preserved oppositePlane Jz ∧
    oppositePlane 0 0 = 1 ∧ oppositePlane ≠ eta4 := by
  rw [lockPart_eq]
  refine ⟨(transport oppositePlane 2).mpr ?_, (transport oppositePlane 5).mpr ?_,
    by simp [oppositePlane], ?_⟩
  · change InSOEta oppositePlane K3
    unfold InSOEta
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [K3, oppositePlane, Matrix.mul_apply, Fin.sum_univ_four, Matrix.diagonal_apply]
  · change InSOEta oppositePlane J3
    unfold InSOEta
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [J3, oppositePlane, Matrix.mul_apply, Fin.sum_univ_four, Matrix.diagonal_apply]
  · intro he
    have hh := congrArg (fun M : Form => M 1 1) he
    norm_num [oppositePlane, eta4] at hh

end
end ThreeBoostRigidity

#print axioms ThreeBoostRigidity.lockPart_eq
#print axioms ThreeBoostRigidity.oblique_iff
#print axioms ThreeBoostRigidity.invariant_add
#print axioms ThreeBoostRigidity.first_bracket
#print axioms ThreeBoostRigidity.second_bracket
#print axioms ThreeBoostRigidity.lock_rotation_generate
#print axioms ThreeBoostRigidity.lock_rotation_unique
#print axioms ThreeBoostRigidity.lock_rotation_signature
#print axioms ThreeBoostRigidity.axial_control

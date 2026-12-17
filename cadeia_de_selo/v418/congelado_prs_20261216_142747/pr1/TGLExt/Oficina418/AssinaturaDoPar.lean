import TGLExt.SpinorToSolder
import TGLExt.EmergenceTriad

/-!
Finite rigidity test for the v417 spin actions.
Inputs: the Hermitian two-level block, its three Pauli tangents, one common
bilinear reading and a normalization. No prescribed metric or null cone in the premises of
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
  simp only [Matrix.add_apply, Matrix.mul_apply, Fin.sum_univ_four, Matrix.transpose_apply] at d1 d2 d3 a01 a02 a03 a10 a20 a30 a12 a13 a21 a31 a23 a32
  simp [K1, K2, K3, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three] at d1 d2 d3 a01 a02 a03 a10 a20 a30 a12 a13 a21 a31 a23 a32
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [eta4, a01, a02, a03, a10, a20, a30,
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
  · simp [isUnit_iff_ne_zero, hc.ne']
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
      simp [K1, split, Matrix.mul_apply, Matrix.diagonal_apply]
  · change InSOEta split K2
    unfold InSOEta
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [K2, split, Matrix.mul_apply, Matrix.diagonal_apply]
  · intro hz
    have inv : InSOEta split K3 := (transport split 2).mp hz
    have h := congrArg (fun M : Form => M 0 3) (show K3ᵀ * split + split * K3 = 0 from inv)
    simp only [Matrix.add_apply, Matrix.mul_apply, Fin.sum_univ_four, Matrix.transpose_apply] at h
    simp [K3, split, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two,
      Matrix.cons_val_three, Fin.isValue] at h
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
      simp [K3, oppositePlane, Matrix.mul_apply, Matrix.diagonal_apply]
  · change InSOEta oppositePlane J3
    unfold InSOEta
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [J3, oppositePlane, Matrix.mul_apply, Matrix.diagonal_apply]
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


/-!
Signature up to global sign from coaxial actions. The unknown form is real,
symmetric and nondegenerate. No spatial sign or preferred time axis is supplied.
-/
set_option autoImplicit false
set_option maxHeartbeats 2400000

namespace ThreeBoostRigidity
open Matrix TGLExt TGLExt.BoostEDissipador SpinorToSolder
noncomputable section

def family (a b : ℝ) : Form := Matrix.diagonal ![a,b,b,-a]

theorem axial_normal_form (G : Form) (sym : Gᵀ = G)
    (lock : Preserved G lockPart) (rot : Preserved G Jz) :
    G = family (G 0 0) (G 1 1) := by
  rw [lockPart_eq] at lock
  have hz : InSOEta G K3 := (transport G 2).mp lock
  have hr : InSOEta G J3 := (transport G 5).mp rot
  have entry (X : Form) (inv : InSOEta G X) (i j : Fin 4) :
      (Xᵀ * G + G * X) i j = 0 := congrArg (fun M : Form => M i j) inv
  have swap (i j : Fin 4) : G j i = G i j :=
    congrArg (fun M : Form => M i j) sym
  have h03 := entry K3 hz 0 0
  have h33 := entry K3 hz 0 3
  have h01 := entry K3 hz 3 1
  have h02 := entry K3 hz 3 2
  have h31 := entry K3 hz 0 1
  have h32 := entry K3 hz 0 2
  have h12 := entry J3 hr 1 1
  have h22 := entry J3 hr 1 2
  simp only [Matrix.add_apply, Matrix.mul_apply, Fin.sum_univ_four, Matrix.transpose_apply] at h03 h33 h01 h02 h31 h32 h12 h22
  simp [K3, J3, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three] at h03 h33 h01 h02 h31 h32 h12 h22
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [family] <;>
    linarith [swap 0 1, swap 0 2, swap 0 3, swap 1 2, swap 1 3, swap 2 3]

theorem family_det (a b : ℝ) : (family a b).det = -(a*b)^2 := by
  simp [family, Matrix.det_diagonal, Fin.prod_univ_four]
  ring

theorem signature_from_factor (G E : Form) (nd : G.det ≠ 0)
    (he : G = Eᵀ * eta4 * E) : LorentzByCongruence G := by
  refine ⟨E, isUnit_iff_ne_zero.mpr ?_, he⟩
  intro h
  apply nd
  rw [he, Matrix.det_mul, h, mul_zero]

theorem transverse_negative {a b : ℝ} (ha : 0 < a) (hb : b < 0) :
    LorentzByCongruence (family a b) := by
  let x := Real.sqrt a
  let y := Real.sqrt (-b)
  have hx : x * x = a := Real.mul_self_sqrt ha.le
  have hy : y * y = -b := Real.mul_self_sqrt (by linarith)
  refine signature_from_factor _ (Matrix.diagonal ![x,y,y,x]) ?_ ?_
  · simp [family_det, ha.ne', hb.ne]
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [family, eta4, Matrix.diagonal_apply, Matrix.mul_apply] <;>
      nlinarith

theorem transverse_positive {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    LorentzByCongruence (-(family a b)) := by
  let x := Real.sqrt a
  let y := Real.sqrt b
  have hx : x * x = a := Real.mul_self_sqrt ha.le
  have hy : y * y = b := Real.mul_self_sqrt hb.le
  let E : Form := !![0,0,0,x; 0,y,0,0; 0,0,y,0; x,0,0,0]
  refine signature_from_factor _ E ?_ ?_
  · simp [Matrix.det_neg, family_det, ha.ne', hb.ne']
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [E, family, eta4, Matrix.diagonal_apply, Matrix.mul_apply, Matrix.transpose_apply,
        Fin.sum_univ_four] <;> nlinarith

theorem family_neg (a b : ℝ) : family (-a) (-b) = -(family a b) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [family]

theorem axial_signature (G : Form) (sym : Gᵀ = G) (nd : G.det ≠ 0)
    (lock : Preserved G lockPart) (rot : Preserved G Jz) :
    LorentzByCongruence G ∨ LorentzByCongruence (-G) := by
  have h := axial_normal_form G sym lock rot
  rw [h] at nd ⊢
  rw [family_det] at nd
  have ha : G 0 0 ≠ 0 := fun e => nd (by rw [e]; norm_num)
  have hb : G 1 1 ≠ 0 := fun e => nd (by rw [e]; norm_num)
  rcases lt_or_gt_of_ne ha with ha | ha <;> rcases lt_or_gt_of_ne hb with hb | hb
  · left
    have hh := transverse_positive (neg_pos.mpr ha) (neg_pos.mpr hb)
    rwa [family_neg, neg_neg] at hh
  · right
    rw [← family_neg]
    exact transverse_negative (neg_pos.mpr ha) (neg_neg_of_pos hb)
  · exact Or.inl (transverse_negative ha hb)
  · exact Or.inr (transverse_positive ha hb)

end
end ThreeBoostRigidity

#print axioms ThreeBoostRigidity.axial_normal_form
#print axioms ThreeBoostRigidity.family_det
#print axioms ThreeBoostRigidity.signature_from_factor
#print axioms ThreeBoostRigidity.transverse_negative
#print axioms ThreeBoostRigidity.transverse_positive
#print axioms ThreeBoostRigidity.family_neg
#print axioms ThreeBoostRigidity.axial_signature

namespace ThreeBoostRigidity
open Matrix TGLExt TGLExt.BoostEDissipador SpinorToSolder

/-- The second action uses the phase of the same generator.
It is a separate invariance requirement on real forms. -/
theorem same_lock_signature (G : Form) (sym : Gᵀ = G) (nd : G.det ≠ 0)
    (realAction : Preserved G lockPart)
    (phaseAction : Preserved G ((-Complex.I) • lockPart)) :
    LorentzByCongruence G ∨ LorentzByCongruence (-G) := by
  rw [lockPart_eq, ← a_rotacao_e_menos_i_vezes_o_boost.2.2] at phaseAction
  exact axial_signature G sym nd realAction phaseAction

end ThreeBoostRigidity

#print axioms ThreeBoostRigidity.same_lock_signature

namespace ThreeBoostRigidity
open Matrix TGLExt TGLExt.BoostEDissipador SpinorToSolder
noncomputable section

theorem family_reading (a b : ℝ) (v : Four) :
    ChatgptAudit.tensorQuad (family a b) v =
      a * (v 0 ^ 2 - v 3 ^ 2) + b * (v 1 ^ 2 + v 2 ^ 2) := by
  simp [ChatgptAudit.tensorQuad, family, Matrix.mulVec, dotProduct, Fin.sum_univ_four,
    Matrix.diagonal_apply]
  ring

/-- One singular transverse ray suffices. No nondegeneracy is assumed. -/
theorem one_ray_rigidity (G : Form) (sym : Gᵀ = G)
    (lock : Preserved G lockPart) (rot : Preserved G Jz)
    (v : Four) (pure : (embed v).det = 0)
    (offAxis : v 1 ^ 2 + v 2 ^ 2 ≠ 0) (null : ChatgptAudit.tensorQuad G v = 0) :
    G = G 0 0 • eta4 := by
  have h := axial_normal_form G sym lock rot
  rw [h, family_reading] at null
  rw [embed, a_forma_de_minkowski_e_o_determinante] at pure
  have hv : v 0 ^ 2 - v 1 ^ 2 - v 2 ^ 2 - v 3 ^ 2 = 0 := by exact_mod_cast pure
  have prod : (G 0 0 + G 1 1) * (v 1 ^ 2 + v 2 ^ 2) = 0 := by
    linear_combination null - (G 0 0) * hv
  have eq : G 1 1 = -(G 0 0) := by linarith [(mul_eq_zero.mp prod).resolve_right offAxis]
  refine h.trans ?_
  rw [eq]
  ext i j
  fin_cases i <;> fin_cases j <;> simp [family, eta4]

theorem one_ray_signature (G : Form) (sym : Gᵀ = G)
    (lock : Preserved G lockPart) (rot : Preserved G Jz) (pos : 0 < G 0 0)
    (v : Four) (pure : (embed v).det = 0)
    (offAxis : v 1 ^ 2 + v 2 ^ 2 ≠ 0) (null : ChatgptAudit.tensorQuad G v = 0) :
    LorentzByCongruence G := by
  have eq := one_ray_rigidity G sym lock rot v pure offAxis null
  let c := Real.sqrt (G 0 0)
  have hc : 0 < c := Real.sqrt_pos.mpr pos
  have hc2 : c * c = G 0 0 := Real.mul_self_sqrt pos.le
  refine ⟨c • (1 : Form), ?_, ?_⟩
  · simp [isUnit_iff_ne_zero, hc.ne']
  · rw [Matrix.transpose_smul, Matrix.transpose_one, smul_mul_assoc, one_mul,
        mul_smul_comm, mul_one, smul_smul, hc2]
    exact eq

end
end ThreeBoostRigidity

#print axioms ThreeBoostRigidity.family_reading
#print axioms ThreeBoostRigidity.one_ray_rigidity
#print axioms ThreeBoostRigidity.one_ray_signature

namespace ThreeBoostRigidity
open Matrix TGLExt TGLExt.BoostEDissipador SpinorToSolder
noncomputable section

/-- Two trace-one projectors in the *same* reading. -/
def axisRay : Four := ![1/2,0,0,1/2]
def balancedRay : Four := ![1/2,1/2,0,0]

theorem axis_is_name : embed axisRay = nomeZ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [axisRay, embed, herm4, nomeZ, Matrix.cons_val_two, Matrix.cons_val_three,
      Matrix.vecHead, Matrix.vecTail]

theorem balanced_is_projector :
    embed balancedRay = !![(1/2:ℂ),1/2;1/2,1/2] ∧
    (embed balancedRay)ᴴ = embed balancedRay ∧
    embed balancedRay * embed balancedRay = embed balancedRay ∧
    (embed balancedRay).trace = 1 := by
  have e : embed balancedRay = !![(1/2:ℂ),1/2;1/2,1/2] := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      norm_num [balancedRay, embed, herm4, Matrix.cons_val_two, Matrix.cons_val_three,
        Matrix.vecHead, Matrix.vecTail]
  refine ⟨e, ?_, ?_, ?_⟩
  · rw [e]
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [Matrix.conjTranspose_apply]
  · rw [e]
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [Matrix.mul_apply, Fin.sum_univ_two]
  · rw [e]
    norm_num [Matrix.trace, Fin.sum_univ_two]

/-- Equal readings, with no numerical value assigned to either projector. -/
def EqualReadings (G : Form) : Prop :=
  ChatgptAudit.tensorQuad G axisRay = ChatgptAudit.tensorQuad G balancedRay

theorem family_readings (a b : ℝ) :
    ChatgptAudit.tensorQuad (family a b) axisRay = 0 ∧
    ChatgptAudit.tensorQuad (family a b) balancedRay = (a+b)/4 := by
  rw [family_reading, family_reading]
  norm_num [axisRay, balancedRay, Matrix.cons_val_two, Matrix.cons_val_three,
    Matrix.vecHead, Matrix.vecTail]
  ring

theorem equal_readings_iff (G : Form) (sym : Gᵀ = G)
    (lock : Preserved G lockPart) (rot : Preserved G Jz) :
    EqualReadings G ↔ G = G 0 0 • eta4 := by
  have hf := axial_normal_form G sym lock rot
  have hr := family_readings (G 0 0) (G 1 1)
  rw [← hf] at hr
  unfold EqualReadings
  rw [hr.1, hr.2]
  constructor
  · intro h
    have hb : G 1 1 = -(G 0 0) := by linarith
    refine hf.trans ?_
    rw [hb]
    ext i j
    fin_cases i <;> fin_cases j <;> simp [family, eta4]
  · intro h
    have hb := congrArg (fun M : Form => M 1 1) h
    simp [eta4] at hb
    linarith

/-- This direction has neither a prescribed metric nor nondegeneracy as input. -/
theorem same_lock_equal_readings (G : Form) (sym : Gᵀ = G)
    (realAction : Preserved G lockPart)
    (phaseAction : Preserved G ((-Complex.I) • lockPart))
    (eq : EqualReadings G) (pos : 0 < G 0 0) :
    LorentzByCongruence G ∧ G = G 0 0 • eta4 := by
  rw [lockPart_eq, ← a_rotacao_e_menos_i_vezes_o_boost.2.2] at phaseAction
  have h := (equal_readings_iff G sym realAction phaseAction).mp eq
  have hb := congrArg (fun M : Form => M 1 1) h
  simp [eta4] at hb
  refine ⟨?_, h⟩
  rw [axial_normal_form G sym realAction phaseAction]
  exact transverse_negative pos (by linarith)

end
end ThreeBoostRigidity

#print axioms ThreeBoostRigidity.axis_is_name
#print axioms ThreeBoostRigidity.balanced_is_projector
#print axioms ThreeBoostRigidity.family_readings
#print axioms ThreeBoostRigidity.equal_readings_iff
#print axioms ThreeBoostRigidity.same_lock_equal_readings

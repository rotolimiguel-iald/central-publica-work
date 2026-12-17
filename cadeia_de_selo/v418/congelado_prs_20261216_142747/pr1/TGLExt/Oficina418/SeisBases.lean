import TGLExt.Oficina418.PonteEstrela
/-!
Six binary measurements: use both outcomes on three axes and one
outcome on three mixed axes. Together with I these ten scalar tests
already determine all coefficients of a symmetric real quadratic.
-/
set_option autoImplicit false
set_option maxHeartbeats 3600000
namespace SixBases418
open Matrix TGLExt TGLExt.BoostEDissipador SpinorToSolder
open ChatgptAudit ThreeBoostRigidity StarLift418 PairLaw418
noncomputable section

def ray (x y z : ℝ) : Four := ![1/2,x/2,y/2,z/2]

def Ten (G : Form) : Prop :=
  tensorQuad G (Pi.single 0 1) = 1 ∧
  tensorQuad G (ray 1 0 0) = 0 ∧
  tensorQuad G (ray (-1) 0 0) = 0 ∧
  tensorQuad G (ray 0 1 0) = 0 ∧
  tensorQuad G (ray 0 (-1) 0) = 0 ∧
  tensorQuad G (ray 0 0 1) = 0 ∧
  tensorQuad G (ray 0 0 (-1)) = 0 ∧
  tensorQuad G (ray (3/5) (4/5) 0) = 0 ∧
  tensorQuad G (ray (3/5) 0 (4/5)) = 0 ∧
  tensorQuad G (ray 0 (3/5) (4/5)) = 0

theorem outputs_opposite (x y z : ℝ) : embed (ray (-x) (-y) (-z)) = 1 - embed (ray x y z) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [ray,embed,herm4,Matrix.cons_val_two,Matrix.cons_val_three,Matrix.vecHead,Matrix.vecTail] <;>
    ring

theorem six_projectors : ∀ v ∈ [ray 1 0 0, ray 0 1 0, ray 0 0 1, ray (3/5) (4/5) 0, ray (3/5) 0 (4/5), ray 0 (3/5) (4/5)],
    (embed v)ᴴ = embed v ∧ (embed v).trace = 1 ∧ embed v * embed v = embed v := by
  intro v hv
  have ht : (embed v).trace = 1 := by
    rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl|rfl|rfl|rfl|rfl|rfl <;> norm_num [ray]
  have hd : (embed v).det = 0 := by
    rw [embed, a_forma_de_minkowski_e_o_determinante]
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl|rfl|rfl|rfl|rfl|rfl <;>
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]
  refine ⟨embed_is_hermitian v,ht,?_⟩
  have eq := joint_is_scalar (embed v)
  rw [opposite_of_atom _ ht, mul_sub, mul_one, hd, zero_smul] at eq
  exact (sub_eq_zero.mp eq).symm

theorem star_implies_ten (G : Form) (h : SpectralStar G) : Ten G := by
  unfold Ten
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩
  · rw [tensorQuad_single,unit_reading G h]
  · apply normalized_singular_is_atom G h
    · rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
      norm_num [ray]
    · rw [embed, a_forma_de_minkowski_e_o_determinante]
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]
  · apply normalized_singular_is_atom G h
    · rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
      norm_num [ray]
    · rw [embed, a_forma_de_minkowski_e_o_determinante]
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]
  · apply normalized_singular_is_atom G h
    · rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
      norm_num [ray]
    · rw [embed, a_forma_de_minkowski_e_o_determinante]
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]
  · apply normalized_singular_is_atom G h
    · rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
      norm_num [ray]
    · rw [embed, a_forma_de_minkowski_e_o_determinante]
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]
  · apply normalized_singular_is_atom G h
    · rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
      norm_num [ray]
    · rw [embed, a_forma_de_minkowski_e_o_determinante]
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]
  · apply normalized_singular_is_atom G h
    · rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
      norm_num [ray]
    · rw [embed, a_forma_de_minkowski_e_o_determinante]
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]
  · apply normalized_singular_is_atom G h
    · rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
      norm_num [ray]
    · rw [embed, a_forma_de_minkowski_e_o_determinante]
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]
  · apply normalized_singular_is_atom G h
    · rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
      norm_num [ray]
    · rw [embed, a_forma_de_minkowski_e_o_determinante]
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]
  · apply normalized_singular_is_atom G h
    · rw [embed_eq_existing, ChatgptAudit.Cone039.hermitian_trace]
      norm_num [ray]
    · rw [embed, a_forma_de_minkowski_e_o_determinante]
      norm_num [ray, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three]

/-- No null cone theorem is needed for the finite criterion. -/
theorem ten_force_tensor (G : Form) (sym : Gᵀ = G) (tests : Ten G) : G = eta4 := by
  obtain ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9⟩ := tests
  rw [tensorQuad_single] at h0
  simp only [ray,tensorQuad_components G sym,symmetricForm4] at h1 h2 h3 h4 h5 h6 h7 h8 h9
  have t1 : G 0 1 = 0 := by linarith only [h1,h2]
  have t2 : G 0 2 = 0 := by linarith only [h3,h4]
  have t3 : G 0 3 = 0 := by linarith only [h5,h6]
  have x : G 1 1 = -1 := by linarith only [h0,h1,h2]
  have y : G 2 2 = -1 := by linarith only [h0,h3,h4]
  have z : G 3 3 = -1 := by linarith only [h0,h5,h6]
  have xy : G 1 2 = 0 := by linarith only [h0,h7,t1,t2,x,y]
  have xz : G 1 3 = 0 := by linarith only [h0,h8,t1,t3,x,z]
  have yz : G 2 3 = 0 := by linarith only [h0,h9,t2,t3,y,z]
  apply symmetric_tensor_ext sym eta4_symm
  intro v
  have hv : v = ![v 0,v 1,v 2,v 3] := by funext i; fin_cases i <;> rfl
  rw [hv,tensorQuad_components G sym,tensorQuad_eta]
  simp only [symmetricForm4,h0,x,y,z,t1,t2,t3,xy,xz,yz]
  ring

theorem finite_criterion (G : Form) (sym : Gᵀ = G) : SpectralStar G ↔ Ten G := by
  refine ⟨star_implies_ten G,fun tests => ?_⟩
  have h := realizes_star nomeZ (by simp [nomeZ,Matrix.trace,Fin.sum_univ_two])
  rw [polarization_result nomeZ (by simp [nomeZ,Matrix.trace,Fin.sum_univ_two])] at h
  rwa [ten_force_tensor G sym tests]

end
end SixBases418

#print axioms SixBases418.outputs_opposite
#print axioms SixBases418.six_projectors
#print axioms SixBases418.star_implies_ten
#print axioms SixBases418.ten_force_tensor
#print axioms SixBases418.finite_criterion

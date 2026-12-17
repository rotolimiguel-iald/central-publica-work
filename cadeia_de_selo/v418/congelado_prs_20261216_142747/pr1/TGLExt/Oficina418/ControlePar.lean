import TGLExt.Oficina418.PonteEstrela
import TGLExt.SoCaiOQueEForcado
import TGLExt.ONomeProprio

/-!
Compare agreement on the preferred axis with agreement on every binary context.
One fixed truth table does not determine a quadratic extension to the other
directions, even with a normalized, symmetric and nondegenerate form.
-/
set_option autoImplicit false
set_option maxHeartbeats 2600000
namespace Controls418
open Matrix TGLExt TGLExt.APonteAoTM2 TGLExt.AEstrela TGLExt.BoostEDissipador
open TGLExt.SoCaiOQueEForcado TGLExt.ONomeProprio TGLExt.OSeparadorDoGrafo
open TGLExt.OSentidoConstroiONome TGLExt.AFronteiraNaLinguaClassica
open SpinorToSolder ChatgptAudit ChatgptAudit.Cone039 ThreeBoostRigidity PairLaw418 StarLift418
noncomputable section

/-- A reading of one identifies two admissible sides; neither is forced. -/
theorem joint_one_has_no_forced_letter (G : Form) (P : M2) (h : Across G P)
    (f : StarLift418.Formula) (w : List Bool)
    (one : tensorQuad G (matrixCoordinates (test P f w)) = 1) (b : Bool) :
    ¬ forcada b (estrela f) := by
  rw [h f w] at one
  apply na_estrela_com_nome_nada_e_forcado
  refine ⟨w, ?_⟩
  cases hval : verificaNaFita (estrela f) w
  · simp [hval,StarLift418.bit] at one
  · rfl

/-- A redundant disjunctive clause before a joint test leaves existence intact. -/
theorem redundant_clause (f : StarLift418.Formula) :
    satisfazivel ([(0,true),(0,false)] :: estrela f) ↔ satisfazivel (estrela f) :=
  o_nome_que_so_diz_nome_sai _ _ (by simp) (by simp)

/-- A single selected literal is not the conjunction with its opposite. -/
theorem selected_and_joint_differ :
    verificaNaFita [[(0,true)]] [true] = true ∧
    verificaNaFita (estrela [[(0,true)]]) [true] = false := by
  rw [ler_a_estrela]
  exact ⟨rfl,rfl⟩

def counter : Form := !![1,0,0,0; 0,1,0,1; 0,0,2,0; 0,1,0,-1]

theorem counter_symmetric : counterᵀ = counter := by
  ext i j
  fin_cases i <;> fin_cases j <;> rfl

theorem counter_value (v : Four) : tensorQuad counter v =
    v 0 ^ 2 + v 1 ^ 2 + 2 * v 2 ^ 2 - v 3 ^ 2 + 2 * v 1 * v 3 := by
  simp [counter,tensorQuad,Matrix.mulVec,dotProduct,Fin.sum_univ_four]
  ring

theorem counter_inverts (v : Four) :
    tensorQuad counter ![v 0,-v 1,-v 2,-v 3] = tensorQuad counter v := by
  rw [counter_value, counter_value]
  simp [Matrix.cons_val_two, Matrix.cons_val_three, Matrix.vecHead, Matrix.vecTail]

theorem counter_table (a b : Bool) :
    tensorQuad counter (matrixCoordinates (event nomeZ a b)) = StarLift418.bit (a && b) := by
  rw [counter_value]
  cases a <;> cases b <;>
    norm_num [matrixCoordinates, event, nomeZ, StarLift418.bit, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.vecHead, Matrix.vecTail, Matrix.one_apply]

theorem counter_exact_on_axis : Across counter nomeZ := by
  intro f w
  rw [ler_a_estrela, test, counter_table]

theorem counter_fails_equal : ¬ EqualReadings counter := by
  intro h
  unfold EqualReadings at h
  rw [counter_value, counter_value] at h
  norm_num [axisRay,balancedRay, Matrix.cons_val_two, Matrix.cons_val_three,
     Matrix.vecHead, Matrix.vecTail] at h

theorem counter_fails_weight : ¬ Preserved counter lockPart := by
  rw [lockPart_eq]
  intro h
  have bad : InSOEta counter K3 := (transport counter 2).mp h
  have e := congrArg (fun M : Form => M 0 1) (show K3ᵀ * counter + counter * K3 = 0 from bad)
  simp only [Matrix.add_apply, Matrix.mul_apply, Fin.sum_univ_four, Matrix.transpose_apply] at e
  norm_num [K3, counter, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three] at e

theorem counter_fails_phase : ¬ Preserved counter ((-Complex.I) • lockPart) := by
  rw [lockPart_eq, ← a_rotacao_e_menos_i_vezes_o_boost.2.2]
  intro h
  have bad : InSOEta counter J3 := (transport counter 5).mp h
  have e := congrArg (fun M : Form => M 1 2) (show J3ᵀ * counter + counter * J3 = 0 from bad)
  simp only [Matrix.add_apply, Matrix.mul_apply, Fin.sum_univ_four, Matrix.transpose_apply] at e
  norm_num [J3, counter, Matrix.vecHead, Matrix.vecTail, Matrix.cons_val_two, Matrix.cons_val_three] at e

theorem counter_nondegenerate : IsUnit counter.det := by
  let B : Form := !![1,0,0,0;0,1/2,0,1/2;0,0,1/2,0;0,1/2,0,-1/2]
  have hb : counter * B = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      norm_num [counter,B,Matrix.mul_apply,Fin.sum_univ_four, Matrix.one_apply,
        Matrix.cons_val_two, Matrix.cons_val_three, Matrix.vecHead, Matrix.vecTail]
  have hd := congrArg Matrix.det hb
  rw [Matrix.det_mul, Matrix.det_one] at hd
  apply isUnit_iff_ne_zero.mpr
  intro h
  rw [h, zero_mul] at hd
  exact zero_ne_one hd

theorem one_context_insufficient :
    ∃ G : Form, Gᵀ = G ∧ IsUnit G.det ∧ G 0 0 = 1 ∧ Across G nomeZ ∧
      ¬ Preserved G lockPart ∧ ¬ Preserved G ((-Complex.I) • lockPart) ∧ ¬ EqualReadings G :=
  ⟨counter,counter_symmetric,counter_nondegenerate,rfl,counter_exact_on_axis,
    counter_fails_weight,counter_fails_phase,counter_fails_equal⟩

end
end Controls418

#print axioms Controls418.joint_one_has_no_forced_letter
#print axioms Controls418.redundant_clause
#print axioms Controls418.selected_and_joint_differ
#print axioms Controls418.counter_symmetric
#print axioms Controls418.counter_value
#print axioms Controls418.counter_inverts
#print axioms Controls418.counter_table
#print axioms Controls418.counter_exact_on_axis
#print axioms Controls418.counter_fails_equal
#print axioms Controls418.counter_fails_weight
#print axioms Controls418.counter_fails_phase
#print axioms Controls418.counter_nondegenerate
#print axioms Controls418.one_context_insufficient

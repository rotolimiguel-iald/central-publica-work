import TGLExt.OPsibitEmH4

/-! The reversible difference of two already available Booleans on the
    four-dimensional space of the PR. No circuit or physical dynamics assumed. -/
set_option autoImplicit false
namespace Hilbert418
open TGLExt.OPsibitEmH4
open scoped InnerProductSpace
noncomputable section

abbrev Pair := Bool × Bool

def recode (p : Pair) : Pair := (p.1, xor p.1 p.2)

theorem twice : Function.Involutive recode := by
  rintro ⟨a,b⟩
  cases a <;> cases b <;> rfl

def perm : Equiv.Perm Pair := ⟨recode,recode,twice,twice⟩

def gate : H4 ≃ₗᵢ[ℂ] H4 :=
  LinearIsometryEquiv.piLpCongrLeft 2 ℂ ℂ perm

theorem on_kets (a b : Bool) :
    gate (ket (a,b)) = ket (a,xor a b) :=
  EuclideanSpace.piLpCongrLeft_single perm (a,b) (1 : ℂ)

theorem inverse : gate.symm = gate := by
  unfold gate
  rw [LinearIsometryEquiv.piLpCongrLeft_symm]
  rfl

theorem restores (x : H4) : gate (gate x) = x := by
  simpa only [inverse] using gate.symm_apply_apply x

theorem preserves_inner (x y : H4) :
    ⟪gate x,gate y⟫_ℂ = ⟪x,y⟫_ℂ :=
  gate.inner_map_map x y

theorem unitary_matrix (basis : OrthonormalBasis Pair ℂ H4) :
    gate.toMatrix basis.toBasis basis.toBasis ∈ Matrix.unitaryGroup Pair ℂ :=
  gate.toMatrix_mem_unitaryGroup basis basis

theorem recoded_orthonormal : Orthonormal ℂ (fun p => ket (recode p)) := by
  apply orthonormal_iff_ite.mpr
  intro p q
  simp only [o_produto_dos_estados,twice.injective.eq_iff]

theorem xor_collision :
    (recode (false,false)).2 = (recode (true,true)).2 ∧
    ⟪gate (ket (false,false)),gate (ket (true,true))⟫_ℂ = 0 := by
  refine ⟨rfl,?_⟩
  rw [preserves_inner,o_produto_dos_estados]
  simp

theorem xor_no_decoder (d : Bool → H4) :
    ¬ (∀ a b, d (xor a b) = ket (a,b)) := by
  intro h
  have h0 : d false = ket (false,false) := h false false
  have h1 : d false = ket (true,true) := h true true
  cases o_psibit_nao_confunde (h0.symm.trans h1)

theorem answer_with_reference (a b : Bool) :
    (a || xor a b) = (a || b) := by
  cases a <;> cases b <;> rfl

theorem xor_no_answer (d : Bool → Bool) :
    ¬ (∀ a b, d (xor a b) = (a || b)) := by
  intro h
  have h0 : d false = false := h false false
  have h1 : d false = true := h true true
  exact Bool.false_ne_true (h0.symm.trans h1)

end
end Hilbert418


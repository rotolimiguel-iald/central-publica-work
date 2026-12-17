-- Rodada «GravitonParidade» da oficina local do operador (16/12/2026), corpo como veio;
-- só os imports foram trocados pelos módulos verdadeiros do kernel e do PR 6.
import TGLExt.Par
import TGLExt.PsionCanto
import TGLExt.EsperancaCondicional

set_option autoImplicit false
set_option maxHeartbeats 2400000
noncomputable section
namespace Gravity418
open Matrix TGLExt TGLExt.TestemunhaEstatica TGLExt.PsionCanto
open TGL.GravitonShadow TGL.NameIndex

abbrev Bit := Fin 2
abbrev Pair := Bit × Bit

-- Equality of the two records, and coherent reversal of both records.
def equality (x : Vec4) : Vec4 := fun p => if p.1 = p.2 then x p else 0
def reverseBoth (x : Vec4) : Vec4 := fun p => x (1-p.1,1-p.2)
def samePhase (x : Vec4) : Vec4 := fun p => (x p + reverseBoth x p) / 2

theorem reverse_twice (x : Vec4) : reverseBoth (reverseBoth x) = x := by
  funext ⟨i,j⟩
  fin_cases i <;> fin_cases j <;> rfl

theorem projections_commute (x : Vec4) :
    samePhase (equality x) = equality (samePhase x) := by
  funext ⟨i,j⟩
  fin_cases i <;> fin_cases j <;> simp [samePhase,equality,reverseBoth] <;> norm_num

theorem joint_projector (x : Vec4) :
    equality (samePhase x) = bellProjectorR.mulVec x := by
  rw [bellProjectorR_mulVec]
  funext ⟨i,j⟩
  fin_cases i <;> fin_cases j <;>
    simp [samePhase,equality,reverseBoth,bsign] <;> norm_num <;> ring

theorem equality_alone :
    equality (bsign 1) = bsign 1 ∧ bsign 1 ≠ 0 ∧
    bellProjectorR.mulVec (bsign 1) = 0 := by
  refine ⟨?_,?_,?_⟩
  · funext ⟨i,j⟩
    fin_cases i <;> fin_cases j <;> simp [equality,bsign]
  · intro e
    have h := congrFun e (0,0)
    simp [bsign] at h
  · rw [bellProjectorR_mulVec]
    simp [bsign]

theorem joint_fixed (x : Vec4) :
    bellProjectorR.mulVec x = x ↔ equality x = x ∧ reverseBoth x = x := by
  constructor
  · intro h
    obtain ⟨c,rfl⟩ := (bellProjectorR_fixed_iff x).mp h
    constructor <;> funext ⟨i,j⟩ <;> fin_cases i <;> fin_cases j <;>
      simp [equality,reverseBoth,bsign] <;> norm_num
  · rintro ⟨e,r⟩
    have s : samePhase x = x := by
      funext p
      simp only [samePhase,r]
      ring
    rw [← joint_projector,s,e]

theorem fixed_flow {β g : ℝ} (hb : 0 < β) (hg : 0 < g) (x : Vec4) :
    (∀ t, psionFlow β g t x = x) ↔ equality x = x ∧ reverseBoth x = x := by
  rw [the_static_set_is_the_psion_line hb hg,← bellProjectorR_fixed_iff,joint_fixed]

theorem limit_flow {β g : ℝ} (hb : 0 < β) (hg : 0 < g) (x : Vec4) :
    Filter.Tendsto (fun t : ℝ => psionFlow β g t x) Filter.atTop
      (nhds (equality (samePhase x))) := by
  rw [joint_projector]
  exact the_flow_delivers_to_the_psion hb hg x

theorem pair_readout (x : Vec4) :
    canonicalGravitonShadow.PG.mulVec (fun q => (x q : ℂ)) =
      fun p => ((equality (samePhase x) p : ℝ) : ℂ) := by
  rw [← Par.the_pair_is_bound.1,psionCorner_mulVec_real,joint_projector]

-- A conjugate doublet transports the normalized Bell vector exactly.
abbrev M2 := Matrix Bit Bit ℂ
def transport (U : M2) (v : Pair → ℂ) : Pair → ℂ := fun p =>
  ∑ i : Bit, ∑ j : Bit, U p.1 i * star (U p.2 j) * v (i,j)

theorem conjugate_transport (U : M2) (hu : U * Uᴴ = 1) :
    transport U bellVec = bellVec := by
  funext ⟨a,b⟩
  have h : (∑ i : Bit, U a i * star (U b i)) = if a = b then 1 else 0 := by
    have e := congrArg (fun m : M2 => m a b) hu
    simpa [Matrix.mul_apply,Matrix.conjTranspose_apply,Matrix.one_apply] using e
  unfold transport bellVec
  simp only [mul_ite,mul_zero,Finset.sum_ite_eq,Finset.mem_univ,if_true]
  rw [← Finset.sum_mul,h]
  split <;> simp

theorem transported_corner (U : M2) (hu : U * Uᴴ = 1) :
    cornerOf (transport U bellVec) = canonicalGravitonShadow.PG := by
  rw [conjugate_transport U hu,← psionCorner_is_the_corner_of_bellVec,Par.the_pair_is_bound.1]

end Gravity418
end
#print axioms Gravity418.reverse_twice
#print axioms Gravity418.projections_commute
#print axioms Gravity418.joint_projector
#print axioms Gravity418.equality_alone
#print axioms Gravity418.joint_fixed
#print axioms Gravity418.fixed_flow
#print axioms Gravity418.limit_flow
#print axioms Gravity418.pair_readout
#print axioms Gravity418.conjugate_transport
#print axioms Gravity418.transported_corner

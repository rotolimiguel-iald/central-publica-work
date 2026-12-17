import TGLExt.Oficina418.AssinaturaDoPar
import TGLExt.Oficina418.LeiDoPar
import TGLExt.AEstrela

/-!
On any binary resolution, evaluate a formula on a word and its opposite.
The choice to extend that reading across all binary resolutions is stated
explicitly. No trace norm, signature, cone or generator occurs in the
specification of a quadratic extension.
-/
set_option autoImplicit false
set_option maxHeartbeats 2800000

namespace StarLift418
open Matrix TGLExt TGLExt.APonteAoTM2 TGLExt.AEstrela TGLExt.BoostEDissipador
open SpinorToSolder ChatgptAudit ChatgptAudit.Cone039 ThreeBoostRigidity PairLaw418
noncomputable section

abbrev Formula := List (List (ℕ × Bool))

def bit (b : Bool) : ℝ := if b then 1 else 0

def event (P : M2) (a b : Bool) : M2 :=
  (if a then P else 0) + (if b then 1-P else 0)

def test (P : M2) (f : Formula) (w : List Bool) : M2 :=
  event P (verificaNaFita f w) (verificaNaFita f (w.map not))

def Across (G : Form) (P : M2) : Prop :=
  ∀ (f : Formula) (w : List Bool),
    tensorQuad G (matrixCoordinates (test P f w)) =
      bit (verificaNaFita (estrela f) w)

def SpectralStar (G : Form) : Prop :=
  ∀ N : Identidade.Nome (Fin 2), N.P.trace = 1 → Across G N.P

theorem event_reading (ρ P : M2) (unit : ρ.trace = 1) (tr : P.trace = 1)
    (pr : P * P = P) (a b : Bool) :
    reading ρ (event P a b) = bit (a && b) := by
  have htr : ((1 : M2)-P).trace = 1 := by
    rw [Matrix.trace_sub, tr, Matrix.trace_one]
    norm_num
  have hp : (1-P) * (1-P) = 1-P := by
    rw [sub_mul, one_mul, mul_sub, mul_one, pr, sub_self, sub_zero]
  cases a <;> cases b
  · simp [event, bit, reading, gibbs]
  · simpa [event, bit] using atom_reading ρ (1-P) htr hp
  · simpa [event, bit] using atom_reading ρ P tr pr
  · simp [event, bit, reading_forced ρ unit]

theorem read_star (ρ : M2) (unit : ρ.trace = 1) (N : Identidade.Nome (Fin 2))
    (tr : N.P.trace = 1) (f : Formula) (w : List Bool) :
    reading ρ (test N.P f w) = bit (verificaNaFita (estrela f) w) := by
  rw [ler_a_estrela, test, event_reading ρ N.P unit tr N.releitura]

theorem event_hermitian (N : Identidade.Nome (Fin 2)) (a b : Bool) :
    (event N.P a b).IsHermitian := by
  have h : N.Pᴴ = N.P := N.reflexo
  cases a <;> cases b <;> simp [event, Matrix.IsHermitian, h]

theorem realizes_star (ρ : M2) (unit : ρ.trace = 1) : SpectralStar (fromReading ρ) := by
  intro N tr f w
  have hh : (test N.P f w).IsHermitian := event_hermitian N _ _
  rw [reconstruct ρ unit, embed_eq_existing, hermitian_of_coords _ hh, read_star ρ unit N tr]

/-- One literal reads one face. The opposite assignment fails. -/
theorem only_one_side (G : Form) (P : M2) (a : Across G P) :
    tensorQuad G (matrixCoordinates P) = 0 := by
  have h := a [[(0,true)]] [true]
  rw [ler_a_estrela] at h
  change tensorQuad G (matrixCoordinates (event P true false)) = bit (true && false) at h
  simpa [event, bit] using h

theorem both_sides (G : Form) (P : M2) (a : Across G P) :
    tensorQuad G (matrixCoordinates 1) = 1 := by
  have h := a [] [true]
  rw [ler_a_estrela] at h
  change tensorQuad G (matrixCoordinates (event P true true)) = bit (true && true) at h
  simpa [event, bit] using h

theorem embed_is_hermitian (v : Four) : (embed v).IsHermitian := by
  rw [embed_eq_existing]
  exact hermitian_isHermitian .. 

theorem normalized_singular_is_atom (G : Form) (h : SpectralStar G)
    (v : Four) (tr : (embed v).trace = 1) (sing : (embed v).det = 0) :
    tensorQuad G v = 0 := by
  have hp : embed v * embed v = embed v := by
    have e := joint_is_scalar (embed v)
    rw [opposite_of_atom _ tr, mul_sub, mul_one, sing, zero_smul] at e
    exact (sub_eq_zero.mp e).symm
  let N : Identidade.Nome (Fin 2) := ⟨embed v, embed_is_hermitian v, hp⟩
  have k := only_one_side G (embed v) (h N tr)
  rwa [coordinates_embed] at k

theorem quad_scale (G : Form) (v : Four) (r : ℝ) :
    tensorQuad G (r • v) = r ^ 2 * tensorQuad G v := by
  simp only [tensorQuad, Matrix.mulVec_smul, dotProduct_smul, smul_dotProduct, smul_eq_mul]
  ring

theorem singular_zero (G : Form) (h : SpectralStar G)
    (v : Four) (sing : (embed v).det = 0) : tensorQuad G v = 0 := by
  have co : v = ![v 0,v 1,v 2,v 3] := by funext i; fin_cases i <;> rfl
  have hn : v 0 ^ 2 - v 1 ^ 2 - v 2 ^ 2 - v 3 ^ 2 = 0 := by
    rw [embed, a_forma_de_minkowski_e_o_determinante] at sing
    exact_mod_cast sing
  by_cases z : v 0 = 0
  · have h1 : v 1 = 0 := by nlinarith [sq_nonneg (v 2), sq_nonneg (v 3)]
    have h2 : v 2 = 0 := by nlinarith [sq_nonneg (v 1), sq_nonneg (v 3)]
    have h3 : v 3 = 0 := by nlinarith [sq_nonneg (v 1), sq_nonneg (v 2)]
    have hv : v = 0 := by
      rw [co,z,h1,h2,h3]
      funext i; fin_cases i <;> rfl
    simp [hv,tensorQuad]
  let c := (2*v 0)⁻¹
  have nz : c ≠ 0 := inv_ne_zero (by exact mul_ne_zero two_ne_zero z)
  have tr : (embed (c • v)).trace = 1 := by
    rw [embed_eq_existing, hermitian_trace]
    simp only [Pi.smul_apply, smul_eq_mul]
    have e : 2 * (c * v 0) = 1 := by unfold c; field_simp
    rw [e, Complex.ofReal_one]
  have si : (embed (c • v)).det = 0 := by
    rw [embed, a_forma_de_minkowski_e_o_determinante]
    simp only [Pi.smul_apply, smul_eq_mul, Complex.ofReal_eq_zero]
    linear_combination c^2 * hn
  have a := normalized_singular_is_atom G h (c • v) tr si
  rw [quad_scale] at a
  exact (mul_eq_zero.mp a).resolve_left (pow_ne_zero _ nz)

theorem axis_trace : (embed axisRay).trace = 1 := by
  rw [axis_is_name]
  simp [nomeZ, Matrix.trace, Fin.sum_univ_two]

theorem axis_repeat : embed axisRay * embed axisRay = embed axisRay := by
  rw [axis_is_name]
  ext i j
  fin_cases i <;> fin_cases j <;> simp [nomeZ, Matrix.mul_apply, Fin.sum_univ_two]

def axisName : Identidade.Nome (Fin 2) :=
  ⟨embed axisRay, embed_is_hermitian axisRay, axis_repeat⟩

theorem unit_reading (G : Form) (h : SpectralStar G) : G 0 0 = 1 := by
  have eq : matrixCoordinates 1 = Pi.single (0 : Fin 4) (1:ℝ) := by
    funext i
    fin_cases i <;> norm_num [matrixCoordinates, Pi.single_apply]
  have a := both_sides G _ (h axisName axis_trace)
  rwa [eq, tensorQuad_single] at a

/-- The metric is the conclusion of a uniqueness theorem, not an input. -/
theorem unique_extension (G : Form) (sym : Gᵀ = G) (h : SpectralStar G) :
    G = eta4 := by
  have k := minkowski_tensor_null_rigidity G sym (by
    intro v null
    apply singular_zero G h
    rw [determinant_eq_solder_form, null, Complex.ofReal_zero])
  rwa [unit_reading G h, one_smul] at k

theorem only_extension (ρ : M2) (hρ : ρ.trace = 1) :
    ∃! G : Form, Gᵀ = G ∧ SpectralStar G := by
  refine ⟨fromReading ρ, ⟨?_, realizes_star ρ hρ⟩, ?_⟩
  · rw [polarization_result ρ hρ]
    exact eta4_symm
  · rintro G ⟨sym,h⟩
    rw [unique_extension G sym h, polarization_result ρ hρ]

theorem both_atoms_zero (G : Form) (h : SpectralStar G) :
    tensorQuad G axisRay = 0 ∧ tensorQuad G balancedRay = 0 := by
  let B : Identidade.Nome (Fin 2) :=
    ⟨embed balancedRay, balanced_is_projector.2.1, balanced_is_projector.2.2.1⟩
  have z := only_one_side G (embed axisRay) (h axisName axis_trace)
  have x := only_one_side G (embed balancedRay) (h B balanced_is_projector.2.2.2)
  rw [coordinates_embed] at z x
  exact ⟨z,x⟩

theorem same_reading (G : Form) (h : SpectralStar G) : EqualReadings G := by
  have p := both_atoms_zero G h
  exact p.1.trans p.2.symm

theorem both_actions (G : Form) (sym : Gᵀ = G) (h : SpectralStar G) :
    Preserved G lockPart ∧ Preserved G ((-Complex.I) • lockPart) := by
  rw [unique_extension G sym h, lockPart_eq, ← a_rotacao_e_menos_i_vezes_o_boost.2.2]
  exact ⟨(transport eta4 2).mpr generators_in_so13.2.2.1,
         (transport eta4 5).mpr generators_in_so13.2.2.2.2.2⟩

theorem signature_from_star (G : Form) (sym : Gᵀ = G) (h : SpectralStar G) :
    LorentzByCongruence G := by
  obtain ⟨a,b⟩ := both_actions G sym h
  exact (same_lock_equal_readings G sym a b (same_reading G h)
    (by rw [unit_reading G h]; norm_num)).1

/-- No assumed invariance, choice of metric, equality or cone. This conclusion
is specific to the indicated observable, on the given two-level block. -/
theorem finite_pair_result (ρ : M2) (unit : ρ.trace = 1) :
    Preserved (fromReading ρ) lockPart ∧
    Preserved (fromReading ρ) ((-Complex.I) • lockPart) ∧
    EqualReadings (fromReading ρ) ∧ LorentzByCongruence (fromReading ρ) := by
  have sym : (fromReading ρ)ᵀ = fromReading ρ := by
    rw [polarization_result ρ unit]
    exact eta4_symm
  have h := realizes_star ρ unit
  obtain ⟨a,b⟩ := both_actions _ sym h
  exact ⟨a,b,same_reading _ h,signature_from_star _ sym h⟩

end
end StarLift418

#print axioms StarLift418.event_reading
#print axioms StarLift418.read_star
#print axioms StarLift418.event_hermitian
#print axioms StarLift418.realizes_star
#print axioms StarLift418.only_one_side
#print axioms StarLift418.both_sides
#print axioms StarLift418.embed_is_hermitian
#print axioms StarLift418.normalized_singular_is_atom
#print axioms StarLift418.quad_scale
#print axioms StarLift418.singular_zero
#print axioms StarLift418.axis_trace
#print axioms StarLift418.axis_repeat
#print axioms StarLift418.unit_reading
#print axioms StarLift418.unique_extension
#print axioms StarLift418.only_extension
#print axioms StarLift418.both_atoms_zero
#print axioms StarLift418.same_reading
#print axioms StarLift418.both_actions
#print axioms StarLift418.signature_from_star
#print axioms StarLift418.finite_pair_result

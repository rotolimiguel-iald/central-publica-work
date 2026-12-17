import TGLExt.Espelho418.Physics
import TGLExt.OIndiceEIALD

set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

def readLin : H4 →ₗ[ℂ] H4 := (2⁻¹ : ℂ) • (LinearMap.id + espelho)

def readMirror : H4 →L[ℝ] H4 := readLin.toContinuousLinearMap.restrictScalars ℝ

theorem read_formula (x : H4) :
    readMirror x = (2⁻¹ : ℂ) • (x + espelho x) := rfl

theorem read_lands (x : H4) : NoSetorDeLigacao (readMirror x) := by
  unfold NoSetorDeLigacao
  rw [read_formula, map_smul, map_add, o_espelho_e_involucao, add_comm]

theorem read_fixed (x : H4) : readMirror x = x ↔ NoSetorDeLigacao x := by
  constructor
  · intro h
    exact h ▸ read_lands x
  · intro h
    rw [read_formula, show espelho x = x from h, ← two_smul ℂ x, smul_smul,
        inv_mul_cancel₀ (by norm_num : (2:ℂ) ≠ 0), one_smul]

theorem reread (x : H4) : readMirror (readMirror x) = readMirror x :=
  (read_fixed _).mpr (read_lands x)

theorem read_invariant (x : H4) : readMirror (espelho x) = readMirror x := by
  rw [read_formula, read_formula, o_espelho_e_involucao, add_comm]

theorem necessary_reader (T : H4 →ₗ[ℂ] H4)
    (hinv : ∀ x, T (espelho x) = T x)
    (hkeep : ∀ x, NoSetorDeLigacao x → T x = x) (x : H4) :
    T x = readMirror x := by
  calc
    T x = T (readMirror x) := by
      rw [read_formula, map_smul, map_add, hinv, ← two_smul ℂ (T x), smul_smul,
        inv_mul_cancel₀ (by norm_num : (2:ℂ) ≠ 0), one_smul]
    _ = readMirror x := hkeep _ (read_lands x)

theorem index_of_the_signal :
    ∃ rep : H4 → H4, (∀ x, readMirror (rep (readMirror x)) = readMirror x) ∧
      ∀ x, readMirror x = rep (readMirror x) :=
  toda_leitura_idempotente_e_por_indice _ reread

theorem cost_iff_image (x : H4) :
    selectionCost readMirror x = 0 ↔ ∃ y, x = readMirror y :=
  o_custo_zero_e_a_imagem_da_leitura _ reread x

theorem cost_iff_bound (x : H4) :
    selectionCost readMirror x = 0 ↔ NoSetorDeLigacao x := by
  rw [selectionCost_eq_zero_iff, eq_comm, read_fixed]

theorem image_iff_floor (x : H4) (β V : ℝ) (hV : V ≠ 0) :
    (∃ y, x = readMirror y) ↔ Hlig β V x = (β : ℂ) • x := by
  rw [← cost_iff_image, cost_iff_bound, o_piso_so_e_atingido_no_setor_de_ligacao β V hV]

theorem read_many (x : H4) (n : ℕ) :
    (readMirror^[n+1]) x = readMirror x := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply', ih, reread]

theorem fixed_line (x : H4) (h : selectionCost readMirror x = 0)
    (hp : paridade x = -x) : x = ⟪Ω, x⟫_ℂ • Ω := by
  apply o_autovetor_comum_e_o_vetor_de_bell (false,false) x
  · simpa [eP] using hp
  · simpa [sg] using (show espelho x = x from (cost_iff_bound x).mp h)

end
end Mirror418

#print axioms Mirror418.read_formula
#print axioms Mirror418.read_lands
#print axioms Mirror418.read_fixed
#print axioms Mirror418.reread
#print axioms Mirror418.read_invariant
#print axioms Mirror418.necessary_reader
#print axioms Mirror418.index_of_the_signal
#print axioms Mirror418.cost_iff_image
#print axioms Mirror418.cost_iff_bound
#print axioms Mirror418.image_iff_floor
#print axioms Mirror418.read_many
#print axioms Mirror418.fixed_line

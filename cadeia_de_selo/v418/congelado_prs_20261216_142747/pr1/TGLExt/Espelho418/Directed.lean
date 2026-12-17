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

open Matrix
open scoped ComplexOrder
abbrev Label := Bool × Bool
abbrev Density := Matrix Label Label ℂ

/-- Bell indices (parity label, mirror label). False in the second slot means '+'. -/
def keep : Density := fun p q => if p = q ∧ p.2 = false then 1 else 0

def jump : Density := fun p q =>
  if p.1 = q.1 ∧ p.2 = false ∧ q.2 = true then 1 else 0

theorem jump_from_word (p q : Label) :
    jump p q = ⟪bell p, sinalDaPalavra ((2⁻¹ : ℂ) • (bell q - espelho (bell q)))⟫_ℂ := by
  rcases p with ⟨a,b⟩
  rcases q with ⟨c,s⟩
  cases s
  · rw [show espelho (bell (c,false)) = bell (c,false) from os_bell_mais_estao_no_setor c]
    simp [jump]
  · rw [espelho_bell_menos, sub_neg_eq_add, ← two_smul ℂ (bell _), smul_smul,
        inv_mul_cancel₀ (by norm_num : (2:ℂ) ≠ 0), one_smul,
        o_sinal_da_palavra_troca_os_niveis, o_produto_dos_bell]
    simp [jump]

theorem keep_from_mirror (p q : Label) :
    keep p q = ⟪bell p, (2⁻¹ : ℂ) • (bell q + espelho (bell q))⟫_ℂ := by
  rcases p with ⟨a,b⟩
  rcases q with ⟨c,s⟩
  cases s
  · rw [show espelho (bell (c,false)) = bell (c,false) from os_bell_mais_estao_no_setor c,
        ← two_smul ℂ (bell _), smul_smul, inv_mul_cancel₀ (by norm_num : (2:ℂ) ≠ 0),
        one_smul, o_produto_dos_bell]
    simp [keep]
  · rw [espelho_bell_menos]
    simp [keep]

def transfer (ρ : Density) : Density := keep * ρ * keepᴴ + jump * ρ * jumpᴴ

theorem complete : keepᴴ * keep + jumpᴴ * jump = (1 : Density) := by
  ext ⟨a,b⟩ ⟨c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp [mul_apply, keep, jump, one_apply, Fintype.sum_prod_type]

theorem transfer_positive (ρ : Density) (h : ρ.PosSemidef) : (transfer ρ).PosSemidef :=
  (h.mul_mul_conjTranspose_same keep).add (h.mul_mul_conjTranspose_same jump)

theorem transfer_trace (ρ : Density) : (transfer ρ).trace = ρ.trace := by
  unfold transfer
  rw [trace_add, trace_mul_comm (keep * ρ), trace_mul_comm (jump * ρ),
      ← Matrix.mul_assoc, ← Matrix.mul_assoc, ← trace_add, ← Matrix.add_mul, complete, one_mul]

theorem transfer_entry (ρ : Density) (p q : Label) :
    transfer ρ p q = if p.2 = false ∧ q.2 = false then
       ρ (p.1,false) (q.1,false) + ρ (p.1,true) (q.1,true) else 0 := by
  rcases p with ⟨a,b⟩
  rcases q with ⟨c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp [transfer, mul_apply, keep, jump, Fintype.sum_prod_type]

def supported (ρ : Density) : Prop := ∀ p q : Label, p.2 = true ∨ q.2 = true → ρ p q = 0

theorem supported_after (ρ : Density) : supported (transfer ρ) := by
  intro p q h
  rw [transfer_entry]
  rcases h with h|h <;> simp [h]

theorem transfer_fixed (ρ : Density) : transfer ρ = ρ ↔ supported ρ := by
  constructor
  · intro h
    exact h ▸ supported_after ρ
  · intro h
    ext ⟨a,b⟩ ⟨c,d⟩
    rw [transfer_entry]
    have hz := h (a,true) (c,true) (Or.inl rfl)
    cases b <;> cases d
    · simp [hz]
    · exact (h _ _ (Or.inr rfl)).symm
    · exact (h _ _ (Or.inl rfl)).symm
    · exact hz.symm

theorem transfer_idempotent (ρ : Density) : transfer (transfer ρ) = transfer ρ :=
  (transfer_fixed _).mpr (supported_after ρ)

def lind (a ρ : Density) : Density :=
  a * ρ * aᴴ - (2⁻¹ : ℂ) • (aᴴ * a * ρ + ρ * (aᴴ * a))

def driver (ρ : Density) := lind keep ρ + lind jump ρ

theorem driver_formula (ρ : Density) : driver ρ = transfer ρ - ρ := by
  unfold driver lind transfer
  rw [sub_add_sub_comm, ← smul_add, add_add_add_comm (keepᴴ * keep * ρ),
    ← Matrix.add_mul, ← Matrix.mul_add, complete, one_mul, mul_one, ← two_smul ℂ ρ,
    smul_smul, inv_mul_cancel₀ (by norm_num : (2:ℂ) ≠ 0), one_smul]

theorem stationary_image (ρ : Density) : driver ρ = 0 ↔ ∃ σ, ρ = transfer σ := by
  rw [driver_formula, sub_eq_zero]
  constructor
  · intro h
    exact ⟨ρ,h.symm⟩
  · rintro ⟨σ,rfl⟩
    exact transfer_idempotent _

def bellState (x : H4) : Density :=
  fun p q => ⟪bell p, x⟫_ℂ * conj ⟪bell q, x⟫_ℂ

theorem bound_support (x : H4) : supported (bellState x) ↔ NoSetorDeLigacao x := by
  constructor
  · intro h
    have hz (c : Bool) : ⟪bell (c,true), x⟫_ℂ = 0 := by
      have eq := h (c,true) (c,true) (Or.inl rfl)
      simpa only [bellState, mul_eq_zero, map_eq_zero, or_self] using eq
    have decomp := a_base_de_bell_e_completa x
    simp only [Fintype.sum_prod_type, Fintype.sum_bool, hz, zero_smul, zero_add] at decomp
    unfold NoSetorDeLigacao
    calc
      espelho x = espelho (⟪bell (true,false), x⟫_ℂ • bell (true,false) +
          ⟪bell (false,false), x⟫_ℂ • bell (false,false)) := congrArg espelho decomp.symm
      _ = x := by
        rw [map_add, map_smul, map_smul, show espelho (bell (false,false)) = _ from
          os_bell_mais_estao_no_setor false, show espelho (bell (true,false)) = _ from
          os_bell_mais_estao_no_setor true]
        exact decomp
  · intro h
    rintro ⟨a,b⟩ ⟨c,d⟩ hp
    change b = true ∨ d = true at hp
    rcases hp with rfl|rfl <;> simp [bellState, o_coeficiente_menos_e_zero _ x h]

theorem stationary_iff_bound (x : H4) : driver (bellState x) = 0 ↔ NoSetorDeLigacao x := by
  rw [driver_formula, sub_eq_zero, transfer_fixed, bound_support]

end
end Mirror418

#print axioms Mirror418.jump_from_word
#print axioms Mirror418.keep_from_mirror
#print axioms Mirror418.complete
#print axioms Mirror418.transfer_positive
#print axioms Mirror418.transfer_trace
#print axioms Mirror418.transfer_entry
#print axioms Mirror418.supported_after
#print axioms Mirror418.transfer_fixed
#print axioms Mirror418.transfer_idempotent
#print axioms Mirror418.driver_formula
#print axioms Mirror418.stationary_image
#print axioms Mirror418.bound_support
#print axioms Mirror418.stationary_iff_bound

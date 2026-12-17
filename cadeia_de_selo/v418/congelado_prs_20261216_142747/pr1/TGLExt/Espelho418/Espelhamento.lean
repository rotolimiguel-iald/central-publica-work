import TGLExt.Espelho418.NewPR
import TGLExt.Espelho418.ProbePR
import TGLExt.OIndiceEIALD

set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

/-- The computational frame is an explicit choice, not an identification of axes by name. -/
def ix (b : Bool) : Fin 2 := if b then 1 else 0

def lift2 (a : Matrix (Fin 2) (Fin 2) ℂ) : H4 :=
  esq (fun i j => a (ix i) (ix j)) Ω

theorem entry (a : Matrix (Fin 2) (Fin 2) ℂ) (i j : Bool) :
    lift2 a (i,j) = r * a (ix i) (ix j) := esq_Omega _ _ _

theorem lift_faithful : Function.Injective lift2 := by
  intro a b h
  have eq (i j : Bool) := congrArg (fun z : H4 => z (i,j)) h
  simp only [entry, mul_right_inj' r_ne_zero] at eq
  ext i j
  fin_cases i <;> fin_cases j
  · exact eq false false
  · exact eq false true
  · exact eq true false
  · exact eq true true

theorem lift_adjoint (a : Matrix (Fin 2) (Fin 2) ℂ) :
    J (lift2 a) = lift2 a.conjTranspose :=
  o_J_e_o_operador_de_tomita_no_zero_modular _

def primitive : H4 := lift2 lightJonesTower.eJones

theorem primitive_pair :
    primitive = lift2 ((1 / 2 : ℂ) • Matrix.vecMulVec lightPlus (fun i => star (lightPlus i))) := by
  rw [conjugation_exchanges_the_light_phases]
  change lift2 projPlus = _
  rw [projPlus_entries]
  apply congrArg lift2
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.vecMulVec, lightPlus, lightMinus, div_eq_mul_inv, Complex.I_mul_I] <;> ring

theorem primitive_ladder :
    primitive = lift2 ((1 / 4 : ℂ) • (rootPlus * rootMinus)) := by
  rw [the_ladder_factors_the_projections.1, smul_smul, show (1/4 : ℂ) * 4 = 1 by norm_num,
    one_smul]
  rfl

theorem J_keeps_the_pair : J primitive = primitive := by
  change J (lift2 projPlus) = lift2 projPlus
  rw [lift_adjoint]
  exact congrArg lift2 projPlus_star

theorem mirror_completes : primitive + espelho primitive = Ω := by
  change lift2 projPlus + espelho (lift2 projPlus) = Ω
  rw [projPlus_entries]
  ext ⟨i,j⟩
  cases i <;> cases j <;>
    simp [entry, ix, Omega_apply] <;> ring

theorem single_not_fixed : espelho primitive ≠ primitive := by
  change espelho (lift2 projPlus) ≠ lift2 projPlus
  rw [projPlus_entries]
  intro h
  have e := congrArg (fun z : H4 => z (false,true)) h
  simp [entry, ix] at e
  norm_num [Complex.ext_iff] at e
  apply r_ne_zero
  apply Complex.ext <;> simp <;> linarith [e.1, e.2]

theorem mirror_mate_unique (z : H4) :
    primitive + z = Ω ↔ z = espelho primitive := by
  rw [← mirror_completes, add_right_inj]

theorem balanced_iff (a b : ℂ) :
    NoSetorDeLigacao (a • primitive + b • espelho primitive) ↔ a = b := by
  unfold NoSetorDeLigacao
  rw [map_add, map_smul, map_smul, o_espelho_e_involucao]
  constructor
  · intro h
    have ht : (a-b) • (espelho primitive - primitive) = 0 := by
      rw [sub_smul, smul_sub, smul_sub]
      calc
        _ = (a • espelho primitive + b • primitive) -
          (a • primitive + b • espelho primitive) := by abel
        _ = 0 := sub_eq_zero.mpr h
    exact sub_eq_zero.mp ((smul_eq_zero.mp ht).resolve_right (sub_ne_zero.mpr single_not_fixed))
  · rintro rfl
    exact add_comm _ _

theorem unique_completion (b : ℂ) (β V : ℝ) (hV : V ≠ 0) :
    Hlig β V (primitive + b • espelho primitive) =
      (β : ℂ) • (primitive + b • espelho primitive) ↔ b = 1 := by
  rw [o_piso_so_e_atingido_no_setor_de_ligacao β V hV]
  simpa only [one_smul, eq_comm] using balanced_iff 1 b

theorem square_is_not_the_mixed_pair :
    J (lift2 rootPlus) = lift2 rootMinus ∧
    espelho (lift2 rootPlus) = -lift2 rootMinus ∧
    lift2 rootPlus - lift2 rootMinus = (2 * Complex.I) • bell (true,false) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [lift_adjoint, ← conjugation_exchanges_the_graviton_phases]
    apply congrArg lift2
    ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.conjTranspose_apply, rootPlus, hPlusC, hCrossC]
  · ext ⟨i,j⟩
    cases i <;> cases j <;> simp [entry, ix, rootPlus, rootMinus, hPlusC, hCrossC]
  · ext ⟨i,j⟩
    cases i <;> cases j <;> simp [entry, ix, rootPlus, rootMinus, hPlusC, hCrossC, bell, ket, sg] <;> ring

theorem primitive_and_phase_generate (x : H4) (hx : NoSetorDeLigacao x) :
    ∃ a b : ℂ, x = a • (primitive + espelho primitive) +
      b • (lift2 rootPlus - lift2 rootMinus) := by
  rw [mirror_completes, square_is_not_the_mixed_pair.2.2]
  refine ⟨⟪bell (false,false), x⟫_ℂ, ⟪bell (true,false), x⟫_ℂ / (2 * Complex.I), ?_⟩
  rw [smul_smul, div_mul_cancel₀ _ (by simp)]
  exact o_setor_de_ligacao_e_gerado_por_dois_bell x hx

end
end Mirror418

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

set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

abbrev Site := Bool × Bool
abbrev State4 := Matrix Site Site ℂ

def pureState (x : H4) : State4 := fun p q => x p * conj (x q)

def blocks (k : Site → ℝ) (ρ : State4) : State4 :=
  fun p q => if k p = k q then ρ p q else 0

theorem blocks_idem (k : Site → ℝ) (ρ : State4) :
    blocks k (blocks k ρ) = blocks k ρ := by
  ext p q
  by_cases h : k p = k q <;> simp [blocks,h]

theorem actual_image (β : ℝ) (k : Site → ℝ) (hb : 0 < β) (hk : ∀ p, 0 ≤ k p)
    (ρ : State4) : gerador β k ρ = 0 ↔ ∃ σ, ρ = blocks k σ := by
  rw [o_atrator_e_a_jurisdicao β k hb hk]
  constructor
  · intro h
    refine ⟨ρ, ?_⟩
    ext p q
    by_cases h0 : k p = k q
    · simp [blocks, h0]
    · simp [blocks, h0, h p q h0]
  · rintro ⟨σ,rfl⟩ p q hpq
    simp [blocks, hpq]

theorem pure_criterion (β : ℝ) (k : Site → ℝ) (hb : 0 < β) (hk : ∀ p, 0 ≤ k p)
    (x : H4) : gerador β k (pureState x) = 0 ↔
      ∀ p q, x p ≠ 0 → x q ≠ 0 → k p = k q := by
  rw [o_atrator_e_a_jurisdicao β k hb hk]
  simp only [pureState, mul_eq_zero, map_eq_zero]
  constructor
  · intro h p q hp hq
    exact Classical.byContradiction fun hne => (h p q hne).elim hp hq
  · intro h p q hpq
    by_cases hp : x p = 0
    · exact Or.inl hp
    · exact Or.inr (Classical.byContradiction fun hq => hpq (h p q hp hq))

theorem support_bell (c s : Bool) (p : Site) :
    bell (c,s) p ≠ 0 ↔ p = (false,c) ∨ p = (true,!c) := by
  rcases p with ⟨a,b⟩
  cases c <;> cases s <;> cases a <;> cases b <;> simp [bell,ket,sg,r_ne_zero]

theorem bell_criterion (β : ℝ) (k : Site → ℝ) (hb : 0 < β) (hk : ∀ p, 0 ≤ k p)
    (c s : Bool) : gerador β k (pureState (bell (c,s))) = 0 ↔
      k (false,c) = k (true,!c) := by
  rw [pure_criterion β k hb hk]
  simp only [support_bell]
  constructor
  · intro h
    exact h _ _ (Or.inl rfl) (Or.inr rfl)
  · intro h p q hp hq
    rcases hp with rfl|rfl <;> rcases hq with rfl|rfl <;> first | rfl | exact h | exact h.symm

theorem word_test (β : ℝ) (h : Bool → ℝ) (hb : 0 < β) (hh : ∀ a, 0 ≤ h a)
    (c s : Bool) : gerador β (kDaBorda h) (pureState (bell (c,s))) = 0 ↔
      h false = h true :=
  bell_criterion β (kDaBorda h) hb (fun p => hh p.1) c s

theorem parity_forced (β : ℝ) (k : Site → ℝ) (hb : 0 < β) (hk : ∀ p, 0 ≤ k p) :
    (∀ c, gerador β k (pureState (bell (c,false))) = 0) ↔
    ∃ w : Bool → ℝ, ∀ p : Site, k p = w (xor p.1 p.2) := by
  simp only [bell_criterion β k hb hk]
  constructor
  · intro h
    refine ⟨fun c => k (false,c), ?_⟩
    rintro ⟨a,b⟩
    cases a <;> cases b
    · rfl
    · rfl
    · exact (h true).symm
    · exact (h false).symm
  · rintro ⟨w,hw⟩ c
    rw [hw,hw]
    cases c <;> rfl

theorem no_diagonal_selector (β : ℝ) (k : Site → ℝ) (hb : 0 < β) (hk : ∀ p, 0 ≤ k p) :
    ¬ ∀ x : H4, gerador β k (pureState x) = 0 ↔ NoSetorDeLigacao x := by
  intro h
  have h0 := (h (bell (false,false))).mpr (os_bell_mais_estao_no_setor false)
  rw [bell_criterion β k hb hk] at h0
  exact os_bell_menos_estao_fora_do_setor false
    ((h _).mp ((bell_criterion β k hb hk false true).mpr h0))

theorem all_superpositions (β : ℝ) (k : Site → ℝ) (hb : 0 < β) (hk : ∀ p, 0 ≤ k p) :
    (∀ x, NoSetorDeLigacao x → gerador β k (pureState x) = 0) ↔ ∀ p q, k p = k q := by
  constructor
  · intro h
    let u : H4 := WithLp.toLp 2 (fun _ => (1:ℂ))
    have h0 := (pure_criterion β k hb hk u).mp (h u rfl)
    exact fun p q => h0 p q one_ne_zero one_ne_zero
  · intro h x _
    exact (pure_criterion β k hb hk x).mpr fun p q _ _ => h p q

theorem decay_of_the_cross_term (β : ℝ) (hb : 0 ≤ β) (n : ℕ) :
    ((passo β (doisQ (fun p : Site => p.1)))^[n] (pureState Ω)) (false,false) (true,true)
      = (((1 - β) ^ n : ℝ) : ℂ) * (1/2 : ℂ) := by
  rw [depois_de_n_passos β _ hb]
  simp [pureState, Omega_apply, conj_r, r_mul_r]

end
end Mirror418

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

set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

open TGLExt.OEcoEOPisoDosVazios

def restore (x : H4) : H4 := x + espelho x

theorem restore_is_twice (x : H4) : restore x = (2 : ℂ) • readMirror x := by
  rw [read_formula, smul_smul, mul_inv_cancel₀ (by norm_num : (2:ℂ) ≠ 0), one_smul]
  rfl

theorem restore_again (x : H4) : restore (restore x) = (2 : ℂ) • restore x := by
  have h : espelho (restore x) = restore x := by
    unfold restore
    rw [map_add, o_espelho_e_involucao, add_comm]
  rw [show restore (restore x) = restore x + espelho (restore x) from rfl, h, two_smul]

theorem full_signal (A : Matrix (Fin 2) (Fin 2) ℂ) :
    restore (lift2 A) = A.trace • Ω + (A 0 1 + A 1 0) • bell (true,false) := by
  rw [Matrix.trace_fin_two]
  ext ⟨i,j⟩
  cases i <;> cases j <;>
    simp [restore, entry, ix, Omega_apply, bell, sg, ket] <;> ring

theorem only_trace_iff (A : Matrix (Fin 2) (Fin 2) ℂ) :
    restore (lift2 A) = A.trace • Ω ↔ A 0 1 + A 1 0 = 0 := by
  rw [full_signal, add_eq_left, smul_eq_zero, or_iff_left (bell_ne_zero _)]

theorem return_signal (ρ : Matrix (Fin 2) (Fin 2) ℂ) :
    restore (lift2 (ler ρ)) = (ler ρ).trace • Ω := by
  rw [only_trace_iff]
  simp [ler, Pret, Matrix.mul_apply, Fin.sum_univ_two, Matrix.vecMul, dotProduct]

theorem repeated_return (ρ : Matrix (Fin 2) (Fin 2) ℂ) (n : ℕ) :
    restore (lift2 (ler^[n+1] ρ)) = (ler^[n+1] ρ).trace • Ω := by
  rw [ler_iterate, return_signal]

def output (β : ℝ) (n : ℕ) : H4 :=
  restore (lift2 (ler^[n+1] (rhoOut (thetaMiguel β))))

theorem probe_to_pair {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) (n : ℕ) :
    output β n = (β : ℂ) • (primitive + espelho primitive) := by
  unfold output
  rw [repeated_return, a_sonda_lida_muitas_vezes h0 h1, mirror_completes]

theorem probe_to_Bell {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) (n : ℕ) :
    output β n = (β : ℂ) • Ω := by
  rw [probe_to_pair h0 h1, mirror_completes]

theorem probe_cost (β : ℝ) (n : ℕ) : selectionCost readMirror (output β n) = 0 := by
  rw [cost_iff_bound]
  unfold NoSetorDeLigacao output restore
  rw [map_add, o_espelho_e_involucao, add_comm]

theorem probe_reread {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) (n m : ℕ) :
    readMirror^[m+1] (output β n) = (β : ℂ) • Ω := by
  rw [read_many, (read_fixed _).mpr ((cost_iff_bound _).mp (probe_cost β n)),
    probe_to_Bell h0 h1]

theorem primitive_coefficient (x : H4) (h : selectionCost readMirror x = 0)
    (hP : paridade x = -x) (b : ℂ) : x (false,false) = b * r ↔ x = b • Ω := by
  have hx := fixed_line x h hP
  constructor
  · intro e
    have eq := congrArg (fun y : H4 => y (false,false)) hx
    simp only [PiLp.smul_apply, smul_eq_mul, Omega_apply, if_true, e] at eq
    exact hx.trans (congrArg (fun a : ℂ => a • Ω) (mul_right_cancel₀ r_ne_zero eq.symm))
  · intro hx'
    rw [hx']
    simp [Omega_apply]

end
end Mirror418

set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

open TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.OPassoEOFim

/-- Twice the real off-diagonal coherence. The factor 2 compensates the Bell input. -/
def coherence (β : ℝ) (n : ℕ) : ℝ :=
  2 * (((passo β (doisQ (fun p : Site => p.1)))^[n] (pureState Ω))
    (false,false) (true,true)).re

theorem coherence_value (β : ℝ) (hb : 0 ≤ β) (n : ℕ) :
    coherence β n = (1 - β) ^ n := by
  rw [coherence, decay_of_the_cross_term β hb]
  rw [show (1 / 2 : ℂ) = ((1 / 2 : ℝ) : ℂ) by norm_num, ← Complex.ofReal_mul, Complex.ofReal_re]
  ring

def signalSum {n : ℕ} (φ : CNF n) (β : ℝ) (k : ℕ) : ℝ :=
  ∑ x : Fin n → Bool, coherence β (k * custoCNF φ x)

theorem signal_sum_value {n : ℕ} (φ : CNF n) (β : ℝ) (hb : 0 ≤ β) (k : ℕ) :
    signalSum φ β k = ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x) := by
  simp only [signalSum, coherence_value β hb]

theorem step_and_end {n : ℕ} (φ : CNF n) (β : ℝ) (hb : 0 ≤ β) (h1 : β < 1) (k : ℕ) :
    signalSum φ β k = particao (custoCNF φ) ((k : ℝ) * (-Real.log (1 - β))) := by
  rw [signal_sum_value φ β hb, a_soma_depois_de_k_passos φ β h1]

theorem discriminant (n : ℕ) (β : ℝ) (hb : 0 ≤ β) (h1 : β < 1) (k : ℕ) :
    (∀ φ : CNF n, SAT φ ↔ 1 ≤ signalSum φ β k) ↔
      (n : ℝ) * Real.log 2 < (k : ℝ) * (-Real.log (1 - β)) := by
  simp only [signal_sum_value _ β hb]
  exact o_passo_um_menos_beta_fecha_o_ciclo n β h1 k

end
end Mirror418

set_option autoImplicit false
namespace Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open scoped ComplexConjugate InnerProductSpace
noncomputable section

open TGLExt.OGravitonEAImagemDaLeitura TGLExt.OGravitonDoKernelNoAtrator
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OEcoEOPisoDosVazios
open TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.OPassoEOLindblad
open Filter Topology

theorem same_coordinates (A : M) : lift2 A = esq (emBool A) Ω := rfl

theorem lift_one : lift2 1 = Ω := by
  ext ⟨i,j⟩
  cases i <;> cases j <;> simp [entry, ix, Omega_apply]

theorem lift_add (A B : M) : lift2 (A + B) = lift2 A + lift2 B := by
  ext ⟨i,j⟩
  simp [entry, mul_add]

theorem lift_scale (z : ℂ) (A : M) : lift2 (z • A) = z • lift2 A := by
  ext ⟨i,j⟩
  simp [entry, mul_left_comm]

theorem complement : projPlus + projMinus = (1 : M) := by
  rw [← o_outro_canto]
  abel

theorem mirror_is_the_other_corner : lift2 projMinus = espelho primitive := by
  apply (mirror_mate_unique _).mp
  change lift2 projPlus + lift2 projMinus = Ω
  rw [← lift_add, complement, lift_one]

def silent (a b : ℝ) (ρ : M) : Prop :=
  ∀ p q, HasDerivAt (fun s : ℝ => fluxoDe projPlus a b s ρ p q) 0 0

theorem silent_iff_reading (a b : ℝ) (hne : a ≠ b) (ρ : M) :
    silent a b ρ ↔ ρ = leituraDe projPlus ρ := by
  rw [a_leitura_pelos_cantos_no_kernel]
  exact a_derivada_no_zero_se_anula_no_graviton a b hne ρ

theorem balanced_at_rest (a b : ℝ) (hne : a ≠ b) (ρ : M) (h : silent a b ρ) :
    selectionCost readMirror (lift2 ρ) = 0 ↔
      (projPlus * ρ).trace = (projMinus * ρ).trace := by
  have decomp := (a_derivada_no_zero_se_anula_no_graviton a b hne ρ).mp h
  have hx := congrArg lift2 decomp
  rw [lift_add, lift_scale, lift_scale, mirror_is_the_other_corner] at hx
  rw [cost_iff_bound, hx]
  exact balanced_iff _ _

theorem sum_of_weights (ρ : M) :
    (projPlus * ρ).trace + (projMinus * ρ).trace = ρ.trace := by
  rw [← Matrix.trace_add, ← Matrix.add_mul, complement, one_mul]

theorem scalar_reading (c : ℂ) :
    leituraDe projPlus (c • (1 : M)) = c • (1 : M) := by
  unfold leituraDe
  have hq : (1 - projPlus) * (1 - projPlus) = 1 - projPlus := by
    rw [Matrix.sub_mul, one_mul, Matrix.mul_sub, mul_one, hP, sub_self, sub_zero]
  simp only [Matrix.mul_smul, Matrix.smul_mul, mul_one, hP, hq, ← smul_add]
  rw [show projPlus + (1 - projPlus) = 1 by abel]

/-- The stationary plane and the mirror image meet in exactly one line. -/
theorem intersection (a b : ℝ) (hne : a ≠ b) (ρ : M) :
    (silent a b ρ ∧ selectionCost readMirror (lift2 ρ) = 0) ↔
      ρ = (ρ.trace / 2) • (1 : M) := by
  constructor
  · rintro ⟨hs, hc⟩
    have eq := (balanced_at_rest a b hne ρ hs).mp hc
    have sum := sum_of_weights ρ
    have w : (projPlus * ρ).trace = ρ.trace / 2 := by linear_combination sum / 2 + eq / 2
    calc
      ρ = _ := (a_derivada_no_zero_se_anula_no_graviton a b hne ρ).mp hs
      _ = _ := by rw [← eq, w, ← smul_add, complement]
  · intro h
    generalize hc : ρ.trace / 2 = c at h
    rw [h, silent_iff_reading a b hne, scalar_reading, lift_scale, lift_one, cost_iff_bound]
    exact ⟨rfl, by
      unfold NoSetorDeLigacao
      rw [map_smul, show espelho Ω = Ω from os_bell_mais_estao_no_setor false]⟩

theorem return_weights (ρ : M) :
    (projPlus * ler ρ).trace = (ler ρ).trace / 2 ∧
    (projMinus * ler ρ).trace = (ler ρ).trace / 2 := by
  have hp : (projPlus * ler ρ).trace = (ler ρ).trace / 2 := by
    rw [projPlus_entries, ler_trace, Matrix.trace_fin_two]
    simp [ler, Pret, Matrix.mul_apply, Fin.sum_univ_two, Matrix.vecMul, dotProduct]
    ring
  exact ⟨hp, by linear_combination sum_of_weights (ler ρ) - hp⟩

theorem returns_are_balanced (ρ : M) :
    leituraDe projPlus (ler ρ) = ((ler ρ).trace / 2) • (1 : M) := by
  rw [a_leitura_pelos_cantos_no_kernel, (return_weights ρ).1, (return_weights ρ).2,
    ← smul_add, complement]

theorem probe_convergence (a b : ℝ) (hne : a ≠ b) {β : ℝ} (h0 : 0 ≤ β)
    (h1 : β ≤ 1) (n : ℕ) (p q : Fin 2) :
    Tendsto (fun t : ℝ => fluxoDe projPlus a b t
      (ler^[n+1] (rhoOut (thetaMiguel β))) p q) atTop
      (𝓝 ((((β : ℂ) / 2) • (1 : M)) p q)) := by
  have hl := o_transporte_tende_ao_graviton a b hne (ler^[n+1] (rhoOut (thetaMiguel β))) p q
  rw [← a_leitura_pelos_cantos_no_kernel, ler_iterate, returns_are_balanced,
    show (ler (rhoOut (thetaMiguel β))).trace = (β : ℂ) from o_peso_da_sonda h0 h1] at hl
  rw [ler_iterate]
  exact hl

theorem same_reading (ρ : M) :
    lift2 (leituraDe projPlus (ler ρ)) = readMirror (lift2 (ler ρ)) := by
  rw [returns_are_balanced, lift_scale, lift_one, read_formula,
    show lift2 (ler ρ) + espelho (lift2 (ler ρ)) = _ from return_signal ρ, smul_smul,
    div_eq_mul_inv, mul_comm (ler ρ).trace]

theorem same_clock {n : ℕ} (φ : CNF n) (β : ℝ) (hb : 0 ≤ β) (k : ℕ) :
    ((passoDaFormula β φ)^[k] 1).trace = (signalSum φ β k : ℂ) := by
  rw [a_soma_lida_e_o_traco β hb, signal_sum_value φ β hb]

theorem separate_channel (x : H4) :
    driver (bellState x) = 0 ↔ selectionCost readMirror x = 0 := by
  rw [stationary_iff_bound, cost_iff_bound]

theorem no_second_jump : jump * jump = 0 ∧ jump * keep = 0 ∧ keep * jump = jump := by
  refine ⟨?_,?_,?_⟩ <;> ext ⟨a,b⟩ ⟨c,d⟩ <;>
    cases a <;> cases b <;> cases c <;> cases d <;>
    simp [Matrix.mul_apply, keep, jump, Fintype.sum_prod_type]

theorem lift_sub (A B : M) : lift2 (A - B) = lift2 A - lift2 B := by
  ext ⟨i,j⟩
  simp [entry, mul_sub]

/-- Exact for every finite time. This statement concerns the readout, not the raw state. -/
theorem read_during_flow (a b t : ℝ) (ρ : M) :
    readMirror (lift2 (fluxoDe projPlus a b t (ler ρ))) =
      lift2 (leituraDe projPlus (ler ρ)) := by
  have ha : readLin (lift2 (ler ρ)) = lift2 (leituraDe projPlus (ler ρ)) :=
    (same_reading ρ).symm
  have hc : readLin (lift2 (leituraDe projPlus (ler ρ))) =
      lift2 (leituraDe projPlus (ler ρ)) := by
    rw [same_reading]
    exact reread _
  change readLin _ = _
  rw [fluxoDe, lift_add, lift_scale, lift_sub, map_add, map_smul, map_sub, ha, hc,
    sub_self, smul_zero, add_zero]

theorem finite_signal (a b t : ℝ) {β : ℝ} (h0 : 0 ≤ β) (h1 : β ≤ 1) (n m : ℕ) :
    readMirror^[m+1] (lift2 (fluxoDe projPlus a b t
      (ler^[n+1] (rhoOut (thetaMiguel β))))) = ((β : ℂ) / 2) • Ω := by
  rw [read_many, ler_iterate, read_during_flow, returns_are_balanced, lift_scale, lift_one,
    show (ler (rhoOut (thetaMiguel β))).trace = (β : ℂ) from o_peso_da_sonda h0 h1]

theorem nonzero_return_differs (ρ : M) (h : (ler ρ).trace ≠ 0) :
    ler ρ ≠ leituraDe projPlus (ler ρ) := by
  rw [returns_are_balanced]
  intro he
  have e := congrArg (fun A : M => A 0 0) he
  have hz : (ler ρ) 0 0 = 0 := by
    simp [ler, Pret, Matrix.mul_apply, Fin.sum_univ_two, Matrix.vecMul, dotProduct]
  simp only [hz, Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul, mul_one] at e
  exact h ((div_eq_zero_iff.mp e.symm).resolve_right (by norm_num))

theorem raw_flow_not_at_limit (a b t : ℝ) {β : ℝ} (h0 : 0 < β) (h1 : β ≤ 1) :
    fluxoDe projPlus a b t (sonda (thetaMiguel β)) ≠
      leituraDe projPlus (sonda (thetaMiguel β)) := by
  have h : (sonda (thetaMiguel β)).trace ≠ 0 := by
    rw [o_peso_da_sonda h0.le h1]
    exact_mod_cast h0.ne'
  have hv : ((Real.exp (-(t * ((a-b)^2/2))) : ℝ) : ℂ) ≠ 0 :=
    Complex.ofReal_ne_zero.mpr (Real.exp_pos _).ne'
  intro he
  rw [fluxoDe, add_eq_left, smul_eq_zero] at he
  exact nonzero_return_differs _ h (sub_eq_zero.mp (he.resolve_left hv))

/-- On any input, first taking both Jones corners and then reading the mirror
    retains exactly the trace, including for non-states. -/
theorem after_both_readings (ρ : M) :
    readMirror (lift2 (leituraDe projPlus ρ)) = (ρ.trace / 2) • Ω := by
  have eq1 : readLin primitive = (2⁻¹ : ℂ) • Ω := by
    change readMirror primitive = _
    rw [read_formula, mirror_completes]
  have eq2 : readLin (lift2 projMinus) = (2⁻¹ : ℂ) • Ω := by
    rw [mirror_is_the_other_corner]
    exact (read_invariant primitive).trans eq1
  change readLin _ = _
  rw [a_leitura_pelos_cantos_no_kernel, lift_add, lift_scale, lift_scale, map_add,
    map_smul, map_smul, eq2]
  change (projPlus * ρ).trace • readLin primitive + _ = _
  rw [eq1, ← add_smul, sum_of_weights, smul_smul, div_eq_mul_inv]

theorem single_is_already_stationary (a b : ℝ) (hne : a ≠ b) :
    silent a b projPlus ∧ selectionCost readMirror primitive ≠ 0 := by
  constructor
  · rw [silent_iff_reading a b hne]
    unfold leituraDe
    rw [hP, hP, Matrix.sub_mul, one_mul, hP, sub_self, zero_mul, add_zero]
  · rw [Ne, cost_iff_bound]
    exact single_not_fixed

end
end Mirror418

#print axioms Mirror418.entry
#print axioms Mirror418.lift_faithful
#print axioms Mirror418.lift_adjoint
#print axioms Mirror418.primitive_pair
#print axioms Mirror418.primitive_ladder
#print axioms Mirror418.J_keeps_the_pair
#print axioms Mirror418.mirror_completes
#print axioms Mirror418.single_not_fixed
#print axioms Mirror418.mirror_mate_unique
#print axioms Mirror418.balanced_iff
#print axioms Mirror418.unique_completion
#print axioms Mirror418.square_is_not_the_mixed_pair
#print axioms Mirror418.primitive_and_phase_generate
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
#print axioms Mirror418.blocks_idem
#print axioms Mirror418.actual_image
#print axioms Mirror418.pure_criterion
#print axioms Mirror418.support_bell
#print axioms Mirror418.bell_criterion
#print axioms Mirror418.word_test
#print axioms Mirror418.parity_forced
#print axioms Mirror418.no_diagonal_selector
#print axioms Mirror418.all_superpositions
#print axioms Mirror418.decay_of_the_cross_term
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
#print axioms Mirror418.restore_is_twice
#print axioms Mirror418.restore_again
#print axioms Mirror418.full_signal
#print axioms Mirror418.only_trace_iff
#print axioms Mirror418.return_signal
#print axioms Mirror418.repeated_return
#print axioms Mirror418.probe_to_pair
#print axioms Mirror418.probe_to_Bell
#print axioms Mirror418.probe_cost
#print axioms Mirror418.probe_reread
#print axioms Mirror418.primitive_coefficient
#print axioms Mirror418.coherence_value
#print axioms Mirror418.signal_sum_value
#print axioms Mirror418.step_and_end
#print axioms Mirror418.discriminant
#print axioms Mirror418.same_coordinates
#print axioms Mirror418.lift_one
#print axioms Mirror418.lift_add
#print axioms Mirror418.lift_scale
#print axioms Mirror418.complement
#print axioms Mirror418.mirror_is_the_other_corner
#print axioms Mirror418.silent_iff_reading
#print axioms Mirror418.balanced_at_rest
#print axioms Mirror418.sum_of_weights
#print axioms Mirror418.scalar_reading
#print axioms Mirror418.intersection
#print axioms Mirror418.return_weights
#print axioms Mirror418.returns_are_balanced
#print axioms Mirror418.probe_convergence
#print axioms Mirror418.same_reading
#print axioms Mirror418.same_clock
#print axioms Mirror418.separate_channel
#print axioms Mirror418.no_second_jump
#print axioms Mirror418.lift_sub
#print axioms Mirror418.read_during_flow
#print axioms Mirror418.finite_signal
#print axioms Mirror418.nonzero_return_differs
#print axioms Mirror418.raw_flow_not_at_limit
#print axioms Mirror418.after_both_readings
#print axioms Mirror418.single_is_already_stationary

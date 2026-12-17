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

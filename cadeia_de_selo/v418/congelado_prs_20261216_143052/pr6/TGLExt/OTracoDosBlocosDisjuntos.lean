import TGLExt.OPassoEOLindblad

/-!
# O traço dos blocos disjuntos é o produto dos traços

A soma lida `Z q φ = Σₓ q^(custoCNF φ x)` é o traço do passo sem salto de `OPassoEOLindblad`
(com `q = (1 − betatgl)^k`). Este módulo prova a única forma honesta, conhecida aqui, de o
traço depender da fórmula sem a soma sobre todas as atribuições de uma vez:

1. `★ o_traco_dos_blocos_disjuntos`: se `φ` só usa letras de `S` e `ψ` só usa letras fora de
   `S`, então `2ⁿ · Z (φ ++ ψ) = Z φ · Z ψ`. O traço normalizado é multiplicativo: blocos sem
   letra comum são independentes.
2. `★ o_traco_do_passo_dos_blocos_disjuntos`: o mesmo no traço de `passoDaFormula`.
3. A PAREDE DO PRODUTO, `★ com_uma_letra_partilhada_o_produto_falha`: com uma só letra
   partilhada (`x` e `¬x`), a igualdade do produto vale se e somente se `q = 1`, isto é, só
   quando não há dissipação.

O QUE NÃO ESTÁ AQUI: a cota superior por condicionamento (com `w` letras partilhadas, somar
`2^w` produtos) e qualquer cota inferior geral. A falha do produto com letra partilhada não é
cota inferior de custo: é a falha DESTA regra. Nada aqui move `AFronteira` ([OPEN]).
Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OTracoDosBlocosDisjuntos

open TGLExt TGLExt.TraducaoTuring TGLExt.OLindbladDaFronteiraEmH4 TGLExt.OPassoEOLindblad

variable {n : ℕ}

/-- A fórmula só usa letras de `S`. -/
def SoLetrasDe (S : Finset (Fin n)) (φ : CNF n) : Prop := ∀ C ∈ φ, ∀ l ∈ C, l.var ∈ S

/-- A fórmula só usa letras fora de `S`. -/
def SoLetrasForaDe (S : Finset (Fin n)) (φ : CNF n) : Prop := ∀ C ∈ φ, ∀ l ∈ C, l.var ∉ S

/-- A soma lida. -/
noncomputable def Z (q : ℝ) (φ : CNF n) : ℝ := ∑ x : Fin n → Bool, q ^ custoCNF φ x

/-- A mistura: `x` nas letras de `S`, `y` nas outras. -/
def mix (S : Finset (Fin n)) (x y : Fin n → Bool) : Fin n → Bool :=
  fun i => if i ∈ S then x i else y i

theorem satisfeita_congr (C : Clausula n) (x y : Fin n → Bool)
    (h : ∀ l ∈ C, x l.var = y l.var) : satisfeita C x = satisfeita C y := by
  unfold satisfeita
  induction C with
  | nil => rfl
  | cons l C ih =>
    simp only [List.any_cons]
    rw [ih (fun l' hl' => h l' (List.mem_cons_of_mem _ hl'))]
    have hl : l.vale x = l.vale y := by
      unfold Literal.vale
      rw [h l (List.mem_cons_self ..)]
    rw [hl]

theorem custo_congr (φ : CNF n) (x y : Fin n → Bool)
    (h : ∀ C ∈ φ, ∀ l ∈ C, x l.var = y l.var) : custoCNF φ x = custoCNF φ y := by
  unfold custoCNF
  apply List.countP_congr
  intro C hC
  rw [satisfeita_congr C x y (h C hC)]

theorem custo_append (φ ψ : CNF n) (x : Fin n → Bool) :
    custoCNF (φ ++ ψ) x = custoCNF φ x + custoCNF ψ x := by
  unfold custoCNF
  exact List.countP_append

/-- A troca das partes é uma involução dos pares de atribuições. -/
def troca (S : Finset (Fin n)) (p : (Fin n → Bool) × (Fin n → Bool)) :
    (Fin n → Bool) × (Fin n → Bool) := (mix S p.1 p.2, mix S p.2 p.1)

theorem troca_involutiva (S : Finset (Fin n)) : Function.Involutive (troca S) := by
  rintro ⟨x, y⟩
  unfold troca mix
  ext i <;> by_cases h : i ∈ S <;> simp [h]

/-- ★ Blocos sem letra comum: o traço normalizado é multiplicativo. -/
theorem o_traco_dos_blocos_disjuntos (S : Finset (Fin n)) (φ ψ : CNF n)
    (hφ : SoLetrasDe S φ) (hψ : SoLetrasForaDe S ψ) (q : ℝ) :
    (2 : ℝ) ^ n * Z q (φ ++ ψ) = Z q φ * Z q ψ := by
  have h1 : Z q φ * Z q ψ
      = ∑ p : (Fin n → Bool) × (Fin n → Bool), q ^ custoCNF (φ ++ ψ) (mix S p.1 p.2) := by
    unfold Z
    rw [Finset.sum_mul_sum, ← Finset.sum_product']
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [custo_append, pow_add]
    have e1 : custoCNF φ (mix S p.1 p.2) = custoCNF φ p.1 :=
      custo_congr φ _ _ fun C hC l hl => by simp [mix, hφ C hC l hl]
    have e2 : custoCNF ψ (mix S p.1 p.2) = custoCNF ψ p.2 :=
      custo_congr ψ _ _ fun C hC l hl => by simp [mix, hψ C hC l hl]
    rw [e1, e2]
  have h2 : ∑ p : (Fin n → Bool) × (Fin n → Bool), q ^ custoCNF (φ ++ ψ) (mix S p.1 p.2)
      = ∑ p : (Fin n → Bool) × (Fin n → Bool), q ^ custoCNF (φ ++ ψ) p.1 :=
    Equiv.sum_comp ((troca_involutiva S).toPerm (troca S))
      (fun p : (Fin n → Bool) × (Fin n → Bool) => q ^ custoCNF (φ ++ ψ) p.1)
  rw [h1, h2, Fintype.sum_prod_type]
  unfold Z
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_pi, Fintype.card_bool,
    Finset.prod_const, Fintype.card_fin, nsmul_eq_mul]
  rw [Finset.mul_sum]
  push_cast
  rfl

/-- ★ O mesmo no traço do passo sem salto de `OPassoEOLindblad`. -/
theorem o_traco_do_passo_dos_blocos_disjuntos (S : Finset (Fin n)) (φ ψ : CNF n)
    (hφ : SoLetrasDe S φ) (hψ : SoLetrasForaDe S ψ) (betatgl : ℝ) (hb : 0 ≤ betatgl) (k : ℕ) :
    (2 : ℂ) ^ n * ((passoDaFormula betatgl (φ ++ ψ))^[k] 1).trace
      = ((passoDaFormula betatgl φ)^[k] 1).trace * ((passoDaFormula betatgl ψ)^[k] 1).trace := by
  have hz : ∀ χ : CNF n, ((passoDaFormula betatgl χ)^[k] 1).trace
      = ((Z ((1 - betatgl) ^ k) χ : ℝ) : ℂ) := fun χ => by
    rw [a_soma_lida_e_o_traco betatgl hb]
    unfold Z
    simp only [pow_mul]
  rw [hz, hz, hz]
  have h := o_traco_dos_blocos_disjuntos S φ ψ hφ hψ ((1 - betatgl) ^ k)
  exact_mod_cast h

/-! ## A parede do produto -/

/-- A letra afirmada. -/
def afirma : CNF 1 := [[⟨0, true⟩]]

/-- A mesma letra negada. -/
def nega : CNF 1 := [[⟨0, false⟩]]

theorem soma_em_uma_letra (f : (Fin 1 → Bool) → ℝ) :
    ∑ x : Fin 1 → Bool, f x = f (fun _ => true) + f (fun _ => false) := by
  rw [← (Equiv.funUnique (Fin 1) Bool).symm.sum_comp f, Fintype.sum_bool]
  rfl

/-- ★ Com uma letra partilhada, o produto dos traços só vale sem dissipação. -/
theorem com_uma_letra_partilhada_o_produto_falha (q : ℝ) :
    (2 : ℝ) ^ 1 * Z q (afirma ++ nega) = Z q afirma * Z q nega ↔ q = 1 := by
  have h1 : Z q (afirma ++ nega) = 2 * q := by
    unfold Z
    rw [soma_em_uma_letra]
    have a : custoCNF (afirma ++ nega) (fun _ : Fin 1 => true) = 1 := by decide
    have b : custoCNF (afirma ++ nega) (fun _ : Fin 1 => false) = 1 := by decide
    rw [a, b]; ring
  have h2 : Z q afirma = 1 + q := by
    unfold Z
    rw [soma_em_uma_letra]
    have a : custoCNF afirma (fun _ : Fin 1 => true) = 0 := by decide
    have b : custoCNF afirma (fun _ : Fin 1 => false) = 1 := by decide
    rw [a, b]; ring
  have h3 : Z q nega = 1 + q := by
    unfold Z
    rw [soma_em_uma_letra]
    have a : custoCNF nega (fun _ : Fin 1 => true) = 1 := by decide
    have b : custoCNF nega (fun _ : Fin 1 => false) = 0 := by decide
    rw [a, b]; ring
  rw [h1, h2, h3]
  constructor
  · intro h
    have : (q - 1) ^ 2 = 0 := by nlinarith
    have := pow_eq_zero_iff (two_ne_zero) |>.mp this
    linarith
  · intro h
    rw [h]; norm_num

end TGLExt.OTracoDosBlocosDisjuntos

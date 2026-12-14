import TGLExt.OHamiltonianoOcultoEOCusto

/-!
# O custo da seleção condicional — não coincidir consigo mesmo

`selectionCost E x = ‖x − E x‖`: zero exatamente quando a inscrição já coincide
com a sua leitura. `ContractionLaw` exige, como campo a demonstrar, a contração
por `1−β` entre seleções sucessivas. O teorema por indução fornece a cota
geométrica `C_k ≤ C_0·(1−β)^k` sem afirmar que toda implementação a satisfaz.

O controlo `Pi_contracao_medida.json` encontra crescimento de nós vivos numa
instância dos pombos; portanto a hipótese não é promovida aqui. Nenhum enunciado
deste módulo afirma P=NP ou uma cota polinomial para SAT.

ESTATUTO: candidato para compilação integral; ainda não selado.
-/

set_option autoImplicit false

namespace TGLExt.SelectionCost

/-- O custo de não coincidir com a própria leitura pela projeção `E`. -/
noncomputable def selectionCost {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (E : X →L[ℝ] X) (x : X) : ℝ := ‖x - E x‖

/-- O custo não é negativo. -/
theorem selectionCost_nonneg {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (E : X →L[ℝ] X) (x : X) : 0 ≤ selectionCost E x :=
  norm_nonneg _

/-- O custo é zero exatamente quando a inscrição já está no Posto do leitor. -/
theorem selectionCost_eq_zero_iff {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (E : X →L[ℝ] X) (x : X) :
    selectionCost E x = 0 ↔ x = E x := by
  unfold selectionCost
  rw [norm_eq_zero, sub_eq_zero]

/-- Uma sequência de seleções com contração geométrica explícita. -/
structure ContractionLaw (X : Type*) [NormedAddCommGroup X] [NormedSpace ℝ X] where
  E : ℕ → X →L[ℝ] X
  x : ℕ → X
  beta : ℝ
  beta_pos : 0 < beta
  beta_lt_one : beta < 1
  contracts : ∀ k : ℕ,
    selectionCost (E (k + 1)) (x (k + 1)) ≤
      (1 - beta) * selectionCost (E k) (x k)

/-- O custo na seleção `k`, lido por uma lei de contração. -/
noncomputable def costAt {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (L : ContractionLaw X) (k : ℕ) : ℝ := selectionCost (L.E k) (L.x k)

/-- ★ COTA GEOMÉTRICA: se a seleção contrai por `1−β`, então `C_k ≤ C_0·(1−β)^k`. -/
theorem contraction_bound {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (L : ContractionLaw X) (k : ℕ) :
    costAt L k ≤ costAt L 0 * (1 - L.beta) ^ k := by
  induction k with
  | zero => simp [costAt]
  | succ k ih =>
      calc
        costAt L (k + 1) ≤ (1 - L.beta) * costAt L k := L.contracts k
        _ = costAt L k * (1 - L.beta) := by ring
        _ ≤ (costAt L 0 * (1 - L.beta) ^ k) * (1 - L.beta) := by
          apply mul_le_mul_of_nonneg_right ih
          linarith [L.beta_lt_one]
        _ = costAt L 0 * (1 - L.beta) ^ (k + 1) := by
          ring

#print axioms selectionCost_nonneg
#print axioms selectionCost_eq_zero_iff
#print axioms contraction_bound

end TGLExt.SelectionCost

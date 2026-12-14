import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic

set_option autoImplicit false

/-!
# A torre de Jones produz Z

A operação atômica é a esperança condicional booleana: eliminar o primeiro bit
pela média das suas duas fibras. Esta é a operação de Jones de peso Markov 1/2
e índice 2. Iterá-la produz a soma normalizada sobre os 2^n Nomes; multiplicar
pelo índice acumulado 2^n devolve a soma sem normalização.

O peso booleano 1/2 não é identificado com β_TGL. O acoplamento entra somente
no peso diagonal `(1 - β)^(k*c(x))`, mantido como parâmetro: nenhum valor de β
é escrito como literal neste módulo.

O que é provado:
1. um degrau satisfaz `sum E(f) = (sum f)/2`;
2. n degraus produzem `(sum f)/(2^n)`;
3. o índice acumulado `2^n` recupera `sum f`;
4. para toda função de custo `c`, isso produz `Z(q) = Σ_x q^(c(x))`;
5. em particular, a torre produz a soma do relógio `(1 - β)^k` para qualquer
   função de custo, qualquer β e qualquer k.

O que NÃO é provado: uma aproximação racional executável, uma representação
polinomial dos resíduos para toda CNF, uma FinTM2 concreta, um polinômio de
transições ou `AFronteira`. Uma esperança condicional sobre uma função global
não vale como uma transição elementar da máquina de fita. Este módulo é uma
ponte algébrica autônoma, sem `sorry` e sem axioma novo.
-/

namespace TGLExt.JonesTowerZ

/-- A esperança condicional booleana: elimina o primeiro bit pela média das
    duas fibras. É a operação atômica da torre de Jones de peso 1/2. -/
noncomputable def bitExpectation {n : ℕ}
    (f : (Fin (n + 1) → Bool) → ℝ) : (Fin n → Bool) → ℝ :=
  fun x => (f (Fin.cons false x) + f (Fin.cons true x)) / 2

/-- A iteração da esperança condicional até o canto escalar. -/
noncomputable def jonesRead : (n : ℕ) → ((Fin n → Bool) → ℝ) → ℝ
  | 0, f => f Fin.elim0
  | n + 1, f => jonesRead n (bitExpectation f)

/-- Uma projeção de Jones divide a soma global pelo índice 2. -/
theorem sum_bitExpectation {n : ℕ} (f : (Fin (n + 1) → Bool) → ℝ) :
    (∑ x : Fin n → Bool, bitExpectation f x) =
      (∑ y : Fin (n + 1) → Bool, f y) / 2 := by
  have hreindex :
      (∑ y : Fin (n + 1) → Bool, f y) =
        ∑ p : Bool × (Fin n → Bool), f (Fin.cons p.1 p.2) := by
    exact (Equiv.sum_comp (Fin.consEquiv (fun _ : Fin (n + 1) => Bool)) f).symm
  rw [hreindex, Fintype.sum_prod_type, Fintype.sum_bool]
  simp [bitExpectation, Finset.sum_add_distrib, ← Finset.sum_div, add_comm]

/-- A torre inteira produz a média sobre os 2^n Nomes; nenhum termo é perdido. -/
theorem jonesRead_eq_normalized (n : ℕ) (f : (Fin n → Bool) → ℝ) :
    jonesRead n f = (∑ x : Fin n → Bool, f x) / (2 : ℝ) ^ n := by
  induction n with
  | zero =>
      change f Fin.elim0 = (∑ x : Fin 0 → Bool, f x) / (2 : ℝ) ^ 0
      rw [pow_zero, div_one, Fintype.sum_unique]
      exact congrArg f (Subsingleton.elim _ _)
  | succ n ih =>
      rw [jonesRead, ih, sum_bitExpectation]
      simp [div_div, pow_succ, mul_comm]

/-- O índice acumulado 2^n recupera a soma não normalizada. -/
theorem two_pow_mul_jonesRead (n : ℕ) (f : (Fin n → Bool) → ℝ) :
    (2 : ℝ) ^ n * jonesRead n f = ∑ x : Fin n → Bool, f x := by
  rw [jonesRead_eq_normalized]
  have h : (2 : ℝ) ^ n ≠ 0 := pow_ne_zero _ (by norm_num)
  exact mul_div_cancel₀ _ h

/-- A torre produz a função de partição de QUALQUER custo finito. -/
theorem jones_produces_Z (n : ℕ) (c : (Fin n → Bool) → ℕ) (q : ℝ) :
    (2 : ℝ) ^ n * jonesRead n (fun x => q ^ (c x)) =
      ∑ x : Fin n → Bool, q ^ (c x) :=
  two_pow_mul_jonesRead n _

/-- Forma normalizada da produção de Z pela torre. -/
theorem jones_produces_normalized_Z (n : ℕ) (c : (Fin n → Bool) → ℕ) (q : ℝ) :
    jonesRead n (fun x => q ^ (c x)) =
      (∑ x : Fin n → Bool, q ^ (c x)) / (2 : ℝ) ^ n :=
  jonesRead_eq_normalized n _

/-- A leitura do relógio β é produzida pela torre, sem literal e sem
    hipótese sobre a existência de uma solução. -/
theorem jones_produces_beta_Z (n : ℕ) (c : (Fin n → Bool) → ℕ)
    (β : ℝ) (k : ℕ) :
    (2 : ℝ) ^ n * jonesRead n (fun x => (1 - β) ^ (k * c x)) =
      ∑ x : Fin n → Bool, (1 - β) ^ (k * c x) :=
  two_pow_mul_jonesRead n _

/-- A mesma leitura β na escala normalizada usada pelo relógio. -/
theorem jones_produces_normalized_beta_Z (n : ℕ) (c : (Fin n → Bool) → ℕ)
    (β : ℝ) (k : ℕ) :
    jonesRead n (fun x => (1 - β) ^ (k * c x)) =
      (∑ x : Fin n → Bool, (1 - β) ^ (k * c x)) / (2 : ℝ) ^ n :=
  jonesRead_eq_normalized n _

end TGLExt.JonesTowerZ

#print axioms TGLExt.JonesTowerZ.sum_bitExpectation
#print axioms TGLExt.JonesTowerZ.jonesRead_eq_normalized
#print axioms TGLExt.JonesTowerZ.two_pow_mul_jonesRead
#print axioms TGLExt.JonesTowerZ.jones_produces_Z
#print axioms TGLExt.JonesTowerZ.jones_produces_normalized_Z
#print axioms TGLExt.JonesTowerZ.jones_produces_beta_Z
#print axioms TGLExt.JonesTowerZ.jones_produces_normalized_beta_Z

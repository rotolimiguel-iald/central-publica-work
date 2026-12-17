import TGLExt.OPassoEOFim
import TGLExt.OLindbladDaFronteiraEmH4

/-!
# O passo `1 − betatgl` de `OPassoEOFim` é o fluxo sem salto do Lindblad da fronteira (candidato, 15/12/2026)

A ponte formal que faltava entre `OPassoEOFim` (o peso `(1 − β)^(k · custoCNF φ x)`) e
`OLindbladDaFronteiraEmH4` (o salto `√betatgl · √K`).

O sistema: os estados são as atribuições `Fin n → Bool`. Cada cláusula `C` da fórmula dá um
gerador modular `K_C`, o projetor das atribuições que a violam (`viola C`), e um salto
`√betatgl · K_C`. Um PASSO DA FÓRMULA é a composição dos passos SEM SALTO de todas as
cláusulas (`passoDaFormula`).

* `★ o_passo_da_formula_na_populacao`: um passo multiplica a população da atribuição `x`
  por `(1 − betatgl)^(custoCNF φ x)`.
* `★ depois_de_k_passos_o_peso_e_o_de_OPassoEOFim`: depois de `k` passos, por
  `(1 − betatgl)^(k · custoCNF φ x)`. É, letra por letra, o peso de `OPassoEOFim`.
* `o_nome_fica_inteiro_no_lindblad`: a atribuição que não viola nada guarda a população.
* `a_soma_lida_e_o_traco`: partindo da identidade (todas as atribuições com peso 1), o
  traço depois de `k` passos é a soma lida `∑ₓ (1 − betatgl)^(k · custoCNF φ x)`.
* `★ o_ciclo_fecha_no_traco`: com `0 ≤ betatgl < 1`, o traço depois de `k` passos sem salto
  decide TODA fórmula de `n` variáveis (`SAT φ ↔ 1 ≤ traço`) se e somente se
  `n · ln 2 < k · (−ln (1 − betatgl))`. É `OPassoEOFim.o_passo_um_menos_beta_fecha_o_ciclo`
  dito no estado.

O QUE ISTO DIZ E O QUE NÃO DIZ: o passo de `OPassoEOFim` é a parte SEM SALTO do gerador de
Lindblad com um salto por cláusula; por isso o traço cai (é a soma lida). O gerador
completo devolve no salto o que o passo tirou e preserva o traço
(`OLindbladDaFronteiraEmH4.o_passo_sem_salto_e_o_que_o_salto_devolve`). Como em
`OPassoEOFim`: o passo age sobre os `2ⁿ` pesos de uma vez; contar passos não é contar
letras de máquina. Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OPassoEOLindblad

open Matrix
open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.OLindbladDaFronteiraEmH4

variable {n : ℕ}

/-- As atribuições que violam a cláusula. -/
def viola (C : Clausula n) : (Fin n → Bool) → Bool := fun x => !(satisfeita C x)

/-- Um passo da fórmula: o passo sem salto de cada cláusula, com o salto `√betatgl · K_C`. -/
noncomputable def passoDaFormula (betatgl : ℝ) (φ : CNF n)
    (ρ : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) : Matrix (Fin n → Bool) (Fin n → Bool) ℂ :=
  (φ.map viola).foldr (fun S σ => semSalto betatgl (ind S) σ) ρ

/-- ★ Um passo multiplica a população de `x` por `(1 − betatgl)^(custoCNF φ x)`. -/
theorem o_passo_da_formula_na_populacao (betatgl : ℝ) (hb : 0 ≤ betatgl) (φ : CNF n)
    (ρ : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) (x : Fin n → Bool) :
    passoDaFormula betatgl φ ρ x x = (((1 - betatgl) ^ custoCNF φ x : ℝ) : ℂ) * ρ x x := by
  unfold passoDaFormula
  rw [o_passo_de_muitos_saltos betatgl hb]
  have h : (φ.map viola).countP (fun S => S x) = custoCNF φ x := by
    rw [List.countP_map]
    rfl
  rw [h]

/-- ★ Depois de `k` passos: o peso de `OPassoEOFim`. -/
theorem depois_de_k_passos_o_peso_e_o_de_OPassoEOFim (betatgl : ℝ) (hb : 0 ≤ betatgl)
    (φ : CNF n) (k : ℕ) (ρ : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) (x : Fin n → Bool) :
    ((passoDaFormula betatgl φ)^[k] ρ) x x
      = (((1 - betatgl) ^ (k * custoCNF φ x) : ℝ) : ℂ) * ρ x x := by
  induction k generalizing ρ with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply, ih, o_passo_da_formula_na_populacao betatgl hb]
    rw [Nat.succ_mul, pow_add]
    push_cast
    ring

/-- O Nome fica inteiro: a atribuição que não viola nada guarda a população. -/
theorem o_nome_fica_inteiro_no_lindblad (betatgl : ℝ) (hb : 0 ≤ betatgl) (φ : CNF n) (k : ℕ)
    (ρ : Matrix (Fin n → Bool) (Fin n → Bool) ℂ) (x : Fin n → Bool)
    (hx : custoCNF φ x = 0) : ((passoDaFormula betatgl φ)^[k] ρ) x x = ρ x x := by
  rw [depois_de_k_passos_o_peso_e_o_de_OPassoEOFim betatgl hb, hx]
  simp

/-- A soma lida é o traço do estado depois de `k` passos, partindo da identidade. -/
theorem a_soma_lida_e_o_traco (betatgl : ℝ) (hb : 0 ≤ betatgl) (φ : CNF n) (k : ℕ) :
    ((passoDaFormula betatgl φ)^[k] 1).trace
      = ((∑ x : Fin n → Bool, (1 - betatgl) ^ (k * custoCNF φ x) : ℝ) : ℂ) := by
  unfold Matrix.trace
  push_cast
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [diag_apply, depois_de_k_passos_o_peso_e_o_de_OPassoEOFim betatgl hb]
  simp

/-- ★ O ciclo fecha no traço: o traço depois de `k` passos sem salto decide toda fórmula se
    e somente se os passos pagam a carga. -/
theorem o_ciclo_fecha_no_traco (n : ℕ) (betatgl : ℝ) (hb : 0 ≤ betatgl) (hb1 : betatgl < 1)
    (k : ℕ) :
    (∀ φ : CNF n, (SAT φ ↔ 1 ≤ (((passoDaFormula betatgl φ)^[k] 1).trace).re))
      ↔ (n : ℝ) * Real.log 2 < (k : ℝ) * (-Real.log (1 - betatgl)) := by
  rw [← OPassoEOFim.o_passo_um_menos_beta_fecha_o_ciclo n betatgl hb1 k]
  have h : ∀ φ : CNF n, (((passoDaFormula betatgl φ)^[k] 1).trace).re
      = ∑ x : Fin n → Bool, (1 - betatgl) ^ (k * custoCNF φ x) := fun φ => by
    rw [a_soma_lida_e_o_traco betatgl hb, Complex.ofReal_re]
  simp only [h]

end TGLExt.OPassoEOLindblad

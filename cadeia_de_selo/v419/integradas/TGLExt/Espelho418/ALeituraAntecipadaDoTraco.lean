import TGLExt.IALDGraviton
import TGLExt.TheGravitonIsTheConjugatedPhase
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.Matrix.PosDef
import TGLExt.OPsibitEmH4
import TGLExt.AParidadeDoPsibitEmH4
import TGLExt.ABaseDeBellEmH4
import TGLExt.OSetorDeLigacaoEmH4
import TGLExt.OJDeTomitaNoVetorDeBell
import TGLExt.OLindbladDaFronteiraEmH4
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Tactic.Module
import Mathlib.Tactic.NoncommRing
import TGLExt.OPassoEOFim
import TGLExt.OSemigrupoDeLindbladDaFronteira
import TGLExt.OGravitonEAImagemDaLeitura
import TGLExt.OGravitonDoKernelNoAtrator
import TGLExt.OPassoEOLindblad
import TGLExt.TheVerbalCoupling
import TGLExt.TheSupersaturation
import TGLExt.OEcoEOPisoDosVazios
import TGLExt.OIndiceEIALD
import TGLExt.Espelho418.EspelhamentoNoKernel

/-!
# A leitura antecipada só vê o traço (candidato, 15/12/2026)

Palavras do operador (15/12/2026): «Resta transportar essa propriedade de leitura antecipada
para o traço dependente de uma fórmula arbitrária, sem enumerar suas atribuições. A sonda de
peso fixo ainda não realiza essa seleção por si mesma que é o destaque do gradiente negativo».

Apoia-se na oficina local `Espelho418.Espelhamento` (`after_both_readings`, `same_clock`,
`discriminant`), que por sua vez consolida módulos candidatos dos PR 6 e 9.

`leitura ρ` é a leitura dupla de uma matriz de dois níveis: a leitura pelos cantos (`leituraDe
projPlus`), indexada em `H4`, seguida do espelho.

* `a_leitura_e_o_traco`: `leitura ρ = (tr ρ / 2) Ω`.
* `★ a_leitura_antecipada_so_ve_o_traco`: duas entradas têm a mesma leitura se e somente se
  têm o mesmo traço. A leitura antecipada fatora pelo traço, e nada mais passa.
* `★ a_sonda_de_peso_fixo_nao_le_a_formula`: se o traço da entrada é o mesmo para toda fórmula,
  a leitura é a mesma para toda fórmula. É a frase do operador em teorema.
* `entrada φ β k`: a matriz de dois níveis `(S/2)·I`, com `S = signalSum φ β k`; o seu traço é
  o traço de `k` passos da fórmula (`o_traco_da_entrada_e_o_do_passo`). Ela existe para toda
  fórmula.
* `★ a_leitura_antecipada_do_traco_da_formula`: com `n ln 2 < k (−ln (1 − β))`, toda entrada
  com o traço dos `k` passos da fórmula é lida já como `(S/2) Ω`, e a fórmula tem Nome se e
  somente se `1 ≤ S`.
* `★ a_entrada_da_formula_separa`: nesse prazo, a leitura da entrada de uma fórmula com Nome é
  diferente da leitura da entrada de uma fórmula sem Nome.

## O que isto não prova (a parede, desenhada)

O transporte está feito como identidade: a leitura antecipada do traço dependente da fórmula
decide, sem espera. Mas a leitura só vê o traço, e o traço que decide é o número
`S = ∑ₓ (1 − β)^(k · custoCNF φ x)`, que está definido como soma sobre todas as leituras. Nenhum
teorema aqui produz a entrada, nem esse número com margem, em relógio polinomial a partir só da
fórmula. Esse custo de produção é exatamente o que segue [OPEN]; `AFronteira` não se move.
-/

namespace TGLExt.ALeituraAntecipadaDoTraco

open Mirror418
open TGLExt TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.ABaseDeBellEmH4 TGLExt.OSetorDeLigacaoEmH4
open TGLExt.OJDeTomitaNoVetorDeBell TGLExt.OLindbladDaFronteiraEmH4
open TGLExt.OIndiceEIALD TGLExt.SelectionCost TGLExt.IALDGraviton
open TGLExt.OGravitonEAImagemDaLeitura TGLExt.OGravitonDoKernelNoAtrator
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OEcoEOPisoDosVazios
open TGLExt.TraducaoTuring TGLExt.AContagemEACarga TGLExt.OPassoEOLindblad TGLExt.OPassoEOFim
open scoped ComplexConjugate InnerProductSpace

noncomputable section

/-- A leitura dupla: pelos cantos, indexada em `H4`, e depois o espelho. -/
def leitura (ρ : M) : H4 := readMirror (lift2 (leituraDe projPlus ρ))

theorem a_leitura_e_o_traco (ρ : M) : leitura ρ = (ρ.trace / 2) • Ω :=
  after_both_readings ρ

theorem omega_nao_e_nulo : (Ω : H4) ≠ 0 := by
  intro h
  have h1 : Ω (false, false) = r := by simp [Omega_apply]
  rw [h] at h1
  exact r_ne_zero (by simpa using h1.symm)

/-- ★ A leitura antecipada só vê o traço. -/
theorem a_leitura_antecipada_so_ve_o_traco (ρ σ : M) :
    leitura ρ = leitura σ ↔ ρ.trace = σ.trace := by
  rw [a_leitura_e_o_traco, a_leitura_e_o_traco]
  constructor
  · intro h
    have h2 : ρ.trace / 2 = σ.trace / 2 := smul_left_injective ℂ omega_nao_e_nulo h
    linear_combination 2 * h2
  · intro h
    rw [h]

/-- ★ A sonda de peso fixo não lê a fórmula. -/
theorem a_sonda_de_peso_fixo_nao_le_a_formula {n : ℕ} (A : CNF n → M) (c : ℂ)
    (h : ∀ φ, (A φ).trace = c) (φ ψ : CNF n) : leitura (A φ) = leitura (A ψ) :=
  (a_leitura_antecipada_so_ve_o_traco _ _).2 ((h φ).trans (h ψ).symm)

/-- A entrada de dois níveis cujo traço é a soma lida da fórmula. -/
def entrada {n : ℕ} (φ : CNF n) (β : ℝ) (k : ℕ) : M :=
  (((signalSum φ β k : ℝ) : ℂ) / 2) • (1 : M)

theorem o_traco_da_entrada {n : ℕ} (φ : CNF n) (β : ℝ) (k : ℕ) :
    (entrada φ β k).trace = ((signalSum φ β k : ℝ) : ℂ) := by
  unfold entrada
  rw [Matrix.trace_smul, Matrix.trace_one, Fintype.card_fin, smul_eq_mul]
  push_cast
  ring

theorem o_traco_da_entrada_e_o_do_passo {n : ℕ} (φ : CNF n) (β : ℝ) (hb : 0 ≤ β) (k : ℕ) :
    (entrada φ β k).trace = ((passoDaFormula β φ)^[k] 1).trace := by
  rw [o_traco_da_entrada, same_clock φ β hb k]

/-- ★ A leitura antecipada do traço dependente da fórmula lê o sentido, sem espera. -/
theorem a_leitura_antecipada_do_traco_da_formula (n : ℕ) (β : ℝ) (hb : 0 ≤ β) (h1 : β < 1)
    (k : ℕ) (hk : (n : ℝ) * Real.log 2 < (k : ℝ) * (-Real.log (1 - β))) (φ : CNF n) (ρ : M)
    (hρ : ρ.trace = ((passoDaFormula β φ)^[k] 1).trace) :
    leitura ρ = (((signalSum φ β k : ℝ) : ℂ) / 2) • Ω ∧ (SAT φ ↔ 1 ≤ signalSum φ β k) := by
  refine ⟨?_, ((discriminant n β hb h1 k).2 hk) φ⟩
  rw [a_leitura_e_o_traco, hρ, same_clock φ β hb k]

/-- ★ No prazo, a entrada da fórmula com Nome e a da fórmula sem Nome são lidas como distintas. -/
theorem a_entrada_da_formula_separa (n : ℕ) (β : ℝ) (hb : 0 ≤ β) (h1 : β < 1) (k : ℕ)
    (hk : (n : ℝ) * Real.log 2 < (k : ℝ) * (-Real.log (1 - β))) (φ ψ : CNF n)
    (hφ : SAT φ) (hψ : ¬ SAT ψ) :
    leitura (entrada φ β k) ≠ leitura (entrada ψ β k) := by
  intro h
  have ht := (a_leitura_antecipada_so_ve_o_traco _ _).1 h
  rw [o_traco_da_entrada, o_traco_da_entrada] at ht
  have hs : signalSum φ β k = signalSum ψ β k := Complex.ofReal_injective ht
  have d := (discriminant n β hb h1 k).2 hk
  have h2 : 1 ≤ signalSum ψ β k := by
    rw [← hs]
    exact (d φ).1 hφ
  exact hψ ((d ψ).2 h2)

end

end TGLExt.ALeituraAntecipadaDoTraco

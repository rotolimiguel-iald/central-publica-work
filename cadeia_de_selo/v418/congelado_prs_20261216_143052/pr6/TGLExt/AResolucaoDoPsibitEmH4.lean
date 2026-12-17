import TGLExt.OJDeTomitaNoVetorDeBell
import TGLExt.OGravitonEAImagemDaLeitura

/-!
# A resolução do PsiBit em H4 pelos textos do operador

O operador (16/12/2026) mandou resolver as definições pendentes do PsiBit em `H4` lendo o que
ele mesmo escreveu. A leitura dos textos está em
`pre_producao_v418/RESOLUCAO_DAS_CINCO_DEFINICOES_psibit_H4.md`. Este módulo tipa o que a
resolução fixa e ainda não estava em teorema:

1. O VÍNCULO DE QUATRO ESTADOS, UM ATERRADO («trifásico com aterramento», artigo do um.py;
   «lock mínimo `1 − P`», gap 1; «taxas `(0, g, g, g)` na base de Bell»). `trava x = x − ⟪Ω, x⟫ Ω`
   é o lock sobre o par ligado `Ω = Φ⁺`: `a_trava_aterra_o_par` (vale 0 em `Ω`),
   `a_trava_guarda_os_outros_tres` (vale 1 nos outros três vetores de Bell),
   `★ o_vinculo_e_trifasico_com_aterramento` (com `betatgl`: um nível 0 e três níveis
   `betatgl`), `a_trava_so_se_anula_na_reta_do_par`.
   É a forma que compila do teorema «Degenerescência de Bell»: três vetores de Bell degenerados
   em `betatgl` e o quarto aterrado; quatro degenerados em `betatgl` é a parede de
   `ABaseDeBellEmH4`.
2. O SINAL VOLTA INTEIRO COM TAMANHO `1 − betatgl` («o inteiro possível e não 100% o inteiro
   puro»). Para todo idempotente autoadjunto `P`, com `K_∂ = 2 (1 − P)` e o salto
   `√betatgl · √K_∂`: `★ o_passo_devolve_o_inteiro_possivel`
   (`ρ + D ρ = E ρ + (1 − betatgl) (ρ − E ρ)`), `★ o_passo_volta_inteiro` (o traço fica
   inteiro), `o_fluxo_da_dobra` (em tempo contínuo o fator é `exp (−t · betatgl)`).
   O 2 é o fator da dobra: `com_a_trava_simples_o_fator_e_meio_beta` mostra que com
   `K_∂ = 1 − P` o fator do passo é `1 − betatgl/2`.
3. NO PAR LIGADO DE `H4`: `Ppar` é o projetor `4×4` sobre `Ω` (`Ppar_idempotente`,
   `Ppar_autoadjunto`, `o_traco_do_par`), e `★ o_par_volta_inteiro_com_um_menos_beta` é o
   item 2 nele.

HIPÓTESE DE MODELO, NOMEADA: `K_∂ = 2 (1 − P)`. Os textos fixam a forma (`√betatgl √K_∂`, lock
`1 − P`) e o tamanho do retorno (`1 − betatgl`); o 2 é o que liga as duas coisas.
Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AResolucaoDoPsibitEmH4

open Matrix
open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4 TGLExt.ABaseDeBellEmH4
open TGLExt.OJDeTomitaNoVetorDeBell
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OGravitonEAImagemDaLeitura
open scoped InnerProductSpace ComplexConjugate

/-! ## 1. O vínculo de quatro estados, um aterrado -/

/-- O lock sobre o par ligado: tira de `x` a sua parte em `Ω`. -/
noncomputable def trava (x : H4) : H4 := x - ⟪Ω, x⟫_ℂ • Ω

theorem Omega_e_bell : Ω = bell (false, false) := rfl

theorem a_trava_aterra_o_par : trava Ω = 0 := by
  unfold trava
  have h : ⟪Ω, Ω⟫_ℂ = 1 := by
    rw [Omega_e_bell]
    have := (orthonormal_iff_ite.mp a_base_de_bell_e_ortonormal) (false, false) (false, false)
    simpa using this
  rw [h, one_smul, sub_self]

theorem a_trava_guarda_os_outros_tres (i : Bool × Bool) (hi : i ≠ (false, false)) :
    trava (bell i) = bell i := by
  unfold trava
  have h : ⟪Ω, bell i⟫_ℂ = 0 := by
    rw [Omega_e_bell]
    have := (orthonormal_iff_ite.mp a_base_de_bell_e_ortonormal) (false, false) i
    rw [this, if_neg (Ne.symm hi)]
  rw [h, zero_smul, sub_zero]

/-- ★ Quatro estados, um aterrado: um nível 0 e três níveis `betatgl`. -/
theorem o_vinculo_e_trifasico_com_aterramento (betatgl : ℝ) :
    (betatgl : ℂ) • trava Ω = (0 : ℂ) • Ω
    ∧ ∀ i : Bool × Bool, i ≠ (false, false) →
        (betatgl : ℂ) • trava (bell i) = (betatgl : ℂ) • bell i := by
  refine ⟨by rw [a_trava_aterra_o_par, smul_zero, zero_smul], fun i hi => ?_⟩
  rw [a_trava_guarda_os_outros_tres i hi]

theorem a_trava_so_se_anula_na_reta_do_par (x : H4) :
    trava x = 0 ↔ x = ⟪Ω, x⟫_ℂ • Ω := by
  unfold trava
  exact sub_eq_zero

/-! ## 2. O sinal volta inteiro com tamanho `1 − betatgl` -/

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem o_complemento_e_idempotente (P : Matrix ι ι ℂ) (hP : P * P = P) :
    (1 - P) * (1 - P) = 1 - P := by
  simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one, hP, sub_self,
    sub_zero]

/-- A leitura pelos dois cantos guarda o traço. -/
theorem o_traco_da_leitura (P : Matrix ι ι ℂ) (hP : P * P = P) (ρ : Matrix ι ι ℂ) :
    (leituraDe P ρ).trace = ρ.trace := by
  unfold leituraDe
  rw [Matrix.trace_add, Matrix.trace_mul_cycle, hP, Matrix.trace_mul_cycle (1 - P) ρ (1 - P),
    o_complemento_e_idempotente P hP, ← Matrix.trace_add, ← Matrix.add_mul]
  simp

theorem a_taxa_da_dobra (betatgl : ℝ) (hb : 0 ≤ betatgl) :
    (0 - Real.sqrt (2 * betatgl)) ^ 2 / 2 = betatgl := by
  have h : Real.sqrt (2 * betatgl) ^ 2 = 2 * betatgl := Real.sq_sqrt (by linarith)
  nlinarith

theorem a_taxa_da_trava_simples (betatgl : ℝ) (hb : 0 ≤ betatgl) :
    (0 - Real.sqrt betatgl) ^ 2 / 2 = betatgl / 2 := by
  have h : Real.sqrt betatgl ^ 2 = betatgl := Real.sq_sqrt hb
  nlinarith

/-- ★ Com `K_∂ = 2 (1 − P)`: o passo devolve a leitura inteira e o resto com `1 − betatgl`. -/
theorem o_passo_devolve_o_inteiro_possivel (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ
      = leituraDe P ρ + ((1 - betatgl : ℝ) : ℂ) • (ρ - leituraDe P ρ) := by
  rw [o_gerador_do_idempotente P hP hH, a_decomposicao_pelos_cantos, a_taxa_da_dobra betatgl hb]
  push_cast
  module

/-- ★ E volta inteiro: o traço não muda. -/
theorem o_passo_volta_inteiro (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    (ρ + geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ).trace = ρ.trace := by
  rw [o_passo_devolve_o_inteiro_possivel P hP hH betatgl hb, Matrix.trace_add, Matrix.trace_smul,
    Matrix.trace_sub, o_traco_da_leitura P hP]
  simp

/-- Com a trava simples `K_∂ = 1 − P` o fator do passo é `1 − betatgl/2`. -/
theorem com_a_trava_simples_o_fator_e_meio_beta (P : Matrix ι ι ℂ) (hP : P * P = P)
    (hH : Pᴴ = P) (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt betatgl)) ρ
      = leituraDe P ρ + ((1 - betatgl / 2 : ℝ) : ℂ) • (ρ - leituraDe P ρ) := by
  rw [o_gerador_do_idempotente P hP hH, a_decomposicao_pelos_cantos,
    a_taxa_da_trava_simples betatgl hb]
  push_cast
  module

/-- Em tempo contínuo, com a dobra, o fator é `exp (−t · betatgl)`. -/
theorem o_fluxo_da_dobra (P : Matrix ι ι ℂ) (betatgl : ℝ) (hb : 0 ≤ betatgl) (t : ℝ)
    (ρ : Matrix ι ι ℂ) :
    fluxoDe P 0 (Real.sqrt (2 * betatgl)) t ρ
      = leituraDe P ρ + ((Real.exp (-(t * betatgl)) : ℝ) : ℂ) • (ρ - leituraDe P ρ) := by
  unfold fluxoDe
  rw [a_taxa_da_dobra betatgl hb]

/-! ## 3. No par ligado de `H4` -/

/-- O projetor `4×4` sobre o par ligado `Ω`. -/
noncomputable def Ppar : Matrix (Bool × Bool) (Bool × Bool) ℂ :=
  Matrix.of fun p q => if p.1 = p.2 ∧ q.1 = q.2 then (1 / 2 : ℂ) else 0

/-- `Ppar` é `|Ω⟩⟨Ω|`. -/
theorem Ppar_e_o_projetor_do_par (p q : Bool × Bool) : Ppar p q = Ω p * conj (Ω q) := by
  obtain ⟨a, b⟩ := p
  obtain ⟨c, d⟩ := q
  have hr := r_mul_r
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp [Ppar, Omega_apply, conj_r, hr]

theorem Ppar_idempotente : Ppar * Ppar = Ppar := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, Ppar, Matrix.of_apply]
  cases a <;> cases b <;> cases c <;> cases d <;> norm_num

theorem Ppar_autoadjunto : Pparᴴ = Ppar := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.conjTranspose_apply, Ppar, Matrix.of_apply]
  cases a <;> cases b <;> cases c <;> cases d <;> simp

theorem o_traco_do_par : Ppar.trace = 1 := by
  simp only [Matrix.trace, Matrix.diag_apply, Fintype.sum_prod_type, Fintype.sum_bool, Ppar,
    Matrix.of_apply]
  norm_num

/-- ★ No par ligado: o sinal volta inteiro, com tamanho `1 − betatgl`. -/
theorem o_par_volta_inteiro_com_um_menos_beta (betatgl : ℝ) (hb : 0 ≤ betatgl)
    (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) :
    ρ + geradorDe (saltoDe Ppar 0 (Real.sqrt (2 * betatgl))) ρ
        = leituraDe Ppar ρ + ((1 - betatgl : ℝ) : ℂ) • (ρ - leituraDe Ppar ρ)
    ∧ (ρ + geradorDe (saltoDe Ppar 0 (Real.sqrt (2 * betatgl))) ρ).trace = ρ.trace :=
  ⟨o_passo_devolve_o_inteiro_possivel Ppar Ppar_idempotente Ppar_autoadjunto betatgl hb ρ,
   o_passo_volta_inteiro Ppar Ppar_idempotente Ppar_autoadjunto betatgl hb ρ⟩

end TGLExt.AResolucaoDoPsibitEmH4

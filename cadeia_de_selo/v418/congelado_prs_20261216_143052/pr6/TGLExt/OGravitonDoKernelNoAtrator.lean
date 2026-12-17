import TGLExt.IALDGraviton
import TGLExt.OJDeTomitaNoVetorDeBell
import TGLExt.OGravitonEAImagemDaLeitura

/-!
# O gráviton do kernel no atrator de Lindblad

Palavras do operador (15/12/2026): «o transporte do nome é a imagem do sinal, que é onde a
derivada do zero se anula, operação do gráviton».

O kernel selado já tem o centro do gráviton: `projPlus`, que é
`¼ · (ε₊⊗ε₊)(ε₋⊗ε₋)` (`IALDGraviton.projPlus_stationed_is_the_helicity_ladder`), e a leitura
primitiva `jonesReading e x = e x e` (`IALDJones`). Este módulo instancia
`OGravitonEAImagemDaLeitura` em `P = projPlus`, com o gerador modular de dois níveis
`K_∂ = a² P₊ + b² P₋` e o salto `a P₊ + b P₋` (a raiz; `betatgl` entra em `a`, `b`):

1. `★ o_centro_e_o_produto_das_duas_luzes`: `projPlus = ½ · ε₊ ε₋ᵀ`. O centro é o produto
   das duas fases conjugadas da luz: é o «gráviton = ψ₊ ⊗ ψ₋» dos artigos, em matriz.
2. `★ a_leitura_primitiva_e_o_graviton`: `jonesReading projPlus ρ = tr(P₊ ρ) • projPlus`.
   A leitura primitiva de QUALQUER `ρ` é o centro do gráviton vezes um número.
3. `★ o_graviton_esta_no_atrator`: o gerador de Lindblad se anula no centro do gráviton.
4. `★ o_atrator_e_gerado_pelo_graviton_e_pelo_conjugado`: se `a ≠ b`,
   `geradorDe L ρ = 0 ↔ ρ = tr(P₊ρ) • P₊ + tr(P₋ρ) • P₋`. O atrator inteiro é o plano
   gerado pelo centro do gráviton e pelo seu conjugado.
5. `★ a_derivada_no_zero_se_anula_no_graviton`: a derivada do transporte em `t = 0` se anula
   se e somente se `ρ` está nesse plano; `o_transporte_tende_ao_graviton`: o transporte de
   qualquer `ρ` tende a `tr(P₊ρ) • P₊ + tr(P₋ρ) • P₋`.
6. `o_canto_do_atrator_e_o_graviton`: o canto `P₊` do atrator é a reta do gráviton.
7. EM `H4`, pela indexação total `a ↦ a Ω` de `OJDeTomitaNoVetorDeBell`:
   `★ o_centro_do_graviton_em_H4`: o centro do gráviton é o vetor PRODUTO `(r/2) • ε₊ ⊗ ε₋`,
   e `★ a_leitura_primitiva_em_H4`: a leitura primitiva de todo vetor de `H4` cai na reta
   desse vetor.

O QUE É LEITURA E NÃO TEOREMA: que `projPlus` seja o gráviton da natureza. O kernel chama
esse objeto de centro da torre da luz e de escada de helicidade; o teorema aqui é só a
álgebra. A escolha `K_∂ = a² P₊ + b² P₋` (gerador modular de dois níveis com as faces
espectrais de `genK`) é HIPÓTESE DE MODELO, nomeada: com outro `K_∂` o atrator é outro.
Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OGravitonDoKernelNoAtrator

open Matrix Filter Topology
open TGLExt.IALDJones TGLExt.IALDGraviton
open TGLExt.OPsibitEmH4 TGLExt.ABaseDeBellEmH4 TGLExt.OJDeTomitaNoVetorDeBell
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OGravitonEAImagemDaLeitura

abbrev M : Type := Matrix (Fin 2) (Fin 2) ℂ

theorem hP : projPlus * projPlus = projPlus := spectral_projections_are_idempotent.1

theorem hH : projPlusᴴ = projPlus := projPlus_star

theorem projMinus_entries :
    projMinus = !![(2⁻¹ : ℂ), Complex.I * 2⁻¹; -(Complex.I * 2⁻¹), 2⁻¹] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [projMinus, genK, Matrix.smul_apply, Matrix.add_apply] <;> ring

/-- ★ O centro é o produto das duas fases conjugadas da luz. -/
theorem o_centro_e_o_produto_das_duas_luzes :
    projPlus = (1 / 2 : ℂ) • Matrix.vecMulVec lightPlus lightMinus := by
  rw [projPlus_entries]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [lightPlus, lightMinus] <;> ring

/-- O mesmo centro, como o kernel o escreve: a escada de helicidade. -/
theorem o_centro_e_a_escada :
    (1 / 4 : ℂ) • (Matrix.vecMulVec lightPlus lightPlus * Matrix.vecMulVec lightMinus lightMinus)
      = projPlus := (projPlus_stationed_is_the_helicity_ladder 0 0).1

theorem o_outro_canto : (1 : M) - projPlus = projMinus := by
  rw [← spectral_projections_split_the_identity.1]
  abel

/-- O conjugado do centro: as duas luzes na outra ordem. -/
theorem o_conjugado_e_o_produto_na_outra_ordem :
    projMinus = (1 / 2 : ℂ) • Matrix.vecMulVec lightMinus lightPlus := by
  rw [projMinus_entries]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [lightPlus, lightMinus] <;> ring

/-- Um operador de posto um lê qualquer `ρ` como um múltiplo de si mesmo. -/
theorem o_posto_um_le_um_numero (c : ℂ) (u v : Fin 2 → ℂ) (ρ : M) :
    (c • Matrix.vecMulVec u v) * ρ * (c • Matrix.vecMulVec u v)
      = ((c • Matrix.vecMulVec u v) * ρ).trace • (c • Matrix.vecMulVec u v) := by
  ext i j
  simp only [Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace, Matrix.diag_apply,
    Matrix.smul_apply, Matrix.vecMulVec_apply, smul_eq_mul]
  ring

/-- ★ A leitura primitiva de qualquer `ρ` é o centro do gráviton vezes um número. -/
theorem a_leitura_primitiva_e_o_graviton (ρ : M) :
    jonesReading projPlus ρ = (projPlus * ρ).trace • projPlus := by
  unfold jonesReading
  rw [o_centro_e_o_produto_das_duas_luzes]
  exact o_posto_um_le_um_numero _ _ _ ρ

theorem a_leitura_do_conjugado (ρ : M) :
    jonesReading projMinus ρ = (projMinus * ρ).trace • projMinus := by
  unfold jonesReading
  rw [o_conjugado_e_o_produto_na_outra_ordem]
  exact o_posto_um_le_um_numero _ _ _ ρ

theorem a_leitura_pelos_cantos_no_kernel (ρ : M) :
    leituraDe projPlus ρ = (projPlus * ρ).trace • projPlus + (projMinus * ρ).trace • projMinus := by
  rw [← a_leitura_primitiva_e_o_graviton, ← a_leitura_do_conjugado]
  unfold leituraDe jonesReading
  rw [o_outro_canto]

/-- ★ O gerador de Lindblad se anula no centro do gráviton. -/
theorem o_graviton_esta_no_atrator (a b : ℝ) :
    geradorDe (saltoDe projPlus a b)
      ((1 / 4 : ℂ) • (Matrix.vecMulVec lightPlus lightPlus
        * Matrix.vecMulVec lightMinus lightMinus)) = 0 := by
  rw [o_centro_e_a_escada, o_gerador_do_idempotente projPlus hP hH]
  have h : projPlus * projPlus * (1 - projPlus) + (1 - projPlus) * projPlus * projPlus = 0 := by
    simp only [hP, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, Matrix.one_mul, sub_self,
      Matrix.zero_mul, add_zero]
  rw [h, smul_zero]

/-- ★ O atrator é o plano gerado pelo centro do gráviton e pelo seu conjugado. -/
theorem o_atrator_e_gerado_pelo_graviton_e_pelo_conjugado (a b : ℝ) (hab : a ≠ b) (ρ : M) :
    geradorDe (saltoDe projPlus a b) ρ = 0
      ↔ ρ = (projPlus * ρ).trace • projPlus + (projMinus * ρ).trace • projMinus := by
  rw [o_atrator_do_idempotente projPlus hP hH a b hab, a_leitura_pelos_cantos_no_kernel]
  exact eq_comm

/-- ★ A derivada do transporte no zero se anula exatamente no plano do gráviton. -/
theorem a_derivada_no_zero_se_anula_no_graviton (a b : ℝ) (hab : a ≠ b) (ρ : M) :
    (∀ p q, HasDerivAt (fun s : ℝ => fluxoDe projPlus a b s ρ p q) 0 0)
      ↔ ρ = (projPlus * ρ).trace • projPlus + (projMinus * ρ).trace • projMinus := by
  rw [a_derivada_no_zero_se_anula_na_leitura_dos_cantos projPlus hP hH a b hab,
    a_leitura_pelos_cantos_no_kernel]
  exact eq_comm

/-- O transporte de qualquer estado tende ao plano do gráviton. -/
theorem o_transporte_tende_ao_graviton (a b : ℝ) (hab : a ≠ b) (ρ : M) (p q : Fin 2) :
    Tendsto (fun t : ℝ => fluxoDe projPlus a b t ρ p q) atTop
      (𝓝 (((projPlus * ρ).trace • projPlus + (projMinus * ρ).trace • projMinus) p q)) := by
  rw [← a_leitura_pelos_cantos_no_kernel]
  exact o_fluxo_tende_a_leitura projPlus a b hab ρ p q

/-- O canto `P₊` do atrator é a reta do gráviton. -/
theorem o_canto_do_atrator_e_o_graviton (ρ : M) :
    projPlus * leituraDe projPlus ρ * projPlus = (projPlus * ρ).trace • projPlus := by
  rw [o_canto_da_leitura projPlus hP, ← a_leitura_primitiva_e_o_graviton]
  rfl

/-! ## Em `H4`, pela indexação total -/

/-- A matriz do kernel (índices `Fin 2`) vista com índices de bit. -/
def emBool (a : M) : M2 := Matrix.of fun i j => a (if i then 1 else 0) (if j then 1 else 0)

/-- O vetor do kernel (índices `Fin 2`) como vetor de um bit. -/
noncomputable def vetBool (v : Fin 2 → ℂ) : H2 := WithLp.toLp 2 (fun b => v (if b then 1 else 0))

/-- ★ Em `H4`, o centro do gráviton é o vetor produto das duas fases da luz. -/
theorem o_centro_do_graviton_em_H4 :
    esq (emBool projPlus) Ω = (r / 2) • tensor (vetBool lightPlus) (vetBool lightMinus) := by
  ext ⟨i, j⟩
  rw [esq_Omega, o_centro_e_o_produto_das_duas_luzes]
  cases i <;> cases j <;>
    simp [emBool, vetBool, lightPlus, lightMinus] <;> ring

/-- ★ Em `H4`, a leitura primitiva de todo vetor cai na reta do gráviton. -/
theorem a_leitura_primitiva_em_H4 (a : M) :
    esq (emBool (jonesReading projPlus a)) Ω
      = ((projPlus * a).trace * (r / 2)) • tensor (vetBool lightPlus) (vetBool lightMinus) := by
  have h0 := o_centro_do_graviton_em_H4
  ext ⟨i, j⟩
  have h := congrArg (fun x : H4 => x (i, j)) h0
  simp only [esq_Omega, PiLp.smul_apply, smul_eq_mul] at h
  rw [esq_Omega, a_leitura_primitiva_e_o_graviton]
  simp only [emBool, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul, PiLp.smul_apply] at h ⊢
  linear_combination (projPlus * a).trace * h

end TGLExt.OGravitonDoKernelNoAtrator

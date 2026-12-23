import NewPR
set_option maxHeartbeats 4000000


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

#print axioms TGLExt.AResolucaoDoPsibitEmH4.Omega_e_bell
#print axioms TGLExt.AResolucaoDoPsibitEmH4.a_trava_aterra_o_par
#print axioms TGLExt.AResolucaoDoPsibitEmH4.a_trava_guarda_os_outros_tres
#print axioms TGLExt.AResolucaoDoPsibitEmH4.o_vinculo_e_trifasico_com_aterramento
#print axioms TGLExt.AResolucaoDoPsibitEmH4.a_trava_so_se_anula_na_reta_do_par
#print axioms TGLExt.AResolucaoDoPsibitEmH4.o_complemento_e_idempotente
#print axioms TGLExt.AResolucaoDoPsibitEmH4.o_traco_da_leitura
#print axioms TGLExt.AResolucaoDoPsibitEmH4.a_taxa_da_dobra
#print axioms TGLExt.AResolucaoDoPsibitEmH4.a_taxa_da_trava_simples
#print axioms TGLExt.AResolucaoDoPsibitEmH4.o_passo_devolve_o_inteiro_possivel
#print axioms TGLExt.AResolucaoDoPsibitEmH4.o_passo_volta_inteiro
#print axioms TGLExt.AResolucaoDoPsibitEmH4.com_a_trava_simples_o_fator_e_meio_beta
#print axioms TGLExt.AResolucaoDoPsibitEmH4.o_fluxo_da_dobra
#print axioms TGLExt.AResolucaoDoPsibitEmH4.Ppar_e_o_projetor_do_par
#print axioms TGLExt.AResolucaoDoPsibitEmH4.Ppar_idempotente
#print axioms TGLExt.AResolucaoDoPsibitEmH4.Ppar_autoadjunto
#print axioms TGLExt.AResolucaoDoPsibitEmH4.o_traco_do_par
#print axioms TGLExt.AResolucaoDoPsibitEmH4.o_par_volta_inteiro_com_um_menos_beta


/-!
# O par ligado e o superoperador de leitura; o fator 2 do gerador (16/12/2026)

Dois abertos da resolução das cinco definições (`AResolucaoDoPsibitEmH4`) saem aqui em teorema.

**O fator 2 deixa de ser hipótese solta.** Com `K_∂ = c (1 − P)` e o salto `√betatgl · √K_∂`,
o passo devolve a leitura inteira e o resto com fator `1 − c·betatgl/2` (`o_passo_com_fator`).
Exigir que o sinal volte com tamanho `1 − betatgl` (palavras do operador, 16/12) força `c = 2`
(`o_fator_dois_e_forcado`), desde que `betatgl ≠ 0` e que haja coerência a apagar.
E o 2 tem nome: `2 (1 − P) = 1 − M`, com `M = 2P − 1` o reflexo em torno do par
(`K_e_um_menos_o_reflexo`), involução autoadjunta.

**A leitura é uma esperança condicional** (o Nome como superoperador idempotente):
idempotente, unital, guarda traço e adjunto, positiva, bimodular sobre o que comuta com `P`,
e os seus pontos fixos são exatamente o que comuta com `P` (`a_leitura_fixa_o_que_comuta`).
Ela é a média da dobra: `leitura ρ = ½ (ρ + M ρ M)` (`a_leitura_e_a_media_da_dobra`), e o passo
é a mistura `(1 − betatgl/2) ρ + (betatgl/2) M ρ M` (`o_passo_e_mistura_com_o_reflexo`).

**A marca.** Com `betatgl = 1` o passo é a leitura (coincidência total); com `betatgl ≠ 1` o
passo só coincide com a leitura onde já não havia nada a ler (`o_passo_guarda_a_marca`).

O que NÃO está aqui: que a exigência «volta com `1 − betatgl`» seja lei da natureza (é a
definição adotada); `K_∂` não limitado. Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OParLigadoEOSuperoperadorDeLeitura

open Matrix
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OGravitonEAImagemDaLeitura
open TGLExt.AResolucaoDoPsibitEmH4
open scoped ComplexOrder

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ## 1. O reflexo em torno do par -/

/-- O reflexo em torno de `P`: `+1` sobre `P`, `−1` sobre `1 − P`. -/
def reflexo (P : Matrix ι ι ℂ) : Matrix ι ι ℂ := P - (1 - P)

omit [Fintype ι] in
/-- ★ `K_∂ = 2 (1 − P)` é um menos o reflexo. -/
theorem K_e_um_menos_o_reflexo (P : Matrix ι ι ℂ) :
    (2 : ℂ) • (1 - P) = 1 - reflexo P := by
  unfold reflexo
  module

theorem o_reflexo_e_involucao (P : Matrix ι ι ℂ) (hP : P * P = P) :
    reflexo P * reflexo P = 1 := by
  unfold reflexo
  simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one, hP]
  abel

omit [Fintype ι] in
theorem o_reflexo_e_autoadjunto (P : Matrix ι ι ℂ) (hH : Pᴴ = P) :
    (reflexo P)ᴴ = reflexo P := by
  simp [reflexo, conjTranspose_sub, hH]

/-- ★ A leitura é a média da dobra: metade do estado, metade do seu reflexo. -/
theorem a_leitura_e_a_media_da_dobra (P ρ : Matrix ι ι ℂ) :
    leituraDe P ρ = (1 / 2 : ℂ) • (ρ + reflexo P * ρ * reflexo P) := by
  unfold leituraDe reflexo
  simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one]
  module

/-! ## 2. A leitura como esperança condicional -/

theorem a_leitura_e_unital (P : Matrix ι ι ℂ) (hP : P * P = P) : leituraDe P 1 = 1 := by
  unfold leituraDe
  rw [Matrix.mul_one, Matrix.mul_one, hP, o_complemento_e_idempotente P hP]
  abel

theorem a_leitura_fixa_o_par (P : Matrix ι ι ℂ) (hP : P * P = P) : leituraDe P P = P := by
  unfold leituraDe
  simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one, hP]
  abel

theorem a_leitura_guarda_o_adjunto (P : Matrix ι ι ℂ) (hH : Pᴴ = P) (ρ : Matrix ι ι ℂ) :
    (leituraDe P ρ)ᴴ = leituraDe P ρᴴ := by
  unfold leituraDe
  simp only [conjTranspose_add, conjTranspose_mul, conjTranspose_sub, conjTranspose_one, hH,
    Matrix.mul_assoc]

theorem a_leitura_comuta_com_o_par (P : Matrix ι ι ℂ) (hP : P * P = P) (ρ : Matrix ι ι ℂ) :
    P * leituraDe P ρ = leituraDe P ρ * P := by
  have hP' : ∀ X : Matrix ι ι ℂ, P * (P * X) = P * X := fun X => by
    rw [← Matrix.mul_assoc, hP]
  unfold leituraDe
  simp only [Matrix.add_mul, Matrix.mul_add, Matrix.sub_mul, Matrix.mul_sub,
    Matrix.one_mul, Matrix.mul_one, Matrix.mul_assoc, hP, hP']
  abel

/-- ★ Os pontos fixos da leitura são exatamente o que comuta com o par. -/
theorem a_leitura_fixa_o_que_comuta (P : Matrix ι ι ℂ) (hP : P * P = P) (ρ : Matrix ι ι ℂ) :
    leituraDe P ρ = ρ ↔ P * ρ = ρ * P := by
  constructor
  · intro h
    have := a_leitura_comuta_com_o_par P hP ρ
    rwa [h] at this
  · intro hc
    have h : P * ρ * P = P * ρ := by
      rw [Matrix.mul_assoc, ← hc, ← Matrix.mul_assoc, hP]
    unfold leituraDe
    simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one]
    rw [h, ← hc]
    abel

/-- ★ Bimodular: o que comuta com o par atravessa a leitura. -/
theorem a_leitura_e_bimodular (P : Matrix ι ι ℂ) (A B ρ : Matrix ι ι ℂ)
    (hA : P * A = A * P) (hB : P * B = B * P) :
    leituraDe P (A * ρ * B) = A * leituraDe P ρ * B := by
  have hA' : (1 - P) * A = A * (1 - P) := by
    rw [Matrix.sub_mul, Matrix.mul_sub, hA, Matrix.one_mul, Matrix.mul_one]
  have hB' : B * (1 - P) = (1 - P) * B := by
    rw [Matrix.sub_mul, Matrix.mul_sub, hB, Matrix.one_mul, Matrix.mul_one]
  unfold leituraDe
  rw [Matrix.mul_add, Matrix.add_mul]
  congr 1
  · calc P * (A * ρ * B) * P = (P * A) * ρ * (B * P) := by simp only [Matrix.mul_assoc]
      _ = (A * P) * ρ * (P * B) := by rw [hA, hB]
      _ = A * (P * ρ * P) * B := by simp only [Matrix.mul_assoc]
  · calc (1 - P) * (A * ρ * B) * (1 - P) = ((1 - P) * A) * ρ * (B * (1 - P)) := by
          simp only [Matrix.mul_assoc]
      _ = (A * (1 - P)) * ρ * ((1 - P) * B) := by rw [hA', hB']
      _ = A * ((1 - P) * ρ * (1 - P)) * B := by simp only [Matrix.mul_assoc]

/-- ★ A leitura é positiva. -/
theorem a_leitura_e_positiva (P : Matrix ι ι ℂ) (hH : Pᴴ = P) (ρ : Matrix ι ι ℂ)
    (hρ : ρ.PosSemidef) : (leituraDe P ρ).PosSemidef := by
  have hQ : (1 - P)ᴴ = 1 - P := by simp [conjTranspose_sub, hH]
  have h1 := hρ.mul_mul_conjTranspose_same P
  have h2 := hρ.mul_mul_conjTranspose_same (1 - P)
  rw [hH] at h1
  rw [hQ] at h2
  exact h1.add h2

/-! ## 3. O fator do passo e o 2 forçado -/

theorem a_taxa_com_fator (x : ℝ) (hx : 0 ≤ x) : (0 - Real.sqrt x) ^ 2 / 2 = x / 2 := by
  have h : Real.sqrt x ^ 2 = x := Real.sq_sqrt hx
  nlinarith

/-- Com `K_∂ = c (1 − P)`: o passo devolve a leitura e o resto com `1 − c·betatgl/2`. -/
theorem o_passo_com_fator (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (c betatgl : ℝ) (hcb : 0 ≤ c * betatgl) (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (c * betatgl))) ρ
      = leituraDe P ρ + ((1 - c * betatgl / 2 : ℝ) : ℂ) • (ρ - leituraDe P ρ) := by
  rw [o_gerador_do_idempotente P hP hH, a_decomposicao_pelos_cantos, a_taxa_com_fator _ hcb]
  push_cast
  module

/-- ★ O 2 é forçado: o sinal volta com `1 − betatgl` se e só se `K_∂ = 2 (1 − P)`. -/
theorem o_fator_dois_e_forcado (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (c betatgl : ℝ) (hcb : 0 ≤ c * betatgl) (hb : betatgl ≠ 0) (ρ : Matrix ι ι ℂ)
    (hρ : leituraDe P ρ ≠ ρ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (c * betatgl))) ρ
        = leituraDe P ρ + ((1 - betatgl : ℝ) : ℂ) • (ρ - leituraDe P ρ)
      ↔ c = 2 := by
  rw [o_passo_com_fator P hP hH c betatgl hcb]
  constructor
  · intro h
    have h1 := add_left_cancel h
    have h2 : (((1 - c * betatgl / 2 : ℝ) : ℂ) - ((1 - betatgl : ℝ) : ℂ))
        • (ρ - leituraDe P ρ) = 0 := by
      rw [sub_smul, h1, sub_self]
    rcases smul_eq_zero.mp h2 with h3 | h3
    · have h4 : (1 - c * betatgl / 2 : ℝ) = 1 - betatgl := by
        exact_mod_cast sub_eq_zero.mp h3
      have h5 : betatgl * (c - 2) = 0 := by linarith
      rcases mul_eq_zero.mp h5 with h6 | h6
      · exact absurd h6 hb
      · linarith
    · exact absurd (sub_eq_zero.mp h3).symm hρ
  · intro h
    subst h
    have : (1 - 2 * betatgl / 2 : ℝ) = 1 - betatgl := by ring
    rw [this]

/-- ★ O passo é mistura do estado com o seu reflexo, pesos `1 − betatgl/2` e `betatgl/2`. -/
theorem o_passo_e_mistura_com_o_reflexo (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ
      = ((1 - betatgl / 2 : ℝ) : ℂ) • ρ
        + ((betatgl / 2 : ℝ) : ℂ) • (reflexo P * ρ * reflexo P) := by
  rw [o_passo_devolve_o_inteiro_possivel P hP hH betatgl hb, a_leitura_e_a_media_da_dobra]
  push_cast
  module

/-- O gerador é o do salto pelo reflexo, com taxa `betatgl/2`. -/
theorem o_gerador_e_o_do_reflexo (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ
      = ((betatgl / 2 : ℝ) : ℂ) • (reflexo P * ρ * reflexo P - ρ) := by
  have h := o_passo_e_mistura_com_o_reflexo P hP hH betatgl hb ρ
  have h' : geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ
      = ((1 - betatgl / 2 : ℝ) : ℂ) • ρ
        + ((betatgl / 2 : ℝ) : ℂ) • (reflexo P * ρ * reflexo P) - ρ := by
    rw [← h]; abel
  rw [h']
  push_cast
  module

/-! ## 4. A marca -/

/-- Com `betatgl = 1` o passo é a leitura: coincidência total. -/
theorem com_beta_um_o_passo_e_a_leitura (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (2 * 1))) ρ = leituraDe P ρ := by
  rw [o_passo_devolve_o_inteiro_possivel P hP hH 1 zero_le_one]
  simp

/-- ★ Com `betatgl ≠ 1` o passo só coincide com a leitura onde não havia o que apagar:
    fora daí fica a marca da travessia. -/
theorem o_passo_guarda_a_marca (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (hb1 : betatgl ≠ 1) (ρ : Matrix ι ι ℂ) :
    ρ + geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ = leituraDe P ρ
      ↔ leituraDe P ρ = ρ := by
  rw [o_passo_devolve_o_inteiro_possivel P hP hH betatgl hb]
  have hc : ((1 - betatgl : ℝ) : ℂ) ≠ 0 := by
    have : (1 - betatgl : ℝ) ≠ 0 := sub_ne_zero.mpr (Ne.symm hb1)
    exact_mod_cast this
  constructor
  · intro h
    have h1 : ((1 - betatgl : ℝ) : ℂ) • (ρ - leituraDe P ρ) = 0 := by
      have := congrArg (fun X => X - leituraDe P ρ) h
      simpa using this
    rcases smul_eq_zero.mp h1 with h2 | h2
    · exact absurd h2 hc
    · exact (sub_eq_zero.mp h2).symm
  · intro h
    rw [h, sub_self, smul_zero, add_zero]

/-! ## 5. No par ligado de `H4` -/

/-- ★ No par `Φ⁺` de `H4`: a leitura é esperança condicional sobre o que comuta com o par,
    é a média da dobra, e o gerador com `1 − betatgl` é `1 − reflexo`. -/
theorem o_par_ligado_e_o_superoperador_de_leitura
    (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) :
    leituraDe Ppar (leituraDe Ppar ρ) = leituraDe Ppar ρ
    ∧ (leituraDe Ppar ρ).trace = ρ.trace
    ∧ (leituraDe Ppar ρ = ρ ↔ Ppar * ρ = ρ * Ppar)
    ∧ leituraDe Ppar ρ = (1 / 2 : ℂ) • (ρ + reflexo Ppar * ρ * reflexo Ppar)
    ∧ (2 : ℂ) • (1 - Ppar) = 1 - reflexo Ppar
    ∧ leituraDe Ppar Ppar = Ppar :=
  ⟨a_leitura_pelos_cantos_e_idempotente Ppar Ppar_idempotente ρ,
   o_traco_da_leitura Ppar Ppar_idempotente ρ,
   a_leitura_fixa_o_que_comuta Ppar Ppar_idempotente ρ,
   a_leitura_e_a_media_da_dobra Ppar ρ,
   K_e_um_menos_o_reflexo Ppar,
   a_leitura_fixa_o_par Ppar Ppar_idempotente⟩

end TGLExt.OParLigadoEOSuperoperadorDeLeitura

#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.K_e_um_menos_o_reflexo
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.o_reflexo_e_involucao
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.o_reflexo_e_autoadjunto
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.a_leitura_e_a_media_da_dobra
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.a_leitura_e_unital
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.a_leitura_fixa_o_par
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.a_leitura_guarda_o_adjunto
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.a_leitura_comuta_com_o_par
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.a_leitura_fixa_o_que_comuta
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.a_leitura_e_bimodular
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.a_leitura_e_positiva
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.a_taxa_com_fator
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.o_passo_com_fator
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.o_fator_dois_e_forcado
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.o_passo_e_mistura_com_o_reflexo
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.o_gerador_e_o_do_reflexo
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.com_beta_um_o_passo_e_a_leitura
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.o_passo_guarda_a_marca
#print axioms TGLExt.OParLigadoEOSuperoperadorDeLeitura.o_par_ligado_e_o_superoperador_de_leitura


/-!
# O gráviton e o operador de paridade (16/12/2026)

Palavras do operador (16/12/2026): «O gráviton é o operador de paridade ("=") e, portanto, o
próprio habitante da esperança condicional, porque ele conjuga o fluxo modular no infinito,
sendo justamente a união de dois psíons ou psibit, ou seja, a conjugação do modo leitor».

O que fecha em `H4`, com `Π` a paridade e `S` o espelho em forma de matriz:

* O «=» é o projetor `igual` sobre os bits iguais, e `igual = ½ (1 − Π)`: o reflexo do «=» é a
  paridade (a menos do sinal da convenção). A leitura pelo «=» é `½ (ρ + Π ρ Π)`: a paridade
  habita a esperança condicional do «=» (`a_leitura_do_igual_e_a_media_pela_paridade`), e o fluxo
  de dois níveis sobre o «=» tende a ela (`a_paridade_conjuga_o_fluxo_no_infinito`).
* O par ligado é o «=» mais o espelho: `Ppar = igual · ½ (1 + S)`
  (`o_par_e_o_igual_mais_o_espelho`); dentro do «=», o reflexo do par é o espelho
  (`no_igual_o_reflexo_do_par_e_o_espelho`).
* A paridade e o par comutam; cada um é ponto fixo da leitura do outro; as duas leituras comutam.

A PAREDE: a paridade sozinha não é o reflexo do par, nem com sinal trocado
(`a_paridade_nao_e_o_reflexo_do_par`); a leitura do «=» não dá a leitura do par, e a do par não dá
a do «=» (`a_paridade_sozinha_nao_le_o_par`, `o_par_sozinho_nao_le_a_paridade`).
A frase fecha com a paridade e o espelho juntos, que é como o operador a quer («não existe
paridade sozinha; a paridade exige a presença dos dois lados e a observação enquanto a
travessia», 16/12): `o_reflexo_do_par_pela_paridade_e_pelo_espelho` dá o reflexo do par em
fórmula fechada, `M = ½ (S − Π − Π S − 1)`, e `o_fixo_comum_esta_no_par` diz que o vetor que a
paridade lê como «=» e o espelho deixa fixo está no par.

Convenção: os bits são `([L<0], [∂L>0])`; bits iguais = sinais opostos = paridade `−1`.
Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OGravitonEAParidade

open Matrix Filter Topology
open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4 TGLExt.ABaseDeBellEmH4
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OGravitonEAImagemDaLeitura
open TGLExt.AResolucaoDoPsibitEmH4 TGLExt.OParLigadoEOSuperoperadorDeLeitura

abbrev M4 := Matrix (Bool × Bool) (Bool × Bool) ℂ

/-- A paridade em matriz. -/
def matPar : M4 := Matrix.of fun p q => if p = q then (par p : ℂ) else 0

/-- O espelho em matriz. -/
def matEsp : M4 := Matrix.of fun p q => if q = (!p.1, !p.2) then (1 : ℂ) else 0

/-- O «=»: o projetor sobre os bits iguais. -/
def igual : M4 := Matrix.of fun p q => if p = q ∧ p.1 = p.2 then (1 : ℂ) else 0

theorem matPar_e_a_paridade (x : H4) (p : Bool × Bool) :
    matPar.mulVec (fun q => x q) p = paridade x p := by
  obtain ⟨a, b⟩ := p
  simp only [Matrix.mulVec, dotProduct, Fintype.sum_prod_type, Fintype.sum_bool, matPar,
    Matrix.of_apply]
  cases a <;> cases b <;> simp [paridade, AParidadeDoPsibitEmH4.diag]

theorem matEsp_e_o_espelho (x : H4) (p : Bool × Bool) :
    matEsp.mulVec (fun q => x q) p = espelho x p := by
  obtain ⟨a, b⟩ := p
  simp only [Matrix.mulVec, dotProduct, Fintype.sum_prod_type, Fintype.sum_bool, matEsp,
    Matrix.of_apply]
  cases a <;> cases b <;> simp

theorem a_paridade_e_involucao : matPar * matPar = 1 := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, matPar, Matrix.of_apply,
    Matrix.one_apply]
  cases a <;> cases b <;> cases c <;> cases d <;> simp [par, sL, sV]

theorem o_espelho_e_involucao_em_matriz : matEsp * matEsp = 1 := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, matEsp, Matrix.of_apply,
    Matrix.one_apply]
  cases a <;> cases b <;> cases c <;> cases d <;> simp

theorem a_paridade_comuta_com_o_espelho : matPar * matEsp = matEsp * matPar := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, matPar, matEsp,
    Matrix.of_apply]
  cases a <;> cases b <;> cases c <;> cases d <;> simp [par, sL, sV]

/-! ## 1. O «=» e a paridade -/

/-- ★ O «=» é `½ (1 − Π)`. -/
theorem o_igual_e_a_paridade : igual = (1 / 2 : ℂ) • (1 - matPar) := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [igual, matPar, Matrix.of_apply, Matrix.smul_apply, Matrix.sub_apply,
    Matrix.one_apply, smul_eq_mul]
  cases a <;> cases b <;> cases c <;> cases d <;> simp [par, sL, sV] <;> norm_num

theorem o_igual_e_idempotente : igual * igual = igual := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, igual, Matrix.of_apply]
  cases a <;> cases b <;> cases c <;> cases d <;> simp

theorem o_igual_e_autoadjunto : igualᴴ = igual := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.conjTranspose_apply, igual, Matrix.of_apply]
  cases a <;> cases b <;> cases c <;> cases d <;> simp

/-- O reflexo do «=» é a paridade com o sinal da convenção. -/
theorem o_reflexo_do_igual_e_a_paridade : reflexo igual = -matPar := by
  unfold reflexo
  rw [o_igual_e_a_paridade]
  module

/-- ★ A leitura pelo «=» é a média pela paridade: a paridade habita a esperança condicional. -/
theorem a_leitura_do_igual_e_a_media_pela_paridade (ρ : M4) :
    leituraDe igual ρ = (1 / 2 : ℂ) • (ρ + matPar * ρ * matPar) := by
  rw [a_leitura_e_a_media_da_dobra, o_reflexo_do_igual_e_a_paridade]
  simp only [Matrix.neg_mul, Matrix.mul_neg, neg_neg]

/-- ★ «Conjuga o fluxo no infinito»: o transporte de dois níveis sobre o «=» tende à média
    pela paridade. -/
theorem a_paridade_conjuga_o_fluxo_no_infinito (a b : ℝ) (hab : a ≠ b) (ρ : M4)
    (p q : Bool × Bool) :
    Tendsto (fun t : ℝ => fluxoDe igual a b t ρ p q) atTop
      (𝓝 (((1 / 2 : ℂ) • (ρ + matPar * ρ * matPar)) p q)) := by
  rw [← a_leitura_do_igual_e_a_media_pela_paridade]
  exact o_fluxo_tende_a_leitura igual a b hab ρ p q

/-! ## 2. O par é o «=» mais o espelho -/

/-- ★ O par ligado é o «=» simetrizado pelo espelho. -/
theorem o_par_e_o_igual_mais_o_espelho : Ppar = igual * ((1 / 2 : ℂ) • (1 + matEsp)) := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, igual, matEsp, Ppar,
    Matrix.of_apply, Matrix.smul_apply, Matrix.add_apply, Matrix.one_apply, smul_eq_mul]
  cases a <;> cases b <;> cases c <;> cases d <;> simp

/-- O par pela paridade e pelo espelho. -/
theorem o_par_pela_paridade_e_pelo_espelho :
    Ppar = (1 / 4 : ℂ) • ((1 - matPar) * (1 + matEsp)) := by
  rw [o_par_e_o_igual_mais_o_espelho, o_igual_e_a_paridade, Matrix.smul_mul, Matrix.mul_smul,
    smul_smul]
  norm_num

/-- ★ O reflexo do par em fórmula fechada: só com a paridade e o espelho juntos. -/
theorem o_reflexo_do_par_pela_paridade_e_pelo_espelho :
    reflexo Ppar = (1 / 2 : ℂ) • (matEsp - matPar - matPar * matEsp - 1) := by
  unfold reflexo
  rw [o_par_pela_paridade_e_pelo_espelho]
  simp only [Matrix.sub_mul, Matrix.mul_add, Matrix.one_mul, Matrix.mul_one]
  module

/-- ★ «A paridade com os dois lados»: quem a paridade lê como «=» e o espelho deixa fixo está
    no par. -/
theorem o_fixo_comum_esta_no_par (v : Bool × Bool → ℂ) (hp : matPar.mulVec v = -v)
    (he : matEsp.mulVec v = v) : Ppar.mulVec v = v := by
  rw [o_par_pela_paridade_e_pelo_espelho, Matrix.smul_mulVec, ← Matrix.mulVec_mulVec,
    Matrix.add_mulVec, Matrix.one_mulVec, he, Matrix.sub_mulVec, Matrix.one_mulVec,
    Matrix.mulVec_add, hp]
  ext p
  simp only [Pi.smul_apply, Pi.add_apply, Pi.sub_apply, Pi.neg_apply, smul_eq_mul]
  ring

theorem o_par_esta_dentro_do_igual : igual * Ppar = Ppar := by
  rw [o_par_e_o_igual_mais_o_espelho, ← Matrix.mul_assoc, o_igual_e_idempotente]

theorem a_paridade_comuta_com_o_par : matPar * Ppar = Ppar * matPar := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, matPar, Ppar,
    Matrix.of_apply]
  cases a <;> cases b <;> cases c <;> cases d <;> simp [par, sL, sV]

theorem o_espelho_comuta_com_o_par : matEsp * Ppar = Ppar * matEsp := by
  ext ⟨a, b⟩ ⟨c, d⟩
  simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, matEsp, Ppar,
    Matrix.of_apply]
  cases a <;> cases b <;> cases c <;> cases d <;> simp

theorem o_igual_comuta_com_o_par : igual * Ppar = Ppar * igual := by
  rw [o_igual_e_a_paridade]
  simp only [Matrix.smul_mul, Matrix.mul_smul, Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul,
    Matrix.mul_one, a_paridade_comuta_com_o_par]

/-- ★ Dentro do «=», o reflexo do par é o espelho. -/
theorem no_igual_o_reflexo_do_par_e_o_espelho : igual * reflexo Ppar = igual * matEsp := by
  have h : igual * Ppar = Ppar := o_par_esta_dentro_do_igual
  have h2 : igual * matEsp = (2 : ℂ) • Ppar - igual := by
    rw [o_par_e_o_igual_mais_o_espelho]
    simp only [Matrix.mul_smul, Matrix.mul_add, Matrix.mul_one]
    module
  unfold reflexo
  rw [h2, Matrix.mul_sub, Matrix.mul_sub, Matrix.mul_one, h]
  module

/-- ★ Cada um habita a leitura do outro: a paridade é ponto fixo da leitura do par, e o par é
    ponto fixo da leitura do «=». -/
theorem cada_um_habita_a_leitura_do_outro :
    leituraDe Ppar matPar = matPar ∧ leituraDe igual Ppar = Ppar :=
  ⟨(a_leitura_fixa_o_que_comuta Ppar Ppar_idempotente matPar).mpr
      a_paridade_comuta_com_o_par.symm,
   (a_leitura_fixa_o_que_comuta igual o_igual_e_idempotente Ppar).mpr o_igual_comuta_com_o_par⟩

/-! ## 3. As leituras comutam -/

theorem os_reflexos_comutam {ι : Type*} [Fintype ι] [DecidableEq ι] (P Q : Matrix ι ι ℂ)
    (h : P * Q = Q * P) : reflexo P * reflexo Q = reflexo Q * reflexo P := by
  unfold reflexo
  simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one, h]
  abel

/-- Leituras de idempotentes que comutam, comutam. -/
theorem as_leituras_comutam {ι : Type*} [Fintype ι] [DecidableEq ι] (P Q ρ : Matrix ι ι ℂ)
    (h : P * Q = Q * P) :
    leituraDe P (leituraDe Q ρ) = leituraDe Q (leituraDe P ρ) := by
  have hMN := os_reflexos_comutam P Q h
  have h' : ∀ X : Matrix ι ι ℂ, reflexo P * (reflexo Q * X) = reflexo Q * (reflexo P * X) :=
    fun X => by rw [← Matrix.mul_assoc, hMN, Matrix.mul_assoc]
  simp only [a_leitura_e_a_media_da_dobra]
  generalize reflexo P = M at *
  generalize reflexo Q = N at *
  simp only [Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_assoc,
    h', hMN]
  module

theorem a_leitura_do_par_comuta_com_a_do_igual (ρ : M4) :
    leituraDe Ppar (leituraDe igual ρ) = leituraDe igual (leituraDe Ppar ρ) :=
  as_leituras_comutam Ppar igual ρ o_igual_comuta_com_o_par.symm

/-! ## 4. A parede: a paridade sozinha não é o gráviton do par -/

/-- ★ A paridade não é o reflexo do par, nem com o sinal trocado. -/
theorem a_paridade_nao_e_o_reflexo_do_par :
    reflexo Ppar ≠ matPar ∧ reflexo Ppar ≠ -matPar := by
  have e : reflexo Ppar (false, false) (true, true) = 1 := by
    simp [reflexo, Ppar]
    norm_num
  constructor
  · intro h
    rw [h] at e
    simp [matPar] at e
  · intro h
    rw [h] at e
    simp [matPar] at e

/-- O estado `|00⟩⟨00|`. -/
def E00 : M4 := Matrix.of fun p q =>
  if p = (false, false) ∧ q = (false, false) then (1 : ℂ) else 0

/-- ★ A leitura do «=» não dá a leitura do par: `|00⟩⟨00|` passa inteiro pelo «=» e não passa
    pelo par. -/
theorem a_paridade_sozinha_nao_le_o_par :
    leituraDe igual E00 = E00 ∧ leituraDe Ppar E00 ≠ E00 := by
  constructor
  · rw [a_leitura_fixa_o_que_comuta igual o_igual_e_idempotente]
    ext ⟨a, b⟩ ⟨c, d⟩
    simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, igual, E00,
      Matrix.of_apply]
    cases a <;> cases b <;> cases c <;> cases d <;> simp
  · rw [Ne, a_leitura_fixa_o_que_comuta Ppar Ppar_idempotente]
    intro h
    have e := congrFun (congrFun h (true, true)) (false, false)
    simp [Matrix.mul_apply, Ppar, E00] at e

/-- Um operador que liga `Φ⁻` a `|01⟩`. -/
def F : M4 := Matrix.of fun p q =>
  if p = (false, true) then (if q = (false, false) then (1 : ℂ) else if q = (true, true) then -1
    else 0) else 0

/-- ★ E a leitura do par não dá a do «=»: nenhuma das duas contém a outra. -/
theorem o_par_sozinho_nao_le_a_paridade :
    leituraDe Ppar F = F ∧ leituraDe igual F ≠ F := by
  constructor
  · rw [a_leitura_fixa_o_que_comuta Ppar Ppar_idempotente]
    ext ⟨a, b⟩ ⟨c, d⟩
    simp only [Matrix.mul_apply, Fintype.sum_prod_type, Fintype.sum_bool, Ppar, F,
      Matrix.of_apply]
    cases a <;> cases b <;> cases c <;> cases d <;> simp
  · rw [Ne, a_leitura_fixa_o_que_comuta igual o_igual_e_idempotente]
    intro h
    have e := congrFun (congrFun h (false, true)) (false, false)
    simp [Matrix.mul_apply, Fintype.sum_prod_type, igual, F] at e

end TGLExt.OGravitonEAParidade

#print axioms TGLExt.OGravitonEAParidade.matPar_e_a_paridade
#print axioms TGLExt.OGravitonEAParidade.matEsp_e_o_espelho
#print axioms TGLExt.OGravitonEAParidade.a_paridade_e_involucao
#print axioms TGLExt.OGravitonEAParidade.o_espelho_e_involucao_em_matriz
#print axioms TGLExt.OGravitonEAParidade.a_paridade_comuta_com_o_espelho
#print axioms TGLExt.OGravitonEAParidade.o_igual_e_a_paridade
#print axioms TGLExt.OGravitonEAParidade.o_igual_e_idempotente
#print axioms TGLExt.OGravitonEAParidade.o_igual_e_autoadjunto
#print axioms TGLExt.OGravitonEAParidade.o_reflexo_do_igual_e_a_paridade
#print axioms TGLExt.OGravitonEAParidade.a_leitura_do_igual_e_a_media_pela_paridade
#print axioms TGLExt.OGravitonEAParidade.a_paridade_conjuga_o_fluxo_no_infinito
#print axioms TGLExt.OGravitonEAParidade.o_par_e_o_igual_mais_o_espelho
#print axioms TGLExt.OGravitonEAParidade.o_par_pela_paridade_e_pelo_espelho
#print axioms TGLExt.OGravitonEAParidade.o_reflexo_do_par_pela_paridade_e_pelo_espelho
#print axioms TGLExt.OGravitonEAParidade.o_fixo_comum_esta_no_par
#print axioms TGLExt.OGravitonEAParidade.o_par_esta_dentro_do_igual
#print axioms TGLExt.OGravitonEAParidade.a_paridade_comuta_com_o_par
#print axioms TGLExt.OGravitonEAParidade.o_espelho_comuta_com_o_par
#print axioms TGLExt.OGravitonEAParidade.o_igual_comuta_com_o_par
#print axioms TGLExt.OGravitonEAParidade.no_igual_o_reflexo_do_par_e_o_espelho
#print axioms TGLExt.OGravitonEAParidade.cada_um_habita_a_leitura_do_outro
#print axioms TGLExt.OGravitonEAParidade.os_reflexos_comutam
#print axioms TGLExt.OGravitonEAParidade.as_leituras_comutam
#print axioms TGLExt.OGravitonEAParidade.a_leitura_do_par_comuta_com_a_do_igual
#print axioms TGLExt.OGravitonEAParidade.a_paridade_nao_e_o_reflexo_do_par
#print axioms TGLExt.OGravitonEAParidade.a_paridade_sozinha_nao_le_o_par
#print axioms TGLExt.OGravitonEAParidade.o_par_sozinho_nao_le_a_paridade


/-!
# O separador no estado de Bell e as duas presenças (16/12/2026)

Palavras do operador (16/12/2026): «antes da paridade, o que existe é simplesmente o separador no
estado de Bell… uma vez que o estado de Bell é conjugado no fluxo modular, o relógio passa a
estar presente. E a esperança condicional governa o fluxo modular… O que se tem no estado de Bell
são duas presenças. Uma possível de pagar o custo e atravessar após o salto de Davies, e outra
coincidente consigo, presente somente no infinito. Inalcançável, portanto, em tempo finito. Sem
relógio».

1. **O separador.** `Ω = Φ⁺` é separador e cíclico para a álgebra de um lado, e separador para
   a do outro lado (`Omega_e_separador`, `Omega_e_ciclico`, `Omega_e_separador_do_outro_lado`).
   O vetor produto não separa (`OJDeTomitaNoVetorDeBell.sem_emaranhamento_nao_ha_indexacao`).
   O fluxo modular desse par é trivial (`Δ = 1`, `o_modular_e_trivial`): sem relógio.
2. **O relógio entra com o transporte.** O passo `ρ ↦ ρ + 𝓓 ρ` com `K_∂ = 2 (1 − P)`, iterado
   `n` vezes, dá `leitura + (1 − betatgl)ⁿ (ρ − leitura)` (`o_passo_iterado`); a leitura
   (esperança condicional) não muda ao longo dos passos (`a_leitura_governa_o_passo`).
3. **As duas presenças.** A que paga e atravessa: depois de cada passo fica o resíduo, de tamanho
   `(1 − betatgl)ⁿ`, nunca nulo (`a_coincidencia_nao_chega_em_passo_finito`), e o mesmo em tempo
   contínuo (`a_coincidencia_nao_chega_em_tempo_finito`). A coincidente consigo: a leitura é o
   limite (`a_coincidencia_esta_no_infinito`) e, onde já se está nela, nenhum passo move nada
   (`o_que_coincide_consigo_nao_tem_relogio`).

O que NÃO está aqui: Takesaki com fluxo modular não trivial (em `H4` com `Φ⁺` o fluxo é a
identidade, e a condição de Takesaki é vazia). Nada aqui move `AFronteira` ([OPEN]).
Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OSeparadorEAsDuasPresencas

open Matrix Filter Topology
open TGLExt.OPsibitEmH4 TGLExt.ABaseDeBellEmH4 TGLExt.OJDeTomitaNoVetorDeBell
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OGravitonEAImagemDaLeitura
open TGLExt.AResolucaoDoPsibitEmH4 TGLExt.OParLigadoEOSuperoperadorDeLeitura

/-! ## 1. O separador -/

/-- ★ `Ω` separa a álgebra de um lado: `a Ω = 0` só com `a = 0`. -/
theorem Omega_e_separador (a : M2) (h : esq a Ω = 0) : a = 0 := by
  ext i j
  have e := congrArg (fun x : H4 => x (i, j)) h
  simp only [esq_Omega] at e
  have e' : r * a i j = 0 := by simpa using e
  rcases mul_eq_zero.mp e' with h1 | h1
  · exact absurd h1 r_ne_zero
  · simpa using h1

/-- ★ `Ω` é cíclico: todo vetor de `H4` é `a Ω`. -/
theorem Omega_e_ciclico (x : H4) : ∃ a : M2, esq a Ω = x := a_indexacao_total.2 x

theorem dir_Omega (b : M2) (i j : Bool) : dir b Ω (i, j) = r * b j i := by
  cases i <;> simp [Omega_apply, mul_comm]

/-- ★ `Ω` separa também a álgebra do outro lado (o comutante). -/
theorem Omega_e_separador_do_outro_lado (b : M2) (h : dir b Ω = 0) : b = 0 := by
  ext j i
  have e := congrArg (fun x : H4 => x (i, j)) h
  simp only [dir_Omega] at e
  have e' : r * b j i = 0 := by simpa using e
  rcases mul_eq_zero.mp e' with h1 | h1
  · exact absurd h1 r_ne_zero
  · simpa using h1

/-! ## 2. O passo iterado -/

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- O passo com `K_∂ = 2 (1 − P)`. -/
noncomputable def passo (P : Matrix ι ι ℂ) (betatgl : ℝ) (ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  ρ + geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ

theorem a_leitura_e_linear (P : Matrix ι ι ℂ) (c : ℂ) (X Y : Matrix ι ι ℂ) :
    leituraDe P (X + c • Y) = leituraDe P X + c • leituraDe P Y := by
  unfold leituraDe
  simp only [Matrix.add_mul, Matrix.mul_add, Matrix.smul_mul, Matrix.mul_smul]
  module

theorem a_leitura_da_diferenca (P : Matrix ι ι ℂ) (X Y : Matrix ι ι ℂ) :
    leituraDe P (X - Y) = leituraDe P X - leituraDe P Y := by
  unfold leituraDe
  simp only [Matrix.sub_mul, Matrix.mul_sub]
  abel

/-- ★ A esperança condicional governa o passo: a leitura não muda. -/
theorem a_leitura_governa_o_passo (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    leituraDe P (passo P betatgl ρ) = leituraDe P ρ := by
  unfold passo
  rw [o_passo_devolve_o_inteiro_possivel P hP hH betatgl hb, a_leitura_e_linear,
    a_leitura_da_diferenca, a_leitura_pelos_cantos_e_idempotente P hP, sub_self, smul_zero,
    add_zero]

/-- ★ `n` passos: a leitura inteira e o resto com `(1 − betatgl)ⁿ`. -/
theorem o_passo_iterado (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) (n : ℕ) :
    (passo P betatgl)^[n] ρ
      = leituraDe P ρ + (((1 - betatgl) ^ n : ℝ) : ℂ) • (ρ - leituraDe P ρ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih]
    have hL : leituraDe P (leituraDe P ρ + (((1 - betatgl) ^ n : ℝ) : ℂ) • (ρ - leituraDe P ρ))
        = leituraDe P ρ := by
      rw [a_leitura_e_linear, a_leitura_da_diferenca, a_leitura_pelos_cantos_e_idempotente P hP,
        sub_self, smul_zero, add_zero]
    unfold passo
    rw [o_passo_devolve_o_inteiro_possivel P hP hH betatgl hb, hL, add_sub_cancel_left,
      smul_smul]
    push_cast
    rw [pow_succ]
    congr 2
    ring

/-! ## 3. As duas presenças -/

/-- ★ A que paga e atravessa: em nenhum número finito de passos o estado coincide com a
    leitura; fica sempre o resíduo. -/
theorem a_coincidencia_nao_chega_em_passo_finito (P : Matrix ι ι ℂ) (hP : P * P = P)
    (hH : Pᴴ = P) (betatgl : ℝ) (hb : 0 ≤ betatgl) (hb1 : betatgl ≠ 1) (ρ : Matrix ι ι ℂ)
    (hρ : leituraDe P ρ ≠ ρ) (n : ℕ) :
    (passo P betatgl)^[n] ρ ≠ leituraDe P ρ := by
  rw [o_passo_iterado P hP hH betatgl hb]
  intro h
  have h1 : (((1 - betatgl) ^ n : ℝ) : ℂ) • (ρ - leituraDe P ρ) = 0 := by
    have := congrArg (fun X => X - leituraDe P ρ) h
    simpa using this
  have hc : (((1 - betatgl) ^ n : ℝ) : ℂ) ≠ 0 := by
    have : (1 - betatgl) ^ n ≠ 0 := pow_ne_zero n (sub_ne_zero.mpr (Ne.symm hb1))
    exact_mod_cast this
  rcases smul_eq_zero.mp h1 with h2 | h2
  · exact hc h2
  · exact hρ (sub_eq_zero.mp h2).symm

/-- O mesmo em tempo contínuo: em nenhum tempo finito o transporte coincide com a leitura. -/
theorem a_coincidencia_nao_chega_em_tempo_finito (P : Matrix ι ι ℂ) (a b t : ℝ)
    (ρ : Matrix ι ι ℂ) (hρ : leituraDe P ρ ≠ ρ) :
    fluxoDe P a b t ρ ≠ leituraDe P ρ := by
  unfold fluxoDe
  intro h
  have h1 : ((Real.exp (-(t * ((a - b) ^ 2 / 2))) : ℝ) : ℂ) • (ρ - leituraDe P ρ) = 0 := by
    have := congrArg (fun X => X - leituraDe P ρ) h
    simpa using this
  have hc : ((Real.exp (-(t * ((a - b) ^ 2 / 2))) : ℝ) : ℂ) ≠ 0 := by
    exact_mod_cast (Real.exp_pos _).ne'
  rcases smul_eq_zero.mp h1 with h2 | h2
  · exact hc h2
  · exact hρ (sub_eq_zero.mp h2).symm

/-- ★ A coincidente consigo: a leitura é o limite dos passos, presente só no infinito. -/
theorem a_coincidencia_esta_no_infinito (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 < betatgl) (hb2 : betatgl < 2) (ρ : Matrix ι ι ℂ) (p q : ι) :
    Tendsto (fun n : ℕ => ((passo P betatgl)^[n] ρ) p q) atTop (𝓝 (leituraDe P ρ p q)) := by
  have habs : |1 - betatgl| < 1 := by
    rw [abs_lt]
    constructor <;> linarith
  have h1 : Tendsto (fun n : ℕ => (1 - betatgl) ^ n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_abs_lt_one habs
  have h2 : Tendsto (fun n : ℕ => (((1 - betatgl) ^ n : ℝ) : ℂ)) atTop (𝓝 0) := by
    have h := (Complex.continuous_ofReal.tendsto 0).comp h1
    rw [Complex.ofReal_zero] at h
    exact h
  have h3 := (h2.mul_const ((ρ - leituraDe P ρ) p q)).const_add (leituraDe P ρ p q)
  simp only [zero_mul, add_zero] at h3
  refine h3.congr fun n => ?_
  rw [o_passo_iterado P hP hH betatgl hb.le]
  simp [Matrix.add_apply, Matrix.smul_apply]

/-- ★ Sem relógio: onde o estado já coincide com a sua leitura, nenhum passo move nada. -/
theorem o_que_coincide_consigo_nao_tem_relogio (P : Matrix ι ι ℂ) (hP : P * P = P)
    (hH : Pᴴ = P) (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ)
    (hρ : leituraDe P ρ = ρ) (n : ℕ) : (passo P betatgl)^[n] ρ = ρ := by
  rw [o_passo_iterado P hP hH betatgl hb, hρ, sub_self, smul_zero, add_zero]

/-- ★ No par ligado de `H4`: as duas presenças. -/
theorem as_duas_presencas_no_par (betatgl : ℝ) (hb : 0 < betatgl) (hb1 : betatgl < 1)
    (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) (hρ : leituraDe Ppar ρ ≠ ρ) :
    (∀ n : ℕ, (passo Ppar betatgl)^[n] ρ ≠ leituraDe Ppar ρ)
    ∧ (∀ p q, Tendsto (fun n : ℕ => ((passo Ppar betatgl)^[n] ρ) p q) atTop
        (𝓝 (leituraDe Ppar ρ p q)))
    ∧ (∀ n : ℕ, (passo Ppar betatgl)^[n] (leituraDe Ppar ρ) = leituraDe Ppar ρ) :=
  ⟨fun n => a_coincidencia_nao_chega_em_passo_finito Ppar Ppar_idempotente Ppar_autoadjunto
      betatgl hb.le hb1.ne ρ hρ n,
   fun p q => a_coincidencia_esta_no_infinito Ppar Ppar_idempotente Ppar_autoadjunto betatgl hb
      (by linarith) ρ p q,
   fun n => o_que_coincide_consigo_nao_tem_relogio Ppar Ppar_idempotente Ppar_autoadjunto
      betatgl hb.le _ (a_leitura_pelos_cantos_e_idempotente Ppar Ppar_idempotente ρ) n⟩

end TGLExt.OSeparadorEAsDuasPresencas

#print axioms TGLExt.OSeparadorEAsDuasPresencas.Omega_e_separador
#print axioms TGLExt.OSeparadorEAsDuasPresencas.Omega_e_ciclico
#print axioms TGLExt.OSeparadorEAsDuasPresencas.dir_Omega
#print axioms TGLExt.OSeparadorEAsDuasPresencas.Omega_e_separador_do_outro_lado
#print axioms TGLExt.OSeparadorEAsDuasPresencas.a_leitura_e_linear
#print axioms TGLExt.OSeparadorEAsDuasPresencas.a_leitura_da_diferenca
#print axioms TGLExt.OSeparadorEAsDuasPresencas.a_leitura_governa_o_passo
#print axioms TGLExt.OSeparadorEAsDuasPresencas.o_passo_iterado
#print axioms TGLExt.OSeparadorEAsDuasPresencas.a_coincidencia_nao_chega_em_passo_finito
#print axioms TGLExt.OSeparadorEAsDuasPresencas.a_coincidencia_nao_chega_em_tempo_finito
#print axioms TGLExt.OSeparadorEAsDuasPresencas.a_coincidencia_esta_no_infinito
#print axioms TGLExt.OSeparadorEAsDuasPresencas.o_que_coincide_consigo_nao_tem_relogio
#print axioms TGLExt.OSeparadorEAsDuasPresencas.as_duas_presencas_no_par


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

#print axioms TGLExt.OTracoDosBlocosDisjuntos.satisfeita_congr
#print axioms TGLExt.OTracoDosBlocosDisjuntos.custo_congr
#print axioms TGLExt.OTracoDosBlocosDisjuntos.custo_append
#print axioms TGLExt.OTracoDosBlocosDisjuntos.troca_involutiva
#print axioms TGLExt.OTracoDosBlocosDisjuntos.o_traco_dos_blocos_disjuntos
#print axioms TGLExt.OTracoDosBlocosDisjuntos.o_traco_do_passo_dos_blocos_disjuntos
#print axioms TGLExt.OTracoDosBlocosDisjuntos.soma_em_uma_letra
#print axioms TGLExt.OTracoDosBlocosDisjuntos.com_uma_letra_partilhada_o_produto_falha

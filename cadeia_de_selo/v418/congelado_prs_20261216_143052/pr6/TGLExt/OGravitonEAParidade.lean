import TGLExt.OParLigadoEOSuperoperadorDeLeitura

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

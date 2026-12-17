import TGLExt.OParLigadoEOSuperoperadorDeLeitura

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

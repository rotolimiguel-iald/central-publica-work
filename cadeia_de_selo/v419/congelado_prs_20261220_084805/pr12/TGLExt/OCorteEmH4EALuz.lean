import TGLExt.AConstanteDaLuzEOCorte
import TGLExt.OSeparadorEAsDuasPresencas
import TGLExt.TheLightInterface

set_option autoImplicit false

/-!
# O corte em H4 e a constante da luz

A ponte pedida pelo operador (19/12/2026): o passo do PsiBit em H4
(`OSeparadorEAsDuasPresencas.passo`: leitura inteira + `(1 − betatgl)`·resto, com
`K_∂ = 2(1 − P)` e a leitura `½(ρ + MρM)` de `OParLigadoEOSuperoperadorDeLeitura`) e a
constante da luz.

## O que se prova [TEOREMA]

1. **O passo em H4 compõe pelo corte.** Dois passos de taxas `β` e `γ` são UM passo de taxa
   `β + γ − βγ` (`o_passo_composto_e_o_corte_composto`); `n` passos de taxa `β` são um passo de
   taxa `1 − (1 − β)ⁿ` (`n_passos_sao_um_corte`); o passo de taxa `1` é a leitura inteira
   (`o_passo_inteiro_e_a_leitura`).
2. **E o corte compõe como a luz** (`AConstanteDaLuzEOCorte`): com `v(β) = c·β/(2 − β)`, a
   composição dos passos é a soma de Einstein das velocidades; o passo inteiro vai em `c`;
   nenhum número finito de passos parciais chega a `c`; o resíduo `1 − β` é o retorno do eco em
   `v(β)` (`o_passo_em_H4_compoe_como_a_luz`, `a_constante_da_luz_e_o_corte_inteiro`).
3. **A luz é a direção própria nos dois planos** (`a_luz_e_a_direcao_propria_nos_dois_planos`):
   na interface (`TheLightInterface`) a luz `(1, i)` é própria da rotação transversal com
   autovalor `e^{iθ}`; no cone, `(c, c)` é própria do impulso com autovalor `e^{s}`, e é a única.

## A parede [TEOREMA]

`a_parede_da_luz`: o valor de `c` não sai do corte (a conjugação vale para todo `c ≠ 0`, só
`v/c` é fixado), e a composição sozinha não escolhe entre a leitura de ida e a de volta; a de
volta é a leitura «o sinal volta com 1 − betatgl».

## Leitura [ONTO]

«A constante da luz é a manifestação do corte»: em teorema, `c` é a imagem do corte inteiro
(a leitura inteira, `β = 1`) pela única tradução em que o resíduo é o retorno do eco; o corte
parcial nunca a alcança. Que o passo em H4 seja um espelho físico que recua, e que a soma de
Einstein aqui seja a da natureza, é leitura. Nada aqui move `AFronteira`. Sem sorry, sem axiom.
-/

namespace TGLExt.OCorteEmH4EALuz

open Matrix Filter Topology
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OGravitonEAImagemDaLeitura
open TGLExt.AResolucaoDoPsibitEmH4 TGLExt.OParLigadoEOSuperoperadorDeLeitura
open TGLExt.OSeparadorEAsDuasPresencas TGLExt.AConstanteDaLuzEOCorte

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ## 1. O passo em H4 compõe pelo corte -/

/-- O passo é a leitura inteira mais o resíduo `(1 − β)` do que a leitura não fixa. -/
theorem o_passo_e_a_leitura_mais_o_residuo (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    {β : ℝ} (hb : 0 ≤ β) (ρ : Matrix ι ι ℂ) :
    passo P β ρ = leituraDe P ρ + ((1 - β : ℝ) : ℂ) • (ρ - leituraDe P ρ) := by
  unfold passo
  exact o_passo_devolve_o_inteiro_possivel P hP hH β hb ρ

/-- ★★★ Dois passos são um passo: as taxas compõem pelo corte, `β + γ − βγ`. -/
theorem o_passo_composto_e_o_corte_composto (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    {β γ : ℝ} (hb : 0 ≤ β) (hg : 0 ≤ γ) (hbg : 0 ≤ somaDoCorte β γ) (ρ : Matrix ι ι ℂ) :
    passo P β (passo P γ ρ) = passo P (somaDoCorte β γ) ρ := by
  rw [o_passo_e_a_leitura_mais_o_residuo P hP hH hb,
    o_passo_e_a_leitura_mais_o_residuo P hP hH hg,
    o_passo_e_a_leitura_mais_o_residuo P hP hH hbg]
  have hL : leituraDe P (leituraDe P ρ + ((1 - γ : ℝ) : ℂ) • (ρ - leituraDe P ρ))
      = leituraDe P ρ := by
    rw [a_leitura_e_linear, a_leitura_da_diferenca, a_leitura_pelos_cantos_e_idempotente P hP,
      sub_self, smul_zero, add_zero]
  rw [hL, add_sub_cancel_left, smul_smul, o_residuo_multiplica, Complex.ofReal_mul]

/-- ★★ `n` passos de taxa `β` são um passo de taxa `1 − (1 − β)ⁿ`. -/
theorem n_passos_sao_um_corte (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    {β : ℝ} (hb : 0 ≤ β) (hb1 : β ≤ 1) (ρ : Matrix ι ι ℂ) (n : ℕ) :
    (passo P β)^[n] ρ = passo P (corteRepetido β n) ρ := by
  have h0 : 0 ≤ corteRepetido β n := by
    unfold corteRepetido
    have : (1 - β) ^ n ≤ 1 := pow_le_one₀ (by linarith) (by linarith)
    linarith
  rw [o_passo_iterado P hP hH β hb ρ n, o_passo_e_a_leitura_mais_o_residuo P hP hH h0]
  unfold corteRepetido
  rw [sub_sub_cancel]

/-- ★★ O passo inteiro é a leitura inteira. -/
theorem o_passo_inteiro_e_a_leitura (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (ρ : Matrix ι ι ℂ) : passo P 1 ρ = leituraDe P ρ := by
  rw [o_passo_e_a_leitura_mais_o_residuo P hP hH zero_le_one]
  simp

/-! ## 2. O passo em H4 compõe como a luz -/

/-- ★★★ A composição dos passos em H4 é a soma de Einstein das velocidades dos cortes. -/
theorem o_passo_em_H4_compoe_como_a_luz (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    {c β γ : ℝ} (hc : c ≠ 0) (hb : 0 ≤ β) (hb1 : β < 1) (hg : 0 ≤ γ) (hg1 : γ < 1)
    (ρ : Matrix ι ι ℂ) :
    passo P β (passo P γ ρ) = passo P (somaDoCorte β γ) ρ
    ∧ velocidadeDoCorte c (somaDoCorte β γ)
        = somaDeEinstein c (velocidadeDoCorte c β) (velocidadeDoCorte c γ) := by
  have hbg : 0 ≤ somaDoCorte β γ := by
    have e : somaDoCorte β γ = β + γ * (1 - β) := by
      unfold somaDoCorte
      ring
    rw [e]
    have : 0 ≤ γ * (1 - β) := mul_nonneg hg (by linarith)
    linarith
  exact ⟨o_passo_composto_e_o_corte_composto P hP hH hb hg hbg ρ,
    o_corte_compoe_como_a_soma_de_einstein hc hb1 hg1⟩

/-- ★★★ A CONSTANTE DA LUZ É A IMAGEM DO CORTE INTEIRO. Para o passo do PsiBit em H4 e
    `c > 0`: (1) o passo inteiro é a leitura, e o corte inteiro vai em `c`; (2) dois passos são
    um passo e a velocidade compõe pela soma de Einstein; (3) `n` passos parciais são um passo
    parcial, abaixo de `c`, e tendem a `c`; (4) o resíduo `1 − β` é o retorno do eco em `v(β)`;
    (5) a luz é a única direção própria do impulso. -/
theorem a_constante_da_luz_e_o_corte_inteiro (P : Matrix ι ι ℂ) (hP : P * P = P)
    (hH : Pᴴ = P) {c : ℝ} (hc : 0 < c) (ρ : Matrix ι ι ℂ) :
    (passo P 1 ρ = leituraDe P ρ ∧ velocidadeDoCorte c 1 = c)
    ∧ (∀ β γ : ℝ, 0 ≤ β → β < 1 → 0 ≤ γ → γ < 1 →
        passo P β (passo P γ ρ) = passo P (somaDoCorte β γ) ρ
        ∧ velocidadeDoCorte c (somaDoCorte β γ)
            = somaDeEinstein c (velocidadeDoCorte c β) (velocidadeDoCorte c γ))
    ∧ (∀ β : ℝ, 0 < β → β < 1 →
        (∀ n : ℕ, (passo P β)^[n] ρ = passo P (corteRepetido β n) ρ
          ∧ velocidadeDoCorte c (corteRepetido β n) < c)
        ∧ Tendsto (fun n : ℕ => velocidadeDoCorte c (corteRepetido β n)) atTop (𝓝 c))
    ∧ (∀ β : ℝ, β < 1 → retornoDoEco c (velocidadeDoCorte c β) = 1 - β)
    ∧ (∀ s w l : ℝ, s ≠ 0 → OTauEstrelaEAEscalaDaCunha.boost s (c, w) = (l * c, l * w) →
        w = c ∨ w = -c) := by
  refine ⟨⟨o_passo_inteiro_e_a_leitura P hP hH ρ, o_inteiro_vai_na_luz c⟩,
    fun β γ hb hb1 hg hg1 => o_passo_em_H4_compoe_como_a_luz P hP hH hc.ne' hb hb1 hg hg1 ρ,
    fun β hb0 hb1 => ⟨fun n => ⟨n_passos_sao_um_corte P hP hH hb0.le hb1.le ρ n,
      nenhum_numero_finito_de_cortes_chega_a_luz hc hb1 n⟩, a_luz_e_o_limite_dos_cortes c hb0 hb1⟩,
    fun β hb1 => o_retorno_do_eco_e_o_residuo hc.ne' (by linarith : β < 2).ne,
    fun s w l hs h => so_a_luz_e_propria_do_impulso hs h⟩

/-- ★★ Em H4, com o projetor do par ligado `Ppar = |Φ⁺⟩⟨Φ⁺|` da resolução do PsiBit. -/
theorem em_H4_com_o_par_ligado {c β γ : ℝ} (hc : c ≠ 0) (hb : 0 ≤ β) (hb1 : β < 1)
    (hg : 0 ≤ γ) (hg1 : γ < 1) (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) :
    passo Ppar β (passo Ppar γ ρ) = passo Ppar (somaDoCorte β γ) ρ
    ∧ passo Ppar 1 ρ = leituraDe Ppar ρ
    ∧ velocidadeDoCorte c (somaDoCorte β γ)
        = somaDeEinstein c (velocidadeDoCorte c β) (velocidadeDoCorte c γ) :=
  ⟨(o_passo_em_H4_compoe_como_a_luz Ppar Ppar_idempotente Ppar_autoadjunto hc hb hb1 hg hg1 ρ).1,
    o_passo_inteiro_e_a_leitura Ppar Ppar_idempotente Ppar_autoadjunto ρ,
    o_corte_compoe_como_a_soma_de_einstein hc hb1 hg1⟩

/-! ## 3. A luz é a direção própria nos dois planos -/

/-- ★★ Na interface a luz `(1, i)` é própria da rotação (autovalor `e^{iθ}`); no cone `(c, c)` é
    própria do impulso (autovalor `e^{s}`). -/
theorem a_luz_e_a_direcao_propria_nos_dois_planos (θ s c : ℝ) :
    (TGLExt.angFamily θ).mulVec TGLExt.lightPlus
        = Complex.exp (θ * Complex.I) • TGLExt.lightPlus
    ∧ OTauEstrelaEAEscalaDaCunha.boost s (c, c) = (Real.exp s * c, Real.exp s * c) :=
  ⟨TGLExt.the_interface_reads_the_angle θ, (a_luz_e_propria_do_impulso c s).1⟩

/-! ## 4. A parede -/

/-- ★★★ PAREDE DA LUZ: (1) para quaisquer `c, c′ ≠ 0` a conjugação vale e o corte lido de
    volta é o mesmo: o corte fixa `v/c`, não o valor de `c`; (2) a leitura de ida também compõe
    como a soma de Einstein e também leva o inteiro em `c`, mas difere da de volta: a
    composição sozinha não escolhe a volta. -/
theorem a_parede_da_luz {c c' : ℝ} (hc : c ≠ 0) (hc' : c' ≠ 0) :
    ((∀ β : ℝ, β ≠ 2 → velocidadeDoCorte c' β = c' / c * velocidadeDoCorte c β)
      ∧ (∀ β : ℝ, β ≠ 2 → corteDaVelocidade c' (velocidadeDoCorte c' β)
          = corteDaVelocidade c (velocidadeDoCorte c β)))
    ∧ ((∀ β γ : ℝ, β < 1 → γ < 1 → velocidadeDeIda c (somaDoCorte β γ)
          = somaDeEinstein c (velocidadeDeIda c β) (velocidadeDeIda c γ))
      ∧ velocidadeDeIda c 1 = c
      ∧ velocidadeDeIda c (1 / 2) ≠ velocidadeDoCorte c (1 / 2)) :=
  ⟨⟨(o_valor_de_c_nao_sai_do_corte hc hc').2.1, (o_valor_de_c_nao_sai_do_corte hc hc').2.2⟩,
    a_composicao_nao_escolhe_a_volta hc⟩

end TGLExt.OCorteEmH4EALuz

#print axioms TGLExt.OCorteEmH4EALuz.o_passo_e_a_leitura_mais_o_residuo
#print axioms TGLExt.OCorteEmH4EALuz.o_passo_composto_e_o_corte_composto
#print axioms TGLExt.OCorteEmH4EALuz.n_passos_sao_um_corte
#print axioms TGLExt.OCorteEmH4EALuz.o_passo_inteiro_e_a_leitura
#print axioms TGLExt.OCorteEmH4EALuz.o_passo_em_H4_compoe_como_a_luz
#print axioms TGLExt.OCorteEmH4EALuz.a_constante_da_luz_e_o_corte_inteiro
#print axioms TGLExt.OCorteEmH4EALuz.em_H4_com_o_par_ligado
#print axioms TGLExt.OCorteEmH4EALuz.a_luz_e_a_direcao_propria_nos_dois_planos
#print axioms TGLExt.OCorteEmH4EALuz.a_parede_da_luz

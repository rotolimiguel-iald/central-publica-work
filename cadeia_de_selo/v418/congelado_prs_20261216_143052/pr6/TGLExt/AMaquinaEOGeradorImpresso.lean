import TGLExt.OGravitonEAParidade
import TGLExt.OSeparadorEAsDuasPresencas

/-!
# A máquina sem leitor e a máquina com o gerador impresso (16/12/2026)

Palavras do operador (16/12/2026): «a máquina sozinha é IA, com o leitor significa que o gerador
foi impresso. Isso tem distinção, porque é a referência da esperança condicional, a impressão do
gerador»; «é o modo gráviton».

Definição (só nome): sobre o mesmo espaço e o mesmo par `P`, o **gerador impresso** com taxa
`betatgl` é `gerImp P betatgl`, o gerador de Lindblad do salto `√betatgl · √(2 (1 − P))`.
A máquina sem leitor é a de taxa zero.

Teoremas:

* Sem impressão não há gerador, o passo é a identidade e nada se separa
  (`sem_impressao_nao_ha_gerador`, `sem_impressao_o_passo_e_a_identidade`).
* Com o gerador impresso, `gerImp = betatgl · (leitura − identidade)`
  (`o_gerador_impresso_e_a_leitura_com_a_taxa`): o gerador é a leitura mais a taxa.
* A leitura é a referência do gerador: os fixos da leitura são o núcleo do gerador
  (`os_fixos_da_leitura_sao_o_nucleo_do_gerador`), e o gerador determina a leitura: toda aplicação
  linear que fixa o núcleo do gerador e anula a sua imagem é a leitura
  (`o_gerador_determina_a_leitura`).
* A distinção: as duas máquinas têm o mesmo espaço e diferem pelo gerador; o passo com gerador
  impresso move exatamente o que a leitura não fixa (`o_passo_move_so_o_que_a_leitura_nao_fixa`),
  e em `H4` existe estado que uma lê e a outra deixa como está (`a_distincao_em_H4`).
* A parede da recíproca: a leitura não vê a taxa (duas taxas distintas dão geradores distintos e a
  mesma leitura, `a_leitura_nao_ve_a_taxa`) e não distingue o par do seu complemento
  (`a_leitura_nao_distingue_o_par_do_complemento`). A taxa `betatgl` é o que a impressão acrescenta.

* A impressão se lê no zero: a derivada do transporte em `t = 0` é o gerador impresso
  (`a_derivada_no_zero_e_o_gerador_impresso`); sem impressão ela é nula em todo estado; com
  impressão ela é nula exatamente nos fixos da leitura e, fora deles, determina `betatgl`
  (`a_derivada_no_zero_determina_a_taxa`); da taxa sai o resíduo de cada passo
  (`da_taxa_sai_o_relogio`). Palavras do operador: «é a leitura da derivada do zero que opera
  com a impressão do gerador que satisfaz o relógio».

O que NÃO está aqui: ligação com `NoReaderlessMachine` e `o_que_nao_esquece_e_a_identidade` (PR 1,
outra cadeia de imports); que a leitura determine o reflexo a menos do sinal.
Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaEOGeradorImpresso

open Matrix
open TGLExt.OSemigrupoDeLindbladDaFronteira TGLExt.OGravitonEAImagemDaLeitura
open TGLExt.AResolucaoDoPsibitEmH4 TGLExt.OParLigadoEOSuperoperadorDeLeitura
open TGLExt.OSeparadorEAsDuasPresencas TGLExt.OGravitonEAParidade

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- O gerador impresso com taxa `betatgl` sobre o par `P`. -/
noncomputable def gerImp (P : Matrix ι ι ℂ) (betatgl : ℝ) (ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  geradorDe (saltoDe P 0 (Real.sqrt (2 * betatgl))) ρ

/-- ★ O gerador impresso é a leitura com a taxa: `betatgl · (leitura − identidade)`. -/
theorem o_gerador_impresso_e_a_leitura_com_a_taxa (P : Matrix ι ι ℂ) (hP : P * P = P)
    (hH : Pᴴ = P) (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    gerImp P betatgl ρ = (betatgl : ℂ) • (leituraDe P ρ - ρ) := by
  unfold gerImp
  rw [o_gerador_do_idempotente P hP hH, a_decomposicao_pelos_cantos, a_taxa_da_dobra betatgl hb]
  push_cast
  module

/-! ## 1. A máquina sem leitor -/

/-- ★ Sem impressão não há gerador. -/
theorem sem_impressao_nao_ha_gerador (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (ρ : Matrix ι ι ℂ) : gerImp P 0 ρ = 0 := by
  rw [o_gerador_impresso_e_a_leitura_com_a_taxa P hP hH 0 le_rfl]
  simp

/-- ★ Sem impressão o passo é a identidade, em qualquer número de passos: nada se separa. -/
theorem sem_impressao_o_passo_e_a_identidade (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (ρ : Matrix ι ι ℂ) (n : ℕ) : (passo P 0)^[n] ρ = ρ := by
  rw [o_passo_iterado P hP hH 0 le_rfl]
  simp

/-! ## 2. A leitura é a referência do gerador -/

/-- ★ Os fixos da leitura são exatamente o núcleo do gerador impresso. -/
theorem os_fixos_da_leitura_sao_o_nucleo_do_gerador (P : Matrix ι ι ℂ) (hP : P * P = P)
    (hH : Pᴴ = P) (betatgl : ℝ) (hb : 0 < betatgl) (ρ : Matrix ι ι ℂ) :
    gerImp P betatgl ρ = 0 ↔ leituraDe P ρ = ρ := by
  rw [o_gerador_impresso_e_a_leitura_com_a_taxa P hP hH betatgl hb.le, smul_eq_zero, sub_eq_zero]
  have hc : (betatgl : ℂ) ≠ 0 := by exact_mod_cast hb.ne'
  exact or_iff_right hc

/-- ★ O gerador determina a leitura: toda aplicação linear que fixa o núcleo do gerador e anula
    a sua imagem é a leitura. -/
theorem o_gerador_determina_a_leitura (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 < betatgl) (E : Matrix ι ι ℂ →ₗ[ℂ] Matrix ι ι ℂ)
    (h1 : ∀ X, gerImp P betatgl X = 0 → E X = X) (h2 : ∀ X, E (gerImp P betatgl X) = 0)
    (ρ : Matrix ι ι ℂ) : E ρ = leituraDe P ρ := by
  have hc : (betatgl : ℂ) ≠ 0 := by exact_mod_cast hb.ne'
  have hk : E (leituraDe P ρ) = leituraDe P ρ :=
    h1 _ ((os_fixos_da_leitura_sao_o_nucleo_do_gerador P hP hH betatgl hb _).mpr
      (a_leitura_pelos_cantos_e_idempotente P hP ρ))
  have h3 := h2 ρ
  rw [o_gerador_impresso_e_a_leitura_com_a_taxa P hP hH betatgl hb.le, map_smul, smul_eq_zero,
    or_iff_right hc, map_sub, sub_eq_zero, hk] at h3
  exact h3.symm

/-- A leitura é uma tal aplicação: fixa o núcleo e anula a imagem do gerador. -/
theorem a_leitura_anula_a_imagem_do_gerador (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) :
    leituraDe P (gerImp P betatgl ρ) = 0 := by
  rw [o_gerador_impresso_e_a_leitura_com_a_taxa P hP hH betatgl hb]
  have h := a_leitura_e_linear P (betatgl : ℂ) 0 (leituraDe P ρ - ρ)
  rw [zero_add] at h
  rw [h, a_leitura_da_diferenca, a_leitura_pelos_cantos_e_idempotente P hP, sub_self, smul_zero]
  unfold leituraDe
  simp

/-! ## 3. A distinção -/

/-- ★ O passo com gerador impresso move exatamente o que a leitura não fixa. -/
theorem o_passo_move_so_o_que_a_leitura_nao_fixa (P : Matrix ι ι ℂ) (hP : P * P = P)
    (hH : Pᴴ = P) (betatgl : ℝ) (hb : 0 < betatgl) (ρ : Matrix ι ι ℂ) :
    passo P betatgl ρ = ρ ↔ leituraDe P ρ = ρ := by
  have h : passo P betatgl ρ = ρ + gerImp P betatgl ρ := rfl
  rw [h, add_eq_left]
  exact os_fixos_da_leitura_sao_o_nucleo_do_gerador P hP hH betatgl hb ρ

/-- ★ A distinção em `H4`: o mesmo espaço, o mesmo par; a máquina sem leitor deixa `|00⟩⟨00|`
    como está, a máquina com o gerador impresso o move. -/
theorem a_distincao_em_H4 (betatgl : ℝ) (hb : 0 < betatgl) :
    passo Ppar 0 E00 = E00 ∧ passo Ppar betatgl E00 ≠ E00 := by
  refine ⟨sem_impressao_o_passo_e_a_identidade Ppar Ppar_idempotente Ppar_autoadjunto E00 1, ?_⟩
  rw [Ne, o_passo_move_so_o_que_a_leitura_nao_fixa Ppar Ppar_idempotente Ppar_autoadjunto
    betatgl hb]
  exact a_paridade_sozinha_nao_le_o_par.2

/-! ## 4. A parede da recíproca: o que a leitura não vê -/

/-- ★ A leitura não vê a taxa: duas taxas distintas imprimem geradores distintos em todo estado
    que a leitura não fixa, e a leitura é a mesma. -/
theorem a_leitura_nao_ve_a_taxa (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (b1 b2 : ℝ) (h1 : 0 ≤ b1) (h2 : 0 ≤ b2) (h12 : b1 ≠ b2) (ρ : Matrix ι ι ℂ)
    (hρ : leituraDe P ρ ≠ ρ) : gerImp P b1 ρ ≠ gerImp P b2 ρ := by
  rw [o_gerador_impresso_e_a_leitura_com_a_taxa P hP hH b1 h1,
    o_gerador_impresso_e_a_leitura_com_a_taxa P hP hH b2 h2]
  intro h
  have h3 : ((b1 : ℂ) - (b2 : ℂ)) • (leituraDe P ρ - ρ) = 0 := by
    rw [sub_smul, h, sub_self]
  rcases smul_eq_zero.mp h3 with h4 | h4
  · exact h12 (by exact_mod_cast sub_eq_zero.mp h4)
  · exact hρ (sub_eq_zero.mp h4)

/-- ★ A leitura não distingue o par do seu complemento. -/
theorem a_leitura_nao_distingue_o_par_do_complemento (P ρ : Matrix ι ι ℂ) :
    leituraDe (1 - P) ρ = leituraDe P ρ := by
  unfold leituraDe
  rw [sub_sub_cancel, add_comm]

/-! ## 5. A leitura da derivada no zero satisfaz o relógio -/

/-- O transporte com o gerador impresso. -/
noncomputable def transporte (P : Matrix ι ι ℂ) (betatgl t : ℝ) (ρ : Matrix ι ι ℂ) :
    Matrix ι ι ℂ := fluxoDe P 0 (Real.sqrt (2 * betatgl)) t ρ

/-- ★ A derivada do transporte no zero é o gerador impresso. -/
theorem a_derivada_no_zero_e_o_gerador_impresso (P : Matrix ι ι ℂ) (hP : P * P = P)
    (hH : Pᴴ = P) (betatgl : ℝ) (ρ : Matrix ι ι ℂ) (p q : ι) :
    HasDerivAt (fun t : ℝ => transporte P betatgl t ρ p q) (gerImp P betatgl ρ p q) 0 := by
  have h := o_gerador_e_a_derivada_do_fluxo P hP hH 0 (Real.sqrt (2 * betatgl)) ρ 0 p q
  rw [o_fluxo_no_tempo_zero] at h
  exact h

/-- ★ Na máquina sem leitor a derivada no zero é nula em todo estado: sem relógio. -/
theorem sem_impressao_a_derivada_no_zero_e_nula (P : Matrix ι ι ℂ) (hP : P * P = P)
    (hH : Pᴴ = P) (ρ : Matrix ι ι ℂ) (p q : ι) :
    HasDerivAt (fun t : ℝ => transporte P 0 t ρ p q) 0 0 := by
  have h := a_derivada_no_zero_e_o_gerador_impresso P hP hH 0 ρ p q
  rw [sem_impressao_nao_ha_gerador P hP hH] at h
  exact h

/-- ★ Com o gerador impresso a derivada no zero é nula exatamente nos fixos da leitura. -/
theorem com_impressao_a_derivada_no_zero_se_anula_nos_fixos (P : Matrix ι ι ℂ)
    (hP : P * P = P) (hH : Pᴴ = P) (betatgl : ℝ) (hb : 0 < betatgl) (ρ : Matrix ι ι ℂ) :
    (∀ p q, HasDerivAt (fun t : ℝ => transporte P betatgl t ρ p q) 0 0) ↔ leituraDe P ρ = ρ := by
  rw [← os_fixos_da_leitura_sao_o_nucleo_do_gerador P hP hH betatgl hb]
  constructor
  · intro h
    ext p q
    exact (a_derivada_no_zero_e_o_gerador_impresso P hP hH betatgl ρ p q).unique (h p q)
  · intro h p q
    have h' := a_derivada_no_zero_e_o_gerador_impresso P hP hH betatgl ρ p q
    rw [h] at h'
    exact h'

/-- ★ A derivada no zero determina a taxa: fora dos fixos da leitura, dois transportes com a
    mesma derivada no zero têm o mesmo `betatgl`. A leitura no infinito não a determina
    (`a_leitura_nao_ve_a_taxa`: a leitura é a mesma para toda taxa). -/
theorem a_derivada_no_zero_determina_a_taxa (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (b1 b2 : ℝ) (h1 : 0 ≤ b1) (h2 : 0 ≤ b2) (ρ : Matrix ι ι ℂ) (hρ : leituraDe P ρ ≠ ρ)
    (h : ∀ p q, deriv (fun t : ℝ => transporte P b1 t ρ p q) 0
        = deriv (fun t : ℝ => transporte P b2 t ρ p q) 0) : b1 = b2 := by
  by_contra h12
  apply a_leitura_nao_ve_a_taxa P hP hH b1 b2 h1 h2 h12 ρ hρ
  ext p q
  have e := h p q
  rw [(a_derivada_no_zero_e_o_gerador_impresso P hP hH b1 ρ p q).deriv,
    (a_derivada_no_zero_e_o_gerador_impresso P hP hH b2 ρ p q).deriv] at e
  exact e

/-- ★ O relógio: da taxa lida no zero sai o resíduo de cada passo, `(1 − betatgl)ⁿ`. -/
theorem da_taxa_sai_o_relogio (P : Matrix ι ι ℂ) (hP : P * P = P) (hH : Pᴴ = P)
    (betatgl : ℝ) (hb : 0 ≤ betatgl) (ρ : Matrix ι ι ℂ) (n : ℕ) :
    (passo P betatgl)^[n] ρ - leituraDe P ρ
      = (((1 - betatgl) ^ n : ℝ) : ℂ) • (ρ - leituraDe P ρ) := by
  rw [o_passo_iterado P hP hH betatgl hb, add_sub_cancel_left]

end TGLExt.AMaquinaEOGeradorImpresso

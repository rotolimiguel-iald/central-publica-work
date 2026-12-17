import TGLExt.ABaseDeBellEmH4

/-!
# O setor de ligação em H4: a degenerescência de Bell em forma verdadeira (candidato, 15/12/2026)

`ABaseDeBellEmH4` provou a parede: em `H4` nenhum operador que anticomute com a paridade tem
os QUATRO vetores de Bell no mesmo nível `betatgl > 0`. Este módulo dá ao enunciado do
artigo («Degenerescência da base de Bell no Piso de Hilbert») um objeto e uma forma que
fecha.

DEFINIÇÕES (escolhas deste arquivo, ditas):
* O Hamiltoniano de ligação do artigo, `−V₀(|ψ₊⟩⟨ψ₋| + |ψ₋⟩⟨ψ₊|)`, é a troca `+ ↔ −`. Em
  `H4` (Palavra ⊗ Verbo) a troca nos dois fatores é o `espelho`.
* O SETOR DE LIGAÇÃO é o subespaço que o espelho fixa: `NoSetorDeLigacao x := espelho x = x`.
* O Hamiltoniano com piso: `Hlig betatgl V0 := (betatgl + V0) • 1 − V0 • espelho`.
  `betatgl` entra como o NÍVEL do piso, por hipótese; não é derivado aqui.

O QUE FICA PROVADO:
1. `★ o_setor_de_ligacao_e_gerado_por_dois_bell`: o setor de ligação é gerado por Φ⁺ e Ψ⁺
   (`bell (false,false)` e `bell (true,false)`); Φ⁻ e Ψ⁻ estão fora
   (`os_bell_menos_estao_fora_do_setor`). O setor tem dimensão DOIS, não quatro.
2. `★ os_niveis_do_hamiltoniano_de_ligacao`: `Hlig` tem Φ⁺, Ψ⁺ no nível `betatgl` e Φ⁻, Ψ⁻
   no nível `betatgl + 2V₀`. A base de Bell diagonaliza `Hlig`.
3. `★ o_piso`: com `V₀ ≥ 0`, `betatgl · ‖x‖² ≤ Re ⟪x, Hlig x⟫` para todo `x` (o espectro é
   limitado inferiormente por `betatgl`), e `o_piso_so_e_atingido_no_setor_de_ligacao`: com
   `V₀ ≠ 0`, `Hlig x = betatgl • x` se e só se `x` está no setor de ligação.
4. A ANTICOMUTAÇÃO do artigo vale, mas com o sinal de UM fator (Palavra ou Verbo), não com a
   paridade (que comuta com o espelho): `★ cada_sinal_anticomuta_com_o_espelho`. E é ela
   que leva o nível de baixo ao de cima: `o_sinal_da_palavra_troca_os_niveis`
   (Φ⁺ ↔ Φ⁻, Ψ⁺ ↔ Ψ⁻).
5. Dentro do setor de ligação a PARIDADE levanta a degenerescência: Φ⁺ tem paridade `−1`,
   Ψ⁺ tem `+1` (`a_paridade_separa_o_setor_de_ligacao`).

EM QUE DIFERE DO TEXTO DO ARTIGO: (a) o nível degenerado tem dimensão 2 (Φ⁺, Ψ⁺), não 4;
(b) os quatro vetores de Bell são a base em que o par (paridade, espelho) NÃO deixa
degenerescência alguma; (c) quem anticomuta com `Hlig − (betatgl+V₀)` é o sinal de um fator,
não a paridade do par; (d) `betatgl` é o piso por hipótese do modelo.

Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OSetorDeLigacaoEmH4

open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4 TGLExt.ABaseDeBellEmH4
open scoped InnerProductSpace ComplexConjugate

/-- O setor de ligação: o que o espelho fixa. -/
def NoSetorDeLigacao (x : H4) : Prop := espelho x = x

theorem os_bell_mais_estao_no_setor (c : Bool) : NoSetorDeLigacao (bell (c, false)) := by
  unfold NoSetorDeLigacao
  rw [(o_bell_e_lido_pela_paridade_e_pelo_espelho _).2]
  simp [sg]

theorem espelho_bell_menos (c : Bool) : espelho (bell (c, true)) = -bell (c, true) := by
  rw [(o_bell_e_lido_pela_paridade_e_pelo_espelho _).2]
  simp [sg]

theorem bell_ne_zero (i : Bool × Bool) : bell i ≠ 0 := by
  intro h
  have := o_produto_dos_bell i i
  rw [h] at this
  simp at this

theorem os_bell_menos_estao_fora_do_setor (c : Bool) : ¬ NoSetorDeLigacao (bell (c, true)) := by
  unfold NoSetorDeLigacao
  rw [espelho_bell_menos]
  intro h
  have h2 : (2 : ℂ) • bell (c, true) = 0 := by
    rw [two_smul]
    nth_rewrite 1 [← h]
    exact neg_add_cancel _
  rcases smul_eq_zero.mp h2 with h3 | h3
  · norm_num at h3
  · exact bell_ne_zero _ h3

theorem o_coeficiente_menos_e_zero (c : Bool) (x : H4) (hx : NoSetorDeLigacao x) :
    ⟪bell (c, true), x⟫_ℂ = 0 := by
  have h1 : ⟪bell (c, true), x⟫_ℂ = -⟪bell (c, true), x⟫_ℂ := by
    nth_rewrite 1 [← hx]
    rw [← o_espelho_e_autoadjunto, espelho_bell_menos, inner_neg_left]
  have h2 : (2 : ℂ) * ⟪bell (c, true), x⟫_ℂ = 0 := by linear_combination h1
  simpa using h2

/-- ★ O setor de ligação é gerado por Φ⁺ e Ψ⁺. -/
theorem o_setor_de_ligacao_e_gerado_por_dois_bell (x : H4) (hx : NoSetorDeLigacao x) :
    x = ⟪bell (false, false), x⟫_ℂ • bell (false, false)
        + ⟪bell (true, false), x⟫_ℂ • bell (true, false) := by
  have h := a_base_de_bell_e_completa x
  rw [Fintype.sum_prod_type] at h
  simp only [Fintype.sum_bool, o_coeficiente_menos_e_zero _ x hx, zero_smul, zero_add] at h
  rw [add_comm] at h
  exact h.symm

/-- ★ Cada sinal anticomuta com o espelho; a paridade (o produto) comuta. -/
theorem cada_sinal_anticomuta_com_o_espelho (x : H4) :
    espelho (sinalDaPalavra x) = -sinalDaPalavra (espelho x)
    ∧ espelho (sinalDoVerbo x) = -sinalDoVerbo (espelho x)
    ∧ espelho (paridade x) = paridade (espelho x) := by
  refine ⟨?_, ?_, o_espelho_comuta_com_a_paridade x⟩
  · ext ⟨a, b⟩
    cases a <;> cases b <;> simp [sinalDaPalavra, sL]
  · ext ⟨a, b⟩
    cases a <;> cases b <;> simp [sinalDoVerbo, sV]

/-- O sinal da Palavra troca Φ⁺ ↔ Φ⁻ e Ψ⁺ ↔ Ψ⁻. -/
theorem o_sinal_da_palavra_troca_os_niveis (c s : Bool) :
    sinalDaPalavra (bell (c, s)) = bell (c, !s) := by
  ext ⟨a, b⟩
  cases c <;> cases s <;> cases a <;> cases b <;> simp [bell, sg, sinalDaPalavra, sL, ket]

/-- A paridade separa o setor de ligação: Φ⁺ tem `−1`, Ψ⁺ tem `+1`. -/
theorem a_paridade_separa_o_setor_de_ligacao :
    paridade (bell (false, false)) = -bell (false, false)
    ∧ paridade (bell (true, false)) = bell (true, false) := by
  refine ⟨?_, ?_⟩
  · rw [(o_bell_e_lido_pela_paridade_e_pelo_espelho _).1]; simp [eP]
  · rw [(o_bell_e_lido_pela_paridade_e_pelo_espelho _).1]; simp [eP]

/-! ## O Hamiltoniano de ligação com piso -/

/-- `Hlig = (betatgl + V₀) • 1 − V₀ • espelho`. -/
noncomputable def Hlig (betatgl V0 : ℝ) : H4 →ₗ[ℂ] H4 :=
  ((betatgl + V0 : ℝ) : ℂ) • LinearMap.id - (V0 : ℂ) • espelho

theorem Hlig_apply (betatgl V0 : ℝ) (x : H4) :
    Hlig betatgl V0 x = ((betatgl + V0 : ℝ) : ℂ) • x - (V0 : ℂ) • espelho x := rfl

/-- ★ Os níveis: Φ⁺, Ψ⁺ em `betatgl`; Φ⁻, Ψ⁻ em `betatgl + 2V₀`. -/
theorem os_niveis_do_hamiltoniano_de_ligacao (betatgl V0 : ℝ) (c : Bool) :
    Hlig betatgl V0 (bell (c, false)) = (betatgl : ℂ) • bell (c, false)
    ∧ Hlig betatgl V0 (bell (c, true)) = ((betatgl + 2 * V0 : ℝ) : ℂ) • bell (c, true) := by
  refine ⟨?_, ?_⟩
  · rw [Hlig_apply, os_bell_mais_estao_no_setor c, ← sub_smul]
    congr 1
    push_cast
    ring
  · rw [Hlig_apply, espelho_bell_menos, smul_neg, sub_neg_eq_add, ← add_smul]
    congr 1
    push_cast
    ring

theorem o_espelho_guarda_a_norma (x : H4) : ‖espelho x‖ = ‖x‖ := by
  have h : ⟪espelho x, espelho x⟫_ℂ = ⟪x, x⟫_ℂ := by
    rw [o_espelho_e_autoadjunto, o_espelho_e_involucao]
  have h2 : ‖espelho x‖ ^ 2 = ‖x‖ ^ 2 := by
    have := congrArg Complex.re h
    simpa [inner_self_eq_norm_sq_to_K, ← Complex.ofReal_pow] using this
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp h2

/-- ★ O piso: com `V₀ ≥ 0`, `betatgl · ‖x‖² ≤ Re ⟪x, Hlig x⟫`. -/
theorem o_piso (betatgl V0 : ℝ) (hV : 0 ≤ V0) (x : H4) :
    betatgl * ‖x‖ ^ 2 ≤ (⟪x, Hlig betatgl V0 x⟫_ℂ).re := by
  have hcs : (⟪x, espelho x⟫_ℂ).re ≤ ‖x‖ ^ 2 := by
    have := re_inner_le_norm (𝕜 := ℂ) x (espelho x)
    rw [o_espelho_guarda_a_norma] at this
    calc (⟪x, espelho x⟫_ℂ).re ≤ ‖x‖ * ‖x‖ := this
      _ = ‖x‖ ^ 2 := by ring
  have hxx : (⟪x, x⟫_ℂ).re = ‖x‖ ^ 2 := by
    rw [inner_self_eq_norm_sq_to_K]
    norm_cast
  rw [Hlig_apply, inner_sub_right, inner_smul_right, inner_smul_right, Complex.sub_re,
    Complex.re_ofReal_mul, Complex.re_ofReal_mul, hxx]
  nlinarith

/-- Com `V₀ ≠ 0`, o piso só é atingido no setor de ligação. -/
theorem o_piso_so_e_atingido_no_setor_de_ligacao (betatgl V0 : ℝ) (hV : V0 ≠ 0) (x : H4) :
    Hlig betatgl V0 x = (betatgl : ℂ) • x ↔ NoSetorDeLigacao x := by
  have e : Hlig betatgl V0 x - (betatgl : ℂ) • x = (V0 : ℂ) • (x - espelho x) := by
    rw [Hlig_apply, smul_sub]
    push_cast
    rw [add_smul]
    abel
  have hV' : (V0 : ℂ) ≠ 0 := by exact_mod_cast hV
  unfold NoSetorDeLigacao
  constructor
  · intro h
    rw [h, sub_self] at e
    rcases smul_eq_zero.mp e.symm with h0 | h0
    · exact absurd h0 hV'
    · exact (sub_eq_zero.mp h0).symm
  · intro h
    rw [h, sub_self, smul_zero] at e
    exact sub_eq_zero.mp e

end TGLExt.OSetorDeLigacaoEmH4

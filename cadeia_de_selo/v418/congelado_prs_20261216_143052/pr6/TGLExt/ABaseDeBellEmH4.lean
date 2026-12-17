import TGLExt.AParidadeDoPsibitEmH4

/-!
# A base de Bell em H4 = ℂ² ⊗ ℂ² (candidato, 15/12/2026)

Continua `OPsibitEmH4` e `AParidadeDoPsibitEmH4`.

1. `H4` COMO PRODUTO: `tensor a b` (a Palavra num fator, o Verbo no outro), com
   `⟪a ⊗ b, c ⊗ d⟫ = ⟪a, c⟫ · ⟪b, d⟫` (`o_produto_interno_do_produto`) e todo ket é um produto
   (`todo_ket_e_produto`).
2. A BASE DE BELL: `bell (c, s)`, com `c = false` para Φ, `c = true` para Ψ, e `s` o sinal
   relativo. `★ a_base_de_bell_e_ortonormal`; `baseDeBell` é base ortonormal de `H4`
   (`a_base_de_bell_e_completa`: `∑ ⟪bell i, x⟫ • bell i = x`, a completude da medição).
3. EMARANHAMENTO: nenhum vetor de Bell é um produto (`★ nenhum_bell_e_produto`), logo
   nenhum ket é vetor de Bell (`nenhum_ket_e_de_bell`). A base dos kets e a base de Bell são
   DUAS bases do mesmo `H4`, não a mesma.
4. O QUE AS DISTINGUE: os kets são lidos pelo par `(sinal da Palavra, sinal do Verbo)`;
   os vetores de Bell são lidos pelo par `(paridade, espelho)`, onde `espelho` inverte os
   dois sinais de uma vez (`L ↦ −L`, `∂L ↦ −∂L`). `★ o_bell_e_lido_pela_paridade_e_pelo_espelho`,
   `o_par_paridade_espelho_separa_os_quatro`, e a unicidade
   `★ o_autovetor_comum_e_o_vetor_de_bell`.
5. A PAREDE DA DEGENERESCÊNCIA (o teorema do artigo «Degenerescência da base de Bell no
   Piso de Hilbert», que lá só tem esboço): se os QUATRO vetores de Bell são autovetores de
   um operador `A` com o MESMO autovalor `lam`, então `A = lam • 1`
   (`a_degenerescencia_total_e_escalar`); e se além disso `A` anticomuta com um operador
   não nulo `Q` (no artigo, a paridade), então `lam = 0`
   (`★ a_degenerescencia_total_nao_convive_com_a_anticomutacao`). Logo, em `H4`, não existe
   operador que anticomute com a paridade e tenha os quatro vetores de Bell degenerados com
   autovalor `betatgl > 0` (`nao_ha_tal_operador_com_betatgl`). O enunciado do artigo, lido
   em `H4` como está escrito, NÃO fecha; fica declarado ABERTO o que ele quer dizer
   («restrito ao setor de ligação» precisa de definição).
   O que é verdade e está aqui: para `−V₀ • espelho` (a troca `+ ↔ −` nos dois fatores), o
   nível de baixo `−V₀` é DUPLO, gerado por Φ⁺ e Ψ⁺ (`o_nivel_de_baixo_do_espelho_e_duplo`).

`betatgl` entra só como parâmetro positivo. Nada aqui move `AFronteira` ([OPEN]).
Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.ABaseDeBellEmH4

open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open scoped InnerProductSpace ComplexConjugate

/-! ## 1. H4 como produto de dois ℂ² -/

/-- O espaço de um bit. -/
abbrev H2 : Type := EuclideanSpace ℂ Bool

/-- O ket de um bit. -/
noncomputable def ket2 (b : Bool) : H2 := EuclideanSpace.single b (1 : ℂ)

/-- O produto de dois vetores de um bit, como vetor de `H4`. -/
noncomputable def tensor (a b : H2) : H4 := WithLp.toLp 2 (fun p => a p.1 * b p.2)

@[simp] theorem tensor_apply (a b : H2) (p : Bool × Bool) : tensor a b p = a p.1 * b p.2 := rfl

theorem o_produto_interno_do_produto (a b c d : H2) :
    ⟪tensor a b, tensor c d⟫_ℂ = ⟪a, c⟫_ℂ * ⟪b, d⟫_ℂ := by
  simp only [PiLp.inner_apply, tensor_apply, Fintype.sum_prod_type, Fintype.sum_bool]
  simp only [RCLike.inner_apply, map_mul]
  ring

theorem todo_ket_e_produto (p : Bool × Bool) : ket p = tensor (ket2 p.1) (ket2 p.2) := by
  rcases p with ⟨a, b⟩
  ext ⟨c, d⟩
  cases a <;> cases b <;> cases c <;> cases d <;> simp [ket, ket2]

/-- O determinante 2×2 das quatro amplitudes: zero nos produtos. -/
def det (x : H4) : ℂ := x (false, false) * x (true, true) - x (false, true) * x (true, false)

theorem o_produto_tem_determinante_zero (a b : H2) : det (tensor a b) = 0 := by
  simp only [det, tensor_apply]
  ring

/-! ## 2. O espelho: inverte os dois sinais -/

/-- O espelho: troca `L ↦ −L` e `∂L ↦ −∂L` (inverte os dois bits). -/
noncomputable def espelho : H4 →ₗ[ℂ] H4 where
  toFun x := WithLp.toLp 2 (fun p => x (!p.1, !p.2))
  map_add' x y := by ext p; simp
  map_smul' c x := by ext p; simp

@[simp] theorem espelho_apply (x : H4) (p : Bool × Bool) : espelho x p = x (!p.1, !p.2) := rfl

theorem o_espelho_no_ket (p : Bool × Bool) : espelho (ket p) = ket (!p.1, !p.2) := by
  rcases p with ⟨a, b⟩
  ext ⟨c, d⟩
  cases a <;> cases b <;> cases c <;> cases d <;> simp [ket]

theorem o_espelho_e_involucao (x : H4) : espelho (espelho x) = x := by
  ext p; simp

theorem o_espelho_e_autoadjunto (x y : H4) : ⟪espelho x, y⟫_ℂ = ⟪x, espelho y⟫_ℂ := by
  simp only [PiLp.inner_apply, espelho_apply, Fintype.sum_prod_type, Fintype.sum_bool,
    Bool.not_true, Bool.not_false]
  ring

/-- O espelho comuta com a paridade (inverter os dois sinais não muda o produto). -/
theorem o_espelho_comuta_com_a_paridade (x : H4) :
    espelho (paridade x) = paridade (espelho x) := by
  ext ⟨a, b⟩
  cases a <;> cases b <;> simp [paridade, par, sL, sV]

/-! ## 3. A base de Bell -/

/-- `1/√2`. -/
noncomputable def r : ℂ := ((Real.sqrt 2)⁻¹ : ℝ)

theorem r_mul_r : r * r = 1 / 2 := by
  have h : (Real.sqrt 2)⁻¹ * (Real.sqrt 2)⁻¹ = (1 / 2 : ℝ) := by
    rw [← mul_inv, Real.mul_self_sqrt (by norm_num)]
    norm_num
  unfold r
  rw [← Complex.ofReal_mul, h]
  norm_num

theorem conj_r : conj r = r := Complex.conj_ofReal _

theorem r_ne_zero : r ≠ 0 := by
  intro h
  have := r_mul_r
  rw [h] at this
  norm_num at this

/-- O sinal relativo. -/
def sg (s : Bool) : ℂ := if s then -1 else 1

/-- Os quatro vetores de Bell: `bell (false, s) = (|00⟩ ± |11⟩)/√2` (Φ±) e
    `bell (true, s) = (|01⟩ ± |10⟩)/√2` (Ψ±), com `s = false` para `+`. -/
noncomputable def bell (i : Bool × Bool) : H4 :=
  r • (ket (false, i.1) + sg i.2 • ket (true, !i.1))

theorem inner_comb (k1 k2 k3 k4 : H4) (a b : ℂ) :
    ⟪r • (k1 + a • k2), r • (k3 + b • k4)⟫_ℂ
      = r * r * (⟪k1, k3⟫_ℂ + b * ⟪k1, k4⟫_ℂ + conj a * ⟪k2, k3⟫_ℂ
          + conj a * b * ⟪k2, k4⟫_ℂ) := by
  simp only [inner_add_left, inner_add_right, inner_smul_left, inner_smul_right, conj_r]
  ring

theorem o_produto_dos_bell (i j : Bool × Bool) :
    ⟪bell i, bell j⟫_ℂ = if i = j then (1 : ℂ) else 0 := by
  rcases i with ⟨c, s⟩
  rcases j with ⟨c', s'⟩
  unfold bell
  rw [inner_comb]
  simp only [o_produto_dos_estados]
  cases c <;> cases s <;> cases c' <;> cases s' <;> simp [sg, r_mul_r] <;> norm_num

/-- ★ A base de Bell é ortonormal. -/
theorem a_base_de_bell_e_ortonormal : Orthonormal ℂ bell :=
  orthonormal_iff_ite.mpr o_produto_dos_bell

/-- A base de Bell, como base ortonormal de `H4`. -/
noncomputable def baseDeBell : OrthonormalBasis (Bool × Bool) ℂ H4 :=
  OrthonormalBasis.mk a_base_de_bell_e_ortonormal
    (a_base_de_bell_e_ortonormal.linearIndependent.span_eq_top_of_card_eq_finrank'
      (by rw [dim_H4]; rfl)).ge

@[simp] theorem baseDeBell_apply (i : Bool × Bool) : baseDeBell i = bell i := by
  simp [baseDeBell]

/-- A completude da medição nos quatro vértices de Bell. -/
theorem a_base_de_bell_e_completa (x : H4) : ∑ i, ⟪bell i, x⟫_ℂ • bell i = x := by
  have := baseDeBell.sum_repr' x
  simpa using this

/-! ## 4. Emaranhamento: Bell não é produto, ket não é Bell -/

theorem o_bell_tem_determinante_nao_nulo (i : Bool × Bool) : det (bell i) ≠ 0 := by
  have h := r_ne_zero
  rcases i with ⟨c, s⟩
  cases c <;> cases s <;> simp [det, bell, sg, ket, h]

/-- ★ Nenhum vetor de Bell é um produto: os dois sinais estão emaranhados. -/
theorem nenhum_bell_e_produto (i : Bool × Bool) (a b : H2) : tensor a b ≠ bell i := by
  intro h
  exact o_bell_tem_determinante_nao_nulo i (h ▸ o_produto_tem_determinante_zero a b)

/-- Nenhum ket é vetor de Bell: são duas bases distintas do mesmo `H4`. -/
theorem nenhum_ket_e_de_bell (p i : Bool × Bool) : ket p ≠ bell i := by
  rw [todo_ket_e_produto]
  exact nenhum_bell_e_produto i _ _

/-! ## 5. Bell é lido pela paridade e pelo espelho -/

/-- O autovalor da paridade no vetor de Bell: `−1` em Φ (bits iguais), `+1` em Ψ. -/
def eP (i : Bool × Bool) : ℂ := if i.1 then 1 else -1

/-- ★ Os vetores de Bell são os autovetores comuns da paridade e do espelho. -/
theorem o_bell_e_lido_pela_paridade_e_pelo_espelho (i : Bool × Bool) :
    paridade (bell i) = eP i • bell i ∧ espelho (bell i) = sg i.2 • bell i := by
  rcases i with ⟨c, s⟩
  refine ⟨?_, ?_⟩
  · ext ⟨a, b⟩
    cases c <;> cases a <;> cases b <;> simp [bell, eP, paridade, par, sL, sV, ket] <;> try ring
  · cases c <;> cases s <;>
      simp [bell, sg, map_add, map_smul, o_espelho_no_ket, add_comm]

/-- O par de autovalores `(paridade, espelho)` separa os quatro vetores de Bell. -/
theorem o_par_paridade_espelho_separa_os_quatro (i j : Bool × Bool)
    (h1 : eP i = eP j) (h2 : sg i.2 = sg j.2) : i = j := by
  rcases i with ⟨c, s⟩
  rcases j with ⟨c', s'⟩
  cases c <;> cases c' <;> cases s <;> cases s' <;> first | rfl | (exfalso; revert h1 h2; norm_num [eP, sg])

/-- ★ Unicidade: um vetor que a paridade e o espelho leem com os autovalores de `bell i` é
    um múltiplo de `bell i`. -/
theorem o_autovetor_comum_e_o_vetor_de_bell (i : Bool × Bool) (x : H4)
    (hP : paridade x = eP i • x) (hF : espelho x = sg i.2 • x) :
    x = ⟪bell i, x⟫_ℂ • bell i := by
  have hz : ∀ j, j ≠ i → ⟪bell j, x⟫_ℂ = 0 := by
    intro j hj
    have a1 : eP i * ⟪bell j, x⟫_ℂ = eP j * ⟪bell j, x⟫_ℂ := by
      have e1 : ⟪bell j, paridade x⟫_ℂ = eP i * ⟪bell j, x⟫_ℂ := by
        rw [hP, inner_smul_right]
      have e2 : ⟪bell j, paridade x⟫_ℂ = eP j * ⟪bell j, x⟫_ℂ := by
        rw [← a_paridade_e_involucao_autoadjunta.2,
          (o_bell_e_lido_pela_paridade_e_pelo_espelho j).1, inner_smul_left]
        congr 1
        unfold eP; split_ifs <;> simp
      rw [← e1, e2]
    have a2 : sg i.2 * ⟪bell j, x⟫_ℂ = sg j.2 * ⟪bell j, x⟫_ℂ := by
      have e1 : ⟪bell j, espelho x⟫_ℂ = sg i.2 * ⟪bell j, x⟫_ℂ := by
        rw [hF, inner_smul_right]
      have e2 : ⟪bell j, espelho x⟫_ℂ = sg j.2 * ⟪bell j, x⟫_ℂ := by
        rw [← o_espelho_e_autoadjunto,
          (o_bell_e_lido_pela_paridade_e_pelo_espelho j).2, inner_smul_left]
        congr 1
        unfold sg; split_ifs <;> simp
      rw [← e1, e2]
    by_contra hne
    exact hj (o_par_paridade_espelho_separa_os_quatro j i
      (mul_right_cancel₀ hne a1).symm (mul_right_cancel₀ hne a2).symm)
  have hsum := a_base_de_bell_e_completa x
  rw [Finset.sum_eq_single i (fun j _ hj => by rw [hz j hj, zero_smul])
    (fun h => absurd (Finset.mem_univ i) h)] at hsum
  exact hsum.symm

/-! ## 6. A parede da degenerescência -/

/-- Se os quatro vetores de Bell são autovetores de `A` com o mesmo autovalor, `A` é esse
    escalar em todo o `H4`. -/
theorem a_degenerescencia_total_e_escalar (A : H4 →ₗ[ℂ] H4) (lam : ℂ)
    (h : ∀ i, A (bell i) = lam • bell i) (x : H4) : A x = lam • x := by
  conv_lhs => rw [← a_base_de_bell_e_completa x]
  conv_rhs => rw [← a_base_de_bell_e_completa x]
  rw [map_sum, Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [map_smul, h, smul_comm]

/-- ★ A parede: degenerescência total na base de Bell, com anticomutação com um operador
    não nulo `Q`, força o autovalor zero. -/
theorem a_degenerescencia_total_nao_convive_com_a_anticomutacao (A Q : H4 →ₗ[ℂ] H4) (lam : ℂ)
    (h : ∀ i, A (bell i) = lam • bell i) (hQ : ∃ x, Q x ≠ 0)
    (hanti : ∀ x, A (Q x) + Q (A x) = 0) : lam = 0 := by
  obtain ⟨x, hx⟩ := hQ
  have e := hanti x
  rw [a_degenerescencia_total_e_escalar A lam h, a_degenerescencia_total_e_escalar A lam h,
    map_smul, ← two_smul ℂ, smul_smul] at e
  rcases smul_eq_zero.mp e with h0 | h0
  · simpa using h0
  · exact absurd h0 hx

/-- Em `H4` não há operador que anticomute com a paridade e tenha os quatro vetores de Bell
    degenerados com autovalor `betatgl > 0`. -/
theorem nao_ha_tal_operador_com_betatgl (betatgl : ℝ) (hb : 0 < betatgl) :
    ¬ ∃ A : H4 →ₗ[ℂ] H4, (∀ i, A (bell i) = (betatgl : ℂ) • bell i)
        ∧ (∀ x, A (paridade x) + paridade (A x) = 0) := by
  rintro ⟨A, h, hanti⟩
  have hQ : ∃ x, paridade x ≠ 0 := by
    refine ⟨ket (false, true), ?_⟩
    intro h0
    have := a_paridade_guarda_a_norma (ket (false, true))
    rw [h0, norm_zero] at this
    have hk : ‖ket (false, true)‖ = 1 := os_quatro_estados_sao_ortonormais.1 _
    rw [hk] at this
    norm_num at this
  have := a_degenerescencia_total_nao_convive_com_a_anticomutacao A paridade _ h hQ hanti
  exact hb.ne' (by exact_mod_cast this)

/-- O que vale: para `−V₀ • espelho`, o nível `−V₀` é duplo, gerado por Φ⁺ e Ψ⁺, e o nível
    `+V₀` é duplo, gerado por Φ⁻ e Ψ⁻. -/
theorem o_nivel_de_baixo_do_espelho_e_duplo (V0 : ℂ) (c : Bool) :
    ((-V0) • espelho) (bell (c, false)) = (-V0) • bell (c, false)
    ∧ ((-V0) • espelho) (bell (c, true)) = V0 • bell (c, true) := by
  refine ⟨?_, ?_⟩
  · rw [LinearMap.smul_apply, (o_bell_e_lido_pela_paridade_e_pelo_espelho _).2]
    simp [sg]
  · rw [LinearMap.smul_apply, (o_bell_e_lido_pela_paridade_e_pelo_espelho _).2]
    simp [sg]

end TGLExt.ABaseDeBellEmH4

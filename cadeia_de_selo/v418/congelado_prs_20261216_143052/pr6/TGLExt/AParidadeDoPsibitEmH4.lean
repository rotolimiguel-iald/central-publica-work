import TGLExt.OPsibitEmH4

/-!
# A paridade do psibit como operador de H4 (candidato, 15/12/2026)

Continua `TGLExt.OPsibitEmH4` (o par de bits como base ortonormal de `H4`). Aqui entram:

1. A CONVENÇÃO DOS BITS, a mesma do código (`_nominate` do ACOM mirror, embutido no um.py):
   primeiro bit `[L < 0]`, segundo bit `[∂L > 0]`, índice `2·[L<0] + [∂L>0]`.
2. OS QUATRO NOMES do Tratado, presos ao PAR DE SINAIS (não ao índice):
   COLAPSO⁺ (+,−), ASCENSÃO⁺ (+,+), EMERGÊNCIA⁻ (−,+), QUEDA⁻ (−,−).
3. A PARIDADE `sign L · sign ∂L`, e o vetor `PARITY = [−1,+1,+1,−1]` do código:
   `★ o_vetor_do_codigo_e_o_produto_dos_sinais`.
4. A DIVERGÊNCIA DA TABELA, em teorema: com a numeração da tabela (|2⟩ = (−,+), |3⟩ = (−,−)) o
   mesmo vetor `PARITY` dá `sign ∂L`, e não o produto (`com_a_tabela_o_vetor_le_so_o_verbo`,
   `a_tabela_e_a_formula_divergem`). Este módulo segue a FÓRMULA (o produto), como o
   `TGLExt.Psibit` da v395. A divergência fica dita; não é corrigida aqui.
5. OS OPERADORES em `H4`: `sinalDaPalavra` (lê `sign L`), `sinalDoVerbo` (lê `sign ∂L`) e
   `paridade` (o produto dos dois). São involuções autoadjuntas que comutam; os kets são os
   autovetores comuns e o par de autovalores lê o estado (`★ os_dois_sinais_leem_o_estado`).
   `★ a_paridade_e_involucao_autoadjunta`, `a_paridade_guarda_a_norma`,
   `a_paridade_parte_o_espaco` (todo vetor é concordante + discordante).
6. O OPERADOR DA PALAVRA `W L dL := ket (bits L dL)` e a sua leitura pelos sinais reais
   (`o_operador_da_palavra_le_os_sinais`), fora dos zeros.
7. A FIXAÇÃO DO VERBO À PALAVRA: `L_recon = s · g² · (1 + betatgl · paridade)`. Com
   `0 < betatgl < 1` e `g ≠ 0`, a reconstrução guarda a Palavra (o sinal) e a paridade se lê
   de volta (`★ a_fixacao_guarda_a_palavra_e_a_paridade`). `betatgl` entra como PARÂMETRO com
   a hipótese `0 < betatgl < 1`; o valor `α·√e` não é usado nem afirmado aqui.

O que NÃO está aqui: quem calcula `L` e `∂L` (a dinâmica); a base de Bell (módulo
`ABaseDeBellEmH4`); nenhum enunciado sobre `AFronteira`, que segue [OPEN].
Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.AParidadeDoPsibitEmH4

open TGLExt.OPsibitEmH4
open scoped InnerProductSpace

/-! ## 1. A convenção dos bits e o índice -/

/-- Os dois bits do código: `[L < 0]` e `[∂L > 0]`. -/
noncomputable def bits (L dL : ℝ) : Bool × Bool := (decide (L < 0), decide (0 < dL))

/-- O índice do código: `2·[L<0] + [∂L>0]`. -/
def indice (p : Bool × Bool) : Fin 4 :=
  ⟨2 * p.1.toNat + p.2.toNat, by rcases p with ⟨a, b⟩; cases a <;> cases b <;> decide⟩

theorem o_indice_e_bijecao : Function.Bijective indice := by decide

/-- O sinal da Palavra (`sign L`) lido do primeiro bit. -/
def sL (p : Bool × Bool) : ℤ := if p.1 then -1 else 1

/-- O sinal do Verbo (`sign ∂L`) lido do segundo bit. -/
def sV (p : Bool × Bool) : ℤ := if p.2 then 1 else -1

/-- A paridade: o produto dos dois sinais. -/
def par (p : Bool × Bool) : ℤ := sL p * sV p

/-- O vetor do código: `PARITY = [-1, +1, +1, -1]`, por índice. -/
def PARITY : Fin 4 → ℤ := ![-1, 1, 1, -1]

/-- O vetor do código: `SIGN_L_OF_STATE = [+1, +1, -1, -1]`, por índice. -/
def SIGN_L_OF_STATE : Fin 4 → ℤ := ![1, 1, -1, -1]

/-- ★ Com o índice da fórmula, o vetor `PARITY` do código é o produto `sign L · sign ∂L`, e
    `SIGN_L_OF_STATE` é `sign L`. -/
theorem o_vetor_do_codigo_e_o_produto_dos_sinais :
    (∀ p, PARITY (indice p) = par p) ∧ (∀ p, SIGN_L_OF_STATE (indice p) = sL p) := by
  decide

theorem a_paridade_e_um_sinal (p : Bool × Bool) : par p = 1 ∨ par p = -1 := by
  revert p; decide

theorem par_mul_par (p : Bool × Bool) : par p * par p = 1 := by
  revert p; decide

/-! ## 2. Os quatro nomes, presos ao par de sinais -/

/-- Os quatro estados do Tratado. -/
inductive Nome where
  | colapso | ascensao | emergencia | queda
  deriving DecidableEq, Fintype

/-- O par de bits de cada nome: COLAPSO⁺ (+,−), ASCENSÃO⁺ (+,+), EMERGÊNCIA⁻ (−,+),
    QUEDA⁻ (−,−). -/
def Nome.par : Nome → Bool × Bool
  | .colapso => (false, false)
  | .ascensao => (false, true)
  | .emergencia => (true, true)
  | .queda => (true, false)

theorem os_nomes_sao_os_quatro_pares : Function.Bijective Nome.par := by decide

/-- Os sinais de cada nome, como no Tratado. -/
theorem os_sinais_dos_nomes :
    (sL Nome.colapso.par = 1 ∧ sV Nome.colapso.par = -1)
    ∧ (sL Nome.ascensao.par = 1 ∧ sV Nome.ascensao.par = 1)
    ∧ (sL Nome.emergencia.par = -1 ∧ sV Nome.emergencia.par = 1)
    ∧ (sL Nome.queda.par = -1 ∧ sV Nome.queda.par = -1) := by decide

/-- Concordantes (paridade +1): ASCENSÃO⁺ e QUEDA⁻. Discordantes (−1): COLAPSO⁺ e
    EMERGÊNCIA⁻. É a leitura do produto. -/
theorem a_paridade_dos_nomes :
    par Nome.ascensao.par = 1 ∧ par Nome.queda.par = 1
    ∧ par Nome.colapso.par = -1 ∧ par Nome.emergencia.par = -1 := by decide

/-- O índice da fórmula em cada nome: 0, 1, 3, 2. A tabela do Tratado e da patente numera
    EMERGÊNCIA⁻ como 2 e QUEDA⁻ como 3. -/
theorem o_indice_dos_nomes :
    indice Nome.colapso.par = 0 ∧ indice Nome.ascensao.par = 1
    ∧ indice Nome.emergencia.par = 3 ∧ indice Nome.queda.par = 2 := by decide

/-! ## 3. A divergência entre a tabela e a fórmula, em teorema -/

/-- A numeração da TABELA (Tratado e patente): |0⟩ (+,−), |1⟩ (+,+), |2⟩ (−,+), |3⟩ (−,−). -/
def tabela : Fin 4 → Bool × Bool := ![(false, false), (false, true), (true, true), (true, false)]

/-- Com a numeração da tabela, o vetor `PARITY` do código lê só `sign ∂L` (o Verbo). -/
theorem com_a_tabela_o_vetor_le_so_o_verbo : ∀ i, PARITY i = sV (tabela i) := by decide

/-- A tabela e a fórmula divergem exatamente nos índices 2 e 3, e com a tabela o vetor
    `PARITY` não é o produto dos sinais. -/
theorem a_tabela_e_a_formula_divergem :
    (∀ i, indice (tabela i) = i ↔ (i = 0 ∨ i = 1))
    ∧ indice (tabela 2) = 3 ∧ indice (tabela 3) = 2
    ∧ PARITY 2 ≠ par (tabela 2) ∧ PARITY 3 ≠ par (tabela 3) := by decide

/-! ## 4. Os operadores de sinal em H4 -/

/-- O operador diagonal de um sinal por estado. -/
noncomputable def diag (s : Bool × Bool → ℤ) : H4 →ₗ[ℂ] H4 where
  toFun x := WithLp.toLp 2 (fun p => (s p : ℂ) * x p)
  map_add' x y := by
    ext p
    simp [mul_add]
  map_smul' c x := by
    ext p
    simp [mul_left_comm]

@[simp] theorem diag_apply (s : Bool × Bool → ℤ) (x : H4) (p : Bool × Bool) :
    diag s x p = (s p : ℂ) * x p := rfl

/-- O operador que lê `sign L`. -/
noncomputable def sinalDaPalavra : H4 →ₗ[ℂ] H4 := diag sL

/-- O operador que lê `sign ∂L`. -/
noncomputable def sinalDoVerbo : H4 →ₗ[ℂ] H4 := diag sV

/-- O operador de paridade. -/
noncomputable def paridade : H4 →ₗ[ℂ] H4 := diag par

theorem diag_ket (s : Bool × Bool → ℤ) (p : Bool × Bool) :
    diag s (ket p) = (s p : ℂ) • ket p := by
  ext q
  by_cases h : q = p
  · subst h; simp [ket]
  · simp [ket, h]

/-- Os kets são autovetores dos três operadores, com os sinais por autovalor. -/
theorem os_kets_sao_autovetores (p : Bool × Bool) :
    sinalDaPalavra (ket p) = (sL p : ℂ) • ket p
    ∧ sinalDoVerbo (ket p) = (sV p : ℂ) • ket p
    ∧ paridade (ket p) = (par p : ℂ) • ket p :=
  ⟨diag_ket _ _, diag_ket _ _, diag_ket _ _⟩

/-- A paridade é o produto dos dois operadores de sinal, e eles comutam. -/
theorem a_paridade_e_o_produto_dos_operadores (x : H4) :
    paridade x = sinalDaPalavra (sinalDoVerbo x)
    ∧ sinalDaPalavra (sinalDoVerbo x) = sinalDoVerbo (sinalDaPalavra x) := by
  refine ⟨?_, ?_⟩
  · ext p
    simp [paridade, sinalDaPalavra, sinalDoVerbo, par, mul_assoc]
  · ext p
    simp [sinalDaPalavra, sinalDoVerbo, mul_left_comm]

theorem diag_invol (s : Bool × Bool → ℤ) (hs : ∀ p, s p * s p = 1) (x : H4) :
    diag s (diag s x) = x := by
  ext p
  have h : ((s p : ℂ)) * (s p : ℂ) = 1 := by exact_mod_cast hs p
  simp [← mul_assoc, h]

theorem diag_sim (s : Bool × Bool → ℤ) (x y : H4) :
    ⟪diag s x, y⟫_ℂ = ⟪x, diag s y⟫_ℂ := by
  simp only [PiLp.inner_apply, diag_apply]
  refine Finset.sum_congr rfl fun p _ => ?_
  first | (simp; done) | (simp; ring)

/-- ★ A paridade é uma involução autoadjunta: `P² = 1` e `⟪P x, y⟫ = ⟪x, P y⟫`. -/
theorem a_paridade_e_involucao_autoadjunta :
    (∀ x, paridade (paridade x) = x) ∧ (∀ x y, ⟪paridade x, y⟫_ℂ = ⟪x, paridade y⟫_ℂ) :=
  ⟨diag_invol par par_mul_par, diag_sim par⟩

/-- A paridade guarda a norma (é unitária). -/
theorem a_paridade_guarda_a_norma (x : H4) : ‖paridade x‖ = ‖x‖ := by
  have h : ⟪paridade x, paridade x⟫_ℂ = ⟪x, x⟫_ℂ := by
    rw [a_paridade_e_involucao_autoadjunta.2, a_paridade_e_involucao_autoadjunta.1]
  have h2 : ‖paridade x‖ ^ 2 = ‖x‖ ^ 2 := by
    have := congrArg Complex.re h
    simpa [inner_self_eq_norm_sq_to_K, ← Complex.ofReal_pow] using this
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp h2

/-- A paridade parte o espaço: todo vetor é a soma de um concordante (`P x₊ = x₊`) e de um
    discordante (`P x₋ = −x₋`). -/
theorem a_paridade_parte_o_espaco (x : H4) :
    ∃ xp xm : H4, x = xp + xm ∧ paridade xp = xp ∧ paridade xm = -xm := by
  refine ⟨(1 / 2 : ℂ) • (x + paridade x), (1 / 2 : ℂ) • (x - paridade x), ?_, ?_, ?_⟩
  · rw [← smul_add]
    have : x + paridade x + (x - paridade x) = (2 : ℂ) • x := by rw [two_smul]; abel
    rw [this, smul_smul]; norm_num
  · rw [map_smul, map_add, a_paridade_e_involucao_autoadjunta.1, add_comm]
  · rw [map_smul, map_sub, a_paridade_e_involucao_autoadjunta.1, ← smul_neg, neg_sub]

/-- A paridade não é um múltiplo da identidade: tem os dois autovalores. -/
theorem a_paridade_tem_os_dois_autovalores :
    paridade (ket Nome.ascensao.par) = ket Nome.ascensao.par
    ∧ paridade (ket Nome.colapso.par) = -ket Nome.colapso.par := by
  refine ⟨?_, ?_⟩
  · rw [(os_kets_sao_autovetores _).2.2]; simp [par, sL, sV, Nome.par]
  · rw [(os_kets_sao_autovetores _).2.2]; simp [par, sL, sV, Nome.par]

/-- ★ Os dois sinais leem o estado: o par de autovalores `(sign L, sign ∂L)` determina o ket.
    É o «sem o pareamento não há leitura» em H4: um sinal só não separa os quatro. -/
theorem os_dois_sinais_leem_o_estado :
    (∀ p q, sL p = sL q → sV p = sV q → ket p = ket q)
    ∧ (∃ p q, sL p = sL q ∧ ket p ≠ ket q)
    ∧ (∃ p q, sV p = sV q ∧ ket p ≠ ket q)
    ∧ (∃ p q, par p = par q ∧ ket p ≠ ket q) := by
  refine ⟨?_, ⟨(false, false), (false, true), by decide, ?_⟩,
    ⟨(false, false), (true, false), by decide, ?_⟩,
    ⟨(false, false), (true, true), by decide, ?_⟩⟩
  · intro p q h1 h2
    have : p = q := by revert p q; decide
    rw [this]
  · exact fun h => absurd (o_psibit_nao_confunde h) (by decide)
  · exact fun h => absurd (o_psibit_nao_confunde h) (by decide)
  · exact fun h => absurd (o_psibit_nao_confunde h) (by decide)

/-! ## 5. O operador da Palavra: `W L dL = |sign L, sign ∂L⟩` -/

/-- O operador da Palavra do artigo, no ponto: leva o par `(L, ∂L)` ao ket dos dois sinais. -/
noncomputable def W (L dL : ℝ) : H4 := ket (bits L dL)

/-- Fora dos zeros, os dois bits são os dois sinais reais, e a paridade é o sinal do
    produto `L · ∂L`. -/
theorem os_bits_leem_os_sinais (L dL : ℝ) (hL : L ≠ 0) (hd : dL ≠ 0) :
    ((sL (bits L dL) : ℤ) : ℝ) = (SignType.sign L : ℝ)
    ∧ ((sV (bits L dL) : ℤ) : ℝ) = (SignType.sign dL : ℝ)
    ∧ ((par (bits L dL) : ℤ) : ℝ) = (SignType.sign (L * dL) : ℝ) := by
  have h1 : ((sL (bits L dL) : ℤ) : ℝ) = (SignType.sign L : ℝ) := by
    rcases lt_or_gt_of_ne hL with h | h
    · simp [sL, bits, h, _root_.sign_neg h]
    · simp [sL, bits, not_lt.mpr h.le, _root_.sign_pos h]
  have h2 : ((sV (bits L dL) : ℤ) : ℝ) = (SignType.sign dL : ℝ) := by
    rcases lt_or_gt_of_ne hd with h | h
    · simp [sV, bits, not_lt.mpr h.le, _root_.sign_neg h]
    · simp [sV, bits, h, _root_.sign_pos h]
  refine ⟨h1, h2, ?_⟩
  rw [_root_.sign_mul]
  simp only [par]
  push_cast
  rw [h1, h2]

/-- O operador da Palavra entrega um autovetor dos operadores de sinal com os sinais de
    `L` e `∂L` (fora dos zeros). -/
theorem o_operador_da_palavra_le_os_sinais (L dL : ℝ) :
    sinalDaPalavra (W L dL) = (sL (bits L dL) : ℂ) • W L dL
    ∧ sinalDoVerbo (W L dL) = (sV (bits L dL) : ℂ) • W L dL
    ∧ paridade (W L dL) = (par (bits L dL) : ℂ) • W L dL :=
  os_kets_sao_autovetores _

/-- Todo ket é atingido: o operador da Palavra é sobre os quatro estados. -/
theorem o_operador_da_palavra_atinge_os_quatro (p : Bool × Bool) :
    ∃ L dL : ℝ, L ≠ 0 ∧ dL ≠ 0 ∧ W L dL = ket p := by
  rcases p with ⟨a, b⟩
  refine ⟨if a then -1 else 1, if b then 1 else -1, ?_, ?_, ?_⟩
  · cases a <;> simp
  · cases b <;> simp
  · have h1 : ¬ ((1 : ℝ) < 0) := by norm_num
    cases a <;> cases b <;> simp [W, bits, h1]

/-! ## 6. A fixação do Verbo à Palavra -/

/-- `L_recon = s · g² · (1 + betatgl · paridade)`. -/
def recon (betatgl : ℝ) (s : ℤ) (g : ℝ) (pi : ℤ) : ℝ := (s : ℝ) * g ^ 2 * (1 + betatgl * (pi : ℝ))

/-- ★ Com `0 < betatgl < 1` e `g ≠ 0`: a reconstrução tem o sinal da Palavra, e do valor
    reconstruído se leem de volta a Palavra e a paridade (logo também o Verbo). -/
theorem a_fixacao_guarda_a_palavra_e_a_paridade (betatgl g : ℝ) (h0 : 0 < betatgl)
    (h1 : betatgl < 1) (hg : g ≠ 0) (s pi s' pi' : ℤ)
    (hs : s = 1 ∨ s = -1) (hp : pi = 1 ∨ pi = -1) (hs' : s' = 1 ∨ s' = -1)
    (hp' : pi' = 1 ∨ pi' = -1) :
    (0 < recon betatgl s g pi ↔ s = 1)
    ∧ (recon betatgl s g pi = recon betatgl s' g pi' → s = s' ∧ pi = pi') := by
  have hg2 : 0 < g ^ 2 := by positivity
  have hpos : ∀ q : ℤ, (q = 1 ∨ q = -1) → 0 < 1 + betatgl * (q : ℝ) := by
    rintro q (rfl | rfl) <;> push_cast <;> linarith
  have key : ∀ (t q : ℤ), (t = 1 ∨ t = -1) → (q = 1 ∨ q = -1) →
      (0 < recon betatgl t g q ↔ t = 1) := by
    intro t q ht hq
    have hq' := hpos q hq
    rcases ht with rfl | rfl
    · simp only [recon]; push_cast
      constructor
      · intro _; trivial
      · intro _; positivity
    · simp only [recon]; push_cast
      constructor
      · intro h
        exfalso
        have : 0 < g ^ 2 * (1 + betatgl * (q : ℝ)) := mul_pos hg2 hq'
        nlinarith
      · intro h; exact absurd h (by decide)
  refine ⟨key s pi hs hp, ?_⟩
  intro h
  have hss : s = s' := by
    have a := key s pi hs hp
    have b := key s' pi' hs' hp'
    rw [h] at a
    rcases hs with rfl | rfl <;> rcases hs' with rfl | rfl
    · rfl
    · exact absurd (b.mp (a.mpr rfl)) (by decide)
    · exact absurd (a.mp (b.mpr rfl)) (by decide)
    · rfl
  refine ⟨hss, ?_⟩
  subst hss
  have hsne : (s : ℝ) ≠ 0 := by rcases hs with rfl | rfl <;> norm_num
  have hc : (s : ℝ) * g ^ 2 ≠ 0 := mul_ne_zero hsne hg2.ne'
  simp only [recon] at h
  have h3 : 1 + betatgl * (pi : ℝ) = 1 + betatgl * (pi' : ℝ) := mul_left_cancel₀ hc h
  have h4 : (pi : ℝ) = (pi' : ℝ) := by
    have : betatgl * (pi : ℝ) = betatgl * (pi' : ℝ) := by linarith
    exact mul_left_cancel₀ h0.ne' this
  exact_mod_cast h4

end TGLExt.AParidadeDoPsibitEmH4

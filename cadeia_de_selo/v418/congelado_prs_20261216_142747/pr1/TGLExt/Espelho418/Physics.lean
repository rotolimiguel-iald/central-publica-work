import TGLExt.IALDGraviton
import TGLExt.TheGravitonIsTheConjugatedPhase
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.Matrix.PosDef


/-!
# O psibit em H4 (candidato, 15/12/2026)

O artigo define `PsiBit(L) = (sign L, sign ∂L)` e diz «4 estados ortonormais, 2 bits». Aqui
isso fica em tipo: `H4` é o espaço de Hilbert complexo sobre o par de bits, de dimensão 4, e
os quatro pares são uma família ortonormal.

* `dim_H4`: `Module.finrank ℂ H4 = 4`.
* `★ os_quatro_estados_sao_ortonormais`: `Orthonormal ℂ ket`.
* `o_produto_dos_estados`: `⟪ket p, ket q⟫ = if p = q then 1 else 0`.
* `o_psibit_nao_confunde`: `ket` é injetora.

O que NÃO está aqui: a dinâmica (quem calcula os dois sinais), a base de Bell, o acoplamento
`betatgl`, nem ligação com os 4 estados do `interleaved_reader`. É a identificação dos 2 bits
com uma base ortonormal, e só. Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OPsibitEmH4

open scoped InnerProductSpace

/-- O espaço do par de bits. -/
abbrev H4 : Type := EuclideanSpace ℂ (Bool × Bool)

/-- O estado do par `(sign L, sign ∂L)`. -/
noncomputable def ket (p : Bool × Bool) : H4 := EuclideanSpace.single p (1 : ℂ)

theorem dim_H4 : Module.finrank ℂ H4 = 4 := by
  rw [finrank_euclideanSpace]
  rfl

/-- ★ Os quatro estados são ortonormais. -/
theorem os_quatro_estados_sao_ortonormais : Orthonormal ℂ ket :=
  EuclideanSpace.orthonormal_single

theorem o_produto_dos_estados (p q : Bool × Bool) :
    ⟪ket p, ket q⟫_ℂ = if p = q then (1 : ℂ) else 0 :=
  orthonormal_iff_ite.mp os_quatro_estados_sao_ortonormais p q

theorem o_psibit_nao_confunde : Function.Injective ket :=
  os_quatro_estados_sao_ortonormais.linearIndependent.injective

end TGLExt.OPsibitEmH4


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


/-!
# O J de Tomita no vetor de Bell: o zero modular como indexação (candidato, 15/12/2026)

Fala do operador (15/12/2026): «o J de Tomita no zero é o nosso índice, é a indexação, o
emaranhamento em nós; a indexação total». Este módulo dá a isso um enunciado em `H4`.

O PAR: a álgebra `M` das matrizes 2×2 agindo no PRIMEIRO fator de `H4 = ℂ² ⊗ ℂ²` (`esq a`),
e o vetor `Ω := Φ⁺ = bell (false, false)`, o vetor emaranhado máximo.

1. `★ a_indexacao_total`: `a ↦ esq a Ω` é uma BIJEÇÃO entre a álgebra e `H4`. O vetor de
   Bell é cíclico (todo vetor é `a Ω`) e separante (`a Ω = 0 ⇒ a = 0`): cada vetor de `H4`
   tem um e um só índice na álgebra. É o «índice» em teorema.
2. `★ sem_emaranhamento_nao_ha_indexacao`: um ket produto NÃO é separante (há `a ≠ 0` com
   `a |00⟩ = 0`). A indexação total pede o emaranhamento.
3. O `J`: a conjugação com troca dos dois fatores, `(J x)(i, j) = conj (x (j, i))`. É
   antilinear, involução, antiunitária (`o_J_e_antiunitario`), fixa `Ω` (`o_J_fixa_o_vetor`).
4. `★ o_J_e_o_operador_de_tomita_no_zero_modular`: `J (a Ω) = aᴴ Ω`. O operador de Tomita
   `S : a Ω ↦ a* Ω` É o próprio `J`; não sobra parte positiva. `o_modular_e_trivial`:
   `‖aᴴ Ω‖ = ‖a Ω‖`, isto é, `Δ = 1`: o vetor de Bell é o ZERO MODULAR do par.
5. `★ o_J_leva_a_algebra_ao_comutante`: `J (esq a) J = dir (conj a)`, e `esq a` comuta com
   `dir b`. O espelho de Tomita leva o primeiro fator ao segundo (a Palavra ao Verbo).

O QUE É LEITURA, não teorema: que este `J` seja «o nosso índice» da teoria fora de `H4`.
Em `H4` o enunciado é: no vetor de Bell o operador de Tomita é só o `J` (zero modular) e o
vetor indexa a álgebra inteira. Para um estado fiel NÃO maximal, `Δ ≠ 1` e `S ≠ J`; o grau
finito geral está em `ATomitaFinitoGeral` e vizinhos (não usados aqui).

Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OJDeTomitaNoVetorDeBell

open TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4 TGLExt.ABaseDeBellEmH4
open scoped InnerProductSpace ComplexConjugate

/-- As matrizes de um fator. -/
abbrev M2 : Type := Matrix Bool Bool ℂ

/-- A álgebra agindo no primeiro fator: `a ⊗ 1`. -/
noncomputable def esq (a : M2) : H4 →ₗ[ℂ] H4 where
  toFun x := WithLp.toLp 2 (fun p => ∑ k, a p.1 k * x (k, p.2))
  map_add' x y := by ext p; simp [mul_add, Finset.sum_add_distrib]
  map_smul' c x := by ext p; simp [mul_left_comm]; ring

/-- O comutante: `1 ⊗ b`, agindo no segundo fator. -/
noncomputable def dir (b : M2) : H4 →ₗ[ℂ] H4 where
  toFun x := WithLp.toLp 2 (fun p => ∑ k, b p.2 k * x (p.1, k))
  map_add' x y := by ext p; simp [mul_add, Finset.sum_add_distrib]
  map_smul' c x := by ext p; simp [mul_left_comm]; ring

@[simp] theorem esq_apply (a : M2) (x : H4) (p : Bool × Bool) :
    esq a x p = ∑ k, a p.1 k * x (k, p.2) := rfl

@[simp] theorem dir_apply (b : M2) (x : H4) (p : Bool × Bool) :
    dir b x p = ∑ k, b p.2 k * x (p.1, k) := rfl

/-- O vetor: `Ω = Φ⁺`. -/
noncomputable def Ω : H4 := bell (false, false)

theorem Omega_apply (i j : Bool) : Ω (i, j) = if i = j then r else 0 := by
  cases i <;> cases j <;> simp [Ω, bell, sg, ket]

theorem esq_Omega (a : M2) (i j : Bool) : esq a Ω (i, j) = r * a i j := by
  cases j <;> simp [Omega_apply, mul_comm]

/-- O J: conjugação com troca dos dois fatores. -/
noncomputable def J (x : H4) : H4 := WithLp.toLp 2 (fun p => conj (x (p.2, p.1)))

@[simp] theorem J_apply (x : H4) (p : Bool × Bool) : J x p = conj (x (p.2, p.1)) := rfl

theorem o_J_e_involucao (x : H4) : J (J x) = x := by
  ext p; simp

theorem o_J_e_antilinear (c : ℂ) (x y : H4) : J (c • x + y) = conj c • J x + J y := by
  ext p; simp

/-- O J é antiunitário: `⟪J x, J y⟫ = ⟪y, x⟫`. -/
theorem o_J_e_antiunitario (x y : H4) : ⟪J x, J y⟫_ℂ = ⟪y, x⟫_ℂ := by
  simp only [PiLp.inner_apply, J_apply, Fintype.sum_prod_type, Fintype.sum_bool,
    RCLike.inner_apply, Complex.conj_conj]
  ring

theorem o_J_fixa_o_vetor : J Ω = Ω := by
  ext ⟨i, j⟩
  cases i <;> cases j <;> simp [Omega_apply, conj_r]

/-- ★ No vetor de Bell o operador de Tomita é o próprio J: `J (a Ω) = aᴴ Ω`. -/
theorem o_J_e_o_operador_de_tomita_no_zero_modular (a : M2) :
    J (esq a Ω) = esq a.conjTranspose Ω := by
  ext ⟨i, j⟩
  rw [J_apply, esq_Omega, esq_Omega]
  simp [conj_r, Matrix.conjTranspose_apply]

theorem norma_J (x : H4) : ‖J x‖ = ‖x‖ := by
  have h : ⟪J x, J x⟫_ℂ = ⟪x, x⟫_ℂ := o_J_e_antiunitario x x
  have h2 : ‖J x‖ ^ 2 = ‖x‖ ^ 2 := by
    have := congrArg Complex.re h
    simpa [inner_self_eq_norm_sq_to_K, ← Complex.ofReal_pow] using this
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp h2

/-- O modular é trivial no vetor de Bell: `‖aᴴ Ω‖ = ‖a Ω‖` (`Δ = 1`). -/
theorem o_modular_e_trivial (a : M2) : ‖esq a.conjTranspose Ω‖ = ‖esq a Ω‖ := by
  rw [← o_J_e_o_operador_de_tomita_no_zero_modular, norma_J]

/-- ★ A indexação total: `a ↦ a Ω` é bijeção entre a álgebra e `H4`. -/
theorem a_indexacao_total : Function.Bijective (fun a : M2 => esq a Ω) := by
  have hr := r_ne_zero
  constructor
  · intro a b h
    ext i j
    have h2 : esq a Ω (i, j) = esq b Ω (i, j) := by
      have := congrArg (fun x : H4 => x (i, j)) h
      exact this
    rw [esq_Omega, esq_Omega] at h2
    exact mul_left_cancel₀ hr h2
  · intro x
    refine ⟨Matrix.of (fun i j => r⁻¹ * x (i, j)), ?_⟩
    ext ⟨i, j⟩
    show esq _ Ω (i, j) = x (i, j)
    rw [esq_Omega]
    simp [hr]

/-- ★ Sem emaranhamento não há indexação: o ket produto não é separante. -/
theorem sem_emaranhamento_nao_ha_indexacao :
    ∃ a : M2, a ≠ 0 ∧ esq a (ket (false, false)) = 0 := by
  refine ⟨Matrix.of (fun i k => if i = false ∧ k = true then (1 : ℂ) else 0), ?_, ?_⟩
  · intro h
    have := congrFun (congrFun h false) true
    simp at this
  · ext ⟨i, j⟩
    cases i <;> cases j <;> simp [ket]

/-- ★ O J leva a álgebra ao comutante: `J (a ⊗ 1) J = 1 ⊗ conj a`. -/
theorem o_J_leva_a_algebra_ao_comutante (a : M2) (x : H4) :
    J (esq a (J x)) = dir (a.map conj) x := by
  ext ⟨i, j⟩
  simp

/-- A álgebra do primeiro fator comuta com a do segundo. -/
theorem a_algebra_comuta_com_o_comutante (a b : M2) (x : H4) :
    esq a (dir b x) = dir b (esq a x) := by
  ext ⟨i, j⟩
  simp only [esq_apply, dir_apply, Fintype.sum_bool]
  ring

end TGLExt.OJDeTomitaNoVetorDeBell


/-!
# O gerador de Lindblad da fronteira, em dimensão finita e sobre H4 (candidato, 15/12/2026)

Definição do operador (15/12/2026): o operador de Lindblad da teoria é
`𝓛 = √betatgl · √K_∂`, com `K_∂` o gerador modular da fronteira; ele dá a dissipação
irreversível que colapsa o sistema para um atrator identificável (a «jurisdição»).

Aqui isso é tipado em DIMENSÃO FINITA, com `K_∂` DIAGONAL e não negativo: `K = diagonal k`,
`k p ≥ 0`, sobre um conjunto finito de estados `ι` (no fim, `ι = Bool × Bool`, os estados de
`H4`). O que o kernel declarava faltar (`BoostEDissipador`: operador de salto, gerador
completo, positividade) fica, neste grau, assim:

1. O SALTO: `salto betatgl k = √betatgl • √K` e `saltoᴴ * salto = betatgl • K`
   (`o_salto_e_a_raiz`).
2. O GERADOR COMPLETO `gerador ρ = L ρ Lᴴ − ½ (LᴴL ρ + ρ LᴴL)` e a sua forma por entrada:
   `★ o_gerador_por_entrada`: `(gerador ρ) p q = −(betatgl/2) · (√k_p − √k_q)² · ρ p q`.
   O gerador não mexe nas populações; apaga a coerência entre níveis modulares distintos.
3. `o_gerador_preserva_o_traco` (traço zero) e `o_gerador_preserva_o_adjunto`.
4. O ATRATOR (a «jurisdição»): `★ o_atrator_e_a_jurisdicao`: com `betatgl > 0`,
   `gerador ρ = 0` se e só se `ρ p q = 0` sempre que `k p ≠ k q`. Os estados estacionários
   são os blocos-diagonais do gerador modular: identificáveis por `K`.
5. NO ZERO MODULAR NÃO HÁ DISSIPAÇÃO: se `k` é constante o gerador é nulo
   (`no_zero_modular_nao_ha_dissipacao`). E o gerador modular DOS DOIS LADOS
   (`h a − h b`, como o `log Δ` de Tomita em `H4`) só é não negativo se for nulo
   (`o_modular_dos_dois_lados_so_e_positivo_se_nulo`): para a raiz existir, `K_∂` tem de
   ser o gerador de UM lado (`kDaBorda`, a energia modular do primeiro fator).
6. DE ONDE SAI `1 − betatgl`, em duas formas exatas:
   (a) O PASSO SEM SALTO: `semSalto ρ = ρ − ½ (LᴴL ρ + ρ LᴴL)` multiplica a população `p`
       por `1 − betatgl · k_p`, e o termo de salto devolve `betatgl · k_p`
       (`★ o_passo_sem_salto_e_o_que_o_salto_devolve`). Com `K` projetor (a cláusula
       violada) o fator é `1 − betatgl` nos violadores e `1` no Nome; compondo um salto por
       cláusula, `(1 − betatgl)^(número de cláusulas violadas)`
       (`★ o_passo_de_muitos_saltos`). É O MESMO PESO de `OPassoEOFim`
       (`(1 − β)^(k·custo)`): o passo de lá é o fluxo SEM SALTO deste gerador, com um salto
       `√betatgl · K_j` por cláusula. Lá o traço cai (o ciclo encerra); aqui o salto devolve
       o que o passo tirou e o traço fica. A ponte formal com `custoCNF` não está tipada
       neste módulo (a cadeia de imports é outra); o fator é o mesmo por este teorema.
   (b) O PASSO COMPLETO `passo ρ = ρ + gerador ρ` multiplica a coerência `(p, q)` por
       `1 − (betatgl/2)(√k_p − √k_q)²` (`o_passo_por_entrada`). O fator é EXATAMENTE
       `1 − betatgl` quando o vão de `√K` é `√2`, isto é, `K = 2Q` com `Q` projetor
       (`★ o_passo_do_projetor`), e depois de `n` passos `(1 − betatgl)^n`
       (`depois_de_n_passos`). Com outro vão o fator é outro: a relação é a fórmula acima.
7. POSITIVIDADE, no caso do projetor: o passo tem forma de Kraus
   `(1 − betatgl) ρ + betatgl (Q ρ Q + Q' ρ Q')` (`a_forma_de_kraus`), preserva o traço
   (`o_passo_preserva_o_traco`) e, com `0 ≤ betatgl ≤ 1`, leva positivo em positivo
   (`★ o_passo_preserva_a_positividade`). A forma de Kraus com `Σ KᵢᴴKᵢ = 1` é a
   positividade completa (`os_operadores_de_kraus_somam_um`).

O QUE NÃO ESTÁ AQUI, dito: (i) a positividade do semigrupo `e^{t·gerador}` para `K`
diagonal GERAL (segue do teorema de Lindblad, não tipado no kernel); (ii) `K_∂` não
diagonal; (iii) `K_∂` NÃO LIMITADO: aí `√K_∂` tem domínio, o gerador só existe num domínio,
e a preservação do traço e a existência do semigrupo pedem hipóteses próprias; nada disso
está provado; (iv) que `betatgl` seja o da natureza: entra como número real com as
hipóteses escritas em cada teorema.

Nada aqui move `AFronteira` ([OPEN]). Sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OLindbladDaFronteiraEmH4

open Matrix
open scoped ComplexConjugate ComplexOrder

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ## 1. O salto -/

/-- `K`, o gerador modular diagonal. -/
def K (k : ι → ℝ) : Matrix ι ι ℂ := diagonal fun p => ((k p : ℝ) : ℂ)

/-- `√K`. -/
noncomputable def raizK (k : ι → ℝ) : Matrix ι ι ℂ :=
  diagonal fun p => ((Real.sqrt (k p) : ℝ) : ℂ)

/-- O operador de salto: `√betatgl · √K`. -/
noncomputable def salto (betatgl : ℝ) (k : ι → ℝ) : Matrix ι ι ℂ :=
  diagonal fun p => ((Real.sqrt betatgl * Real.sqrt (k p) : ℝ) : ℂ)

theorem salto_adjunto (betatgl : ℝ) (k : ι → ℝ) : (salto betatgl k)ᴴ = salto betatgl k := by
  ext p q
  by_cases h : p = q
  · subst h; simp [salto, conjTranspose_apply]
  · simp [salto, conjTranspose_apply, h, Ne.symm h]

/-- O salto é `√betatgl • √K`, `√K · √K = K` e `Lᴴ L = betatgl • K`. -/
theorem o_salto_e_a_raiz (betatgl : ℝ) (k : ι → ℝ) (hb : 0 ≤ betatgl) (hk : ∀ p, 0 ≤ k p) :
    salto betatgl k = ((Real.sqrt betatgl : ℝ) : ℂ) • raizK k
    ∧ raizK k * raizK k = K k
    ∧ (salto betatgl k)ᴴ * salto betatgl k = (betatgl : ℂ) • K k := by
  refine ⟨?_, ?_, ?_⟩
  · ext p q
    by_cases h : p = q
    · subst h; simp [salto, raizK]
    · simp [salto, raizK, h]
  · simp only [raizK, K, diagonal_mul_diagonal]
    congr 1
    funext p
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt (hk p)]
  · rw [salto_adjunto]
    simp only [salto, K, diagonal_mul_diagonal, ← diagonal_smul]
    congr 1
    funext p
    simp only [Pi.smul_apply, smul_eq_mul]
    rw [← Complex.ofReal_mul, ← Complex.ofReal_mul]
    congr 1
    have h1 := Real.mul_self_sqrt hb
    have h2 := Real.mul_self_sqrt (hk p)
    nlinarith

/-! ## 2. O gerador completo -/

/-- O gerador de Lindblad com um salto `L`: `L ρ Lᴴ − ½ (LᴴL ρ + ρ LᴴL)`. -/
noncomputable def gerador (betatgl : ℝ) (k : ι → ℝ) (ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  salto betatgl k * ρ * (salto betatgl k)ᴴ
    - (1 / 2 : ℂ) • ((salto betatgl k)ᴴ * salto betatgl k * ρ
        + ρ * ((salto betatgl k)ᴴ * salto betatgl k))

/-- ★ O gerador por entrada: `−(betatgl/2) (√k_p − √k_q)² ρ p q`. -/
theorem o_gerador_por_entrada (betatgl : ℝ) (k : ι → ℝ) (hb : 0 ≤ betatgl)
    (ρ : Matrix ι ι ℂ) (p q : ι) :
    gerador betatgl k ρ p q
      = ((-(betatgl / 2) * (Real.sqrt (k p) - Real.sqrt (k q)) ^ 2 : ℝ) : ℂ) * ρ p q := by
  have hbb : ((Real.sqrt betatgl : ℝ) : ℂ) * ((Real.sqrt betatgl : ℝ) : ℂ) = (betatgl : ℂ) := by
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt hb]
  simp only [gerador, salto_adjunto]
  simp only [salto, diagonal_mul_diagonal, Matrix.sub_apply, Matrix.smul_apply, Matrix.add_apply, diagonal_mul,
    mul_diagonal, smul_eq_mul]
  push_cast
  linear_combination
    (-(1 / 2 : ℂ) * ((Real.sqrt (k p) : ℂ) - (Real.sqrt (k q) : ℂ)) ^ 2 * ρ p q) * hbb

theorem o_gerador_preserva_o_traco (betatgl : ℝ) (k : ι → ℝ) (hb : 0 ≤ betatgl)
    (ρ : Matrix ι ι ℂ) : (gerador betatgl k ρ).trace = 0 := by
  unfold Matrix.trace
  refine Finset.sum_eq_zero fun p _ => ?_
  rw [diag_apply, o_gerador_por_entrada betatgl k hb]
  simp

theorem o_gerador_preserva_o_adjunto (betatgl : ℝ) (k : ι → ℝ) (hb : 0 ≤ betatgl)
    (ρ : Matrix ι ι ℂ) : (gerador betatgl k ρ)ᴴ = gerador betatgl k ρᴴ := by
  ext p q
  rw [conjTranspose_apply, o_gerador_por_entrada betatgl k hb,
    o_gerador_por_entrada betatgl k hb, conjTranspose_apply, star_mul']
  have : star (((-(betatgl / 2) * (Real.sqrt (k q) - Real.sqrt (k p)) ^ 2 : ℝ) : ℂ))
      = ((-(betatgl / 2) * (Real.sqrt (k p) - Real.sqrt (k q)) ^ 2 : ℝ) : ℂ) := by
    rw [Complex.star_def, Complex.conj_ofReal]
    congr 1
    ring
  rw [this]

/-! ## 3. O atrator -/

/-- ★ O atrator é a jurisdição: `gerador ρ = 0` se e só se `ρ` não tem coerência entre
    níveis modulares distintos. -/
theorem o_atrator_e_a_jurisdicao (betatgl : ℝ) (k : ι → ℝ) (hb : 0 < betatgl)
    (hk : ∀ p, 0 ≤ k p) (ρ : Matrix ι ι ℂ) :
    gerador betatgl k ρ = 0 ↔ ∀ p q, k p ≠ k q → ρ p q = 0 := by
  constructor
  · intro h p q hpq
    have e := congrFun (congrFun h p) q
    rw [o_gerador_por_entrada betatgl k hb.le] at e
    rcases mul_eq_zero.mp e with h0 | h0
    · exfalso
      have h1 : -(betatgl / 2) * (Real.sqrt (k p) - Real.sqrt (k q)) ^ 2 = 0 := by
        exact_mod_cast h0
      have h2 : (Real.sqrt (k p) - Real.sqrt (k q)) ^ 2 = 0 := by
        rcases mul_eq_zero.mp h1 with h3 | h3
        · linarith
        · exact h3
      have h3 : Real.sqrt (k p) = Real.sqrt (k q) := by
        have := pow_eq_zero_iff (two_ne_zero) |>.mp h2
        linarith
      exact hpq ((Real.sqrt_inj (hk p) (hk q)).mp h3)
    · exact h0
  · intro h
    ext p q
    rw [o_gerador_por_entrada betatgl k hb.le]
    by_cases hpq : k p = k q
    · simp [hpq]
    · simp [h p q hpq]

/-- No zero modular (`K` escalar) não há dissipação. -/
theorem no_zero_modular_nao_ha_dissipacao (betatgl : ℝ) (k : ι → ℝ) (hb : 0 ≤ betatgl)
    (hk : ∀ p q, k p = k q) (ρ : Matrix ι ι ℂ) : gerador betatgl k ρ = 0 := by
  ext p q
  rw [o_gerador_por_entrada betatgl k hb, hk p q]
  simp

/-- O gerador modular dos dois lados, `h a − h b`, só é não negativo se for nulo. -/
theorem o_modular_dos_dois_lados_so_e_positivo_se_nulo (h : Bool → ℝ)
    (hpos : ∀ a b, 0 ≤ h a - h b) : ∀ a b, h a - h b = 0 := by
  intro a b
  have h1 := hpos a b
  have h2 := hpos b a
  linarith

/-- O gerador modular de UM lado sobre os estados de `H4`: a energia modular do primeiro
    fator. -/
def kDaBorda (h : Bool → ℝ) : Bool × Bool → ℝ := fun p => h p.1

/-- Com o gerador de um lado, o atrator em `H4` é o bloco-diagonal na Palavra (o primeiro
    bit), quando os dois níveis diferem. -/
theorem a_jurisdicao_em_H4_e_a_palavra (betatgl : ℝ) (h : Bool → ℝ) (hb : 0 < betatgl)
    (hh : ∀ a, 0 ≤ h a) (hne : h false ≠ h true)
    (ρ : Matrix (Bool × Bool) (Bool × Bool) ℂ) :
    gerador betatgl (kDaBorda h) ρ = 0 ↔ ∀ p q, p.1 ≠ q.1 → ρ p q = 0 := by
  rw [o_atrator_e_a_jurisdicao betatgl (kDaBorda h) hb (fun p => hh p.1)]
  constructor
  · intro H p q hpq
    apply H
    rcases p with ⟨a, b⟩
    rcases q with ⟨c, d⟩
    simp only [kDaBorda]
    cases a <;> cases c
    · exact absurd rfl hpq
    · exact hne
    · exact hne.symm
    · exact absurd rfl hpq
  · intro H p q hpq
    apply H
    intro e
    exact hpq (by simp [kDaBorda, e])

/-! ## 4. De onde sai `1 − betatgl`: o passo sem salto -/

/-- O passo sem salto: `ρ − ½ (LᴴL ρ + ρ LᴴL)`. -/
noncomputable def semSalto (betatgl : ℝ) (k : ι → ℝ) (ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  ρ - (1 / 2 : ℂ) • ((salto betatgl k)ᴴ * salto betatgl k * ρ
        + ρ * ((salto betatgl k)ᴴ * salto betatgl k))

/-- ★ O passo sem salto multiplica a população por `1 − betatgl · k_p`; o salto devolve
    `betatgl · k_p`; a soma é a população inteira. -/
theorem o_passo_sem_salto_e_o_que_o_salto_devolve (betatgl : ℝ) (k : ι → ℝ)
    (hb : 0 ≤ betatgl) (hk : ∀ p, 0 ≤ k p) (ρ : Matrix ι ι ℂ) (p : ι) :
    semSalto betatgl k ρ p p = ((1 - betatgl * k p : ℝ) : ℂ) * ρ p p
    ∧ (salto betatgl k * ρ * (salto betatgl k)ᴴ) p p = ((betatgl * k p : ℝ) : ℂ) * ρ p p
    ∧ semSalto betatgl k ρ p p + (salto betatgl k * ρ * (salto betatgl k)ᴴ) p p = ρ p p := by
  have hLL := (o_salto_e_a_raiz betatgl k hb hk).2.2
  have h1 : semSalto betatgl k ρ p p = ((1 - betatgl * k p : ℝ) : ℂ) * ρ p p := by
    simp only [semSalto, hLL, K, Matrix.sub_apply, Matrix.smul_apply, Matrix.add_apply, smul_mul_assoc,
      mul_smul_comm, diagonal_mul, mul_diagonal, smul_eq_mul]
    push_cast
    ring
  have h2 : (salto betatgl k * ρ * (salto betatgl k)ᴴ) p p
      = ((betatgl * k p : ℝ) : ℂ) * ρ p p := by
    have e : ((Real.sqrt betatgl * Real.sqrt (k p) : ℝ) : ℂ)
        * ((Real.sqrt betatgl * Real.sqrt (k p) : ℝ) : ℂ) = ((betatgl * k p : ℝ) : ℂ) := by
      rw [← Complex.ofReal_mul]
      congr 1
      have a1 := Real.mul_self_sqrt hb
      have a2 := Real.mul_self_sqrt (hk p)
      nlinarith
    simp only [salto_adjunto]
    simp only [salto, diagonal_mul, mul_diagonal]
    linear_combination (ρ p p) * e
  refine ⟨h1, h2, ?_⟩
  rw [h1, h2]
  push_cast
  ring

/-- O indicador de um conjunto de estados (a cláusula violada), como gerador modular. -/
def ind (S : ι → Bool) : ι → ℝ := fun p => if S p then 1 else 0

omit [Fintype ι] [DecidableEq ι] in
theorem ind_nonneg (S : ι → Bool) (p : ι) : 0 ≤ ind S p := by
  unfold ind; split_ifs <;> norm_num

/-- ★ Um salto `√betatgl · K_j` por cláusula: o passo sem salto, composto sobre a lista de
    cláusulas, multiplica a população `p` por `(1 − betatgl)^(cláusulas que p viola)`. O Nome
    (nenhuma violada) fica inteiro. É o peso de `OPassoEOFim`. -/
theorem o_passo_de_muitos_saltos (betatgl : ℝ) (hb : 0 ≤ betatgl)
    (Ss : List (ι → Bool)) (ρ : Matrix ι ι ℂ) (p : ι) :
    (Ss.foldr (fun S σ => semSalto betatgl (ind S) σ) ρ) p p
      = (((1 - betatgl) ^ (Ss.countP (fun S => S p)) : ℝ) : ℂ) * ρ p p := by
  induction Ss with
  | nil => simp
  | cons S Ss ih =>
    rw [List.foldr_cons,
      (o_passo_sem_salto_e_o_que_o_salto_devolve betatgl (ind S) hb (ind_nonneg S) _ p).1, ih,
      List.countP_cons]
    by_cases hS : S p
    · simp only [ind, hS, if_true]
      push_cast
      ring
    · simp only [ind, hS]
      push_cast
      simp

/-! ## 5. De onde sai `1 − betatgl`: o passo completo -/

/-- O passo completo: `ρ + gerador ρ`. -/
noncomputable def passo (betatgl : ℝ) (k : ι → ℝ) (ρ : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  ρ + gerador betatgl k ρ

theorem o_passo_por_entrada (betatgl : ℝ) (k : ι → ℝ) (hb : 0 ≤ betatgl)
    (ρ : Matrix ι ι ℂ) (p q : ι) :
    passo betatgl k ρ p q
      = ((1 - betatgl / 2 * (Real.sqrt (k p) - Real.sqrt (k q)) ^ 2 : ℝ) : ℂ) * ρ p q := by
  rw [passo, Matrix.add_apply, o_gerador_por_entrada betatgl k hb]
  push_cast
  ring

theorem o_passo_preserva_o_traco (betatgl : ℝ) (k : ι → ℝ) (hb : 0 ≤ betatgl)
    (ρ : Matrix ι ι ℂ) : (passo betatgl k ρ).trace = ρ.trace := by
  rw [passo, trace_add, o_gerador_preserva_o_traco betatgl k hb, add_zero]

/-- `K = 2Q`, com `Q` o projetor de `S`. -/
def doisQ (S : ι → Bool) : ι → ℝ := fun p => 2 * ind S p

omit [Fintype ι] [DecidableEq ι] in
theorem o_vao (S : ι → Bool) (p q : ι) :
    (Real.sqrt (doisQ S p) - Real.sqrt (doisQ S q)) ^ 2 = if S p = S q then 0 else 2 := by
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  unfold doisQ ind
  cases hp : S p <;> cases hq : S q <;> simp [h2]

/-- ★ Com `K = 2Q`, o passo completo guarda os blocos e multiplica a coerência entre `Q` e
    `1 − Q` por exatamente `1 − betatgl`. -/
theorem o_passo_do_projetor (betatgl : ℝ) (S : ι → Bool) (hb : 0 ≤ betatgl)
    (ρ : Matrix ι ι ℂ) (p q : ι) :
    passo betatgl (doisQ S) ρ p q
      = if S p = S q then ρ p q else ((1 - betatgl : ℝ) : ℂ) * ρ p q := by
  rw [o_passo_por_entrada betatgl _ hb, o_vao]
  split_ifs
  · simp
  · congr 2
    ring

theorem depois_de_n_passos (betatgl : ℝ) (S : ι → Bool) (hb : 0 ≤ betatgl)
    (ρ : Matrix ι ι ℂ) (n : ℕ) (p q : ι) :
    ((passo betatgl (doisQ S))^[n] ρ) p q
      = if S p = S q then ρ p q else (((1 - betatgl) ^ n : ℝ) : ℂ) * ρ p q := by
  induction n generalizing ρ with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply, ih, o_passo_do_projetor betatgl S hb]
    split_ifs
    · rfl
    · push_cast
      ring

/-! ## 6. A forma de Kraus e a positividade -/

/-- O projetor de `S`. -/
def Q (S : ι → Bool) : Matrix ι ι ℂ := diagonal fun p => if S p then 1 else 0

theorem Q_adjunto (S : ι → Bool) : (Q S)ᴴ = Q S := by
  ext p q
  by_cases h : p = q
  · subst h; simp [Q, conjTranspose_apply]
  · simp [Q, conjTranspose_apply, h, Ne.symm h]

/-- A forma de Kraus do passo: `(1 − betatgl) ρ + betatgl (Q ρ Qᴴ + Q' ρ Q'ᴴ)`. -/
theorem a_forma_de_kraus (betatgl : ℝ) (S : ι → Bool) (hb : 0 ≤ betatgl)
    (ρ : Matrix ι ι ℂ) :
    passo betatgl (doisQ S) ρ
      = (1 - betatgl : ℝ) • ρ
        + (betatgl : ℝ) • (Q S * ρ * (Q S)ᴴ + Q (fun p => !S p) * ρ * (Q (fun p => !S p))ᴴ) := by
  ext p q
  rw [o_passo_do_projetor betatgl S hb, Q_adjunto, Q_adjunto]
  simp only [Matrix.add_apply, Matrix.smul_apply, Q, diagonal_mul, mul_diagonal, Complex.real_smul]
  rcases Bool.eq_false_or_eq_true (S p) with hp | hp <;>
    rcases Bool.eq_false_or_eq_true (S q) with hq | hq <;>
    simp [hp, hq] <;> (try push_cast) <;> (try ring)

/-- Os operadores de Kraus somam um: `(1 − betatgl) + betatgl (QᴴQ + Q'ᴴQ') = 1`. -/
theorem os_operadores_de_kraus_somam_um (betatgl : ℝ) (S : ι → Bool) :
    (1 - betatgl : ℝ) • (1 : Matrix ι ι ℂ)
      + (betatgl : ℝ) • ((Q S)ᴴ * Q S + (Q (fun p => !S p))ᴴ * Q (fun p => !S p)) = 1 := by
  rw [Q_adjunto, Q_adjunto]
  ext p q
  by_cases h : p = q
  · subst h
    simp only [Matrix.add_apply, Matrix.smul_apply, Q, diagonal_mul_diagonal, diagonal_apply_eq, one_apply_eq,
      Complex.real_smul]
    rcases Bool.eq_false_or_eq_true (S p) with hp | hp <;> simp [hp] <;> (try push_cast) <;>
      (try ring)
  · simp [Q, diagonal_mul_diagonal, h]

/-- ★ Com `0 ≤ betatgl ≤ 1`, o passo leva positivo em positivo. -/
theorem o_passo_preserva_a_positividade (betatgl : ℝ) (S : ι → Bool) (hb : 0 ≤ betatgl)
    (hb1 : betatgl ≤ 1) (ρ : Matrix ι ι ℂ) (hρ : ρ.PosSemidef) :
    (passo betatgl (doisQ S) ρ).PosSemidef := by
  rw [a_forma_de_kraus betatgl S hb]
  exact (hρ.smul (by linarith : (0 : ℝ) ≤ 1 - betatgl)).add
    (((hρ.mul_mul_conjTranspose_same (Q S)).add
      (hρ.mul_mul_conjTranspose_same (Q (fun p => !S p)))).smul hb)

end TGLExt.OLindbladDaFronteiraEmH4


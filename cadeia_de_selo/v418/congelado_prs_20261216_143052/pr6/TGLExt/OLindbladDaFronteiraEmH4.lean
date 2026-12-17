import Mathlib.LinearAlgebra.Matrix.PosDef
import TGLExt.ABaseDeBellEmH4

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

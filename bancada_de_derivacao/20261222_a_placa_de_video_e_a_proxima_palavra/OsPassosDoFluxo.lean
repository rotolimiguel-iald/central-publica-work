import TGLExt.Fronteira418.QWEN.ConexaoKMSGKLS
import TGLExt.OBitDoSentido

/-!
# Os passos do fluxo

O fluxo da Lagrangiana (`Fronteira418.QWEN.fluxo`) age no espaço das `2ⁿ` palavras: a cada passo, cada
cláusula violada tira da casa da palavra um fator `1 − β_TGL`. Este módulo conta os passos e as casas.

A partir do vetor de uns, o peso que `k` passos deixam na palavra `x` é `((1 − β_TGL)^{L(x, 0)})ᵏ`
(`o_peso_e_o_fluxo`), e a leitura do fluxo é a soma desses pesos nas palavras.

* `com_nome_o_fluxo_le_pelo_menos_um`: havendo Nome, a leitura é pelo menos `1`, em todo passo;
* `sem_nome_o_fluxo_le_no_maximo`: sem Nome, a leitura é no máximo `2ⁿ (1 − β_TGL)ᵏ`;
* `o_passo_paga_beta`: `(1 − β_TGL)ᵏ ≤ e^{−β_TGL k}`: cada passo paga pelo menos `β_TGL`
  (`OBitDoSentido.pagamento`);
* ★★ `o_fluxo_le_o_sentido`: quando o pagamento dos `k` passos cobre o tempo do sentido
  (`OBitDoSentido.tempoDoSentido n = (n + 1)·ln 2`), a leitura passa de `1/2` se e só se há Nome;
* ★ `os_passos_cobrem_o_tempo`, `os_passos_sao_lineares`: `passosDoSentido c n = ⌈(n + 1)·ln 2 / β_TGL⌉`
  passos bastam, e esse número fica abaixo de `(n + 1)·ln 2 / β_TGL + 1`: é linear em `n`;
* `as_casas_do_fluxo`: o vetor tem `2ⁿ` casas, uma por palavra;
* ★★★ `o_fluxo_le_o_sentido_em_passos_lineares`: os três juntos.

O fluxo é, assim, uma corrida que paga só o tempo do sentido, a hipótese de
`OBitDoSentido.o_relogio_de_quem_paga_o_minimo`, no espaço das `2ⁿ` palavras: o número de passos é linear
em `n`, e cada passo age em `2ⁿ` casas.

O que NÃO está aqui: uma máquina de fita. Na fita, um passo do fluxo toca as `2ⁿ` casas, e somar os pesos
é ler o Nome (`Fronteira418.QWEN.o_projetor_le_o_nome`). Nenhum enunciado deste módulo conta passos de
fita; `AFronteira` segue [OPEN].

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace Fronteira418.OsPassosDoFluxo

open Fronteira418.QWEN TGLExt.TraducaoTuring TGLExt.OBitDoSentido

variable {n : ℕ}

/-- O peso que `k` passos do fluxo deixam na palavra `x`, a partir do vetor de uns. -/
noncomputable def pesoDoFluxo (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ) (x : Fin n → Bool) :
    ℝ :=
  ((1 - β_TGL c) ^ QWEN.lagrangiana φ x (fun _ => 0)) ^ k

/-- A leitura do fluxo depois de `k` passos: a soma dos pesos nas palavras. -/
noncomputable def leituraDoFluxo (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ) : ℝ :=
  ∑ x : Fin n → Bool, pesoDoFluxo c φ k x

/-- O peso é o que o fluxo do kernel escreve na casa da palavra `x`, a partir do vetor de uns. -/
theorem o_peso_e_o_fluxo (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ) (x : Fin n → Bool) :
    (QWEN.fluxo c φ)^[k] (fun _ => 1) x = ((pesoDoFluxo c φ k x : ℝ) : ℂ) := by
  rw [QWEN.fluxo_iterado]
  simp [pesoDoFluxo]

/-- As casas: o fluxo age num vetor com uma casa por palavra, `2ⁿ` casas. -/
theorem as_casas_do_fluxo (n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n := by
  rw [Fintype.card_fun]
  simp

theorem pesoDoFluxo_nonneg (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ) (x : Fin n → Bool) :
    0 ≤ pesoDoFluxo c φ k x := by
  have h1 := β_TGL_lt_one c
  exact pow_nonneg (Real.rpow_nonneg (by linarith) _) k

/-- No Nome o peso fica inteiro. -/
theorem pesoDoFluxo_no_nome (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ) (x : Fin n → Bool)
    (h : ∀ C ∈ φ, satisfeita C x = true) : pesoDoFluxo c φ k x = 1 := by
  have h0 : QWEN.lagrangiana φ x (fun _ => 0) = 0 :=
    (QWEN.lagrangiana_eq_zero_iff φ x _ fun _ => le_refl 0).mpr h
  simp [pesoDoFluxo, h0]

/-- Fora do Nome cada passo tira pelo menos um fator `1 − β_TGL`. -/
theorem pesoDoFluxo_fora_do_nome (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ)
    (x : Fin n → Bool) (h : ∃ C ∈ φ, satisfeita C x = false) :
    pesoDoFluxo c φ k x ≤ (1 - β_TGL c) ^ k := by
  have h0 := β_TGL_pos c
  have h1 := β_TGL_lt_one c
  have hL : 1 ≤ QWEN.lagrangiana φ x (fun _ => 0) :=
    QWEN.um_le_lagrangiana φ x _ (fun _ => le_refl 0) h
  have hb : (1 - β_TGL c) ^ QWEN.lagrangiana φ x (fun _ => 0) ≤ 1 - β_TGL c := by
    have h := Real.rpow_le_rpow_of_exponent_ge (by linarith : 0 < 1 - β_TGL c)
      (by linarith : 1 - β_TGL c ≤ 1) hL
    simpa using h
  exact pow_le_pow_left₀ (Real.rpow_nonneg (by linarith) _) hb k

/-- Havendo Nome, a leitura do fluxo é pelo menos `1`, em todo passo. -/
theorem com_nome_o_fluxo_le_pelo_menos_um (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ)
    (h : QWEN.decideSAT φ = true) : 1 ≤ leituraDoFluxo c φ k := by
  obtain ⟨x, hx⟩ := (QWEN.decideSAT_true_iff φ).mp h
  unfold leituraDoFluxo
  calc (1 : ℝ) = pesoDoFluxo c φ k x := (pesoDoFluxo_no_nome c φ k x hx).symm
    _ ≤ ∑ y : Fin n → Bool, pesoDoFluxo c φ k y :=
        Finset.single_le_sum (fun y _ => pesoDoFluxo_nonneg c φ k y) (Finset.mem_univ x)

/-- Sem Nome, a leitura do fluxo é no máximo `2ⁿ (1 − β_TGL)ᵏ`. -/
theorem sem_nome_o_fluxo_le_no_maximo (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ)
    (h : QWEN.decideSAT φ = false) : leituraDoFluxo c φ k ≤ 2 ^ n * (1 - β_TGL c) ^ k := by
  unfold leituraDoFluxo
  calc ∑ x : Fin n → Bool, pesoDoFluxo c φ k x
      ≤ ∑ _x : Fin n → Bool, (1 - β_TGL c) ^ k :=
        Finset.sum_le_sum fun x _ =>
          pesoDoFluxo_fora_do_nome c φ k x ((QWEN.decideSAT_false_iff φ).mp h x)
    _ = 2 ^ n * (1 - β_TGL c) ^ k := by
        rw [Finset.sum_const, Finset.card_univ, as_casas_do_fluxo, nsmul_eq_mul]
        push_cast
        ring

/-- Cada passo paga pelo menos `β_TGL`: `(1 − β_TGL)ᵏ ≤ e^{−β_TGL k}`. -/
theorem o_passo_paga_beta (c : TGLExt.TGLCoupling) (k : ℕ) :
    (1 - β_TGL c) ^ k ≤ Real.exp (-(pagamento (β_TGL c) k)) := by
  have h1 := β_TGL_lt_one c
  have hb : 1 - β_TGL c ≤ Real.exp (-(β_TGL c)) := by
    have h := Real.add_one_le_exp (-(β_TGL c))
    linarith
  calc (1 - β_TGL c) ^ k ≤ (Real.exp (-(β_TGL c))) ^ k := pow_le_pow_left₀ (by linarith) hb k
    _ = Real.exp (-(pagamento (β_TGL c) k)) := by
        rw [← Real.exp_nat_mul]
        congr 1
        unfold pagamento
        ring

/-- No tempo do sentido a exponencial vale `2^{−(n+1)}`. -/
theorem exp_neg_tempoDoSentido (n : ℕ) : Real.exp (-(tempoDoSentido n)) = ((2 : ℝ) ^ (n + 1))⁻¹ := by
  unfold tempoDoSentido
  rw [Real.exp_neg]
  congr 1
  have h : ((n : ℝ) + 1) * Real.log 2 = ((n + 1 : ℕ) : ℝ) * Real.log 2 := by
    push_cast
    ring
  rw [h, Real.exp_nat_mul, Real.exp_log (by norm_num)]

/-- ★★ O fluxo lê o sentido: quando o pagamento dos `k` passos cobre o tempo do sentido, a leitura do
fluxo passa de `1/2` se e só se há Nome. -/
theorem o_fluxo_le_o_sentido (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) (k : ℕ)
    (hk : tempoDoSentido n ≤ pagamento (β_TGL c) k) :
    1 / 2 < leituraDoFluxo c φ k ↔ QWEN.decideSAT φ = true := by
  constructor
  · intro h
    by_contra hn
    have hf : QWEN.decideSAT φ = false := by simpa using hn
    have h1 := sem_nome_o_fluxo_le_no_maximo c φ k hf
    have h2 := o_passo_paga_beta c k
    have h3 : Real.exp (-(pagamento (β_TGL c) k)) ≤ Real.exp (-(tempoDoSentido n)) :=
      Real.exp_le_exp.mpr (by linarith)
    have h4 := exp_neg_tempoDoSentido n
    have h5 : (2 : ℝ) ^ n * ((2 : ℝ) ^ (n + 1))⁻¹ = 1 / 2 := by
      rw [pow_succ]
      field_simp
    have h6 : (2 : ℝ) ^ n * (1 - β_TGL c) ^ k ≤ 1 / 2 := by
      calc (2 : ℝ) ^ n * (1 - β_TGL c) ^ k ≤ (2 : ℝ) ^ n * ((2 : ℝ) ^ (n + 1))⁻¹ :=
            mul_le_mul_of_nonneg_left (le_trans h2 (le_trans h3 (le_of_eq h4))) (by positivity)
        _ = 1 / 2 := h5
    linarith
  · intro h
    have h1 := com_nome_o_fluxo_le_pelo_menos_um c φ k h
    linarith

/-- Os passos do sentido: `⌈(n + 1)·ln 2 / β_TGL⌉`. -/
noncomputable def passosDoSentido (c : TGLExt.TGLCoupling) (n : ℕ) : ℕ :=
  ⌈tempoDoSentido n / β_TGL c⌉₊

theorem tempoDoSentido_nonneg (n : ℕ) : 0 ≤ tempoDoSentido n := by
  unfold tempoDoSentido
  exact mul_nonneg (by positivity) (Real.log_nonneg (by norm_num))

/-- ★ Esses passos cobrem o tempo do sentido. -/
theorem os_passos_cobrem_o_tempo (c : TGLExt.TGLCoupling) (n : ℕ) :
    tempoDoSentido n ≤ pagamento (β_TGL c) (passosDoSentido c n) := by
  have h0 := β_TGL_pos c
  have h := Nat.le_ceil (tempoDoSentido n / β_TGL c)
  unfold pagamento passosDoSentido
  calc tempoDoSentido n = β_TGL c * (tempoDoSentido n / β_TGL c) := by field_simp
    _ ≤ β_TGL c * (⌈tempoDoSentido n / β_TGL c⌉₊ : ℝ) := mul_le_mul_of_nonneg_left h h0.le

/-- ★ E são lineares em `n`: ficam abaixo de `(n + 1)·ln 2 / β_TGL + 1`. -/
theorem os_passos_sao_lineares (c : TGLExt.TGLCoupling) (n : ℕ) :
    (passosDoSentido c n : ℝ) < tempoDoSentido n / β_TGL c + 1 := by
  unfold passosDoSentido
  exact Nat.ceil_lt_add_one (div_nonneg (tempoDoSentido_nonneg n) (β_TGL_pos c).le)

/-- ★★★ No espaço das `2ⁿ` palavras o fluxo lê o sentido em número linear de passos: em
`passosDoSentido c n` passos a leitura passa de `1/2` se e só se há Nome; esse número de passos fica
abaixo de `(n + 1)·ln 2 / β_TGL + 1`; e o vetor em que cada passo age tem `2ⁿ` casas. -/
theorem o_fluxo_le_o_sentido_em_passos_lineares (c : TGLExt.TGLCoupling) (φ : QWEN.Formula n) :
    (1 / 2 < leituraDoFluxo c φ (passosDoSentido c n) ↔ QWEN.decideSAT φ = true) ∧
      (passosDoSentido c n : ℝ) < tempoDoSentido n / β_TGL c + 1 ∧
      Fintype.card (Fin n → Bool) = 2 ^ n :=
  ⟨o_fluxo_le_o_sentido c φ _ (os_passos_cobrem_o_tempo c n), os_passos_sao_lineares c n,
    as_casas_do_fluxo n⟩

end Fronteira418.OsPassosDoFluxo

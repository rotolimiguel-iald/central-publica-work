import TGLExt.OPrecoDoReconhecimento


set_option autoImplicit false

/-!
# As três dobras: cortes, toro e meio-tempo, até a borda

O desenho: a máquina negativa aplica cortes em semigrupo até que reste a borda, o semigrupo
composto identificável, onde o seletor opera; o tempo tem três dobras: os cortes (tempos), o toro
(um tempo) e o meio-tempo (a entropia gravando no semigrupo); e o que sai é `decideSAT`.

Leitura usada aqui [ONTO]: o corte é o passo `r = 1 − β` sobre cada cláusula violada (o peso da
palavra `x` depois de `k` cortes é `r^(k·custo x)`); a borda é o conjunto das palavras de custo
zero, os Nomes, onde o semigrupo fica parado (o projetor nos Nomes); o toro é o cubo das `2ⁿ`
palavras, lido num só tempo pela soma dos pesos (`feixe`); o meio-tempo é `ln 2 / β`, e cada
meio-tempo grava um bit de entropia.

O que este módulo prova:

1. Os cortes formam semigrupo (`os_cortes_sao_semigrupo`); na borda o corte não tira nada
   (`na_borda_o_corte_nao_tira`); fora dela cada tempo tira ao menos o fator `r`
   (`fora_da_borda_o_corte_tira`).
2. O toro tem `2ⁿ` pontos e o feixe é a leitura dele num tempo (`o_toro_tem_dois_a_n_pontos`,
   `o_toro_num_tempo`).
3. O meio-tempo divide ao meio (`o_meio_tempo_divide_ao_meio`), e `n + 1` meios-tempos pagam a
   entropia das `2ⁿ` palavras: `2ⁿ·(1 − β)ᵏ < 1` (`o_meio_tempo_paga_a_entropia`).
4. ★★ `as_tres_dobras`: com `n + 1` meios-tempos, o feixe passa de um se e só se há Nome, e a
   parte inteira dele é o número exato de Nomes: a borda é identificável.
5. Parede, exata: a leitura «o feixe passa de um» acerta toda fórmula de `n` letras se e só se
   `2ⁿ·rᵏ < 1` (`o_meio_tempo_e_exato`); com menos, a cláusula vazia, que não tem Nome, passa da
   leitura (`sem_a_entropia_paga_a_leitura_erra`). A entropia `n ln 2` não se dispensa.
6. Parede da fita: o toro é lido somando `2ⁿ` pesos; fazer a mesma leitura na máquina de fita com
   relógio polinomial, recebendo só a fórmula, é exatamente `AFronteira`
   (`as_tres_dobras_na_fita_e_a_fronteira`, que é `OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira`).

Estatuto: as três dobras decidem e identificam a borda com um número de cortes linear em `n`;
o custo de fita de ler o toro num tempo é a fronteira. `AFronteira` segue [OPEN].
-/

namespace Fronteira418.TresDobras

open TGLExt.TraducaoTuring TGLExt.ADerivadaNoZeroELocal

variable {n : ℕ}

/-! ## 1. A primeira dobra: os cortes -/

/-- O peso da palavra `x` depois de `k` cortes de fator `r`: cada cláusula violada corta. -/
def peso (φ : CNF n) (r : ℝ) (k : ℕ) (x : Fin n → Bool) : ℝ := r ^ (k * custoCNF φ x)

/-- ★ Os cortes formam semigrupo: `j` cortes e depois `k` cortes são `j + k` cortes. -/
theorem os_cortes_sao_semigrupo (φ : CNF n) (r : ℝ) (j k : ℕ) (x : Fin n → Bool) :
    peso φ r j x * peso φ r k x = peso φ r (j + k) x := by
  unfold peso
  rw [← pow_add, ← add_mul]

/-- Zero cortes não tiram nada. -/
theorem nenhum_corte (φ : CNF n) (r : ℝ) (x : Fin n → Bool) : peso φ r 0 x = 1 := by
  simp [peso]

/-- Na borda (custo zero) o corte não tira nada. -/
theorem na_borda_o_corte_nao_tira (φ : CNF n) (r : ℝ) (k : ℕ) (x : Fin n → Bool)
    (h : custoCNF φ x = 0) : peso φ r k x = 1 := by
  simp [peso, h]

/-- Fora da borda, `k` cortes tiram ao menos o fator `rᵏ`. -/
theorem fora_da_borda_o_corte_tira (φ : CNF n) (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ)
    (x : Fin n → Bool) (h : custoCNF φ x ≠ 0) : peso φ r k x ≤ r ^ k := by
  have hc : 1 ≤ custoCNF φ x := Nat.pos_of_ne_zero h
  have hk : k * 1 ≤ k * custoCNF φ x := Nat.mul_le_mul (le_refl k) hc
  rw [Nat.mul_one] at hk
  exact pow_le_pow_of_le_one h0 h1 hk

/-! ## 2. A segunda dobra: o toro, num tempo -/

/-- O toro das palavras tem `2ⁿ` pontos. -/
theorem o_toro_tem_dois_a_n_pontos : Fintype.card (Fin n → Bool) = 2 ^ n := by
  simp

/-- O feixe é a leitura do toro num só tempo: a soma dos pesos de todas as palavras. -/
theorem o_toro_num_tempo (φ : CNF n) (r : ℝ) (k : ℕ) :
    TGLExt.AMargemEOAcoplamento.feixe φ r k = ∑ x : Fin n → Bool, peso φ r k x :=
  rfl

/-! ## 3. A terceira dobra: o meio-tempo -/

/-- O meio-tempo do corte de taxa `β`. -/
noncomputable def meioTempo (β : ℝ) : ℝ := Real.log 2 / β

/-- O meio-tempo divide ao meio: `exp(−β·ln 2/β) = 1/2`. -/
theorem o_meio_tempo_divide_ao_meio (β : ℝ) (hb : 0 < β) :
    Real.exp (-(β * meioTempo β)) = 1 / 2 := by
  have hb' : β ≠ 0 := ne_of_gt hb
  have e : β * meioTempo β = Real.log 2 := by
    unfold meioTempo
    field_simp
  rw [e, Real.exp_neg, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
  norm_num

/-- `n + 1` meios-tempos, ditos em cortes: `(n + 1)·ln 2 ≤ β·k` é o mesmo que `k ≥ (n + 1)·meioTempo β`. -/
theorem os_meios_tempos_em_cortes (β : ℝ) (hb : 0 < β) (k : ℕ) :
    ((n : ℝ) + 1) * meioTempo β ≤ k ↔ ((n : ℝ) + 1) * Real.log 2 ≤ β * k := by
  unfold meioTempo
  rw [← mul_div_assoc, div_le_iff₀ hb, mul_comm (k : ℝ) β]

/-- ★ `n + 1` meios-tempos pagam a entropia das `2ⁿ` palavras: `2ⁿ·(1 − β)ᵏ < 1`. -/
theorem o_meio_tempo_paga_a_entropia (β : ℝ) (h1 : β ≤ 1) (k : ℕ)
    (hk : ((n : ℝ) + 1) * Real.log 2 ≤ β * k) : (2 : ℝ) ^ n * (1 - β) ^ k < 1 := by
  have h0 : 0 ≤ 1 - β := by linarith
  have he : 1 - β ≤ Real.exp (-β) := by linarith [Real.add_one_le_exp (-β)]
  have p1 : (1 - β) ^ k ≤ Real.exp (-β) ^ k := pow_le_pow_left₀ h0 he k
  have p2 : Real.exp (-β) ^ k = Real.exp (-(β * k)) := by
    rw [← Real.exp_nat_mul]
    congr 1
    ring
  have p3 : Real.exp (-(β * k)) ≤ Real.exp (-(((n + 1 : ℕ) : ℝ) * Real.log 2)) := by
    apply Real.exp_le_exp.mpr
    push_cast
    linarith
  have p4 : Real.exp (-(((n + 1 : ℕ) : ℝ) * Real.log 2)) = ((2 : ℝ) ^ (n + 1))⁻¹ := by
    rw [Real.exp_neg, Real.exp_nat_mul, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
  have p5 : (1 - β) ^ k ≤ ((2 : ℝ) ^ (n + 1))⁻¹ :=
    calc (1 - β) ^ k ≤ Real.exp (-β) ^ k := p1
      _ = Real.exp (-(β * k)) := p2
      _ ≤ Real.exp (-(((n + 1 : ℕ) : ℝ) * Real.log 2)) := p3
      _ = ((2 : ℝ) ^ (n + 1))⁻¹ := p4
  have h2 : (0 : ℝ) < 2 ^ n := by positivity
  calc (2 : ℝ) ^ n * (1 - β) ^ k ≤ 2 ^ n * ((2 : ℝ) ^ (n + 1))⁻¹ :=
        mul_le_mul_of_nonneg_left p5 h2.le
    _ = 1 / 2 := by
        rw [pow_succ, mul_inv, ← mul_assoc, mul_inv_cancel₀ (ne_of_gt h2), one_mul, one_div]
    _ < 1 := by norm_num

/-! ## 4. As três dobras decidem e identificam a borda -/

/-- ★★ **AS TRÊS DOBRAS.** Com `n + 1` meios-tempos de cortes, o feixe do toro passa de um se e só
se há Nome, e a parte inteira dele é o número exato de Nomes: a borda é identificável. -/
theorem as_tres_dobras (β : ℝ) (hb : 0 < β) (h1 : β ≤ 1) (k : ℕ)
    (hk : ((n : ℝ) + 1) * Real.log 2 ≤ β * k) (φ : CNF n) :
    (1 ≤ TGLExt.AMargemEOAcoplamento.feixe φ (1 - β) k ↔ SAT φ) ∧
      ⌊TGLExt.AMargemEOAcoplamento.feixe φ (1 - β) k⌋₊ = nomes φ := by
  have hlt := o_meio_tempo_paga_a_entropia β h1 k hk
  have h0 : 0 ≤ 1 - β := by linarith
  have h1' : 1 - β ≤ 1 := by linarith
  refine ⟨TGLExt.OPrecoDoReconhecimento.o_passo_reconhece (1 - β) h0 h1' k hlt φ, ?_⟩
  obtain ⟨lo, hi⟩ := TGLExt.OProjetorNosNomes.o_passo_converge_ao_projetor φ (1 - β) h0 h1' k
  have hpos : 0 ≤ TGLExt.AMargemEOAcoplamento.feixe φ (1 - β) k :=
    le_trans (Nat.cast_nonneg _) lo
  rw [Nat.floor_eq_iff hpos]
  exact ⟨lo, by linarith⟩

/-! ## 5. Parede: a entropia não se dispensa -/

/-- O custo da cláusula vazia é um em toda palavra. -/
theorem o_custo_da_clausula_vazia (x : Fin n → Bool) : custoCNF ([[]] : CNF n) x = 1 := by
  rfl

/-- A cláusula vazia não tem Nome. -/
theorem a_clausula_vazia_nao_tem_nome : ¬ SAT ([[]] : CNF n) := by
  rintro ⟨x, hx⟩
  have h := hx [] (by simp)
  simp [satisfeita] at h

/-- O feixe da cláusula vazia é `2ⁿ·rᵏ`. -/
theorem o_feixe_da_clausula_vazia (r : ℝ) (k : ℕ) :
    TGLExt.AMargemEOAcoplamento.feixe ([[]] : CNF n) r k = (2 : ℝ) ^ n * r ^ k := by
  unfold TGLExt.AMargemEOAcoplamento.feixe
  simp only [o_custo_da_clausula_vazia, mul_one]
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  simp

/-- Parede: sem a entropia paga, a leitura erra. Se `2ⁿ·rᵏ ≥ 1`, a cláusula vazia, que não tem
Nome, passa da leitura. -/
theorem sem_a_entropia_paga_a_leitura_erra (r : ℝ) (k : ℕ) (h : 1 ≤ (2 : ℝ) ^ n * r ^ k) :
    1 ≤ TGLExt.AMargemEOAcoplamento.feixe ([[]] : CNF n) r k ∧ ¬ SAT ([[]] : CNF n) := by
  rw [o_feixe_da_clausula_vazia]
  exact ⟨h, a_clausula_vazia_nao_tem_nome⟩

/-- ★ **O MEIO-TEMPO É EXATO.** A leitura «o feixe passa de um» acerta toda fórmula de `n` letras
se e só se `2ⁿ·rᵏ < 1`. -/
theorem o_meio_tempo_e_exato (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) (k : ℕ) :
    (∀ φ : CNF n, 1 ≤ TGLExt.AMargemEOAcoplamento.feixe φ r k ↔ SAT φ) ↔
      (2 : ℝ) ^ n * r ^ k < 1 := by
  constructor
  · intro h
    by_contra hc
    push Not at hc
    obtain ⟨hl, hs⟩ := sem_a_entropia_paga_a_leitura_erra r k hc
    exact hs ((h _).mp hl)
  · intro hk φ
    exact TGLExt.OPrecoDoReconhecimento.o_passo_reconhece r h0 h1 k hk φ

/-! ## 6. Parede da fita -/

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira in
/-- ★★ **AS TRÊS DOBRAS NA FITA SÃO A FRONTEIRA.** Fazer a leitura das três dobras na máquina de fita,
com relógio polinomial e recebendo só a fórmula, é exatamente `AFronteira`. -/
theorem as_tres_dobras_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  TGLExt.OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira

end Fronteira418.TresDobras

#print axioms Fronteira418.TresDobras.os_cortes_sao_semigrupo
#print axioms Fronteira418.TresDobras.nenhum_corte
#print axioms Fronteira418.TresDobras.na_borda_o_corte_nao_tira
#print axioms Fronteira418.TresDobras.fora_da_borda_o_corte_tira
#print axioms Fronteira418.TresDobras.o_toro_tem_dois_a_n_pontos
#print axioms Fronteira418.TresDobras.o_toro_num_tempo
#print axioms Fronteira418.TresDobras.o_meio_tempo_divide_ao_meio
#print axioms Fronteira418.TresDobras.os_meios_tempos_em_cortes
#print axioms Fronteira418.TresDobras.o_meio_tempo_paga_a_entropia
#print axioms Fronteira418.TresDobras.as_tres_dobras
#print axioms Fronteira418.TresDobras.o_custo_da_clausula_vazia
#print axioms Fronteira418.TresDobras.a_clausula_vazia_nao_tem_nome
#print axioms Fronteira418.TresDobras.o_feixe_da_clausula_vazia
#print axioms Fronteira418.TresDobras.sem_a_entropia_paga_a_leitura_erra
#print axioms Fronteira418.TresDobras.o_meio_tempo_e_exato
#print axioms Fronteira418.TresDobras.as_tres_dobras_na_fita_e_a_fronteira

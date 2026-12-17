import TGLExt.AMargemEOAcoplamento
import TGLExt.ONomeEABordaDasMortas
import TGLExt.ONomeComoSuperoperador

/-!
# O relógio do pareamento e a regra de parada (candidato v418)

Fala do operador (16/12/2026): «a cota do relógio da esperança condicional que é o superoperador de NOME é o
tempo que o outro lado após o salto demora para que o pareamento esteja completo de modo que satisfaça a condição
de 1=1=v e a leitura do ponto de contradição em 1=0=f»; e a regra: «enquanto houver 1 absoluto a leitura continua,
quando a leitura do absoluto é satisfeita e o que resta é apenas o ponto de contradição = TETELESTAI, corte».

O que está provado aqui.

**No relógio do passo `1 − β`** (o feixe `∑ₓ (1−β)^(k·custo)` e a sua razão de um passo ao seguinte):

1. `o_prazo_linear`: `k ≥ (n·ln 2 + ln(2/β))/β` aplicações pagam a cauda.
2. ★ `o_relogio_do_pareamento`: com esse `k`, para TODA fórmula de `n` letras, quem lê a razão com erro menor
   que `β/4` decide: V se e só se a leitura passa de `1 − 3β/4`.
3. `o_corte_antecipado_e_fiel`: em qualquer momento, razão acima de `1 − β` só acontece onde há Nome.
4. `corte`: a regra de parada tipada: o primeiro `k ≤ K` em que a razão passa de `1 − β`; se não há, `K`.
5. `o_corte_cabe_no_prazo`, `antes_do_corte_a_leitura_continua`, ★ `tetelestai_no_corte`: a regra para até `K`,
   antes dela nada foi afirmado, e a resposta no corte é a certa para toda fórmula (pago o prazo em `K`).
6. `na_formula_vazia_o_corte_e_imediato`: o corte pode vir antes do prazo.

**Na fita, letra a letra** (a regra do ponto de contradição):

7. `corteNaFita`: o primeiro `d ≤ n` em que toda palavra lida está morta; se não há, `n`.
8. `o_corte_na_fita_cabe_em_n`, ★ `tetelestai_na_fita`: para em no máximo `n` leituras de letra e responde certo:
   há Nome se e só se no corte não se está no ponto de contradição.

**Paredes.**

9. ★ `a_cota_em_aplicacoes_nao_e_cota_de_fita`: cada aplicação é soma sobre `2ⁿ` palavras; e a mesma leitura
   tem dois relógios (`o_custo_nao_sai_do_espectro`).
10. ★ `o_corte_na_fita_nao_e_barato`: no `igual t` o corte só chega em `2t` e a camada `t` tem `2ᵗ` restos vivos.
11. ★ `o_pareamento_local_nao_decide`: duas fórmulas com os mesmos tamanhos de cláusula e, letra a letra, o mesmo
    número de afirmações e de negações, uma com Nome e a outra sem.

O que NÃO está aqui: máquina que produza a razão, ou o bit do corte, a partir da fórmula com relógio de fita
polinomial. `AFronteira` segue [OPEN]. Parente no kernel: `TetelestaiStop.stop_decides` (parada em tempo fixo
`n·ln 2 + ln((1−β)/β) + δ`); a regra daqui é adaptativa.
-/

set_option autoImplicit false

namespace TGLExt.ORelogioDoPareamento

section Passo

open TGLExt TGLExt.TraducaoTuring TGLExt.AMargemEOAcoplamento

variable {n : ℕ}

/-- Um número linear de aplicações paga a cauda. -/
theorem o_prazo_linear (n : ℕ) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (k : ℕ)
    (hk : ((n : ℝ) * Real.log 2 + Real.log (2 / β)) / β ≤ k) :
    (2 : ℝ) ^ n * (1 - β) ^ k ≤ β / 2 := by
  rw [o_numero_de_passos n β hb h1 k]
  have hpos : 0 < 1 - β := by linarith
  have hlog : β ≤ -Real.log (1 - β) := by
    have := Real.log_le_sub_one_of_pos hpos
    linarith
  have hk' : (n : ℝ) * Real.log 2 + Real.log (2 / β) ≤ (k : ℝ) * β := by
    rwa [div_le_iff₀ hb] at hk
  exact hk'.trans (mul_le_mul_of_nonneg_left hlog (Nat.cast_nonneg k))

/-- ★ **O RELÓGIO DO PAREAMENTO.** Com `k ≥ (n·ln 2 + ln(2/β))/β` aplicações do passo `1 − β`, para toda fórmula
de `n` letras, a leitura da razão com erro menor que `β/4` decide V ou F. -/
theorem o_relogio_do_pareamento (n : ℕ) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (k : ℕ)
    (hk : ((n : ℝ) * Real.log 2 + Real.log (2 / β)) / β ≤ k) (φ : CNF n) (z : ℝ)
    (h : |z - razao φ (1 - β) k| < β / 4) :
    SAT φ ↔ 1 - 3 * β / 4 < z :=
  a_margem_e_o_acoplamento φ β hb h1 k (o_prazo_linear n β hb h1 k hk) z h

/-- Em qualquer momento, a razão acima de `1 − β` só acontece onde há Nome. -/
theorem o_corte_antecipado_e_fiel (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (k : ℕ)
    (h : 1 - β < razao φ (1 - β) k) : SAT φ := by
  by_contra hs
  have := sem_nome_a_razao_cai φ (1 - β) (by linarith) (by linarith) k hs
  linarith

/-- Paga a cauda, a razão exata decide. -/
theorem no_prazo_a_razao_decide (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (k : ℕ)
    (cauda : (2 : ℝ) ^ n * (1 - β) ^ k ≤ β / 2) :
    SAT φ ↔ 1 - β < razao φ (1 - β) k := by
  constructor
  · intro hs
    have := com_nome_a_razao_fica φ (1 - β) (by linarith) (by linarith) k hs
    linarith
  · exact o_corte_antecipado_e_fiel φ β hb h1 k

open Classical in
/-- **A REGRA DE PARADA.** O primeiro momento `k ≤ K` em que a razão passa de `1 − β`; se não há, `K`. -/
noncomputable def corte (φ : CNF n) (β : ℝ) (K : ℕ) : ℕ :=
  if h : ∃ k, k ≤ K ∧ 1 - β < razao φ (1 - β) k then Nat.find h else K

/-- A regra para: o corte não passa de `K`. -/
theorem o_corte_cabe_no_prazo (φ : CNF n) (β : ℝ) (K : ℕ) : corte φ β K ≤ K := by
  by_cases h : ∃ k, k ≤ K ∧ 1 - β < razao φ (1 - β) k
  · unfold corte
    rw [dif_pos h]
    exact (Nat.find_spec h).1
  · unfold corte
    rw [dif_neg h]

/-- Antes do corte a leitura continua: a razão ainda não passou de `1 − β`. -/
theorem antes_do_corte_a_leitura_continua (φ : CNF n) (β : ℝ) (K k : ℕ) (hk : k < corte φ β K) :
    razao φ (1 - β) k ≤ 1 - β := by
  by_contra hc
  have hc' := not_le.mp hc
  by_cases h : ∃ k, k ≤ K ∧ 1 - β < razao φ (1 - β) k
  · unfold corte at hk
    rw [dif_pos h] at hk
    exact Nat.find_min h hk ⟨hk.le.trans (Nat.find_spec h).1, hc'⟩
  · unfold corte at hk
    rw [dif_neg h] at hk
    exact h ⟨k, hk.le, hc'⟩

/-- ★ **TETELESTAI NO CORTE.** Pago o prazo em `K`, a resposta lida no momento do corte é a certa para toda
fórmula: há Nome se e só se a razão no corte passa de `1 − β`. -/
theorem tetelestai_no_corte (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (K : ℕ)
    (cauda : (2 : ℝ) ^ n * (1 - β) ^ K ≤ β / 2) :
    SAT φ ↔ 1 - β < razao φ (1 - β) (corte φ β K) := by
  by_cases h : ∃ k, k ≤ K ∧ 1 - β < razao φ (1 - β) k
  · unfold corte
    rw [dif_pos h]
    exact ⟨fun _ => (Nat.find_spec h).2, o_corte_antecipado_e_fiel φ β hb h1 _⟩
  · unfold corte
    rw [dif_neg h]
    exact no_prazo_a_razao_decide φ β hb h1 K cauda

/-- O relógio e a regra juntos: com `K` linear em `n`, o corte vem até `K` e responde certo. -/
theorem o_corte_no_prazo_linear (n : ℕ) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (K : ℕ)
    (hK : ((n : ℝ) * Real.log 2 + Real.log (2 / β)) / β ≤ K) (φ : CNF n) :
    corte φ β K ≤ K ∧ (SAT φ ↔ 1 - β < razao φ (1 - β) (corte φ β K)) :=
  ⟨o_corte_cabe_no_prazo φ β K, tetelestai_no_corte φ β hb h1 K (o_prazo_linear n β hb h1 K hK)⟩

/-- O corte pode vir antes do prazo: na fórmula vazia ele é imediato. -/
theorem na_formula_vazia_o_corte_e_imediato (n : ℕ) (β : ℝ) (hb : 0 < β) (h1 : β < 1) (K : ℕ) :
    corte ([] : CNF n) β K = 0 := by
  have h : ∃ k, k ≤ K ∧ 1 - β < razao ([] : CNF n) (1 - β) k :=
    ⟨0, Nat.zero_le K, by rw [na_formula_vazia_a_razao_e_um n (1 - β) (by linarith) 0]; linarith⟩
  unfold corte
  rw [dif_pos h]
  refine (Nat.find_eq_zero h).mpr ⟨Nat.zero_le K, ?_⟩
  rw [na_formula_vazia_a_razao_e_um n (1 - β) (by linarith) 0]
  linarith

/-- ★ **PAREDE.** Cada aplicação do passo é a soma sobre as `2ⁿ` palavras; e a mesma leitura tem dois
relógios: a cota em aplicações não é cota em passos de fita. -/
theorem a_cota_em_aplicacoes_nao_e_cota_de_fita (n : ℕ) :
    (∀ (φ : CNF n) (r : ℝ) (k : ℕ),
        feixe φ r k = ∑ x : Fin n → Bool, r ^ (k * custoCNF φ x)) ∧
    Fintype.card (Fin n → Bool) = 2 ^ n ∧
    ((∀ x : ℕ, ALigacaoComORelogio.atoUnico.e x = ALigacaoComORelogio.contagem.e x) ∧
      (∀ x : ℕ, ALigacaoComORelogio.atoUnico.p (ALigacaoComORelogio.atoUnico.p^[1] x) =
        ALigacaoComORelogio.atoUnico.p^[1] x) ∧
      (∀ k m : ℕ, ALigacaoComORelogio.contagem.p (ALigacaoComORelogio.contagem.p^[m] k) =
        ALigacaoComORelogio.contagem.p^[m] k → k ≤ m)) :=
  ⟨fun _ _ _ => rfl, by simp, ONomeComoSuperoperador.o_custo_nao_sai_do_espectro⟩

/-- A fórmula sem Nome do pareamento local. -/
def semPar : CNF 2 :=
  [[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩], [⟨0, true⟩, ⟨1, false⟩], [⟨0, false⟩, ⟨1, true⟩]]

/-- A fórmula com Nome, com as mesmas contagens locais. -/
def comPar : CNF 2 :=
  [[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩], [⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]]

theorem sem_par_nao_tem_nome : ¬ SAT semPar := by
  rintro ⟨x, hx⟩
  have a := hx [⟨0, true⟩, ⟨1, true⟩] (by simp [semPar])
  have b := hx [⟨0, false⟩, ⟨1, false⟩] (by simp [semPar])
  have c := hx [⟨0, true⟩, ⟨1, false⟩] (by simp [semPar])
  have d := hx [⟨0, false⟩, ⟨1, true⟩] (by simp [semPar])
  simp only [satisfeita, List.any_cons, List.any_nil, Literal.vale, Bool.or_false] at a b c d
  cases h0 : x 0 <;> cases h1 : x 1 <;> simp_all

theorem com_par_tem_nome : SAT comPar := by
  refine ⟨fun i => decide (i = 0), ?_⟩
  intro C hC
  simp only [comPar, List.mem_cons, List.not_mem_nil, or_false] at hC
  rcases hC with rfl | rfl | rfl | rfl <;> decide

/-- ★ **PAREDE: O PAREAMENTO LOCAL NÃO DECIDE.** Os mesmos tamanhos de cláusula e, letra a letra e face a face,
o mesmo número de ocorrências; uma tem Nome e a outra não. -/
theorem o_pareamento_local_nao_decide :
    semPar.map List.length = comPar.map List.length ∧
    (∀ (i : Fin 2) (b : Bool),
      (semPar.flatten.countP fun l => l.var == i && l.pos == b) =
        (comPar.flatten.countP fun l => l.var == i && l.pos == b)) ∧
    SAT comPar ∧ ¬ SAT semPar :=
  ⟨by decide, by decide, com_par_tem_nome, sem_par_nao_tem_nome⟩

end Passo

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OTetoDoCorte
open Factored418 TGLExt.OAlvoDaCota TGLExt.OPontoDeContradicao TGLExt.ONomeEABordaDasMortas

attribute [local instance] Classical.propDecidable

/-- **A REGRA DE PARADA NA FITA.** O primeiro `d ≤ n` em que toda palavra lida está morta; se não há, `n`. -/
noncomputable def corteNaFita (f : Fm) (n : ℕ) : ℕ :=
  if h : ∃ d, d ≤ n ∧ PontoDeContradicao f d then Nat.find h else n

theorem o_corte_na_fita_cabe_em_n (f : Fm) (n : ℕ) : corteNaFita f n ≤ n := by
  by_cases h : ∃ d, d ≤ n ∧ PontoDeContradicao f d
  · unfold corteNaFita
    rw [dif_pos h]
    exact (Nat.find_spec h).1
  · unfold corteNaFita
    rw [dif_neg h]

/-- Antes do corte há sempre palavra viva: a leitura continua. -/
theorem antes_do_corte_ha_palavra_viva (f : Fm) (n d : ℕ) (hd : d < corteNaFita f n) :
    ¬ PontoDeContradicao f d := by
  intro hp
  by_cases h : ∃ d, d ≤ n ∧ PontoDeContradicao f d
  · unfold corteNaFita at hd
    rw [dif_pos h] at hd
    exact Nat.find_min h hd ⟨hd.le.trans (Nat.find_spec h).1, hp⟩
  · unfold corteNaFita at hd
    rw [dif_neg h] at hd
    exact h ⟨d, hd.le, hp⟩

/-- ★ **TETELESTAI NA FITA.** A regra para em no máximo `n` leituras de letra e responde certo para toda
fórmula de `n` letras: há Nome se e só se no corte não se está no ponto de contradição. -/
theorem tetelestai_na_fita (f : Fm) (n : ℕ) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    satisfazivel f ↔ ¬ PontoDeContradicao f (corteNaFita f n) := by
  constructor
  · intro hs hp
    exact com_ponto_nao_ha_nome f _ hp hs
  · intro hnp
    by_contra hs
    have hn := sem_nome_o_ponto_chega_em_n f n hlim hs
    have h : ∃ d, d ≤ n ∧ PontoDeContradicao f d := ⟨n, Nat.le_refl n, hn⟩
    unfold corteNaFita at hnp
    rw [dif_pos h] at hnp
    exact hnp (Nat.find_spec h).2

/-- ★ **PAREDE.** No `igual t` o corte só chega no fim (`2t` letras) e a camada `t` guarda `2ᵗ` restos
vivos: o número de leituras de letra é linear, o que se carrega entre elas não é. -/
theorem o_corte_na_fita_nao_e_barato (t : ℕ) :
    corteNaFita (igual t) (2 * t) = 2 * t ∧ 2 ^ t ≤ (camada (igual t) t).length := by
  refine ⟨?_, os_restos_do_igual t⟩
  have h : ¬ ∃ d, d ≤ 2 * t ∧ PontoDeContradicao (igual t) d := fun ⟨d, _, hp⟩ =>
    (a_contradicao_nao_limita_onde_ha_nome t d).1 hp
  unfold corteNaFita
  rw [dif_neg h]

end Fita

end TGLExt.ORelogioDoPareamento

#print axioms TGLExt.ORelogioDoPareamento.o_relogio_do_pareamento
#print axioms TGLExt.ORelogioDoPareamento.tetelestai_no_corte
#print axioms TGLExt.ORelogioDoPareamento.o_corte_no_prazo_linear
#print axioms TGLExt.ORelogioDoPareamento.antes_do_corte_a_leitura_continua
#print axioms TGLExt.ORelogioDoPareamento.na_formula_vazia_o_corte_e_imediato
#print axioms TGLExt.ORelogioDoPareamento.a_cota_em_aplicacoes_nao_e_cota_de_fita
#print axioms TGLExt.ORelogioDoPareamento.o_pareamento_local_nao_decide
#print axioms TGLExt.ORelogioDoPareamento.tetelestai_na_fita
#print axioms TGLExt.ORelogioDoPareamento.antes_do_corte_ha_palavra_viva
#print axioms TGLExt.ORelogioDoPareamento.o_corte_na_fita_nao_e_barato

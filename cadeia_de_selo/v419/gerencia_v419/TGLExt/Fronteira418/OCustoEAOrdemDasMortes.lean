import TGLExt.Fronteira418.ChainMortesSNaMaquina
import TGLExt.PombosNaFita418.OsPassosDaMaquinaDasMortes

set_option autoImplicit false

/-!
# O custo e a ordem das mortes

`ChainMortesSNaMaquina` mede, na fita, a sombra da cadeia `Chain418.chain n` com as letras em ordem
invertida: depois das `n + 1` primeiras mortes há pelo menos `2^n` cláusulas
(`chain_mortesS_naMaquina_lower`), e a rodada `n + 1` da máquina tem pelo menos `2^n` vetores
(`chain_rodada_length_lower`). Aqui essa medida passa aos passos da máquina das mortes
(`AMaquinaDasMortesNaFita.mortesTM`) no contrato `Turing.TM2OutputsInTime`, e a mesma fórmula é medida nas
duas ordens das letras.

**Derivado.**

0. `cadeiaEspelhada`: a cadeia com a letra `i` trocada por `dim n − 1 − i`. `a_espelhada_e_a_forma_crua`: é a
   fórmula crua `canonRaw` de `ChainMortesSNaMaquina`. `as_operacoes_dobram`:
   `2^n ≤ operacoes (cnf (cadeiaEspelhada n))`.
1. ★ `os_passos_da_espelhada`: se a máquina escreve a saída em `m` passos, então `2^n ≤ 3 m`.
2. `a_espelhada_tem_solucao`, `a_espelhada_decide_verdadeiro` (para `0 < n`);
   `a_espelhada_tem_ate_tres_lados`; `o_comprimento_da_espelhada`: `L ≤ 20 (n + 1)²`.
3. ★★ `os_passos_passam_de_toda_potencia_na_largura_tres`: para todo expoente `c` há `n` tal que a máquina não
   escreve a saída em `L^c` passos. ★★ `nenhum_polinomio_e_relogio_na_largura_tres`: não há polinômio `p` tal
   que, em toda fórmula satisfazível de cláusulas de até três lados, a máquina das mortes escreva alguma saída
   em `p(L)` passos.
4. `puraNaOrdem`: a menor letra de uma cláusula nunca é, com o sinal oposto, a menor letra de outra.
   `a_sombra_so_encolhe`: nesse caso cada morte só apaga cláusulas.
   ★ `na_ordem_pura_o_relogio_e_polinomial`: a máquina escreve `[decideSAT f]` em `400 (L + 1)⁶` passos.
5. `a_cadeia_e_pura_na_ordem` (para `0 < n`); `espelhar_duas_vezes`: a cadeia espelhada é a cadeia com as
   letras renomeadas por uma involução. ★★★ `a_ordem_e_o_custo`: para todo expoente `c` há `n` tal que a
   cadeia, nas letras originais, sai em `400 (L₀ + 1)⁶` passos, e a mesma cadeia com as letras em ordem
   invertida, que tem solução, não sai em `L₁^c` passos.

**Limite.** A máquina das mortes mata as letras na ordem da fita; a cota é desta máquina. Não é cota para
outra máquina, nem diz que toda fórmula tem uma ordem boa: na casa dos pombos a resolução é exponencial em
toda ordem (Haken, [KNOWN], fora do kernel). `AFronteira` segue [OPEN].

Sem sorry, sem axioma novo.
-/

namespace Fronteira418.OCustoEAOrdem

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.AMorteNoPocoComoSinal TGLExt.OLimiteComoSombra
open TGLExt.AMaquinaDasMortes TGLExt.AMaquinaDasMortesDecide TGLExt.AMaquinaDasMortesNaFita
open Chain418.MortesS.NaMaquina

/-! ## 0. A cadeia espelhada -/

/-- Uma cláusula crua com as letras em ordem invertida. -/
def espelhadaC (n : ℕ) (C : List (ℕ × Bool)) : List (ℕ × Bool) :=
  C.map (fun p => (Chain418.dim n - 1 - p.1, p.2))

/-- A cadeia com as letras em ordem invertida, como fórmula crua. -/
def cadeiaEspelhada (n : ℕ) : List (List (ℕ × Bool)) :=
  (Chain418.chain n).map (espelhadaC n)

/-- A cadeia espelhada é a fórmula crua `canonRaw` de `ChainMortesSNaMaquina`. -/
theorem a_espelhada_e_a_forma_crua (n : ℕ) : canonRaw n = cadeiaEspelhada n := by
  unfold canonRaw cadeiaEspelhada
  apply List.map_congr_left
  intro C hC
  unfold canonRawClause espelhadaC
  apply List.map_congr_left
  intro p hp
  have hb := Chain418.bounded n C hC p hp
  apply Prod.ext
  · show Chain418.dim n - 1 - p.1 % Chain418.dim n = Chain418.dim n - 1 - p.1
    rw [Nat.mod_eq_of_lt hb]
  · rfl

/-- Os índices da cadeia espelhada são menores que `dim n`. -/
theorem espelhada_limitada (n : ℕ) :
    ∀ C ∈ cadeiaEspelhada n, ∀ q ∈ C, q.1 < Chain418.dim n := by
  intro C hC q hq
  obtain ⟨D, _, rfl⟩ := List.mem_map.mp hC
  obtain ⟨p, _, rfl⟩ := List.mem_map.mp hq
  show Chain418.dim n - 1 - p.1 < Chain418.dim n
  unfold Chain418.dim
  omega

/-- A cadeia espelhada tem cláusulas de até três lados. -/
theorem a_espelhada_tem_ate_tres_lados (n : ℕ) : ∀ C ∈ cadeiaEspelhada n, C.length ≤ 3 := by
  intro C hC
  obtain ⟨D, hD, rfl⟩ := List.mem_map.mp hC
  unfold espelhadaC
  rw [List.length_map]
  rcases (Chain418.rows n D).mp hD with rfl | rfl | ⟨i, _, s, rfl⟩
  · simp
  · simp
  · simp [Chain418.edge]

/-- O comprimento da entrada na fita acomoda todas as letras da cadeia espelhada. -/
theorem a_fita_acomoda (n : ℕ) :
    Chain418.dim n ≤ (codificaSoFormula (cadeiaEspelhada n)).length := by
  rw [← a_espelhada_e_a_forma_crua n]
  exact dim_le_tapeL n

/-- A fita tem mais que `n + 1` letras. -/
theorem a_fita_passa_de_n (n : ℕ) : n + 1 < (codificaSoFormula (cadeiaEspelhada n)).length := by
  have h1 := a_fita_acomoda n
  have h2 : Chain418.dim n = 3 * n + 1 := rfl
  have hs := congrArg List.length (AMaquinaDasMortesNaFita.sem_formula (cadeiaEspelhada n))
  rw [List.length_append] at hs
  simp only [List.length_cons, List.length_nil] at hs
  omega

/-- Na CNF que a máquina das mortes lê da fita, depois das `n + 1` primeiras mortes a sombra da cadeia
espelhada tem pelo menos `2^n` cláusulas. -/
theorem a_sombra_dobra_na_fita (n : ℕ) :
    2 ^ n ≤ (sombra (mortes
      ((List.finRange (codificaSoFormula (cadeiaEspelhada n)).length).take (n + 1))
      (cnf (cadeiaEspelhada n)))).card := by
  rw [as_sombras_comutam, ← a_espelhada_e_a_forma_crua n]
  exact chain_mortesS_naMaquina_lower n

theorem parcela_le_soma : ∀ (l : List ℕ) (x : ℕ), x ∈ l → x ≤ l.sum
  | [], _, h => by cases h
  | y :: l, x, h => by
    rw [List.sum_cons]
    rcases List.mem_cons.mp h with rfl | h
    · exact Nat.le_add_right _ _
    · exact (parcela_le_soma l x h).trans (Nat.le_add_left _ _)

/-- As operações da máquina das mortes na cadeia espelhada são pelo menos `2^n`. -/
theorem as_operacoes_dobram (n : ℕ) : 2 ^ n ≤ operacoes (cnf (cadeiaEspelhada n)) := by
  have hterm := parcela_le_soma
    ((List.range (codificaSoFormula (cadeiaEspelhada n)).length).map fun k =>
      (sombra (mortes ((List.finRange _).take k) (cnf (cadeiaEspelhada n)))).card +
        (sombra (mortes ((List.finRange _).take k) (cnf (cadeiaEspelhada n)))).card *
          (sombra (mortes ((List.finRange _).take k) (cnf (cadeiaEspelhada n)))).card)
    _ (List.mem_map.mpr ⟨n + 1, List.mem_range.mpr (a_fita_passa_de_n n), rfl⟩)
  unfold operacoes
  exact (le_trans (a_sombra_dobra_na_fita n) (Nat.le_add_right _ _)).trans hterm

/-! ## 1. A rodada e os passos na cadeia espelhada -/

/-- Na cadeia espelhada, a rodada `n + 1` da máquina das mortes tem pelo menos `2^n` vetores. -/
theorem a_rodada_da_espelhada (n : ℕ) :
    2 ^ n ≤ (rodada^[n + 1] (inicial (codificaSoFormula (cadeiaEspelhada n)).length
      (cadeiaEspelhada n))).length := by
  rw [← a_espelhada_e_a_forma_crua n]
  exact chain_rodada_length_lower n

/-- ★ **OS PASSOS DA CADEIA ESPELHADA.** Se a máquina das mortes escreve a saída em `m` passos na cadeia
espelhada, então `2^n ≤ 3 m`. -/
theorem os_passos_da_espelhada (n : ℕ) (o : Option (List Bool)) (m : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula (cadeiaEspelhada n)) o m) :
    2 ^ n ≤ 3 * m :=
  (a_rodada_da_espelhada n).trans
    (PassosDasMortes418.a_rodada_cota_os_passos (cadeiaEspelhada n) (n + 1)
      (le_of_lt (a_fita_passa_de_n n)) o m h)

/-! ## 2. A cadeia espelhada tem solução -/

/-- Uma solução da cadeia espelhada: a letra `0` e as letras depois de `n` verdadeiras. -/
def aTestemunha (n : ℕ) : List Bool :=
  (List.range (Chain418.dim n)).map fun j => decide (j = 0 ∨ n < j)

theorem o_bit_da_testemunha (n j : ℕ) (hj : j < Chain418.dim n) :
    (aTestemunha n)[j]? = some (decide (j = 0 ∨ n < j)) := by
  unfold aTestemunha
  rw [List.getElem?_map, List.getElem?_range hj]
  rfl

theorem a_testemunha_cumpre (n : ℕ) (q : ℕ × Bool) (hq : q.1 < Chain418.dim n)
    (hb : q.2 = decide (Chain418.dim n - 1 - q.1 = 0 ∨ n < Chain418.dim n - 1 - q.1)) :
    ((aTestemunha n)[Chain418.dim n - 1 - q.1]? == some q.2) = true := by
  rw [o_bit_da_testemunha n _ (by omega), hb]
  exact beq_self_eq_true _

/-- A cadeia espelhada tem solução. -/
theorem a_espelhada_tem_solucao {n : ℕ} (hn : 0 < n) : satisfazivel (cadeiaEspelhada n) := by
  refine ⟨aTestemunha n, ?_⟩
  unfold verificaNaFita
  rw [List.all_eq_true]
  intro C hC
  obtain ⟨D, hD, rfl⟩ := List.mem_map.mp hC
  rw [List.any_eq_true]
  rcases (Chain418.rows n D).mp hD with rfl | rfl | ⟨i, hi, s, rfl⟩
  · refine ⟨(Chain418.dim n - 1 - Chain418.x n 0, true),
      List.mem_map.mpr ⟨(Chain418.x n 0, true), List.mem_singleton.mpr rfl, rfl⟩, ?_⟩
    exact a_testemunha_cumpre n (Chain418.x n 0, true) (Chain418.x_inside n 0)
      (show true = decide (Chain418.dim n - 1 - Chain418.x n 0 = 0 ∨
          n < Chain418.dim n - 1 - Chain418.x n 0) from
        (decide_eq_true (Or.inl (by unfold Chain418.dim Chain418.x; omega))).symm)
  · refine ⟨(Chain418.dim n - 1 - Chain418.x n n, false),
      List.mem_map.mpr ⟨(Chain418.x n n, false), List.mem_singleton.mpr rfl, rfl⟩, ?_⟩
    exact a_testemunha_cumpre n (Chain418.x n n, false) (Chain418.x_inside n n)
      (show false = decide (Chain418.dim n - 1 - Chain418.x n n = 0 ∨
          n < Chain418.dim n - 1 - Chain418.x n n) from
        (decide_eq_false (by unfold Chain418.dim Chain418.x; omega)).symm)
  · have hs := Bool.toNat_le s
    refine ⟨(Chain418.dim n - 1 - Chain418.side n i s, true),
      List.mem_map.mpr ⟨(Chain418.side n i s, true), by simp [Chain418.edge], rfl⟩, ?_⟩
    exact a_testemunha_cumpre n (Chain418.side n i s, true) (Chain418.inside hi s)
      (show true = decide (Chain418.dim n - 1 - Chain418.side n i s = 0 ∨
          n < Chain418.dim n - 1 - Chain418.side n i s) from
        (decide_eq_true (Or.inr (by unfold Chain418.dim Chain418.side; omega))).symm)

/-- A resposta da cadeia espelhada é “tem solução”. -/
theorem a_espelhada_decide_verdadeiro {n : ℕ} (hn : 0 < n) :
    decideSAT (cadeiaEspelhada n) = true := by
  classical
  unfold decideSAT
  simp only [decide_eq_true_eq]
  exact a_espelhada_tem_solucao hn

/-! ## 3. O comprimento da entrada e toda potência -/

theorem comprimento_dos_pares {α β : Type} (g h : α → β) :
    ∀ l : List α, (l.flatMap fun i => [g i, h i]).length = 2 * l.length
  | [] => rfl
  | a :: l => by
    have ih := comprimento_dos_pares g h l
    simp only [List.flatMap_cons, List.length_append, List.length_cons, List.length_nil]
    omega

theorem quantas_clausulas (n : ℕ) : (cadeiaEspelhada n).length = 2 * n + 2 := by
  have h := comprimento_dos_pares (fun i => Chain418.edge n i false)
    (fun i => Chain418.edge n i true) (List.range n)
  rw [List.length_range] at h
  unfold cadeiaEspelhada Chain418.chain
  simp only [List.length_map, List.length_cons]
  omega

/-- O comprimento da cadeia espelhada na fita é quadrático em `n`: `L ≤ 20 (n + 1)²`. -/
theorem o_comprimento_da_espelhada (n : ℕ) :
    (codificaSoFormula (cadeiaEspelhada n)).length ≤ 20 * (n + 1) ^ 2 := by
  have h := ParedeDasMortes418.comprimento_cota (cadeiaEspelhada n) 3 (Chain418.dim n)
    (a_espelhada_tem_ate_tres_lados n) (espelhada_limitada n)
  rw [quantas_clausulas] at h
  have hd : Chain418.dim n = 3 * n + 1 := rfl
  rw [hd] at h
  have e : 20 * (n + 1) ^ 2 = 20 * n ^ 2 + 40 * n + 20 := by ring
  have e' : (2 * n + 2) * (3 * (3 * n + 1) + 1) + 2 = 18 * n ^ 2 + 26 * n + 10 := by ring
  rw [e'] at h
  rw [e]
  omega

/-- Para todo expoente há `n` em que `2^n` passa de três vezes a potência da cota do comprimento. -/
theorem uma_potencia_de_dois_passa (c : ℕ) :
    ∃ n : ℕ, 0 < n ∧ 3 * (20 * (n + 1) ^ 2) ^ c < 2 ^ n := by
  have h64 : 64 ≤ 2 ^ (6 * c + 6) :=
    calc 64 = 2 ^ 6 := by norm_num
      _ ≤ 2 ^ (6 * c + 6) := Nat.pow_le_pow_right (by norm_num) (by omega)
  refine ⟨2 ^ (6 * c + 6) - 1, by omega, ?_⟩
  have hn1 : 2 ^ (6 * c + 6) - 1 + 1 = 2 ^ (6 * c + 6) := by omega
  rw [hn1]
  have hA : (20 * (2 ^ (6 * c + 6)) ^ 2) ^ c ≤ 2 ^ ((5 + (6 * c + 6) * 2) * c) :=
    calc (20 * (2 ^ (6 * c + 6)) ^ 2) ^ c
        ≤ (2 ^ 5 * (2 ^ (6 * c + 6)) ^ 2) ^ c :=
          Nat.pow_le_pow_left (Nat.mul_le_mul_right _ (by norm_num)) c
      _ = 2 ^ ((5 + (6 * c + 6) * 2) * c) := by
          rw [← pow_mul, ← pow_add, ← pow_mul]
  have e2 : (2 * c + 2) ^ 3 = 8 * c ^ 3 + 24 * c ^ 2 + 24 * c + 8 := by ring
  have h3 : (2 * c + 2) ^ 3 < 2 ^ (6 * c + 6) :=
    calc (2 * c + 2) ^ 3 < (2 ^ (2 * c + 2)) ^ 3 :=
          Nat.pow_lt_pow_left Nat.lt_two_pow_self (by norm_num)
      _ = 2 ^ (6 * c + 6) := by
          rw [← pow_mul]
          congr 1
          omega
  have e1 : (5 + (6 * c + 6) * 2) * c = 12 * c ^ 2 + 17 * c := by ring
  have hE : 2 + (5 + (6 * c + 6) * 2) * c < 2 ^ (6 * c + 6) - 1 := by
    rw [e1]
    omega
  calc 3 * (20 * (2 ^ (6 * c + 6)) ^ 2) ^ c
      ≤ 2 ^ 2 * 2 ^ ((5 + (6 * c + 6) * 2) * c) := Nat.mul_le_mul (by norm_num) hA
    _ = 2 ^ (2 + (5 + (6 * c + 6) * 2) * c) := (pow_add 2 2 _).symm
    _ < 2 ^ (2 ^ (6 * c + 6) - 1) := Nat.pow_lt_pow_right (by norm_num) hE

/-- ★★ **OS PASSOS PASSAM DE TODA POTÊNCIA NA LARGURA TRÊS.** Para todo expoente `c` há `n > 0` tal que, na
cadeia espelhada (satisfazível, cláusulas de até três lados), a máquina das mortes não escreve a saída em
`L^c` passos. -/
theorem os_passos_passam_de_toda_potencia_na_largura_tres (c : ℕ) :
    ∃ n : ℕ, 0 < n ∧ ∀ (o : Option (List Bool)) (m : ℕ),
      Turing.TM2OutputsInTime mortesTM (codificaSoFormula (cadeiaEspelhada n)) o m →
      (codificaSoFormula (cadeiaEspelhada n)).length ^ c < m := by
  obtain ⟨n, hn, hlt⟩ := uma_potencia_de_dois_passa c
  refine ⟨n, hn, fun o m h => ?_⟩
  have h1 := os_passos_da_espelhada n o m h
  have h2 : (codificaSoFormula (cadeiaEspelhada n)).length ^ c ≤ (20 * (n + 1) ^ 2) ^ c :=
    Nat.pow_le_pow_left (o_comprimento_da_espelhada n) c
  omega

/-- ★★ **NENHUM POLINÔMIO É RELÓGIO NA LARGURA TRÊS.** Não há polinômio `p` tal que, em toda fórmula
satisfazível de cláusulas de até três lados, a máquina das mortes escreva alguma saída em `p(L)` passos. -/
theorem nenhum_polinomio_e_relogio_na_largura_tres (p : Polynomial ℕ) :
    ¬ ∀ f : List (List (ℕ × Bool)), (∀ C ∈ f, C.length ≤ 3) → decideSAT f = true →
      ∃ o : Option (List Bool), Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o
        (p.eval (codificaSoFormula f).length)) := by
  intro hp
  obtain ⟨c, hc⟩ := PassosDasMortes418.o_polinomio_fica_abaixo_de_uma_potencia p
  obtain ⟨n, hn, hb⟩ := os_passos_passam_de_toda_potencia_na_largura_tres c
  obtain ⟨o, ⟨h⟩⟩ := hp (cadeiaEspelhada n) (a_espelhada_tem_ate_tres_lados n)
    (a_espelhada_decide_verdadeiro hn)
  have h1 := hb o _ h
  have h2 := hc (codificaSoFormula (cadeiaEspelhada n)).length
    (by have := a_fita_passa_de_n n; omega)
  exact absurd h1 (Nat.not_lt.mpr h2)

/-! ## 4. A ordem pura: cada morte só apaga -/

/-- A fórmula crua é pura na ordem da fita: a menor letra de uma cláusula nunca é, com o sinal oposto, a
menor letra de outra. -/
def puraNaOrdem (f : List (List (ℕ × Bool))) : Prop :=
  ∀ k : ℕ, ∀ C₁ ∈ f, ∀ C₂ ∈ f, (∀ q ∈ C₁, k ≤ q.1) → (∀ q ∈ C₂, k ≤ q.1) →
    (k, true) ∈ C₁ → (k, false) ∈ C₂ → False

/-- **A SOMBRA SÓ ENCOLHE.** Se a menor letra de uma cláusula nunca é, com o sinal oposto, a menor letra
de outra, então depois de `k` mortes na ordem da fita a sombra é parte da sombra inicial, e as suas letras
são todas de índice `k` ou maior. -/
theorem a_sombra_so_encolhe {L : ℕ} (S₀ : Finset (Finset (Fin L × Bool)))
    (H : ∀ (i : Fin L), ∀ c₁ ∈ S₀, ∀ c₂ ∈ S₀, (∀ p ∈ c₁, i ≤ p.1) → (∀ p ∈ c₂, i ≤ p.1) →
      (i, true) ∈ c₁ → (i, false) ∈ c₂ → False) :
    ∀ k, k ≤ L → mortesS ((List.finRange L).take k) S₀ ⊆ S₀ ∧
      ∀ c ∈ mortesS ((List.finRange L).take k) S₀, ∀ p ∈ c, k ≤ p.1.val := by
  intro k
  induction k with
  | zero =>
    intro _
    exact ⟨fun c hc => hc, fun c _ p _ => Nat.zero_le _⟩
  | succ k ih =>
    intro hk
    have hkL : k < L := by omega
    obtain ⟨hsub, hmin⟩ := ih (by omega)
    rw [take_finRange k hkL, mortesS_append]
    have hfil : ∀ c ∈ morteS (⟨k, hkL⟩ : Fin L) (mortesS ((List.finRange L).take k) S₀),
        c ∈ mortesS ((List.finRange L).take k) S₀ ∧ semLetra (⟨k, hkL⟩ : Fin L) c = true := by
      intro c hc
      unfold morteS at hc
      rcases Finset.mem_union.mp hc with hc | hc
      · exact Finset.mem_filter.mp hc
      · exfalso
        obtain ⟨⟨x, y⟩, hxy, _⟩ := Finset.mem_image.mp hc
        have hx := Finset.mem_filter.mp (Finset.mem_product.mp hxy).1
        have hy := Finset.mem_filter.mp (Finset.mem_product.mp hxy).2
        have hxt : ((⟨k, hkL⟩ : Fin L), true) ∈ x := by
          have h := hx.2
          simp only [soAfirma, Bool.and_eq_true, decide_eq_true_eq] at h
          exact h.1
        have hyf : ((⟨k, hkL⟩ : Fin L), false) ∈ y := by
          have h := hy.2
          simp only [soNega, Bool.and_eq_true, decide_eq_true_eq] at h
          exact h.1
        exact H ⟨k, hkL⟩ x (hsub hx.1) y (hsub hy.1)
          (fun p hp => Fin.le_def.mpr (hmin x hx.1 p hp))
          (fun p hp => Fin.le_def.mpr (hmin y hy.1 p hp)) hxt hyf
    refine ⟨fun c hc => hsub (hfil c hc).1, fun c hc p hp => ?_⟩
    obtain ⟨hcT, hsem⟩ := hfil c hc
    have hk' := hmin c hcT p hp
    have hne : p.1.val ≠ k := by
      intro he
      simp only [semLetra, Bool.and_eq_true, Bool.not_eq_true', decide_eq_false_iff_not] at hsem
      have hpi : p.1 = (⟨k, hkL⟩ : Fin L) := Fin.ext he
      cases hb : p.2 with
      | true =>
        apply hsem.1
        have hpe : p = ((⟨k, hkL⟩ : Fin L), true) := Prod.ext hpi hb
        rw [← hpe]
        exact hp
      | false =>
        apply hsem.2
        have hpe : p = ((⟨k, hkL⟩ : Fin L), false) := Prod.ext hpi hb
        rw [← hpe]
        exact hp
    omega

/-- A pureza da fórmula crua passa à sombra que a máquina lê. -/
theorem a_ordem_pura_na_sombra (f : List (List (ℕ × Bool))) (hp : puraNaOrdem f) {L : ℕ} (hL : 0 < L)
    (hf : ∀ C ∈ f, ∀ q ∈ C, q.1 < L) :
    ∀ (i : Fin L), ∀ c₁ ∈ sombra (comoCNF L hL f), ∀ c₂ ∈ sombra (comoCNF L hL f),
      (∀ p ∈ c₁, i ≤ p.1) → (∀ p ∈ c₂, i ≤ p.1) → (i, true) ∈ c₁ → (i, false) ∈ c₂ → False := by
  intro i c₁ h₁ c₂ h₂ hm₁ hm₂ ht hfa
  have key : ∀ (C : List (ℕ × Bool)), C ∈ f →
      ((∀ p ∈ marca (comoC L hL C), i ≤ p.1) → ∀ q ∈ C, i.val ≤ q.1) ∧
      (∀ s : Bool, (i, s) ∈ marca (comoC L hL C) → (i.val, s) ∈ C) := by
    intro C hC
    constructor
    · intro hm q hq
      have hmem : (ParedeDasMortes418.aLetraDaSombra hL q.1, q.2) ∈ marca (comoC L hL C) :=
        (ParedeDasMortes418.mem_marca_da_sombra hL C _).mpr ⟨q, hq, rfl⟩
      have hle := Fin.le_def.mp (hm _ hmem)
      rwa [ParedeDasMortes418.aLetraDaSombra_val hL (hf C hC q hq)] at hle
    · intro s hs
      obtain ⟨q, hq, he⟩ := (ParedeDasMortes418.mem_marca_da_sombra hL C _).mp hs
      have h1 : ParedeDasMortes418.aLetraDaSombra hL q.1 = i := (Prod.ext_iff.mp he).1
      have h2 : q.2 = s := (Prod.ext_iff.mp he).2
      have h3 : q.1 = i.val := by
        rw [← h1, ParedeDasMortes418.aLetraDaSombra_val hL (hf C hC q hq)]
      have hq' : q = (i.val, s) := Prod.ext h3 h2
      rwa [hq'] at hq
  obtain ⟨D₁, hD₁, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp h₁)
  obtain ⟨C₁, hC₁, rfl⟩ := List.mem_map.mp hD₁
  obtain ⟨D₂, hD₂, rfl⟩ := List.mem_map.mp (List.mem_toFinset.mp h₂)
  obtain ⟨C₂, hC₂, rfl⟩ := List.mem_map.mp hD₂
  exact hp i.val C₁ hC₁ C₂ hC₂ ((key C₁ hC₁).1 hm₁) ((key C₂ hC₂).1 hm₂)
    ((key C₁ hC₁).2 true ht) ((key C₂ hC₂).2 false hfa)

/-- Numa fórmula pura na ordem da fita, nenhuma rodada da máquina tem mais vetores que as cláusulas da
entrada. -/
theorem na_ordem_pura_as_rodadas_nao_crescem (f : List (List (ℕ × Bool))) (hp : puraNaOrdem f) :
    ∀ k ≤ (codificaSoFormula f).length,
      (rodada^[k] (inicial (codificaSoFormula f).length f)).length ≤ f.length := by
  intro k hk
  have hf := (AMaquinaDasMortesNaFita.indices f).1
  rw [o_tamanho_e_a_sombra (L_pos f) f hf k hk]
  have hsub := (a_sombra_so_encolhe _ (a_ordem_pura_na_sombra f hp (L_pos f) hf) k hk).1
  refine (Finset.card_le_card hsub).trans ?_
  unfold sombra
  refine (List.toFinset_card_le _).trans ?_
  unfold comoCNF
  rw [List.length_map, List.length_map]

/-- ★ **NA ORDEM PURA O RELÓGIO É POLINOMIAL.** Numa fórmula pura na ordem da fita, a máquina das mortes
escreve `[decideSAT f]` em `400 (L + 1)⁶` passos. -/
theorem na_ordem_pura_o_relogio_e_polinomial (f : List (List (ℕ × Bool))) (hp : puraNaOrdem f) :
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f)
      (some (codificaSaida (decideSAT f))) (400 * ((codificaSoFormula f).length + 1) ^ 6)) := by
  have h := a_saida_com f f.length (na_ordem_pura_as_rodadas_nao_crescem f hp)
  rw [a_ponte] at h
  obtain ⟨h⟩ := h
  refine ⟨saida_mono h ?_⟩
  have h1 := tempo_poli (codificaSoFormula f).length f.length
  have h2 : f.length ≤ (codificaSoFormula f).length := (AMaquinaDasMortesNaFita.indices f).2.2
  have h3 : (f.length + 1) ^ 3 ≤ ((codificaSoFormula f).length + 1) ^ 3 :=
    Nat.pow_le_pow_left (by omega) 3
  calc tempo (codificaSoFormula f).length f.length
      ≤ 400 * ((codificaSoFormula f).length + 1) ^ 3 * (f.length + 1) ^ 3 := h1
    _ ≤ 400 * ((codificaSoFormula f).length + 1) ^ 3 * ((codificaSoFormula f).length + 1) ^ 3 :=
        Nat.mul_le_mul_left _ h3
    _ = 400 * ((codificaSoFormula f).length + 1) ^ 6 := by ring

/-! ## 5. A mesma cadeia nas duas ordens -/

/-- A cadeia, nas letras originais, é pura na ordem da fita. -/
theorem a_cadeia_e_pura_na_ordem {n : ℕ} (hn : 0 < n) : puraNaOrdem (Chain418.chain n) := by
  intro k C₁ hC₁ C₂ hC₂ hm₁ hm₂ ht hfa
  rcases (Chain418.rows n C₂).mp hC₂ with rfl | rfl | ⟨i, hi, s, rfl⟩
  · simp at hfa
  · have hk : k = Chain418.x n n := by simpa using hfa
    rcases (Chain418.rows n C₁).mp hC₁ with rfl | rfl | ⟨j, hj, s, rfl⟩
    · have hk0 : k = Chain418.x n 0 := by simpa using ht
      unfold Chain418.x at hk hk0
      omega
    · simp at ht
    · have h1 : k ≤ Chain418.side n j s :=
        hm₁ (Chain418.side n j s, true) (by simp [Chain418.edge])
      have hs := Bool.toNat_le s
      unfold Chain418.x at hk
      unfold Chain418.side at h1
      omega
  · have hk : k = Chain418.x n i := by
      simp [Chain418.edge] at hfa
      exact hfa
    have h1 : k ≤ Chain418.side n i s :=
      hm₂ (Chain418.side n i s, true) (by simp [Chain418.edge])
    have hs := Bool.toNat_le s
    unfold Chain418.x at hk
    unfold Chain418.side at h1
    omega

/-- Nas letras originais, a máquina das mortes escreve a resposta da cadeia em `400 (L + 1)⁶` passos. -/
theorem na_ordem_original_a_cadeia_sai_em_tempo_polinomial {n : ℕ} (hn : 0 < n) :
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula (Chain418.chain n))
      (some (codificaSaida true))
      (400 * ((codificaSoFormula (Chain418.chain n)).length + 1) ^ 6)) := by
  have h := na_ordem_pura_o_relogio_e_polinomial (Chain418.chain n) (a_cadeia_e_pura_na_ordem hn)
  have hs : decideSAT (Chain418.chain n) = true := by
    classical
    unfold decideSAT
    simp only [decide_eq_true_eq]
    exact Chain418.input_sat hn
  rwa [hs] at h

/-- Espelhar duas vezes devolve a cadeia: a cadeia espelhada é a cadeia com as letras renomeadas por uma
involução. -/
theorem espelhar_duas_vezes (n : ℕ) :
    (cadeiaEspelhada n).map (espelhadaC n) = Chain418.chain n := by
  unfold cadeiaEspelhada
  rw [List.map_map]
  calc (Chain418.chain n).map (espelhadaC n ∘ espelhadaC n)
      = (Chain418.chain n).map id := by
        apply List.map_congr_left
        intro C hC
        show espelhadaC n (espelhadaC n C) = C
        unfold espelhadaC
        rw [List.map_map]
        calc C.map ((fun p : ℕ × Bool => (Chain418.dim n - 1 - p.1, p.2)) ∘
                fun p : ℕ × Bool => (Chain418.dim n - 1 - p.1, p.2))
            = C.map id := by
              apply List.map_congr_left
              intro p hp
              have hb := Chain418.bounded n C hC p hp
              apply Prod.ext
              · show Chain418.dim n - 1 - (Chain418.dim n - 1 - p.1) = p.1
                omega
              · rfl
          _ = C := List.map_id C
    _ = Chain418.chain n := List.map_id _

/-- ★★★ **A ORDEM É O CUSTO.** Para todo expoente `c` há `n > 0` tal que: a cadeia, nas letras originais,
sai em `400 (L₀ + 1)⁶` passos da máquina das mortes; e a mesma cadeia com as letras em ordem invertida, que
tem solução, não sai em `L₁^c` passos. -/
theorem a_ordem_e_o_custo (c : ℕ) : ∃ n : ℕ, 0 < n ∧
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula (Chain418.chain n))
      (some (codificaSaida true))
      (400 * ((codificaSoFormula (Chain418.chain n)).length + 1) ^ 6)) ∧
    decideSAT (cadeiaEspelhada n) = true ∧
    ∀ (o : Option (List Bool)) (m : ℕ),
      Turing.TM2OutputsInTime mortesTM (codificaSoFormula (cadeiaEspelhada n)) o m →
      (codificaSoFormula (cadeiaEspelhada n)).length ^ c < m := by
  obtain ⟨n, hn, h⟩ := os_passos_passam_de_toda_potencia_na_largura_tres c
  exact ⟨n, hn, na_ordem_original_a_cadeia_sai_em_tempo_polinomial hn,
    a_espelhada_decide_verdadeiro hn, h⟩

end Fronteira418.OCustoEAOrdem

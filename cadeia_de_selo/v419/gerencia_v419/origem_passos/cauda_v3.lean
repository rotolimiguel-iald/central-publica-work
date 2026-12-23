/-! ## A sombra cota o relógio -/

/-- ★ **A RODADA COTA OS PASSOS.** Para toda fórmula e todo `b ≤ L`: se a máquina das mortes escreve a
saída em `n` passos, a rodada `b` tem no máximo `3 n` vetores. -/
theorem a_rodada_cota_os_passos (f : List (List (ℕ × Bool))) (b : ℕ)
    (hb : b ≤ (codificaSoFormula f).length) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n) :
    (rodada^[b] (inicial (codificaSoFormula f).length f)).length ≤ 3 * n := by
  obtain ⟨t, σ', p', hrun, hS⟩ := a_rodada_e_alcancada f b hb
  obtain ⟨t', ht'⟩ := os_passos_de_uma_corrida hrun
  have h4 := a_pilha_cota_o_relogio h ht' (K.w W.S)
    (lx := blocos (rodada^[b] (inicial (codificaSoFormula f).length f)))
    (a_pilha_S_comeca_vazia (codificaSoFormula f)) hS
  have h5 : (rodada^[b] (inicial (codificaSoFormula f).length f)).length ≤
      (blocos (rodada^[b] (inicial (codificaSoFormula f).length f))).length :=
    flat_len (fun v : List Bool => v.map cel ++ [Cel.s]) (fun v => by simp) _
  exact h5.trans h4

/-- A maior sombra cota os passos: `tamanho f ≤ 3 n`. -/
theorem a_maior_sombra_cota_os_passos (f : List (List (ℕ × Bool))) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n) : tamanho f ≤ 3 * n := by
  unfold tamanho
  refine List.max_le_of_forall_le _ _ (fun a ha => ?_)
  obtain ⟨k, hk, rfl⟩ := List.mem_map.mp ha
  exact a_rodada_cota_os_passos f k (by have := List.mem_range.mp hk; omega) o n h

/-- ★ **O RELÓGIO É A MAIOR SOMBRA, A MENOS DE POLINÔMIO.** A máquina das mortes não escreve a saída
em menos de `tamanho f / 3` passos, e escreve `[decideSAT f]` em `400 (L + 1)³ (tamanho f + 1)³`. -/
theorem o_relogio_e_a_maior_sombra (f : List (List (ℕ × Bool))) :
    (∀ (o : Option (List Bool)) (n : ℕ),
      Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o n → tamanho f ≤ 3 * n) ∧
    Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f)
      (some (codificaSaida (decideSAT f)))
      (400 * ((codificaSoFormula f).length + 1) ^ 3 * (tamanho f + 1) ^ 3)) := by
  refine ⟨fun o n h => a_maior_sombra_cota_os_passos f o n h, ?_⟩
  have h := a_saida f
  rw [AMaquinaDasMortesDecide.a_ponte] at h
  obtain ⟨h⟩ := h
  exact ⟨AMaquinaDasMortesDecide.saida_mono h (tempo_poli _ _)⟩

/-! ## A casa dos pombos, em passos -/

theorem o_buraco_cabe_no_comprimento (b : ℕ) :
    b ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
  rcases Nat.eq_zero_or_pos b with h | h
  · omega
  · have hf := (indices (aEntradaDosPombos b)).1
    have h1 : aLetraDoOutro b 0 0 < (codificaSoFormula (aEntradaDosPombos b)).length :=
      hf _ (oParCru_na_entrada b 0 0 h h) (aLetraDoOutro b 0 0, false) (by simp [oParCru])
    have h2 := aLetraDoOutro_ge b 0 0
    omega

/-- ★★ **OS PASSOS DOS POMBOS.** Na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, se a
máquina das mortes escreve a saída em `n` passos, então `b^b ≤ 3 n`. -/
theorem os_passos_dos_pombos (b : ℕ) (o : Option (List Bool)) (n : ℕ)
    (h : Turing.TM2OutputsInTime mortesTM (codificaSoFormula (aEntradaDosPombos b)) o n) :
    b ^ b ≤ 3 * n :=
  (a_rodada_dos_pombos b).trans
    (a_rodada_cota_os_passos (aEntradaDosPombos b) b (o_buraco_cabe_no_comprimento b) o n h)

/-- ★★ **OS PASSOS PASSAM DE TODA POTÊNCIA.** Para todo expoente `c` há `b` tal que, na casa dos
pombos com `b + 1` pombos e `b` buracos, a máquina das mortes não escreve a saída em `L^c` passos. -/
theorem os_passos_passam_de_toda_potencia (c : ℕ) : ∃ b : ℕ, ∀ (o : Option (List Bool)) (n : ℕ),
    Turing.TM2OutputsInTime mortesTM (codificaSoFormula (aEntradaDosPombos b)) o n →
    (codificaSoFormula (aEntradaDosPombos b)).length ^ c < n := by
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial (c + 2)
  refine ⟨b, fun o n h => ?_⟩
  have hk := a_rodada_cota_os_passos (aEntradaDosPombos b) b (o_buraco_cabe_no_comprimento b) o n h
  have hL2 : 2 ≤ (codificaSoFormula (aEntradaDosPombos b)).length := by
    rw [comprimento_da_entrada]
    omega
  have h4 : 2 ^ 2 ≤ (codificaSoFormula (aEntradaDosPombos b)).length ^ 2 :=
    Nat.pow_le_pow_left hL2 2
  have hpow : (codificaSoFormula (aEntradaDosPombos b)).length ^ (c + 2) =
      (codificaSoFormula (aEntradaDosPombos b)).length ^ c *
        (codificaSoFormula (aEntradaDosPombos b)).length ^ 2 := pow_add _ _ _
  have hmul := Nat.mul_le_mul_left ((codificaSoFormula (aEntradaDosPombos b)).length ^ c) h4
  rw [hpow] at hb
  omega

/-! ## Nenhum polinômio é o relógio -/

/-- Um polinômio de coeficientes naturais fica abaixo de uma potência, para todo `x ≥ 2`. -/
theorem o_polinomio_fica_abaixo_de_uma_potencia (p : Polynomial ℕ) :
    ∃ c : ℕ, ∀ x : ℕ, 2 ≤ x → p.eval x ≤ x ^ c := by
  refine ⟨(∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) + p.natDegree, fun x hx => ?_⟩
  have h1 : p.eval x ≤ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) * x ^ p.natDegree := by
    rw [Polynomial.eval_eq_sum_range, Finset.sum_mul]
    refine Finset.sum_le_sum (fun i hi => ?_)
    have hi' : i ≤ p.natDegree := by
      have := Finset.mem_range.mp hi
      omega
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by omega) hi')
  have h2 : (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) ≤
      x ^ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) :=
    (Nat.le_of_lt Nat.lt_two_pow_self).trans (Nat.pow_le_pow_left hx _)
  calc p.eval x ≤ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) * x ^ p.natDegree := h1
    _ ≤ x ^ (∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) * x ^ p.natDegree :=
        Nat.mul_le_mul_right _ h2
    _ = x ^ ((∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i) + p.natDegree) :=
        (pow_add _ _ _).symm

/-- ★★★ **NENHUM POLINÔMIO É RELÓGIO DA MÁQUINA DAS MORTES.** Não há polinômio `p` tal que, em toda
fórmula, a máquina escreva alguma saída em `p(L)` passos. -/
theorem nenhum_polinomio_e_relogio_da_maquina_das_mortes (p : Polynomial ℕ) :
    ¬ ∀ f : List (List (ℕ × Bool)), ∃ o : Option (List Bool),
      Nonempty (Turing.TM2OutputsInTime mortesTM (codificaSoFormula f) o
        (p.eval (codificaSoFormula f).length)) := by
  intro hp
  obtain ⟨c, hc⟩ := o_polinomio_fica_abaixo_de_uma_potencia p
  obtain ⟨b, hb⟩ := os_passos_passam_de_toda_potencia c
  obtain ⟨o, ⟨h⟩⟩ := hp (aEntradaDosPombos b)
  have h1 := hb o _ h
  have h2 := hc (codificaSoFormula (aEntradaDosPombos b)).length
    (by rw [comprimento_da_entrada]; omega)
  exact absurd h1 (Nat.not_lt.mpr h2)

/-- ★★★ **A MÁQUINA DAS MORTES NÃO TESTEMUNHA A FRONTEIRA.** Nenhum habitante do tipo de `AFronteira`
é a máquina das mortes com os alfabetos idênticos. -/
theorem a_maquina_das_mortes_nao_testemunha_a_fronteira
    (T : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    T.toTM2ComputableAux ≠ ⟨mortesTM, Equiv.refl Simbolo, Equiv.refl Bool⟩ := by
  obtain ⟨⟨tm, ia, oa⟩, time, out⟩ := T
  intro hT
  have hT' : (⟨tm, ia, oa⟩ : Turing.TM2ComputableAux Simbolo Bool) =
      ⟨mortesTM, Equiv.refl Simbolo, Equiv.refl Bool⟩ := hT
  cases hT'
  refine nenhum_polinomio_e_relogio_da_maquina_das_mortes time
    (fun f => ⟨some (codificaSaida (decideSAT f)), ⟨?_⟩⟩)
  have h := out f
  change Turing.TM2OutputsInTime mortesTM (List.map id (codificaSoFormula f))
    (some (List.map id (codificaSaida (decideSAT f)))) _ at h
  rw [List.map_id, List.map_id] at h
  exact h

/-! ## Quem guarda a sombra, em toda máquina de fita -/

/-- ★★★ **QUEM GUARDA A SOMBRA DOS POMBOS PASSA DE TODO POLINÔMIO.** Para toda máquina de fita `M` e
todo polinômio `p` há `b` tal que, na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, de
comprimento `L`: de uma configuração com no máximo `L` células na fita, somando todas as pilhas, `M`
não chega em `p(L)` passos a uma configuração com ao menos tantas células quantos são os vetores da
rodada `b` da máquina das mortes. O crescimento da fita é `Pair418.tape_growth`. -/
theorem quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio (M : Turing.FinTM2)
    (p : Polynomial ℕ) : ∃ b : ℕ, ∀ (i : ℕ) (c d : M.Cfg),
      Pair418.cells M c ≤ (codificaSoFormula (aEntradaDosPombos b)).length →
      (Pair418.outer M)^[i] (some c) = some d →
      (rodada^[b] (inicial (codificaSoFormula (aEntradaDosPombos b)).length
        (aEntradaDosPombos b))).length ≤ Pair418.cells M d →
      p.eval (codificaSoFormula (aEntradaDosPombos b)).length < i := by
  obtain ⟨e, he⟩ := o_polinomio_fica_abaixo_de_uma_potencia
    (Polynomial.X + p * Polynomial.C (Pair418.rate M))
  obtain ⟨b, hb⟩ := a_maior_rodada_nao_e_polinomial e
  refine ⟨b, fun i c d hinit hsteps hsize => ?_⟩
  have h1 := Pair418.tape_growth M i c d hsteps
  have h2 := he (codificaSoFormula (aEntradaDosPombos b)).length
    (by rw [comprimento_da_entrada]; omega)
  rw [Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_mul, Polynomial.eval_C] at h2
  by_contra hlow
  have h3 := Nat.mul_le_mul_right (Pair418.rate M) (Nat.le_of_not_lt hlow)
  omega

/-- No começo, a fita guarda só a entrada. -/
theorem a_fita_comeca_com_a_entrada (M : Turing.FinTM2) (w : List (M.Γ M.k₀)) :
    Pair418.cells M (Turing.initList M w) = w.length := by
  unfold Pair418.cells
  rw [Finset.sum_eq_single M.k₀]
  · simp [Turing.initList]
  · intro j _ hj
    simp [Turing.initList, hj]
  · intro h
    exact absurd (Finset.mem_univ _) h

/-- ★★★ **QUEM HABITA A FRONTEIRA NÃO GUARDA A SOMBRA.** Para todo habitante `T` do tipo de
`AFronteira` há `b` tal que, na casa dos pombos verdadeira com `b + 1` pombos e `b` buracos, nenhuma
configuração da corrida de `T` tem na fita, somando todas as pilhas, tantas células quantos são os
vetores da rodada `b` da máquina das mortes. -/
theorem quem_habita_a_fronteira_nao_guarda_a_sombra
    (T : Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT) :
    ∃ b : ℕ, ∀ (t : ℕ) (x : T.tm.Cfg),
      (oPasso T.tm)^[t] (some (Turing.initList T.tm
        (List.map T.inputAlphabet.invFun (codificaSoFormula (aEntradaDosPombos b))))) = some x →
      Pair418.cells T.tm x < (rodada^[b] (inicial (codificaSoFormula (aEntradaDosPombos b)).length
        (aEntradaDosPombos b))).length := by
  obtain ⟨b, hb⟩ := quem_guarda_a_sombra_dos_pombos_passa_de_todo_polinomio T.tm T.time
  refine ⟨b, fun t x hx => ?_⟩
  by_contra hge
  have htn := a_corrida_cabe_no_relogio T.tm _ _ _ (T.outputsFun (aEntradaDosPombos b)) hx
  have hlt := hb t _ x (by rw [a_fita_comeca_com_a_entrada]; simp) hx (Nat.le_of_not_lt hge)
  exact Nat.lt_irrefl _ (lt_of_lt_of_le hlt htn)

end PassosDasMortes418

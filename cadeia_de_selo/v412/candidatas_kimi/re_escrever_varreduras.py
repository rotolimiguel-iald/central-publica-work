from pathlib import Path

p = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\OLacoDasClausulas.lean")
t = p.read_text(encoding="utf8")
head, sep, _ = t.partition("/-! ## As varreduras da cláusula -/")
assert sep, "marca não achada"

tail = sep + """-}

/-- ★ A VARREDURA SEM ACERTO: nenhum literal da cláusula serve — a máquina para com `false` na saída (a
cláusula morreu, e com ela a fórmula). -/
def varredura_falha_total (v : Estado) (E : List Simbolo) (C : List (ℕ × Bool)) (rest : List Simbolo)
    (hnenhum : ∀ p ∈ C, testLiteral E p = false) (hC : C ≠ []) :
    EvalsToInTime aMaquinaTM2.step
      (cfg .lerLiteral v E (C.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) [] [] [])
      (some (Turing.haltList aMaquinaTM2 [false]))
      ((C.map fun p => custoLiteral p.1).sum + rest.length + E.length + 5) := by
  induction C generalizing v with
  | nil => exact absurd rfl hC
  | cons l C' ih =>
    obtain ⟨i, b⟩ := l
    have hne : E[i]? ≠ esperado b := by
      have h0 := hnenhum (i, b) (List.mem_cons_self)
      simp only [testLiteral, decide_eq_false_iff_not] at h0
      exact h0
    have hn' : ∀ p ∈ C', testLiteral E p = false := fun p hp => hnenhum p (List.mem_cons_of_mem _ hp)
    rw [List.flatMap_cons, show (codificaLiteral (i, b) ++ C'.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)
        = codificaLiteral (i, b) ++ (C'.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) from by
        simp [List.append_assoc]]
    by_cases hi : i ≤ E.length
    · have hc := ciclo_literal_falha v i b (C'.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) E
        (proximo_nao_tick C' rest) hi hne
      cases C' with
      | nil =>
        simp only [List.flatMap_nil, List.nil_append] at hc
        have hfim := passo_proximoLiteralCheck_fimC ((E.take i).head?, true, false) E rest [] [] []
        have hp := a_parada ((E.take i).head?, false, false) E (Simbolo.fimC :: rest)
        refine custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc
          (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hfim) hp)) ?_
        simp [custoLiteral, List.map_cons, List.sum_cons, List.map_nil, List.sum_nil, List.length_cons,
          List.length_nil]
        omega
      | cons l' C''' =>
        obtain ⟨i', b'⟩ := l'
        have hforma : ((i', b') :: C''').flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest
            = (if b' then Simbolo.litT else Simbolo.litF) :: (List.replicate i' Simbolo.tick
              ++ (C'''.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)) := by
          simp [List.flatMap_cons, a_cabeca_e_o_marcador, List.append_assoc]
        have hc' := evals_congr (algum_inj (ponte_cfg hforma)) hc
        have hprox := passo_proximoLiteralCheck_literal ((E.take i).head?, true, false) E
          (if b' then Simbolo.litT else Simbolo.litF)
          (List.replicate i' Simbolo.tick ++ (C'''.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)) [] []
          (by cases b' <;> simp)
        have hih := evals_congr_inicio (algum_inj (ponte_cfg hforma))
          (ih ((E.take i).head?, false, false) hn' (by simp))
        refine custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc'
          (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hprox) hih)) ?_
        · simp [custoLiteral, List.map_cons, List.sum_cons, List.length_cons, List.length_flatMap,
            List.length_append, List.length_singleton]
          omega
    · have hi' : E.length < i := Nat.lt_of_not_le hi
      have hc := ciclo_literal_fora v i b (C'.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) E
        (proximo_nao_tick C' rest) hi'
      cases C' with
      | nil =>
        simp only [List.flatMap_nil, List.nil_append] at hc
        have hfim := passo_proximoLiteralCheck_fimC (E.head?, true, false) E rest [] [] []
        have hp := a_parada (E.head?, false, false) E (Simbolo.fimC :: rest)
        refine custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc
          (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hfim) hp)) ?_
        · simp [custoLiteral, List.map_cons, List.sum_cons, List.map_nil, List.sum_nil, List.length_cons,
            List.length_nil]
          omega
      | cons l' C''' =>
        obtain ⟨i', b'⟩ := l'
        have hforma : ((i', b') :: C''').flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest
            = (if b' then Simbolo.litT else Simbolo.litF) :: (List.replicate i' Simbolo.tick
              ++ (C'''.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)) := by
          simp [List.flatMap_cons, a_cabeca_e_o_marcador, List.append_assoc]
        have hc' := evals_congr (algum_inj (ponte_cfg hforma)) hc
        have hprox := passo_proximoLiteralCheck_literal (E.head?, true, false) E
          (if b' then Simbolo.litT else Simbolo.litF)
          (List.replicate i' Simbolo.tick ++ (C'''.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)) [] []
          (by cases b' <;> simp)
        have hih := evals_congr_inicio (algum_inj (ponte_cfg hforma))
          (ih (E.head?, false, false) hn' (by simp))
        refine custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc'
          (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hprox) hih)) ?_
        · simp [custoLiteral, List.map_cons, List.sum_cons, List.length_cons, List.length_flatMap,
            List.length_append, List.length_singleton]
          omega

/-- ★ A VARREDURA COM ACERTO: algum literal serve — a máquina volta a `lerClausula` com o resto da fórmula e a
testemunha intacta. O estado de chegada carrega o lixo do percurso (o registrador), devolvido com a corrida. -/
def varredura_acerto (v : Estado) (E : List Simbolo) (C : List (ℕ × Bool)) (rest : List Simbolo)
    (hsucesso : C.any (testLiteral E) = true) (hC : C ≠ []) :
    Σ' (junk : Estado), EvalsToInTime aMaquinaTM2.step
      (cfg .lerLiteral v E (C.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) [] [] [])
      (some (cfg .lerClausula junk E rest [] [] []))
      ((C.map fun p => custoLiteral p.1).sum + (C.flatMap codificaLiteral).length + 2) := by
  induction C generalizing v with
  | nil => exact absurd rfl hC
  | cons l C' ih =>
    obtain ⟨i, b⟩ := l
    rw [List.flatMap_cons, show (codificaLiteral (i, b) ++ C'.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)
        = codificaLiteral (i, b) ++ (C'.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) from by
        simp [List.append_assoc]]
    by_cases h0 : testLiteral E (i, b) = true
    · have hbit : E[i]? = esperado b := by
        simp only [testLiteral, decide_eq_true_eq] at h0; exact h0
      have h1 := ciclo_literal_satisfeito v i b (C'.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) E
        (proximo_nao_tick C' rest) hbit
      have h2 := fase_saltarResto ((E.take i).head?, true, true) E rest [] [] [] (C'.flatMap codificaLiteral)
        (fimC_nao_esta_nos_literais C')
      refine ⟨((E.take i).head?, true, true), custo_mono (EvalsToInTime.trans _ _ _ _ _ _ h1 h2) ?_⟩
      simp [custoLiteral]
      omega
    · have hne : E[i]? ≠ esperado b := by
        simp only [testLiteral] at h0
        have h0f : decide (E[i]? = esperado b) = false := by
          cases hD : decide (E[i]? = esperado b) with
          | false => rfl
          | true => exact absurd hD h0
        exact (decide_eq_false_iff_not).mp h0f
      have hs' : C'.any (testLiteral E) = true := by
        simp only [List.any_cons, h0, Bool.false_or] at hsucesso
        exact hsucesso
      by_cases hi : i ≤ E.length
      · have hc := ciclo_literal_falha v i b (C'.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) E
          (proximo_nao_tick C' rest) hi hne
        cases C' with
        | nil => simp [List.any_nil] at hs'
        | cons l' C''' =>
          obtain ⟨i', b'⟩ := l'
          have hforma : ((i', b') :: C''').flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest
              = (if b' then Simbolo.litT else Simbolo.litF) :: (List.replicate i' Simbolo.tick
                ++ (C'''.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)) := by
            simp [List.flatMap_cons, a_cabeca_e_o_marcador, List.append_assoc]
          have hc' := evals_congr (algum_inj (ponte_cfg hforma)) hc
          have hprox := passo_proximoLiteralCheck_literal ((E.take i).head?, true, false) E
            (if b' then Simbolo.litT else Simbolo.litF)
            (List.replicate i' Simbolo.tick ++ (C'''.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)) [] []
            (by cases b' <;> simp)
          have hih := evals_congr_inicio (algum_inj (ponte_cfg hforma))
            (ih ((E.take i).head?, false, false) hs' (by simp))
          obtain ⟨junk, hjunk⟩ := hih
          refine ⟨junk, custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc'
            (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hprox) hjunk)) ?_⟩
          simp [custoLiteral, List.map_cons, List.sum_cons, List.length_cons, List.length_flatMap,
            List.length_append, List.length_singleton]
          omega
      · have hi' : E.length < i := Nat.lt_of_not_le hi
        have hc := ciclo_literal_fora v i b (C'.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest) E
          (proximo_nao_tick C' rest) hi'
        cases C' with
        | nil => simp [List.any_nil] at hs'
        | cons l' C''' =>
          obtain ⟨i', b'⟩ := l'
          have hforma : ((i', b') :: C''').flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest
              = (if b' then Simbolo.litT else Simbolo.litF) :: (List.replicate i' Simbolo.tick
                ++ (C'''.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)) := by
            simp [List.flatMap_cons, a_cabeca_e_o_marcador, List.append_assoc]
          have hc' := evals_congr (algum_inj (ponte_cfg hforma)) hc
          have hprox := passo_proximoLiteralCheck_literal (E.head?, true, false) E
            (if b' then Simbolo.litT else Simbolo.litF)
            (List.replicate i' Simbolo.tick ++ (C'''.flatMap codificaLiteral ++ [Simbolo.fimC] ++ rest)) [] []
            (by cases b' <;> simp)
          have hih := evals_congr_inicio (algum_inj (ponte_cfg hforma))
            (ih (E.head?, false, false) hs' (by simp))
          obtain ⟨junk, hjunk⟩ := hih
          refine ⟨junk, custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc'
            (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hprox) hjunk)) ?_⟩
          simp [custoLiteral, List.map_cons, List.sum_cons, List.length_cons, List.length_flatMap,
            List.length_append, List.length_singleton]
          omega

end TGLExt.OLacoDasClausulas

#print axioms TGLExt.OLacoDasClausulas.varredura_falha_total
#print axioms TGLExt.OLacoDasClausulas.varredura_acerto
"""
p.write_text(head + tail, encoding="utf8")
print("reescrito ok")

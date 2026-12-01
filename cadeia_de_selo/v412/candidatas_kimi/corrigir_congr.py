import io

p = "OLacoDasClausulas.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. sem-acerto, falha (indent 8, hn', E.take)
("""        have hih := evals_congr_inicio (algum_inj (ponte_cfg hforma))
          (ih ((E.take i).head?, false, false) hn' (by simp))""",
"""        have hih := evals_congr_inicio (ponte_cfg hforma)
          (ih ((E.take i).head?, false, false) hn' (by simp))"""),
# 2. sem-acerto, fora (indent 8, hn', E.head?)
("""        have hih := evals_congr_inicio (algum_inj (ponte_cfg hforma))
          (ih (E.head?, false, false) hn' (by simp))""",
"""        have hih := evals_congr_inicio (ponte_cfg hforma)
          (ih (E.head?, false, false) hn' (by simp))"""),
# 3. com-acerto, falha (indent 10, hs', E.take)
("""          have hih := evals_congr_inicio (algum_inj (ponte_cfg hforma))
            (ih ((E.take i).head?, false, false) hs' (by simp))
          obtain ⟨junk, hjunk⟩ := hih
          refine ⟨junk, custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc'
            (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hprox) hjunk)) ?_⟩""",
"""          obtain ⟨junk, hjunk⟩ := ih ((E.take i).head?, false, false) hs' (by simp)
          have hjunk' := evals_congr_inicio (ponte_cfg hforma) hjunk
          refine ⟨junk, custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc'
            (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hprox) hjunk')) ?_⟩"""),
# 4. com-acerto, fora (indent 10, hs', E.head?)
("""          have hih := evals_congr_inicio (algum_inj (ponte_cfg hforma))
            (ih (E.head?, false, false) hs' (by simp))
          obtain ⟨junk, hjunk⟩ := hih
          refine ⟨junk, custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc'
            (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hprox) hjunk)) ?_⟩""",
"""          obtain ⟨junk, hjunk⟩ := ih (E.head?, false, false) hs' (by simp)
          have hjunk' := evals_congr_inicio (ponte_cfg hforma) hjunk
          refine ⟨junk, custo_mono (EvalsToInTime.trans _ _ _ _ _ _ hc'
            (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico hprox) hjunk')) ?_⟩"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"site {i}: {n} ocorrencia(s)")
    assert n == 1, f"site {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

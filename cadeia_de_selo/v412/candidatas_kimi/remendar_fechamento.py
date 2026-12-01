import io

p = "OLacoDasClausulas.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# A. clausula_converte: ih em forma expandida antes do simp
("""  | cons l ls ih =>
    simp only [clausulaSatNaFita, List.any_cons]
    rw [teste_literal_converte bits l, ih]

/-- ★★ **A RESPOSTA DA MÁQUINA É A VERIFICAÇÃO DA FITA.** -/""",
"""  | cons l ls ih =>
    have ih' : ls.any (testLiteral (codificaBits bits))
        = ls.any (fun p => bits[p.1]? == some p.2) := ih
    simp only [clausulaSatNaFita, List.any_cons]
    rw [teste_literal_converte bits l, ih']

/-- ★★ **A RESPOSTA DA MÁQUINA É A VERIFICAÇÃO DA FITA.** -/"""),
# B. a_resposta_e_a_verificacao: rw primeiro, rfl explicito
("""  | cons C Cs ih =>
    simp only [verificaNaFita, List.all_cons]
    rw [clausula_converte bits C, ih]""",
"""  | cons C Cs ih =>
    rw [List.all_cons, clausula_converte bits C, ih]
    rfl"""),
# C. soma_custoLiteral: rw da estrutura e do ih ANTES do simp
("""  | cons l ls ih =>
    obtain ⟨i, b⟩ := l
    simp [custoLiteral, List.map_cons, List.sum_cons, List.length_cons, ih]
    omega""",
"""  | cons l ls ih =>
    obtain ⟨i, b⟩ := l
    rw [List.map_cons, List.sum_cons, ih]
    simp [custoLiteral, List.map_cons, List.sum_cons, List.length_cons]
    omega"""),
# D. comprimento_da_clausula: idem
("""  | cons l ls ih =>
    obtain ⟨i, b⟩ := l
    simp [List.flatMap_cons, List.length_append, codificaLiteral, List.length_replicate, List.map_cons,
      List.sum_cons, List.length_cons, ih]
    omega""",
"""  | cons l ls ih =>
    obtain ⟨i, b⟩ := l
    rw [List.flatMap_cons, List.length_append, ih]
    simp [codificaLiteral, List.length_replicate, List.map_cons, List.sum_cons, List.length_cons]
    omega"""),
# E. o caso de acerto do laço: destruir o Sigma antes do congr
("""      · have hrun0 := evals_congr_inicio hstart.symm (varredura_acerto (v.1, false, v.2.2) E ((i, b) :: C'')
          (Cs'.flatMap codificaClausula ++ [Simbolo.fimF]) hsat (by simp))
        obtain ⟨junk, hrun⟩ := hrun0""",
"""      · obtain ⟨junk, hrun0⟩ := varredura_acerto (v.1, false, v.2.2) E ((i, b) :: C'')
          (Cs'.flatMap codificaClausula ++ [Simbolo.fimF]) hsat (by simp)
        have hrun := evals_congr_inicio hstart.symm hrun0"""),
# F. a_simulacao_completa: rfl explicito apos o rw
("""    rw [a_resposta_e_a_verificacao]
  · have hLf""",
"""    rw [a_resposta_e_a_verificacao]
    rfl
  · have hLf"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

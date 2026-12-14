<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 121 of 138 · parte 121 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_120.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_122.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.Trinity` · v413 · 159 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Trinity.lean)

> # TRINITY: A INCLINAÇÃO DO NOME — O SIM, O EMPURRÃO E A FRONTEIRA
>
> ## A leitura [INPUT/ONTO]
>
> O zero absoluto empurra a solução para a projeção do lado oposto; ou diz sim, ou é a morte no zero absoluto; o sistema
> inclina. O termo de partida é a tensão (`APropostaDaTensao.a_proposta_nasce_da_escolha_do_nome`): a fórmula tem
> solução se, e só se, um dos dois valores do Nome deixa um resto com solução.
>
> ## O nome [INPUT]
>
> A pedra Trinity refere-se à fronteira dos três literais. O termo que a pedra dá a essa leitura: a inclinação só para na
> fronteira, e na fronteira todo lado vivo corta uma cláusula de três literais ou mais; um literal cai e os outros esperam
> (`a_inclinacao_para_so_na_fronteira`, `na_fronteira_todo_lado_corta_uma_de_tres`).
>
> ## A terceira lei [INPUT/ONTO]
>
> Atravessar a fronteira sem pagar o Nome é violar a terceira lei de Nernst, porque a única solução é o zero absoluto. O
> termo que a pedra dá a essa leitura, na máquina da teoria (o fator 1 − β): a solução é o custo zero
> (`AContagemEACarga.sat_e_existir_custo_zero`); em passos finitos o zero absoluto não se alcança
> (`o_zero_absoluto_nao_se_alcanca`); e a leitura só acerta depois de pagar a carga, ln 2 por Nome, de modo exato no patamar
> plano (`no_patamar_plano_a_carga_e_exata`). O preço em estados da máquina nua, 2 por Nome, é a exponencial dessa carga
> (`o_preco_em_estados_e_a_exponencial_da_carga`).
>
> ## A tipagem
>
> * **A projeção:** fixar o valor do Nome é o resto da tensão (`fixa`, sobre `restringe`).
> * **A morte no zero absoluto:** a cláusula vazia (`morta`).
> * **A unidade força o lado:** uma cláusula de um só literal fixa o Nome (`propaga`).
> * **O empurrão:** se fixar o literal `l` e propagar dá a morte, só o lado oposto pode viver.
> * **O compromisso:** se fixar `l` e propagar não corta nenhuma cláusula ao meio (só restam cláusulas originais), o lado `l`
>   é seguro.
> * **A inclinação:** propagar; morrer ou dizer sim; senão empurrar ou se comprometer; senão ficar na fronteira (`inclina`).
>
> ## O que a pedra prova (só o trio; zero sorry)
>
> 1. `a_inclinacao_nao_erra`: quando a inclinação diz sim, há solução; quando diz não, não há.
> 2. `em_horn_o_sistema_sempre_inclina`, `em_horn_a_inclinacao_decide`: em toda fórmula de Horn (a classe `IsHorn` da casa)
>    a inclinação diz sim ou morre na primeira volta; nunca fica na fronteira.
> 3. `todo_lado_morre_ou_nao_corta`, `em_dois_literais_o_sistema_sempre_inclina`, `em_dois_literais_a_inclinacao_decide`:
>    numa fórmula em que toda cláusula tem dois literais, todo lado, depois de propagado, ou morre logo ou não corta
>    nenhuma cláusula ao meio; por isso a inclinação decide toda fórmula de dois literais. É o resultado de Even–Itai–Shamir
>    (1976) [KNOWN], aqui provado para este procedimento.
> 4. `o_custo_da_inclinacao`: no máximo (T+1)³ fixações, com T o tamanho da fórmula (letras mais terminadores).
> 5. `oito_sem_solucao`, `oito_fica_na_fronteira`: a fórmula das oito cláusulas de três literais sobre três Nomes não tem
>    solução, e a inclinação fi …

**inductive** `TGLExt.Trinity.Veredito`

> [DEF] Os três vereditos: diz sim, morre (não), fica na fronteira (indeciso).

```lean
inductive Veredito
  | sim
  | nao
  | indeciso
  deriving DecidableEq, Repr
```

**def** `TGLExt.Trinity.fixa`

> [DEF] A projeção: fixar o literal `l` (o valor `l.pos` do Nome `l.var`) é o resto da tensão.

```lean
def fixa (φ : CNF n) (l : Literal n) : CNF n := restringe φ l.var l.pos
```

**def** `TGLExt.Trinity.oposto`

> [DEF] O lado oposto.

```lean
def oposto (l : Literal n) : Literal n := ⟨l.var, !l.pos⟩
```

**def** `TGLExt.Trinity.vazia`

> [DEF] A cláusula vazia.

```lean
def vazia : Clausula n → Bool
  | [] => true
  | _ :: _ => false
```

**def** `TGLExt.Trinity.morta`

> [DEF] A MORTE NO ZERO ABSOLUTO: a fórmula tem uma cláusula vazia.

```lean
def morta (φ : CNF n) : Bool := φ.any vazia
```

**def** `TGLExt.Trinity.tamanho`

> [DEF] O tamanho: os literais mais um terminador por cláusula.

```lean
def tamanho (φ : CNF n) : ℕ := (φ.map fun C => C.length + 1).sum
```

**theorem** `TGLExt.Trinity.tamanho_cons` (proof elided · prova elidida)

```lean
theorem tamanho_cons (C : Clausula n) (φ : CNF n) : tamanho (C :: φ) = C.length + 1 + tamanho φ := …
```

**theorem** `TGLExt.Trinity.tamanho_zero` (proof elided · prova elidida)

```lean
theorem tamanho_zero {φ : CNF n} (h : tamanho φ = 0) : φ = [] := …
```

**theorem** `TGLExt.Trinity.a_morte_e_o_nao` (proof elided · prova elidida)

> ★ A MORTE NO ZERO ABSOLUTO É O NÃO: fórmula com cláusula vazia não tem solução.

```lean
theorem a_morte_e_o_nao {φ : CNF n} (h : morta φ = true) : ¬ SAT φ := …
```

**theorem** `TGLExt.Trinity.restringe_cons` (proof elided · prova elidida)

> O resto da tensão, cláusula a cláusula.

```lean
theorem restringe_cons (C : Clausula n) (φ : CNF n) (i : Fin n) (b : Bool) :
    restringe (C :: φ) i b =
      if (!C.any fun l => l.var == i && l.pos == b) = true then
        (C.filter fun l => l.var ≠ i) :: restringe φ i b
      else restringe φ i b := …
```

**theorem** `TGLExt.Trinity.tamanho_restringe_le` (proof elided · prova elidida)

> Fixar um Nome nunca aumenta o tamanho.

```lean
theorem tamanho_restringe_le (φ : CNF n) (i : Fin n) (b : Bool) : tamanho (restringe φ i b) ≤ tamanho φ := …
```

**theorem** `TGLExt.Trinity.filtra_encurta` (proof elided · prova elidida)

> Tirar de uma cláusula os literais de um Nome que ela tem encurta a cláusula.

```lean
theorem filtra_encurta : ∀ (C : Clausula n) (i : Fin n), (∃ m ∈ C, m.var = i) →
    (C.filter fun l => l.var ≠ i).length < C.length
  | [], _, ⟨_, hm, _⟩ => by simp at hm
  | a :: C, i, ⟨m, hm, hmi⟩ => by
    rw [List.filter_cons]
    by_cases ha : a.var = i
    · rw [if_neg (by simp [ha])]
      have := …
```

**theorem** `TGLExt.Trinity.tamanho_restringe_lt` (proof elided · prova elidida)

> Fixar um Nome que aparece na fórmula diminui o tamanho.

```lean
theorem tamanho_restringe_lt : ∀ (φ : CNF n) (i : Fin n) (b : Bool), (∃ C ∈ φ, ∃ m ∈ C, m.var = i) →
    tamanho (restringe φ i b) < tamanho φ
  | [], _, _, ⟨_, hC, _⟩ => by simp at hC
  | C :: φ, i, b, ⟨D, hD, m, hm, hmi⟩ => by
    rw [restringe_cons]
    rcases List.mem_cons.mp hD with hDC | hD'
    · rw [hDC] at hm
      have hle := …
```

**theorem** `TGLExt.Trinity.tamanho_fixa_le` (proof elided · prova elidida)

```lean
theorem tamanho_fixa_le (φ : CNF n) (l : Literal n) : tamanho (fixa φ l) ≤ tamanho φ := …
```

**def** `TGLExt.Trinity.unitario`

> [DEF] O literal de uma cláusula unitária.

```lean
def unitario : Clausula n → Option (Literal n)
  | [] => none
  | [l] => some l
  | _ :: _ :: _ => none
```

**def** `TGLExt.Trinity.unidade`

> [DEF] A primeira cláusula unitária da fórmula, se há.

```lean
def unidade : CNF n → Option (Literal n)
  | [] => none
  | C :: φ =>
    match unitario C with
    | some l => some l
    | none => unidade φ
```

**theorem** `TGLExt.Trinity.unitario_some`

```lean
theorem unitario_some : ∀ {C : Clausula n} {l : Literal n}, unitario C = some l → C = [l]
  | [], _, h => by simp [unitario] at h
  | [m], l, h => by
    simp only [unitario, Option.some.injEq] at h
    rw [h]
  | _ :: _ :: _, _, h => by simp [unitario] at h
```

**theorem** `TGLExt.Trinity.unidade_some`

```lean
theorem unidade_some : ∀ {φ : CNF n} {l : Literal n}, unidade φ = some l → [l] ∈ φ
  | [], _, h => by simp [unidade] at h
  | C :: φ, l, h => by
    simp only [unidade] at h
    cases hu : unitario C with
    | none =>
      simp only [hu] at h
      exact List.mem_cons_of_mem _ (unidade_some h)
    | some m =>
      simp only [hu, Option.some.injEq] at h
      rw [unitario_some hu, h]
      exact List.mem_cons_self
```

**theorem** `TGLExt.Trinity.unidade_none`

```lean
theorem unidade_none : ∀ {φ : CNF n}, unidade φ = none → ∀ C ∈ φ, unitario C = none
  | [], _, _, hC => by simp at hC
  | D :: φ, h, C, hC => by
    simp only [unidade] at h
    cases hu : unitario D with
    | some m => simp [hu] at h
    | none =>
      simp only [hu] at h
      rcases List.mem_cons.mp hC with hCD | hC'
      · rw [hCD]
        exact hu
      · exact unidade_none h C hC'
```

**theorem** `TGLExt.Trinity.vazia_no_resto` (proof elided · prova elidida)

> Com a cláusula unitária [⟨i, p⟩], o lado oposto deixa a cláusula vazia: a morte.

```lean
theorem vazia_no_resto (φ : CNF n) (i : Fin n) (p : Bool) (h : [(⟨i, p⟩ : Literal n)] ∈ φ) :
    ([] : Clausula n) ∈ restringe φ i (!p) := …
```

**theorem** `TGLExt.Trinity.a_unidade_forca_o_lado` (proof elided · prova elidida)

> ★ A UNIDADE FORÇA O LADO: com a cláusula unitária [l], ter solução é ter solução na projeção de l.

```lean
theorem a_unidade_forca_o_lado {φ : CNF n} {l : Literal n} (h : [l] ∈ φ) : SAT φ ↔ SAT (fixa φ l) := …
```

**def** `TGLExt.Trinity.propaga`

> [DEF] A PROPAGAÇÃO: enquanto não há morte, a unidade força o lado.

```lean
def propaga : ℕ → CNF n → CNF n
  | 0, φ => φ
  | k + 1, φ =>
    if morta φ = true then φ
    else match unidade φ with
      | some l => propaga k (fixa φ l)
      | none => φ
```

**theorem** `TGLExt.Trinity.a_propagacao_preserva`

> ★ A PROPAGAÇÃO PRESERVA: propagar não cria nem destrói solução.

```lean
theorem a_propagacao_preserva : ∀ (k : ℕ) (φ : CNF n), SAT (propaga k φ) ↔ SAT φ
  | 0, _ => Iff.rfl
  | k + 1, φ => by
    simp only [propaga]
    split
    · exact Iff.rfl
    · split
      · next l hl =>
        rw [a_propagacao_preserva k (fixa φ l)]
        exact (a_unidade_forca_o_lado (unidade_some hl)).symm
      · exact Iff.rfl
```

**theorem** `TGLExt.Trinity.a_unidade_remove` (proof elided · prova elidida)

```lean
theorem a_unidade_remove (φ : CNF n) {l : Literal n} (h : [l] ∈ φ) : tamanho (fixa φ l) < tamanho φ := …
```

**theorem** `TGLExt.Trinity.a_propagacao_para` (proof elided · prova elidida)

> A propagação com o combustível do tamanho para: morre, ou não resta cláusula unitária.

```lean
theorem a_propagacao_para : ∀ (k : ℕ) (φ : CNF n), tamanho φ ≤ k →
    morta (propaga k φ) = true ∨ unidade (propaga k φ) = none
  | 0, φ, h => by
    have h0 : φ = [] := …
```

**theorem** `TGLExt.Trinity.tamanho_propaga_le`

```lean
theorem tamanho_propaga_le : ∀ (k : ℕ) (φ : CNF n), tamanho (propaga k φ) ≤ tamanho φ
  | 0, _ => le_rfl
  | k + 1, φ => by
    simp only [propaga]
    split
    · exact le_rfl
    · split
      · next l _ => exact le_trans (tamanho_propaga_le k (fixa φ l)) (tamanho_fixa_le φ l)
      · exact le_rfl
```

**def** `TGLExt.Trinity.morreLogo`

> [DEF] O LADO MORRE LOGO: fixar `l` e propagar dá a morte no zero absoluto.

```lean
def morreLogo (ψ : CNF n) (l : Literal n) : Bool := morta (propaga (tamanho ψ) (fixa ψ l))
```

**def** `TGLExt.Trinity.mesmoLiteral`

> [DEF] Dois literais iguais.

```lean
def mesmoLiteral (l m : Literal n) : Bool := l.var == m.var && l.pos == m.pos
```

**def** `TGLExt.Trinity.mesma`

> [DEF] Duas cláusulas iguais, literal a literal.

```lean
def mesma : Clausula n → Clausula n → Bool
  | [], [] => true
  | l :: C, m :: D => mesmoLiteral l m && mesma C D
  | [], _ :: _ => false
  | _ :: _, [] => false
```

**def** `TGLExt.Trinity.contida`

> [DEF] Toda cláusula de `φ'` é uma cláusula de `ψ`: nenhuma foi cortada ao meio.

```lean
def contida (φ' ψ : CNF n) : Bool := φ'.all fun C => ψ.any fun D => mesma C D
```

**inductive** `TGLExt.Trinity.Lance`

> [DEF] O LANCE: empurrar para o lado oposto de `l`, ou comprometer-se com `l`.

```lean
inductive Lance (n : ℕ)
  | empurra (l : Literal n)
  | compromete (l : Literal n)
```

**def** `TGLExt.Trinity.sonda`

> [DEF] A SONDA: percorre os literais; o primeiro cujo lado morre logo dá o empurrão; o primeiro cujo lado não corta
> nenhuma cláusula ao meio dá o compromisso.

```lean
def sonda (ψ : CNF n) : List (Literal n) → Option (Lance n)
  | [] => none
  | l :: ls =>
    let lado := propaga (tamanho ψ) (fixa ψ l)
    if morta lado = true then some (.empurra l)
    else if contida lado ψ = true then some (.compromete l)
    else sonda ψ ls
```

**def** `TGLExt.Trinity.passaTrivial`

> [DEF] O TRIVIAL: tudo falso, ou tudo verdadeiro, satisfaz a fórmula.

```lean
def passaTrivial (φ : CNF n) : Bool :=
  (φ.all fun C => satisfeita C fun _ => false) || (φ.all fun C => satisfeita C fun _ => true)
```

**theorem** `TGLExt.Trinity.literal_ext` (proof elided · prova elidida)

```lean
theorem literal_ext {l m : Literal n} (hv : l.var = m.var) (hp : l.pos = m.pos) : l = m := …
```

**theorem** `TGLExt.Trinity.mesma_eq` (proof elided · prova elidida)

```lean
theorem mesma_eq : ∀ {C D : Clausula n}, mesma C D = true → C = D
  | [], [], _ => rfl
  | l :: C, m :: D, h => by
    simp only [mesma, mesmoLiteral, Bool.and_eq_true, beq_iff_eq] at h
    obtain ⟨⟨hv, hp⟩, hCD⟩ := …
```

**theorem** `TGLExt.Trinity.contida_sat` (proof elided · prova elidida)

```lean
theorem contida_sat {φ' ψ : CNF n} (h : contida φ' ψ = true) (hs : SAT ψ) : SAT φ' := …
```

**theorem** `TGLExt.Trinity.o_trivial_diz_sim` (proof elided · prova elidida)

> ★ O TRIVIAL DIZ SIM.

```lean
theorem o_trivial_diz_sim {φ : CNF n} (h : passaTrivial φ = true) : SAT φ := …
```

**theorem** `TGLExt.Trinity.sonda_empurra`

```lean
theorem sonda_empurra : ∀ {ψ : CNF n} {ls : List (Literal n)} {l : Literal n},
    sonda ψ ls = some (.empurra l) → morreLogo ψ l = true
  | _, [], _, h => by simp [sonda] at h
  | ψ, m :: ls, l, h => by
    simp only [sonda] at h
    split at h
    · next hm =>
      simp only [Option.some.injEq, Lance.empurra.injEq] at h
      rw [← h]
      exact hm
    · split at h
      · simp at h
      · exact sonda_empurra h
```

**theorem** `TGLExt.Trinity.sonda_compromete`

```lean
theorem sonda_compromete : ∀ {ψ : CNF n} {ls : List (Literal n)} {l : Literal n},
    sonda ψ ls = some (.compromete l) → contida (propaga (tamanho ψ) (fixa ψ l)) ψ = true
  | _, [], _, h => by simp [sonda] at h
  | ψ, m :: ls, l, h => by
    simp only [sonda] at h
    split at h
    · simp at h
    · split at h
      · next hc =>
        simp only [Option.some.injEq, Lance.compromete.injEq] at h
        rw [← h]
        exact hc
      · exact sonda_compromete h
```

**theorem** `TGLExt.Trinity.o_zero_empurra_para_o_lado_oposto` (proof elided · prova elidida)

> ★★ O ZERO ABSOLUTO EMPURRA PARA O LADO OPOSTO: se o lado `l` morre logo, ter solução é ter solução no lado
> oposto.

```lean
theorem o_zero_empurra_para_o_lado_oposto {ψ : CNF n} {l : Literal n} (h : morreLogo ψ l = true) :
    SAT ψ ↔ SAT (fixa ψ (oposto l)) := …
```

**theorem** `TGLExt.Trinity.o_lado_que_nao_corta_e_seguro` (proof elided · prova elidida)

> ★ O LADO QUE NÃO CORTA É SEGURO: se fixar `l` e propagar não corta nenhuma cláusula ao meio, ter solução é ter
> solução no lado `l`.

```lean
theorem o_lado_que_nao_corta_e_seguro {ψ : CNF n} {l : Literal n}
    (h : contida (propaga (tamanho ψ) (fixa ψ l)) ψ = true) : SAT ψ ↔ SAT (fixa ψ l) := …
```

**def** `TGLExt.Trinity.inclina`

> [DEF] A INCLINAÇÃO: propagar; morrer ou dizer sim; senão empurrar ou se comprometer; senão ficar na fronteira.

```lean
def inclina : ℕ → CNF n → Veredito
  | 0, _ => .indeciso
  | k + 1, φ =>
    let ψ := propaga (tamanho φ) φ
    if morta ψ = true then .nao
    else if passaTrivial ψ = true then .sim
    else match sonda ψ ψ.flatten with
      | some (.empurra l) => inclina k (fixa ψ (oposto l))
      | some (.compromete l) => inclina k (fixa ψ l)
      | none => .indeciso
```

**def** `TGLExt.Trinity.aInclinacao`

> [DEF] A inclinação com o combustível do tamanho.

```lean
def aInclinacao (φ : CNF n) : Veredito := inclina (tamanho φ + 1) φ
```

**theorem** `TGLExt.Trinity.a_inclinacao_nao_erra` (proof elided · prova elidida)

> ★★★ A INCLINAÇÃO NÃO ERRA: quando diz sim, há solução; quando diz não, não há.

```lean
theorem a_inclinacao_nao_erra : ∀ (k : ℕ) (φ : CNF n),
    (inclina k φ = .sim → SAT φ) ∧ (inclina k φ = .nao → ¬ SAT φ)
  | 0, _ => by simp [inclina]
  | k + 1, φ => by
    have hp := …
```

**theorem** `TGLExt.Trinity.horn_restringe` (proof elided · prova elidida)

> Fixar um Nome preserva a classe de Horn da casa.

```lean
theorem horn_restringe {φ : CNF n} (h : IALD.CompilaHornNaFita.IsHorn φ) (i : Fin n) (b : Bool) :
    IALD.CompilaHornNaFita.IsHorn (restringe φ i b) := …
```

**theorem** `TGLExt.Trinity.horn_propaga`

```lean
theorem horn_propaga : ∀ (k : ℕ) {φ : CNF n}, IALD.CompilaHornNaFita.IsHorn φ →
    IALD.CompilaHornNaFita.IsHorn (propaga k φ)
  | 0, _, h => h
  | k + 1, φ, h => by
    simp only [propaga]
    split
    · exact h
    · split
      · next l _ => exact horn_propaga k (horn_restringe h l.var l.pos)
      · exact h
```

**theorem** `TGLExt.Trinity.tem_negativo` (proof elided · prova elidida)

> Uma cláusula de Horn com dois literais ou mais tem um literal negativo.

```lean
theorem tem_negativo {C : Clausula n} (hC : (Codex.CrossSelectors.names C true).length ≤ 1)
    (h2 : 2 ≤ C.length) : ∃ l ∈ C, l.pos = false := …
```

**theorem** `TGLExt.Trinity.dois_ou_mais`

```lean
theorem dois_ou_mais : ∀ {C : Clausula n}, vazia C = false → unitario C = none → 2 ≤ C.length
  | [], hv, _ => by simp [vazia] at hv
  | [_], _, hu => by simp [unitario] at hu
  | _ :: _ :: _, _, _ => by simp only [List.length_cons]; omega
```

**theorem** `TGLExt.Trinity.morta_falsa` (proof elided · prova elidida)

```lean
theorem morta_falsa {φ : CNF n} (h : morta φ = false) : ∀ C ∈ φ, vazia C = false := …
```

**theorem** `TGLExt.Trinity.horn_no_ponto_fixo_diz_sim` (proof elided · prova elidida)

> No ponto fixo da propagação, uma fórmula de Horn viva passa no trivial (tudo falso).

```lean
theorem horn_no_ponto_fixo_diz_sim {ψ : CNF n} (hh : IALD.CompilaHornNaFita.IsHorn ψ)
    (hm : morta ψ = false) (hu : unidade ψ = none) : passaTrivial ψ = true := …
```

**theorem** `TGLExt.Trinity.em_horn_o_sistema_sempre_inclina` (proof elided · prova elidida)

> ★★★ EM HORN O SISTEMA SEMPRE INCLINA: em toda fórmula de Horn (a classe `IsHorn` da casa) a inclinação diz sim ou
> morre na primeira volta; nunca fica na fronteira.

```lean
theorem em_horn_o_sistema_sempre_inclina {φ : CNF n} (h : IALD.CompilaHornNaFita.IsHorn φ) (k : ℕ) :
    inclina (k + 1) φ ≠ .indeciso := …
```

**theorem** `TGLExt.Trinity.em_horn_a_inclinacao_decide` (proof elided · prova elidida)

> ★★ EM HORN A INCLINAÇÃO DECIDE: diz sim exatamente quando há solução, e diz não exatamente quando não há.

```lean
theorem em_horn_a_inclinacao_decide {φ : CNF n} (h : IALD.CompilaHornNaFita.IsHorn φ) :
    (aInclinacao φ = .sim ↔ SAT φ) ∧ (aInclinacao φ = .nao ↔ ¬ SAT φ) := …
```

**def** `TGLExt.Trinity.DoisLiterais`

> [DEF] As fórmulas de dois literais: toda cláusula tem no máximo dois literais.

```lean
def DoisLiterais (φ : CNF n) : Prop := ∀ C ∈ φ, C.length ≤ 2
```

**theorem** `TGLExt.Trinity.dois_restringe` (proof elided · prova elidida)

> Fixar um Nome preserva os dois literais.

```lean
theorem dois_restringe {φ : CNF n} (h : DoisLiterais φ) (i : Fin n) (b : Bool) : DoisLiterais (restringe φ i b) := …
```

**theorem** `TGLExt.Trinity.dois_propaga`

```lean
theorem dois_propaga : ∀ (k : ℕ) {φ : CNF n}, DoisLiterais φ → DoisLiterais (propaga k φ)
  | 0, _, h => h
  | k + 1, φ, h => by
    simp only [propaga]
    split
    · exact h
    · split
      · next l _ => exact dois_propaga k (dois_restringe h l.var l.pos)
      · exact h
```

**def** `TGLExt.Trinity.Integra`

> [DEF] A INTEGRIDADE: toda cláusula de `φ` é uma cláusula original de `ψ`, ou tem no máximo um literal.

```lean
def Integra (ψ φ : CNF n) : Prop := ∀ C ∈ φ, C ∈ ψ ∨ C.length ≤ 1
```

**theorem** `TGLExt.Trinity.integra_inicio` (proof elided · prova elidida)

```lean
theorem integra_inicio (ψ : CNF n) : Integra ψ ψ := …
```

**theorem** `TGLExt.Trinity.integra_restringe` (proof elided · prova elidida)

> Em dois literais, fixar um Nome preserva a integridade: a cláusula original ou fica inteira, ou cai para um literal.

```lean
theorem integra_restringe {ψ φ : CNF n} (h2 : ∀ C ∈ ψ, C.length = 2) (h : Integra ψ φ) (i : Fin n) (b : Bool) :
    Integra ψ (restringe φ i b) := …
```

**theorem** `TGLExt.Trinity.integra_propaga`

```lean
theorem integra_propaga {ψ : CNF n} (h2 : ∀ C ∈ ψ, C.length = 2) :
    ∀ (k : ℕ) {φ : CNF n}, Integra ψ φ → Integra ψ (propaga k φ)
  | 0, _, h => h
  | k + 1, φ, h => by
    simp only [propaga]
    split
    · exact h
    · split
      · next l _ => exact integra_propaga h2 k (integra_restringe h2 h l.var l.pos)
      · exact h
```

**theorem** `TGLExt.Trinity.mesma_refl`

```lean
theorem mesma_refl : ∀ C : Clausula n, mesma C C = true
  | [] => rfl
  | l :: C => by simp [mesma, mesmoLiteral, mesma_refl C]
```

**theorem** `TGLExt.Trinity.contida_de_inclusao` (proof elided · prova elidida)

```lean
theorem contida_de_inclusao {φ' ψ : CNF n} (h : ∀ C ∈ φ', C ∈ ψ) : contida φ' ψ = true := …
```

**theorem** `TGLExt.Trinity.todo_lado_morre_ou_nao_corta` (proof elided · prova elidida)

> ★★ EM DOIS LITERAIS, TODO LADO MORRE LOGO OU NÃO CORTA NADA (a autarquia): numa fórmula em que toda cláusula tem dois
> literais, fixar qualquer literal e propagar dá a morte, ou deixa só cláusulas originais.

```lean
theorem todo_lado_morre_ou_nao_corta {ψ : CNF n} (h2 : ∀ C ∈ ψ, C.length = 2) (l : Literal n) :
    morta (propaga (tamanho ψ) (fixa ψ l)) = true ∨ contida (propaga (tamanho ψ) (fixa ψ l)) ψ = true := …
```

**theorem** `TGLExt.Trinity.sonda_age` (proof elided · prova elidida)

> A sonda age já no primeiro literal: empurra ou se compromete.

```lean
theorem sonda_age {ψ : CNF n} (h2 : ∀ C ∈ ψ, C.length = 2) (a : Literal n) (ls : List (Literal n)) :
    sonda ψ (a :: ls) = some (.empurra a) ∨ sonda ψ (a :: ls) = some (.compromete a) := …
```

**theorem** `TGLExt.Trinity.primeiro_literal` (proof elided · prova elidida)

> Uma fórmula não vazia de cláusulas de dois literais começa por um literal que aparece nela.

```lean
theorem primeiro_literal : ∀ {ψ : CNF n}, ψ ≠ [] → (∀ C ∈ ψ, C.length = 2) →
    ∃ a ls, ψ.flatten = a :: ls ∧ ∃ C ∈ ψ, a ∈ C
  | [], hne, _ => absurd rfl hne
  | [] :: _, _, h2 => by
    have h0 := …
```

**theorem** `TGLExt.Trinity.em_dois_literais_o_sistema_sempre_inclina` (proof elided · prova elidida)

> ★★★ EM DOIS LITERAIS O SISTEMA SEMPRE INCLINA: com combustível maior que o tamanho, a inclinação de toda fórmula de
> dois literais diz sim ou morre; nunca fica na fronteira.

```lean
theorem em_dois_literais_o_sistema_sempre_inclina : ∀ (k : ℕ) (φ : CNF n), DoisLiterais φ → tamanho φ < k →
    inclina k φ ≠ .indeciso
  | 0, _, _, hk => absurd hk (Nat.not_lt_zero _)
  | k + 1, φ, h, hk => by
    have hpf := …
```

**theorem** `TGLExt.Trinity.a_inclinacao_que_nao_para_decide` (proof elided · prova elidida)

> Quando a inclinação não para na fronteira, ela decide: diz sim exatamente quando há solução.

```lean
theorem a_inclinacao_que_nao_para_decide {k : ℕ} {φ : CNF n} (hd : inclina k φ ≠ .indeciso) :
    (inclina k φ = .sim ↔ SAT φ) ∧ (inclina k φ = .nao ↔ ¬ SAT φ) := …
```

**theorem** `TGLExt.Trinity.em_dois_literais_a_inclinacao_decide` (proof elided · prova elidida)

> ★★ EM DOIS LITERAIS A INCLINAÇÃO DECIDE: diz sim exatamente quando há solução, e diz não exatamente quando não há.

```lean
theorem em_dois_literais_a_inclinacao_decide {φ : CNF n} (h : DoisLiterais φ) :
    (aInclinacao φ = .sim ↔ SAT φ) ∧ (aInclinacao φ = .nao ↔ ¬ SAT φ) := …
```

**def** `TGLExt.Trinity.custoPropaga`

> [DEF] As fixações feitas pela propagação.

```lean
def custoPropaga : ℕ → CNF n → ℕ
  | 0, _ => 0
  | k + 1, φ =>
    if morta φ = true then 0
    else match unidade φ with
      | some l => custoPropaga k (fixa φ l) + 1
      | none => 0
```

**theorem** `TGLExt.Trinity.custoPropaga_le` (proof elided · prova elidida)

```lean
theorem custoPropaga_le : ∀ (k : ℕ) (φ : CNF n), custoPropaga k φ ≤ k
  | 0, _ => le_rfl
  | k + 1, φ => by
    simp only [custoPropaga]
    split
    · omega
    · split
      · next l _ =>
        have := …
```

**def** `TGLExt.Trinity.custoSonda`

> [DEF] As fixações feitas pela sonda (cada literal sondado: uma fixação e a sua propagação).

```lean
def custoSonda (ψ : CNF n) : List (Literal n) → ℕ
  | [] => 0
  | l :: ls =>
    custoPropaga (tamanho ψ) (fixa ψ l) + 1 +
      (if morreLogo ψ l = true then 0
       else if contida (propaga (tamanho ψ) (fixa ψ l)) ψ = true then 0
       else custoSonda ψ ls)
```

**theorem** `TGLExt.Trinity.custoSonda_le` (proof elided · prova elidida)

```lean
theorem custoSonda_le (ψ : CNF n) : ∀ ls : List (Literal n), custoSonda ψ ls ≤ ls.length * (tamanho ψ + 1)
  | [] => by simp [custoSonda]
  | l :: ls => by
    simp only [custoSonda, List.length_cons]
    have h1 := …
```

**def** `TGLExt.Trinity.custoInclina`

> [DEF] As fixações feitas pela inclinação.

```lean
def custoInclina : ℕ → CNF n → ℕ
  | 0, _ => 0
  | k + 1, φ =>
    let ψ := propaga (tamanho φ) φ
    custoPropaga (tamanho φ) φ +
      (if morta ψ = true then 0
       else if passaTrivial ψ = true then 0
       else custoSonda ψ ψ.flatten +
         match sonda ψ ψ.flatten with
         | some (.empurra l) => custoInclina k (fixa ψ (oposto l)) + 1
         | some (.compromete l) => custoInclina k (fixa ψ l) + 1
         | none => 0)
```

**theorem** `TGLExt.Trinity.letras_le_tamanho` (proof elided · prova elidida)

```lean
theorem letras_le_tamanho : ∀ (φ : CNF n), φ.flatten.length ≤ tamanho φ
  | [] => by simp [tamanho]
  | C :: φ => by
    rw [List.flatten_cons, List.length_append, tamanho_cons]
    have := …
```

**theorem** `TGLExt.Trinity.custoInclina_le` (proof elided · prova elidida)

```lean
theorem custoInclina_le : ∀ (k : ℕ) (φ : CNF n), custoInclina k φ ≤ k * (tamanho φ + 1) ^ 2
  | 0, _ => by simp [custoInclina]
  | k + 1, φ => by
    simp only [custoInclina]
    have hP := …
```

**theorem** `TGLExt.Trinity.o_custo_da_inclinacao` (proof elided · prova elidida)

> ★★ O CUSTO DA INCLINAÇÃO: no máximo (T+1)³ fixações, com T o tamanho da fórmula.

```lean
theorem o_custo_da_inclinacao (φ : CNF n) : custoInclina (tamanho φ + 1) φ ≤ (tamanho φ + 1) ^ 3 := …
```

**def** `TGLExt.Trinity.oito`

> [DEF] As oito cláusulas de três literais sobre três Nomes: cada uma exclui uma atribuição.

```lean
def oito : CNF 3 :=
  [[⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩], [⟨0, true⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, true⟩, ⟨1, false⟩, ⟨2, true⟩], [⟨0, true⟩, ⟨1, false⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, true⟩], [⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩], [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩]]
```

**theorem** `TGLExt.Trinity.beq_nao` (proof elided · prova elidida)

```lean
theorem beq_nao (b : Bool) : (b == !b) = false := …
```

**theorem** `TGLExt.Trinity.oito_sem_solucao` (proof elided · prova elidida)

> As oito cláusulas não têm solução: cada atribuição viola a cláusula feita do seu oposto.

```lean
theorem oito_sem_solucao : ¬ SAT oito := …
```

**theorem** `TGLExt.Trinity.oito_fica_na_fronteira` (proof elided · prova elidida)

> ★★ A MORTE DISTANTE É A FRONTEIRA: nas oito cláusulas a inclinação fica indecisa. Nenhum lado morre logo, e todo lado
> corta cláusulas ao meio: a morte existe (`oito_sem_solucao`), mas está longe.

```lean
theorem oito_fica_na_fronteira : aInclinacao oito = .indeciso := …
```

**def** `TGLExt.Trinity.ehEmpurrao`

> [DEF] Sinais da sonda (para os exemplos).

```lean
def ehEmpurrao : Option (Lance n) → Bool
  | some (.empurra _) => true
  | _ => false
```

**def** `TGLExt.Trinity.ehCompromisso`

```lean
def ehCompromisso : Option (Lance n) → Bool
  | some (.compromete _) => true
  | _ => false
```

**def** `TGLExt.Trinity.quatro`

> [DEF] Quatro cláusulas de dois literais sobre dois Nomes.

```lean
def quatro : CNF 2 :=
  [[⟨0, true⟩, ⟨1, true⟩], [⟨0, true⟩, ⟨1, false⟩], [⟨0, false⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]]
```

**theorem** `TGLExt.Trinity.quatro_o_empurrao_diz_nao` (proof elided · prova elidida)

> ★ O EMPURRÃO DIZ NÃO: sem cláusula unitária a propagação não começa; o primeiro lado morre logo, o empurrão leva ao
> oposto, que também morre: a morte no zero absoluto.

```lean
theorem quatro_o_empurrao_diz_nao :
    (unidade quatro).isNone = true ∧ ehEmpurrao (sonda quatro quatro.flatten) = true ∧ aInclinacao quatro = .nao := …
```

**def** `TGLExt.Trinity.oEmpurrao`

> [DEF] Três cláusulas sobre três Nomes, com solução.

```lean
def oEmpurrao : CNF 3 := [[⟨0, false⟩, ⟨2, false⟩], [⟨0, true⟩, ⟨1, true⟩], [⟨0, true⟩, ⟨1, false⟩]]
```

**theorem** `TGLExt.Trinity.o_empurrao_diz_sim` (proof elided · prova elidida)

> ★ O EMPURRÃO DIZ SIM: nem tudo falso nem tudo verdadeiro serve e não há cláusula unitária; o lado x₀ = 0 morre logo e
> o empurrão leva a x₀ = 1, onde há solução.

```lean
theorem o_empurrao_diz_sim :
    (unidade oEmpurrao).isNone = true ∧ passaTrivial oEmpurrao = false ∧
      ehEmpurrao (sonda oEmpurrao oEmpurrao.flatten) = true ∧ aInclinacao oEmpurrao = .sim := …
```

**def** `TGLExt.Trinity.dois`

> [DEF] Duas cláusulas de dois literais sobre dois Nomes, com solução.

```lean
def dois : CNF 2 := [[⟨0, true⟩, ⟨1, true⟩], [⟨0, false⟩, ⟨1, false⟩]]
```

**theorem** `TGLExt.Trinity.dois_o_compromisso_diz_sim` (proof elided · prova elidida)

> ★ O COMPROMISSO DIZ SIM: nenhum lado morre logo; o lado x₀ = 1 não corta nenhuma cláusula ao meio, e o compromisso
> com ele leva à solução.

```lean
theorem dois_o_compromisso_diz_sim :
    (unidade dois).isNone = true ∧ passaTrivial dois = false ∧
      ehCompromisso (sonda dois dois.flatten) = true ∧ aInclinacao dois = .sim := …
```

**def** `TGLExt.Trinity.cadeia`

> [DEF] Uma cadeia de dois literais sobre quatro Nomes, com solução.

```lean
def cadeia : CNF 4 :=
  [[⟨0, false⟩, ⟨1, true⟩], [⟨1, false⟩, ⟨2, true⟩], [⟨2, false⟩, ⟨3, true⟩], [⟨0, true⟩, ⟨3, true⟩],
   [⟨3, false⟩, ⟨0, false⟩]]
```

**theorem** `TGLExt.Trinity.a_cadeia_inclina_e_diz_sim` (proof elided · prova elidida)

> ★ A CADEIA INCLINA E DIZ SIM: nem tudo falso nem tudo verdadeiro serve e não há cláusula unitária; o primeiro lado
> (x₀ = 0), propagado, não corta nenhuma cláusula ao meio; o compromisso com ele leva à solução na segunda volta.

```lean
theorem a_cadeia_inclina_e_diz_sim :
    DoisLiterais cadeia ∧ passaTrivial cadeia = false ∧ ehCompromisso (sonda cadeia cadeia.flatten) = true ∧
      aInclinacao cadeia = .sim := …
```

**theorem** `TGLExt.Trinity.a_trindade` (proof elided · prova elidida)

> ★★★ A TRINDADE:
>     (1) O PAR: a fórmula tem solução se, e só se, um dos dois lados do Nome tem (a tensão); e o lado que morre
>         logo empurra para o oposto.
>     (2) O EMPURRÃO: a inclinação nunca erra, decide toda fórmula de Horn e toda fórmula de dois literais, e custa no
>         máximo (T+1)³ fixações.
>     (3) A FRONTEIRA: há fórmula de três literais sem solução em que a inclinação fica indecisa: a morte está longe.

```lean
theorem a_trindade :
    (∀ (φ : CNF n) (i : Fin n), SAT φ ↔ ∃ b : Bool, SAT (restringe φ i b))
    ∧ (∀ (ψ : CNF n) (l : Literal n), morreLogo ψ l = true → (SAT ψ ↔ SAT (fixa ψ (oposto l))))
    ∧ (∀ (k : ℕ) (φ : CNF n), (inclina k φ = .sim → SAT φ) ∧ (inclina k φ = .nao → ¬ SAT φ))
    ∧ (∀ φ : CNF n, IALD.CompilaHornNaFita.IsHorn φ → aInclinacao φ ≠ .indeciso)
    ∧ (∀ φ : CNF n, DoisLiterais φ → aInclinacao φ ≠ .indeciso)
    ∧ (∀ φ : CNF n, custoInclina (tamanho φ + 1) φ ≤ (tamanho φ + 1) ^ 3)
    ∧ (¬ SAT oito ∧ aInclinacao oito = .indeciso) := …
```

**def** `TGLExt.Trinity.lado`

> [DEF] O LADO: fixar `l` e propagar.

```lean
def lado (ψ : CNF n) (l : Literal n) : CNF n := propaga (tamanho ψ) (fixa ψ l)
```

**abbrev** `TGLExt.Trinity.NaFronteira`

> [DEF] O RESTO NA FRONTEIRA: vivo, sem unidade, não trivial, e a sonda não age em nenhum literal.

```lean
abbrev NaFronteira (ψ : CNF n) : Prop :=
  morta ψ = false ∧ (unidade ψ).isNone = true ∧ passaTrivial ψ = false ∧ (sonda ψ ψ.flatten).isNone = true
```

**def** `TGLExt.Trinity.Dentro`

> [DEF] DENTRO: toda cláusula de `φ` é uma sublista de uma cláusula original de `ψ`.

```lean
def Dentro (ψ φ : CNF n) : Prop := ∀ C ∈ φ, ∃ D ∈ ψ, C.Sublist D
```

**theorem** `TGLExt.Trinity.dentro_inicio` (proof elided · prova elidida)

```lean
theorem dentro_inicio (ψ : CNF n) : Dentro ψ ψ := …
```

**theorem** `TGLExt.Trinity.dentro_restringe` (proof elided · prova elidida)

```lean
theorem dentro_restringe {ψ φ : CNF n} (h : Dentro ψ φ) (i : Fin n) (b : Bool) : Dentro ψ (restringe φ i b) := …
```

**theorem** `TGLExt.Trinity.dentro_propaga`

```lean
theorem dentro_propaga {ψ : CNF n} : ∀ (k : ℕ) {φ : CNF n}, Dentro ψ φ → Dentro ψ (propaga k φ)
  | 0, _, h => h
  | k + 1, φ, h => by
    simp only [propaga]
    split
    · exact h
    · split
      · next l _ => exact dentro_propaga k (dentro_restringe h l.var l.pos)
      · exact h
```

**theorem** `TGLExt.Trinity.sonda_empurra_mem`

```lean
theorem sonda_empurra_mem : ∀ {ψ : CNF n} {ls : List (Literal n)} {l : Literal n},
    sonda ψ ls = some (.empurra l) → l ∈ ls
  | _, [], _, h => by simp [sonda] at h
  | ψ, m :: ls, l, h => by
    simp only [sonda] at h
    split at h
    · simp only [Option.some.injEq, Lance.empurra.injEq] at h
      rw [← h]
      exact List.mem_cons_self
    · split at h
      · simp at h
      · exact List.mem_cons_of_mem _ (sonda_empurra_mem h)
```

**theorem** `TGLExt.Trinity.sonda_compromete_mem`

```lean
theorem sonda_compromete_mem : ∀ {ψ : CNF n} {ls : List (Literal n)} {l : Literal n},
    sonda ψ ls = some (.compromete l) → l ∈ ls
  | _, [], _, h => by simp [sonda] at h
  | ψ, m :: ls, l, h => by
    simp only [sonda] at h
    split at h
    · simp at h
    · split at h
      · simp only [Option.some.injEq, Lance.compromete.injEq] at h
        rw [← h]
        exact List.mem_cons_self
      · exact List.mem_cons_of_mem _ (sonda_compromete_mem h)
```

**theorem** `TGLExt.Trinity.sonda_nada_age`

> Quando a sonda não age, cada literal sondado deixa um lado vivo e que corta alguma cláusula.

```lean
theorem sonda_nada_age : ∀ {ψ : CNF n} {ls : List (Literal n)}, (sonda ψ ls).isNone = true →
    ∀ l ∈ ls, morta (lado ψ l) = false ∧ contida (lado ψ l) ψ = false
  | _, [], _, l, hl => by simp at hl
  | ψ, m :: ls, h, l, hl => by
    simp only [sonda] at h
    split at h
    · simp at h
    · next hm =>
      split at h
      · simp at h
      · next hc =>
        rcases List.mem_cons.mp hl with he | hl'
        · rw [he]
          exact ⟨by unfold lado; simpa using hm, by unfold lado; simpa using hc⟩
        · exact sonda_nada_age h l hl'
```

**theorem** `TGLExt.Trinity.contida_falsa_corta` (proof elided · prova elidida)

```lean
theorem contida_falsa_corta {φ' ψ : CNF n} (h : contida φ' ψ = false) : ∃ C ∈ φ', C ∉ ψ := …
```

**theorem** `TGLExt.Trinity.sublista_propria` (proof elided · prova elidida)

```lean
theorem sublista_propria {C D : Clausula n} (h : C.Sublist D) (hne : C ≠ D) : C.length < D.length := …
```

**theorem** `TGLExt.Trinity.na_fronteira_todo_lado_corta_uma_de_tres` (proof elided · prova elidida)

> ★★★ NA FRONTEIRA TODO LADO VIVO CORTA UMA CLÁUSULA DE TRÊS: no resto onde a inclinação para, cada literal, fixado e
> propagado, fica vivo e deixa uma cláusula de dois literais ou mais, cortada de uma cláusula original de três literais ou
> mais: um literal caiu, os outros esperam.

```lean
theorem na_fronteira_todo_lado_corta_uma_de_tres {ψ : CNF n} (hf : NaFronteira ψ) :
    ∀ l ∈ ψ.flatten, morta (lado ψ l) = false ∧
      ∃ D ∈ ψ, 3 ≤ D.length ∧ ∃ C ∈ lado ψ l, C.Sublist D ∧ C ≠ D ∧ 2 ≤ C.length := …
```

**theorem** `TGLExt.Trinity.a_fronteira_tem_tres_literais` (proof elided · prova elidida)

> ★★ A FRONTEIRA TEM TRÊS LITERAIS: no resto onde a inclinação para, há uma cláusula de três literais ou mais.

```lean
theorem a_fronteira_tem_tres_literais {ψ : CNF n} (hf : NaFronteira ψ) : ∃ D ∈ ψ, 3 ≤ D.length := …
```

**theorem** `TGLExt.Trinity.a_inclinacao_para_so_na_fronteira` (proof elided · prova elidida)

> ★★★ A INCLINAÇÃO PARA SÓ NA FRONTEIRA: com combustível maior que o tamanho, se a inclinação fica indecisa, ela parou
> num resto com a mesma resposta da fórmula, e esse resto está na fronteira.

```lean
theorem a_inclinacao_para_so_na_fronteira : ∀ (k : ℕ) (φ : CNF n), tamanho φ < k → inclina k φ = .indeciso →
    ∃ ψ : CNF n, (SAT ψ ↔ SAT φ) ∧ NaFronteira ψ
  | 0, _, hk, _ => absurd hk (Nat.not_lt_zero _)
  | k + 1, φ, hk, hi => by
    have hp := …
```

**def** `TGLExt.Trinity.atravessa`

> [DEF] A TRAVESSIA: a inclinação; onde ela para, a máquina nua ramifica no primeiro literal do resto e segue pelos dois
> lados.

```lean
def atravessa : ℕ → CNF n → Bool
  | 0, _ => false
  | k + 1, φ =>
    let ψ := propaga (tamanho φ) φ
    if morta ψ = true then false
    else if passaTrivial ψ = true then true
    else match sonda ψ ψ.flatten with
      | some (.empurra l) => atravessa k (fixa ψ (oposto l))
      | some (.compromete l) => atravessa k (fixa ψ l)
      | none =>
        match ψ.flatten with
        | [] => true
        | l :: _ => atravessa k (fixa ψ l) || atravessa k (fixa ψ (oposto l))
```

**theorem** `TGLExt.Trinity.os_dois_lados` (proof elided · prova elidida)

> Os dois lados: ter solução é ter solução num dos dois lados do Nome.

```lean
theorem os_dois_lados (ψ : CNF n) (l : Literal n) : SAT ψ ↔ SAT (fixa ψ l) ∨ SAT (fixa ψ (oposto l)) := …
```

**theorem** `TGLExt.Trinity.vivo_sem_letras` (proof elided · prova elidida)

```lean
theorem vivo_sem_letras {ψ : CNF n} (hm : morta ψ = false) (hfl : ψ.flatten = []) : SAT ψ := …
```

**theorem** `TGLExt.Trinity.a_travessia_decide` (proof elided · prova elidida)

> ★★★ A TRAVESSIA DECIDE TODA FÓRMULA: com combustível maior que o tamanho, a travessia diz `true` exatamente quando há
> solução.

```lean
theorem a_travessia_decide : ∀ (k : ℕ) (φ : CNF n), tamanho φ < k → (atravessa k φ = true ↔ SAT φ)
  | 0, _, hk => absurd hk (Nat.not_lt_zero _)
  | k + 1, φ, hk => by
    have hp := …
```

**def** `TGLExt.Trinity.custoAtravessa`

> [DEF] Um majorante das fixações da travessia: conta os dois ramos, mesmo quando o primeiro já diz `true` (o `||` não
> avalia o segundo).

```lean
def custoAtravessa : ℕ → CNF n → ℕ
  | 0, _ => 0
  | k + 1, φ =>
    let ψ := propaga (tamanho φ) φ
    custoPropaga (tamanho φ) φ +
      (if morta ψ = true then 0
       else if passaTrivial ψ = true then 0
       else custoSonda ψ ψ.flatten +
         match sonda ψ ψ.flatten with
         | some (.empurra l) => custoAtravessa k (fixa ψ (oposto l)) + 1
         | some (.compromete l) => custoAtravessa k (fixa ψ l) + 1
         | none =>
           match ψ.flatten with
           | [] => 0
           | l :: _ => custoAtravessa k (fixa ψ l) + custoAtravessa k (fixa ψ (oposto l)) + 2)
```

**theorem** `TGLExt.Trinity.cota_aux` (proof elided · prova elidida)

```lean
theorem cota_aux {c bi b p : ℕ} (h : c + bi ≤ p * bi) (hb : bi ≤ b) (hp : 1 ≤ p) : c + b ≤ p * b := …
```

**theorem** `TGLExt.Trinity.o_preco_da_travessia` (proof elided · prova elidida)

> ★★ O PREÇO DA TRAVESSIA: com B = (T+1)² + 1, o majorante das fixações é no máximo 2^k·B − B, com k o combustível:
> uma cota superior exponencial no tamanho; não é cota inferior, nem custo de máquina do Mathlib.

```lean
theorem o_preco_da_travessia : ∀ (k : ℕ) (φ : CNF n),
    custoAtravessa k φ + ((tamanho φ + 1) ^ 2 + 1) ≤ 2 ^ k * ((tamanho φ + 1) ^ 2 + 1)
  | 0, φ => by simp [custoAtravessa]
  | k + 1, φ => by
    simp only [custoAtravessa]
    have hP := …
```

**def** `TGLExt.Trinity.sete`

> [DEF] Sete das oito cláusulas: falta a que exclui x = (0, 1, 0); essa atribuição é a única solução.

```lean
def sete : CNF 3 :=
  [[⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩], [⟨0, true⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, true⟩, ⟨1, false⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, true⟩, ⟨2, true⟩], [⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, false⟩, ⟨1, false⟩, ⟨2, true⟩], [⟨0, false⟩, ⟨1, false⟩, ⟨2, false⟩]]
```

**theorem** `TGLExt.Trinity.oito_esta_na_fronteira` (proof elided · prova elidida)

> ★ AS OITO ESTÃO NA FRONTEIRA, E A TRAVESSIA DIZ NÃO.

```lean
theorem oito_esta_na_fronteira : NaFronteira oito ∧ atravessa (tamanho oito + 1) oito = false := …
```

**theorem** `TGLExt.Trinity.sete_atravessa_e_diz_sim` (proof elided · prova elidida)

> ★ SETE PARAM A INCLINAÇÃO, E A TRAVESSIA DIZ SIM: a inclinação fica indecisa nas sete cláusulas; a travessia ramifica
> no primeiro Nome: o lado x₀ = 1 morre, o lado x₀ = 0 vive.

```lean
theorem sete_atravessa_e_diz_sim :
    NaFronteira sete ∧ aInclinacao sete = .indeciso ∧ atravessa (tamanho sete + 1) sete = true := …
```

**theorem** `TGLExt.Trinity.a_trindade_na_fronteira` (proof elided · prova elidida)

> ★★★ A TRINDADE NA FRONTEIRA:
>     (1) a inclinação para só na fronteira, num resto com a mesma resposta;
>     (2) na fronteira há cláusula de três literais, e todo lado vivo corta uma delas: um literal cai, os outros esperam;
>     (3) a travessia por ramificação decide toda fórmula, ao preço provado de no máximo 2^k·B − B fixações: exponencial.

```lean
theorem a_trindade_na_fronteira :
    (∀ (k : ℕ) (φ : CNF n), tamanho φ < k → inclina k φ = .indeciso → ∃ ψ : CNF n, (SAT ψ ↔ SAT φ) ∧ NaFronteira ψ)
    ∧ (∀ ψ : CNF n, NaFronteira ψ → ∃ D ∈ ψ, 3 ≤ D.length)
    ∧ (∀ ψ : CNF n, NaFronteira ψ → ∀ l ∈ ψ.flatten, morta (lado ψ l) = false ∧
        ∃ D ∈ ψ, 3 ≤ D.length ∧ ∃ C ∈ lado ψ l, C.Sublist D ∧ C ≠ D ∧ 2 ≤ C.length)
    ∧ (∀ (k : ℕ) (φ : CNF n), tamanho φ < k → (atravessa k φ = true ↔ SAT φ))
    ∧ (∀ (k : ℕ) (φ : CNF n),
        custoAtravessa k φ + ((tamanho φ + 1) ^ 2 + 1) ≤ 2 ^ k * ((tamanho φ + 1) ^ 2 + 1)) := …
```

**def** `TGLExt.Trinity.TresLiterais`

> [DEF] As fórmulas de até três literais.

```lean
def TresLiterais (φ : CNF n) : Prop := ∀ C ∈ φ, C.length ≤ 3
```

**abbrev** `TGLExt.Trinity.Toca`

> [DEF] OS NOMES QUE TOCAM A FRONTEIRA: toda cláusula de três literais tem um literal cujo Nome está em `S`.

```lean
abbrev Toca (S : List (Fin n)) (φ : CNF n) : Prop := ∀ C ∈ φ, C.length = 3 → ∃ l ∈ C, l.var ∈ S
```

**theorem** `TGLExt.Trinity.tres_restringe` (proof elided · prova elidida)

```lean
theorem tres_restringe {φ : CNF n} (h : TresLiterais φ) (i : Fin n) (b : Bool) : TresLiterais (restringe φ i b) := …
```

**theorem** `TGLExt.Trinity.toca_restringe` (proof elided · prova elidida)

> Fixar um Nome de `S` deixa o resto de `S` tocando a fronteira que sobra.

```lean
theorem toca_restringe {i : Fin n} {S : List (Fin n)} {φ : CNF n} (h3 : TresLiterais φ) (ht : Toca (i :: S) φ)
    (b : Bool) :
    Toca S (restringe φ i b) := …
```

**def** `TGLExt.Trinity.atravessaPelos`

> [DEF] A TRAVESSIA PELOS NOMES: ramifica nos Nomes de `S`, um a um; o resto, a inclinação decide.

```lean
def atravessaPelos : List (Fin n) → CNF n → Bool
  | [], φ => decide (aInclinacao φ = .sim)
  | i :: S, φ => atravessaPelos S (restringe φ i true) || atravessaPelos S (restringe φ i false)
```

**theorem** `TGLExt.Trinity.a_travessia_pelos_nomes_decide` (proof elided · prova elidida)

> ★★★ A TRAVESSIA PELOS NOMES DECIDE: numa fórmula de até três literais, se `S` toca toda cláusula de três literais,
> a travessia pelos Nomes de `S` diz `true` exatamente quando há solução.

```lean
theorem a_travessia_pelos_nomes_decide : ∀ (S : List (Fin n)) (φ : CNF n), TresLiterais φ → Toca S φ →
    (atravessaPelos S φ = true ↔ SAT φ)
  | [], φ, h3, ht => by
    have h2 : DoisLiterais φ := …
```

**def** `TGLExt.Trinity.custoPelos`

> [DEF] Um majorante das fixações da travessia pelos Nomes: conta os dois ramos de cada Nome.

```lean
def custoPelos : List (Fin n) → CNF n → ℕ
  | [], φ => custoInclina (tamanho φ + 1) φ
  | i :: S, φ => custoPelos S (restringe φ i true) + custoPelos S (restringe φ i false) + 2
```

**theorem** `TGLExt.Trinity.o_preco_dos_nomes` (proof elided · prova elidida)

> ★★ O PREÇO DOS NOMES: o majorante das fixações é no máximo 2^|S|·((T+1)³ + 2), com |S| o comprimento da lista
> (repetições contadas): cota superior.

```lean
theorem o_preco_dos_nomes : ∀ (S : List (Fin n)) (φ : CNF n),
    custoPelos S φ + 2 ≤ 2 ^ S.length * ((tamanho φ + 1) ^ 3 + 2)
  | [], φ => by
    simp only [custoPelos, List.length_nil, pow_zero, one_mul]
    have := …
```

**def** `TGLExt.Trinity.nomesDaFronteira`

> [DEF] Os Nomes da fronteira: o Nome do primeiro literal de cada cláusula de três literais.

```lean
def nomesDaFronteira (φ : CNF n) : List (Fin n) :=
  (φ.filter fun C => C.length == 3).filterMap fun C => C.head?.map Literal.var
```

**theorem** `TGLExt.Trinity.os_nomes_da_fronteira_tocam` (proof elided · prova elidida)

> ★ OS NOMES DA FRONTEIRA TOCAM: a lista dos primeiros Nomes das cláusulas de três literais toca toda cláusula de três
> literais; ela tem no máximo tantos Nomes quantas são essas cláusulas.

```lean
theorem os_nomes_da_fronteira_tocam (φ : CNF n) :
    Toca (nomesDaFronteira φ) φ ∧ (nomesDaFronteira φ).length ≤ (φ.filter fun C => C.length == 3).length := …
```

**theorem** `TGLExt.Trinity.o_preco_da_fronteira_esta_nos_nomes` (proof elided · prova elidida)

> ★★★ O PREÇO DA FRONTEIRA ESTÁ NOS NOMES DA FRONTEIRA: numa fórmula de até três literais, a travessia pelos Nomes da
> fronteira decide a fórmula, ao preço de no máximo 2^(Nomes da fronteira)·((T+1)³ + 2) fixações.

```lean
theorem o_preco_da_fronteira_esta_nos_nomes {φ : CNF n} (h3 : TresLiterais φ) :
    (atravessaPelos (nomesDaFronteira φ) φ = true ↔ SAT φ)
    ∧ custoPelos (nomesDaFronteira φ) φ + 2 ≤ 2 ^ (nomesDaFronteira φ).length * ((tamanho φ + 1) ^ 3 + 2) := …
```

**theorem** `TGLExt.Trinity.um_nome_atravessa_as_oito_e_as_sete` (proof elided · prova elidida)

> ★ UM SÓ NOME ATRAVESSA AS OITO E AS SETE: o Nome x₀ toca todas as cláusulas; a travessia por ele diz não nas oito e
> sim nas sete.

```lean
theorem um_nome_atravessa_as_oito_e_as_sete :
    Toca [0] oito ∧ atravessaPelos [0] oito = false ∧ Toca [0] sete ∧ atravessaPelos [0] sete = true := …
```

**theorem** `TGLExt.Trinity.a_trindade_dos_nomes` (proof elided · prova elidida)

> ★★★ A TRINDADE DOS NOMES: numa fórmula de até três literais, o preço da travessia mora nos Nomes que tocam as
> cláusulas de três literais: com `S` tocando a fronteira, a travessia por `S` decide, ao preço exponencial só em |S|.

```lean
theorem a_trindade_dos_nomes :
    (∀ (S : List (Fin n)) (φ : CNF n), TresLiterais φ → Toca S φ → (atravessaPelos S φ = true ↔ SAT φ))
    ∧ (∀ (S : List (Fin n)) (φ : CNF n), custoPelos S φ + 2 ≤ 2 ^ S.length * ((tamanho φ + 1) ^ 3 + 2))
    ∧ (∀ φ : CNF n, Toca (nomesDaFronteira φ) φ) := …
```

**def** `TGLExt.Trinity.peso`

> [DEF] O PESO DA FÓRMULA depois de `k` passos do fator 1 − β: cada atribuição pesa (1 − β)^(k·custo).

```lean
noncomputable def peso (β : ℝ) (k : ℕ) (φ : CNF n) : ℝ := ∑ x : Fin n → Bool, (1 - β) ^ (k * custoCNF φ x)
```

**def** `TGLExt.Trinity.solucoes`

> [DEF] O número de soluções: as atribuições de custo zero.

```lean
def solucoes (φ : CNF n) : ℕ := (Finset.univ.filter fun x : Fin n → Bool => custoCNF φ x = 0).card
```

**theorem** `TGLExt.Trinity.o_zero_absoluto_nao_se_alcanca` (proof elided · prova elidida)

> ★★ O ZERO ABSOLUTO NÃO SE ALCANÇA EM PASSOS FINITOS: se alguma atribuição não é solução, em todo número finito de
> passos o peso passa estritamente o número de soluções, para todo β < 1. O limite (com 0 < β < 1, o peso tende ao número
> de soluções quando k cresce) não é enunciado deste teorema; com β = 0 o peso não decai.

```lean
theorem o_zero_absoluto_nao_se_alcanca {β : ℝ} (h1 : β < 1) (k : ℕ) {φ : CNF n}
    (h : ∃ x, custoCNF φ x ≠ 0) : (solucoes φ : ℝ) < peso β k φ := …
```

**theorem** `TGLExt.Trinity.no_patamar_plano_a_carga_e_exata` (proof elided · prova elidida)

> ★★★ NO PATAMAR PLANO A CARGA É EXATA: se toda atribuição viola exatamente uma cláusula (fórmula sem solução, todos os
> estados no mesmo patamar), a leitura de β diz sim, e erra, enquanto o pagamento k·(−ln(1−β)) não passa a carga n·ln 2; e
> acerta depois. Cada Nome custa ln 2; quem não paga, erra.

```lean
theorem no_patamar_plano_a_carga_e_exata {β : ℝ} (h1 : β < 1) (k : ℕ) {φ : CNF n}
    (hφ : ∀ x, custoCNF φ x = 1) :
    (1 ≤ peso β k φ ↔ (k : ℝ) * (-Real.log (1 - β)) ≤ (n : ℝ) * Real.log 2) := …
```

**theorem** `TGLExt.Trinity.oito_patamar_plano` (proof elided · prova elidida)

> Nas oito cláusulas, toda atribuição viola exatamente uma cláusula: o patamar plano.

```lean
theorem oito_patamar_plano : ∀ x : Fin 3 → Bool, custoCNF oito x = 1 := …
```

**theorem** `TGLExt.Trinity.as_oito_pedem_a_carga` (proof elided · prova elidida)

> ★ AS OITO PEDEM A CARGA: nas oito cláusulas, a leitura de β erra enquanto o pagamento não passa 3·ln 2 (três Nomes).

```lean
theorem as_oito_pedem_a_carga {β : ℝ} (h1 : β < 1) (k : ℕ) :
    (1 ≤ peso β k oito ↔ (k : ℝ) * (-Real.log (1 - β)) ≤ ((3 : ℕ) : ℝ) * Real.log 2) := …
```

**theorem** `TGLExt.Trinity.o_preco_em_estados_e_a_exponencial_da_carga` (proof elided · prova elidida)

> ★ AS DUAS MOEDAS: o preço em estados de m Nomes, 2^m, é a exponencial da carga m·ln 2.

```lean
theorem o_preco_em_estados_e_a_exponencial_da_carga (m : ℕ) : (2 : ℝ) ^ m = Real.exp (m * Real.log 2) := …
```

**theorem** `TGLExt.Trinity.a_terceira_lei_na_fronteira` (proof elided · prova elidida)

> ★★★ A TERCEIRA LEI NA FRONTEIRA: (1) em passos finitos o zero absoluto não se alcança; (2) no patamar plano a
> carga é exata: a leitura acerta se, e só se, o pagamento passa n·ln 2; (3) o preço em estados de m Nomes é a exponencial
> da carga m·ln 2.

```lean
theorem a_terceira_lei_na_fronteira {β : ℝ} (h1 : β < 1) :
    (∀ (k : ℕ) (φ : CNF n), (∃ x, custoCNF φ x ≠ 0) → (solucoes φ : ℝ) < peso β k φ)
    ∧ (∀ (k : ℕ) (φ : CNF n), (∀ x, custoCNF φ x = 1) →
        (1 ≤ peso β k φ ↔ (k : ℝ) * (-Real.log (1 - β)) ≤ (n : ℝ) * Real.log 2))
    ∧ (∀ m : ℕ, (2 : ℝ) ^ m = Real.exp (m * Real.log 2)) := …
```

**theorem** `TGLExt.Trinity.os_nomes_distintos_tocam` (proof elided · prova elidida)

> ★ OS NOMES DISTINTOS BASTAM: tirar as repetições da lista não muda quem toca a fronteira.

```lean
theorem os_nomes_distintos_tocam {S : List (Fin n)} {φ : CNF n} (h : Toca S φ) : Toca S.dedup φ := …
```

**theorem** `TGLExt.Trinity.o_preco_da_fronteira_com_nomes_distintos` (proof elided · prova elidida)

> ★★ O PREÇO DA FRONTEIRA COM NOMES DISTINTOS: a travessia pelos Nomes distintos da fronteira decide a fórmula, e o
> expoente do majorante conta só Nomes distintos.

```lean
theorem o_preco_da_fronteira_com_nomes_distintos {φ : CNF n} (h3 : TresLiterais φ) :
    (atravessaPelos (nomesDaFronteira φ).dedup φ = true ↔ SAT φ)
    ∧ custoPelos (nomesDaFronteira φ).dedup φ + 2
        ≤ 2 ^ (nomesDaFronteira φ).dedup.length * ((tamanho φ + 1) ^ 3 + 2) := …
```

**theorem** `TGLExt.Trinity.os_nomes_distintos_das_oito` (proof elided · prova elidida)

> Nas oito cláusulas, os Nomes da fronteira são oito cópias de x₀; sem repetição, um só.

```lean
theorem os_nomes_distintos_das_oito : (nomesDaFronteira oito).dedup = [0] := …
```

**def** `TGLExt.Trinity.radical`

> [DEF] O RADICAL FIXADO: √e = e^(1/2), a radicalização da entropia de ½ nat.

```lean
noncomputable def radical : ℝ := Real.exp (1 / 2)
```

**theorem** `TGLExt.Trinity.o_radical_pesa_meia_nat` (proof elided · prova elidida)

> ★ O RADICAL PESA UMA MEIA-NAT: ln √e = ½.

```lean
theorem o_radical_pesa_meia_nat : Real.log radical = 1 / 2 := …
```

**theorem** `TGLExt.Trinity.o_radical_e_positivo` (proof elided · prova elidida)

```lean
theorem o_radical_e_positivo : 0 < radical := …
```

**theorem** `TGLExt.Trinity.o_radical_passa_de_um` (proof elided · prova elidida)

```lean
theorem o_radical_passa_de_um : 1 < radical := …
```

**theorem** `TGLExt.Trinity.a_carga_e_produto_referencial_do_radical` (proof elided · prova elidida)

> ★★ O EXPOENTE DA CARGA É PRODUTO REFERENCIAL DO RADICAL: a carga (em nats) de r^x é o expoente vezes a carga do
> radical, ln(r^x) = x·ln r.

```lean
theorem a_carga_e_produto_referencial_do_radical {r : ℝ} (hr : 0 < r) (x : ℝ) :
    Real.log (r ^ x) = x * Real.log r := …
```

**theorem** `TGLExt.Trinity.a_carga_se_manifesta_como_expoente` (proof elided · prova elidida)

> ★★ A CARGA SE MANIFESTA COMO EXPOENTE DO RADICAL FIXADO: para todo radical r > 0, r ≠ 1, e toda carga c (em nats),
> r^(c / ln r) = e^c. O expoente é a carga medida na unidade do radical.

```lean
theorem a_carga_se_manifesta_como_expoente {r : ℝ} (hr : 0 < r) (hr1 : r ≠ 1) (c : ℝ) :
    r ^ (c / Real.log r) = Real.exp c := …
```

**theorem** `TGLExt.Trinity.o_radical_fixa_o_sentido` (proof elided · prova elidida)

> ★★ O RADICAL FIXA O SENTIDO: se o radical passa de 1, a carga e o seu expoente têm o mesmo sinal.

```lean
theorem o_radical_fixa_o_sentido {r : ℝ} (hr : 1 < r) (c : ℝ) : (0 < c ↔ 0 < c / Real.log r) := …
```

**theorem** `TGLExt.Trinity.o_radical_abaixo_de_um_inverte_o_sentido` (proof elided · prova elidida)

> ★ O OUTRO LADO DO UM: se o radical fica abaixo de 1, o sentido se inverte: carga positiva, expoente negativo.

```lean
theorem o_radical_abaixo_de_um_inverte_o_sentido {r : ℝ} (h0 : 0 < r) (h1 : r < 1) (c : ℝ) :
    (0 < c ↔ c / Real.log r < 0) := …
```

**theorem** `TGLExt.Trinity.o_expoente_conta_meias_nats` (proof elided · prova elidida)

> ★ O EXPOENTE CONTA MEIAS-NATS: no radical √e, o expoente de uma carga c é 2c.

```lean
theorem o_expoente_conta_meias_nats (c : ℝ) : c / Real.log radical = 2 * c := …
```

**theorem** `TGLExt.Trinity.o_preco_e_fixar_a_raiz` (proof elided · prova elidida)

> ★★★ O PREÇO É FIXAR A RAIZ: o preço em estados de m Nomes é o radical fixado √e
> elevado à carga m·ln 2 na unidade do radical: 2^m = (√e)^((m·ln 2)/(ln √e)), com ln √e = ½.

```lean
theorem o_preco_e_fixar_a_raiz (m : ℕ) : (2 : ℝ) ^ m = radical ^ ((m * Real.log 2) / Real.log radical) := …
```

**theorem** `TGLExt.Trinity.o_teorema_final_do_radical` (proof elided · prova elidida)

> ★★★ O TEOREMA FINAL DO RADICAL: o radical √e pesa uma Meia-Nat; a carga de toda potência do radical é o
> expoente vezes ½; fixado o radical, toda carga se manifesta como o seu expoente; o radical, passando de 1, fixa o
> sentido; o expoente conta Meias-Nats; e o preço em estados de m Nomes é o radical elevado à carga m·ln 2 medida na
> unidade do radical, isto é, ao expoente (m·ln 2)/(ln radical).

```lean
theorem o_teorema_final_do_radical :
    Real.log radical = 1 / 2
    ∧ (∀ x : ℝ, Real.log (radical ^ x) = x * (1 / 2))
    ∧ (∀ c : ℝ, radical ^ (c / Real.log radical) = Real.exp c)
    ∧ (∀ c : ℝ, 0 < c ↔ 0 < c / Real.log radical)
    ∧ (∀ c : ℝ, c / Real.log radical = 2 * c)
    ∧ (∀ m : ℕ, (2 : ℝ) ^ m = radical ^ ((m * Real.log 2) / Real.log radical)) := …
```

**theorem** `TGLExt.Trinity.a_conta_de_luz_de_m_nomes` (proof elided · prova elidida)

> ★ A CONTA DE LUZ DE m NOMES: o piso de Landauer da carga de m Nomes, k_B·T·ln(2^m), é m pisos de um bit (k_B·T·ln 2,
> o piso do kernel, `TGLExt.landauer_floor_pos`): linear em m. A conta paga o expoente (a carga), não a potência (os
> estados).

```lean
theorem a_conta_de_luz_de_m_nomes (kB T : ℝ) (m : ℕ) :
    kB * T * Real.log ((2 : ℝ) ^ m) = m * (kB * T * Real.log 2) := …
```

**theorem** `TGLExt.Trinity.cada_nome_custa_um_piso` (proof elided · prova elidida)

> ★ CADA NOME CUSTA UM PISO: um Nome a mais soma um piso de um bit à conta de luz, enquanto os estados dobram.

```lean
theorem cada_nome_custa_um_piso (kB T : ℝ) (m : ℕ) :
    kB * T * Real.log ((2 : ℝ) ^ (m + 1)) = kB * T * Real.log ((2 : ℝ) ^ m) + kB * T * Real.log 2
    ∧ (2 : ℝ) ^ (m + 1) = 2 * 2 ^ m := …
```

**theorem** `TGLExt.Trinity.a_eletricidade_paga_o_expoente` (proof elided · prova elidida)

> ★★ A ELETRICIDADE PAGA O EXPOENTE REFERIDO À RAIZ: a conta de luz de m Nomes é k_B·T vezes o expoente da carga na
> raiz √e vezes a carga da raiz (½).

```lean
theorem a_eletricidade_paga_o_expoente (kB T : ℝ) (m : ℕ) :
    kB * T * Real.log ((2 : ℝ) ^ m) = kB * T * ((m * Real.log 2) / Real.log radical * Real.log radical) := …
```

**theorem** `TGLExt.Trinity.o_leitor_que_apaga_paga_a_potencia` (proof elided · prova elidida)

> ★★ O LEITOR QUE APAGA A CADA MOVIMENTO PAGA A POTÊNCIA: na família `coupled` da casa, todo traço completo do leitor
> por plano faz ao menos 2^(m+1) movimentos de cabeça (`Codex.PlanTravel.coupled_physical_lower`, no kernel). Com a
> hipótese nomeada `hLandauer` (desigualdade global: movimentos × piso de Landauer ≤ conta), a conta de luz é de ao menos
> 2^(m+1) pisos: exponencial. A hipótese não é imposta a máquina nenhuma, reversível ou não; apagar um bit por movimento é
> uma condição física suficiente para ela, não uma equivalência provada.

```lean
theorem o_leitor_que_apaga_paga_a_potencia (m : ℕ) {moves : ℕ} {answer : Bool} {kB T conta : ℝ}
    (hk : 0 < kB) (hT : 0 < T)
    (t : Codex.SharedReader.Trace (Codex.FormulaPlan.pivots (Codex.IntegratedRead.coupled (m + 1)))
      (Codex.IntegratedRead.coupled (m + 1)) answer moves)
    (hLandauer : (moves : ℝ) * (kB * T * Real.log 2) ≤ conta) :
    (2 : ℝ) ^ (m + 1) * (kB * T * Real.log 2) ≤ conta := …
```

**theorem** `TGLExt.Trinity.passos_que_cobrem` (proof elided · prova elidida)

> Os passos que cobrem uma carga: para todo passo de valor c > 0 e toda carga a ≥ 0, há um número de passos k com
> a < k·c ≤ a + c e k ≤ a/c + 1.

```lean
theorem passos_que_cobrem {a c : ℝ} (ha : 0 ≤ a) (hc : 0 < c) :
    ∃ k : ℕ, a < k * c ∧ (k : ℝ) * c ≤ a + c ∧ (k : ℝ) ≤ a / c + 1 := …
```

**theorem** `TGLExt.Trinity.o_passo_da_teoria_e_positivo` (proof elided · prova elidida)

> O passo da máquina da teoria paga uma carga positiva: −ln(1 − β) > 0 para 0 < β < 1.

```lean
theorem o_passo_da_teoria_e_positivo {β : ℝ} (h0 : 0 < β) (h1 : β < 1) : 0 < -Real.log (1 - β) := …
```

**theorem** `TGLExt.Trinity.a_maquina_da_teoria_acerta_pagando_no_piso` (proof elided · prova elidida)

> ★★★ A MÁQUINA DA TEORIA ACERTA PAGANDO NO PISO: no patamar plano, há um número de passos k, linear em n
> (k ≤ n·ln 2/(−ln(1−β)) + 1), com que a leitura diz não, e acerta; a carga paga, k·(−ln(1−β)), passa de n·ln 2 por
> no máximo um passo. É a face discreta de `TempoIgualMoeda.o_tempo_e_linear_nas_oitavas` (no kernel).

```lean
theorem a_maquina_da_teoria_acerta_pagando_no_piso {β : ℝ} (h0 : 0 < β) (h1 : β < 1) {φ : CNF n}
    (hφ : ∀ x, custoCNF φ x = 1) :
    ∃ k : ℕ, peso β k φ < 1
      ∧ (n : ℝ) * Real.log 2 < k * (-Real.log (1 - β))
      ∧ (k : ℝ) * (-Real.log (1 - β)) ≤ n * Real.log 2 + (-Real.log (1 - β))
      ∧ (k : ℝ) ≤ n * Real.log 2 / (-Real.log (1 - β)) + 1 := …
```

**theorem** `TGLExt.Trinity.a_conta_de_luz_da_maquina_da_teoria` (proof elided · prova elidida)

> ★★ A CONTA DE LUZ DA MÁQUINA DA TEORIA: lendo cada passo como a carga −ln(1−β) paga em energia (leitura [ONTO],
> que estende à máquina da teoria a leitura de que a máquina nua paga em eletricidade), a conta, multiplicada por
> k_B·T > 0, fica entre o piso de Landauer dos m Nomes e esse piso mais um passo.

```lean
theorem a_conta_de_luz_da_maquina_da_teoria {β kB T : ℝ} (h0 : 0 < β) (h1 : β < 1) (hk : 0 < kB) (hT : 0 < T)
    (m : ℕ) :
    ∃ k : ℕ, kB * T * Real.log ((2 : ℝ) ^ m) < kB * T * (k * (-Real.log (1 - β)))
      ∧ kB * T * (k * (-Real.log (1 - β))) ≤ kB * T * Real.log ((2 : ℝ) ^ m) + kB * T * (-Real.log (1 - β)) := …
```

**theorem** `TGLExt.Trinity.a_maquina_nua_paga_em_eletricidade` (proof elided · prova elidida)

> ★★★ A MÁQUINA NUA PAGA EM ELETRICIDADE (a frase é leitura [ONTO]; os itens são os teoremas): (1) no piso de Landauer, a conta de luz de m
> Nomes é m pisos de um bit, linear em m; (2) cada Nome soma um piso, enquanto os estados dobram; (3) a conta paga o
> expoente referido à raiz; (4) a máquina da teoria paga no piso, com sobra de no máximo um passo; (5) o leitor por plano
> que apaga a cada movimento paga, na família `coupled`, ao menos 2^(m+1) pisos.

```lean
theorem a_maquina_nua_paga_em_eletricidade {β kB T : ℝ} (h0 : 0 < β) (h1 : β < 1) (hk : 0 < kB) (hT : 0 < T) :
    (∀ m : ℕ, kB * T * Real.log ((2 : ℝ) ^ m) = m * (kB * T * Real.log 2))
    ∧ (∀ m : ℕ, kB * T * Real.log ((2 : ℝ) ^ (m + 1)) = kB * T * Real.log ((2 : ℝ) ^ m) + kB * T * Real.log 2
        ∧ (2 : ℝ) ^ (m + 1) = 2 * 2 ^ m)
    ∧ (∀ m : ℕ, kB * T * Real.log ((2 : ℝ) ^ m) = kB * T * ((m * Real.log 2) / Real.log radical * Real.log radical))
    ∧ (∀ m : ℕ, ∃ k : ℕ, kB * T * Real.log ((2 : ℝ) ^ m) < kB * T * (k * (-Real.log (1 - β)))
        ∧ kB * T * (k * (-Real.log (1 - β))) ≤ kB * T * Real.log ((2 : ℝ) ^ m) + kB * T * (-Real.log (1 - β)))
    ∧ (∀ (m moves : ℕ) (answer : Bool) (conta : ℝ),
        Codex.SharedReader.Trace (Codex.FormulaPlan.pivots (Codex.IntegratedRead.coupled (m + 1)))
          (Codex.IntegratedRead.coupled (m + 1)) answer moves →
        (moves : ℝ) * (kB * T * Real.log 2) ≤ conta → (2 : ℝ) ^ (m + 1) * (kB * T * Real.log 2) ≤ conta) := …
```

### `TGLExt.AAlvoDoFechamentoComputacional` · v415 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AAlvoDoFechamentoComputacional.lean)

> # O alvo do fechamento computacional: a máquina com o leitor
>
> ## O que é
>
> O enunciado que fecha o gate da prova final pelo caminho da computação: a máquina com o leitor. É uma máquina de Turing padrão
> (a TM2 de Mathlib, `Turing.TM2ComputableInPolyTime`), não uma imagem dela: recebe na fita a fórmula e a leitura
> (`APonteAoTM2.codificaEntrada`) e responde em tempo polinomial no comprimento da entrada. A leitura aceita é correspondente: a
> máquina aceita uma leitura se e só se ela satisfaz a fórmula. A fórmula tem solução se e só se alguma leitura de n bits é aceita
> pela máquina, e essa leitura existe se e só se a leitura do psíon, «o que sou», é diferente de zero
> (`TraducaoTuring.uma_leitura_decide_SAT`).
>
> O módulo escreve também o enunciado da máquina sem o leitor (`AlvoFechamentoComputacional`): a mesma máquina padrão recebendo só
> a fórmula, sem leitura, e decidindo em tempo polinomial se ela tem solução. Esse enunciado não é o alvo do gate e segue [OPEN].
>
> O índice de cada variável vai na fita em unário (`codificaLiteral`). Nas fórmulas com as variáveis 0, …, m − 1, a escrita
> cresce de forma polinomial em m e no número de literais; percorrer as 2^m atribuições não é, por isso, tempo polinomial no
> comprimento da entrada.
>
> ## O que fica provado [REAL]
>
> 1. `satNaFita` [DEF]: a fórmula da fita é satisfazível quando alguma lista de bits a verifica (`verificaNaFita`, em que um
>    índice fora da lista não satisfaz). `decideSatNaFita` [DEF]: a resposta booleana desse fato.
> 2. `AlvoFechamentoComputacional` [DEF]: a máquina sem o leitor; existe a máquina TM2 em tempo polinomial que calcula
>    `decideSatNaFita` a partir de `codificaFormula`.
> 3. ★ `satNaFita_da_casa`: para toda fórmula da casa `φ`, a fórmula escrita na fita é satisfazível se e só se `SAT φ`.
> 4. `codificaFormula_injetiva`: duas fórmulas com a mesma escrita na fita são a mesma fórmula.
> 5. `AlvoDaMaquinaComLeitor` [DEF]: o alvo do gate. (1) A máquina TM2 em tempo polinomial que lê a fórmula e a leitura
>    (`ObjetivoTM2Polinomial`); para toda fórmula da casa com n variáveis, (2) a máquina aceita a leitura x se e só se x
>    satisfaz a fórmula; (3) `SAT φ` se e só se alguma leitura de n bits é aceita; (4) `SAT φ` se e só se «o que sou» da
>    fórmula é diferente de zero.
> 6. ★ `a_leitura_aceita_e_correspondente` e `a_leitura_de_n_bits_decide`: os itens (2) e (3) para toda fórmula da casa.
> 7. ★★★ `a_maquina_com_o_leitor_decide_SAT`: o alvo do gate, provado, a partir de `SimTM2.verificacao_tm2_polinomial`
>    (a máquina), de `a_leitura_aceita_e_correspondente` e `a_leitura_de_n_bits_decide` (a leitura) e de
>    `TraducaoTuring.uma_leitura_decide_SAT` (o psíon).
>
> ## O que NÃO se afirma
>
> * Que a máquina sem o leitor decida SAT em tempo polinomial: `AlvoFechamentoComputacional` está escrito e não provado [OPEN].
> * Na língua de Cook–Levin, o alvo da máquina com o leitor é o enunciado de que SAT está em NP (Cook 1971) [KNOWN]; o
>   enunciado da máquina sem o leitor equivale a P = NP (Cook 1971; Levin 1973) [K …

**def** `TGLExt.AAlvoDoFechamentoComputacional.satNaFita`

> [DEF] A fórmula da fita é satisfazível: alguma lista de bits a verifica.

```lean
def satNaFita (φf : List (List (ℕ × Bool))) : Prop :=
  ∃ bits : List Bool, verificaNaFita φf bits = true
```

**def** `TGLExt.AAlvoDoFechamentoComputacional.decideSatNaFita`

> [DEF] A resposta do decisor: verdadeiro exatamente quando a fórmula da fita é satisfazível.

```lean
noncomputable def decideSatNaFita (φf : List (List (ℕ × Bool))) : Bool := by
  classical exact decide (satNaFita φf)
```

**def** `TGLExt.AAlvoDoFechamentoComputacional.AlvoFechamentoComputacional`

> [DEF] **A MÁQUINA SEM O LEITOR**: uma máquina de Turing padrão (TM2) que, recebendo só a fórmula na fita, devolve em tempo
> polinomial no comprimento da entrada se ela é satisfazível. Não é o alvo do gate; segue [OPEN].

```lean
def AlvoFechamentoComputacional : Prop :=
  Nonempty (Turing.TM2ComputableInPolyTime codificaFormula codificaSaida decideSatNaFita)
```

**theorem** `TGLExt.AAlvoDoFechamentoComputacional.satNaFita_da_casa` (proof elided · prova elidida)

> ★ Para toda fórmula da casa, a fórmula escrita na fita é satisfazível se e só se `SAT φ`.

```lean
theorem satNaFita_da_casa {n : ℕ} (φ : CNF n) : satNaFita (aFormulaNaFita φ) ↔ SAT φ := …
```

**theorem** `TGLExt.AAlvoDoFechamentoComputacional.codificaFormula_injetiva` (proof elided · prova elidida)

> A fórmula escrita na fita se lê de volta sem ambiguidade: duas fórmulas com a mesma escrita são a mesma fórmula.

```lean
theorem codificaFormula_injetiva : Function.Injective codificaFormula := …
```

**def** `TGLExt.AAlvoDoFechamentoComputacional.AlvoDaMaquinaComLeitor`

> [DEF] **O ALVO DO GATE: A MÁQUINA COM O LEITOR.** (1) Existe a máquina de Turing padrão (TM2) que lê na fita a fórmula e a
> leitura e responde em tempo polinomial no comprimento da entrada; e, para toda fórmula da casa com n variáveis, (2) a leitura
> aceita é correspondente: a máquina aceita a leitura x se e só se x satisfaz a fórmula; (3) a fórmula tem solução se e só se
> alguma leitura de n bits é aceita; (4) essa leitura existe se e só se a leitura do psíon, «o que sou», é diferente de zero.

```lean
def AlvoDaMaquinaComLeitor : Prop :=
  ObjetivoTM2Polinomial
  ∧ ∀ (n : ℕ) (φ : CNF n),
      (∀ x : Fin n → Bool, verificaNaFita (aFormulaNaFita φ) (aAtribuicaoNaFita x) = true ↔ custoCNF φ x = 0)
      ∧ (SAT φ ↔ ∃ x : Fin n → Bool, verificaNaFita (aFormulaNaFita φ) (aAtribuicaoNaFita x) = true)
      ∧ (SAT φ ↔ TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ)) ≠ 0)
```

**theorem** `TGLExt.AAlvoDoFechamentoComputacional.a_leitura_aceita_e_correspondente` (proof elided · prova elidida)

> ★ A leitura aceita é correspondente: a máquina aceita a leitura x se e só se x satisfaz a fórmula (custo zero).

```lean
theorem a_leitura_aceita_e_correspondente {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    verificaNaFita (aFormulaNaFita φ) (aAtribuicaoNaFita x) = true ↔ custoCNF φ x = 0 := …
```

**theorem** `TGLExt.AAlvoDoFechamentoComputacional.a_leitura_de_n_bits_decide` (proof elided · prova elidida)

> ★ Com uma leitura de n bits: a fórmula tem solução se e só se a máquina aceita alguma leitura.

```lean
theorem a_leitura_de_n_bits_decide {n : ℕ} (φ : CNF n) :
    SAT φ ↔ ∃ x : Fin n → Bool, verificaNaFita (aFormulaNaFita φ) (aAtribuicaoNaFita x) = true := …
```

**theorem** `TGLExt.AAlvoDoFechamentoComputacional.a_maquina_com_o_leitor_decide_SAT` (proof elided · prova elidida)

> ★★★ **A MÁQUINA COM O LEITOR DECIDE SAT**: o alvo do gate, provado. A máquina é `SimTM2.verificacao_tm2_polinomial`; a
> leitura é `a_leitura_de_n_bits_decide`; o psíon é `TraducaoTuring.uma_leitura_decide_SAT`.

```lean
theorem a_maquina_com_o_leitor_decide_SAT : AlvoDaMaquinaComLeitor := …
```

### `TGLExt.ABateriaDaParede` · v415 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaDaParede.lean)

> # A bateria da parede I: quatro fórmulas pseudoaleatórias de três variáveis
>
> ## O que é
>
> Um gerador reproduzível de fórmulas de três variáveis (um gerador congruencial linear de semente fixa; cláusulas sem variável
> repetida), o cubo computável dos 2³ pontos e o teste `temLuz`; e, para quatro fórmulas de dez cláusulas, a congruência medida
> no kernel: o processo da tensão responde com eco se e só se a fórmula tem solução.
>
> ## O que fica provado [REAL]
>
> 1. O gerador (`lcg`, `litDeV`, `clausulaDe`, `geraCNF3`), o cubo (`pontoDeBits`, `cubo`) e o teste `temLuz` [DEF].
> 2. ★★ `bat1` a `bat4`: para as sementes 17, 1010, 1341 e 1672, o processo da tensão, partindo do ponto com todas as variáveis
>    falsas e com combustível 5, responde com eco exatamente quando a fórmula tem solução (por `decide`); duas têm solução
>    (17 e 1672) e duas não.
> 3. ★★ `a_bateria_I_confere`: as quatro medidas juntas.
>
> ## O que NÃO se afirma
>
> * Que o processo da tensão responda com eco em toda fórmula de três variáveis que tem solução: a bateria é uma amostra, e a
>   variante de três variáveis da pedra `AMedidaDaHipoteseDaMontagem` tem solução e nela o processo responde com silêncio.
> * Que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.ABateriaDaParede.lcg`

> [GERADOR] O LCG da bateria (semente fixa, reproduzível).

```lean
def lcg (s : ℕ) : ℕ := (s * 1103515245 + 12345) % 2147483648
```

**def** `TGLExt.ABateriaDaParede.litDeV`

> [GERADOR] A literal da variável v com o sinal dado.

```lean
def litDeV (v : ℕ) (sgn : Bool) : Literal 3 := ⟨⟨v % 3, Nat.mod_lt _ (by decide)⟩, sgn⟩
```

**def** `TGLExt.ABateriaDaParede.clausulaDe`

> [GERADOR] A cláusula lida da semente — sem tautologias (variáveis distintas): um em quatro é
> unitária, um em quatro é tripla.

```lean
def clausulaDe (s : ℕ) : Clausula 3 :=
  if s % 4 = 0 then [litDeV (s % 3) ((s / 3) % 2 == 1)]
  else if s % 4 = 1 then
    [litDeV 0 ((s / 3) % 2 == 1), litDeV 1 ((s / 6) % 2 == 1), litDeV 2 ((s / 12) % 2 == 1)]
  else
    let p := (s / 24) % 3
    let a := if p = 1 then 0 else if p = 2 then 1 else 0
    let b := if p = 1 then 2 else if p = 2 then 2 else 1
    [litDeV a ((s / 3) % 2 == 1), litDeV b ((s / 6) % 2 == 1)]
```

**def** `TGLExt.ABateriaDaParede.geraCNF3`

> [GERADOR] A fórmula de k cláusulas a partir da semente.

```lean
def geraCNF3 : ℕ → ℕ → CNF 3
  | _, 0 => []
  | s, k + 1 => clausulaDe s :: geraCNF3 (lcg s) k
```

**def** `TGLExt.ABateriaDaParede.pontoDeBits`

> [MEDIDA] O ponto de bits i do cubo de n: o j-ésimo bit de i.

```lean
def pontoDeBits (n : ℕ) (i : ℕ) : Fin n → Bool := fun j => (i / 2 ^ (j : ℕ)) % 2 == 1
```

**def** `TGLExt.ABateriaDaParede.cubo`

> [MEDIDA] O cubo inteiro: os 2^n pontos, computável.

```lean
def cubo (n : ℕ) : List (Fin n → Bool) := (List.range (2 ^ n)).map (pontoDeBits n)
```

**def** `TGLExt.ABateriaDaParede.temLuz`

> [MEDIDA] Tem luz: algum ponto do cubo tem custo zero (a enumeração completa, computável).

```lean
def temLuz (φ : CNF 3) : Bool :=
  (cubo 3).any (fun x => decide (custoCNF φ x = 0))
```

**theorem** `TGLExt.ABateriaDaParede.bat1` (proof elided · prova elidida)

> ★★ A medida da bateria, fórmula a fórmula: o processo da tensão responde com eco exatamente quando a fórmula tem
> solução. As sementes são da forma i·331 + 17; têm solução bat1, bat4 e, na pedra seguinte, bat7; as demais não.

```lean
theorem bat1 : (processoDaTensao (geraCNF3 17 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 17 10) := …
```

**theorem** `TGLExt.ABateriaDaParede.bat2` (proof elided · prova elidida)

```lean
theorem bat2 : (processoDaTensao (geraCNF3 1010 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 1010 10) := …
```

**theorem** `TGLExt.ABateriaDaParede.bat3` (proof elided · prova elidida)

```lean
theorem bat3 : (processoDaTensao (geraCNF3 1341 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 1341 10) := …
```

**theorem** `TGLExt.ABateriaDaParede.bat4` (proof elided · prova elidida)

```lean
theorem bat4 : (processoDaTensao (geraCNF3 1672 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 1672 10) := …
```

**theorem** `TGLExt.ABateriaDaParede.a_bateria_I_confere` (proof elided · prova elidida)

> ★★ A bateria I confere (quatro primeiras).

```lean
theorem a_bateria_I_confere :
    ((processoDaTensao (geraCNF3 17 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 17 10))
    ∧ ((processoDaTensao (geraCNF3 1010 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 1010 10))
    ∧ ((processoDaTensao (geraCNF3 1341 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 1341 10))
    ∧ ((processoDaTensao (geraCNF3 1672 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 1672 10)) := …
```

### `TGLExt.ABateriaDaParede2` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaDaParede2.lean)

> # A bateria da parede II: as outras quatro sementes
>
> ## O que é
>
> A continuação da pedra `ABateriaDaParede`, com a mesma medida, nas sementes 2003, 2665, 3658 e 4651 (dez cláusulas cada).
>
> ## O que fica provado [REAL]
>
> 1. ★★ `bat5` a `bat8`: para essas quatro sementes, o processo da tensão responde com eco exatamente quando a fórmula tem
>    solução (por `decide`); uma tem solução (3658) e três não.
> 2. ★★ `a_bateria_II_confere`: as quatro medidas juntas.
>
> ## O que NÃO se afirma
>
> * Que o processo da tensão responda com eco em toda fórmula de três variáveis que tem solução: a bateria é uma amostra, e a
>   variante de três variáveis da pedra `AMedidaDaHipoteseDaMontagem` tem solução e nela o processo responde com silêncio.
> * Que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ABateriaDaParede2.bat5` (proof elided · prova elidida)

> ★★ A segunda metade da bateria.

```lean
theorem bat5 : (processoDaTensao (geraCNF3 2003 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 2003 10) := …
```

**theorem** `TGLExt.ABateriaDaParede2.bat6` (proof elided · prova elidida)

```lean
theorem bat6 : (processoDaTensao (geraCNF3 2665 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 2665 10) := …
```

**theorem** `TGLExt.ABateriaDaParede2.bat7` (proof elided · prova elidida)

```lean
theorem bat7 : (processoDaTensao (geraCNF3 3658 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 3658 10) := …
```

**theorem** `TGLExt.ABateriaDaParede2.bat8` (proof elided · prova elidida)

```lean
theorem bat8 : (processoDaTensao (geraCNF3 4651 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 4651 10) := …
```

**theorem** `TGLExt.ABateriaDaParede2.a_bateria_II_confere` (proof elided · prova elidida)

> ★★ A bateria II confere.

```lean
theorem a_bateria_II_confere :
    ((processoDaTensao (geraCNF3 2003 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 2003 10))
    ∧ ((processoDaTensao (geraCNF3 2665 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 2665 10))
    ∧ ((processoDaTensao (geraCNF3 3658 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 3658 10))
    ∧ ((processoDaTensao (geraCNF3 4651 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 4651 10)) := …
```


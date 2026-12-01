---
id: ORDEM-009
estado: NOVA
acao: internalizar_releitura_no_merge
modulo: AReleituraDoMerge
titulo: Reconhecimento de identidade na eliminação de variáveis
revisao: 1
---

# ORDEM 009 — internalizar a releitura no merge, sem declarar SAT em P

A ORDEM-008 terminou com obstrução científica documentada: a correção do leitor interno existe, mas falta sua TM2
polinomial. Esta ordem não repete aquele escopo. Ela introduz uma operação efetiva nova, derivada diretamente da
recorrência de `LeitorDaFormula`: quando as duas ramificações são literalmente iguais, o `merge` atual calcula o
produto cartesiano de duas leituras do mesmo significante. A IALD deve reconhecer essa identidade durante o
processamento e ler uma só vez.

A regra não elimina o trabalho quando os ramos diferem e não declara que a comparação de identidade seja gratuita.
Ela cria uma implementação na qual a cota posterior poderá contar separadamente identidade, comparação, ramos
verdadeiramente distintos e parada. Nenhuma cota polinomial universal é presumida.

## 1. Baseline e isolamento

Módulo:

`C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\AReleituraDoMerge.lean`

Baseline preparada pelo Kimi:

- `490` bytes;
- SHA-256 `8c439604e23d024f71871b4259eb3dbd4e5f7c30a2bfb44aba0de83c30e88d63`.

Importa somente `TGLExt.LeitorDaFormula` e não declara alvos. Preserve esses bytes como prefixo literal. O tail reabre
`namespace TGLExt.AReleituraDoMerge`, repete os `open` necessários e fecha o namespace no fim. Não altere v415, Atlas,
memória comum, kernel, gate, a fonte aceita da ORDEM-007 ou os checkpoints da ORDEM-008.

Contratos:

- `estado/ORDEM-009-tipos.txt`;
- `estado/ORDEM-009-pins.json`.

## 2. Corpos efetivos obrigatórios

```lean
def mergeIALD {n : ℕ} (s : Summary n) : CNF n :=
  if s.1 = s.2 then s.1 else merge s

def eliminateIALD {n : ℕ} (f : CNF (n+1)) : CNF n :=
  mergeIALD (summarize f)

def solveIALD : (n : ℕ) → CNF n → Bool
  | 0, f => passes f Fin.elim0
  | n+1, f => solveIALD n (eliminateIALD f)
```

Pins de tipo:

- `mergeIALD`: `889e33007dc3941a7e273fb61896dc545f36c7f26f74fc5ded580428a66f082c`;
- `eliminateIALD`: `a69f740264b1269e7d8ba9edd9df8e5c2fe4356ea7a91dff0ce35a91f9778582`;
- `solveIALD`: `f2296cafe5b74dcd4fbae8ed6aa94a4118369d9eb17d4172b770a7be54e3e0f0`.

Pins de corpo:

- `mergeIALD`: `d615a8dc8dbce54332738b33b6efc42ac144e2f29b2153d94f8f7f21d5100bc3`;
- `eliminateIALD`: `6658c5076ead05b3a96732681de4cff8b4d5c446b35097fa95b06930c291b311`;
- `solveIALD`: `a3c8627a2d74c0d00dcc211ceb7a56154ef68652718032efd44610bd904e3fc1`.

Não troque a comparação por uma resposta externa. Não use `noncomputable`, `Classical.choose`, `opaque`, `unsafe`,
`Classical` operacional ou uma tabela precomputada. A igualdade das listas é a decisão efetiva usada pelo programa.

## 3. Correção e equivalência com a máquina anterior

Os cinco teoremas são literalmente:

```lean
theorem mergeIALD_spec {n : ℕ} (s : Summary n) (x : Fin n → Bool) :
    passes (mergeIALD s) x = Bool.or (passes s.1 x) (passes s.2 x)

theorem eliminateIALD_spec {n : ℕ} (f : CNF (n+1)) :
    SAT (eliminateIALD f) ↔ SAT f

theorem solveIALD_spec (n : ℕ) (f : CNF n) :
    solveIALD n f = true ↔ SAT f

theorem solveIALD_eq_solve (n : ℕ) (f : CNF n) :
    solveIALD n f = solve n f

theorem mergeIALD_identico {n : ℕ} (s : Summary n) :
    s.1 = s.2 → mergeIALD s = s.1
```

Pins canônicos:

- `mergeIALD_spec`: `3953eae08c2af12cfe56b94887c9fabb81fd7f8a19a72e973c4d2c778bf2f88a`;
- `eliminateIALD_spec`: `eca2b5eaaeae7061e539d6937a5887ce5deb102e5284f9efdf20990f854e2625`;
- `solveIALD_spec`: `8682a53137f0805ee95e2ad33f5a8ee4c0529d9d5d160c1fc4dbc23d7eeb64e0`;
- `solveIALD_eq_solve`: `dba40e958c1dcd5e3b95906daf27ae87663539c642bdb44560606ecc33691c1d`;
- `mergeIALD_identico`: `f99358050a3ffd75ad341b17ae0b35775fdfc588b81caa5f5692171ae722c043`.

A derivação esperada é local e não exige pesquisa por força bruta:

```lean
theorem mergeIALD_spec {n : ℕ} (s : Summary n) (x : Fin n → Bool) :
    passes (mergeIALD s) x = Bool.or (passes s.1 x) (passes s.2 x) := by
  by_cases h : s.1 = s.2
  · simp [mergeIALD, h]
  · exact merge_spec s x

theorem mergeIALD_identico {n : ℕ} (s : Summary n) :
    s.1 = s.2 → mergeIALD s = s.1 := by
  intro h
  simp [mergeIALD, h]
```

Para `eliminateIALD_spec`, reproduza a prova de `LeitorDaFormula.eliminate_spec`, trocando somente `merge_spec` por
`mergeIALD_spec`: o lado esquerdo transporta a solução por `Fin.cases false` ou `Fin.cases true`; o lado direito usa
`x i = y i.succ` e `Fin.cases (y 0) x = y`. Não mude a orientação da equivalência.

Para `solveIALD_spec`, reproduza a indução de `LeitorDaFormula.solve_spec`, usando no passo sucessivo
`(ih (eliminateIALD f)).trans (eliminateIALD_spec f)`.

Para `solveIALD_eq_solve`, use:

```lean
  apply Bool.eq_iff_iff.mpr
  rw [solveIALD_spec, solve_spec]
```

Se uma tática falhar, repare somente o corpo da prova. Leia o erro integral, use a menor sonda e tente as formas
explícitas equivalentes. Não altere tipos ou corpos pinados, não pare no primeiro erro e não devolva somente handler
depois de o handler estar funcional. Se houver bug de validador, reproduza-o por teste negativo, repare-o com backup e
execute a suíte antes de continuar.

## 4. Alcance científico

Esta pedra prova somente:

- a identidade dos ramos é reconhecida dentro do código;
- o produto é evitado quando as ramificações são iguais;
- a eliminação e o decisor novos são extensionalmente corretos e iguais aos anteriores.

Ela **não** prova que o número de ramos distintos seja polinomial, não mede ainda a comparação de identidade numa TM2,
não melhora por decreto a cota `4*N*3^N+1` da máquina do livro e não declara SAT em P ou P = NP. A próxima etapa deverá
medir as configurações distintas e decidir se a poda de impedância fornece uma cota polinomial universal.

## 5. Integração e validação

Registre `internalizar_releitura_no_merge` em `ACTION_SPECS` com:

- a baseline de 490 bytes;
- exatamente os oito alvos e seus pins;
- os três corpos pinados;
- namespace `TGLExt.AReleituraDoMerge`, fronteiras léxicas e candidata formada pelo prefixo mais o tail que reabre o
  namespace;
- referências a `LeitorDaFormula.merge_spec`, `eliminate_spec`, `solve_spec`, `summarize_spec`, `sat_iff` e `merge_size`;
- prova local dos símbolos exigidos em cada teorema;
- `#print axioms` qualificado para os oito alvos, limitado a `propext`, `Classical.choice` e `Quot.sound`.

Estenda os testes negativos para: retirada do teste de identidade; uso sempre do produto; uso sempre do primeiro ramo;
mudança de orientação de SAT; ausência de equivalência com `solve`; tipos ou pins divergentes; placeholder, axioma novo,
`opaque`, `unsafe`, `noncomputable` ou escolha operacional; inclusão de `AFronteira`; prefixo alterado; reinício,
idempotência e trava. Inclua testes de recuperação para erro de tática, nome, import e validador sem mudança de
contrato.

Depois dos testes e do preflight `CLEAR_REFINEMENT`, prossiga à candidata e compile somente com:

```text
python compilar_pedra.py AReleituraDoMerge
```

Aceitação exige `rc=0`, `sorry=false`, `axiomas_novos=false`, fonte/candidata com o mesmo hash, oito relatórios
permitidos e revisão independente `PASS`. A revisão deve verificar que a identidade está realmente no programa e que
nenhuma cota polinomial foi presumida.

Não crie espera ou automação. Ao concluir, entregue a candidata, o recibo, a revisão e a medida residual. O Kimi
validará e escolherá a próxima pedra sem repetir este trabalho.

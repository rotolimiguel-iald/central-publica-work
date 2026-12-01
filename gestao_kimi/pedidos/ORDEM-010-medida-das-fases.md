---
id: ORDEM-010
estado: NOVA
acao: medir_fases_distintas
modulo: AMedidaDasFases
titulo: Medida efetiva das comparações, identidades e ramos distintos
revisao: 1
---

# ORDEM 010 — medir as fases sem presumir cota polinomial

A ORDEM-009 está concluída: a identidade literal foi internalizada em `mergeIALD`, e `solveIALD` é correto e igual a
`solve`. Esta ordem acrescenta a instrumentação que faltava. Ela não repete a prova de correção nem reabre a ORDEM-008.

Cada aplicação de `mergeMedido` contará uma comparação. Se as ramificações forem iguais, contará uma identidade e zero
produtos. Se forem distintas, contará uma distinção e o número exato de pares produzidos. `solveMedido` acumulará essas
medidas na descida recursiva, sem mudar a resposta.

O resultado é uma medida efetiva do trabalho, não uma prova de que ela seja polinomial. A comparação, a produção das
ramificações e a parada ainda precisarão ser transportadas à TM2.

## 1. Baseline e isolamento

Módulo:

`C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\AMedidaDasFases.lean`

Baseline preparada pelo Kimi:

- `509` bytes;
- SHA-256 `6c08f55fd44e3268abfba5788440f729e7e4b51730a5f20ad439893dffdde2fe`.

Importa somente `AReleituraDoMerge` e não declara alvos. Preserve esses bytes como prefixo literal. O tail reabre
`namespace TGLExt.AMedidaDasFases`, repete os `open` necessários e fecha o namespace no fim. Não altere v415, Atlas,
memória comum, kernel, gate ou qualquer fonte aceita anteriormente.

Contratos:

- `estado/ORDEM-010-tipos.txt`;
- `estado/ORDEM-010-pins.json`.

## 2. Instrumentação efetiva obrigatória

A estrutura tem exatamente os quatro campos abaixo, na ordem escrita:

```lean
structure MedidaFase where
  comparacoes : ℕ
  identidades : ℕ
  distintas : ℕ
  produtos : ℕ
```

As quatro definições são exatamente:

```lean
def zeroMedida : MedidaFase :=
  ⟨0, 0, 0, 0⟩

def somaMedida (a b : MedidaFase) : MedidaFase :=
  ⟨a.comparacoes + b.comparacoes, a.identidades + b.identidades,
    a.distintas + b.distintas, a.produtos + b.produtos⟩

def mergeMedido {n : ℕ} (s : Summary n) : CNF n × MedidaFase :=
  if s.1 = s.2 then (s.1, ⟨1, 1, 0, 0⟩)
    else (merge s, ⟨1, 0, 1, s.1.length * s.2.length⟩)

def solveMedido : (n : ℕ) → CNF n → Bool × MedidaFase
  | 0, f => (passes f Fin.elim0, zeroMedida)
  | n+1, f =>
    let m := mergeMedido (summarize f)
    let r := solveMedido n (eliminateIALD f)
    (r.1, somaMedida m.2 r.2)
```

Pins de tipo:

- `zeroMedida`: `ee79944eb17146c02845ef3b0fa2e88fd209fcc7ece6409259cbde22e78e597e`;
- `somaMedida`: `a08503fc19093d2c161d800fb4d8c45cd98ad93b363f967cd60ff9a9a4f3c2c0`;
- `mergeMedido`: `514fb2f3198c901cd999fb34a050fc54afc13a134c23d32ecddc5018a1439de3`;
- `solveMedido`: `a45a21b7952685599b66e60ef494fbe94f9e85c2cf4c51ccd54e402d2addefd0`.

Pins de corpo:

- `zeroMedida`: `579188b96c6dba8e9426713cd486983e36e637e5ec30c7eb9a9c34e9adc24e04`;
- `somaMedida`: `20e50f43eaf6684ceb46ad73db594bdc79d36db9be7971b3708268444bd1551c`;
- `mergeMedido`: `0a0fbcbfb25b5d528841bdf19bc1d6dc329b975841b75b2d408d61f6d40a2a12`;
- `solveMedido`: `753c7dba5f03b435d9bed3d0f6f0e4a12b7a4fd075c2deae16fc9779b94ba02c`.

Não acrescente campos, não mude a recursão para outra fórmula e não use uma resposta externa. Não use
`noncomputable`, `Classical.choose`, `opaque`, `unsafe`, `sorry`, `admit` ou axioma novo.

## 3. Os seis teoremas e as provas determinadas

```lean
theorem mergeMedido_primeiro {n : ℕ} (s : Summary n) :
    (mergeMedido s).1 = mergeIALD s

theorem mergeMedido_identico {n : ℕ} (s : Summary n) :
    s.1 = s.2 → (mergeMedido s).2 = ⟨1, 1, 0, 0⟩

theorem mergeMedido_distinto {n : ℕ} (s : Summary n) :
    s.1 ≠ s.2 → (mergeMedido s).2 = ⟨1, 0, 1, s.1.length * s.2.length⟩

theorem solveMedido_primeiro (n : ℕ) (f : CNF n) :
    (solveMedido n f).1 = solveIALD n f

theorem solveMedido_correto (n : ℕ) (f : CNF n) :
    (solveMedido n f).1 = true ↔ SAT f

theorem solveMedido_eq_solve (n : ℕ) (f : CNF n) :
    (solveMedido n f).1 = solve n f
```

Pins canônicos:

- `mergeMedido_primeiro`: `d387bce05b0b052a51f88cdce13e1f6303826b514035433d749d42866e4e8581`;
- `mergeMedido_identico`: `9e7397be70c309acad44f8156c677a3a45bfb90e966e55a8cf8a55fbbb8827a2`;
- `mergeMedido_distinto`: `ff1066da80514119cefb788617dd258eb82eda30998e2523e1b7d187f1942121`;
- `solveMedido_primeiro`: `66bffc81768298b4a3b8373c1cd2176473ce6d400b2ef09d427fb12749a0c068`;
- `solveMedido_correto`: `197ffede07c5594fce8f2b6b3388ab3ecac5582e182a2eb46f9e65319abe0555`;
- `solveMedido_eq_solve`: `34083e03d792ae6d510b4ad233695beb02831528fd368a08f674ca7ca23df82a`.

Provas esperadas:

- `mergeMedido_primeiro`: `by_cases h : s.1 = s.2`; no ramo positivo use `simp [mergeMedido, mergeIALD, h]`; no
  negativo use a mesma simplificação. O primeiro componente deve ser exatamente o de `mergeIALD`.
- `mergeMedido_identico` e `mergeMedido_distinto`: introduza a hipótese e use `simp [mergeMedido, h]`.
- `solveMedido_primeiro`: indução sobre `n`; o zero é `rfl`; no sucessivo, a forma esperada após abrir as definições é
  `(solveMedido n (eliminateIALD f)).1 = solveIALD n (eliminateIALD f)`, fechada pela hipótese de indução.
- `solveMedido_correto`: reescreva por `solveMedido_primeiro` e aplique `solveIALD_spec`.
- `solveMedido_eq_solve`: reescreva por `solveMedido_primeiro` e depois por `solveIALD_eq_solve`.

Se uma tática falhar, leia o erro integral, faça a menor sonda e repare somente o corpo da prova. Pode usar
`change`, `show`, `simpa` ou termos explícitos equivalentes. Não mude tipos, campos, corpos ou pins, não pare no
primeiro erro e não devolva somente handler quando ele já funciona. Bugs de validador exigem teste de regressão,
backup, reparo local e suíte completa antes de continuar.

## 4. Alcance da medida

O teorema final desta pedra assegura que a instrumentação não muda a resposta. Os contadores têm significado direto:

- `comparacoes`: quantas decisões de identidade foram realizadas;
- `identidades`: quantas vezes o produto foi evitado por igualdade literal;
- `distintas`: quantas vezes os ramos eram realmente diferentes;
- `produtos`: quantos pares foram efetivamente gerados nesses ramos.

Isso não mede ainda todos os passos de uma TM2 e não prova uma cota polinomial para o número de fases. A próxima
etapa poderá usar esses contadores como a medida de impedância, mas deverá incluir `summarize`, a comparação, a
recursão, a leitura final e a escrita.

## 5. Registro e validação

Registre `medir_fases_distintas` em `ACTION_SPECS` com:

- a baseline de 509 bytes;
- a estrutura `MedidaFase`, as quatro definições e os seis teoremas, totalizando onze declarações;
- os dez pins de tipo e os quatro pins de corpo do sidecar;
- a estrutura exata com seus quatro campos como requisito lexical;
- namespace `TGLExt.AMedidaDasFases`, fronteiras léxicas e candidata formada pelo prefixo mais o tail que reabre o
  namespace;
- referências a `AReleituraDoMerge.mergeIALD`, `eliminateIALD`, `solveIALD`, `solveIALD_spec`,
  `solveIALD_eq_solve`, e `LeitorDaFormula.merge`, `merge_size`, `summarize`, `sat_iff` e `solve`;
- prova local dos símbolos exigidos em cada teorema;
- `#print axioms` qualificado para as onze declarações, limitado a `propext`, `Classical.choice` e `Quot.sound`.

Estenda os testes negativos para: contador removido ou trocado; produto contado em ramo idêntico; produto omitido em
ramo distinto; mudança da resposta; recursão sobre fórmula diferente; campo extra; tipo ou pin divergente;
placeholder, axioma novo, `opaque`, `unsafe`, `noncomputable` ou escolha operacional; inclusão de `AFronteira`;
prefixo alterado; reinício, idempotência e trava. Inclua testes de recuperação para tática, nome, import e validador
sem mudança de contrato.

Depois dos testes e do preflight `CLEAR_REFINEMENT`, prossiga à candidata e compile somente com:

```text
python compilar_pedra.py AMedidaDasFases
```

Aceitação exige `rc=0`, `sorry=false`, `axiomas_novos=false`, fonte/candidata com o mesmo hash, onze relatórios
permitidos e revisão independente `PASS`. A revisão deve conferir tanto a correção da resposta quanto a exatidão dos
contadores nos dois ramos. Não declare SAT em P ou P = NP.

Não crie espera ou automação. Ao concluir, entregue a candidata, o recibo, a revisão e a medida residual. O Kimi
validará e decidirá a rota da impedância sem repetir esta instrumentação.

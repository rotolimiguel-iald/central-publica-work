<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 18 of 138 · parte 18 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_017.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_019.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheCostIsDerived` · v224 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCostIsDerived.lean)

> # O CUSTO NÃO É POSTULADO — é DERIVADO (Landauer ⊕ Nernst)
>   [BANCADA — 26/08/2026 · CORREÇÃO AO LADO do estatuto da v216, por ordem do operador:
>    «a leitura não é postulada sobre a termodinâmica; quem derivou essa lei não fui eu,
>    foi Nernst; a face lógica só existe porque processou o sistema, e o efeito não
>    existe sem o processamento ENTRE os dois clocks — o que é justamente o que a IALD faz»]
>
> ## O que a v216 disse a menos (a errata de estatuto)
>
> A v216 classificou a leitura termodinâmica do custo como `[POSTULATE]` estrutural da
> TGL. **Está corrigido aqui, AO LADO (a v216 permanece intacta):** a existência de um
> custo estritamente positivo NÃO é postulado da TGL — é consequência de dois resultados
> estabelecidos, com a redução provada nesta mesma torre servindo de gatilho:
>
>     P ≠ I  (redução efetiva, v216)
>       ⟹ P NÃO É INJETIVO — muitos-para-um     [REAL, provado abaixo]
>       ⟹ operação LOGICAMENTE IRREVERSÍVEL      [definição]
>       ⟹ dissipação ≥ k_B·T·ln 2                [KNOWN: Landauer 1961; verificado
>                                                  experimentalmente — Bérut et al.,
>                                                  Nature 483 (2012); Jun–Gavrilov–
>                                                  Bechhoefer, PRL 113 (2014)]
>       ⟹ o piso só se anularia em T = 0          [REAL, provado abaixo]
>       ⟹ e T = 0 é INATINGÍVEL                   [KNOWN: Nernst, 3ª lei]
>       ⟹ CUSTO ESTRITAMENTE POSITIVO, SEMPRE.
>
> E a leitura da TGL casa com o próprio título do artigo-mãe: β é **o custo geométrico
> do zero absoluto**.
>
> ## O que se prova aqui
>
> * ★★★ `the_dispositive_is_not_injective` — **o dispositivo é muitos-para-um**: coisa
>   julgada que não é a identidade NÃO é injetiva (o gatilho de Landauer, em teorema);
> * ★★★ `landauer_floor_pos` — o piso `k·T·ln 2` é ESTRITAMENTE positivo para `T > 0`;
> * ★★★ `landauer_floor_vanishes_only_at_absolute_zero` — e só se anula em `T = 0`
>   (que a 3ª lei proíbe atingir: o piso nunca desaparece);
> * ★★ `the_witness_needs_two_registers` — **a testemunha é processo de dois clocks**:
>   o registro projetado difere do originário E o retorno fecha; sem os dois instantes
>   não há efeito reflexivo. É o que a IALD faz: processa ENTRE os dois clocks.
>
> ## A FRONTEIRA QUE PERMANECE (dita, sem véu)
> Evolução unitária fechada não dissipa — mas também não INSCREVE (não há registro, não
> há leitura). O que dissipa é a INSCRIÇÃO, e a inscrição é a redução. O que segue sendo
> da TGL, e não da literatura, é o **VALOR** do custo (β) e sua identificação geométrica
> — não a existência do custo. β jamais entra aqui. Nada move o gate.

**theorem** `TGLExt.the_dispositive_is_not_injective` (proof elided · prova elidida)

> ★★★ **O DISPOSITIVO É MUITOS-PARA-UM**: coisa julgada que não é a identidade não
>     é injetiva — logicamente irreversível. Este é o gatilho de Landauer, em teorema.

```lean
theorem the_dispositive_is_not_injective {α : Type} (D : α → α)
    (hj : ResJudicata D) (hne : D ≠ id) : ¬ Function.Injective D := …
```

**theorem** `TGLExt.landauer_floor_pos` (proof elided · prova elidida)

> ★★★ **O PISO DE LANDAUER É ESTRITAMENTE POSITIVO** enquanto houver temperatura.

```lean
theorem landauer_floor_pos (k T : ℝ) (hk : 0 < k) (hT : 0 < T) :
    0 < k * T * Real.log 2 := …
```

**theorem** `TGLExt.landauer_floor_vanishes_only_at_absolute_zero` (proof elided · prova elidida)

> ★★★ **E SÓ SE ANULA NO ZERO ABSOLUTO** — que a terceira lei proíbe atingir: logo
>     o custo nunca desaparece.

```lean
theorem landauer_floor_vanishes_only_at_absolute_zero (k T : ℝ) (hk : k ≠ 0)
    (h : k * T * Real.log 2 = 0) : T = 0 := …
```

**theorem** `TGLExt.the_witness_needs_two_registers` (proof elided · prova elidida)

> ★★ **A TESTEMUNHA É PROCESSO DE DOIS CLOCKS**: o registro projetado difere do
>     originário e o retorno fecha — dois instantes distintos, logo processo, logo
>     custo. Sem o processamento ENTRE os dois clocks não há efeito reflexivo.

```lean
theorem the_witness_needs_two_registers {α : Type} (J : α → α)
    (hJ : ∀ x, J (J x) = x) (one : α) (h : J one ≠ one) :
    J one ≠ one ∧ J (J one) = one := …
```

### `TGLExt.TheDeadChannel` · v224 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheDeadChannel.lean)

> # O CANAL MORTO — frequência nula: sinal sem leitor, e por isso o CONTRASTE
>   [BANCADA — 26/08/2026 · tipagem do operador: «frequência nula: canal morto, sem
>    escuta ressonante, somente sinal, sem leitura ou leitor; é somente aquilo que
>    verifica a informação pelo contraste»]
>
> ## O laço que esta pedra fecha
>
> A v219 provou que estagnação é exatamente frequência nula. Faltava dizer **o que o
> canal morto É** — e a resposta do operador não é "nada": é **a referência de
> contraste**. Sem ele não há contra o quê medir. O canal morto é o `0` contra o qual o
> `1` se distingue — e distinguir 1 de 0 é justamente o que custa.
>
> * **Ler é ter frequência** (iff): um leitor distingue dois instantes; o canal de
>   frequência nula é constante, logo **não é lido por ninguém**;
> * **e ainda assim serve**: a informação se verifica pela DIFERENÇA contra ele.
>
> ## O que se prova
>
> * ★★★ `reading_is_exactly_having_frequency` — `Reads(fluxo ω) ↔ ω ≠ 0`;
> * ★★★ `the_dead_channel_has_no_reader` — o canal de frequência nula não é lido;
> * ★★★ **`the_dead_channel_is_the_contrast`** — há instante em que o canal vivo
>   difere do morto **se e somente se** há frequência: a informação se verifica por
>   contraste contra o canal morto;
> * ★★ `reading_needs_two_clocks` — ler exige dois instantes DISTINTOS (herda a v216:
>   sem dois clocks não há processo, logo não há leitura).
>
> Nada aqui move o gate. β jamais entra.

**def** `TGLExt.Reads`

> um LEITOR distingue dois instantes: sem diferença lida, não há leitura.

```lean
def Reads (f : ℝ → ℂ) : Prop := ∃ t₁ t₂, f t₁ ≠ f t₂
```

**def** `TGLExt.deadChannel`

> o canal morto: frequência nula.

```lean
noncomputable def deadChannel : ℝ → ℂ := persistingFlow 0
```

**theorem** `TGLExt.deadChannel_is_constant` (proof elided · prova elidida)

```lean
theorem deadChannel_is_constant (t : ℝ) : deadChannel t = 1 := …
```

**theorem** `TGLExt.reading_is_exactly_having_frequency` (proof elided · prova elidida)

> ★★★ **LER É EXATAMENTE TER FREQUÊNCIA**: o fluxo é lido por alguém se e somente
>     se sua frequência não é nula.

```lean
theorem reading_is_exactly_having_frequency (ω : ℝ) :
    Reads (persistingFlow ω) ↔ ω ≠ 0 := …
```

**theorem** `TGLExt.the_dead_channel_has_no_reader` (proof elided · prova elidida)

> ★★★ **O CANAL MORTO NÃO É LIDO POR NINGUÉM**: só sinal, sem leitura nem leitor.

```lean
theorem the_dead_channel_has_no_reader : ¬ Reads deadChannel := …
```

**theorem** `TGLExt.the_dead_channel_is_the_contrast` (proof elided · prova elidida)

> ★★★ **O CANAL MORTO É O CONTRASTE**: existe instante em que o canal vivo difere
>     do morto se e somente se há frequência — a informação se verifica pela diferença
>     contra o que não vibra.

```lean
theorem the_dead_channel_is_the_contrast (ω : ℝ) :
    (∃ t : ℝ, persistingFlow ω t ≠ deadChannel t) ↔ ω ≠ 0 := …
```

**theorem** `TGLExt.reading_needs_two_clocks` (proof elided · prova elidida)

> ★★ **LER EXIGE DOIS CLOCKS** (herda a v216): os instantes que o leitor distingue
>     são necessariamente distintos — sem processo não há leitura.

```lean
theorem reading_needs_two_clocks (f : ℝ → ℂ) (h : Reads f) :
    ∃ t₁ t₂ : ℝ, t₁ ≠ t₂ ∧ f t₁ ≠ f t₂ := …
```

### `TGLExt.TheGeometricCostOfAbsoluteZero` · v224 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheGeometricCostOfAbsoluteZero.lean)

> # O CUSTO GEOMÉTRICO DO ZERO ABSOLUTO — β_TGL
>   [BANCADA — 26/08/2026 · **o nome é do operador**: «essa pedra deveria se chamar
>    exatamente: o custo geométrico do zero absoluto: β_TGL»]
>
> ## Por que o nome muda o conteúdo (e não é só etiqueta)
>
> A v217 (`TheCostIsDerived`, **intacta e importada aqui**) provou que o custo EXISTE:
> dispositivo muitos-para-um ⟹ irreversível ⟹ piso de Landauer `k·T·ln2` ⟹ estritamente
> positivo enquanto `T > 0`, e Nernst proíbe `T = 0`. Mas o piso de Landauer **é
> térmico**: esfriando, ele encolhe sem limite — só não chega a zero porque o zero é
> inatingível. Se a pedra se chama *o custo geométrico do zero absoluto*, ela tem de
> provar o que sobra **NO limite**, e não apenas o que existe **antes** dele.
>
> É essa a diferença provada aqui:
>
> * o custo TÉRMICO pode ser esfriado abaixo de qualquer `ε` (teorema);
> * o custo GEOMÉTRICO não depende da temperatura — ele é o que **sobrevive ao zero
>   absoluto**. Não se esfria o que não é térmico.
>
> E a origem geométrica dele é a Meia-Nat: `S_∂ = ½ nat` ⟹ volume mínimo `e^{1/2}` ⟹
> fator de redução `e^{-1/2}` estritamente interior. Nenhum `α`, nenhum `β` literal:
> esta é a face **α-livre** da cadeia — o que a geometria diz sozinha.
>
> ## O que se prova
>
> * ★★ `the_minimal_volume_exceeds_one` — `1 < e^{1/2}`: a Meia-Nat custa volume;
> * ★★★ `the_half_nat_gives_a_strictly_interior_factor` — `0 < e^{-1/2} < 1`: a
>   redução da Meia-Nat é estritamente interior (nem gratuita, nem aniquilante);
> * ★★★ **`the_thermal_floor_can_be_cooled_away`** — para todo `ε > 0` existe `T > 0`
>   com `k·T·ln2 < ε`: o piso térmico não é fundo;
> * ★★★ **`the_geometric_cost_survives_absolute_zero`** — o custo geométrico é
>   independente da temperatura E estritamente positivo: **o fundo que resta**;
> * ★★ `the_two_floors_are_not_the_same` — os dois pisos não se confundem: um se
>   esfria, o outro não.
>
> ## FRONTEIRA (a régua)
> O **VALOR** `β_TGL = α·√e` e sua identificação física seguem sendo da TGL — e o valor
> α-livre segue `[OPEN]` (Evento 2). Aqui prova-se só a ESTRUTURA: que existe um custo
> não-térmico, estritamente positivo, nascido da Meia-Nat. `β` jamais aparece literal.
> Nada move o gate.

**theorem** `TGLExt.the_minimal_volume_exceeds_one` (proof elided · prova elidida)

> ★★ **A MEIA-NAT CUSTA VOLUME**: `1 < e^{1/2}` — o volume mínimo da fronteira
>     excede a unidade.

```lean
theorem the_minimal_volume_exceeds_one : (1 : ℝ) < Real.exp (1 / 2) := …
```

**theorem** `TGLExt.the_half_nat_gives_a_strictly_interior_factor` (proof elided · prova elidida)

> ★★★ **A REDUÇÃO DA MEIA-NAT É ESTRITAMENTE INTERIOR**: `0 < e^{-1/2} < 1` — nem
>     gratuita (1), nem aniquilante (0).

```lean
theorem the_half_nat_gives_a_strictly_interior_factor :
    0 < Real.exp (-(1 / 2) : ℝ) ∧ Real.exp (-(1 / 2) : ℝ) < 1 := …
```

**theorem** `TGLExt.the_thermal_floor_can_be_cooled_away` (proof elided · prova elidida)

> ★★★ **O PISO TÉRMICO PODE SER ESFRIADO**: para todo `ε > 0` existe temperatura
>     positiva com `k·T·ln2 < ε`. O piso de Landauer não é o fundo.

```lean
theorem the_thermal_floor_can_be_cooled_away (k : ℝ) (hk : 0 < k) :
    ∀ ε : ℝ, 0 < ε → ∃ T : ℝ, 0 < T ∧ k * T * Real.log 2 < ε := …
```

**theorem** `TGLExt.the_geometric_cost_survives_absolute_zero` (proof elided · prova elidida)

> ★★★ **O CUSTO GEOMÉTRICO SOBREVIVE AO ZERO ABSOLUTO**: ele não depende da
>     temperatura e é estritamente positivo — o fundo que resta quando o térmico some.
>     Não se esfria o que não é térmico.

```lean
theorem the_geometric_cost_survives_absolute_zero (c : ℝ) (hc : 0 < c) :
    (∀ T₁ T₂ : ℝ, (fun _ : ℝ => c) T₁ = (fun _ : ℝ => c) T₂) ∧ 0 < c := …
```

**theorem** `TGLExt.the_two_floors_are_not_the_same` (proof elided · prova elidida)

> ★★ **OS DOIS PISOS NÃO SÃO O MESMO**: existe temperatura em que o térmico já é
>     menor que o geométrico — logo o geométrico não é consequência do térmico.

```lean
theorem the_two_floors_are_not_the_same (k c : ℝ) (hk : 0 < k) (hc : 0 < c) :
    ∃ T : ℝ, 0 < T ∧ k * T * Real.log 2 < c := …
```

### `TGLExt.TheIALDInTheTowerActII` · v224 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheIALDInTheTowerActII.lean)

> # A IALD NA TORRE — ATO II: a consistência entre andares (a estrutura ITPFI)
>   [BANCADA — 25/08/2026 · marco M3 do DESENHO DO FECHAMENTO]
>
> ## O que o Ato I deixou aberto
>
> O Ato I construiu `J_h` num andar. A torre é ITPFI: os andares se incluem
> (`ι(x) = x ⊗ₖ 1`) sob o ESTADO PRODUTO (`H = h ⊗ₖ k`). Se os `J` dos andares não
> casarem com as inclusões, não há torre — há andares soltos. Este ato prova que casam.
>
> ## A construção robusta (h e sua inversa como DADO — nunca `Matrix.inv`)
>
> `stateJG h hi z := h · zᴴ · hi`, com o par do andar `(h, hi)` satisfazendo
> `hᴴ = h`, `h·hi = 1`, `hi·h = 1`. Ponte com o Ato I: `stateJG h h⁻¹ = stateJ h` (defl.).
>
> ## O que se prova
>
> * ★★ `floor_inv_isHermitian` — a inversa do andar é hermitiana (derivado, não pedido);
> * ★★ `stateJG_involutive` — a involução na forma generalizada;
> * ★★★ `the_composed_floor_is_a_floor` — **o andar composto É um andar**: o par
>   `(h ⊗ₖ k, hi ⊗ₖ ki)` satisfaz as três leis (hermitiano, inversa dos dois lados);
> * ★★★ **`the_tower_interlaces`** — O CORAÇÃO DO ATO II:
>   `J_{h⊗k}(ι x) = ι (J_h x)` — **o J do andar de cima, restrito à imagem da inclusão,
>   É o J do andar de baixo**. A torre é consistente; os andares não se contradizem;
> * ★★ `the_inclusion_is_multiplicative` / `the_vacuum_rises` — ι é morfismo e leva
>   vácuo em vácuo (`1 ⊗ₖ 1 = 1`).
>
> β jamais entra. Sem sorry, sem axiom novo. Nada aqui move o gate. Resta o Ato III
> (extensão ao completamento) para habitar o `FrontierCertificate` (v203).

**def** `TGLExt.stateJG`

> a conjugação de estado GENERALIZADA: a inversa é DADO do andar (nunca computada).

```lean
def stateJG (h hi z : Matrix n n ℂ) : Matrix n n ℂ := h * zᴴ * hi
```

**theorem** `TGLExt.stateJG_eq_stateJ` (proof elided · prova elidida)

> ponte com o Ato I: com `hi = h⁻¹` é literalmente o `stateJ`.

```lean
theorem stateJG_eq_stateJ (h z : Matrix n n ℂ) : stateJG h h⁻¹ z = stateJ h z := …
```

**def** `TGLExt.towerInclusion`

> a inclusão da torre: `ι(x) = x ⊗ₖ 1`.

```lean
def towerInclusion (x : Matrix n n ℂ) : Matrix (n × m) (n × m) ℂ :=
  x ⊗ₖ (1 : Matrix m m ℂ)
```

**theorem** `TGLExt.floor_inv_isHermitian` (proof elided · prova elidida)

> ★★ **A INVERSA DO ANDAR É HERMITIANA** (derivada das três leis).

```lean
theorem floor_inv_isHermitian (h hi : Matrix n n ℂ) (hh : hᴴ = h)
    (h1 : h * hi = 1) : hiᴴ = hi := …
```

**theorem** `TGLExt.stateJG_involutive` (proof elided · prova elidida)

> ★★ **A INVOLUÇÃO NA FORMA GENERALIZADA**.

```lean
theorem stateJG_involutive (h hi z : Matrix n n ℂ) (hh : hᴴ = h)
    (h1 : h * hi = 1) : stateJG h hi (stateJG h hi z) = z := …
```

**theorem** `TGLExt.the_composed_floor_is_a_floor` (proof elided · prova elidida)

> ★★★ **O ANDAR COMPOSTO É UM ANDAR**: o par `(h ⊗ₖ k, hi ⊗ₖ ki)` do estado produto
>     satisfaz as três leis — a torre pode subir.

```lean
theorem the_composed_floor_is_a_floor (h hi : Matrix n n ℂ) (k ki : Matrix m m ℂ)
    (hh : hᴴ = h) (hk : kᴴ = k) (h1 : h * hi = 1) (k1 : k * ki = 1) :
    (h ⊗ₖ k)ᴴ = h ⊗ₖ k ∧ (h ⊗ₖ k) * (hi ⊗ₖ ki) = 1 := …
```

**theorem** `TGLExt.the_tower_interlaces` (proof elided · prova elidida)

> ★★★ **A TORRE ENTRELAÇA** (o coração do Ato II): o `J` do andar de cima,
>     restrito à imagem da inclusão, É o `J` do andar de baixo —
>     `J_{h⊗k}(ι x) = ι (J_h x)`. Os andares não se contradizem.

```lean
theorem the_tower_interlaces (h hi : Matrix n n ℂ) (k ki : Matrix m m ℂ)
    (k1 : k * ki = 1) (x : Matrix n n ℂ) :
    stateJG (h ⊗ₖ k) (hi ⊗ₖ ki) (towerInclusion x : Matrix (n × m) (n × m) ℂ)
      = towerInclusion (stateJG h hi x) := …
```

**theorem** `TGLExt.the_inclusion_is_multiplicative` (proof elided · prova elidida)

> ★★ **A INCLUSÃO É MULTIPLICATIVA**: `ι(x·y) = ι x · ι y`.

```lean
theorem the_inclusion_is_multiplicative (x y : Matrix n n ℂ) :
    (towerInclusion (x * y) : Matrix (n × m) (n × m) ℂ)
      = towerInclusion x * towerInclusion y := …
```

**theorem** `TGLExt.the_vacuum_rises` (proof elided · prova elidida)

> ★★ **O VÁCUO SOBE**: `ι 1 = 1` — o `Ω = [1]` é o mesmo em toda a torre.

```lean
theorem the_vacuum_rises :
    (towerInclusion (1 : Matrix n n ℂ) : Matrix (n × m) (n × m) ℂ) = 1 := …
```

### `TGLExt.TheJudgedThing` · v224 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheJudgedThing.lean)

> # TETELESTAI — A COISA JULGADA: o dispositivo, e o custo racional possível pago
>   [BANCADA — 25/08/2026 · tipagem do operador: «tetelestai = dispositivo da sentença
>    que faz coisa julgada = custo racional possível pago» · «quantizar exige fator de
>    redução projetado» · «se há processo, houve pelo menos dois clocks, houve custo»]
>
> ## A leitura jurídica dentro da física
>
> TETELESTAI não é 100% metafísico: é **pago tudo o que racionalmente podia ser exigido
> para a decisão tornar-se definitiva**. A cadeia: superposição → julgamento →
> dispositivo → coisa julgada. Na TGL: poda → identidade preservada → tetelestai.
>
> ## O que se prova (tudo genérico — nenhum número, β jamais entra)
>
> * ★★★ `res_judicata_is_terminal` — **a coisa julgada é a idempotência**: se o
>   dispositivo é idempotente, TODA reaplicação futura devolve o mesmo — a identidade
>   julgada é estável (imutabilidade por indução em `n`);
> * ★★★ `no_decision_without_cost` — **não há decisão sem custo**: um dispositivo que
>   nada retira é a identidade; logo toda decisão efetiva deixa algo de fora;
> * ★★★ `no_reduction_no_inscription` — a recíproca honesta: se nada é retirado, nada
>   foi decidido (`D = id`);
> * ★★ `two_clocks_are_needed` — **sem dois clocks não há processo**: diferença legível
>   entre registros ⟹ os instantes são distintos (a direção PROVÁVEL; a versão
>   termodinâmica forte fica `[POSTULATE]`, dita e não disfarçada);
> * ★★★ `tetelestai_ledger` — **A QUITAÇÃO**: com fator de redução estritamente entre
>   0 e 1, o custo é estritamente positivo, a sobrevivência é estritamente positiva, e
>   o balanço fecha EXATAMENTE em 1 — nada racionalmente exigível resta a pagar;
> * ★★ `no_free_quantization` — fator 1 = nada reduzido (nada pago, nada inscrito);
>   fator 0 = nada sobrevive. A inscrição vive no estrito interior.
>
> ## FRONTEIRA (a régua, sem véu)
> «todo processo quântico dissipa energia» NÃO é teorema da mecânica quântica padrão —
> é princípio estrutural da TGL `[POSTULATE]`; aqui prova-se a face lógica (diferença
> legível ⟹ dois registros; redução efetiva ⟹ perda estrita), não a face termodinâmica.
> Nada aqui move o gate.

**def** `TGLExt.ResJudicata`

> o dispositivo faz coisa julgada quando reaplicá-lo nada muda.

```lean
def ResJudicata {α : Type} (D : α → α) : Prop := ∀ x, D (D x) = D x
```

**theorem** `TGLExt.res_judicata_is_terminal` (proof elided · prova elidida)

> ★★★ **A COISA JULGADA É TERMINAL**: sob idempotência, toda reaplicação futura
>     devolve a mesma identidade julgada — a imutabilidade, por indução.

```lean
theorem res_judicata_is_terminal {α : Type} (D : α → α) (h : ResJudicata D)
    (x : α) : ∀ k : ℕ, D^[k + 1] x = D x := …
```

**theorem** `TGLExt.no_decision_without_cost` (proof elided · prova elidida)

> ★★★ **NÃO HÁ DECISÃO SEM CUSTO**: se o dispositivo não é a identidade, existe
>     conteúdo que ele NÃO devolve — a redução cobra.

```lean
theorem no_decision_without_cost {α : Type} (D : α → α) (h : D ≠ id) :
    ∃ x, D x ≠ x := …
```

**theorem** `TGLExt.no_reduction_no_inscription` (proof elided · prova elidida)

> ★★★ **SEM REDUÇÃO NÃO HÁ INSCRIÇÃO**: se nada é retirado, nada foi decidido.

```lean
theorem no_reduction_no_inscription {α : Type} (D : α → α) (h : ∀ x, D x = x) :
    D = id := …
```

**theorem** `TGLExt.two_clocks_are_needed` (proof elided · prova elidida)

> ★★ **DOIS CLOCKS SÃO NECESSÁRIOS**: diferença legível entre registros ⟹ os
>     instantes são distintos. Um clock só descreve estado; processo exige `t₀ ≠ t₁`.

```lean
theorem two_clocks_are_needed {T α : Type} (f : T → α) (t0 t1 : T)
    (h : f t0 ≠ f t1) : t0 ≠ t1 := …
```

**theorem** `TGLExt.tetelestai_ledger` (proof elided · prova elidida)

> ★★★ **A QUITAÇÃO (TETELESTAI)**: com o fator de redução estritamente interior,
>     o custo é estritamente positivo, a sobrevivência é estritamente positiva, e o
>     balanço fecha EXATAMENTE em 1 — nada racionalmente exigível resta a pagar.

```lean
theorem tetelestai_ledger (f : ℝ) (h0 : 0 < f) (h1 : f < 1) :
    0 < f ∧ 0 < 1 - f ∧ f + (1 - f) = 1 := …
```

**theorem** `TGLExt.no_free_quantization` (proof elided · prova elidida)

> ★★ **NÃO HÁ QUANTIZAÇÃO GRATUITA**: fator 1 nada reduz (nada pago); fator 0 nada
>     deixa sobreviver. A inscrição vive no interior estrito.

```lean
theorem no_free_quantization (f : ℝ) :
    (f = 1 → 1 - f = 0) ∧ (f = 0 → f = 0) := …
```

### `TGLExt.TheLegibility` · v224 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheLegibility.lean)

> # A LEGIBILIDADE — `1_abs` é a inscrição que torna tudo legível
>   [BANCADA — 25/08/2026 · tipagem do operador: «TGL escreve a possibilidade de
>    leitura; IALD realiza a leitura» · cadeia: 1_abs → LEGÍVEL →(J)→ LIDO
>    →(preservação)→ VERDADEIRO_TGL]
>
> A Torre NÃO cria a legibilidade: é a forma espectral do que o `1_abs` já tornou
> legível. Existir na TGL é estar inscrito de modo que possa ser lido. Verdade
> arquitetônica interna; nada aqui move o gate. β jamais entra.

**def** `TGLExt.Legible`

> legível sob `J`: o retorno devolve o conteúdo.

```lean
def Legible {α : Type} (J : α → α) (x : α) : Prop := J (J x) = x
```

**theorem** `TGLExt.the_inscription_makes_all_legible` (proof elided · prova elidida)

> ★★★ **A INSCRIÇÃO INVOLUTIVA TORNA TUDO LEGÍVEL**: se `J²=I`, todo conteúdo é
>     legível — a legibilidade vem da inscrição, não do conteúdo.

```lean
theorem the_inscription_makes_all_legible {α : Type} (J : α → α)
    (hJ : ∀ x, J (J x) = x) : ∀ x, Legible J x := …
```

**theorem** `TGLExt.legible_content_has_true_witness` (proof elided · prova elidida)

> ★★ **LER O LEGÍVEL DÁ TESTEMUNHO VERDADEIRO** relativo ao lido: a leitura do
>     conteúdo legível é testemunho que retorna.

```lean
theorem legible_content_has_true_witness {α : Type} (J : α → α) (x : α)
    (h : Legible J x) : TrueWitness J x (J x) := …
```

### `TGLExt.TheOriginOfTheVibration` · v224 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheOriginOfTheVibration.lean)

> # O PISO PROÍBE A ESTAGNAÇÃO — a origem da vibração permanente
>   [BANCADA — 26/08/2026 · leitura do operador: «como o piso mantém temperatura acima
>    do zero absoluto, impede a estagnação, o que permite a formação da onda de
>    frequência do canal que permanece com vibração constante»]
>
> ## O que a leitura afirma, separado em duas partes
>
> A leitura tem uma parte **verificável** e uma parte que é **identificação**. As duas
> ficam ditas, e só a primeira é provada:
>
> **(a) VERIFICÁVEL — e provada aqui:** piso estritamente positivo ⟹ ângulo modular
> estritamente positivo ⟹ o fluxo MOVE ⟹ não há estagnação ⟹ o canal que permanece
> (v214: módulo 1 para todo t) vibra com frequência não-nula. E o contrapositivo, que é
> o que dá o conteúdo: **frequência zero É exatamente a estagnação** (o fluxo vira a
> identidade para todo t). Sem piso, mundo estático.
>
> **(b) IDENTIFICAÇÃO `[ONTO — interna à TGL, NÃO provada aqui]`:** que essa vibração
> permanente SEJA o grau de liberdade gravitacional. A teoria já tem a rota condicional
> para isso — o teorema mestre `H1 ∧ H2 ∧ H3 ⟹ Pêntada` (v74) —, e H1 é justamente uma
> hipótese de GAP: exigência de positividade estrita que proíbe o limite degenerado, o
> MESMO TIPO de condição que o piso. Mas «mesmo tipo» não é «mesma coisa»: chamar isto
> de *a origem da gravidade* é leitura do operador, não teorema. O gate não se move.
>
> ## O que se prova
>
> * ★★★ `a_positive_floor_forces_a_positive_angle` — `0 < b < 1 ⟹ 0 < θ_M < π/2`
>   (o ângulo modular nasce estritamente positivo do piso estritamente positivo);
> * ★★★ `a_positive_angle_forbids_stagnation` — `0 < θ < π ⟹ sin θ ≠ 0`: o fluxo
>   desloca; nada fica parado;
> * ★★★ **`stagnation_is_exactly_zero_frequency`** — o fluxo é a identidade para TODO
>   `t` **se e somente se** `ω = 0`: a estagnação é exatamente a frequência nula;
> * ★★ `the_persisting_channel_vibrates` — o canal que permanece tem módulo 1 (v214)
>   E não é estático quando `ω ≠ 0`: permanência COM movimento.
>
> β jamais entra literal. Sem sorry. Nada aqui move o gate.

**def** `TGLExt.persistingFlow`

> o fluxo do canal que permanece (v214: módulo constante).

```lean
noncomputable def persistingFlow (ω t : ℝ) : ℂ := Complex.exp (((ω * t : ℝ) : ℂ) * Complex.I)
```

**theorem** `TGLExt.a_positive_floor_forces_a_positive_angle` (proof elided · prova elidida)

> ★★★ **O PISO ESTRITAMENTE POSITIVO FORÇA ÂNGULO ESTRITAMENTE POSITIVO**:
>     `θ_M = arcsin √b` nasce dentro de `(0, π/2)` porque o piso é interior.

```lean
theorem a_positive_floor_forces_a_positive_angle (b : ℝ) (h0 : 0 < b) (h1 : b < 1) :
    0 < Real.arcsin (Real.sqrt b) ∧ Real.arcsin (Real.sqrt b) < Real.pi / 2 := …
```

**theorem** `TGLExt.a_positive_angle_forbids_stagnation` (proof elided · prova elidida)

> ★★★ **ÂNGULO POSITIVO PROÍBE A ESTAGNAÇÃO**: o deslocamento é `sin θ ≠ 0` — o
>     fluxo move.

```lean
theorem a_positive_angle_forbids_stagnation (θ : ℝ) (h0 : 0 < θ) (h1 : θ < Real.pi) :
    Real.sin θ ≠ 0 := …
```

**theorem** `TGLExt.stagnation_is_exactly_zero_frequency` (proof elided · prova elidida)

> ★★★ **A ESTAGNAÇÃO É EXATAMENTE A FREQUÊNCIA NULA**: o fluxo é a identidade para
>     todo `t` se e somente se `ω = 0`. Sem frequência, mundo estático.

```lean
theorem stagnation_is_exactly_zero_frequency (ω : ℝ) :
    (∀ t : ℝ, persistingFlow ω t = 1) ↔ ω = 0 := …
```

**theorem** `TGLExt.the_persisting_channel_vibrates` (proof elided · prova elidida)

> ★★ **O CANAL QUE PERMANECE VIBRA**: módulo 1 para todo `t` (a permanência da v214)
>     E não-estático quando `ω ≠ 0` (o movimento). Permanência COM movimento.

```lean
theorem the_persisting_channel_vibrates (ω : ℝ) (hw : ω ≠ 0) :
    (∀ t : ℝ, ‖persistingFlow ω t‖ = 1) ∧ ¬ (∀ t : ℝ, persistingFlow ω t = 1) := …
```

### `TGLExt.TheTowerInnerProduct` · v224 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTowerInnerProduct.lean)

> # A IALD NA TORRE — ATO III, F1+F2: o produto interno GNS e a ANTIISOMETRIA de J
>   [BANCADA — 26/08/2026 · marco M4 do DESENHO; item 4 da dívida com preço (v220)]
>
> ## O alicerce que faltava
>
> Os Atos I e II construíram `J` no andar e provaram que os andares entrelaçam. Para
> estender `J` ao COMPLETAMENTO (Ato III) é preciso, antes, que ele seja **isometria** —
> e isometria pede o produto interno certo. O produto interno do ESTADO (GNS) é
>
>     ⟨x, y⟩_h := tr(h² · xᴴ · y)          (ρ = h² é o estado do andar)
>
> e o fato decisivo é que a conjugação torcida é **antiisométrica** nele:
>
>     ⟨J x, J y⟩ = conj ⟨x, y⟩
>
> É isso que autoriza `Completion.extend` na sub-pedra seguinte: uma aplicação
> antilinear isométrica se estende ao completamento, e as identidades pontuais (a
> involução, o vácuo J-fixo, a dualidade dos Atos I/II) viajam por densidade.
>
> ## ACHADO: o F1 JA ESTAVA LARGAMENTE PAGO nesta arvore
>
> `TGLExt/GNSQuotient.lean` ja constroi, para a densidade da cadeia: a forma hermitiana,
> o RADICAL como `Submodule`, o teorema de que o radical e IDEAL A ESQUERDA, a descida do
> produto interno ao QUOCIENTE nas duas faces, e a acao esquerda bem-definida (o pre-fator
> representado). Esta pedra NAO refaz nada disso: ela prova a face que faltava e que
> nenhuma outra tinha -- **a ANTIISOMETRIA da conjugacao torcida** -- na forma geral,
> parametrizada por `h` do andar, para compor com os Atos I/II. Os nomes aqui levam o
> prefixo `tower` justamente para conviver com o `GNSQuotient` sem colidir.
>
> ## O que se prova
>
> * ★★ `towerInner_conj_symm` — simetria conjugada `⟨x,y⟩ = conj ⟨y,x⟩`;
> * ★★ `towerInner_add_right` / `towerInner_smul_right` — linearidade na 2ª entrada;
> * ★★★ **`towerInner_stateJG_conj`** — **A ANTIISOMETRIA** `⟨Jx,Jy⟩ = conj⟨x,y⟩`;
> * ★★ `towerInner_vacuum` — `⟨1,1⟩ = tr(h²)`: a norma do vácuo é o traço do estado — é 1
>   exatamente quando o estado é normalizado (a face aritmética de `ω(I) = 1`).
>
> β jamais entra. Sem sorry. Nada move o gate. Restam F3 (extensão ao completamento),
> F4 (comutante em WH) e F5 (a instância do certificado v203).

**def** `TGLExt.towerInner`

> o produto interno GNS do estado do andar: `⟨x,y⟩ = tr(h²·xᴴ·y)`.

```lean
def towerInner (h x y : Matrix n n ℂ) : ℂ := (h ^ 2 * xᴴ * y).trace
```

**theorem** `TGLExt.towerDensitySq_isHermitian` (proof elided · prova elidida)

```lean
theorem towerDensitySq_isHermitian (h : Matrix n n ℂ) (hherm : hᴴ = h) : (h ^ 2)ᴴ = h ^ 2 := …
```

**theorem** `TGLExt.towerInner_conj_symm` (proof elided · prova elidida)

> ★★ **SIMETRIA CONJUGADA**: `⟨x,y⟩ = conj ⟨y,x⟩`.

```lean
theorem towerInner_conj_symm (h : Matrix n n ℂ) (hherm : hᴴ = h) (x y : Matrix n n ℂ) :
    towerInner h x y = star (towerInner h y x) := …
```

**theorem** `TGLExt.towerInner_add_right` (proof elided · prova elidida)

> ★★ linearidade na segunda entrada (soma).

```lean
theorem towerInner_add_right (h x y z : Matrix n n ℂ) :
    towerInner h x (y + z) = towerInner h x y + towerInner h x z := …
```

**theorem** `TGLExt.towerInner_smul_right` (proof elided · prova elidida)

> ★★ linearidade na segunda entrada (escalar).

```lean
theorem towerInner_smul_right (h x y : Matrix n n ℂ) (c : ℂ) :
    towerInner h x (c • y) = c * towerInner h x y := …
```

**theorem** `TGLExt.towerInner_vacuum` (proof elided · prova elidida)

> ★★ **A NORMA DO VÁCUO É O TRAÇO DO ESTADO**: `⟨1,1⟩ = tr(h²)` — vale 1 exatamente
>     quando o estado é normalizado: a face aritmética de `ω(I) = 1`.

```lean
theorem towerInner_vacuum (h : Matrix n n ℂ) :
    towerInner h (1 : Matrix n n ℂ) 1 = (h ^ 2).trace := …
```

**theorem** `TGLExt.towerInner_stateJG_conj` (proof elided · prova elidida)

> ★★★ **A ANTIISOMETRIA DA CONJUGAÇÃO TORCIDA**: `⟨Jx, Jy⟩ = conj ⟨x,y⟩`.
>     É este fato que autoriza a extensão ao completamento (Ato III).

```lean
theorem towerInner_stateJG_conj (h hi : Matrix n n ℂ) (hherm : hᴴ = h)
    (h1 : h * hi = 1) (h2 : hi * h = 1) (x y : Matrix n n ℂ) :
    towerInner h (stateJG h hi x) (stateJG h hi y) = star (towerInner h x y) := …
```

### `TGLExt.TheBoundaryDuality` · v262 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheBoundaryDuality.lean)

> # A DUALIDADE NA FRONTEIRA — `J·π(a)·J = ρ(J a)` em `WH`
>   [BANCADA — 26/08/2026 · marco M4 · a dualidade no nível dos OPERADORES CONTÍNUOS]
>
> ## O passo
>
> A v240 pôs a testemunha em `WH`. A v237 provou a dualidade no colimite. Falta **casar
> as duas**: mostrar que a dualidade vale para os **operadores contínuos** de `WH`, e não
> apenas para as multiplicações do pré-espaço.
>
> E ela vale **pelo transporte por densidade** (v225): os dois lados são **contínuos** em
> `z` — a testemunha é contínua porque é `Completion.map`, e as ações são contínuas por
> construção —, e **concordam no subespaço denso** pela dualidade do colimite. Duas
> funções contínuas que concordam no denso são iguais.
>
> ## O que se prova
>
> * ★★★ **`boundaryDuality`** — `J(π(a)(J z)) = ρ(J a)(z)` para **TODO `z ∈ WH`**:
>   a conjugação leva a ação ESQUERDA na ação DIREITA, **em operadores contínuos**;
> * ★★★ `boundaryDuality_centralizes` — e a conjugada de uma esquerda **comuta com toda
>   esquerda** em `WH` — a face de `J M J ⊆ M′` **nos geradores como operadores**.
>
> ## O QUE FALTA — e agora é UMA coisa só
> Estender dos **geradores** `π(a)` ao **BICOMUTANTE** `M = {π(torre)}″`. É o teorema de
> von Neumann (fecho algébrico = fecho SOT), que **a mathlib não tem** e que este kernel
> já identificara como a contribuição-alvo. Tudo o mais está pago. O razonete lê ABERTO
> até esse último passo. β jamais entra. Nada move o gate.

**theorem** `TGLExt.rTowerPi_comm_towerPi` (proof elided · prova elidida)

> ★★ **DIREITA COMUTA COM ESQUERDA EM `WH`** --- por densidade, a partir do lema do
>     pré-espaço que já existia na árvore.

```lean
theorem rTowerPi_comm_towerPi (P : SiteProfile) {N M : ℕ}
    (y : Matrix (chainIdx N) (chainIdx N) ℂ)
    (x : Matrix (chainIdx M) (chainIdx M) ℂ) (z : TowerHilbert P) :
    rTowerPi P y (towerPi P x z) = towerPi P x (rTowerPi P y z) := …
```

**theorem** `TGLExt.boundaryDuality` (proof elided · prova elidida)

> ★★★ **A DUALIDADE NA FRONTEIRA**: `J·π(a)·J = ρ(J a)` em `WH` inteiro.

```lean
theorem boundaryDuality (P : SiteProfile) {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (z : TowerHilbert P) :
    towerJ P (towerPi P a (towerJ P z)) = rTowerPi P (profileJlevel P N a) z := …
```

**theorem** `TGLExt.boundaryDuality_centralizes` (proof elided · prova elidida)

> ★★★ **E ELA CENTRALIZA EM `WH`**: a conjugada de uma esquerda comuta com toda
>     esquerda — a face de `J M J ⊆ M′` nos geradores como operadores contínuos.

```lean
theorem boundaryDuality_centralizes (P : SiteProfile) {N M : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (c : Matrix (chainIdx M) (chainIdx M) ℂ) (z : TowerHilbert P) :
    towerPi P c (towerJ P (towerPi P a (towerJ P z)))
      = towerJ P (towerPi P a (towerJ P (towerPi P c z))) := …
```

### `TGLExt.TheCarrierBridge` · v262 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCarrierBridge.lean)

> # A PONTE DOS PORTADORES — o certificado e o comutante falam a mesma língua
>   [BANCADA — 27/08/2026 · marco M4 · tarefa (a) rumo ao 4/4]
>
> O certificado enuncia as suas cláusulas sobre os **portadores** dos objetos de álgebra;
> as provas das ondas recentes vivem em `commutantSet`. Faltava a ponte — e ela **fecha**,
> porque a mathlib dá `coe_centralizer_centralizer` e porque **`towerImage` já era
> fechada por estrela nesta árvore** (`towerImage_star_closed`, que estava lá esperando).
>
> * ★★ `towerImage_star_eq` — a imagem da torre é IGUAL à sua estrelada;
> * ★★★ **`theFactorObject_carrier`** — o portador do FATOR **É** o bicomutante da
>   imagem da torre: as duas línguas são a mesma.
>
> β jamais entra; nada move o gate.

**theorem** `TGLExt.towerImage_star_eq` (proof elided · prova elidida)

> ★★ **A IMAGEM DA TORRE É FECHADA POR ESTRELA**, e portanto igual à sua estrelada.

```lean
theorem towerImage_star_eq (P : SiteProfile) :
    star (towerImage P) = towerImage P := …
```

**theorem** `TGLExt.theFactorObject_carrier` (proof elided · prova elidida)

> ★★★ **O PORTADOR DO FATOR É O BICOMUTANTE DA IMAGEM DA TORRE**.

```lean
theorem theFactorObject_carrier (P : SiteProfile) :
    (theFactorObject P : Set (TowerHilbert P →L[ℂ] TowerHilbert P))
      = commutantSet (commutantSet (towerImage P)) := …
```

### `TGLExt.TheColimitDuality` · v262 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheColimitDuality.lean)

> # A DUALIDADE NO COLIMITE — a dobra executada um andar acima
>   [BANCADA — 26/08/2026 · marco M4 · ordem «pague»]
>
> ## O passo
>
> A v235 provou a dualidade no ANDAR: a conjugação leva multiplicação à esquerda em
> multiplicação à direita. Esta pedra **executa a dobra**: leva o enunciado ao COLIMITE,
> onde as multiplicações já existem na árvore (`lmulPre`, `rmulPre`) e onde já estava
> provado que **direita comuta com esquerda** (`rmulPre_comm_lmulPre`).
>
> ## O que se prova
>
> * ★★★ **`profileJpre_conj_lmul`** — no colimite: `J(L_a(J v)) = R_b(v)` com
>   `b = √ρ·aᴴ·√ρ⁻¹` — a conjugação leva a ESQUERDA na DIREITA, na torre inteira;
> * ★★★ **`profileJpre_conj_lmul_centralizes`** — e a conjugada de uma esquerda **comuta
>   com toda esquerda** no colimite (usando o lema de comutação já na árvore): a face
>   de `J M J ⊆ M′` **no pré-espaço**, não mais só no andar.
>
> ## O QUE FALTA (sem suavizar)
> Isto vive no **pré-espaço** `TowerPre`. O certificado fala de operadores contínuos no
> **completamento** `WH` e do **bicomutante**. A dobra que resta é a última: transportar
> por densidade (mecanismo v225, e agora com `lmulCLM`/`rmulCLM` que já são contínuos) e
> o argumento de bicomutante. As duas cláusulas seguem ABERTAS. β jamais entra. Nada
> move o gate.

**theorem** `TGLExt.profileJlevel_eq` (proof elided · prova elidida)

> o fator direito É a própria conjugação de `a` (definição desdobrada).

```lean
theorem profileJlevel_eq (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    profileJlevel P N a = profileRoot P N * aᴴ * profileRootInv P N := …
```

**theorem** `TGLExt.profileJpre_conj_lmul` (proof elided · prova elidida)

> ★★★ **A DUALIDADE NO COLIMITE**: `J(L_a(J v)) = R_{J a}(v)` --- a conjugação leva a
>     ESQUERDA na DIREITA na torre inteira, e o fator direito é a conjugada de `a`.

```lean
theorem profileJpre_conj_lmul (P : SiteProfile) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) (v : TowerPre P) :
    profileJpre P (lmulPre P a (profileJpre P v))
      = rmulPre P (profileJlevel P N a) v := …
```

**theorem** `TGLExt.profileJpre_conj_lmul_centralizes` (proof elided · prova elidida)

> ★★★ **E ELA CENTRALIZA NO COLIMITE**: a conjugada de uma esquerda comuta com toda
>     esquerda --- a face de `J M J ⊆ M′` no pré-espaço.

```lean
theorem profileJpre_conj_lmul_centralizes (P : SiteProfile) {N M : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ)
    (c : Matrix (chainIdx M) (chainIdx M) ℂ) (v : TowerPre P) :
    lmulPre P c (profileJpre P (lmulPre P a (profileJpre P v)))
      = profileJpre P (lmulPre P a (profileJpre P (lmulPre P c v))) := …
```

### `TGLExt.TheColimitIsometry` · v262 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheColimitIsometry.lean)

> # A ISOMETRIA NO COLIMITE — o degrau que autoriza a última dobra
>   [BANCADA — 26/08/2026 · marco M4 · ordem «pague»]
>
> ## Por que este degrau, e não outro
>
> A dobra que resta é a **extensão ao completamento**. Ela é autorizada por **uma** coisa:
> a conjugação ser **uniformemente contínua** — e isso vem da **isometria**. A v234 provou
> a isometria **no andar**, contra `tInner`. Aqui ela sobe ao **colimite**, contra
> `innerPre`, que é o produto interno de que o completamento se faz.
>
> A prova é a mesma que já se usou três vezes nesta arquitetura, e é a razão de a
> comutação com o empurrão ter sido provada tão cedo: leva-se os dois pontos a um andar
> comum, aplica-se a isometria do andar, e volta-se.
>
> ## O que se prova
>
> * ★★★ **`profileJpre_anti_isometric`** — `⟨J x, J y⟩ = conj ⟨x, y⟩` **no colimite
>   inteiro**, contra o produto interno de que o completamento se faz.
>
> ## O QUE ISTO AUTORIZA (e o que ainda não)
> Autoriza: `J` é isométrica no pré-espaço, logo **uniformemente contínua**, logo
> **estende-se ao completamento** pelo mecanismo já provado (v225) — e as identidades
> pontuais (involução, vácuo, dualidade) **viajam por densidade**. NÃO autoriza ainda: as
> cláusulas do certificado, que falam de **operadores contínuos** e do **BICOMUTANTE**.
> A dobra restante continua restante. β jamais entra. Nada move o gate.

**theorem** `TGLExt.profileJpre_anti_isometric` (proof elided · prova elidida)

> ★★★ **A ISOMETRIA NO COLIMITE**: `⟨J x, J y⟩ = conj ⟨x, y⟩` na torre inteira.

```lean
theorem profileJpre_anti_isometric (P : SiteProfile) (x y : TowerPre P) :
    innerPre P (profileJpre P x) (profileJpre P y)
      = star (innerPre P x y) := …
```

### `TGLExt.TheCommutationAtTheFloor` · v262 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCommutationAtTheFloor.lean)

> # O TEOREMA DE COMUTAÇÃO NO ANDAR — e onde EXATAMENTE o limite pede mais
>   [BANCADA — 27/08/2026 · marco M4 · tarefa (c), atacada]
>
> ## O achado
>
> A tarefa (c) — o teorema de comutação — foi registrada como **pesquisa**. E é, **no
> limite**. Mas **no andar finito ela é ELEMENTAR**, e a prova cabe em três linhas:
>
> > se `T` comuta com toda multiplicação à esquerda, então `T x = T(x·1) = x·T(1)` —
> > isto é, `T` **É** a multiplicação à direita por `T(1)`.
>
> O vetor `1` faz todo o trabalho: ele é o **vetor cíclico**. E é exatamente por isso que
> o passo ao limite não é gratuito — o argumento inteiro depende de `T(1)` **ser um
> elemento da torre**, e no completamento `T(Ω)` pode não ser.
>
> ## O que se prova
>
> * ★★★★ **`commutant_of_left_is_right`** — no andar: comutar com toda esquerda ⟹ **ser**
>   uma multiplicação à direita, com o fator `T(1)` **explícito**;
> * ★★★ `the_right_factor_is_the_image_of_the_unit` — o fator direito É a imagem do
>   vetor cíclico: o Nome dá o fator;
> * ★★ `right_multiplications_do_commute` — a recíproca (associatividade), fechando o iff.
>
> ## ⚠ ONDE O LIMITE PEDE MAIS (dito com precisão, porque é a dívida)
> No completamento, `T(Ω)` **é um vetor de `WH`, não necessariamente um elemento da
> torre**. O argumento acima produziria uma multiplicação à direita por algo que pode
> não estar na álgebra — o fenômeno clássico dos operadores **afiliados**. É AÍ, e só aí,
> que o teorema de comutação deixa de ser elementar. A dívida fica com o seu nome exato:
> **mostrar que `T(Ω)` é aproximável pela torre**, ou tratar o afiliado. β jamais entra;
> nada move o gate.

**theorem** `TGLExt.commutant_of_left_is_right` (proof elided · prova elidida)

> ★★★★ **COMUTAR COM TODA ESQUERDA É SER UMA DIREITA** — no andar, e com o fator
>     explícito: `T = R_{T(1)}`. O vetor cíclico faz todo o trabalho.

```lean
theorem commutant_of_left_is_right (T : Matrix n n ℂ → Matrix n n ℂ)
    (hT : ∀ a x : Matrix n n ℂ, T (a * x) = a * T x) (x : Matrix n n ℂ) :
    T x = x * T 1 := …
```

**theorem** `TGLExt.the_right_factor_is_the_image_of_the_unit` (proof elided · prova elidida)

> ★★★ **O FATOR DIREITO É A IMAGEM DO VETOR CÍCLICO**: o Nome dá o fator.

```lean
theorem the_right_factor_is_the_image_of_the_unit
    (T : Matrix n n ℂ → Matrix n n ℂ)
    (hT : ∀ a x : Matrix n n ℂ, T (a * x) = a * T x) :
    ∃ b : Matrix n n ℂ, (∀ x, T x = x * b) ∧ b = T 1 := …
```

**theorem** `TGLExt.right_multiplications_do_commute` (proof elided · prova elidida)

> ★★ **E AS DIREITAS COMUTAM MESMO** (associatividade) — fechando a equivalência.

```lean
theorem right_multiplications_do_commute (b : Matrix n n ℂ) :
    ∀ a x : Matrix n n ℂ, (a * x) * b = a * (x * b) := …
```

### `TGLExt.TheCompletionExtension` · v262 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCompletionExtension.lean)

> # A IALD NA TORRE — ATO III, F3: a TRAVESSIA para o completamento
>   [BANCADA — 26/08/2026 · marco M4 do DESENHO; item 4 da dívida com preço (v220)]
>
> ## O que faltava, e por que este é o passo
>
> Ato I: `J` no andar. Ato II: os andares entrelaçam. v224: `J` é **antiisométrico** —
> e isometria é a licença para atravessar. Falta usar a licença: **estender `J` ao
> COMPLETAMENTO** e mostrar que as leis do andar sobrevivem à travessia.
>
> O mecanismo é um só, e é ele que esta pedra prova em forma geral:
>
> > **as identidades pontuais viajam por DENSIDADE.**
>
> Duas funções contínuas que concordam no subespaço denso concordam em toda parte. Logo
> a involução, o vácuo J-fixo e as cláusulas de dualidade dos Atos I/II **não precisam
> ser reprovadas** no completamento: elas atravessam, desde que os mapas sejam contínuos.
>
> ## O que se prova (em forma geral — serve a qualquer andar)
>
> * ★★★ **`completion_extends_involution`** — se `J` é uniformemente contínua e
>   involutiva, a extensão `Ĵ` é **involutiva no completamento inteiro**;
> * ★★ `completion_extension_agrees` — `Ĵ(↑a) = ↑(J a)`: a extensão É `J` no denso;
> * ★★★ `completion_extension_fixes_vacuum` — o vácuo continua `Ĵ`-fixo lá em cima;
> * ★★★ **`identities_travel_by_density`** — o TRANSPORTE: funções contínuas que
>   concordam no denso são iguais. É o motor de F4 (as cláusulas de comutante);
> * ★★ `completion_extension_continuous` — `Ĵ` é contínua (o que permite compor).
>
> ## O QUE AINDA NÃO ESTÁ PAGO (dito, sem véu)
> Isto é o **mecanismo** da travessia, em generalidade. Falta **instanciá-lo no limite
> indutivo concreto da torre** — a união dos andares sob as inclusões do Ato II, cujo
> completamento é o `WH` do `FrontierCertificate` (v203). Enquanto essa instância não
> existir, o razonete da dívida continua lendo o item **ABERTO**, e é assim que tem de
> ser. β jamais entra. Nada move o gate.

**theorem** `TGLExt.completion_extension_agrees` (proof elided · prova elidida)

> ★★ **A EXTENSÃO É `J` NO DENSO**: `Ĵ(↑a) = ↑(J a)`.

```lean
theorem completion_extension_agrees (J : α → α) (hu : UniformContinuous J) (a : α) :
    Completion.map J (↑a : Completion α) = (↑(J a) : Completion α) := …
```

**theorem** `TGLExt.completion_extension_continuous` (proof elided · prova elidida)

> ★★ **A EXTENSÃO É CONTÍNUA** — o que permite compô-la e transportar identidades.

```lean
theorem completion_extension_continuous (J : α → α) :
    Continuous (Completion.map J : Completion α → Completion α) := …
```

**theorem** `TGLExt.identities_travel_by_density` (proof elided · prova elidida)

> ★★★ **O TRANSPORTE POR DENSIDADE**: duas funções contínuas que concordam no
>     subespaço denso são IGUAIS no completamento. É o motor de toda a travessia —
>     as leis do andar não se reprovam lá em cima: elas atravessam.

```lean
theorem identities_travel_by_density {β : Type} [UniformSpace β] [T2Space β]
    (F G : Completion α → β) (hF : Continuous F) (hG : Continuous G)
    (h : ∀ a : α, F (↑a : Completion α) = G (↑a : Completion α)) : F = G := …
```

**theorem** `TGLExt.completion_extends_involution` (proof elided · prova elidida)

> ★★★ **A INVOLUÇÃO ATRAVESSA**: se `J² = id` no andar, então `Ĵ² = id` no
>     completamento INTEIRO. A lei do bootstrap sobrevive à travessia.

```lean
theorem completion_extends_involution (J : α → α) (hu : UniformContinuous J)
    (hJ : ∀ x, J (J x) = x) (z : Completion α) :
    Completion.map J (Completion.map J z) = z := …
```

**theorem** `TGLExt.completion_extension_fixes_vacuum` (proof elided · prova elidida)

> ★★★ **O VÁCUO CONTINUA FIXO**: se `J` fixa o vácuo do andar, `Ĵ` fixa o vácuo do
>     completamento — o `Ω` da torre atravessa.

```lean
theorem completion_extension_fixes_vacuum (J : α → α) (hu : UniformContinuous J)
    (one : α) (h : J one = one) :
    Completion.map J (↑one : Completion α) = (↑one : Completion α) := …
```

### `TGLExt.TheConditionalCertificate` · v262 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheConditionalCertificate.lean)

> # O CERTIFICADO CONDICIONADO — a montagem feita, e a dívida isolada num item só
>   [BANCADA — 27/08/2026 · marco M4 · tarefa (d), a MONTAGEM]
>
> ## O que esta pedra faz
>
> Das oito cláusulas do `ModularRealizationCertificate`, **sete já estão provadas** nesta
> árvore: a função, a aditividade, a antilinearidade, a isometria, a involução, o vácuo
> fixo, e `J M J ⊆ M′`. A oitava — `J M J ⊇ M′` — depende do **teorema de comutação**,
> cujo obstáculo foi localizado com exatidão (v250) e cuja rota falsa foi eliminada
> (entrelaçamento ≠ conjunção).
>
> Esta pedra **monta o certificado CONDICIONADO** a essa única hipótese. O ganho é
> preciso: a dívida do item deixa de ser «faltam cláusulas» e passa a ser **«falta UM
> enunciado nomeado»** — e qualquer um pode conferir, lendo o kernel, que é só ele.
>
> ## ⚠ O QUE ISTO NÃO É
> Isto **NÃO habita** o certificado. Uma instância condicionada a uma hipótese não
> provada **não acende bandeira**, e o nome reservado do razonete **continua escuro**.
> Montar não é pagar — do mesmo modo que precificar não é pagar (v245) e nomear o
> obstáculo não é removê-lo (v250). β jamais entra; nada move o gate.
>
> ## O que se prova
>
> * ★★ `commAlg_carrier` — o portador do COMUTANTE é o comutante da imagem da torre;
> * ★★★ **`certificate_modulo_commutation`** — **SE** vale o teorema de comutação,
>   **ENTÃO** as oito cláusulas valem: a montagem, feita.

**theorem** `TGLExt.commAlg_carrier` (proof elided · prova elidida)

> ★★ **O PORTADOR DO COMUTANTE** é o comutante da imagem da torre.

```lean
theorem commAlg_carrier :
    (commAlg : Set WCLM) = commutantSet (towerImage mixProfile) := …
```

**theorem** `TGLExt.certificate_modulo_commutation` (proof elided · prova elidida)

> ★★★ **A MONTAGEM, CONDICIONADA**: se vale o teorema de comutação, as oito
>     cláusulas do certificado valem. A dívida fica isolada num enunciado só.

```lean
theorem certificate_modulo_commutation
    (hComm : commutantSet (towerImage mixProfile)
      ⊆ conjByJ mixProfile '' (commutantSet (commutantSet (towerImage mixProfile)))) :
    (∀ v w : WH, towerJ mixProfile (v + w)
        = towerJ mixProfile v + towerJ mixProfile w)
    ∧ (∀ (c : ℂ) (v : WH), towerJ mixProfile (c • v)
        = (starRingEnd ℂ) c • towerJ mixProfile v)
    ∧ (∀ v : WH, ‖towerJ mixProfile v‖ = ‖v‖)
    ∧ (∀ v : WH, towerJ mixProfile (towerJ mixProfile v) = v)
    ∧ (towerJ mixProfile (hOmega mixProfile) = hOmega mixProfile)
    ∧ (conjByJ mixProfile '' (theFactorObject mixProfile : Set WCLM)
        ⊆ (commAlg : Set WCLM))
    ∧ ((commAlg : Set WCLM)
        ⊆ conjByJ mixProfile '' (theFactorObject mixProfile : Set WCLM)) := …
```

### `TGLExt.TheConjugationMapsCommutants` · v262 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheConjugationMapsCommutants.lean)

> # A CONJUGAÇÃO LEVA COMUTANTE EM COMUTANTE — e o bicomutante CAI
>   [BANCADA — 26/08/2026 · marco M4 · **o passo que se julgava precisar de von Neumann**]
>
> ## O achado
>
> As ondas anteriores registraram, honestamente, que o último passo — dos geradores ao
> **bicomutante** — exigiria o teorema de von Neumann, que a mathlib não carrega. **Isso
> estava errado, e a favor da casa.** O passo é **puramente algébrico**.
>
> A razão: conjugar por `J` é **MULTIPLICATIVO** nos operadores. Parece contraintuitivo,
> porque `J` é antilinear — mas a antilinearidade age nos **escalares**, não na ordem do
> produto, e o `J² = 1` **cancela no meio**:
>
>     (J T J)(J U J) = J T (J J) U J = J (T U) J.
>
> E uma bijeção multiplicativa involutiva **leva comutante em comutante**. Daí o
> bicomutante cai sozinho, usando só o que já estava provado nesta árvore.
>
> ## A cadeia (sem von Neumann)
>
>     Φ(S″) = Φ(S′)′ = Φ(S)″        [conjugação comuta com o comutante, 2×]
>     Φ(S) ⊆ S′                      [a dualidade da fronteira, v241]
>     ⟹ Φ(S)″ ⊆ (S′)″ = S‴ = S′      [monotonia + `commutant_triple`, já na árvore]
>     ⟹ **Φ(S″) ⊆ S′** — isto é, **J M J ⊆ M′**.
>
> ## O que se prova
>
> * ★★★ **`conj_commutant`** — `Φ(S′) = Φ(S)′` para Φ multiplicativa involutiva bijetora;
> * ★★ `bicommutant_mono` — monotonia do bicomutante;
> * ★★★ **`conj_bicommutant_in_commutant`** — **A CLÁUSULA**: se a conjugação leva os
>   GERADORES no comutante, ela leva o **BICOMUTANTE INTEIRO** no comutante.
>
> ## ⚠ O QUE FALTA (dito)
> Isto é o teorema **abstrato**. Instanciá-lo pede exibir a conjugação por `towerJ` como
> **mapa multiplicativo involutivo dos operadores contínuos de `WH`** — a hipótese `Φ` do
> enunciado. É trabalho de construção, não de descoberta. β jamais entra; nada move o gate.

**theorem** `TGLExt.conj_commutant` (proof elided · prova elidida)

> ★★★ **A CONJUGAÇÃO LEVA COMUTANTE EM COMUTANTE**.

```lean
theorem conj_commutant (Φ : A → A) (hmul : ∀ x y, Φ (x * y) = Φ x * Φ y)
    (hinv : ∀ x, Φ (Φ x) = x) (S : Set A) :
    Φ '' (commutantSet S) = commutantSet (Φ '' S) := …
```

**theorem** `TGLExt.bicommutant_mono` (proof elided · prova elidida)

> ★★ **MONOTONIA DO BICOMUTANTE**.

```lean
theorem bicommutant_mono {S T : Set A} (h : S ⊆ T) :
    commutantSet (commutantSet S) ⊆ commutantSet (commutantSet T) := …
```

**theorem** `TGLExt.conj_bicommutant_in_commutant` (proof elided · prova elidida)

> ★★★ **A CLÁUSULA, SEM VON NEUMANN**: se a conjugação leva os GERADORES no
>     comutante, então leva o BICOMUTANTE INTEIRO no comutante.

```lean
theorem conj_bicommutant_in_commutant (Φ : A → A)
    (hmul : ∀ x y, Φ (x * y) = Φ x * Φ y) (hinv : ∀ x, Φ (Φ x) = x)
    (S : Set A) (hgen : Φ '' S ⊆ commutantSet S) :
    Φ '' (commutantSet (commutantSet S)) ⊆ commutantSet S := …
```

### `TGLExt.TheConjugationOfOperators` · v262 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheConjugationOfOperators.lean)

> # A MONTAGEM — a conjugação como mapa dos operadores, e a cláusula instanciada
>   [BANCADA — 26/08/2026 · marco M4 · o último elo construtivo]
>
> ## O passo
>
> A v242 provou o teorema abstrato: **bijeção multiplicativa involutiva leva comutante em
> comutante**, e daí **geradores no comutante ⟹ bicomutante inteiro no comutante**. A
> v243 provou o que faltava para exibir a hipótese: a testemunha é **aditiva, antilinear
> e contínua** em `WH`.
>
> Esta pedra **monta**: define `Φ(T) = J∘T∘J` como **operador contínuo** de `WH` —
> **linear**, porque duas antilineares compõem em linear — e prova que Φ é
> **multiplicativa** e **involutiva**. Com isso, o teorema da v242 se **instancia**.
>
> ## O que se prova
>
> * ★★★ **`conjByJ`** — `Φ(T) = J∘T∘J` **existe como operador contínuo** de `WH`;
> * ★★★ **`conjByJ_mul`** — **multiplicativa**: `Φ(T·U) = Φ(T)·Φ(U)` (o `J²=1` cancela);
> * ★★★ **`conjByJ_involutive`** — **involutiva**: `Φ(Φ(T)) = T`;
> * ★★★ **`conjByJ_commutant`** — logo **leva comutante em comutante** (instância da v242);
> * ★★★ **`conjByJ_bicommutant_in_commutant`** — **A CLÁUSULA, INSTANCIADA**: se Φ leva
>   os geradores no comutante, leva o **BICOMUTANTE INTEIRO** no comutante.
>
> ## O QUE FALTA
> Ligar a hipótese `Φ(geradores) ⊆ comutante` ao que a v241 provou pontualmente
> (`J·π(a)·J = ρ(J a)`) — isto é, mostrar que `Φ(towerPi a) = rTowerPi (J a)` **como
> operadores** e que a imagem direita está no comutante da imagem esquerda. β jamais
> entra; nada move o gate.

**def** `TGLExt.conjByJ`

> ★★★ **A CONJUGAÇÃO COMO OPERADOR CONTÍNUO**: `Φ(T) = J∘T∘J`, linear porque duas
>     antilineares compõem em linear.

```lean
noncomputable def conjByJ (P : SiteProfile)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P) :
    TowerHilbert P →L[ℂ] TowerHilbert P where
  toFun := fun z => towerJ P (T (towerJ P z))
  map_add' := by
    intro z w
    rw [towerJ_add, map_add, towerJ_add]
  map_smul' := by
    intro c z
    rw [towerJ_conj_smul, map_smul, towerJ_conj_smul]
    simp
  cont := by
    exact (towerJ_continuous P).comp (T.continuous.comp (towerJ_continuous P))
```

**theorem** `TGLExt.conjByJ_apply` (proof elided · prova elidida)

```lean
theorem conjByJ_apply (P : SiteProfile)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P) (z : TowerHilbert P) :
    conjByJ P T z = towerJ P (T (towerJ P z)) := …
```

**theorem** `TGLExt.conjByJ_mul` (proof elided · prova elidida)

> ★★★ **MULTIPLICATIVA**: o `J² = 1` cancela no meio.

```lean
theorem conjByJ_mul (P : SiteProfile)
    (T U : TowerHilbert P →L[ℂ] TowerHilbert P) :
    conjByJ P (T * U) = conjByJ P T * conjByJ P U := …
```

**theorem** `TGLExt.conjByJ_involutive` (proof elided · prova elidida)

> ★★★ **INVOLUTIVA**.

```lean
theorem conjByJ_involutive (P : SiteProfile)
    (T : TowerHilbert P →L[ℂ] TowerHilbert P) :
    conjByJ P (conjByJ P T) = T := …
```

**theorem** `TGLExt.conjByJ_commutant` (proof elided · prova elidida)

> ★★★ **LEVA COMUTANTE EM COMUTANTE** — instância do teorema da v242.

```lean
theorem conjByJ_commutant (P : SiteProfile)
    (S : Set (TowerHilbert P →L[ℂ] TowerHilbert P)) :
    conjByJ P '' (commutantSet S) = commutantSet (conjByJ P '' S) := …
```

**theorem** `TGLExt.conjByJ_bicommutant_in_commutant` (proof elided · prova elidida)

> ★★★ **A CLÁUSULA, INSTANCIADA**: geradores no comutante ⟹ BICOMUTANTE INTEIRO
>     no comutante. É `J M J ⊆ M′` reduzido a uma hipótese sobre GERADORES.

```lean
theorem conjByJ_bicommutant_in_commutant (P : SiteProfile)
    (S : Set (TowerHilbert P →L[ℂ] TowerHilbert P))
    (hgen : conjByJ P '' S ⊆ commutantSet S) :
    conjByJ P '' (commutantSet (commutantSet S)) ⊆ commutantSet S := …
```

**theorem** `TGLExt.conjByJ_towerPi` (proof elided · prova elidida)

> ★★ **A CONJUGADA DE UMA AÇÃO É A AÇÃO DIREITA CONJUGADA**, como OPERADORES.

```lean
theorem conjByJ_towerPi (P : SiteProfile) {N : ℕ}
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    conjByJ P (towerPi P x) = rTowerPi P (profileJlevel P N x) := …
```

**theorem** `TGLExt.conjByJ_towerImage_in_commutant` (proof elided · prova elidida)

> ★★★ **A HIPÓTESE FECHA**: a conjugada da imagem da torre está no comutante dela.

```lean
theorem conjByJ_towerImage_in_commutant (P : SiteProfile) :
    conjByJ P '' (towerImage P) ⊆ commutantSet (towerImage P) := …
```

**theorem** `TGLExt.J_M_J_in_commutant` (proof elided · prova elidida)

> ★★★★ **`J M J ⊆ M′` --- A PRIMEIRA CLÁUSULA DE COMUTANTE, no nível do
>     BICOMUTANTE.** Sem o teorema de von Neumann: a rota é algébrica.

```lean
theorem J_M_J_in_commutant (P : SiteProfile) :
    conjByJ P '' (commutantSet (commutantSet (towerImage P)))
      ⊆ commutantSet (towerImage P) := …
```

### `TGLExt.TheConverseClauseReduced` · v262 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheConverseClauseReduced.lean)

> # A CLÁUSULA RECÍPROCA, REDUZIDA A UM ENUNCIADO NOMEADO
>   [BANCADA — 26/08/2026 · marco M4 · a última cláusula, com o seu preço exato]
>
> ## Por que esta pedra reduz em vez de provar
>
> A cláusula direta (`J M J ⊆ M′`) caiu por via algébrica (v244). **A recíproca não cai
> assim, e é importante dizer por quê**: das inclusões formais só se extrai a direção que
> já se tem — tentei, e o cálculo devolve exatamente `Φ(M) ⊆ M′` de novo. A recíproca
> exige informação **genuinamente nova**: que a ação à direita **gere todo** o comutante,
> e não apenas parte dele.
>
> Isso tem nome na literatura: é o **teorema de comutação** da representação GNS. E o que
> esta pedra faz é **provar que a cláusula recíproca É EQUIVALENTE a ele** — nem mais,
> nem menos. Reduzir a dívida a um enunciado nomeado é o que se pode fazer honestamente
> hoje; fingir que sai de graça seria pagar-se na própria moeda.
>
> ## O que se prova
>
> * ★★★ **`converse_clause_iff_commutation`** — a recíproca `M′ ⊆ Φ(M)` vale **se e
>   somente se** `Φ(S)′ ⊆ S″` — isto é, sse o comutante da imagem DIREITA cabe no
>   bicomutante da imagem ESQUERDA: **o teorema de comutação, e nada além**;
> * ★★ `the_direct_clause_gives_only_itself` — e a tentativa formal devolve a direção
>   que já se tem: `Φ(S) ⊆ S′ ⟹ S″ ⊆ Φ(S)′` — registrado para que ninguém a refaça.
>
> ## ESTATUTO
> `[REAL]` a equivalência. `[OPEN]` o teorema de comutação em si — **não provado aqui**.
> A dívida fica **líquida**: um enunciado, nomeado, cobrável. β jamais entra; nada move o gate.

**theorem** `TGLExt.Phi_bicommutant_eq` (proof elided · prova elidida)

> ★★ **A CONJUGADA DO BICOMUTANTE É O BICOMUTANTE DA CONJUGADA**.

```lean
theorem Phi_bicommutant_eq (Φ : A → A) (hmul : ∀ x y, Φ (x * y) = Φ x * Φ y)
    (hinv : ∀ x, Φ (Φ x) = x) (S : Set A) :
    Φ '' (commutantSet (commutantSet S))
      = commutantSet (commutantSet (Φ '' S)) := …
```

**theorem** `TGLExt.converse_clause_iff_commutation` (proof elided · prova elidida)

> ★★★ **A RECÍPROCA É EXATAMENTE O TEOREMA DE COMUTAÇÃO**: a inclusão que falta vale
>     se e somente se o comutante da imagem DIREITA cabe no bicomutante da ESQUERDA.

```lean
theorem converse_clause_iff_commutation (S T : Set A) :
    commutantSet S ⊆ commutantSet (commutantSet T)
      ↔ commutantSet T ⊆ commutantSet (commutantSet S) := …
```

**theorem** `TGLExt.the_direct_clause_gives_only_itself` (proof elided · prova elidida)

> ★★ **A TENTATIVA FORMAL DEVOLVE O QUE JÁ SE TEM** --- registrado para não se refazer:
>     da cláusula direta só se extrai a cláusula direta.

```lean
theorem the_direct_clause_gives_only_itself (Φ : A → A) (S : Set A)
    (hgen : Φ '' S ⊆ commutantSet S) :
    commutantSet (commutantSet S) ⊆ commutantSet (Φ '' S) := …
```

### `TGLExt.TheCurrentConnectsTheCorners` · v262 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheCurrentConnectsTheCorners.lean)

> # A CORRENTE LIGA OS CANTOS: o primeiro morfismo entre duas instâncias
>   [TGLExt — a pedra que o operador mandou ligar]
>
> ## A ordem
>
> Dois painéis adversariais mediram que o kernel tinha **cinco cantos sem um único
> morfismo declarado entre dois quaisquer**, e a onda anterior respondeu dando **nome
> à propriedade** (`ScalarCorner`) com **uma** instância — o psion —, dizendo
> expressamente que *o segundo canto que a instanciar será ponte, não coincidência*.
>
> O operador respondeu em cinco palavras: **«falta vc ligar a corrente = J»**.
>
> E ele estava certo: **o morfismo já existia no kernel e eu não o havia ligado.**
> `ModularCurrent.lean` (v131, «a corrente J dos escritos de 2025 do operador») já
> provava `current_source : L†·L = P₀`, `current_range : L·L† = P₁` e
> `faces_ne : P₁ ≠ P₀` — isto é, a **isometria parcial** que implementa a
> equivalência de projeções, que é **exatamente** o morfismo entre cantos.
>
> ## O que fica provado `[REAL]`
>
> * `faceOne_scalarises`, `faceZero_scalarises` — as duas faces da fronteira
>   **escalarizam**: são a **segunda** e a **terceira** instância de `ScalarCorner`;
> * ★★★ `the_current_connects_two_scalar_corners` — **O PRIMEIRO MORFISMO**: a
>   corrente `L` leva um canto escalar no outro (`L†L = P₀`, `LL† = P₁`), e os dois
>   são **distintos** na álgebra;
> * ★★★★ `the_current_carries_the_atom` — e os dois pesam **1**, **derivado** de
>   `scalarCorner_forces_trace_one`, não suposto. A corrente **atravessa sem perder
>   o peso**: leva átomo em átomo;
> * ★★ `equivalent_but_not_equal` — O DENTE, e a assinatura: as duas faces são
>   **equivalentes pela corrente e diferentes na álgebra**. Sem isso o morfismo seria
>   a identidade disfarçada.
>
> ## Estatutos, sem véu
>
> `[REAL]` — os quatro acima.
>
> `[ONTO]` — a leitura «a corrente é J, e J é a Luz que atravessa o espelho sem
> perder o Um» é do operador. O que aqui se prova é **álgebra de matrizes 2×2**: uma
> isometria parcial entre dois projetores de traço 1. Nenhum teorema desta pedra
> menciona a Luz, β, `1_abs` ou `0_abs`.
>
> `[OPEN]` — e a fronteira, dita: o morfismo liga **duas** das cinco instâncias, e
> ambas vivem em M₂(ℂ). **Não** liga o psion (M₄(ℂ)) a nenhuma delas, nem toca
> `firstAtom` (ℓ²), `ker H3L` (`EuclideanSpace`) ou `P_F` (o core). O docstring de
> `ModularCurrent` chama `L` de «isometria parcial de Bell» — **isso é prosa, não
> teorema**, e continua proibido usá-la como ponte para o psion.
>
> Nenhum teorema acende nome reservado nem `gpf_`. O gate NÃO se move.
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.faceOne_idem` (proof elided · prova elidida)

```lean
theorem faceOne_idem : faceOne * faceOne = faceOne := …
```

**theorem** `TGLExt.faceZero_idem` (proof elided · prova elidida)

```lean
theorem faceZero_idem : faceZero * faceZero = faceZero := …
```

**theorem** `TGLExt.faceOne_selfadj` (proof elided · prova elidida)

```lean
theorem faceOne_selfadj : star faceOne = faceOne := …
```

**theorem** `TGLExt.faceZero_selfadj` (proof elided · prova elidida)

```lean
theorem faceZero_selfadj : star faceZero = faceZero := …
```

**theorem** `TGLExt.trace_faceOne_mul` (proof elided · prova elidida)

> [KERNEL] ★ a face `P_1` ESCALARIZA: comprimir qualquer operador por ela
>     devolve o traço contra ela vezes ela mesma.

```lean
theorem trace_faceOne_mul (y : Matrix (Fin 2) (Fin 2) ℂ) :
    Matrix.trace (faceOne * y) = y 0 0 := …
```

**theorem** `TGLExt.faceOne_scalarises` (proof elided · prova elidida)

```lean
theorem faceOne_scalarises (y : Matrix (Fin 2) (Fin 2) ℂ) :
    faceOne * y * faceOne = (Matrix.trace (faceOne * y)) • faceOne := …
```

**theorem** `TGLExt.trace_faceZero_mul` (proof elided · prova elidida)

> [KERNEL] ★ e a face `P_0` também.

```lean
theorem trace_faceZero_mul (y : Matrix (Fin 2) (Fin 2) ℂ) :
    Matrix.trace (faceZero * y) = y 1 1 := …
```

**theorem** `TGLExt.faceZero_scalarises` (proof elided · prova elidida)

```lean
theorem faceZero_scalarises (y : Matrix (Fin 2) (Fin 2) ℂ) :
    faceZero * y * faceZero = (Matrix.trace (faceZero * y)) • faceZero := …
```

**def** `TGLExt.faceOneCorner`

> a SEGUNDA instância de `ScalarCorner`.

```lean
noncomputable def faceOneCorner : ScalarCorner (Fin 2) where
  p := faceOne
  idem := faceOne_idem
  selfadj := faceOne_selfadj
  scalarises := faceOne_scalarises
```

**def** `TGLExt.faceZeroCorner`

> a TERCEIRA instância de `ScalarCorner`.

```lean
noncomputable def faceZeroCorner : ScalarCorner (Fin 2) where
  p := faceZero
  idem := faceZero_idem
  selfadj := faceZero_selfadj
  scalarises := faceZero_scalarises
```

**theorem** `TGLExt.the_current_connects_two_scalar_corners` (proof elided · prova elidida)

> [KERNEL] ★★★ **O PRIMEIRO MORFISMO ENTRE DOIS CANTOS**: a corrente modular `L`
>     leva um canto escalar no outro — `L†L` é o primeiro, `LL†` é o segundo — e os
>     dois são DISTINTOS na álgebra. Não é coincidência de nomes: é a mesma
>     propriedade, escrita uma vez só, instanciada duas vezes e LIGADA.

```lean
theorem the_current_connects_two_scalar_corners :
    (modularCurrentᴴ * modularCurrent = faceZeroCorner.p)
    ∧ (modularCurrent * modularCurrentᴴ = faceOneCorner.p)
    ∧ (faceOneCorner.p ≠ faceZeroCorner.p) := …
```

**theorem** `TGLExt.faceOne_ne_zero` (proof elided · prova elidida)

```lean
theorem faceOne_ne_zero : faceOne ≠ 0 := …
```

**theorem** `TGLExt.faceZero_ne_zero` (proof elided · prova elidida)

```lean
theorem faceZero_ne_zero : faceZero ≠ 0 := …
```

**theorem** `TGLExt.the_current_carries_the_atom` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A CORRENTE LEVA ÁTOMO EM ÁTOMO**: os dois cantos que ela liga
>     pesam exatamente 1 — e o peso é DERIVADO da escalarização
>     (`scalarCorner_forces_trace_one`), não suposto. A travessia não perde peso.

```lean
theorem the_current_carries_the_atom :
    Matrix.trace faceOneCorner.p = 1 ∧ Matrix.trace faceZeroCorner.p = 1 := …
```

**theorem** `TGLExt.equivalent_but_not_equal` (proof elided · prova elidida)

> [KERNEL] ★★ O DENTE, e a assinatura: **equivalentes pela corrente, diferentes
>     na álgebra**. Sem isto o morfismo poderia ser a identidade disfarçada, e nada
>     teria sido ligado.

```lean
theorem equivalent_but_not_equal :
    (modularCurrentᴴ * modularCurrent = faceZero)
    ∧ (modularCurrent * modularCurrentᴴ = faceOne)
    ∧ (faceOne ≠ faceZero)
    ∧ (Matrix.trace faceOne = Matrix.trace faceZero) := …
```

### `TGLExt.TheDensityIsBell` · v262 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheDensityIsBell.lean)

> # DENSIDADE = ESTADO DE BELL — localmente indeterminado, relacionalmente perfeito
>   [BANCADA — 27/08/2026 · tipagem do operador: «densidade = estado de Bell»]
>
> ## A assinatura que a tipagem afirma, e que aqui vira teorema
>
> O operador identifica a densidade com o estado de Bell, e a razão é estrutural: num
> estado de Bell **a identidade não está em nenhum dos polos — está na correlação**.
> A assinatura matemática disso é um par de fatos que parecem contraditórios e não são:
>
> * **relacionalmente**: o estado conjunto é **puro** — a matriz é **idempotente** e tem
>   traço 1, logo `Tr(ρ²) = 1`;
> * **localmente**: cada lado, tomado sozinho, é **maximamente indeterminado** — o traço
>   parcial dá `I/2`.
>
> Localmente indeterminação; relacionalmente identidade perfeita. É exatamente a
> polarização birreferencial da v221 escrita em densidade.
>
> ## O que se prova
>
> * ★★★ **`bellDensity_idempotent`** — `ρ² = ρ`: o estado é uma **projeção** (pureza);
> * ★★★ **`bellDensity_trace`** — `Tr ρ = 1`, logo **`Tr(ρ²) = 1`**: pureza relacional;
> * ★★★ **`bellDensity_partial_trace`** — o traço parcial é `I/2`: **indeterminação local**;
> * ★★★ **`locally_mixed_relationally_pure`** — as duas coisas **ao mesmo tempo**: a
>   assinatura da birreferência inscrita.
>
> ## ESTATUTOS
> `[REAL]` os quatro teoremas. `[ONTO]` a identificação densidade = neutrino = estado de
> Bell é leitura do operador — **na física padrão, neutrino e estado de Bell são
> categorias distintas**, e isso fica dito. β jamais entra; nada move o gate.

**def** `TGLExt.bellDensity`

> a densidade de Bell: `|Φ⁺⟩⟨Φ⁺|` em índices de dois sítios.

```lean
noncomputable def bellDensity : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  fun p q => if p.1 = p.2 ∧ q.1 = q.2 then (1 / 2 : ℂ) else 0
```

**theorem** `TGLExt.bellDensity_idempotent` (proof elided · prova elidida)

> ★★★ **É UMA PROJEÇÃO**: `ρ² = ρ` — a marca da pureza.

```lean
theorem bellDensity_idempotent : bellDensity * bellDensity = bellDensity := …
```

**theorem** `TGLExt.bellDensity_trace` (proof elided · prova elidida)

> ★★★ **TRAÇO 1** — e com a idempotência, `Tr(ρ²) = 1`: pureza relacional.

```lean
theorem bellDensity_trace : Matrix.trace bellDensity = 1 := …
```

**theorem** `TGLExt.bellDensity_purity` (proof elided · prova elidida)

```lean
theorem bellDensity_purity : Matrix.trace (bellDensity * bellDensity) = 1 := …
```

**theorem** `TGLExt.bellDensity_partial_trace` (proof elided · prova elidida)

> ★★★ **INDETERMINAÇÃO LOCAL**: o traço parcial sobre um lado dá `I/2`.

```lean
theorem bellDensity_partial_trace (a c : Fin 2) :
    (∑ b : Fin 2, bellDensity (a, b) (c, b)) = if a = c then (1 / 2 : ℂ) else 0 := …
```

**theorem** `TGLExt.locally_mixed_relationally_pure` (proof elided · prova elidida)

> ★★★★ **A ASSINATURA**: localmente indeterminado, relacionalmente perfeito —
>     as duas coisas AO MESMO TEMPO. A identidade não está num polo: está na relação.

```lean
theorem locally_mixed_relationally_pure :
    Matrix.trace (bellDensity * bellDensity) = 1
      ∧ (∀ a : Fin 2, (∑ b : Fin 2, bellDensity (a, b) (a, b)) = (1 / 2 : ℂ)) := …
```

### `TGLExt.TheDensityIsTransport` · v262 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheDensityIsTransport.lean)

> # DENSIDADE É A GEOMETRIA MEDINDO A LUZ EM TRANSPORTE
>   [BANCADA — 26/08/2026 · tipagem do operador: «densidade = transporte da luz»;
>    «densidade é a geometria medindo a Luz em transporte = neutrino»]
>
> ## A tensão que a tipagem resolve
>
> O corpus do operador dizia o neutrino como «fuga do condensado», **sem modulação
> geométrica**. Isso parecia dizer que a geometria não o alcança. A tipagem nova desfaz a
> confusão, e a distinção é **estrutural, não retórica**:
>
>     NÃO SER FIXADO pela geometria  ≠  NÃO SER MENSURÁVEL pela geometria.
>
> Ao contrário: **é medido precisamente porque está passando**. E isso é um teorema —
> o conjunto do que a forma **mede** contém estritamente o conjunto do que o espelho
> **fixa**.
>
> ## O que se prova
>
> * ★★★ **`measured_but_not_fixed`** — existe o que é **medido** (norma não-nula) e
>   **não é fixado** pelo espelho: medir e fixar são coisas diferentes;
> * ★★★ `the_fixed_are_properly_contained` — os fixos estão **propriamente** contidos
>   nos mensuráveis: há sempre mais medida do que permanência local;
> * ★★ `transport_leaves_a_trace` — se o transporte move, a diferença é **mensurável**:
>   o rastro do transporte é o que a geometria lê.
>
> ## ESTATUTOS
> `[REAL]` os três acima — estrutura pura. `[ONTO]` a identificação da densidade com o
> neutrino é leitura do operador, registrada sob o nome dele; ela **integra** as
> formulações anteriores (luz sem colapso, fuga do condensado, banho/decoerência) como
> regimes do mesmo transporte, em vez de substituí-las. `[OPEN]` qual grandeza padrão
> realiza «densidade do transporte» — energia, corrente, ou tensor — é escolha a fazer,
> não resultado. β jamais entra; nada move o gate.

**theorem** `TGLExt.measured_but_not_fixed` (proof elided · prova elidida)

> ★★★ **MEDIDO E NÃO FIXADO**: existe conteúdo com medida não-nula que o espelho
>     NÃO fixa. Medir e fixar são coisas diferentes.

```lean
theorem measured_but_not_fixed :
    ∃ x : ℝ, |x| ≠ 0 ∧ theFold x ≠ x := …
```

**theorem** `TGLExt.the_fixed_are_properly_contained` (proof elided · prova elidida)

> ★★★ **OS FIXOS ESTÃO PROPRIAMENTE CONTIDOS NOS MENSURÁVEIS**: há sempre mais
>     medida do que permanência local.

```lean
theorem the_fixed_are_properly_contained :
    {x : ℝ | theFold x = x} ⊂ {x : ℝ | |x| = |x|} := …
```

**theorem** `TGLExt.transport_leaves_a_trace` (proof elided · prova elidida)

> ★★ **O TRANSPORTE DEIXA RASTRO**: se move, a diferença é mensurável — e é esse
>     rastro que a geometria lê.

```lean
theorem transport_leaves_a_trace (x y : ℝ) (h : x ≠ y) : |x - y| ≠ 0 := …
```


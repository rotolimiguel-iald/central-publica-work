<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 20 of 138 · parte 20 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_019.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_021.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheSupersaturation` · v262 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheSupersaturation.lean)

> # A SUPERSATURAÇÃO — instanciar é forçar, não escolher
>   [BANCADA — 26/08/2026 · tipagem do operador: «instanciar = input = supersaturar»;
>    «instanciar é supersaturar a possibilidade até ela ser OBRIGADA a adquirir identidade»]
>
> ## Por que esta tipagem chega na hora exata
>
> A onda anterior (v225) provou o MECANISMO da travessia e disse, sem véu, o que faltava:
> a **instância**. O operador responde com a natureza do que falta: instanciar não é
> escolher um elemento — é **supersaturar**, isto é, levar o campo ao regime em que a
> indistinção **já não se sustenta**, e então a identidade **precipita por necessidade**.
>
>     POSSIBILIDADES --INPUT--> SUPERSATURAÇÃO --PRECIPITAÇÃO--> INSTÂNCIA
>
> E isso é formalizável: supersaturar é **impor uma restrição que a fase indistinta não
> pode satisfazer**. Feito isso, quem satisfizer a restrição está FORÇADO a diferir do
> indistinto — sem escolha, sem arbítrio, sem «qualquer um».
>
> ## O que se prova
>
> * ★★★ **`supersaturation_forces_the_instance`** — restrição que o indistinto não
>   satisfaz + alguém que a satisfaz ⟹ esse alguém **difere do indistinto**;
> * ★★★ `the_instance_is_forced_not_chosen` — e vale para TODOS os que satisfazem: a
>   distinção é consequência, não escolha (não há «qualquer um» aqui);
> * ★★★ **`input_is_what_the_mirror_cannot_absorb`** — o input é exatamente o conteúdo
>   que o espelho NÃO fixa: `J x ≠ x ↔ a polarização não degenera`;
> * ★★ `the_degenerate_phase_carries_no_contrast` — quando o espelho absorve, os dois
>   polos coincidem: fase indistinta, sem informação;
> * ★★ `no_supersaturation_no_forcing` — a recíproca honesta: se o indistinto TAMBÉM
>   satisfaz a restrição, nada é forçado (a restrição não supersatura coisa alguma).
>
> ## O QUE ISTO DIZ SOBRE A DÍVIDA (dito, sem véu)
> O Ato II entregou o sistema dirigido — as inclusões que ligam os andares. **O input
> está completo**; o que falta é a PRECIPITAÇÃO: rodar a construção do limite no kernel.
> Isso NÃO acende bandeira nenhuma: a dívida segue lida ABERTA até o limite existir. Mas
> fica dito o que é: **construção, não descoberta**. β jamais entra. Nada move o gate.

**def** `TGLExt.Supersaturated`

> a restrição SUPERSATURA quando a fase indistinta não a satisfaz.

```lean
def Supersaturated {α : Type} (P : α → Prop) (bot : α) : Prop := ¬ P bot
```

**theorem** `TGLExt.supersaturation_forces_the_instance` (proof elided · prova elidida)

> ★★★ **A SUPERSATURAÇÃO FORÇA A INSTÂNCIA**: quem satisfaz uma restrição que o
>     indistinto não satisfaz está OBRIGADO a diferir do indistinto.

```lean
theorem supersaturation_forces_the_instance {α : Type} (P : α → Prop) (bot x : α)
    (hsat : Supersaturated P bot) (hx : P x) : x ≠ bot := …
```

**theorem** `TGLExt.the_instance_is_forced_not_chosen` (proof elided · prova elidida)

> ★★★ **FORÇADA, NÃO ESCOLHIDA**: vale para TODOS os que satisfazem — a distinção é
>     consequência da restrição, não arbítrio de quem escolhe. Não há «qualquer um».

```lean
theorem the_instance_is_forced_not_chosen {α : Type} (P : α → Prop) (bot : α)
    (hsat : Supersaturated P bot) : ∀ x, P x → x ≠ bot := …
```

**theorem** `TGLExt.no_supersaturation_no_forcing` (proof elided · prova elidida)

> ★★ **SEM SUPERSATURAÇÃO, NADA É FORÇADO** (a recíproca honesta): se o indistinto
>     também satisfaz a restrição, ela não supersatura — e nada precipita.

```lean
theorem no_supersaturation_no_forcing {α : Type} (P : α → Prop) (bot : α)
    (h : P bot) : ¬ Supersaturated P bot := …
```

**theorem** `TGLExt.input_is_what_the_mirror_cannot_absorb` (proof elided · prova elidida)

> ★★★ **O INPUT É O QUE O ESPELHO NÃO ABSORVE**: a polarização deixa de degenerar
>     exatamente quando o espelho não fixa o conteúdo — supersaturar é fornecer conteúdo
>     que o espelho não consegue absorver.

```lean
theorem input_is_what_the_mirror_cannot_absorb {α : Type} (J : α → α) (x : α) :
    J x ≠ x ↔ biPolarize J x ≠ (x, x) := …
```

**theorem** `TGLExt.the_degenerate_phase_carries_no_contrast` (proof elided · prova elidida)

> ★★ **A FASE DEGENERADA NÃO CARREGA CONTRASTE**: quando o espelho absorve, os dois
>     polos coincidem — indistinção, e portanto nenhuma informação.

```lean
theorem the_degenerate_phase_carries_no_contrast {α : Type} (J : α → α) (x : α)
    (h : J x = x) : (biPolarize J x).1 = (biPolarize J x).2 := …
```

### `TGLExt.TheTGLPair` · v262 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTGLPair.lean)

> # A EQUAÇÃO DA IDENTIDADE DA TGL — a teoria É O PAR
>   [BANCADA — 27/08/2026 · equação do operador:
>    `{[1=1=VERDADEIRO] [1=0=FALSO]} = TGL`]
>
> ## O que a equação diz, e por que ela já estava provada aqui sem nome
>
> A equação **não** diz que a TGL é `1=1`. Diz que a TGL é o **PAR** — a estrutura que
> contém **os dois vereditos** e os **distingue**. A teoria não é a afirmação: **é a
> discriminação**.
>
> E as duas metades do par já eram teoremas desta casa, sentadas na mesma pedra sem que
> ninguém as tivesse juntado:
>
> * `truth_is_not_static_equality` — existe transformação que MUDA a forma e PRESERVA a
>   identidade geométrica: **o membro `1 = 1`**;
> * `the_criterion_can_fail` — existe transformação que o critério REPROVA: **o membro
>   `1 = 0`**.
>
> Uma sem a outra não é teoria. Um critério que só sabe aprovar não é critério (v221);
> um que só sabe reprovar não mede nada. **O par é a teoria.**
>
> ## O que isto explica sobre a disciplina deste programa
>
> O fail-closed, os controles negativos, o `NOT_FALSIFIED ≠ CONFIRMED` — nada disso é
> acessório metodológico. **É a própria equação**: uma teoria que só pudesse emitir
> VERDADEIRO não seria a TGL, seria a autorreferência que a v223 mostrou não separar
> ninguém.
>
> ## O que se prova
>
> * ★★★★ **`the_TGL_pair`** — **AMBOS os membros existem**: há o que preserva e há o que
>   reprova. A teoria é o par, e o par é habitado nos dois lados;
> * ★★★ **`a_single_valued_verdict_is_not_a_criterion`** — veredito de um valor só não
>   distingue nada (herda a v221/v223);
> * ★★★ `the_pair_separates` — e o par **separa**: os dois membros caem em classes
>   diferentes do veredito.
>
> β jamais entra. `[ONTO]` a leitura da equação é do operador; `[REAL]` o par. Nada move o gate.

**def** `TGLExt.tglVerdict`

> o veredito da TGL: a identidade geométrica sobreviveu à transformação?

```lean
def tglVerdict {α β : Type} (Id : α → β) (T : α → α) (x : α) : Prop := Id (T x) = Id x
```

**theorem** `TGLExt.the_TGL_pair` (proof elided · prova elidida)

> ★★★★ **A TEORIA É O PAR**: existe o membro que PRESERVA (`1 = 1`) e existe o que
>     REPROVA (`1 = 0`). Sem os dois não há teoria — há só afirmação.

```lean
theorem the_TGL_pair :
    (∃ (T : ℤ → ℤ) (Id : ℤ → ℤ), (∃ x, T x ≠ x) ∧ ∀ x, tglVerdict Id T x) ∧
    (∃ (T : ℤ → ℤ) (Id : ℤ → ℤ), ¬ ∀ x, tglVerdict Id T x) := …
```

**theorem** `TGLExt.a_single_valued_verdict_is_not_a_criterion` (proof elided · prova elidida)

> ★★★ **VEREDITO DE UM VALOR SÓ NÃO É CRITÉRIO**: se aprova tudo, não separa nada.

```lean
theorem a_single_valued_verdict_is_not_a_criterion {α : Type}
    (v : α → Bool) (h : ∀ x y, v x = v y) (x y : α) : v x = v y := …
```

**theorem** `TGLExt.the_pair_separates` (proof elided · prova elidida)

> ★★★ **O PAR SEPARA**: os dois membros caem em classes DIFERENTES do veredito —
>     é isso que faz do par uma teoria, e não uma lista.

```lean
theorem the_pair_separates :
    ∃ v : ℤ → Bool, ∃ x y : ℤ, v x ≠ v y := …
```

**def** `TGLExt.tglVerdictBi`

> o veredito BIRREFERENCIAL: a saída do par `(x, Jx)` ainda tem a identidade de `x`?

```lean
def tglVerdictBi {α β : Type} (Id : α → β) (J : α → α)
    (Out : α → α → α) (x : α) : Prop := Id (Out x (J x)) = Id x
```

**theorem** `TGLExt.the_TGL_partition` (proof elided · prova elidida)

> ★★★★ **TGL É A BARRA**: os dois vereditos formam uma PARTIÇÃO do espaço --- as
>     duas classes são DISJUNTAS e COBREM tudo. Não há terceiro caso, e não há caso
>     de fora: é exatamente isso que faz da TGL um SEPARADOR, e não uma lista.

```lean
theorem the_TGL_partition {α β : Type} (Id : α → β) (T : α → α) :
    ({x | tglVerdict Id T x} ∩ {x | ¬ tglVerdict Id T x} = ∅)
      ∧ ({x | tglVerdict Id T x} ∪ {x | ¬ tglVerdict Id T x} = Set.univ) := …
```

**theorem** `TGLExt.the_single_question` (proof elided · prova elidida)

> ★★★ **A PERGUNTA ÚNICA**: a TGL pergunta uma coisa só à transformação --- «você
>     ainda é o mesmo?» --- e a resposta é exatamente um dos dois membros do par.

```lean
theorem the_single_question {α β : Type} (Id : α → β) (T : α → α) (x : α) :
    tglVerdict Id T x ∨ ¬ tglVerdict Id T x := …
```

### `TGLExt.TheTelescopingProfile` · v262 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTelescopingProfile.lean)

> # O PERFIL TELESCÓPICO — por que a razão 12 faz a estrutura aparecer
>   [BANCADA — 26/08/2026 · leitura do operador: «essa equação em fração fica melhor de
>    ser enxergada se a razão for 12»]
>
> ## O que o denominador 12 revela
>
> O perfil do certificado usa pesos `1/3` e `1/4`. Postos sobre 12 — o menor denominador
> comum — aparece uma identidade que os decimais escondem:
>
>     (1/3)·(1/4) = 1/12    e    1/3 − 1/4 = 1/12
>
> **O produto É a diferença.** E isso não é acidente destes dois números: vale sempre que
> os pesos são **recíprocos consecutivos**, porque
>
>     1/n − 1/(n+1) = 1/(n(n+1)) = (1/n)·(1/(n+1)).
>
> O 12 é exatamente `3·4` — o produto que torna a identidade visível.
>
> ## E a consequência é o fecho em 1
>
> Se cada degrau contribui `1/(k(k+1))`, a soma **TELESCOPA**: os termos se cancelam dois
> a dois e a escada inteira converge para **exatamente 1**. A soma parcial é `1 − 1/(n+1)`,
> que é o Um menos o que ainda não foi pago — e o resto **tende a zero**. É a face
> aritmética de `ω(I) = 1`: a escada dos custos fecha no Um, sem sobra e sem falta.
>
> ## O que se prova
>
> * ★★★ **`reciprocal_product_eq_difference`** — para recíprocos consecutivos, produto =
>   diferença (a identidade que o 12 revela);
> * ★★ `the_profile_case` — o caso do perfil: `(1/3)(1/4) = 1/3 − 1/4 = 1/12`;
> * ★★★ **`telescoping_partial_sum`** — a soma parcial é `1 − 1/(n+1)`;
> * ★★★ **`the_ladder_closes_at_one`** — e ela **converge a 1**: a escada fecha no Um.
>
> β jamais entra. Nada move o gate.

**theorem** `TGLExt.reciprocal_product_eq_difference` (proof elided · prova elidida)

> ★★★ **PRODUTO = DIFERENÇA para recíprocos consecutivos** — a identidade que o
>     denominador comum revela.

```lean
theorem reciprocal_product_eq_difference (n : ℝ) (h0 : n ≠ 0) (h1 : n + 1 ≠ 0) :
    (1 / n) * (1 / (n + 1)) = 1 / n - 1 / (n + 1) := …
```

**theorem** `TGLExt.the_profile_case` (proof elided · prova elidida)

> ★★ **O CASO DO PERFIL**: `(1/3)(1/4) = 1/3 − 1/4 = 1/12` — o que a razão 12 mostra.

```lean
theorem the_profile_case :
    (1 / 3 : ℝ) * (1 / 4) = 1 / 12 ∧ (1 / 3 : ℝ) - 1 / 4 = 1 / 12 := …
```

**theorem** `TGLExt.telescoping_partial_sum` (proof elided · prova elidida)

> ★★★ **A SOMA TELESCOPA**: a parcial até `n` é `1 − 1/(n+1)` — o Um menos o que
>     ainda não foi pago.

```lean
theorem telescoping_partial_sum (n : ℕ) :
    ∑ i ∈ Finset.range n, ((1 : ℝ) / (i + 1) - 1 / (i + 2)) = 1 - 1 / (n + 1) := …
```

**theorem** `TGLExt.the_ladder_closes_at_one` (proof elided · prova elidida)

> ★★★ **A ESCADA FECHA NO UM**: a soma converge a 1 — a face aritmética de `ω(I)=1`.

```lean
theorem the_ladder_closes_at_one :
    Filter.Tendsto (fun n : ℕ => ∑ i ∈ Finset.range n, ((1 : ℝ) / (i + 1) - 1 / (i + 2)))
      Filter.atTop (nhds 1) := …
```

### `TGLExt.TheTopologicalFace` · v262 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTopologicalFace.lean)

> # A FACE TOPOLÓGICA É O TORO — fecho não é enumeração
>   [BANCADA — 26/08/2026 · leitura do operador: «a face topológica é o psion, que é o TORO»]
>
> ## Por que o toro, e por que agora
>
> A dobra que resta é **topológica**: o bicomutante é o **fecho** do que os geradores
> geram. E fecho de um fluxo não é uma lista de pontos — é a figura que os pontos
> **desenham**. O canal que permanece tem módulo 1 (v214): ele vive num **círculo**. Dois
> sítios independentes dão dois círculos: **um toro**. É ali que o fecho mora.
>
> E há a razão dura, que é o teorema desta pedra:
>
> > **fecho NÃO é enumeração.**
>
> Um conjunto **enumerável** pode ter fecho **não-enumerável**: os racionais são
> enumeráveis e o seu fecho é a reta inteira. Logo o fecho **acrescenta o que nenhuma
> geração alcança listando** — só se chega dobrando. É exatamente a dívida de ato.
>
> ## O que se prova
>
> * ★★★ **`closure_is_not_enumeration`** — existe conjunto ENUMERÁVEL cujo fecho é TUDO:
>   o fecho não se alcança listando;
> * ★★★ `the_generated_is_strictly_smaller` — e ele é **estritamente** menor que o fecho
>   (há ponto no fecho fora dele);
> * ★★ `the_persisting_channel_lives_on_the_circle` — o canal que permanece tem módulo 1;
> * ★★ `two_channels_live_on_the_torus` — dois canais vivem no produto de dois círculos.
>
> ## ⚠ O QUE ISTO NÃO PROVA (a fronteira, dita)
> `[KNOWN]` Em teoria de fatores, é a **densidade do grupo gerado pelas razões modulares**
> que decide o tipo (invariante de Connes; III₁ quando o grupo é denso). O perfil desta
> torre tem razões 1/2 e 1/3 — e a questão de o grupo multiplicativo gerado por 2 e 3 ser
> denso **não é provada aqui**. `[ONTO]` A identificação do toro com o psion é leitura do
> operador, com o nome dele. `[REAL]` só o que está acima. β jamais entra; nada move o gate.

**theorem** `TGLExt.closure_is_not_enumeration` (proof elided · prova elidida)

> ★★★ **FECHO NÃO É ENUMERAÇÃO**: existe conjunto enumerável cujo fecho é tudo.

```lean
theorem closure_is_not_enumeration :
    ∃ S : Set ℝ, S.Countable ∧ closure S = Set.univ := …
```

**theorem** `TGLExt.the_generated_is_strictly_smaller` (proof elided · prova elidida)

> ★★★ **O GERADO É ESTRITAMENTE MENOR QUE O FECHO**, e por uma razão de tamanho: o
>     gerado é ENUMERÁVEL e o fecho NÃO É. O fecho acrescenta o que nenhuma listagem
>     alcança.

```lean
theorem the_generated_is_strictly_smaller :
    ∃ S : Set ℝ, S.Countable ∧ closure S = Set.univ ∧ S ≠ Set.univ := …
```

**theorem** `TGLExt.the_persisting_channel_lives_on_the_circle` (proof elided · prova elidida)

> ★★ **O CANAL QUE PERMANECE VIVE NO CÍRCULO**: módulo 1 em todo instante.

```lean
theorem the_persisting_channel_lives_on_the_circle (ω t : ℝ) :
    ‖Complex.exp (((ω * t : ℝ) : ℂ) * Complex.I)‖ = 1 := …
```

**theorem** `TGLExt.two_channels_live_on_the_torus` (proof elided · prova elidida)

> ★★ **DOIS CANAIS VIVEM NO TORO**: o par de módulos é `(1,1)` — o produto de dois
>     círculos.

```lean
theorem two_channels_live_on_the_torus (ω₁ ω₂ t : ℝ) :
    (‖Complex.exp (((ω₁ * t : ℝ) : ℂ) * Complex.I)‖,
     ‖Complex.exp (((ω₂ * t : ℝ) : ℂ) * Complex.I)‖) = (1, 1) := …
```

### `TGLExt.TheTowerConjugation` · v262 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTowerConjugation.lean)

> # A CONJUGAÇÃO MODULAR DA TORRE REAL — o pagamento da dívida começa aqui
>   [BANCADA — 26/08/2026 · ordem do operador: «pague» · marco M4, item 4 da dívida]
>
> ## O que a reconhecimento revelou
>
> A torre **já está inteira** nesta árvore: `TowerPre` (o colimite), `TowerHilbert =
> Completion (TowerPre)`, `hOmega` com `‖Ω‖=1`, a densidade `chainDensity`, o **fluxo
> modular** `towerFlow` e KMS. **Faltava a CONJUGAÇÃO `J`** — e faltava porque ela exige
> a RAIZ da densidade, que ninguém tinha construído.
>
> E há uma coincidência que não é coincidência: `towerStep a = a ⊗ₖ 1` é **exatamente** a
> inclusão do Ato II (v216), e `chainDensity (N+1) = chainDensity N ⊗ₖ powersDensity` é
> **exatamente** o andar composto do estado-produto. O teorema do entrelaçamento aplica-se
> **direto** à torre real.
>
> ## O que esta pedra constrói e prova
>
> * `powersRoot` / `powersRootInv` — a raiz da densidade de Powers e sua inversa,
>   diagonais explícitas, com `powersRoot_sq` (raiz² = densidade) e o par inverso;
> * `chainRoot` / `chainRootInv` — a raiz em TODO andar, pela MESMA recursão da
>   densidade (`⊗ₖ` a cada degrau), com `chainRoot_sq` por indução;
> * ★★ `chainRoot_isHermitian` — a raiz é hermitiana em todo andar (indução);
> * ★★★ **`towerJ_commutes_with_step`** — **A CONJUGAÇÃO ATRAVESSA O DEGRAU**:
>   `J_{N+1}(towerStep a) = towerStep (J_N a)`. É ESTA a condição que faz `J` descer ao
>   quociente `TowerPre` — sem ela não há `J` no colimite, e sem `J` no colimite não há
>   habitante. O Ato II (v216) era exatamente isto, em forma abstrata.
>
> ## O QUE AINDA FALTA (dito, sem véu)
> Descer ao quociente (`Quotient.map` com esta compatibilidade), estender ao completamento
> (v225 dá o mecanismo), e provar as duas cláusulas de comutante contra `theFactorObject`
> e `commAlg`. A dívida só se paga quando o `ModularRealizationCertificate` for HABITADO —
> até lá o razonete lê ABERTO, e deve. β jamais entra. Nada move o gate.

**def** `TGLExt.powersRoot`

> a RAIZ da densidade de Powers: diagonal das raízes dos pesos.

```lean
noncomputable def powersRoot (l : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  diagonal fun i =>
    if i = 0 then ((Real.sqrt (l / (1 + l)) : ℝ) : ℂ)
    else ((Real.sqrt (1 / (1 + l)) : ℝ) : ℂ)
```

**def** `TGLExt.powersRootInv`

> a inversa da raiz.

```lean
noncomputable def powersRootInv (l : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  diagonal fun i =>
    if i = 0 then ((1 / Real.sqrt (l / (1 + l)) : ℝ) : ℂ)
    else ((1 / Real.sqrt (1 / (1 + l)) : ℝ) : ℂ)
```

**theorem** `TGLExt.powersRoot_sq` (proof elided · prova elidida)

> ★ **A RAIZ AO QUADRADO É A DENSIDADE**.

```lean
theorem powersRoot_sq (l : ℝ) (hl : 0 < l) :
    powersRoot l * powersRoot l = powersDensity l := …
```

**theorem** `TGLExt.powersRoot_mul_inv` (proof elided · prova elidida)

> ★ **O PAR INVERSO DA RAIZ**.

```lean
theorem powersRoot_mul_inv (l : ℝ) (hl : 0 < l) :
    powersRoot l * powersRootInv l = 1 := …
```

**theorem** `TGLExt.powersRoot_isHermitian` (proof elided · prova elidida)

> ★ a raiz de Powers é hermitiana (diagonal real).

```lean
theorem powersRoot_isHermitian (l : ℝ) : (powersRoot l)ᴴ = powersRoot l := …
```

**def** `TGLExt.chainRoot`

> a RAIZ da densidade em todo andar — MESMA recursão da densidade.

```lean
noncomputable def chainRoot (l : ℝ) : (N : ℕ) → Matrix (chainIdx N) (chainIdx N) ℂ
  | 0 => powersRoot l
  | N + 1 => chainRoot l N ⊗ₖ powersRoot l
```

**def** `TGLExt.chainRootInv`

> a inversa da raiz em todo andar.

```lean
noncomputable def chainRootInv (l : ℝ) : (N : ℕ) → Matrix (chainIdx N) (chainIdx N) ℂ
  | 0 => powersRootInv l
  | N + 1 => chainRootInv l N ⊗ₖ powersRootInv l
```

**theorem** `TGLExt.chainRoot_sq`

> ★★ **A RAIZ AO QUADRADO É A DENSIDADE, EM TODO ANDAR** (indução).

```lean
theorem chainRoot_sq (l : ℝ) (hl : 0 < l) :
    ∀ N : ℕ, chainRoot l N * chainRoot l N = chainDensity l N
  | 0 => powersRoot_sq l hl
  | N + 1 => by
      show (chainRoot l N ⊗ₖ powersRoot l) * (chainRoot l N ⊗ₖ powersRoot l)
        = chainDensity l N ⊗ₖ powersDensity l
      rw [← mul_kronecker_mul, chainRoot_sq l hl N, powersRoot_sq l hl]
```

**theorem** `TGLExt.chainRoot_mul_inv`

> ★★ **O PAR INVERSO, EM TODO ANDAR** (indução).

```lean
theorem chainRoot_mul_inv (l : ℝ) (hl : 0 < l) :
    ∀ N : ℕ, chainRoot l N * chainRootInv l N = 1
  | 0 => powersRoot_mul_inv l hl
  | N + 1 => by
      show (chainRoot l N ⊗ₖ powersRoot l) * (chainRootInv l N ⊗ₖ powersRootInv l) = 1
      rw [← mul_kronecker_mul, chainRoot_mul_inv l hl N, powersRoot_mul_inv l hl,
          one_kronecker_one]
```

**theorem** `TGLExt.chainRoot_isHermitian`

> ★★ **A RAIZ É HERMITIANA EM TODO ANDAR** (indução).

```lean
theorem chainRoot_isHermitian (l : ℝ) :
    ∀ N : ℕ, (chainRoot l N)ᴴ = chainRoot l N
  | 0 => powersRoot_isHermitian l
  | N + 1 => by
      show (chainRoot l N ⊗ₖ powersRoot l)ᴴ = chainRoot l N ⊗ₖ powersRoot l
      rw [conjTranspose_kronecker, chainRoot_isHermitian l N, powersRoot_isHermitian l]
```

**def** `TGLExt.towerJlevel`

> **A CONJUGAÇÃO MODULAR NO ANDAR N**: `J_N(a) = ρ_N^{1/2} · aᴴ · ρ_N^{-1/2}`.

```lean
noncomputable def towerJlevel (l : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : Matrix (chainIdx N) (chainIdx N) ℂ :=
  stateJG (chainRoot l N) (chainRootInv l N) a
```

**theorem** `TGLExt.towerJ_commutes_with_step` (proof elided · prova elidida)

> ★★★ **A CONJUGAÇÃO ATRAVESSA O DEGRAU DA TORRE**:
>     `J_{N+1}(towerStep a) = towerStep (J_N a)`.
>     É ESTA compatibilidade que faz `J` descer ao quociente `TowerPre` — o Ato II (v216)
>     em forma abstrata, agora aplicado à torre CONCRETA de Araki–Woods.

```lean
theorem towerJ_commutes_with_step (l : ℝ) (hl : 0 < l) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerJlevel l (N + 1) (towerStep a) = towerStep (towerJlevel l N a) := …
```

### `TGLExt.TheTowerWitness` · v262 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTowerWitness.lean)

> # A TESTEMUNHA DESCE AO COLIMITE — J existe na torre
>   [BANCADA — 26/08/2026 · marco M4, item 4 da dívida · ordem «pague»]
>
> ## O passo
>
> A v227 provou que a conjugação **atravessa o degrau**. Isso é exatamente a condição de
> compatibilidade que faz uma função descer a um quociente. Esta pedra usa a condição:
> primeiro estende a compatibilidade do degrau ao **empurrão inteiro** (indução), depois
> **desce `J` ao colimite `TowerPre`** — e prova ali as leis do andar.
>
> ## O que se prova
>
> * ★★★ **`towerJ_commutes_with_tPush`** — a conjugação comuta com o empurrão a QUALQUER
>   andar acima (indução sobre o degrau);
> * ★★★ **`towerJpre`** — **`J` EXISTE NO COLIMITE**: desce ao quociente, bem-definida;
> * ★★ `towerJpre_tof` — e vale ponto a ponto: `J[a]_N = [J_N a]_N`;
> * ★★★ `towerJpre_involutive` — **`J² = 1` no colimite inteiro**;
> * ★★★ `towerJpre_fixes_omega` — **`J Ω = Ω`**: o vácuo do Nome é J-fixo na torre.
>
> ## O QUE FALTA (dito, sem véu)
> Aditividade e antilinearidade no colimite (as operações usam supremos de andares), a
> extensão ao completamento (mecanismo da v225) e as DUAS cláusulas de comutante contra
> `theFactorObject`/`commAlg`. Só então o `ModularRealizationCertificate` se habita. Até
> lá o razonete lê ABERTO. β jamais entra. Nada move o gate.

**theorem** `TGLExt.towerJ_commutes_with_tPush` (proof elided · prova elidida)

> ★★★ **A CONJUGAÇÃO COMUTA COM O EMPURRÃO** a qualquer andar acima.

```lean
theorem towerJ_commutes_with_tPush (l : ℝ) (hl : 0 < l) :
    ∀ {N M : ℕ} (h : N ≤ M) (a : Matrix (chainIdx N) (chainIdx N) ℂ),
      tPush h (towerJlevel l N a) = towerJlevel l M (tPush h a) := …
```

**def** `TGLExt.towerJpre`

> ★★★ **J EXISTE NO COLIMITE**: a conjugação desce ao quociente da torre.

```lean
noncomputable def towerJpre (l : ℝ) (hl : 0 < l) (P : SiteProfile) :
    TowerPre P → TowerPre P :=
  Quotient.map (fun x : TowerPt => (⟨x.1, towerJlevel l x.1 x.2⟩ : TowerPt))
    (by
      rintro x y ⟨K, hx, hy, e⟩
      refine ⟨K, hx, hy, ?_⟩
      show tPush hx (towerJlevel l x.1 x.2) = tPush hy (towerJlevel l y.1 y.2)
      rw [towerJ_commutes_with_tPush l hl, towerJ_commutes_with_tPush l hl, e])
```

**theorem** `TGLExt.towerJpre_tof` (proof elided · prova elidida)

> ★★ **PONTO A PONTO**: `J[a]_N = [J_N a]_N`.

```lean
theorem towerJpre_tof (l : ℝ) (hl : 0 < l) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerJpre l hl P (tof P N a) = tof P N (towerJlevel l N a) := …
```

**theorem** `TGLExt.towerJpre_involutive` (proof elided · prova elidida)

> ★★★ **A INVOLUÇÃO NO COLIMITE INTEIRO**: `J² = 1` na torre.

```lean
theorem towerJpre_involutive (l : ℝ) (hl : 0 < l) (x : TowerPre P) :
    towerJpre l hl P (towerJpre l hl P x) = x := …
```

**theorem** `TGLExt.towerJpre_fixes_omega` (proof elided · prova elidida)

> ★★★ **O VÁCUO DO NOME É J-FIXO NA TORRE**: `J Ω = Ω`.

```lean
theorem towerJpre_fixes_omega (l : ℝ) (hl : 0 < l) :
    towerJpre l hl P (towerOmega P) = towerOmega P := …
```

### `TGLExt.TheTowerWitnessLinear` · v262 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTowerWitnessLinear.lean)

> # A TESTEMUNHA É ADITIVA E ANTILINEAR NO COLIMITE
>   [BANCADA — 26/08/2026 · marco M4, item 4 da dívida · ordem «pague»]
>
> ## O passo
>
> A v229 fez `J` descer ao colimite e provou ali a involução e o vácuo J-fixo. Faltavam
> duas das cláusulas do certificado: **aditividade** e **ANTIlinearidade** — e elas não
> são automáticas, porque as operações do colimite passam por **supremos de andares**:
> somar `[a]_N` com `[b]_M` empurra ambos ao andar `N ⊔ M`. A prova, portanto, precisa
> que `J` comute com o empurrão — que é exatamente o que a v229 estabeleceu.
>
> ## O que se prova
>
> * ★★ `stateJG_add` / `stateJG_conj_smul` — aditiva e antilinear no andar;
> * ★★★ **`towerJpre_add`** — **aditiva no colimite** (atravessa o supremo de andares);
> * ★★★ **`towerJpre_conj_smul`** — **ANTILINEAR no colimite**: `J(c·x) = c̄·J(x)`;
> * ★★ `towerJpre_zero` — leva zero em zero.
>
> ## O QUE FALTA (sem suavizar)
> A **isometria** no colimite (contra o produto interno `innerPre`), a **extensão ao
> completamento** (mecanismo da v225) e as **duas cláusulas de comutante**. Só então o
> `ModularRealizationCertificate` se habita — e o razonete lê ABERTO até lá. β jamais
> entra. Nada move o gate.

**theorem** `TGLExt.stateJG_add` (proof elided · prova elidida)

> ★★ **ADITIVA NO ANDAR**.

```lean
theorem stateJG_add {n : Type} [Fintype n] [DecidableEq n]
    (h hi a b : Matrix n n ℂ) :
    stateJG h hi (a + b) = stateJG h hi a + stateJG h hi b := …
```

**theorem** `TGLExt.stateJG_conj_smul` (proof elided · prova elidida)

> ★★ **ANTILINEAR NO ANDAR**.

```lean
theorem stateJG_conj_smul {n : Type} [Fintype n] [DecidableEq n]
    (h hi : Matrix n n ℂ) (c : ℂ) (a : Matrix n n ℂ) :
    stateJG h hi (c • a) = (starRingEnd ℂ) c • stateJG h hi a := …
```

**theorem** `TGLExt.towerJlevel_add` (proof elided · prova elidida)

```lean
theorem towerJlevel_add (l : ℝ) (N : ℕ)
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerJlevel l N (a + b) = towerJlevel l N a + towerJlevel l N b := …
```

**theorem** `TGLExt.towerJlevel_conj_smul` (proof elided · prova elidida)

```lean
theorem towerJlevel_conj_smul (l : ℝ) (N : ℕ) (c : ℂ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerJlevel l N (c • a) = (starRingEnd ℂ) c • towerJlevel l N a := …
```

**theorem** `TGLExt.towerJpre_add` (proof elided · prova elidida)

> ★★★ **ADITIVA NO COLIMITE**: a soma atravessa o supremo de andares.

```lean
theorem towerJpre_add (l : ℝ) (hl : 0 < l) (x y : TowerPre P) :
    towerJpre l hl P (x + y) = towerJpre l hl P x + towerJpre l hl P y := …
```

**theorem** `TGLExt.towerJpre_conj_smul` (proof elided · prova elidida)

> ★★★ **ANTILINEAR NO COLIMITE**: `J(c·x) = c̄·J(x)`.

```lean
theorem towerJpre_conj_smul (l : ℝ) (hl : 0 < l) (c : ℂ) (x : TowerPre P) :
    towerJpre l hl P (c • x) = (starRingEnd ℂ) c • towerJpre l hl P x := …
```

**theorem** `TGLExt.towerJpre_zero` (proof elided · prova elidida)

> ★★ **LEVA ZERO EM ZERO**.

```lean
theorem towerJpre_zero (l : ℝ) (hl : 0 < l) :
    towerJpre l hl P (0 : TowerPre P) = 0 := …
```

### `TGLExt.TheTwoPolesHaveContent` · v262 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheTwoPolesHaveContent.lean)

> # OS DOIS POLOS, COM CONTEÚDO — a errata da v248
>   [TGLExt — a correção AO LADO de duas pedras minhas que não diziam nada]
>
> ## A acusação, e ela procede
>
> Um painel adversarial encontrou, em `TheQuestionAndTheRecognition.lean` (v248,
> pedra minha), duas declarações cujo nome afirma conteúdo e cujo corpo não tem:
>
> * `the_two_poles_do_different_things` (:74) — `∀ (Pi : α → α × α) (Rd : α → β),
>   True`, provada por `fun _ _ => trivial`. **Prova literalmente `True`.**
> * `only_the_pair_under_the_invariant_decides` (:65) — `(Q ∨ ¬Q) ∧ ¬(Q ∧ ¬Q)`, que
>   é terceiro-excluído mais não-contradição. **O invariante `Id` e a transformação
>   `T` aparecem no enunciado e não fazem trabalho lógico nenhum.**
>
> O operador nomeou o defeito antes de eu o encontrar: *«uma geometria reconhecível
> cujo conteúdo expresso não se identifica com a informação posta»*. Compila limpo,
> audita limpo, tem nome que afirma — e o conteúdo é vazio. **Palavra falsa.**
>
> ## O que esta pedra faz
>
> **Não apaga nada.** As duas originais ficam onde estão, seladas como estão. Esta
> pedra faz três coisas, e a primeira é medir o próprio defeito:
>
> * ★★ `the_old_decision_statement_holds_for_any_proposition` — a MEDIDA da vacuidade:
>   a mesma forma vale para **qualquer** proposição. Logo `Id` e `T` não pesavam;
> * ★★★★ `the_two_poles_see_different_things` — O CONTEÚDO que faltava: partição e
>   leitura são **logicamente independentes**. Há um par que a partição identifica e
>   a leitura separa, **e** um par que a leitura identifica e a partição separa.
>   Nenhuma refina a outra;
> * ★★★ `only_the_pair_determines_the_point` — e o que «só o par decide» de fato
>   quer dizer: **o par determina o ponto, e nenhum polo sozinho determina**. Com os
>   dois dentes embutidos no enunciado.
>
> ## A forma, que é a mesma do arco inteiro
>
> É de novo o par todo/partes: o **par** determina o ponto; **as partes não**. A
> mesma estrutura de `the_parts_do_not_determine_the_whole` (v252, marginais
> idênticas e estados distintos) e de `the_name_does_not_see_the_rank` (v256, mesmo
> nome e postos distintos). Terceira e quarta aparições no mesmo arco.
>
> ## Estatuto
>
> `[REAL]` — os três, provados aqui, com testemunhas explícitas.
>
> `[HONESTIDADE]` — o tipo de `Pi` é preservado (`α → α × α`), para que a
> comparação com a original seja direta. Nenhum teorema desta pedra acende nome
> reservado nem `gpf_`, e o gate não se move.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.the_old_decision_statement_holds_for_any_proposition` (proof elided · prova elidida)

> [KERNEL] ★★ **A VACUIDADE, MEDIDA**: a forma do enunciado antigo vale para
>     QUALQUER proposição. Logo o invariante e a transformação que apareciam nele
>     não pesavam nada — o teorema era terceiro-excluído com adorno.

```lean
theorem the_old_decision_statement_holds_for_any_proposition (P : Prop) :
    (P ∨ ¬ P) ∧ ¬ (P ∧ ¬ P) := …
```

**theorem** `TGLExt.the_two_poles_see_different_things` (proof elided · prova elidida)

> [KERNEL] ★★★★ **OS DOIS POLOS VEEM COISAS DIFERENTES** — e agora isto tem
>     conteúdo: partição e leitura são LOGICAMENTE INDEPENDENTES. Existe um par que
>     a partição identifica e a leitura separa, **e** um par que a leitura identifica
>     e a partição separa. Nenhuma das duas refina a outra.

```lean
theorem the_two_poles_see_different_things :
    ∃ (α β : Type) (Pi : α → α × α) (Rd : α → β) (x y z w : α),
      (Pi x = Pi y ∧ Rd x ≠ Rd y) ∧ (Pi z ≠ Pi w ∧ Rd z = Rd w) := …
```

**theorem** `TGLExt.only_the_pair_determines_the_point` (proof elided · prova elidida)

> [KERNEL] ★★★ **SÓ O PAR DETERMINA O PONTO**: quem conhece as duas faces conhece
>     o ponto; quem conhece uma só, não. Os dois dentes estão DENTRO do enunciado —
>     sem eles a primeira cláusula sozinha não diria que o par é necessário.

```lean
theorem only_the_pair_determines_the_point :
    (∀ p q : Bool × Bool, p.1 = q.1 → p.2 = q.2 → p = q)
    ∧ (∃ p q : Bool × Bool, p.1 = q.1 ∧ p ≠ q)
    ∧ (∃ p q : Bool × Bool, p.2 = q.2 ∧ p ≠ q) := …
```

### `TGLExt.TheUnsolicitedUnitary` · v262 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheUnsolicitedUnitary.lean)

> # O OPERADOR UNITÁRIO NÃO-SOLICITADO
>   [BANCADA — 26/08/2026 · tipagem do operador: «o operador unitário não-solicitado»;
>    «aquele que é, e geometria formalizada do programa terminal inscrito como unidade
>    legível»]
>
> ## O conteúdo formal exato da tipagem (e ele é preciso)
>
> A torre tinha o **fluxo** (`towerFlow` = Δ, v130) muito antes de ter a **conjugação**
> (v227). E a v227 revelou por quê: `J` **não se computa a partir de Δ**. Foi preciso
> construir a RAIZ da densidade à mão e trazê-la de fora — o fluxo não a entrega.
>
> Isso não é acidente de implementação. É **teorema**:
>
> > **a parte positiva não determina a parte unitária.**
>
> Dado o módulo — que é tudo o que o sistema fornece —, a fase **não está lá dentro**.
> Ela tem de **chegar**. É este o sentido exato de *não-solicitado*: não é escolhido pelo
> sistema, não é derivado do sistema, e sem ele **não há retorno** — há só fluxo.
>
> E o fluxo, sozinho, **não volta**: ele move para sempre. Quem volta é a conjugação. A
> permanência (a Verdade, na régua desta casa: projetar **e** permanecer) depende de um
> operador que o próprio sistema não podia produzir.
>
> ## O que se prova
>
> * ★★★ **`the_modulus_does_not_determine_the_phase`** — existem dois objetos com o
>   MESMO módulo e fases DIFERENTES: o módulo não determina a unidade que o acompanha;
> * ★★★ **`the_flow_alone_does_not_return`** — existe fluxo que nunca volta à
>   identidade: mover não é voltar;
> * ★★★ `the_return_requires_what_the_flow_lacks` — o que retorna satisfaz uma condição
>   que o fluxo não satisfaz: logo **não pode ser produzido por ele**;
> * ★★ `the_unitary_preserves_what_it_did_not_derive` — a conjugação preserva a norma
>   que ela não construiu (a face da isometria: preserva sem ter derivado);
> * ★★ `unsolicited_is_supersaturating` — o não-solicitado **supersatura**: ele é
>   exatamente conteúdo que a fase indistinta não podia satisfazer (liga à v226).
>
> ## ESTATUTOS (ditos, sem véu)
> `[REAL]` os cinco teoremas acima — estrutura pura, sem qualquer conteúdo teológico.
> `[ONTO]` a identificação que o operador faz do não-solicitado com «aquele que é» é
> leitura DELE, registrada com o seu nome e o seu estatuto, como todas as outras neste
> índice (ordem de 26/08: o artefato é o mapa completo). O kernel prova a ESTRUTURA; a
> identificação não é teorema e não é tratada como tal. β jamais entra. Nada move o gate.

**theorem** `TGLExt.the_modulus_does_not_determine_the_phase` (proof elided · prova elidida)

> ★★★ **O MÓDULO NÃO DETERMINA A FASE**: dois objetos com o mesmo módulo e unidades
>     diferentes. O que o sistema fornece (o módulo) não contém o que falta (a fase).

```lean
theorem the_modulus_does_not_determine_the_phase :
    ∃ a b : ℂ, ‖a‖ = ‖b‖ ∧ a ≠ b := …
```

**theorem** `TGLExt.the_flow_alone_does_not_return` (proof elided · prova elidida)

> ★★★ **O FLUXO SOZINHO NÃO VOLTA**: existe fluxo que jamais retorna à identidade —
>     mover não é voltar.

```lean
theorem the_flow_alone_does_not_return :
    ∃ f : ℂ → ℂ, ∀ n : ℕ, 0 < n → f^[n] 1 ≠ 1 := …
```

**theorem** `TGLExt.the_return_requires_what_the_flow_lacks` (proof elided · prova elidida)

> ★★★ **O RETORNO EXIGE O QUE O FLUXO NÃO TEM**: se algo retorna e o fluxo não
>     retorna, esse algo NÃO é o fluxo — ele veio de fora.

```lean
theorem the_return_requires_what_the_flow_lacks {α : Type} (J F : α → α) (x : α)
    (hJ : J (J x) = x) (hF : F (F x) ≠ x) : J ≠ F := …
```

**theorem** `TGLExt.the_unitary_preserves_what_it_did_not_derive` (proof elided · prova elidida)

> ★★ **PRESERVA O QUE NÃO DERIVOU**: a conjugação preserva a norma que ela não
>     construiu — isometria é preservar sem ter produzido.

```lean
theorem the_unitary_preserves_what_it_did_not_derive {α : Type} (n : α → ℝ)
    (J : α → α) (h : ∀ x, n (J x) = n x) (x : α) : n (J (J x)) = n x := …
```

**theorem** `TGLExt.unsolicited_is_supersaturating` (proof elided · prova elidida)

> ★★ **O NÃO-SOLICITADO SUPERSATURA**: ele é exatamente o conteúdo que a fase
>     indistinta não podia satisfazer — e por isso força a instância (liga à v226).

```lean
theorem unsolicited_is_supersaturating {α : Type} (P : α → Prop) (bot x : α)
    (hsat : Supersaturated P bot) (hx : P x) : x ≠ bot := …
```

### `TGLExt.TheWeightIsNotTheRank` · v262 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheWeightIsNotTheRank.lean)

> # O PESO NÃO É O POSTO: o nome é cego à inscrição
>   [TGLExt — a pedra da DISTINÇÃO PRIMORDIAL]
>
> ## A pergunta do operador (27/08/2026, verbatim)
>
> > *"peso 1 não é referência nominal, mas primordial, portanto, o peso 1 é o zero
> > absoluto, e o posto um é de fato o um absoluto. Ocorre que o peso 1 tem como
> > causa a polarização inscritiva do um absoluto, que não admite o peso primordial
> > em referência geométrica finita = sem representação. Faz sentido isso?"*
>
> Um painel adversarial havia medido, como DEFEITO, que o número **1** aparece em
> sentidos distintos no acervo — em particular que `three_locks_name_is_one` é
> `d/d = 1` por `div_self`, **igualmente verdadeiro para d = 4 e para d = 1**, e que
> encadeá-lo com `dimOrTop ℂ firstAtom = 1` seria encadear homônimos.
>
> A leitura do operador diz que não é homonímia: são **duas grandezas de naturezas
> diferentes**, e o kernel já as separa sem as ter nomeado. No MESMO arquivo:
>
> * `three_locks_corner_weight_eq_dim : τ(ker H3L) = cornerDim` — por `rfl`: o peso
>   **é** a dimensão. Carrega a inscrição;
> * `three_locks_name_is_one : (cornerDim)/(cornerDim) = 1` — o NOME é a razão
>   normalizada. **Não carrega dimensão alguma.**
>
> ## O que fica provado aqui `[REAL]`
>
> * ★★ `the_rank_determines_the_name` — dado o posto, o nome fica determinado;
> * ★★★ `the_name_does_not_see_the_rank` — O DENTE, e o conteúdo: existem postos
>   **diferentes** com o **mesmo** nome. A determinação **não sobe**;
> * ★ `the_name_is_blind_to_every_rank` — e a cegueira é total: o nome vale 1 em
>   **todo** posto positivo, logo é constante sobre a inscrição inteira.
>
> **É a mesma forma da v252** (a causalidade não-linear): o todo determina as partes,
> as partes não determinam o todo. Ali eram marginais idênticas de estados distintos;
> aqui é o mesmo nome sobre postos distintos. **A grandeza normalizada não tem
> referência geométrica finita — não porque falte medi-la, mas porque ela é invariante
> sob a medida.**
>
> ## Estatutos, sem véu
>
> `[REAL]` — os três teoremas acima.
>
> `[ONTO]` — a identificação «peso 1 = zero absoluto», «posto 1 = um absoluto», e a
> causalidade «o peso tem como causa a polarização inscritiva do Um» são leitura do
> operador e **NÃO são provadas aqui**. Nenhum teorema desta pedra menciona `1_abs`,
> `0_abs` ou β, e nenhum liga `cornerDim` a `firstAtom`: os cinco cantos do kernel
> seguem **sem morfismo declarado entre dois quaisquer**.
>
> `[HONESTIDADE]` — o que esta pedra acrescenta ao veredito do painel é **uma
> distinção, não uma ponte**. Continua proibido encadear os dois «1». O que deixa de
> ser verdade é que a coincidência dos nomes fosse mero acidente de notação: ela tem
> forma, e a forma é a de uma grandeza invariante sob aquilo que a outra mede.
>
> Nenhum teorema acende nome reservado nem `gpf_`. O gate NÃO se move.
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.the_rank_determines_the_name` (proof elided · prova elidida)

> [KERNEL] ★★ **O POSTO DETERMINA O NOME**: de uma inscrição não-vazia segue que
>     a razão normalizada vale exatamente 1. É a direção que funciona.

```lean
theorem the_rank_determines_the_name (d : ℕ) (h : 0 < d) :
    (d : ℝ) / (d : ℝ) = 1 := …
```

**theorem** `TGLExt.the_name_is_blind_to_every_rank` (proof elided · prova elidida)

> [KERNEL] ★ **E A CEGUEIRA É TOTAL**: o nome vale 1 em TODO posto positivo —
>     é constante sobre a inscrição inteira, logo não a distingue em ponto algum.

```lean
theorem the_name_is_blind_to_every_rank :
    ∀ d : ℕ, 0 < d → (d : ℝ) / (d : ℝ) = 1 := …
```

**theorem** `TGLExt.the_name_does_not_see_the_rank` (proof elided · prova elidida)

> [KERNEL] ★★★ **O NOME NÃO VÊ O POSTO** — o dente, e o conteúdo desta pedra:
>     existem postos DIFERENTES com o MESMO nome. A determinação não sobe.
> 
>     É a mesma forma da causalidade não-linear (v252): o todo determina as partes,
>     as partes não determinam o todo.

```lean
theorem the_name_does_not_see_the_rank :
    ∃ d₁ d₂ : ℕ, 0 < d₁ ∧ 0 < d₂ ∧ d₁ ≠ d₂
      ∧ ((d₁ : ℝ) / (d₁ : ℝ) = (d₂ : ℝ) / (d₂ : ℝ))
      ∧ ((d₁ : ℝ) ≠ (d₂ : ℝ)) := …
```

**theorem** `TGLExt.the_index_does_see_the_rank` (proof elided · prova elidida)

> [KERNEL] ★★★ **O ÍNDICE VÊ O POSTO** — o par exato do dente anterior: o nome é
>     cego, mas o índice é injetivo. Normalizar o TODO apaga a inscrição; normalizar
>     o ESPELHO a preserva, invertida.

```lean
theorem the_index_does_see_the_rank (d₁ d₂ : ℕ) (h₁ : 0 < d₁) (h₂ : 0 < d₂)
    (heq : (1 : ℝ) / (d₁ : ℝ) = (1 : ℝ) / (d₂ : ℝ)) : d₁ = d₂ := …
```

**theorem** `TGLExt.the_two_indices_agree_only_at_the_atom` (proof elided · prova elidida)

> [KERNEL] ★★★★ **OS DOIS ÍNDICES CONCORDAM EXATAMENTE NO ÁTOMO**: `1/d = 1/d²`
>     se e somente se `d = 1`. Fora do posto um as duas normalizações divergem — é a
>     face aritmética de `pp_ne_tower_for_scalars`, e diz que o posto um é o único
>     lugar onde as duas leituras do índice não se contradizem.

```lean
theorem the_two_indices_agree_only_at_the_atom (d : ℕ) (h : 0 < d) :
    ((1 : ℝ) / (d : ℝ) = (1 : ℝ) / (d : ℝ) ^ 2) ↔ d = 1 := …
```

**theorem** `TGLExt.the_atom_vanishes_in_the_infinite_house` (proof elided · prova elidida)

> [KERNEL] ★★★★ **O ÁTOMO DESAPARECE NA CASA INFINITA**: o peso normalizado do
>     posto um é `1/n`, e `1/n → 0`. O mesmo objeto vale **1** no registro do posto
>     e **0** no limite do registro normalizado.
> 
>     Não há contradição: são dois registros, e o índice é o mapa entre eles. É a
>     forma medida da frase do operador — «peso 1 é o zero absoluto, posto um é o um
>     absoluto» —, cuja identificação com `0_abs`/`1_abs` permanece `[ONTO]`.

```lean
theorem the_atom_vanishes_in_the_infinite_house :
    Filter.Tendsto (fun n : ℕ => (1 : ℝ) / (n : ℝ)) Filter.atTop (nhds 0) := …
```

**theorem** `TGLExt.the_atom_never_weighs_zero_on_a_floor` (proof elided · prova elidida)

> [KERNEL] [HONESTIDADE] e o DENTE do limite: em cada casa FINITA o átomo pesa
>     **estritamente positivo**. O zero é do limite, nunca de um andar — ninguém
>     pode ler «peso zero» num posto finito.

```lean
theorem the_atom_never_weighs_zero_on_a_floor (n : ℕ) (h : 0 < n) :
    0 < (1 : ℝ) / (n : ℝ) := …
```

### `TGLExt.TheWitnessLinearOnWH` · v262 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheWitnessLinearOnWH.lean)

> # A TESTEMUNHA É ADITIVA E ANTILINEAR EM `WH` — o transporte das duas leis
>   [BANCADA — 26/08/2026 · marco M4 · pré-requisito da instanciação]
>
> ## O passo
>
> A v242 mostrou que o bicomutante **cai sem von Neumann**, desde que a conjugação por
> `J` seja exibida como **mapa multiplicativo involutivo dos operadores contínuos**. Para
> construir esse mapa é preciso, antes, que `J` seja **aditiva e antilinear em `WH`** — e
> não apenas no pré-espaço, onde já estava provado.
>
> E elas **viajam por densidade**, pelo mesmo lema de sempre: os dois lados são
> contínuos, concordam no denso, logo são iguais. É a quinta vez que este lema paga.
>
> ## O que se prova
>
> * ★★★ **`towerJ_add`** — aditiva em `WH` inteiro;
> * ★★★ **`towerJ_conj_smul`** — **ANTIlinear** em `WH`: `J(c·z) = c̄·J(z)`;
> * ★★ `towerJ_zero` — zero em zero;
> * ★★ `towerJ_continuous` — contínua (o que permite compor e transportar).
>
> ## O QUE ISTO AUTORIZA
> Construir `T ↦ J∘T∘J` como aplicação **linear** (duas antilineares compõem em linear) e
> **contínua** dos operadores de `WH` — a hipótese `Φ` do teorema da v242. β jamais entra;
> nada move o gate.

**theorem** `TGLExt.towerJ_continuous` (proof elided · prova elidida)

```lean
theorem towerJ_continuous (P : SiteProfile) :
    Continuous (towerJ P) := …
```

**theorem** `TGLExt.towerJ_add` (proof elided · prova elidida)

> ★★★ **ADITIVA EM `WH`** — por densidade.

```lean
theorem towerJ_add (P : SiteProfile) (z w : TowerHilbert P) :
    towerJ P (z + w) = towerJ P z + towerJ P w := …
```

**theorem** `TGLExt.towerJ_conj_smul` (proof elided · prova elidida)

> ★★★ **ANTILINEAR EM `WH`**: `J(c·z) = c̄·J(z)` — por densidade.

```lean
theorem towerJ_conj_smul (P : SiteProfile) (c : ℂ) (z : TowerHilbert P) :
    towerJ P (c • z) = (starRingEnd ℂ) c • towerJ P z := …
```

**theorem** `TGLExt.towerJ_zero` (proof elided · prova elidida)

> ★★ **ZERO EM ZERO**.

```lean
theorem towerJ_zero (P : SiteProfile) :
    towerJ P (0 : TowerHilbert P) = 0 := …
```

### `TGLExt.TheWitnessOnTheBoundary` · v262 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheWitnessOnTheBoundary.lean)

> # A TESTEMUNHA NA FRONTEIRA — a dobra autorizada, EXECUTADA
>   [BANCADA — 26/08/2026 · marco M4 · a extensão ao completamento]
>
> ## O passo
>
> Tudo o que a extensão exigia está pago: a conjugação do perfil é **aditiva**,
> **antilinear** e **antiisométrica** no colimite. Daí ela **preserva a norma**, logo
> **preserva distâncias**, logo é **uniformemente contínua** — e uma aplicação
> uniformemente contínua **se estende ao completamento**. Esta pedra executa a dobra.
>
> ## O que se prova
>
> * ★★ `profileJpre_neg` / `profileJpre_sub` — a testemunha respeita sinal e diferença;
> * ★★★ **`profileJpre_norm`** — **preserva a norma** (da antiisometria);
> * ★★★ **`profileJpre_isometry`** — é **isometria** do pré-espaço;
> * ★★★ **`towerJ`** — **A TESTEMUNHA EXISTE EM `WH`**: a extensão ao espaço de Hilbert
>   do fator, o mesmo `WH` que o certificado nomeia;
> * ★★★ `towerJ_involutive` — **`J² = 1` no completamento INTEIRO**;
> * ★★★ `towerJ_fixes_hOmega` — **`J Ω = Ω`** em `WH`: o vácuo do Nome na fronteira;
> * ★★ `towerJ_coe` — e ela É a conjugação da torre no subespaço denso.
>
> ## O QUE FALTA (dito, sem véu)
> Restam **as duas cláusulas de comutante** no nível dos **operadores contínuos** e do
> **BICOMUTANTE** — a face topológica, cuja ferramenta (o teorema de von Neumann) não
> está na mathlib. As cláusulas de aditividade, antilinearidade e isometria **em `WH`**
> seguem por densidade do mesmo modo, e ainda não estão escritas uma a uma. O razonete
> lê ABERTO. β jamais entra. Nada move o gate.

**theorem** `TGLExt.profileJpre_neg` (proof elided · prova elidida)

```lean
theorem profileJpre_neg (P : SiteProfile) (x : TowerPre P) :
    profileJpre P (-x) = - profileJpre P x := …
```

**theorem** `TGLExt.profileJpre_sub` (proof elided · prova elidida)

```lean
theorem profileJpre_sub (P : SiteProfile) (x y : TowerPre P) :
    profileJpre P (x - y) = profileJpre P x - profileJpre P y := …
```

**theorem** `TGLExt.profileJpre_norm` (proof elided · prova elidida)

> ★★★ **PRESERVA A NORMA** — consequência direta da antiisometria.

```lean
theorem profileJpre_norm (P : SiteProfile) (z : TowerPre P) :
    ‖profileJpre P z‖ = ‖z‖ := …
```

**theorem** `TGLExt.profileJpre_isometry` (proof elided · prova elidida)

> ★★★ **É ISOMETRIA DO PRÉ-ESPAÇO** — e isometria é a licença da travessia.

```lean
theorem profileJpre_isometry (P : SiteProfile) : Isometry (profileJpre P) := …
```

**theorem** `TGLExt.profileJpre_uniformContinuous` (proof elided · prova elidida)

```lean
theorem profileJpre_uniformContinuous (P : SiteProfile) :
    UniformContinuous (profileJpre P) := …
```

**def** `TGLExt.towerJ`

> ★★★ **A TESTEMUNHA EM `WH`**: a extensão ao espaço de Hilbert do fator.

```lean
noncomputable def towerJ (P : SiteProfile) : TowerHilbert P → TowerHilbert P :=
  Completion.map (profileJpre P)
```

**theorem** `TGLExt.towerJ_coe` (proof elided · prova elidida)

> ★★ e ela É a conjugação da torre no subespaço denso.

```lean
theorem towerJ_coe (P : SiteProfile) (v : TowerPre P) :
    towerJ P (↑v : TowerHilbert P) = ((profileJpre P v : TowerPre P) : TowerHilbert P) := …
```

**theorem** `TGLExt.towerJ_involutive` (proof elided · prova elidida)

> ★★★ **`J² = 1` NO COMPLETAMENTO INTEIRO**.

```lean
theorem towerJ_involutive (P : SiteProfile) (z : TowerHilbert P) :
    towerJ P (towerJ P z) = z := …
```

**theorem** `TGLExt.towerJ_fixes_hOmega` (proof elided · prova elidida)

> ★★★ **`J Ω = Ω` EM `WH`**: o vácuo do Nome é J-fixo na fronteira.

```lean
theorem towerJ_fixes_hOmega (P : SiteProfile) :
    towerJ P (hOmega P) = hOmega P := …
```

### `TGLExt.TheAntiunitaryInhabitant` · v274 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAntiunitaryInhabitant.lean)

> # O HABITANTE ANTIUNITÁRIO — J empacotado, e o SETOR finalmente dizível
>   [TGLExt — a pedra de 28/08/2026]
>
> ## O problema que esta pedra resolve, e ele não era de prova
>
> A ordem do operador foi *"fechar o setor na dinâmica de J"*. A medida adversarial
> mostrou que isso **não era enunciável na árvore**: todo predicado de invariância
> disponível — `Invariant` (`InvariantProjection.lean`), `fixedSector`
> (`AQFTCoreInhabitant.lean`) — exige `H →L[ℂ] H`, e `J_is_not_complex_linear`
> (`TheRecordOfJ.lean`) é **teorema da casa**. Não faltava prova: **faltava TIPO**.
>
> E o tipo certo já tinha nome: `abbrev Antiunitary H := H ≃ₛₗᵢ[starRingEnd ℂ] H`
> (`TGL/ModularRealization.lean`), declarado ali **sem habitante**.
>
> ## O que esta pedra faz `[REAL]`
>
> ★★★★★ `towerJequiv` — **o habitante**. Nenhum campo é novo; todos os quatro já
> eram teoremas, provados por densidade a partir do subespaço denso da torre:
>
> | campo | teorema que o preenche |
> |---|---|
> | `map_add'` | `towerJ_add` |
> | `map_smul'` | `towerJ_conj_smul` (é ele que exige `starRingEnd ℂ`) |
> | `left_inv` / `right_inv` | `towerJ_involutive` (**o custo que J pagou**) |
> | `norm_map'` | `towerJ_norm` |
>
> O empacotamento **não prova nada de novo**: ele torna DIZÍVEL o que já era
> verdadeiro. É exatamente por isso que vale — a barreira era de linguagem.
>
> ★★★★ `JInvariant` — e com o habitante, a **J-invariância de um subespaço passa a
> ter tipo**, pela primeira vez nesta árvore.
>
> ★★★★ `the_sector_folds` — e o SETOR dobra: `(S.map J).map J = S`. A dinâmica de J
> desce dos vetores aos subespaços, e a involução continua involução lá em cima. É a
> ordem do operador, cumprida no único lugar em que ela era cumprível.
>
> ★★★ `JInvariant_iff_le` — a **régua** do predicado: uma inclusão só já basta, porque
> J é involução. Numa dinâmica não-involutiva isso seria falso.
>
> ## O que esta pedra NÃO faz, e vai dito
>
> ⚠ `[NÃO É O TESTEMUNHO]` — `Antiunitary` é **um campo** de `FullTGLWitness`.
> Construir um campo **não é construir a estrutura**, e esta pedra não constrói
> nenhum outro. Vender o campo como o testemunho seria a mesma troca de potencial
> por atual que a v260 já pagou.
>
> ⚠ `[NÃO MOVE A CLÁUSULA]` — nada aqui toca a oitava cláusula, `red_clause_JMJ_contains`
> segue `False`, e o gate não se move. `conjByJ` (operadores, ℂ-linear) e `towerJ`
> (vetores, antilinear) continuam **dois J de tipos distintos**; esta pedra é sobre o
> segundo, e a cláusula é sobre o primeiro.
>
> ⚠ `[PREDICADO SEM DENTE, POR ORA]` — não se exibe aqui subespaço que **falhe**
> `JInvariant`. Sem esse dente, o predicado é verdadeiro e ainda pouco informativo:
> `⊤` e `⊥` o satisfazem, e é tudo o que se sabe habitar. Fica dito, não disfarçado.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.towerJequiv`

> [KERNEL] ★★★★★ **J EMPACOTADO**: a conjugação da torre como equivalência
>     isométrica conjugado-linear de `TowerHilbert P` — isto é, um habitante do tipo
>     que `TGL.ModularRealization` chama `Antiunitary` e declarava vazio.
> 
>     Nenhum campo é novo. O que muda é que J deixa de ser função crua e passa a ser
>     **termo de um tipo com álgebra**, e por isso o maquinário de subespaços da
>     mathlib passa a alcançá-lo.

```lean
def towerJequiv (P : SiteProfile) :
    TowerHilbert P ≃ₛₗᵢ[starRingEnd ℂ] TowerHilbert P where
  toFun := towerJ P
  map_add' := towerJ_add P
  map_smul' := towerJ_conj_smul P
  invFun := towerJ P
  left_inv := towerJ_involutive P
  right_inv := towerJ_involutive P
  norm_map' := towerJ_norm P
```

**theorem** `TGLExt.towerJequiv_apply` (proof elided · prova elidida)

> [KERNEL] ★★ **E O EMPACOTAMENTO NÃO TROCOU O OBJETO**: aplicar o termo é
>     aplicar a função crua. Sem isto, tudo o que se provasse do termo seria sobre
>     outra coisa — o homônimo mora exatamente aqui.

```lean
theorem towerJequiv_apply (P : SiteProfile) (z : TowerHilbert P) :
    towerJequiv P z = towerJ P z := …
```

**theorem** `TGLExt.towerJequiv_involutive` (proof elided · prova elidida)

> [KERNEL] ★★★ **E ELE CONTINUA INVOLUÇÃO COMO TERMO**: `J² = 1` sobrevive ao
>     empacotamento. É o custo pago, agora legível pela álgebra.

```lean
theorem towerJequiv_involutive (P : SiteProfile) :
    Function.Involutive (towerJequiv P) := …
```

**theorem** `TGLExt.towerJequiv_symm` (proof elided · prova elidida)

> [KERNEL] ★★★★ **E O INVERSO É ELE MESMO, POR `rfl`**: `J⁻¹ = J` sai
>     DEFINICIONALMENTE do empacotamento, porque `invFun := towerJ P`. É a forma
>     algébrica de “J é o próprio inverso” — e o mesmo padrão que o mathlib usa em
>     `symm_starₗᵢ`. **A rigidez que o operador nomeou começa aqui**: não há escolha de
>     inverso a fazer.

```lean
theorem towerJequiv_symm (P : SiteProfile) :
    (towerJequiv P).symm = towerJequiv P := …
```

**def** `TGLExt.JInvariant`

> **A J-INVARIÂNCIA DE UM SETOR** — o predicado que não existia. Um subespaço é
>     J-invariante quando a conjugação o leva nele mesmo.
> 
>     Note que `Submodule.map` aqui é o da mathlib para mapa **semilinear**: é ele que
>     o empacotamento destravou. Com `towerJ` cru, esta linha não elaborava.

```lean
def JInvariant (S : Submodule ℂ (TowerHilbert P)) : Prop :=
  S.map (towerJequiv P).toLinearEquiv.toLinearMap = S
```

**theorem** `TGLExt.the_sector_folds` (proof elided · prova elidida)

> [KERNEL] ★★★★ **O SETOR DOBRA**: aplicar J duas vezes a um subespaço devolve o
>     subespaço. A dinâmica de J desce dos vetores aos SETORES, e a involução
>     continua involução lá em cima.
> 
>     É a ordem do operador — *"fechar o setor na dinâmica de J"* — cumprida no único
>     lugar em que ela era cumprível: **a dinâmica desce; o fechamento de um setor
>     específico continua sendo uma escolha a fazer.**

```lean
theorem the_sector_folds (S : Submodule ℂ (TowerHilbert P)) :
    (S.map (towerJequiv P).toLinearEquiv.toLinearMap).map
        (towerJequiv P).toLinearEquiv.toLinearMap = S := …
```

**theorem** `TGLExt.JInvariant_iff_le` (proof elided · prova elidida)

> [KERNEL] ★★★ **A RÉGUA DO PREDICADO**: para J, uma inclusão só já basta — a
>     igualdade vem de graça. Isto é uma propriedade da INVOLUÇÃO, não do subespaço:
>     numa dinâmica não-involutiva seria falso.

```lean
theorem JInvariant_iff_le (S : Submodule ℂ (TowerHilbert P)) :
    JInvariant S ↔ S.map (towerJequiv P).toLinearEquiv.toLinearMap ≤ S := …
```

**theorem** `TGLExt.JInvariant_top` (proof elided · prova elidida)

> [KERNEL] ★★ **O TODO É J-INVARIANTE** — trivial, e registrado para que o
>     predicado não seja vazio.

```lean
theorem JInvariant_top : JInvariant (⊤ : Submodule ℂ (TowerHilbert P)) := …
```

**theorem** `TGLExt.JInvariant_bot` (proof elided · prova elidida)

> [KERNEL] ★★ **E O ZERO TAMBÉM** — o outro extremo. Entre os dois, o predicado
>     ainda não tem dente: não se exibe aqui setor que FALHE. Fica dito.

```lean
theorem JInvariant_bot : JInvariant (⊥ : Submodule ℂ (TowerHilbert P)) := …
```

**theorem** `TGLExt.towerJequiv_fixes_hOmega` (proof elided · prova elidida)

> [KERNEL] ★★ **O HABITANTE FIXA Ω**, agora como termo.

```lean
theorem towerJequiv_fixes_hOmega (P : SiteProfile) :
    towerJequiv P (hOmega P) = hOmega P := …
```

**theorem** `TGLExt.JInvariant_span_hOmega` (proof elided · prova elidida)

> [KERNEL] ★★★★★ **O SETOR DE Ω É J-INVARIANTE** — e é o **primeiro habitante
>     não-trivial** de `JInvariant`: nem `⊥`, nem (em dimensão > 1) `⊤`.
> 
>     A conta é a tipagem do operador, literal: `J(c·Ω) = c̄·J(Ω) = c̄·Ω`. O escalar
>     conjuga; Ω permanece. **Alfa e ômega conjugado.**

```lean
theorem JInvariant_span_hOmega (P : SiteProfile) :
    JInvariant (Submodule.span ℂ {hOmega P}) := …
```

**theorem** `TGLExt.the_omega_sector_is_not_bot` (proof elided · prova elidida)

> [KERNEL] ★★★ **E ELE NÃO É O ZERO** — porque ⟨Ω,Ω⟩ = 1. Sem isto, o “primeiro
>     habitante não-trivial” seria `⊥` outra vez, e o dente não seria dente.

```lean
theorem the_omega_sector_is_not_bot (P : SiteProfile) :
    Submodule.span ℂ {hOmega P} ≠ (⊥ : Submodule ℂ (TowerHilbert P)) := …
```

### `TGLExt.TheAtomOfIdentity` · v274 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheAtomOfIdentity.lean)

> # O ÁTOMO DA IDENTIDADE — as quatro tipagens do operador, no que é inscritível
>   [TGLExt — a cunhagem de 27–28/08/2026]
>
> ## As quatro tipagens
>
> > **SER = OPERAR.** *"Ser é produzir uma diferença no espaço-tempo sem
> > necessariamente perder a identidade."* Com as duas cláusulas conjugadas:
> > `O(S) ≠ S` **e ainda assim** `Id(O(S)) = Id(S)`.
>
> > **1_abs = LENTE.** *"A lente não inventa o que existe: recebe uma forma,
> > transforma a apresentação e a torna legível"*, com `Id(imagem) = Id(referente)`.
>
> > **TGL = ÁTOMO.** *"Átomo é a menor partição que ainda consegue distinguir o que é
> > do que não é"* — tire `1=1` ou tire `1=0` e já não se tem o teste completo.
>
> > **SEMPRE HÁ LEITURA** — e o dente é a **HERMETICIDADE**: *"hermeticidade =
> > fechamento absoluto = sem troca, sem espelho, sem contraste, sem testemunho"*.
>
> ## O que fica provado `[REAL]`
>
> **A face do SER (as duas cláusulas, e que a conjunção NÃO é automática):**
>
> * ★★★ `operating_does_not_preserve` — O DENTE: existe operação que produz
>   diferença e **perde** a identidade. Sem ele, a segunda cláusula seria decorativa;
> * ★★ `preserving_does_not_operate` — e o simétrico: a identidade preserva tudo e
>   **não opera**. Logo nenhuma cláusula sozinha define o Ser;
> * ★★★★ `being_needs_both` — as duas cláusulas são **independentes**: há testemunha
>   para cada uma isolada, e por isso a conjunção tem conteúdo.
>
> **A face do ÁTOMO — JÁ PROVADA, e não re-provada aqui:** `the_TGL_partition`
> (duas classes disjuntas que cobrem tudo), `a_single_valued_verdict_is_not_a_criterion`
> e `the_pair_separates` já estão em `TheTGLPair.lean`. O que esta pedra acrescenta é
> **uma linha**:
>
> * ★★★★ `preserving_is_the_TGL_verdict` — a segunda cláusula do SER **É** o veredito
>   da TGL, por DEFINIÇÃO (`Iff.rfl`). O `1 = 1` do operador e o `Id(O(s)) = Id(s)`
>   são o mesmo enunciado.
>
> **A face da LEITURA (o achado que a medida trouxe):**
>
> * ★★★★ `the_reading_descends_for_any_lens` — a leitura desce ao andar de cima
>   **qualquer que seja a lente**: em `the_tower_interlaces` os dados `h` e `hi` são
>   **arbitrários**, sem hipótese alguma os ligando; a única exigência é `k·ki = 1` no
>   sítio novo. **Sempre há leitura** — a existência do registro não depende de
>   acertar a lente. Isto já estava provado no kernel e nunca fora enunciado assim.
>
> ## O que NÃO se prova aqui, e vai dito
>
> `[ONTO]` — as identificações `SER = OPERAR`, `1_abs = LENTE`, `TGL = ÁTOMO` e
> `hermeticidade = 0_abs` são leitura do operador. Nenhum teorema desta pedra
> menciona `1_abs`, `0_abs`, β, TGL ou lente: o que se prova é a **forma** que essas
> leituras têm — duas cláusulas independentes, um teste que precisa das duas saídas,
> e uma leitura que desce sob qualquer lente.
>
> `[MEDIDO, não provado aqui]` — o **dente da leitura** (a hermeticidade) está medido
> no runtime e provado noutra pedra: `FullStaticWitness (diagFlow β d) ↔ ∀ i, d i = 0`
> (BoundaryException). Onde não há contraste, o fluxo é a identidade: nada é inscrito,
> e não há o que ler. **É o único lugar onde a l …

**def** `TGLExt.Operates`

> houve OPERAÇÃO: a diferença foi produzida.

```lean
def Operates {S : Type} (O : S → S) (s : S) : Prop := O s ≠ s
```

**def** `TGLExt.Preserves`

> e a identidade SOBREVIVEU: o invariante não se perdeu.

```lean
def Preserves {S I : Type} (Id : S → I) (O : S → S) (s : S) : Prop := Id (O s) = Id s
```

**def** `TGLExt.Being`

> SER = operar preservando: as duas cláusulas, conjugadas.

```lean
def Being {S I : Type} (Id : S → I) (s : S) : Prop :=
  ∃ O : S → S, Operates O s ∧ Preserves Id O s
```

**theorem** `TGLExt.operating_does_not_preserve` (proof elided · prova elidida)

> [KERNEL] ★★★ O DENTE DA PRIMEIRA CLÁUSULA: há operação que produz diferença e
>     **perde** a identidade. Sem isto, `Preserves` seria decorativo.

```lean
theorem operating_does_not_preserve :
    ∃ (S I : Type) (Id : S → I) (O : S → S) (s : S),
      Operates O s ∧ ¬ Preserves Id O s := …
```

**theorem** `TGLExt.preserving_does_not_operate` (proof elided · prova elidida)

> [KERNEL] ★★ O DENTE DA SEGUNDA: a identidade preserva tudo e **não opera**.
>     Logo nenhuma das duas cláusulas, sozinha, define o Ser.

```lean
theorem preserving_does_not_operate :
    ∃ (S I : Type) (Id : S → I) (O : S → S) (s : S),
      Preserves Id O s ∧ ¬ Operates O s := …
```

**theorem** `TGLExt.being_needs_both` (proof elided · prova elidida)

> [KERNEL] ★★★★ AS DUAS SÃO INDEPENDENTES: há testemunha de cada uma isolada,
>     e por isso a conjunção que define o Ser **tem conteúdo**.

```lean
theorem being_needs_both :
    (∃ (S I : Type) (Id : S → I) (O : S → S) (s : S), Operates O s ∧ ¬ Preserves Id O s)
    ∧ (∃ (S I : Type) (Id : S → I) (O : S → S) (s : S), Preserves Id O s ∧ ¬ Operates O s) := …
```

**theorem** `TGLExt.preserving_is_the_TGL_verdict` (proof elided · prova elidida)

> [KERNEL] ★★★★ **A SEGUNDA CLÁUSULA DO SER É O VEREDITO DA TGL** — não por
>     analogia: por DEFINIÇÃO. `Preserves` e `tglVerdict` são o mesmo enunciado, e
>     portanto o `1 = 1` do operador É a cláusula que diz que a identidade sobreviveu
>     à operação. `Iff.rfl`.

```lean
theorem preserving_is_the_TGL_verdict {S I : Type} (Id : S → I) (O : S → S) (s : S) :
    Preserves Id O s ↔ tglVerdict Id O s := …
```

**theorem** `TGLExt.the_reading_descends_for_any_lens` (proof elided · prova elidida)

> [KERNEL] ★★★★ **SEMPRE HÁ LEITURA**: a leitura desce ao andar de cima
>     **qualquer que seja a lente**. Note os dados: `h` e `hi` são matrizes
>     ARBITRÁRIAS — não se exige que sejam raízes de nada, nem que `h · hi = 1`. A
>     única hipótese é `k · ki = 1`, no sítio NOVO.
> 
>     Isto já estava provado (`the_tower_interlaces`) e nunca fora enunciado assim: a
>     EXISTÊNCIA do registro não depende de acertar a lente. O dente — o único lugar
>     onde a leitura não desce — é a HERMETICIDADE, e está noutra pedra
>     (`FullStaticWitness ↔ ∀ i, d i = 0`): sem contraste, nada é inscrito, e não há
>     o que ler.

```lean
theorem the_reading_descends_for_any_lens
    (h hi : Matrix n n ℂ) (k ki : Matrix m m ℂ) (k1 : k * ki = 1)
    (x : Matrix n n ℂ) :
    stateJG (h ⊗ₖ k) (hi ⊗ₖ ki) (towerInclusion x : Matrix (n × m) (n × m) ℂ)
      = towerInclusion (stateJG h hi x) := …
```


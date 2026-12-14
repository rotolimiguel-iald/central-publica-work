<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 62 of 138 · parte 62 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_061.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_063.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.WedgeNetFiniteDiamond` · v364 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/WedgeNetFiniteDiamond.lean)

> Scope audit of the existing PRODUCT_TOWER regional witness.
> No new net, physical state, dynamics, or gate is defined here.
> The geometric region is an ordinary round open Minkowski diamond.
> The result applies to the existing wedgeNet, not to every AQFT net.

**theorem** `ChatgptAudit.WedgeNetFiniteDiamond.no_right_wedge_of_upper_bound` (proof elided · prova elidida)

> A region with an upper bound on its first spatial coordinate contains no
> translated right wedge.

```lean
theorem no_right_wedge_of_upper_bound (O : Set (Fin 4 → ℝ)) (b : ℝ)
    (h : ∀ x ∈ O, x 1 ≤ b) : ¬ hasRW O := …
```

**theorem** `ChatgptAudit.WedgeNetFiniteDiamond.no_left_wedge_of_lower_bound` (proof elided · prova elidida)

> The analogous lower-bound obstruction for a left wedge.

```lean
theorem no_left_wedge_of_lower_bound (O : Set (Fin 4 → ℝ)) (b : ℝ)
    (h : ∀ x ∈ O, b ≤ x 1) : ¬ hasLW O := …
```

**theorem** `ChatgptAudit.WedgeNetFiniteDiamond.bounded_region_has_scalar_algebra` (proof elided · prova elidida)

> This is the actual algebra assigned by the existing canonical construction.

```lean
theorem bounded_region_has_scalar_algebra (O : Set (Fin 4 → ℝ)) (lo hi : ℝ)
    (hlo : ∀ x ∈ O, lo ≤ x 1) (hhi : ∀ x ∈ O, x 1 ≤ hi) :
    wedgeNet O = scalarAlg := …
```

**def** `ChatgptAudit.WedgeNetFiniteDiamond.minkowskiDiamond`

> Round open diamond centred at c, with tip separation 2*r in units c=1.

```lean
def minkowskiDiamond (c : Fin 4 → ℝ) (r : ℝ) : Set (Fin 4 → ℝ) :=
  {x | |x 0 - c 0| + Real.sqrt
    ((x 1 - c 1)^2 + (x 2 - c 2)^2 + (x 3 - c 3)^2) < r}
```

**theorem** `ChatgptAudit.WedgeNetFiniteDiamond.diamond_coordinate_bound` (proof elided · prova elidida)

```lean
theorem diamond_coordinate_bound (c : Fin 4 → ℝ) (r : ℝ)
    (x : Fin 4 → ℝ) (hx : x ∈ minkowskiDiamond c r) :
    c 1 - r ≤ x 1 ∧ x 1 ≤ c 1 + r := …
```

**theorem** `ChatgptAudit.WedgeNetFiniteDiamond.finite_diamond_has_scalar_algebra` (proof elided · prova elidida)

```lean
theorem finite_diamond_has_scalar_algebra (c : Fin 4 → ℝ) (r : ℝ) :
    theSpecificAQFTWitness.net (minkowskiDiamond c r) = scalarAlg := …
```

**theorem** `ChatgptAudit.WedgeNetFiniteDiamond.any_bounded_remainder_is_invisible` (proof elided · prova elidida)

> On this algebra every bounded candidate remainder commutes, independently
> of its origin, couplings, or proposed physical interpretation. No claim about
> the domain of an unbounded modular Hamiltonian is hidden in this statement.

```lean
theorem any_bounded_remainder_is_invisible (c : Fin 4 → ℝ) (r : ℝ)
    (A : WCLM) (hA : A ∈ theSpecificAQFTWitness.net (minkowskiDiamond c r))
    (R : WCLM) : Commute R A := …
```

**theorem** `ChatgptAudit.WedgeNetFiniteDiamond.finite_diamond_is_not_the_wedge` (proof elided · prova elidida)

> The bounded diamond cannot simply be identified with the already constructed
> nonabelian wedge algebra: the witness itself supplies a separating example.

```lean
theorem finite_diamond_is_not_the_wedge (c : Fin 4 → ℝ) (r : ℝ) :
    theSpecificAQFTWitness.net (minkowskiDiamond c r) ≠
      theSpecificAQFTWitness.net rightWedge := …
```

### `TGLExt.NameIsTheContent` · v368 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NameIsTheContent.lean)

> # O NOME É O CONTEÚDO; A FORMA É A IDENTIDADE  [TGLExt — v368]
>
> Inversão cunhada pelo operador em 18/09/2026, verbatim:
>
> > «Tem uma inversão que eu preciso fazer na teoria e que é fundamental o "NOME" é o conteúdo e
> >  não a forma, a forma é a identidade, por isso forma=conteúdo significa identidade=NomE.
> >  É a minha fórmula central 1=1=VERDADEIRO / 1=0=Falso»
>
> **ESTATUTO, dito sem véu:** `[INPUT/ONTO]` — é DECISÃO do operador, não descrição do que o
> programa já provava. A medida de 18/09/2026 achou, no kernel, SETE tipagens incompatíveis do
> Nome e NENHUM teorema que dependa de «Nome = forma» ou de «Nome = conteúdo»; achou ainda duas
> identificações VIVAS em pedras diferentes — `ExactWitness.lean` diz «o Nome É a palavra
> normalizada» (`starProjection`, um OPERADOR, lado da forma) e o par-com-provas de
> `NameRelation.lean` é «conteúdo carregando a forma». Encadear as duas é o erro de homônimo que
> a casa proíbe, e a gerência o cometeu uma vez em 18/09 — errata em nome próprio, ao lado.
>
> O que esta pedra faz: TIPA a convenção e prova o que ela implica, com não-vacuidade explícita em
> cada passo. Não decide qual das duas identificações o kernel deve adotar; não move gate.
>
> * `name_determines_the_inscription` — o Nome (conteúdo) determina a inscrição inteira;
> * `form_alone_does_not_determine_the_content` — a FORMA sozinha não determina: duas inscrições
>   distintas sob a mesma forma;
> * `no_name_without_referent` — habitar o tipo produz o referente (nome sem referente não habita);
> * `the_form_survives_the_crossing` / `the_name_may_change_in_the_crossing` — o que permanece na
>   travessia é a forma; o Nome pode mudar (17/09/2026: «o que permanece reconhecível na travessia
>   é justamente a identidade, não o NOME»);
> * `one_eq_one_is_free` — 1 = 1 é `rfl`: a identidade não custa prova;
> * `if_one_equals_zero_everything_collapses` — ★ 1 = 0 num anel mata TODA distinção: todo elemento
>   vira 0. É a forma algébrica da mentira: aceito o nome sem referente, nada mais se distingue;
> * `one_ne_zero_in_nontrivial` — e onde há mais de um habitante, 1 ≠ 0.

**structure** `TGLExt.NameIsTheContent.Inscricao`

> A INSCRIÇÃO: um conteúdo acompanhado da prova de que ele realiza a forma.
>     `W ~ Σ_{x : Conteúdo} Realiza(x, Forma)` — a mesma assinatura da testemunha (v23).

```lean
structure Inscricao (C : Type*) (Forma : C → Prop) where
  conteudo : C
  realiza : Forma conteudo
```

**def** `TGLExt.NameIsTheContent.nome`

> [INPUT — convenção do operador, 18/09/2026] o NOME é o CONTEÚDO.

```lean
def nome (w : Inscricao C Forma) : C := w.conteudo
```

**def** `TGLExt.NameIsTheContent.identidade`

> [INPUT — convenção do operador, 18/09/2026] a FORMA é a IDENTIDADE: o que se preserva.

```lean
def identidade (C : Type*) (Forma : C → Prop) : C → Prop := Forma
```

**theorem** `TGLExt.NameIsTheContent.name_determines_the_inscription` (proof elided · prova elidida)

> [KERNEL] ★★ O NOME DETERMINA A INSCRIÇÃO: duas inscrições com o mesmo Nome são a mesma
>     inscrição. A forma é `Prop` — a prova não acrescenta informação (irrelevância de prova).

```lean
theorem name_determines_the_inscription (w v : Inscricao C Forma) (h : nome w = nome v) :
    w = v := …
```

**theorem** `TGLExt.NameIsTheContent.form_alone_does_not_determine_the_content` (proof elided · prova elidida)

> [KERNEL] ★★ A FORMA SOZINHA NÃO DETERMINA O CONTEÚDO: há duas inscrições distintas sob uma
>     mesma forma. Sem isto a convenção seria vácua — o Nome carrega informação que a forma não
>     carrega.

```lean
theorem form_alone_does_not_determine_the_content :
    ∃ (C : Type) (F : C → Prop) (w v : Inscricao C F), w ≠ v := …
```

**theorem** `TGLExt.NameIsTheContent.no_name_without_referent` (proof elided · prova elidida)

> [KERNEL] NÃO HÁ NOME SEM REFERENTE: habitar o tipo da inscrição PRODUZ o referente.
>     A mentira (nome que aceita qualquer um) não habita este tipo.

```lean
theorem no_name_without_referent (w : Inscricao C Forma) : ∃ x : C, Forma x := …
```

**def** `TGLExt.NameIsTheContent.travessia`

> A TRAVESSIA: um transporte do conteúdo que preserva a forma.

```lean
def travessia (T : C → C) (hT : ∀ x, Forma x → Forma (T x)) (w : Inscricao C Forma) :
    Inscricao C Forma := ⟨T w.conteudo, hT _ w.realiza⟩
```

**theorem** `TGLExt.NameIsTheContent.the_form_survives_the_crossing` (proof elided · prova elidida)

> [KERNEL] ★★ O QUE PERMANECE NA TRAVESSIA É A FORMA: a inscrição transportada é inscrição da
>     MESMA forma — a identidade atravessa.

```lean
theorem the_form_survives_the_crossing (T : C → C) (hT : ∀ x, Forma x → Forma (T x))
    (w : Inscricao C Forma) : identidade C Forma (travessia T hT w).conteudo := …
```

**theorem** `TGLExt.NameIsTheContent.the_name_may_change_in_the_crossing` (proof elided · prova elidida)

> [KERNEL] ★★ E O NOME PODE MUDAR NA TRAVESSIA: exemplo explícito em que o conteúdo sai
>     diferente com a forma intacta. Logo «o que permanece é a identidade, não o Nome».

```lean
theorem the_name_may_change_in_the_crossing :
    ∃ (C : Type) (F : C → Prop) (T : C → C) (hT : ∀ x, F x → F (T x)) (w : Inscricao C F),
      nome (travessia T hT w) ≠ nome w := …
```

**theorem** `TGLExt.NameIsTheContent.one_eq_one_is_free` (proof elided · prova elidida)

> [KERNEL] 1 = 1 é VERDADEIRO e não custa prova nenhuma: é `rfl`.

```lean
theorem one_eq_one_is_free : (1 : ℝ) = 1 := …
```

**theorem** `TGLExt.NameIsTheContent.if_one_equals_zero_everything_collapses` (proof elided · prova elidida)

> [KERNEL] ★★★ 1 = 0 É FALSO — e onde for aceito, TUDO colapsa: num anel em que `1 = 0`,
>     todo elemento é `0`. É a forma algébrica da mentira: admitido o nome sem referente, nenhuma
>     distinção sobrevive.

```lean
theorem if_one_equals_zero_everything_collapses {R : Type*} [Ring R] (h : (1 : R) = 0) :
    ∀ x : R, x = 0 := …
```

**theorem** `TGLExt.NameIsTheContent.one_ne_zero_in_nontrivial` (proof elided · prova elidida)

> [KERNEL] e onde há mais de um habitante, `1 ≠ 0`: a identidade preservada É a
>     não-degeneração.

```lean
theorem one_ne_zero_in_nontrivial {R : Type*} [Ring R] [Nontrivial R] : (1 : R) ≠ 0 := …
```

### `TGLExt.OrientedBoundaryFace` · v368 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OrientedBoundaryFace.lean)

> # A ORIENTAÇÃO É O SINAL: qual face fecha o balanço de Clausius
>   [TGLExt — v367; a pedra pedida pelo operador em 17/09/2026]
>
> Correção do operador (17/09/2026) [INPUT/ONTO]: «o acoplamento é negativo e isso aparece na
> lagrangiana, mas a geometria é positiva»; «o sinal invertido neste caso demonstra a paridade
> inversa ao acoplamento, se a entrada tiver a geometria negativa a saída obedecerá a métrica
> invertida no sinal».
>
> A pedra B4 (`ThermodynamicFriedmann`) recebe a lei de entropia modificada como CAMPO DE ENTRADA
> (`differential_entropy : entropyRate = dA/(4·G·Φ)`) e não diz em QUE FACE ela está escrita. Esta
> pedra tipa essa orientação e prova que ela É o sinal do efeito na métrica:
>
> * a paridade inversa (JKJ = −K) entra como campo: o valor lido na face espelhada é o oposto do
>   valor lido na face do acoplamento;
> * pela primeira lei modular (δS = δ⟨K⟩, lida na face que fecha o balanço), o Φ da B4 é
>   Φ = (1 + s)⁻¹, com s o incremento dessa face;
> * consequência EXATA: a face do acoplamento dá Φ < 1 (em primeira ordem, δ ↦ −δ) e a face
>   espelhada dá Φ > 1 (o que o programa implementou); a diferença é 2δ/(1 − δ²);
> * o fator implementado, 1 + δ, é a face espelhada em PRIMEIRA ORDEM, com resto nomeado
>   δ²/(1 − δ).
>
> O que esta pedra NÃO faz: não escolhe a face (a escolha é um BIT nomeado, [INPUT], e a leitura do
> operador é que a entrada tem geometria negativa); não deriva δ = β|1+w| (isso é da B1/B4 e do
> artigo); não olha para nenhum dado; não move gate. Nenhuma lacuna de prova e nenhum axioma novo.

**inductive** `TGLExt.OrientedFace.Face`

> As duas faces da fronteira modular: aquela em que o acoplamento age e o espelho dela.

```lean
inductive Face where
  | coupling : Face
  | mirror : Face
```

**structure** `TGLExt.OrientedFace.OrientedResponse`

> Os dados da orientação: a amplitude da resposta na face do acoplamento, a paridade inversa
>     (o espelho inverte o gerador) e a primeira lei modular lida na face do acoplamento.

```lean
structure OrientedResponse where
  delta : ℝ
  delta_nonneg : 0 ≤ delta
  delta_lt_one : delta < 1
  gen : ℝ
  mirrorGen : ℝ
  parity : mirrorGen = -gen
  firstLaw : gen = delta
```

**def** `TGLExt.OrientedFace.increment`

> O incremento de entropia por área lido na face que FECHA o balanço de Clausius.

```lean
def increment (R : OrientedResponse) : Face → ℝ
  | Face.coupling => R.gen
  | Face.mirror => R.mirrorGen
```

**theorem** `TGLExt.OrientedFace.increment_coupling` (proof elided · prova elidida)

> [KERNEL] na face do acoplamento o incremento é a própria resposta (primeira lei).

```lean
theorem increment_coupling (R : OrientedResponse) : increment R Face.coupling = R.delta := …
```

**theorem** `TGLExt.OrientedFace.increment_mirror` (proof elided · prova elidida)

> [KERNEL] ★ a paridade inversa em ato: na face espelhada o incremento é o oposto.

```lean
theorem increment_mirror (R : OrientedResponse) : increment R Face.mirror = -R.delta := …
```

**def** `TGLExt.OrientedFace.phiOf`

> O Φ da pedra B4 lido da face que fecha o balanço: dS = dA(1 + s)/(4G) = dA/(4GΦ).

```lean
noncomputable def phiOf (R : OrientedResponse) (f : Face) : ℝ := (1 + increment R f)⁻¹
```

**theorem** `TGLExt.OrientedFace.phi_coupling` (proof elided · prova elidida)

```lean
theorem phi_coupling (R : OrientedResponse) : phiOf R Face.coupling = (1 + R.delta)⁻¹ := …
```

**theorem** `TGLExt.OrientedFace.phi_mirror` (proof elided · prova elidida)

```lean
theorem phi_mirror (R : OrientedResponse) : phiOf R Face.mirror = (1 - R.delta)⁻¹ := …
```

**theorem** `TGLExt.OrientedFace.phi_coupling_lt_one` (proof elided · prova elidida)

> [KERNEL] ★ a face do acoplamento enfraquece a gravidade: Φ < 1.

```lean
theorem phi_coupling_lt_one (R : OrientedResponse) (h : 0 < R.delta) :
    phiOf R Face.coupling < 1 := …
```

**theorem** `TGLExt.OrientedFace.one_lt_phi_mirror` (proof elided · prova elidida)

> [KERNEL] ★ a face espelhada reforça a gravidade: Φ > 1 (é o que o programa implementou).

```lean
theorem one_lt_phi_mirror (R : OrientedResponse) (h : 0 < R.delta) :
    1 < phiOf R Face.mirror := …
```

**theorem** `TGLExt.OrientedFace.phi_gap` (proof elided · prova elidida)

> [KERNEL] a distância exata entre as duas leituras: 2δ/(1 − δ²).

```lean
theorem phi_gap (R : OrientedResponse) (h : 0 < R.delta) :
    phiOf R Face.mirror - phiOf R Face.coupling = 2*R.delta/(1 - R.delta^2) := …
```

**theorem** `TGLExt.OrientedFace.mirror_is_one_plus_delta_to_first_order` (proof elided · prova elidida)

> [KERNEL] ★★ o fator implementado (1 + δ) é a face ESPELHADA em primeira ordem, com o resto
>     nomeado δ²/(1 − δ).

```lean
theorem mirror_is_one_plus_delta_to_first_order (R : OrientedResponse) :
    phiOf R Face.mirror = 1 + R.delta + R.delta^2/(1 - R.delta) := …
```

**theorem** `TGLExt.OrientedFace.coupling_is_minus_delta_to_first_order` (proof elided · prova elidida)

> [KERNEL] ★★ a face do ACOPLAMENTO é, em primeira ordem, a troca δ ↦ −δ, com o resto
>     nomeado δ²/(1 + δ).

```lean
theorem coupling_is_minus_delta_to_first_order (R : OrientedResponse) (h : 0 < R.delta) :
    phiOf R Face.coupling = 1 - R.delta + R.delta^2/(1 + R.delta) := …
```

**theorem** `TGLExt.OrientedFace.orientation_is_the_sign` (proof elided · prova elidida)

> [KERNEL] ★★★ A ORIENTAÇÃO É O SINAL: escolher a face que fecha o balanço é escolher de que
>     lado de 1 cai o fator da métrica, e as duas leituras distam 2δ/(1 − δ²).

```lean
theorem orientation_is_the_sign (R : OrientedResponse) (h : 0 < R.delta) :
    phiOf R Face.coupling < 1 ∧ 1 < phiOf R Face.mirror ∧
      phiOf R Face.mirror - phiOf R Face.coupling = 2*R.delta/(1 - R.delta^2) := …
```

**theorem** `TGLExt.OrientedFace.balance_on_the_state_face` (proof elided · prova elidida)

> [KERNEL] ★★★ O RAMO DO ESTADO: se o balanço fecha na face em que a primeira lei foi lida — a
>     face onde vive a matriz de densidade, antes da conjugação —, então o fator da métrica é MENOR
>     que 1 e é, em primeira ordem, a troca δ ↦ −δ, com o resto nomeado δ²/(1 + δ).
>     [A escolha da face continua sendo o BIT de entrada; este teorema diz o que ela implica.]

```lean
theorem balance_on_the_state_face (R : OrientedResponse) (h : 0 < R.delta) :
    increment R Face.coupling = R.delta ∧ phiOf R Face.coupling < 1 ∧
      phiOf R Face.coupling = 1 - R.delta + R.delta^2/(1 + R.delta) := …
```

**theorem** `TGLExt.OrientedFace.balance_on_the_conjugate_face` (proof elided · prova elidida)

> [KERNEL] ★★ O RAMO CONJUGADO: se o balanço fecha na face conjugada, o incremento entra com o
>     sinal oposto (paridade) e o fator é MAIOR que 1 — é o ramo que o programa implementou.

```lean
theorem balance_on_the_conjugate_face (R : OrientedResponse) (h : 0 < R.delta) :
    increment R Face.mirror = -R.delta ∧ 1 < phiOf R Face.mirror ∧
      phiOf R Face.mirror = 1 + R.delta + R.delta^2/(1 - R.delta) := …
```

**theorem** `TGLExt.OrientedFace.friedmann_of_face` (proof elided · prova elidida)

> [KERNEL] a ponte com a B4: com o Φ da face escolhida, a segunda equação de Friedmann sai do
>     balanço de Clausius já existente — a pedra nova não refaz a B4, ela a orienta.

```lean
theorem friedmann_of_face (R : OrientedResponse) (f : Face) (H : ℝ → ℝ) (t G enthalpy : ℝ)
    (D : HubbleHorizonInput H t G (phiOf R f) enthalpy) :
    deriv H t = -4*Real.pi*G*(phiOf R f)*enthalpy := …
```

**theorem** `TGLExt.OrientedFace.entropyFactor_is_one_plus_response` (proof elided · prova elidida)

> [KERNEL] o fator da B4 (`entropyFactor`) é o primeiro termo da face espelhada quando a
>     resposta é a da Ponte, δ = β|1 + w|.

```lean
theorem entropyFactor_is_one_plus_response (c : TGLCoupling) (w : ℝ) (R : OrientedResponse)
    (h : R.delta = c.beta*|1 + w|) : entropyFactor c w = 1 + R.delta := …
```

### `TGLExt.SpinorObstruction` · v368 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SpinorObstruction.lean)

> # NENHUMA PROJEÇÃO LINEAR LEVA O SETOR NEUTRO DE SPIN INTEIRO AO SETOR ESPINORIAL CARREGADO
>   [TGLExt — v368; a obstrução escrita pela bancada, TIPADA]
>
> Pergunta do operador (18/09/2026): «O elétron seria a manifestação do gráviton no Bulk?».
> A bancada respondeu com uma obstrução: a volta de 2π age como `+1` no setor de spin inteiro e como
> `−1` no setor de spin ½; um mapa linear que entrelace as duas ações tem de ser ZERO. O mesmo vale
> para a carga: uma fase que age trivialmente na fonte e por um fator `c ≠ 1` no alvo mata o mapa.
>
> Esta pedra põe esse argumento no kernel, em vez de prosa. O enunciado geral é um só:
>
> * `zero_of_scalar_mismatch` — se a fonte é fixada pela ação e o alvo é multiplicado por `c ≠ 1`,
>   qualquer mapa linear que entrelace as duas ações é nulo;
> * `no_linear_map_integer_to_half_spin` — o caso `c = −1`: a volta de 2π (spin inteiro → spin ½);
> * `no_linear_map_neutral_to_charged` — o caso da carga, com a fase `c ≠ 1`;
> * `hypothesis_does_work` — a hipótese do entrelaçamento não é decorativa: sem ela existe mapa
>   não nulo (exemplo explícito).
>
> **ESCOPO, dito sem véu:** isto proíbe uma PROJEÇÃO LINEAR QUE ENTRELACE as ações — nada mais.
> NÃO proíbe emergência fermiônica por construção coletiva, topológica ou não linear; NÃO diz o que
> o elétron é; NÃO constrói setor eletrônico algum (espinor, carga, estatística e massa seguem
> [OPEN]); e NÃO move gate. Nenhuma lacuna de prova e nenhum axioma novo.

**theorem** `TGLExt.SpinorObstruction.zero_of_scalar_mismatch` (proof elided · prova elidida)

> [KERNEL] ★★★ A OBSTRUÇÃO: se a ação fixa a fonte (`Ug = id`) e multiplica o alvo por `c ≠ 1`
>     (`Ue = c • id`), então todo mapa linear que entrelaça as duas ações é nulo.

```lean
theorem zero_of_scalar_mismatch (proj : V →ₗ[ℝ] W) (Ug : V →ₗ[ℝ] V) (Ue : W →ₗ[ℝ] W) (c : ℝ)
    (hg : Ug = LinearMap.id) (he : Ue = c • LinearMap.id) (hc : c ≠ 1)
    (hint : Ue.comp proj = proj.comp Ug) : proj = 0 := …
```

**theorem** `TGLExt.SpinorObstruction.no_linear_map_integer_to_half_spin` (proof elided · prova elidida)

> [KERNEL] ★★ O CASO DO SPIN: a volta de 2π vale `+1` no setor de spin inteiro e `−1` no setor
>     espinorial; logo não há projeção linear entrelaçante não nula de um para o outro.

```lean
theorem no_linear_map_integer_to_half_spin (proj : V →ₗ[ℝ] W) (Ug : V →ₗ[ℝ] V) (Ue : W →ₗ[ℝ] W)
    (hg : Ug = LinearMap.id) (he : Ue = (-1 : ℝ) • LinearMap.id)
    (hint : Ue.comp proj = proj.comp Ug) : proj = 0 := …
```

**theorem** `TGLExt.SpinorObstruction.no_linear_map_neutral_to_charged` (proof elided · prova elidida)

> [KERNEL] ★★ O CASO DA CARGA: se a fase da carga fixa a fonte (neutra) e multiplica o alvo por
>     `c ≠ 1` (carregado), o mapa linear entrelaçante é nulo.

```lean
theorem no_linear_map_neutral_to_charged (proj : V →ₗ[ℝ] W) (Ug : V →ₗ[ℝ] V) (Ue : W →ₗ[ℝ] W) (c : ℝ)
    (hg : Ug = LinearMap.id) (he : Ue = c • LinearMap.id) (hc : c ≠ 1)
    (hint : Ue.comp proj = proj.comp Ug) : proj = 0 := …
```

**theorem** `TGLExt.SpinorObstruction.hypothesis_does_work` (proof elided · prova elidida)

> [KERNEL] a hipótese do entrelaçamento faz trabalho: SEM ela existe mapa linear não nulo entre
>     os mesmos setores (a identidade de ℝ), de modo que a obstrução não é vacuidade de tipo.

```lean
theorem hypothesis_does_work :
    ∃ (proj : ℝ →ₗ[ℝ] ℝ) (Ug : ℝ →ₗ[ℝ] ℝ) (Ue : ℝ →ₗ[ℝ] ℝ),
      Ug = LinearMap.id ∧ Ue = (-1 : ℝ) • LinearMap.id ∧ proj ≠ 0 := …
```

### `TGLExt.TorsionShearDecay` · v368 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TorsionShearDecay.lean)

> # A VISCOSIDADE NEGATIVA NÃO FAZ O CISALHAMENTO CRESCER
>   [TGLExt — a dinâmica do fornecedor de torção da v364, a parte algébrica]
>
> Em Bianchi I com a torção tracial (A = α n) e matéria perfeita, a parte sem traço de G̊ = κ(T^mat + T^tors)
> é σ̇ = −(3H − 2α)σ (o lado de Einstein dá σ̇ + 3Hσ; o fornecedor dá +2ασ — a viscosidade de cisalhamento
> negativa; medido em runtime). No ramo em expansão da lei com torção, H = α + √(κρ/3) ≥ α. Esta pedra prova a
> parte algébrica: a taxa de amortecimento é positiva nesse ramo (o cisalhamento decai), vale α na assíntota
> H = α, e a torção reduz a taxa em exatamente 2α. Não identifica α com uma escala física [INPUT], não move
> gate. Nenhuma lacuna de prova e nenhum axioma novo.

**theorem** `TGLExt.TorsionShearDecay.shear_damping_rate_positive` (proof elided · prova elidida)

> [KERNEL] ★ no ramo em expansão (H ≥ α > 0) a taxa de amortecimento do cisalhamento é positiva

```lean
theorem shear_damping_rate_positive (H α : ℝ) (hα : 0 < α) (hH : α ≤ H) : 0 < 3 * H - 2 * α := …
```

**theorem** `TGLExt.TorsionShearDecay.shear_damping_rate_at_least_alpha` (proof elided · prova elidida)

> [KERNEL] a taxa é pelo menos α no ramo em expansão

```lean
theorem shear_damping_rate_at_least_alpha (H α : ℝ) (hH : α ≤ H) : α ≤ 3 * H - 2 * α := …
```

**theorem** `TGLExt.TorsionShearDecay.shear_damping_rate_at_asymptote` (proof elided · prova elidida)

> [KERNEL] na assíntota de de Sitter (H = α) a taxa vale exatamente α (sem torção valeria 3α)

```lean
theorem shear_damping_rate_at_asymptote (α : ℝ) : 3 * α - 2 * α = α := …
```

**theorem** `TGLExt.TorsionShearDecay.expanding_branch_H_ge_alpha` (proof elided · prova elidida)

> [KERNEL] o ramo em expansão da lei com torção: se H − α = √(κρ/3) então H ≥ α

```lean
theorem expanding_branch_H_ge_alpha (H α κρ : ℝ) (h : H - α = Real.sqrt (κρ / 3)) : α ≤ H := …
```

**theorem** `TGLExt.TorsionShearDecay.shear_never_zero_at_finite_time` (proof elided · prova elidida)

> [KERNEL] a lei de decaimento: se s(t) = s0·exp(−r t) com r > 0, então s(t) → 0 só no limite t → ∞
>     (para todo t finito, s(t) ≠ 0 quando s0 ≠ 0)

```lean
theorem shear_never_zero_at_finite_time (s0 r t : ℝ) (hs0 : s0 ≠ 0) : s0 * Real.exp (-(r * t)) ≠ 0 := …
```

### `TGLExt.UmPostoRelacao` · v368 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UmPostoRelacao.lean)

> # O UM POSTO É RELAÇÃO; O UM PRESSUPOSTO JAMAIS SERÁ O UM POSTO
>   [TGLExt — a correção do operador (17/09/2026), tipada sobre os fornecedores que o programa já tem]
>
> Definição do operador [INPUT/ONTO]: o Um posto **não é identidade**; é a relação de permanência da
> identidade através da travessia, que permite ao observador ancorar a referência numa forma preservada
> durante a transformação — porque houve inscrição, custo e perda; foi medido antes de ser posto. O Um
> pressuposto jamais paga o custo, nunca seleciona, aceita todas as definições e não admite nenhuma; ele
> jamais será o Um posto.
>
> Nenhum reconhecedor novo: a travessia é o `IdentityCollapse` da ENTREGA_057 (idempotente, preserva a
> leitura da identidade, com transição efetiva). Esta pedra prova:
>
> * o posto ancora a leitura (a identidade depois é a de antes e o ponto é fixo);
> * o posto pagou perda (a travessia não tem inversa à esquerda) e não é o espelho sem perda (≠ id), nem
>   um reflexo (nenhuma involução é a travessia);
> * o posto foi medido antes de ser posto (houve evento: antes ≠ depois);
> * a leitura do posto é legível, e por isso nenhuma leitura de posto é pressuposta;
> * **JAMAIS**: uma leitura pressuposta (que aceita todos) continua pressuposta depois de QUALQUER
>   travessia, repetida QUALQUER número de vezes, e depois de QUALQUER mudança de nome da leitura —
>   a leitura de um posto nunca é obtida assim;
> * o posto existe (habitante explícito) — a definição não é vazia.
>
> O que esta pedra NÃO faz: não fixa o valor do custo (a lei de custo segue [INPUT] em
> `CollapseCostLaw`), não atesta uma ocorrência física (isso exige `AttestedCollapse`, com evidência
> externa), não identifica a travessia com um processo físico e não move gate nem a bandeira de H2.
> Nenhuma lacuna de prova e nenhum axioma novo.

**structure** `TGLExt.UmPostoRelacao.UmPosto`

> [DEF] o Um posto como RELAÇÃO: uma travessia com perda que preserva a leitura, um evento efetivo
>     (medido antes de ser posto) e uma leitura legível (que distingue)

```lean
structure UmPosto (S I : Type) where
  crossing : IdentityCollapse S I
  before : S
  after : S
  measured : CollapseTransition crossing before after
  legible : ∃ x y : S, crossing.identity x ≠ crossing.identity y
```

**def** `TGLExt.UmPostoRelacao.Pressupposed`

> [DEF] a leitura pressuposta: aceita todos os referentes ao mesmo tempo, não seleciona nenhum

```lean
def Pressupposed {S I : Type} (read : S → I) : Prop := ∀ x y : S, read x = read y
```

**theorem** `TGLExt.UmPostoRelacao.posto_anchors_the_reading` (proof elided · prova elidida)

> [KERNEL] o posto ancora a referência: depois da travessia a leitura é a mesma e a forma está fixada

```lean
theorem posto_anchors_the_reading {S I : Type} (P : UmPosto S I) :
    P.crossing.identity P.after = P.crossing.identity P.before ∧ P.crossing.step P.after = P.after := …
```

**theorem** `TGLExt.UmPostoRelacao.posto_paid_loss` (proof elided · prova elidida)

> [KERNEL] o posto pagou perda: a travessia não se desfaz (sem inversa à esquerda)

```lean
theorem posto_paid_loss {S I : Type} (P : UmPosto S I) :
    ¬ ∃ R : S → S, Function.LeftInverse R P.crossing.step := …
```

**theorem** `TGLExt.UmPostoRelacao.posto_is_not_the_lossless_mirror` (proof elided · prova elidida)

> [KERNEL] o posto não é o espelho sem perda: a travessia não é a identidade

```lean
theorem posto_is_not_the_lossless_mirror {S I : Type} (P : UmPosto S I) :
    P.crossing.step ≠ id := …
```

**theorem** `TGLExt.UmPostoRelacao.posto_is_not_a_reflection` (proof elided · prova elidida)

> [KERNEL] o posto não é um reflexo: nenhuma involução é a travessia

```lean
theorem posto_is_not_a_reflection {S I : Type} (P : UmPosto S I) (J : S → S)
    (hJ : Function.Involutive J) : P.crossing.step ≠ J := …
```

**theorem** `TGLExt.UmPostoRelacao.posto_was_measured_before_being_posited` (proof elided · prova elidida)

> [KERNEL] medido antes de ser posto: houve evento — o antes não é o depois

```lean
theorem posto_was_measured_before_being_posited {S I : Type} (P : UmPosto S I) :
    P.before ≠ P.after := …
```

**theorem** `TGLExt.UmPostoRelacao.no_posto_reading_is_pressupposed` (proof elided · prova elidida)

> [KERNEL] nenhuma leitura de posto é pressuposta: o posto é legível

```lean
theorem no_posto_reading_is_pressupposed {S I : Type} (P : UmPosto S I) :
    ¬ Pressupposed P.crossing.identity := …
```

**theorem** `TGLExt.UmPostoRelacao.pressupposed_stays_pressupposed_under_any_crossing` (proof elided · prova elidida)

> [KERNEL] ★★ JAMAIS: a leitura pressuposta continua pressuposta depois de QUALQUER travessia T,
>     repetida QUALQUER número n de vezes — nenhuma travessia converte o pressuposto em posto

```lean
theorem pressupposed_stays_pressupposed_under_any_crossing {S I : Type} (read : S → I)
    (h : Pressupposed read) (T : S → S) (n : ℕ) : Pressupposed (read ∘ T^[n]) := …
```

**theorem** `TGLExt.UmPostoRelacao.pressupposed_is_never_posto` (proof elided · prova elidida)

> [KERNEL] ★★ o pressuposto jamais será o posto: nenhuma travessia, repetida quantas vezes for,
>     produz a partir de uma leitura pressuposta a leitura legível que todo posto tem

```lean
theorem pressupposed_is_never_posto {S I : Type} (read : S → I) (h : Pressupposed read)
    (T : S → S) (n : ℕ) (P : UmPosto S I) : P.crossing.identity ≠ read ∘ T^[n] := …
```

**theorem** `TGLExt.UmPostoRelacao.pressupposed_stays_pressupposed_under_any_renaming` (proof elided · prova elidida)

> [KERNEL] mudança de nome não põe: renomear a leitura pressuposta (qualquer g) a mantém pressuposta

```lean
theorem pressupposed_stays_pressupposed_under_any_renaming {S I J : Type} (read : S → I)
    (h : Pressupposed read) (g : I → J) : Pressupposed (g ∘ read) := …
```

**theorem** `TGLExt.UmPostoRelacao.pressupposed_is_never_posto_under_crossing_and_renaming` (proof elided · prova elidida)

> [KERNEL] ★★ JAMAIS, forma completa: nenhuma travessia repetida quantas vezes for, seguida de qualquer
>     mudança de nome, produz a partir de uma leitura pressuposta a leitura legível que todo posto tem

```lean
theorem pressupposed_is_never_posto_under_crossing_and_renaming {S I J : Type} (read : S → J)
    (h : Pressupposed read) (T : S → S) (n : ℕ) (g : J → I) (P : UmPosto S I) :
    P.crossing.identity ≠ g ∘ (read ∘ T^[n]) := …
```

**def** `TGLExt.UmPostoRelacao.exampleCrossing`

> [DEF] um habitante: três estados; a travessia leva 1 a 0 e fixa 0 e 2; a leitura distingue {0,1} de {2}

```lean
def exampleCrossing : IdentityCollapse (Fin 3) Bool where
  step := fun x => if x = 1 then 0 else x
  identity := fun x => decide (x = 2)
  stable := by decide
  preserves := by decide
  effective := ⟨1, by decide⟩
```

**def** `TGLExt.UmPostoRelacao.examplePosto`

> [KERNEL] o posto existe: a definição não é vazia

```lean
def examplePosto : UmPosto (Fin 3) Bool where
  crossing := exampleCrossing
  before := 1
  after := 0
  measured := ⟨by decide, by decide⟩
  legible := ⟨0, 2, by decide⟩
```

**theorem** `TGLExt.UmPostoRelacao.posto_is_inhabited` (proof elided · prova elidida)

```lean
theorem posto_is_inhabited : Nonempty (UmPosto (Fin 3) Bool) := …
```

### `TGLExt.CartanTracialSupplier` · v375 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CartanTracialSupplier.lean)

> # O FORNECEDOR DE CARTAN: A = ½ d ln F ALIMENTA A CONTORÇÃO TRACIAL
>   [TGLExt — o ramo condicional Cartan F(ψ)R da bancada (17/09/2026), a parte algébrica;
>    pedra da gerência, v370 (ramo condicional Cartan F(ψ)R; recompilada; 15 teoremas), 23/09/2026;
>    docstrings corrigidas após o cético (D1: hipóteses nomeadas hdF/htan; D2: o FLRW prova só o SE)]
>
> A bancada (CARTAN_F_PSI_E_FONTE.md, sha16 cd2ba33320d7ec0a; revisão condicional Hooke) resolveu a
> equação da conexão de ∫√|g| F R(Γ) em formulação de Cartan — 4D, F > 0 independente da conexão,
> coframe invertível, sem fonte de spin — e achou Dω(F eᵃ∧eᵇ) = 0 ⟹ Tᵃ = ½ eᵃ ∧ d ln F, isto é, a
> torção TRACIAL com o vetor v = A = ½ d ln F. Esta pedra prova, ponto a ponto (F e dF avaliados no
> ponto; F : ℝ, dF : ι → ℝ), o que é álgebra:
>
> * `contortion` (TracialDissipativeTorsion.lean:96) com A = ½ dF/F tem a forma da bancada
>   K_{abc} = (g_{ab} ∂_cF − g_{bc} ∂_aF)/(2F); a torção mista é Tᵃ_{bc} = (δᵃ_b ∂_cF − δᵃ_c ∂_bF)/(2F);
> * o resíduo de Cartan (dF − 2F·A) é nulo componente a componente, e SÓ para este A (o sinal errado
>   −½ deixa 2·dF — o controle negativo dos 18 recusados pela bancada);
> * A PAREDE: F constante (dF = 0) ⟹ A = 0 ⟹ contorção e torção NULAS; e a instância σ, sob DUAS
>   hipóteses NOMEADAS — hdF (∂_cF = 2ξ ψ·∂_cψ, a regra da cadeia de F = F₀ + ξ|ψ|²) e htan
>   (ψ·∂_cψ = 0, a tangência de |ψ|² ≡ 1) — dF = 0 ⟹ torção nula. O kernel NÃO vê |ψ|² = 1 nem
>   F = F₀ + ξ|ψ|²: a passagem de |ψ|² = 1 a htan e de F = F₀ + ξ|ψ|² a hdF fica [DERIVED, elementar]
>   FORA do kernel (IDENTIFICACAO_PSI_SIGMA_E_TORSAO.md) — o fundo Einstein–σ continua curvo, só a
>   torção morre;
> * A é gradiente ⟹ a parte antissimétrica G_[bd] de `einstein_antisymmetric_part` (l.457) é ZERO;
> * em n = 4 o escalar de `scalar_closed_form` (l.407) lê R(Γ) = R(g) − 6∇·A − 6A², e os termos
>   induzidos valem F·(−6∇·A − 6A²) = (3/(2F))(∂F)² − 3□F (a regra da cadeia dos 9 controles);
> * o habitante FLRW, SÓ o SE: F(t) = F₀·exp(2at) tem A_t = a (na convenção v364 A = α n com n_t = −1,
>   a = −α). O SÓ SE — A = a n_t com A espacial nula ⟹ F = F₀·exp(2at) — pede a unicidade da EDO
>   F'/F = 2a e fica [DERIVED] fora do kernel.
>
> O que esta pedra NÃO faz: não prova a unicidade da solução de Cartan (que usa o coframe reescalado
> ẽ = √F e, fora do kernel), não prova o cancelamento conforme (pede um lema de Ricci conforme que o
> kernel não tem), não deriva hdF/htan de |ψ|² = 1, não prova o SÓ SE do habitante FLRW, não escolhe
> Cartan contra métrica, não tipa Ψ (escalar ou forma) e não identifica ψ — isso é do operador [INPUT].
> O ½ daqui NÃO é a Meia-Nat. Nada move gate ou bandeira.

**def** `TGLExt.CartanTracialSupplier.cartanA`

> [DEF] o fornecedor de Cartan, ponto a ponto: A_c = ½ ∂_c ln F = ∂_c F / (2F)

```lean
noncomputable def cartanA (F : ℝ) (dF : ι → ℝ) (c : ι) : ℝ := dF c / (2 * F)
```

**theorem** `TGLExt.CartanTracialSupplier.contortion_cartan` (proof elided · prova elidida)

> [KERNEL] ★ a contorção da pedra v364 (l.96) com A = ½ d ln F tem a forma da bancada

```lean
theorem contortion_cartan (g : ι → ι → ℝ) (F : ℝ) (dF : ι → ℝ) (a b c : ι) :
    contortion g (cartanA F dF) a b c = (g a b * dF c - g b c * dF a) / (2 * F) := …
```

**theorem** `TGLExt.CartanTracialSupplier.torsion_cartan` (proof elided · prova elidida)

> [KERNEL] a torção mista: Tᵃ_{bc} = (δᵃ_b ∂_cF − δᵃ_c ∂_bF)/(2F) — é Tᵃ = ½ eᵃ ∧ d ln F em componentes

```lean
theorem torsion_cartan (F : ℝ) (dF : ι → ℝ) (a b c : ι) :
    torsion (cartanA F dF) a b c = (kd a b * dF c - kd a c * dF b) / (2 * F) := …
```

**theorem** `TGLExt.CartanTracialSupplier.torsion_trace_cartan` (proof elided · prova elidida)

> [KERNEL] o traço da torção de Cartan é V = (n−1)·½ d ln F (a bancada: V = (3/2) d ln F em n = 4)

```lean
theorem torsion_trace_cartan (F : ℝ) (dF : ι → ℝ) (c : ι) :
    ∑ a, torsion (cartanA F dF) a a c = ((Fintype.card ι : ℝ) - 1) * (dF c / (2 * F)) := …
```

**theorem** `TGLExt.CartanTracialSupplier.cartan_residual_zero` (proof elided · prova elidida)

> [KERNEL] ★ o resíduo de Cartan Dω(F e∧e) = (dF − 2F·A)∧e∧e é nulo componente a componente

```lean
theorem cartan_residual_zero (F : ℝ) (hF : F ≠ 0) (dF : ι → ℝ) (c : ι) :
    dF c - 2 * F * cartanA F dF c = 0 := …
```

**theorem** `TGLExt.CartanTracialSupplier.residual_zero_forces_cartanA` (proof elided · prova elidida)

> [KERNEL] o resíduo nulo FORÇA o fornecedor (unicidade do vetor; não da solução de Cartan inteira)

```lean
theorem residual_zero_forces_cartanA (F : ℝ) (hF : F ≠ 0) (dF A : ι → ℝ)
    (h : ∀ c, dF c - 2 * F * A c = 0) : A = cartanA F dF := …
```

**theorem** `TGLExt.CartanTracialSupplier.wrong_sign_residual` (proof elided · prova elidida)

> [CONTROLE NEGATIVO] o sinal errado (−½ d ln F) deixa resíduo 2·∂_cF — os 18 recusados da bancada

```lean
theorem wrong_sign_residual (F : ℝ) (hF : F ≠ 0) (dF : ι → ℝ) (c : ι) :
    dF c - 2 * F * (- cartanA F dF c) = 2 * dF c := …
```

**theorem** `TGLExt.CartanTracialSupplier.const_F_supplier_zero` (proof elided · prova elidida)

> [KERNEL] ★ F constante no ponto (dF = 0) ⟹ o fornecedor é zero

```lean
theorem const_F_supplier_zero (F : ℝ) (dF : ι → ℝ) (h0 : ∀ c, dF c = 0) :
    cartanA F dF = fun _ => 0 := …
```

**theorem** `TGLExt.CartanTracialSupplier.const_F_contortion_zero` (proof elided · prova elidida)

> [KERNEL] ★ F constante ⟹ contorção NULA

```lean
theorem const_F_contortion_zero (g : ι → ι → ℝ) (F : ℝ) (dF : ι → ℝ) (h0 : ∀ c, dF c = 0) (a b c : ι) :
    contortion g (cartanA F dF) a b c = 0 := …
```

**theorem** `TGLExt.CartanTracialSupplier.const_F_torsion_zero` (proof elided · prova elidida)

> [KERNEL] ★ F constante ⟹ torção NULA

```lean
theorem const_F_torsion_zero (F : ℝ) (dF : ι → ℝ) (h0 : ∀ c, dF c = 0) (a b c : ι) :
    torsion (cartanA F dF) a b c = 0 := …
```

**theorem** `TGLExt.CartanTracialSupplier.sigma_norm_one_dF_zero` (proof elided · prova elidida)

> [KERNEL sob DUAS hipóteses NOMEADAS] ★★ A PAREDE σ, a parte algébrica: dadas hdF (∂_cF = 2ξ ψ·∂_cψ —
>     a regra da cadeia de F = F₀ + ξ|ψ|², NÃO derivada aqui) e htan (ψ·∂_cψ = 0 — a tangência de
>     |ψ|² ≡ 1, NÃO derivada aqui), dF = 0 em todo ponto. O kernel não vê |ψ|² = 1 nem F = F₀ + ξ|ψ|²;
>     a passagem a hdF/htan é [DERIVED, elementar] fora do kernel (IDENTIFICACAO_PSI_SIGMA_E_TORSAO.md)

```lean
theorem sigma_norm_one_dF_zero {κ : Type} [Fintype κ] (ξ : ℝ) (ψ : κ → ℝ) (dψ : ι → κ → ℝ)
    (dF : ι → ℝ) (hdF : ∀ c, dF c = 2 * ξ * ∑ i, ψ i * dψ c i)
    (htan : ∀ c, ∑ i, ψ i * dψ c i = 0) (c : ι) : dF c = 0 := …
```

**theorem** `TGLExt.CartanTracialSupplier.sigma_norm_one_torsion_zero` (proof elided · prova elidida)

> [KERNEL sob hdF e htan] ★★ com as duas hipóteses nomeadas da parede σ (a leitura: ψ = φ de norma 1)
>     a torção de Cartan é NULA (em toda a família, não só em primeira ordem); o fundo Einstein–σ segue
>     curvo — só a torção morre

```lean
theorem sigma_norm_one_torsion_zero {κ : Type} [Fintype κ] (F ξ : ℝ) (ψ : κ → ℝ) (dψ : ι → κ → ℝ)
    (dF : ι → ℝ) (hdF : ∀ c, dF c = 2 * ξ * ∑ i, ψ i * dψ c i)
    (htan : ∀ c, ∑ i, ψ i * dψ c i = 0) (a b c : ι) :
    torsion (cartanA F dF) a b c = 0 := …
```

**theorem** `TGLExt.CartanTracialSupplier.gradient_supplier_antisymmetric_part_zero` (proof elided · prova elidida)

> [KERNEL] ★ se A é gradiente (∂_cA_b simétrico: Schwarz para ½ ln F) e Γ̊ é simétrica, a parte
>     antissimétrica de Einstein de `einstein_antisymmetric_part` é ZERO: o setor antissimétrico da
>     equação de campo some sem hipótese sobre o fluxo

```lean
theorem gradient_supplier_antisymmetric_part_zero (g gi : ι → ι → ℝ) (hg : ∀ i j, g i j = g j i)
    (G0 : ι → ι → ι → ℝ) (hsym : ∀ e x y, G0 e x y = G0 e y x)
    (A : ι → ℝ) (dA : ι → ι → ℝ) (hgrad : ∀ c b, dA c b = dA b c)
    (Ric Ric0 : ι → ι → ℝ) (hRic0 : ∀ b d, Ric0 b d = Ric0 d b)
    (hRic : ∀ b d, Ric b d = Ric0 b d
        - ((Fintype.card ι : ℝ) - 2) * (dA d b - ∑ e, G0 e d b * A e)
        - g d b * divA gi (fun x y => dA x y - ∑ e, G0 e x y * A e)
        + ((Fintype.card ι : ℝ) - 2) * (A b * A d - g d b * normSq gi A)) (b d : ι) :
    (einsteinOf g gi Ric b d - einsteinOf g gi Ric d b) / 2 = 0 := …
```

**theorem** `TGLExt.CartanTracialSupplier.scalar_cartan_four` (proof elided · prova elidida)

> [KERNEL] ★ em n = 4 o escalar de Cartan: R(Γ) = R(g) − 6∇̊·A − 6A² (a bancada: −6∇v − 6v²)

```lean
theorem scalar_cartan_four (g gi : ι → ι → ℝ) (hg : ∀ i j, g i j = g j i)
    (hinv : ∀ i j, ∑ k, g i k * gi k j = kd i j) (hgi : ∀ i j, gi i j = gi j i)
    (Ric Ric0 : ι → ι → ℝ) (A : ι → ℝ) (DA : ι → ι → ℝ)
    (hRic : ∀ b d, Ric b d = Ric0 b d - ((Fintype.card ι : ℝ) - 2) * DA d b - g d b * divA gi DA
        + ((Fintype.card ι : ℝ) - 2) * (A b * A d - g d b * normSq gi A))
    (h4 : Fintype.card ι = 4) :
    scalarOf gi Ric = scalarOf gi Ric0 - 6 * divA gi DA - 6 * normSq gi A := …
```

**theorem** `TGLExt.CartanTracialSupplier.induced_scalar_terms` (proof elided · prova elidida)

> [KERNEL] a regra da cadeia dos 9 controles: com ∇·A = □F/(2F) − (∂F)²/(2F²) e A² = (∂F)²/(4F²),
>     F·(−6∇·A − 6A²) = (3/(2F))(∂F)² − 3□F — os termos induzidos de F R(Γ) = F R(g) + (3/(2F))(∂F)² − 3□F
>     (identidade de ESCALARES; a de densidades pede √|g|, errata da bancada)

```lean
theorem induced_scalar_terms (F boxF gradsq : ℝ) (hF : F ≠ 0) :
    F * (-6 * (boxF / (2 * F) - gradsq / (2 * F ^ 2)) - 6 * (gradsq / (4 * F ^ 2)))
      = 3 / (2 * F) * gradsq - 3 * boxF := …
```

**theorem** `TGLExt.CartanTracialSupplier.flrw_habitant` (proof elided · prova elidida)

> [KERNEL — SÓ o SE] F(t) = F₀·exp(2at) é um F cujo fornecedor temporal é A_t = a: a derivada existe e
>     vale F₀·exp(2at)·2a, e ½·F'/F = a. Na convenção v364 (A = α n, n_t = −1) isto é a = −α, F = F₀e^{−2αt}.
>     O SÓ SE (todo F = F(t) com ½F'/F = a é deste tipo) pede a unicidade da EDO F'/F = 2a e NÃO está
>     nesta pedra: fica [DERIVED] fora do kernel

```lean
theorem flrw_habitant (F0 a t : ℝ) (hF0 : F0 ≠ 0) :
    HasDerivAt (fun s : ℝ => F0 * Real.exp (2 * a * s)) (F0 * (Real.exp (2 * a * t) * (2 * a))) t ∧
    F0 * (Real.exp (2 * a * t) * (2 * a)) / (2 * (F0 * Real.exp (2 * a * t))) = a := …
```

### `TGLExt.ContratoQG_v31` · v375 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContratoQG_v31.lean)

> # CONTRATO DE TIPO v3.1 DE H2 / H3 / IMPORT-H3 — O TIPO (só definições)
>   [TGLExt — v371, pedra da gerência (25/09/2026), por ordem do operador «sim, entra tudo»; transposta de
>    `scratchpad\contrato_v3\v31\ContratoQG_v31.lean` (sha16 e44e485a79dacf01): mudam SÓ o caminho do módulo, os imports locais, o namespace da reta de luz
>    (se houver) e este cabeçalho; renomes para o índice da IALD não ver homônimo: screenBlock → screenBlockV31.
>    NÃO cunha nome reservado; NÃO move o gate; PROVADA ≠ CONFIRMADA]
>   ⚠ v371: entram no kernel SÓ o tipo (este arquivo), `ContratoQG_v31_Teoremas` e `FlagNetV31`. As
>   `ContratoQG_v31_Paredes`, `PonteV3V31` e os probes ficam FORA: importam o contrato v2, a v3 e os brinquedos,
>   e os probes falham por construção (rc = 1 esperado). O leitor H2/H3 (G_W2) segue DESLIGADO; os quatro
>   índices (W₀, R₀), N₀, T₀ e o tipo de `m_pos` seguem [INPUT] a ratificar pelo operador.
>   ⚠ VACUIDADE, dita: nenhum habitante de ContratoH2/ContratoH3 v3.1 é exibido no kernel; a não-vacuidade para o campo livre
>   é argumento à mão (DIVERGENCIAS.md §2.7/§3), NÃO teorema — os teoremas deste contrato valem para todo habitante, possivelmente
>   nenhum. O único par concreto do kernel, o legado, NÃO o habita (teorema). `ContratoImportH3.nonvacuous` é condicional; o índice
>   h2 do import não entra em campo algum.
>
>
>   A v3.1 é a v3 (74e2f6be62211c04) CORRIGIDA pelos dois céticos da rodada 1. Este arquivo tem SÓ o tipo;
>   teoremas em `ContratoQG_v31_Teoremas.lean`, paredes em `ContratoQG_v31_Paredes.lean`. As divergências
>   (o que se aceitou, o que se recusou e com que fonte) estão em `DIVERGENCIAS.md`.
>
>   Os tipos que os nomes reservados terão de habitar (NENHUM é cunhado aqui):
>
>     TGLExt.qgPrice_H2_smoothModularFourFrame_discharged    : ContratoH2 W₀ R₀ N₀
>     TGLExt.qgPrice_H3_localHorizonEquilibrium_discharged  : ContratoH3 W₀ R₀ N₀ T₀
>     TGLExt.qgImport_H3_horizonEquilibriumData_produced    : ContratoImportH3 W₀ R₀ N₀ T₀ qgPrice_H2_…
>
>   com (W₀, R₀) o par a ratificar (partição M01), N₀ a NORMALIZAÇÃO DO KILLING e T₀ o TENSOR DE
>   ENERGIA-MOMENTO do par. Os quatro são ÍNDICES, parametrizados; nenhum é escolhido aqui.
>
> ## O que muda da v3 para a v3.1 (e porquê — ver DIVERGENCIAS.md)
>   (κ)  [cético 1 IMPORTANTE, cético 2 IMPORTANTE — ACEITO] na v3 o VALOR de κ era calibre (`rekappa`,
>        `regauge`): o tipo só fixava o produto β_Killing·κ = 2π. Na v3.1 a calibração é um ÍNDICE EXTERNO
>        `N : KillingNormalization` [INPUT]: o ponto de referência (relógio/detector) cuja aceleração
>        própria é κ. Dentro de `ContratoH2 W R N`, κ é FIXO (teorema `kappa_fixed`); mas o par (W, R) NÃO
>        fixa κ (teorema `kappa_is_input`: todo N' é realizado). A frase «κ amarrado» da v3 está retirada.
>   (H3) [cético 1 BLOQUEANTE, cético 2 IMPORTANTE — ACEITO] H3 v3 era pagável por AJUSTE estado a estado
>        (resposta e matéria livres por estado; `toyH3`, `adjustH3`, `genericImport`). Na v3.1:
>        * a matéria NÃO é do habitante: é o índice `T : Str …

**def** `TGLExt.ContratoQGv31.wedgeBoostMap`

> a ação geométrica do boost no plano (0,1) (rapidez `s`), com a matriz `TGLExt.boostMat` do kernel.

```lean
def wedgeBoostMap (s : ℝ) (x : Fin 4 → ℝ) : Fin 4 → ℝ := (boostMat s).mulVec x
```

**def** `TGLExt.ContratoQGv31.killingField`

> o campo de Killing do boost normalizado por κ: ξ_κ(x) = κ·(x¹, x⁰, 0, 0).

```lean
def killingField (κ : ℝ) (x : Fin 4 → ℝ) : Fin 4 → ℝ := κ • ![x 1, x 0, 0, 0]
```

**def** `TGLExt.ContratoQGv31.nullDir`

> o vetor nulo do horizonte futuro da cunha: n = (1, 1, 0, 0).

```lean
def nullDir : Fin 4 → ℝ := ![1, 1, 0, 0]
```

**theorem** `TGLExt.ContratoQGv31.boostMat_add` (proof elided · prova elidida)

> [DERIVED] ★ A LEI DE GRUPO DO BOOST: boostMat(a+b) = boostMat a · boostMat b (lida de `theBoost_add`,
>     PoincareGroup.lean:173).

```lean
theorem boostMat_add (a b : ℝ) : boostMat (a + b) = boostMat a * boostMat b := …
```

**theorem** `TGLExt.ContratoQGv31.boostMat_zero` (proof elided · prova elidida)

```lean
theorem boostMat_zero : boostMat 0 = 1 := …
```

**theorem** `TGLExt.ContratoQGv31.wedgeBoostMap_add` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_add (a b : ℝ) (x : Fin 4 → ℝ) :
    wedgeBoostMap (a + b) x = wedgeBoostMap a (wedgeBoostMap b x) := …
```

**theorem** `TGLExt.ContratoQGv31.wedgeBoostMap_zero` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_zero (x : Fin 4 → ℝ) : wedgeBoostMap 0 x = x := …
```

**theorem** `TGLExt.ContratoQGv31.wedgeBoostMap_smul` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_smul (s c : ℝ) (x : Fin 4 → ℝ) :
    wedgeBoostMap s (c • x) = c • wedgeBoostMap s x := …
```

**theorem** `TGLExt.ContratoQGv31.wedgeBoostMap_apply0` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_apply0 (s : ℝ) (x : Fin 4 → ℝ) :
    wedgeBoostMap s x 0 = Real.cosh s * x 0 + Real.sinh s * x 1 := …
```

**theorem** `TGLExt.ContratoQGv31.wedgeBoostMap_apply1` (proof elided · prova elidida)

```lean
theorem wedgeBoostMap_apply1 (s : ℝ) (x : Fin 4 → ℝ) :
    wedgeBoostMap s x 1 = Real.sinh s * x 0 + Real.cosh s * x 1 := …
```

**theorem** `TGLExt.ContratoQGv31.wedgeBoostMap_nullDir` (proof elided · prova elidida)

> [DERIVED] o vetor nulo é autodireção do boost com dilatação e^s.

```lean
theorem wedgeBoostMap_nullDir (s : ℝ) : wedgeBoostMap s nullDir = Real.exp s • nullDir := …
```

**def** `TGLExt.ContratoQGv31.kmsStrip`

```lean
def kmsStrip (β : ℝ) : Set ℂ := {z | 0 < z.im ∧ z.im < β}
```

**def** `TGLExt.ContratoQGv31.upperHalf`

```lean
def upperHalf : Set ℂ := {z | 0 < z.im}
```

**def** `TGLExt.ContratoQGv31.forwardCone`

```lean
def forwardCone : Set (Fin 4 → ℝ) := {a | 0 ≤ a 0 ∧ 0 ≤ minkowskiSq a}
```

**def** `TGLExt.ContratoQGv31.KMSAt`

> **KMS a β** (forma vetorial) de um grupo a um parâmetro α sobre (W.net cunha, W.vac). [KNOWN:
>     caracteriza o grupo modular (Takesaki); aqui é DEFINIÇÃO de tipo.]

```lean
def KMSAt (W : TGLSpecificAQFTWitness) (α : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)) (β : ℝ) : Prop :=
  ∀ A ∈ W.net rightWedge, ∀ B ∈ W.net rightWedge, ∃ F : ℂ → ℂ,
    DiffContOnCl ℂ F (kmsStrip β) ∧
    (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → z.im ≤ β → ‖F z‖ ≤ M) ∧
    (∀ t : ℝ, F t = ⟪(star A) W.vac, α t (B W.vac)⟫_ℂ) ∧
    (∀ t : ℝ, F (t + β * I) = ⟪(star B) W.vac, α (-t) (A W.vac)⟫_ℂ)
```

**def** `TGLExt.ContratoQGv31.PositiveEnergy`

> **Energia positiva** (forma analítica) [KNOWN: equivalente a a·P ≥ 0; aqui é DEFINIÇÃO].

```lean
def PositiveEnergy (W : TGLSpecificAQFTWitness) : Prop :=
  ∀ a ∈ forwardCone, ∀ ψ : W.H, ∃ F : ℂ → ℂ,
    DiffContOnCl ℂ F upperHalf ∧
    (∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → ‖F z‖ ≤ M) ∧
    (∀ t : ℝ, F t = ⟪ψ, W.U (t • a) ψ⟫_ℂ)
```

**def** `TGLExt.ContratoQGv31.HasModularEnergy`

> a expectativa do hamiltoniano modular BILATERAL K = −log Δ: d/dt ⟪ψ, Δ^{it}ψ⟫|₀ = −i·k.

```lean
def HasModularEnergy {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (Δit : ℝ → (H ≃ₗᵢ[ℂ] H)) (ψ : H) (k : ℝ) : Prop :=
  HasDerivAt (fun t : ℝ => ⟪ψ, Δit t ψ⟫_ℂ) (-(I * (k : ℂ))) 0
```

**def** `TGLExt.ContratoQGv31.HasBoostEnergy`

> a expectativa do gerador do boost B (V(s) = e^{isB}): d/ds ⟪ψ, V(s)ψ⟫|₀ = i·b.

```lean
def HasBoostEnergy {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (V : ℝ → (H ≃ₗᵢ[ℂ] H)) (ψ : H) (b : ℝ) : Prop :=
  HasDerivAt (fun s : ℝ => ⟪ψ, V s ψ⟫_ℂ) (I * (b : ℂ)) 0
```

**def** `TGLExt.ContratoQGv31.NoEigenOutsideVacuum`

> «Δit não tem autovetor fora da reta do vácuo» — a MESMA forma de `W5Final.Espectral.NoEigenOutsideVacuum`.

```lean
def NoEigenOutsideVacuum (W : TGLSpecificAQFTWitness) (D : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)) : Prop :=
  ∀ (v : W.H) (r : ℝ), (∀ t : ℝ, D t v = ChatgptAudit.modularPhase t r • v) → v ∈ (ℂ ∙ W.vac)
```

**structure** `TGLExt.ContratoQGv31.WedgeBoostRep`

> **WedgeBoostRep W** — representação unitária fortemente contínua do grupo de boosts, tipada pela
>     `boostMat` do kernel. As paredes `no_injective_isometric_boost_intertwiner` (ModularSignatureObstruction:102)
>     e `tower_modular_cannot_intertwine_nonzero_boost` (Order007Bridges:47) NÃO são contrariadas: V age em W.H
>     e U é multiplicativo; nenhuma aplicação LINEAR injetiva ℝ⁴ → W.H é entrelaçada.

```lean
structure WedgeBoostRep (W : TGLSpecificAQFTWitness) where
  V : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)
  V_zero : V 0 = LinearIsometryEquiv.refl ℂ W.H
  V_add : ∀ a b : ℝ, V (a + b) = (V b).trans (V a)
  V_continuous : ∀ ψ : W.H, Continuous (fun s : ℝ => V s ψ)
  V_vac : ∀ s : ℝ, V s W.vac = W.vac
  V_translations : ∀ (s : ℝ) (a : Fin 4 → ℝ),
    (V s).conjStarAlgEquiv (W.U a) = W.U (wedgeBoostMap s a)
  V_net : ∀ (s : ℝ) (O : Set (Fin 4 → ℝ)) (T : W.H →L[ℂ] W.H),
    T ∈ W.net O → (V s).conjStarAlgEquiv T ∈ W.net (wedgeBoostMap s '' O)
```

**structure** `TGLExt.ContratoQGv31.KillingNormalization`

> **KillingNormalization** [INPUT, EXTERNO ao par] — o relógio que fixa a ESCALA do campo de Killing: um
>     ponto de referência na cunha (o observador/detector cujo tempo próprio é o tempo físico). No espaço plano
>     nada no par (W, R) escolhe esse ponto (teorema `kappa_is_input`); κ é a aceleração própria dele. Para o
>     κ_H de um buraco negro, a normalização é a assintótica (ξ → ∂_t no infinito) — FORA deste tipo plano
>     [OPEN].

```lean
structure KillingNormalization where
  point : Fin 4 → ℝ
  point_in_wedge : point ∈ rightWedge
```

**structure** `TGLExt.ContratoQGv31.ContratoH2`

> **ContratoH2 W R N** (v3.1) — igual à v3 (fidelidade, espectro contínuo, BW como campo, KMS), com o
>     observador fiducial substituído pelo ÍNDICE N: `observer_unit` pede |ξ_κ| = 1 NO PONTO DE REFERÊNCIA de N,
>     logo κ = 1/ρ(N) (teorema `kappa_eq_inv_radius`) — fixo dado N, livre como função de (W, R).

```lean
structure ContratoH2 (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) where
  /-- (A) a normalização do campo de Killing — determinada por N (`observer_unit`). -/
  kappa : ℝ
  kappa_pos : 0 < kappa
  /-- (Δ) o implementador do fluxo de R em vetores. -/
  Δit : ℝ → (W.H ≃ₗᵢ[ℂ] W.H)
  /-- (Δ) o fluxo da camada 1A de R É Ad(Δ^{it}). -/
  flow_implemented : ∀ (t : ℝ) (a : R.modular.wedgeAlgebra.toStarSubalgebra),
    ((R.modular.modularFlow t) a).val = (Δit t).conjStarAlgEquiv a.val
  /-- (KMS) Δit é o grupo modular de (W.net rightWedge, W.vac): KMS a β = 1 para t ↦ Δit(−t). -/
  kms : KMSAt W (fun t => Δit (-t)) 1
  /-- (S) o grupo de boosts da cunha, representado em W.H. -/
  boost : WedgeBoostRep W
  /-- (S) BISOGNANO–WICHMANN COMO CAMPO: Δ^{it} = V(Λ(−2πt)). -/
  bw : ∀ t : ℝ, Δit t = boost.V (-(2 * Real.pi * t))
  /-- (P) translações fortemente contínuas. -/
  translations_continuous : ∀ ψ : W.H, Continuous (fun a : Fin 4 → ℝ => W.U a ψ)
  /-- (P) O DENTE DE FIDELIDADE: só a translação nula age trivialmente. -/
  translations_faithful : ∀ a : Fin 4 → ℝ, W.U a = 1 → a = 0
  /-- (P) energia positiva (condição espectral), forma analítica. -/
  positive_energy : PositiveEnergy W
  /-- (P) ergodicidade nula: os invariantes da translação nula são múltiplos do vácuo. -/
  null_ergodic : ∀ ψ : W.H, (∀ l : ℝ, W.U (l • nullDir) ψ = ψ) → ψ ∈ (ℂ ∙ W.vac)
  /-- (K) ★ NOVO: |ξ_κ| = 1 no ponto de referência de N — κ é a aceleração própria do relógio externo. -/
  observer_unit : minkowskiSq (killingField kappa N.point) = 1
  /-- (C) o campo de frames, REGIONAL. -/
  E : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
  smooth_on : ∀ i j : Fin 4, ContDiffOn ℝ (⊤ : ℕ∞) (fun x => E x i j) rightWedge
  det_unit_on : ∀ x ∈ rightWedge, IsUnit (E x).det
  /-- (D) o jato: arrasto pelo diferencial da ação geométrica do boost. -/
  dragged : ∀ (s : ℝ) (x : Fin 4 → ℝ), x ∈ rightWedge →
    E (wedgeBoostMap s x) = boostMat s * E x
  /-- (E) a fiducial é a direção do tempo modular, positivamente. -/
  fiducial_is_modular : ∀ x ∈ rightWedge,
    ∃ c : ℝ, 0 < c ∧ (fun i => E x i 0) = c • killingField kappa x
```

**def** `TGLExt.ContratoQGv31.ContratoH2.unruhTemperature`

> a temperatura de Unruh em tempo de Killing: o NÚMERO κ/2π (que ela é a temperatura KMS do fluxo de
>     Killing é o teorema `unruh_is_kms`).

```lean
def unruhTemperature (C : ContratoH2 W R N) : ℝ := C.kappa / (2 * Real.pi)
```

**def** `TGLExt.ContratoQGv31.ContratoH2.killingFlow`

> o FLUXO DE KILLING do campo ξ_κ, em tempo de Killing τ: τ ↦ V(κτ).

```lean
def killingFlow (C : ContratoH2 W R N) (τ : ℝ) : W.H ≃ₗᵢ[ℂ] W.H := C.boost.V (C.kappa * τ)
```

**structure** `TGLExt.ContratoQGv31.StressTensorData`

> **StressTensorData W** [INPUT: índice do par, não do habitante de H3] — a expectativa
>     T(ψ)(x) = ⟨ψ, T_ab(x) ψ⟩ (componentes covariantes), nula no vácuo (ordenamento normal) e COVARIANTE por
>     translações na convenção do kernel (Ad U(a) net(O) = net(O + a) ⟹ U(a)* T(x) U(a) = T(x − a)).
>     ⚠ Não se tipa aqui a forma sesquilinear nem a covariância de Lorentz (não são necessárias às paredes
>     abaixo; são refinamento [OPEN]).

```lean
structure StressTensorData (W : TGLSpecificAQFTWitness) where
  T : W.H → (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
  T_vac : ∀ x : Fin 4 → ℝ, T W.vac x = 0
  T_covariant : ∀ (a : Fin 4 → ℝ) (ψ : W.H) (x : Fin 4 → ℝ), T (W.U a ψ) x = T ψ (x - a)
```

**def** `TGLExt.ContratoQGv31.pairing`

> o pareamento T(u, v) = uᵀ T v.

```lean
def pairing (A : Matrix (Fin 4) (Fin 4) ℝ) (u v : Fin 4 → ℝ) : ℝ := dotProduct u (A.mulVec v)
```

**def** `TGLExt.ContratoQGv31.nullEnergy`

> a densidade de energia nula T_nn(ψ)(x) = nᵃ nᵇ T_ab.

```lean
def nullEnergy {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H) (x : Fin 4 → ℝ) : ℝ :=
  pairing (T.T ψ x) nullDir nullDir
```

**def** `TGLExt.ContratoQGv31.screenEmbed`

> o ponto transversal (0, 0, y², y³).

```lean
def screenEmbed (y : Fin 2 → ℝ) : Fin 4 → ℝ := ![0, 0, y 0, y 1]
```

**def** `TGLExt.ContratoQGv31.nullPlaneCharge`

> a CARGA NULA BILATERAL de ψ no plano nulo do horizonte: ∫∫ λ T_nn(λn + y) dλ d²y (sobre λ ∈ ℝ).
>     [KNOWN: −log Δ = 2π × esta carga (CTT 2017); aqui é o lado direito do campo `modular_charge`.]

```lean
def nullPlaneCharge {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H) : ℝ :=
  ∫ p : ℝ × (Fin 2 → ℝ), p.1 * nullEnergy T ψ (p.1 • nullDir + screenEmbed p.2)
```

**def** `TGLExt.ContratoQGv31.screenBlockV31`

> o bloco (2,3) de uma métrica: a métrica induzida na tela.

```lean
def screenBlockV31 (g : Matrix (Fin 4) (Fin 4) ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![g 2 2, g 2 3; g 3 2, g 3 3]
```

**def** `TGLExt.ContratoQGv31.areaDensity`

> a DENSIDADE DE ÁREA LINEARIZADA da tela numa perturbação de métrica h (fundo de tela plana −1₂):
>     a(h)(x) = −(h₂₂ + h₃₃)/2.

```lean
def areaDensity (h : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) (x : Fin 4 → ℝ) : ℝ :=
  -(h x 2 2 + h x 3 3) / 2
```

**def** `TGLExt.ContratoQGv31.windowCharge`

> a CARGA UNILATERAL da janela [c, d] do gerador por x, acima do corte c:
>     ∫_c^d (λ − c)·T_nn(ψ)(x + λn) dλ (o campo de Killing do corte c é (λ − c)n).

```lean
def windowCharge {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H) (x : Fin 4 → ℝ)
    (c d : ℝ) : ℝ :=
  ∫ l in c..d, (l - c) * nullEnergy T ψ (x + l • nullDir)
```

**def** `TGLExt.ContratoQGv31.windowEntropy`

> a entropia da janela: δS = 2π × a carga unilateral (a primeira lei do corte nulo [KNOWN: CTT 2017];
>     por construção, δS = δQ/T_U — Clausius como LEITURA).

```lean
def windowEntropy {W : TGLSpecificAQFTWitness} (T : StressTensorData W) (ψ : W.H) (x : Fin 4 → ℝ)
    (c d : ℝ) : ℝ :=
  2 * Real.pi * windowCharge T ψ x c d
```

**def** `TGLExt.ContratoQGv31.windowHeat`

> o calor da janela com o Killing do corte normalizado por κ: δQ = κ × a carga unilateral.

```lean
def windowHeat {W : TGLSpecificAQFTWitness} (κ : ℝ) (T : StressTensorData W) (ψ : W.H)
    (x : Fin 4 → ℝ) (c d : ℝ) : ℝ :=
  κ * windowCharge T ψ x c d
```

**def** `TGLExt.ContratoQGv31.windowArea`

> a variação da densidade de área entre os cortes c e d do gerador por x.

```lean
def windowArea (h : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) (x : Fin 4 → ℝ) (c d : ℝ) : ℝ :=
  areaDensity h (x + d • nullDir) - areaDensity h (x + c • nullDir)
```

**structure** `TGLExt.ContratoQGv31.ContratoH3`

> **ContratoH3 W R N T** (v3.1) — o tipo que `qgPrice_H3_localHorizonEquilibrium_discharged` terá de habitar.
> 
>     O MESMO horizonte (o `H2`, com o MESMO κ, Δit, boost e n); G fixo; a matéria é o ÍNDICE T (não um campo);
>     a classe admissível é fechada por translações; o elo matéria ↔ fluxo modular é campo; a resposta é uma
>     perturbação de métrica dada por um PROPAGADOR fixo e covariante, no gauge do cone de luz; e a lei é LOCAL em todo gerador nulo de
>     direção n: dθ/dλ = −8πG·T_nn. Bekenstein–Hawking, Clausius e o 8πG são TEOREMAS de janela.

```lean
structure ContratoH3 (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) (T : StressTensorData W) where
  /-- o MESMO horizonte: o contrato H2 sobre o MESMO par (W, R) e a MESMA normalização N. -/
  H2 : ContratoH2 W R N
  /-- G [INPUT na rota de Jacobson: G = 1/(4ħη)]. -/
  G : ℝ
  G_pos : 0 < G
  /-- a classe admissível de estados (vetores unitários), fechada por translações. -/
  admissible : Set W.H
  admissible_unit : ∀ ψ ∈ admissible, ‖ψ‖ = 1
  vac_admissible : W.vac ∈ admissible
  admissible_translate : ∀ (a : Fin 4 → ℝ) (ψ : W.H), ψ ∈ admissible → W.U a ψ ∈ admissible
  /-- ★ O ELO MATÉRIA ↔ FLUXO MODULAR: a energia modular (bilateral) é 2π × a carga nula de T. -/
  modular_charge : ∀ ψ ∈ admissible, ∀ k : ℝ, HasModularEnergy H2.Δit ψ k →
    k = 2 * Real.pi * nullPlaneCharge T ψ
  /-- o balanço não é vazio: há estado admissível de energia modular ≠ 0. -/
  admissible_nontrivial : ∃ ψ ∈ admissible, ∃ k : ℝ, HasModularEnergy H2.Δit ψ k ∧ k ≠ 0
  /-- regularidade: T_nn é contínua ao longo de cada gerador nulo. -/
  energy_continuous : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ,
    Continuous (fun l : ℝ => nullEnergy T ψ (x + l • nullDir))
  /-- o fundo da linearização É o de H2: a tela do frame de H2 é plana (−1₂) na cunha. -/
  background_screen_flat : ∀ x ∈ rightWedge, screenBlockV31 (solderMetric4 (H2.E x)⁻¹) = -1
  /-- ★ O PROPAGADOR: a lei FIXA (antes de todo ψ) que leva o campo de tensão à perturbação de métrica. -/
  propagator : ((Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ) → (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
  /-- fonte nula, resposta nula. -/
  propagator_zero : propagator 0 = 0
  /-- ★ COVARIÂNCIA DO PROPAGADOR: fonte transladada, resposta transladada. -/
  propagator_covariant : ∀ (a : Fin 4 → ℝ) (f : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ),
    propagator (fun x => f (x - a)) = fun x => propagator f (x - a)
  /-- a resposta dos estados admissíveis é simétrica. -/
  response_symm : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ,
    (propagator (T.T ψ) x)ᵀ = propagator (T.T ψ) x
  /-- gauge do cone de luz ao longo do gerador: h·n = 0 (λ afim; a(h) é a área). -/
  lightcone_gauge : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ, (propagator (T.T ψ) x).mulVec nullDir = 0
  /-- a expansão θ_ψ(x) := d/dλ a(h_ψ)(x + λn)|₀. -/
  theta : W.H → (Fin 4 → ℝ) → ℝ
  theta_is_expansion : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ,
    HasDerivAt (fun l : ℝ => areaDensity (propagator (T.T ψ)) (x + l • nullDir)) (theta ψ x) 0
  /-- ★★ A LEI LOCAL (Raychaudhuri linear + Einstein nn), em TODO ponto: dθ/dλ = −8πG·T_nn. -/
  raychaudhuri_einstein : ∀ ψ ∈ admissible, ∀ x : Fin 4 → ℝ,
    HasDerivAt (fun l : ℝ => theta ψ (x + l • nullDir))
      (-(8 * Real.pi * G) * nullEnergy T ψ x) 0
```

**def** `TGLExt.ContratoQGv31.ContratoH3.response`

> a resposta geométrica de ψ: h_ψ := 𝔉(T(ψ)) (definição; não é campo).

```lean
def response (C : ContratoH3 W R N T) (ψ : W.H) : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ :=
  C.propagator (T.T ψ)
```

**structure** `TGLExt.ContratoQGv31.ContratoImportH3`

> **ContratoImportH3 W R N T h2** (v3.1): o índice `h2` é o termo H2 do MESMO (W, R, N); a função produz, de
>     todo H2 no par, um H3 sobre o MESMO H2 e o MESMO tensor T.

```lean
structure ContratoImportH3 (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) (T : StressTensorData W) (h2 : ContratoH2 W R N) where
  produce : ContratoH2 W R N → ContratoH3 W R N T
  same_horizon : ∀ h : ContratoH2 W R N, (produce h).H2 = h
```


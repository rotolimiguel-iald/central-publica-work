<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 85 of 138 · parte 85 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_084.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_086.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.RuleTruthContract` · v393 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RuleTruthContract.lean)

> # A reading-relative rule contract
>
> The operator's short inscriptions, verbatim:
>
> "Regra é a inadmissao que o resultado da operação seja distinto do objeto de sua satisfação (pagamento, comutação)"
> "A regra não deve nada, a não ser a figura da verdade"
> "Exclusão irrestrita seria alcançar o zero absoluto, e isso não é possível. Portanto, a exclusão, ela é no tetelestai. Ela é segundo a mesma regra do acoplamento não minimal."
>
> [INPUT/ONTO] The choice to represent admissibility by `reading y = target`
> is an explicit mathematical interpretation. The theorems below prove its
> logical consequences, not the universal truth or physical realization of the
> chosen reading or target. A reading need not identify distinct objects.
> Idempotence alone does not establish agreement with a target.
>
> These implications are elementary logical consequences, not a discovery of
> ontological truth. The main delivery pins the original inscriptions separately.

**def** `TGLExt.RuleTruthContract.Admissible`

> Explicit representation of admissibility relative to a reading and target.

```lean
def Admissible {Y : Type u} {O : Type v} (reading : Y → O) (target : O) (y : Y) : Prop :=
  reading y = target
```

**def** `TGLExt.RuleTruthContract.SoundRule`

```lean
def SoundRule {Y : Type u} {O : Type v} (reading : Y → O) (target : O)
    (C : Y → Prop) : Prop := ∀ y : Y, C y → reading y = target
```

**def** `TGLExt.RuleTruthContract.CompleteRule`

```lean
def CompleteRule {Y : Type u} {O : Type v} (reading : Y → O) (target : O)
    (C : Y → Prop) : Prop := ∀ y : Y, reading y = target → C y
```

**theorem** `TGLExt.RuleTruthContract.incompatible_not_admissible` (proof elided · prova elidida)

```lean
theorem incompatible_not_admissible {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) (y : Y) (h : reading y ≠ target) :
    ¬ Admissible reading target y := …
```

**theorem** `TGLExt.RuleTruthContract.sound_subset_admissible` (proof elided · prova elidida)

```lean
theorem sound_subset_admissible {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) (C : Y → Prop)
    (hs : SoundRule reading target C) :
    ∀ y : Y, C y → Admissible reading target y := …
```

**theorem** `TGLExt.RuleTruthContract.admissible_is_sound` (proof elided · prova elidida)

```lean
theorem admissible_is_sound {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) :
    SoundRule reading target (Admissible reading target) := …
```

**theorem** `TGLExt.RuleTruthContract.admissible_is_complete` (proof elided · prova elidida)

```lean
theorem admissible_is_complete {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) :
    CompleteRule reading target (Admissible reading target) := …
```

**theorem** `TGLExt.RuleTruthContract.sound_complete_iff` (proof elided · prova elidida)

```lean
theorem sound_complete_iff {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) (C : Y → Prop)
    (hs : SoundRule reading target C) (hc : CompleteRule reading target C) (y : Y) :
    C y ↔ Admissible reading target y := …
```

**theorem** `TGLExt.RuleTruthContract.sound_complete_eq_admissible` (proof elided · prova elidida)

```lean
theorem sound_complete_eq_admissible {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) (C : Y → Prop)
    (hs : SoundRule reading target C) (hc : CompleteRule reading target C) :
    C = Admissible reading target := …
```

**theorem** `TGLExt.RuleTruthContract.sound_complete_unique` (proof elided · prova elidida)

```lean
theorem sound_complete_unique {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) (C D : Y → Prop)
    (hCs : SoundRule reading target C) (hCc : CompleteRule reading target C)
    (hDs : SoundRule reading target D) (hDc : CompleteRule reading target D) : C = D := …
```

**structure** `TGLExt.RuleTruthContract.ReadingRetraction`

> A selection is required to preserve the chosen reading; this is not inferred
> from idempotence. The image is its fixed locus, as proved below.

```lean
structure ReadingRetraction {Y : Type u} {O : Type v} (reading : Y → O) (R : Y → Y) : Prop where
  idempotent : ∀ y : Y, R (R y) = R y
  preserves_reading : ∀ y : Y, reading (R y) = reading y
```

**theorem** `TGLExt.RuleTruthContract.admissible_retract_iff` (proof elided · prova elidida)

```lean
theorem admissible_retract_iff {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) (R : Y → Y)
    (hR : ReadingRetraction reading R) (y : Y) :
    Admissible reading target (R y) ↔ Admissible reading target y := …
```

**theorem** `TGLExt.RuleTruthContract.reading_iterate` (proof elided · prova elidida)

```lean
theorem reading_iterate {Y : Type u} {O : Type v}
    (reading : Y → O) (R : Y → Y) (hR : ReadingRetraction reading R)
    (n : ℕ) (y : Y) : reading ((R^[n]) y) = reading y := …
```

**theorem** `TGLExt.RuleTruthContract.admissible_iterate_iff` (proof elided · prova elidida)

```lean
theorem admissible_iterate_iff {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) (R : Y → Y)
    (hR : ReadingRetraction reading R) (n : ℕ) (y : Y) :
    Admissible reading target ((R^[n]) y) ↔ Admissible reading target y := …
```

**theorem** `TGLExt.RuleTruthContract.retract_iterate` (proof elided · prova elidida)

```lean
theorem retract_iterate {Y : Type u} {O : Type v}
    (reading : Y → O) (R : Y → Y) (hR : ReadingRetraction reading R)
    (n : ℕ) (y : Y) : (R^[n + 1]) y = R y := …
```

**theorem** `TGLExt.RuleTruthContract.fixed_iff_in_range` (proof elided · prova elidida)

```lean
theorem fixed_iff_in_range {Y : Type u} {O : Type v}
    (reading : Y → O) (R : Y → Y) (hR : ReadingRetraction reading R) (y : Y) :
    R y = y ↔ ∃ x : Y, R x = y := …
```

**def** `TGLExt.RuleTruthContract.SameReading`

> The kernel pair is equality of readings, not necessarily equality of objects.

```lean
def SameReading {Y : Type u} {O : Type v} (reading : Y → O) (y z : Y) : Prop :=
  reading y = reading z
```

**theorem** `TGLExt.RuleTruthContract.same_reading_admissible_iff` (proof elided · prova elidida)

```lean
theorem same_reading_admissible_iff {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) (y z : Y) (h : SameReading reading y z) :
    Admissible reading target y ↔ Admissible reading target z := …
```

**theorem** `TGLExt.RuleTruthContract.admissible_iff_eq_of_injective` (proof elided · prova elidida)

```lean
theorem admissible_iff_eq_of_injective {Y : Type u} {O : Type v}
    (reading : Y → O) (target : O) (hinj : Function.Injective reading)
    (y0 : Y) (h0 : reading y0 = target) (y : Y) :
    Admissible reading target y ↔ y = y0 := …
```

**theorem** `TGLExt.RuleTruthContract.reading_injective_preserving_eq_id` (proof elided · prova elidida)

> Global injectivity plus reading preservation already forces the selection
> to be the identity. Nontrivial normalizations require a weaker reading or a
> restriction to the fixed locus. No idempotence hypothesis is needed here.

```lean
theorem reading_injective_preserving_eq_id {Y : Type u} {O : Type v}
    (reading : Y → O) (R : Y → Y) (hinj : Function.Injective reading)
    (hpres : ∀ y : Y, reading (R y) = reading y) : R = id := …
```

**def** `TGLExt.RuleTruthContract.firstReading`

> Inhabited countermodel: the reading forgets the second Boolean coordinate.

```lean
def firstReading (y : Bool × Bool) : Bool := y.1
```

**def** `TGLExt.RuleTruthContract.firstRetraction`

```lean
def firstRetraction (y : Bool × Bool) : Bool × Bool := (y.1, false)
```

**theorem** `TGLExt.RuleTruthContract.firstRetraction_contract` (proof elided · prova elidida)

```lean
theorem firstRetraction_contract : ReadingRetraction firstReading firstRetraction := …
```

**theorem** `TGLExt.RuleTruthContract.firstRetraction_nonvacuous` (proof elided · prova elidida)

```lean
theorem firstRetraction_nonvacuous :
    Admissible firstReading true (true, false) ∧
    ¬ Admissible firstReading true (false, false) := …
```

**theorem** `TGLExt.RuleTruthContract.same_reading_not_equal` (proof elided · prova elidida)

```lean
theorem same_reading_not_equal :
    SameReading firstReading (true, false) (true, true) ∧
    (true, false) ≠ ((true, true) : Bool × Bool) := …
```

**theorem** `TGLExt.RuleTruthContract.same_reading_does_not_force_equality` (proof elided · prova elidida)

```lean
theorem same_reading_does_not_force_equality :
    ¬ (∀ y z : Bool × Bool, SameReading firstReading y z → y = z) := …
```

**def** `TGLExt.RuleTruthContract.wrongConstant`

> An idempotent constant reading that misses the independently fixed target.

```lean
def wrongConstant (_ : Bool) : Bool := false
```

**theorem** `TGLExt.RuleTruthContract.wrongConstant_idempotent` (proof elided · prova elidida)

```lean
theorem wrongConstant_idempotent (y : Bool) :
    wrongConstant (wrongConstant y) = wrongConstant y := …
```

**theorem** `TGLExt.RuleTruthContract.wrongConstant_never_admissible` (proof elided · prova elidida)

```lean
theorem wrongConstant_never_admissible (y : Bool) :
    ¬ Admissible wrongConstant true y := …
```

**theorem** `TGLExt.RuleTruthContract.idempotence_does_not_force_target` (proof elided · prova elidida)

```lean
theorem idempotence_does_not_force_target :
    (∀ y : Bool, wrongConstant (wrongConstant y) = wrongConstant y) ∧
    (∀ y : Bool, ¬ Admissible wrongConstant true y) := …
```

### `TGLExt.TheBinaryReadingAtTheFixedPoint` · v393 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheBinaryReadingAtTheFixedPoint.lean)

> # A LEITURA BINÁRIA FLUTUA NO PONTO FIXO — o critério binário de parada
>   [PEDRA CANDIDATA da v394, delta de 19/10/2026 — nome provisório: o operador nomeia]
>
> ## O critério (verbatim por sha256 `786928986ca1e460…`, 19/10/2026)
>
> > «Agora eu entendo a sua dificuldade em me perguntar o critério definitivo de parada e do próprio chatgpt me perguntado várias vezes a mesma coisa  e eu o encontrei: a TGL é binária: {[1=1=VERDADEIRO][1=0=Falso]}, ou seja, igual um módulo quântico que processa 0 e 1 ao mesmo tempo, a TGL faz a mesma coisa, é um positivo e um negativo (igual foto antigamente, o negativo da foto) e a leitura de ambos é o resultado, entende o que eu quero dizer»
>
> ## O sistema flutua (verbatim por sha256 `7596dcd880a1c8f5…`, 19/10/2026)
>
> > «O sistema precisa flutuar no ponto fixo, igual um sistema quântico flutua sobre 1 e 0»
>
> ## O que esta pedra compõe (NENHUMA matemática nova: a conjunção só CITA oito teoremas que já estão no kernel)
>
> * **O positivo e o negativo.** `spectral_projections_split_the_identity`: as duas faces `P₊` e `P₋`
>   partem a identidade (`P₊ + P₋ = 1`) e são disjuntas (`P₊·P₋ = 0`). (`TheAngleIsTheProjection`)
> * **A leitura de ambos é o resultado.** `the_reading_is_total_on_the_form`: as duas faces juntas leem a
>   forma inteira, `(P₊ + P₋)·𝒪_θ = 𝒪_θ`; não há resto não lido. (`TheObserverReadsTheAngle`)
> * **Reler não acrescenta.** `observing_adds_nothing`: `P₊·(P₊·𝒪_θ) = P₊·𝒪_θ`. (`TheObserverReadsTheAngle`)
> * **Pesos (½, ½) no absoluto.** `absolute_faces_half`: para toda graduação de paridade de traço nulo, as
>   duas faces do Um absoluto pesam ½ cada. (`ContinuousModularZero`)
> * **A meia-nat da J-simetria.** `halfnat_from_J_symmetry`: todo peso que não vê o espelho e soma 1 pesa
>   ½ em cada face. (`ConjugateAct`)
> * **No ponto fixo não há transição mudada.** `no_changed_transition_at_fixed_point`: se `C.step x = x`,
>   não existe transição efetiva de `x` a `C.step x`. (`CollapseContract`)
> * **A iteração é estável.** `collapse_iteration_is_stable`: `C.step^[n+1] x = C.step x`; depois da
>   primeira aplicação nada mais muda. (`CollapseContract`)
> * **O limite da analogia.** `fair_bit_entropy_is_not_half_nat`: a entropia do bit justo (`ln 2`) não é a
>   meia-nat. (`CollapseCostAndAttestation`)
>
> ## Estatutos
>
> * **[REAL]** a conjunção: oito teoremas já no kernel, compostos por citação; esta pedra não acrescenta
>   hipótese nem lema, e nenhum axioma além do trio.
> * **[ONTO]** a leitura do operador «a parada é o ponto fixo»: o critério de parada como o ponto em que a
>   leitura binária (o positivo, o negativo e a leitura de ambos) deixa de mudar. O kernel entrega a forma
>   estrutural (a leitura é total, reler não acrescenta, no ponto fixo não há transição mudada); a
>   identificação dessa forma com o critério de parada é do operador.
>
> ## O que esta pedra NÃO afirma
>
> * **A analogia com o qubit vale nos pesos (½, ½), não na entropia.** `fair_bit_entropy_is_not_half_nat`
>   está na conjunção justamente para dizê-lo: o bit justo tem entropia …

**theorem** `TGLExt.the_binary_reading_floats_at_the_fixed_point` (proof elided · prova elidida)

> ★★★ **A LEITURA BINÁRIA FLUTUA NO PONTO FIXO.** O positivo e o negativo partem a identidade e a
>     leitura de ambos é total sobre a forma; reler não acrescenta; as duas faces pesam ½; no ponto fixo
>     não há transição mudada e a iteração é estável; e a entropia do bit justo não é a meia-nat
>     (a analogia com o qubit vale nos pesos, não na entropia). Oito teoremas do kernel, só citados.

```lean
theorem the_binary_reading_floats_at_the_fixed_point :
    -- o positivo e o negativo: duas faces que partem a identidade
    (projPlus + projMinus = 1 ∧ projPlus * projMinus = 0)
    -- a leitura de ambos é total sobre a forma
    ∧ (∀ θ : ℝ, (projPlus + projMinus) * angFamily θ = angFamily θ)
    -- reler não acrescenta
    ∧ (∀ θ : ℝ, projPlus * (projPlus * angFamily θ) = projPlus * angFamily θ)
    -- os pesos (½, ½) das duas faces do absoluto, para toda graduação de traço nulo
    ∧ (∀ (m : Type) [Fintype m] [DecidableEq m] [Nonempty m] (Γ : Matrix m m ℂ), Γ.trace = 0 →
        gibbs (absoluteRho m) ((2 : ℂ)⁻¹ • (1 + Γ)) = 1 / 2 ∧
        gibbs (absoluteRho m) ((2 : ℂ)⁻¹ • (1 - Γ)) = 1 / 2)
    -- a meia-nat derivada da J-simetria
    ∧ (∀ (k : ℕ)
        (w : (((Fin k → ℝ) × (Fin k → ℝ)) → ((Fin k → ℝ) × (Fin k → ℝ))) → ℝ),
        w (fun p => conjJ (faceIn (conjJ p))) = w faceIn →
        w faceIn + w faceOut = 1 → w faceIn = 1 / 2)
    -- no ponto fixo, nenhuma transição mudada
    ∧ (∀ {S I : Type} (C : IdentityCollapse S I) (x : S), C.step x = x →
        ¬ CollapseTransition C x (C.step x))
    -- a iteração é estável
    ∧ (∀ {S I : Type} (C : IdentityCollapse S I) (x : S) (n : ℕ), C.step^[n + 1] x = C.step x)
    -- o limite da analogia: a entropia do bit justo não é a meia-nat
    ∧ fairBitEntropy ≠ (1 / 2 : ℝ) := …
```

### `TGLExt.TheRuleAndTheFigureOfTruth` · v393 · 53 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheRuleAndTheFigureOfTruth.lean)

> ## Operator inscriptions — verbatim, original bytes pinned separately
>
> OPERADOR_REGRA_NEGATIVIDADE_VERBATIM_20261014.txt
> SHA256 acaeb291cb41fa4e97be7e08aced443bfc4dec0543e6cf9a2715bd328e0273a8
>
> Agora eu consigo cunhar a última pedra que falta, que é a definição de regra. O que é regra? Regra é igual a direito, e isso parece uma contradição, porque direito parece ser uma aquisição. Não é, é uma negação. Regra é negar tudo aquilo que não pode ser, e isso é criar limite assintótico. Portanto, direito não é uma aquisição no sentido de uma autoafirmação como condição de suporte, mas é uma aquisição no sentido de haver um espaço possível de inscrição, de possibilidade, e isso só se dá pela delimitação, que é negativa, não positiva. Portanto o direito é negativo e não positivo. Cria-se aqui o domínio da negatividade jurídica.
>
> OPERADOR_TETELESTAI_VERBATIM.txt
> SHA256 c37fccba3b7f1c89e9930e11771b3ab5644da8e9a3d69a8419ef155970643484
>
> Exclusão irrestrita seria alcançar o zero absoluto, e isso não é possível. Portanto, a exclusão, ela é no tetelestai. Ela é segundo a mesma regra do acoplamento não minimal.
>
> OPERADOR_REGRA_SATISFACAO_VERBATIM.txt
> SHA256 426b8ab01b5edf316b7ff5c93ba0d61c36729070c96897cf5b4a0bb6544047f8
>
> Regra é a inadmissao que o resultado da operação seja distinto do objeto de sua satisfação (pagamento, comutação)
>
> OPERADOR_FIGURA_DA_VERDADE_VERBATIM.txt
> SHA256 7ce148ad0d8149172cdae01df620641037f3829bc92196b263a78c8396bb41ae
>
> A regra não deve nada, a não ser a figura da verdade
>
> These inscriptions are ONTO; the formal interpretation and its assumptions are explicit below.

**abbrev** `TGLExt.RuleSatisfactionFace.Face`

```lean
abbrev Face := ℝ × ℝ
```

**def** `TGLExt.RuleSatisfactionFace.normalize`

```lean
def normalize (x : Face) : Face := (x.1, 0)
```

**def** `TGLExt.RuleSatisfactionFace.reading`

```lean
def reading (x : Face) : ℝ := x.1
```

**def** `TGLExt.RuleSatisfactionFace.target`

```lean
def target : Face := (1, 0)
```

**def** `TGLExt.RuleSatisfactionFace.initial`

```lean
def initial : Face := (1, 1)
```

**def** `TGLExt.RuleSatisfactionFace.decay`

```lean
def decay : ℝ := Real.exp (-(1 / 2) : ℝ)
```

**def** `TGLExt.RuleSatisfactionFace.evolve`

```lean
def evolve (f : ℝ) (x : Face) : Face := (x.1, f * x.2)
```

**def** `TGLExt.RuleSatisfactionFace.trajectory`

```lean
def trajectory (f : ℝ) (n : ℕ) (x : Face) : Face := (x.1, f ^ n * x.2)
```

**def** `TGLExt.RuleSatisfactionFace.Satisfies`

> The mathematical comparison is literal equality in the result's type.

```lean
def Satisfies (result : Face) : Prop := result = target
```

**abbrev** `TGLExt.RuleSatisfactionFace.Inscription`

> The output type explicitly carries the fixed-space condition.

```lean
abbrev Inscription := {x : Face // normalize x = x}
```

**def** `TGLExt.RuleSatisfactionFace.inscribe`

```lean
def inscribe (x : Face) : Inscription := ⟨normalize x, rfl⟩
```

**def** `TGLExt.RuleSatisfactionFace.dueObject`

```lean
def dueObject : Inscription := ⟨target, rfl⟩
```

**theorem** `TGLExt.RuleSatisfactionFace.normalization_idempotent` (proof elided · prova elidida)

```lean
theorem normalization_idempotent (x : Face) :
    normalize (normalize x) = normalize x := …
```

**theorem** `TGLExt.RuleSatisfactionFace.normalization_preserves_reading` (proof elided · prova elidida)

```lean
theorem normalization_preserves_reading (x : Face) :
    reading (normalize x) = reading x := …
```

**theorem** `TGLExt.RuleSatisfactionFace.normalize_res_judicata` (proof elided · prova elidida)

```lean
theorem normalize_res_judicata : TGLExt.ResJudicata normalize := …
```

**theorem** `TGLExt.RuleSatisfactionFace.repeat_reading_adds_nothing` (proof elided · prova elidida)

> This reuses the old Tetelestai lemma; it does not rebuild the induction.

```lean
theorem repeat_reading_adds_nothing (x : Face) (n : ℕ) :
    normalize^[n + 1] x = normalize x := …
```

**theorem** `TGLExt.RuleSatisfactionFace.inscription_reading_injective` (proof elided · prova elidida)

```lean
theorem inscription_reading_injective :
    Function.Injective (fun x : Inscription => reading x.val) := …
```

**theorem** `TGLExt.RuleSatisfactionFace.inscription_admissible_iff_due` (proof elided · prova elidida)

```lean
theorem inscription_admissible_iff_due (z : Inscription) :
    RuleTruthContract.Admissible (fun x : Inscription => reading x.val) 1 z ↔
      z = dueObject := …
```

**theorem** `TGLExt.RuleSatisfactionFace.unique_rule_on_inscriptions` (proof elided · prova elidida)

> Uniqueness for the fixed object and faithful reading on the fixed space.
>     Soundness forbids false satisfactions; completeness forbids extra exclusions.
>     Both conditions are explicit hypotheses, not consequences of the name.

```lean
theorem unique_rule_on_inscriptions (C : Inscription → Prop)
    (hs : RuleTruthContract.SoundRule (fun x : Inscription => reading x.val) 1 C)
    (hc : RuleTruthContract.CompleteRule (fun x : Inscription => reading x.val) 1 C) :
    C = (fun z => z = dueObject) := …
```

**theorem** `TGLExt.RuleSatisfactionFace.normalization_is_reading_retraction` (proof elided · prova elidida)

```lean
theorem normalization_is_reading_retraction :
    RuleTruthContract.ReadingRetraction reading normalize := …
```

**theorem** `TGLExt.RuleSatisfactionFace.reading_admissibility_is_preserved` (proof elided · prova elidida)

```lean
theorem reading_admissibility_is_preserved (x : Face) :
    RuleTruthContract.Admissible reading 1 (normalize x) ↔
      RuleTruthContract.Admissible reading 1 x := …
```

**theorem** `TGLExt.RuleSatisfactionFace.inscribe_eq_due_iff` (proof elided · prova elidida)

```lean
theorem inscribe_eq_due_iff (x : Face) :
    inscribe x = dueObject ↔ reading x = 1 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.normalized_satisfies_iff` (proof elided · prova elidida)

```lean
theorem normalized_satisfies_iff (x : Face) :
    Satisfies (normalize x) ↔ reading x = 1 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.normalize_after_evolve` (proof elided · prova elidida)

```lean
theorem normalize_after_evolve (f : ℝ) (x : Face) :
    normalize (evolve f x) = normalize x := …
```

**theorem** `TGLExt.RuleSatisfactionFace.evolve_after_normalize` (proof elided · prova elidida)

```lean
theorem evolve_after_normalize (f : ℝ) (x : Face) :
    evolve f (normalize x) = normalize x := …
```

**theorem** `TGLExt.RuleSatisfactionFace.evolution_normalization_commute` (proof elided · prova elidida)

> A genuine commuting square of the model; no homonym supplies this equality.

```lean
theorem evolution_normalization_commute (f : ℝ) :
    Function.Commute (evolve f) normalize := …
```

**theorem** `TGLExt.RuleSatisfactionFace.evolve_iterate_eq_trajectory` (proof elided · prova elidida)

```lean
theorem evolve_iterate_eq_trajectory (f : ℝ) (n : ℕ) (x : Face) :
    (evolve f)^[n] x = trajectory f n x := …
```

**theorem** `TGLExt.RuleSatisfactionFace.normalize_trajectory` (proof elided · prova elidida)

```lean
theorem normalize_trajectory (f : ℝ) (n : ℕ) (x : Face) :
    normalize (trajectory f n x) = normalize x := …
```

**theorem** `TGLExt.RuleSatisfactionFace.trajectory_tends_to_inscription` (proof elided · prova elidida)

```lean
theorem trajectory_tends_to_inscription (f : ℝ) (h0 : 0 ≤ f) (h1 : f < 1)
    (x : Face) :
    Tendsto (fun n : ℕ => trajectory f n x) atTop (𝓝 (normalize x)) := …
```

**theorem** `TGLExt.RuleSatisfactionFace.decay_strictly_interior` (proof elided · prova elidida)

```lean
theorem decay_strictly_interior : 0 < decay ∧ decay < 1 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.decay_tetelestai_balance` (proof elided · prova elidida)

> The scalar balance is conditional arithmetic; it is not an energy measurement.

```lean
theorem decay_tetelestai_balance :
    0 < decay ∧ 0 < 1 - decay ∧ decay + (1 - decay) = 1 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.concrete_trajectory_converges` (proof elided · prova elidida)

```lean
theorem concrete_trajectory_converges :
    Tendsto (fun n : ℕ => trajectory decay n initial) atTop (𝓝 target) := …
```

**theorem** `TGLExt.RuleSatisfactionFace.normalized_operation_satisfies` (proof elided · prova elidida)

```lean
theorem normalized_operation_satisfies (n : ℕ) :
    Satisfies (normalize ((evolve decay)^[n] initial)) := …
```

**theorem** `TGLExt.RuleSatisfactionFace.typed_operation_satisfies` (proof elided · prova elidida)

```lean
theorem typed_operation_satisfies (n : ℕ) :
    inscribe ((evolve decay)^[n] initial) = dueObject := …
```

**theorem** `TGLExt.RuleSatisfactionFace.target_is_nonzero` (proof elided · prova elidida)

```lean
theorem target_is_nonzero : target ≠ (0 : Face) := …
```

**theorem** `TGLExt.RuleSatisfactionFace.normalization_is_effective` (proof elided · prova elidida)

```lean
theorem normalization_is_effective : normalize initial ≠ initial := …
```

**theorem** `TGLExt.RuleSatisfactionFace.evolution_is_effective` (proof elided · prova elidida)

```lean
theorem evolution_is_effective : evolve decay initial ≠ initial := …
```

**theorem** `TGLExt.RuleSatisfactionFace.finite_raw_trajectory_does_not_satisfy` (proof elided · prova elidida)

> At no finite time is the raw trajectory certified as the literal target.

```lean
theorem finite_raw_trajectory_does_not_satisfy (n : ℕ) :
    ¬ Satisfies (trajectory decay n initial) := …
```

**theorem** `TGLExt.RuleSatisfactionFace.wrong_output_rejected` (proof elided · prova elidida)

```lean
theorem wrong_output_rejected : ¬ Satisfies (normalize (0, 1)) := …
```

**theorem** `TGLExt.RuleSatisfactionFace.the_concrete_contract_is_inhabited_and_discriminating` (proof elided · prova elidida)

> Unrestricted normalization is not enough: an accepted and a rejected input.

```lean
theorem the_concrete_contract_is_inhabited_and_discriminating :
    (∃ x : Face, Satisfies (normalize x)) ∧
    (∃ x : Face, ¬ Satisfies (normalize x)) ∧ target ≠ 0 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.the_rule_does_not_guarantee_every_operation` (proof elided · prova elidida)

> A strict mismatch remains possible while the comparison rule is unchanged.

```lean
theorem the_rule_does_not_guarantee_every_operation :
    (∃ op : Face → Face, ∀ x, Satisfies (op x)) ∧
    (∃ op : Face → Face, ∀ x, ¬ Satisfies (op x)) := …
```

**def** `TGLExt.RuleSatisfactionFace.leftFace`

```lean
def leftFace : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, 0]
```

**def** `TGLExt.RuleSatisfactionFace.rightFace`

```lean
def rightFace : Matrix (Fin 2) (Fin 2) ℂ := !![0, 0; 0, 1]
```

**def** `TGLExt.RuleSatisfactionFace.complexCoordinates`

```lean
def complexCoordinates (x : Face) : Fin 2 → ℂ := ![(x.1 : ℂ), (x.2 : ℂ)]
```

**theorem** `TGLExt.RuleSatisfactionFace.normalization_is_left_face` (proof elided · prova elidida)

> The projection used above is explicitly linked to the two-face matrix;
>     this is a typed bridge, rather than matching two names.

```lean
theorem normalization_is_left_face (x : Face) :
    leftFace.mulVec (complexCoordinates x) = complexCoordinates (normalize x) := …
```

**theorem** `TGLExt.RuleSatisfactionFace.concrete_faces_split` (proof elided · prova elidida)

```lean
theorem concrete_faces_split : leftFace + rightFace = 1 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.concrete_faces_orthogonal` (proof elided · prova elidida)

```lean
theorem concrete_faces_orthogonal : leftFace * rightFace = 0 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.left_face_idempotent` (proof elided · prova elidida)

```lean
theorem left_face_idempotent : leftFace * leftFace = leftFace := …
```

**theorem** `TGLExt.RuleSatisfactionFace.both_concrete_faces_nonzero` (proof elided · prova elidida)

```lean
theorem both_concrete_faces_nonzero : leftFace ≠ 0 ∧ rightFace ≠ 0 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.nonminimal_split_applies_to_this_reading` (proof elided · prova elidida)

```lean
theorem nonminimal_split_applies_to_this_reading :
    leftFace * 1 = leftFace ∧ leftFace ≠ 1 ∧ leftFace ≠ 0 ∧ rightFace ≠ 0 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.reuse_nontrivial_two_faces` (proof elided · prova elidida)

> No new minimality theorem is inferred from a zero subprojection. Both faces
>     are explicitly nonzero in the existing finite witness.

```lean
theorem reuse_nontrivial_two_faces :
    ∃ e f g : Matrix (Fin 2) (Fin 2) ℂ,
      f + g = e ∧ f * g = 0 ∧ f * f = f ∧ g * g = g ∧
      f ≠ 0 ∧ g ≠ 0 ∧ f ≠ e := …
```

**theorem** `TGLExt.RuleSatisfactionFace.reuse_rule_independent_of_ledger` (proof elided · prova elidida)

> Documentary bridge to the existing ledger: this is the same definitional
>     independence already stated in that module, not an extra physical result.

```lean
theorem reuse_rule_independent_of_ledger
    (L L' : TGLExt.TheLedgerOfCharges.Ledger)
    (a : ℝ) (h0 : 0 < a) (h1 : a < Real.exp (-(1 / 2))) :
    TGLExt.TheLedgerOfCharges.ruleGiven L a h0 h1 =
      TGLExt.TheLedgerOfCharges.ruleGiven L' a h0 h1 := …
```

**theorem** `TGLExt.RuleSatisfactionFace.the_rule_and_the_figure_of_truth` (proof elided · prova elidida)

> Main concrete result: an actual nonzero target, a nontrivial operation,
>     convergence, exact normalized satisfaction, and rejection of premature raw
>     satisfaction. These conclusions have different types and are not conflated.

```lean
theorem the_rule_and_the_figure_of_truth :
    target ≠ 0 ∧ normalize initial ≠ initial ∧ evolve decay initial ≠ initial ∧
    (∀ n : ℕ, inscribe ((evolve decay)^[n] initial) = dueObject) ∧
    Tendsto (fun n : ℕ => trajectory decay n initial) atTop (𝓝 target) ∧
    (∀ n : ℕ, ¬ Satisfies (trajectory decay n initial)) := …
```

### `TGLExt.TheRuleInTheContinuousMotor` · v393 · 60 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheRuleInTheContinuousMotor.lean)

> # The rule in the existing continuous motor (sandbox candidate)
>
> The operator's instruction, verbatim:
> "Agora ligamos tudo no motor contínuo e ele precisa rodar"
>
> [INPUT] A rule has a target fixed independently of its output. Admissibility is
> equality of the preserved inscription with that target. The ontology of rule,
> right and truth is not asserted as a physical theorem by this implementation.
>
> This module connects RuleTruthContract to the actual IALDJones.orbit and
> IALD.motor. The matrix example uses TGLExt.eD (diagonal pinching), with a
> proved equality E(X)=PXP+QXQ. It does NOT identify that map with the corner
> IALDJones.jonesReading e X=eXe. The vector motor and matrix flow are also not
> identified with each other: each gets its own typed satisfaction theorem.
>
> The rate is arbitrary and positive only where convergence is claimed.
> The experiment may instantiate it with beta computed at runtime; no physical
> beta identification is proved here. The immutable target in the concrete
> example is I/2; the off-diagonal initial perturbation is separate.
> At every finite time the raw off-diagonal part remains unless initially zero.
> Reading satisfaction therefore does not mean finite-time raw convergence.

**abbrev** `TGLExt.RuleContinuousMotor.Inscription`

```lean
abbrev Inscription (E : V →ₗ[ℂ] V) := {x : V // E x = x}
```

**def** `TGLExt.RuleContinuousMotor.inscribe`

```lean
def inscribe (E : V →ₗ[ℂ] V) (hE : ∀ x, E (E x) = E x) (x : V) :
    Inscription E := ⟨E x, hE x⟩
```

**theorem** `TGLExt.RuleContinuousMotor.inscription_reading_faithful` (proof elided · prova elidida)

```lean
theorem inscription_reading_faithful (E : V →ₗ[ℂ] V) :
    Function.Injective (fun x : Inscription E => E x.val) := …
```

**theorem** `TGLExt.RuleContinuousMotor.rule_on_inscriptions_is_equality` (proof elided · prova elidida)

```lean
theorem rule_on_inscriptions_is_equality (E : V →ₗ[ℂ] V)
    (target : Inscription E) (x : Inscription E) :
    Admissible (fun z : Inscription E => E z.val) target.val x ↔ x = target := …
```

**theorem** `TGLExt.RuleContinuousMotor.unique_sound_complete_rule` (proof elided · prova elidida)

```lean
theorem unique_sound_complete_rule (E : V →ₗ[ℂ] V)
    (target : Inscription E) (C : Inscription E → Prop)
    (hs : SoundRule (fun z : Inscription E => E z.val) target.val C)
    (hc : CompleteRule (fun z : Inscription E => E z.val) target.val C) :
    C = (fun z => z = target) := …
```

**theorem** `TGLExt.RuleContinuousMotor.flow_preserves_rule` (proof elided · prova elidida)

```lean
theorem flow_preserves_rule (E : V →ₗ[ℂ] V) (hE : ∀ x, E (E x) = E x)
    (target x : V) (rate frequency time : ℝ) :
    Admissible E target (orbit E rate frequency time x) ↔ Admissible E target x := …
```

**theorem** `TGLExt.RuleContinuousMotor.flow_inscription_is_stationary` (proof elided · prova elidida)

```lean
theorem flow_inscription_is_stationary (E : V →ₗ[ℂ] V)
    (hE : ∀ x, E (E x) = E x) (x : V) (rate frequency time : ℝ) :
    inscribe E hE (orbit E rate frequency time x) = inscribe E hE x := …
```

**theorem** `TGLExt.RuleContinuousMotor.flow_satisfies_fixed_target_iff` (proof elided · prova elidida)

```lean
theorem flow_satisfies_fixed_target_iff (E : V →ₗ[ℂ] V)
    (hE : ∀ x, E (E x) = E x) (target : Inscription E)
    (x : V) (rate frequency time : ℝ) :
    inscribe E hE (orbit E rate frequency time x) = target ↔ E x = target.val := …
```

**theorem** `TGLExt.RuleContinuousMotor.flow_semigroup` (proof elided · prova elidida)

```lean
theorem flow_semigroup (E : V →ₗ[ℂ] V) (hE : ∀ x, E (E x) = E x)
    (x : V) (rate frequency s t : ℝ) :
    orbit E rate frequency (s+t) x = orbit E rate frequency s (orbit E rate frequency t x) := …
```

**theorem** `TGLExt.RuleContinuousMotor.flow_starts_at_input` (proof elided · prova elidida)

```lean
theorem flow_starts_at_input (E : V →ₗ[ℂ] V) (x : V) (rate frequency : ℝ) :
    orbit E rate frequency 0 x = x := …
```

**theorem** `TGLExt.RuleContinuousMotor.flow_continuous` (proof elided · prova elidida)

```lean
theorem flow_continuous (E : V →ₗ[ℂ] V) (x : V) (rate frequency : ℝ) :
    Continuous (fun time : ℝ => orbit E rate frequency time x) := …
```

**theorem** `TGLExt.RuleContinuousMotor.flow_converges_to_inscription` (proof elided · prova elidida)

```lean
theorem flow_converges_to_inscription (E : V →ₗ[ℂ] V) (x : V)
    {rate : ℝ} (hRate : 0 < rate) (frequency : ℝ) :
    Tendsto (fun time => orbit E rate frequency time x) atTop (nhds (E x)) := …
```

**theorem** `TGLExt.RuleContinuousMotor.raw_finite_output_not_inscription` (proof elided · prova elidida)

```lean
theorem raw_finite_output_not_inscription (E : V →ₗ[ℂ] V) (x : V)
    (hx : x ≠ E x) (rate frequency time : ℝ) :
    orbit E rate frequency time x ≠ E x := …
```

**theorem** `TGLExt.RuleContinuousMotor.wrong_target_stays_rejected` (proof elided · prova elidida)

```lean
theorem wrong_target_stays_rejected (E : V →ₗ[ℂ] V)
    (hE : ∀ x, E (E x) = E x) (x target : V) (hWrong : E x ≠ target)
    (rate frequency time : ℝ) :
    ¬ Admissible E target (orbit E rate frequency time x) := …
```

**theorem** `TGLExt.RuleContinuousMotor.vector_motor_satisfies_iff` (proof elided · prova elidida)

> Exact satisfaction criterion for the existing vector motor, for an
> independently supplied target. No matrix pinching equality is asserted.

```lean
theorem vector_motor_satisfies_iff (a target ψ : H) (U : H →L[ℂ] H) (rate time : ℝ) :
    IALD.motor a U rate time ψ = target ↔ post a (U ψ) = target := …
```

**theorem** `TGLExt.RuleContinuousMotor.vector_motor_rule_ignores_rate_and_time` (proof elided · prova elidida)

```lean
theorem vector_motor_rule_ignores_rate_and_time (a target ψ : H)
    (U : H →L[ℂ] H) (r t r' t' : ℝ) :
    (IALD.motor a U r t ψ = target) ↔ (IALD.motor a U r' t' ψ = target) := …
```

**abbrev** `TGLExt.RuleContinuousMotor.Mat`

```lean
abbrev Mat := Matrix (Fin 2) (Fin 2) ℂ
```

**def** `TGLExt.RuleContinuousMotor.E`

```lean
def E : Mat →ₗ[ℂ] Mat := TGLExt.eD
```

**def** `TGLExt.RuleContinuousMotor.P`

```lean
def P : Mat := Matrix.diagonal ![1,0]
```

**def** `TGLExt.RuleContinuousMotor.Q`

```lean
def Q : Mat := Matrix.diagonal ![0,1]
```

**def** `TGLExt.RuleContinuousMotor.target`

```lean
def target : Mat := !![(1/2 : ℂ),0;0,(1/2 : ℂ)]
```

**def** `TGLExt.RuleContinuousMotor.initial`

```lean
def initial : Mat := !![(1/2 : ℂ),(1/4 : ℂ);(1/4 : ℂ),(1/2 : ℂ)]
```

**def** `TGLExt.RuleContinuousMotor.wrongInitial`

```lean
def wrongInitial : Mat := !![(3/4 : ℂ),(1/4 : ℂ);(1/4 : ℂ),(1/4 : ℂ)]
```

**theorem** `TGLExt.RuleContinuousMotor.E_idempotent` (proof elided · prova elidida)

```lean
theorem E_idempotent (x : Mat) : E (E x) = E x := …
```

**theorem** `TGLExt.RuleContinuousMotor.E_is_two_face_pinching` (proof elided · prova elidida)

```lean
theorem E_is_two_face_pinching (x : Mat) : E x = P*x*P + Q*x*Q := …
```

**theorem** `TGLExt.RuleContinuousMotor.target_is_fixed` (proof elided · prova elidida)

```lean
theorem target_is_fixed : E target = target := …
```

**theorem** `TGLExt.RuleContinuousMotor.initial_has_target_reading` (proof elided · prova elidida)

```lean
theorem initial_has_target_reading : E initial = target := …
```

**theorem** `TGLExt.RuleContinuousMotor.target_nonzero` (proof elided · prova elidida)

```lean
theorem target_nonzero : target ≠ 0 := …
```

**theorem** `TGLExt.RuleContinuousMotor.initial_not_fixed` (proof elided · prova elidida)

```lean
theorem initial_not_fixed : initial ≠ E initial := …
```

**theorem** `TGLExt.RuleContinuousMotor.wrong_initial_rejected` (proof elided · prova elidida)

```lean
theorem wrong_initial_rejected : E wrongInitial ≠ target := …
```

**def** `TGLExt.RuleContinuousMotor.due`

```lean
def due : Inscription E := ⟨target, target_is_fixed⟩
```

**theorem** `TGLExt.RuleContinuousMotor.matrix_flow_satisfies_declared_target` (proof elided · prova elidida)

```lean
theorem matrix_flow_satisfies_declared_target (rate time : ℝ) :
    inscribe E E_idempotent (orbit E rate 0 time initial) = due := …
```

**theorem** `TGLExt.RuleContinuousMotor.matrix_wrong_input_never_satisfies` (proof elided · prova elidida)

```lean
theorem matrix_wrong_input_never_satisfies (rate time : ℝ) :
    ¬ Admissible E target (orbit E rate 0 time wrongInitial) := …
```

**theorem** `TGLExt.RuleContinuousMotor.matrix_raw_finite_output_not_target` (proof elided · prova elidida)

```lean
theorem matrix_raw_finite_output_not_target (rate time : ℝ) :
    orbit E rate 0 time initial ≠ target := …
```

**theorem** `TGLExt.RuleContinuousMotor.matrix_flow_converges` (proof elided · prova elidida)

```lean
theorem matrix_flow_converges {rate : ℝ} (hRate : 0 < rate) :
    Tendsto (fun time => orbit E rate 0 time initial) atTop (nhds target) := …
```

**theorem** `TGLExt.RuleContinuousMotor.inhabited_and_discriminating` (proof elided · prova elidida)

```lean
theorem inhabited_and_discriminating (rate time : ℝ) :
    target ≠ 0 ∧
    Admissible E target (orbit E rate 0 time initial) ∧
    ¬ Admissible E target (orbit E rate 0 time wrongInitial) := …
```

**abbrev** `TGLExt.RuleContinuousMotor.Mat4`

```lean
abbrev Mat4 := Matrix (Fin 4) (Fin 4) ℂ
```

**def** `TGLExt.RuleContinuousMotor.E4`

```lean
def E4 : Mat4 →ₗ[ℂ] Mat4 where
  toFun x i j := if (i.val < 2 ↔ j.val < 2) then x i j else 0
  map_add' x y := by
    ext i j
    dsimp
    split_ifs <;> simp
  map_smul' c x := by
    ext i j
    dsimp
    split_ifs <;> simp
```

**def** `TGLExt.RuleContinuousMotor.P4`

```lean
def P4 : Mat4 := Matrix.diagonal (fun i => if i.val < 2 then 1 else 0)
```

**def** `TGLExt.RuleContinuousMotor.Q4`

```lean
def Q4 : Mat4 := Matrix.diagonal (fun i => if i.val < 2 then 0 else 1)
```

**def** `TGLExt.RuleContinuousMotor.target4`

```lean
def target4 : Mat4 :=
  !![(1/4:ℂ), -Complex.I/4, 0, 0;
     Complex.I/4, (1/4:ℂ), 0, 0;
     0, 0, (1/4:ℂ), Complex.I/4;
     0, 0, -Complex.I/4, (1/4:ℂ)]
```

**def** `TGLExt.RuleContinuousMotor.psi4`

```lean
def psi4 : Fin 4 → ℂ := ![(1/2:ℂ), Complex.I/2, (1/2:ℂ), -Complex.I/2]
```

**def** `TGLExt.RuleContinuousMotor.initial4`

```lean
def initial4 : Mat4 := fun i j => psi4 i * star (psi4 j)
```

**def** `TGLExt.RuleContinuousMotor.incompatibleTarget4`

```lean
def incompatibleTarget4 : Mat4 := (1/4:ℂ) • (1:Mat4)
```

**theorem** `TGLExt.RuleContinuousMotor.E4_idempotent` (proof elided · prova elidida)

```lean
theorem E4_idempotent (x : Mat4) : E4 (E4 x) = E4 x := …
```

**theorem** `TGLExt.RuleContinuousMotor.E4_is_consumer_pinching` (proof elided · prova elidida)

```lean
theorem E4_is_consumer_pinching (x : Mat4) : E4 x = P4*x*P4 + Q4*x*Q4 := …
```

**theorem** `TGLExt.RuleContinuousMotor.consumer_faces_sum_identity` (proof elided · prova elidida)

```lean
theorem consumer_faces_sum_identity : P4 + Q4 = (1:Mat4) := …
```

**theorem** `TGLExt.RuleContinuousMotor.target4_fixed` (proof elided · prova elidida)

```lean
theorem target4_fixed : E4 target4 = target4 := …
```

**theorem** `TGLExt.RuleContinuousMotor.initial4_has_preregistered_reading` (proof elided · prova elidida)

```lean
theorem initial4_has_preregistered_reading : E4 initial4 = target4 := …
```

**theorem** `TGLExt.RuleContinuousMotor.target4_nonzero` (proof elided · prova elidida)

```lean
theorem target4_nonzero : target4 ≠ 0 := …
```

**theorem** `TGLExt.RuleContinuousMotor.initial4_not_fixed` (proof elided · prova elidida)

```lean
theorem initial4_not_fixed : initial4 ≠ E4 initial4 := …
```

**theorem** `TGLExt.RuleContinuousMotor.incompatible_target4_differs` (proof elided · prova elidida)

```lean
theorem incompatible_target4_differs : target4 ≠ incompatibleTarget4 := …
```

**theorem** `TGLExt.RuleContinuousMotor.pinching_is_not_corner` (proof elided · prova elidida)

```lean
theorem pinching_is_not_corner : E4 target4 ≠ P4*target4*P4 := …
```

**theorem** `TGLExt.RuleContinuousMotor.actual_flow_formula` (proof elided · prova elidida)

```lean
theorem actual_flow_formula (x : Mat4) (rate time : ℝ) :
    orbit E4 rate 0 time x = E4 x + coeff rate time • (x-E4 x) := …
```

**theorem** `TGLExt.RuleContinuousMotor.actual_flow_rule` (proof elided · prova elidida)

```lean
theorem actual_flow_rule (rate time : ℝ) :
    Admissible E4 target4 (orbit E4 rate 0 time initial4) := …
```

**theorem** `TGLExt.RuleContinuousMotor.actual_flow_rejects_incompatible_target` (proof elided · prova elidida)

```lean
theorem actual_flow_rejects_incompatible_target (rate time : ℝ) :
    ¬ Admissible E4 incompatibleTarget4 (orbit E4 rate 0 time initial4) := …
```

**theorem** `TGLExt.RuleContinuousMotor.actual_flow_continuous` (proof elided · prova elidida)

```lean
theorem actual_flow_continuous (rate : ℝ) :
    Continuous (fun time : ℝ => orbit E4 rate 0 time initial4) := …
```

**theorem** `TGLExt.RuleContinuousMotor.actual_flow_semigroup` (proof elided · prova elidida)

```lean
theorem actual_flow_semigroup (rate s t : ℝ) :
    orbit E4 rate 0 (s+t) initial4 = orbit E4 rate 0 s (orbit E4 rate 0 t initial4) := …
```

**theorem** `TGLExt.RuleContinuousMotor.actual_flow_converges` (proof elided · prova elidida)

```lean
theorem actual_flow_converges {rate : ℝ} (hRate : 0 < rate) :
    Tendsto (fun time => orbit E4 rate 0 time initial4) atTop (nhds target4) := …
```

**theorem** `TGLExt.RuleContinuousMotor.actual_raw_finite_output_not_target` (proof elided · prova elidida)

```lean
theorem actual_raw_finite_output_not_target (rate time : ℝ) :
    orbit E4 rate 0 time initial4 ≠ target4 := …
```

### `TGLExt.TimeGravitonFlow` · v393 · 43 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TimeGravitonFlow.lean)

> # Continuous time and the graviton reading in the specified M2 model
>
> The two off-diagonal modes carry conjugate phases. The reading Eg is the
> two-block pinching, never the corner PXP. This is a constructed flow for the
> specified finite generator, not an inference of a unique interpolation from
> discrete samples. Time is recovered from a nonzero decaying mode or an explicit
> lift of its phase. A constant reading does not count elapsed time. Parameters
> and calibration to seconds have their own physical contracts.
>
> For positive rate the limit is Eg X. The fixed space contains both projectors;
> no unique pure attractor or finite-time arrival is asserted. Negative times
> occur in the algebraic group formula but are not claimed physical channels.

**theorem** `TGLExt.TimeGravitonFlow.Eg_blockPM` (proof elided · prova elidida)

```lean
@[simp] theorem Eg_blockPM (X : M2) : Eg (blockPM X) = 0 := …
```

**theorem** `TGLExt.TimeGravitonFlow.Eg_blockMP` (proof elided · prova elidida)

```lean
@[simp] theorem Eg_blockMP (X : M2) : Eg (blockMP X) = 0 := …
```

**theorem** `TGLExt.TimeGravitonFlow.blockPM_Eg` (proof elided · prova elidida)

```lean
@[simp] theorem blockPM_Eg (X : M2) : blockPM (Eg X) = 0 := …
```

**theorem** `TGLExt.TimeGravitonFlow.blockMP_Eg` (proof elided · prova elidida)

```lean
@[simp] theorem blockMP_Eg (X : M2) : blockMP (Eg X) = 0 := …
```

**theorem** `TGLExt.TimeGravitonFlow.blockPM_idem` (proof elided · prova elidida)

```lean
@[simp] theorem blockPM_idem (X : M2) : blockPM (blockPM X) = blockPM X := …
```

**theorem** `TGLExt.TimeGravitonFlow.blockMP_idem` (proof elided · prova elidida)

```lean
@[simp] theorem blockMP_idem (X : M2) : blockMP (blockMP X) = blockMP X := …
```

**theorem** `TGLExt.TimeGravitonFlow.blockPM_blockMP` (proof elided · prova elidida)

```lean
@[simp] theorem blockPM_blockMP (X : M2) : blockPM (blockMP X) = 0 := …
```

**theorem** `TGLExt.TimeGravitonFlow.blockMP_blockPM` (proof elided · prova elidida)

```lean
@[simp] theorem blockMP_blockPM (X : M2) : blockMP (blockPM X) = 0 := …
```

**def** `TGLExt.TimeGravitonFlow.flow`

```lean
def flow (rate omega time : ℝ) : M2 →ₗ[ℂ] M2 :=
  Eg + mode rate (2*omega) time • blockPM + mode rate (-2*omega) time • blockMP
```

**theorem** `TGLExt.TimeGravitonFlow.flow_apply` (proof elided · prova elidida)

```lean
theorem flow_apply (rate omega time : ℝ) (X : M2) :
    flow rate omega time X = Eg X + mode rate (2*omega) time • blockPM X +
      mode rate (-2*omega) time • blockMP X := …
```

**theorem** `TGLExt.TimeGravitonFlow.reading_flow` (proof elided · prova elidida)

```lean
@[simp] theorem reading_flow (rate omega time : ℝ) (X : M2) :
    Eg (flow rate omega time X) = Eg X := …
```

**theorem** `TGLExt.TimeGravitonFlow.blockPM_flow` (proof elided · prova elidida)

```lean
@[simp] theorem blockPM_flow (rate omega time : ℝ) (X : M2) :
    blockPM (flow rate omega time X) = mode rate (2*omega) time • blockPM X := …
```

**theorem** `TGLExt.TimeGravitonFlow.blockMP_flow` (proof elided · prova elidida)

```lean
@[simp] theorem blockMP_flow (rate omega time : ℝ) (X : M2) :
    blockMP (flow rate omega time X) = mode rate (-2*omega) time • blockMP X := …
```

**theorem** `TGLExt.TimeGravitonFlow.flow_zero` (proof elided · prova elidida)

```lean
theorem flow_zero (rate omega : ℝ) (X : M2) : flow rate omega 0 X = X := …
```

**theorem** `TGLExt.TimeGravitonFlow.flow_add` (proof elided · prova elidida)

```lean
theorem flow_add (rate omega s t : ℝ) (X : M2) :
    flow rate omega (s+t) X = flow rate omega s (flow rate omega t X) := …
```

**theorem** `TGLExt.TimeGravitonFlow.flow_reading` (proof elided · prova elidida)

```lean
theorem flow_reading (rate omega time : ℝ) (X : M2) :
    flow rate omega time (Eg X) = Eg X := …
```

**theorem** `TGLExt.TimeGravitonFlow.flow_continuous` (proof elided · prova elidida)

```lean
theorem flow_continuous (rate omega : ℝ) (X : M2) :
    Continuous (fun time : ℝ => flow rate omega time X) := …
```

**def** `TGLExt.TimeGravitonFlow.generator`

```lean
def generator (rate omega : ℝ) (X : M2) : M2 :=
  exponent rate (2*omega) • blockPM X + exponent rate (-2*omega) • blockMP X
```

**theorem** `TGLExt.TimeGravitonFlow.flow_hasDerivAt` (proof elided · prova elidida)

```lean
theorem flow_hasDerivAt (rate omega time : ℝ) (X : M2) :
    HasDerivAt (fun s : ℝ => flow rate omega s X)
      (generator rate omega (flow rate omega time X)) time := …
```

**theorem** `TGLExt.TimeGravitonFlow.generator_at_zero` (proof elided · prova elidida)

```lean
theorem generator_at_zero (rate omega : ℝ) (X : M2) :
    HasDerivAt (fun s : ℝ => flow rate omega s X) (generator rate omega X) 0 := …
```

**theorem** `TGLExt.TimeGravitonFlow.hamiltonian_commutator_blocks` (proof elided · prova elidida)

```lean
theorem hamiltonian_commutator_blocks (V0 : ℝ) (X : M2) :
    Hg V0 * X - X * Hg V0 =
      (-2*(V0 : ℂ)) • blockPM X + (2*(V0 : ℂ)) • blockMP X := …
```

**theorem** `TGLExt.TimeGravitonFlow.generator_is_Hg_commutator` (proof elided · prova elidida)

```lean
theorem generator_is_Hg_commutator (rate V0 hbar : ℝ) (X : M2) :
    generator rate (V0/hbar) X =
      (-Complex.I/(hbar : ℂ)) • (Hg V0 * X - X * Hg V0) +
      (rate : ℂ) • (Eg X-X) := …
```

**theorem** `TGLExt.TimeGravitonFlow.generator_is_GKLS` (proof elided · prova elidida)

```lean
theorem generator_is_GKLS (rate V0 hbar : ℝ) (hr : 0 ≤ rate) (X : M2) :
    generator rate (V0/hbar) X =
      (-Complex.I/(hbar : ℂ)) • (Hg V0 * X - X * Hg V0) +
      singleJump (Real.sqrt (2*rate)) X := …
```

**theorem** `TGLExt.TimeGravitonFlow.physical_flow_hasDerivAt` (proof elided · prova elidida)

```lean
theorem physical_flow_hasDerivAt (rate V0 hbar time : ℝ) (hr : 0 ≤ rate) (X : M2) :
    HasDerivAt (fun s : ℝ => flow rate (V0/hbar) s X)
      ((-Complex.I/(hbar : ℂ)) •
        (Hg V0 * flow rate (V0/hbar) time X - flow rate (V0/hbar) time X * Hg V0) +
       singleJump (Real.sqrt (2*rate)) (flow rate (V0/hbar) time X)) time := …
```

**theorem** `TGLExt.TimeGravitonFlow.flow_tendsto_reading` (proof elided · prova elidida)

```lean
theorem flow_tendsto_reading (rate omega : ℝ) (hr : 0 < rate) (X : M2) :
    Tendsto (fun time : ℝ => flow rate omega time X) atTop (nhds (Eg X)) := …
```

**theorem** `TGLExt.TimeGravitonFlow.flow_fixed_iff_reading` (proof elided · prova elidida)

```lean
theorem flow_fixed_iff_reading (rate omega : ℝ) (hr : 0 < rate) (X : M2) :
    (∀ time : ℝ, flow rate omega time X = X) ↔ Eg X = X := …
```

**theorem** `TGLExt.TimeGravitonFlow.rootPlus_mode` (proof elided · prova elidida)

```lean
theorem rootPlus_mode (rate omega time : ℝ) :
    flow rate omega time rootPlus = mode rate (2*omega) time • rootPlus := …
```

**theorem** `TGLExt.TimeGravitonFlow.rootMinus_mode` (proof elided · prova elidida)

```lean
theorem rootMinus_mode (rate omega time : ℝ) :
    flow rate omega time rootMinus = mode rate (-2*omega) time • rootMinus := …
```

**theorem** `TGLExt.TimeGravitonFlow.rootPlus_entry` (proof elided · prova elidida)

```lean
theorem rootPlus_entry (rate omega time : ℝ) :
    flow rate omega time rootPlus 0 0 = mode rate (2*omega) time := …
```

**theorem** `TGLExt.TimeGravitonFlow.rootPlus_observed_clock` (proof elided · prova elidida)

```lean
theorem rootPlus_observed_clock (rate omega time : ℝ) (hr : rate ≠ 0) :
    -Real.log ‖flow rate omega time rootPlus 0 0‖ / rate = time := …
```

**theorem** `TGLExt.TimeGravitonFlow.rootPlus_not_zero_at_finite_time` (proof elided · prova elidida)

```lean
theorem rootPlus_not_zero_at_finite_time (rate omega time : ℝ) :
    flow rate omega time rootPlus ≠ 0 := …
```

**def** `TGLExt.TimeGravitonFlow.coherence`

```lean
def coherence (X : M2) : ℂ := blockPM X 0 0
```

**theorem** `TGLExt.TimeGravitonFlow.coherence_flow` (proof elided · prova elidida)

```lean
theorem coherence_flow (rate omega time : ℝ) (X : M2) :
    coherence (flow rate omega time X) = mode rate (2*omega) time * coherence X := …
```

**theorem** `TGLExt.TimeGravitonFlow.coherence_ratio` (proof elided · prova elidida)

```lean
theorem coherence_ratio (rate omega time : ℝ) (X : M2) (hx : coherence X ≠ 0) :
    coherence (flow rate omega time X) / coherence X = mode rate (2*omega) time := …
```

**theorem** `TGLExt.TimeGravitonFlow.coherence_clock` (proof elided · prova elidida)

```lean
theorem coherence_clock (rate omega time : ℝ) (hr : rate ≠ 0) (X : M2)
    (hx : coherence X ≠ 0) :
    -Real.log ‖coherence (flow rate omega time X) / coherence X‖ / rate = time := …
```

**theorem** `TGLExt.TimeGravitonFlow.transported_coherence` (proof elided · prova elidida)

```lean
theorem transported_coherence : coherence transportedRho = Complex.I/4 := …
```

**theorem** `TGLExt.TimeGravitonFlow.transported_clock` (proof elided · prova elidida)

```lean
theorem transported_clock (rate omega time : ℝ) (hr : rate ≠ 0) :
    -Real.log ‖coherence (flow rate omega time transportedRho) /
      coherence transportedRho‖ / rate = time := …
```

**theorem** `TGLExt.TimeGravitonFlow.fixed_projectors` (proof elided · prova elidida)

```lean
theorem fixed_projectors (rate omega time : ℝ) :
    flow rate omega time projPlus = projPlus ∧ flow rate omega time projMinus = projMinus := …
```

**theorem** `TGLExt.TimeGravitonFlow.transported_limit` (proof elided · prova elidida)

```lean
theorem transported_limit (rate omega : ℝ) (hr : 0 < rate) :
    Tendsto (fun t : ℝ => flow rate omega t transportedRho) atTop
      (nhds ((1/2 : ℂ) • (1:M2))) := …
```

**theorem** `TGLExt.TimeGravitonFlow.rule_preserved` (proof elided · prova elidida)

```lean
theorem rule_preserved (target X : M2) (rate omega time : ℝ) :
    Admissible Eg target (flow rate omega time X) ↔ Admissible Eg target X := …
```

**theorem** `TGLExt.TimeGravitonFlow.inscription_stationary` (proof elided · prova elidida)

```lean
theorem inscription_stationary (X : M2) (rate omega time : ℝ) :
    RuleContinuousMotor.inscribe Eg Eg_idem (flow rate omega time X) =
      RuleContinuousMotor.inscribe Eg Eg_idem X := …
```

**theorem** `TGLExt.TimeGravitonFlow.rule_is_equality_on_inscriptions` (proof elided · prova elidida)

```lean
theorem rule_is_equality_on_inscriptions
    (target X : RuleContinuousMotor.Inscription Eg) :
    Admissible (fun z : RuleContinuousMotor.Inscription Eg => Eg z.val) target.val X ↔ X=target := …
```

**theorem** `TGLExt.TimeGravitonFlow.wrong_reading_rejected` (proof elided · prova elidida)

```lean
theorem wrong_reading_rejected (target X : M2) (rate omega time : ℝ)
    (h : Eg X ≠ target) : ¬ Admissible Eg target (flow rate omega time X) := …
```

### `TGLExt.TimeGravitonKraus` · v393 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TimeGravitonKraus.lean)

> Explicit finite Kraus witness for nonnegative rates and times.
> The certificate consists of the action as a Kraus sum and sum K* K = I.
> These are exact matrix equalities, not a sampled Choi test.

**def** `TGLExt.TimeGravitonFlow.phase`

```lean
def phase (theta : ℝ) : ℂ := Complex.exp ((theta : ℂ)*Complex.I)
```

**theorem** `TGLExt.TimeGravitonFlow.phase_star` (proof elided · prova elidida)

```lean
theorem phase_star (theta : ℝ) : star (phase theta) = phase (-theta) := …
```

**theorem** `TGLExt.TimeGravitonFlow.phase_mul` (proof elided · prova elidida)

```lean
theorem phase_mul (theta phi : ℝ) : phase theta * phase phi = phase (theta+phi) := …
```

**theorem** `TGLExt.TimeGravitonFlow.phase_zero` (proof elided · prova elidida)

```lean
@[simp] theorem phase_zero : phase 0 = 1 := …
```

**def** `TGLExt.TimeGravitonFlow.unitary`

```lean
def unitary (theta : ℝ) : M2 := phase theta • projPlus + phase (-theta) • projMinus
```

**theorem** `TGLExt.TimeGravitonFlow.unitary_eq_angFamily` (proof elided · prova elidida)

```lean
theorem unitary_eq_angFamily (theta : ℝ) : unitary theta = angFamily theta := …
```

**theorem** `TGLExt.TimeGravitonFlow.unitary_star` (proof elided · prova elidida)

```lean
theorem unitary_star (theta : ℝ) : star (unitary theta) = unitary (-theta) := …
```

**theorem** `TGLExt.TimeGravitonFlow.unitary_normalization` (proof elided · prova elidida)

```lean
theorem unitary_normalization (theta : ℝ) : star (unitary theta)*unitary theta = 1 := …
```

**theorem** `TGLExt.TimeGravitonFlow.unitary_action` (proof elided · prova elidida)

```lean
theorem unitary_action (theta : ℝ) (X : M2) :
    unitary theta * X * star (unitary theta) =
      Eg X + phase (2*theta) • blockPM X + phase (-2*theta) • blockMP X := …
```

**theorem** `TGLExt.TimeGravitonFlow.mode_decay_phase` (proof elided · prova elidida)

```lean
theorem mode_decay_phase (rate frequency time : ℝ) :
    mode rate frequency time = (Real.exp (-(rate*time)) : ℂ) * phase (frequency*time) := …
```

**def** `TGLExt.TimeGravitonFlow.decay`

```lean
def decay (rate time : ℝ) : ℝ := Real.exp (-(rate*time))
```

**theorem** `TGLExt.TimeGravitonFlow.flow_convex_unitary_pinching` (proof elided · prova elidida)

```lean
theorem flow_convex_unitary_pinching (rate omega time : ℝ) (X : M2) :
    flow rate omega time X = (decay rate time : ℂ) •
      (unitary (omega*time)*X*star (unitary (omega*time))) +
      (1-(decay rate time : ℂ)) • Eg X := …
```

**theorem** `TGLExt.TimeGravitonFlow.decay_range` (proof elided · prova elidida)

```lean
theorem decay_range (rate time : ℝ) (hr : 0 ≤ rate) (ht : 0 ≤ time) :
    0 ≤ decay rate time ∧ decay rate time ≤ 1 := …
```

**def** `TGLExt.TimeGravitonFlow.kraus0`

```lean
def kraus0 (rate omega time : ℝ) : M2 :=
  (Real.sqrt (decay rate time) : ℂ) • unitary (omega*time)
```

**def** `TGLExt.TimeGravitonFlow.kraus1`

```lean
def kraus1 (rate time : ℝ) : M2 :=
  (Real.sqrt (1-decay rate time) : ℂ) • projPlus
```

**def** `TGLExt.TimeGravitonFlow.kraus2`

```lean
def kraus2 (rate time : ℝ) : M2 :=
  (Real.sqrt (1-decay rate time) : ℂ) • projMinus
```

**theorem** `TGLExt.TimeGravitonFlow.sqrt_sandwich` (proof elided · prova elidida)

```lean
theorem sqrt_sandwich (a : ℝ) (ha : 0 ≤ a) (K X : M2) :
    ((Real.sqrt a : ℂ) • K)*X*star ((Real.sqrt a : ℂ) • K) =
      (a : ℂ) • (K*X*star K) := …
```

**theorem** `TGLExt.TimeGravitonFlow.sqrt_normalization` (proof elided · prova elidida)

```lean
theorem sqrt_normalization (a : ℝ) (ha : 0 ≤ a) (K : M2) :
    star ((Real.sqrt a : ℂ) • K)*((Real.sqrt a : ℂ) • K) =
      (a : ℂ) • (star K*K) := …
```

**theorem** `TGLExt.TimeGravitonFlow.flow_kraus` (proof elided · prova elidida)

```lean
theorem flow_kraus (rate omega time : ℝ) (hr : 0 ≤ rate) (ht : 0 ≤ time) (X : M2) :
    flow rate omega time X =
      kraus0 rate omega time * X * star (kraus0 rate omega time) +
      kraus1 rate time * X * star (kraus1 rate time) +
      kraus2 rate time * X * star (kraus2 rate time) := …
```

**theorem** `TGLExt.TimeGravitonFlow.kraus_normalization` (proof elided · prova elidida)

```lean
theorem kraus_normalization (rate omega time : ℝ) (hr : 0 ≤ rate) (ht : 0 ≤ time) :
    star (kraus0 rate omega time)*kraus0 rate omega time +
      star (kraus1 rate time)*kraus1 rate time +
      star (kraus2 rate time)*kraus2 rate time = 1 := …
```

### `TGLExt.TimeGravitonMatrix` · v393 · 62 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TimeGravitonMatrix.lean)

> # Candidata v394: ponte matricial da fonte ao setor de helicidade
> [DERIVED/REAL apos build] Calculo exato no M2 concreto do kernel. A porta C e
> star(IALDGraviton.phaseGate). O Hamiltoniano Hlig=-V0 sigma_x e transportado,
> nao suposto igual ao gerador. Eg e pinching de DOIS blocos; nao e a compressao
> PXP, nem o consumidor M4. As identificacoes fisicas dos parametros e unidades
> permanecem contratos proprios. Nao se afirma atrator universal unico, rede
> continua global, propagador avancado, observacao empirica ou mudanca de gate.

**abbrev** `TGLExt.TimeGravitonMatrix.M2`

```lean
abbrev M2 := Matrix (Fin 2) (Fin 2) ℂ
```

**def** `TGLExt.TimeGravitonMatrix.C`

```lean
def C : M2 := star IALDGraviton.phaseGate
```

**def** `TGLExt.TimeGravitonMatrix.sigmaY`

```lean
def sigmaY : M2 := !![0, -Complex.I; Complex.I, 0]
```

**def** `TGLExt.TimeGravitonMatrix.Px`

```lean
def Px : M2 := (1/2 : ℂ) • (1+hCrossC)
```

**def** `TGLExt.TimeGravitonMatrix.PxMinus`

```lean
def PxMinus : M2 := (1/2 : ℂ) • (1-hCrossC)
```

**def** `TGLExt.TimeGravitonMatrix.Hlig`

```lean
def Hlig (V0 : ℝ) : M2 := (-(V0 : ℂ)) • hCrossC
```

**def** `TGLExt.TimeGravitonMatrix.Hg`

```lean
def Hg (V0 : ℝ) : M2 := C * Hlig V0 * star C
```

**def** `TGLExt.TimeGravitonMatrix.omega`

```lean
def omega (V0 hbar : ℝ) : ℝ := V0/hbar
```

**def** `TGLExt.TimeGravitonMatrix.Eg`

```lean
def Eg : M2 →ₗ[ℂ] M2 where
  toFun X := projPlus * X * projPlus + projMinus * X * projMinus
  map_add' X Y := by simp only [mul_add, add_mul]; noncomm_ring
  map_smul' c X := by simp only [mul_smul_comm, smul_mul_assoc, smul_add, RingHom.id_apply]
```

**def** `TGLExt.TimeGravitonMatrix.blockPM`

```lean
def blockPM : M2 →ₗ[ℂ] M2 where
  toFun X := projPlus * X * projMinus
  map_add' X Y := by simp only [mul_add, add_mul]
  map_smul' c X := by simp only [mul_smul_comm, smul_mul_assoc, RingHom.id_apply]
```

**def** `TGLExt.TimeGravitonMatrix.blockMP`

```lean
def blockMP : M2 →ₗ[ℂ] M2 where
  toFun X := projMinus * X * projPlus
  map_add' X Y := by simp only [mul_add, add_mul]
  map_smul' c X := by simp only [mul_smul_comm, smul_mul_assoc, RingHom.id_apply]
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_apply` (proof elided · prova elidida)

```lean
theorem Eg_apply (X : M2) : Eg X = projPlus*X*projPlus + projMinus*X*projMinus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.blockPM_apply` (proof elided · prova elidida)

```lean
theorem blockPM_apply (X : M2) : blockPM X = projPlus*X*projMinus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.blockMP_apply` (proof elided · prova elidida)

```lean
theorem blockMP_apply (X : M2) : blockMP X = projMinus*X*projPlus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.C_entries` (proof elided · prova elidida)

```lean
theorem C_entries : C = !![1,0;0,Complex.I] := …
```

**theorem** `TGLExt.TimeGravitonMatrix.C_unitary` (proof elided · prova elidida)

```lean
theorem C_unitary : C * star C = 1 ∧ star C * C = 1 := …
```

**theorem** `TGLExt.TimeGravitonMatrix.C_sigmaX` (proof elided · prova elidida)

```lean
theorem C_sigmaX : C * hCrossC * star C = sigmaY := …
```

**theorem** `TGLExt.TimeGravitonMatrix.C_Px` (proof elided · prova elidida)

```lean
theorem C_Px : C * Px * star C = projPlus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.C_Hlig` (proof elided · prova elidida)

```lean
theorem C_Hlig (V0 : ℝ) : Hg V0 = (Complex.I * (V0 : ℂ)) • genK := …
```

**theorem** `TGLExt.TimeGravitonMatrix.hamiltonian_spectral` (proof elided · prova elidida)

```lean
theorem hamiltonian_spectral (V0 : ℝ) :
    Hg V0 = (-(V0 : ℂ)) • projPlus + (V0 : ℂ) • projMinus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.hamiltonian_selfadjoint` (proof elided · prova elidida)

```lean
theorem hamiltonian_selfadjoint (V0 : ℝ) : star (Hg V0) = Hg V0 := …
```

**theorem** `TGLExt.TimeGravitonMatrix.hamiltonian_generator` (proof elided · prova elidida)

```lean
theorem hamiltonian_generator (V0 hbar : ℝ) :
    (-Complex.I/(hbar : ℂ)) • Hg V0 = ((V0/hbar : ℝ) : ℂ) • genK := …
```

**theorem** `TGLExt.TimeGravitonMatrix.pm_orthogonal` (proof elided · prova elidida)

```lean
theorem pm_orthogonal : projMinus*projPlus = 0 := …
```

**theorem** `TGLExt.TimeGravitonMatrix.projMinus_star` (proof elided · prova elidida)

```lean
theorem projMinus_star : star projMinus = projMinus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_idem` (proof elided · prova elidida)

```lean
theorem Eg_idem (X : M2) : Eg (Eg X) = Eg X := …
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_projPlus` (proof elided · prova elidida)

```lean
theorem Eg_projPlus : Eg projPlus = projPlus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_projMinus` (proof elided · prova elidida)

```lean
theorem Eg_projMinus : Eg projMinus = projMinus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_rootPlus` (proof elided · prova elidida)

```lean
theorem Eg_rootPlus : Eg rootPlus = 0 := …
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_rootMinus` (proof elided · prova elidida)

```lean
theorem Eg_rootMinus : Eg rootMinus = 0 := …
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_one` (proof elided · prova elidida)

```lean
theorem Eg_one : Eg 1 = 1 := …
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_trace` (proof elided · prova elidida)

```lean
theorem Eg_trace (X : M2) : Matrix.trace (Eg X) = Matrix.trace X := …
```

**theorem** `TGLExt.TimeGravitonMatrix.four_blocks` (proof elided · prova elidida)

```lean
theorem four_blocks (X : M2) : Eg X + blockPM X + blockMP X = X := …
```

**theorem** `TGLExt.TimeGravitonMatrix.blockPM_rootPlus` (proof elided · prova elidida)

```lean
theorem blockPM_rootPlus : blockPM rootPlus = rootPlus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.blockMP_rootPlus` (proof elided · prova elidida)

```lean
theorem blockMP_rootPlus : blockMP rootPlus = 0 := …
```

**theorem** `TGLExt.TimeGravitonMatrix.blockPM_rootMinus` (proof elided · prova elidida)

```lean
theorem blockPM_rootMinus : blockPM rootMinus = 0 := …
```

**theorem** `TGLExt.TimeGravitonMatrix.blockMP_rootMinus` (proof elided · prova elidida)

```lean
theorem blockMP_rootMinus : blockMP rootMinus = rootMinus := …
```

**def** `TGLExt.TimeGravitonMatrix.sourceG`

```lean
def sourceG : Fin 2 → ℂ := ((Real.sqrt 2)⁻¹ : ℝ) • lightPlus
```

**def** `TGLExt.TimeGravitonMatrix.transportedG`

```lean
def transportedG : Fin 2 → ℂ := ((Real.sqrt 2)⁻¹ : ℝ) • (![1,-1] : Fin 2 → ℂ)
```

**def** `TGLExt.TimeGravitonMatrix.sourceRho`

```lean
def sourceRho : M2 := projPlus
```

**def** `TGLExt.TimeGravitonMatrix.transportedRho`

```lean
def transportedRho : M2 := C * sourceRho * star C
```

**theorem** `TGLExt.TimeGravitonMatrix.C_state` (proof elided · prova elidida)

```lean
theorem C_state : C.mulVec sourceG = transportedG := …
```

**theorem** `TGLExt.TimeGravitonMatrix.density_transport` (proof elided · prova elidida)

```lean
theorem density_transport : transportedRho = PxMinus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.transported_reading` (proof elided · prova elidida)

```lean
theorem transported_reading : Eg transportedRho = (1/2 : ℂ) • (1:M2) := …
```

**theorem** `TGLExt.TimeGravitonMatrix.parity_preserved` (proof elided · prova elidida)

```lean
theorem parity_preserved : C * hPlusC * star C = hPlusC := …
```

**theorem** `TGLExt.TimeGravitonMatrix.angFamily_star` (proof elided · prova elidida)

```lean
theorem angFamily_star (θ : ℝ) : star (angFamily θ) = (angFamily θ).transpose := …
```

**theorem** `TGLExt.TimeGravitonMatrix.rootPlus_phase` (proof elided · prova elidida)

```lean
theorem rootPlus_phase (θ : ℝ) :
    angFamily θ * rootPlus * star (angFamily θ) =
      Complex.exp ((2*θ : ℝ) * Complex.I) • rootPlus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.rootMinus_phase` (proof elided · prova elidida)

```lean
theorem rootMinus_phase (θ : ℝ) :
    angFamily θ * rootMinus * star (angFamily θ) =
      Complex.exp ((-2*θ : ℝ) * Complex.I) • rootMinus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.phase_frequency` (proof elided · prova elidida)

```lean
theorem phase_frequency (V0 hbar t : ℝ) :
    angFamily (omega V0 hbar*t) * rootPlus * star (angFamily (omega V0 hbar*t)) =
      Complex.exp ((2*(V0/hbar)*t : ℝ) * Complex.I) • rootPlus := …
```

**theorem** `TGLExt.TimeGravitonMatrix.concrete_nonzero_modes` (proof elided · prova elidida)

```lean
theorem concrete_nonzero_modes : rootPlus ≠ 0 ∧ projPlus ≠ projMinus := …
```

**def** `TGLExt.TimeGravitonMatrix.spectralBasis`

```lean
def spectralBasis : M2 := !![1,1;Complex.I,-Complex.I]
```

**def** `TGLExt.TimeGravitonMatrix.toSpectral`

```lean
def toSpectral (X : M2) : M2 := (1/2 : ℂ) • (star spectralBasis * X * spectralBasis)
```

**def** `TGLExt.TimeGravitonMatrix.fromSpectral`

```lean
def fromSpectral (X : M2) : M2 := (1/2 : ℂ) • (spectralBasis * X * star spectralBasis)
```

**theorem** `TGLExt.TimeGravitonMatrix.spectralBasis_normalization` (proof elided · prova elidida)

```lean
theorem spectralBasis_normalization :
    spectralBasis * star spectralBasis = (2 : ℂ) • (1:M2) ∧
    star spectralBasis * spectralBasis = (2 : ℂ) • (1:M2) := …
```

**theorem** `TGLExt.TimeGravitonMatrix.spectral_roundtrip` (proof elided · prova elidida)

```lean
theorem spectral_roundtrip (X : M2) : fromSpectral (toSpectral X) = X := …
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_as_diagExpect` (proof elided · prova elidida)

```lean
theorem Eg_as_diagExpect (X : M2) :
    Eg X = fromSpectral (TGLExt.diagExpect (toSpectral X)) := …
```

**theorem** `TGLExt.TimeGravitonMatrix.Eg_as_nameOp` (proof elided · prova elidida)

```lean
theorem Eg_as_nameOp (X : M2) :
    Eg X = fromSpectral (TGLExt.nameOp TGLExt.Posto.rhoStar (toSpectral X)) := …
```

**theorem** `TGLExt.TimeGravitonMatrix.sourceG_density` (proof elided · prova elidida)

```lean
theorem sourceG_density : Matrix.vecMulVec sourceG (star sourceG) = sourceRho := …
```

**def** `TGLExt.TimeGravitonMatrix.Hpos`

```lean
def Hpos (V0 : ℝ) : M2 := (V0 : ℂ) • 1 + Hg V0
```

**theorem** `TGLExt.TimeGravitonMatrix.Hpos_spectral` (proof elided · prova elidida)

```lean
theorem Hpos_spectral (V0 : ℝ) : Hpos V0 = (2*(V0 : ℂ)) • projMinus := …
```

**def** `TGLExt.TimeGravitonMatrix.singleJump`

```lean
def singleJump (a : ℝ) (X : M2) : M2 :=
  let L := (a : ℂ) • projMinus
  L * X * star L - (1/2 : ℂ) • (star L*L*X + X*star L*L)
```

**theorem** `TGLExt.TimeGravitonMatrix.singleJump_rate` (proof elided · prova elidida)

```lean
theorem singleJump_rate (a : ℝ) (X : M2) :
    singleJump a X = ((a : ℂ)^2/2) • (Eg X-X) := …
```

**theorem** `TGLExt.TimeGravitonMatrix.positive_parameters_inhabited` (proof elided · prova elidida)

```lean
theorem positive_parameters_inhabited : ∃ V0 hbar : ℝ, 0 < V0 ∧ 0 < hbar := …
```

### `TGLExt.TimeGravitonScalar` · v393 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TimeGravitonScalar.lean)

> Exact scalar factors for the finite v394 flow. Phase clocks use an explicit
> lift, not a single-valued inverse of a periodic angle. Rate and units remain
> parameters; positivity is required only for decay.

**def** `TGLExt.TimeGravitonFlow.exponent`

```lean
def exponent (rate frequency : ℝ) : ℂ := -(rate : ℂ) + (frequency : ℂ)*Complex.I
```

**def** `TGLExt.TimeGravitonFlow.mode`

```lean
def mode (rate frequency time : ℝ) : ℂ :=
  Complex.exp (exponent rate frequency * (time : ℂ))
```

**theorem** `TGLExt.TimeGravitonFlow.mode_eq_spin` (proof elided · prova elidida)

```lean
theorem mode_eq_spin (rate frequency time : ℝ) :
    mode rate frequency time = IALDJones.spin rate frequency time := …
```

**theorem** `TGLExt.TimeGravitonFlow.mode_zero` (proof elided · prova elidida)

```lean
theorem mode_zero (rate frequency : ℝ) : mode rate frequency 0 = 1 := …
```

**theorem** `TGLExt.TimeGravitonFlow.mode_add` (proof elided · prova elidida)

```lean
theorem mode_add (rate frequency s t : ℝ) :
    mode rate frequency (s+t) = mode rate frequency s * mode rate frequency t := …
```

**theorem** `TGLExt.TimeGravitonFlow.mode_ne_zero` (proof elided · prova elidida)

```lean
theorem mode_ne_zero (rate frequency time : ℝ) : mode rate frequency time ≠ 0 := …
```

**theorem** `TGLExt.TimeGravitonFlow.mode_norm` (proof elided · prova elidida)

```lean
theorem mode_norm (rate frequency time : ℝ) :
    ‖mode rate frequency time‖ = Real.exp (-(rate*time)) := …
```

**theorem** `TGLExt.TimeGravitonFlow.mode_continuous` (proof elided · prova elidida)

```lean
theorem mode_continuous (rate frequency : ℝ) : Continuous (mode rate frequency) := …
```

**theorem** `TGLExt.TimeGravitonFlow.mode_hasDerivAt` (proof elided · prova elidida)

```lean
theorem mode_hasDerivAt (rate frequency time : ℝ) :
    HasDerivAt (mode rate frequency)
      (exponent rate frequency * mode rate frequency time) time := …
```

**theorem** `TGLExt.TimeGravitonFlow.mode_tendsto_zero` (proof elided · prova elidida)

```lean
theorem mode_tendsto_zero (rate frequency : ℝ) (hr : 0 < rate) :
    Tendsto (mode rate frequency) atTop (nhds 0) := …
```

**theorem** `TGLExt.TimeGravitonFlow.module_clock` (proof elided · prova elidida)

```lean
theorem module_clock (rate frequency time : ℝ) (hr : rate ≠ 0) :
    -Real.log ‖mode rate frequency time‖ / rate = time := …
```

**def** `TGLExt.TimeGravitonFlow.liftedPhase`

```lean
def liftedPhase (frequency time : ℝ) : ℝ := frequency*time
```

**theorem** `TGLExt.TimeGravitonFlow.phase_clock` (proof elided · prova elidida)

```lean
theorem phase_clock (omega s t : ℝ) (hω : omega ≠ 0) :
    (liftedPhase (2*omega) t - liftedPhase (2*omega) s)/(2*omega) = t-s := …
```

**theorem** `TGLExt.TimeGravitonFlow.module_elapsed_clock` (proof elided · prova elidida)

```lean
theorem module_elapsed_clock (rate frequency s t : ℝ) (hr : rate ≠ 0) :
    -Real.log ‖mode rate frequency (t-s)‖ / rate = t-s := …
```

**theorem** `TGLExt.TimeGravitonFlow.phase_frequency_identified` (proof elided · prova elidida)

```lean
theorem phase_frequency_identified (a b : ℝ) (c : ℂ) (hc : c ≠ 0)
    (h : ∀ s : ℝ, Complex.exp ((s : ℂ)*Complex.I*(a : ℂ))*c =
      Complex.exp ((s : ℂ)*Complex.I*(b : ℂ))*c) : a = b := …
```


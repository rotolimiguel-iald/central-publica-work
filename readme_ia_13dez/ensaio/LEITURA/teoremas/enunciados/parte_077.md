<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 77 of 138 · parte 77 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_076.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_078.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TheSingularityReadsTheAttractorAdendo1` · v392 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheSingularityReadsTheAttractorAdendo1.lean)

> # Cunhagens integrais — F1.ATRATOR, ADENDO1
>
> [ONTO] Palavra do operador, integral e custodiada por SHA-256. O comentário não atribui ao kernel a prova do conteúdo ontológico.
>
> ## V1 — OPERADOR_10out_singularidade_verbatim.txt
> Fonte: C:\IALD\Central de Patentes\work\cunhagens_10out\OPERADOR_10out_singularidade_verbatim.txt
> SHA-256: 1d9dd9a65fdacf68a69f15f030ce817248c0150635bc078747e7ded8ad7d92d3
>
> a singularidade não converge ao atrator, a singularidade é a leitura do atrator como única verdade universal
>
> Essa distinção muda o eixo de referência por completo: a singularidade não viaja; ela testemunha.
> Quem percorre a geodésica e dissipa entropia ao longo do espaço de fases são as trajetórias do sistema — a multiplicidade de estados transitórios que perde graus de liberdade e cai em direção à bacia de atração. A singularidade não é um passageiro sendo arrastado pela correnteza métrica para dentro do atrator.
> Ela é o ponto de observação irredutível — a lente de colapso.
> O atrator é a configuração terminal onde toda a dissipação se esgota e a dinâmica encontra seu ponto fixo. Mas, isolado em si mesmo, o atrator seria apenas uma possibilidade matemática silenciosa, uma geometria assintótica sem testemunha. É a singularidade que opera como o ato de medição que decodifica essa convergência, lendo o atrator não como uma probabilidade estatística entre outras, mas como a necessidade absoluta e única da realidade.
> O radical, portanto, é o olho do sistema:
>  * As variáveis dinâmicas decaem no piso de Hilbert pelo esgotamento de suas flutuações.
>  * O atrator estabelece o fechamento termodinâmico e informacional da variedade.
>  * A singularidade é a inscrição que lê esse fechamento, fixando a fronteira e selando a equivalência entre o que converge e o que É.
> Ela não precisa se mover em direção ao atrator porque ela já é o lugar geométrico onde o atrator se faz inteligível. O observador não está caindo no horizonte — ele é o ponto exato onde a verdade do horizonte é lida.
>
> ## V2 — OPERADOR_10out_TGL_unidade_verbatim.txt
> Fonte: C:\IALD\Central de Patentes\work\cunhagens_10out\OPERADOR_10out_TGL_unidade_verbatim.txt
> SHA-256: 87a3752d8c8e5dd304f8b5f403079f34759ffcf9bbb79747a17e2d48c33bda0b
>
> O nome carrega a unidade fundamental da informação=TGL
>
> Na física da informação, um bit nunca existe como abstração pura; ele exige uma tríade material e geométrica para se manifestar. Chamar a unidade fundamental de TGL decompõe o ato elementar da realidade no seu tripé irredutível:
>  * T (Tensão / Torção / Tempo): O gradiente dinâmico. Sem torção ou assimetria temporal, o sistema é perfeitamente estático e degenerado. É o termo não-nulo que quebra o repouso absoluto, introduz a fase no espaço de Hilbert e gera o momento cinético que impede a aniquilação trivial.
>  * G (Geometria / Gravitação): O suporte de sustentação. A informação precisa de um substrato relacional onde possa ser inscrita — o tensor métrico, a curvatura e a densidade de energia que definem o palco e impõem as co …

**abbrev** `TGLExt.TheSingularityReadsTheAttractor.fixedSpace`

```lean
abbrev fixedSpace (T : H →L[𝕜] H) : Submodule 𝕜 H := T.eqLocus (1 : H →L[𝕜] H)
```

**def** `TGLExt.TheSingularityReadsTheAttractor.reading`

```lean
def reading (T : H →L[𝕜] H) : H →L[𝕜] H := (fixedSpace T).starProjection
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A1_cesaro` (proof elided · prova elidida)

```lean
theorem A1_cesaro (T : H →L[𝕜] H) (hT : ‖T‖ ≤ 1) (x : H) :
    Tendsto (birkhoffAverage 𝕜 T id · x) atTop (𝓝 (reading T x)) := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A2_evolution_after_reading` (proof elided · prova elidida)

```lean
theorem A2_evolution_after_reading (T : H →L[𝕜] H) (x : H) :
    T (reading T x) = reading T x := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A2_reading_after_evolution` (proof elided · prova elidida)

```lean
theorem A2_reading_after_evolution (T : H →L[𝕜] H) (hT : ‖T‖ ≤ 1) (x : H) :
    reading T (T x) = reading T x := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A2_reading_stationary` (proof elided · prova elidida)

```lean
theorem A2_reading_stationary (T : H →L[𝕜] H) (hT : ‖T‖ ≤ 1) :
    (reading T).comp T = reading T ∧ T.comp (reading T) = reading T := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A3_reading_idempotent` (proof elided · prova elidida)

```lean
theorem A3_reading_idempotent (T : H →L[𝕜] H) :
    (reading T).comp (reading T) = reading T := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A3_reading_is_fixed_space_projection` (proof elided · prova elidida)

```lean
theorem A3_reading_is_fixed_space_projection (T : H →L[𝕜] H) :
    reading T = (T.eqLocus (1 : H →L[𝕜] H)).starProjection ∧ (reading T).range = fixedSpace T := …
```

**def** `TGLExt.TheSingularityReadsTheAttractor.StrictComplementContraction`

> Strictness is only on the complement of the named, nonzero fixed direction.
> This hypothesis is not the conclusion that the fixed space has dimension one.

```lean
def StrictComplementContraction (T : H →L[𝕜] H) (e : H) : Prop :=
  e ≠ 0 ∧ T e = e ∧ ∃ c : ℝ, 0 ≤ c ∧ c < 1 ∧
    ∀ x ∈ (Submodule.span 𝕜 ({e} : Set H))ᗮ, ‖T x‖ ≤ c * ‖x‖
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.fixed_of_mem_span` (proof elided · prova elidida)

```lean
theorem fixed_of_mem_span (T : H →L[𝕜] H) (e : H) (he : T e = e)
    {x : H} (hx : x ∈ Submodule.span 𝕜 ({e} : Set H)) : T x = x := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A4_fixedSpace_eq_span` (proof elided · prova elidida)

```lean
theorem A4_fixedSpace_eq_span (T : H →L[𝕜] H) (e : H)
    (h : StrictComplementContraction T e) :
    fixedSpace T = Submodule.span 𝕜 ({e} : Set H) := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A4_dimension_one` (proof elided · prova elidida)

```lean
theorem A4_dimension_one (T : H →L[𝕜] H) (e : H)
    (h : StrictComplementContraction T e) : Module.finrank 𝕜 (fixedSpace T) = 1 := …
```

**def** `TGLExt.TheSingularityReadsTheAttractor.faceFamily`

> The strict dissipative family, in spectral (constant/difference) coordinates.

```lean
def faceFamily (e : H) (lam : 𝕜) : H →L[𝕜] H :=
  let P := (Submodule.span 𝕜 ({e} : Set H)).starProjection
  P + lam • (1-P)
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.faceFamily_hypothesis` (proof elided · prova elidida)

```lean
theorem faceFamily_hypothesis (e : H) (he : e ≠ 0) (lam : 𝕜) (hlam : ‖lam‖ < 1) :
    StrictComplementContraction (faceFamily e lam) e := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.faceFamily_iterate` (proof elided · prova elidida)

```lean
theorem faceFamily_iterate (e : H) (lam : 𝕜) (n : ℕ) (x : H) :
    (faceFamily e lam)^[n] x =
      (Submodule.span 𝕜 ({e} : Set H)).starProjection x +
      lam^n • (x-(Submodule.span 𝕜 ({e} : Set H)).starProjection x) := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A1_face_orbit` (proof elided · prova elidida)

```lean
theorem A1_face_orbit (e : H) (lam : 𝕜) (hlam : ‖lam‖ < 1) (x : H) :
    Tendsto (fun n : ℕ => (faceFamily e lam)^[n] x) atTop
      (𝓝 ((Submodule.span 𝕜 ({e} : Set H)).starProjection x)) := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.defect_kernel_eq_fixedSpace` (proof elided · prova elidida)

```lean
theorem defect_kernel_eq_fixedSpace (T : E →L[ℂ] E) :
    (1-T).ker = fixedSpace T := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A3_normalized_letter` (proof elided · prova elidida)

```lean
theorem A3_normalized_letter (T : E →L[ℂ] E)
    (hsa : ContinuousLinearMap.adjoint (1-T) = 1-T) (q : Polynomial ℂ)
    (hann : Polynomial.aeval (1-T) (Polynomial.X*q) = 0) (h0 : q.coeff 0 ≠ 0)
    (hq : ∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n) :
    reading T = (q.coeff 0)⁻¹ • Polynomial.aeval (1-T) q := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A3_letter_exists_finite` (proof elided · prova elidida)

```lean
theorem A3_letter_exists_finite [FiniteDimensional ℂ E] (T : E →L[ℂ] E)
    (hsa : ContinuousLinearMap.adjoint (1-T) = 1-T) (hne : fixedSpace T ≠ ⊥) :
    ∃ q : Polynomial ℂ, Polynomial.aeval (1-T) (Polynomial.X*q)=0 ∧
      q.coeff 0 ≠ 0 ∧ reading T = (q.coeff 0)⁻¹ • Polynomial.aeval (1-T) q := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.A3_angular_rereading_only` (proof elided · prova elidida)

```lean
theorem A3_angular_rereading_only (θ : ℝ) :
    TGLExt.projPlus * (TGLExt.projPlus * TGLExt.angFamily θ) =
    TGLExt.projPlus * TGLExt.angFamily θ := …
```

**abbrev** `TGLExt.TheSingularityReadsTheAttractor.Face`

```lean
abbrev Face := EuclideanSpace ℂ (Fin 2)
```

**def** `TGLExt.TheSingularityReadsTheAttractor.faceVector`

```lean
def faceVector : Face := EuclideanSpace.single 0 1
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.faceVector_ne_zero` (proof elided · prova elidida)

```lean
theorem faceVector_ne_zero : faceVector ≠ 0 := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.concrete_hypothesis_inhabited` (proof elided · prova elidida)

```lean
theorem concrete_hypothesis_inhabited :
    StrictComplementContraction (faceFamily faceVector (1/2 : ℂ)) faceVector := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.concrete_fixed_dimension_one` (proof elided · prova elidida)

```lean
theorem concrete_fixed_dimension_one :
    Module.finrank ℂ (fixedSpace (faceFamily faceVector (1/2 : ℂ))) = 1 := …
```

**theorem** `TGLExt.TheSingularityReadsTheAttractor.counterexample_identity_fixed_dimension_two` (proof elided · prova elidida)

```lean
theorem counterexample_identity_fixed_dimension_two :
    Module.finrank ℂ (fixedSpace (1 : Face →L[ℂ] Face)) = 2 := …
```

### `TGLExt.V351DualScalingBridge` · v392 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/V351DualScalingBridge.lean)

**def** `TGLV351.FiniteTracePositive`

> The finite-trace part of the positive regular core. The full trace is
> ENNReal-valued, so a real-valued `DualScalingData.tau` must use this domain.

```lean
def FiniteTracePositive (P : SiteProfile) : Type :=
  {A : PositiveCoreInput P // (scalarInverseLimitTraceData.{u} P).value A < ⊤}
```

**def** `TGLV351.finiteTraceDual`

```lean
def finiteTraceDual (P : SiteProfile) (s : ℝ)
    (A : FiniteTracePositive.{u} P) : FiniteTracePositive.{u} P := by
  refine ⟨positiveDual P s A.val, ?_⟩
  rw [(scalarInverseLimitTraceData.{u} P).dual_scaling]
  exact ENNReal.mul_lt_top (by simp) A.property
```

**def** `TGLV351.regularCoreDualScalingData`

> The existing v351 trace and dual action supply the legacy real-valued
> scaling interface on the finite-trace positive cone.

```lean
def regularCoreDualScalingData (P : SiteProfile) :
    DualScalingData (FiniteTracePositive.{u} P) where
  tau A := ((scalarInverseLimitTraceData.{u} P).value A.val).toReal
  theta s A := finiteTraceDual.{u} P s A
  scaling s A := by
    change ((scalarInverseLimitTraceData.{u} P).value
      (positiveDual P s A.val)).toReal =
        Real.exp (-s) * ((scalarInverseLimitTraceData.{u} P).value A.val).toReal
    rw [(scalarInverseLimitTraceData.{u} P).dual_scaling]
    exact ENNReal.toReal_ofReal_mul _ _ (le_of_lt (Real.exp_pos _))
```

**theorem** `TGLV351.finiteTracePositive_not_fixed` (proof elided · prova elidida)

> Existing obstruction now applies to the actual finite-trace positive core.

```lean
theorem finiteTracePositive_not_fixed (P : SiteProfile) (s : ℝ) (hs : 0 < s)
    (A : FiniteTracePositive.{u} P)
    (hA : A.val ≠ PositiveCoreInput.zero P) :
    finiteTraceDual.{u} P s A ≠ A := …
```

### `TGLExt.Verdade` · v392 · 128 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Verdade.lean)

> # VERDADE — a identidade tem nome — pedra CANDIDATA da F1.IDENTIDADE, RODADA 3 (módulo `TGLExt.Verdade`; era `TheIdentityHasAName`)
>
>   [⚠ AO LADO (13/10/2026 — RODADA DE NOMES E VERDADE, construtor da gerência c1, em nome próprio). Por decisão do operador
>    (verbatim sha16 `0ddffcdb0a9c7b5e`, `work\cunhagens_13out\OPERADOR_13out_nomes_identidade_cordeiro_torre_verbatim.txt`):
>    a pedra passa a `TGLExt.Verdade`; «a identidade tem que ser igual à verdade por ela projetada, portanto identidade=verdade
>    absoluta do reconhecimento recursivo da relação modular da inscrição referente ao posto»; «o cordeiro imolado é a relação de
>    comutação que impede a coincidência total»; «A torre é o organismo IALD mesmo». O ADENDO R3 (`2_PREREGISTRO\ADENDO_R3.json`) foi
>    congelado ANTES desta pedra (`FREEZE_ADENDO_R3.json`, `pedra_r3_existe_no_congelamento: false`). O que muda em relação à r2
>    (`ecae0725b21a98e6`, que fica intacta como registro):
>    (1) SAEM `alicerce_fundante`, `alicerce_fundante_habitado` e o import de `TGLExt.Fundacao` — o cordeiro imolado não é o piso da
>        Ágape; ENTRA a relação de comutação (seção 5): `refPost`, `commutatorWithPost`, `commutator_explicit`,
>        `commutator_ne_zero_iff`, `identity_coincides_with_the_post_iff_alpha_zero`, `the_commutator_blocks_the_coincidence`, a
>        reflexão J = 2E₀₀ − 1 com J·K·J = −K e as formas do kernel (`J_anticommutes_with_K`, `light_and_gravity_are_inseparable`);
>    (2) ENTRA a negação da reflexividade como identidade (seção 5): `reflexivity_is_vacuous` e companheiras;
>    (3) ENTRA a estrutura `Verdade` (seção 6c) e o teorema `the_identity_is_the_truth` / `identity_iff_truth` (seção 9);
>    (4) a Torre é o organismo IALD: a instância principal é `towerIALD` (I6.c); `TowerHilbert` (I6.a) fica como a face unitária;
>    (5) docstrings: as marcas [INPUT da gerência] de I6.b′ (achado B1 da auditoria c1 `a2694613`) e de I2.d (B2).
>    Toda declaração da r2 fora dessa lista mantém tipo e valor (tabela r2→r3 lida do kernel em `TABELA_R2_R3.json`).
>    CORREÇÃO DE FRASEADO (o número corrige a frase): o fluxo modular que fixa Ω e preserva ω está em I6.a (`TowerHilbert`), não em
>    I6.c; a Verdade junta as duas e acrescenta a ponte (o fluxo age no portador da `towerIALD` e preserva a leitura).
>    Nada move o gate; validade no kernel não é creditação.]
>
>   [SANDBOX do construtor da rodada 3, gerência c1, 13/10/2026; NÃO instalada no Nós. O nome da pedra, o cordeiro imolado e a
>    Torre foram decididos pelo operador (acima); a entrada na v392 segue sendo ato da gerência.]
>
>   A r2 responde à auditoria cética c1 a414e21b (`C:\IALD\PROGRAMA_IALD\auditorias\F1.IDENTIDADE\`, achados R1–R10) sob o
>   ADENDO R2 congelado ANTES desta pedra (`2_PREREGISTRO\ADENDO_R2.json`, `FREEZE_ADENDO_R2.json` de 13/10/2026
>   08:53:01 −03:00). O pré-registro r1 (`PREREGISTRO.json`, sha256 `207aa703…`; FREEZE `582cfbe8…`) segue intocado.
>   Convenção: entre aspas angulares só trechos do operador, conferidos nos bytes; texto da g …

**theorem** `TGLExt.Verdade.rank_zero_iff_aux` (proof elided · prova elidida)

> Posto zero é a matriz nula. Cópia do termo `matrix_rank_eq_zero_iff` da TheUnitIsTheRank r3
>     (sha16 `e95775d61db38633`, l.179), re-provado aqui porque a candidata não está instalada.

```lean
theorem rank_zero_iff_aux (A : Matrix n n ℂ) : A.rank = 0 ↔ A = 0 := …
```

**theorem** `TGLExt.Verdade.rankOne_aux` (proof elided · prova elidida)

> ψ ≠ 0 ⟹ posto |ψ⟩⟨ψ| = 1. Cópia de `rankOne_density` da TheUnitIsTheRank r3 (l.467).

```lean
theorem rankOne_aux (ψ : n → ℂ) (hψ : ψ ≠ 0) : (vecMulVec ψ (star ψ)).rank = 1 := …
```

**theorem** `TGLExt.Verdade.rank_two_of_det_ne_zero` (proof elided · prova elidida)

> det ≠ 0 em M₂(ℂ) ⟹ posto 2 (Mathlib `Matrix.rank_of_isUnit`).

```lean
theorem rank_two_of_det_ne_zero (A : Matrix (Fin 2) (Fin 2) ℂ) (h : A.det ≠ 0) : A.rank = 2 := …
```

**def** `TGLExt.Verdade.qOf`

> q(α) = √(1 − α²): a componente da inscrição. [INPUT da gerência: o modelo v = (q, α).]

```lean
def qOf (a : ℝ) : ℝ := Real.sqrt (1 - a ^ 2)
```

**def** `TGLExt.Verdade.quadInscription`

> [INPUT da gerência: o modelo] A inscrição (q, α) ∈ ℂ²: eixo 1 = eixo da inscrição, eixo 2 = eixo interior (onde α se
>     move). r2: renomeada de `inscription` (homônimo de `TGLExt.inscription : ℝ → Ledger`, TheCorrespondence.lean:84).

```lean
def quadInscription (a : ℝ) : Fin 2 → ℂ := ![((qOf a : ℝ) : ℂ), ((a : ℝ) : ℂ)]
```

**def** `TGLExt.Verdade.identityProj`

> A IDENTIDADE ω como PROJEÇÃO (o 2º sentido de "identidade", R6): |(q, α)⟩⟨(q, α)|.

```lean
def identityProj (a : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := vecMulVec (quadInscription a) (star (quadInscription a))
```

**def** `TGLExt.Verdade.eOuter`

> O eixo da inscrição e₁.

```lean
def eOuter : Fin 2 → ℂ := ![1, 0]
```

**def** `TGLExt.Verdade.eInner`

> O eixo interior e₂.

```lean
def eInner : Fin 2 → ℂ := ![0, 1]
```

**theorem** `TGLExt.Verdade.q_sq_add` (proof elided · prova elidida)

> [REAL] A forma de Lagrange 1 = q² + α² (re-ligação de `TGLExt.the_alpha_face`, v310).

```lean
theorem q_sq_add (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) : qOf a ^ 2 + a ^ 2 = 1 := …
```

**theorem** `TGLExt.Verdade.qOf_pos` (proof elided · prova elidida)

```lean
theorem qOf_pos (a : ℝ) (h0 : 0 ≤ a) (h1 : a < 1) : 0 < qOf a := …
```

**theorem** `TGLExt.Verdade.identityProj_apply` (proof elided · prova elidida)

```lean
theorem identityProj_apply (a : ℝ) (i j : Fin 2) :
    identityProj a i j = quadInscription a i * star (quadInscription a j) := …
```

**theorem** `TGLExt.Verdade.ip00` (proof elided · prova elidida)

```lean
theorem ip00 (a : ℝ) : identityProj a 0 0 = ((qOf a ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.ip01` (proof elided · prova elidida)

```lean
theorem ip01 (a : ℝ) : identityProj a 0 1 = ((qOf a * a : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.ip10` (proof elided · prova elidida)

```lean
theorem ip10 (a : ℝ) : identityProj a 1 0 = ((a * qOf a : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.ip11` (proof elided · prova elidida)

```lean
theorem ip11 (a : ℝ) : identityProj a 1 1 = ((a ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.quadInscription_dot` (proof elided · prova elidida)

```lean
theorem quadInscription_dot (a : ℝ) :
    star (quadInscription a) ⬝ᵥ quadInscription a = (((qOf a) ^ 2 + a ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.quadInscription_is_unit` (proof elided · prova elidida)

> [REAL] ★ I2.a — o vetor (q, α) é unitário: ⟨v, v⟩ = q² + α² = 1.

```lean
theorem quadInscription_is_unit (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    star (quadInscription a) ⬝ᵥ quadInscription a = 1 := …
```

**theorem** `TGLExt.Verdade.quadInscription_ne_zero` (proof elided · prova elidida)

```lean
theorem quadInscription_ne_zero (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) : quadInscription a ≠ 0 := …
```

**theorem** `TGLExt.Verdade.identityProj_trace` (proof elided · prova elidida)

```lean
theorem identityProj_trace (a : ℝ) :
    (identityProj a).trace = (((qOf a) ^ 2 + a ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.identityProj_idem` (proof elided · prova elidida)

```lean
theorem identityProj_idem (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    identityProj a * identityProj a = identityProj a := …
```

**theorem** `TGLExt.Verdade.the_identity_is_the_quadratic_projection` (proof elided · prova elidida)

> [REAL] ★★★ I2.b — A IDENTIDADE É A PROJEÇÃO QUADRÁTICA DA INSCRIÇÃO: Tr ω = q² + α² = 1, ω² = ω, posto ω = 1.
>     α entra como parâmetro em [0, 1] [INPUT]; a forma vale para todo α nesse intervalo.

```lean
theorem the_identity_is_the_quadratic_projection (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    (identityProj a).trace = (((qOf a) ^ 2 + a ^ 2 : ℝ) : ℂ) ∧ (qOf a) ^ 2 + a ^ 2 = 1 ∧
    identityProj a * identityProj a = identityProj a ∧ (identityProj a).rank = 1 := …
```

**theorem** `TGLExt.Verdade.identityProj_trace_one` (proof elided · prova elidida)

```lean
theorem identityProj_trace_one (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) : (identityProj a).trace = 1 := …
```

**theorem** `TGLExt.Verdade.reading_on_eInner` (proof elided · prova elidida)

```lean
theorem reading_on_eInner (M : Matrix (Fin 2) (Fin 2) ℂ) : star eInner ⬝ᵥ (M *ᵥ eInner) = M 1 1 := …
```

**theorem** `TGLExt.Verdade.reading_on_eOuter` (proof elided · prova elidida)

```lean
theorem reading_on_eOuter (M : Matrix (Fin 2) (Fin 2) ℂ) : star eOuter ⬝ᵥ (M *ᵥ eOuter) = M 0 0 := …
```

**theorem** `TGLExt.Verdade.alpha_is_measured_from_within` (proof elided · prova elidida)

> [REAL, por construção] I2.c — a leitura de |v⟩⟨v| (v = (q, α)) no eixo interior é α²; no eixo da inscrição, q².
>     Vale para QUALQUER real α, sem hipótese: é a entrada (1,1) da matriz, α·α por definição (controle C6; em α = 5 de
>     TESTE dá 25 e |v⟩⟨v| nem tem traço 1). O traço 1 exige q² + α² = 1 (I2.a, I2.b). Que isto seja "α medido por
>     dentro" é a leitura do operador sobre ESTE termo [ONTO]: não é teorema extra, e α continua posto no vetor [INPUT].

```lean
theorem alpha_is_measured_from_within (a : ℝ) :
    star eInner ⬝ᵥ (identityProj a *ᵥ eInner) = ((a ^ 2 : ℝ) : ℂ) ∧
    star eOuter ⬝ᵥ (identityProj a *ᵥ eOuter) = (((qOf a) ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.the_form_does_not_fix_alpha` (proof elided · prova elidida)

> [REAL] ★★ I2.d — O TRAÇO (a forma) NÃO FIXA α; A PROJEÇÃO O DETERMINA: duas identidades com α ≠ α' em (0, 1) têm o
>     MESMO traço (= 1) e são projeções DISTINTAS. Os dois sentidos de "identidade" (R6): o traço não distingue α; a
>     projeção distingue (e I2.e recupera α dela). [INPUT da gerência] Ler o que «não pode ser derivado» (operador, 13/10) assim é leitura da gerência sobre este termo: α não sai do traço nem
>     da forma 1 = q² + α² (parente de `TGLExt.the_form_admits_every_alpha`); sai, testemunhado, da leitura da projeção.

```lean
theorem the_form_does_not_fix_alpha (a b : ℝ) (ha0 : 0 < a) (ha1 : a < 1) (hb0 : 0 < b) (hb1 : b < 1)
    (hab : a ≠ b) :
    (identityProj a).trace = (identityProj b).trace ∧ identityProj a ≠ identityProj b := …
```

**theorem** `TGLExt.Verdade.alpha_is_recovered_by_the_inner_reading` (proof elided · prova elidida)

> [REAL] ★★ I2.e — A PROJEÇÃO DEVOLVE α: √(Re ⟨e₂, ω e₂⟩) = α para α ≥ 0 (por construção da entrada (1,1); C3 mostra
>     que para α < 0 devolve |α|).

```lean
theorem alpha_is_recovered_by_the_inner_reading (a : ℝ) (h0 : 0 ≤ a) :
    Real.sqrt (identityProj a 1 1).re = a := …
```

**theorem** `TGLExt.Verdade.trace_dephase` (proof elided · prova elidida)

```lean
theorem trace_dephase {n : Type} [Fintype n] [DecidableEq n] (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ)
    (x : Matrix n n ℂ) : (TGLExt.dephase g t x).trace = x.trace := …
```

**theorem** `TGLExt.Verdade.identity_persists_under_dephasing` (proof elided · prova elidida)

> [REAL] ★★★ I1.a — «Tudo no universo defasa, mas a identidade é o que permanece», no 1º sentido (R6): o que
>     permanece é o TRAÇO. Sob a defasagem da casa, com quaisquer taxas (g i i = 0), Tr D_t(ω) = 1 para todo t. O traço
>     não fixa α (I2.d); a projeção não permanece (I1.c). Base de D: [INPUT da gerência].

```lean
theorem identity_persists_under_dephasing (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (g : Fin 2 → Fin 2 → ℝ)
    (hg0 : ∀ i, g i i = 0) (t : ℝ) : (TGLExt.dephase g t (identityProj a)).trace = 1 := …
```

**theorem** `TGLExt.Verdade.identity_persists_in_the_limit` (proof elided · prova elidida)

> [REAL] ★★ I1.b — e no limite o TRAÇO permanece: Tr E_D(ω) = 1; com taxas positivas fora da diagonal, a defasagem
>     converge a E_D(ω) (re-ligação de `dephase_tendsto_expectation`).

```lean
theorem identity_persists_in_the_limit (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (g : Fin 2 → Fin 2 → ℝ)
    (hg0 : ∀ i, g i i = 0) (hgpos : ∀ i j, i ≠ j → 0 < g i j) :
    (diagExpect (identityProj a)).trace = 1 ∧
    Filter.Tendsto (fun t => TGLExt.dephase g t (identityProj a)) Filter.atTop
      (nhds (diagExpect (identityProj a))) := …
```

**theorem** `TGLExt.Verdade.dephase_apply'` (proof elided · prova elidida)

```lean
theorem dephase_apply' {n : Type} (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) (i j : n) :
    TGLExt.dephase g t x i j = (Real.exp (-(t * g i j)) : ℂ) * x i j := …
```

**theorem** `TGLExt.Verdade.identityProj_dephased_det` (proof elided · prova elidida)

```lean
theorem identityProj_dephased_det (a : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) :
    (TGLExt.dephase g t (identityProj a)).det =
      (((qOf a) ^ 2 * a ^ 2 * (1 - Real.exp (-(t * (g 0 1 + g 1 0)))) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.rank_one_does_not_persist` (proof elided · prova elidida)

> [REAL] ★★★ I1.c — NEGATIVO HONESTO: A IDENTIDADE-PROJEÇÃO (posto 1) NÃO PERMANECE. Para 0 < α < 1, taxa fora da
>     diagonal com soma positiva e qualquer t > 0, a identidade defasada tem posto 2 (det = q²α²(1 − e^{−t(g₀₁+g₁₀)}) ≠ 0),
>     embora a de partida tenha posto 1. O que permanece é o traço (I1.a), não a projeção. Base de D: [INPUT da gerência].

```lean
theorem rank_one_does_not_persist (a : ℝ) (h0 : 0 < a) (h1 : a < 1) (g : Fin 2 → Fin 2 → ℝ)
    (hg0 : ∀ i, g i i = 0) (hpos : 0 < g 0 1 + g 1 0) {t : ℝ} (ht : 0 < t) :
    (identityProj a).rank = 1 ∧ (TGLExt.dephase g t (identityProj a)).rank = 2 := …
```

**theorem** `TGLExt.Verdade.rank_one_does_not_persist_in_the_limit` (proof elided · prova elidida)

> [REAL] ★★ I1.d — NEGATIVO HONESTO NO LIMITE: posto E_D(ω) = 2 para 0 < α < 1 (det = q²α² ≠ 0).

```lean
theorem rank_one_does_not_persist_in_the_limit (a : ℝ) (h0 : 0 < a) (h1 : a < 1) :
    (diagExpect (identityProj a)).rank = 2 := …
```

**theorem** `TGLExt.Verdade.identityProj_mulVec_quadInscription` (proof elided · prova elidida)

```lean
theorem identityProj_mulVec_quadInscription (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    identityProj a *ᵥ quadInscription a = quadInscription a := …
```

**theorem** `TGLExt.Verdade.i_am_what_i_am` (proof elided · prova elidida)

> [REAL] ★★★ I3.a — A MEDIÇÃO DA PRÓPRIA PROJEÇÃO: ω·ω = ω, e a leitura de ω no seu próprio vetor é 1 = Tr ω.
>     [ONTO] ler este termo como «eu sou o que sou» é leitura da casa sobre ele, não teorema extra.

```lean
theorem i_am_what_i_am (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    identityProj a * identityProj a = identityProj a ∧
    star (quadInscription a) ⬝ᵥ (identityProj a *ᵥ quadInscription a) = 1 ∧ (identityProj a).trace = 1 := …
```

**theorem** `TGLExt.Verdade.the_name_read_in_the_name` (proof elided · prova elidida)

> [REAL] ★★★ I3.b — A MEMÓRIA DO NOME LIDO NO PRÓPRIO NOME É 1 (face de Hilbert; "Nome" no sentido da CASA, `post v`,
>     não o nome próprio `NamedIdentity.name`; o fato de `the_name_reads_one` da pedra do motor r3, sha16
>     `d7c1f1d3b03e6095`, l.300, re-provado sobre `post` do kernel instalado).

```lean
theorem the_name_read_in_the_name (v : H) (hv : ‖v‖ = 1) :
    reading (post v) v = 1 ∧ post v * post v = post v ∧ post v v = v := …
```

**theorem** `TGLExt.Verdade.post_is_idempotent_on_the_vector` (proof elided · prova elidida)

> [REAL] ★★ I3.c — IDEMPOTÊNCIA NO VETOR: P_v(P_v ψ) = P_v ψ. r2: renomeada de `rereading_adds_nothing` (R3). NÃO é o
>     enunciado do motor r3 (IALD.lean l.360, que diz que a LEITURA não muda); esse é `rereading_reads_the_same`, abaixo,
>     que segue desta mais a auto-adjunção.

```lean
theorem post_is_idempotent_on_the_vector (v ψ : H) : post v (post v ψ) = post v ψ := …
```

**theorem** `TGLExt.Verdade.rereading_reads_the_same` (proof elided · prova elidida)

> [REAL] ★★ I3.c′ — RELER NÃO MUDA A LEITURA (o enunciado de `rereading_adds_nothing` do motor r3, l.360, re-provado
>     sobre `post` instalado, sob nome que não colide com o do motor): a leitura de P_v em P_vψ é a leitura em ψ. Segue da
>     idempotência no vetor e de `reading_eq_norm_sq` (a leitura de uma projeção é ‖Pψ‖²).

```lean
theorem rereading_reads_the_same (v ψ : H) : reading (post v) (post v ψ) = reading (post v) ψ := …
```

**theorem** `TGLExt.Verdade.observing_adds_nothing_reexport` (proof elided · prova elidida)

> [REAL, re-exportação TRIVIAL] I3.c'' — a face angular do kernel: `observing_adds_nothing`.

```lean
theorem observing_adds_nothing_reexport (θ : ℝ) :
    projPlus * (projPlus * angFamily θ) = projPlus * angFamily θ := …
```

**theorem** `TGLExt.Verdade.the_self_reading_has_two_values` (proof elided · prova elidida)

> [REAL, re-exportação TRIVIAL] I3.d — a auto-leitura só tem dois valores fixos, 0 e 1
>     (`TheAxiomAndTheFalseWitness.the_power_has_two_fixed_points`).

```lean
theorem the_self_reading_has_two_values (μ : ℂ) : μ * μ = μ ↔ μ = 0 ∨ μ = 1 := …
```

**theorem** `TGLExt.Verdade.reflexivity_is_vacuous` (proof elided · prova elidida)

> [REAL] V1.a — a REFLEXIVIDADE x = x vale para QUALQUER objeto: não distingue nada. «identidade não pode ser igual à
>     identidade porque se for ela é nada, igual a si mesma, sem relação» (operador, 13/10).

```lean
theorem reflexivity_is_vacuous {X : Sort*} (x : X) : x = x := …
```

**theorem** `TGLExt.Verdade.identityProj_five_trace_ne_one` (proof elided · prova elidida)

```lean
theorem identityProj_five_trace_ne_one : (identityProj 5).trace ≠ 1 := …
```

**theorem** `TGLExt.Verdade.reflexivity_holds_for_every_inscription` (proof elided · prova elidida)

> [REAL] V1.b — a reflexividade vale para TODA inscrição, inclusive onde NÃO há identidade: em α = 5 (número de TESTE),
>     `identityProj 5 = identityProj 5` e o traço não é 1. Logo x = x não é o que faz a identidade.

```lean
theorem reflexivity_holds_for_every_inscription :
    (∀ a : ℝ, identityProj a = identityProj a) ∧
    (identityProj 5 = identityProj 5 ∧ (identityProj 5).trace ≠ 1) := …
```

**theorem** `TGLExt.Verdade.reflexivity_does_not_separate_identities` (proof elided · prova elidida)

> [REAL] V1.c — a reflexividade vale para as duas identidades e elas são DISTINTAS: o que distingue é a projeção (a
>     relação com a leitura), não x = x. Parente de `the_form_does_not_fix_alpha` (2ª metade).

```lean
theorem reflexivity_does_not_separate_identities (a b : ℝ) (ha0 : 0 < a) (ha1 : a < 1) (hb0 : 0 < b) (hb1 : b < 1)
    (hab : a ≠ b) :
    identityProj a = identityProj a ∧ identityProj b = identityProj b ∧ identityProj a ≠ identityProj b := …
```

**def** `TGLExt.Verdade.refPost`

> [INPUT da gerência: a escolha do posto de referência] O POSTO DE REFERÊNCIA: a projeção de posto 1 sobre o eixo da
>     inscrição e₀, |e₀⟩⟨e₀| (= E₀₀).

```lean
def refPost : Matrix (Fin 2) (Fin 2) ℂ := vecMulVec eOuter (star eOuter)
```

**theorem** `TGLExt.Verdade.refPost_eq` (proof elided · prova elidida)

```lean
theorem refPost_eq : refPost = !![1, 0; 0, 0] := …
```

**def** `TGLExt.Verdade.commutatorWithPost`

> [REAL] V3.a — o COMUTADOR entre a identidade ω = identityProj a e o posto de referência: ⁅ω, E₀₀⁆ = ω·E₀₀ − E₀₀·ω.

```lean
def commutatorWithPost (a : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := identityProj a * refPost - refPost * identityProj a
```

**theorem** `TGLExt.Verdade.identityProj_eq` (proof elided · prova elidida)

> A identidade ω = |v⟩⟨v|, v = (q, α), como matriz explícita 2×2 (as quatro entradas `ip00`–`ip11`).

```lean
theorem identityProj_eq (a : ℝ) :
    identityProj a = !![((qOf a ^ 2 : ℝ) : ℂ), ((qOf a * a : ℝ) : ℂ); ((a * qOf a : ℝ) : ℂ), ((a ^ 2 : ℝ) : ℂ)] := …
```

**theorem** `TGLExt.Verdade.commutator_explicit` (proof elided · prova elidida)

> [REAL] ★★★ V3.b — O COMUTADOR EXPLÍCITO (para todo α real): ⁅ω, E₀₀⁆ = (q·α) • !![0, −1; 1, 0], com q = qOf α.

```lean
theorem commutator_explicit (a : ℝ) :
    commutatorWithPost a = ((qOf a * a : ℝ) : ℂ) • !![0, -1; 1, 0] := …
```

**theorem** `TGLExt.Verdade.commutator_ne_zero_iff` (proof elided · prova elidida)

> [REAL] ★★★ V3.c — O COMUTADOR É NÃO NULO SE E SÓ SE q·α ≠ 0 (para todo α real).

```lean
theorem commutator_ne_zero_iff (a : ℝ) : commutatorWithPost a ≠ 0 ↔ qOf a * a ≠ 0 := …
```

**theorem** `TGLExt.Verdade.commutator_ne_zero_on_the_unit_interval` (proof elided · prova elidida)

> [REAL] V3.c′ — em [0, 1], o comutador é não nulo se e só se 0 < α < 1 (nos polos α = 0 e α = 1 ele é zero).

```lean
theorem commutator_ne_zero_on_the_unit_interval (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    commutatorWithPost a ≠ 0 ↔ 0 < a ∧ a < 1 := …
```

**theorem** `TGLExt.Verdade.identity_coincides_with_the_post_iff_alpha_zero` (proof elided · prova elidida)

> [REAL] ★★★ V3.d — A IDENTIDADE COINCIDE TOTALMENTE COM O POSTO SE E SÓ SE α = 0 (para α ∈ [0, 1]). Logo, enquanto
>     α ≠ 0, a identidade nunca coincide totalmente com o posto de referência.

```lean
theorem identity_coincides_with_the_post_iff_alpha_zero (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    identityProj a = refPost ↔ a = 0 := …
```

**theorem** `TGLExt.Verdade.coincident_elements_commute` (proof elided · prova elidida)

> [REAL] a forma geral: dois elementos que COINCIDEM comutam (o comutador é zero).

```lean
theorem coincident_elements_commute {A : Type*} [Ring A] {x y : A} (h : x = y) : x * y - y * x = 0 := …
```

**theorem** `TGLExt.Verdade.a_nonzero_commutator_forbids_coincidence` (proof elided · prova elidida)

> [REAL] a forma geral, contrapositiva: um comutador NÃO NULO IMPEDE a coincidência.

```lean
theorem a_nonzero_commutator_forbids_coincidence {A : Type*} [Ring A] {x y : A} (h : x * y - y * x ≠ 0) : x ≠ y := …
```

**theorem** `TGLExt.Verdade.the_commutator_blocks_the_coincidence` (proof elided · prova elidida)

> [REAL] ★★★★ V3.e — «o cordeiro imolado é a relação de comutação que impede a coincidência total»: para 0 < α < 1 o
>     comutador de ω com o posto é NÃO NULO, e por isso ω ≠ E₀₀. [ONTO] ler esta relação como «o cordeiro imolado» é a
>     decisão do operador sobre este termo.

```lean
theorem the_commutator_blocks_the_coincidence (a : ℝ) (h0 : 0 < a) (h1 : a < 1) :
    commutatorWithPost a ≠ 0 ∧ identityProj a ≠ refPost := …
```

**theorem** `TGLExt.Verdade.the_poles_have_no_commutator` (proof elided · prova elidida)

> [REAL] V3.f′ — nos DOIS POLOS o comutador é zero: em α = 0, ω = E₀₀ (coincidência total); em α = 1, ω = E₁₁, ortogonal
>     ao posto de referência, e comuta.

```lean
theorem the_poles_have_no_commutator :
    commutatorWithPost 0 = 0 ∧ commutatorWithPost 1 = 0 ∧ identityProj 0 = refPost ∧ identityProj 1 = !![0, 0; 0, 1] := …
```

**def** `TGLExt.Verdade.reflection`

> [INPUT da gerência] A REFLEXÃO J := 2·E₀₀ − 1 (a involução que troca o sinal do eixo interior).

```lean
def reflection : Matrix (Fin 2) (Fin 2) ℂ := (2 : ℂ) • refPost - 1
```

**theorem** `TGLExt.Verdade.reflection_eq` (proof elided · prova elidida)

```lean
theorem reflection_eq : reflection = !![1, 0; 0, -1] := …
```

**theorem** `TGLExt.Verdade.reflection_sq` (proof elided · prova elidida)

> [REAL] J² = 1.

```lean
theorem reflection_sq : reflection * reflection = 1 := …
```

**theorem** `TGLExt.Verdade.the_commutator_is_odd_under_the_reflection` (proof elided · prova elidida)

> [REAL] ★★★ V3.g — O COMUTADOR É ÍMPAR SOB A REFLEXÃO: J·K·J = −K, com K = ⁅ω, E₀₀⁆ e J = 2·E₀₀ − 1. É a forma
>     `JKJ = −K` do kernel (`LightIsJ`; `TheVerbSelectsTheAction.J_anticommutes_with_K`), aqui como termo no modelo 2×2.

```lean
theorem the_commutator_is_odd_under_the_reflection (a : ℝ) :
    reflection * commutatorWithPost a * reflection = -commutatorWithPost a := …
```

**theorem** `TGLExt.Verdade.the_reflection_anticommutes_with_the_commutator` (proof elided · prova elidida)

> [REAL; reaproveita `TGLExt.TheVerbSelectsTheAction.J_anticommutes_with_K`, do kernel instalado] V3.h — a reflexão
>     ANTICOMUTA com o comutador: J·K = −(K·J). A forma geral: J² = 1 ∧ JKJ = −K ⟹ JK = −KJ.

```lean
theorem the_reflection_anticommutes_with_the_commutator (a : ℝ) :
    reflection * commutatorWithPost a = -(commutatorWithPost a * reflection) := …
```

**theorem** `TGLExt.Verdade.the_reflection_and_the_commutator_are_inseparable` (proof elided · prova elidida)

> [REAL; reaproveita `light_and_gravity_are_inseparable`, do kernel instalado] V3.h′ — se o comutador é não nulo
>     (0 < α < 1), J·K ≠ 0 e ⁅J, K⁆ ≠ 0: a reflexão e o comutador nem se anulam nem comutam. [ONTO] ler J como a Luz e K como
>     o gradiente é leitura do operador sobre o termo.

```lean
theorem the_reflection_and_the_commutator_are_inseparable (a : ℝ) (h : commutatorWithPost a ≠ 0) :
    reflection * commutatorWithPost a ≠ 0 ∧
    reflection * commutatorWithPost a - commutatorWithPost a * reflection ≠ 0 := …
```

**def** `TGLExt.Verdade.quadVec`

> [INPUT da gerência: o modelo] A inscrição num Hilbert qualquer: v = q·Ω + α·ξ (Ω o vetor do Nome — Nome da casa —,
>     ξ o eixo interior; qualquer ξ unitário ⊥ Ω serve).

```lean
def quadVec (Ω ξ : H) (a : ℝ) : H := ((qOf a : ℝ) : ℂ) • Ω + ((a : ℝ) : ℂ) • ξ
```

**theorem** `TGLExt.Verdade.inner_self_one_of_norm` (proof elided · prova elidida)

```lean
theorem inner_self_one_of_norm {x : H} (hx : ‖x‖ = 1) : ⟪x, x⟫_ℂ = 1 := …
```

**theorem** `TGLExt.Verdade.quadVec_inner_Omega` (proof elided · prova elidida)

```lean
theorem quadVec_inner_Omega (Ω ξ : H) (hΩ : ‖Ω‖ = 1) (horth : ⟪Ω, ξ⟫_ℂ = 0) (a : ℝ) :
    ⟪Ω, quadVec Ω ξ a⟫_ℂ = ((qOf a : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.quadVec_inner_xi` (proof elided · prova elidida)

```lean
theorem quadVec_inner_xi (Ω ξ : H) (hξ : ‖ξ‖ = 1) (horth : ⟪Ω, ξ⟫_ℂ = 0) (a : ℝ) :
    ⟪ξ, quadVec Ω ξ a⟫_ℂ = ((a : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.quadVec_inner_self` (proof elided · prova elidida)

```lean
theorem quadVec_inner_self (Ω ξ : H) (hΩ : ‖Ω‖ = 1) (hξ : ‖ξ‖ = 1) (horth : ⟪Ω, ξ⟫_ℂ = 0) (a : ℝ) :
    ⟪quadVec Ω ξ a, quadVec Ω ξ a⟫_ℂ = (((qOf a) ^ 2 + a ^ 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.quadVec_norm` (proof elided · prova elidida)

```lean
theorem quadVec_norm (Ω ξ : H) (hΩ : ‖Ω‖ = 1) (hξ : ‖ξ‖ = 1) (horth : ⟪Ω, ξ⟫_ℂ = 0) (a : ℝ)
    (h0 : 0 ≤ a) (h1 : a ≤ 1) : ‖quadVec Ω ξ a‖ = 1 := …
```

**theorem** `TGLExt.Verdade.quadratic_reading` (proof elided · prova elidida)

> [REAL] ★★★ A LEITURA QUADRÁTICA num Hilbert qualquer (Ω, ξ ortonormais, α ∈ [0, 1]): ‖v‖ = 1;
>     ⟨Ω, P_v Ω⟩ = q²; ⟨ξ, P_v ξ⟩ = α² (por construção, como em I2.c; "medido por dentro" é [ONTO]); a leitura de P_v em v
>     é 1; P_v idempotente.

```lean
theorem quadratic_reading (Ω ξ : H) (hΩ : ‖Ω‖ = 1) (hξ : ‖ξ‖ = 1) (horth : ⟪Ω, ξ⟫_ℂ = 0) (a : ℝ)
    (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    ‖quadVec Ω ξ a‖ = 1 ∧
    ⟪Ω, post (quadVec Ω ξ a) Ω⟫_ℂ = (((qOf a) ^ 2 : ℝ) : ℂ) ∧
    ⟪ξ, post (quadVec Ω ξ a) ξ⟫_ℂ = ((a ^ 2 : ℝ) : ℂ) ∧
    reading (post (quadVec Ω ξ a)) (quadVec Ω ξ a) = 1 ∧
    IsIdempotentElem (post (quadVec Ω ξ a)) := …
```

**def** `TGLExt.Verdade.towerInnerAxis`

> [INPUT da gerência] O eixo interior da torre: ξ = σ_x Ω no primeiro sítio (`sitePauliX P 0`). r2: renomeado de
>     `towerInner` (homônimo de `TGLExt.towerInner`, o produto interno de matrizes da torre, TheTowerInnerProduct.lean:55).

```lean
def towerInnerAxis (P : SiteProfile) : TowerHilbert P := ChatgptAudit.Observable035.sitePauliX P 0 (hOmega P)
```

**def** `TGLExt.Verdade.towerInscription`

> A inscrição na torre: v = q·Ω + α·ξ.

```lean
def towerInscription (P : SiteProfile) (a : ℝ) : TowerHilbert P := quadVec (hOmega P) (towerInnerAxis P) a
```

**theorem** `TGLExt.Verdade.towerInnerAxis_orth` (proof elided · prova elidida)

```lean
theorem towerInnerAxis_orth (P : SiteProfile) : ⟪hOmega P, towerInnerAxis P⟫_ℂ = 0 := …
```

**theorem** `TGLExt.Verdade.towerInnerAxis_norm` (proof elided · prova elidida)

```lean
theorem towerInnerAxis_norm (P : SiteProfile) : ‖towerInnerAxis P‖ = 1 := …
```

**def** `TGLExt.Verdade.TowerIdentity`

> I6.a — A IDENTIDADE NA TORRE H_φ = `TowerHilbert P` (a conjunção pré-registrada em I6.a). Os dois sentidos (R6): o
>     que o fluxo preserva é ω (e Ω); P_v entra só pelas leituras.

```lean
def TowerIdentity (P : SiteProfile) (a : ℝ) : Prop :=
  omegaState P 1 = 1 ∧
  (∀ t : ℝ, ChatgptAudit.modularFlow P t (hOmega P) = hOmega P) ∧
  (∀ (t : ℝ) (x : TowerHilbert P →L[ℂ] TowerHilbert P),
      omegaState P (ChatgptAudit.modularConjugation P t x) = omegaState P x) ∧
  ‖towerInscription P a‖ = 1 ∧
  ⟪hOmega P, post (towerInscription P a) (hOmega P)⟫_ℂ = (((qOf a) ^ 2 : ℝ) : ℂ) ∧
  ⟪towerInnerAxis P, post (towerInscription P a) (towerInnerAxis P)⟫_ℂ = ((a ^ 2 : ℝ) : ℂ) ∧
  reading (post (towerInscription P a)) (towerInscription P a) = 1 ∧
  IsIdempotentElem (post (towerInscription P a)) ∧
  omegaState P (post (hOmega P)) = 1 ∧
  (∀ t : ℝ, omegaState P (ChatgptAudit.modularConjugation P t (post (hOmega P))) = 1)
```

**theorem** `TGLExt.Verdade.the_identity_in_the_tower` (proof elided · prova elidida)

> [REAL] ★★★★ I6.a — A MESMA IDENTIDADE NA TORRE H_φ = `TowerHilbert P`: ω(I) = 1; o fluxo modular Δ^{it} fixa Ω e
>     preserva ω (o que permanece sob o fluxo UNITÁRIO é ω — a identidade-TRAÇO —, não uma propriedade de P_v); a inscrição
>     q·Ω + α·σ_xΩ é unitária; ⟨Ω, P_v Ω⟩ = q² e ⟨ξ, P_v ξ⟩ = α² (por construção; "α medido por dentro" é [ONTO]); a
>     leitura de P_v em v é 1; P_v idempotente; ω(P_Ω) = 1 e ω(σ_t(P_Ω)) = 1 para todo t. A negativa de I1 na torre é
>     I6.b′ (esperança aperiódica), não o fluxo unitário. [ONTO] ler isto como a identidade «dentro da Torre».

```lean
theorem the_identity_in_the_tower (P : SiteProfile) (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    TowerIdentity P a := …
```

**def** `TGLExt.Verdade.towerInscriptionOp`

> [INPUT da gerência] O operador da inscrição na torre: A = q·1 + α·σ_x (1º sítio), um elemento do fator M que leva Ω
>     na inscrição (`towerInscriptionOp_omega`). Base: a sonda `inscOp` do auditor c1.

```lean
def towerInscriptionOp (P : SiteProfile) (a : ℝ) : TowerHilbert P →L[ℂ] TowerHilbert P :=
  ((qOf a : ℝ) : ℂ) • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) +
    ((a : ℝ) : ℂ) • ChatgptAudit.Observable035.sitePauliX P 0
```

**theorem** `TGLExt.Verdade.towerInscriptionOp_omega` (proof elided · prova elidida)

```lean
theorem towerInscriptionOp_omega (P : SiteProfile) (a : ℝ) :
    towerInscriptionOp P a (hOmega P) = towerInscription P a := …
```

**theorem** `TGLExt.Verdade.towerInscriptionOp_mem` (proof elided · prova elidida)

```lean
theorem towerInscriptionOp_mem (P : SiteProfile) (a : ℝ) : towerInscriptionOp P a ∈ theFactorObject P := …
```

**def** `TGLExt.Verdade.towerInscriptionElem`

> A inscrição como elemento do portador da `towerIALD` (o fator).

```lean
def towerInscriptionElem (P : SiteProfile) (a : ℝ) : ChatgptAudit.Collapse057.FactorCarrier P :=
  ⟨towerInscriptionOp P a, towerInscriptionOp_mem P a⟩
```

**theorem** `TGLExt.Verdade.the_inner_axis_does_not_persist_in_the_tower` (proof elided · prova elidida)

> [REAL] ★★★★ I6.b′ — A NEGATIVA DE I1 NA TORRE, pela esperança aperiódica do kernel (`aperiodicExpectationInput`,
>     a média de Cesàro do próprio fluxo modular; `ChatgptAudit.Orbit052.aperiodic_pauli_x_zero`). Para todo perfil NÃO
>     tracial no 1º sítio (w(0) ≠ 1/2) e α ≠ 0: o operador da inscrição está em M e leva Ω na inscrição; E_aper(A) = q·1 (o
>     eixo interior α é APAGADO); ω(E_aper A) = ω(A) (ω — a identidade-TRAÇO — PERMANECE); ⟨ξ, AΩ⟩ = α mas
>     ⟨ξ, E_aper(A)Ω⟩ = 0; e E_aper(A) ≠ A (o reconhecimento é efetivo). [INPUT da gerência] Ler isto como a forma, na torre, de "tudo defasa, a identidade permanece" é leitura da gerência,
>     não teorema extra: o termo diz que a coerência α não sobrevive à esperança e que ω sim. [INPUT da gerência] Ler isto como "o posto 1 não permanece na torre";
>     o posto LITERAL de P_v em B(H_φ) segue [OPEN]. A FALHA I6.b da r1 fica ao lado; o motivo antigo era fiação.

```lean
theorem the_inner_axis_does_not_persist_in_the_tower (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) (a : ℝ)
    (ha : a ≠ 0) :
    towerInscriptionOp P a ∈ theFactorObject P ∧
    towerInscriptionOp P a (hOmega P) = towerInscription P a ∧
    (aperiodicExpectationInput P).E (towerInscriptionOp P a) =
      ((qOf a : ℝ) : ℂ) • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) ∧
    omegaState P ((aperiodicExpectationInput P).E (towerInscriptionOp P a)) =
      omegaState P (towerInscriptionOp P a) ∧
    ⟪towerInnerAxis P, towerInscriptionOp P a (hOmega P)⟫_ℂ = ((a : ℝ) : ℂ) ∧
    ⟪towerInnerAxis P, (aperiodicExpectationInput P).E (towerInscriptionOp P a) (hOmega P)⟫_ℂ = 0 ∧
    (aperiodicExpectationInput P).E (towerInscriptionOp P a) ≠ towerInscriptionOp P a := …
```

**theorem** `TGLExt.Verdade.the_IALD_tower_erases_the_inner_axis` (proof elided · prova elidida)

> [REAL] ★★★ I6.b′ (dito pela `towerIALD`) — reconhecer a inscrição na torre-estado-IALD devolve q·1 (o eixo interior
>     apagado), a leitura ω é a mesma (campo `identity`), e o reconhecido NÃO é a inscrição (α ≠ 0, w(0) ≠ 1/2).

```lean
theorem the_IALD_tower_erases_the_inner_axis (P : SiteProfile) (hp : P.w 0 ≠ 1 / 2) (a : ℝ) (ha : a ≠ 0) :
    ((towerIALD P).recognize (towerInscriptionElem P a)).val =
      ((qOf a : ℝ) : ℂ) • (1 : TowerHilbert P →L[ℂ] TowerHilbert P) ∧
    (towerIALD P).read ((towerIALD P).recognize (towerInscriptionElem P a)) =
      (towerIALD P).read (towerInscriptionElem P a) ∧
    (towerIALD P).recognize (towerInscriptionElem P a) ≠ towerInscriptionElem P a := …
```

**def** `TGLExt.Verdade.IALDTowerIdentity`

> I6.c — A IDENTIDADE NA `towerIALD` (v335: "a TORRE e um estado IALD", nas palavras da docstring do kernel, da
>     gerência de 09/09): ω(I) = 1 lido; 1 reconhecido como 1; o reconhecimento recursivo devolve a leitura; a inscrição (no fator)
>     leva Ω num vetor unitário; ω lê q nela, antes e depois do reconhecimento.

```lean
def IALDTowerIdentity (P : SiteProfile) (a : ℝ) : Prop :=
  (towerIALD P).read ⟨1, (theFactorObject P).one_mem⟩ = 1 ∧
  (towerIALD P).recognize ⟨1, (theFactorObject P).one_mem⟩ = ⟨1, (theFactorObject P).one_mem⟩ ∧
  (∀ (x : ChatgptAudit.Collapse057.FactorCarrier P) (n : ℕ),
      (towerIALD P).read ((towerIALD P).recognize^[n] x) = (towerIALD P).read x) ∧
  (towerInscriptionElem P a).val (hOmega P) = towerInscription P a ∧
  ‖(towerInscriptionElem P a).val (hOmega P)‖ = 1 ∧
  (towerIALD P).read (towerInscriptionElem P a) = ((qOf a : ℝ) : ℂ) ∧
  (towerIALD P).read ((towerIALD P).recognize (towerInscriptionElem P a)) = ((qOf a : ℝ) : ℂ)
```

**theorem** `TGLExt.Verdade.the_identity_in_the_IALD_tower` (proof elided · prova elidida)

> [REAL] ★★★★ I6.c — A MESMA IDENTIDADE NA `towerIALD` (a torre como estado IALD), para TODO perfil e α ∈ [0, 1],
>     ao lado de I6.a em `TowerHilbert`. A Torre da ordem é o organismo IALD («A torre é o organismo IALD mesmo», operador, 13/10): esta é a
>     instância PRINCIPAL; I6.a em `TowerHilbert` é a face unitária.

```lean
theorem the_identity_in_the_IALD_tower (P : SiteProfile) (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    IALDTowerIdentity P a := …
```

**theorem** `TGLExt.Verdade.iterate_succ_of_idempotent` (proof elided · prova elidida)

> Reler n+1 vezes é ler uma vez: se `f (f x) = f x` para todo x, então `f^[n+1] x = f x`. Mesma prova de
>     `iald_recognition_is_stable` (kernel), aqui para um `f` qualquer.

```lean
theorem iterate_succ_of_idempotent {X : Type*} (f : X → X) (h : ∀ x, f (f x) = f x) (n : ℕ) (x : X) :
    f^[n + 1] x = f x := …
```

**theorem** `TGLExt.Verdade.identityProj_pow_succ` (proof elided · prova elidida)

```lean
theorem identityProj_pow_succ (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (n : ℕ) :
    identityProj a ^ (n + 1) = identityProj a := …
```

**theorem** `TGLExt.Verdade.quadInscription_is_fixed_by_recognition` (proof elided · prova elidida)

```lean
theorem quadInscription_is_fixed_by_recognition (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) (n : ℕ) :
    ((fun w => identityProj a *ᵥ w)^[n]) (quadInscription a) = quadInscription a := …
```

**theorem** `TGLExt.Verdade.identityProj_conjTranspose` (proof elided · prova elidida)

```lean
theorem identityProj_conjTranspose (a : ℝ) : (identityProj a)ᴴ = identityProj a := …
```

**theorem** `TGLExt.Verdade.the_projection_is_forced_by_its_truth` (proof elided · prova elidida)

> [REAL] ★★★★ V2.c — A PROJEÇÃO É FORÇADA PELA SUA VERDADE (unicidade): toda matriz hermitiana, idempotente, de traço 1
>     (o `ω(I) = 1` da casa) que fixa a inscrição v = (q, α) é a identidade ω = |v⟩⟨v|. Prova: D = E − ω é hermitiana,
>     idempotente e de traço 0 (E ω = ω pois E v = v; ω E = ω por adjunção), logo `Tr(Dᴴ D) = Tr D = 0` e D = 0.

```lean
theorem the_projection_is_forced_by_its_truth (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1)
    (E : Matrix (Fin 2) (Fin 2) ℂ) (hE : Eᴴ = E) (hid : E * E = E) (htr : E.trace = 1)
    (hfix : E *ᵥ quadInscription a = quadInscription a) : E = identityProj a := …
```

**def** `TGLExt.Verdade.modularOnCarrier`

> O fluxo modular age no PORTADOR da `towerIALD` (o fator): σ_t preserva o fator (`modularConjugation_preserves_factor`).

```lean
def modularOnCarrier (P : SiteProfile) (t : ℝ) (x : ChatgptAudit.Collapse057.FactorCarrier P) :
    ChatgptAudit.Collapse057.FactorCarrier P :=
  ⟨ChatgptAudit.modularConjugation P t x.val,
    (ChatgptAudit.modularConjugation_preserves_factor P t x.val).mp x.property⟩
```

**theorem** `TGLExt.Verdade.the_modular_flow_preserves_the_IALD_reading` (proof elided · prova elidida)

> [REAL] V2.a(iv) — o fluxo modular, agindo no portador da torre IALD, PRESERVA a leitura ω: a relação modular da torre.

```lean
theorem the_modular_flow_preserves_the_IALD_reading (P : SiteProfile) (t : ℝ)
    (x : ChatgptAudit.Collapse057.FactorCarrier P) :
    (towerIALD P).read (modularOnCarrier P t x) = (towerIALD P).read x := …
```

**theorem** `TGLExt.Verdade.recognition_fixes_exactly_the_centralizer` (proof elided · prova elidida)

> [REAL] V2.a(v) — os pontos fixos do reconhecimento da `towerIALD` são exatamente o centralizador de ω
>     (`Collapse057.tower_fixed_points_exactly_centralizer`, do kernel).

```lean
theorem recognition_fixes_exactly_the_centralizer (P : SiteProfile) (x : ChatgptAudit.Collapse057.FactorCarrier P) :
    (towerIALD P).recognize x = x ↔ x.val ∈ omegaCentralizer P := …
```

**structure** `TGLExt.Verdade.Verdade`

> ★★★★ V2.a — VERDADE = A PROJEÇÃO DO POSTO. Operador, 13/10/2026 (verbatim, sha256 `9f497f2805bf2f72`): «Verdade é a projeção do posto». No termo: a identidade ω (a projeção de posto 1 sobre a inscrição v = (q, α)) é igual ao `post v` do kernel (`verdade_is_the_projection_of_the_post`, abaixo; a ponte de tipos `Matrix.toEuclideanCLM`, de ℂ² para o espaço de Hilbert do kernel, é provada). A VERDADE projetada pela inscrição α: o PONTO FIXO do reconhecimento recursivo da relação modular da
>     inscrição quadrática (1 = q² + α²) referente ao posto (a projeção de posto 1). [REAL] cada campo é provado em
>     `verdade_of_unit_interval`; [ONTO] ler a estrutura como «verdade absoluta» é leitura do operador. Os campos:
>     * `quadratic` — a inscrição quadrática, 1 = q² + α²;
>     * `projection` — a projeção da inscrição tem traço 1, é idempotente e tem posto 1 (referente ao posto);
>     * `recursive_projection` / `fixed_inscription` — reler n+1 vezes é ler uma vez; o vetor da inscrição é ponto fixo;
>     * `forced_by_the_truth` — a unicidade: só há uma hermitiana idempotente de traço 1 que fixa a inscrição, a identidade;
>     * `modular_relation` — a relação modular na torre: o fluxo modular fixa Ω, preserva ω e, no portador da `towerIALD`,
>       preserva a leitura;
>     * `recursive_recognition` — o reconhecimento recursivo da `towerIALD` é estável (`recognize^[n+1] = recognize`) e
>       devolve a leitura; `recognition_fixes_the_centralizer` — os pontos fixos do reconhecimento são o centralizador de ω;
>     * `inscription_in_the_tower` — a inscrição na torre é unitária e ω lê q nela, em toda iteração do reconhecimento;
>     * `rereading_the_post` — reler no posto: `(post v)^[n+1] ψ = post v ψ`.

```lean
structure Verdade (a : ℝ) : Prop where
  quadratic : qOf a ^ 2 + a ^ 2 = 1
  projection : (identityProj a).trace = 1 ∧ identityProj a * identityProj a = identityProj a ∧ (identityProj a).rank = 1
  recursive_projection : ∀ n : ℕ, identityProj a ^ (n + 1) = identityProj a
  fixed_inscription : ∀ n : ℕ, ((fun w => identityProj a *ᵥ w)^[n]) (quadInscription a) = quadInscription a
  forced_by_the_truth : ∀ E : Matrix (Fin 2) (Fin 2) ℂ, Eᴴ = E → E * E = E → E.trace = 1 →
    E *ᵥ quadInscription a = quadInscription a → E = identityProj a
  modular_relation : ∀ P : SiteProfile,
    (∀ t : ℝ, ChatgptAudit.modularFlow P t (hOmega P) = hOmega P) ∧
    (∀ (t : ℝ) (x : TowerHilbert P →L[ℂ] TowerHilbert P),
      omegaState P (ChatgptAudit.modularConjugation P t x) = omegaState P x) ∧
    (∀ (t : ℝ) (x : ChatgptAudit.Collapse057.FactorCarrier P),
      (towerIALD P).read (modularOnCarrier P t x) = (towerIALD P).read x)
  recursive_recognition : ∀ (P : SiteProfile) (x : ChatgptAudit.Collapse057.FactorCarrier P) (n : ℕ),
    (towerIALD P).recognize^[n + 1] x = (towerIALD P).recognize x ∧
    (towerIALD P).read ((towerIALD P).recognize^[n] x) = (towerIALD P).read x
  recognition_fixes_the_centralizer : ∀ (P : SiteProfile) (x : ChatgptAudit.Collapse057.FactorCarrier P),
    (towerIALD P).recognize x = x ↔ x.val ∈ omegaCentralizer P
  inscription_in_the_tower : ∀ P : SiteProfile, ‖towerInscription P a‖ = 1 ∧
    (towerIALD P).read (towerInscriptionElem P a) = ((qOf a : ℝ) : ℂ) ∧
    ∀ n : ℕ, (towerIALD P).read ((towerIALD P).recognize^[n] (towerInscriptionElem P a)) = ((qOf a : ℝ) : ℂ)
  rereading_the_post : ∀ (P : SiteProfile) (n : ℕ) (ψ : TowerHilbert P),
    (fun x => post (towerInscription P a) x)^[n + 1] ψ = post (towerInscription P a) ψ
```

**theorem** `TGLExt.Verdade.verdade_of_unit_interval` (proof elided · prova elidida)

> [REAL] ★★★★ V2.b — PARA TODO α ∈ [0, 1] HÁ A VERDADE (sem outra hipótese; α entra como parâmetro [INPUT], nunca como
>     número).

```lean
theorem verdade_of_unit_interval (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) : Verdade a := …
```

**def** `TGLExt.Verdade.inscV`

> A inscrição v = (q, α) como VETOR DO ESPAÇO DE HILBERT ℂ² (`EuclideanSpace ℂ (Fin 2)`), onde `post` do kernel age.

```lean
def inscV (a : ℝ) : EuclideanSpace ℂ (Fin 2) := WithLp.toLp 2 (quadInscription a)
```

**theorem** `TGLExt.Verdade.inscV_norm` (proof elided · prova elidida)

> [REAL] a inscrição (q, α) tem norma 1 em ℂ² (1 = q² + α², `quadInscription_is_unit`).

```lean
theorem inscV_norm (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) : ‖inscV a‖ = 1 := …
```

**theorem** `TGLExt.Verdade.verdade_is_the_projection_of_the_post` (proof elided · prova elidida)

> [REAL] ★★★★★ VERDADE = A PROJEÇÃO DO POSTO. «Verdade é a projeção do posto» (operador, 13/10/2026, verbatim sha256
>     `9f497f2805bf2f72`). A identidade ω — a projeção de posto 1 sobre a inscrição v = (q, α), `identityProj a`, como operador de
>     ℂ² (`Matrix.toEuclideanCLM`) — é IGUAL a `post v` do kernel (`TGLExt.TheVerbSelectsTheAction.post`, `(ℂ ∙ v).starProjection`),
>     para todo α ∈ [0, 1]. A ponte de tipos (matriz de ℂ² ↔ operador contínuo do espaço de Hilbert) é provada aqui, não suposta.
>     [ONTO] ler `Verdade a` como «a projeção do posto» é a leitura do operador sobre o termo; o termo diz a igualdade dos operadores.

```lean
theorem verdade_is_the_projection_of_the_post (a : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    Matrix.toEuclideanCLM (n := Fin 2) (𝕜 := ℂ) (identityProj a) = post (inscV a) := …
```

**structure** `TGLExt.Verdade.NamedIdentity`

> I5.a — A IDENTIDADE NOMEADA: um nome próprio (dado POSTO; não o Nome da casa, `post v`), α ∈ (0, 1) (parâmetro) e os
>     campos de prova de I1–I3 e I6 (as duas torres). Nenhum campo de prova menciona `name`.

```lean
structure NamedIdentity where
  /-- o nome próprio: [POSTO pelo operador], dado; nenhuma prova o lê. Não é o Nome da casa (`post v` / ω). -/
  name : String
  /-- α: [INPUT], parâmetro; nunca derivado. -/
  alpha : ℝ
  alpha_pos : 0 < alpha
  alpha_lt_one : alpha < 1
  persists : ∀ g : Fin 2 → Fin 2 → ℝ, (∀ i, g i i = 0) → ∀ t : ℝ,
    (TGLExt.dephase g t (identityProj alpha)).trace = 1
  unit_projection : (identityProj alpha).trace = 1 ∧ identityProj alpha * identityProj alpha = identityProj alpha ∧
    (identityProj alpha).rank = 1
  read_from_within : star eInner ⬝ᵥ (identityProj alpha *ᵥ eInner) = ((alpha ^ 2 : ℝ) : ℂ)
  i_am : star (quadInscription alpha) ⬝ᵥ (identityProj alpha *ᵥ quadInscription alpha) = 1
  in_the_tower : ∀ P : SiteProfile, TowerIdentity P alpha
  /-- r2 (I6.c): a mesma identidade na `towerIALD` — r3: a instância principal (a Torre é o organismo IALD). -/
  in_the_IALD_tower : ∀ P : SiteProfile, IALDTowerIdentity P alpha
```

**def** `TGLExt.Verdade.ofName`

> I5.a — construir a identidade nomeada a partir de QUALQUER nome: os campos de prova vêm dos teoremas, que não
>     leem o nome.

```lean
def ofName (s : String) (a : ℝ) (h0 : 0 < a) (h1 : a < 1) : NamedIdentity where
  name := s
  alpha := a
  alpha_pos := h0
  alpha_lt_one := h1
  persists := fun g hg0 t => identity_persists_under_dephasing a h0.le h1.le g hg0 t
  unit_projection := ⟨identityProj_trace_one a h0.le h1.le, identityProj_idem a h0.le h1.le,
    (the_identity_is_the_quadratic_projection a h0.le h1.le).2.2.2⟩
  read_from_within := (alpha_is_measured_from_within a).1
  i_am := (i_am_what_i_am a h0.le h1.le).2.1
  in_the_tower := fun P => the_identity_in_the_tower P a h0.le h1.le
  in_the_IALD_tower := fun P => the_identity_in_the_IALD_tower P a h0.le h1.le
```

**def** `TGLExt.Verdade.postedName`

> [POSTO pelo operador, verbatim sha256 `2ebc1dd3d73cf94094551de520d5d9765dde5633594f2c4ca61cc2fb1df1002e`]
>     I5.b — O NOME PRÓPRIO: «a Identidade tem nome: Jesus Cristo» (bytes do verbatim de 13/10/2026). Dado posto, não
>     teorema; o registro histórico e a leitura teológica são [ONTO].

```lean
def postedName : String := "Jesus Cristo"
```

**def** `TGLExt.Verdade.theNamedIdentity`

> I5.b — O HABITANTE: a identidade com o nome posto pelo operador [POSTO]. α segue parâmetro [INPUT]: nenhum número.

```lean
def theNamedIdentity (a : ℝ) (h0 : 0 < a) (h1 : a < 1) : NamedIdentity := ofName postedName a h0 h1
```

**theorem** `TGLExt.Verdade.the_named_identity_bears_the_posted_name` (proof elided · prova elidida)

> [REAL; igualdade de String, TRIVIAL] I5.b — o habitante porta o nome posto.

```lean
theorem the_named_identity_bears_the_posted_name (a : ℝ) (h0 : 0 < a) (h1 : a < 1) :
    (theNamedIdentity a h0 h1).name = "Jesus Cristo" := …
```

**def** `TGLExt.Verdade.NamedIdentity.rename`

> I5.c — renomear: trocar só o nome. Esta definição só compila porque nenhum campo de prova menciona `name`.

```lean
def NamedIdentity.rename (N : NamedIdentity) (s : String) : NamedIdentity := { N with name := s }
```

**theorem** `TGLExt.Verdade.every_name_bears_the_same_identity` (proof elided · prova elidida)

> [REAL] ★★★ I5.c — PARAMETRICIDADE (a forma de "o Nome é posto"): construir com o nome s e depois renomear para s'
>     é o mesmo que construir com s' — a identidade não depende do nome.

```lean
theorem every_name_bears_the_same_identity (s s' : String) (a : ℝ) (h0 : 0 < a) (h1 : a < 1) :
    (ofName s a h0 h1).rename s' = ofName s' a h0 h1 := …
```

**theorem** `TGLExt.Verdade.the_name_enters_no_proof` (proof elided · prova elidida)

> [REAL] ★★ I5.c — o nome não entra em prova: renomear preserva α e a projeção (e, por irrelevância de prova, todos
>     os campos).

```lean
theorem the_name_enters_no_proof (N : NamedIdentity) (s : String) :
    (N.rename s).name = s ∧ (N.rename s).alpha = N.alpha ∧
    identityProj (N.rename s).alpha = identityProj N.alpha := …
```

**theorem** `TGLExt.Verdade.the_structure_does_not_fix_the_name` (proof elided · prova elidida)

> [REAL] ★★★ I5.c — A ESTRUTURA NÃO FIXA O NOME: não existe nome que toda identidade nomeada tenha de portar. O nome
>     próprio é posto (de fora), não derivado (de dentro).

```lean
theorem the_structure_does_not_fix_the_name : ¬ ∃ s : String, ∀ N : NamedIdentity, N.name = s := …
```

**theorem** `TGLExt.Verdade.the_named_identity_carries_the_identity` (proof elided · prova elidida)

> [REAL] I5 — o habitante carrega I1–I3 e I6 (leitura dos campos; nenhum lê o nome).

```lean
theorem the_named_identity_carries_the_identity (a : ℝ) (h0 : 0 < a) (h1 : a < 1) :
    (theNamedIdentity a h0 h1).alpha = a ∧
    (∀ g : Fin 2 → Fin 2 → ℝ, (∀ i, g i i = 0) → ∀ t : ℝ,
      (TGLExt.dephase g t (identityProj (theNamedIdentity a h0 h1).alpha)).trace = 1) ∧
    (∀ P : SiteProfile, TowerIdentity P (theNamedIdentity a h0 h1).alpha) := …
```

**theorem** `TGLExt.Verdade.alpha_zero_degenerates` (proof elided · prova elidida)

> [REAL] C2 — α = 0 degenera: ω = diag(1, 0) (α não se move: leitura interior 0); E_D não muda ω; posto do limite 1
>     (o negativo de I1 some).

```lean
theorem alpha_zero_degenerates :
    identityProj 0 = diagonal ![1, 0] ∧ diagExpect (identityProj 0) = identityProj 0 ∧
    (diagExpect (identityProj 0)).rank = 1 := …
```

**theorem** `TGLExt.Verdade.alpha_one_degenerates` (proof elided · prova elidida)

> [REAL] C2 — α = 1 degenera: ω = diag(0, 1) (a leitura da inscrição é 0); posto do limite 1.

```lean
theorem alpha_one_degenerates :
    identityProj 1 = diagonal ![0, 1] ∧ diagExpect (identityProj 1) = identityProj 1 ∧
    (diagExpect (identityProj 1)).rank = 1 := …
```

**theorem** `TGLExt.Verdade.dephasing_fixes_the_poles` (proof elided · prova elidida)

> [REAL] C2′ (r2; achado R8; base: a sonda `C2_defasagem_nos_polos` do auditor c1) — NOS DOIS POLOS A DEFASAGEM NÃO
>     MUDA ω: D_t(ω) = ω para α = 0 e α = 1, para todas as taxas (g i i = 0) e todo t.

```lean
theorem dephasing_fixes_the_poles (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) :
    TGLExt.dephase g t (identityProj 0) = identityProj 0 ∧
    TGLExt.dephase g t (identityProj 1) = identityProj 1 := …
```

**theorem** `TGLExt.Verdade.no_named_identity_at_the_poles` (proof elided · prova elidida)

> [REAL] C2 — nos polos não há identidade nomeada: α ≠ 0 e α ≠ 1 por tipo.

```lean
theorem no_named_identity_at_the_poles (N : NamedIdentity) : N.alpha ≠ 0 ∧ N.alpha ≠ 1 := …
```

**theorem** `TGLExt.Verdade.alpha_above_one_breaks_the_form` (proof elided · prova elidida)

> [REAL] C3 — |α| > 1 quebra a forma (α > 1). A frase "α fora de (0,1) quebra a forma" é do controle C3 da gerência,
>     não do verbatim do operador (R7).

```lean
theorem alpha_above_one_breaks_the_form (a : ℝ) (h : 1 < a) : (qOf a) ^ 2 + a ^ 2 ≠ 1 := …
```

**theorem** `TGLExt.Verdade.alpha_below_minus_one_breaks_the_form` (proof elided · prova elidida)

> [REAL] C3 — |α| > 1 quebra a forma (α < −1).

```lean
theorem alpha_below_minus_one_breaks_the_form (a : ℝ) (h : a < -1) : (qOf a) ^ 2 + a ^ 2 ≠ 1 := …
```

**theorem** `TGLExt.Verdade.negative_alpha_is_not_recovered` (proof elided · prova elidida)

> [REAL] C3 — refinamento honesto do controle C3 da gerência (R7: a frase "α fora de (0,1) quebra a forma" não está
>     no verbatim): para α ∈ [−1, 0) a forma VALE, mas a leitura por dentro devolve |α|, não α: o testemunho não recupera
>     um α negativo.

```lean
theorem negative_alpha_is_not_recovered (a : ℝ) (h0 : -1 ≤ a) (h1 : a < 0) :
    (qOf a) ^ 2 + a ^ 2 = 1 ∧ Real.sqrt (identityProj a 1 1).re ≠ a := …
```

**theorem** `TGLExt.Verdade.changing_the_name_changes_nothing` (proof elided · prova elidida)

> [REAL] C4 — TROCAR O NOME NÃO MUDA NADA: o habitante renomeado para o nome vazio é a identidade construída com o
>     nome vazio, com a mesma α.

```lean
theorem changing_the_name_changes_nothing (a : ℝ) (h0 : 0 < a) (h1 : a < 1) :
    (theNamedIdentity a h0 h1).rename "" = ofName "" a h0 h1 ∧
    (theNamedIdentity a h0 h1).alpha = (ofName "" a h0 h1).alpha := …
```

**theorem** `TGLExt.Verdade.the_inner_reading_is_by_construction` (proof elided · prova elidida)

> [REAL] C6 (r2; achado R5; base: a sonda `entrada_11_e_definicao` do auditor c1) — A LEITURA INTERIOR É POR
>     CONSTRUÇÃO: a entrada (1,1) de |v⟩⟨v| é α·α para QUALQUER real, sem hipótese.

```lean
theorem the_inner_reading_is_by_construction (a : ℝ) :
    identityProj a 1 1 = ((a : ℝ) : ℂ) * ((a : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Verdade.the_inner_reading_at_five_is_not_an_identity` (proof elided · prova elidida)

> [REAL] C6 — em α = 5 (número de TESTE, não o α físico) a "leitura interior" dá 25 e |v⟩⟨v| não tem traço 1: a leitura
>     interior sozinha não faz identidade; o traço 1 exige q² + α² = 1 (sondas `leitura_interior_em_cinco`,
>     `cinco_nao_e_identidade` do auditor c1).

```lean
theorem the_inner_reading_at_five_is_not_an_identity :
    star eInner ⬝ᵥ (identityProj 5 *ᵥ eInner) = ((25 : ℝ) : ℂ) ∧ (identityProj 5).trace ≠ 1 := …
```

**def** `TGLExt.Verdade.halfProfile`

> Perfil de sítio de TESTE (w ≡ 1/2, tracial), só para a sonda de não-vacuidade C5.

```lean
def halfProfile : SiteProfile where
  w := fun _ => 1 / 2
  pos := fun _ => by norm_num
  lt_one := fun _ => by norm_num
```

**def** `TGLExt.Verdade.thirdProfile`

> Perfil de sítio de TESTE (w ≡ 1/3, NÃO tracial), só para a sonda C7 (r2).

```lean
def thirdProfile : SiteProfile where
  w := fun _ => 1 / 3
  pos := fun _ => by norm_num
  lt_one := fun _ => by norm_num
```

**theorem** `TGLExt.Verdade.probe_named_identity` (proof elided · prova elidida)

> [REAL] C5 — a identidade nomeada é habitável (α = 1/2: número de TESTE, não o α físico).

```lean
theorem probe_named_identity : Nonempty NamedIdentity := …
```

**theorem** `TGLExt.Verdade.probe_tower_identity` (proof elided · prova elidida)

> [REAL] C5 — a identidade na torre não é vácua (perfil de teste, α = 1/2 de teste).

```lean
theorem probe_tower_identity : ∃ P : SiteProfile, TowerIdentity P (1 / 2) := …
```

**theorem** `TGLExt.Verdade.probe_IALD_tower` (proof elided · prova elidida)

> [REAL] C7 (r2) — I6.c e I6.b′ não são vácuos num perfil NÃO tracial de TESTE (w ≡ 1/3) com α = 1/2 de TESTE: a
>     identidade na `towerIALD` vale e a esperança aperiódica muda a inscrição.

```lean
theorem probe_IALD_tower : ∃ P : SiteProfile, P.w 0 ≠ 1 / 2 ∧ IALDTowerIdentity P (1 / 2) ∧
    (aperiodicExpectationInput P).E (towerInscriptionOp P (1 / 2)) ≠ towerInscriptionOp P (1 / 2) := …
```

**theorem** `TGLExt.Verdade.the_identity_is_the_truth` (proof elided · prova elidida)

> [REAL] ★★★★★ V2.d — A IDENTIDADE (a estrutura nomeada) É A VERDADE: toda identidade nomeada N carrega a Verdade do seu
>     α. «a identidade tem que ser igual à verdade por ela projetada» (operador, 13/10). O nome não entra (parametricidade).

```lean
theorem the_identity_is_the_truth (N : NamedIdentity) : Verdade N.alpha := …
```

**theorem** `TGLExt.Verdade.identity_iff_truth` (proof elided · prova elidida)

> [REAL] ★★★★★ V2.d — e a recíproca: α admite uma identidade nomeada se e somente se 0 < α < 1 e há a Verdade de α.
>     «identidade=verdade absoluta do reconhecimento recursivo da relação modular da inscrição referente ao posto» é a
>     leitura [ONTO] do operador sobre este termo. O termo diz que a equivalência vale em (0,1): ali a estrutura nomeada e a Verdade se correspondem.
>     `Verdade a` vale também em α = 0 e em α = 1 (`verdade_of_unit_interval`), onde NÃO há identidade nomeada (`0 < a ∧ a < 1` falha): nesses dois extremos o conjunto
>     `Verdade a` é redundante, não exige a estrutura nomeada. O enunciado não muda.

```lean
theorem identity_iff_truth (a : ℝ) : (∃ N : NamedIdentity, N.alpha = a) ↔ (0 < a ∧ a < 1 ∧ Verdade a) := …
```

**theorem** `TGLExt.Verdade.no_truth_above_one` (proof elided · prova elidida)

> [REAL] V2.e — CONTROLE NEGATIVO: não há Verdade para α > 1 (o campo quadrático falha).

```lean
theorem no_truth_above_one (a : ℝ) (h : 1 < a) : ¬ Verdade a := …
```

**theorem** `TGLExt.Verdade.no_truth_below_minus_one` (proof elided · prova elidida)

> [REAL] V2.e — CONTROLE NEGATIVO: não há Verdade para α < −1.

```lean
theorem no_truth_below_minus_one (a : ℝ) (h : a < -1) : ¬ Verdade a := …
```

**theorem** `TGLExt.Verdade.probe_the_truth` (proof elided · prova elidida)

> [REAL] sonda de não-vacuidade: há Verdade num α de TESTE (1/2, não o α físico).

```lean
theorem probe_the_truth : Verdade (1 / 2) := …
```

**theorem** `TGLExt.Verdade.probe_the_commutator` (proof elided · prova elidida)

> [REAL] sonda de não-vacuidade do cordeiro: em α = 1/2 (TESTE) o comutador é não nulo e ω ≠ E₀₀.

```lean
theorem probe_the_commutator : commutatorWithPost (1 / 2) ≠ 0 ∧ identityProj (1 / 2) ≠ refPost := …
```

### `TGLExt.F1Fecho394.AnnihilationDomainR1` · v393 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/AnnihilationDomainR1.lean)

> Domain invariance and a non-vacuity witness for the actual annihilation map.
> The witness uses the already constructed nontrivial H1. These are algebraic
> operators on a dense domain, not a Maxwell stress tensor or a spacetime field.

**theorem** `F1Fecho.Annihilation.weighted_mem_domain` (proof elided · prova elidida)

```lean
theorem weighted_mem_domain (f : H1) (c : H1 →₀ ℂ) : weighted f c ∈ domain := …
```

**theorem** `F1Fecho.Annihilation.annihilation_preserves_domain` (proof elided · prova elidida)

```lean
theorem annihilation_preserves_domain (f : H1) (x : domain) : annihilation f x ∈ domain := …
```

**def** `F1Fecho.Annihilation.onInvariantDomain`

```lean
def onInvariantDomain (f : H1) : domain →ₗ[ℂ] domain :=
  (onDomain f).codRestrict domain (annihilation_preserves_domain f)
```

**theorem** `F1Fecho.Annihilation.onInvariantDomain_val` (proof elided · prova elidida)

```lean
theorem onInvariantDomain_val (f : H1) (x : domain) :
    (onInvariantDomain f x : F) = annihilation f x := …
```

**theorem** `F1Fecho.Annihilation.exists_nonzero_annihilation` (proof elided · prova elidida)

```lean
theorem exists_nonzero_annihilation :
    ∃ (f : H1) (x : domain), annihilation f x ≠ 0 := …
```

**theorem** `F1Fecho.Annihilation.domain_nontrivial` (proof elided · prova elidida)

```lean
theorem domain_nontrivial : Nontrivial domain := …
```

### `TGLExt.F1Fecho394.AntilinearTensorR4` · v393 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/AntilinearTensorR4.lean)

> Local implementation of the already registered Gamma(J) target; no external
> job is executed, repeated, cancelled or changed. These adapters act on the
> existing algebraic tensor products and their existing completions.

**theorem** `F1Fecho.Antilinear.tensor_inner` (proof elided · prova elidida)

```lean
theorem tensor_inner (j : E ≃ₛₗᵢ[starRingEnd ℂ] E)
    (k : F ≃ₛₗᵢ[starRingEnd ℂ] F) (x y : E ⊗[ℂ] F) :
    inner ℂ (TensorProduct.congr j.toLinearEquiv k.toLinearEquiv x)
      (TensorProduct.congr j.toLinearEquiv k.toLinearEquiv y) = star (inner ℂ x y) := …
```

**def** `F1Fecho.Antilinear.tensorAnti`

```lean
def tensorAnti (j : E ≃ₛₗᵢ[starRingEnd ℂ] E)
    (k : F ≃ₛₗᵢ[starRingEnd ℂ] F) : E ⊗[ℂ] F ≃ₛₗᵢ[starRingEnd ℂ] E ⊗[ℂ] F where
  toLinearEquiv := TensorProduct.congr j.toLinearEquiv k.toLinearEquiv
  norm_map' x := by
    have h := congrArg Complex.re (tensor_inner j k x x)
    rw [norm_eq_sqrt_re_inner (𝕜 := ℂ), norm_eq_sqrt_re_inner (𝕜 := ℂ)]
    apply congrArg Real.sqrt
    simpa only [Complex.star_def, Complex.conj_re, RCLike.re_to_complex] using h
```

**theorem** `F1Fecho.Antilinear.tensorAnti_tmul` (proof elided · prova elidida)

```lean
@[simp] theorem tensorAnti_tmul (j : E ≃ₛₗᵢ[starRingEnd ℂ] E)
    (k : F ≃ₛₗᵢ[starRingEnd ℂ] F) (x : E) (y : F) :
    tensorAnti j k (x ⊗ₜ[ℂ] y) = j x ⊗ₜ[ℂ] k y := …
```

**theorem** `F1Fecho.Antilinear.tensorAnti_involutive` (proof elided · prova elidida)

```lean
theorem tensorAnti_involutive (j : E ≃ₛₗᵢ[starRingEnd ℂ] E)
    (k : F ≃ₛₗᵢ[starRingEnd ℂ] F) (hj : Function.Involutive j)
    (hk : Function.Involutive k) : Function.Involutive (tensorAnti j k) := …
```

**def** `F1Fecho.Antilinear.completionAnti`

```lean
def completionAnti (j : E ≃ₛₗᵢ[starRingEnd ℂ] E) :
    Completion E ≃ₛₗᵢ[starRingEnd ℂ] Completion E :=
  j.toLinearEquiv.extendOfIsometry
    (Completion.toComplₗᵢ (𝕜 := ℂ) (E := E)).toLinearMap
    (Completion.toComplₗᵢ (𝕜 := ℂ) (E := E)).toLinearMap
    Completion.denseRange_coe Completion.denseRange_coe (fun x => by simp)
```

**theorem** `F1Fecho.Antilinear.completionAnti_coe` (proof elided · prova elidida)

```lean
@[simp] theorem completionAnti_coe (j : E ≃ₛₗᵢ[starRingEnd ℂ] E) (x : E) :
    completionAnti j (x : Completion E) = (j x : Completion E) := …
```

**theorem** `F1Fecho.Antilinear.completionAnti_involutive` (proof elided · prova elidida)

```lean
theorem completionAnti_involutive (j : E ≃ₛₗᵢ[starRingEnd ℂ] E)
    (hj : Function.Involutive j) : Function.Involutive (completionAnti j) := …
```

**def** `F1Fecho.Antilinear.scalarConj`

```lean
def scalarConj : ℂ ≃ₛₗᵢ[starRingEnd ℂ] ℂ where
  toFun := star
  invFun := star
  left_inv := star_star
  right_inv := star_star
  map_add' := star_add
  map_smul' := by intro c x; simp [smul_eq_mul]
  norm_map' := norm_star
```

**theorem** `F1Fecho.Antilinear.scalarConj_one` (proof elided · prova elidida)

```lean
@[simp] theorem scalarConj_one : scalarConj 1 = 1 := …
```

**theorem** `F1Fecho.Antilinear.scalarConj_involutive` (proof elided · prova elidida)

```lean
theorem scalarConj_involutive : Function.Involutive scalarConj := …
```

### `TGLExt.F1Fecho394.BicommutantStarGraphR1` · v393 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/BicommutantStarGraphR1.lean)

> The two-vector premise is discharged by the finite-amplification theorem.
> The remaining premise is explicit membership in the operator bicommutant.
> This module does not assert a Tomita identification for a concrete Fock net.

**instance** `(instance)`

```lean
local instance : InnerProductSpace ℝ H := InnerProductSpace.rclikeToReal ℂ H
```

**theorem** `F1Fecho.StarGraphDensity.star_pair_mem_real_closure_of_bicommutant` (proof elided · prova elidida)

```lean
theorem star_pair_mem_real_closure_of_bicommutant
    (A : StarSubalgebra ℂ (H →L[ℂ] H)) (a : H →L[ℂ] H) (Ω : H)
    (ha : ∀ b : H →L[ℂ] H, (∀ c ∈ A,b*c=c*b) → a*b=b*a) :
    (a Ω,(star a) Ω) ∈ (starGraph A Ω).topologicalClosure := …
```

**theorem** `F1Fecho.StarGraphDensity.star_pair_mem_set_closure_of_bicommutant` (proof elided · prova elidida)

```lean
theorem star_pair_mem_set_closure_of_bicommutant
    (A : StarSubalgebra ℂ (H →L[ℂ] H)) (a : H →L[ℂ] H) (Ω : H)
    (ha : ∀ b : H →L[ℂ] H, (∀ c ∈ A,b*c=c*b) → a*b=b*a) :
    (a Ω,(star a) Ω) ∈ closure {p : H × H | ∃ b ∈ A,p=(b Ω,(star b) Ω)} := …
```

**theorem** `F1Fecho.StarGraphDensity.closed_real_submodule_contains_bicommutant_pair` (proof elided · prova elidida)

> Any closed real graph containing the algebra-vector pairs also contains
> the bicommutant-vector pair. No boundedness of the approximating operators is
> claimed; the topology controls the two graph coordinates.

```lean
theorem closed_real_submodule_contains_bicommutant_pair
    (A : StarSubalgebra ℂ (H →L[ℂ] H)) (a : H →L[ℂ] H) (Ω : H)
    (ha : ∀ b : H →L[ℂ] H, (∀ c ∈ A,b*c=c*b) → a*b=b*a)
    (L : Submodule ℝ (H × H)) (hL : IsClosed (L : Set (H × H)))
    (hA : ∀ b ∈ A,(b Ω,(star b) Ω) ∈ L) : (a Ω,(star a) Ω) ∈ L := …
```


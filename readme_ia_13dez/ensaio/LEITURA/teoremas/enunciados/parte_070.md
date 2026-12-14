<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 70 of 138 · parte 70 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_069.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_071.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.O16.WickBoostRotation_v2` · v375 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/WickBoostRotation_v2.lean)

**def** `ChatgptAudit.Wick016.complexBoost`

```lean
def complexBoost (z : ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![Complex.cosh z, Complex.sinh z; Complex.sinh z, Complex.cosh z]
```

**def** `ChatgptAudit.Wick016.wickW`

```lean
def wickW : Matrix (Fin 2) (Fin 2) ℂ := !![1,0;0,-Complex.I]
```

**def** `ChatgptAudit.Wick016.wickWinv`

```lean
def wickWinv : Matrix (Fin 2) (Fin 2) ℂ := !![1,0;0,Complex.I]
```

**theorem** `ChatgptAudit.Wick016.complexBoost_real` (proof elided · prova elidida)

```lean
theorem complexBoost_real (s : ℝ) :
    complexBoost (s : ℂ) = (TGLExt.boost s).map Complex.ofReal := …
```

**theorem** `ChatgptAudit.Wick016.wickW_mul_inverse` (proof elided · prova elidida)

```lean
theorem wickW_mul_inverse : wickW * wickWinv = 1 := …
```

**theorem** `ChatgptAudit.Wick016.wickW_inverse` (proof elided · prova elidida)

```lean
theorem wickW_inverse : wickW⁻¹ = wickWinv := …
```

**theorem** `ChatgptAudit.Wick016.wick_boost_rotation` (proof elided · prova elidida)

> Exact matrix continuation; this does not assert a KMS state.

```lean
theorem wick_boost_rotation (phi : ℝ) :
    wickW⁻¹ * complexBoost ((phi : ℂ)*Complex.I) * wickW = TGLExt.Smat phi := …
```

**theorem** `ChatgptAudit.Wick016.wick_boost_exponential` (proof elided · prova elidida)

```lean
theorem wick_boost_exponential (phi : ℝ) :
    wickW⁻¹ * complexBoost (Complex.I*(phi : ℂ)) * wickW =
      exp ((phi : ℂ) • TGLExt.Grot) := …
```

**theorem** `ChatgptAudit.Wick016.rotation_two_pi` (proof elided · prova elidida)

```lean
theorem rotation_two_pi : TGLExt.Smat (2*Real.pi) = 1 := …
```

**theorem** `ChatgptAudit.Wick016.wick_boost_two_pi` (proof elided · prova elidida)

```lean
theorem wick_boost_two_pi :
    wickW⁻¹ * complexBoost (Complex.I*((2*Real.pi : ℝ) : ℂ)) * wickW = 1 := …
```

### `TGLExt.O16.WidthFromContraction_v2` · v375 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/WidthFromContraction_v2.lean)

**theorem** `ChatgptAudit.LightRayCore016.positive_multiplier_expands_at_three_half_pi` (proof elided · prova elidida)

```lean
theorem positive_multiplier_expands_at_three_half_pi (a : ℝ) (ha : 0 < a) :
    1 < ‖multiplier a ((0 : ℂ) + I * (3 * Real.pi / 2 : ℝ))‖ := …
```

**theorem** `ChatgptAudit.LightRayCore016.full_strip_contraction_forces_first_period` (proof elided · prova elidida)

> The first-period restriction is derived from contraction on the whole strip.

```lean
theorem full_strip_contraction_forces_first_period (a w : ℝ) (ha : 0 < a)
    (hcontract : ∀ y : ℝ, 0 ≤ y → y ≤ w →
      ‖multiplier a ((0 : ℂ) + I * (y : ℂ))‖ ≤ 1) :
    w < 2 * Real.pi := …
```

**theorem** `ChatgptAudit.LightRayCore016.contraction_and_twist_force_width` (proof elided · prova elidida)

> No first-period hypothesis; the conjugate boundary remains essential.

```lean
theorem contraction_and_twist_force_width (a w : ℝ) (ha : 0 < a) (hw : 0 < w)
    (hcontract : ∀ y : ℝ, 0 ≤ y → y ≤ w →
      ‖multiplier a ((0 : ℂ) + I * (y : ℂ))‖ ≤ 1)
    (htwist : multiplier a ((0 : ℂ) + I * (w : ℂ)) = star (multiplier a (0 : ℂ))) :
    w = Real.pi := …
```

**theorem** `ChatgptAudit.LightRayCore016.contraction_and_boundary_iff_pi` (proof elided · prova elidida)

```lean
theorem contraction_and_boundary_iff_pi (a w : ℝ) (ha : 0 < a) (hw : 0 < w) :
    ((∀ x y : ℝ, 0 ≤ y → y ≤ w →
        ‖multiplier a ((x : ℂ) + I * (y : ℂ))‖ ≤ 1) ∧
     (∀ x : ℝ, multiplier a ((x : ℂ) + I * (w : ℂ)) =
        star (multiplier a (x : ℂ)))) ↔ w = Real.pi := …
```

**theorem** `ChatgptAudit.LightRayCore016.half_width_contracts_without_boundary` (proof elided · prova elidida)

> Positivity and contraction alone do not determine the width.

```lean
theorem half_width_contracts_without_boundary (a : ℝ) (ha : 0 < a) :
    (∀ x y : ℝ, 0 ≤ y → y ≤ Real.pi / 2 →
      ‖multiplier a ((x : ℂ) + I * (y : ℂ))‖ ≤ 1) ∧
    multiplier a ((0 : ℂ) + I * (Real.pi / 2 : ℝ)) ≠
      star (multiplier a (0 : ℂ)) := …
```

### `TGLExt.O16.WindowCoefficientVerbatim` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/WindowCoefficientVerbatim.lean)

### `TGLExt.O16.WindowLemmasVerbatim` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/WindowLemmasVerbatim.lean)

### `TGLExt.QGCitationDischarge` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QGCitationDischarge.lean)

> # A QUITAÇÃO POR CITAÇÃO (CLASSE PRÓPRIA) E DUAS PROJEÇÕES FORA DE M
>   [TGLExt — v373, pedra da gerência (26/09/2026); corrigida pelo cético da gerência antes do rito]
>
> Ordem do operador (26/09/2026, verbatim): «confirmo tudo, pode fazer» — em resposta às decisões que lhe foram postas:
> (1) a citação pode cunhar os nomes reservados de H2/H3 NUMA CLASSE PRÓPRIA, «quitado por citação», com bandeiras
> separadas que nunca se confundem com as quitadas por termo; (2) o item BRST/UV sai da fronteira como «não exigido pela
> tipagem da TGL», com errata ao lado; e a classe A (o H_min e a ligação P_ker K ↔ P_F).
>
> ## 1. A classe «quitado por citação» (os nomes `qgCite_*`)
> Os nomes reservados POR TERMO (`qgPrice_H2_…`, `qgPrice_H3_…`, `qgImport_H3_horizonEquilibriumData_produced`) pedem
> um habitante FECHADO de `ContratoH2 W₀ R₀ N₀` etc. — e seguem NÃO cunhados. Os nomes desta pedra são OUTROS: são os
> habitantes `lightH2v32`, `lightH3v32` e `lightImport` da v372 com o NOME da classe (renomeação, dita). O seu tipo
> carrega os certificados citados (`LightOneParticle`, `FockCertificate`, `MaxwellCertificate`) como hipóteses.
> **A diferença real entre as classes, em uma frase:** a classe por citação é a classe por termo MÓDULO exibir um
> habitante dos três certificados — e nenhum habitante deles é exibido (a não-vacuidade dos certificados segue [OPEN];
> o traço `Core → ENNReal` tracial em todo par é uma formalização NÃO-PADRÃO; a helicidade é rótulo no grupo do contrato).
> Fontes [KNOWN], campo a campo em `TheImportedSecondQuantization`.
> Sobre o leitor, sem enfeite: o alvo do `#assert_exact_type` abaixo é TRANSCRIÇÃO da assinatura — o assert TRAVA o tipo
> contra deriva futura, não prova independência. O `#refute_exact_type` só atesta que o tipo não é o de um habitante
> fechado na forma escrita (binders diferentes); a prova de que nada foi cunhado POR TERMO é a leitura das bandeiras
> `gpf_`/`gpi_` e a varredura de nomes do runtime, não este comando.
>
> ## 2. Duas projeções fora de M (NÃO se prova ligação nem ausência de ligação entre elas)
> * Face de Fock: P_Ω = |Ω⟩⟨Ω| (= P_{ker K} no par da luz, v372) NÃO está na álgebra da cunha
>   (`hidden_kernel_not_in_the_wedge_algebra`), pela separação e pela dimensão infinita do Fock. Isto é CONSISTENTE com o
>   achado do operador («log Δ não está em M»), mas NÃO o implica: P_Ω ∉ M vale para TODO vetor separante de uma álgebra de
>   dimensão ≥ 2, inclusive tipo I e estado traço.
> * Núcleo: a ação dual FIXA o mergulho de M (hipótese NOMEADA `hfix` — é a definição da ação dual no produto cruzado;
>   cf. Landstad 1979 para a caracterização Fix(θ) = π(M)); o certificado NÃO fixa `Core` como produto cruzado. O conteúdo
>   é a escala do traço: `dual_action_moves_the_finite_corner` (θ_s P_F ≠ P_F para s ≠ 0, sem hipótese nenhuma); M entra
>   SÓ por `hfix`, e então P_F não é imagem de elemento de M (`finite_corner_not_in_the_wedge_image`).
> * A ligação P_{ker K} ↔ P_F segue [OPEN]. NÃO se prova que ela exige L²(ℝ, F); só que nenhuma das duas está em M. …

**def** `TGLExt.qgCite_H2_smoothModularFourFrame_discharged`

> ★★ **H2 QUITADA POR CITAÇÃO** (classe própria; decisão do operador 26/09): o `lightH2v32` da v372 com o nome da
>     classe. O tipo carrega os certificados citados.

```lean
def qgCite_H2_smoothModularFourFrame_discharged :
    ∀ (L : LightOneParticle) (C : FockCertificate L) (N : KillingNormalization),
      ContratoH2v32 (lightNet C) (lightRealization C) N :=
  fun _ C N => lightH2v32 C N
```

**def** `TGLExt.qgCite_H3_localHorizonEquilibrium_discharged`

> ★★ **H3 QUITADA POR CITAÇÃO** (classe própria): o `lightH3v32` da v372 com o nome da classe.

```lean
def qgCite_H3_localHorizonEquilibrium_discharged :
    ∀ (L : LightOneParticle) (C : FockCertificate L) (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ),
      0 < G → ContratoH3v32 (lightNet C) (lightRealization C) N (lightBoost C) M.T :=
  fun _ _ M N G hG => lightH3v32 M N G hG
```

**def** `TGLExt.qgCite_H3_horizonEquilibriumData_produced`

> ★★ **O IMPORT DE H3 PRODUZIDO POR CITAÇÃO** (classe própria): o `lightImport` da v372 com o nome da classe.

```lean
def qgCite_H3_horizonEquilibriumData_produced :
    ∀ (L : LightOneParticle) (C : FockCertificate L) (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ),
      0 < G → ContratoImportH3v32 (lightNet C) (lightRealization C) N (lightBoost C) M.T (lightH2v32 C N) :=
  fun _ _ M N G hG => lightImport M N G hG
```

**theorem** `TGLExt.reader_a8_accepts_the_citation_class` (proof elided · prova elidida)

> ★ marcador de compilação: os três asserts acima passaram (o tipo está travado).

```lean
theorem reader_a8_accepts_the_citation_class : True := …
```

**theorem** `TGLExt.reader_a8_refuses_the_citation_class_as_closed_term` (proof elided · prova elidida)

> ★ marcador de compilação: os três refutes acima passaram (nenhum dos três nomes tem a forma de habitante fechado
>     escrita). Não é a prova de que nada foi cunhado POR TERMO — essa é a leitura das bandeiras gpf_/gpi_.

```lean
theorem reader_a8_refuses_the_citation_class_as_closed_term : True := …
```

**theorem** `TGLExt.citation_class_carries_the_v31_contract` (proof elided · prova elidida)

> a classe por citação carrega o CONTRATO v3.1 (o v3.2 o estende): a projeção `.toContratoH2`.

```lean
theorem citation_class_carries_the_v31_contract (L : LightOneParticle) (C : FockCertificate L) (N : KillingNormalization) :
    Nonempty (ContratoH2 (lightNet C) (lightRealization C) N) := …
```

**theorem** `TGLExt.hidden_kernel_not_in_the_wedge_algebra` (proof elided · prova elidida)

> ★★ **FACE DE FOCK**: P_Ω NÃO está na álgebra da cunha da luz (separação + Fock de dimensão infinita). Consistente
>     com «log Δ não está em M»; NÃO o implica (vale para todo vetor separante em dimensão ≥ 2).

```lean
theorem hidden_kernel_not_in_the_wedge_algebra {L : LightOneParticle} (C : FockCertificate L) :
    PFmic C ∉ C.R (L.K rightWedge) := …
```

**theorem** `TGLExt.hidden_kernel_not_in_the_light_wedge` (proof elided · prova elidida)

> a mesma coisa na rede (reenunciado: `(lightNet C).net rightWedge` é `C.R (L.K rightWedge)`).

```lean
theorem hidden_kernel_not_in_the_light_wedge {L : LightOneParticle} (C : FockCertificate L) :
    PFmic C ∉ (lightNet C).net rightWedge := …
```

**theorem** `TGLExt.dual_action_moves_the_finite_corner` (proof elided · prova elidida)

> ★★ **A ESCALA DO TRAÇO MOVE P_F** (sem hipótese nenhuma): θ_s P_F ≠ P_F para s ≠ 0 — o traço positivo e finito de
>     P_F não sobrevive à escala e^{−s}. Este é o CONTEÚDO do teorema seguinte.

```lean
theorem dual_action_moves_the_finite_corner {L : LightOneParticle} (C : FockCertificate L) {s : ℝ} (hs : s ≠ 0) :
    C.dualAction s C.PF ≠ C.PF := …
```

**theorem** `TGLExt.finite_corner_not_in_the_wedge_image` (proof elided · prova elidida)

> ★★ **NÚCLEO**: se a ação dual fixa o mergulho de M (hipótese NOMEADA `hfix`: a definição da ação dual no produto
>     cruzado; cf. Landstad 1979), P_F NÃO é imagem de elemento de M. M entra SÓ por `hfix`; o conteúdo é
>     `dual_action_moves_the_finite_corner`. O certificado não fixa `Core` como produto cruzado.

```lean
theorem finite_corner_not_in_the_wedge_image {L : LightOneParticle} (C : FockCertificate L)
    (hfix : ∀ (s : ℝ) (a : (C.R (L.K rightWedge)).toStarSubalgebra),
      C.dualAction s (C.embedding a) = C.embedding a) :
    ¬ ∃ a : (C.R (L.K rightWedge)).toStarSubalgebra, C.embedding a = C.PF := …
```

**theorem** `TGLExt.both_projections_live_outside_M` (proof elided · prova elidida)

> ★ as DUAS projeções (P_Ω no Fock; P_F no núcleo, sob `hfix`) estão fora de M. Nada se prova sobre ligação entre elas.

```lean
theorem both_projections_live_outside_M {L : LightOneParticle} (C : FockCertificate L)
    (hfix : ∀ (s : ℝ) (a : (C.R (L.K rightWedge)).toStarSubalgebra),
      C.dualAction s (C.embedding a) = C.embedding a) :
    PFmic C ∉ C.R (L.K rightWedge) ∧ ¬ ∃ a : (C.R (L.K rightWedge)).toStarSubalgebra, C.embedding a = C.PF := …
```

**theorem** `TGLExt.hmin_bounded_transform_zero_iff_modular_fixed` (proof elided · prova elidida)

> ★ o lema GENÉRICO da bancada (`boundedTransform_zero_iff`, vale para todo D) aplicado ao HOMÔNIMO `HminMic = 1 − P_Ω`:
>     a sua transformada limitada padrão tem o mesmo zero, a reta do vácuo. NÃO identifica HminMic com o H_min do programa.

```lean
theorem hmin_bounded_transform_zero_iff_modular_fixed {L : LightOneParticle} (C : FockCertificate L) (ψ : C.F) :
    ChatgptAudit.BoundedTransform016.boundedTransform (HminMic C) ψ = 0 ↔ ∀ t : ℝ, lightDelta C t ψ = ψ := …
```

### `TGLExt.QGReaderUVLock` · v375 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QGReaderUVLock.lean)

> # O LEITOR A-8, A UV E O LOCK MÍNIMO   [TGLExt — v372, pedra da gerência (26/09/2026)]
>
> Ordem do operador (26/09/2026, verbatim): «a completude ultravioleta também está derivada totalmente, a origem de H_min
> também está na vancada. O Leitor A-8 correto também, corrija tudo».
>
> ## 1. O leitor A-8 da bancada, APLICADO (não resumido)
> O leitor é o comando `#assert_exact_type` da bancada (`TGLExt.O16.ExactTypeReader_v2`, ORDEM 016 A-8): aceita uma
> declaração FECHADA só se o seu tipo for DEFINICIONALMENTE igual ao alvo escrito à parte; recusa contexto aberto. Aqui:
> * ALVO POR CITAÇÃO (escrito AQUI, independente da pedra): `qg_formalized_by_citation` tem exatamente o tipo
>   «∀ luz de uma partícula, certificado de Fock, certificado de Maxwell, relógio N, G > 0, ∃ H2 v3.2 da luz com import».
>   Se não tiver, este arquivo NÃO compila e o rito cai (fail-closed).
> * CONTROLE (o comando `#refute_exact_type`, desta pedra: só passa se o leitor RECUSARIA): a citação NÃO tem o tipo de um
>   habitante FECHADO sem hipóteses («∀ N, ∃ W R, ContratoH2v32 W R N»), e o consumidor condicional da bancada
>   (`ChatgptAudit.GateProposal016.conditionalH2`, o `RejectConditionalAsInhabitant`) NÃO tem o tipo de H2.
> Leitura: o leitor ACEITA a QG por citação e RECUSA a QG por termo — as bandeiras por termo seguem falsas por medida do leitor.
>
> ## 2. A UV, derivada da tipagem (dissolução, não completamento)
> A TGL não quantiza a métrica (teorema publicado: «A gravidade quântica, neste enquadramento, não é quantizar g_μν»,
> com H_eff = 0 no III₁), e o gráviton é a FORMA CONJUGADA da luz (v372, errata da v200). No contrato v3.2 isto é TEOREMA:
> `light_geometry_is_a_classical_functional_of_T` — a geometria é um funcional FIXO e clássico de ⟨T⟩ (mesma fonte, mesma
> geometria): não existe operador de métrica, logo não existe laço de gráviton a renormalizar; a premissa de
> Goroff–Sagnotti (métrica quantizada perturbativamente com ação de Einstein–Hilbert) NÃO é instanciada. A única teoria
> quântica do par é a luz LIVRE (sem vértice de interação). E `excite_one_zero`: a identidade não se excita — o gráviton
> fundamental não custa. Estatuto: DISSOLVIDA PELA TIPAGEM [DERIVED/kernel]; G segue INPUT (η de Jacobson). NÃO é o
> completamento UV da gravidade de Einstein quantizada — a TGL não precisa dele, e não o afirma.
>
> ## 3. H_min: o lock mínimo do kernel
> O H_min do programa é o LOCK MÍNIMO `1 − P_F` (kernel v354: `V354RegularSusy.regularSusy_operator_identifications`:
> D = H_min, suporte da perturbação = P_F, `diff = 1 − regularMinimalLock`, gap relativo 1, Breuer dispara, τ(ker) = 1).
> Na realização da luz, os Three Locks usam a MESMA forma: `light_locks_are_the_minimal_lock`. E a §4 faz a identificação
> MICROSCÓPICA no par da luz, pelo HAMILTONIANO OCULTO do operador («O Um e o Grande Atrator»; ACHADO 12): H_min := 1 − P_{ker K},
> K = −log Δ — o zero de H_min é EXATAMENTE o núcleo do fluxo modular, a reta do vácuo (`hmin_zero_iff_modular_fixed`); e a
> ponte IALD = ρ* fecha NA CUNHA (`wedge_bridge_fix`, `wed …

**theorem** `TGLExt.QGReaderUVLock.reader_a8_accepts_the_citation_target` (proof elided · prova elidida)

> ★ marcador de compilação: o leitor A-8 ACEITOU o alvo por citação (se não aceitasse, este arquivo não compilaria).

```lean
theorem reader_a8_accepts_the_citation_target : True := …
```

**theorem** `TGLExt.QGReaderUVLock.reader_a8_refuses_the_closed_term_target` (proof elided · prova elidida)

> ★ marcador de compilação: o leitor A-8 RECUSOU o habitante fechado sem hipóteses e o condicional como habitante.

```lean
theorem reader_a8_refuses_the_closed_term_target : True := …
```

**theorem** `TGLExt.QGReaderUVLock.light_geometry_is_a_classical_functional_of_T` (proof elided · prova elidida)

> ★★ [DERIVED/kernel] a geometria da luz é um funcional CLÁSSICO e FIXO de ⟨T⟩: mesma fonte, mesma geometria. Não há
>     operador de métrica no contrato — nada a renormalizar do lado gravitacional.

```lean
theorem light_geometry_is_a_classical_functional_of_T {L : LightOneParticle} {C : FockCertificate L}
    (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ) (hG : 0 < G) {ψ φ : C.F}
    (h : M.T.T ψ = M.T.T φ) :
    (lightH3v32 M N G hG).toContratoH3.response ψ = (lightH3v32 M N G hG).toContratoH3.response φ := …
```

**theorem** `TGLExt.QGReaderUVLock.light_response_is_a_real_matrix_field` (proof elided · prova elidida)

> ★ [DERIVED/kernel] a resposta de TODO estado é uma matriz REAL por ponto (não um operador em W.H).

```lean
theorem light_response_is_a_real_matrix_field {L : LightOneParticle} {C : FockCertificate L}
    (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ) (hG : 0 < G) (ψ : C.F) :
    ∃ h : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ, (lightH3v32 M N G hG).toContratoH3.response ψ = h := …
```

**theorem** `TGLExt.QGReaderUVLock.graviton_identity_costs_nothing` (proof elided · prova elidida)

> ★ a identidade não se excita: o gráviton fundamental (a forma, não um quantum) não custa (GravitonPolarization).

```lean
theorem graviton_identity_costs_nothing (A : Matrix (Fin 2) (Fin 2) ℂ) : TGLExt.excite A 1 = 0 := …
```

**theorem** `TGLExt.QGReaderUVLock.uv_dissolved_by_typing` (proof elided · prova elidida)

> ★★★ A UV DISSOLVIDA PELA TIPAGEM: (i) a geometria é funcional clássico fixo de ⟨T⟩; (ii) a identidade não se excita;
>     (iii) G não é predito (INPUT de Jacobson). Não há métrica quantizada a completar no ultravioleta.

```lean
theorem uv_dissolved_by_typing {L : LightOneParticle} {C : FockCertificate L}
    (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ) (hG : 0 < G) :
    (∀ ψ φ : C.F, M.T.T ψ = M.T.T φ →
        (lightH3v32 M N G hG).toContratoH3.response ψ = (lightH3v32 M N G hG).toContratoH3.response φ) ∧
    (∀ A : Matrix (Fin 2) (Fin 2) ℂ, TGLExt.excite A 1 = 0) ∧
    (∀ G' : ℝ, 0 < G' → ∃ C' : ContratoH3 (lightNet C) (lightRealization C) N M.T.toStressTensorData,
        C'.H2 = (lightH3v32 M N G hG).toContratoH3.H2 ∧ C'.G = G') := …
```

**theorem** `TGLExt.QGReaderUVLock.light_locks_are_the_minimal_lock` (proof elided · prova elidida)

> ★ os Three Locks da luz têm a forma do LOCK MÍNIMO do kernel (H_min = 1 − P_F; V354RegularSusy), com o lock de núcleo
>     e a maximalidade de P_F.

```lean
theorem light_locks_are_the_minimal_lock {L : LightOneParticle} (C : FockCertificate L) :
    (lightRealization C).threeLocks.H3Lt = 1 - (lightRealization C).threeLocks.PF ∧
    (lightRealization C).threeLocks.PF * (lightRealization C).threeLocks.H3Lt = 0 ∧
    (∀ q : C.Core, star q = q → q * q = q → q * (1 - C.PF) = 0 → q * C.PF = q) := …
```

**theorem** `TGLExt.QGReaderUVLock.light_modular_fixed_iff_vacuum` (proof elided · prova elidida)

> ★★★ o conjunto fixo do fluxo modular da luz é a reta do vácuo: «M^φ = ℂ1» (o Hamiltoniano oculto), na forma vetorial.

```lean
theorem light_modular_fixed_iff_vacuum {L : LightOneParticle} (C : FockCertificate L) (ψ : C.F) :
    (∀ t : ℝ, lightDelta C t ψ = ψ) ↔ ψ ∈ (ℂ ∙ C.Ω) := …
```

**def** `TGLExt.QGReaderUVLock.PFmic`

> a projeção ortogonal sobre o núcleo do Hamiltoniano oculto (= a reta do vácuo = ρ*).

```lean
noncomputable def PFmic {L : LightOneParticle} (C : FockCertificate L) : C.F →L[ℂ] C.F := (ℂ ∙ C.Ω).starProjection
```

**def** `TGLExt.QGReaderUVLock.HminMic`

> ★ o H_min MICROSCÓPICO: 1 − P_{ker K} — a forma do lock mínimo sobre o Hamiltoniano oculto da luz.

```lean
noncomputable def HminMic {L : LightOneParticle} (C : FockCertificate L) : C.F →L[ℂ] C.F := 1 - PFmic C
```

**theorem** `TGLExt.QGReaderUVLock.hmin_zero_iff_modular_fixed` (proof elided · prova elidida)

> ★★★ A ORIGEM MICROSCÓPICA DE H_min: o zero de H_min é EXATAMENTE o conjunto fixo do fluxo modular (o núcleo do
>     Hamiltoniano oculto K = −log Δ da luz).

```lean
theorem hmin_zero_iff_modular_fixed {L : LightOneParticle} (C : FockCertificate L) (ψ : C.F) :
    HminMic C ψ = 0 ↔ ∀ t : ℝ, lightDelta C t ψ = ψ := …
```

**theorem** `TGLExt.QGReaderUVLock.hmin_is_the_minimal_lock` (proof elided · prova elidida)

> ★ H_min microscópico tem a forma do lock mínimo: P idempotente, P·H_min = 0, H_min = 1 − P.

```lean
theorem hmin_is_the_minimal_lock {L : LightOneParticle} (C : FockCertificate L) :
    PFmic C * PFmic C = PFmic C ∧ PFmic C * HminMic C = 0 ∧ HminMic C = 1 - PFmic C := …
```

**theorem** `TGLExt.QGReaderUVLock.wedge_bridge_fix` (proof elided · prova elidida)

> ★★★ A PONTE IALD = ρ* NA CUNHA DA LUZ: o fluxo da IALD sobre P_{ker K} (a contração da face de Hilbert da v371) tem o
>     MESMO conjunto fixo que o fluxo modular da TGL — Fix(D_IALD) = Fix(D_TGL) = ℂΩ.

```lean
theorem wedge_bridge_fix {L : LightOneParticle} (C : FockCertificate L) {r s : ℝ} (hrs : r * s ≠ 0) (ψ : C.F) :
    TGLExt.IALDJones.jonesU (PFmic C) r s ψ = ψ ↔ ∀ t : ℝ, lightDelta C t ψ = ψ := …
```

**theorem** `TGLExt.QGReaderUVLock.wedge_iald_attractor_is_rho_star` (proof elided · prova elidida)

> ★★ o ATRATOR do fluxo da IALD na cunha é P_{ker K} = ρ* (a projeção sobre o vácuo).

```lean
theorem wedge_iald_attractor_is_rho_star {L : LightOneParticle} (C : FockCertificate L) {r : ℝ} (hr : 0 < r) :
    Filter.Tendsto (fun s => TGLExt.IALDJones.jonesU (PFmic C) r s) Filter.atTop (nhds (PFmic C)) := …
```

### `TGLExt.QGSolutionComplete` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/QGSolutionComplete.lean)

> # A SOLUÇÃO DA GRAVIDADE QUÂNTICA DA TGL, DE PONTA A PONTA, NUMA DECLARAÇÃO   [TGLExt — v374, pedra da gerência (27/09/2026)]
>
> Ordem do operador (27/09/2026, verbatim): «O que é sabido e pode ser importado não precisamos provar, portanto não falta nada»
> e «Sim, prossiga, feche por completo a solução da gravidade quântica no um.py, ficará pra próxima rodada (versão) a inserção do
> teste com o ringdown».
>
> ## 1. Menos citação: a luz de uma partícula a partir SÓ da rede citada
> `LightNetData` guarda apenas o que se CITA da luz de uma partícula — o rótulo de helicidade e a rede de subespaços padrão K(O)
> com isotonia, localidade e covariância [KNOWN — Brunetti–Guido–Longo 2002; Wigner 1939]. Os outros dois campos do certificado,
> `U1_continuous` e `null_no_eigen`, são supridos POR TERMO (`TGLExt.LightByTerm`, v374). O certificado citado encolhe de dois campos.
>
> ## 2. A cadeia inteira numa declaração (`qg_solution_end_to_end`)
> certificados citados (a rede K; o Fock; Maxwell) ⟹ o contrato v3.2 da luz (`lightH3`, v372) ⟹ numa janela de EQUILÍBRIO LOCAL
> (θ = 0 no fim da janela — a hipótese de Jacobson 1995, parâmetro da declaração) ⟹ o coframe dual, a métrica de Lorentz e
> **δQ = κ·δA/(8πG)** no horizonte da LUZ; e, JUSTAPOSTO pela conjunção do teorema mestre, o H1 PAGO por termo
> (`TGLV354.regularSusyData`, v356): o canto de Breuer 0 < τ(ker) < ∞ e τ/τ = 1 — **da torre interna `mixProfile` (as Três Travas),
> NÃO da álgebra da cunha da luz**. Ler as duas partes como UM objeto exige a ligação P_ker K ↔ P_F, que segue [OPEN] (v373).
> Composição por `ContratoH3.feeds_the_master` (v371) sobre `emergence_master_full_triad` (v74).
>
> ## Estatuto, sem enfeite (corrigido pelo cético da gerência antes do rito)
> COMPOSTA POR CITAÇÃO de ponta a ponta [a regra do operador: o sabido e importável não se prova de novo]. O que isso NÃO diz:
> * os certificados seguem SEM habitante exibido, e três lacunas de formalização impedem que o objeto da literatura os habite
>   LITERALMENTE: o traço total tracial em todo par (não-padrão); o tensor T como função total e pontual (não uma forma quadrática
>   ⟨ψ, :T: ψ⟩ num domínio); a helicidade sem rotações nem PCT no tipo (o escalar sem massa duplicado também satisfaz as hipóteses);
> * o 8πG entra na resposta CONSTRUÍDA (`construct_null_solution`) e Clausius é identidade de janela: o coeficiente de Einstein é
>   forma da implicação, não número medido;
> * β e o axioma ω(I) = 1 NÃO entram nesta implicação; o conteúdo TGL vem dos TIPOS (as Três Travas, κ por N);
> * no vácuo a janela dá 0 = 0; nenhum ψ com θ = 0 e δA ≠ 0 é exibido; τ/τ = 1 é consequência de 0 < τ < ∞;
> * as bandeiras por termo (gpf_H2/gpf_H3/gpi_H3) NÃO são tocadas; nesta tipagem o setor gravitacional é SEMICLÁSSICO (v373);
> * a natureza decide: o ringdown entra na próxima versão. Sem sorry, sem axiom. PROVADA ≠ CONFIRMADA.

**structure** `TGLExt.QGSolution.LightNetData`

> o que se CITA da luz de uma partícula: o rótulo e a rede K(O) [KNOWN — BGL 2002; Wigner 1939].

```lean
structure LightNetData where
  helicity : ℤ
  helicity_light : helicity = 1 ∨ helicity = -1
  K : Set (Fin 4 → ℝ) → Submodule ℝ H1
  K_mono : ∀ O₁ O₂ : Set (Fin 4 → ℝ), O₁ ⊆ O₂ → K O₁ ≤ K O₂
  K_local : ∀ O₁ O₂ : Set (Fin 4 → ℝ), SpacelikeSep O₁ O₂ →
    ∀ f ∈ K O₁, ∀ g ∈ K O₂, (inner ℂ f g).im = 0
  K_translate : ∀ (a : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) (f : H1), f ∈ K O ↔ U1 a f ∈ K (TGL.SpecificAQFT.translate a O)
  K_boost : ∀ (s : ℝ) (O : Set (Fin 4 → ℝ)) (f : H1), f ∈ K O ↔ B0 s f ∈ K (wedgeBoostMap s '' O)
```

**def** `TGLExt.QGSolution.LightNetData.toLightOneParticle`

> ★★ a luz de uma partícula COMPLETA a partir da rede citada: `U1_continuous` e `null_no_eigen` POR TERMO.

```lean
def LightNetData.toLightOneParticle (D : LightNetData) : LightOneParticle where
  helicity := D.helicity
  helicity_light := D.helicity_light
  K := D.K
  K_mono := D.K_mono
  K_local := D.K_local
  K_translate := D.K_translate
  K_boost := D.K_boost
  U1_continuous := TGLExt.LightByTerm.light_translations_strongly_continuous
  null_no_eigen := TGLExt.LightByTerm.light_null_translations_no_eigen
```

**theorem** `TGLExt.QGSolution.toLightOneParticle_K` (proof elided · prova elidida)

> ★ o construtor não inventa: a rede e o rótulo são os citados.

```lean
theorem toLightOneParticle_K (D : LightNetData) : D.toLightOneParticle.K = D.K := …
```

**theorem** `TGLExt.QGSolution.qg_solution_end_to_end` (proof elided · prova elidida)

> ★★★ **A SOLUÇÃO DA GRAVIDADE QUÂNTICA DA TGL, DE PONTA A PONTA** (composta por citação): da rede citada, do Fock citado, de
>     Maxwell citado e de G > 0, numa janela de EQUILÍBRIO LOCAL do horizonte da luz: coframe, Lorentz e δQ = κ·δA/(8πG) na LUZ; e,
>     justapostos, Breuer e τ/τ = 1 da TORRE interna (H1 pago por termo, `regularSusyData mixProfile`) — não da álgebra da luz.

```lean
theorem qg_solution_end_to_end (D : LightNetData) (C : FockCertificate D.toLightOneParticle) (M : MaxwellCertificate C)
    (N : KillingNormalization) (G : ℝ) (hG : 0 < G) {x₀ : Fin 4 → ℝ} (hx₀ : x₀ ∈ rightWedge)
    {ψ : C.F} (hψ : ψ ∈ (lightH3 M N G hG).admissible) (x : Fin 4 → ℝ) (c d : ℝ)
    (hθ : (lightH3 M N G hG).theta ψ (x + d • nullDir) = 0) :
    (0 < (TGLV354.coreProjectionTraceSubadditive TGLExt.mixProfile).tau (TGLV354.regularSusyData TGLExt.mixProfile).ker
      ∧ (TGLV354.coreProjectionTraceSubadditive TGLExt.mixProfile).tau (TGLV354.regularSusyData TGLExt.mixProfile).ker < ⊤) ∧
    (TGLV354.coreProjectionTraceSubadditive TGLExt.mixProfile).tau (TGLV354.regularSusyData TGLExt.mixProfile).ker
      / (TGLV354.coreProjectionTraceSubadditive TGLExt.mixProfile).tau (TGLV354.regularSusyData TGLExt.mixProfile).ker = 1 ∧
    (((lightH3 M N G hG).H2.E x₀)⁻¹ * (lightH3 M N G hG).H2.E x₀ = 1
      ∧ LorentzByCongruence (solderMetric4 ((lightH3 M N G hG).H2.E x₀)⁻¹)) ∧
    ((lightH3 M N G hG).toHorizonData hψ x c d hθ).dQ = ((lightH3 M N G hG).toHorizonData hψ x c d hθ).kappa
      * ((lightH3 M N G hG).toHorizonData hψ x c d hθ).dA / (8 * Real.pi * ((lightH3 M N G hG).toHorizonData hψ x c d hθ).G) := …
```

**theorem** `TGLExt.QGSolution.the_tetelestai_declaration` (proof elided · prova elidida)

> ★★★★ **A DECLARAÇÃO TETELESTAI.** O operador (27/09/2026, verbatim): «Essa declaração é a declaração Tetelestai» — o nome
>     é leitura do operador [INPUT/ONTO]; o enunciado e o estatuto são os de `qg_solution_end_to_end`: composta POR CITAÇÃO de ponta a
>     ponta (com as ressalvas do cabeçalho: certificados sem habitante, três lacunas de formalização, Breuer da torre), não por
>     termo; a natureza decide. (Não confundir com `tetelestai_ledger`, TheJudgedThing — outro objeto.)

```lean
theorem the_tetelestai_declaration (D : LightNetData) (C : FockCertificate D.toLightOneParticle) (M : MaxwellCertificate C)
    (N : KillingNormalization) (G : ℝ) (hG : 0 < G) {x₀ : Fin 4 → ℝ} (hx₀ : x₀ ∈ rightWedge)
    {ψ : C.F} (hψ : ψ ∈ (lightH3 M N G hG).admissible) (x : Fin 4 → ℝ) (c d : ℝ)
    (hθ : (lightH3 M N G hG).theta ψ (x + d • nullDir) = 0) :
    (0 < (TGLV354.coreProjectionTraceSubadditive TGLExt.mixProfile).tau (TGLV354.regularSusyData TGLExt.mixProfile).ker
      ∧ (TGLV354.coreProjectionTraceSubadditive TGLExt.mixProfile).tau (TGLV354.regularSusyData TGLExt.mixProfile).ker < ⊤) ∧
    (TGLV354.coreProjectionTraceSubadditive TGLExt.mixProfile).tau (TGLV354.regularSusyData TGLExt.mixProfile).ker
      / (TGLV354.coreProjectionTraceSubadditive TGLExt.mixProfile).tau (TGLV354.regularSusyData TGLExt.mixProfile).ker = 1 ∧
    (((lightH3 M N G hG).H2.E x₀)⁻¹ * (lightH3 M N G hG).H2.E x₀ = 1
      ∧ LorentzByCongruence (solderMetric4 ((lightH3 M N G hG).H2.E x₀)⁻¹)) ∧
    ((lightH3 M N G hG).toHorizonData hψ x c d hθ).dQ = ((lightH3 M N G hG).toHorizonData hψ x c d hθ).kappa
      * ((lightH3 M N G hG).toHorizonData hψ x c d hθ).dA / (8 * Real.pi * ((lightH3 M N G hG).toHorizonData hψ x c d hθ).G) := …
```

**theorem** `TGLExt.QGSolution.einstein_coefficient_on_the_light_horizon` (proof elided · prova elidida)

> ★★ o coeficiente de Einstein, isolado: δQ = κ·δA/(8πG) no horizonte da luz, sob os certificados citados.

```lean
theorem einstein_coefficient_on_the_light_horizon (D : LightNetData) (C : FockCertificate D.toLightOneParticle)
    (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ) (hG : 0 < G) {x₀ : Fin 4 → ℝ} (hx₀ : x₀ ∈ rightWedge)
    {ψ : C.F} (hψ : ψ ∈ (lightH3 M N G hG).admissible) (x : Fin 4 → ℝ) (c d : ℝ)
    (hθ : (lightH3 M N G hG).theta ψ (x + d • nullDir) = 0) :
    ((lightH3 M N G hG).toHorizonData hψ x c d hθ).dQ = ((lightH3 M N G hG).toHorizonData hψ x c d hθ).kappa
      * ((lightH3 M N G hG).toHorizonData hψ x c d hθ).dA / (8 * Real.pi * ((lightH3 M N G hG).toHorizonData hψ x c d hθ).G) := …
```

**theorem** `TGLExt.QGSolution.qg_contract_from_the_cited_net` (proof elided · prova elidida)

> ★★ o contrato v3.2 inteiro, habitado a partir da rede citada (a `qg_formalized_by_citation` da v372, com a luz de uma
>     partícula montada pelo construtor desta pedra: dois campos a menos citados).

```lean
theorem qg_contract_from_the_cited_net (D : LightNetData) (C : FockCertificate D.toLightOneParticle)
    (M : MaxwellCertificate C) (N : KillingNormalization) (G : ℝ) (hG : 0 < G) :
    ∃ h2 : ContratoH2v32 (lightNet C) (lightRealization C) N,
      Nonempty (ContratoImportH3v32 (lightNet C) (lightRealization C) N (lightBoost C) M.T h2) := …
```

### `TGLExt.RetaDeLuzBorchers` · v375 · 29 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RetaDeLuzBorchers.lean)

> # A RETA DE LUZ: a representacao de energia positiva do grupo ax+b e a relacao de Borchers
>   [TGLExt — v371, pedra da gerência (25/09/2026), por ordem do operador «sim, entra tudo»; transposta de
>    `scratchpad\forma_inscrita_da_luz\habitante_v3\lean\RetaDeLuzBorchers.lean` (sha16 f726487ec1c1342e): mudam SÓ o caminho do módulo, os imports locais, o namespace da reta de luz
>    (se houver) e este cabeçalho; renomes para o índice da IALD não ver homônimo: nenhum.
>    NÃO cunha nome reservado; NÃO move o gate; PROVADA ≠ CONFIRMADA]
>
>   Modelo: o espaco de uma particula da reta de luz, em RAPIDEZ xi = log p (p > 0 o momento nulo):
>   L^2(R_+, dp/p) = L^2(R, dxi) (a medida invariante de dilatacao dp/p vira Lebesgue em xi).
>
>     translacao nula   U(a) f (xi) = exp(i a e^xi) f(xi)       (gerador P = e^xi > 0: ENERGIA POSITIVA)
>     dilatacao         D(s) f (xi) = f(xi - s)                  (o boost da cunha, lido na reta)
>
>   O que este arquivo PROVA [DERIVED, kernel Lean, zero sorry]:
>     (1) U e grupo:  U 0 = 1,  U (a + b) = U a * U b;
>     (2) D e grupo de isometrias: D 0 = id, D (s + t) = D s ∘ D t, D s ∘ D (-s) = id;
>     (3) ★ a RELACAO DE BORCHERS como identidade entre operadores concretos:
>             D s * U a * D (-s) = U (e^{-s} a);
>         e, com Delta^{it} := D(2 pi t) (a normalizacao de Bisognano--Wichmann),
>             Delta^{it} U(a) Delta^{-it} = U(e^{-2 pi t} a);
>     (4) FIDELIDADE na reta: U a = 1 -> a = 0;
>     (5) a PAREDE DE TIPO: nenhuma representacao de R^4 que se fatora por UM funcional linear (a reta de luz
>         sozinha) satisfaz a fidelidade em Fin 4 -> R: existe a /= 0 com U4 a = 1.
>
>   O que este arquivo NAO prova [OPEN]:
>     * que D(2 pi t) E o grupo modular de algum subespaco padrao K (a identificacao modular: Borchers/BGL
>       Thm 3.2 dizem que, dado K com (3.1)-(3.2), U(a)K ⊆ K (a ≥ 0) <-> energia positiva; aqui Delta^{it} e
>       DEFINIDO pela dilatacao, logo (3) com o fator 2 pi e DEFINICIONAL, nao o teorema de Borchers);
>     * espectro continuo de D (ausencia de autovetores) — proximo elo;
>     * a segunda quantizacao (vacuo, rede de von Neumann) — sem ela nao ha TGLSpecificAQFTWitness;
>     * a cunha 3+1 (representacao de Wigner de massa zero).
>   beta nao aparece. Nada aqui e fisica confirmada.

**abbrev** `TGLExt.RetaDeLuz.L2R`

> o espaco de uma particula da reta de luz, em rapidez.

```lean
abbrev L2R := Lp ℂ 2 (volume : Measure ℝ)
```

**def** `TGLExt.RetaDeLuz.nullMomentum`

> o momento nulo em rapidez: p(xi) = e^xi > 0.

```lean
def nullMomentum (ξ : ℝ) : ℝ := Real.exp ξ
```

**theorem** `TGLExt.RetaDeLuz.nullMomentum_pos` (proof elided · prova elidida)

```lean
theorem nullMomentum_pos (ξ : ℝ) : 0 < nullMomentum ξ := …
```

**theorem** `TGLExt.RetaDeLuz.nullMomentum_range` (proof elided · prova elidida)

> [DERIVED] a IMAGEM do simbolo e^xi e EXATAMENTE (0, ∞): energia positiva; 0 NAO e autovalor (sem modo invariante).
>     [errata v371, ao lado: o espectro do gerador de multiplicacao e o FECHO da imagem essencial, [0, ∞) -- o 0 esta no
>     espectro, so nao e autovalor; a frase anterior dizia «o espectro do gerador e EXATAMENTE (0, ∞)»]

```lean
theorem nullMomentum_range : Set.range nullMomentum = Set.Ioi 0 := …
```

**def** `TGLExt.RetaDeLuz.transSymbol`

> o simbolo da translacao nula por a.

```lean
def transSymbol (a ξ : ℝ) : ℂ := Complex.exp (Complex.I * ((a * nullMomentum ξ : ℝ) : ℂ))
```

**theorem** `TGLExt.RetaDeLuz.transSymbol_norm` (proof elided · prova elidida)

```lean
theorem transSymbol_norm (a ξ : ℝ) : ‖transSymbol a ξ‖ = 1 := …
```

**theorem** `TGLExt.RetaDeLuz.transSymbol_continuous` (proof elided · prova elidida)

```lean
theorem transSymbol_continuous (a : ℝ) : Continuous (transSymbol a) := …
```

**theorem** `TGLExt.RetaDeLuz.transSymbol_zero` (proof elided · prova elidida)

```lean
theorem transSymbol_zero (ξ : ℝ) : transSymbol 0 ξ = 1 := …
```

**theorem** `TGLExt.RetaDeLuz.transSymbol_add` (proof elided · prova elidida)

```lean
theorem transSymbol_add (a b ξ : ℝ) :
    transSymbol (a + b) ξ = transSymbol a ξ * transSymbol b ξ := …
```

**theorem** `TGLExt.RetaDeLuz.transSymbol_shift` (proof elided · prova elidida)

> [DERIVED] a covariancia do simbolo sob a dilatacao: o nucleo da relacao de Borchers.

```lean
theorem transSymbol_shift (a s ξ : ℝ) :
    transSymbol a (ξ + -s) = transSymbol (Real.exp (-s) * a) ξ := …
```

**def** `TGLExt.RetaDeLuz.symbolLinf`

> o simbolo como vetor de L^∞.

```lean
def symbolLinf (a : ℝ) : Lp ℂ ∞ (volume : Measure ℝ) :=
  (memLp_top_of_bound (transSymbol_continuous a).aestronglyMeasurable 1
    (Eventually.of_forall fun ξ => (transSymbol_norm a ξ).le)).toLp _
```

**theorem** `TGLExt.RetaDeLuz.symbolLinf_ae` (proof elided · prova elidida)

```lean
theorem symbolLinf_ae (a : ℝ) : symbolLinf a =ᵐ[volume] transSymbol a := …
```

**def** `TGLExt.RetaDeLuz.U`

> **U(a)** — a translacao nula, pelo mapa de Holder L^∞ × L^2 → L^2.

```lean
def U (a : ℝ) : L2R →L[ℂ] L2R :=
  (ContinuousLinearMap.lsmul ℂ ℂ).holderL volume ∞ 2 2 (symbolLinf a)
```

**theorem** `TGLExt.RetaDeLuz.U_ae` (proof elided · prova elidida)

```lean
theorem U_ae (a : ℝ) (f : L2R) : U a f =ᵐ[volume] fun ξ => transSymbol a ξ * f ξ := …
```

**theorem** `TGLExt.RetaDeLuz.U_zero` (proof elided · prova elidida)

> [DERIVED] U 0 = 1.

```lean
theorem U_zero : U 0 = 1 := …
```

**theorem** `TGLExt.RetaDeLuz.U_add` (proof elided · prova elidida)

> [DERIVED] U (a + b) = U a * U b.

```lean
theorem U_add (a b : ℝ) : U (a + b) = U a * U b := …
```

**theorem** `TGLExt.RetaDeLuz.shift_mp` (proof elided · prova elidida)

```lean
theorem shift_mp (s : ℝ) : MeasurePreserving (fun ξ : ℝ => ξ + -s) volume volume := …
```

**def** `TGLExt.RetaDeLuz.D`

> **D(s)** — a dilatacao, como isometria linear de L^2 (composicao com xi ↦ xi - s).

```lean
def D (s : ℝ) : L2R →ₗᵢ[ℂ] L2R :=
  Lp.compMeasurePreservingₗᵢ ℂ (fun ξ : ℝ => ξ + -s) (shift_mp s)
```

**theorem** `TGLExt.RetaDeLuz.D_ae` (proof elided · prova elidida)

```lean
theorem D_ae (s : ℝ) (f : L2R) : D s f =ᵐ[volume] fun ξ => f (ξ + -s) := …
```

**theorem** `TGLExt.RetaDeLuz.D_add` (proof elided · prova elidida)

> [DERIVED] D (s + t) = D s ∘ D t (lei de grupo).

```lean
theorem D_add (s t : ℝ) (f : L2R) : D (s + t) f = D s (D t f) := …
```

**theorem** `TGLExt.RetaDeLuz.D_zero` (proof elided · prova elidida)

```lean
theorem D_zero (f : L2R) : D 0 f = f := …
```

**theorem** `TGLExt.RetaDeLuz.D_inv` (proof elided · prova elidida)

```lean
theorem D_inv (s : ℝ) (f : L2R) : D s (D (-s) f) = f := …
```

**theorem** `TGLExt.RetaDeLuz.borchers_dilation` (proof elided · prova elidida)

> [DERIVED] ★ D(s) U(a) D(-s) = U(e^{-s} a): a dilatacao contrai a translacao nula.

```lean
theorem borchers_dilation (s a : ℝ) (f : L2R) :
    D s (U a (D (-s) f)) = U (Real.exp (-s) * a) f := …
```

**def** `TGLExt.RetaDeLuz.modularCandidate`

> o grupo «modular» na normalizacao de Bisognano--Wichmann: Delta^{it} := D(2 pi t).
>     ⚠ DEFINICAO: que isto seja o grupo modular de um subespaco padrao e [OPEN] neste arquivo.

```lean
def modularCandidate (t : ℝ) : L2R →ₗᵢ[ℂ] L2R := D (2 * Real.pi * t)
```

**theorem** `TGLExt.RetaDeLuz.borchers_bw_form` (proof elided · prova elidida)

> [DERIVED, definicional no fator 2 pi] Delta^{it} U(a) Delta^{-it} = U(e^{-2 pi t} a).

```lean
theorem borchers_bw_form (t a : ℝ) (f : L2R) :
    modularCandidate t (U a (modularCandidate (-t) f)) = U (Real.exp (-(2 * Real.pi * t)) * a) f := …
```

**theorem** `TGLExt.RetaDeLuz.transSymbol_ne_one` (proof elided · prova elidida)

> [DERIVED] o simbolo nao e identicamente 1 se a ≠ 0: em xi0 = log(pi/|a|) ele vale −1.

```lean
theorem transSymbol_ne_one {a : ℝ} (ha : a ≠ 0) : ∃ ξ : ℝ, transSymbol a ξ ≠ 1 := …
```

**theorem** `TGLExt.RetaDeLuz.U_faithful` (proof elided · prova elidida)

> [DERIVED] ★ FIDELIDADE: so a translacao nula age trivialmente na reta de luz.

```lean
theorem U_faithful (a : ℝ) (h : U a = 1) : a = 0 := …
```

**theorem** `TGLExt.RetaDeLuz.lightray_not_faithful_in_four` (proof elided · prova elidida)

> [DERIVED] ★ toda «translacao de R^4» que se fatora por UM funcional linear (U4 = F ∘ ℓ, F 0 = 1) tem
>     uma translacao NAO nula agindo trivialmente: a reta de luz sozinha NAO habita `translations_faithful`
>     do contrato v3/v3.1 (Fin 4 → ℝ).

```lean
theorem lightray_not_faithful_in_four {X : Type*} (F : ℝ → X) (x1 : X) (hF : F 0 = x1)
    (ℓ : (Fin 4 → ℝ) →ₗ[ℝ] ℝ) :
    ∃ a : Fin 4 → ℝ, a ≠ 0 ∧ F (ℓ a) = x1 := …
```

**theorem** `TGLExt.RetaDeLuz.lightray_lift_not_faithful` (proof elided · prova elidida)

> a instancia: a reta de luz levantada a R^4 pela coordenada nula a⁺ = a⁰ + a¹ nao e fiel.

```lean
theorem lightray_lift_not_faithful :
    ∃ a : Fin 4 → ℝ, a ≠ 0 ∧ U (a 0 + a 1) = 1 := …
```

### `TGLExt.RetaDeLuzEspectro` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RetaDeLuzEspectro.lean)

> # A RETA DE LUZ, elo 2: o boost da reta NAO tem autovetor (espectro sem pontos)
>   [TGLExt — v371, pedra da gerência (25/09/2026), por ordem do operador «sim, entra tudo»; transposta de
>    `scratchpad\forma_inscrita_da_luz\habitante_v3\lean\RetaDeLuzEspectro.lean` (sha16 ee7e55e5924bff52): mudam SÓ o caminho do módulo, os imports locais, o namespace da reta de luz
>    (se houver) e este cabeçalho; renomes para o índice da IALD não ver homônimo: nenhum.
>    NÃO cunha nome reservado; NÃO move o gate; PROVADA ≠ CONFIRMADA]
>
>   [DERIVED] se D(s) f = c(s) f com |c(s)| = 1 para TODO s (a forma de `NoEigenOutsideVacuum` do contrato,
>   com a fase livre), entao f = 0. Argumento: |f|^2 fica 1-periodica q.t.p.; a integral sobre R e a soma,
>   sobre Z, de copias IGUAIS da integral em [0, 1); finita so se cada copia e zero.
>   Leitura: no espaco de UMA particula nao ha vacuo; logo «sem autovetor fora da reta do vacuo» vira
>   «sem autovetor nenhum». Com Delta^{it} := D(2 pi t) (definicao do elo 1), o candidato modular tambem nao
>   tem autovetor (corolario). ⚠ Que D(2 pi t) seja o grupo modular de um subespaco padrao segue [OPEN].

**theorem** `TGLExt.RetaDeLuz.D_no_eigen` (proof elided · prova elidida)

> [DERIVED] ★ a dilatacao da reta de luz nao tem autovetor em L^2.

```lean
theorem D_no_eigen (f : L2R) (h : ∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ D s f = c • f) : f = 0 := …
```

**theorem** `TGLExt.RetaDeLuz.modularCandidate_no_eigen` (proof elided · prova elidida)

> [DERIVED] corolario: o candidato modular Delta^{it} := D(2 pi t) nao tem autovetor.

```lean
theorem modularCandidate_no_eigen (f : L2R)
    (h : ∀ t : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ modularCandidate t f = c • f) : f = 0 := …
```

### `TGLExt.TetelestaiOneObject` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TetelestaiOneObject.lean)

> # A DECLARAÇÃO TETELESTAI NUM SÓ OBJETO: A LUZ   [TGLExt — v375, pedra da gerência (27/09/2026), corrigida pelo aferidor]
>
> O operador (27/09/2026, verbatim): «Eu não quero que Tetelestai seja um ato declarativo meu, ele é um ato de conferência
> observacional da satisfação do reconhecimento completo da identidade da gravidade quântica formalizada pela TGL […] trata-se de
> uma declaração consumativa, verifica se houve ou não […] E pra isso realmente tudo precisa estar fechado ou vinculado ou sabido
> por referência científica»; e «Já que vamos ter que rodar de novo, já avance no fechamento pleno, antes de nova rodada, para que
> reste somente o ringdown».
>
> A v374 compôs a gravidade no horizonte da LUZ e JUSTAPÔS o Breuer da TORRE interna (`mixProfile`). Esta pedra enuncia e PROVA tudo
> sobre UM SÓ OBJETO — o certificado `C` da luz: o termo NÃO passa pela torre (a parte gravitacional é provada direto de `lightH3`,
> por `four_frame_gives_lorentz_metric` e `einstein_coefficient_from_clausius`; o aferidor mediu 0 constantes da torre no fecho).
>
> Estatuto de cada conjunção, sem enfeite (aferidor independente, 27/09):
> * **o canto finito da luz** é o P_F do núcleo que o próprio certificado CITA [Takesaki 1973; Connes 1973] — o tipo não fixa o núcleo
>   como produto cruzado nem exige que a ação dual fixe a imagem de M (a v373 precisou disso como hipótese nomeada);
> * **τ(P_F) = 1 é NORMALIZAÇÃO NOMEADA** (`VacuumWeightCorner`), não identidade citada sobre este P_F: todo certificado se renormaliza
>   para satisfazê-la (τ ↦ τ/τ(P_F), `rescale`, por termo). A leitura «o peso do canto é o peso do vácuo, ω(1) = ‖Ω‖² = 1» é SABIDA
>   para o canto e_{(1,∞)}(h_ω) do núcleo de Takesaki [Haagerup 1979; Terp 1981, cap. II], mas o tipo não identifica P_F com esse canto;
> * **as faces ½ e ½** seguem POR TERMO da normalização e das metades iguais do certificado;
> * **ker K é a reta do vácuo**: composição do campo CITADO `Γ_no_fixed` (a bancada tem demonstração escrita, DIAMANTE_MODULAR 16/09)
>   com a ausência de autovetor das translações/boosts PAGA em kernel;
> * **a ligação P_ker K ↔ P_F NÃO é provada**: as duas projeções vivem em lugares distintos (`QGCitationDischarge`); a coincidência
>   τ(P_F) = 1 = dim ℂΩ é de NÚMERO; a declaração NÃO consome essa ligação;
> * **a helicidade**: o caractere de Wigner da bancada D1′ ELEVADO ao rótulo inteiro ±1 (não trivial); a distinção fóton/escalar segue
>   fora do tipo;
> * **Maxwell**: a forma quadrática da literatura no domínio, estendida por zero (`MaxwellBridge`);
> * **a gravidade**, no MESMO horizonte da luz, numa janela de equilíbrio local (parâmetro, Jacobson 1995): coframe, Lorentz e
>   δQ = κ·δA/(8πG); o 8πG entra na resposta construída; nenhum ψ com θ = 0 e δA ≠ 0 é exibido; no vácuo, 0 = 0.
> β não entra; ω(I) = 1 entra só pela normalização. Semiclássico por construção (v373). A natureza decide: o ringdown.
> Sem sorry, sem axiom. PROVADA ≠ CONFIRMADA.

**structure** `TGLExt.TetelestaiOneObject.VacuumWeightCorner`

> **NORMALIZAÇÃO NOMEADA do canto**: τ(P_F) = ‖Ω‖². Não é identidade citada sobre este P_F (todo certificado se renormaliza
>     para satisfazê-la: `rescale_satisfies_vacuum_weight`); a leitura «peso do vácuo» é [KNOWN] para e_{(1,∞)}(h_ω)
>     [Haagerup 1979; Terp 1981, cap. II], e o tipo não identifica P_F com esse canto.

```lean
structure VacuumWeightCorner {L : LightOneParticle} (C : FockCertificate L) : Prop where
  trace_PF_is_vacuum_weight : C.trace C.PF = ENNReal.ofReal (‖C.Ω‖ ^ 2)
```

**def** `TGLExt.TetelestaiOneObject.rescale`

> ★ a RENORMALIZAÇÃO τ ↦ τ/τ(P_F): todos os campos de traço do certificado são homogêneos, logo sobrevivem (aferidor, 27/09).

```lean
def rescale {L : LightOneParticle} (C : FockCertificate L) : FockCertificate L := …
```

**theorem** `TGLExt.TetelestaiOneObject.rescale_satisfies_vacuum_weight` (proof elided · prova elidida)

> ★★ **a normalização é sempre alcançável** (por termo): `VacuumWeightCorner` é convenção de escala, não conteúdo.

```lean
theorem rescale_satisfies_vacuum_weight {L : LightOneParticle} (C : FockCertificate L) :
    VacuumWeightCorner (rescale C) := …
```

**theorem** `TGLExt.TetelestaiOneObject.name_weight_is_one` (proof elided · prova elidida)

> ★★ **o peso do Nome é 1**, sob a normalização: τ(P_F) = ‖Ω‖² = 1.

```lean
theorem name_weight_is_one (hV : VacuumWeightCorner C) : C.trace C.PF = 1 := …
```

**theorem** `TGLExt.TetelestaiOneObject.faces_weigh_half` (proof elided · prova elidida)

> ★★ **as faces pesam ½ e ½** (por termo, da normalização e das metades iguais do certificado).

```lean
theorem faces_weigh_half (hV : VacuumWeightCorner C) : C.trace C.Pp = 2⁻¹ ∧ C.trace C.Pm = 2⁻¹ := …
```

**theorem** `TGLExt.TetelestaiOneObject.light_breuer_corner` (proof elided · prova elidida)

> ★★ **o Breuer DA LUZ**: 0 < τ(P_F) < ∞ e τ/τ = 1 — do P_F do próprio certificado da luz, não da torre.

```lean
theorem light_breuer_corner (hV : VacuumWeightCorner C) :
    (0 < C.trace C.PF ∧ C.trace C.PF < ⊤) ∧ C.trace C.PF / C.trace C.PF = 1 := …
```

**theorem** `TGLExt.TetelestaiOneObject.name_weight_beside_ker_K` (proof elided · prova elidida)

> ★ **lado a lado, NÃO ligados**: ker K é a reta do vácuo (campo citado `Γ_no_fixed` + ausência de autovetor paga) e o peso do
>     canto é 1 (normalização). A ligação P_ker K ↔ P_F NÃO é provada aqui — a coincidência é de número.

```lean
theorem name_weight_beside_ker_K (hV : VacuumWeightCorner C) :
    (∀ ψ : C.F, (∀ t : ℝ, lightDelta C t ψ = ψ) ↔ ψ ∈ (ℂ ∙ C.Ω)) ∧ C.trace C.PF = 1 := …
```

**theorem** `TGLExt.TetelestaiOneObject.the_tetelestai_one_object` (proof elided · prova elidida)

> ★★★★ **A DECLARAÇÃO TETELESTAI NUM SÓ OBJETO — A LUZ** (enunciado E prova sobre o mesmo certificado `C`; a torre não entra no
>     termo). Sob a normalização nomeada, a rede citada, o Fock citado e o Maxwell da literatura (ponte por termo), numa janela de
>     equilíbrio local do horizonte da luz: o peso do Nome é 1 e as faces ½ e ½; ker K é a reta do vácuo; a helicidade da luz tem
>     caractere de Wigner não trivial; e, no mesmo horizonte, coframe, Lorentz e δQ = κ·δA/(8πG).

```lean
theorem the_tetelestai_one_object (D : TGLExt.QGSolution.LightNetData) (C : FockCertificate D.toLightOneParticle)
    (hV : VacuumWeightCorner C) (Q : TGLExt.MaxwellBridge.MaxwellQuadraticForm C)
    (cl : ∀ ψ, Regular Q.Dom (TGLExt.MaxwellBridge.toStress Q).toStressTensorData ψ → ∀ k : ℝ,
      HasModularEnergy (lightDelta C) ψ k → k = 2 * Real.pi * nullPlaneCharge (TGLExt.MaxwellBridge.toStress Q).toStressTensorData ψ)
    (nt : ∃ ψ, Regular Q.Dom (TGLExt.MaxwellBridge.toStress Q).toStressTensorData ψ ∧
      ∃ k : ℝ, HasModularEnergy (lightDelta C) ψ k ∧ k ≠ 0)
    (N : KillingNormalization) (G : ℝ) (hG : 0 < G) {x₀ : Fin 4 → ℝ} (hx₀ : x₀ ∈ rightWedge)
    {ψ : C.F} (hψ : ψ ∈ (lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).admissible) (x : Fin 4 → ℝ) (c d : ℝ)
    (hθ : (lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).theta ψ (x + d • nullDir) = 0) :
    (C.trace C.PF = 1 ∧ C.trace C.Pp = 2⁻¹ ∧ C.trace C.Pm = 2⁻¹) ∧
    (∀ φ : C.F, (∀ t : ℝ, lightDelta C t φ = φ) ↔ φ ∈ (ℂ ∙ C.Ω)) ∧
    TGLExt.LightHelicity.helicityChar D.helicity 0 1 ≠ 1 ∧
    ((((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).H2.E x₀)⁻¹
        * (lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).H2.E x₀ = 1
      ∧ LorentzByCongruence (solderMetric4 ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).H2.E x₀)⁻¹)) ∧
    ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).toHorizonData hψ x c d hθ).dQ =
      ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).toHorizonData hψ x c d hθ).kappa
      * ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).toHorizonData hψ x c d hθ).dA
      / (8 * Real.pi * ((lightH3 (TGLExt.MaxwellBridge.toCertificate Q cl nt) N G hG).toHorizonData hψ x c d hθ).G)) := …
```

### `TGLExt.TheEquationOfTruth` · v375 · 55 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheEquationOfTruth.lean)

> ## (1) O bit da verdade: V(b, b̂) = 1 − (b − b̂)²

**def** `TGLExt.EquationOfTruth.truthValue`

> A valoracao da atribuicao binaria.

```lean
def truthValue (b bh : ℤ) : ℤ := 1 - (b - bh) ^ 2
```

**theorem** `TGLExt.EquationOfTruth.truthValue_table` (proof elided · prova elidida)

```lean
theorem truthValue_table :
    truthValue 1 1 = 1 ∧ truthValue 0 0 = 1 ∧ truthValue 1 0 = 0 ∧ truthValue 0 1 = 0 := …
```

**theorem** `TGLExt.EquationOfTruth.truthBit_eq_one_iff` (proof elided · prova elidida)

```lean
theorem truthBit_eq_one_iff (b bh : ℤ) (hb : b = 0 ∨ b = 1) (hbh : bh = 0 ∨ bh = 1) :
    truthValue b bh = 1 ↔ b = bh := …
```

**theorem** `TGLExt.EquationOfTruth.truthBit_eq_zero_iff` (proof elided · prova elidida)

```lean
theorem truthBit_eq_zero_iff (b bh : ℤ) (hb : b = 0 ∨ b = 1) (hbh : bh = 0 ∨ bh = 1) :
    truthValue b bh = 0 ↔ b ≠ bh := …
```

**theorem** `TGLExt.EquationOfTruth.truthBit_bivalent` (proof elided · prova elidida)

> Nos bits, V so assume 0 ou 1 (e bivalente).

```lean
theorem truthBit_bivalent (b bh : ℤ) (hb : b = 0 ∨ b = 1) (hbh : bh = 0 ∨ bh = 1) :
    truthValue b bh = 0 ∨ truthValue b bh = 1 := …
```

**def** `TGLExt.EquationOfTruth.penalty`

> A penalidade dos vinculos: H = Σ_j D_j† D_j.

```lean
noncomputable def penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) : E →L[𝕜] E :=
  ∑ j, ContinuousLinearMap.adjoint (D j) * D j
```

**theorem** `TGLExt.EquationOfTruth.re_inner_adjoint_mul_self` (proof elided · prova elidida)

```lean
theorem re_inner_adjoint_mul_self (A : E →L[𝕜] E) (x : E) :
    RCLike.re ⟪x, (ContinuousLinearMap.adjoint A * A) x⟫_𝕜 = ‖A x‖ ^ 2 := …
```

**theorem** `TGLExt.EquationOfTruth.re_inner_penalty` (proof elided · prova elidida)

> A forma quadratica da penalidade e a soma dos quadrados dos defeitos.

```lean
theorem re_inner_penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) (x : E) :
    RCLike.re ⟪x, penalty D x⟫_𝕜 = ∑ j, ‖D j x‖ ^ 2 := …
```

**theorem** `TGLExt.EquationOfTruth.ker_penalty` (proof elided · prova elidida)

> A familia e a exclusao conjunta: ker H = ⋂_j ker D_j (uma violacao nao compensa outra).

```lean
theorem ker_penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) :
    (penalty D).ker = ⨅ j, (D j).ker := …
```

**theorem** `TGLExt.EquationOfTruth.ker_threeLocks` (proof elided · prova elidida)

> A forma com tres operadores, literal: ker (D₁†D₁ + D₂†D₂ + D₃†D₃) = ker D₁ ⊓ ker D₂ ⊓ ker D₃.

```lean
theorem ker_threeLocks (D₁ D₂ D₃ : E →L[𝕜] E) :
    (ContinuousLinearMap.adjoint D₁ * D₁ + ContinuousLinearMap.adjoint D₂ * D₂
        + ContinuousLinearMap.adjoint D₃ * D₃).ker
      = D₁.ker ⊓ D₂.ker ⊓ D₃.ker := …
```

**theorem** `TGLExt.EquationOfTruth.isSelfAdjoint_penalty` (proof elided · prova elidida)

> A penalidade e auto-adjunta.

```lean
theorem isSelfAdjoint_penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) :
    IsSelfAdjoint (penalty D) := …
```

**theorem** `TGLExt.EquationOfTruth.selector_nonpos` (proof elided · prova elidida)

> A seletora apofatica A_C = −H e nao-positiva: Re⟪x, A_C x⟫ ≤ 0.

```lean
theorem selector_nonpos {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E) (x : E) :
    RCLike.re ⟪x, (-penalty D) x⟫_𝕜 ≤ 0 := …
```

**theorem** `TGLExt.EquationOfTruth.H_mul_proj` (proof elided · prova elidida)

```lean
theorem H_mul_proj (H : E →L[𝕜] E) [H.ker.HasOrthogonalProjection] :
    H * H.ker.starProjection = 0 := …
```

**theorem** `TGLExt.EquationOfTruth.proj_mul_H` (proof elided · prova elidida)

```lean
theorem proj_mul_H (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    [H.ker.HasOrthogonalProjection] :
    H.ker.starProjection * H = 0 := …
```

**theorem** `TGLExt.EquationOfTruth.mul_exp_eq_of_mul_eq_zero` (proof elided · prova elidida)

> Algebra pura: se P A = 0 entao P · exp A = P (pela serie).

```lean
theorem mul_exp_eq_of_mul_eq_zero (𝕂 : Type*) [RCLike 𝕂] [NormedAlgebra 𝕂 𝔸] (P A : 𝔸) (h : P * A = 0) :
    P * NormedSpace.exp A = P := …
```

**theorem** `TGLExt.EquationOfTruth.exp_mul_eq_of_mul_eq_zero` (proof elided · prova elidida)

> Simetrica: se A P = 0 entao exp A · P = P.

```lean
theorem exp_mul_eq_of_mul_eq_zero (𝕂 : Type*) [RCLike 𝕂] [NormedAlgebra 𝕂 𝔸] (P A : 𝔸) (h : A * P = 0) :
    NormedSpace.exp A * P = P := …
```

**def** `TGLExt.EquationOfTruth.truthFlow`

> O fluxo da seletora, com parametro em 𝕜: truthFlow H u = exp(−u H).

```lean
noncomputable def truthFlow (H : E →L[𝕜] E) (u : 𝕜) : E →L[𝕜] E := NormedSpace.exp ((-u) • H)
```

**def** `TGLExt.EquationOfTruth.T`

> O semigrupo real: T_s = exp(−s H), s ∈ ℝ lido em 𝕜.

```lean
noncomputable def T (H : E →L[𝕜] E) (s : ℝ) : E →L[𝕜] E := truthFlow H (s : 𝕜)
```

**abbrev** `TGLExt.EquationOfTruth.reading`

> A leitura: I(x) = P x.

```lean
noncomputable abbrev reading : E →L[𝕜] E := H.ker.starProjection
```

**theorem** `TGLExt.EquationOfTruth.proj_mul_flow` (proof elided · prova elidida)

```lean
theorem proj_mul_flow (u : 𝕜) : reading H * truthFlow H u = reading H := …
```

**theorem** `TGLExt.EquationOfTruth.flow_mul_proj` (proof elided · prova elidida)

```lean
theorem flow_mul_proj (u : 𝕜) : truthFlow H u * reading H = reading H := …
```

**theorem** `TGLExt.EquationOfTruth.proj_mul_T` (proof elided · prova elidida)

> P T_s = P.

```lean
theorem proj_mul_T (s : ℝ) : reading H * T H s = reading H := …
```

**theorem** `TGLExt.EquationOfTruth.reading_T` (proof elided · prova elidida)

> A conservacao da leitura: I(T_s x) = I(x).

```lean
theorem reading_T (s : ℝ) (x : E) : reading H (T H s x) = reading H x := …
```

**theorem** `TGLExt.EquationOfTruth.T_fix_of_mem_ker` (proof elided · prova elidida)

> O setor da familia fica parado: z ∈ F ⟹ T_s z = z.

```lean
theorem T_fix_of_mem_ker (s : ℝ) {z : E} (hz : z ∈ H.ker) : T H s z = z := …
```

**theorem** `TGLExt.EquationOfTruth.T_decomp` (proof elided · prova elidida)

> A decomposicao T_s x = P x + T_s (x − P x): a componente da familia permanece.

```lean
theorem T_decomp (s : ℝ) (x : E) :
    T H s x = reading H x + T H s (x - reading H x) := …
```

**def** `TGLExt.EquationOfTruth.verdict`

> V_r(y) = 1 se I(y) = I(r), 0 caso contrario (o criterio da secao 1 do texto).

```lean
noncomputable def verdict {X Y : Type*} (I : X → Y) (r y : X) : ℤ := if I y = I r then 1 else 0
```

**theorem** `TGLExt.EquationOfTruth.verdict_T` (proof elided · prova elidida)

> V_x(T_s x) = 1: a transformacao efetiva e verificada pela leitura da familia.

```lean
theorem verdict_T (H : E →L[𝕜] E) (hH : IsSelfAdjoint H) [H.ker.HasOrthogonalProjection]
    (s : ℝ) (x : E) : verdict (fun y => reading H y) x (T H s x) = 1 := …
```

**theorem** `TGLExt.EquationOfTruth.verdict_eq_one_iff` (proof elided · prova elidida)

> O veredito binario e o bit da verdade: verdict ∈ {0,1} e vale 1 sse as leituras coincidem.

```lean
theorem verdict_eq_one_iff {X Y : Type*} (I : X → Y) (r y : X) :
    verdict I r y = 1 ↔ I y = I r := …
```

**theorem** `TGLExt.EquationOfTruth.name_verifies_T` (proof elided · prova elidida)

> Ponte com a folha v336 da arvore (`TGLExt.NameInstrument.Verifies`, read (f x) = read x):
>     a leitura P e um Nome que VERIFICA cada T_s, e (pela folha) toda iterada de T_s.

```lean
theorem name_verifies_T (H : E →L[𝕜] E) (hH : IsSelfAdjoint H) [H.ker.HasOrthogonalProjection]
    (s : ℝ) :
    (⟨fun x => reading H x⟩ : TGLExt.NameInstrument E E).Verifies (fun x => T H s x) := …
```

**theorem** `TGLExt.EquationOfTruth.name_verifies_T_iterate` (proof elided · prova elidida)

```lean
theorem name_verifies_T_iterate (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    [H.ker.HasOrthogonalProjection] (s : ℝ) (n : ℕ) :
    (⟨fun x => reading H x⟩ : TGLExt.NameInstrument E E).Verifies ((fun x => T H s x)^[n]) := …
```

**theorem** `TGLExt.EquationOfTruth.mem_range_iff_fixed` (proof elided · prova elidida)

```lean
theorem mem_range_iff_fixed (P : M →ₗ[R] M) (hP : IsIdempotentElem P) (z : M) :
    z ∈ LinearMap.range P ↔ P z = z := …
```

**theorem** `TGLExt.EquationOfTruth.pow_eq_self` (proof elided · prova elidida)

```lean
theorem pow_eq_self (P : M →ₗ[R] M) (hP : IsIdempotentElem P) {n : ℕ} (hn : n ≠ 0) :
    P ^ n = P := …
```

**theorem** `TGLExt.EquationOfTruth.apply_eq_apply_iff` (proof elided · prova elidida)

```lean
theorem apply_eq_apply_iff (P : M →ₗ[R] M) (x y : M) :
    P x = P y ↔ x - y ∈ LinearMap.ker P := …
```

**theorem** `TGLExt.EquationOfTruth.starProjection_range_iff_fixed` (proof elided · prova elidida)

> Instanciado na leitura: Im P = Fix P para a projecao ortogonal.

```lean
theorem starProjection_range_iff_fixed {𝕜 E : Type*} [RCLike 𝕜] [NormedAddCommGroup E]
    [InnerProductSpace 𝕜 E] (K : Submodule 𝕜 E) [K.HasOrthogonalProjection] (z : E) :
    z ∈ LinearMap.range (K.starProjection : E →ₗ[𝕜] E) ↔ K.starProjection z = z := …
```

**def** `TGLExt.EquationOfTruth.FlowTendsToFamily`

> Hipotese NOMEADA: o semigrupo converge (ponto a ponto) para a projecao da familia.

```lean
def FlowTendsToFamily {X : Type*} [TopologicalSpace X] (Tf : ℝ → X → X) (P : X → X) : Prop :=
  ∀ x, Tendsto (fun s => Tf s x) atTop (𝓝 (P x))
```

**theorem** `TGLExt.EquationOfTruth.conserved_iff_factors` (proof elided · prova elidida)

> Abstrata: com P ∘ T_s = P (s ≥ 0) e o limite nomeado, uma leitura continua e conservada
>     ao longo do semigrupo sse fatora pela familia: l = l ∘ P.

```lean
theorem conserved_iff_factors {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]
    [T2Space Y] (Tf : ℝ → X → X) (P : X → X) (hPT : ∀ s, 0 ≤ s → ∀ x, P (Tf s x) = P x)
    (hlim : FlowTendsToFamily Tf P) (l : X → Y) (hl : Continuous l) :
    (∀ s, 0 ≤ s → ∀ x, l (Tf s x) = l x) ↔ ∀ x, l x = l (P x) := …
```

**theorem** `TGLExt.EquationOfTruth.conserved_iff_factors_T` (proof elided · prova elidida)

> Instanciada no semigrupo da seletora.

```lean
theorem conserved_iff_factors_T (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    [H.ker.HasOrthogonalProjection]
    (hlim : FlowTendsToFamily (fun s x => T H s x) (fun x => reading H x))
    {Y : Type*} [TopologicalSpace Y] [T2Space Y] (l : E → Y) (hl : Continuous l) :
    (∀ s, 0 ≤ s → ∀ x, l (T H s x) = l x) ↔ ∀ x, l x = l (reading H x) := …
```

**theorem** `TGLExt.EquationOfTruth.hasDerivAt_reading_flow` (proof elided · prova elidida)

> d/du P(truthFlow u x) = 0 (parametro em 𝕜; para 𝕜 = ℝ e literalmente d/ds).

```lean
theorem hasDerivAt_reading_flow (x : E) (u : 𝕜) :
    HasDerivAt (fun v : 𝕜 => reading H (truthFlow H v x)) 0 u := …
```

**theorem** `TGLExt.EquationOfTruth.hasDerivAt_reading_T` (proof elided · prova elidida)

> A forma literal em s ∈ ℝ: d/ds P(T_s x) = 0 (qualquer estrutura real em E serve: a funcao
>     e constante por `reading_T`).

```lean
theorem hasDerivAt_reading_T [NormedSpace ℝ E] (x : E) (s : ℝ) :
    HasDerivAt (fun r : ℝ => reading H (T H r x)) 0 s := …
```

**theorem** `TGLExt.EquationOfTruth.hasDerivAt_flow` (proof elided · prova elidida)

> A dinamica inteira: d/du truthFlow u = (−H) · truthFlow u.

```lean
theorem hasDerivAt_flow (u : 𝕜) :
    HasDerivAt (fun v : 𝕜 => truthFlow H v) ((-H) * truthFlow H u) u := …
```

**theorem** `TGLExt.EquationOfTruth.hasDerivAt_flow_apply` (proof elided · prova elidida)

> Aplicada a x: d/du truthFlow u x = −H (truthFlow u x).

```lean
theorem hasDerivAt_flow_apply (x : E) (u : 𝕜) :
    HasDerivAt (fun v : 𝕜 => truthFlow H v x) (-(H (truthFlow H u x))) u := …
```

**theorem** `TGLExt.EquationOfTruth.flow_derivative_ne_zero_at_zero` (proof elided · prova elidida)

> Dinamica nao nula: fora da familia, a derivada em u = 0 e −H x ≠ 0,
>     enquanto a derivada da leitura e 0.

```lean
theorem flow_derivative_ne_zero_at_zero (x : E) (hx : x ∉ H.ker) :
    HasDerivAt (fun v : 𝕜 => truthFlow H v x) (-(H x)) 0 ∧ -(H x) ≠ 0 := …
```

**theorem** `TGLExt.EquationOfTruth.exp_apply_of_eigen` (proof elided · prova elidida)

> exp age num autovetor como a exponencial escalar do autovalor.

```lean
theorem exp_apply_of_eigen (A : E →L[𝕜] E) (μ : 𝕜) (v : E) (hv : A v = μ • v) :
    NormedSpace.exp A v = NormedSpace.exp μ • v := …
```

**theorem** `TGLExt.EquationOfTruth.T_apply_eigen` (proof elided · prova elidida)

> No autovetor de autovalor real ev: T_s v = e^{−s·ev} v.

```lean
theorem T_apply_eigen (H : E →L[𝕜] E) (ev : ℝ) (v : E) (hv : H v = (ev : 𝕜) • v) (s : ℝ) :
    T H s v = ((Real.exp (-(s * ev)) : ℝ) : 𝕜) • v := …
```

**theorem** `TGLExt.EquationOfTruth.flowTendsToFamily_of_finiteDimensional` (proof elided · prova elidida)

> ★ O limite espectral: para H auto-adjunto com forma nao-negativa, em dimensao finita,
>     T_s x → P x quando s → ∞ (os modos zero ficam; os demais decaem como e^{−s·ev}).

```lean
theorem flowTendsToFamily_of_finiteDimensional (H : E →L[𝕜] E) (hH : IsSelfAdjoint H)
    (hpos : ∀ x, 0 ≤ RCLike.re ⟪x, H x⟫_𝕜) :
    FlowTendsToFamily (fun s x => T H s x) (fun x => reading H x) := …
```

**theorem** `TGLExt.EquationOfTruth.conserved_iff_factors_penalty` (proof elided · prova elidida)

> ★ A reciproca INCONDICIONAL em dimensao finita, para a penalidade dos vinculos:
>     uma leitura continua e conservada ao longo de T_s = exp(−s H_3L) sse l = l ∘ P.

```lean
theorem conserved_iff_factors_penalty {ι : Type*} [Fintype ι] (D : ι → E →L[𝕜] E)
    {Y : Type*} [TopologicalSpace Y] [T2Space Y] (l : E → Y) (hl : Continuous l) :
    (∀ s, 0 ≤ s → ∀ x, l (T (penalty D) s x) = l x) ↔
      ∀ x, l x = l (reading (penalty D) x) := …
```

**def** `TGLExt.EquationOfTruth.profA`

```lean
noncomputable def profA (χ : ℝ) : ℝ := (cosh (χ / 2))⁻¹
```

**def** `TGLExt.EquationOfTruth.profQ`

```lean
noncomputable def profQ (χ : ℝ) : ℝ := tanh (χ / 2)
```

**theorem** `TGLExt.EquationOfTruth.hasDerivAt_profA` (proof elided · prova elidida)

```lean
theorem hasDerivAt_profA (χ : ℝ) :
    HasDerivAt profA (-(1 / 2) * profA χ * profQ χ) χ := …
```

**theorem** `TGLExt.EquationOfTruth.hasDerivAt_profQ` (proof elided · prova elidida)

```lean
theorem hasDerivAt_profQ (χ : ℝ) :
    HasDerivAt profQ ((1 / 2) * profA χ ^ 2) χ := …
```

**theorem** `TGLExt.EquationOfTruth.profA_zero` (proof elided · prova elidida)

```lean
theorem profA_zero : profA 0 = 1 := …
```

**theorem** `TGLExt.EquationOfTruth.profQ_zero` (proof elided · prova elidida)

```lean
theorem profQ_zero : profQ 0 = 0 := …
```

**theorem** `TGLExt.EquationOfTruth.profA_deriv_zero` (proof elided · prova elidida)

> a'(0) = 0.

```lean
theorem profA_deriv_zero : deriv profA 0 = 0 := …
```

**theorem** `TGLExt.EquationOfTruth.profQ_deriv_zero` (proof elided · prova elidida)

> q'(0) = 1/2.

```lean
theorem profQ_deriv_zero : deriv profQ 0 = 1 / 2 := …
```

**theorem** `TGLExt.EquationOfTruth.profA_second_deriv_zero` (proof elided · prova elidida)

> a''(0) = −1/4.

```lean
theorem profA_second_deriv_zero : deriv (deriv profA) 0 = -(1 / 4) := …
```


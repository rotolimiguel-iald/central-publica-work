<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 76 of 138 · parte 76 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_075.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_077.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.Santo` · v392 · 152 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Santo.lean)

> # SANTO — pedra CANDIDATA da unidade F1.TEMPO, rodada 2, módulo `TGLExt.Santo` (era `TheTimeIsNotAPost`: “O TEMPO NÃO É POSTO”)
>
> [⚠ AO LADO (13/10/2026 — RODADA DE NOMES, construtor da gerência c1, em nome próprio; por decisão do operador, verbatim sha16
> `0ddffcdb0a9c7b5e`, `work\cunhagens_13out\OPERADOR_13out_nomes_identidade_cordeiro_torre_verbatim.txt`): «tempo=relação
> modular=Santo». O nome da pedra passa de `TheTimeIsNotAPost` a `TGLExt.Santo`; o nome do TEMPO na pedra é [ONTO] do operador
> (12/10: «não consigo nomear, senão como “santo”»), NÃO um termo: o conteúdo [REAL] segue sendo o que está provado abaixo.
> Esta rodada muda SÓ nomes: o namespace/módulo e cinco identificadores, pelas ressalvas do relatório R2 (A-R2-01 e N2) —
> `the_two_regimes_of_time` → `isometry_dephasing_and_clock_conjunction` (o termo é a conjunção de nove cláusulas; a
> identificação com os dois regimes da casa segue [OPEN]); `the_face_lands` → `dephase_tendsto_expectation_reexport`;
> `face_clock_has_no_period` → `decay_clock_has_no_period`; `face_has_a_limit` → `orbit_tendsto_center_reexport`;
> `face_distinguishes_instants` → `diagFlow_distinguishes_instants_reexport` (a palavra “face” sai dos nomes: é a do regime
> hiperbólico da casa). NENHUM enunciado e NENHUMA prova muda: a conferência é lida do kernel (tipo e termo de cada
> constante, módulo o prefixo e as cinco renomeações), em `work\nomes_e_verdade_13out\TABELA_INVARIANCIA.json`. Nunca citar
> “os dois regimes do tempo provados” nem “a face” como regime. O texto abaixo é o da R2 (`4d8a82591badd010`), intacto como
> registro, salvo os identificadores citados. NÃO instalada no Nós.]
>
> Construída no SANDBOX da F1.TEMPO (gerência c1, 12/10/2026), NÃO instalada no kernel do Nós. R2: é a pedra R1
> (fonte sha256 7105eda468b60309…) corrigida SÓ pela lista E5 do ADENDO R2 (`5_R2/0_ADENDO/ADENDO_R2.md`, sha256
> ab13c0f27a7f4cf5…, congelado por `FREEZE_R2.json`, sha256 0737f608505afdb5…). O nome é provisório: por
> POSTO=RANK (o operador, 10/10), o nome da R1 contradizia `flow_full_rank` (todo instante finito tem posto PLENO);
> o nome final é do operador (como PALAVRA e FUNDAÇÃO).
>
> Objeto: a segunda parte do texto do operador de 12/10/2026 (verbatim, conferido por sha256 fora deste
> arquivo: «O que mais me fascina é a impossibilidade de definição do tempo.» [...] até o fim). A cunhagem é do
> operador. Esta pedra prova SÓ as afirmações pré-registradas que têm forma matemática (PREREGISTRO.json da
> F1.TEMPO, congelado por FREEZE.json; ADENDO R2 aditivo). Um teorema aqui é validade matemática na face
> testada; não é creditação e não move o gate.
>
> Estatutos (régua da casa):
> * [REAL] — o que este arquivo prova em kernel (cada declaração com `#print axioms` no fim);
> * re-exportações — termos já existentes no kernel do Nós, com o tipo original (sondas `example` nos dois
>   sentidos), medidos aqui no trio de axiomas;
> * [KNOWN] — fica FORA do kernel: o teorema de Pauli em dimensão infinita (Pauli 1933/1958; Galapon 2002;
>   Wintner 1947; Wielandt 1949), …

**def** `TGLExt.Santo.psiPlus`

> ψ₊ = ½·[[1,1],[1,1]] — o estado de coerência máxima em 2×2 (sondas).

```lean
def psiPlus : Matrix (Fin 2) (Fin 2) ℂ := (1 / 2 : ℂ) • !![1, 1; 1, 1]
```

**theorem** `TGLExt.Santo.psiPlus_apply` (proof elided · prova elidida)

```lean
theorem psiPlus_apply (i j : Fin 2) : psiPlus i j = ((1 / 2 : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Santo.psiPlus_01_ne_zero` (proof elided · prova elidida)

```lean
theorem psiPlus_01_ne_zero : psiPlus 0 1 ≠ 0 := …
```

**theorem** `TGLExt.Santo.psiPlus_trace` (proof elided · prova elidida)

```lean
theorem psiPlus_trace : psiPlus.trace = 1 := …
```

**theorem** `TGLExt.Santo.psiPlus_posSemidef` (proof elided · prova elidida)

```lean
theorem psiPlus_posSemidef : psiPlus.PosSemidef := …
```

**theorem** `TGLExt.Santo.psiPlus_not_diagonal` (proof elided · prova elidida)

```lean
theorem psiPlus_not_diagonal : psiPlus ≠ diagExpect psiPlus := …
```

**def** `TGLExt.Santo.gRate`

> A taxa genérica de defasagem em 2×2: zero na diagonal, `γ` fora dela.

```lean
def gRate (γ : ℝ) : Fin 2 → Fin 2 → ℝ := fun i j => if i = j then 0 else γ
```

**theorem** `TGLExt.Santo.gRate_00` (proof elided · prova elidida)

```lean
theorem gRate_00 (γ : ℝ) : gRate γ 0 0 = 0 := …
```

**theorem** `TGLExt.Santo.gRate_01` (proof elided · prova elidida)

```lean
theorem gRate_01 (γ : ℝ) : gRate γ 0 1 = γ := …
```

**theorem** `TGLExt.Santo.gRate_10` (proof elided · prova elidida)

```lean
theorem gRate_10 (γ : ℝ) : gRate γ 1 0 = γ := …
```

**theorem** `TGLExt.Santo.gRate_11` (proof elided · prova elidida)

```lean
theorem gRate_11 (γ : ℝ) : gRate γ 1 1 = 0 := …
```

**theorem** `TGLExt.Santo.gRate_diag` (proof elided · prova elidida)

```lean
theorem gRate_diag (γ : ℝ) (i : Fin 2) : gRate γ i i = 0 := …
```

**theorem** `TGLExt.Santo.gRate_off` (proof elided · prova elidida)

```lean
theorem gRate_off {γ : ℝ} (hγ : 0 < γ) (i j : Fin 2) (h : i ≠ j) : 0 < gRate γ i j := …
```

**theorem** `TGLExt.Santo.gRate_nonneg` (proof elided · prova elidida)

```lean
theorem gRate_nonneg {γ : ℝ} (hγ : 0 ≤ γ) (i j : Fin 2) : 0 ≤ gRate γ i j := …
```

**theorem** `TGLExt.Santo.dephase_apply` (proof elided · prova elidida)

> Entrada do semigrupo de defasagem (forma explícita da definição do kernel).

```lean
theorem dephase_apply {n : Type} (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) (i j : n) :
    dephase g t x i j = ((Real.exp (-(t * g i j)) : ℝ) : ℂ) * x i j := …
```

**theorem** `TGLExt.Santo.no_time_matrix` (proof elided · prova elidida)

> **T1.a (forma geral).** Para todo tipo finito NÃO VAZIO `ι` e todo escalar `c ≠ 0`,
>     `T H − H T ≠ c·1`.

```lean
theorem no_time_matrix {ι : Type} [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (T H : Matrix ι ι ℂ) {c : ℂ} (hc : c ≠ 0) :
    T * H - H * T ≠ c • (1 : Matrix ι ι ℂ) := …
```

**theorem** `TGLExt.Santo.no_time_matrix_fin` (proof elided · prova elidida)

> **T1.a (Fin n, c = i).** Ligado POR TERMO a `TGLExt.no_finite_weyl_pair` (o fato já existia, R22):
>     `HT − TH ≠ −i·1` ⟺ `TH − HT ≠ i·1`.

```lean
theorem no_time_matrix_fin (n : ℕ) (hn : 0 < n) (T H : Matrix (Fin n) (Fin n) ℂ) :
    T * H - H * T ≠ Complex.I • (1 : Matrix (Fin n) (Fin n) ℂ) := …
```

**theorem** `TGLExt.Santo.commutator_far_from_scalar` (proof elided · prova elidida)

> **T1.b (opcional) — forma quantitativa.** O comutador é ortogonal de Frobenius à identidade:
>     `Σ|TH − HT − c·1|² = Σ|TH − HT|² + |ι|·|c|²`. Logo `‖TH − HT − c·1‖_F ≥ √|ι|·|c|`: o tempo não é nem
>     aproximadamente uma matriz.

```lean
theorem commutator_far_from_scalar {ι : Type} [Fintype ι] [DecidableEq ι]
    (T H : Matrix ι ι ℂ) (c : ℂ) :
    purityR (T * H - H * T - c • (1 : Matrix ι ι ℂ))
      = purityR (T * H - H * T) + (Fintype.card ι : ℝ) * Complex.normSq c := …
```

**theorem** `TGLExt.Santo.no_finite_spectral_translation` (proof elided · prova elidida)

> **T1.c — forma de Weyl (translação espectral) na face finita.** Para `ι` finito não vazio, não
>     existe `V` invertível com `V⁻¹ H V = H + s·1`, `s ≠ 0`: o traço é invariante por conjugação e
>     `tr(H + s·1) = tr H + s·|ι|`. O mecanismo do argumento de Pauli é impossível em dimensão finita.

```lean
theorem no_finite_spectral_translation {ι : Type} [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (V H : Matrix ι ι ℂ) (hV : IsUnit V) {s : ℂ} (hs : s ≠ 0) :
    V⁻¹ * H * V ≠ H + s • (1 : Matrix ι ι ℂ) := …
```

**theorem** `TGLExt.Santo.probe_commutator_far_from_scalar` (proof elided · prova elidida)

> Sonda V-T1-b: caso de igualdade `T = H = 0`, `ι = Fin 2`, `c = i`: `purityR(−i·1) = 2`.

```lean
theorem probe_commutator_far_from_scalar :
    purityR ((0 : Matrix (Fin 2) (Fin 2) ℂ) * 0 - 0 * 0 - Complex.I • (1 : Matrix (Fin 2) (Fin 2) ℂ))
      = 2 := …
```

**theorem** `TGLExt.Santo.commutator_can_be_nonzero` (proof elided · prova elidida)

> **Controle C-T1-a** — a afirmação falsa *nenhum comutador é não nulo* CAI: em M₂(ℂ),
>     `E₀₁ E₁₀ − E₁₀ E₀₁ = diag(1, −1) ≠ 0`. A obstrução de T1 é só o traço da identidade.

```lean
theorem commutator_can_be_nonzero : ∃ T H : Matrix (Fin 2) (Fin 2) ℂ, T * H - H * T ≠ 0 := …
```

**theorem** `TGLExt.Santo.empty_dimension_admits_time` (proof elided · prova elidida)

> **Controle C-T1-b** — sem não vacuidade (`n = 0`) a igualdade VALE trivialmente: a hipótese
>     `0 < n` (ou `Nonempty ι`) é necessária.

```lean
theorem empty_dimension_admits_time (T H : Matrix (Fin 0) (Fin 0) ℂ) :
    T * H - H * T = Complex.I • (1 : Matrix (Fin 0) (Fin 0) ℂ) := …
```

**theorem** `TGLExt.Santo.weyl_pair_lives_in_L2` (proof elided · prova elidida)

> **Controle C-T1-c** (re-citação; tipo original de `TGLV350.Regular.characterMultiplier_weyl`): em
>     L²(ℝ, H) o par de Weyl EXISTE — a obstrução de T1 não vale em dimensão infinita sem piso. Esta pedra
>     não afirma o contrário.

```lean
theorem weyl_pair_lives_in_L2 {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] (s t : ℝ) :
    TGLV350.Regular.characterMultiplier (H := H) s * TGLV350.Regular.shift t
        * star (TGLV350.Regular.characterMultiplier (H := H) s)
      = Complex.exp (-Complex.I * (s : ℂ) * (t : ℂ)) • TGLV350.Regular.shift t := …
```

**theorem** `TGLExt.Santo.no_bounded_spectral_translation` (proof elided · prova elidida)

> **T2.b (opcional) — face LIMITADA do mecanismo de Pauli.** Numa ℂ-álgebra de Banach unital não trivial,
>     não existem `V` invertível e `s ≠ 0` com `V⁻¹ H V = H + s·1`: o espectro é invariante por conjugação,
>     translada por `s`, e é compacto e não vazio — um compacto não vazio de ℂ não é invariante por translação
>     `s ≠ 0`. NÃO é o teorema de Pauli (que trata `H` ilimitado e só semilimitado).

```lean
theorem no_bounded_spectral_translation {A : Type*} [NormedRing A] [NormedAlgebra ℂ A]
    [CompleteSpace A] [Nontrivial A] (V : Aˣ) (H : A) {s : ℂ} (hs : s ≠ 0) :
    (↑V⁻¹ : A) * H * ↑V ≠ H + algebraMap ℂ A s := …
```

**theorem** `TGLExt.Santo.probe_bounded_spectral_translation` (proof elided · prova elidida)

> Sonda V-T2-b (E5.09: COM enunciado, não mais `True`): `A = M₂(ℂ)` com a norma de operador L2, `V = 1`,
>     `H = 0`, `s = 1` — as hipóteses de T2.b (álgebra de Banach unital não trivial) são habitadas e a
>     instância é a própria desigualdade.

```lean
theorem probe_bounded_spectral_translation :
    (((1 : (Matrix (Fin 2) (Fin 2) ℂ)ˣ)⁻¹ : (Matrix (Fin 2) (Fin 2) ℂ)ˣ) : Matrix (Fin 2) (Fin 2) ℂ) * 0
        * ((1 : (Matrix (Fin 2) (Fin 2) ℂ)ˣ) : Matrix (Fin 2) (Fin 2) ℂ)
      ≠ 0 + algebraMap ℂ (Matrix (Fin 2) (Fin 2) ℂ) 1 := …
```

**theorem** `TGLExt.Santo.probe_bounded_spectral_translation_complex` (proof elided · prova elidida)

> Sonda V-T2-b (segunda instância, comutativa): `A = ℂ`, `V = 1`, `H = 0`, `s = 1`.

```lean
theorem probe_bounded_spectral_translation_complex :
    (((1 : ℂˣ)⁻¹ : ℂˣ) : ℂ) * 0 * ((1 : ℂˣ) : ℂ) ≠ 0 + algebraMap ℂ ℂ 1 := …
```

**theorem** `TGLExt.Santo.modular_flow_is_a_kms_group` (proof elided · prova elidida)

> **T3.a.** Para `ρ` positiva-definida, `σ_t = Ad(ρ^{it})`: (i) `σ₀ = id`; (ii) `σ_s∘σ_t = σ_{s+t}`;
>     (iii) *-automorfismo; (iv) `ω∘σ_t = ω`; (v) KMS na forma de Gibbs; (vi) `ρ^{it}` unitário (fluxo
>     INTERNO). Composição de termos do kernel (ModularFlow, FiniteTomita). Nome R2 (E5.06; achado M3(1), sonda
>     AUD-4): o enunciado vale para TODA `ρ` PosDef, inclusive `ρ = 1` (fluxo congelado; sonda abaixo) — o nome
>     diz só que o fluxo modular é um grupo KMS; a hipótese do tempo térmico (Connes–Rovelli 1994) é [KNOWN] e
>     NÃO é afirmada. Tipo idêntico ao da R1.

```lean
theorem modular_flow_is_a_kms_group {n : Type} [Fintype n] [DecidableEq n]
    (ρ : Matrix n n ℂ) (hρ : ρ.PosDef) :
    (∀ a, sigma ρ 0 a = a) ∧
    (∀ s t a, sigma ρ s (sigma ρ t a) = sigma ρ (s + t) a) ∧
    (∀ t a b, sigma ρ t (a * b) = sigma ρ t a * sigma ρ t b) ∧
    (∀ t, sigma ρ t 1 = 1) ∧
    (∀ t a, sigma ρ t aᴴ = (sigma ρ t a)ᴴ) ∧
    (∀ t a, gibbs ρ (sigma ρ t a) = gibbs ρ a) ∧
    (∀ a b, gibbs ρ (a * b) = gibbs ρ (b * Delta ρ a)) ∧
    (∀ t, modPow ρ t ∈ unitary (Matrix n n ℂ)) := …
```

**theorem** `TGLExt.Santo.fixed_sector_is_the_centralizer` (proof elided · prova elidida)

> **T3.b (i) — re-exportação** de `TGLExt.sigma_fixed_iff_diag`: o setor fixo do fluxo modular da
>     diagonal não degenerada é o centralizador.

```lean
theorem fixed_sector_is_the_centralizer {n : Type} [Fintype n] [DecidableEq n]
    (d : n → ℝ) (hd : ∀ i, 0 < d i) (hinj : Function.Injective d) (x : Matrix n n ℂ) :
    (∀ t, sigma (rhoD d) t x = x) ↔ x = diagExpect x := …
```

**theorem** `TGLExt.Santo.tracial_state_freezes_the_flow` (proof elided · prova elidida)

> **T3.b (ii) — re-exportação** de `TGLExt.absoluteOne_flow_trivial`: o estado tracial (o Um absoluto,
>     `I/n`) congela o fluxo modular.

```lean
theorem tracial_state_freezes_the_flow {Region n : Type} [Fintype n] [DecidableEq n] [Nonempty n]
    (O : Region) (t : ℝ) (a : Matrix n n ℂ) : (absoluteOneField Region n).flow O t a = a := …
```

**theorem** `TGLExt.Santo.nontracial_state_rejects_the_identity_flow` (proof elided · prova elidida)

> **T3.b (iii) — re-exportação** de `ChatgptAudit.NonKMSProbe.identity_flow_not_kms`: estado não tracial
>     ⟹ o fluxo identidade NÃO é KMS («uma álgebra que nunca comuta por completo»). CONDICIONAL na forma: exige
>     uma testemunha AQFT `W` com `A`, `B` na cunha direita e contraste (E5.13; achado M5). HABITADA abaixo pela
>     sonda `probe_identity_flow_not_kms_inhabited` (com `theSpecificAQFTWitness`, WedgeNet.lean; opcional,
>     feita); a versão de FACE FINITA, obrigatória, é `identity_flow_not_kms_finite`.

```lean
theorem nontracial_state_rejects_the_identity_flow (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness)
    (A B : W.H →L[ℂ] W.H) (hA : A ∈ W.net TGL.SpecificAQFT.rightWedge)
    (hB : B ∈ W.net TGL.SpecificAQFT.rightWedge)
    (hcontrast : inner ℂ ((star A) W.vac) (B W.vac) ≠ inner ℂ ((star B) W.vac) (A W.vac)) :
    ¬ TGLExt.ContratoQGv31.KMSAt W (fun _ => LinearIsometryEquiv.refl ℂ W.H) 1 := …
```

**theorem** `TGLExt.Santo.gibbs_rho_two_thirds_E01_E10` (proof elided · prova elidida)

> `ω(ab) = 2/3` para `ρ = diag(2/3, 1/3)`, `a = E₀₁`, `b = E₁₀` (`gibbs ρ x = tr(ρ x)`, FiniteTomita).

```lean
theorem gibbs_rho_two_thirds_E01_E10 :
    gibbs (rhoD ![(2 / 3 : ℝ), 1 / 3]) (!![0, 1; 0, 0] * !![0, 0; 1, 0]) = (2 / 3 : ℂ) := …
```

**theorem** `TGLExt.Santo.gibbs_rho_two_thirds_E10_E01` (proof elided · prova elidida)

> `ω(ba) = 1/3` para os mesmos `ρ`, `a`, `b`.

```lean
theorem gibbs_rho_two_thirds_E10_E01 :
    gibbs (rhoD ![(2 / 3 : ℝ), 1 / 3]) (!![0, 0; 1, 0] * !![0, 1; 0, 0]) = (1 / 3 : ℂ) := …
```

**theorem** `TGLExt.Santo.identity_flow_not_kms_finite` (proof elided · prova elidida)

> **T3.b (iii), FACE FINITA (E5.13, obrigatória).** Com `ρ = diag(2/3, 1/3)` (positiva-definida e NÃO tracial:
>     `probe_rho_two_thirds_posDef`, `probe_rho_two_thirds_not_tracial`), `a = E₀₁`, `b = E₁₀`:
>     `ω(ab) = 2/3 ≠ 1/3 = ω(ba)`. O fluxo identidade só seria KMS para `ω` se `ω(ab) = ω(ba)` para todo par;
>     logo NÃO é KMS para este `ω`. É a metade de kernel do controle C-T3-b, sem a constante da casa (gap 1/3).

```lean
theorem identity_flow_not_kms_finite :
    gibbs (rhoD ![(2 / 3 : ℝ), 1 / 3]) (!![0, 1; 0, 0] * !![0, 0; 1, 0])
      ≠ gibbs (rhoD ![(2 / 3 : ℝ), 1 / 3]) (!![0, 0; 1, 0] * !![0, 1; 0, 0]) := …
```

**theorem** `TGLExt.Santo.identity_flow_not_kms_finite'` (proof elided · prova elidida)

> A forma negada: para este `ρ` NÃO vale `∀ x y, ω(xy) = ω(yx)` (a identidade que o fluxo identidade
>     exigiria na forma KMS).

```lean
theorem identity_flow_not_kms_finite' :
    ¬ ∀ x y : Matrix (Fin 2) (Fin 2) ℂ,
      gibbs (rhoD ![(2 / 3 : ℝ), 1 / 3]) (x * y) = gibbs (rhoD ![(2 / 3 : ℝ), 1 / 3]) (y * x) := …
```

**theorem** `TGLExt.Santo.tracial_state_satisfies_pair_identity` (proof elided · prova elidida)

> **Controle (face finita) — a hipótese NÃO TRACIAL pesa:** com `ρ = diag(1/2, 1/2)` (tracial) a igualdade
>     do par VALE; enunciar a versão finita com `ρ` tracial seria falso.

```lean
theorem tracial_state_satisfies_pair_identity :
    gibbs (rhoD ![(1 / 2 : ℝ), 1 / 2]) (!![0, 1; 0, 0] * !![0, 0; 1, 0])
      = gibbs (rhoD ![(1 / 2 : ℝ), 1 / 2]) (!![0, 0; 1, 0] * !![0, 1; 0, 0]) := …
```

**theorem** `TGLExt.Santo.star_inner_eq_state` (proof elided · prova elidida)

> `⟪A*Ω, BΩ⟫ = ⟪Ω, (AB)Ω⟫` (adjunto), genérico na testemunha AQFT.

```lean
theorem star_inner_eq_state (W : TGL.SpecificAQFT.TGLSpecificAQFTWitness) (A B : W.H →L[ℂ] W.H) :
    inner ℂ ((star A) W.vac) (B W.vac) = inner ℂ W.vac ((A * B) W.vac) := …
```

**theorem** `TGLExt.Santo.probe_identity_flow_not_kms_inhabited` (proof elided · prova elidida)

> **T3.b (iii) HABITADA (E5.13, opcional, feita).** A testemunha concreta `theSpecificAQFTWitness`
>     (WedgeNet.lean), cuja rede na cunha direita é o fator `theFactorObject mixProfile` (`wedgeNet_M`) com
>     estado NÃO tracial (`omega_not_tracial`; pesos `w 0 = 1/3 ≠ 1/2`), rejeita o fluxo identidade: TODAS as
>     hipóteses de `nontracial_state_rejects_the_identity_flow` são exibidas. Rota da sonda P02 da rodada 2
>     (tentativa preservada).

```lean
theorem probe_identity_flow_not_kms_inhabited :
    ¬ TGLExt.ContratoQGv31.KMSAt TGLExt.theSpecificAQFTWitness
      (fun _ => LinearIsometryEquiv.refl ℂ TGLExt.theSpecificAQFTWitness.H) 1 := …
```

**theorem** `TGLExt.Santo.probe_rho_two_thirds_posDef` (proof elided · prova elidida)

> Sonda V-T3-a: `ρ = diag(2/3, 1/3)` é positiva-definida (hipótese de T3.a habitada) …

```lean
theorem probe_rho_two_thirds_posDef : (rhoD ![(2 / 3 : ℝ), 1 / 3]).PosDef := …
```

**theorem** `TGLExt.Santo.probe_rho_two_thirds_not_tracial` (proof elided · prova elidida)

> … e NÃO é tracial (difere do Um absoluto `I/2`).

```lean
theorem probe_rho_two_thirds_not_tracial : rhoD ![(2 / 3 : ℝ), 1 / 3] ≠ absoluteRho (Fin 2) := …
```

**theorem** `TGLExt.Santo.unitary_keeps_spectrum_and_purity` (proof elided · prova elidida)

> **T4.a.** A conjugação unitária conserva o espectro (polinômio característico) e a pureza.

```lean
theorem unitary_keeps_spectrum_and_purity {n : Type} [Fintype n] [DecidableEq n]
    (U : (Matrix n n ℂ)ˣ) (hU : (U : Matrix n n ℂ) ∈ unitary (Matrix n n ℂ)) (x : Matrix n n ℂ) :
    ((U : Matrix n n ℂ) * x * ((U⁻¹ : (Matrix n n ℂ)ˣ) : Matrix n n ℂ)).charpoly = x.charpoly ∧
    purity ((U : Matrix n n ℂ) * x * (U : Matrix n n ℂ)ᴴ) = purity x := …
```

**theorem** `TGLExt.Santo.isometry_iterate'` (proof elided · prova elidida)

> Iterada de isometria é isometria.

```lean
theorem isometry_iterate' {X : Type*} [PseudoMetricSpace X] {f : X → X} (hf : Isometry f) (k : ℕ) :
    Isometry (f^[k]) := …
```

**theorem** `TGLExt.Santo.isometry_orbit_converges_only_if_fixed` (proof elided · prova elidida)

> **T4.b (abstrato, discreto) — NADA POUSA SOB ISOMETRIA.** Num espaço métrico, se `f` é isometria e
>     `fᵏ(x) → z`, então `x = z` e `f z = z`: só os pontos fixos têm órbita convergente.

```lean
theorem isometry_orbit_converges_only_if_fixed {X : Type*} [MetricSpace X] {f : X → X}
    (hf : Isometry f) {x z : X}
    (h : Filter.Tendsto (fun k : ℕ => f^[k] x) Filter.atTop (nhds z)) : x = z ∧ f z = z := …
```

**theorem** `TGLExt.Santo.isometric_flow_converges_only_if_fixed` (proof elided · prova elidida)

> **T4.b (abstrato, contínuo).** Se `φ_{s+t} = φ_s∘φ_t`, cada `φ_s` é isometria e `φ_t(x) → z`
>     (`t → ∞`), então `x = z` e `φ_s z = z` para todo `s`.

```lean
theorem isometric_flow_converges_only_if_fixed {X : Type*} [MetricSpace X] (φ : ℝ → X → X)
    (hgrp : ∀ s t x, φ (s + t) x = φ s (φ t x)) (hiso : ∀ s, Isometry (φ s)) {x z : X}
    (h : Filter.Tendsto (fun t => φ t x) Filter.atTop (nhds z)) : x = z ∧ ∀ s, φ s z = z := …
```

**theorem** `TGLExt.Santo.rotation_isometry` (proof elided · prova elidida)

> A rotação de ℂ por um ângulo é isometria.

```lean
theorem rotation_isometry (φ : ℝ) : Isometry (fun w : ℂ => Complex.exp ((φ : ℂ) * Complex.I) * w) := …
```

**theorem** `TGLExt.Santo.probe_rotation_orbit_has_no_limit` (proof elided · prova elidida)

> Sonda V-T4-a: `f(z) = e^{i}·z` em ℂ é isometria, `1` não é fixo; por T4.b a órbita de `1` NÃO converge
>     (o ângulo não tem limite: prova-se a ausência dele).

```lean
theorem probe_rotation_orbit_has_no_limit :
    ¬ ∃ z : ℂ, Filter.Tendsto
      (fun k : ℕ => (fun w : ℂ => Complex.exp (((1 : ℝ) : ℂ) * Complex.I) * w)^[k] 1)
      Filter.atTop (nhds z) := …
```

**theorem** `TGLExt.Santo.frobenius_norm_eq_purityR` (proof elided · prova elidida)

> A norma de Frobenius é a raiz da pureza real: `‖A‖_F = (Σ|Aᵢⱼ|²)^{1/2}`.

```lean
theorem frobenius_norm_eq_purityR {n : Type} [Fintype n] (A : Matrix n n ℂ) :
    ‖A‖ = (purityR A) ^ (1 / 2 : ℝ) := …
```

**theorem** `TGLExt.Santo.unitary_conj_isometry` (proof elided · prova elidida)

> **T4.b, instância (i).** `Ad(U)`, `U` unitário, é isometria de Frobenius em Mₙ(ℂ).

```lean
theorem unitary_conj_isometry {n : Type} [Fintype n] [DecidableEq n]
    (U : Matrix n n ℂ) (hU : U ∈ unitary (Matrix n n ℂ)) :
    Isometry (fun x : Matrix n n ℂ => U * x * Uᴴ) := …
```

**theorem** `TGLExt.Santo.modular_flow_is_isometry` (proof elided · prova elidida)

> O fluxo modular `σ_t` de QUALQUER `ρ` é isometria de Frobenius (é `Ad(ρ^{it})`, `ρ^{it}` unitário).

```lean
theorem modular_flow_is_isometry {n : Type} [Fintype n] [DecidableEq n]
    (ρ : Matrix n n ℂ) (t : ℝ) : Isometry (sigma ρ t) := …
```

**theorem** `TGLExt.Santo.modular_orbit_converges_iff_diagonal` (proof elided · prova elidida)

> **T4.b, instância (ii).** Para `rhoD d` (pesos positivos injetivos), `t ↦ σ_t(x)` converge ⟺
>     `x = E_D(x)`: só o centralizador «pousa», e ele não se move. Rota: isometria de Frobenius (instância i) +
>     T4.b contínuo + `sigma_fixed_iff_diag`. (Topologia: a de `Matrix`, a mesma da métrica de Frobenius.)

```lean
theorem modular_orbit_converges_iff_diagonal {n : Type} [Fintype n] [DecidableEq n]
    (d : n → ℝ) (hd : ∀ i, 0 < d i) (hinj : Function.Injective d) (x : Matrix n n ℂ) :
    (∃ z, Filter.Tendsto (fun t => sigma (rhoD d) t x) Filter.atTop (nhds z)) ↔
      x = diagExpect x := …
```

**theorem** `TGLExt.Santo.modular_orbit_converges_iff_diagonal_entrywise` (proof elided · prova elidida)

> **T4.b, instância (ii), segunda rota (entrada a entrada).** A mesma conclusão pela rotação de ℂ em cada
>     coerência (o fluxo modular gira `xᵢⱼ` pela fase `e^{it(log dᵢ − log dⱼ)}`) + T4.b contínuo em ℂ.

```lean
theorem modular_orbit_converges_iff_diagonal_entrywise {n : Type} [Fintype n] [DecidableEq n]
    (d : n → ℝ) (hd : ∀ i, 0 < d i) (hinj : Function.Injective d) (x : Matrix n n ℂ) :
    (∃ z, Filter.Tendsto (fun t => sigma (rhoD d) t x) Filter.atTop (nhds z)) ↔
      x = diagExpect x := …
```

**theorem** `TGLExt.Santo.light_flow_group` (proof elided · prova elidida)

> Lei de grupo do implementador modular da luz: `Δ^{i(s+t)} = Δ^{is}·Δ^{it}` (de `V_add` do boost da cunha).
>     CONDICIONAL: exige um `FockCertificate`, sem habitante exibido (E5.13; TheImportedSecondQuantization.lean
>     l.66: nenhum habitante é exibido).

```lean
theorem light_flow_group {L : TGLExt.ImportedSQ.LightOneParticle}
    (C : TGLExt.ImportedSQ.FockCertificate L) (s t : ℝ) (ψ : C.F) :
    TGLExt.ImportedSQ.lightDelta C (s + t) ψ =
      TGLExt.ImportedSQ.lightDelta C s (TGLExt.ImportedSQ.lightDelta C t ψ) := …
```

**theorem** `TGLExt.Santo.light_modular_orbit_converges_iff_post` (proof elided · prova elidida)

> **T4.b, instância (iii) (opcional).** No grupo modular da luz (`lightDelta`, isometrias lineares):
>     `t ↦ Δ^{it}ψ` converge ⟺ `H_min ψ = 0` — só o posto pousa, e o posto não se move
>     (`hmin_zero_iff_modular_fixed`, o mesmo conjunto fixo de `the_post_is_the_modular_zero`).
>     CONDICIONAL: exige um `FockCertificate`, sem habitante exibido (E5.13; TheImportedSecondQuantization.lean
>     l.66: nenhum habitante é exibido); NÃO é teorema incondicional desta pedra.

```lean
theorem light_modular_orbit_converges_iff_post {L : TGLExt.ImportedSQ.LightOneParticle}
    (C : TGLExt.ImportedSQ.FockCertificate L) (ψ : C.F) :
    (∃ z, Filter.Tendsto (fun t => TGLExt.ImportedSQ.lightDelta C t ψ) Filter.atTop (nhds z)) ↔
      TGLExt.QGReaderUVLock.HminMic C ψ = 0 := …
```

**theorem** `TGLExt.Santo.probe_modular_orbit_of_psiPlus_has_no_limit` (proof elided · prova elidida)

> Sonda da instância (ii): com `d = (2/3, 1/3)` (positivos, injetivos) e `x = ψ₊` (não diagonal), a órbita
>     modular de `ψ₊` NÃO converge — a órbita gira sem pousar (isometria).

```lean
theorem probe_modular_orbit_of_psiPlus_has_no_limit :
    ¬ ∃ z, Filter.Tendsto (fun t => sigma (rhoD ![(2 / 3 : ℝ), 1 / 3]) t psiPlus)
      Filter.atTop (nhds z) := …
```

**def** `TGLExt.Santo.schurDiag`

> **T4.c — o VOLUME na base das unidades matriciais.** O multiplicador de Schur `S_m(x)ᵢⱼ = mᵢⱼ·xᵢⱼ` tem
>     como matriz `diag(m)` sobre `n × n`.

```lean
def schurDiag {n : Type} [Fintype n] [DecidableEq n] (m : n → n → ℂ) : Matrix (n × n) (n × n) ℂ :=
  Matrix.diagonal (fun p => m p.1 p.2)
```

**theorem** `TGLExt.Santo.schurDiag_mulVec` (proof elided · prova elidida)

```lean
theorem schurDiag_mulVec {n : Type} [Fintype n] [DecidableEq n] (m : n → n → ℂ) (x : Matrix n n ℂ)
    (p : n × n) :
    (schurDiag m).mulVec (fun q => x q.1 q.2) p = m p.1 p.2 * x p.1 p.2 := …
```

**theorem** `TGLExt.Santo.schurDiag_is_the_dephasing` (proof elided · prova elidida)

> A matriz de Schur das taxas É o semigrupo de defasagem do kernel, na base das unidades matriciais.

```lean
theorem schurDiag_is_the_dephasing {n : Type} [Fintype n] [DecidableEq n] (g : n → n → ℝ) (t : ℝ)
    (x : Matrix n n ℂ) :
    (schurDiag (fun i j => ((Real.exp (-(t * g i j)) : ℝ) : ℂ))).mulVec (fun q => x q.1 q.2)
      = fun q => dephase g t x q.1 q.2 := …
```

**theorem** `TGLExt.Santo.schurDiag_is_the_modular_flow` (proof elided · prova elidida)

> A matriz de Schur das fases É o fluxo modular de `rhoD d` (`sigma_diagonal_apply`).

```lean
theorem schurDiag_is_the_modular_flow {n : Type} [Fintype n] [DecidableEq n] (d : n → ℝ)
    (hd : ∀ i, 0 < d i) (t : ℝ) (x : Matrix n n ℂ) :
    (schurDiag (fun i j => Complex.exp ((t : ℂ) * Complex.I
        * ((Real.log (d i) : ℂ) - (Real.log (d j) : ℂ))))).mulVec (fun q => x q.1 q.2)
      = fun q => sigma (rhoD d) t x q.1 q.2 := …
```

**theorem** `TGLExt.Santo.dephase_volume` (proof elided · prova elidida)

> **T4.c (c1).** Defasagem: `det = e^{−t·Σᵢⱼ gᵢⱼ}`.

```lean
theorem dephase_volume {n : Type} [Fintype n] [DecidableEq n] (g : n → n → ℝ) (t : ℝ) :
    (schurDiag (fun i j => ((Real.exp (-(t * g i j)) : ℝ) : ℂ))).det
      = ((Real.exp (-(t * ∑ i, ∑ j, g i j)) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Santo.dephase_volume_lt_one` (proof elided · prova elidida)

> **T4.c (c1), contração.** Com `t > 0`, `g ≥ 0` e algum `gᵢⱼ > 0`, o volume CONTRAI (`< 1`).

```lean
theorem dephase_volume_lt_one {n : Type} [Fintype n] (g : n → n → ℝ) (hg : ∀ i j, 0 ≤ g i j)
    (hpos : ∃ i j, 0 < g i j) {t : ℝ} (ht : 0 < t) :
    Real.exp (-(t * ∑ i, ∑ j, g i j)) < 1 := …
```

**theorem** `TGLExt.Santo.modular_volume_one` (proof elided · prova elidida)

> **T4.c (c2).** Fluxo modular de `rhoD d`: `det = 1` — o volume se CONSERVA.

```lean
theorem modular_volume_one {n : Type} [Fintype n] [DecidableEq n] (d : n → ℝ) (t : ℝ) :
    (schurDiag (fun i j => Complex.exp ((t : ℂ) * Complex.I
        * ((Real.log (d i) : ℂ) - (Real.log (d j) : ℂ))))).det = 1 := …
```

**theorem** `TGLExt.Santo.modular_factor_norm_one` (proof elided · prova elidida)

> **T4.c (c3).** Cada fator do fluxo modular tem módulo 1 (gira) …

```lean
theorem modular_factor_norm_one {n : Type} (d : n → ℝ) (t : ℝ) (i j : n) :
    ‖Complex.exp ((t : ℂ) * Complex.I * ((Real.log (d i) : ℂ) - (Real.log (d j) : ℂ)))‖ = 1 := …
```

**theorem** `TGLExt.Santo.dephase_factor_norm_le_one` (proof elided · prova elidida)

> … e cada fator da defasagem (`t ≥ 0`, `g ≥ 0`) tem módulo ≤ 1 (encolhe). Mesma base, mesmas coerências.

```lean
theorem dephase_factor_norm_le_one {n : Type} (g : n → n → ℝ) {t : ℝ} (ht : 0 ≤ t) (i j : n)
    (hg : 0 ≤ g i j) : ‖((Real.exp (-(t * g i j)) : ℝ) : ℂ)‖ ≤ 1 := …
```

**theorem** `TGLExt.Santo.probe_gRate_one_sum` (proof elided · prova elidida)

> Sonda V-T4-b: `n = Fin 2`, `g = (i ≠ j ↦ 1)`, `t = 1`: `Σg = 2`, `det = e^{−2} < 1`.

```lean
theorem probe_gRate_one_sum : ∑ i : Fin 2, ∑ j : Fin 2, gRate 1 i j = 2 := …
```

**theorem** `TGLExt.Santo.dephase_tendsto_expectation_reexport` (proof elided · prova elidida)

> **T4.d — re-exportação** de `TGLExt.dephase_tendsto_expectation`: a face POUSA — `T_t(x) → E_D(x)` para
>     TODO `x` (com `gᵢᵢ = 0`, `gᵢⱼ > 0` fora da diagonal).

```lean
theorem dephase_tendsto_expectation_reexport {n : Type} [DecidableEq n] (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0)
    (hgpos : ∀ i j, i ≠ j → 0 < g i j) (x : Matrix n n ℂ) :
    Filter.Tendsto (fun t => dephase g t x) Filter.atTop (nhds (diagExpect x)) := …
```

**theorem** `TGLExt.Santo.fixed_set_of_dephasing_is_the_diagonal` (proof elided · prova elidida)

> **T4.d / T5.a — re-exportação** de `TGLExt.dephase_fixed_iff_diagonal`: o conjunto fixo da defasagem é
>     EXATAMENTE a diagonal.

```lean
theorem fixed_set_of_dephasing_is_the_diagonal {n : Type} [Fintype n] [DecidableEq n]
    (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0) (hgpos : ∀ i j, i ≠ j → 0 < g i j) (x : Matrix n n ℂ) :
    (∀ t : ℝ, dephase g t x = x) ↔ x = diagExpect x := …
```

**theorem** `TGLExt.Santo.boost_pow_null` (proof elided · prova elidida)

> `B(s)ᵏ·(1, −1) = (e^{−s})ᵏ·(1, −1)` (iteração de `boost_null_contract`).

```lean
theorem boost_pow_null (s : ℝ) (k : ℕ) :
    ((TGLExt.boost s) ^ k).mulVec ![1, -1] = (Real.exp (-s)) ^ k • ![1, -1] := …
```

**theorem** `TGLExt.Santo.volume_kept_yet_lands` (proof elided · prova elidida)

> **T4.e — CONTROLE DO VOLUME (C-T4-a).** O boost real tem `det = 1` e, para `s > 0`,
>     `B(s)ᵏ·(1, −1) → 0`: conservar volume NÃO impede pousar; o que impede é a isometria (T4.b).

```lean
theorem volume_kept_yet_lands {s : ℝ} (hs : 0 < s) :
    (TGLExt.boost s).det = 1 ∧
      Filter.Tendsto (fun k : ℕ => ((TGLExt.boost s) ^ k).mulVec ![1, -1]) Filter.atTop (nhds 0) := …
```

**theorem** `TGLExt.Santo.global_attractor_needs_volume_loss` (proof elided · prova elidida)

> **T4.f (opcional) — Liouville linear.** Se `Lᵏv → 0` para todo `v`, então `|det L| < 1`.
>     Contrapositiva: `|det L| ≥ 1` ⟹ não há atrator global pontual.

```lean
theorem global_attractor_needs_volume_loss {m : ℕ} (L : Matrix (Fin m) (Fin m) ℝ)
    (h : ∀ v, Filter.Tendsto (fun k : ℕ => (L ^ k).mulVec v) Filter.atTop (nhds 0)) (hm : 0 < m) :
    |L.det| < 1 := …
```

**theorem** `TGLExt.Santo.dephasing_lands_without_being_fixed` (proof elided · prova elidida)

> **Controle C-T4-b** — a hipótese de ISOMETRIA de T4.b é necessária: a defasagem (não isométrica) tem
>     órbita convergente de ponto NÃO fixo (`ψ₊ ≠ E_D ψ₊` e `T_t ψ₊ → E_D ψ₊`).

```lean
theorem dephasing_lands_without_being_fixed :
    ∃ (g : Fin 2 → Fin 2 → ℝ) (x : Matrix (Fin 2) (Fin 2) ℂ),
      (∀ i, g i i = 0) ∧ (∀ i j, i ≠ j → 0 < g i j) ∧ x ≠ diagExpect x ∧
        Filter.Tendsto (fun t => dephase g t x) Filter.atTop (nhds (diagExpect x)) := …
```

**theorem** `TGLExt.Santo.the_record_is_invariant` (proof elided · prova elidida)

> **T5.a — re-exportação** de `TGLExt.diag_invariant`: a diagonal (o registro) é invariante.

```lean
theorem the_record_is_invariant {n : Type} [DecidableEq n] (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0)
    (t : ℝ) (x : Matrix n n ℂ) : diagExpect (dephase g t x) = diagExpect x := …
```

**theorem** `TGLExt.Santo.dephase_fixed_states_not_unique` (proof elided · prova elidida)

> **T5.b.** Com dois índices distintos há dois ESTADOS distintos (positivos, traço 1) fixos por todo `T_t`:
>     o conjunto fixo de estados não é unitário; a bacia não é a de um ponto (controle C-T5-a).

```lean
theorem dephase_fixed_states_not_unique {n : Type} [Fintype n] [DecidableEq n] (g : n → n → ℝ)
    (hg0 : ∀ i, g i i = 0) {i₀ j₀ : n} (hij : i₀ ≠ j₀) :
    ∃ ρ σ : Matrix n n ℂ, ρ ≠ σ ∧ ρ.PosSemidef ∧ σ.PosSemidef ∧ ρ.trace = 1 ∧ σ.trace = 1 ∧
      (∀ t, dephase g t ρ = ρ) ∧ (∀ t, dephase g t σ = σ) := …
```

**theorem** `TGLExt.Santo.purityR_dephase` (proof elided · prova elidida)

> **T6.a — fórmula exata.** `Σᵢⱼ|(T_t x)ᵢⱼ|² = Σᵢⱼ e^{−2t·gᵢⱼ}·|xᵢⱼ|²`.

```lean
theorem purityR_dephase {n : Type} [Fintype n] (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) :
    purityR (dephase g t x) = ∑ i, ∑ j, Real.exp (-(2 * t * g i j)) * Complex.normSq (x i j) := …
```

**theorem** `TGLExt.Santo.purity_never_grows_under_dephasing` (proof elided · prova elidida)

> **T6.b — re-exportação** de `TGLExt.dephase_purityR_le` (monotonia, já no kernel).

```lean
theorem purity_never_grows_under_dephasing {n : Type} [Fintype n] [DecidableEq n] (g : n → n → ℝ)
    (t : ℝ) (ht : 0 ≤ t) (hg : ∀ i j, 0 ≤ g i j) (x : Matrix n n ℂ) :
    purityR (dephase g t x) ≤ purityR x := …
```

**theorem** `TGLExt.Santo.purityR_dephase_lt` (proof elided · prova elidida)

> **T6.c — queda estrita.** Se `t > 0`, `g ≥ 0` e há `gᵢ₀ⱼ₀ > 0` com `xᵢ₀ⱼ₀ ≠ 0`, a pureza CAI.

```lean
theorem purityR_dephase_lt {n : Type} [Fintype n] (g : n → n → ℝ) (hg : ∀ i j, 0 ≤ g i j) {t : ℝ}
    (ht : 0 < t) (x : Matrix n n ℂ) {i₀ j₀ : n} (hpos : 0 < g i₀ j₀) (hx : x i₀ j₀ ≠ 0) :
    purityR (dephase g t x) < purityR x := …
```

**theorem** `TGLExt.Santo.purity_of_hermitian` (proof elided · prova elidida)

> **T6.d (i).** Para `x` hermitiana, `pureza(x) = tr(x·x)`.

```lean
theorem purity_of_hermitian {n : Type} [Fintype n] (x : Matrix n n ℂ) (hx : x.IsHermitian) :
    purity x = (x * x).trace := …
```

**theorem** `TGLExt.Santo.purityR_sigma` (proof elided · prova elidida)

> A pureza é invariante sob o fluxo modular de QUALQUER `ρ` (mais forte que T6.d (ii)).

```lean
theorem purityR_sigma {n : Type} [Fintype n] [DecidableEq n] (ρ : Matrix n n ℂ) (t : ℝ)
    (x : Matrix n n ℂ) : purityR (sigma ρ t x) = purityR x := …
```

**theorem** `TGLExt.Santo.purityR_modular` (proof elided · prova elidida)

> **T6.d (ii)** — SEM a hipótese de positividade dos pesos (E5.11; reforço permitido: a assinatura
>     pré-registrada tinha `hd : ∀ i, 0 < d i`, que não era usada — sonda B3 do auditor). `purityR_sigma` vale
>     para todo `ρ`, logo T6.d (ii) vale para todo `d`.

```lean
theorem purityR_modular {n : Type} [Fintype n] [DecidableEq n] (d : n → ℝ)
    (t : ℝ) (x : Matrix n n ℂ) : purityR (sigma (rhoD d) t x) = purityR x := …
```

**theorem** `TGLExt.Santo.no_coherence_no_loss` (proof elided · prova elidida)

> **Controle C-T6-a** — sem coerência (x diagonal) NÃO há queda: a pureza fica igual.

```lean
theorem no_coherence_no_loss {n : Type} [Fintype n] [DecidableEq n] (g : n → n → ℝ)
    (hg0 : ∀ i, g i i = 0) (t : ℝ) (x : Matrix n n ℂ) :
    purityR (dephase g t (diagExpect x)) = purityR (diagExpect x) := …
```

**theorem** `TGLExt.Santo.unitary_keeps_purity` (proof elided · prova elidida)

> **Controle C-T6-b** (re-citação): sob conjugação unitária a pureza é constante.

```lean
theorem unitary_keeps_purity {n : Type} [Fintype n] [DecidableEq n] (U x : Matrix n n ℂ)
    (hU : U ∈ unitary (Matrix n n ℂ)) : purity (U * x * Uᴴ) = purity x := …
```

**theorem** `TGLExt.Santo.probe_psiPlus_purity` (proof elided · prova elidida)

> Sonda: `pureza(ψ₊) = 1`.

```lean
theorem probe_psiPlus_purity : purityR psiPlus = 1 := …
```

**theorem** `TGLExt.Santo.purity_grows_backwards` (proof elided · prova elidida)

> **Controle C-T6-c** — para `t < 0` a monotonia FALHA (a pureza cresce): é a seta.
>     `Tr(T₋₁ψ₊)² = (1 + e²)/2 > 1`.

```lean
theorem purity_grows_backwards :
    purityR (dephase (fun i j : Fin 2 => if i = j then 0 else 1) (-1) ((1 / 2 : ℂ) • !![1, 1; 1, 1]))
      > purityR ((1 / 2 : ℂ) • !![1, 1; 1, 1]) := …
```

**theorem** `TGLExt.Santo.probe_psiPlus_dephased_purity` (proof elided · prova elidida)

```lean
theorem probe_psiPlus_dephased_purity :
    purityR (dephase (gRate 1) 1 psiPlus) = (1 + Real.exp (-2)) / 2 := …
```

**theorem** `TGLExt.Santo.dephase_inverse` (proof elided · prova elidida)

> **T7.a.** `T_t` é invertível como mapa linear, com inverso `T_{−t}`.

```lean
theorem dephase_inverse {n : Type} (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) :
    dephase g (-t) (dephase g t x) = x ∧ dephase g t (dephase g (-t) x) = x := …
```

**theorem** `TGLExt.Santo.quad_form_fin_two` (proof elided · prova elidida)

> A forma quadrática de 2×2 no vetor `(1, −1)`.

```lean
theorem quad_form_fin_two (M : Matrix (Fin 2) (Fin 2) ℂ) :
    star (![1, -1] : Fin 2 → ℂ) ⬝ᵥ (M.mulVec ![1, -1]) = M 0 0 - M 0 1 - M 1 0 + M 1 1 := …
```

**theorem** `TGLExt.Santo.inverse_dephasing_quadratic_form` (proof elided · prova elidida)

```lean
theorem inverse_dephasing_quadratic_form (γ t : ℝ) :
    star (![1, -1] : Fin 2 → ℂ) ⬝ᵥ ((dephase (gRate γ) (-t) psiPlus).mulVec ![1, -1])
      = ((1 - Real.exp (t * γ) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Santo.inverse_dephasing_not_positive` (proof elided · prova elidida)

> **T7.b.** Em 2×2, com `g₀₁ = g₁₀ = γ > 0`, `gᵢᵢ = 0`, `t > 0`: `ψ₊` é estado, mas
>     `T_{−t}ψ₊ = ½[[1, e^{γt}], [e^{γt}, 1]]` NÃO é positiva (`⟨v, ·v⟩ = 1 − e^{γt} < 0`, `v = (1, −1)`):
>     o inverso não é canal.

```lean
theorem inverse_dephasing_not_positive {γ t : ℝ} (hγ : 0 < γ) (ht : 0 < t) :
    let g : Fin 2 → Fin 2 → ℝ := …
```

**theorem** `TGLExt.Santo.control_inverse_at_time_zero` (proof elided · prova elidida)

> **Controle C-T7-a** — em `t = 0` o inverso linear é a identidade e a positividade NÃO cai.

```lean
theorem control_inverse_at_time_zero {n : Type} (g : n → n → ℝ) (ρ : Matrix n n ℂ) :
    dephase g (-0) ρ = ρ := …
```

**theorem** `TGLExt.Santo.control_inverse_on_diagonal` (proof elided · prova elidida)

> **Controle C-T7-b** — `T_{−t}` fixa a diagonal: sobre `diag(p, 1−p)` a positividade NÃO cai.

```lean
theorem control_inverse_on_diagonal {n : Type} [DecidableEq n] (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0)
    (t : ℝ) (dd : n → ℂ) : dephase g (-t) (Matrix.diagonal dd) = Matrix.diagonal dd := …
```

**theorem** `TGLExt.Santo.unitary_inverse_is_a_channel` (proof elided · prova elidida)

> **Controle C-T7-c** — a unitária é reversível COMO CANAL: `Ad(U*)` inverte `Ad(U)` e preserva positividade.

```lean
theorem unitary_inverse_is_a_channel {n : Type} [Fintype n] [DecidableEq n] (U : Matrix n n ℂ)
    (hU : U ∈ unitary (Matrix n n ℂ)) (ρ : Matrix n n ℂ) (hρ : ρ.PosSemidef) :
    (Uᴴ * (U * ρ * Uᴴ) * U = ρ) ∧ (U * ρ * Uᴴ).PosSemidef := …
```

**theorem** `TGLExt.Santo.coherence_entry_scaling` (proof elided · prova elidida)

> Lei de escala da coerência: `|(T_s x)ᵢ₀ⱼ₀| = e^{−s}·|xᵢ₀ⱼ₀|` quando `gᵢ₀ⱼ₀ = 1`.

```lean
theorem coherence_entry_scaling {n : Type} (g : n → n → ℝ) (i₀ j₀ : n) (hg : g i₀ j₀ = 1) (s : ℝ)
    (x : Matrix n n ℂ) : ‖dephase g s x i₀ j₀‖ = Real.exp (-s) * ‖x i₀ j₀‖ := …
```

**def** `TGLExt.Santo.coherenceScaling`

> **T8.a.** `D = (τ(x) = |xᵢ₀ⱼ₀|, θ_s = T_s)` é um `DualScalingData` de Mₙ(ℂ).

```lean
def coherenceScaling {n : Type} (g : n → n → ℝ) (i₀ j₀ : n) (hg : g i₀ j₀ = 1) :
    DualScalingData (Matrix n n ℂ) where
  tau := fun x => ‖x i₀ j₀‖
  theta := fun s x => dephase g s x
  scaling := fun s x => coherence_entry_scaling g i₀ j₀ hg s x
```

**theorem** `TGLExt.Santo.the_coherence_obeys_agape` (proof elided · prova elidida)

> **T8.b.** As seis cláusulas da Ágape valem para a coerência de todo `x` com `xᵢ₀ⱼ₀ ≠ 0`
>     (`Fundacao.agape` aplicada a `coherenceScaling`): (i) o fixo por `θ_s`, `s ≠ 0`, tem coerência zero
>     (concorda com T5); (ii)–(iii) para trás a coerência cresce sem teto (e sai dos estados: T7);
>     (iv) nunca zera em tempo finito; (v) cai abaixo de todo `ε > 0`; (vi) `e^{−a} = 1 ⟺ a = 0`.

```lean
theorem the_coherence_obeys_agape {n : Type} (g : n → n → ℝ) (i₀ j₀ : n) (hg : g i₀ j₀ = 1)
    (x : Matrix n n ℂ) (hx : x i₀ j₀ ≠ 0) :
    let D := …
```

**theorem** `TGLExt.Santo.the_coherence_obeys_agape_explicit` (proof elided · prova elidida)

> T8.b na forma explícita (mesma conjunção, projeções desdobradas). DESDOBRAMENTO de
>     `the_coherence_obeys_agape`, não teorema novo: não entra na contagem (E5.14); usado pelas sondas V-T8-a.

```lean
theorem the_coherence_obeys_agape_explicit {n : Type} (g : n → n → ℝ) (i₀ j₀ : n)
    (hg : g i₀ j₀ = 1) (x : Matrix n n ℂ) (hx : x i₀ j₀ ≠ 0) :
    (∀ s : ℝ, s ≠ 0 → ∀ m' : Matrix n n ℂ, dephase g s m' = m' → ‖m' i₀ j₀‖ = 0) ∧
    (∀ s : ℝ, ‖dephase g s x i₀ j₀‖ < ‖dephase g (s - 1) x i₀ j₀‖) ∧
    (∀ B : ℝ, ∃ s : ℝ, B < ‖dephase g s x i₀ j₀‖) ∧
    (∀ s : ℝ, 0 < ‖dephase g s x i₀ j₀‖) ∧
    (∀ ε : ℝ, 0 < ε → ∃ s : ℝ, ‖dephase g s x i₀ j₀‖ < ε) ∧
    (∀ a : ℝ, Real.exp (-a) = 1 ↔ a = 0) := …
```

**theorem** `TGLExt.Santo.the_record_does_not_scale` (proof elided · prova elidida)

> **T8.c — CONTROLE (C-T8-b): o registro não se doa.** Com `gᵢᵢ = 0` o peso diagonal é invariante; logo, se
>     `xᵢ₀ᵢ₀ ≠ 0` e `s ≠ 0`, a lei de escala FALHA para o registro.

```lean
theorem the_record_does_not_scale {n : Type} (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0) (i₀ : n)
    (x : Matrix n n ℂ) (hx : x i₀ i₀ ≠ 0) {s : ℝ} (hs : s ≠ 0) :
    ‖dephase g s x i₀ i₀‖ ≠ Real.exp (-s) * ‖x i₀ i₀‖ := …
```

**theorem** `TGLExt.Santo.past_null_ray_contracts` (proof elided · prova elidida)

> **T8.d — re-exportação** de `TGLExt.boost_null_contract`: `B(s)(1, −1) = e^{−s}(1, −1)` (a mesma forma
>     `e^{−s}` da escala). E3.02 (achado M15): a glosa do kernel sobre a face geométrica da escala de Takesaki é a
>     docstring de `boost_null_expand` (o raio nulo FUTURO, BisognanoWichmann.lean l.92–95); aqui se re-exporta
>     `boost_null_contract` (o raio PASSADO), com a forma `e^{−s}`; os dois raios são a sela.

```lean
theorem past_null_ray_contracts (s : ℝ) :
    (TGLExt.boost s).mulVec ![1, -1] = Real.exp (-s) • ![1, -1] := …
```

**theorem** `TGLExt.Santo.wrong_rate_breaks_scaling` (proof elided · prova elidida)

> **Controle C-T8-a** — normalização errada: `θ_s = T_{2s}` dá `e^{−2s}`; a lei de escala FALHA.

```lean
theorem wrong_rate_breaks_scaling :
    ∃ (s : ℝ) (x : Matrix (Fin 2) (Fin 2) ℂ),
      ‖dephase (fun i j : Fin 2 => if i = j then 0 else 1) (2 * s) x 0 1‖
        ≠ Real.exp (-s) * ‖x 0 1‖ := …
```

**theorem** `TGLExt.Santo.flow_sq` (proof elided · prova elidida)

```lean
theorem flow_sq {P : A} (hP : IsIdempotentElem P) (t : ℝ) :
    TheAxiomAndTheFalseWitness.axiomFlow P t * TheAxiomAndTheFalseWitness.axiomFlow P t
      = TheAxiomAndTheFalseWitness.axiomFlow P (t + t) := …
```

**theorem** `TGLExt.Santo.flow_isIdempotentElem_iff` (proof elided · prova elidida)

> **T9.a.** Com `P` idempotente e `1 − P ≠ 0`, `F(t) = P + e^{−t}(1 − P)` é idempotente ⟺ `t = 0`.

```lean
theorem flow_isIdempotentElem_iff {P : A} (hP : IsIdempotentElem P) (hP1 : (1 : A) - P ≠ 0) (t : ℝ) :
    IsIdempotentElem (TheAxiomAndTheFalseWitness.axiomFlow P t) ↔ t = 0 := …
```

**theorem** `TGLExt.Santo.flow_isUnit` (proof elided · prova elidida)

> **T9.b.** `F(t)` é invertível para todo `t`, com inverso `F(−t)`.

```lean
theorem flow_isUnit {P : A} (hP : IsIdempotentElem P) (t : ℝ) :
    IsUnit (TheAxiomAndTheFalseWitness.axiomFlow P t) := …
```

**theorem** `TGLExt.Santo.flow_of_one_is_idempotent` (proof elided · prova elidida)

> **Controle C-T9-a** — com `P = 1` (sem complemento) o fluxo é idempotente para TODO `t`: a hipótese
>     `1 − P ≠ 0` de T9.a é necessária.

```lean
theorem flow_of_one_is_idempotent (t : ℝ) :
    IsIdempotentElem (TheAxiomAndTheFalseWitness.axiomFlow (1 : A) t) := …
```

**theorem** `TGLExt.Santo.flow_at_zero_is_idempotent` (proof elided · prova elidida)

> **Controle C-T9-b** — borda: `F(0) = 1` é idempotente (o posto trivial, que nada seleciona).

```lean
theorem flow_at_zero_is_idempotent (P : A) :
    IsIdempotentElem (TheAxiomAndTheFalseWitness.axiomFlow P 0) := …
```

**theorem** `TGLExt.Santo.no_finite_instant_is_the_post` (proof elided · prova elidida)

> Para `P ≠ 1`, nenhum instante finito alcança o posto (`F(t)` é invertível, `P` não é).

```lean
theorem no_finite_instant_is_the_post {P : A} (hP : IsIdempotentElem P) (hP1 : P ≠ 1) (t : ℝ) :
    TheAxiomAndTheFalseWitness.axiomFlow P t ≠ P := …
```

**theorem** `TGLExt.Santo.post_not_isUnit` (proof elided · prova elidida)

> **T9.c.** O posto não é invertível: `P` idempotente, `P ≠ 1` ⟹ `¬ IsUnit P`.

```lean
theorem post_not_isUnit {A : Type*} [Ring A] {P : A} (hP : IsIdempotentElem P) (hP1 : P ≠ 1) :
    ¬ IsUnit P := …
```

**theorem** `TGLExt.Santo.flow_full_rank` (proof elided · prova elidida)

> **T9.d (opcional) — face do RANK (POSTO = RANK).** `rank F(t) = n` para todo `t`.

```lean
theorem flow_full_rank (n : ℕ) (P : Matrix (Fin n) (Fin n) ℂ) (hP : IsIdempotentElem P) (t : ℝ) :
    (TheAxiomAndTheFalseWitness.axiomFlow P t).rank = n := …
```

**theorem** `TGLExt.Santo.post_rank_lt` (proof elided · prova elidida)

> **T9.d (opcional).** `rank P < n` para `P` idempotente `≠ 1`.

```lean
theorem post_rank_lt (n : ℕ) (P : Matrix (Fin n) (Fin n) ℂ) (hP : IsIdempotentElem P) (hP1 : P ≠ 1) :
    P.rank < n := …
```

**theorem** `TGLExt.Santo.the_time_is_not_a_post` (proof elided · prova elidida)

> **T9.e — cláusula composta (só conjunção, sem dedução nova).** Para `P` idempotente, `P ≠ 1`, numa
>     ℂ-álgebra normada: T1.a (forma `Fin n`) ∧ T9.a ∧ T9.b ∧ T9.c ∧ `F(t) → P`
>     (`axiomFlow_tendsto_the_post`, = `the_name_is_the_limit_of_the_flow`). O posto é o limite e só o limite.
>     Nome R2 (E5.07; achado M3(2)): nenhum instante finito é posto; todo instante finito tem posto pleno
>     (`flow_full_rank`); o posto só no limite. Mesma conjunção da R1; o nome final é do operador.

```lean
theorem the_time_is_not_a_post {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] {P : A}
    (hP : IsIdempotentElem P) (hP1 : P ≠ 1) :
    (∀ (m : ℕ), 0 < m → ∀ T H : Matrix (Fin m) (Fin m) ℂ,
        T * H - H * T ≠ Complex.I • (1 : Matrix (Fin m) (Fin m) ℂ)) ∧
    (∀ t : ℝ, IsIdempotentElem (TheAxiomAndTheFalseWitness.axiomFlow P t) ↔ t = 0) ∧
    (∀ t : ℝ, IsUnit (TheAxiomAndTheFalseWitness.axiomFlow P t)) ∧
    ¬ IsUnit P ∧
    Filter.Tendsto (TheAxiomAndTheFalseWitness.axiomFlow P) Filter.atTop (nhds P) := …
```

**def** `TGLExt.Santo.postDiag`

> O posto diagonal `P = diag(1, 0)` em M₂(ℂ) (sonda V-T9-a).

```lean
def postDiag : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal ![1, 0]
```

**theorem** `TGLExt.Santo.postDiag_idem` (proof elided · prova elidida)

```lean
theorem postDiag_idem : IsIdempotentElem postDiag := …
```

**theorem** `TGLExt.Santo.postDiag_compl_ne_zero` (proof elided · prova elidida)

```lean
theorem postDiag_compl_ne_zero : (1 : Matrix (Fin 2) (Fin 2) ℂ) - postDiag ≠ 0 := …
```

**theorem** `TGLExt.Santo.postDiag_ne_one` (proof elided · prova elidida)

```lean
theorem postDiag_ne_one : postDiag ≠ 1 := …
```

**theorem** `TGLExt.Santo.probe_the_time_is_not_a_post` (proof elided · prova elidida)

> Sonda da cláusula composta T9.e em `A = M₂(ℂ)` (norma de operador L2), `P = diag(1, 0)`: a conjunção
>     inteira é instanciada (hipóteses habitadas); daqui se extrai `¬ IsUnit P`.

```lean
theorem probe_the_time_is_not_a_post : ¬ IsUnit postDiag := …
```

**theorem** `TGLExt.Santo.clock_faithful_iff_one_turn` (proof elided · prova elidida)

> **T10.a — re-exportação** de `ChatgptAudit.PolarPeriod016.faithful_period_iff`.

```lean
theorem clock_faithful_iff_one_turn {kappa period : ℝ} (hk : kappa ≠ 0) :
    ChatgptAudit.PolarPeriod016.AngularQuotientFaithful kappa period ↔
      kappa * period = 2 * Real.pi ∨ kappa * period = -(2 * Real.pi) := …
```

**theorem** `TGLExt.Santo.clock_reciprocal_temperature` (proof elided · prova elidida)

> **T10.a — re-exportação** de `ChatgptAudit.PolarPeriod016.reciprocal_temperature`: `1/P = κ/2π`.

```lean
theorem clock_reciprocal_temperature {kappa period : ℝ} (hk : 0 < kappa) (hp : 0 < period)
    (h : ChatgptAudit.PolarPeriod016.AngularQuotientFaithful kappa period) :
    1 / period = kappa / (2 * Real.pi) := …
```

**theorem** `TGLExt.Santo.clock_reads_modulo_period` (proof elided · prova elidida)

> **T10.b.** O relógio não lê o instante, lê a CLASSE: `t` e `t + 2π/κ` dão a mesma leitura. SEM a hipótese
>     `κ ≠ 0` (E5.12; sonda B1 do auditor — reforço permitido): em `κ = 0` vale pelo `x/0 = 0` do Lean e o seu
>     conteúdo é `frozen_clock`; `clock_faithful_iff_one_turn` continua a exigir `κ ≠ 0`.

```lean
theorem clock_reads_modulo_period (κ t : ℝ) :
    Circle.exp (κ * (t + 2 * Real.pi / κ)) = Circle.exp (κ * t) := …
```

**theorem** `TGLExt.Santo.frozen_clock` (proof elided · prova elidida)

> **T10.b.** Com `κ = 0` a leitura é constante (relógio parado).

```lean
theorem frozen_clock (t u : ℝ) : Circle.exp (0 * t) = Circle.exp (0 * u) := …
```

**theorem** `TGLExt.Santo.frozen_clock_not_faithful` (proof elided · prova elidida)

> **Controle C-T10-a** — `κ = 0`: o relógio parado NÃO é fiel para período algum `≠ 0` (a hipótese
>     `κ ≠ 0` de `faithful_period_iff` é necessária).

```lean
theorem frozen_clock_not_faithful {P : ℝ} (hP : P ≠ 0) :
    ¬ ChatgptAudit.PolarPeriod016.AngularQuotientFaithful 0 P := …
```

**theorem** `TGLExt.Santo.decay_clock_has_no_period` (proof elided · prova elidida)

> **Controle C-T10-b** — a leitura da FACE não tem período: para `r > 0` não existe `P > 0` com
>     `e^{−r(t+P)} = e^{−rt}` para todo `t`.

```lean
theorem decay_clock_has_no_period {r : ℝ} (hr : 0 < r) {P : ℝ} (hP : 0 < P) :
    ¬ ∀ t : ℝ, Real.exp (-(r * (t + P))) = Real.exp (-(r * t)) := …
```

**theorem** `TGLExt.Santo.angle_has_no_limit` (proof elided · prova elidida)

> **T10.c — re-exportação** de `TGLExt.IALDJones.angular_orbit_no_limit`: o ÂNGULO não tem limite
>     (prova-se a AUSÊNCIA dele).

```lean
theorem angle_has_no_limit {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (P : V →ₗ[ℂ] V) (ω : ℝ) (v : V) (hv : v ≠ P v) :
    ¬ Filter.Tendsto (fun s => TGLExt.IALDJones.orbit P 0 ω s v) Filter.atTop (nhds (P v)) := …
```

**theorem** `TGLExt.Santo.angle_is_periodic` (proof elided · prova elidida)

> **T10.c — re-exportação** de `TGLExt.IALDJones.angular_orbit_periodic`: o ângulo é periódico.

```lean
theorem angle_is_periodic {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (P : V →ₗ[ℂ] V) {ω : ℝ} (hω : ω ≠ 0) (s : ℝ) (v : V) :
    TGLExt.IALDJones.orbit P 0 ω (s + 2 * Real.pi / ω) v = TGLExt.IALDJones.orbit P 0 ω s v := …
```

**theorem** `TGLExt.Santo.orbit_tendsto_center_reexport` (proof elided · prova elidida)

> **T10.c — re-exportação** de `TGLExt.IALDJones.orbit_tendsto_center`: a FACE com taxa converge.

```lean
theorem orbit_tendsto_center_reexport {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (P : V →ₗ[ℂ] V) {r : ℝ} (hr : 0 < r) (ω : ℝ) (v : V) :
    Filter.Tendsto (fun s => TGLExt.IALDJones.orbit P r ω s v) Filter.atTop (nhds (P v)) := …
```

**theorem** `TGLExt.Santo.diagFlow_distinguishes_instants_reexport` (proof elided · prova elidida)

> **T10.c — re-exportação** de `TGLExt.time_witnesses_noncoincidence`: a face distingue todos os instantes
>     (o parâmetro positivo é genérico; aqui chama-se `r`).

```lean
theorem diagFlow_distinguishes_instants_reexport {m : ℕ} {r : ℝ} (hr : 0 < r) (d : Fin m → ℝ) {i : Fin m}
    (hi : 0 < d i) (x : Fin m → ℝ) (hx : x i ≠ 0) {t₁ t₂ : ℝ} (ht : t₁ ≠ t₂) :
    TGLExt.diagFlow r d t₁ x ≠ TGLExt.diagFlow r d t₂ x := …
```

**theorem** `TGLExt.Santo.modular_clock_rotates_without_shrinking` (proof elided · prova elidida)

> **T10.d.** O relógio modular GIRA as coerências sem encolhê-las: `|(σ_t x)ᵢⱼ| = |xᵢⱼ|`.

```lean
theorem modular_clock_rotates_without_shrinking {n : Type} [Fintype n] [DecidableEq n] (d : n → ℝ)
    (hd : ∀ i, 0 < d i) (t : ℝ) (x : Matrix n n ℂ) (i j : n) :
    ‖sigma (rhoD d) t x i j‖ = ‖x i j‖ := …
```

**theorem** `TGLExt.Santo.the_post_is_not_moved` (proof elided · prova elidida)

> **T10.e — re-exportação** de `TheAxiomAndTheFalseWitness.axiomFlow_fixes_the_post`: `F(t)P = P = PF(t)`.

```lean
theorem the_post_is_not_moved {A : Type*} [Ring A] [Algebra ℂ A] {P : A} (hP : IsIdempotentElem P)
    (t : ℝ) :
    TheAxiomAndTheFalseWitness.axiomFlow P t * P = P ∧ P * TheAxiomAndTheFalseWitness.axiomFlow P t = P := …
```

**theorem** `TGLExt.Santo.the_state_is_not_moved` (proof elided · prova elidida)

> **T10.e — re-exportação** de `TGLExt.gibbs_sigma`: `ω(σ_t a) = ω(a)`.

```lean
theorem the_state_is_not_moved {n : Type} [Fintype n] [DecidableEq n] (ρ : Matrix n n ℂ) (t : ℝ)
    (a : Matrix n n ℂ) : gibbs ρ (sigma ρ t a) = gibbs ρ a := …
```

**theorem** `TGLExt.Santo.the_vector_is_not_moved` (proof elided · prova elidida)

> **T10.e — re-exportação** de `TGLExt.sigma_omega`: `σ_t(Ω) = Ω`.

```lean
theorem the_vector_is_not_moved {n : Type} [Fintype n] [DecidableEq n] (ρ : Matrix n n ℂ) (t : ℝ) :
    modPow ρ t * Omega ρ * modPow ρ (-t) = Omega ρ := …
```

**theorem** `TGLExt.Santo.half_identity_is_absoluteRho_two` (proof elided · prova elidida)

> **T11.a.** `½·1` em M₂(ℂ) é `absoluteRho (Fin 2)` (nome R2, E5.08: o enunciado não menciona o canal ótico).

```lean
theorem half_identity_is_absoluteRho_two :
    (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) = absoluteRho (Fin 2) := …
```

**theorem** `TGLExt.Santo.half_identity_clock_stops` (proof elided · prova elidida)

> T11.a aponta para a re-exportação `tracial_state_freezes_the_flow` (T3.b (ii)); o re-export duplicado da
>     R1 saiu (E5.10, achado M17). Em uma linha: em `½·1` o relógio modular para (`σ_t = id`); o canal ótico não
>     está no enunciado (E5.08).

```lean
theorem half_identity_clock_stops (t : ℝ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    sigma ((1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)) t a = a := …
```

**def** `TGLExt.Santo.halfJ`

> `R = J/2`: a leitura-limite nas populações (idempotente: AUD-5).

```lean
def halfJ : Matrix (Fin 2) (Fin 2) ℝ := !![1 / 2, 1 / 2; 1 / 2, 1 / 2]
```

**def** `TGLExt.Santo.opticalPopulationMap`

> O canal ótico nas populações, `T_θ = R + (1 − 2 sin²θ)(I − R)` — `sin²θ` ocupa o lugar que o runtime dá à
>     constante da casa; aqui é genérico.

```lean
def opticalPopulationMap (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  halfJ + (1 - 2 * Real.sin θ ^ 2) • (1 - halfJ)
```

**theorem** `TGLExt.Santo.opticalPopulationMap_mulVec_zero` (proof elided · prova elidida)

```lean
theorem opticalPopulationMap_mulVec_zero (θ : ℝ) (x : Fin 2 → ℝ) :
    (opticalPopulationMap θ).mulVec x 0 = x 0 - Real.sin θ ^ 2 * (x 0 - x 1) := …
```

**theorem** `TGLExt.Santo.opticalPopulationMap_mulVec_one` (proof elided · prova elidida)

```lean
theorem opticalPopulationMap_mulVec_one (θ : ℝ) (x : Fin 2 → ℝ) :
    (opticalPopulationMap θ).mulVec x 1 = x 1 + Real.sin θ ^ 2 * (x 0 - x 1) := …
```

**theorem** `TGLExt.Santo.optical_channel_fixed_state_is_half_identity` (proof elided · prova elidida)

> **(E5.08, opcional) O estado fixo do canal ótico, COM o canal no enunciado.** Para `sin θ ≠ 0`:
>     `T_θ x = x ⟺ x₀ = x₁` (`x ∈ span(1, 1)`).

```lean
theorem optical_channel_fixed_state_is_half_identity {θ : ℝ} (hθ : Real.sin θ ≠ 0) (x : Fin 2 → ℝ) :
    (opticalPopulationMap θ).mulVec x = x ↔ x 0 = x 1 := …
```

**theorem** `TGLExt.Santo.optical_channel_unique_fixed_population` (proof elided · prova elidida)

> O único vetor de populações fixo e de soma 1 é `(½, ½)`.

```lean
theorem optical_channel_unique_fixed_population {θ : ℝ} (hθ : Real.sin θ ≠ 0) (x : Fin 2 → ℝ)
    (hfix : (opticalPopulationMap θ).mulVec x = x) (hsum : x 0 + x 1 = 1) : x = ![1 / 2, 1 / 2] := …
```

**theorem** `TGLExt.Santo.half_populations_state` (proof elided · prova elidida)

> … e o estado diagonal dessas populações é `½·1` (= `absoluteRho (Fin 2)`, T11.a).

```lean
theorem half_populations_state :
    rhoD (![1 / 2, 1 / 2] : Fin 2 → ℝ) = (1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := …
```

**theorem** `TGLExt.Santo.optical_channel_trivial_when_sin_zero` (proof elided · prova elidida)

> Controle do opcional — a hipótese `sin θ ≠ 0` pesa: com `sin θ = 0` o canal é a identidade e TUDO é fixo.

```lean
theorem optical_channel_trivial_when_sin_zero {θ : ℝ} (hθ : Real.sin θ = 0) (x : Fin 2 → ℝ) :
    (opticalPopulationMap θ).mulVec x = x := …
```

**def** `TGLExt.Santo.scalarScaling`

> AUD-1: a multiplicação escalar `x ↦ e^{−s}·x` com `τ(x) = ‖x₀₁‖` é OUTRA instância de `DualScalingData`
>     no MESMO tipo (e não preserva o traço).

```lean
def scalarScaling : DualScalingData (Matrix (Fin 2) (Fin 2) ℂ) where
  tau := fun x => ‖x 0 1‖
  theta := fun s x => (((Real.exp (-s)) : ℝ) : ℂ) • x
  scaling := fun s x => by
    show ‖((((Real.exp (-s)) : ℝ) : ℂ) • x) 0 1‖ = Real.exp (-s) * ‖x 0 1‖
    rw [Matrix.smul_apply, smul_eq_mul, norm_mul, Complex.norm_real, Real.norm_eq_abs,
      abs_of_pos (Real.exp_pos _)]
```

**theorem** `TGLExt.Santo.aud_scalar_obeys_agape` (proof elided · prova elidida)

> AUD-1: as seis cláusulas da Ágape valem também para a multiplicação escalar — a Ágape é a lei de `e^{−s}`;
>     o conteúdo específico do dephasing está em T8.c (`the_record_does_not_scale`), não nas seis cláusulas.

```lean
theorem aud_scalar_obeys_agape (x : Matrix (Fin 2) (Fin 2) ℂ) (hx : x 0 1 ≠ 0) :
    let D := …
```

**theorem** `TGLExt.Santo.aud_scalar_erases_the_record` (proof elided · prova elidida)

> AUD-1: … e a multiplicação escalar APAGA o registro (o traço cai), ao contrário do dephasing
>     (`dephase_preserves_trace`; T8.c).

```lean
theorem aud_scalar_erases_the_record :
    (scalarScaling.theta 1 (1 : Matrix (Fin 2) (Fin 2) ℂ)).trace ≠ (1 : Matrix (Fin 2) (Fin 2) ℂ).trace := …
```

**theorem** `TGLExt.Santo.aud_boost_has_no_global_attractor` (proof elided · prova elidida)

> AUD-2: o boost (det 1, hiperbólico) NÃO tem atrator global — pousar no raio nulo (variedade estável) e ter
>     bacia (dissipação, det < 1) são mecanismos distintos.

```lean
theorem aud_boost_has_no_global_attractor (s : ℝ) :
    ¬ ∀ v : Fin 2 → ℝ,
      Filter.Tendsto (fun k : ℕ => ((TGLExt.boost s) ^ k).mulVec v) Filter.atTop (nhds 0) := …
```

**theorem** `TGLExt.Santo.aud_discrete_step_can_be_a_post` (proof elided · prova elidida)

> AUD-5: no discreto não invertível um passo PODE ser posto — `R = J/2` é idempotente (é o canal ótico em
>     `λ = 0`). T9 depende da invertibilidade (lei de grupo), não do tempo em si.

```lean
theorem aud_discrete_step_can_be_a_post :
    IsIdempotentElem (!![1 / 2, 1 / 2; 1 / 2, 1 / 2] : Matrix (Fin 2) (Fin 2) ℝ) := …
```

**theorem** `TGLExt.Santo.aud_attractor_state_has_full_rank` (proof elided · prova elidida)

> AUD-6 (POSTO=RANK): o estado-atrator `½·1` tem posto 2 (pleno) …

```lean
theorem aud_attractor_state_has_full_rank :
    ((1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)).rank = 2 := …
```

**theorem** `TGLExt.Santo.aud_attractor_state_purity_half` (proof elided · prova elidida)

> AUD-6: … e pureza ½ — é o estado, não o posto (o posto 1 é a leitura-limite `R`, AUD-5).

```lean
theorem aud_attractor_state_purity_half :
    purityR ((1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)) = 1 / 2 := …
```

**theorem** `TGLExt.Santo.aud_clock_runs_unless_equal_populations` (proof elided · prova elidida)

> AUD-7: populações DISTINTAS (`a ≠ b`, ambas `> 0`) ⟹ o relógio modular NÃO para (`E₀₁` não é fixo por todo
>     `σ_t`): o que guarda um registro distinguível faz o relógio girar.

```lean
theorem aud_clock_runs_unless_equal_populations (a b : ℝ) (ha : 0 < a) (hb : 0 < b) (hab : a ≠ b) :
    ¬ ∀ t : ℝ, sigma (rhoD ![a, b]) t (!![0, 1; 0, 0] : Matrix (Fin 2) (Fin 2) ℂ) = !![0, 1; 0, 0] := …
```

**theorem** `TGLExt.Santo.aud_clock_stops_when_equal_populations` (proof elided · prova elidida)

> AUD-7: … e com populações IGUAIS o relógio para (o estado tracial: `½·1` após normalizar).

```lean
theorem aud_clock_stops_when_equal_populations (a : ℝ) (t : ℝ) (x : Matrix (Fin 2) (Fin 2) ℂ) :
    sigma (rhoD ![a, a]) t x = x := …
```

**theorem** `TGLExt.Santo.aud_two_by_two_symplectic` (proof elided · prova elidida)

> AUD-8: em 2×2 real, `Mᵀ J M = (det M)·J` (identidade algébrica).

```lean
theorem aud_two_by_two_symplectic (M : Matrix (Fin 2) (Fin 2) ℝ) :
    Mᵀ * !![0, 1; -1, 0] * M = M.det • !![0, 1; -1, 0] := …
```

**theorem** `TGLExt.Santo.aud_boost_is_symplectic` (proof elided · prova elidida)

> AUD-8: o boost preserva a forma simplética de ℝ² — é um mapa hamiltoniano linear; o controle C-T4-a cai
>     DENTRO do escopo hamiltoniano da frase do operador (S44.1): Liouville proíbe a bacia, não o pouso.

```lean
theorem aud_boost_is_symplectic (s : ℝ) :
    (TGLExt.boost s)ᵀ * !![0, 1; -1, 0] * TGLExt.boost s = !![0, 1; -1, 0] := …
```

**theorem** `TGLExt.Santo.flow_at_one_is_not_idempotent` (proof elided · prova elidida)

> CE-T9a: em `t = 1` o fluxo do posto `diag(1,0)` NÃO é idempotente …

```lean
theorem flow_at_one_is_not_idempotent :
    ¬ IsIdempotentElem (TheAxiomAndTheFalseWitness.axiomFlow postDiag 1) := …
```

**theorem** `TGLExt.Santo.rhoD_equal_weights` (proof elided · prova elidida)

> `rhoD (1, 1) = 1` (pesos iguais: o estado é escalar).

```lean
theorem rhoD_equal_weights : rhoD ![(1 : ℝ), 1] = 1 := …
```

**theorem** `TGLExt.Santo.modular_iff_needs_injective_weights` (proof elided · prova elidida)

> CE-T4b(ii)/T3b(i): com pesos IGUAIS (não injetivos) o fluxo modular é a identidade — a órbita de ψ₊
>     converge e ψ₊ NÃO é diagonal: a hipótese de injetividade é necessária.

```lean
theorem modular_iff_needs_injective_weights :
    (∃ z, Filter.Tendsto (fun t => sigma (rhoD ![(1 : ℝ), 1]) t psiPlus) Filter.atTop (nhds z)) ∧
      psiPlus ≠ diagExpect psiPlus := …
```

**theorem** `TGLExt.Santo.centralizer_iff_needs_injective_weights` (proof elided · prova elidida)

> CE-T3b(i): com pesos IGUAIS, ψ₊ é FIXO por todo `σ_t` e NÃO é diagonal — o se-e-só-se do centralizador
>     (`fixed_sector_is_the_centralizer`) exige a injetividade dos pesos.

```lean
theorem centralizer_iff_needs_injective_weights :
    (∀ t : ℝ, sigma (rhoD ![(1 : ℝ), 1]) t psiPlus = psiPlus) ∧ psiPlus ≠ diagExpect psiPlus := …
```

**theorem** `TGLExt.Santo.dephasing_iff_needs_positive_rates` (proof elided · prova elidida)

> CE-T4d/T5a: com taxa NULA, ψ₊ é fixo por todo `T_t` e NÃO é diagonal: a positividade das taxas fora da
>     diagonal é necessária.

```lean
theorem dephasing_iff_needs_positive_rates :
    (∀ t : ℝ, dephase (fun _ _ : Fin 2 => (0 : ℝ)) t psiPlus = psiPlus) ∧
      psiPlus ≠ diagExpect psiPlus := …
```

**theorem** `TGLExt.Santo.isometry_dephasing_and_clock_conjunction` (proof elided · prova elidida)

> **isometry_dephasing_and_clock_conjunction** (era `the_two_regimes_of_time`, nome da R1; só conjunção) — T4.b (abstrato, discreto e contínuo) ∧
>     T4.c (c1, c1 < 1, c2) ∧ T6.c ∧ T7.b ∧ T10.b: sob isometria nada pousa; a defasagem contrai o volume, perde
>     pureza, e o seu inverso não é canal; o fluxo modular conserva o volume; o relógio lê só a classe (agora
>     para TODO `κ`: E5.12). O nome NÃO afirma a identificação destes comportamentos com os dois regimes da
>     casa, que segue [OPEN] (v384; E5.02).

```lean
theorem isometry_dephasing_and_clock_conjunction :
    (∀ {X : Type u} [MetricSpace X] {f : X → X}, Isometry f → ∀ {x z : X},
        Filter.Tendsto (fun k : ℕ => f^[k] x) Filter.atTop (nhds z) → x = z ∧ f z = z) ∧
    (∀ {X : Type u} [MetricSpace X] (φ : ℝ → X → X), (∀ s t x, φ (s + t) x = φ s (φ t x)) →
        (∀ s, Isometry (φ s)) → ∀ {x z : X},
        Filter.Tendsto (fun t => φ t x) Filter.atTop (nhds z) → x = z ∧ ∀ s, φ s z = z) ∧
    (∀ {n : Type} [Fintype n] [DecidableEq n] (g : n → n → ℝ) (t : ℝ),
        (schurDiag (fun i j => ((Real.exp (-(t * g i j)) : ℝ) : ℂ))).det
          = ((Real.exp (-(t * ∑ i, ∑ j, g i j)) : ℝ) : ℂ)) ∧
    (∀ {n : Type} [Fintype n] (g : n → n → ℝ), (∀ i j, 0 ≤ g i j) → (∃ i j, 0 < g i j) →
        ∀ {t : ℝ}, 0 < t → Real.exp (-(t * ∑ i, ∑ j, g i j)) < 1) ∧
    (∀ {n : Type} [Fintype n] [DecidableEq n] (d : n → ℝ) (t : ℝ),
        (schurDiag (fun i j => Complex.exp ((t : ℂ) * Complex.I
          * ((Real.log (d i) : ℂ) - (Real.log (d j) : ℂ))))).det = 1) ∧
    (∀ {n : Type} [Fintype n] (g : n → n → ℝ), (∀ i j, 0 ≤ g i j) → ∀ {t : ℝ}, 0 < t →
        ∀ (x : Matrix n n ℂ) {i₀ j₀ : n}, 0 < g i₀ j₀ → x i₀ j₀ ≠ 0 →
          purityR (dephase g t x) < purityR x) ∧
    (∀ {γ t : ℝ}, 0 < γ → 0 < t →
        let g : Fin 2 → Fin 2 → ℝ := fun i j => if i = j then 0 else γ
        let ψ : Matrix (Fin 2) (Fin 2) ℂ := (1 / 2 : ℂ) • !![1, 1; 1, 1]
        ψ.PosSemidef ∧ ψ.trace = 1 ∧ ¬ (dephase g (-t) ψ).PosSemidef) ∧
    (∀ κ t : ℝ, Circle.exp (κ * (t + 2 * Real.pi / κ)) = Circle.exp (κ * t)) ∧
    (∀ t u : ℝ, Circle.exp (0 * t) = Circle.exp (0 * u)) := …
```

### `TGLExt.TheLightReadsItself` · v392 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheLightReadsItself.lean)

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

**abbrev** `TGLExt.TheLightReadsItself.Pair`

```lean
abbrev Pair (n : ℕ) := (Fin n → ℝ) × (Fin n → ℝ)
```

**def** `TGLExt.TheLightReadsItself.adJ`

```lean
def adJ {n : ℕ} (F : Pair n → Pair n) : Pair n → Pair n :=
  fun p => TGLExt.conjJ (F (TGLExt.conjJ p))
```

**def** `TGLExt.TheLightReadsItself.readJ`

```lean
def readJ {n : ℕ} (F : Pair n → Pair n) : Pair n → Pair n :=
  (1/2 : ℝ) • (F + adJ F)
```

**theorem** `TGLExt.TheLightReadsItself.A5_J_squared` (proof elided · prova elidida)

```lean
theorem A5_J_squared {n : ℕ} :
    (@TGLExt.conjJ n) ∘ TGLExt.conjJ = id := …
```

**theorem** `TGLExt.TheLightReadsItself.adJ_involutive` (proof elided · prova elidida)

```lean
theorem adJ_involutive {n : ℕ} (F : Pair n → Pair n) : adJ (adJ F) = F := …
```

**theorem** `TGLExt.TheLightReadsItself.adJ_add` (proof elided · prova elidida)

```lean
theorem adJ_add {n : ℕ} (F G : Pair n → Pair n) :
    adJ (F+G) = adJ F + adJ G := …
```

**theorem** `TGLExt.TheLightReadsItself.adJ_smul` (proof elided · prova elidida)

```lean
theorem adJ_smul {n : ℕ} (c : ℝ) (F : Pair n → Pair n) :
    adJ (c • F) = c • adJ F := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_adJ_fixes_J` (proof elided · prova elidida)

```lean
theorem A5_adJ_fixes_J {n : ℕ} : adJ (@TGLExt.conjJ n) = TGLExt.conjJ := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_adJ_reverses_K` (proof elided · prova elidida)

```lean
theorem A5_adJ_reverses_K {n : ℕ} (d : Fin n → ℝ) :
    adJ (TGLExt.pairK d) = -(TGLExt.pairK d) := …
```

**theorem** `TGLExt.TheLightReadsItself.adJ_fixes_identity` (proof elided · prova elidida)

```lean
theorem adJ_fixes_identity {n : ℕ} : adJ (id : Pair n → Pair n) = id := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_readJ_idempotent` (proof elided · prova elidida)

```lean
theorem A5_readJ_idempotent {n : ℕ} (F : Pair n → Pair n) :
    readJ (readJ F) = readJ F := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_conjugation_after_reading` (proof elided · prova elidida)

```lean
theorem A5_conjugation_after_reading {n : ℕ} (F : Pair n → Pair n) :
    adJ (readJ F) = readJ F := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_reading_after_conjugation` (proof elided · prova elidida)

```lean
theorem A5_reading_after_conjugation {n : ℕ} (F : Pair n → Pair n) :
    readJ (adJ F) = readJ F := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_readJ_fixes_J` (proof elided · prova elidida)

```lean
theorem A5_readJ_fixes_J {n : ℕ} : readJ (@TGLExt.conjJ n) = TGLExt.conjJ := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_readJ_kills_K` (proof elided · prova elidida)

```lean
theorem A5_readJ_kills_K {n : ℕ} (d : Fin n → ℝ) :
    readJ (TGLExt.pairK d) = 0 := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_readJ_fixes_identity` (proof elided · prova elidida)

```lean
theorem A5_readJ_fixes_identity {n : ℕ} : readJ (id : Pair n → Pair n) = id := …
```

**theorem** `TGLExt.TheLightReadsItself.J_ne_identity` (proof elided · prova elidida)

> A concrete nontrivial finite Pair, with no assumed spectral or reader witness.

```lean
theorem J_ne_identity : (@TGLExt.conjJ 1) ≠ id := …
```

**theorem** `TGLExt.TheLightReadsItself.diagnostic_J_squared_ne_J` (proof elided · prova elidida)

```lean
theorem diagnostic_J_squared_ne_J :
    (@TGLExt.conjJ 1) ∘ TGLExt.conjJ ≠ TGLExt.conjJ := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_two_distinct_fixed_operators` (proof elided · prova elidida)

```lean
theorem A5_two_distinct_fixed_operators :
    ∃ F G : Pair 1 → Pair 1, F ≠ G ∧ readJ F = F ∧ readJ G = G := …
```

**theorem** `TGLExt.TheLightReadsItself.A5_angular_rereading_only` (proof elided · prova elidida)

> Reuses the angular theorem with its exact matrix type; it is not E_J.

```lean
theorem A5_angular_rereading_only (θ : ℝ) :
    TGLExt.projPlus * (TGLExt.projPlus * TGLExt.angFamily θ) =
    TGLExt.projPlus * TGLExt.angFamily θ := …
```

**abbrev** `TGLExt.TheLightReadsItself.Face`

```lean
abbrev Face := EuclideanSpace ℝ (Fin 2)
```

**abbrev** `TGLExt.TheLightReadsItself.fixedSpace`

```lean
abbrev fixedSpace (T : Face →L[ℝ] Face) := T.eqLocus (1 : Face →L[ℝ] Face)
```

**def** `TGLExt.TheLightReadsItself.A123Hold`

```lean
def A123Hold (T R : Face →L[ℝ] Face) : Prop :=
  (∀ x, Tendsto (fun n : ℕ => T^[n] x) atTop (𝓝 (R x))) ∧
  R.comp T = R ∧ T.comp R = R ∧ R.comp R = R ∧
  R = (fixedSpace T).starProjection
```

**theorem** `TGLExt.TheLightReadsItself.identity_fixedSpace` (proof elided · prova elidida)

```lean
theorem identity_fixedSpace : fixedSpace (1 : Face →L[ℝ] Face) = ⊤ := …
```

**theorem** `TGLExt.TheLightReadsItself.identity_intrinsic_reading` (proof elided · prova elidida)

```lean
theorem identity_intrinsic_reading :
    (fixedSpace (1 : Face →L[ℝ] Face)).starProjection = 1 := …
```

**theorem** `TGLExt.TheLightReadsItself.A6_identity_preserves_A123` (proof elided · prova elidida)

```lean
theorem A6_identity_preserves_A123 : A123Hold 1 1 := …
```

**theorem** `TGLExt.TheLightReadsItself.A6_universal_minimality_fails` (proof elided · prova elidida)

> Refutes the preregistered universal necessity claim, without adding A4.

```lean
theorem A6_universal_minimality_fails :
    ¬ (∀ T R : Face →L[ℝ] Face, A123Hold T R → T ≠ 1) := …
```

**theorem** `TGLExt.TheLightReadsItself.A6_identity_fixed_dimension_two` (proof elided · prova elidida)

```lean
theorem A6_identity_fixed_dimension_two :
    Module.finrank ℝ (fixedSpace (1 : Face →L[ℝ] Face)) = 2 := …
```


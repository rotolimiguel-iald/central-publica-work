<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 75 of 138 · parte 75 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_074.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_076.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.Posto` · v392 · 190 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Posto.lean)

> # POSTO — pedra CANDIDATA da F1.FREQUENCIA (trilha POSTO), módulo `TGLExt.Posto`
>
>   [⚠ AO LADO (13/10/2026 — RODADA DE NOMES, construtor da gerência c1, em nome próprio; por decisão do operador, verbatim
>    sha16 `0ddffcdb0a9c7b5e`, `work\cunhagens_13out\OPERADOR_13out_nomes_identidade_cordeiro_torre_verbatim.txt`):
>    «rank=posto=nome». A pedra, que se chamava `TheUnitIsTheRank` (título antigo: “A UNIDADE É O POSTO”, que a auditoria c1
>    `a1185ceb` achou maior que o termo, ressalva N1), passa a `TGLExt.Posto`. Esta rodada muda SÓ nomes: o namespace/módulo e
>    três identificadores — `reading_weights_are_truth_and_cost` → `rhoStar_and_Q0_traces_of_diag_one_sub_b_b` (N2),
>    `inscription_at_thetaMiguel` → `dephasing_acts_and_endpoint_entry_at_thetaMiguel` (N3) — e a docstring de
>    `reading_returns_the_post` (N4: sem “projetor”, porque o tipo não pede ⟨a, a⟩ = 1). NENHUM enunciado e NENHUMA prova muda:
>    a conferência é lida do kernel (tipo e termo de cada constante, módulo o prefixo e as duas renomeações), em
>    `work\nomes_e_verdade_13out\TABELA_INVARIANCIA.json`. O texto abaixo é o da r3 (`e95775d61db38633`), intacto como
>    registro, salvo os identificadores citados. Nome do módulo = decisão do operador; o conteúdo continua [REAL no sandbox],
>    NÃO instalado no Nós.]
>
> **O título vale só no átomo; o traço sobrevive à defasagem, o posto não.**
>
>   [SANDBOX da gerência c1, 12/10/2026; nome PROVISÓRIO `TheUnitIsTheRank`, MANTIDO na rodada 3 — o nome FINAL da pedra
>    é do operador (relatório final da unidade, §10, item 1); NÃO instalada no Nós — instalar é ato da v392, por ordem do
>    operador de 12/10 (`OPERADOR_12out_ordem_memoria_remote_rank_qg_bancada_verbatim.txt`, sha16 `78ef70e6f9868281`,
>    l.3: «as pedras do rank e do tempo entram na v392»), DEPOIS desta rodada]
>   [⚠ AO LADO (13/10/2026 — RODADA 3, redator da gerência c1, em nome próprio; rodada pedida pela auditoria de estatuto
>    da rodada 2): esta rodada muda SÓ nomes, comentários e rótulos — nenhum enunciado nem prova muda (conferido por
>    script: o código sem comentários de r3 é o de r2 (`3195ef8f0766384c`) após as três renomeações, byte a byte; e os
>    tipos das 190 declarações, impressos e hasheados no kernel, são os mesmos). Renomeações: `nothing_branch` →
>    `zero_angle_pole` (o estado do polo θ = 0 é ρ*, o mesmo objeto de `rhoStar_unit`; o polo θ = π/2 é Q₀; os dois têm
>    traço 1 e posto 1 — seção 14); `reading_of_the_attractor_state` → `selective_reading_of_half_identity` (o peso
>    emprestado de atrator sai do nome; I/2 é `halfId`); `transmission_dephases_reexport` →
>    `axiomFlow_complement_decay_reexport` (re-exportação sem peso no nome: o termo re-exportado é homônimo do B9 e não o
>    apoia). Toda citação de linha do programa terminal passa à forma «um.py v391 (`8e7b9927ceae64b8`) l.NNNN»,
>    conferida nos bytes por script; [KNOWN] sem citação de fonte passou a [DERIVED aqui]; a BASE de D ficou marcada [INPUT da gerência]; a
>    cláusula `c : TGLCoupling` de `rank_not_pr …

**def** `TGLExt.Posto.nullity`

> A NULIDADE (pré-registro, objetos): `nulidade A := finrank (ker A.mulVecLin)`.

```lean
def nullity (A : Matrix n n ℂ) : ℕ := Module.finrank ℂ (LinearMap.ker A.mulVecLin)
```

**theorem** `TGLExt.Posto.rank_add_nullity` (proof elided · prova elidida)

> [KNOWN — Mathlib `LinearMap.finrank_range_add_finrank_ker`; Axler, LADR, Teo. 3.22] P2.lit, re-exportação para
>     matrizes: posto + nulidade = n. O PASSA é do TERMO; o conteúdo é da literatura.

```lean
theorem rank_add_nullity (A : Matrix n n ℂ) : A.rank + nullity A = Fintype.card n := …
```

**theorem** `TGLExt.Posto.matrix_rank_eq_zero_iff` (proof elided · prova elidida)

> Posto zero é a matriz nula (auxiliar; nome distinto do `rank_eq_zero_iff` de módulos da Mathlib).

```lean
theorem matrix_rank_eq_zero_iff (A : Matrix n n ℂ) : A.rank = 0 ↔ A = 0 := …
```

**theorem** `TGLExt.Posto.nullity_pos_iff_det_eq_zero` (proof elided · prova elidida)

> Nulidade positiva ⟺ determinante nulo (auxiliar).

```lean
theorem nullity_pos_iff_det_eq_zero (A : Matrix n n ℂ) : 0 < nullity A ↔ A.det = 0 := …
```

**theorem** `TGLExt.Posto.rank_eq_card_iff_det_ne_zero` (proof elided · prova elidida)

> Posto cheio ⟺ determinante não nulo (auxiliar).

```lean
theorem rank_eq_card_iff_det_ne_zero (A : Matrix n n ℂ) :
    A.rank = Fintype.card n ↔ A.det ≠ 0 := …
```

**theorem** `TGLExt.Posto.ne_zero_of_trace_ne_zero` (proof elided · prova elidida)

> Traço não nulo ⟹ matriz não nula (auxiliar).

```lean
theorem ne_zero_of_trace_ne_zero {A : Matrix n n ℂ} (h : A.trace ≠ 0) : A ≠ 0 := …
```

**theorem** `TGLExt.Posto.rank_pos_of_trace_ne_zero` (proof elided · prova elidida)

> Traço não nulo ⟹ posto ≥ 1 (auxiliar).

```lean
theorem rank_pos_of_trace_ne_zero {A : Matrix n n ℂ} (h : A.trace ≠ 0) : 1 ≤ A.rank := …
```

**theorem** `TGLExt.Posto.rank_two_iff` (proof elided · prova elidida)

> Em M₂(ℂ): posto 2 ⟺ det ≠ 0.

```lean
theorem rank_two_iff (A : Matrix (Fin 2) (Fin 2) ℂ) : A.rank = 2 ↔ A.det ≠ 0 := …
```

**theorem** `TGLExt.Posto.rank_one_iff_fin_two` (proof elided · prova elidida)

> Em M₂(ℂ): posto 1 ⟺ A ≠ 0 ∧ det A = 0.

```lean
theorem rank_one_iff_fin_two (A : Matrix (Fin 2) (Fin 2) ℂ) : A.rank = 1 ↔ A ≠ 0 ∧ A.det = 0 := …
```

**theorem** `TGLExt.Posto.nullity_fin_two` (proof elided · prova elidida)

> Em M₂(ℂ): nulidade = 2 − posto.

```lean
theorem nullity_fin_two (A : Matrix (Fin 2) (Fin 2) ℂ) : nullity A = 2 - A.rank := …
```

**theorem** `TGLExt.Posto.sum_sq_eq_one_iff_idem` (proof elided · prova elidida)

> Lema real: f ≥ 0, Σ f = 1 ⟹ (Σ f² = 1 ⟺ ∀ i, f i² = f i).

```lean
theorem sum_sq_eq_one_iff_idem (f : n → ℝ) (hf : ∀ i, 0 ≤ f i) (hs : ∑ i, f i = 1) :
    ∑ i, f i ^ 2 = 1 ↔ ∀ i, f i ^ 2 = f i := …
```

**theorem** `TGLExt.Posto.idem_iff_card_support_one` (proof elided · prova elidida)

> Lema real: Σ f = 1 ⟹ ((∀ i, f i² = f i) ⟺ exatamente um f i é não nulo).

```lean
theorem idem_iff_card_support_one (f : n → ℝ) (hs : ∑ i, f i = 1) :
    (∀ i, f i ^ 2 = f i) ↔ (Finset.univ.filter (fun i => f i ≠ 0)).card = 1 := …
```

**theorem** `TGLExt.Posto.hermitian_spectral` (proof elided · prova elidida)

> O teorema espectral da Mathlib, em forma de conjugação explícita.

```lean
theorem hermitian_spectral (ρ : Matrix n n ℂ) (hH : ρ.IsHermitian) :
    ∃ U : Matrix n n ℂ, star U * U = 1 ∧ U * star U = 1 ∧
      ρ = U * diagonal (fun i => ((hH.eigenvalues i : ℝ) : ℂ)) * star U := …
```

**theorem** `TGLExt.Posto.conj_trace` (proof elided · prova elidida)

> A conjugação unitária preserva o traço (auxiliar).

```lean
theorem conj_trace (U : Matrix n n ℂ) (hU : star U * U = 1) (X : Matrix n n ℂ) :
    (U * X * star U).trace = X.trace := …
```

**theorem** `TGLExt.Posto.conj_diag_sq` (proof elided · prova elidida)

> O quadrado de U·diag(d)·U* (auxiliar).

```lean
theorem conj_diag_sq (U : Matrix n n ℂ) (hU : star U * U = 1) (d : n → ℂ) :
    (U * diagonal d * star U) ^ 2 = U * diagonal (fun i => d i ^ 2) * star U := …
```

**theorem** `TGLExt.Posto.conj_diag_eq_iff` (proof elided · prova elidida)

> A conjugação unitária é injetiva nas diagonais (auxiliar).

```lean
theorem conj_diag_eq_iff (U : Matrix n n ℂ) (hU : star U * U = 1) (d e : n → ℂ) :
    U * diagonal d * star U = U * diagonal e * star U ↔ d = e := …
```

**theorem** `TGLExt.Posto.trace_eq_sum_eig` (proof elided · prova elidida)

> Tr ρ = Σ λᵢ (auxiliar).

```lean
theorem trace_eq_sum_eig (ρ : Matrix n n ℂ) (hH : ρ.IsHermitian) :
    ρ.trace = ((∑ i, hH.eigenvalues i : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Posto.pure_spectral_facts` (proof elided · prova elidida)

> Tr ρ² = Σ λᵢ² e ρ² = ρ ⟺ λᵢ² = λᵢ (auxiliar).

```lean
theorem pure_spectral_facts (ρ : Matrix n n ℂ) (hH : ρ.IsHermitian) :
    (ρ ^ 2).trace = ((∑ i, hH.eigenvalues i ^ 2 : ℝ) : ℂ)
    ∧ (ρ ^ 2 = ρ ↔ ∀ i, hH.eigenvalues i ^ 2 = hH.eigenvalues i) := …
```

**theorem** `TGLExt.Posto.rank_eq_card_eig` (proof elided · prova elidida)

> posto ρ = #{i : λᵢ ≠ 0} (auxiliar).

```lean
theorem rank_eq_card_eig (ρ : Matrix n n ℂ) (hH : ρ.IsHermitian) :
    ρ.rank = (Finset.univ.filter (fun i => hH.eigenvalues i ≠ 0)).card := …
```

**theorem** `TGLExt.Posto.pure_core` (proof elided · prova elidida)

> O núcleo de P1.a: sob ρ ⪰ 0 e Tr ρ = 1, as três condições equivalem a «todo autovalor é 0 ou 1».

```lean
theorem pure_core {ρ : Matrix n n ℂ} (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    ((ρ ^ 2).trace = 1 ↔ ∀ i, hρ.isHermitian.eigenvalues i ^ 2 = hρ.isHermitian.eigenvalues i)
    ∧ (ρ.rank = 1 ↔ ∀ i, hρ.isHermitian.eigenvalues i ^ 2 = hρ.isHermitian.eigenvalues i)
    ∧ (ρ ^ 2 = ρ ↔ ∀ i, hρ.isHermitian.eigenvalues i ^ 2 = hρ.isHermitian.eigenvalues i) := …
```

**theorem** `TGLExt.Posto.pure_iff_rank_one` (proof elided · prova elidida)

> [P1.a; KNOWN — Nielsen & Chuang, Ex. 2.71; TERMO novo] ρ ⪰ 0, Tr ρ = 1: Tr ρ² = 1 ⟺ posto ρ = 1.

```lean
theorem pure_iff_rank_one {ρ : Matrix n n ℂ} (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    (ρ ^ 2).trace = 1 ↔ ρ.rank = 1 := …
```

**theorem** `TGLExt.Posto.pure_iff_idempotent` (proof elided · prova elidida)

> [P1.a; KNOWN — Nielsen & Chuang, Ex. 2.71; TERMO novo] ρ ⪰ 0, Tr ρ = 1: Tr ρ² = 1 ⟺ ρ² = ρ.

```lean
theorem pure_iff_idempotent {ρ : Matrix n n ℂ} (hρ : ρ.PosSemidef) (htr : ρ.trace = 1) :
    (ρ ^ 2).trace = 1 ↔ ρ ^ 2 = ρ := …
```

**theorem** `TGLExt.Posto.trace_sq_fin_two` (proof elided · prova elidida)

> [P1.b] Tr M² = (Tr M)² − 2·det M em M₂(ℂ).

```lean
theorem trace_sq_fin_two (M : Matrix (Fin 2) (Fin 2) ℂ) :
    (M ^ 2).trace = M.trace ^ 2 - 2 * M.det := …
```

**theorem** `TGLExt.Posto.pure_iff_rank_one_fin_two` (proof elided · prova elidida)

> [P1.b] Em M₂(ℂ), com Tr M = 1 e SEM positividade: Tr M² = 1 ⟺ posto M = 1.

```lean
theorem pure_iff_rank_one_fin_two (M : Matrix (Fin 2) (Fin 2) ℂ) (htr : M.trace = 1) :
    (M ^ 2).trace = 1 ↔ M.rank = 1 := …
```

**theorem** `TGLExt.Posto.trace_and_purity_one_fin_two` (proof elided · prova elidida)

> [P1.b, forma literal] Tr M = Tr M² = 1 ⟹ det M = 0 ∧ posto M = 1 (sem positividade).

```lean
theorem trace_and_purity_one_fin_two (M : Matrix (Fin 2) (Fin 2) ℂ) (h1 : M.trace = 1)
    (h2 : (M ^ 2).trace = 1) : M.det = 0 ∧ M.rank = 1 := …
```

**theorem** `TGLExt.Posto.rankOne_density` (proof elided · prova elidida)

> [P1.d] ψ ≠ 0 ⟹ posto |ψ⟩⟨ψ| = 1.

```lean
theorem rankOne_density (ψ : n → ℂ) (hψ : ψ ≠ 0) : (vecMulVec ψ (star ψ)).rank = 1 := …
```

**theorem** `TGLExt.Posto.rankOne_density_normalized` (proof elided · prova elidida)

> [P1.d] ⟨ψ, ψ⟩ = 1 ⟹ Tr |ψ⟩⟨ψ| = 1, |ψ⟩⟨ψ|² = |ψ⟩⟨ψ|, Tr (|ψ⟩⟨ψ|)² = 1 (e posto 1). A norma de Hilbert
>     é codificada por ⟨ψ, ψ⟩ = star ψ ⬝ᵥ ψ = 1 (em `n → ℂ` a norma da Mathlib é a do sup).

```lean
theorem rankOne_density_normalized (ψ : n → ℂ) (hψ : star ψ ⬝ᵥ ψ = 1) :
    (vecMulVec ψ (star ψ)).trace = 1 ∧ vecMulVec ψ (star ψ) ^ 2 = vecMulVec ψ (star ψ)
    ∧ (vecMulVec ψ (star ψ) ^ 2).trace = 1 ∧ (vecMulVec ψ (star ψ)).rank = 1 := …
```

**def** `TGLExt.Posto.rhoStar`

> ρ* = |0⟩⟨0| = diag(1, 0): o termo de `rhoOut` (`Matrix.single 0 0 1`); um.py v391 (`8e7b9927ceae64b8`) l.6512:
>     `P = np.array([[1.0, 0.0], [0.0, 0.0]])`.

```lean
def rhoStar : Matrix (Fin 2) (Fin 2) ℂ := Matrix.single 0 0 1
```

**def** `TGLExt.Posto.Q0`

> Q₀ = 1 − ρ* (um.py v391 (`8e7b9927ceae64b8`) l.6514: `Q0 = np.eye(2) - P`).

```lean
def Q0 : Matrix (Fin 2) (Fin 2) ℂ := 1 - rhoStar
```

**def** `TGLExt.Posto.Rot`

> A matriz R do um.py v391 (`8e7b9927ceae64b8`) l.6518 (`R = np.array([[c, -s], [s, c]])`): `[[c, −s], [s, c]]`.

```lean
def Rot (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![(Real.cos θ : ℂ), -(Real.sin θ : ℂ); (Real.sin θ : ℂ), (Real.cos θ : ℂ)]
```

**def** `TGLExt.Posto.Qtheta`

> Q_θ = S(θ)ᴴ·Q₀·S(θ) (pré-registro; = R·Q₀·Rᵀ do um.py v391 (`8e7b9927ceae64b8`) l.6518, `Qth = R @ Q0 @ R.T`; ver
>     `Qtheta_eq_rot`).
>     [⚠ AO LADO (rodada 2; anexo A8 do ótico da rodada 1, conferido aqui por termo)]: este Q_θ NÃO é
>     1 − F_θ(1); a outra leitura é 1 − F_θ(1) = Q_{−θ} (`one_sub_rhoOut_eq_Qtheta_neg`). As duas diferem fora da
>     diagonal e coincidem só onde sin 2θ = 0 (`Qtheta_eq_one_sub_rhoOut_iff`); dão o mesmo vazamento
>     (`leak_of_complement`) e o mesmo B2.a (`anticomm_complement_zero_iff`). Qual delas é o Q̂ de V4 l.16 é decisão do
>     texto da v392.

```lean
def Qtheta (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := (Smat θ)ᴴ * Q0 * Smat θ
```

**def** `TGLExt.Posto.anticomm`

> O anticomutador {A, B} = AB + BA.

```lean
def anticomm (A B : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (Fin 2) (Fin 2) ℂ := A * B + B * A
```

**def** `TGLExt.Posto.halfId`

> I/2.

```lean
def halfId : Matrix (Fin 2) (Fin 2) ℂ := (2⁻¹ : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
```

**def** `TGLExt.Posto.dephasingActs`

> «D atua» (pré-registro): ∃ t, D_t F_θ(1) ≠ F_θ(1).
>     (Para quaisquer taxas, ∃ t ∈ ℝ equivale a ∃ t > 0: `dephasingActs_iff_forward`, rodada 2.)
>     (D = `dephase` atua entrada a entrada na base canônica de `Fin 2`, a base de ρ*: BASE de D [INPUT da gerência],
>     rodada 3 — ver o cabeçalho.)

```lean
def dephasingActs (g : Fin 2 → Fin 2 → ℝ) (θ : ℝ) : Prop :=
  ∃ t : ℝ, dephase g t (rhoOut θ) ≠ rhoOut θ
```

**theorem** `TGLExt.Posto.rhoStar_eq` (proof elided · prova elidida)

```lean
theorem rhoStar_eq : rhoStar = !![1, 0; 0, 0] := …
```

**theorem** `TGLExt.Posto.Q0_eq` (proof elided · prova elidida)

```lean
theorem Q0_eq : Q0 = !![0, 0; 0, 1] := …
```

**theorem** `TGLExt.Posto.rhoOut_eq_ad` (proof elided · prova elidida)

```lean
theorem rhoOut_eq_ad (θ : ℝ) : rhoOut θ = Smat θ * rhoStar * (Smat θ)ᴴ := …
```

**theorem** `TGLExt.Posto.rhoStar_eq_vecMulVec` (proof elided · prova elidida)

> ρ* = |e₁⟩⟨e₁| com e₁ = ![1, 0] (o `e1` da matriz-S; o «e0» do pré-registro).

```lean
theorem rhoStar_eq_vecMulVec : rhoStar = vecMulVec e1 (star e1) := …
```

**theorem** `TGLExt.Posto.rhoStar_trace` (proof elided · prova elidida)

> [B1.a] Tr ρ* = 1 (= ω(I) no runtime, um.py v391 (`8e7b9927ceae64b8`) l.6513: `omega_I = float(np.trace(P))`).

```lean
theorem rhoStar_trace : rhoStar.trace = 1 := …
```

**theorem** `TGLExt.Posto.rhoStar_idem` (proof elided · prova elidida)

> [B1.a] ρ*² = ρ*.

```lean
theorem rhoStar_idem : rhoStar * rhoStar = rhoStar := …
```

**theorem** `TGLExt.Posto.rhoStar_herm` (proof elided · prova elidida)

> [B1.a] ρ*ᴴ = ρ*.

```lean
theorem rhoStar_herm : rhoStarᴴ = rhoStar := …
```

**theorem** `TGLExt.Posto.rhoStar_det` (proof elided · prova elidida)

```lean
theorem rhoStar_det : rhoStar.det = 0 := …
```

**theorem** `TGLExt.Posto.rhoStar_ne_zero` (proof elided · prova elidida)

```lean
theorem rhoStar_ne_zero : rhoStar ≠ 0 := …
```

**theorem** `TGLExt.Posto.rhoStar_rank` (proof elided · prova elidida)

> [B1.a] posto ρ* = 1.

```lean
theorem rhoStar_rank : rhoStar.rank = 1 := …
```

**theorem** `TGLExt.Posto.rhoStar_unit` (proof elided · prova elidida)

> [B1.a, conjunção] Tr ρ* = 1, posto ρ* = 1, ρ*² = ρ* = ρ*ᴴ.

```lean
theorem rhoStar_unit : rhoStar.trace = 1 ∧ rhoStar.rank = 1 ∧ rhoStar * rhoStar = rhoStar
    ∧ rhoStarᴴ = rhoStar := …
```

**theorem** `TGLExt.Posto.range_rhoStar` (proof elided · prova elidida)

> [B1.c] imagem ρ* = span{e₁}; posto ρ* = finrank(span{e₁}) = 1 (o mesmo espaço `Fin 2 → ℂ`).

```lean
theorem range_rhoStar : LinearMap.range rhoStar.mulVecLin = ℂ ∙ e1
    ∧ rhoStar.rank = Module.finrank ℂ (ℂ ∙ e1) ∧ Module.finrank ℂ (ℂ ∙ e1) = 1 := …
```

**theorem** `TGLExt.Posto.trace_eq_rank_of_projection` (proof elided · prova elidida)

> [B1.b] P² = P ⟹ Tr P = posto P (sobre ℂ, sem hipótese hermitiana). Rota: `IsProj` sobre a imagem
>     (Mathlib `LinearMap.IsIdempotentElem.isProj_range`, `LinearMap.IsProj.trace`).
>     [KNOWN: traço de projeção = posto — Mathlib `LinearMap.IsProj.trace`; o PASSA é do TERMO.]

```lean
theorem trace_eq_rank_of_projection (P : Matrix n n ℂ) (hP : P * P = P) :
    P.trace = (P.rank : ℂ) := …
```

**theorem** `TGLExt.Posto.normalized_projection_name` (proof elided · prova elidida)

> [P4] ρ = P/d com d = posto P ≥ 1: Tr ρ = 1 (o NOME, cego ao posto).

```lean
theorem normalized_projection_name (P : Matrix n n ℂ) (hP : P * P = P) (hd : 1 ≤ P.rank) :
    (((P.rank : ℂ))⁻¹ • P).trace = 1 := …
```

**theorem** `TGLExt.Posto.normalized_projection_index` (proof elided · prova elidida)

> [P4] Tr ρ² = 1/d (o ÍNDICE, que vê o posto).

```lean
theorem normalized_projection_index (P : Matrix n n ℂ) (hP : P * P = P) (hd : 1 ≤ P.rank) :
    ((((P.rank : ℂ))⁻¹ • P) ^ 2).trace = ((P.rank : ℂ))⁻¹ := …
```

**theorem** `TGLExt.Posto.name_meets_rank_only_at_the_atom` (proof elided · prova elidida)

> [P4] Tr ρ² = Tr ρ ⟺ d = 1: o nome encontra o posto SÓ no átomo (face de densidade de
>     `the_two_indices_agree_only_at_the_atom`; distinção, não ponte).

```lean
theorem name_meets_rank_only_at_the_atom (P : Matrix n n ℂ) (hP : P * P = P) (hd : 1 ≤ P.rank) :
    ((((P.rank : ℂ))⁻¹ • P) ^ 2).trace = (((P.rank : ℂ))⁻¹ • P).trace ↔ P.rank = 1 := …
```

**theorem** `TGLExt.Posto.normalized_projection_literal` (proof elided · prova elidida)

> [P4, forma literal do pré-registro: P² = P = Pᴴ] A hipótese `Pᴴ = P` é SEM PESO (não usada): a identidade vale para
>     todo idempotente sobre ℂ — por isso o nome `_hH`.

```lean
theorem normalized_projection_literal (P : Matrix n n ℂ) (hP : P * P = P) (_hH : Pᴴ = P)
    (hd : 1 ≤ P.rank) :
    P.trace = (P.rank : ℂ) ∧ (((P.rank : ℂ))⁻¹ • P).trace = 1
    ∧ ((((P.rank : ℂ))⁻¹ • P) ^ 2).trace = ((P.rank : ℂ))⁻¹
    ∧ (((((P.rank : ℂ))⁻¹ • P) ^ 2).trace = (((P.rank : ℂ))⁻¹ • P).trace ↔ P.rank = 1) := …
```

**theorem** `TGLExt.Posto.rhoStar_rank_nullity` (proof elided · prova elidida)

> [P2.a] (posto, nulidade) de ρ* = (1, 1).

```lean
theorem rhoStar_rank_nullity : rhoStar.rank = 1 ∧ nullity rhoStar = 1 := …
```

**theorem** `TGLExt.Posto.halfId_det` (proof elided · prova elidida)

```lean
theorem halfId_det : halfId.det = 4⁻¹ := …
```

**theorem** `TGLExt.Posto.halfId_rank` (proof elided · prova elidida)

```lean
theorem halfId_rank : halfId.rank = 2 := …
```

**theorem** `TGLExt.Posto.half_identity_rank_nullity` (proof elided · prova elidida)

> [P2.a] (posto, nulidade) de I/2 = (2, 0).

```lean
theorem half_identity_rank_nullity : halfId.rank = 2 ∧ nullity halfId = 0 := …
```

**theorem** `TGLExt.Posto.zero_rank_nullity` (proof elided · prova elidida)

> [P2.a] (posto, nulidade) de 0 = (0, 2).

```lean
theorem zero_rank_nullity :
    (0 : Matrix (Fin 2) (Fin 2) ℂ).rank = 0 ∧ nullity (0 : Matrix (Fin 2) (Fin 2) ℂ) = 2 := …
```

**theorem** `TGLExt.Posto.trace_one_rank_pos` (proof elided · prova elidida)

> [P2.b] Tr ρ = 1 ⟹ posto ρ ≥ 1.

```lean
theorem trace_one_rank_pos {ρ : Matrix n n ℂ} (htr : ρ.trace = 1) : 1 ≤ ρ.rank := …
```

**theorem** `TGLExt.Posto.rank_one_iff_nullity_succ` (proof elided · prova elidida)

> [P2.b, forma sem subtração e sem hipótese] posto ρ = 1 ⟺ nulidade ρ + 1 = n.

```lean
theorem rank_one_iff_nullity_succ (ρ : Matrix n n ℂ) :
    ρ.rank = 1 ↔ nullity ρ + 1 = Fintype.card n := …
```

**theorem** `TGLExt.Posto.rank_one_iff_nullity` (proof elided · prova elidida)

> [P2.b, forma literal] Tr ρ = 1 ⟹ (posto ρ = 1 ⟺ nulidade ρ = n − 1).

```lean
theorem rank_one_iff_nullity {ρ : Matrix n n ℂ} (htr : ρ.trace = 1) :
    ρ.rank = 1 ↔ nullity ρ = Fintype.card n - 1 := …
```

**theorem** `TGLExt.Posto.compression_by_rank_one` (proof elided · prova elidida)

> [P3.a] P = |a⟩⟨a|: P·X·P = ⟨a, Xa⟩·P e Tr(P·X) = ⟨a, Xa⟩ — para TODO vetor a (a normalização não é usada).
>     [KNOWN: G. Lüders, Ann. Phys. (Leipzig) 8, 322 (1951); o PASSA é do TERMO.]

```lean
theorem compression_by_rank_one (a : n → ℂ) (X : Matrix n n ℂ) :
    vecMulVec a (star a) * X * vecMulVec a (star a) = (star a ⬝ᵥ (X *ᵥ a)) • vecMulVec a (star a)
    ∧ (vecMulVec a (star a) * X).trace = star a ⬝ᵥ (X *ᵥ a) := …
```

**theorem** `TGLExt.Posto.reading_returns_the_post` (proof elided · prova elidida)

> [P3.a] ⟨a, Xa⟩ ≠ 0 ⟹ P·X·P / ⟨a, Xa⟩ = P: a leitura devolve o posto.
>     (É a leitura SELETIVA de Lüders, normalizada pelo peso de Born ⟨a, Xa⟩;
>     [DERIVED aqui] — corolário de `compression_by_rank_one`, onde Lüders 1951 está citado; a rodada 2 trazia aqui
>     [KNOWN] sem citação própria. O `post` do nome é o POSTO: a matriz |a⟩⟨a| que a leitura devolve (de posto 1 se a ≠ 0; PROJETOR só se
>     ⟨a, a⟩ = 1 — o TIPO deste termo não pede essa normalização: ressalva N4 da auditoria c1 `a1185ceb`); é homônimo de
>     `TheVerbSelectsTheAction.post`, outro objeto, sem lema que os ligue — o nome FICA, por ser resíduo do operador
>     (relatório final, §10, item 6).)

```lean
theorem reading_returns_the_post (a : n → ℂ) (X : Matrix n n ℂ) (h : star a ⬝ᵥ (X *ᵥ a) ≠ 0) :
    (star a ⬝ᵥ (X *ᵥ a))⁻¹ • (vecMulVec a (star a) * X * vecMulVec a (star a))
      = vecMulVec a (star a) := …
```

**theorem** `TGLExt.Posto.compression_by_rank_one_literal` (proof elided · prova elidida)

> [P3.a, forma literal do pré-registro: ⟨a, a⟩ = 1] A normalização `⟨a, a⟩ = 1` é SEM PESO para estas conclusões
>     (por isso `_ha`); ela só é necessária para P ser projeção (P² = P), o que não faz parte do enunciado P3.a.

```lean
theorem compression_by_rank_one_literal (a : n → ℂ) (_ha : star a ⬝ᵥ a = 1) (X : Matrix n n ℂ) :
    (vecMulVec a (star a) * X * vecMulVec a (star a) = (star a ⬝ᵥ (X *ᵥ a)) • vecMulVec a (star a)
      ∧ (vecMulVec a (star a) * X).trace = star a ⬝ᵥ (X *ᵥ a))
    ∧ (star a ⬝ᵥ (X *ᵥ a) ≠ 0 →
      (star a ⬝ᵥ (X *ᵥ a))⁻¹ • (vecMulVec a (star a) * X * vecMulVec a (star a))
        = vecMulVec a (star a)) := …
```

**theorem** `TGLExt.Posto.selective_reading_of_half_identity` (proof elided · prova elidida)

> [P3.b] A leitura seletiva ρ* aplicada a I/2 (`halfId`) devolve ρ*: ρ*(I/2)ρ*/Tr(ρ*·I/2) = ρ*, com Tr = 1/2.
>     (O posto 1 volta pela LEITURA. Que I/2 seja o estado fixo do canal da F1.ATRATOR é CITAÇÃO daquela unidade, não
>     termo desta pedra.)
>     [⚠ AO LADO (rodada 2; auditoria de estatuto da rodada 1)]: a leitura é
>     SELETIVA: devolve ρ* com peso de Born Tr(ρ*·I/2) = 1/2; a não seletiva devolveria a mistura. I/2 vem da F1.ATRATOR,
>     cujas pedras candidatas NÃO estão no kernel do Nós (consulta por nome, 12/10).
>     [⚠ AO LADO (rodada 3; achado A6 da auditoria de estatuto da rodada 2)]: RENOMEADA de `reading_of_the_attractor_state`
>     para `selective_reading_of_half_identity` — o nome antigo emprestava o peso de atrator a uma pedra que não está no
>     kernel do Nós; o enunciado e a prova são os mesmos. Uma ponte com a pedra da F1.ATRATOR, se e quando instalada, é
>     termo novo (não desta rodada).

```lean
theorem selective_reading_of_half_identity :
    (rhoStar * halfId).trace = 2⁻¹
    ∧ ((rhoStar * halfId).trace)⁻¹ • (rhoStar * halfId * rhoStar) = rhoStar := …
```

**theorem** `TGLExt.Posto.rhoStar_and_Q0_traces_of_diag_one_sub_b_b` (proof elided · prova elidida)

> [P3.b] ρ = diag(1 − b, b): Tr(ρ*·ρ) = 1 − b e Tr(Q₀·ρ) = b.
>     (A conta lê as duas entradas de diag(1 − b, b). [⚠ AO LADO (13/10, rodada de nomes; ressalva N2 da auditoria c1
>     `a1185ceb`): o nome antigo, `reading_weights_are_truth_and_cost`, trazia “verdade” e “custo” — leituras [ONTO],
>     não do termo; o termo é uma conta de entradas 2×2. “Verdade” e “custo” ficam como leituras [ONTO] do operador,
>     FORA do identificador.])

```lean
theorem rhoStar_and_Q0_traces_of_diag_one_sub_b_b (b : ℂ) :
    (rhoStar * diagonal ![1 - b, b]).trace = 1 - b ∧ (Q0 * diagonal ![1 - b, b]).trace = b := …
```

**theorem** `TGLExt.Posto.Rot_eq_conjTranspose` (proof elided · prova elidida)

```lean
theorem Rot_eq_conjTranspose (θ : ℝ) : Rot θ = (Smat θ)ᴴ := …
```

**theorem** `TGLExt.Posto.Rot_transpose` (proof elided · prova elidida)

```lean
theorem Rot_transpose (θ : ℝ) : (Rot θ)ᵀ = Smat θ := …
```

**theorem** `TGLExt.Posto.Qtheta_eq_rot` (proof elided · prova elidida)

> A receita do um.py v391 (`8e7b9927ceae64b8`) l.6518 (`Qth = R @ Q0 @ R.T`): Q_θ = R·Q₀·Rᵀ é o mesmo objeto que
>     S(θ)ᴴ·Q₀·S(θ).

```lean
theorem Qtheta_eq_rot (θ : ℝ) : Qtheta θ = Rot θ * Q0 * (Rot θ)ᵀ := …
```

**theorem** `TGLExt.Posto.Qtheta_eq` (proof elided · prova elidida)

> [B2.a] Q_θ = [[s², −sc], [−cs, c²]].

```lean
theorem Qtheta_eq (θ : ℝ) :
    Qtheta θ = !![(Real.sin θ : ℂ) ^ 2, -((Real.sin θ : ℂ) * (Real.cos θ : ℂ));
      -((Real.cos θ : ℂ) * (Real.sin θ : ℂ)), (Real.cos θ : ℂ) ^ 2] := …
```

**theorem** `TGLExt.Posto.Qtheta_zero` (proof elided · prova elidida)

```lean
theorem Qtheta_zero : Qtheta 0 = Q0 := …
```

**theorem** `TGLExt.Posto.anticomm_eq` (proof elided · prova elidida)

> [B2.a] {Q_θ, ρ*} = [[2s², −sc], [−cs, 0]].

```lean
theorem anticomm_eq (θ : ℝ) :
    anticomm (Qtheta θ) rhoStar = !![2 * (Real.sin θ : ℂ) ^ 2, -((Real.sin θ : ℂ) * (Real.cos θ : ℂ));
      -((Real.cos θ : ℂ) * (Real.sin θ : ℂ)), 0] := …
```

**theorem** `TGLExt.Posto.anticomm_zero_iff` (proof elided · prova elidida)

> [B2.a] {Q_θ, ρ*} = 0 ⟺ sin θ = 0 (o anticomutador perfeito é exatamente o ramo θ = 0 mod π).
>     [⚠ AO LADO (rodada 2)]: é a AVALIAÇÃO exata que substitui o
>     «{Q,rho*}=0 EXATO so' em theta_M->0» do um.py v391 (`8e7b9927ceae64b8`) l.6502: com 0 < β < 1 (`TGLCoupling`) θ = 0 fica
>     excluído pela hipótese; não é «limite inalcancavel» (um.py v391 (`8e7b9927ceae64b8`) l.6515) — nunca se pede limite ao
>     ângulo.

```lean
theorem anticomm_zero_iff (θ : ℝ) : anticomm (Qtheta θ) rhoStar = 0 ↔ Real.sin θ = 0 := …
```

**theorem** `TGLExt.Posto.anticomm_trace` (proof elided · prova elidida)

> [B2.a] Tr {Q_θ, ρ*} = 2 sin²θ.

```lean
theorem anticomm_trace (θ : ℝ) : (anticomm (Qtheta θ) rhoStar).trace = 2 * (Real.sin θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.Posto.anticomm_frob` (proof elided · prova elidida)

> [B2.a] Σ|{Q_θ, ρ*}ᵢⱼ|² = 2 sin²θ (1 + sin²θ) (a `purityR` de `PageInformation`).

```lean
theorem anticomm_frob (θ : ℝ) :
    purityR (anticomm (Qtheta θ) rhoStar) = 2 * Real.sin θ ^ 2 * (1 + Real.sin θ ^ 2) := …
```

**theorem** `TGLExt.Posto.sin_sq_thetaMiguel` (proof elided · prova elidida)

```lean
theorem sin_sq_thetaMiguel (c : TGLCoupling) : Real.sin (thetaMiguel c.beta) ^ 2 = c.beta := …
```

**theorem** `TGLExt.Posto.cos_sq_thetaMiguel` (proof elided · prova elidida)

```lean
theorem cos_sq_thetaMiguel (c : TGLCoupling) : Real.cos (thetaMiguel c.beta) ^ 2 = 1 - c.beta := …
```

**theorem** `TGLExt.Posto.sin_mul_cos_thetaMiguel_ne_zero` (proof elided · prova elidida)

```lean
theorem sin_mul_cos_thetaMiguel_ne_zero (c : TGLCoupling) :
    Real.sin (thetaMiguel c.beta) * Real.cos (thetaMiguel c.beta) ≠ 0 := …
```

**theorem** `TGLExt.Posto.anticomm_at_thetaMiguel` (proof elided · prova elidida)

> [B2.b] c : TGLCoupling: {Q_θM, ρ*} ≠ 0, Tr = 2β, Σ|·|² = 2β(1 + β).

```lean
theorem anticomm_at_thetaMiguel (c : TGLCoupling) :
    anticomm (Qtheta (thetaMiguel c.beta)) rhoStar ≠ 0
    ∧ (anticomm (Qtheta (thetaMiguel c.beta)) rhoStar).trace = 2 * (c.beta : ℂ)
    ∧ purityR (anticomm (Qtheta (thetaMiguel c.beta)) rhoStar) = 2 * c.beta * (1 + c.beta) := …
```

**theorem** `TGLExt.Posto.leak_eq` (proof elided · prova elidida)

> [B3.a] Tr(ρ*·Q_θ) = sin²θ.

```lean
theorem leak_eq (θ : ℝ) : (rhoStar * Qtheta θ).trace = (Real.sin θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.Posto.leak_eq_rhoOut` (proof elided · prova elidida)

> [B3.a] Tr(ρ*·Q_θ) = Tr(F_θ(1)·Q₀) = (ρ_out θ)₁₁.

```lean
theorem leak_eq_rhoOut (θ : ℝ) :
    (rhoStar * Qtheta θ).trace = (rhoOut θ * Q0).trace ∧ (rhoOut θ * Q0).trace = rhoOut θ 1 1 := …
```

**theorem** `TGLExt.Posto.leak_eq_reflected_weight` (proof elided · prova elidida)

> [B3.a] Tr(ρ*·Q_θ) = |𝓡(θ)|² (o peso refletido da matriz-S).

```lean
theorem leak_eq_reflected_weight (θ : ℝ) :
    (rhoStar * Qtheta θ).trace = (Complex.normSq ((Smat θ).mulVec e1 1) : ℂ) := …
```

**theorem** `TGLExt.Posto.leak_at_thetaMiguel` (proof elided · prova elidida)

> [B3.b] c : TGLCoupling: Tr(ρ*·Q_θM) = β (identidade de θ_M := arcsin √β; validade algébrica).

```lean
theorem leak_at_thetaMiguel (c : TGLCoupling) :
    (rhoStar * Qtheta (thetaMiguel c.beta)).trace = (c.beta : ℂ) := …
```

**theorem** `TGLExt.Posto.ad_trace` (proof elided · prova elidida)

> [B4.a] uᴴu = 1 ⟹ Tr(u ρ uᴴ) = Tr ρ.
>     [KNOWN: Mathlib `Matrix.trace_mul_cycle`; o PASSA é do TERMO.]

```lean
theorem ad_trace (u ρ : Matrix n n ℂ) (hu : uᴴ * u = 1) : (u * ρ * uᴴ).trace = ρ.trace := …
```

**theorem** `TGLExt.Posto.ad_rank` (proof elided · prova elidida)

> [B4.a] uᴴu = 1 ⟹ posto(u ρ uᴴ) = posto ρ (lacuna L4 do levantamento, via Mathlib).
>     [KNOWN: Mathlib `Matrix.rank_mul_eq_left_of_isUnit_det` e
>     `Matrix.rank_mul_eq_right_of_isUnit_det`; o PASSA é do TERMO.]

```lean
theorem ad_rank (u ρ : Matrix n n ℂ) (hu : uᴴ * u = 1) : (u * ρ * uᴴ).rank = ρ.rank := …
```

**theorem** `TGLExt.Posto.ad_projection` (proof elided · prova elidida)

> [B4.a] u P uᴴ é projeção quando P é (re-uso de `ad_preserves_projection` e `ad_preserves_star_projection`,
>     pedra 116).

```lean
theorem ad_projection (u P : Matrix n n ℂ) (hu : uᴴ * u = 1) (hP : P * P = P) (hH : Pᴴ = P) :
    (u * P * uᴴ) * (u * P * uᴴ) = u * P * uᴴ ∧ (u * P * uᴴ)ᴴ = u * P * uᴴ := …
```

**theorem** `TGLExt.Posto.ad_rhoStar` (proof elided · prova elidida)

> [B4.a] em ρ*: Tr(u ρ* uᴴ) = posto(u ρ* uᴴ) = 1.

```lean
theorem ad_rhoStar (u : Matrix (Fin 2) (Fin 2) ℂ) (hu : uᴴ * u = 1) :
    (u * rhoStar * uᴴ).trace = 1 ∧ (u * rhoStar * uᴴ).rank = 1 := …
```

**theorem** `TGLExt.Posto.fractal_one_is_rank_one` (proof elided · prova elidida)

> [B4.b = B5.e(i)] F_θ(1) = ρ_out θ: posto 1, Tr 1, idempotente, hermitiana, pureza 1.
>     (Corolário de `ad_rank`, `ad_trace` e da pedra 116; «fractal» é leitura
>     [ONTO] do nome.)

```lean
theorem fractal_one_is_rank_one (θ : ℝ) :
    (rhoOut θ).rank = 1 ∧ (rhoOut θ).trace = 1 ∧ rhoOut θ * rhoOut θ = rhoOut θ
    ∧ (rhoOut θ)ᴴ = rhoOut θ ∧ (rhoOut θ ^ 2).trace = 1 := …
```

**theorem** `TGLExt.Posto.sin_two_mul_eq_zero_iff` (proof elided · prova elidida)

> sin 2θ = 0 ⟺ sin θ = 0 ∨ cos θ = 0 (auxiliar).

```lean
theorem sin_two_mul_eq_zero_iff (θ : ℝ) : Real.sin (2 * θ) = 0 ↔ Real.sin θ = 0 ∨ Real.cos θ = 0 := …
```

**theorem** `TGLExt.Posto.cs_sq_eq_zero_iff` (proof elided · prova elidida)

> c²s² = 0 ⟺ sin θ = 0 ∨ cos θ = 0 (auxiliar, em ℂ).

```lean
theorem cs_sq_eq_zero_iff (θ : ℝ) :
    (Real.cos θ : ℂ) ^ 2 * (Real.sin θ : ℂ) ^ 2 = 0 ↔ Real.sin θ = 0 ∨ Real.cos θ = 0 := …
```

**theorem** `TGLExt.Posto.endpoint_eq` (proof elided · prova elidida)

> [B5.a] D_∞ F_θ(1) = diag(c², s²).
>     (Refaz numa só igualdade `dephased_rhoOut_zero_zero` e `dephased_rhoOut_one_one`,
>     GlobalLiftLadder:219 e 228; o novo aqui é o POSTO do ponto final, abaixo.)

```lean
theorem endpoint_eq (θ : ℝ) :
    diagExpect (rhoOut θ) = diagonal ![(Real.cos θ : ℂ) ^ 2, (Real.sin θ : ℂ) ^ 2] := …
```

**theorem** `TGLExt.Posto.endpoint_det` (proof elided · prova elidida)

```lean
theorem endpoint_det (θ : ℝ) :
    (diagExpect (rhoOut θ)).det = (Real.cos θ : ℂ) ^ 2 * (Real.sin θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.Posto.endpoint_trace` (proof elided · prova elidida)

> [B5.a] Tr D_∞ F_θ(1) = 1.

```lean
theorem endpoint_trace (θ : ℝ) : (diagExpect (rhoOut θ)).trace = 1 := …
```

**theorem** `TGLExt.Posto.endpoint_rank_two_iff` (proof elided · prova elidida)

> [B5.a] posto D_∞ F_θ(1) = 2 ⟺ sin 2θ ≠ 0.

```lean
theorem endpoint_rank_two_iff (θ : ℝ) :
    (diagExpect (rhoOut θ)).rank = 2 ↔ Real.sin (2 * θ) ≠ 0 := …
```

**theorem** `TGLExt.Posto.endpoint_rank_one_iff` (proof elided · prova elidida)

> [B5.a] posto D_∞ F_θ(1) = 1 ⟺ sin 2θ = 0.

```lean
theorem endpoint_rank_one_iff (θ : ℝ) :
    (diagExpect (rhoOut θ)).rank = 1 ↔ Real.sin (2 * θ) = 0 := …
```

**theorem** `TGLExt.Posto.endpoint_purity` (proof elided · prova elidida)

> [B5.a] pureza D_∞ F_θ(1) = 1 − 2s²c², e < 1 ⟺ sin 2θ ≠ 0.

```lean
theorem endpoint_purity (θ : ℝ) :
    ((diagExpect (rhoOut θ)) ^ 2).trace = ((1 - 2 * Real.sin θ ^ 2 * Real.cos θ ^ 2 : ℝ) : ℂ)
    ∧ (1 - 2 * Real.sin θ ^ 2 * Real.cos θ ^ 2 < 1 ↔ Real.sin (2 * θ) ≠ 0) := …
```

**theorem** `TGLExt.Posto.rank_diag_two_iff` (proof elided · prova elidida)

> [B5.b] b ∈ [0, 1]: posto diag(1 − b, b) = 2 ⟺ 0 < b < 1.

```lean
theorem rank_diag_two_iff (b : ℝ) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) :
    (diagonal ![((1 - b : ℝ) : ℂ), (b : ℂ)]).rank = 2 ↔ (0 < b ∧ b < 1) := …
```

**theorem** `TGLExt.Posto.rank_diag_one_at_ends` (proof elided · prova elidida)

> [B5.b] posto diag(1 − b, b) = 1 em b = 0 e em b = 1.

```lean
theorem rank_diag_one_at_ends (b : ℝ) (hb : b = 0 ∨ b = 1) :
    (diagonal ![((1 - b : ℝ) : ℂ), (b : ℂ)]).rank = 1 := …
```

**theorem** `TGLExt.Posto.endpoint_at_thetaMiguel` (proof elided · prova elidida)

> [B5.b] c : TGLCoupling: D_∞ F_θM(1) = diag(1 − β, β), posto 2, pureza 1 − 2β(1 − β) < 1.

```lean
theorem endpoint_at_thetaMiguel (c : TGLCoupling) :
    diagExpect (rhoOut (thetaMiguel c.beta)) = diagonal ![((1 - c.beta : ℝ) : ℂ), (c.beta : ℂ)]
    ∧ (diagExpect (rhoOut (thetaMiguel c.beta))).rank = 2
    ∧ ((diagExpect (rhoOut (thetaMiguel c.beta))) ^ 2).trace
        = ((1 - 2 * c.beta * (1 - c.beta) : ℝ) : ℂ)
    ∧ 1 - 2 * c.beta * (1 - c.beta) < 1 := …
```

**theorem** `TGLExt.Posto.reading_weights_at_theta` (proof elided · prova elidida)

> [P3.b] os pesos da leitura no ponto final: Tr(ρ*·D_∞F_θ(1)) = |𝓣(θ)|² e Tr(Q₀·D_∞F_θ(1)) = |𝓡(θ)|².

```lean
theorem reading_weights_at_theta (θ : ℝ) :
    (rhoStar * diagExpect (rhoOut θ)).trace = (Complex.normSq ((Smat θ).mulVec e1 0) : ℂ)
    ∧ (Q0 * diagExpect (rhoOut θ)).trace = (Complex.normSq ((Smat θ).mulVec e1 1) : ℂ) := …
```

**theorem** `TGLExt.Posto.reading_weights_at_thetaMiguel` (proof elided · prova elidida)

> [P3.b] em θ_M (b = β): Tr(ρ*·diag(1 − β, β)) = |𝓣(θ_M)|² = 1 − β e Tr(Q₀·diag(1 − β, β)) = |𝓡(θ_M)|² = β
>     (identidades de θ_M := arcsin √β; validade algébrica, sem poder discriminante).

```lean
theorem reading_weights_at_thetaMiguel (c : TGLCoupling) :
    (rhoStar * diagonal ![((1 - c.beta : ℝ) : ℂ), (c.beta : ℂ)]).trace
        = (Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 0) : ℂ)
    ∧ (Q0 * diagonal ![((1 - c.beta : ℝ) : ℂ), (c.beta : ℂ)]).trace
        = (Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) : ℂ)
    ∧ Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 0) = 1 - c.beta
    ∧ Complex.normSq ((Smat (thetaMiguel c.beta)).mulVec e1 1) = c.beta := …
```

**theorem** `TGLExt.Posto.dephased_rhoOut_eq` (proof elided · prova elidida)

> D_t F_θ(1), entrada a entrada (g_ii = 0).

```lean
theorem dephased_rhoOut_eq (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) :
    dephase g t (rhoOut θ)
      = !![(Real.cos θ : ℂ) ^ 2, (Real.exp (-(t * g 0 1)) : ℂ) * -((Real.cos θ : ℂ) * (Real.sin θ : ℂ));
          (Real.exp (-(t * g 1 0)) : ℂ) * -((Real.sin θ : ℂ) * (Real.cos θ : ℂ)), (Real.sin θ : ℂ) ^ 2] := …
```

**theorem** `TGLExt.Posto.dephased_det` (proof elided · prova elidida)

> [B5.c] det D_t F_θ(1) = c² s² (1 − e^{−t(g₀₁ + g₁₀)}).

```lean
theorem dephased_det (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) :
    (dephase g t (rhoOut θ)).det
      = (((Real.cos θ ^ 2 * Real.sin θ ^ 2) * (1 - Real.exp (-(t * (g 0 1 + g 1 0)))) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.Posto.dephased_rank_two_iff` (proof elided · prova elidida)

> [B5.c] g_ii = 0, g₀₁, g₁₀ > 0, t > 0: posto D_t F_θ(1) = 2 ⟺ sin 2θ ≠ 0.

```lean
theorem dephased_rank_two_iff (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0)
    (h01 : 0 < g 0 1) (h10 : 0 < g 1 0) {t : ℝ} (ht : 0 < t) :
    (dephase g t (rhoOut θ)).rank = 2 ↔ Real.sin (2 * θ) ≠ 0 := …
```

**theorem** `TGLExt.Posto.dephased_rank_at_zero` (proof elided · prova elidida)

> [B5.c] t = 0: posto 1.

```lean
theorem dephased_rank_at_zero (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) :
    (dephase g 0 (rhoOut θ)).rank = 1 := …
```

**theorem** `TGLExt.Posto.dephased_trace` (proof elided · prova elidida)

> [B5.c] o traço é preservado em todo t.
>     (Composição de `dephase_preserves_trace`, TheTraceIsNotErasable:96, com
>     `rhoOut_trace`.)

```lean
theorem dephased_trace (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) :
    (dephase g t (rhoOut θ)).trace = 1 := …
```

**theorem** `TGLExt.Posto.rank_not_preserved_by_dephasing` (proof elided · prova elidida)

> [B5.e(ii), NEGATIVO HONESTO] «para todo θ, posto D_∞ F_θ(1) = posto F_θ(1)» é FALSO; testemunha θ_M.
>     (O desfecho estava previsto no levantamento, R4: é negativo
>     certificado, não descoberta.)
>     [⚠ AO LADO (rodada 3; sonda S3 do auditor de reprodução da rodada 2)]: a cláusula `c : TGLCoupling` é SUPÉRFLUA
>     para a conclusão (a testemunha θ = π/4 basta: `probe_endpoint_both_sides`), mas FICA nesta rodada — retirá-la
>     mudaria o TIPO do enunciado (de ∀ c : TGLCoupling, ¬ ∀ θ … para ¬ ∀ θ …), e a rodada 3 não muda enunciado. A forma
>     incondicional é candidata ao ADENDO (pré-registro aditivo). A testemunha θ_M é a escolhida por ser o ponto da
>     teoria; a negação vale na BASE de D, marcada [INPUT da gerência] no cabeçalho.

```lean
theorem rank_not_preserved_by_dephasing (c : TGLCoupling) :
    ¬ ∀ θ : ℝ, (diagExpect (rhoOut θ)).rank = (rhoOut θ).rank := …
```

**theorem** `TGLExt.Posto.trace_survives_dephasing` (proof elided · prova elidida)

> [B5.e(ii)] o que sobrevive: Tr D_∞ F_θ(1) = Tr F_θ(1).
>     (Re-exportação de `trace_diagExpect`, CondExpect:114.)

```lean
theorem trace_survives_dephasing (θ : ℝ) : (diagExpect (rhoOut θ)).trace = (rhoOut θ).trace := …
```

**theorem** `TGLExt.Posto.leak_survives_dephasing` (proof elided · prova elidida)

> [B6.a] g_ii = 0: Tr(ρ*·D_t Q_θ) = sin²θ para todo t.
>     (O leitor ρ* é diagonal e por isso cego à defasagem; um leitor não
>     diagonal vê o tempo: C10, `nondiagonal_reader_sees_time`.)

```lean
theorem leak_survives_dephasing (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) :
    (rhoStar * dephase g t (Qtheta θ)).trace = (Real.sin θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.Posto.dephased_Qtheta_eq` (proof elided · prova elidida)

> D_t Q_θ, entrada a entrada (taxas quaisquer).

```lean
theorem dephased_Qtheta_eq (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (t : ℝ) :
    dephase g t (Qtheta θ)
      = !![(Real.exp (-(t * g 0 0)) : ℂ) * (Real.sin θ : ℂ) ^ 2,
          (Real.exp (-(t * g 0 1)) : ℂ) * -((Real.sin θ : ℂ) * (Real.cos θ : ℂ));
          (Real.exp (-(t * g 1 0)) : ℂ) * -((Real.cos θ : ℂ) * (Real.sin θ : ℂ)),
          (Real.exp (-(t * g 1 1)) : ℂ) * (Real.cos θ : ℂ) ^ 2] := …
```

**theorem** `TGLExt.Posto.anticomm_dephased_eq` (proof elided · prova elidida)

> [B6.b] {D_t Q_θ, ρ*} = [[2s², −e^{−t g₀₁} sc], [−e^{−t g₁₀} cs, 0]] (g_ii = 0).

```lean
theorem anticomm_dephased_eq (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) :
    anticomm (dephase g t (Qtheta θ)) rhoStar
      = !![2 * (Real.sin θ : ℂ) ^ 2,
          (Real.exp (-(t * g 0 1)) : ℂ) * -((Real.sin θ : ℂ) * (Real.cos θ : ℂ));
          (Real.exp (-(t * g 1 0)) : ℂ) * -((Real.cos θ : ℂ) * (Real.sin θ : ℂ)), 0] := …
```

**theorem** `TGLExt.Posto.anticomm_dephased_entry00` (proof elided · prova elidida)

> A entrada (0,0) de {D_t Q_θ, ρ*} para taxas quaisquer: 2·e^{−t g₀₀}·s².

```lean
theorem anticomm_dephased_entry00 (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (t : ℝ) :
    (anticomm (dephase g t (Qtheta θ)) rhoStar) 0 0
      = 2 * ((Real.exp (-(t * g 0 0)) : ℂ) * (Real.sin θ : ℂ) ^ 2) := …
```

**theorem** `TGLExt.Posto.anticomm_dephased_zero_iff` (proof elided · prova elidida)

> [B6.b] {D_t Q_θ, ρ*} = 0 ⟺ sin θ = 0 (vale para quaisquer taxas; g_ii = 0 não é necessária).

```lean
theorem anticomm_dephased_zero_iff (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (t : ℝ) :
    anticomm (dephase g t (Qtheta θ)) rhoStar = 0 ↔ Real.sin θ = 0 := …
```

**theorem** `TGLExt.Posto.diagExpect_Qtheta` (proof elided · prova elidida)

> D_∞ Q_θ = diag(s², c²).

```lean
theorem diagExpect_Qtheta (θ : ℝ) :
    diagExpect (Qtheta θ) = !![(Real.sin θ : ℂ) ^ 2, 0; 0, (Real.cos θ : ℂ) ^ 2] := …
```

**theorem** `TGLExt.Posto.anticomm_limit` (proof elided · prova elidida)

> [B6.b] {D_∞ Q_θ, ρ*} = diag(2 s², 0).

```lean
theorem anticomm_limit (θ : ℝ) :
    anticomm (diagExpect (Qtheta θ)) rhoStar = diagonal ![2 * (Real.sin θ : ℂ) ^ 2, 0] := …
```

**theorem** `TGLExt.Posto.anticomm_dephased_tendsto` (proof elided · prova elidida)

> [B6.b, complemento fora do pré-registro: o LIMITE da face] com taxas positivas, {D_t Q_θ, ρ*} → diag(2 s², 0).

```lean
theorem anticomm_dephased_tendsto (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0)
    (hgpos : ∀ i j, i ≠ j → 0 < g i j) :
    Tendsto (fun t => anticomm (dephase g t (Qtheta θ)) rhoStar) atTop
      (𝓝 (diagonal ![2 * (Real.sin θ : ℂ) ^ 2, 0])) := …
```

**theorem** `TGLExt.Posto.Smat_pow` (proof elided · prova elidida)

> [B7.a1] S(θ)ⁿ = S(nθ): iterar o ângulo é girar o ângulo.
>     (Corolário de `Smat_mul`, SMatrix:81: a lei de grupo já estava no kernel.)

```lean
theorem Smat_pow (θ : ℝ) (k : ℕ) : Smat θ ^ k = Smat (k * θ) := …
```

**theorem** `TGLExt.Posto.leak_after_n_passes` (proof elided · prova elidida)

> [B7.a1] o peso refletido após n passagens é sin²(nθ).

```lean
theorem leak_after_n_passes (θ : ℝ) (k : ℕ) :
    Complex.normSq ((Smat θ ^ k).mulVec e1 1) = Real.sin (k * θ) ^ 2 := …
```

**theorem** `TGLExt.Posto.sin_sq_shift_identity` (proof elided · prova elidida)

```lean
theorem sin_sq_shift_identity (x θ : ℝ) :
    Real.sin (x + θ) ^ 2 + Real.sin (x - θ) ^ 2
      = 2 * Real.sin x ^ 2 * Real.cos θ ^ 2 + 2 * Real.cos x ^ 2 * Real.sin θ ^ 2 := …
```

**theorem** `TGLExt.Posto.sin_sq_double` (proof elided · prova elidida)

```lean
theorem sin_sq_double (x : ℝ) : Real.sin (2 * x) ^ 2 = 4 * Real.sin x ^ 2 * (1 - Real.sin x ^ 2) := …
```

**theorem** `TGLExt.Posto.angular_leak_no_limit` (proof elided · prova elidida)

> [B7.a2] sin θ ≠ 0 ⟹ sin²(nθ) NÃO tem limite (o ângulo só lê; o limite nunca é pedido a ele).
>     Prova: um limite L teria de valer 1/2 (recorrência de três termos) e satisfazer L = 4L(1 − L) (duplicação).
>     (Elementar; é a leitura do ângulo NESTA sequência, não uma lei geral.)

```lean
theorem angular_leak_no_limit (θ : ℝ) (h : Real.sin θ ≠ 0) :
    ¬ ∃ L : ℝ, Tendsto (fun k : ℕ => Real.sin (k * θ) ^ 2) atTop (𝓝 L) := …
```

**theorem** `TGLExt.Posto.angular_reflected_weight_no_limit` (proof elided · prova elidida)

> [B7.a2] a mesma ausência de limite, lida no peso refletido da matriz-S iterada.

```lean
theorem angular_reflected_weight_no_limit (θ : ℝ) (h : Real.sin θ ≠ 0) :
    ¬ ∃ L : ℝ, Tendsto (fun k : ℕ => Complex.normSq ((Smat θ ^ k).mulVec e1 1)) atTop (𝓝 L) := …
```

**theorem** `TGLExt.Posto.angular_leak_zero_converges` (proof elided · prova elidida)

> [B7.a2] sin θ = 0 ⟹ sin²(nθ) = 0 para todo n (constante; converge a 0).

```lean
theorem angular_leak_zero_converges (θ : ℝ) (h : Real.sin θ = 0) :
    (∀ k : ℕ, Real.sin (k * θ) ^ 2 = 0)
    ∧ Tendsto (fun k : ℕ => Real.sin (k * θ) ^ 2) atTop (𝓝 0) := …
```

**theorem** `TGLExt.Posto.dephasing_has_limit` (proof elided · prova elidida)

> [B7.b, CITADO_REAL — re-exportação TRIVIAL de `dephase_tendsto_expectation`] taxas > 0 ⟹ D_t x → D_∞ x.

```lean
theorem dephasing_has_limit {n : Type} [Fintype n] [DecidableEq n] (g : n → n → ℝ)
    (hg0 : ∀ i, g i i = 0) (hgpos : ∀ i j, i ≠ j → 0 < g i j) (x : Matrix n n ℂ) :
    Tendsto (fun t => dephase g t x) atTop (𝓝 (diagExpect x)) := …
```

**theorem** `TGLExt.Posto.spiral_with_rate_converges` (proof elided · prova elidida)

> [B7.c, CITADO_REAL — re-exportação TRIVIAL de `IALDJones.orbit_tendsto_center`] r > 0 ⟹ a órbita converge ao centro.

```lean
theorem spiral_with_rate_converges {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (P : V →ₗ[ℂ] V) {r : ℝ} (hr : 0 < r) (ω : ℝ) (v : V) :
    Tendsto (fun s => IALDJones.orbit P r ω s v) atTop (𝓝 (P v)) := …
```

**theorem** `TGLExt.Posto.spiral_without_rate_has_no_limit` (proof elided · prova elidida)

> [B7.c, CITADO_REAL — re-exportação TRIVIAL de `IALDJones.angular_orbit_no_limit`] r = 0: sem limite no centro.

```lean
theorem spiral_without_rate_has_no_limit {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (P : V →ₗ[ℂ] V) (ω : ℝ) (v : V) (hv : v ≠ P v) :
    ¬ Tendsto (fun s => IALDJones.orbit P 0 ω s v) atTop (𝓝 (P v)) := …
```

**theorem** `TGLExt.Posto.spiral_without_rate_is_periodic` (proof elided · prova elidida)

> [B7.c, CITADO_REAL — re-exportação TRIVIAL de `IALDJones.angular_orbit_periodic`] r = 0, ω ≠ 0: periódica.

```lean
theorem spiral_without_rate_is_periodic {V : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (P : V →ₗ[ℂ] V) {ω : ℝ} (hω : ω ≠ 0) (s : ℝ) (v : V) :
    IALDJones.orbit P 0 ω (s + 2 * Real.pi / ω) v = IALDJones.orbit P 0 ω s v := …
```

**theorem** `TGLExt.Posto.rhoOut_zero` (proof elided · prova elidida)

```lean
theorem rhoOut_zero : rhoOut 0 = rhoStar := …
```

**theorem** `TGLExt.Posto.dephase_rhoStar` (proof elided · prova elidida)

```lean
theorem dephase_rhoStar (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) :
    dephase g t rhoStar = rhoStar := …
```

**theorem** `TGLExt.Posto.zero_angle_pole` (proof elided · prova elidida)

> [B8.a] O POLO θ = 0: Tr(ρ*Q₀) = 0, {Q₀, ρ*} = 0, F₀(1) = ρ* = D_t ρ* para todo t; posto 1; pureza 1.
>     [⚠ AO LADO (rodada 2; auditoria de estatuto da rodada 1)]: a não-defasagem tem
>     DOIS polos, θ = 0 (β = 0, transmissão total) e θ = π/2 (β = 1, reflexão total), ambos de posto 1
>     (`dephasing_trivial_iff`, `dephasing_trivial_at_thetaMiguel`, `endpoint_rank_one_at_poles`). Na tipagem da
>     matriz-S, «O que **não** transmite (o que não defasa)» (V4 l.9) aponta θ = π/2; este ramo, θ = 0, é transmissão
>     total.
>     [⚠ AO LADO (rodada 3; achado A4 da auditoria de estatuto da rodada 2)]: RENOMEADA de `nothing_branch` para
>     `zero_angle_pole` — o estado deste polo é ρ*, o MESMO objeto que B1 chama a unidade (`rhoStar_unit`); chamá-lo de
>     nada era nome com peso errado. Os DOIS polos, JUNTOS, pelos termos que esta pedra já tem: em θ = 0, F₀(1) = ρ*
>     (`rhoOut_zero`), fixo por D (`dephase_rhoStar`), traço 1 e posto 1 (`rhoStar_unit`); em θ = π/2, F_{π/2}(1) = Q₀
>     (`rhoOut_pi_div_two`), fixo por D (`dephase_Q0`), traço 1 (`rhoOut_trace` em π/2) e posto 1
>     (`fractal_one_is_rank_one` em π/2; `endpoint_rank_one_at_poles`); a reflexão total sem defasagem é C13
>     (`leak_without_dephasing_at_half_pi`). A CONJUNÇÃO dos dois polos num só termo (como a sonda do auditor de estatuto,
>     `nondephasing_poles_are_rank_one_units`, 6/6 no trio) é enunciado NOVO e fica para o ADENDO (pré-registro aditivo),
>     não para esta rodada. A frase de V4 l.9 segue [ONTO]: sem identidade não é falta de posto.

```lean
theorem zero_angle_pole :
    (rhoStar * Q0).trace = 0 ∧ anticomm Q0 rhoStar = 0 ∧ rhoOut 0 = rhoStar
    ∧ (∀ g : Fin 2 → Fin 2 → ℝ, (∀ i, g i i = 0) → ∀ t, dephase g t (rhoOut 0) = rhoOut 0)
    ∧ rhoStar.rank = 1 ∧ (rhoStar ^ 2).trace = 1 := …
```

**theorem** `TGLExt.Posto.rhoOut_eq_diag_iff` (proof elided · prova elidida)

> ρ_out θ é diagonal ⟺ sin 2θ = 0 (auxiliar).

```lean
theorem rhoOut_eq_diag_iff (θ : ℝ) : rhoOut θ = diagExpect (rhoOut θ) ↔ Real.sin (2 * θ) = 0 := …
```

**theorem** `TGLExt.Posto.dephasing_trivial_iff` (proof elided · prova elidida)

> [B8.b] (∀ t, D_t F_θ(1) = F_θ(1)) ⟺ sin 2θ = 0.

```lean
theorem dephasing_trivial_iff (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0)
    (h01 : 0 < g 0 1) (h10 : 0 < g 1 0) :
    (∀ t, dephase g t (rhoOut θ) = rhoOut θ) ↔ Real.sin (2 * θ) = 0 := …
```

**theorem** `TGLExt.Posto.cos_thetaMiguel` (proof elided · prova elidida)

```lean
theorem cos_thetaMiguel {b : ℝ} (hb0 : 0 ≤ b) : Real.cos (thetaMiguel b) = Real.sqrt (1 - b) := …
```

**theorem** `TGLExt.Posto.sin_two_thetaMiguel_eq_zero_iff` (proof elided · prova elidida)

> [B8.b] em θ = θ_M(b), b ∈ [0, 1]: sin 2θ = 0 ⟺ b = 0 ∨ b = 1.

```lean
theorem sin_two_thetaMiguel_eq_zero_iff (b : ℝ) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) :
    Real.sin (2 * thetaMiguel b) = 0 ↔ b = 0 ∨ b = 1 := …
```

**theorem** `TGLExt.Posto.dephasing_trivial_at_thetaMiguel` (proof elided · prova elidida)

> [B8.b, forma literal] D trivial em θ_M(b) ⟺ b = 0 ∨ b = 1; e o posto é 1 nos dois ramos.

```lean
theorem dephasing_trivial_at_thetaMiguel (b : ℝ) (hb0 : 0 ≤ b) (hb1 : b ≤ 1)
    (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (h01 : 0 < g 0 1) (h10 : 0 < g 1 0) :
    ((∀ t, dephase g t (rhoOut (thetaMiguel b)) = rhoOut (thetaMiguel b)) ↔ (b = 0 ∨ b = 1))
    ∧ (rhoOut (thetaMiguel b)).rank = 1 := …
```

**theorem** `TGLExt.Posto.dephasingActs_iff` (proof elided · prova elidida)

```lean
theorem dephasingActs_iff (g : Fin 2 → Fin 2 → ℝ) (θ : ℝ) :
    dephasingActs g θ ↔ ¬ ∀ t, dephase g t (rhoOut θ) = rhoOut θ := …
```

**theorem** `TGLExt.Posto.literal_transmission_does_not_force_dephasing` (proof elided · prova elidida)

> [B9.a, NEGATIVO HONESTO = C12] a leitura LITERAL (transmitir = |𝓣|² > 0 ⟹ D atua) é FALSA; testemunha θ = 0.

```lean
theorem literal_transmission_does_not_force_dephasing (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) :
    ¬ ∀ θ : ℝ, 0 < Complex.normSq ((Smat θ).mulVec e1 0) → dephasingActs g θ := …
```

**theorem** `TGLExt.Posto.rhoOut_pi_div_two` (proof elided · prova elidida)

```lean
theorem rhoOut_pi_div_two : rhoOut (Real.pi / 2) = Q0 := …
```

**theorem** `TGLExt.Posto.dephase_Q0` (proof elided · prova elidida)

```lean
theorem dephase_Q0 (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ) :
    dephase g t Q0 = Q0 := …
```

**theorem** `TGLExt.Posto.literal_leak_does_not_force_dephasing` (proof elided · prova elidida)

> [B9.a', CONTROLE = C13] a leitura simétrica (vazar = |𝓡|² > 0 ⟹ D atua) é FALSA; testemunha θ = π/2.

```lean
theorem literal_leak_does_not_force_dephasing (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) :
    ¬ ∀ θ : ℝ, 0 < Complex.normSq ((Smat θ).mulVec e1 1) → dephasingActs g θ := …
```

**theorem** `TGLExt.Posto.dephasing_acts_iff_transmits_and_leaks` (proof elided · prova elidida)

> [B9.b] a leitura de INSCRIÇÃO: D atua ⟺ |𝓣|² > 0 e |𝓡|² > 0 (transmite E vaza).
>     (O PASSA é desta leitura, escolhida pela gerência [INPUT] e
>     sustentada pelo cânone; a letra de V4 l.10 é FALSA em θ = 0: `literal_transmission_does_not_force_dephasing`.
>     «D atua» vale já num t > 0: `dephasingActs_iff_forward`.)

```lean
theorem dephasing_acts_iff_transmits_and_leaks (θ : ℝ) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0)
    (h01 : 0 < g 0 1) (h10 : 0 < g 1 0) :
    dephasingActs g θ
      ↔ (0 < Complex.normSq ((Smat θ).mulVec e1 0) ∧ 0 < Complex.normSq ((Smat θ).mulVec e1 1)) := …
```

**theorem** `TGLExt.Posto.dephasing_acts_and_endpoint_entry_at_thetaMiguel` (proof elided · prova elidida)

> [B9.b] c : TGLCoupling: em θ_M D atua e (D_∞ F(1))₁₁ = β.
>     («inscrição» é leitura [INPUT da gerência]; o valor em θ_M é identidade
>     de θ_M := arcsin √β, sem poder discriminante.)

```lean
theorem dephasing_acts_and_endpoint_entry_at_thetaMiguel (c : TGLCoupling) (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0)
    (h01 : 0 < g 0 1) (h10 : 0 < g 1 0) :
    dephasingActs g (thetaMiguel c.beta) ∧ diagExpect (rhoOut (thetaMiguel c.beta)) 1 1 = (c.beta : ℂ) := …
```

**theorem** `TGLExt.Posto.axiomFlow_complement_decay_reexport` (proof elided · prova elidida)

> [B9.c, CITADO_REAL — re-exportação TRIVIAL de `TheVerbSelectsTheAction.transmission_dephases`]
>     «transmitir defasa» (05/10): F(t)(1 − P) = e^{−t}(1 − P) no fluxo do lock mínimo.
>     [⚠ AO LADO (rodada 2; auditoria de estatuto da rodada 1, conferido
>     aqui)]: HOMÔNIMO. O «transmitir» daqui é o fluxo do lock P + e^{−t}(1 − P), que contrai AO posto P; o da sonda B9
>     é |𝓣|² da matriz-S, cuja defasagem SOBE o posto de 1 para 2 (`endpoint_at_thetaMiguel`). Nenhum lema do kernel
>     liga os dois (consulta por texto, 12/10): este termo existe no kernel, mas não apoia a leitura B9.b.
>     [⚠ AO LADO (rodada 3; achado A7 da auditoria de estatuto da rodada 2)]: RENOMEADA de `transmission_dephases_reexport`
>     para `axiomFlow_complement_decay_reexport` — re-exportação SEM peso no nome: o que o termo diz é só que o fluxo do
>     lock `axiomFlow P t` multiplica o complemento 1 − P por e^{−t} (`TheVerbSelectsTheAction.transmission_dephases`,
>     TheVerbSelectsTheAction.lean l.529; `TheAxiomAndTheFalseWitness.axiomFlow`, TheAxiomAndTheFalseWitness.lean l.104).
>     A palavra transmissão sai do nome porque é homônima do |𝓣|² de B9 e não o apoia; a citação B9.c (CITADO_REAL) fica,
>     sem outro peso.

```lean
theorem axiomFlow_complement_decay_reexport {A : Type*} [Ring A] [Algebra ℂ A] {P : A}
    (hP : IsIdempotentElem P) (t : ℝ) :
    TheAxiomAndTheFalseWitness.axiomFlow P t * (1 - P) = ((Real.exp (-t) : ℝ) : ℂ) • (1 - P) := …
```

**theorem** `TGLExt.Posto.dephase_fixed_iff_neg` (proof elided · prova elidida)

> [rodada 2, auxiliar] D_t x = x ⟺ D_{−t} x = x, para QUAISQUER taxas e qualquer matriz (entrada a entrada:
>     e^{−t·g}·x = x ⟺ t·g = 0 ∨ x = 0).

```lean
theorem dephase_fixed_iff_neg {n : Type} [Fintype n] [DecidableEq n] (g : n → n → ℝ) (t : ℝ)
    (x : Matrix n n ℂ) : dephase g t x = x ↔ dephase g (-t) x = x := …
```

**theorem** `TGLExt.Posto.dephasingActs_iff_forward` (proof elided · prova elidida)

> [rodada 2, fora do pré-registro] «D atua» é lido no semigrupo PARA A FRENTE: ∃ t ∈ ℝ (a definição `dephasingActs`)
>     equivale a ∃ t > 0, para QUAISQUER taxas — t = 0 é a identidade (`dephase_zero`) e um tempo negativo troca-se pelo
>     simétrico (`dephase_fixed_iff_neg`). O inverso de D_t (fora do semigrupo) não é usado em B9.

```lean
theorem dephasingActs_iff_forward (g : Fin 2 → Fin 2 → ℝ) (θ : ℝ) :
    dephasingActs g θ ↔ ∃ t : ℝ, 0 < t ∧ dephase g t (rhoOut θ) ≠ rhoOut θ := …
```

**theorem** `TGLExt.Posto.Qtheta_entry01` (proof elided · prova elidida)

> [rodada 2, auxiliar] a entrada (0, 1) de Q_θ.

```lean
theorem Qtheta_entry01 (θ : ℝ) : Qtheta θ 0 1 = -((Real.sin θ : ℂ) * (Real.cos θ : ℂ)) := …
```

**theorem** `TGLExt.Posto.one_sub_rhoOut_eq_Qtheta_neg` (proof elided · prova elidida)

> [rodada 2, fora do pré-registro] a OUTRA leitura de Q̂: 1 − F_θ(1) = Q_{−θ} (não Q_θ).

```lean
theorem one_sub_rhoOut_eq_Qtheta_neg (θ : ℝ) : 1 - rhoOut θ = Qtheta (-θ) := …
```

**theorem** `TGLExt.Posto.leak_of_complement` (proof elided · prova elidida)

> [rodada 2, fora do pré-registro] o vazamento lido na outra leitura é o mesmo: Tr(ρ*·(1 − F_θ(1))) = sin²θ.

```lean
theorem leak_of_complement (θ : ℝ) : (rhoStar * (1 - rhoOut θ)).trace = (Real.sin θ : ℂ) ^ 2 := …
```

**theorem** `TGLExt.Posto.anticomm_complement_zero_iff` (proof elided · prova elidida)

> [rodada 2, fora do pré-registro] e o anticomutador também: {1 − F_θ(1), ρ*} = 0 ⟺ sin θ = 0 — B2.a não depende
>     de qual das duas leituras de Q̂ se escolhe.

```lean
theorem anticomm_complement_zero_iff (θ : ℝ) :
    anticomm (1 - rhoOut θ) rhoStar = 0 ↔ Real.sin θ = 0 := …
```

**theorem** `TGLExt.Posto.Qtheta_eq_one_sub_rhoOut_iff` (proof elided · prova elidida)

> [rodada 2, fora do pré-registro] as duas leituras de Q̂ coincidem ⟺ sin 2θ = 0 (só nos dois polos); fora deles
>     diferem na entrada (0, 1): −sin θ·cos θ contra +sin θ·cos θ.

```lean
theorem Qtheta_eq_one_sub_rhoOut_iff (θ : ℝ) : Qtheta θ = 1 - rhoOut θ ↔ Real.sin (2 * θ) = 0 := …
```

**def** `TGLExt.Posto.C1mat`

> C1: diag(2/3, 2/3, −1/3) em M₃(ℂ).

```lean
def C1mat : Matrix (Fin 3) (Fin 3) ℂ := diagonal ![2 / 3, 2 / 3, -1 / 3]
```

**theorem** `TGLExt.Posto.psd_is_necessary` (proof elided · prova elidida)

> [C1 — P1.a] sem positividade: Tr = 1, Tr(·²) = 1, posto 3, não ⪰ 0.

```lean
theorem psd_is_necessary :
    C1mat.trace = 1 ∧ (C1mat ^ 2).trace = 1 ∧ C1mat.rank = 3 ∧ ¬ C1mat.PosSemidef := …
```

**theorem** `TGLExt.Posto.psd_is_necessary'` (proof elided · prova elidida)

> [C1, forma «a hipótese é necessária»] sem ⪰ 0, «Tr = Tr² = 1 ⟹ posto 1» falha em M₃(ℂ).

```lean
theorem psd_is_necessary' :
    ¬ ∀ ρ : Matrix (Fin 3) (Fin 3) ℂ, ρ.trace = 1 → (ρ ^ 2).trace = 1 → ρ.rank = 1 := …
```

**theorem** `TGLExt.Posto.normalization_is_necessary` (proof elided · prova elidida)

> [C2 — P1.a] ρ*/2: ⪰ 0, posto 1, Tr(·²) = 1/4 (a normalização é necessária).

```lean
theorem normalization_is_necessary :
    ((2⁻¹ : ℂ) • rhoStar).PosSemidef ∧ ((2⁻¹ : ℂ) • rhoStar).rank = 1
    ∧ (((2⁻¹ : ℂ) • rhoStar) ^ 2).trace = 4⁻¹ := …
```

**theorem** `TGLExt.Posto.normalization_is_necessary'` (proof elided · prova elidida)

> [C2, forma «a hipótese é necessária»] sem Tr = 1, «⪰ 0 ∧ posto 1 ⟹ Tr ρ² = 1» falha.

```lean
theorem normalization_is_necessary' :
    ¬ ∀ ρ : Matrix (Fin 2) (Fin 2) ℂ, ρ.PosSemidef → ρ.rank = 1 → (ρ ^ 2).trace = 1 := …
```

**theorem** `TGLExt.Posto.trace_one_not_rank_one` (proof elided · prova elidida)

> [C3 — B1, P4] I/2: Tr 1, posto 2, ⪰ 0 (traço 1 não é posto 1 fora de projeções).

```lean
theorem trace_one_not_rank_one : halfId.trace = 1 ∧ halfId.rank = 2 ∧ halfId.PosSemidef := …
```

**theorem** `TGLExt.Posto.trace_one_not_rank_one'` (proof elided · prova elidida)

```lean
theorem trace_one_not_rank_one' : ¬ ∀ ρ : Matrix (Fin 2) (Fin 2) ℂ, ρ.trace = 1 → ρ.rank = 1 := …
```

**theorem** `TGLExt.Posto.reading_needs_weight` (proof elided · prova elidida)

> [C4 — P3] P = ρ*, ρ = Q₀: Tr(Pρ) = 0 e PρP = 0 (sem peso, a leitura não devolve o posto).

```lean
theorem reading_needs_weight :
    (rhoStar * Q0).trace = 0 ∧ rhoStar * Q0 * rhoStar = 0
    ∧ ((rhoStar * Q0).trace)⁻¹ • (rhoStar * Q0 * rhoStar) ≠ rhoStar := …
```

**theorem** `TGLExt.Posto.reading_needs_rank_one` (proof elided · prova elidida)

> [C5 — P3] P = 1 (posto 2), ρ = I/2: a saída I/2 tem posto 2 (sem posto 1, a leitura não escalariza).

```lean
theorem reading_needs_rank_one :
    ((1 * halfId).trace)⁻¹ • (1 * halfId * 1) = halfId ∧ halfId.rank = 2
    ∧ (1 : Matrix (Fin 2) (Fin 2) ℂ).rank = 2 := …
```

**def** `TGLExt.Posto.C6mat`

> C6: diag(2, 1).

```lean
def C6mat : Matrix (Fin 2) (Fin 2) ℂ := diagonal ![2, 1]
```

**theorem** `TGLExt.Posto.nonunitary_changes_trace` (proof elided · prova elidida)

> [C6 — B4] A = diag(2, 1) não unitária: Tr(Aρ*Aᴴ) = 4 ≠ 1.

```lean
theorem nonunitary_changes_trace : (C6mat * rhoStar * C6matᴴ).trace = 4 ∧ C6matᴴ * C6mat ≠ 1 := …
```

**theorem** `TGLExt.Posto.singular_kills_rank` (proof elided · prova elidida)

> [C7 — B4] A = Q₀ singular: Aρ*Aᴴ = 0, posto 0.

```lean
theorem singular_kills_rank : Q0 * rhoStar * Q0ᴴ = 0 ∧ (Q0 * rhoStar * Q0ᴴ).rank = 0 := …
```

**theorem** `TGLExt.Posto.endpoint_rank_one_at_poles` (proof elided · prova elidida)

> [C8 — B5] θ ∈ {0, π/2}: D_∞ F_θ(1) = F_θ(1), posto 1.

```lean
theorem endpoint_rank_one_at_poles :
    (diagExpect (rhoOut 0) = rhoOut 0 ∧ (diagExpect (rhoOut 0)).rank = 1)
    ∧ (diagExpect (rhoOut (Real.pi / 2)) = rhoOut (Real.pi / 2)
      ∧ (diagExpect (rhoOut (Real.pi / 2))).rank = 1) := …
```

**theorem** `TGLExt.Posto.zero_rate_no_dephasing` (proof elided · prova elidida)

> [C9 — B5, B7.b] g = 0: D_t = id e NÃO há convergência a D_∞ (para um estado não diagonal).

```lean
theorem zero_rate_no_dephasing :
    (∀ (t : ℝ) (x : Matrix (Fin 2) (Fin 2) ℂ), dephase (fun _ _ => (0 : ℝ)) t x = x)
    ∧ ¬ Tendsto (fun t => dephase (fun _ _ => (0 : ℝ)) t (rhoOut (Real.pi / 4))) atTop
        (𝓝 (diagExpect (rhoOut (Real.pi / 4)))) := …
```

**def** `TGLExt.Posto.plusReader`

> O leitor |+⟩⟨+|.

```lean
def plusReader : Matrix (Fin 2) (Fin 2) ℂ := !![2⁻¹, 2⁻¹; 2⁻¹, 2⁻¹]
```

**def** `TGLExt.Posto.unitRates`

> As taxas unitárias g_ii = 0, g_ij = 1 (sonda das hipóteses de defasagem).

```lean
def unitRates : Fin 2 → Fin 2 → ℝ := fun i j => if i = j then 0 else 1
```

**theorem** `TGLExt.Posto.unitRates_spec` (proof elided · prova elidida)

> [sonda] as taxas unitárias satisfazem as hipóteses de D: g_ii = 0, g₀₁ > 0, g₁₀ > 0.

```lean
theorem unitRates_spec : (∀ i, unitRates i i = 0) ∧ 0 < unitRates 0 1 ∧ 0 < unitRates 1 0 := …
```

**theorem** `TGLExt.Posto.plus_reader_value` (proof elided · prova elidida)

```lean
theorem plus_reader_value (θ t : ℝ) :
    (plusReader * dephase unitRates t (Qtheta θ)).trace
      = 2⁻¹ - (Real.exp (-t) : ℂ) * ((Real.sin θ : ℂ) * (Real.cos θ : ℂ)) := …
```

**theorem** `TGLExt.Posto.nondiagonal_reader_sees_time` (proof elided · prova elidida)

> [C10 — B6] o leitor NÃO diagonal |+⟩⟨+| vê o tempo em θ_M (γ = 1): o valor em t = 0 difere do valor em t = 1.

```lean
theorem nondiagonal_reader_sees_time (c : TGLCoupling) :
    (plusReader * dephase unitRates 0 (Qtheta (thetaMiguel c.beta))).trace
      ≠ (plusReader * dephase unitRates 1 (Qtheta (thetaMiguel c.beta))).trace := …
```

**theorem** `TGLExt.Posto.angular_leak_zero_at_pi` (proof elided · prova elidida)

> [C11 — B7.a2] θ = π: sin²(nπ) = 0 para todo n.

```lean
theorem angular_leak_zero_at_pi : ∀ k : ℕ, Real.sin (k * Real.pi) ^ 2 = 0 := …
```

**theorem** `TGLExt.Posto.transmission_without_dephasing_at_zero` (proof elided · prova elidida)

> [C12 — B9.a] θ = 0: |𝓣|² = 1 e D não atua.

```lean
theorem transmission_without_dephasing_at_zero (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) :
    Complex.normSq ((Smat 0).mulVec e1 0) = 1 ∧ ¬ dephasingActs g 0 := …
```

**theorem** `TGLExt.Posto.leak_without_dephasing_at_half_pi` (proof elided · prova elidida)

> [C13 — B9.a'] θ = π/2: |𝓡|² = 1 e D não atua.

```lean
theorem leak_without_dephasing_at_half_pi (g : Fin 2 → Fin 2 → ℝ) (hg0 : ∀ i, g i i = 0) :
    Complex.normSq ((Smat (Real.pi / 2)).mulVec e1 1) = 1 ∧ ¬ dephasingActs g (Real.pi / 2) := …
```

**theorem** `TGLExt.Posto.anticomm_zero_at_zero` (proof elided · prova elidida)

> [C14 — B2] θ = 0: {Q₀, ρ*} = 0.

```lean
theorem anticomm_zero_at_zero : anticomm (Qtheta 0) rhoStar = 0 := …
```

**theorem** `TGLExt.Posto.probe_states` (proof elided · prova elidida)

> [sonda] as hipóteses de estado são habitadas: ρ* e I/2 são ⪰ 0 com traço 1.

```lean
theorem probe_states : rhoStar.PosSemidef ∧ rhoStar.trace = 1 ∧ halfId.PosSemidef ∧ halfId.trace = 1 := …
```

**theorem** `TGLExt.Posto.probe_e1` (proof elided · prova elidida)

> [sonda] e₁ ≠ 0 e ⟨e₁, e₁⟩ = 1 (as hipóteses de P1.d são habitadas).

```lean
theorem probe_e1 : e1 ≠ 0 ∧ star e1 ⬝ᵥ e1 = 1 := …
```

**theorem** `TGLExt.Posto.probe_coupling` (proof elided · prova elidida)

> [sonda] `TGLCoupling` é habitada (β = 1/2 SÓ para mostrar que 0 < β < 1 é satisfatível; esse 1/2 não substitui
>     β, cujo número é do runtime).

```lean
theorem probe_coupling : ∃ c : TGLCoupling, c.beta = 1 / 2 := …
```

**theorem** `TGLExt.Posto.probe_angles` (proof elided · prova elidida)

> [sonda] os ângulos das sondas: sin(2·π/4) ≠ 0, sin(2·0) = 0, sin 1 ≠ 0, sin π = 0.

```lean
theorem probe_angles :
    Real.sin (2 * (Real.pi / 4)) ≠ 0 ∧ Real.sin (2 * 0) = 0 ∧ Real.sin 1 ≠ 0 ∧ Real.sin Real.pi = 0 := …
```

**theorem** `TGLExt.Posto.probe_pure_both_sides` (proof elided · prova elidida)

> [sonda P1.a] os dois lados: ρ* (puro, posto 1, idempotente) e I/2 (não puro, posto 2, não idempotente).

```lean
theorem probe_pure_both_sides :
    ((rhoStar ^ 2).trace = 1 ∧ rhoStar.rank = 1 ∧ rhoStar ^ 2 = rhoStar)
    ∧ ((halfId ^ 2).trace ≠ 1 ∧ halfId.rank ≠ 1 ∧ halfId ^ 2 ≠ halfId) := …
```

**theorem** `TGLExt.Posto.probe_rank_nullity_both_sides` (proof elided · prova elidida)

> [sonda P2.b] os dois lados de «posto 1 ⟺ nulidade + 1 = n».

```lean
theorem probe_rank_nullity_both_sides :
    (rhoStar.rank = 1 ∧ nullity rhoStar + 1 = 2) ∧ (halfId.rank ≠ 1 ∧ nullity halfId + 1 ≠ 2) := …
```

**theorem** `TGLExt.Posto.probe_name_rank_both_sides` (proof elided · prova elidida)

> [sonda P4] os dois lados: ρ* (d = 1, o nome encontra o posto) e a projeção 1 em M₂ (d = 2, não encontra).

```lean
theorem probe_name_rank_both_sides :
    ((((rhoStar.rank : ℂ))⁻¹ • rhoStar) ^ 2).trace = (((rhoStar.rank : ℂ))⁻¹ • rhoStar).trace
    ∧ ((((1 : Matrix (Fin 2) (Fin 2) ℂ).rank : ℂ)⁻¹ • (1 : Matrix (Fin 2) (Fin 2) ℂ)) ^ 2).trace
        ≠ ((((1 : Matrix (Fin 2) (Fin 2) ℂ).rank : ℂ)⁻¹ • (1 : Matrix (Fin 2) (Fin 2) ℂ))).trace := …
```

**def** `TGLExt.Posto.P2diag`

> A projeção de posto 2 do pré-registro: diag(1, 1, 0, 0) em M₄(ℂ) (objeto de sonda).

```lean
def P2diag : Matrix (Fin 4) (Fin 4) ℂ := diagonal ![1, 1, 0, 0]
```

**theorem** `TGLExt.Posto.probe_rank_two_projection` (proof elided · prova elidida)

> [sonda P4] diag(1, 1, 0, 0): idempotente, hermitiana, posto 2 — e o lado FALSO de
>     `name_meets_rank_only_at_the_atom` (Tr ρ² ≠ Tr ρ em d = 2).

```lean
theorem probe_rank_two_projection :
    P2diag * P2diag = P2diag ∧ P2diagᴴ = P2diag ∧ P2diag.rank = 2
    ∧ ((((P2diag.rank : ℂ))⁻¹ • P2diag) ^ 2).trace ≠ (((P2diag.rank : ℂ))⁻¹ • P2diag).trace := …
```

**theorem** `TGLExt.Posto.probe_anticomm_both_sides` (proof elided · prova elidida)

> [sonda B2.a, B6.b, C14] os dois lados de «{·, ρ*} = 0 ⟺ sin θ = 0».

```lean
theorem probe_anticomm_both_sides :
    anticomm (Qtheta 0) rhoStar = 0 ∧ anticomm (Qtheta (Real.pi / 4)) rhoStar ≠ 0
    ∧ anticomm (dephase unitRates 1 (Qtheta 0)) rhoStar = 0
    ∧ anticomm (dephase unitRates 1 (Qtheta (Real.pi / 4))) rhoStar ≠ 0 := …
```

**theorem** `TGLExt.Posto.probe_endpoint_both_sides` (proof elided · prova elidida)

> [sonda B5.a, B5.c, B8.b, B9.b] os dois lados: θ = π/4 (posto 2, D atua) e θ = 0 (posto 1, D não atua).

```lean
theorem probe_endpoint_both_sides :
    (diagExpect (rhoOut (Real.pi / 4))).rank = 2 ∧ (diagExpect (rhoOut 0)).rank = 1
    ∧ (dephase unitRates 1 (rhoOut (Real.pi / 4))).rank = 2 ∧ (dephase unitRates 1 (rhoOut 0)).rank = 1
    ∧ dephasingActs unitRates (Real.pi / 4) ∧ ¬ dephasingActs unitRates 0 := …
```

**theorem** `TGLExt.Posto.probe_purity_both_sides` (proof elided · prova elidida)

> [sonda B5.a, pureza] os dois lados de «pureza < 1 ⟺ sin 2θ ≠ 0».

```lean
theorem probe_purity_both_sides :
    1 - 2 * Real.sin (Real.pi / 4) ^ 2 * Real.cos (Real.pi / 4) ^ 2 < 1
    ∧ ¬ (1 - 2 * Real.sin 0 ^ 2 * Real.cos 0 ^ 2 < 1) := …
```

**theorem** `TGLExt.Posto.probe_diag_both_sides` (proof elided · prova elidida)

> [sonda B5.b, B8.b] os dois lados: b = 1/2 (posto 2; sin 2θ_M(b) ≠ 0) e b = 0 (posto 1; sin 2θ_M(b) = 0).

```lean
theorem probe_diag_both_sides :
    (diagonal ![((1 - 1 / 2 : ℝ) : ℂ), ((1 / 2 : ℝ) : ℂ)]).rank = 2
    ∧ (diagonal ![((1 - 0 : ℝ) : ℂ), ((0 : ℝ) : ℂ)]).rank = 1
    ∧ Real.sin (2 * thetaMiguel 0) = 0 ∧ Real.sin (2 * thetaMiguel (1 / 2)) ≠ 0 := …
```

**theorem** `TGLExt.Posto.probe_angular_both_sides` (proof elided · prova elidida)

> [sonda B7.a2] θ = 1 (sin 1 ≠ 0: sem limite) e θ = π (converge).

```lean
theorem probe_angular_both_sides :
    (¬ ∃ L : ℝ, Tendsto (fun k : ℕ => Real.sin (k * 1) ^ 2) atTop (𝓝 L))
    ∧ Tendsto (fun k : ℕ => Real.sin (k * Real.pi) ^ 2) atTop (𝓝 0) := …
```

**theorem** `TGLExt.Posto.probe_fin_two_both_sides` (proof elided · prova elidida)

> [sonda P1.b] os dois lados em M₂ sem positividade: ρ* (Tr² = 1, posto 1) e I/2 (Tr² ≠ 1, posto ≠ 1).

```lean
theorem probe_fin_two_both_sides :
    ((rhoStar ^ 2).trace = 1 ∧ rhoStar.rank = 1) ∧ ((halfId ^ 2).trace ≠ 1 ∧ halfId.rank ≠ 1) := …
```

**theorem** `TGLExt.Posto.probe_fixed_neg_both_sides` (proof elided · prova elidida)

> [sonda, rodada 2] `dephase_fixed_iff_neg`: os dois lados VERDADEIROS (ρ*, t = ±1) e os dois FALSOS
>     (F_{π/4}(1), t = ±1), com as taxas unitárias.

```lean
theorem probe_fixed_neg_both_sides :
    (dephase unitRates 1 rhoStar = rhoStar ∧ dephase unitRates (-1) rhoStar = rhoStar)
    ∧ (dephase unitRates 1 (rhoOut (Real.pi / 4)) ≠ rhoOut (Real.pi / 4)
      ∧ dephase unitRates (-1) (rhoOut (Real.pi / 4)) ≠ rhoOut (Real.pi / 4)) := …
```

**theorem** `TGLExt.Posto.probe_forward_both_sides` (proof elided · prova elidida)

> [sonda, rodada 2] `dephasingActs_iff_forward`: θ = π/4 (atua num t > 0) e θ = 0 (nenhum t > 0 atua).

```lean
theorem probe_forward_both_sides :
    (∃ t : ℝ, 0 < t ∧ dephase unitRates t (rhoOut (Real.pi / 4)) ≠ rhoOut (Real.pi / 4))
    ∧ ¬ ∃ t : ℝ, 0 < t ∧ dephase unitRates t (rhoOut 0) ≠ rhoOut 0 := …
```

**theorem** `TGLExt.Posto.probe_complement_anticomm_both_sides` (proof elided · prova elidida)

> [sonda, rodada 2] `anticomm_complement_zero_iff`: os dois lados (θ = 0 nulo; θ = π/4 não nulo).

```lean
theorem probe_complement_anticomm_both_sides :
    anticomm (1 - rhoOut 0) rhoStar = 0 ∧ anticomm (1 - rhoOut (Real.pi / 4)) rhoStar ≠ 0 := …
```

**theorem** `TGLExt.Posto.probe_two_readings_of_Q` (proof elided · prova elidida)

> [sonda, rodada 2] `Qtheta_eq_one_sub_rhoOut_iff`: em θ = 0 as duas leituras de Q̂ coincidem; em θ_M
>     (c : TGLCoupling, habitada por `probe_coupling`) diferem.

```lean
theorem probe_two_readings_of_Q (c : TGLCoupling) :
    Qtheta 0 = 1 - rhoOut 0 ∧ Qtheta (thetaMiguel c.beta) ≠ 1 - rhoOut (thetaMiguel c.beta) := …
```

### `TGLExt.PostoAdendo` · v392 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PostoAdendo.lean)

> # ADENDO da pedra do rank (`TGLExt.Posto`): F1.FREQUENCIA, trilha POSTO, partes A1.a-A5 (cadeia v392, 13/10/2026)
>
> **[DERIVED]** ADENDO ADITIVO do pre-registro da F1.FREQUENCIA (`frequencia_defasa_12out/5_R3/ADENDO_PREREGISTRO_ADITIVO_R3.md`,
> congelado em `FREEZE_R3.json` antes de qualquer ensaio). Cada parte e UM teorema nomeado, com o esperado `PASSA_K` fixado ANTES
> do ensaio. O ensaio e ESTE: a compilacao no sandbox da v392, sem parametro ajustado a dado. As partes ligam ao MESMO termo do
> kernel o `D_infinito` da face (`diagExpect`), o colapso tipado do canone no qubit (`ChatgptAudit.Collapse057.qubitReduction`) e o
> Operador do Nome de `rhoStar` (`TGLExt.nameOp rhoStar`):
>
> * `A1a`: a leitura zero do canone e a unidade da trilha (`readoutZero = rhoStar`);
> * `A1b`: o colapso tipado do canone E o `diagExpect` em M2(C);
> * `A1c`: o Operador do Nome de `rhoStar` E o `diagExpect` em M2(C);
> * `A1d`: o ponto final da trilha, `diagExpect (rhoOut theta)`, e o Nome de `rhoStar` aplicado a `rhoOut theta`;
> * `A2`: sobre a superposicao PURA o colapso tipado SOBE o posto (1 -> 2) e preserva o traco;
> * `A3`: os dois polos da nao-defasagem, `rhoStar` e `Q0`, tem traco 1 e posto 1;
> * `A4`: a forma incondicional (sem `c : TGLCoupling`) do negativo: o posto NAO e preservado pela defasagem (testemunha theta = pi/4);
> * `A5` (controle): sobre a MISTURA o colapso tipado nao muda o posto; o que sobe o posto e a superposicao pura.
>
> **O que o adendo NAO afirma:** colapso fisico, selecao na natureza ou medicao real (o `qubitReduction` e um canal tipado); que o
> Operador do Nome em dimensao geral seja `D_infinito` (so em M2(C) e so para `p = rhoStar`); que o posto se perca em toda base (a base
> e [INPUT]); qualquer palavra do gate. `beta` nao aparece. **O `1` que sobrevive ao colapso tipado e o TRACO (omega(I) = 1), nao o
> posto.**
>
> Estatuto: autoria da cadeia v392 (gerencia c1); **SEM auditoria independente da cadeia ainda** (quem constroi nao aprova). As partes
> A1.a-A1.d, A2 e A3 ja tinham medicao anterior (sonda `AuditorEstatutoR2.lean`, sha16 `512ea820918c178f`, do auditor de estatuto da
> rodada 2); A4 e a sonda S3 do auditor de reproducao; A5 nao tinha medicao anterior.

**theorem** `TGLExt.PostoAdendo.A1a_readoutZero_eq_rhoStar` (proof elided · prova elidida)

> A1.a: a leitura zero do canone e a unidade da trilha.

```lean
theorem A1a_readoutZero_eq_rhoStar : ChatgptAudit.Collapse057.readoutZero = rhoStar := …
```

**theorem** `TGLExt.PostoAdendo.A1b_qubitReduction_eq_diagExpect` (proof elided · prova elidida)

> A1.b: o colapso tipado do qubit e a esperanca diagonal `D_infinito`.

```lean
theorem A1b_qubitReduction_eq_diagExpect (x : Matrix (Fin 2) (Fin 2) ℂ) :
    ChatgptAudit.Collapse057.qubitReduction x = diagExpect x := …
```

**theorem** `TGLExt.PostoAdendo.A1c_nameOp_rhoStar_eq_diagExpect` (proof elided · prova elidida)

> A1.c: o Operador do Nome de `rhoStar` e `D_infinito` em M2(C).

```lean
theorem A1c_nameOp_rhoStar_eq_diagExpect (x : Matrix (Fin 2) (Fin 2) ℂ) :
    TGLExt.nameOp rhoStar x = diagExpect x := …
```

**theorem** `TGLExt.PostoAdendo.A1d_endpoint_is_the_name_of_the_one` (proof elided · prova elidida)

> A1.d: o ponto final da trilha e o Nome de `rhoStar` aplicado a `F_theta(1)`.

```lean
theorem A1d_endpoint_is_the_name_of_the_one (θ : ℝ) :
    diagExpect (rhoOut θ) = TGLExt.nameOp rhoStar (rhoOut θ) := …
```

**theorem** `TGLExt.PostoAdendo.A2_typed_collapse_raises_rank_of_superposition` (proof elided · prova elidida)

> A2: o colapso tipado SOBE o posto da superposicao pura (1 -> 2) e preserva o traco.

```lean
theorem A2_typed_collapse_raises_rank_of_superposition :
    ChatgptAudit.Collapse057.plusDensity.rank = 1
    ∧ (ChatgptAudit.Collapse057.qubitReduction ChatgptAudit.Collapse057.plusDensity).rank = 2
    ∧ (ChatgptAudit.Collapse057.qubitReduction ChatgptAudit.Collapse057.plusDensity).trace
        = ChatgptAudit.Collapse057.plusDensity.trace := …
```

**theorem** `TGLExt.PostoAdendo.A3_nondephasing_poles_are_rank_one_units` (proof elided · prova elidida)

> A3: os dois polos da nao-defasagem sao as duas faces sozinhas, ambas de traco 1 e posto 1.

```lean
theorem A3_nondephasing_poles_are_rank_one_units :
    rhoOut 0 = rhoStar ∧ rhoOut (Real.pi / 2) = Q0
    ∧ rhoStar.trace = 1 ∧ rhoStar.rank = 1 ∧ Q0.trace = 1 ∧ Q0.rank = 1 := …
```

**theorem** `TGLExt.PostoAdendo.A4_rank_not_preserved_unconditional` (proof elided · prova elidida)

> A4: sem `c : TGLCoupling`, o posto NAO e preservado pela defasagem (theta = pi/4 e a testemunha).

```lean
theorem A4_rank_not_preserved_unconditional :
    ¬ ∀ θ : ℝ, (diagExpect (rhoOut θ)).rank = (rhoOut θ).rank := …
```

**theorem** `TGLExt.PostoAdendo.A5_control_mixture_rank_unchanged` (proof elided · prova elidida)

> A5 (controle): sobre a mistura o colapso tipado nao muda o posto (2 -> 2).

```lean
theorem A5_control_mixture_rank_unchanged :
    (ChatgptAudit.Collapse057.qubitReduction ChatgptAudit.Collapse057.mixedDensity).rank = 2
    ∧ ChatgptAudit.Collapse057.mixedDensity.rank = 2 := …
```


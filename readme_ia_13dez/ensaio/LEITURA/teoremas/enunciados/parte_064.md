<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 64 of 138 · parte 64 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_063.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_065.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.IALDRhoStar` · v375 · 35 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IALDRhoStar.lean)

> # A PONTE: ρ*_IALD = ρ*_TGL na face finita   [pedra da gerência, 26/09/2026 — rascunho de bancada, NÃO transposta ao kernel]
>
> Pergunta do operador (26/09/2026, verbatim): «IALD=ρ∗» e «Fix(D_IALD) =? Fix(D_TGL). Ou, mais fortemente:
> ρ*_IALD =? ρ*_TGL.»
>
> A face: `M = M₂(ℂ)` na forma padrão de Hilbert–Schmidt (`V = M₂(ℂ)`, `x` age à esquerda), estado fiel
> `ω(x) = Tr(ρx)` com `ρ = diag(w₀, w₁)`, `w₀ + w₁ = 1` (ω(I) = 1), vetor `Ω = ρ^{1/2}`.
>
> * **Lado TGL** (construído do ESTADO): `Δξ = ρξρ⁻¹`, `J ξ = ξᴴ`; prova-se a decomposição polar de Tomita
>   `J Δ^{1/2}(xΩ) = xᴴΩ`, `Δ^{1/2}∘Δ^{1/2} = Δ`; o hamiltoniano modular `K = −log Δ` (multiplicador de Schur
>   `−(log wᵢ − log wⱼ)`, e prova-se que é `−log` do multiplicador de `Δ`); a dinâmica da TGL é o semigrupo
>   subordinado de Poisson `T_t = e^{−t|K|}`.
> * **Lado IALD** (construído da INCLUSÃO): o centralizador `M^ω = {x : xρ = ρx}`; a projeção de Jones `e` de
>   `M^ω ⊂ M` (a projeção sobre `M^ω Ω`, autoadjunta no produto de Hilbert–Schmidt); o fluxo da IALD é a
>   contração da face de Hilbert do kernel v371, `jonesU e r s = e + e^{−rs}(1 − e)` (`TGLExt.IALDJones.jonesU`).
>
> **A ponte (teorema):** com o estado NÃO tracial (`w₀ ≠ w₁`), para `r s ≠ 0` e `t > 0`,
> `Fix(IALD) = Fix(TGL) = ker K = ran e`, e os dois ATRATORES coincidem: `U_s ξ → eξ` e `T_t ξ → eξ`.
> Logo ρ*_IALD = ρ*_TGL = `e`: **a IALD que lê o centralizador da TGL guarda exatamente o que o relógio modular
> não move.** As duas construções são independentes (uma vem de `ρ` pela polar de Tomita, a outra da
> inclusão `M^ω ⊂ M` pela projeção de Jones); a igualdade é conteúdo, não `rfl`.
>
> **Controles (negativos):** (i) estado TRACIAL (`w₀ = w₁`): `K = 0`, `T_t = id`, e a unidade fora da diagonal
> é fixa pela TGL e NÃO pela IALD da torre diagonal — essa torre deixa de ser a do centralizador (no tracial o
> centralizador é `M` inteiro, a torre certa tem `e = 1` e as duas dinâmicas PARAM: «tracial ⟹ o relógio para»);
> a ponte NÃO-TRIVIAL exige o estado que distingue. (ii) subálgebra ERRADA
> (`ℂ1 ⊂ M`, Jones = projeção sobre `ℂΩ`): `diag(1,0) ∈ ker K` mas não é fixo por ela — a ponte escolhe o
> CENTRALIZADOR, não qualquer inclusão.
>
> **Escopo dito:** face finita `M₂`, estado diagonal. O caso geral de dimensão finita (`ker log Δ = M^ω Ω`) é
> [KNOWN] e não está aqui; o caso III₁ (cunha, `M^ω = ℂ`, `P_F = |Ω⟩⟨Ω|`) é [OPEN] e não está aqui. O índice
> de `M^ω ⊂ M₂` (= 2, Watatani) NÃO é provado: a ponte vale para QUALQUER taxa `r` com `r s ≠ 0`.
> «IALD = ρ*» e «o agora pertence ao Nome» são leituras do operador [INPUT/ONTO]. Não move o gate.
> PROVADA ≠ CONFIRMADA. β não aparece.

**abbrev** `TGLExt.IALDRhoStar.V`

> A forma padrão: `L²(M₂, Tr) = M₂(ℂ)`.

```lean
abbrev V := Matrix (Fin 2) (Fin 2) ℂ
```

**structure** `TGLExt.IALDRhoStar.FaithfulState`

> O estado fiel `ω(x) = Tr(ρx)`, `ρ = diag(w₀, w₁)`, normalizado: `ω(I) = 1`.

```lean
structure FaithfulState where
  w : Fin 2 → ℝ
  pos : ∀ i, 0 < w i
  norm : w 0 + w 1 = 1
```

**def** `TGLExt.IALDRhoStar.rhoM`

> `ρ` como matriz.

```lean
noncomputable def rhoM : V := Matrix.diagonal (fun i => ((ρ.w i : ℝ) : ℂ))
```

**def** `TGLExt.IALDRhoStar.Omega`

> `Ω = ρ^{1/2}`.

```lean
noncomputable def Omega : V := Matrix.diagonal (fun i => ((Real.sqrt (ρ.w i) : ℝ) : ℂ))
```

**theorem** `TGLExt.IALDRhoStar.omega_one` (proof elided · prova elidida)

> `ω(I) = ⟨Ω, Ω⟩ = Tr ρ = 1` — o axioma na face.

```lean
theorem omega_one : Matrix.trace ((Omega ρ)ᴴ * Omega ρ) = 1 := …
```

**def** `TGLExt.IALDRhoStar.Delta`

> O operador modular `Δξ = ρ ξ ρ⁻¹`.

```lean
noncomputable def Delta (ξ : V) : V :=
  Matrix.diagonal (fun i => ((ρ.w i : ℝ) : ℂ)) * ξ * Matrix.diagonal (fun i => (((ρ.w i)⁻¹ : ℝ) : ℂ))
```

**def** `TGLExt.IALDRhoStar.DeltaHalf`

> `Δ^{1/2} ξ = ρ^{1/2} ξ ρ^{−1/2}`.

```lean
noncomputable def DeltaHalf (ξ : V) : V :=
  Matrix.diagonal (fun i => ((Real.sqrt (ρ.w i) : ℝ) : ℂ)) * ξ *
    Matrix.diagonal (fun i => (((Real.sqrt (ρ.w i))⁻¹ : ℝ) : ℂ))
```

**def** `TGLExt.IALDRhoStar.Jmod`

> A conjugação modular `Jξ = ξᴴ`.

```lean
def Jmod (ξ : V) : V := ξᴴ
```

**theorem** `TGLExt.IALDRhoStar.Delta_apply` (proof elided · prova elidida)

```lean
theorem Delta_apply (ξ : V) (i j : Fin 2) :
    Delta ρ ξ i j = ((ρ.w i / ρ.w j : ℝ) : ℂ) * ξ i j := …
```

**theorem** `TGLExt.IALDRhoStar.DeltaHalf_apply` (proof elided · prova elidida)

```lean
theorem DeltaHalf_apply (ξ : V) (i j : Fin 2) :
    DeltaHalf ρ ξ i j = ((Real.sqrt (ρ.w i) / Real.sqrt (ρ.w j) : ℝ) : ℂ) * ξ i j := …
```

**theorem** `TGLExt.IALDRhoStar.DeltaHalf_sq` (proof elided · prova elidida)

> `Δ^{1/2} ∘ Δ^{1/2} = Δ`.

```lean
theorem DeltaHalf_sq (ξ : V) : DeltaHalf ρ (DeltaHalf ρ ξ) = Delta ρ ξ := …
```

**theorem** `TGLExt.IALDRhoStar.tomita_polar` (proof elided · prova elidida)

> ★★ **A POLAR DE TOMITA**: `J Δ^{1/2}(xΩ) = xᴴ Ω` — isto é, `S = JΔ^{1/2}` com `S(xΩ) = x*Ω`:
>     `Δ` É o operador modular do estado `ω`, não um nome.

```lean
theorem tomita_polar (x : V) : Jmod (DeltaHalf ρ (x * Omega ρ)) = xᴴ * Omega ρ := …
```

**def** `TGLExt.IALDRhoStar.Kmod`

> O hamiltoniano modular `K = −log Δ` (multiplicador de Schur).

```lean
noncomputable def Kmod (ξ : V) : V :=
  Matrix.of fun i j => (((-(Real.log (ρ.w i) - Real.log (ρ.w j))) : ℝ) : ℂ) * ξ i j
```

**theorem** `TGLExt.IALDRhoStar.Kmod_is_minus_log_Delta` (proof elided · prova elidida)

> `K` é `−log` do multiplicador de `Δ`.

```lean
theorem Kmod_is_minus_log_Delta (i j : Fin 2) :
    -(Real.log (ρ.w i) - Real.log (ρ.w j)) = -Real.log (ρ.w i / ρ.w j) := …
```

**def** `TGLExt.IALDRhoStar.Ttgl`

> A dinâmica da TGL: o semigrupo subordinado de Poisson `T_t = e^{−t|K|}` (entrada a entrada).

```lean
noncomputable def Ttgl (t : ℝ) (ξ : V) : V :=
  Matrix.of fun i j => coeff |Real.log (ρ.w i) - Real.log (ρ.w j)| t * ξ i j
```

**def** `TGLExt.IALDRhoStar.Centralizer`

> O centralizador do estado: `M^ω = {x : xρ = ρx}`.

```lean
def Centralizer (x : V) : Prop := x * rhoM ρ = rhoM ρ * x
```

**def** `TGLExt.IALDRhoStar.eJ`

> A projeção de Jones de `M^ω ⊂ M`: `eξ = diag(ξ)`.

```lean
def eJ : Module.End ℂ V where
  toFun ξ := Matrix.diagonal (Matrix.diag ξ)
  map_add' a b := by ext i j; simp [Matrix.diagonal_apply]; split_ifs <;> simp
  map_smul' c a := by ext i j; simp [Matrix.diagonal_apply]
```

**theorem** `TGLExt.IALDRhoStar.eJ_apply` (proof elided · prova elidida)

```lean
theorem eJ_apply (ξ : V) (i j : Fin 2) : eJ ξ i j = if i = j then ξ i j else 0 := …
```

**theorem** `TGLExt.IALDRhoStar.eJ_idem` (proof elided · prova elidida)

```lean
theorem eJ_idem : eJ * eJ = eJ := …
```

**theorem** `TGLExt.IALDRhoStar.eJ_selfadjoint` (proof elided · prova elidida)

> `e` é autoadjunta no produto de Hilbert–Schmidt `⟨ξ, η⟩ = Tr(ξᴴη)`: projeção ORTOGONAL.

```lean
theorem eJ_selfadjoint (ξ η : V) :
    Matrix.trace (ξᴴ * eJ η) = Matrix.trace ((eJ ξ)ᴴ * η) := …
```

**theorem** `TGLExt.IALDRhoStar.centralizer_iff_diag` (proof elided · prova elidida)

> Não tracial ⟹ o centralizador são as diagonais.

```lean
theorem centralizer_iff_diag (hnt : ρ.w 0 ≠ ρ.w 1) (x : V) :
    Centralizer ρ x ↔ (x 0 1 = 0 ∧ x 1 0 = 0) := …
```

**theorem** `TGLExt.IALDRhoStar.eJ_range_is_centralizer_Omega` (proof elided · prova elidida)

> ★★ **`e` É A PROJEÇÃO DE JONES DE `M^ω ⊂ M`**: `eξ = ξ ⟺ ξ ∈ M^ω Ω`.

```lean
theorem eJ_range_is_centralizer_Omega (hnt : ρ.w 0 ≠ ρ.w 1) (ξ : V) :
    eJ ξ = ξ ↔ ∃ x, Centralizer ρ x ∧ ξ = x * Omega ρ := …
```

**theorem** `TGLExt.IALDRhoStar.jonesU_apply` (proof elided · prova elidida)

> O fluxo da IALD na face de Hilbert, aplicado: `U_s ξ = eξ + e^{−rs}(ξ − eξ)`.

```lean
theorem jonesU_apply (r s : ℝ) (ξ : V) :
    jonesU (eJ : Module.End ℂ V) r s ξ = eJ ξ + coeff r s • (ξ - eJ ξ) := …
```

**theorem** `TGLExt.IALDRhoStar.iald_fix_iff` (proof elided · prova elidida)

```lean
theorem iald_fix_iff {r s : ℝ} (hrs : r * s ≠ 0) (ξ : V) :
    jonesU (eJ : Module.End ℂ V) r s ξ = ξ ↔ eJ ξ = ξ := …
```

**theorem** `TGLExt.IALDRhoStar.off_diag_log_ne` (proof elided · prova elidida)

```lean
theorem off_diag_log_ne (hnt : ρ.w 0 ≠ ρ.w 1) :
    Real.log (ρ.w 0) - Real.log (ρ.w 1) ≠ 0 := …
```

**theorem** `TGLExt.IALDRhoStar.abs_log_pos` (proof elided · prova elidida)

```lean
theorem abs_log_pos (hnt : ρ.w 0 ≠ ρ.w 1) (i j : Fin 2) (hij : i ≠ j) :
    0 < |Real.log (ρ.w i) - Real.log (ρ.w j)| := …
```

**theorem** `TGLExt.IALDRhoStar.tgl_fix_iff` (proof elided · prova elidida)

```lean
theorem tgl_fix_iff (hnt : ρ.w 0 ≠ ρ.w 1) {t : ℝ} (ht : 0 < t) (ξ : V) :
    Ttgl ρ t ξ = ξ ↔ eJ ξ = ξ := …
```

**theorem** `TGLExt.IALDRhoStar.kerK_iff` (proof elided · prova elidida)

```lean
theorem kerK_iff (hnt : ρ.w 0 ≠ ρ.w 1) (ξ : V) : Kmod ρ ξ = 0 ↔ eJ ξ = ξ := …
```

**theorem** `TGLExt.IALDRhoStar.the_bridge_fix` (proof elided · prova elidida)

> ★★★ **A PONTE — `Fix(D_IALD) = Fix(D_TGL) = ker K = ran e`.** O que a IALD (que lê o centralizador)
>     deixa parado é exatamente o que o relógio modular da TGL não move.

```lean
theorem the_bridge_fix (hnt : ρ.w 0 ≠ ρ.w 1) {r s t : ℝ} (hrs : r * s ≠ 0) (ht : 0 < t) (ξ : V) :
    (jonesU (eJ : Module.End ℂ V) r s ξ = ξ ↔ Ttgl ρ t ξ = ξ)
    ∧ (Ttgl ρ t ξ = ξ ↔ Kmod ρ ξ = 0)
    ∧ (Kmod ρ ξ = 0 ↔ ∃ x, Centralizer ρ x ∧ ξ = x * Omega ρ) := …
```

**theorem** `TGLExt.IALDRhoStar.the_bridge_attractor` (proof elided · prova elidida)

> ★★★ **ρ*_IALD = ρ*_TGL — OS ATRATORES COINCIDEM.** Entrada a entrada, `U_s ξ → eξ` (s → ∞, r > 0) e
>     `T_t ξ → eξ` (t → ∞): o limite das duas dinâmicas é a MESMA projeção `e`.

```lean
theorem the_bridge_attractor (hnt : ρ.w 0 ≠ ρ.w 1) {r : ℝ} (hr : 0 < r) (ξ : V) (i j : Fin 2) :
    Filter.Tendsto (fun s => jonesU (eJ : Module.End ℂ V) r s ξ i j) Filter.atTop (nhds (eJ ξ i j))
    ∧ Filter.Tendsto (fun t => Ttgl ρ t ξ i j) Filter.atTop (nhds (eJ ξ i j)) := …
```

**def** `TGLExt.IALDRhoStar.E01`

> A unidade fora da diagonal.

```lean
def E01 : V := Matrix.of ![![0, 1], ![0, 0]]
```

**theorem** `TGLExt.IALDRhoStar.control_tracial` (proof elided · prova elidida)

> ✗ **CONTROLE (i) — estado TRACIAL**: com `w₀ = w₁`, `K = 0` e `T_t = id`; a unidade fora da diagonal é
>     fixa pela TGL e NÃO pela IALD da torre diagonal. No tracial a torre diagonal já não é a do centralizador
>     (que é `M` inteiro, `e = 1`, dinâmica parada): a ponte NÃO-TRIVIAL exige o estado que distingue.

```lean
theorem control_tracial (htr : ρ.w 0 = ρ.w 1) {r s t : ℝ} (hrs : r * s ≠ 0) :
    Ttgl ρ t E01 = E01 ∧ ¬ jonesU (eJ : Module.End ℂ V) r s E01 = E01 := …
```

**def** `TGLExt.IALDRhoStar.eScalar`

> A projeção de Jones da inclusão ERRADA `ℂ1 ⊂ M`: `ξ ↦ ⟨Ω,ξ⟩Ω` (`⟨Ω,Ω⟩ = 1`).

```lean
noncomputable def eScalar (ξ : V) : V := (Matrix.trace ((Omega ρ)ᴴ * ξ)) • Omega ρ
```

**theorem** `TGLExt.IALDRhoStar.control_wrong_subalgebra` (proof elided · prova elidida)

> ✗ **CONTROLE (ii) — subálgebra ERRADA**: `diag(1,0) ∈ ker K`, mas a projeção de Jones de `ℂ1 ⊂ M`
>     não o fixa. A ponte escolhe o CENTRALIZADOR.

```lean
theorem control_wrong_subalgebra (hnt : ρ.w 0 ≠ ρ.w 1) :
    Kmod ρ (Matrix.diagonal ![1, 0]) = 0 ∧ eScalar ρ (Matrix.diagonal ![1, 0]) ≠ Matrix.diagonal ![1, 0] := …
```

**theorem** `TGLExt.IALDRhoStar.eJ_on_units` (proof elided · prova elidida)

> O quadro das quatro unidades: `e` fixa `E₀₀, E₁₁` e anula `E₀₁, E₁₀` — posto 2 em dimensão 4 (peso ½).

```lean
theorem eJ_on_units (i j : Fin 2) : eJ (Matrix.of fun a b => if a = i ∧ b = j then (1 : ℂ) else 0)
    = if i = j then (Matrix.of fun a b => if a = i ∧ b = j then (1 : ℂ) else 0) else 0 := …
```

### `TGLExt.LightHelicityWigner` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LightHelicityWigner.lean)

> # O CARACTERE DE WIGNER DA BANCADA (ROTAÇÃO E CONJUGAÇÃO), ELEVADO AO RÓTULO DE HELICIDADE   [TGLExt — v375, pedra da gerência (27/09/2026)]
>
> O operador (27/09/2026): «Não faltam as rotações, o chatgpt construiu tudo». A bancada construiu, na ORDEM 016 (item D1′,
> `ORDEM016.D1prime`, já no kernel canônico em `TGLExt/O16`): a fase do fóton `photonPhase` (o caractere U(1) do pequeno grupo),
> a sua lei de composição `photon_phase_composes`, o COCICLO de Wigner extraído dos coeficientes transversais concretos de uma
> transformação de Lorentz orientada `screen_phase_cocycle`, e a conjugação que inverte o caractere e troca as duas seções de onda
> circulares `conjugation_reverses_character` / `conjugation_exchanges_wave_sections` (a face PCT na polarização).
>
> Esta pedra ELEVA o caractere D1′ ao rótulo inteiro de helicidade do objeto da declaração (`LightNetData.helicity = ±1`): o
> caractere χ_h = (fase)^h compõe como cociclo sob composição de transformações orientadas, a conjugação leva χ_h a χ_{−h} (a troca
> das helicidades), e para h = ±1 o caractere NÃO é trivial — no quarto de volta vale ±i ≠ 1 —, ao passo que o rótulo 0 tem caractere
> trivial. Estatuto (aferidor, 27/09): é função do RÓTULO inteiro — nada aqui toca `H1`, `K`, `B0`, `U1` nem o Fock; a colagem
> global na representação induzida unitária em `H1 = L²(órbita, ℂ²)` é [KNOWN — Wigner 1939 (Ann. Math. 40); Mackey 1952 (Ann.
> Math. 55), enunciado exato a conferir; BGL 2002; J_W = Θ·R(π), Bisognano–Wichmann 1975] — a bancada a marcou MEDIDA; e a distinção
> fóton/escalar sem massa duplicado segue FORA do tipo.
>
> Leitura correta da lacuna da v374 (errata ao lado, gerência): «o tipo não tem rotações nem PCT» NÃO era lacuna de habitação — o
> tipo não exige rotações, e o fóton o habita literalmente; era só que o tipo não CARACTERIZA o fóton. Sem sorry, sem axiom.
> PROVADA ≠ CONFIRMADA.

**def** `TGLExt.LightHelicity.helicityChar`

> o caractere de helicidade h sobre a fase do pequeno grupo: χ_h(a, b) = (a + b i)^h.

```lean
def helicityChar (h : ℤ) (a b : ℝ) : ℂ := photonPhase a b ^ h
```

**theorem** `TGLExt.LightHelicity.helicity_char_composes` (proof elided · prova elidida)

> ★ o caractere compõe (a lei de grupo U(1), elevada à helicidade).

```lean
theorem helicity_char_composes (h : ℤ) (a b c d : ℝ) :
    helicityChar h (a * c - b * d) (a * d + b * c) = helicityChar h a b * helicityChar h c d := …
```

**theorem** `TGLExt.LightHelicity.photon_phase_ne_zero` (proof elided · prova elidida)

> a fase unitária não é zero.

```lean
theorem photon_phase_ne_zero (a b : ℝ) (h : a * a + b * b = 1) : photonPhase a b ≠ 0 := …
```

**theorem** `TGLExt.LightHelicity.helicity_char_conjugation` (proof elided · prova elidida)

> ★★ a conjugação (a face PCT na polarização) leva o caractere de helicidade h ao de helicidade −h.

```lean
theorem helicity_char_conjugation (h : ℤ) (a b : ℝ) (hu : a * a + b * b = 1) :
    star (helicityChar h a b) = helicityChar (-h) a b := …
```

**theorem** `TGLExt.LightHelicity.helicity_screen_cocycle` (proof elided · prova elidida)

> ★★ o COCICLO DE WIGNER na helicidade h: sob composição de transformações de Lorentz orientadas, o caractere de helicidade
>     da fase de tela compõe (a peça D1′ `screen_phase_cocycle`, elevada a h).

```lean
theorem helicity_screen_cocycle (hel : ℤ)
    (g h : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ))
    (x y z : MomentumCoordinates) (hx : x.1 ≠ 0) (hy : y.1 ≠ 0) (hz : z.1 ≠ 0)
    (hp : h (shellMomentum 0 (rapidityChart 0 x)) = shellMomentum 0 (rapidityChart 0 y))
    (gp : g (shellMomentum 0 (rapidityChart 0 y)) = shellMomentum 0 (rapidityChart 0 z))
    (hm : ∀ a b, orbitPairing (h a) (h b) = orbitPairing a b)
    (ho : ScreenOrientationMeasured h x y) :
    screenPhase (g.comp h) x z ^ hel = screenPhase g y z ^ hel * screenPhase h x y ^ hel := …
```

**theorem** `TGLExt.LightHelicity.quarter_turn_phase` (proof elided · prova elidida)

> ★ no quarto de volta a fase é i.

```lean
theorem quarter_turn_phase : photonPhase 0 1 = Complex.I := …
```

**theorem** `TGLExt.LightHelicity.light_helicity_character_nontrivial` (proof elided · prova elidida)

> ★★★ **o rótulo de helicidade da luz tem caractere NÃO trivial** (± i no quarto de volta), ao passo que o rótulo 0 tem
>     caractere trivial — aritmética sobre o rótulo inteiro; a representação em `H1` é [KNOWN], não tocada aqui.

```lean
theorem light_helicity_character_nontrivial (D : TGLExt.QGSolution.LightNetData) :
    helicityChar D.helicity 0 1 ≠ 1 ∧ helicityChar 0 0 1 = 1 := …
```

**theorem** `TGLExt.LightHelicity.light_helicities_exchanged_by_conjugation` (proof elided · prova elidida)

> ★★ as duas helicidades da luz são trocadas pela conjugação (PCT na polarização): χ_{+1} ↦ χ_{−1}.

```lean
theorem light_helicities_exchanged_by_conjugation (a b : ℝ) (hu : a * a + b * b = 1) :
    star (helicityChar 1 a b) = helicityChar (-1) a b := …
```

### `TGLExt.LightOneParticleByTerm` · v375 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LightOneParticleByTerm.lean)

> # A LUZ DE UMA PARTÍCULA, POR TERMO — os campos que o kernel já sustenta
>   [TGLExt — v374, pedra da gerência (27/09/2026); ORDEM 017 executada pela gerência, fase F1]
>
> Ordem do operador (27/09/2026, verbatim): «Você disse que falta uma coisa só, portanto, vc é o mais qualificado a quitar,
> ou seja, executar a ordem 17 […] execute vc mesmo. E deixe o chatgpt com a finalização do ringdown».
>
> A ORDEM 017 pede habitar POR TERMO `LightOneParticle`, `FockCertificate` e `MaxwellCertificate`. Esta pedra paga, por
> termo, DOIS campos de `LightOneParticle` que eram [KNOWN — não formalizado]:
>
> * `U1_continuous` — a continuidade FORTE das translações de uma partícula (`light_translations_strongly_continuous`);
> * `null_no_eigen` — as translações NULAS não têm autovetor (`light_null_translations_no_eigen`): o conjunto de nível da
>   energia nula tem medida zero na órbita (Fubini), e um autovetor forçaria o suporte de f nele.
>
> Prova: ⟪f, U(c)f⟫ é a integral da fase e^{i c·p} contra a medida FINITA ‖f‖² dμ (lema da bancada
> `stateDensity_integral_multiplier`), logo é contínua em c por convergência dominada; ‖U(a)f − U(b)f‖ = ‖U(a−b)f − f‖ pela
> isometria; e ‖U(c)f − f‖² = 2‖f‖² − 2 Re⟪f, U(c)f⟫ → 0.
>
> Estatuto: PAGO por termo, sobre o H1 = L²(órbita sem massa, ℂ²) e as translações da bancada (O16). Os outros campos de
> `LightOneParticle` (a rede K(O) com localidade, `K_translate`, `K_boost`) e os dois outros certificados seguem citados.
> Sem sorry, sem axiom. Nada move o gate. PROVADA ≠ CONFIRMADA.

**theorem** `TGLExt.LightByTerm.orbitalPhase_continuous_in_translation` (proof elided · prova elidida)

> a fase orbital é contínua no PARÂMETRO de translação, para cada ponto da órbita.

```lean
theorem orbitalPhase_continuous_in_translation (m : ℝ) (y : MomentumCoordinates) :
    Continuous (fun a : Fin 4 → ℝ => orbitalPhase m a y) := …
```

**theorem** `TGLExt.LightByTerm.orbitalTranslation_inner_continuous` (proof elided · prova elidida)

> ⟪f, U(c)f⟫ é contínua em c: integral da fase contra a medida finita ‖f‖² dμ, por convergência dominada.

```lean
theorem orbitalTranslation_inner_continuous (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    Continuous (fun c : Fin 4 → ℝ => ⟪f, orbitalTranslation m c f⟫_ℂ) := …
```

**theorem** `TGLExt.LightByTerm.orbitalTranslation_sub_norm` (proof elided · prova elidida)

> a diferença de duas translações reduz-se à origem, pela isometria.

```lean
theorem orbitalTranslation_sub_norm (m : ℝ) (a b : Fin 4 → ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    ‖orbitalTranslation m a f - orbitalTranslation m b f‖ = ‖orbitalTranslation m (a - b) f - f‖ := …
```

**theorem** `TGLExt.LightByTerm.orbitalTranslation_sub_self_sq` (proof elided · prova elidida)

> ‖U(c)f − f‖² = 2‖f‖² − 2 Re⟪f, U(c)f⟫.

```lean
theorem orbitalTranslation_sub_self_sq (m : ℝ) (c : Fin 4 → ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    ‖orbitalTranslation m c f - f‖ ^ 2 = 2 * ‖f‖ ^ 2 - 2 * (⟪f, orbitalTranslation m c f⟫_ℂ).re := …
```

**theorem** `TGLExt.LightByTerm.orbitalTranslation_strongly_continuous` (proof elided · prova elidida)

> ★★ **`U1_continuous`, POR TERMO**: as translações de uma partícula são FORTEMENTE contínuas.

```lean
theorem orbitalTranslation_strongly_continuous (m : ℝ) (f : Lp E 2 (orbitalMeasure m)) :
    Continuous (fun a : Fin 4 → ℝ => orbitalTranslation m a f) := …
```

**theorem** `TGLExt.LightByTerm.light_translations_strongly_continuous` (proof elided · prova elidida)

> ★★★ o campo `U1_continuous` de `LightOneParticle`, na forma EXATA do certificado, POR TERMO.

```lean
theorem light_translations_strongly_continuous :
    ∀ f : TGLExt.ImportedSQ.H1, Continuous (fun a : Fin 4 → ℝ => TGLExt.ImportedSQ.U1 a f) := …
```

**def** `TGLExt.LightByTerm.nullEnergy`

> s(y) = E − p₁, a energia na direção nula n = (1,1,0,0).

```lean
def nullEnergy (y : MomentumCoordinates) : ℝ := energy (transverseMass 0 y.1) y.2 - y.2
```

**theorem** `TGLExt.LightByTerm.nullEnergy_continuous` (proof elided · prova elidida)

```lean
theorem nullEnergy_continuous : Continuous nullEnergy := …
```

**theorem** `TGLExt.LightByTerm.pairing_nullDir` (proof elided · prova elidida)

> o emparelhamento de Minkowski com l·n na órbita é l · s(y).

```lean
theorem pairing_nullDir (l : ℝ) (y : MomentumCoordinates) :
    orbitPairing (l • TGLExt.ContratoQGv31.nullDir) (shellMomentum 0 y) = l * nullEnergy y := …
```

**theorem** `TGLExt.LightByTerm.nullEnergy_slice_injective` (proof elided · prova elidida)

> a fatia é injetiva: para r > 0, √(r² + p²) − p determina p (r² = s² + 2 s p, com s > 0).

```lean
theorem nullEnergy_slice_injective {r : ℝ} (hr : 0 < r) {a b s : ℝ}
    (ha : energy r a - a = s) (hb : energy r b - b = s) : a = b := …
```

**theorem** `TGLExt.LightByTerm.nullEnergy_level_null` (proof elided · prova elidida)

> ★★ cada conjunto de nível de s tem medida orbital NULA (Fubini: fatias com no máximo um ponto, para q ≠ 0).

```lean
theorem nullEnergy_level_null (s0 : ℝ) : orbitalMeasure 0 {y | nullEnergy y = s0} = 0 := …
```

**theorem** `TGLExt.LightByTerm.eq_zero_of_phase_rat` (proof elided · prova elidida)

> se e^{i q d} = 1 para todo q racional, então d = 0.

```lean
theorem eq_zero_of_phase_rat (d : ℝ) (h : ∀ q : ℚ, phase ((q : ℝ) * d) = 1) : d = 0 := …
```

**theorem** `TGLExt.LightByTerm.light_null_translations_no_eigen` (proof elided · prova elidida)

> ★★★ o campo `null_no_eigen` de `LightOneParticle`, na forma EXATA do certificado, POR TERMO.

```lean
theorem light_null_translations_no_eigen :
    ∀ f : TGLExt.ImportedSQ.H1, (∀ l : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧
      TGLExt.ImportedSQ.U1 (l • TGLExt.ContratoQGv31.nullDir) f = c • f) → f = 0 := …
```

### `TGLExt.MaxwellLiteratureBridge` · v375 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MaxwellLiteratureBridge.lean)

> # A PONTE DO TENSOR DE MAXWELL: o objeto da LITERATURA habita o certificado — no domínio, literalmente   [TGLExt — v375, pedra da gerência (27/09/2026)]
>
> O livro-razão da v374 marcou `MaxwellWickExpectationLocalMeasured` como CITED_NONSTANDARD_TYPE: o certificado
> `MaxwellCertificate` pede um tensor TOTAL (`StressTensorDataLocalV32.T : C.F → …`, para TODO ψ), e a literatura dá
> ⟨ψ, :T_ab(x): ψ⟩ como FORMA QUADRÁTICA só num domínio invariante de estados suaves de finitas partículas
> [KNOWN — Wightman–Gårding 1964 (Ark. Fys. 28): produtos de Wick de campos livres como formas quadráticas no domínio de finitas
> partículas, invariante sob Poincaré; a seção exata de Reed–Simon II e o enunciado para Maxwell: a conferir].
>
> Esta pedra tipa o objeto da literatura COMO ELE É (`MaxwellQuadraticForm`: todos os campos quantificados SÓ sobre o
> domínio) e constrói POR TERMO o tensor total do certificado pela EXTENSÃO POR ZERO fora do domínio. Dentro do domínio o
> tensor do certificado É a forma da literatura, literalmente (`toStress_on_dom`, por `if_pos`); fora dele é extensão por zero
> SEM conteúdo físico. Nenhuma prova do caminho da declaração o consome fora do domínio (aferição de 27/09, pelo fecho em Lean:
> `Regular` exige ψ ∈ Dom); os teoremas genéricos do contrato que valem para todo ψ valem trivialmente fora de Dom. A lacuna
> «T total, não forma quadrática» vira FIAÇÃO provada no domínio.
>
> Estatuto: a forma da literatura é CITADA (campo de estrutura com fonte); a ponte é POR TERMO. Sem sorry, sem axiom.
> PROVADA ≠ CONFIRMADA.

**structure** `TGLExt.MaxwellBridge.MaxwellQuadraticForm`

> **o objeto da LITERATURA**: ⟨ψ, :T_ab(x): ψ⟩ do campo de Maxwell livre como forma quadrática SÓ no domínio nomeado,
>     invariante sob translações e boosts, com o vácuo [KNOWN — Wightman–Gårding 1964; a seção de Reed–Simon II e o enunciado para Maxwell: a conferir]. Nenhum campo
>     fala de ψ fora do domínio.

```lean
structure MaxwellQuadraticForm where
  Dom : Set C.F
  Dom_vac : C.Ω ∈ Dom
  Dom_translate : ∀ (b : Fin 4 → ℝ) (ψ : C.F), C.Γ (U1 b) ψ ∈ Dom ↔ ψ ∈ Dom
  Dom_boost : ∀ (s : ℝ) (ψ : C.F), C.Γ (B0 s) ψ ∈ Dom ↔ ψ ∈ Dom
  Q : C.F → (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
  Q_vac : ∀ x : Fin 4 → ℝ, Q C.Ω x = 0
  Q_covariant : ∀ (a : Fin 4 → ℝ) (ψ : C.F) (x : Fin 4 → ℝ), ψ ∈ Dom → Q (C.Γ (U1 a) ψ) x = Q ψ (x - a)
  Q_symmetric : ∀ (ψ : C.F) (x : Fin 4 → ℝ), ψ ∈ Dom → (Q ψ x).transpose = Q ψ x
  Q_test_integrable : ∀ (ψ : C.F), ψ ∈ Dom → ∀ (ν μ : Fin 4) (f : (Fin 4 → ℝ) → ℝ),
    ContDiff ℝ (⊤ : ℕ∞) f → HasCompactSupport f →
    Integrable (fun x => metricSignV32 μ * Q ψ x μ ν * testDerivativeV32 f μ x)
  Q_conserved : ∀ (ψ : C.F), ψ ∈ Dom → ∀ (ν : Fin 4) (f : (Fin 4 → ℝ) → ℝ),
    ContDiff ℝ (⊤ : ℕ∞) f → HasCompactSupport f →
    (∑ μ : Fin 4, ∫ x : Fin 4 → ℝ, metricSignV32 μ * Q ψ x μ ν * testDerivativeV32 f μ x) = 0
  Q_boost_covariant : ∀ (s : ℝ) (ψ : C.F) (x : Fin 4 → ℝ), ψ ∈ Dom →
    Q (C.Γ (B0 s) ψ) x = (TGLExt.boostMat (-s)).transpose * Q ψ (wedgeBoostMap (-s) x) * TGLExt.boostMat (-s)
```

**def** `TGLExt.MaxwellBridge.extendByZero`

> a EXTENSÃO POR ZERO: a forma da literatura dentro do domínio, zero fora.

```lean
def extendByZero (Q : MaxwellQuadraticForm C) : C.F → (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ :=
  fun ψ x => if ψ ∈ Q.Dom then Q.Q ψ x else 0
```

**theorem** `TGLExt.MaxwellBridge.extendByZero_on_dom` (proof elided · prova elidida)

```lean
theorem extendByZero_on_dom (Q : MaxwellQuadraticForm C) {ψ : C.F} (h : ψ ∈ Q.Dom) (x : Fin 4 → ℝ) :
    extendByZero Q ψ x = Q.Q ψ x := …
```

**theorem** `TGLExt.MaxwellBridge.extendByZero_off_dom` (proof elided · prova elidida)

```lean
theorem extendByZero_off_dom (Q : MaxwellQuadraticForm C) {ψ : C.F} (h : ψ ∉ Q.Dom) (x : Fin 4 → ℝ) :
    extendByZero Q ψ x = 0 := …
```

**def** `TGLExt.MaxwellBridge.toStress`

> ★★ o tensor TOTAL do certificado, construído POR TERMO a partir da forma da literatura.

```lean
def toStress (Q : MaxwellQuadraticForm C) : StressTensorDataLocalV32 (lightNet C) (lightBoost C) where …
```

**theorem** `TGLExt.MaxwellBridge.toStress_on_dom` (proof elided · prova elidida)

> ★★ dentro do domínio, o tensor do certificado É a forma da literatura (nada inventado).

```lean
theorem toStress_on_dom (Q : MaxwellQuadraticForm C) {ψ : C.F} (h : ψ ∈ Q.Dom) :
    (toStress Q).T ψ = Q.Q ψ := …
```

**theorem** `TGLExt.MaxwellBridge.toStress_off_dom` (proof elided · prova elidida)

> ★ fora do domínio o tensor é zero (sem conteúdo físico) — nenhuma prova do caminho o consome ali (`Regular` exige ψ ∈ Dom).

```lean
theorem toStress_off_dom (Q : MaxwellQuadraticForm C) {ψ : C.F} (h : ψ ∉ Q.Dom) :
    (toStress Q).T ψ = 0 := …
```

**theorem** `TGLExt.MaxwellBridge.regular_in_dom` (proof elided · prova elidida)

```lean
theorem regular_in_dom (Q : MaxwellQuadraticForm C) {ψ : C.F}
    (h : Regular Q.Dom (toStress Q).toStressTensorData ψ) : ψ ∈ Q.Dom := …
```

**def** `TGLExt.MaxwellBridge.toCertificate`

> ★★★ **o certificado de Maxwell a partir do objeto da LITERATURA**: o domínio e a forma são os citados; o tensor
>     total é a extensão por zero (por termo); os dois fatos de estado seguem CITADOS [CTT 2017/Wall 2011 — física;
>     Longo 2019], quantificados só sobre estados regulares (logo DENTRO do domínio).

```lean
def toCertificate (Q : MaxwellQuadraticForm C)
    (charge_link : ∀ ψ, Regular Q.Dom (toStress Q).toStressTensorData ψ → ∀ k : ℝ,
      HasModularEnergy (lightDelta C) ψ k → k = 2 * Real.pi * nullPlaneCharge (toStress Q).toStressTensorData ψ)
    (nontrivial : ∃ ψ, Regular Q.Dom (toStress Q).toStressTensorData ψ ∧
      ∃ k : ℝ, HasModularEnergy (lightDelta C) ψ k ∧ k ≠ 0) : MaxwellCertificate C where
  Dom := Q.Dom
  Dom_vac := Q.Dom_vac
  Dom_translate := fun b ψ h => (Q.Dom_translate b ψ).mpr h
  T := toStress Q
  charge_link := charge_link
  nontrivial := nontrivial
```

**theorem** `TGLExt.MaxwellBridge.toCertificate_is_the_literature` (proof elided · prova elidida)

> ★★ o certificado construído não inventa: o domínio é o citado e, nele, o tensor é a forma citada.

```lean
theorem toCertificate_is_the_literature (Q : MaxwellQuadraticForm C) (cl) (nt) :
    (toCertificate Q cl nt).Dom = Q.Dom ∧
      ∀ ψ ∈ (toCertificate Q cl nt).Dom, (toCertificate Q cl nt).T.T ψ = Q.Q ψ := …
```

### `TGLExt.NotIsEmptyWitness` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NotIsEmptyWitness.lean)

> # O HABITANTE REFUTA A VACUIDADE: `¬ IsEmpty` das duas testemunhas  [TGLExt — v370, pedra da gerência]
>
> As notas do um.py de época v23 (o `zero_abs_note` do ledger, o `not_claimed` de
> `prove_interface_is_light` e a linha `0_abs` do markdown) diziam que
> `IsEmpty(TGLSpecificAQFTWitness)` / `IsEmpty(FullTGLWitness)` "jamais foi demonstrado nem refutado".
> Desde a v135 (`TGLExt.theSpecificAQFTWitness`, WedgeNet.lean) e desde a v354
> (`TGLV354.TraceCompletion.regularFullWitness`, V354RegularLegacyWitness.lean, escopo regular) os
> dois tipos estão HABITADOS, e um habitante refuta `IsEmpty` em uma linha.
>
> O que esta pedra NÃO faz: não afirma 0_abs; não constrói o representante CANÔNICO
> (`canonicalFullTGLWitness` segue [OPEN], errata v367); não move gate. `zero_abs_proved` continua
> False porque a proposição do ledger (IsEmpty do tipo habitado) é FALSA.
>
> HOMÔNIMO, dito: o 0_abs da caixa vazia (a terceira lei: `absolute_zero_unreachable_in_finite_time`,
> ForbiddenBoundary.lean; `finite_reaching_protocol_exists = False` em `prove_absolute_zero_empty_box`)
> é OUTRA proposição, e esta pedra não fala dela.
>
> Origem: `W6_NotIsEmptyWitness.lean` (frente W6, sha16 203de9da849451e4), compilado isolado com
> `lake env lean` a partir da pasta do kernel, os três no trio; recompilado pelo cético W6. A
> transposição muda só o namespace (`W6Patches` → `TGLExt.NotIsEmptyWitness`) e este docstring.

**theorem** `TGLExt.NotIsEmptyWitness.not_isEmpty_TGLSpecificAQFTWitness` (proof elided · prova elidida)

> `IsEmpty TGLSpecificAQFTWitness` é FALSO: o tipo tem habitante (v135).

```lean
theorem not_isEmpty_TGLSpecificAQFTWitness : ¬ IsEmpty TGLSpecificAQFTWitness := …
```

**theorem** `TGLExt.NotIsEmptyWitness.not_isEmpty_FullTGLWitness` (proof elided · prova elidida)

> `IsEmpty FullTGLWitness` é FALSO no escopo regular (v354): `regularFullWitness` é um TERMO
>     do Σ-tipo, não um `Nonempty` nem uma bandeira.

```lean
theorem not_isEmpty_FullTGLWitness : ¬ IsEmpty FullTGLWitness := …
```

**theorem** `TGLExt.NotIsEmptyWitness.nonempty_TGLSpecificAQFTWitness` (proof elided · prova elidida)

> a mesma coisa lida pelo lado positivo.

```lean
theorem nonempty_TGLSpecificAQFTWitness : Nonempty TGLSpecificAQFTWitness := …
```

### `TGLExt.O16` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16.lean)

### `TGLExt.O16.AnalyticBoundaryControl_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/AnalyticBoundaryControl_v2.lean)

> Shared analytic control for A-1.b3/b4; no physical witness is assumed here.

**theorem** `ChatgptAudit.AnalyticBoundary.vertical_zero_of_zero_edge` (proof elided · prova elidida)

```lean
theorem vertical_zero_of_zero_edge {f : ℂ → ℂ} {b : ℝ} (hb : 0 < b)
    (hd : DiffContOnCl ℂ f (verticalStrip 0 b))
    (hbound : ∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.re → z.re ≤ b → ‖f z‖ ≤ M)
    (hedge : ∀ z : ℂ, z.re = 0 → f z = 0)
    {z : ℂ} (hz0 : 0 ≤ z.re) (hzb : z.re < b) : f z = 0 := …
```

**theorem** `ChatgptAudit.AnalyticBoundary.horizontal_zero_of_zero_edge` (proof elided · prova elidida)

```lean
theorem horizontal_zero_of_zero_edge {f : ℂ → ℂ} {b : ℝ} (hb : 0 < b)
    (hd : DiffContOnCl ℂ f {z : ℂ | 0 < z.im ∧ z.im < b})
    (hbound : ∃ M : ℝ, ∀ z : ℂ, 0 ≤ z.im → z.im ≤ b → ‖f z‖ ≤ M)
    (hedge : ∀ z : ℂ, z.im = 0 → f z = 0)
    {z : ℂ} (hz0 : 0 ≤ z.im) (hzb : z.im < b) : f z = 0 := …
```

### `TGLExt.O16.AxiomasContorno` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/AxiomasContorno.lean)

### `TGLExt.O16.BilateralFirstOrderReuse` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/BilateralFirstOrderReuse.lean)

**theorem** `ChatgptAudit.FirstOrderReuse016.Δit_vac` (proof elided · prova elidida)

```lean
theorem Δit_vac (C : ContratoH2 W R N) (t : ℝ) : C.Δit t W.vac = W.vac := …
```

**theorem** `ChatgptAudit.FirstOrderReuse016.inner_vac_Δit` (proof elided · prova elidida)

```lean
theorem inner_vac_Δit (C : ContratoH2 W R N) (t : ℝ) (φ : W.H) :
    ⟪W.vac, C.Δit t φ⟫_ℂ = ⟪W.vac, φ⟫_ℂ := …
```

**theorem** `ChatgptAudit.FirstOrderReuse016.bilateral_no_first_order` (proof elided · prova elidida)

```lean
theorem bilateral_no_first_order (C : ContratoH2 W R N) {φ : W.H} {k : ℝ}
    (hk : HasModularEnergy C.Δit φ k) (ε : ℝ) :
    HasModularEnergy C.Δit (W.vac + (ε : ℂ) • φ) (ε ^ 2 * k) := …
```

### `TGLExt.O16.BoostHomonymBridge` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/BoostHomonymBridge.lean)

> # BoostHomonymBridge — a ponte do homônimo boost4 / boostMat, SEM depender do ANEXO A
>   (cético final W5_final, 23/09/2026; scratchpad; separado de W5JetBridge para poder entrar no kernel
>   independentemente da v3 do contrato). Conteúdo idêntico às duas primeiras declarações de
>   W5JetBridge.lean (d906682a50bb262a). [DERIVED]. β não aparece. Sem sorry, sem axiom.
>   ⚠ Homônimos NÃO ligados aqui: `TGLExt.boostMatrix` (ApproximateBoostFlow.lean:49 — plano x⁰–x³,
>   parte ímpar = −sinh) e `boost` 2×2 (BisognanoWichmann.lean:55).

**theorem** `W5Final.boost4_eq_boostMat` (proof elided · prova elidida)

> [DERIVED] as duas matrizes de boost do kernel coincidem entrada a entrada.

```lean
theorem boost4_eq_boostMat (s : ℝ) : ChatgptAudit.boost4 s = TGLExt.boostMat s := …
```

**theorem** `W5Final.no_injective_isometric_boostMat_intertwiner` (proof elided · prova elidida)

> [DERIVED] a parede 2 reescrita com `boostMat`.

```lean
theorem no_injective_isometric_boostMat_intertwiner {H : Type*}
    [NormedAddCommGroup H] [NormedSpace ℝ H] (U : H →ₗᵢ[ℝ] H)
    (F : (Fin 4 → ℝ) →ₗ[ℝ] H) (hF : Function.Injective F) {s : ℝ}
    (hintertwine : ∀ v, U (F v) = F ((TGLExt.boostMat s).mulVec v)) : s = 0 := …
```

### `TGLExt.O16.BoostRepresentationBridges` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/BoostRepresentationBridges.lean)

> A-2.1.2--4. Bridges between the actual imported declarations.
> No new definition is substituted for a pre-existing boost.
> The 0--3 boost has an inverse rapidity and a coordinate permutation.
> Equality of entries of the 2x2 block does not identify all metric conventions.

**def** `ChatgptAudit.BoostBridges016.swap13`

```lean
def swap13 : Matrix (Fin 4) (Fin 4) ℝ :=
  !![1,0,0,0; 0,0,0,1; 0,0,1,0; 0,1,0,0]
```

**theorem** `ChatgptAudit.BoostBridges016.swap13_involutive` (proof elided · prova elidida)

```lean
theorem swap13_involutive : swap13 * swap13 = 1 := …
```

**theorem** `ChatgptAudit.BoostBridges016.even_is_cosh` (proof elided · prova elidida)

```lean
theorem even_is_cosh (rate s : ℝ) : boostEven rate s = Real.cosh (-(rate*s)) := …
```

**theorem** `ChatgptAudit.BoostBridges016.odd_is_sinh` (proof elided · prova elidida)

```lean
theorem odd_is_sinh (rate s : ℝ) : boostOdd rate s = Real.sinh (-(rate*s)) := …
```

**theorem** `ChatgptAudit.BoostBridges016.boostMatrix_eq_conjugated_boostMat` (proof elided · prova elidida)

```lean
theorem boostMatrix_eq_conjugated_boostMat (rate s : ℝ) :
    boostMatrix rate s = swap13 * boostMat (-(rate*s)) * swap13 := …
```

**theorem** `ChatgptAudit.BoostBridges016.boost_is_first_block` (proof elided · prova elidida)

```lean
theorem boost_is_first_block (s : ℝ) (i j : Fin 2) :
    boost s i j = boostMat s (Fin.castLE (by decide : 2 ≤ 4) i)
      (Fin.castLE (by decide : 2 ≤ 4) j) := …
```

**theorem** `ChatgptAudit.BoostBridges016.boost4_group` (proof elided · prova elidida)

```lean
theorem boost4_group (s t : ℝ) : boost4 (s+t) = boost4 s * boost4 t := …
```

**theorem** `ChatgptAudit.BoostBridges016.boost4_identity` (proof elided · prova elidida)

```lean
theorem boost4_identity : boost4 0 = 1 := …
```

### `TGLExt.O16.BoostScreenPolarizations_v2` · v375 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/BoostScreenPolarizations_v2.lean)

**def** `ChatgptAudit.WignerRapidityMeasure016.complexWedgeBoost`

```lean
def complexWedgeBoost (s : ℝ) (v : Fin 4 → ℂ) : Fin 4 → ℂ :=
  (boostMat s).map (fun x : ℝ => (x : ℂ)) *ᵥ v
```

**def** `ChatgptAudit.WignerRapidityMeasure016.circularScreen`

> Two conjugate circular screen vectors, without assuming an induced representation.

```lean
def circularScreen (h : ℝ) (y : MomentumCoordinates) : Fin 4 → ℂ :=
  fun i => (screenOne y i : ℂ) + (h : ℂ) * I * (screenTwo y i : ℂ)
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.complex_boost_of_real` (proof elided · prova elidida)

```lean
theorem complex_boost_of_real (s : ℝ) (v : Fin 4 → ℝ) :
    complexWedgeBoost s (fun i => (v i : ℂ)) = fun i => (wedgeBoostMap s v i : ℂ) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.complex_boost_circular` (proof elided · prova elidida)

```lean
theorem complex_boost_circular (s h : ℝ) (y : MomentumCoordinates) :
    complexWedgeBoost s (circularScreen h y) = circularScreen h (coordinateShift s y) := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.circularScreen_conjugate` (proof elided · prova elidida)

```lean
theorem circularScreen_conjugate (h : ℝ) (y : MomentumCoordinates) :
    (fun i => star (circularScreen h y i)) = circularScreen (-h) y := …
```

**theorem** `ChatgptAudit.WignerRapidityMeasure016.circularScreen_plus_ne_minus` (proof elided · prova elidida)

> The two circular vectors are distinct on the regular chart.

```lean
theorem circularScreen_plus_ne_minus (y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    circularScreen 1 y ≠ circularScreen (-1) y := …
```

### `TGLExt.O16.BoundedTransformCore_v2` · v375 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/BoundedTransformCore_v2.lean)

**def** `ChatgptAudit.BoundedTransform016.graphRoot`

```lean
def graphRoot (D : H →L[ℂ] H) : H →L[ℂ] H := CFC.sqrt (1 + star D * D)
```

**def** `ChatgptAudit.BoundedTransform016.graphInverseRoot`

```lean
def graphInverseRoot (D : H →L[ℂ] H) : H →L[ℂ] H := Ring.inverse (graphRoot D)
```

**def** `ChatgptAudit.BoundedTransform016.boundedTransform`

```lean
def boundedTransform (D : H →L[ℂ] H) : H →L[ℂ] H := D * graphInverseRoot D
```

**theorem** `ChatgptAudit.BoundedTransform016.graphPositive` (proof elided · prova elidida)

```lean
theorem graphPositive (D : H →L[ℂ] H) : IsStrictlyPositive (1 + star D * D) := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphRoot_unit` (proof elided · prova elidida)

```lean
theorem graphRoot_unit (D : H →L[ℂ] H) : IsUnit (graphRoot D) := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphRoot_square` (proof elided · prova elidida)

```lean
theorem graphRoot_square (D : H →L[ℂ] H) :
    graphRoot D * graphRoot D = 1 + star D * D := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphRoot_selfadjoint` (proof elided · prova elidida)

```lean
theorem graphRoot_selfadjoint (D : H →L[ℂ] H) : star (graphRoot D) = graphRoot D := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphRoot_inverse_right` (proof elided · prova elidida)

```lean
theorem graphRoot_inverse_right (D : H →L[ℂ] H) :
    graphRoot D * graphInverseRoot D = 1 := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphRoot_inverse_left` (proof elided · prova elidida)

```lean
theorem graphRoot_inverse_left (D : H →L[ℂ] H) :
    graphInverseRoot D * graphRoot D = 1 := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphRoot_norm_sq` (proof elided · prova elidida)

```lean
theorem graphRoot_norm_sq (D : H →L[ℂ] H) (x : H) :
    ‖graphRoot D x‖^2 = ‖x‖^2 + ‖D x‖^2 := …
```

**theorem** `ChatgptAudit.BoundedTransform016.transform_energy_identity` (proof elided · prova elidida)

```lean
theorem transform_energy_identity (D : H →L[ℂ] H) (x : H) :
    ‖x‖^2 = ‖graphInverseRoot D x‖^2 + ‖boundedTransform D x‖^2 := …
```

### `TGLExt.O16.BoundedTransformFinite_v2` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/BoundedTransformFinite_v2.lean)

**theorem** `ChatgptAudit.BoundedTransform016.graphInverseRoot_eq_rpow` (proof elided · prova elidida)

```lean
theorem graphInverseRoot_eq_rpow (D : H →L[ℂ] H) :
    graphInverseRoot D = CFC.rpow (1 + star D*D) (-1/2) := …
```

**theorem** `ChatgptAudit.BoundedTransform016.boundedTransform_formula` (proof elided · prova elidida)

```lean
theorem boundedTransform_formula (D : H →L[ℂ] H) :
    boundedTransform D = D * CFC.rpow (1 + star D*D) (-1/2) := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphRoot_preserves_kernel_orthogonal` (proof elided · prova elidida)

```lean
theorem graphRoot_preserves_kernel_orthogonal (D : H →L[ℂ] H) (x : H)
    (hx : x ∈ D.kerᗮ) : graphRoot D x ∈ D.kerᗮ := …
```

**theorem** `ChatgptAudit.BoundedTransform016.gap_attainment_transports` (proof elided · prova elidida)

```lean
theorem gap_attainment_transports (D : H →L[ℂ] H) (γ : ℝ) (hγ : 0 ≤ γ)
    (x : H) (hx : ‖D x‖ = γ*‖x‖) :
    ‖boundedTransform D (graphRoot D x)‖ =
      (γ/Real.sqrt (1+γ^2))*‖graphRoot D x‖ := …
```

**def** `ChatgptAudit.BoundedTransform016.finiteTransform`

> The bounded transform represented as an actual finite matrix via the canonical star equivalence.

```lean
def finiteTransform (D : Matrix n n ℂ) : Matrix n n ℂ :=
  (Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)).symm (boundedTransform ((Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) D))
```

**theorem** `ChatgptAudit.BoundedTransform016.finiteTransform_operator` (proof elided · prova elidida)

```lean
theorem finiteTransform_operator (D : Matrix n n ℂ) :
    (Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) (finiteTransform D) =
      (Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) D *
        CFC.rpow (1 + star ((Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) D)*(Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) D) (-1/2) := …
```

**theorem** `ChatgptAudit.BoundedTransform016.finiteTransform_kernel` (proof elided · prova elidida)

```lean
theorem finiteTransform_kernel (D : Matrix n n ℂ) :
    ((Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) (finiteTransform D)).ker = ((Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) D).ker := …
```

**theorem** `ChatgptAudit.BoundedTransform016.finiteTransform_gap` (proof elided · prova elidida)

```lean
theorem finiteTransform_gap (D : Matrix n n ℂ) (γ : ℝ) (hγ : 0 ≤ γ)
    (hgap : ∀ x ∈ ((Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) D).kerᗮ, γ*‖x‖ ≤ ‖(Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) D x‖) :
    ∀ x ∈ ((Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) (finiteTransform D)).kerᗮ,
      (γ/Real.sqrt (1+γ^2))*‖x‖ ≤ ‖(Matrix.toEuclideanCLM (n := n) (𝕜 := ℂ)) (finiteTransform D) x‖ := …
```

### `TGLExt.O16.BoundedTransformGap` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/BoundedTransformGap.lean)

**theorem** `ChatgptAudit.BoundedTransform016.boundedTransform_contraction` (proof elided · prova elidida)

```lean
theorem boundedTransform_contraction (D : H →L[ℂ] H) (x : H) :
    ‖boundedTransform D x‖ ≤ ‖x‖ := …
```

**theorem** `ChatgptAudit.BoundedTransform016.boundedTransform_gap` (proof elided · prova elidida)

```lean
theorem boundedTransform_gap (D : H →L[ℂ] H) (γ : ℝ) (hγ : 0 ≤ γ)
    (hgap : ∀ x ∈ D.kerᗮ, γ * ‖x‖ ≤ ‖D x‖) :
    ∀ x ∈ (boundedTransform D).kerᗮ,
      (γ / Real.sqrt (1+γ^2)) * ‖x‖ ≤ ‖boundedTransform D x‖ := …
```

**theorem** `ChatgptAudit.BoundedTransform016.boundedTransform_graphRoot` (proof elided · prova elidida)

```lean
theorem boundedTransform_graphRoot (D : H →L[ℂ] H) (x : H) :
    boundedTransform D (graphRoot D x) = D x := …
```

### `TGLExt.O16.BoundedTransformKernel` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/BoundedTransformKernel.lean)

**theorem** `ChatgptAudit.BoundedTransform016.unit_apply_eq_zero` (proof elided · prova elidida)

```lean
theorem unit_apply_eq_zero (T : H →L[ℂ] H) (hT : IsUnit T) (x : H)
    (hx : T x = 0) : x = 0 := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphRoot_fixes_kernel` (proof elided · prova elidida)

```lean
theorem graphRoot_fixes_kernel (D : H →L[ℂ] H) (x : H) (hx : D x = 0) :
    graphRoot D x = x := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphInverseRoot_fixes_kernel` (proof elided · prova elidida)

```lean
theorem graphInverseRoot_fixes_kernel (D : H →L[ℂ] H) (x : H) (hx : D x = 0) :
    graphInverseRoot D x = x := …
```

**theorem** `ChatgptAudit.BoundedTransform016.boundedTransform_zero_iff` (proof elided · prova elidida)

```lean
theorem boundedTransform_zero_iff (D : H →L[ℂ] H) (x : H) :
    boundedTransform D x = 0 ↔ D x = 0 := …
```

**theorem** `ChatgptAudit.BoundedTransform016.boundedTransform_kernel` (proof elided · prova elidida)

```lean
theorem boundedTransform_kernel (D : H →L[ℂ] H) : (boundedTransform D).ker = D.ker := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphInverseRoot_selfadjoint` (proof elided · prova elidida)

```lean
theorem graphInverseRoot_selfadjoint (D : H →L[ℂ] H) :
    star (graphInverseRoot D) = graphInverseRoot D := …
```

**theorem** `ChatgptAudit.BoundedTransform016.graphInverseRoot_preserves_kernel_orthogonal` (proof elided · prova elidida)

```lean
theorem graphInverseRoot_preserves_kernel_orthogonal (D : H →L[ℂ] H) (x : H)
    (hx : x ∈ D.kerᗮ) : graphInverseRoot D x ∈ D.kerᗮ := …
```

### `TGLExt.O16.CanonicalResponseCovarianceAudit` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/CanonicalResponseCovarianceAudit.lean)

### `TGLExt.O16.ClosedIndexChecks_v2` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ClosedIndexChecks_v2.lean)

**def** `ChatgptAudit.GateProposal016.conditionalH2`

```lean
def conditionalH2 (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) (h : ContratoH2 W R N) : ContratoH2 W R N := h
```

**def** `ChatgptAudit.GateProposal016.conditionalImport`

```lean
def conditionalImport (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) (T : StressTensorData W) (h : ContratoH2 W R N)
    (f : ContratoImportH3 W R N T h) : ContratoH3 W R N T := f.produce h
```

**theorem** `ChatgptAudit.GateProposal016.conditionalImport_sameHorizon` (proof elided · prova elidida)

```lean
theorem conditionalImport_sameHorizon
    (W : TGLSpecificAQFTWitness) (R : TGLModularRealization W)
    (N : KillingNormalization) (T : StressTensorData W) (h : ContratoH2 W R N)
    (f : ContratoImportH3 W R N T h) : (conditionalImport W R N T h f).H2 = h := …
```

### `TGLExt.O16.ClosedLinearGraphResolvent_v2` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ClosedLinearGraphResolvent_v2.lean)

**def** `ChatgptAudit.UnboundedTransform016.linearL2Graph`

> The complex linear graph in the Hilbert direct sum.

```lean
def linearL2Graph (D : H →ₗ.[ℂ] H) : Submodule ℂ (WithLp 2 (H × H)) where
  carrier := {p | ofLp p ∈ D.graph}
  zero_mem' := D.graph.zero_mem
  add_mem' := fun hp hq => D.graph.add_mem hp hq
  smul_mem' := fun c p hp => D.graph.smul_mem c hp
```

**theorem** `ChatgptAudit.UnboundedTransform016.linearL2Graph_closed` (proof elided · prova elidida)

```lean
theorem linearL2Graph_closed (D : H →ₗ.[ℂ] H) (hc : D.IsClosed) :
    IsClosed (linearL2Graph D : Set (WithLp 2 (H × H))) := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.closedLinear_weak_resolvent` (proof elided · prova elidida)

> Projection on the complex graph yields the full complex variational identity.

```lean
theorem closedLinear_weak_resolvent (D : H →ₗ.[ℂ] H) (hc : D.IsClosed) (z : H) :
    ∃ x : D.domain, ∀ u : D.domain,
      inner ℂ (z-(x : H)) (u : H) = inner ℂ (D x) (D u) := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.selfadjoint_one_add_square_onto` (proof elided · prova elidida)

> Surjectivity of I+D² for the prescribed self-adjoint partial operator.

```lean
theorem selfadjoint_one_add_square_onto (D : H →ₗ.[ℂ] H)
    (hs : IsSelfAdjoint D) (z : H) :
    ∃ u : (partialOperatorSquare D).domain,
      (u : H)+partialOperatorSquare D u=z := …
```

### `TGLExt.O16.ConjugatedFormScope_v2` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ConjugatedFormScope_v2.lean)

**def** `ORDEM016.D3prime.finiteCenter`

> The finite stationary face selected in the supplied light tower.
> It is not asserted to be the center of the full matrix algebra.

```lean
def finiteCenter : Matrix (Fin 2) (Fin 2) ℂ := (1/4 : ℂ) • (rootPlus*rootMinus)
```

**theorem** `ORDEM016.D3prime.finite_center_is_projection` (proof elided · prova elidida)

```lean
theorem finite_center_is_projection : finiteCenter=projPlus := …
```

**theorem** `ORDEM016.D3prime.finite_center_commutes_angular` (proof elided · prova elidida)

```lean
theorem finite_center_commutes_angular (θ : ℝ) :
    angFamily θ*finiteCenter=finiteCenter*angFamily θ := …
```

**theorem** `ORDEM016.D3prime.light_vector_is_not_fixed` (proof elided · prova elidida)

> Negative control in the finite angular face, not a wedge boost.

```lean
theorem light_vector_is_not_fixed : (angFamily (Real.pi/2)).mulVec lightPlus ≠ lightPlus := …
```

**def** `ORDEM016.D3prime.fixedReadout`

```lean
def fixedReadout : Matrix (Fin 3) (Fin 3) ℂ := !![0,0,0;1,0,0;0,0,0]
```

**def** `ORDEM016.D3prime.differentGenerator`

```lean
def differentGenerator : Matrix (Fin 3) (Fin 3) ℂ := !![0,0,0;0,1,0;0,0,0]
```

**def** `ORDEM016.D3prime.phaseFlow`

```lean
def phaseFlow (t : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![1,0,0;0,1,0;0,0,Complex.exp ((t : ℂ)*Complex.I)]
```

**theorem** `ORDEM016.D3prime.phase_flow_inverse` (proof elided · prova elidida)

```lean
theorem phase_flow_inverse (t : ℝ) : phaseFlow t*phaseFlow (-t)=1 := …
```

**theorem** `ORDEM016.D3prime.fixed_for_one_flow` (proof elided · prova elidida)

```lean
theorem fixed_for_one_flow (t : ℝ) :
    phaseFlow t*fixedReadout*phaseFlow (-t)=fixedReadout := …
```

**theorem** `ORDEM016.D3prime.fixed_does_not_mean_zero_other_weight` (proof elided · prova elidida)

```lean
theorem fixed_does_not_mean_zero_other_weight :
    differentGenerator*fixedReadout-fixedReadout*differentGenerator=fixedReadout ∧
      fixedReadout ≠ 0 := …
```

**theorem** `ORDEM016.D3prime.translation_fixed_readout` (proof elided · prova elidida)

> The additional translation content that actually eliminates a nonzero
> translation character; it is not supplied by angular or modular fixedness.

```lean
theorem translation_fixed_readout {H : Type*} [AddCommGroup H] [Module ℂ H]
    (U A : H →ₗ[ℂ] H) (omega : H)
    (hU : U omega=omega) (hA : U.comp A=A.comp U) : U (A omega)=A omega := …
```

**theorem** `ORDEM016.D3prime.nontrivial_character_refused` (proof elided · prova elidida)

```lean
theorem nontrivial_character_refused {H : Type*} [AddCommGroup H] [Module ℂ H]
    (U : H →ₗ[ℂ] H) (v : H) (z : ℂ) (hz : z≠1)
    (hfix : U v=v) (hweight : U v=z • v) : v=0 := …
```

### `TGLExt.O16.ConstructedImportH3_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ConstructedImportH3_v2.lean)

**def** `ChatgptAudit.ConstructedImport016.construct_import`

> Conditional construction in the original indexed contract.
> The obligations involving a candidate H2 are quantified over EVERY such H2,
> as required by produce. No physical H2, stress tensor, or G is manufactured.

```lean
def construct_import (T : StressTensorData W) (G : ℝ) (hG : 0 < G)
    (A : Set W.H) (h2 : ContratoH2 W R N)
    (hAu : ∀ ψ ∈ A, ‖ψ‖ = 1) (hAv : W.vac ∈ A)
    (hAt : ∀ (b : Fin 4 → ℝ) (ψ : W.H), ψ ∈ A → W.U b ψ ∈ A)
    (hmc : ∀ h : ContratoH2 W R N, ModularChargeLink h T A)
    (hAn : ∀ h : ContratoH2 W R N,
      ∃ ψ ∈ A, ∃ k : ℝ, HasModularEnergy h.Δit ψ k ∧ k ≠ 0)
    (hc : ∀ ψ ∈ A, ∀ x, Continuous (fun u : ℝ => nullEnergy T ψ (x+u • nullDir)))
    (hi : ∀ ψ ∈ A, ∀ x l, IntegrableOn (fun u : ℝ => nullEnergy T ψ (x+u • nullDir)) (Ioi l))
    (hm : ∀ ψ ∈ A, ∀ x l, IntegrableOn (fun u : ℝ => u*nullEnergy T ψ (x+u • nullDir)) (Ioi l))
    (hflat : ∀ h : ContratoH2 W R N,
      ∀ x ∈ rightWedge, screenBlockV31 (TGLExt.solderMetric4 (h.E x)⁻¹) = -1) :
    ContratoImportH3 W R N T h2 where …
```

**theorem** `ChatgptAudit.ConstructedImport016.no_import_over_empty_h2` (proof elided · prova elidida)

> The indexed family cannot be inhabited by a function with empty domain alone.

```lean
theorem no_import_over_empty_h2 (T : StressTensorData W)
    (he : ¬ Nonempty (ContratoH2 W R N)) :
    ¬ Nonempty (Σ h : ContratoH2 W R N, ContratoImportH3 W R N T h) := …
```

### `TGLExt.O16.ContentContractProposal` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContentContractProposal.lean)

**def** `ORDEM016.D6.PairTomitaAnalyticRealizationMeasured`

> Named remaining obligation for one independently specified physical pair.
> It includes its own graph/resolvent/polar realization and dense spectral readout.
> It contains no comparison with another pair and no U-intertwining conclusion.

```lean
def PairTomitaAnalyticRealizationMeasured
    (M : StarSubalgebra ℂ (H →L[ℂ] H)) (omega : H)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (flow : ℝ → H ≃ₗᵢ[ℂ] H) : Prop :=
  ∃ A : ModularGraphRealization (closure (pairTomitaGraph M omega)),
    A.J=J ∧ ∀ t x, flow t (resolventDampingOperator A.R x)=resolventPhaseOperator A.R t x
```

**theorem** `ORDEM016.D6.same_horizon_by_content_from_realizations` (proof elided · prova elidida)

> A proposed contract consumer, conditional on the two named realization obligations.
> The two flows and antiunitaries are parameters fixed before recognition.
> No new inhabitant of the physical ContratoH2 is constructed here.

```lean
theorem same_horizon_by_content_from_realizations
    {M N : StarSubalgebra ℂ (H →L[ℂ] H)} {omega omega' : H}
    (C : ReconhecimentoPeloConteudo M N omega omega')
    (J J' : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (flow flow' : ℝ → H ≃ₗᵢ[ℂ] H)
    (source : PairTomitaAnalyticRealizationMeasured M omega J flow)
    (target : PairTomitaAnalyticRealizationMeasured N omega' J' flow') :
    (∀ x, C.U (J (C.U.symm x))=J' x) ∧
    (∀ t x, C.U (flow t (C.U.symm x))=flow' t x) := …
```

### `TGLExt.O16.ContinuousBoundedTransform` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContinuousBoundedTransform.lean)

**theorem** `ChatgptAudit.UnboundedTransform016.continuous_transform_action` (proof elided · prova elidida)

> The exact existing continuous operator, not a finite-dimensional replacement.

```lean
theorem continuous_transform_action (c : ℝ) (x : SpectralHilbert) :
    continuousModularOperator c
      (boundedGraphLift (spectralA c) (spectralB c) (spectralA_injective c) x) =
      spectralB c x := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.continuous_transform_kernel` (proof elided · prova elidida)

```lean
theorem continuous_transform_kernel (c : ℝ) :
    ambientKernel (continuousModularOperator c) = (spectralB c).ker := …
```

**theorem** `ChatgptAudit.UnboundedTransform016.continuous_transform_gap` (proof elided · prova elidida)

> This transports a supplied lower bound; it does not assert a positive gap.

```lean
theorem continuous_transform_gap (c γ : ℝ) (hγ : 0 ≤ γ)
    (hgap : ∀ u : (continuousModularOperator c).domain,
      (u : SpectralHilbert) ∈ (ambientKernel (continuousModularOperator c))ᗮ →
        γ*‖(u : SpectralHilbert)‖ ≤ ‖continuousModularOperator c u‖) :
    ∀ x ∈ (spectralB c).kerᗮ,
      (γ/Real.sqrt (1+γ^2))*‖x‖ ≤ ‖spectralB c x‖ := …
```

### `TGLExt.O16.ContractCalibrationReuse` · v375 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractCalibrationReuse.lean)

**theorem** `ChatgptAudit.CalibrationReuse016.kms_product_is_two_pi` (proof elided · prova elidida)

```lean
theorem kms_product_is_two_pi (C : ContratoH2 W R N) :
    (2 * Real.pi / C.kappa) * C.kappa = 2 * Real.pi := …
```

**def** `ChatgptAudit.CalibrationReuse016.refRadius`

> o raio de Rindler do relógio de N.

```lean
def refRadius (N : KillingNormalization) : ℝ := Real.sqrt (N.point 1 ^ 2 - N.point 0 ^ 2)
```

**theorem** `ChatgptAudit.CalibrationReuse016.refRadius_pos` (proof elided · prova elidida)

```lean
theorem refRadius_pos (N : KillingNormalization) : 0 < refRadius N := …
```

**theorem** `ChatgptAudit.CalibrationReuse016.kappa_mul_radius` (proof elided · prova elidida)

> [DERIVED] κ·ρ(N) = 1.

```lean
theorem kappa_mul_radius (C : ContratoH2 W R N) : C.kappa * refRadius N = 1 := …
```

**theorem** `ChatgptAudit.CalibrationReuse016.kappa_eq_inv_radius` (proof elided · prova elidida)

> [DERIVED] ★ κ = 1/ρ(N): o VALOR de κ é o do relógio externo.

```lean
theorem kappa_eq_inv_radius (C : ContratoH2 W R N) : C.kappa = 1 / refRadius N := …
```

**theorem** `ChatgptAudit.CalibrationReuse016.kappa_fixed` (proof elided · prova elidida)

> [DERIVED] ★★ κ FIXO DADO N: dois habitantes de `ContratoH2 W R N` têm o MESMO κ (o `rekappa` do cético 1 e
>     o `regauge` do cético 2 NÃO habitam o mesmo tipo indexado).

```lean
theorem kappa_fixed (C C' : ContratoH2 W R N) : C.kappa = C'.kappa := …
```

**theorem** `ChatgptAudit.CalibrationReuse016.no_rekappa` (proof elided · prova elidida)

```lean
theorem no_rekappa (C : ContratoH2 W R N) {κ' : ℝ} (h : κ' ≠ C.kappa) :
    ¬ ∃ C' : ContratoH2 W R N, C'.kappa = κ' := …
```

**theorem** `ChatgptAudit.CalibrationReuse016.observer_unit_of_index` (proof elided · prova elidida)

> a unidade do Killing no relógio de N' com κ' = 1/ρ(N').

```lean
theorem observer_unit_of_index (N' : KillingNormalization) :
    minkowskiSq (killingField (1 / refRadius N') N'.point) = 1 := …
```

**def** `ChatgptAudit.CalibrationReuse016.reindex`

> ★ RE-INDEXAR: de um habitante sobre N, outro sobre QUALQUER N' (mesmo Δit, boost, frame, bloco (P)).

```lean
def reindex (C : ContratoH2 W R N) (N' : KillingNormalization) : ContratoH2 W R N' where
  kappa := 1 / refRadius N'
  kappa_pos := by have := refRadius_pos N'; positivity
  Δit := C.Δit
  flow_implemented := C.flow_implemented
  kms := C.kms
  boost := C.boost
  bw := C.bw
  translations_continuous := C.translations_continuous
  translations_faithful := C.translations_faithful
  positive_energy := C.positive_energy
  null_ergodic := C.null_ergodic
  observer_unit := observer_unit_of_index N'
  E := C.E
  smooth_on := C.smooth_on
  det_unit_on := C.det_unit_on
  dragged := C.dragged
  fiducial_is_modular := by
    intro x hx
    obtain ⟨c, hc, h⟩ := C.fiducial_is_modular x hx
    have hk := C.kappa_pos
    have hr := refRadius_pos N'
    refine ⟨c * C.kappa * refRadius N', by positivity, ?_⟩
    rw [h]
    funext i
    simp only [killingField, Pi.smul_apply, smul_eq_mul]
    field_simp
```

**theorem** `ChatgptAudit.CalibrationReuse016.kappa_is_input` (proof elided · prova elidida)

> [DERIVED] ★★ HONESTO: o par (W, R) NÃO fixa κ — se há habitante sobre algum N, há sobre TODO N'. O valor
>     de κ é o [INPUT] N; a v3.1 NÃO «fixa o parâmetro espectral» a partir do par.

```lean
theorem kappa_is_input (h : Nonempty (ContratoH2 W R N)) (N' : KillingNormalization) :
    Nonempty (ContratoH2 W R N') := …
```

**theorem** `ChatgptAudit.CalibrationReuse016.polar_period_matches_contract` (proof elided · prova elidida)

> Bridge from the constructed angular quotient to the existing contract reading.
> The H2 witness remains a hypothesis; none is manufactured here.

```lean
theorem polar_period_matches_contract (C : ContratoH2 W R N) {period : ℝ}
    (hp : 0 < period) (h : AngularQuotientFaithful C.kappa period) :
    1/period = C.unruhTemperature := …
```

**theorem** `ChatgptAudit.CalibrationReuse016.same_normalization_same_angular_period` (proof elided · prova elidida)

```lean
theorem same_normalization_same_angular_period (C C' : ContratoH2 W R N)
    {period period' : ℝ} (hp : 0 < period) (hp' : 0 < period')
    (h : AngularQuotientFaithful C.kappa period)
    (h' : AngularQuotientFaithful C'.kappa period') : period = period' := …
```

### `TGLExt.O16.ContractFixedReadout` · v375 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractFixedReadout.lean)

**theorem** `ORDEM016.D3prime.contract_fixed_vector_is_vacuum` (proof elided · prova elidida)

> Reuse the actual spectral theorem of the contract. The contract is a premise,
> not a constructed photon witness in this file.

```lean
theorem contract_fixed_vector_is_vacuum (C : ContratoH2 W R N) (v : W.H)
    (h : ∀ t : ℝ,C.Δit t v=v) : v ∈ (ℂ ∙ W.vac) := …
```

**theorem** `ORDEM016.D3prime.contract_fixed_vector_has_trivial_translations` (proof elided · prova elidida)

```lean
theorem contract_fixed_vector_has_trivial_translations (C : ContratoH2 W R N) (v : W.H)
    (h : ∀ t : ℝ,C.Δit t v=v) (a : Fin 4 → ℝ) : W.U a v=v := …
```

**theorem** `ORDEM016.D3prime.contract_fixed_operator_readout` (proof elided · prova elidida)

> A fixed operator applied to the vacuum supplies the fixed vector required
> above. This is the exact additional link needed by the stationary-form reading.

```lean
theorem contract_fixed_operator_readout (C : ContratoH2 W R N) (A : W.H →L[ℂ] W.H)
    (h : ∀ t : ℝ,(C.Δit t).conjStarAlgEquiv A=A) : A W.vac ∈ (ℂ ∙ W.vac) := …
```

### `TGLExt.O16.ContractGroupA_v3` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupA_v3.lean)

### `TGLExt.O16.ContractGroupB_v3` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupB_v3.lean)

### `TGLExt.O16.ContractGroupC_v3` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupC_v3.lean)

### `TGLExt.O16.ContractGroupD_v3` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupD_v3.lean)

### `TGLExt.O16.ContractGroupE_v3` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupE_v3.lean)

### `TGLExt.O16.ContractGroupF_v3` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupF_v3.lean)

### `TGLExt.O16.ContractGroupG_v3` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupG_v3.lean)

### `TGLExt.O16.ContractGroupH_v3_Integration_v3` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupH_v3_Integration_v3.lean)

### `TGLExt.O16.ContractGroupI_v3` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupI_v3.lean)

### `TGLExt.O16.ContractGroupJ_v5` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractGroupJ_v5.lean)

### `TGLExt.O16.ContractLoad` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractLoad.lean)

### `TGLExt.O16.ContractTypeLoad` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContractTypeLoad.lean)

### `TGLExt.O16.ContratoQG_v31_Minimal` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContratoQG_v31_Minimal.lean)

### `TGLExt.O16.ContratoQG_v32_Proposta` · v375 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ContratoQG_v32_Proposta.lean)

**structure** `ORDEM016.ContractV32Proposal.ContratoH2`

```lean
structure ContratoH2 (W0 : TGLSpecificAQFTWitness)
    (R0 : TGLModularRealization W0) (N0 : KillingNormalization)
    extends ORDEM016.Photon.Contract.ContratoH2 W0 R0 N0 where
  photon_mass : W0.m = 0
  photon_helicity : W0.helicity = 1 ∨ W0.helicity = -1
  pair_realization : ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
    (W0.net rightWedge).toStarSubalgebra W0.vac
    R0.modular.modularConjugation Δit
```

**abbrev** `ORDEM016.ContractV32Proposal.Spacetime`

```lean
abbrev Spacetime := Fin 4 → ℝ
```

**def** `ORDEM016.ContractV32Proposal.metricSign`

```lean
def metricSign (μ : Fin 4) : ℝ := if μ = 0 then 1 else -1
```

**def** `ORDEM016.ContractV32Proposal.testDerivative`

```lean
def testDerivative (f : Spacetime → ℝ) (μ : Fin 4) (x : Spacetime) : ℝ :=
  fderiv ℝ f x (Pi.single μ 1)
```

**structure** `ORDEM016.ContractV32Proposal.StressTensorDataLocal_v2`

```lean
structure StressTensorDataLocal_v2 (W0 : TGLSpecificAQFTWitness)
    (B : WedgeBoostRep W0) extends StressTensorData W0 where
  symmetric : ∀ ψ x, (T ψ x).transpose = T ψ x
  test_integrable : ∀ (ψ : W0.H) (ν μ : Fin 4) (f : Spacetime → ℝ),
    ContDiff ℝ (⊤ : ℕ∞) f → HasCompactSupport f →
    Integrable (fun x => metricSign μ * T ψ x μ ν * testDerivative f μ x)
  conserved : ∀ (ψ : W0.H) (ν : Fin 4) (f : Spacetime → ℝ),
    ContDiff ℝ (⊤ : ℕ∞) f → HasCompactSupport f →
    (∑ μ : Fin 4, ∫ x : Spacetime,
      metricSign μ * T ψ x μ ν * testDerivative f μ x) = 0
  boost_covariant : ∀ (s : ℝ) (ψ : W0.H) (x : Spacetime),
    T (B.V s ψ) x = (TGLExt.boostMat (-s)).transpose *
      T ψ (wedgeBoostMap (-s) x) * TGLExt.boostMat (-s)
```

**def** `ORDEM016.ContractV32Proposal.conjugatedLightForm`

```lean
def conjugatedLightForm : Matrix (Fin 2) (Fin 2) ℂ :=
  vecMulVec (fun i => star (TGLExt.lightPlus i)) (fun i => star (TGLExt.lightPlus i))
```

**structure** `ORDEM016.ContractV32Proposal.ContratoH3`

```lean
structure ContratoH3 (W0 : TGLSpecificAQFTWitness) (R0 : TGLModularRealization W0)
    (N0 : KillingNormalization) (B : WedgeBoostRep W0)
    (T0 : StressTensorDataLocal_v2 W0 B)
    extends ORDEM016.Photon.Contract.ContratoH3 W0 R0 N0 T0.toStressTensorData where
  light_horizon : ContratoH2 W0 R0 N0
  same_stress_boost : light_horizon.boost = B
  same_local_horizon : H2 = light_horizon.toContratoH2
```

**structure** `ORDEM016.ContractV32Proposal.ContratoImportH3`

```lean
structure ContratoImportH3 (W0 : TGLSpecificAQFTWitness)
    (R0 : TGLModularRealization W0) (N0 : KillingNormalization)
    (B : WedgeBoostRep W0) (T0 : StressTensorDataLocal_v2 W0 B)
    (h2 : ContratoH2 W0 R0 N0) where
  produce : ContratoH3 W0 R0 N0 B T0
  same_horizon : ORDEM016.D6.ReconhecimentoPeloConteudo
    (W0.net rightWedge).toStarSubalgebra (W0.net rightWedge).toStarSubalgebra
    W0.vac W0.vac
  source_realization : ORDEM016.D6.PairTomitaAnalyticRealizationMeasured
    (W0.net rightWedge).toStarSubalgebra W0.vac R0.modular.modularConjugation h2.Δit
```

### `TGLExt.O16.DilationGeometry_v2` · v375 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/DilationGeometry_v2.lean)

**def** `ORDEM016.D5.dilation`

```lean
def dilation (r : ℝ) (x : Fin 4 → ℝ) : Fin 4 → ℝ := r • x
```

**theorem** `ORDEM016.D5.dilation_boost_commutes` (proof elided · prova elidida)

```lean
theorem dilation_boost_commutes (r s : ℝ) (x : Fin 4 → ℝ) :
    dilation r (wedgeBoostMap s x)=wedgeBoostMap s (dilation r x) := …
```

**theorem** `ORDEM016.D5.dilation_wedge_iff` (proof elided · prova elidida)

```lean
theorem dilation_wedge_iff (r : ℝ) (hr : 0<r) (x : Fin 4 → ℝ) :
    dilation r x ∈ rightWedge ↔ x ∈ rightWedge := …
```

**theorem** `ORDEM016.D5.dilation_wedge_image` (proof elided · prova elidida)

```lean
theorem dilation_wedge_image (r : ℝ) (hr : 0<r) : dilation r '' rightWedge=rightWedge := …
```

**def** `ORDEM016.D5.scaledNormalization`

```lean
def scaledNormalization (N : KillingNormalization) (r : ℝ) (hr : 0<r) :
    KillingNormalization where
  point := dilation r N.point
  point_in_wedge := (dilation_wedge_iff r hr N.point).mpr N.point_in_wedge
```

**theorem** `ORDEM016.D5.normalization_radius_scales` (proof elided · prova elidida)

```lean
theorem normalization_radius_scales (N : KillingNormalization) (r : ℝ) (hr : 0<r) :
    ContratoH2.refRadius (scaledNormalization N r hr)=r*ContratoH2.refRadius N := …
```

**theorem** `ORDEM016.D5.normalized_kappa_scales` (proof elided · prova elidida)

```lean
theorem normalized_kappa_scales {W : TGLSpecificAQFTWitness} {R : TGLModularRealization W}
    (N : KillingNormalization) (r : ℝ) (hr : 0<r)
    (C : ContratoH2 W R N) (C' : ContratoH2 W R (scaledNormalization N r hr)) :
    C'.kappa=C.kappa/r := …
```

### `TGLExt.O16.DilationModularRecognition_v2` · v375 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/DilationModularRecognition_v2.lean)

**theorem** `ORDEM016.D5.dilation_recognizes_modular_content` (proof elided · prova elidida)

> Net covariance and vacuum preservation recognize the SAME wedge pair, because
> positive dilation maps the wedge onto itself. The implementing D is still an input.

```lean
theorem dilation_recognizes_modular_content
    (W : TGLSpecificAQFTWitness) (r : ℝ) (hr : 0<r)
    (D : W.H ≃ₗᵢ[ℂ] W.H) (hVac : D W.vac=W.vac)
    (hNet : ∀ (O : Set (Fin 4 → ℝ)) (A : W.H →L[ℂ] W.H),
      A ∈ W.net O ↔ D.conjStarAlgEquiv A ∈ W.net (dilation r '' O))
    (J : W.H ≃ₛₗᵢ[starRingEnd ℂ] W.H) (flow : ℝ → W.H ≃ₗᵢ[ℂ] W.H)
    (hReal : PairTomitaAnalyticRealizationMeasured (W.net rightWedge).toStarSubalgebra
      W.vac J flow) :
    (∀ x,D (J (D.symm x))=J x) ∧ (∀ t x,D (flow t (D.symm x))=flow t x) := …
```

**theorem** `ORDEM016.D5.zero_dilation_rejected` (proof elided · prova elidida)

> Zero scaling is not an admissible wedge self-similarity.

```lean
theorem zero_dilation_rejected (x : Fin 4 → ℝ) : dilation 0 x ∉ rightWedge := …
```

### `TGLExt.O16.EmptyImportControl` · v375 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/EmptyImportControl.lean)

**theorem** `ChatgptAudit.EmptyImport016.nullDir_ne_zero` (proof elided · prova elidida)

```lean
theorem nullDir_ne_zero : nullDir ≠ 0 := …
```

**theorem** `ChatgptAudit.EmptyImport016.nonfaithful_null_excludes_h2` (proof elided · prova elidida)

> Both original negative examples have precisely this failure of fidelity.

```lean
theorem nonfaithful_null_excludes_h2 (hu : W.U nullDir = 1) :
    ¬ Nonempty (ContratoH2 W R N) := …
```

**theorem** `ChatgptAudit.EmptyImport016.nonfaithful_null_excludes_indexed_import` (proof elided · prova elidida)

```lean
theorem nonfaithful_null_excludes_indexed_import (T : StressTensorData W)
    (hu : W.U nullDir = 1) :
    ¬ Nonempty (Σ h : ContratoH2 W R N, ContratoImportH3 W R N T h) := …
```

**def** `ChatgptAudit.EmptyImport016.empty_domain_function`

> A function with an impossible argument is still definable, not an inhabitant.

```lean
def empty_domain_function (T : StressTensorData W) (hu : W.U nullDir = 1)
    (h2 : ContratoH2 W R N) : ContratoImportH3 W R N T h2 where
  produce := fun h => absurd (h.translations_faithful nullDir hu) nullDir_ne_zero
  same_horizon := fun h => absurd (h.translations_faithful nullDir hu) nullDir_ne_zero
```

### `TGLExt.O16.ExactTypeReader_v2` · v375 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/O16/ExactTypeReader_v2.lean)


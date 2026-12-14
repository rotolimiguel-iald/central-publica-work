<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 4 of 138 · parte 4 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_003.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_005.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ContinuumTT` · before v212 · antes de v212 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContinuumTT.lean)

> # O SETOR TT NO CONTÍNUO: ondas de spin-2 sem fantasma, com perfil arbitrário
>   [TGLExt — v125, o incremento 45 do programa SemifiniteAnalysis]
>
> O v75 fechou a face FINITA do spin-2 (hélice dupla ±2; TT positivo; duas
> polarizações) e nomeou a honestidade: "Fierz–Pauli EL e ghost-freedom
> pleno pedem o contínuo". O v114 construiu a onda no contínuo (d'Alembert
> para qualquer perfil C²). Esta pedra SOLDA as duas: o setor TT de ondas
> planas no CONTÍNUO, sobre o η da casa (diag(1,−1,−1,−1)):
>
> * `epsTT a b` — a polarização TT geral (a·ε₊ + b·ε×, o plano 2-dim);
>   ★ `epsTT_traceless` (η-traço zero) + ★ `epsTT_transverse` (suporte
>   transversal ao cone x₁−x₀);
> * ★★ `pd_pd_scaled` — a segunda derivada da onda escalada: ∂ᵢ∂ⱼ(c·w∘L)
>   = c·L(eᵢ)L(eⱼ)·w″ — a REDUÇÃO ALGÉBRICA de todo o cálculo;
> * ★★★ `tt_ricci_zero` — A ONDA TT RESOLVE O VÁCUO LINEARIZADO: o Ricci
>   linearizado da onda h_{μν} = ε_{μν}·w(x₁−x₀) é ZERO em toda parte,
>   para QUALQUER perfil C² — spin-2 SEM MASSA no contínuo (Fierz–Pauli
>   no setor de ondas planas);
> * ★★ `tt_component_wave` — cada componente satisfaz ∂₀²h = ∂₁²h
>   (a onda do v114, componente a componente);
> * ★★ `tt_kinetic_nonneg` + ★★★ `tt_kinetic_pos` — SEM FANTASMA: a
>   densidade cinética do setor TT é ≥ 0 sempre, e > 0 onde a onda vive
>   ((a,b) ≠ 0 e w′ ≠ 0) — a forma cinética é positiva-definida no
>   plano das polarizações.
>
> HONESTIDADE (nomeada, sem véu): este é o setor de ONDAS PLANAS; o
> ghost-freedom para perturbações GERAIS (decomposição completa) e a
> ausência de anomalias relevantes seguem ABERTOS — os flags de física
> do gate NÃO se movem por esta pedra. A imobilidade é a credibilidade.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.etaDiag`

> a diagonal do η da casa: diag(1,−1,−1,−1).

```lean
def etaDiag : Fin 4 → ℝ := fun i => if i = 0 then 1 else -1
```

**theorem** `TGLExt.eta4_eq_diagonal_etaDiag` (proof elided · prova elidida)

```lean
theorem eta4_eq_diagonal_etaDiag : eta4 = Matrix.diagonal etaDiag := …
```

**def** `TGLExt.epsTT`

> a polarização TT geral: a·ε₊ + b·ε× no plano (2,3).

```lean
def epsTT (a b : ℝ) : Fin 4 → Fin 4 → ℝ := fun μ ν =>
  if μ = 2 ∧ ν = 2 then a
  else if μ = 3 ∧ ν = 3 then -a
  else if (μ = 2 ∧ ν = 3) ∨ (μ = 3 ∧ ν = 2) then b
  else 0
```

**theorem** `TGLExt.epsTT_symm` (proof elided · prova elidida)

```lean
theorem epsTT_symm (a b : ℝ) (μ ν : Fin 4) :
    epsTT a b μ ν = epsTT a b ν μ := …
```

**theorem** `TGLExt.epsTT_traceless` (proof elided · prova elidida)

> [KERNEL] ★ η-traço ZERO: Σ η^γγ ε_γγ = 0.

```lean
theorem epsTT_traceless (a b : ℝ) :
    (∑ γ : Fin 4, etaDiag γ * epsTT a b γ γ) = 0 := …
```

**theorem** `TGLExt.epsTT_transverse` (proof elided · prova elidida)

> [KERNEL] ★ TRANSVERSAL ao cone: as linhas 0 e 1 são nulas.

```lean
theorem epsTT_transverse (a b : ℝ) (ν : Fin 4) :
    epsTT a b 0 ν = 0 ∧ epsTT a b 1 ν = 0 := …
```

**def** `TGLExt.ttWave`

> a onda TT: h_{μν}(x) = ε_{μν}·w(x₁ − x₀).

```lean
def ttWave (a b : ℝ) (w : ℝ → ℝ) (μ ν : Fin 4) : (Fin 4 → ℝ) → ℝ :=
  fun x => epsTT a b μ ν * lightWave w x
```

**theorem** `TGLExt.pd_scaled_fun` (proof elided · prova elidida)

> [KERNEL] ★★ a REDUÇÃO: ∂ⱼ(c·w∘L) = c·L(eⱼ)·w′∘L, como FUNÇÃO.

```lean
theorem pd_scaled_fun (c : ℝ) (w w' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u) (j : Fin 4) :
    pd j (fun y => c * lightWave w y)
      = fun y => c * lightCone (Pi.single j 1) * lightWave w' y := …
```

**theorem** `TGLExt.pd_pd_scaled` (proof elided · prova elidida)

> [KERNEL] ★★ a SEGUNDA REDUÇÃO: ∂ᵢ∂ⱼ(c·w∘L) = c·L(eⱼ)L(eᵢ)·w″∘L.

```lean
theorem pd_pd_scaled (c : ℝ) (w w' w'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u) (i j : Fin 4) (x : Fin 4 → ℝ) :
    pd i (pd j (fun y => c * lightWave w y)) x
      = c * lightCone (Pi.single j 1) * lightCone (Pi.single i 1)
        * w'' (lightCone x) := …
```

**theorem** `TGLExt.lightCone_single_two` (proof elided · prova elidida)

```lean
theorem lightCone_single_two :
    lightCone (Pi.single (2 : Fin 4) 1) = 0 := …
```

**theorem** `TGLExt.lightCone_single_three` (proof elided · prova elidida)

```lean
theorem lightCone_single_three :
    lightCone (Pi.single (3 : Fin 4) 1) = 0 := …
```

**def** `TGLExt.linRicci`

> o Ricci linearizado sobre o fundo plano (η diagonal da casa):
>     R⁽¹⁾_{μν} = ½[Σ_α η^αα(∂_α∂_μ h_{αν} + ∂_α∂_ν h_{αμ} − ∂_α∂_α h_{μν})
>     − ∂_μ∂_ν(Σ_γ η^γγ h_{γγ})].

```lean
def linRicci (h : Fin 4 → Fin 4 → ((Fin 4 → ℝ) → ℝ)) (μ ν : Fin 4)
    (x : Fin 4 → ℝ) : ℝ :=
  (∑ α : Fin 4, etaDiag α *
    (pd α (pd μ (h α ν)) x + pd α (pd ν (h α μ)) x
      - pd α (pd α (h μ ν)) x)) / 2
  - pd μ (pd ν (fun y => ∑ γ : Fin 4, etaDiag γ * h γ γ y)) x / 2
```

**theorem** `TGLExt.tt_ricci_zero` (proof elided · prova elidida)

> [KERNEL] ★★★ A ONDA TT RESOLVE O VÁCUO LINEARIZADO: R⁽¹⁾ = 0 em toda
>     parte, para QUALQUER perfil C² — spin-2 sem massa no contínuo.

```lean
theorem tt_ricci_zero (a b : ℝ) (w w' w'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u) (μ ν : Fin 4) (x : Fin 4 → ℝ) :
    linRicci (ttWave a b w) μ ν x = 0 := …
```

**theorem** `TGLExt.tt_component_wave` (proof elided · prova elidida)

> [KERNEL] ★★ cada componente é ONDA: ∂₀²h_{μν} = ∂₁²h_{μν}.

```lean
theorem tt_component_wave (a b : ℝ) (w w' w'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u) (μ ν : Fin 4) (x : Fin 4 → ℝ) :
    pd 0 (pd 0 (ttWave a b w μ ν)) x = pd 1 (pd 1 (ttWave a b w μ ν)) x := …
```

**def** `TGLExt.ttKinetic`

> a densidade cinética do setor TT: Σ_{μν} (∂₀ h_{μν})².

```lean
def ttKinetic (a b : ℝ) (w : ℝ → ℝ) (x : Fin 4 → ℝ) : ℝ :=
  ∑ μ : Fin 4, ∑ ν : Fin 4, (pd 0 (ttWave a b w μ ν) x) ^ 2
```

**theorem** `TGLExt.ttKinetic_eval` (proof elided · prova elidida)

```lean
theorem ttKinetic_eval (a b : ℝ) (w w' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u) (x : Fin 4 → ℝ) :
    ttKinetic a b w x = 2 * (a ^ 2 + b ^ 2) * (w' (lightCone x)) ^ 2 := …
```

**theorem** `TGLExt.tt_kinetic_nonneg` (proof elided · prova elidida)

> [KERNEL] ★★ SEM FANTASMA (≥): a cinética TT nunca é negativa.

```lean
theorem tt_kinetic_nonneg (a b : ℝ) (w w' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u) (x : Fin 4 → ℝ) :
    0 ≤ ttKinetic a b w x := …
```

**theorem** `TGLExt.tt_kinetic_pos` (proof elided · prova elidida)

> [KERNEL] ★★★ SEM FANTASMA (>): onde a onda vive ((a,b) ≠ 0, w′ ≠ 0),
>     a cinética é ESTRITAMENTE positiva — nenhum modo de norma negativa
>     no plano das polarizações.

```lean
theorem tt_kinetic_pos (a b : ℝ) (w w' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u) (x : Fin 4 → ℝ)
    (hab : a ≠ 0 ∨ b ≠ 0) (hwx : w' (lightCone x) ≠ 0) :
    0 < ttKinetic a b w x := …
```

### `TGLExt.CornerFamily` · before v212 · antes de v212 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CornerFamily.lean)

> # A FAMÍLIA DO CANTO: localização, isotonia, covariância, traço finito e
>   invariância modular — construída   [TGLExt — v46]
>
> O teorema-alvo do gate do operador ("construir P_F local covariante com
> 0 < τ(P_F) < ∞ e [P_F, λ(s)] = 0"), na sua face KERNELIZÁVEL HOJE — com a
> adjudicação da casa (FECHAMENTO_MATRIZ_S_CORE_II.md, 05/07/2026): a
> EXISTÊNCIA de P com τ(P)=1 em II∞ é [REAL clássico]; a CANONICIDADE de
> P_ℱ = s(ker H₃L) é classe unitária [REAL]; τ(P_ℱ)=1 é ω(I)=1 em forma
> tracial [POSTULATE por design]. O que este arquivo PROVA [KERNEL]:
>
> * ★ `corner_fixed_by_flow`: TODO canto espectral `cfc f H` de um `H` que
>   comuta com o estado é FIXO pelo fluxo modular — `[P_F, λ(s)] = 0` sai
>   DE GRAÇA da construção funcional (P_F = 1_{0}(H₃L) com H₃L função do
>   gerador modular ⟹ invariância modular AUTOMÁTICA);
> * ★ `DualScalingData.finite_trace_not_fixed`: τ(m) ≠ 0 ⟹ θ_{s₀}(m) ≠ m —
>   o requisito `θ_s(P_F) ≠ P_F` do gate não precisa ser IMPOSTO: é
>   TEOREMA (contrapositiva da obstrução v45; o no-go como bússola);
> * ★ a FAMÍLIA DO CANTO CONSTRUÍDA no produto cruzado finito (v44):
>   `cornerProj S` para regiões `S ⊆ G`, com TODOS os axiomas de rede:
>   - projeção ortogonal (`cornerProj_idem`, `cornerProj_conjTranspose`);
>   - LOCALIZAÇÃO/ISOTONIA: `S₁ ⊆ S₂ ⟹ P(S₁)·P(S₂) = P(S₁)` (P(S₁) ≼ P(S₂));
>   - COVARIÂNCIA: `λ_g·P(S)·λ_gᴴ = P(g·S)` — o grupo move a região;
>   - TRAÇO FINITO: `Tr P(S) = |S|·n` (positivo ⟺ região não-vazia);
>   - INVARIÂNCIA MODULAR: `P(S)` comuta com π(A) e com o fluxo dual
>     `(πρ)^{it}` — o canto atravessa a dinâmica modular sem deformar.
>
> **HONESTIDADE.** Face finita + tipada. O que NÃO está aqui e segue com
> seu estatuto: a não-trivialidade de `ker H₃L` no core GENUÍNO (III⋊ℝ)
> [CONDITIONAL — falha nomeada `no_zero_lock_kernel`]; a rede AQFT
> contínua de regiões de Minkowski (a testemunha plena); τ(P_ℱ)=1 como
> escolha do Um [POSTULATE]. β JAMAIS entra: ρ, H, f, S genéricos.
> Sem sorry, sem axiom. Negativo honesto é resultado.

**theorem** `TGLExt.corner_fixed_by_flow` (proof elided · prova elidida)

> [KERNEL] ★ O CANTO ESPECTRAL É FIXO PELO FLUXO: se `H` comuta com o
>     estado `ρ`, então TODA função espectral `cfc f H` (em particular a
>     projeção-janela `P_F = 1_{[0,ε]}(H)`) é fixa pelo fluxo modular:
>     `σ_t(cfc f H) = cfc f H`. A exigência `[P_F, λ(s)] = 0` do gate é
>     AUTOMÁTICA para cantos construídos funcionalmente de um `H`
>     compatível com o gerador modular.

```lean
theorem corner_fixed_by_flow (ρ H : Matrix n n ℂ) (h : Commute ρ H)
    (f : ℝ → ℝ) (t : ℝ) :
    sigma ρ t (cfc f H) = cfc f H := …
```

**theorem** `TGLExt.DualScalingData.finite_trace_not_fixed` (proof elided · prova elidida)

> [KERNEL] ★ TRAÇO NÃO-NULO PROÍBE A FIXAÇÃO DUAL: com a lei de escala
>     de Takesaki, `τ(m) ≠ 0 ⟹ θ_{s₀}(m) ≠ m` para todo `s₀ > 0` — a
>     contrapositiva da obstrução v45. O requisito `θ_s(P_F) ≠ P_F` do
>     gate NÃO precisa ser imposto: qualquer canto de traço finito
>     positivo o satisfaz POR TEOREMA (o no-go da casa virou bússola e
>     agora virou lei).

```lean
theorem DualScalingData.finite_trace_not_fixed {M : Type} (D : DualScalingData M)
    {s₀ : ℝ} (hs : 0 < s₀) {m : M} (htau : D.tau m ≠ 0) :
    D.theta s₀ m ≠ m := …
```

**def** `TGLExt.cornerProj`

> A FAMÍLIA DO CANTO: para cada região finita `S ⊆ G`, o projetor
>     bloco-diagonal `P(S) = diag(1_{p.1 ∈ S})` no produto cruzado
>     `M_{G×n}` — a sombra finita da rede local `𝒪 ↦ P_F(𝒪)`.

```lean
def cornerProj (S : Finset G) : Matrix (G × n) (G × n) ℂ :=
  Matrix.diagonal fun p => if p.1 ∈ S then 1 else 0
```

**theorem** `TGLExt.cornerProj_apply` (proof elided · prova elidida)

```lean
@[simp] theorem cornerProj_apply (S : Finset G) (p q : G × n) :
    cornerProj (n := n) S p q
      = if p = q then (if p.1 ∈ S then (1 : ℂ) else 0) else 0 := …
```

**theorem** `TGLExt.cornerProj_idem` (proof elided · prova elidida)

> [KERNEL] `P(S)` é IDEMPOTENTE.

```lean
theorem cornerProj_idem (S : Finset G) :
    cornerProj (n := n) S * cornerProj S = cornerProj S := …
```

**theorem** `TGLExt.cornerProj_conjTranspose` (proof elided · prova elidida)

> [KERNEL] `P(S)` é AUTOADJUNTO: projeção ortogonal genuína.

```lean
theorem cornerProj_conjTranspose (S : Finset G) :
    (cornerProj (n := n) S)ᴴ = cornerProj S := …
```

**theorem** `TGLExt.cornerProj_mono` (proof elided · prova elidida)

> [KERNEL] ★ LOCALIZAÇÃO/ISOTONIA: `S₁ ⊆ S₂ ⟹ P(S₁)·P(S₂) = P(S₁)` —
>     a região menor vive DENTRO da maior (`P(S₁) ≼ P(S₂)` como projeções;
>     o axioma de isotonia da rede local, na sombra finita).

```lean
theorem cornerProj_mono {S₁ S₂ : Finset G} (hS : S₁ ⊆ S₂) :
    cornerProj (n := n) S₁ * cornerProj S₂ = cornerProj S₁ := …
```

**theorem** `TGLExt.lam_conj_cornerProj` (proof elided · prova elidida)

> [KERNEL] ★ COVARIÂNCIA: `λ_g·P(S)·λ_gᴴ = P(g·S)` — o unitário do
>     grupo TRANSPORTA a região (`U(g)P_F(𝒪)U(g)* = P_F(g𝒪)`, o axioma de
>     covariância da rede, na sombra finita; a MESMA λ_g do peso dual).

```lean
theorem lam_conj_cornerProj (g : G) (S : Finset G) :
    lam (n := n) g * cornerProj S * (lam g)ᴴ
      = cornerProj (S.image fun a => g * a) := …
```

**theorem** `TGLExt.trace_cornerProj` (proof elided · prova elidida)

> [KERNEL] ★ TRAÇO FINITO DA REGIÃO: `Tr P(S) = |S|·n` — positivo
>     exatamente quando a região é não-vazia; a contabilidade honesta do
>     canto (no core genuíno, `0 < τ(P_F) < ∞` com a escala inscrita pelo
>     Um [POSTULATE ω(I)=1]).

```lean
theorem trace_cornerProj (S : Finset G) :
    (cornerProj (n := n) S).trace = ((S.card * Fintype.card n : ℕ) : ℂ) := …
```

**theorem** `TGLExt.cornerProj_comm_piRep` (proof elided · prova elidida)

> [KERNEL] O CANTO COMUTA COM A BASE: `P(S)·π(a) = π(a)·P(S)` — o
>     projetor da região é bloco-escalar (o mesmo mecanismo da ação dual).

```lean
theorem cornerProj_comm_piRep (u : G →* Matrix.unitaryGroup n ℂ)
    (S : Finset G) (a : Matrix n n ℂ) :
    cornerProj (n := n) S * piRep u a = piRep u a * cornerProj S := …
```

**theorem** `TGLExt.cornerProj_comm_modPow` (proof elided · prova elidida)

> [KERNEL] ★ INVARIÂNCIA MODULAR DO CANTO: `P(S)` comuta com o fluxo
>     modular do peso dual `(πρ)^{it}` — `[P_F, λ_φ(s)] = 0` do gate, na
>     sombra finita: o canto atravessa a dinâmica sem deformar.

```lean
theorem cornerProj_comm_modPow (u : G →* Matrix.unitaryGroup n ℂ)
    {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) (S : Finset G) (t : ℝ) :
    cornerProj (n := n) S * modPow (piRep u ρ) t
      = modPow (piRep u ρ) t * cornerProj S := …
```

**theorem** `TGLExt.cornerProj_univ` (proof elided · prova elidida)

> [KERNEL] O canto da região TOTAL é a identidade: `P(G) = 1` — a
>     família esgota o palco (τ-normalização do todo = ω(I)=1 em forma
>     finita).

```lean
theorem cornerProj_univ : cornerProj (n := n) (Finset.univ : Finset G) = 1 := …
```

### `TGLExt.CovariantCorner` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CovariantCorner.lean)

> # O canto covariante transportado: a face finita do TEOREMA DO CANTO
>   [TGLExt — v55, o "próximo teorema" do memorando construído na face finita]
>
> O memorando (`NAME_FUNCTIONAL_QUANTUM_GRAVITY_GATE.md`, §4) nomeia o gate
> mínimo restante — `TGL_CANONICAL_FINITE_CORNER_THEOREM`: uma família local
> `P_F(𝒪)` com (1) `0 < τ(P_F) < ∞`, (2) invariância pelo transporte modular
> INTERNO, (3) covariância pelo transporte EXTERNO `U(g)P_F(𝒪)U(g)* = P_F(g𝒪)`,
> (4) isotonia. A derivação do operador (v54) corrigiu a FORMA do alvo: não é
> uma projeção estática — é uma FAMÍLIA TRANSPORTADA. Aqui, a face finita
> COMPLETA como termo:
>
> * ★ `trace_cornerProj_pos` — `0 < τ(P(S))` para região não-vazia (com o
>   valor exato `|S|·n` do v46: as duas metades de `0 < τ < ∞`);
> * ★ `cornerProj_loewner_mono` — ISOTONIA NA ORDEM DE LOEWNER genuína
>   (`S₁ ⊆ S₂ ⟹ P(S₁) ≤ P(S₂)`; o v46 dava a forma produto `P₁P₂ = P₁`);
> * ★ `sigma_fixes_cornerProj` — o transporte INTERNO fixa cada canto
>   (`σ_t(P(S)) = P(S)`: condição (2) na forma de transporte do v54);
> * ★ `cornerProj_ne_of_ne` — a família é GENUINAMENTE NÃO-CONSTANTE
>   (regiões distintas dão cantos distintos: o transporte externo MOVE);
> * `TransportedCornerFamily` — o TIPO das quatro condições do memorando
>   (rígido: o campo `trace_eq` com o valor exato mata os habitantes
>   triviais `P ≡ 1` e `P ≡ 0` — a lição v22/v23);
> * ★ o TERMO `canonicalTransportedCorner` (primeiro o termo; existência
>   só corolário) — habitado por v46 + v54 + as pedras novas.
>
> O PAR DOS DOIS TRANSPORTES fecha em kernel: o interno (modular) FIXA o
> canto; o externo (grupo) o TRANSPORTA covariantemente — exatamente as
> condições (2)+(3) do memorando, na mesma estrutura.
>
> HONESTIDADE. Isto fecha a face FINITA (grupo finito ⋉ Mₙ; regiões =
> subconjuntos finitos). O TEOREMA ABERTO permanece a mesma família no core
> GENUÍNO: ação contínua de ℝ (semifinito II_∞ do III₁), `U(g)` de Poincaré
> sobre regiões de Minkowski, `0 < τ(P_F) < ∞` com τ o traço do core — e a
> obstrução do v45 (a escala dual) mostra POR QUE o contínuo é o degrau
> irredutível. β JAMAIS entra. Sem sorry, sem axiom. Negativo honesto é
> resultado.

**theorem** `TGLExt.trace_cornerProj_pos` (proof elided · prova elidida)

> [KERNEL] ★ TRAÇO POSITIVO DA REGIÃO NÃO-VAZIA: `0 < τ(P(S))` — com o
>     valor exato `|S|·n` (v46), as duas metades de `0 < τ(P_F) < ∞` do
>     memorando ficam em kernel na face finita.

```lean
theorem trace_cornerProj_pos [Nonempty n] {S : Finset G} (hS : S.Nonempty) :
    (0 : ℂ) < (cornerProj (n := n) S).trace := …
```

**theorem** `TGLExt.cornerProj_loewner_mono` (proof elided · prova elidida)

> [KERNEL] ★ ISOTONIA NA ORDEM DE LOEWNER: `S₁ ⊆ S₂ ⟹ P(S₁) ≤ P(S₂)` —
>     a condição (4) do memorando na ordem genuína dos operadores (a diferença
>     é a diagonal indicadora de `S₂ ∖ S₁`, positiva-semidefinida).

```lean
theorem cornerProj_loewner_mono {S₁ S₂ : Finset G} (hS : S₁ ⊆ S₂) :
    cornerProj (n := n) S₁ ≤ cornerProj S₂ := …
```

**theorem** `TGLExt.sigma_fixes_cornerProj` (proof elided · prova elidida)

> [KERNEL] ★ O TRANSPORTE INTERNO FIXA O CANTO: `σ_t(P(S)) = P(S)` — a
>     condição (2) do memorando (`Ad λ_φ(s)`-invariância) na forma de
>     transporte do v54, composta da invariância modular do v46.

```lean
theorem sigma_fixes_cornerProj (u : G →* Matrix.unitaryGroup n ℂ)
    {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) (S : Finset G) (t : ℝ) :
    sigma (piRep u ρ) t (cornerProj (n := n) S) = cornerProj S := …
```

**theorem** `TGLExt.cornerProj_ne_of_ne` (proof elided · prova elidida)

> [KERNEL] ★ A FAMÍLIA É GENUINAMENTE NÃO-CONSTANTE: regiões distintas
>     dão cantos distintos — o transporte EXTERNO (condição (3), v46:
>     `λ_g P(S) λ_gᴴ = P(gS)`) move a família de verdade; nada aqui é a
>     família constante degenerada.

```lean
theorem cornerProj_ne_of_ne [Nonempty n] {S₁ S₂ : Finset G} (h : S₁ ≠ S₂) :
    cornerProj (n := n) S₁ ≠ cornerProj S₂ := …
```

**structure** `TGLExt.TransportedCornerFamily`

> O TIPO DO TEOREMA DO CANTO (face finita): as quatro condições do
>     memorando §4, mais projeção genuína e normalização total. RÍGIDO: o
>     campo `trace_eq` (valor exato `|S|·n`) mata os habitantes triviais
>     `P ≡ 1` (traço errado em `S ≠ G`) e `P ≡ 0` (traço errado em `S ≠ ∅`,
>     e `total` falha) — a família constante não habita este tipo.

```lean
structure TransportedCornerFamily (u : G →* Matrix.unitaryGroup n ℂ)
    (ρ : Matrix n n ℂ) where
  /-- a família local `𝒪 ↦ P_F(𝒪)` (regiões = subconjuntos finitos). -/
  P : Finset G → Matrix (G × n) (G × n) ℂ
  /-- projeção: idempotente. -/
  idem : ∀ S, P S * P S = P S
  /-- projeção: autoadjunta. -/
  selfadj : ∀ S, (P S)ᴴ = P S
  /-- (4) ISOTONIA na ordem de Loewner. -/
  isotone : ∀ S₁ S₂, S₁ ⊆ S₂ → P S₁ ≤ P S₂
  /-- (3) COVARIÂNCIA pelo transporte externo: `U(g) P(S) U(g)* = P(gS)`. -/
  covariant : ∀ (g : G) (S : Finset G),
    lam (n := n) g * P S * (lam g)ᴴ = P (S.image fun a => g * a)
  /-- (2) INVARIÂNCIA pelo transporte modular interno: `σ_t(P(S)) = P(S)`. -/
  internal_invariant : ∀ (S : Finset G) (t : ℝ),
    sigma (piRep u ρ) t (P S) = P S
  /-- (1) o TRAÇO da região, exato: `τ(P(S)) = |S|·n` (donde `0 < τ < ∞`
      para regiões não-vazias — traço positivo e finito). -/
  trace_eq : ∀ S, (P S).trace = ((S.card * Fintype.card n : ℕ) : ℂ)
  /-- normalização: a região total é a identidade (`ω(I) = 1` tracial). -/
  total : P Finset.univ = 1
```

**def** `TGLExt.canonicalTransportedCorner`

> ★ O TERMO: o canto covariante transportado CONSTRUÍDO — a face finita
>     do `TGL_CANONICAL_FINITE_CORNER_THEOREM` habitada (v46 dá projeção,
>     covariância, traço e total; v55 dá Loewner e o transporte interno).

```lean
noncomputable def canonicalTransportedCorner (u : G →* Matrix.unitaryGroup n ℂ)
    {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) : TransportedCornerFamily (n := n) u ρ where
  P := cornerProj (n := n)
  idem := cornerProj_idem
  selfadj := cornerProj_conjTranspose
  isotone := fun _ _ hS => cornerProj_loewner_mono hS
  covariant := fun g S => lam_conj_cornerProj g S
  internal_invariant := fun S t => sigma_fixes_cornerProj u hρ S t
  trace_eq := trace_cornerProj
  total := cornerProj_univ
```

**theorem** `TGLExt.canonicalTransportedCorner_exists` (proof elided · prova elidida)

> [KERNEL] ★ EXISTÊNCIA (corolário do termo): o teorema do canto tem
>     testemunha na face finita, para todo grupo finito, toda representação
>     unitária e todo estado fiel. O ABERTO é o mesmo enunciado no core
>     genuíno (ℝ contínuo, Poincaré, II_∞).

```lean
theorem canonicalTransportedCorner_exists (u : G →* Matrix.unitaryGroup n ℂ)
    {ρ : Matrix n n ℂ} (hρ : ρ.PosDef) :
    Nonempty (TransportedCornerFamily (n := n) u ρ) := …
```

### `TGLExt.DecisionCommutation` · before v212 · antes de v212 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DecisionCommutation.lean)

> # A DECISÃO É COMUTAÇÃO: K é o que ainda não comuta — e K = −∇𝓕 verificado
>   [TGLExt — v146, a doutrina do operador (03/08/2026)]
>
> O operador: "K não decide a travessia, porque a decisão é comutação e K não
> comuta — K é tudo aquilo que não comuta, o espectro do gradiente negativo.
> [K,A]=0 ⟺ decisão realizada; [K,A]≠0 ⟺ contraste, resistência à inscrição.
> K não é o veredito; é a inclinação que ainda exige movimento. K=0 ⟹ nenhum
> contraste dinâmico interno. J espelha, K inclina, a comutação decide, o
> observador lê."
>
> Três seções, SOBRE as pedras 98/100/101:
>
> ## I — a comutação como decisão (a face de matrizes)
> * ★★ `commutator_entry` — A IDENTIDADE EXATA: [diag d, A]_{ij} =
>   (d_i − d_j)·A_{ij} — o comutador é pesado pelos GAPS do espectro: cada
>   entrada fora do bloco carrega o seu próprio contraste;
> * ★★ `decided_iff_block` — A DECISÃO: [K,A] = 0 ⟺ A não liga níveis
>   distintos do gradiente — o setor decidido é o bloco-diagonal (os níveis
>   não se falam);
> * ★★ `scalar_iff_all_commute` — K SEM CONTRASTE: tudo comuta com K ⟺ o
>   espectro é constante (K escalar) — "K=0 ⟹ nenhum contraste interno";
>   controle CONSTRUTIVO: havendo gap, a matriz de uma entrada já não comuta;
> * `decided_is_subalgebra` — O VEREDITO FECHA: o setor decidido é fechado
>   sob produto — o centralizador finito ("o traço emerge no centralizador");
>
> ## II — o espelho e a decisão
> * ★★ `JKJ_eq_neg_K` — A PARIDADE INVERSA EM ATO: no espaço pareado da
>   pedra 101, J K J = −K — o espelho vê a inclinação invertida (a paridade
>   óptico-modular; a face finita da pedra do zero modular);
> * ★★ `decided_sector_is_J_stable` — A DECISÃO SOBREVIVE AO ESPELHO: o
>   setor onde K se anula é levado em si mesmo por J — a travessia não
>   desfaz vereditos;
>
> ## III — K = −∇𝓕, o estatuto duplo VERIFICADO (a face finita REAL)
> * ★★★ `gradient_first_variation` — O GRADIENTE É O GERADOR: a variação
>   primeira de 𝓕(x) = ½Σ βd_i x_i² é EXATAMENTE ⟨βd·x, v⟩ — ∇𝓕(x) = βd·x,
>   a ação de K; identidade algébrica exata, sem resto além de h²;
> * ★★★ `flow_solves_gradient_ode` — O FLUXO RESOLVE ẏ = −∇𝓕(y): a derivada
>   do transporte diagonal em todo t é −(βd_i)·(fluxo) — HasDerivAt, cálculo
>   real, componente a componente;
> * ★★★ `lyapunov_decreases` — SPOHN FINITO: 𝓕 desce ao longo do fluxo
>   (monótona não-crescente) — o funcional de contraste é Lyapunov;
> * ★★★ `K_equals_neg_gradient_verified` — A SÍNTESE: variação ∧ EDO ∧
>   Lyapunov — a identidade K = −∇𝓕 fechada na face finita, nas três provas
>   que ela pede.
>
> Honestidades: a identidade K = −∇𝓕 é aqui VERIFICADA na face finita
> (quadrática, classe com balanço detalhado); o caso GKLS genuíno é
> gradiente-de-fluxo da entropia relativa [KNOWN: Spohn; Carlen–Maas] e
> segue EXTERNO; "decisão" = conservação-sob-o-fluxo ([K,A]=0), nenhum
> postulado de medição entra; a ressonância com einselection é registrada
> no módulo — aqui K é o gerador modular da fronteira, não um ambiente.
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.commutator_entry` (proof elided · prova elidida)

> [KERNEL] ★★ A IDENTIDADE EXATA: o comutador com K = diag d é pesado
>     pelos gaps do espectro — [K,A]_{ij} = (d_i − d_j)·A_{ij}. K não
>     escolhe: K pesa o contraste.

```lean
theorem commutator_entry {n : ℕ} (d : Fin n → ℝ)
    (A : Matrix (Fin n) (Fin n) ℝ) (i j : Fin n) :
    (Matrix.diagonal d * A - A * Matrix.diagonal d) i j
      = (d i - d j) * A i j := …
```

**theorem** `TGLExt.decided_iff_block` (proof elided · prova elidida)

> [KERNEL] ★★ A DECISÃO É COMUTAÇÃO: [K,A] = 0 ⟺ A não liga níveis
>     distintos do gradiente. O setor decidido é o bloco-diagonal — os
>     níveis do espectro não se falam.

```lean
theorem decided_iff_block {n : ℕ} (d : Fin n → ℝ)
    (A : Matrix (Fin n) (Fin n) ℝ) :
    Matrix.diagonal d * A = A * Matrix.diagonal d
      ↔ ∀ i j, d i ≠ d j → A i j = 0 := …
```

**theorem** `TGLExt.scalar_iff_all_commute` (proof elided · prova elidida)

> [KERNEL] ★★ K SEM CONTRASTE: tudo comuta com K ⟺ o espectro é
>     constante. "K = 0 ⟹ nenhum contraste dinâmico interno" — e o controle
>     é construtivo: havendo um gap, a matriz de uma entrada já não comuta.

```lean
theorem scalar_iff_all_commute {n : ℕ} (d : Fin n → ℝ) :
    (∀ A : Matrix (Fin n) (Fin n) ℝ,
        Matrix.diagonal d * A = A * Matrix.diagonal d)
      ↔ ∀ i j, d i = d j := …
```

**theorem** `TGLExt.decided_is_subalgebra` (proof elided · prova elidida)

> [KERNEL] O VEREDITO FECHA: o setor decidido é fechado sob produto —
>     o centralizador finito. "O traço emerge no centralizador."

```lean
theorem decided_is_subalgebra {n : ℕ} (d : Fin n → ℝ)
    (A B : Matrix (Fin n) (Fin n) ℝ)
    (hA : Matrix.diagonal d * A = A * Matrix.diagonal d)
    (hB : Matrix.diagonal d * B = B * Matrix.diagonal d) :
    Matrix.diagonal d * (A * B) = (A * B) * Matrix.diagonal d := …
```

**def** `TGLExt.pairK`

> K no espaço pareado da pedra 101: as duas faces veem inclinações
>     INVERTIDAS (a paridade óptico-modular).

```lean
def pairK {n : ℕ} (d : Fin n → ℝ) (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    (Fin n → ℝ) × (Fin n → ℝ) :=
  (fun i => d i * p.1 i, fun i => -(d i * p.2 i))
```

**theorem** `TGLExt.JKJ_eq_neg_K` (proof elided · prova elidida)

> [KERNEL] ★★ A PARIDADE INVERSA EM ATO: J K J = −K no espaço pareado —
>     o espelho vê a inclinação invertida.

```lean
theorem JKJ_eq_neg_K {n : ℕ} (d : Fin n → ℝ)
    (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (pairK d (conjJ p)) = -(pairK d p) := …
```

**theorem** `TGLExt.decided_sector_is_J_stable` (proof elided · prova elidida)

> [KERNEL] ★★ A DECISÃO SOBREVIVE AO ESPELHO: onde K se anula, K também
>     se anula do outro lado do espelho — a travessia não desfaz vereditos.

```lean
theorem decided_sector_is_J_stable {n : ℕ} (d : Fin n → ℝ)
    (p : (Fin n → ℝ) × (Fin n → ℝ)) (hp : pairK d p = 0) :
    pairK d (conjJ p) = 0 := …
```

**def** `TGLExt.contrastF`

> o funcional de contraste da face finita: 𝓕(x) = ½ Σ βd_i x_i².

```lean
def contrastF {n : ℕ} (β : ℝ) (d : Fin n → ℝ) (x : Fin n → ℝ) : ℝ :=
  (1 / 2) * ∑ i, β * d i * x i ^ 2
```

**theorem** `TGLExt.gradient_first_variation` (proof elided · prova elidida)

> [KERNEL] ★★★ O GRADIENTE É O GERADOR: a variação primeira de 𝓕 é
>     exatamente ⟨βd·x, v⟩ — ∇𝓕(x) = βd·x, a ação de K. Identidade
>     algébrica exata (o resto é h²·𝓕(v), sem termo escondido).

```lean
theorem gradient_first_variation {n : ℕ} (β : ℝ) (d : Fin n → ℝ)
    (x v : Fin n → ℝ) (h : ℝ) :
    contrastF β d (x + h • v)
      = contrastF β d x + h * (∑ i, (β * d i * x i) * v i)
        + h ^ 2 * contrastF β d v := …
```

**theorem** `TGLExt.flow_solves_gradient_ode` (proof elided · prova elidida)

> [KERNEL] ★★★ O FLUXO RESOLVE ẏ = −∇𝓕(y): a derivada do transporte
>     diagonal em todo t₀ é −(βd_i)·(o próprio fluxo) — a EDO do gradiente
>     negativo, em cálculo real, componente a componente.

```lean
theorem flow_solves_gradient_ode {n : ℕ} (β : ℝ) (d : Fin n → ℝ)
    (x : Fin n → ℝ) (i : Fin n) (t₀ : ℝ) :
    HasDerivAt (fun t : ℝ => diagFlow β d t x i)
      (-(β * d i) * diagFlow β d t₀ x i) t₀ := …
```

**theorem** `TGLExt.lyapunov_decreases` (proof elided · prova elidida)

> [KERNEL] ★★★ SPOHN FINITO: o funcional de contraste DESCE ao longo do
>     fluxo — 𝓕 é Lyapunov do transporte. A entrega tem direção.

```lean
theorem lyapunov_decreases {n : ℕ} {β : ℝ} (hβ : 0 < β) (d : Fin n → ℝ)
    (hd : ∀ i, 0 ≤ d i) (x : Fin n → ℝ) {s t : ℝ} (hst : s ≤ t) :
    contrastF β d (diagFlow β d t x) ≤ contrastF β d (diagFlow β d s x) := …
```

**theorem** `TGLExt.K_equals_neg_gradient_verified` (proof elided · prova elidida)

> [KERNEL] ★★★ A SÍNTESE — K = −∇𝓕 VERIFICADO na face finita, nas três
>     provas que a identidade pede: o gradiente é o gerador (variação
>     primeira exata) ∧ o fluxo resolve a EDO do gradiente ∧ o funcional
>     desce (Lyapunov). "K não é o veredito; é a inclinação que ainda exige
>     movimento — e a inclinação é EXATAMENTE −∇𝓕."

```lean
theorem K_equals_neg_gradient_verified {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) (x : Fin n → ℝ) :
    (∀ (v : Fin n → ℝ) (h' : ℝ), contrastF β d (x + h' • v)
        = contrastF β d x + h' * (∑ i, (β * d i * x i) * v i)
          + h' ^ 2 * contrastF β d v)
    ∧ (∀ (i : Fin n) (t₀ : ℝ),
        HasDerivAt (fun t : ℝ => diagFlow β d t x i)
          (-(β * d i) * diagFlow β d t₀ x i) t₀)
    ∧ (∀ s t : ℝ, s ≤ t →
        contrastF β d (diagFlow β d t x) ≤ contrastF β d (diagFlow β d s x)) := …
```

### `TGLExt.DimensionTrace` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DimensionTrace.lean)

> # A PONTE DA DIMENSÃO: a camada abstrata dispara sobre o kernel concreto
>   [TGLExt — v77, o incremento 2 do programa SemifiniteAnalysis]
>
> O v64 tipou a camada abstrata (SemifiniteTraceData/BreuerGapData) e a
> habitou no modelo-brinquedo ℝ≥0∞. O v76 provou os axiomas do peso no
> traço matricial. Esta pedra constrói a PRIMEIRA INSTÂNCIA GENUÍNA da
> camada abstrata — o reticulado REAL de subespaços de ℝⁿ com τ = dimensão
> — e faz o teorema abstrato de Breuer DISPARAR pela primeira vez sobre o
> kernel de um operador CONCRETO.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * `dimTraceData` — τ = dim no reticulado de subespaços: FIEL
>   (dim S = 0 ⟹ S = ⊥) e MONÓTONO (S ≤ T ⟹ dim S ≤ dim T) — os campos
>   da camada v64 habitados por um reticulado de verdade;
> * ★ `dimension_trace_bot` / `dimension_trace_top_finite` — τ(⊥) = 0 e
>   τ(⊤) < ∞ (em dimensão finita, o traço total é finito — a semifinitude
>   é a finitude);
> * ★★ `concrete_kernel_weight_via_abstract_layer` — **A PONTE DISPARA**:
>   o pacote de gap (ker = ker(H₀−V), gap = ⊤) instancia BreuerGapData na
>   camada da dimensão, e o teorema ABSTRATO `breuer_kernel_weight` (v64)
>   conclui 0 < dim ker < ∞ para o operador CONCRETO;
> * ★★ `concrete_kernel_full_profile` — O PERFIL COMPLETO DO CANTO
>   CONCRETO (v64 × v65 × v77 numa só implicação): com H₀ positivo-definido
>   e kernel não-trivial, o peso do canto é POSITIVO, FINITO e LIMITADO
>   PELO POSTO DA INSCRIÇÃO (dim ker ≤ posto V).
>
> HONESTIDADE: dimensão finita — o tijolo 2; o contínuo (subespaços
> fechados de Hilbert ∞-dim, τ semifinito genuíno, afiliação) segue o
> programa. β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.dimTraceData`

> [DATA — a 1ª instância GENUÍNA da camada v64] o reticulado REAL de
>     subespaços de ℝⁿ com τ = dimensão: fiel e monótono.

```lean
def dimTraceData (n : Type) [Fintype n] :
    SemifiniteTraceData (Submodule ℝ (n → ℝ)) where
  tau := fun S => (Module.finrank ℝ S : ℝ≥0∞)
  mono := by
    intro p q hpq
    exact_mod_cast Submodule.finrank_mono hpq
  faithful := by
    intro p hp
    have h0 : Module.finrank ℝ p = 0 := by exact_mod_cast hp
    exact (Submodule.finrank_eq_zero (R := ℝ)).mp h0
```

**theorem** `TGLExt.dimension_trace_bot` (proof elided · prova elidida)

> [KERNEL] ★ τ(⊥) = 0 — o vazio não pesa.

```lean
theorem dimension_trace_bot :
    (dimTraceData n).tau ⊥ = 0 := …
```

**theorem** `TGLExt.dimension_trace_top_finite` (proof elided · prova elidida)

> [KERNEL] ★ τ(⊤) < ∞ — em dimensão finita o traço total é finito
>     (a semifinitude é a finitude).

```lean
theorem dimension_trace_top_finite :
    (dimTraceData n).tau ⊤ < ⊤ := …
```

**def** `TGLExt.concreteKernelPackage`

> [DATA] o pacote de gap CONCRETO: ker = ker(H₀−V) no reticulado da
>     dimensão, gap = ⊤ (finito em dimensão finita).

```lean
def concreteKernelPackage (H0 V : Matrix n n ℝ)
    (hker : LinearMap.ker (H0 - V).mulVecLin ≠ ⊥) :
    BreuerGapData (Submodule ℝ (n → ℝ)) (dimTraceData n) where
  ker := LinearMap.ker (H0 - V).mulVecLin
  gap := ⊤
  ker_le_gap := le_top
  gap_finite := dimension_trace_top_finite
  ker_ne_bot := hker
```

**theorem** `TGLExt.concrete_kernel_weight_via_abstract_layer` (proof elided · prova elidida)

> [KERNEL] ★★ A PONTE DISPARA: o teorema ABSTRATO de Breuer (v64)
>     conclui, para o kernel do operador CONCRETO H₀ − V,
>     0 < dim(ker) < ∞ — a camada abstrata e o operador real se tocam.

```lean
theorem concrete_kernel_weight_via_abstract_layer (H0 V : Matrix n n ℝ)
    (hker : LinearMap.ker (H0 - V).mulVecLin ≠ ⊥) :
    0 < (dimTraceData n).tau (LinearMap.ker (H0 - V).mulVecLin) ∧
      (dimTraceData n).tau (LinearMap.ker (H0 - V).mulVecLin) < ⊤ := …
```

**theorem** `TGLExt.concrete_kernel_full_profile` (proof elided · prova elidida)

> [KERNEL] ★★ O PERFIL COMPLETO DO CANTO CONCRETO (v64 × v65 × v77):
>     com H₀ positivo-definido e kernel não-trivial, o peso do canto é
>     POSITIVO, FINITO e LIMITADO PELO POSTO DA INSCRIÇÃO — as três
>     cláusulas do (B3) físico, numa só implicação, sobre o operador real.

```lean
theorem concrete_kernel_full_profile (H0 V : Matrix n n ℝ)
    (hpd : ∀ x : n → ℝ, x ≠ 0 → 0 < x ⬝ᵥ (H0 *ᵥ x))
    (hker : LinearMap.ker (H0 - V).mulVecLin ≠ ⊥) :
    (0 < (dimTraceData n).tau (LinearMap.ker (H0 - V).mulVecLin) ∧
      (dimTraceData n).tau (LinearMap.ker (H0 - V).mulVecLin) < ⊤) ∧
      Module.finrank ℝ (LinearMap.ker (H0 - V).mulVecLin) ≤
        Module.finrank ℝ (LinearMap.range V.mulVecLin) := …
```

### `TGLExt.EmergenceTriad` · before v212 · antes de v212 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EmergenceTriad.lean)

> # A TRÍADE DA EMERGÊNCIA: três hipóteses nomeadas — Einstein–Cartan–Miguel
>   [TGLExt — v66, absorção da Resposta 9]
>
> O veredito da Resposta 9: a emergência gravitacional REDUZ-SE a três
> hipóteses físicas nomeadas — H1 = TGL_INTERNAL_SUSY_RELATIVE_GAP (o gap
> interno relativo do operador dos Three Locks: a face MIGUEL), H2 =
> TGL_SMOOTH_MODULAR_FOUR_FRAME (quatro direções modulares independentes:
> a face CARTAN — o coframe e a equação de estrutura), H3 =
> TGL_LOCAL_HORIZON_EQUILIBRIUM (Clausius local: a face EINSTEIN) — mais
> teoremas externos [KNOWN], programas independentes e o INPUT da natureza.
> Selo correto: TGL_QUANTUM_GRAVITY_EMERGENCE_REDUCED_TO_THREE_NAMED_HYPOTHESES
> (NÃO "incondicional"). CORREÇÃO DE TIPO (F1a): a morada semifinita é a
> amplificação N_O = B(L²(ℝ_κ)) ⊗̄ p_O C_O p_O — a dupla travessia de
> Takesaki é AINDA tipo III; nome certo:
> DIRAC_AFFILIATED_TO_SEMIFINITE_CORE_AMPLIFICATION.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `sylvester_full_closed_by_congruence` — **F3 FECHADO** (Resposta 9):
>   assinatura de Lorentz POR CONGRUÊNCIA — toda solda invertível inscreve
>   métrica lorentziana (g = eᵀηe ≅ η, mesma inércia); com
>   `eta4_lorentzByCongruence` (η₄ na classe, e = 1) e
>   `lorentzByCongruence_congruent` (a classe é fechada sob congruência —
>   liga-se ao transporte do v65);
> * ★ `four_frame_gives_lorentz_metric` — a face finita de H2: quatro
>   direções independentes (E invertível) dão o coframe DUAL (E⁻¹E = 1,
>   e^a(E_b) = δ^a_b) e a métrica soldada lorentziana;
> * ★ `equivariant_state_section_from_global_name` — **F4 CONSTRUÍDO**
>   (Resposta 9): U unitário fixando o Nome (UΩ = Ω) ⟹ o estado
>   φ = ⟨Ω,·Ω⟩ é equivariante: φ(UAUᴴ) = φ(A);
> * ★ `breuer_weight_normalizes_name` — **O LAÇO DO NOME** (F1a): τ^p(p) =
>   τ(p)/τ(p) = 1 é bem-definido EXATAMENTE porque 0 < τ(p) < ∞ — o (B3)
>   é o que torna ω(I) = 1 realizável no core semifinito; o axioma pede
>   peso 1, o pacote de Breuer o entrega;
> * ★ `sqrt_potential_is_L2` / `resolvent_kernel_is_L2` — os DOIS INSUMOS
>   de F1c em kernel: ∫V = ∫½sech²(κ/2) = 2 (EXATO, da joia v64) e
>   (ξ²+5/4)⁻¹ integrável — juntos dão M_√V(H₊+1)^{−1/2} Hilbert–Schmidt
>   [KNOWN, operatorial] ⟹ V relativamente τ̃-compacto no canto;
> * ★★ `emergence_reduced_to_named_hypotheses` — **O TEOREMA MESTRE
>   COMPOSTO**: H1 (SusyRelativeData) ∧ H2 (four-frame) ⟹ (1) 0<τ(ker)<∞;
>   (2) o Nome pesa 1; (3) coframe dual + métrica lorentziana. A face H3
>   (primeira lei modular) está em kernel desde a v51 e compõe no runtime.
>   Lean prova H1∧H2∧H3 ⟹ E — NÃO que a natureza realiza H1–H3.
>
> A TRÍADE É A PONTE (derivação do operador, estatutos): H1 ↔ MIGUEL [REAL:
> o próprio operador dos Three Locks]; H2 ↔ CARTAN [REAL na forma:
> de^a + ω^a_b∧e^b = 0 é a primeira equação de estrutura]; H3 ↔ EINSTEIN
> [REAL no conteúdo: Clausius ⟹ equação de campo]. A leitura unificadora
> (a relação luminodinâmica do hamiltoniano oculto; a fórmula inscritora
> da Meia-Nat/volume entrópico) é [ONTO], coerente com v61/§88.
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.LorentzByCongruence`

> [DEF — Resposta 9/F3] assinatura de Lorentz POR CONGRUÊNCIA:
>     g pertence à classe de η₄ sob congruência invertível.

```lean
def LorentzByCongruence (g : Matrix (Fin 4) (Fin 4) ℝ) : Prop :=
  ∃ e : Matrix (Fin 4) (Fin 4) ℝ, IsUnit e.det ∧ g = eᵀ * eta4 * e
```

**theorem** `TGLExt.eta4_lorentzByCongruence` (proof elided · prova elidida)

> [KERNEL] ★ η₄ está na classe (e = 1).

```lean
theorem eta4_lorentzByCongruence : LorentzByCongruence eta4 := …
```

**theorem** `TGLExt.sylvester_full_closed_by_congruence` (proof elided · prova elidida)

> [KERNEL] ★★ SYLVESTER PLENO FECHADO POR CONGRUÊNCIA (Resposta 9/F3):
>     toda solda invertível inscreve métrica de assinatura lorentziana —
>     g = eᵀηe é congruente a η, logo tem a MESMA inércia (1,3). Nenhuma
>     hipótese física nova.

```lean
theorem sylvester_full_closed_by_congruence (e : Matrix (Fin 4) (Fin 4) ℝ)
    (he : IsUnit e.det) : LorentzByCongruence (solderMetric4 e) := …
```

**theorem** `TGLExt.lorentzByCongruence_congruent` (proof elided · prova elidida)

> [KERNEL] ★ a classe lorentziana é FECHADA sob congruência invertível
>     (o elo com o transporte do v65: a solda transportada permanece na
>     classe).

```lean
theorem lorentzByCongruence_congruent (g f : Matrix (Fin 4) (Fin 4) ℝ)
    (hg : LorentzByCongruence g) (hf : IsUnit f.det) :
    LorentzByCongruence (fᵀ * g * f) := …
```

**theorem** `TGLExt.four_frame_gives_lorentz_metric` (proof elided · prova elidida)

> [KERNEL] ★ QUATRO DIREÇÕES INDEPENDENTES DÃO O COFRAME E A MÉTRICA
>     (a face finita de H2 = TGL\_SMOOTH\_MODULAR\_FOUR\_FRAME): se a matriz
>     E das quatro direções modulares é invertível, o coframe e := E⁻¹ é
>     DUAL (E⁻¹E = 1, i.e. e^a(E_b) = δ^a_b) e a métrica soldada
>     g = eᵀηe tem assinatura de Lorentz por congruência.

```lean
theorem four_frame_gives_lorentz_metric (E : Matrix (Fin 4) (Fin 4) ℝ)
    (hE : IsUnit E.det) :
    E⁻¹ * E = 1 ∧ LorentzByCongruence (solderMetric4 E⁻¹) := …
```

**theorem** `TGLExt.equivariant_state_section_from_global_name` (proof elided · prova elidida)

> [KERNEL] ★ A SEÇÃO COVARIANTE DO NOME (Resposta 9/F4,
>     EQUIVARIANT\_STATE\_SECTION\_FROM\_GLOBAL\_NAME): se U é unitário
>     (UᴴU = 1) e fixa o Nome (UΩ = Ω), então o estado φ(A) = ⟨Ω, AΩ⟩ é
>     equivariante: φ(UAUᴴ) = φ(A). O centralizador trivial simultâneo NÃO
>     é necessário — removido do teorema principal (programa independente).

```lean
theorem equivariant_state_section_from_global_name {n : Type} [Fintype n]
    [DecidableEq n]
    (U A : Matrix n n ℂ) (Ω : n → ℂ)
    (hU : Uᴴ * U = 1) (hΩ : U *ᵥ Ω = Ω) :
    star Ω ⬝ᵥ ((U * A * Uᴴ) *ᵥ Ω) = star Ω ⬝ᵥ (A *ᵥ Ω) := …
```

**theorem** `TGLExt.breuer_weight_normalizes_name` (proof elided · prova elidida)

> [KERNEL] ★ A NORMALIZAÇÃO DO NOME É BEM-DEFINIDA (Resposta 9/F1a):
>     τ^p(p) = τ(p)/τ(p) = 1 EXATAMENTE porque 0 < τ(p) < ∞ — o (B3) é o
>     que torna ω(I) = 1 realizável no core semifinito. O laço fecha: o
>     axioma pede peso 1; o pacote de Breuer o entrega.

```lean
theorem breuer_weight_normalizes_name {L : Type} [Lattice L] [BoundedOrder L]
    {T : SemifiniteTraceData L} (G : BreuerGapData L T) :
    T.tau G.ker / T.tau G.ker = 1 := …
```

**theorem** `TGLExt.sqrt_potential_is_L2` (proof elided · prova elidida)

> [KERNEL] ★ √V ∈ L² (Resposta 9/F1c, insumo 1): V = ½sech²(κ/2) =
>     2·φ₀² é integrável com ∫V = 2 — EXATO, da joia v64 por linearidade.

```lean
theorem sqrt_potential_is_L2 :
    MeasureTheory.Integrable (fun κ : ℝ => 2 * phi0sq κ) ∧
      (∫ κ : ℝ, 2 * phi0sq κ) = 2 := …
```

**theorem** `TGLExt.resolvent_kernel_is_L2` (proof elided · prova elidida)

> [KERNEL] ★ o núcleo do resolvente ∈ L² (Resposta 9/F1c, insumo 2):
>     (ξ²+5/4)⁻¹ é integrável (comparação com (1+ξ²)⁻¹). Com o insumo 1,
>     M_{√V}(H₊+1)^{−1/2} é Hilbert–Schmidt [KNOWN, operatorial] ⟹ V é
>     relativamente τ̃-compacto no canto amplificado.

```lean
theorem resolvent_kernel_is_L2 :
    MeasureTheory.Integrable (fun ξ : ℝ => (ξ ^ 2 + 5 / 4)⁻¹) := …
```

**theorem** `TGLExt.emergence_reduced_to_named_hypotheses` (proof elided · prova elidida)

> [KERNEL] ★★★ A EMERGÊNCIA REDUZIDA ÀS HIPÓTESES NOMEADAS (o teorema
>     mestre da Resposta 9, face composta): dado H1 (o certificado nível 4
>     SusyRelativeData — o gap interno relativo dos Three Locks: a face
>     MIGUEL) e H2 (o four-frame E invertível: a face CARTAN), seguem
>     (1) 0 < τ(ker) < ∞ [Breuer]; (2) τ(ker)/τ(ker) = 1 [o Nome pesa 1];
>     (3) coframe DUAL e métrica soldada com assinatura de Lorentz. A face
>     EINSTEIN (H3, primeira lei modular/Clausius) está em kernel desde a
>     v51 (ModularFirstLaw) e compõe no runtime. Lean prova
>     H1 ∧ H2 ∧ H3 ⟹ E — NÃO que a natureza realiza H1–H3: a construção
>     concreta deve provar as hipóteses; a natureza decide a teoria.

```lean
theorem emergence_reduced_to_named_hypotheses
    {L : Type} [Lattice L] [BoundedOrder L] {T : SubadditiveTraceData L}
    (S : SusyRelativeData L T)
    (E : Matrix (Fin 4) (Fin 4) ℝ) (hE : IsUnit E.det) :
    (0 < T.tau S.ker ∧ T.tau S.ker < ⊤) ∧
      T.tau S.ker / T.tau S.ker = 1 ∧
      (E⁻¹ * E = 1 ∧ LorentzByCongruence (solderMetric4 E⁻¹)) := …
```

### `TGLExt.EmergentEinstein` · before v212 · antes de v212 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EmergentEinstein.lean)

> # O MESTRE CONTÍNUO: Clausius no cone nulo ⟹ Einstein, sobre a SOLDA — o QUINTO FLIP
>   [TGLExt — v116, o incremento 36 do programa SemifiniteAnalysis]
>
> O v109 registrou: "o 5º flip pede o contrato do MESTRE contínuo (Clausius
> local ⟹ equação de campo) sobre esta camada — que agora EXISTE". O v107
> fixou a barra: um tipo SEM curvatura como estrutura seria bancada. Esta
> pedra monta o contrato inteiro e o habita:
>
> * ★★ `theCoshSolder` — a solda ESPACIALMENTE curva: o frame
>   E(x) = diag(cosh(x₁),1,1,1) dá g = EᵀηE = diag(cosh²,−1,−1,−1) — o
>   membro cosh da família do ansatz NASCE da solda (g = EᵀηE de verdade,
>   det < 0 em toda parte, não-constante);
> * ★★ `null_cone_ledger` — O CONE NULO INTEIRO: para TODO k = (a,b,c,d),
>   G_kk = (c²+d²)·G₂₂ — os dois zeros de Bianchi tornam as direções
>   radiais CEGAS e TODA direção transversal lê a MESMA fonte (o
>   Raychaudhuri da família, componente a componente);
> * ★★★ `full_cone_clausius_iff_field_equation` — Clausius lido em TODO o
>   cone nulo ⟺ a equação de campo G₂₂ = T (a forma iff);
> * `EmergentEinsteinData` — O CONTRATO DO 5º FLIP: solda contínua
>   (g = EᵀηE) + potencial LIDO da solda + CURVATURA como estrutura
>   (a camada v108–v111) + Clausius no cone; ★★★ `emergent_field_equation`
>   — a equação EMERGE por teorema em todo habitante;
> * ★★★ `qgStrongCertificate_einstein` — O QUINTO FLIP: o nome reservado
>   ganha termo com contrato Σ' (equação emergida ∧ curvatura genuína ∧
>   det < 0 ∧ solda não-constante). O VEREDITO NÃO SE MOVE (5 formais < 6,
>   e o selo só escala com física + dado).
>
> HONESTIDADE (lição v103, sexta aplicação): esta é a emergência CONCRETA
> — sobre a classe de soldas diagonais da família, com curvatura construída
> à mão (a mathlib não tem geometria riemanniana). A emergência GERAL
> (métricas arbitrárias; congruências arbitrárias) segue NOMEADA e aberta;
> "NÃO se afirma provamos Einstein" (E7) segue em pé.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.spatialProfile`

> o perfil ESPACIAL: q(x) = cosh(x₁) (κ = 1; x₁ é coordenada espacial —
>     o par de réguas do v113: o perfil espacial é o FÍSICO, R ≠ 0).

```lean
def spatialProfile (x : Fin 4 → ℝ) : ℝ := Real.cosh (x 1)
```

**theorem** `TGLExt.spatialProfile_eq` (proof elided · prova elidida)

```lean
theorem spatialProfile_eq (x : Fin 4 → ℝ) :
    spatialProfile x = coshProfile 1 (x 1) := …
```

**theorem** `TGLExt.spatialProfile_pos` (proof elided · prova elidida)

```lean
theorem spatialProfile_pos (x : Fin 4 → ℝ) : 0 < spatialProfile x := …
```

**theorem** `TGLExt.spatialProfile_smooth` (proof elided · prova elidida)

```lean
theorem spatialProfile_smooth : ContDiff ℝ (⊤ : ℕ∞) spatialProfile := …
```

**def** `TGLExt.theCoshFrame`

> O FRAME COSH: E(x) = diag(cosh(x₁), 1, 1, 1).

```lean
def theCoshFrame : SmoothFrameData where …
```

**theorem** `TGLExt.coshFrame_E_apply` (proof elided · prova elidida)

```lean
theorem coshFrame_E_apply (x : Fin 4 → ℝ) :
    theCoshFrame.E x
      = Matrix.diagonal (fun i => if i = 0 then spatialProfile x else 1) := …
```

**def** `TGLExt.theCoshSolderField`

> a solda cosh: g(x) = E(x)ᵀ η E(x).

```lean
def theCoshSolderField (x : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  solderMetric4 (theCoshFrame.E x)
```

**theorem** `TGLExt.theCoshSolderField_eq` (proof elided · prova elidida)

> [KERNEL] ★ a forma diagonal explícita: g = diag(cosh²(x₁),−1,−1,−1).

```lean
theorem theCoshSolderField_eq (x : Fin 4 → ℝ) :
    theCoshSolderField x
      = Matrix.diagonal (fun i => if i = 0 then spatialProfile x ^ 2 else -1) := …
```

**theorem** `TGLExt.theCoshSolderField_symm` (proof elided · prova elidida)

```lean
theorem theCoshSolderField_symm (x : Fin 4 → ℝ) :
    (theCoshSolderField x)ᵀ = theCoshSolderField x := …
```

**theorem** `TGLExt.theCoshSolderField_det` (proof elided · prova elidida)

```lean
theorem theCoshSolderField_det (x : Fin 4 → ℝ) :
    (theCoshSolderField x).det = -(spatialProfile x ^ 2) := …
```

**theorem** `TGLExt.theCoshSolderField_det_neg` (proof elided · prova elidida)

> [KERNEL] ★ det g(x) < 0 em TODA PARTE (o volume lorentziano vive).

```lean
theorem theCoshSolderField_det_neg (x : Fin 4 → ℝ) :
    (theCoshSolderField x).det < 0 := …
```

**theorem** `TGLExt.theCoshSolderField_smooth` (proof elided · prova elidida)

```lean
theorem theCoshSolderField_smooth (i j : Fin 4) :
    ContDiff ℝ (⊤ : ℕ∞) (fun x => theCoshSolderField x i j) := …
```

**theorem** `TGLExt.theCoshSolderField_nonconstant` (proof elided · prova elidida)

> [KERNEL] ★ a solda cosh é genuinamente NÃO-CONSTANTE
>     (cosh(1)² = 1 + sinh(1)² > 1 = cosh(0)²).

```lean
theorem theCoshSolderField_nonconstant :
    ∃ x y : Fin 4 → ℝ, theCoshSolderField x ≠ theCoshSolderField y := …
```

**theorem** `TGLExt.coshFrame_nonconstant` (proof elided · prova elidida)

```lean
theorem coshFrame_nonconstant :
    ∃ x y : Fin 4 → ℝ, theCoshFrame.E x ≠ theCoshFrame.E y := …
```

**def** `TGLExt.theCoshSolderData`

> [KERNEL] ★★ A SOLDA COSH: o habitante do contrato do 4º flip cuja
>     métrica é o membro cosh da família — g NASCE de EᵀηE.

```lean
def theCoshSolderData : SolderFieldData where
  frame := theCoshFrame
  g := theCoshSolderField
  solder_eq := fun _ => rfl
  g_symm := theCoshSolderField_symm
  g_smooth := theCoshSolderField_smooth
  lorentz_det := theCoshSolderField_det_neg
  frame_nonconstant := coshFrame_nonconstant
```

**theorem** `TGLExt.theCoshSolder_reads` (proof elided · prova elidida)

> [KERNEL] ★ a solda cosh LÊ o potencial da família: g(x) =
>     diag(q(x₁)²,−1,−1,−1) com q = coshProfile 1.

```lean
theorem theCoshSolder_reads (x : Fin 4 → ℝ) :
    theCoshSolderData.g x
      = Matrix.diagonal
          (fun i => if i = 0 then (coshProfile 1 (x 1)) ^ 2 else -1) := …
```

**def** `TGLExt.ansatzG33`

> G₃₃ da família = G₂₂ (a simetria transversal y ↔ z).

```lean
def ansatzG33 (q : ℝ → ℝ) (s : ℝ) : ℝ := ansatzG22 q s
```

**def** `TGLExt.ansatzNullContraction`

> a contração G_kk = G₀₀a² + G₁₁b² + G₂₂c² + G₃₃d² para k = (a,b,c,d).

```lean
def ansatzNullContraction (q : ℝ → ℝ) (a b c d : ℝ) (s : ℝ) : ℝ :=
  ansatzG00 q s * a ^ 2 + ansatzG11 q s * b ^ 2
    + ansatzG22 q s * c ^ 2 + ansatzG33 q s * d ^ 2
```

**theorem** `TGLExt.null_cone_ledger` (proof elided · prova elidida)

> [KERNEL] ★★ O CONE INTEIRO LÊ A MESMA FONTE: G_kk = (c²+d²)·G₂₂ para
>     TODA direção k — os zeros de Bianchi cegam o setor radial e fazem
>     toda componente transversal ler a MESMA exigência de fonte.

```lean
theorem null_cone_ledger (q : ℝ → ℝ) (hqne : ∀ t, q t ≠ 0)
    (a b c d : ℝ) (s : ℝ) :
    ansatzNullContraction q a b c d s = (c ^ 2 + d ^ 2) * ansatzG22 q s := …
```

**theorem** `TGLExt.radial_null_blind` (proof elided · prova elidida)

> [KERNEL] ★ a cegueira radial: a congruência nula radial
>     k = (1/q, 1, 0, 0) NÃO lê nada (G_kk = 0 — os dois zeros).

```lean
theorem radial_null_blind (q : ℝ → ℝ) (hqne : ∀ t, q t ≠ 0) (s : ℝ) :
    ansatzNullContraction q (1 / q s) 1 0 0 s = 0 := …
```

**theorem** `TGLExt.full_cone_clausius_iff_field_equation` (proof elided · prova elidida)

> [KERNEL] ★★★ CLAUSIUS NO CONE INTEIRO ⟺ A EQUAÇÃO DE CAMPO: a
>     contabilidade δQ = TδS lida em TODAS as direções nulas (com o peso
>     transversal c²+d² — a área que o feixe carrega) equivale a
>     G₂₂ = T em toda parte. A forma iff do Raychaudhuri da família.

```lean
theorem full_cone_clausius_iff_field_equation (q : ℝ → ℝ)
    (hqne : ∀ t, q t ≠ 0) (T : ℝ → ℝ) :
    (∀ a b c d s : ℝ, (q s) ^ 2 * a ^ 2 = b ^ 2 + c ^ 2 + d ^ 2 →
        ansatzNullContraction q a b c d s = (c ^ 2 + d ^ 2) * T s)
      ↔ (∀ s, ansatzG22 q s = T s) := …
```

**structure** `TGLExt.EmergentEinsteinData`

> [DATA — O CONTRATO DO MESTRE CONTÍNUO] a solda contínua (g = EᵀηE,
>     o contrato do 4º flip) cujo potencial LIDO carrega a CURVATURA como
>     estrutura (a camada v108–v111) e recebe o insumo de CLAUSIUS no
>     cone nulo inteiro. A equação de campo NÃO é um campo do contrato —
>     ela EMERGE por teorema (`emergent_field_equation`).

```lean
structure EmergentEinsteinData where
  solder : SolderFieldData
  q : ℝ → ℝ
  solder_reads : ∀ x, solder.g x
    = Matrix.diagonal (fun i => if i = 0 then (q (x 1)) ^ 2 else -1)
  q_ne : ∀ s, q s ≠ 0
  q_diff : Differentiable ℝ q
  q_dd : Differentiable ℝ (deriv q)
  T : ℝ → ℝ
  clausius_cone : ∀ a b c d s : ℝ,
    (q s) ^ 2 * a ^ 2 = b ^ 2 + c ^ 2 + d ^ 2 →
    ansatzNullContraction q a b c d s = (c ^ 2 + d ^ 2) * T s
```

**theorem** `TGLExt.emergent_field_equation` (proof elided · prova elidida)

> [KERNEL] ★★★ A EQUAÇÃO EMERGE: em todo habitante do contrato, a
>     contabilidade de Clausius no cone FORÇA G₂₂ = T em toda parte —
>     o mestre contínuo sobre a solda, provado.

```lean
theorem emergent_field_equation (e : EmergentEinsteinData) (s : ℝ) :
    ansatzG22 e.q s = e.T s := …
```

**def** `TGLExt.theEmergentEinstein`

> [KERNEL] ★★ o habitante: a solda cosh com a fonte constante que o
>     v111 resolveu (κ = 1; G₂₂ ≡ 1).

```lean
def theEmergentEinstein : EmergentEinsteinData where
  solder := theCoshSolderData
  q := coshProfile 1
  solder_reads := theCoshSolder_reads
  q_ne := coshProfile_ne_zero 1
  q_diff := coshProfile_differentiable 1
  q_dd := coshProfile_deriv_differentiable 1
  T := fun _ => 1
  clausius_cone := fun a b c d s _ => by
    rw [null_cone_ledger (coshProfile 1) (coshProfile_ne_zero 1) a b c d s,
      cosh_solves_field_equation 1 s]
    norm_num
```

**theorem** `TGLExt.emergent_recovers_solved` (proof elided · prova elidida)

> [KERNEL] ★ a coerência: a equação emergida do habitante É a equação
>     resolvida do v111 (G₂₂ = 1 = κ² com κ = 1).

```lean
theorem emergent_recovers_solved (s : ℝ) :
    ansatzG22 theEmergentEinstein.q s = 1 := …
```

**theorem** `TGLExt.emergent_genuinely_curved` (proof elided · prova elidida)

> [KERNEL] ★ o habitante é genuinamente CURVO: R¹₀₀₁ < 0 em toda
>     parte (v111: fonte ⟹ curvatura, sem exceção de ponto).

```lean
theorem emergent_genuinely_curved :
    ∃ s : ℝ, ansatzRiemann1001 theEmergentEinstein.q s ≠ 0 := …
```

**def** `TGLExt.qgStrongCertificate_einstein`

> [KERNEL] ★★★ O QUINTO FLIP: o nome reservado do gate ganha termo —
>     o contrato do mestre contínuo habitado com a equação EMERGIDA,
>     curvatura genuína, volume lorentziano vivo e solda não-constante.
>     O VEREDITO NÃO SE MOVE: 5 formais < 6, e o selo só escala com a
>     física e com o dado (a emergência GERAL segue nomeada e aberta).

```lean
def qgStrongCertificate_einstein :
    Σ' (e : EmergentEinsteinData),
      (∀ s, ansatzG22 e.q s = e.T s)
        ∧ (∃ s, ansatzRiemann1001 e.q s ≠ 0)
        ∧ (∀ x, (e.solder.g x).det < 0)
        ∧ (∃ x y : Fin 4 → ℝ, e.solder.g x ≠ e.solder.g y) :=
  ⟨theEmergentEinstein,
    emergent_field_equation theEmergentEinstein,
    emergent_genuinely_curved,
    theCoshSolderField_det_neg,
    theCoshSolderField_nonconstant⟩
```

### `TGLExt.EquivariantSection` · before v212 · antes de v212 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EquivariantSection.lean)

> # A SEÇÃO ERGÓDICA EQUIVARIANTE — face finita
>   [TGLExt — a condicional «seção ergódica equivariante» do pacote
>    TGL_SOLDERED_BREUER_HILBERT_PACKAGE ganha a sua face finita]
>
> O v56 nomeou o único aberto (o pacote soldado de Breuer–Hilbert) com
> três condicionais; uma delas é a SEÇÃO ERGÓDICA EQUIVARIANTE. A sombra
> 130_ a construiu numericamente sobre a rede de Powers (a seção espectral
> comuta com o shift da rede); esta pedra prova a FACE FINITA em kernel:
>
> * `specExpect` — a seção espectral GERAL (pesos DEGENERADOS permitidos:
>   é onde a equivariância vive — a rede homogênea tem pesos repetidos que
>   o shift permuta). No caso injetivo colapsa em `diagExpect`
>   (`specExpect_of_injective`).
> * `specExpect_one`, `specExpect_idem` — é esperança (unital, idempotente);
> * `rhoD_commute_specExpect` — cai no CENTRALIZADOR de ρ_D;
> * `sigma_fixed_specExpect` — é FIXA pelo fluxo modular;
> * `trace_rhoD_specExpect` — preserva o estado (a seção não gasta);
> * ★ `sigma_fixed_iff_specExpect` — O SETOR FIXO É A SEÇÃO, MESMO
>   DEGENERADO: `(∀ t, σₜ(x) = x) ↔ x = specExpect d x` — generaliza
>   estritamente o `sigma_fixed_iff_diag` (que exigia d injetivo);
> * ★ `specExpect_equivariant` — A EQUIVARIÂNCIA: toda simetria
>   `e : Equiv.Perm n` que preserva o peso (`d ∘ e = d`) comuta com a
>   seção: `E(x ∘ e) = E(x) ∘ e` (em forma de `submatrix`) — a seção que
>   nasce do fluxo respeita TODA simetria do estado. O que a sombra 130_
>   mediu vira TEOREMA.
>
> HONESTIDADE: face FINITA. O contínuo (Davies/N3), a subordinação
> Poisson–Cauchy e o III₁ genuíno seguem onde estão — a condicional do
> pacote NÃO fecha aqui; ganha o primeiro degrau em kernel. β JAMAIS
> entra no Lean. Sem sorry, sem axiom. Negativo honesto é resultado.

**def** `TGLExt.specExpect`

> A SEÇÃO ESPECTRAL GERAL: mantém as entradas de peso igual
>     (`d i = d j`), zera as demais. Com pesos degenerados mantém BLOCOS —
>     o caso da rede homogênea, onde a equivariância vive.

```lean
def specExpect (d : n → ℝ) (x : Matrix n n ℂ) : Matrix n n ℂ :=
  of fun i j => if d i = d j then x i j else 0
```

**theorem** `TGLExt.specExpect_apply` (proof elided · prova elidida)

```lean
@[simp] theorem specExpect_apply (d : n → ℝ) (x : Matrix n n ℂ) (i j : n) :
    specExpect d x i j = if d i = d j then x i j else 0 := …
```

**theorem** `TGLExt.specExpect_of_injective` (proof elided · prova elidida)

> No caso NÃO-degenerado a seção espectral é a esperança diagonal:
>     `specExpect` estende `diagExpect`, não o substitui.

```lean
theorem specExpect_of_injective (d : n → ℝ) (hinj : Function.Injective d)
    (x : Matrix n n ℂ) : specExpect d x = diagExpect x := …
```

**theorem** `TGLExt.specExpect_one` (proof elided · prova elidida)

> A seção é UNITAL: `E(1) = 1` — a esperança não inventa nem perde o Um.

```lean
theorem specExpect_one (d : n → ℝ) : specExpect d (1 : Matrix n n ℂ) = 1 := …
```

**theorem** `TGLExt.specExpect_idem` (proof elided · prova elidida)

> A seção é IDEMPOTENTE: `E(E(x)) = E(x)` — guardar duas vezes é guardar.

```lean
theorem specExpect_idem (d : n → ℝ) (x : Matrix n n ℂ) :
    specExpect d (specExpect d x) = specExpect d x := …
```

**theorem** `TGLExt.rhoD_commute_specExpect` (proof elided · prova elidida)

> A seção cai no CENTRALIZADOR do estado: `[ρ_D, E(x)] = 0` — o setor
>     onde o traço emerge (G2) recebe a seção.

```lean
theorem rhoD_commute_specExpect (d : n → ℝ) (x : Matrix n n ℂ) :
    rhoD d * specExpect d x = specExpect d x * rhoD d := …
```

**theorem** `TGLExt.sigma_fixed_specExpect` (proof elided · prova elidida)

> A seção é FIXA pelo fluxo modular: `σₜ(E(x)) = E(x)` — nas entradas
>     mantidas os pesos coincidem e a fase modular vale 1.

```lean
theorem sigma_fixed_specExpect (d : n → ℝ) (hd : ∀ i, 0 < d i)
    (x : Matrix n n ℂ) (t : ℝ) :
    sigma (rhoD d) t (specExpect d x) = specExpect d x := …
```

**theorem** `TGLExt.trace_rhoD_specExpect` (proof elided · prova elidida)

> A seção PRESERVA O ESTADO: `Tr(ρ_D E(x)) = Tr(ρ_D x)` — guardar não
>     gasta (a diagonal é mantida inteira).

```lean
theorem trace_rhoD_specExpect (d : n → ℝ) (x : Matrix n n ℂ) :
    (rhoD d * specExpect d x).trace = (rhoD d * x).trace := …
```

**theorem** `TGLExt.sigma_fixed_iff_specExpect` (proof elided · prova elidida)

> ★ O SETOR FIXO É A SEÇÃO — MESMO DEGENERADO: `(∀ t, σₜ(x) = x) ↔
>     x = specExpect d x`. Generaliza `sigma_fixed_iff_diag` (que pedia
>     `d` injetivo): a obstrução nunca foi o ÍNDICE repetido, é o PESO
>     distinto — em `t★ = π/(log dᵢ − log dⱼ)` a fase vira −1 e a entrada
>     morre.

```lean
theorem sigma_fixed_iff_specExpect (d : n → ℝ) (hd : ∀ i, 0 < d i)
    (x : Matrix n n ℂ) :
    (∀ t, sigma (rhoD d) t x = x) ↔ x = specExpect d x := …
```

**theorem** `TGLExt.specExpect_equivariant` (proof elided · prova elidida)

> ★★ A EQUIVARIÂNCIA — o teorema da pedra: toda simetria da rede que
>     preserva o peso comuta com a seção. Para `e : Equiv.Perm n` com
>     `d ∘ e = d`: `E(x ∘ (e,e)) = E(x) ∘ (e,e)` (conjugação pela
>     permutação, em forma de `submatrix`). A seção ergódica que nasce do
>     fluxo respeita TODA simetria do estado — a condicional do pacote,
>     face finita, agora TEOREMA.

```lean
theorem specExpect_equivariant (d : n → ℝ) (e : Equiv.Perm n)
    (hde : ∀ i, d (e i) = d i) (x : Matrix n n ℂ) :
    specExpect d (x.submatrix e e) = (specExpect d x).submatrix e e := …
```

### `TGLExt.ErgodicMeanSection` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ErgodicMeanSection.lean)

> # O LIMITE ERGÓDICO: a média de Birkhoff CONVERGE para a seção
>   [TGLExt — item A da ordem de fechamento: a condicional «seção
>    ergódica» ganha o seu conteúdo ERGÓDICO em kernel]
>
> O v166 (`EquivariantSection`) provou a ÁLGEBRA da seção (esperança,
> centralizador, fixidez, equivariância). Faltava o que faz dela
> ERGÓDICA: o LIMITE. Esta pedra o prova — a média de Birkhoff do fluxo
> modular converge, entrada a entrada, para `specExpect`:
>
> * ★★ `birkhoff_tendsto_specExpect` — para um passo RESOLVENTE `s`
>   (que «vê» cada par de pesos distintos: `e^{isΔ} ≠ 1`), a média
>   `(1/N) ∑_{k<N} σ_{ks}(x)` TENDE a `specExpect d x` quando `N → ∞`.
>   Rota: cada entrada é geométrica (`σ_{ks}(x)ᵢⱼ = zᵏ xᵢⱼ` com
>   `z = e^{isΔᵢⱼ}`, `|z| = 1`); pares iguais dão média constante;
>   pares distintos somam `(z^N−1)/(z−1)`, com norma `≤ 2/‖z−1‖`,
>   esmagada por `1/N` — o cancelamento de fase É a ergodicidade;
> * ★ `birkhoff_limit_equivariant` — o LIMITE herda a equivariância da
>   seção (com o v166): a média ergódica de uma simetria do estado é a
>   simetria da média — a SEÇÃO ERGÓDICA EQUIVARIANTE, com limite e
>   tudo, em kernel.
>
> HONESTIDADE: face finita, passo resolvente como hipótese NOMEADA (o
> genérico a satisfaz; o contínuo de Davies/N3 e a subordinação
> Poisson–Cauchy seguem onde estão). β JAMAIS entra no Lean. Sem sorry,
> sem axiom. Negativo honesto é resultado.

**def** `TGLExt.stepPhase`

> A fase elementar do par `(i,j)` sob o passo `s`:
>     `z = e^{i·s·(log dᵢ − log dⱼ)}`.

```lean
def stepPhase (d : n → ℝ) (s : ℝ) (i j : n) : ℂ :=
  Complex.exp ((s : ℂ) * Complex.I
    * ((Real.log (d i) : ℂ) - (Real.log (d j) : ℂ)))
```

**theorem** `TGLExt.stepPhase_abs` (proof elided · prova elidida)

> A fase elementar tem MÓDULO 1: o fluxo não pesa, só gira.

```lean
theorem stepPhase_abs (d : n → ℝ) (s : ℝ) (i j : n) :
    ‖stepPhase d s i j‖ = 1 := …
```

**theorem** `TGLExt.sigma_step_pow` (proof elided · prova elidida)

> A entrada da órbita é GEOMÉTRICA: `σ_{k·s}(x)ᵢⱼ = zᵏ·xᵢⱼ`.

```lean
theorem sigma_step_pow (d : n → ℝ) (hd : ∀ i, 0 < d i) (s : ℝ) (k : ℕ)
    (x : Matrix n n ℂ) (i j : n) :
    sigma (rhoD d) ((k : ℝ) * s) x i j = stepPhase d s i j ^ k * x i j := …
```

**theorem** `TGLExt.birkhoff_tendsto_specExpect` (proof elided · prova elidida)

> ★★ O TEOREMA ERGÓDICO DA SEÇÃO: com passo resolvente `s`, a média
>     de Birkhoff do fluxo modular converge para `specExpect`, entrada a
>     entrada. O cancelamento de fase é a ergodicidade.

```lean
theorem birkhoff_tendsto_specExpect (d : n → ℝ) (hd : ∀ i, 0 < d i)
    (s : ℝ) (hs : ∀ i j : n, d i ≠ d j → stepPhase d s i j ≠ 1)
    (x : Matrix n n ℂ) (i j : n) :
    Tendsto (fun N : ℕ => ((N : ℂ))⁻¹
        * ∑ k ∈ Finset.range N, sigma (rhoD d) ((k : ℝ) * s) x i j)
      atTop (nhds (specExpect d x i j)) := …
```

**theorem** `TGLExt.birkhoff_limit_equivariant` (proof elided · prova elidida)

> ★ O LIMITE HERDA A EQUIVARIÂNCIA (com o v166): a média ergódica de
>     uma simetria do estado é a simetria da média — a seção ergódica
>     equivariante, COM O LIMITE, em kernel.

```lean
theorem birkhoff_limit_equivariant (d : n → ℝ) (e : Equiv.Perm n)
    (hde : ∀ i, d (e i) = d i) (x : Matrix n n ℂ) :
    specExpect d (x.submatrix e e) = (specExpect d x).submatrix e e := …
```

### `TGLExt.Ergodicity` · before v212 · antes de v212 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Ergodicity.lean)

> # T1 na face finita: dephasing ergódico → esperança diagonal
>   [TGLExt — a sombra finita da ergodicidade]
>
> HONESTIDADE. Este arquivo é a SOMBRA FINITA da ergodicidade (v11 da casa:
> `T_t → E_0`, setor fixo = centralizador, o traço emerge). O que fica
> provado [KERNEL], com estados e taxas GENÉRICOS:
>
> * (G0) FIXO PELO FLUXO: `Commute ρ x → σₜ(x) = x` — quem comuta com o
>   estado é estacionário sob o fluxo modular;
> * (G1) O CENTRALIZADOR DA DIAGONAL NÃO-DEGENERADA: `log ρ_D`, `ρ_D^{it}`
>   e `σₜ` de `ρ_D = diag(d)` em forma fechada, e o IFF ALGÉBRICO
>   `(∀ t, σₜ(x) = x) ↔ x = E_D(x)` — o setor fixo do fluxo É o
>   centralizador (sem derivadas: o golpe é `t★ = π/(log dᵢ − log dⱼ)`,
>   `e^{iπ} = −1`);
> * (G2) O TRAÇO EMERGE NO CENTRALIZADOR: `ω(x·y) = ω(y·x)` para `x` que
>   comuta com `ρ` — o selo tracial do setor fixo vira teorema;
> * (G3) O SEMIGRUPO DE DEPHASING E A CONVERGÊNCIA ERGÓDICA:
>   `(T_t x)ᵢⱼ = e^{−t·g i j}·xᵢⱼ` é semigrupo (`T_0 = id`,
>   `T_{s+t} = T_s ∘ T_t`), fixa a diagonal, PRESERVA a diagonal, e
>   `T_t(x) → E_D(x)` em `t → ∞` — o TEOREMA ERGÓDICO COM LIMITE; com
>   `g := modularGap d = |log dᵢ − log dⱼ|` fecha a LIGAÇÃO MODULAR.
>
> O que NÃO está aqui (e SEGUE onde está): o MIXING FORTE contínuo sob a
> classe de Davies (N3) e a ergodicidade III₁ genuína (GLOBAL_LIFT) — o
> teorema aberto do programa; a subordinação Poisson–Cauchy segue
> certificada FORA do kernel. β JAMAIS entra no Lean: as taxas `g` são
> GENÉRICAS — a taxa física `β·|log λᵢ − log λⱼ|` (classe de Davies) é
> leitura de RUNTIME. Sem sorry, sem axiom. Negativo honesto é resultado.

**theorem** `TGLExt.sigma_fixed_of_commute` (proof elided · prova elidida)

> [KERNEL] FIXO PELO FLUXO: se `x` comuta com `ρ`, então `σₜ(x) = x`
>     para todo `t` — o comutante do estado é o setor ESTACIONÁRIO do
>     movimento modular. Rota: `Commute ρ x → Commute (log ρ) x`
>     (`Commute.cfc_real`) `→ Commute ρ^{it} x` (`smul` + `exp`), e então
>     `ρ^{it}·x·ρ^{-it} = x·ρ^{it}·ρ^{-it} = x`.

```lean
theorem sigma_fixed_of_commute (rho x : Matrix n n ℂ) (h : Commute rho x) (t : ℝ) :
    sigma rho t x = x := …
```

**def** `TGLExt.rhoD`

> O estado diagonal `ρ_D = diag(d)` com pesos reais `d` — o modelo
>     finito do estado de referência não-degenerado.

```lean
def rhoD (d : n → ℝ) : Matrix n n ℂ := diagonal fun i => (d i : ℂ)
```

**theorem** `TGLExt.exp_diagonal_log` (proof elided · prova elidida)

> Ancoragem exponencial: `exp(diag(log d)) = ρ_D` para pesos positivos
>     (`Matrix.exp_diagonal` + `Real.exp_log`, entrada a entrada).

```lean
theorem exp_diagonal_log (d : n → ℝ) (hd : ∀ i, 0 < d i) :
    exp (diagonal fun i => (Real.log (d i) : ℂ)) = rhoD d := …
```

**theorem** `TGLExt.logRho_diagonal` (proof elided · prova elidida)

> [KERNEL] (G1a) O GERADOR DA DIAGONAL: `log(ρ_D) = diag(log d)` — o
>     cálculo funcional contínuo desce à diagonal. Rota inversa por
>     exponencial: `log(exp D) = D` (`CFC.log_exp`) com `D = diag(log d)`
>     autoadjunta (entradas reais).

```lean
theorem logRho_diagonal (d : n → ℝ) (hd : ∀ i, 0 < d i) :
    logRho (rhoD d) = diagonal fun i => (Real.log (d i) : ℂ) := …
```

**theorem** `TGLExt.modPow_diagonal` (proof elided · prova elidida)

> [KERNEL] (G1b) O UNITÁRIO MODULAR DA DIAGONAL:
>     `ρ_D^{it} = diag(e^{it·log dᵢ})` — o fluxo da diagonal é fase pura,
>     modo a modo (`exp_diagonal` sobre `logRho_diagonal`).

```lean
theorem modPow_diagonal (d : n → ℝ) (hd : ∀ i, 0 < d i) (t : ℝ) :
    modPow (rhoD d) t
      = diagonal fun i => Complex.exp ((t : ℂ) * Complex.I * (Real.log (d i) : ℂ)) := …
```

**theorem** `TGLExt.sigma_diagonal_apply` (proof elided · prova elidida)

> [KERNEL] (G1c) O FLUXO DA DIAGONAL, ENTRADA A ENTRADA:
>     `σₜ(x)ᵢⱼ = e^{it(log dᵢ − log dⱼ)}·xᵢⱼ` — cada entrada fora da
>     diagonal gira com a DIFERENÇA MODULAR dos pesos; a diagonal não gira.

```lean
theorem sigma_diagonal_apply (d : n → ℝ) (hd : ∀ i, 0 < d i) (t : ℝ)
    (x : Matrix n n ℂ) (i j : n) :
    sigma (rhoD d) t x i j
      = Complex.exp ((t : ℂ) * Complex.I
          * ((Real.log (d i) : ℂ) - (Real.log (d j) : ℂ))) * x i j := …
```

**theorem** `TGLExt.sigma_fixed_iff_diag` (proof elided · prova elidida)

> [KERNEL] (G1d) O IFF DO CENTRALIZADOR: para a diagonal
>     NÃO-DEGENERADA (pesos positivos e injetivos), o setor fixo do fluxo
>     modular é EXATAMENTE a subálgebra diagonal:
>     `(∀ t, σₜ(x) = x) ↔ x = E_D(x)`.
>     (⇒) sem derivadas: para `i ≠ j`, `log dᵢ ≠ log dⱼ` (log injetivo em
>     positivos); em `t★ = π/(log dᵢ − log dⱼ)` o fator vira
>     `e^{iπ} = −1`, logo `xᵢⱼ = −xᵢⱼ = 0`. (⇐) de G0: a diagonal comuta
>     com a diagonal.

```lean
theorem sigma_fixed_iff_diag (d : n → ℝ) (hd : ∀ i, 0 < d i)
    (hinj : Function.Injective d) (x : Matrix n n ℂ) :
    (∀ t, sigma (rhoD d) t x = x) ↔ x = diagExpect x := …
```

**theorem** `TGLExt.gibbs_tracial_on_centralizer` (proof elided · prova elidida)

> [KERNEL] (G2) O TRAÇO EMERGE: no centralizador o estado de Gibbs é
>     TRACIAL — `ω(x·y) = ω(y·x)` sempre que `x` comuta com `ρ`
>     (`Tr(ρxy) = Tr(xρy) = Tr(ρyx)` pelo ciclo do traço). O selo do setor
>     fixo vira teorema: sobre o centralizador, ω esquece a modularidade.

```lean
theorem gibbs_tracial_on_centralizer (rho x y : Matrix n n ℂ) (hx : Commute rho x) :
    gibbs rho (x * y) = gibbs rho (y * x) := …
```

**def** `TGLExt.dephase`

> O SEMIGRUPO DE DEPHASING com taxas genéricas `g`:
>     `(T_t x)ᵢⱼ = e^{−t·g i j}·xᵢⱼ` — amortecimento entrada a entrada
>     (Schur puro; `x` genérico, sem positividade). A taxa FÍSICA da classe
>     de Davies é `β·|log λᵢ − log λⱼ|`; β é leitura de runtime, JAMAIS
>     entra aqui.

```lean
def dephase (g : n → n → ℝ) (t : ℝ) (x : Matrix n n ℂ) : Matrix n n ℂ :=
  Matrix.of fun i j => (Real.exp (-(t * g i j)) : ℂ) * x i j
```

**theorem** `TGLExt.dephase_zero` (proof elided · prova elidida)

> (G3a) `T_0 = id`: em tempo zero nada amorteceu.

```lean
theorem dephase_zero (g : n → n → ℝ) (x : Matrix n n ℂ) : dephase g 0 x = x := …
```

**theorem** `TGLExt.dephase_add` (proof elided · prova elidida)

> [KERNEL] (G3b) LEI DE SEMIGRUPO: `T_{s+t} = T_s ∘ T_t` — o dephasing
>     compõe somando tempos (`e^{−(s+t)g} = e^{−sg}·e^{−tg}`).

```lean
theorem dephase_add (g : n → n → ℝ) (s t : ℝ) (x : Matrix n n ℂ) :
    dephase g (s + t) x = dephase g s (dephase g t x) := …
```

**theorem** `TGLExt.dephase_fixes_diagonal` (proof elided · prova elidida)

> [KERNEL] (G3c) O SETOR FIXO NÃO MOVE: `T_t(E_D(x)) = E_D(x)` — a
>     diagonal é ponto fixo do dephasing (`g i i = 0` na diagonal;
>     fora dela já é zero).

```lean
theorem dephase_fixes_diagonal (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ)
    (x : Matrix n n ℂ) : dephase g t (diagExpect x) = diagExpect x := …
```

**theorem** `TGLExt.diag_invariant` (proof elided · prova elidida)

> [KERNEL] (G3d) A DIAGONAL É INVARIANTE: `E_D(T_t(x)) = E_D(x)` — o
>     dephasing não transporta peso para dentro nem para fora do setor
>     fixo (compatibilidade `T_t`–`E_D`, a face finita da esperança
>     condicional invariante).

```lean
theorem diag_invariant (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0) (t : ℝ)
    (x : Matrix n n ℂ) : diagExpect (dephase g t x) = diagExpect x := …
```

**theorem** `TGLExt.dephase_tendsto_expectation` (proof elided · prova elidida)

> [KERNEL] (G3e) O TEOREMA ERGÓDICO COM LIMITE: com taxas positivas
>     fora da diagonal, `T_t(x) → E_D(x)` quando `t → ∞` — o dephasing
>     CONVERGE para a esperança condicional diagonal. A sombra finita de
>     `T_t → E_0` (v11 da casa): decaimento real `e^{−tg} → 0` entrada a
>     entrada, levado a ℂ por continuidade.

```lean
theorem dephase_tendsto_expectation (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0)
    (hgpos : ∀ i j, i ≠ j → 0 < g i j) (x : Matrix n n ℂ) :
    Tendsto (fun t => dephase g t x) atTop (nhds (diagExpect x)) := …
```

**def** `TGLExt.modularGap`

> O GAP MODULAR da diagonal: `modularGap d i j = |log dᵢ − log dⱼ|` — a
>     forma GENÉRICA da taxa de Davies. A taxa física é `β·modularGap`
>     (reparametrização de runtime; β jamais entra no Lean).

```lean
def modularGap (d : n → ℝ) (i j : n) : ℝ := |Real.log (d i) - Real.log (d j)|
```

**theorem** `TGLExt.modularGap_diag_zero` (proof elided · prova elidida)

> O gap modular zera na diagonal.

```lean
theorem modularGap_diag_zero (d : n → ℝ) (i : n) : modularGap d i i = 0 := …
```

**theorem** `TGLExt.modularGap_pos` (proof elided · prova elidida)

> Para pesos positivos e injetivos, o gap modular é POSITIVO fora da
>     diagonal (log é injetivo em positivos).

```lean
theorem modularGap_pos (d : n → ℝ) (hd : ∀ i, 0 < d i)
    (hinj : Function.Injective d) {i j : n} (hij : i ≠ j) :
    0 < modularGap d i j := …
```

**theorem** `TGLExt.ergodic_convergence_modular` (proof elided · prova elidida)

> [KERNEL] (G3f) CONVERGÊNCIA ERGÓDICA MODULAR: com a taxa
>     `g = modularGap d` da diagonal não-degenerada, o dephasing converge
>     para a esperança diagonal — G3e com o gap dos logaritmos. A taxa
>     física da classe de Davies é `β·modularGap` (β = leitura de runtime).

```lean
theorem ergodic_convergence_modular (d : n → ℝ) (hd : ∀ i, 0 < d i)
    (hinj : Function.Injective d) (x : Matrix n n ℂ) :
    Tendsto (fun t => dephase (modularGap d) t x) atTop (nhds (diagExpect x)) := …
```


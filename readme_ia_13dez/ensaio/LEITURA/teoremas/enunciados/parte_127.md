<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 127 of 138 · parte 127 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_126.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_128.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.CunhasCovariantes` · v415 · 40 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CunhasCovariantes.lean)

> # As cunhas de referencial são covariantes — fiação, não matemática nova
>
> O kernel tem o grupo de Lorentz gerado agindo sobre a rede da luz
> (`TGLExt/F1Fecho394/`: `generatedLorentz`, `helicityUnitary`, `compactLocalized`,
> `compactLocalized_lorentz_iff`, `compactLocalized_translate_iff`, `physicalFrameRegion`,
> `helicityPoincareH1`, `PhysicalFockNetRealizationR2`); este arquivo faz a fiação com o `IsotropicPost` de
> `QuedaSemGeometria`. Três coisas, e só elas.
>
> * **A. A covariância das cunhas.** Para o elemento de Poincaré `g = (M, b)`
>   (`M : generatedLorentz`, `b : Spacetime`), a região da cunha transformada é `g.region O` e o
>   subespaço localizado dela é a IMAGEM, pelo unitário `g.unitary`, do subespaço da cunha padrão
>   (`cunha_covariante`, `submodulo_da_cunha_e_a_imagem`). Especializações: à cunha direita, às cunhas
>   `lorentzRegion L W` e às cunhas de referencial `physicalFrameRegion L a W` do kernel.
> * **B. `IsotropicPost` habitado por um predicado FÍSICO da rede.** `Frame` é o tipo dos
>   referenciais (um referencial `(N, c)` é a cunha direita vista da imagem de Poincaré `(N, c)`),
>   `PoincareEl` os elementos que transformam (só `SMul` compatível com as regiões; sem instância de
>   grupo), e o predicado `PRede` diz: o subespaço localizado da cunha é não nulo e simpleticamente
>   ortogonal ao da cunha oposta. É covariante por teorema (A) e vale na cunha padrão
>   por teoremas do kernel (`physical_canonical_net_nonzero`, `physical_frame_opposite_symplectic`).
>   Por `clausius_everywhere_from_one_wedge_by_covariance` vale em TODO referencial.
> * **C. KMS da cunha transformada.** Se o vácuo é KMS (β = 1) para o fluxo `Γ(B0(2πt))` na álgebra da
>   cunha direita (`vacuum_bw_kms`, do kernel) e `Γ(U)` fixa o vácuo, então é KMS para o fluxo
>   conjugado na álgebra da cunha `g.region` (`kms_da_cunha_transformada`).
>
> HONESTIDADE (a régua). `PRede` NÃO é a lei de Clausius nem a H3: é a não-trivialidade e a localidade
> simplética do subespaço da cunha, e a pedra só mostra que ela se transporta por covariância. A
> H3 é a forma de ÁREA (erro microscópico de área sobre `t²` em toda tela e direção nula) e NÃO está
> aqui. O KMS da parte C é a perna algébrica de Bisognano–Wichmann (vácuo KMS para o fluxo da cunha);
> não é a identificação do fluxo com o grupo modular da cunha transformada (isso exigiria o vácuo
> cíclico e separante para a álgebra transformada, que decorre por conjugação mas não é enunciado
> aqui), nem Clausius, nem uma lei no espaço-tempo curvo. A família de Lorentz de cunhas é a do grupo
> GERADO `generatedLorentz` (que, pelo kernel, contém todo Lorentz ortócrono: `LorentzFutureGenerationR6`),
> sem as cunhas das direções nulas de um átlas curvo.
>
> RESSALVAS: a transitividade do `IsotropicPost` é trivial
> por construção (`Frame` é o próprio conjunto de elementos de Poincaré; “todo referencial” quer
> dizer toda imagem de Poincaré da cunha padrão); `PRede` não exige que o subespaço da cunha oposta
> seja não nulo, e a cláusula simplética já era teorema do kernel para …

**theorem** `TGLExt.CunhasCovariantes.action_mul'` (proof elided · prova elidida)

> a ação sobre os pontos é multiplicativa: `action (M·N) = action M ∘ action N`.

```lean
theorem action_mul' (M N : TGLExt.LorentzGrp) (z : Spacetime) :
    action (M * N) z = action M (action N z) := …
```

**theorem** `TGLExt.CunhasCovariantes.action_one'` (proof elided · prova elidida)

> a identidade age como a identidade.

```lean
theorem action_one' (z : Spacetime) : action (1 : TGLExt.LorentzGrp) z = z := …
```

**structure** `TGLExt.CunhasCovariantes.PoincareEl`

> Um elemento do grupo de Poincaré da rede: um Lorentz do grupo gerado e uma translação.

```lean
structure PoincareEl where
  /-- a parte de Lorentz (do subgrupo gerado, que o kernel prova agir sobre a rede) -/
  M : generatedLorentz
  /-- a translação -/
  b : Spacetime
```

**def** `TGLExt.CunhasCovariantes.PoincareEl.region`

> a imagem de uma região por `x ↦ action M x + b` (é `translateRegion b (lorentzRegion M O)`).

```lean
def PoincareEl.region (g : PoincareEl) (O : Set Spacetime) : Set Spacetime :=
  translateRegion g.b (lorentzRegion g.M O)
```

**def** `TGLExt.CunhasCovariantes.PoincareEl.unitary`

> o unitário do kernel: `U1 b ∘ helicityUnitary M` (`helicityPoincareH1`).

```lean
def PoincareEl.unitary (g : PoincareEl) : H1 ≃ₗᵢ[ℂ] H1 :=
  helicityPoincareH1 (fun i => g.b i) g.M
```

**theorem** `TGLExt.CunhasCovariantes.cunha_covariante` (proof elided · prova elidida)

> [fiação] ★ A COVARIÂNCIA DAS CUNHAS: `v` está localizado em `O` se e só se `U(g) v` está
>     localizado em `g.region O` (rede de testes compactos; é `compactLocalized_lorentz_iff` seguido de
>     `compactLocalized_translate_iff`).

```lean
theorem cunha_covariante (g : PoincareEl) (O : Set Spacetime) (v : H1) :
    v ∈ compactLocalized O ↔ g.unitary v ∈ compactLocalized (g.region O) := …
```

**theorem** `TGLExt.CunhasCovariantes.imagem_de_iff` (proof elided · prova elidida)

> Genérico: se `u` leva `K` em `K'` (por iff), então `K'` é a imagem de `K` por `u`.

```lean
theorem imagem_de_iff {u : H1 ≃ₗᵢ[ℂ] H1} {K K' : Submodule ℝ H1}
    (h : ∀ f, f ∈ K ↔ u f ∈ K') : (K' : Set H1) = u '' (K : Set H1) := …
```

**theorem** `TGLExt.CunhasCovariantes.submodulo_da_cunha_e_a_imagem` (proof elided · prova elidida)

> [fiação] ★ O SUBESPAÇO DA CUNHA TRANSFORMADA É A IMAGEM DO DA CUNHA PADRÃO pelo unitário.

```lean
theorem submodulo_da_cunha_e_a_imagem (g : PoincareEl) (O : Set Spacetime) :
    (compactLocalized (g.region O) : Set H1) = g.unitary '' (compactLocalized O : Set H1) := …
```

**theorem** `TGLExt.CunhasCovariantes.cunha_direita_transformada` (proof elided · prova elidida)

> A cunha direita transformada: o subespaço localizado é a imagem do da cunha direita padrão.

```lean
theorem cunha_direita_transformada (g : PoincareEl) :
    (compactLocalized (g.region physicalRightWedge) : Set H1) =
      g.unitary '' (compactLocalized physicalRightWedge : Set H1) := …
```

**theorem** `TGLExt.CunhasCovariantes.cunha_lorentz_transformada` (proof elided · prova elidida)

> Só Lorentz (`L•W`, a cunha com o mesmo vértice): o subespaço de `lorentzRegion L W` é a imagem,
>     por `helicityUnitary L`, do de `W`.

```lean
theorem cunha_lorentz_transformada (L : generatedLorentz) (W : Set Spacetime) :
    (compactLocalized (lorentzRegion L W) : Set H1) =
      helicityUnitary L '' (compactLocalized W : Set H1) := …
```

**theorem** `TGLExt.CunhasCovariantes.frame_region_eq` (proof elided · prova elidida)

> a ponte com a região de referencial do kernel: `physicalFrameRegion L a W` é a região de
>     `(L⁻¹, a)`.

```lean
theorem frame_region_eq (L : generatedLorentz) (a : Spacetime) (W : Set Spacetime) :
    physicalFrameRegion L a W = (PoincareEl.mk L⁻¹ a).region W := …
```

**theorem** `TGLExt.CunhasCovariantes.cunha_de_referencial` (proof elided · prova elidida)

> ★ AS CUNHAS DE REFERENCIAL DO KERNEL: o subespaço da cunha direita vista do referencial `(L, a)` é
>     a imagem do da cunha padrão por `U1 a ∘ helicityUnitary L⁻¹`.

```lean
theorem cunha_de_referencial (L : generatedLorentz) (a : Spacetime) :
    (compactLocalized (physicalFrameRegion L a physicalRightWedge) : Set H1) =
      (helicityPoincareH1 (fun i => a i) L⁻¹) '' (compactLocalized physicalRightWedge : Set H1) := …
```

**structure** `TGLExt.CunhasCovariantes.Frame`

> Um REFERENCIAL: a cunha direita padrão vista da imagem de Poincaré `(N, c)`.

```lean
structure Frame where
  /-- a parte de Lorentz -/
  N : generatedLorentz
  /-- a translação (o vértice) -/
  c : Spacetime
```

**def** `TGLExt.CunhasCovariantes.Frame.toEl`

> o referencial como elemento de Poincaré.

```lean
def Frame.toEl (w : Frame) : PoincareEl := ⟨w.N, w.c⟩
```

**instance** `(instance)`

> A AÇÃO: `(M, b) • (N, c) = (M·N, b + M c)` — a mesma lei de grupo de `helicityPoincareH1_mul`.

```lean
instance : SMul PoincareEl Frame where
  smul g w := ⟨g.M * w.N, g.b + action g.M.val w.c⟩
```

**theorem** `TGLExt.CunhasCovariantes.Frame.smul_def` (proof elided · prova elidida)

```lean
theorem Frame.smul_def (g : PoincareEl) (w : Frame) :
    g • w = ⟨g.M * w.N, g.b + action g.M.val w.c⟩ := …
```

**def** `TGLExt.CunhasCovariantes.Frame.wedge`

> a cunha direita do referencial.

```lean
def Frame.wedge (w : Frame) : Set Spacetime := w.toEl.region physicalRightWedge
```

**def** `TGLExt.CunhasCovariantes.Frame.opposite`

> a cunha oposta (esquerda) do referencial.

```lean
def Frame.opposite (w : Frame) : Set Spacetime := w.toEl.region physicalLeftWedge
```

**def** `TGLExt.CunhasCovariantes.Frame.padrao`

> o referencial padrão: a identidade na origem.

```lean
def Frame.padrao : Frame := ⟨1, 0⟩
```

**theorem** `TGLExt.CunhasCovariantes.region_smul` (proof elided · prova elidida)

> a região da imagem composta é a composta das imagens (a lei de ação, em regiões).

```lean
theorem region_smul (g : PoincareEl) (w : Frame) (O : Set Spacetime) :
    (g • w).toEl.region O = g.region (w.toEl.region O) := …
```

**theorem** `TGLExt.CunhasCovariantes.wedge_smul` (proof elided · prova elidida)

```lean
theorem wedge_smul (g : PoincareEl) (w : Frame) :
    (g • w).wedge = g.region w.wedge := …
```

**theorem** `TGLExt.CunhasCovariantes.opposite_smul` (proof elided · prova elidida)

```lean
theorem opposite_smul (g : PoincareEl) (w : Frame) :
    (g • w).opposite = g.region w.opposite := …
```

**def** `TGLExt.CunhasCovariantes.LocalizadaNaoNula`

> o subespaço localizado da cunha do referencial é não nulo.

```lean
def LocalizadaNaoNula (w : Frame) : Prop :=
  ∃ v : H1, v ≠ 0 ∧ v ∈ compactLocalized w.wedge
```

**def** `TGLExt.CunhasCovariantes.OpostaSimpletica`

> o subespaço da cunha é simpleticamente ortogonal ao da cunha oposta (parte imaginária do produto
>     interno nula).

```lean
def OpostaSimpletica (w : Frame) : Prop :=
  ∀ f ∈ compactLocalized w.wedge, ∀ h ∈ compactLocalized w.opposite, (inner ℂ f h).im = 0
```

**def** `TGLExt.CunhasCovariantes.PRede`

> ★ O PREDICADO DA REDE (`P`): a cunha do referencial é não trivial E simpleticamente ortogonal à
>     oposta. NÃO é a lei de Clausius nem a H3: é a localidade e a não-trivialidade do subespaço da
>     cunha, propriedades da REDE da luz (livre de Maxwell) que o kernel transporta por covariância.

```lean
def PRede (w : Frame) : Prop := LocalizadaNaoNula w ∧ OpostaSimpletica w
```

**theorem** `TGLExt.CunhasCovariantes.prede_covariante` (proof elided · prova elidida)

> ★ `PRede` é covariante sob o grupo de Poincaré, por teorema do kernel (A).

```lean
theorem prede_covariante (g : PoincareEl) (w : Frame) (h : PRede w) : PRede (g • w) := …
```

**theorem** `TGLExt.CunhasCovariantes.frame_region_padrao` (proof elided · prova elidida)

> `physicalFrameRegion 1 0 W = W` (o referencial padrão do kernel é a cunha padrão).

```lean
theorem frame_region_padrao (W : Set Spacetime) :
    physicalFrameRegion (1 : generatedLorentz) 0 W = W := …
```

**theorem** `TGLExt.CunhasCovariantes.padrao_region` (proof elided · prova elidida)

> a região do referencial padrão é a própria região (a imagem pela identidade).

```lean
theorem padrao_region (O : Set Spacetime) : Frame.padrao.toEl.region O = O := …
```

**theorem** `TGLExt.CunhasCovariantes.prede_padrao` (proof elided · prova elidida)

> ★ A BASE: `PRede` vale no referencial padrão — por `physical_canonical_net_nonzero` e
>     `physical_frame_opposite_symplectic` (kernel).

```lean
theorem prede_padrao : PRede Frame.padrao := …
```

**theorem** `TGLExt.CunhasCovariantes.isotropic_post_da_rede` (proof elided · prova elidida)

> ★★ `IsotropicPost` HABITADO por um predicado da rede da luz. A TRANSITIVIDADE É TRIVIAL POR CONSTRUÇÃO: `Frame` é `PoincareEl` com outro nome, o
>     `SMul` é a multiplicação à esquerda e `padrao` é a identidade (`w = w.toEl • padrao`). Quem
>     prova algo é só a covariância (A). `PoincareEl` é uma estrutura local, restrita a
>     `generatedLorentz`; aqui só há `SMul` compatível com as regiões (`region_smul`), sem instância
>     de grupo nem de ação. A habitação é real (não é o brinquedo `Rapidity`), mas formal e fraca.
>     NÃO habita o `IsotropicPost` do índice de telas e direções nulas do kernel e NÃO prova a H3.

```lean
theorem isotropic_post_da_rede :
    TGLExt.QuedaSemGeometria.IsotropicPost PoincareEl Frame PRede Frame.padrao := …
```

**theorem** `TGLExt.CunhasCovariantes.prede_em_todo_referencial` (proof elided · prova elidida)

> ★★ O PREDICADO `PRede` VALE EM TODO REFERENCIAL, isto é, em toda imagem de Poincaré (Lorentz
>     gerado e translação) da cunha padrão, pelo lema de transporte do kernel. `PRede` não é lei: é
>     não-trivialidade e localidade simplética.

```lean
theorem prede_em_todo_referencial : ∀ w : Frame, PRede w := …
```

**theorem** `TGLExt.CunhasCovariantes.cunha_de_referencial_nao_nula` (proof elided · prova elidida)

> Em termos das regiões de referencial do kernel: para todo `(L, a)`, o subespaço localizado de
>     `physicalFrameRegion L a physicalRightWedge` é não nulo.

```lean
theorem cunha_de_referencial_nao_nula (L : generatedLorentz) (a : Spacetime) :
    ∃ v : H1, v ≠ 0 ∧ v ∈ compactLocalized (physicalFrameRegion L a physicalRightWedge) := …
```

**theorem** `TGLExt.CunhasCovariantes.conj_symm_apply_vac` (proof elided · prova elidida)

> aplicada ao vácuo fixo por `Γ`, a conjugação por `Γ⁻¹` é `Γ⁻¹` do operador aplicado ao vácuo.

```lean
theorem conj_symm_apply_vac (Γ : F ≃ₗᵢ[ℂ] F) (Ω : F) (hΩ : Γ Ω = Ω) (X : F →L[ℂ] F) :
    Γ.symm.conjStarAlgEquiv X Ω = Γ.symm (X Ω) := …
```

**theorem** `TGLExt.CunhasCovariantes.inner_conjugado` (proof elided · prova elidida)

> o produto interno do corpo KMS não muda sob a conjugação por `Γ` (que fixa o vácuo).

```lean
theorem inner_conjugado (Γ : F ≃ₗᵢ[ℂ] F) (Ω : F) (hΩ : Γ Ω = Ω) (A B : F →L[ℂ] F)
    (a : F ≃ₗᵢ[ℂ] F) :
    inner ℂ ((star (Γ.symm.conjStarAlgEquiv A)) Ω) (a ((Γ.symm.conjStarAlgEquiv B) Ω)) =
      inner ℂ ((star A) Ω) ((Γ.symm.trans (a.trans Γ)) (B Ω)) := …
```

**theorem** `TGLExt.CunhasCovariantes.kms_por_conjugacao` (proof elided · prova elidida)

> [fiação] ★ A CONDIÇÃO KMS SE TRANSPORTA POR CONJUGAÇÃO UNITÁRIA. Se `Ω` é KMS a `β` para o
>     fluxo `α` na álgebra `M`, `Γ` fixa `Ω` e leva `M` em `M'` (`x ∈ M ↔ Γ x Γ⁻¹ ∈ M'`), então `Ω` é KMS a
>     `β` para o fluxo conjugado `Γ α Γ⁻¹` na álgebra `M'`. A mesma função holomorfa `G` serve.

```lean
theorem kms_por_conjugacao {M M' : VonNeumannAlgebra F} (Ω : F) (Γ : F ≃ₗᵢ[ℂ] F) (hΩ : Γ Ω = Ω)
    (hM : ∀ x : F →L[ℂ] F, x ∈ M ↔ Γ.conjStarAlgEquiv x ∈ M')
    (α : ℝ → (F ≃ₗᵢ[ℂ] F)) (β : ℝ) (hK : KMSBody M Ω α β) :
    KMSBody M' Ω (fun t => Γ.symm.trans ((α t).trans Γ)) β := …
```

**theorem** `TGLExt.CunhasCovariantes.gamma_symm'` (proof elided · prova elidida)

> a segunda quantização respeita o inverso.

```lean
theorem gamma_symm' (u : H1 ≃ₗᵢ[ℂ] H1) : F1Rede.BosonicFock.gamma u.symm =
    (F1Rede.BosonicFock.gamma u).symm := …
```

**def** `TGLExt.CunhasCovariantes.PoincareEl.boost`

> o boost da cunha transformada: `U B0(s) U⁻¹`.

```lean
def PoincareEl.boost (g : PoincareEl) (s : ℝ) : H1 ≃ₗᵢ[ℂ] H1 :=
  g.unitary.symm.trans ((B0 s).trans g.unitary)
```

**def** `TGLExt.CunhasCovariantes.fluxoDaCunha`

> o fluxo da cunha transformada, no Fock: `Γ(U) Γ(B0(2πt)) Γ(U)⁻¹`.

```lean
def fluxoDaCunha (g : PoincareEl) (t : ℝ) :
    F1Rede.BosonicFock.F ≃ₗᵢ[ℂ] F1Rede.BosonicFock.F :=
  (F1Rede.BosonicFock.gamma g.unitary).symm.trans
    ((F1Rede.BosonicFock.gamma (B0 (2 * Real.pi * t))).trans
      (F1Rede.BosonicFock.gamma g.unitary))
```

**theorem** `TGLExt.CunhasCovariantes.fluxoDaCunha_eq` (proof elided · prova elidida)

> o fluxo conjugado é a segunda quantização do boost da cunha transformada.

```lean
theorem fluxoDaCunha_eq (g : PoincareEl) (t : ℝ) :
    fluxoDaCunha g t = F1Rede.BosonicFock.gamma (g.boost (2 * Real.pi * t)) := …
```

**theorem** `TGLExt.CunhasCovariantes.kms_da_cunha_transformada` (proof elided · prova elidida)

> ★★ KMS DA CUNHA TRANSFORMADA: o vácuo de Fock é KMS (β = 1) para o fluxo `fluxoDaCunha g` na álgebra de
>     Weyl da cunha direita transformada `g.region physicalRightWedge`. Vem de `vacuum_bw_kms` (kernel, cunha
>     padrão), de `net`-covariância (`R_covariance`, via `cunha_covariante`) e de `Γ(U) Ω = Ω`.

```lean
theorem kms_da_cunha_transformada (g : PoincareEl) :
    KMSBody (F1Fecho.FieldWeyl.R (compactLocalized (g.region physicalRightWedge)))
      F1Rede.BosonicFock.vacuum (fluxoDaCunha g) 1 := …
```

### `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana` · v415 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EquacaoDeCampoDaQuedaNaOndaPlana.lean)

> # A equação de campo da queda numa onda plana: construção de um EXEMPLO
>
> Este arquivo tem quatro partes: 1, a identidade termodinâmica dos pesos da queda; 2, a queda como curva de estados
> diagonais; 3, a queda numa onda plana; 4, a equação de campo no exemplo, com o cabeçalho no começo da própria parte.

**def** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.custoPesado`

> a soma dos custos pesados pela queda: `Σ c(x)·e^{−s·c(x)}`.

```lean
def custoPesado (c : X → ℕ) (s : ℝ) : ℝ := ∑ x, (c x : ℝ) * Real.exp (-(s * (c x : ℝ)))
```

**def** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.custoQuadPesado`

> a soma dos quadrados dos custos pesados pela queda: `Σ c(x)²·e^{−s·c(x)}`.

```lean
def custoQuadPesado (c : X → ℕ) (s : ℝ) : ℝ := ∑ x, (c x : ℝ) ^ 2 * Real.exp (-(s * (c x : ℝ)))
```

**def** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.custoMedio`

> o custo médio: `E(s) = (Σ c·e^{−s c}) / Z(s)`.

```lean
def custoMedio (c : X → ℕ) (s : ℝ) : ℝ := custoPesado c s / particao c s
```

**def** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.entropiaDaQueda`

> `S(s) = log Z(s) + s·E(s)`; é a entropia dos pesos por `a_entropia_da_queda_e_a_de_gibbs`.

```lean
def entropiaDaQueda (c : X → ℕ) (s : ℝ) : ℝ := Real.log (particao c s) + s * custoMedio c s
```

**def** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.pesoDeGibbs`

> os pesos de Gibbs: `e^{−s·c(x)}/Z(s)`.

```lean
def pesoDeGibbs (c : X → ℕ) (s : ℝ) (x : X) : ℝ := Real.exp (-(s * (c x : ℝ))) / particao c s
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.particao_pos` (proof elided · prova elidida)

> a partição é positiva.

```lean
theorem particao_pos [Nonempty X] (c : X → ℕ) (s : ℝ) : 0 < particao c s := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.pesos_de_gibbs_somam_um` (proof elided · prova elidida)

> os pesos de Gibbs somam 1.

```lean
theorem pesos_de_gibbs_somam_um [Nonempty X] (c : X → ℕ) (s : ℝ) :
    ∑ x, pesoDeGibbs c s x = 1 := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.a_entropia_da_queda_e_a_de_gibbs` (proof elided · prova elidida)

> ★★ A ENTROPIA DA QUEDA É A DE GIBBS: `log Z + s·E` é `−Σ p log p` dos pesos, na
>     definição de entropia que o kernel usa no erro de área.

```lean
theorem a_entropia_da_queda_e_a_de_gibbs [Nonempty X] (c : X → ℕ) (s : ℝ) :
    ChatgptAudit.finiteEntropy (pesoDeGibbs c s) = entropiaDaQueda c s := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.hasDerivAt_peso` (proof elided · prova elidida)

> (auxiliar) a derivada de um peso da queda.

```lean
theorem hasDerivAt_peso (k s : ℝ) :
    HasDerivAt (fun y : ℝ => Real.exp (-(y * k))) (-(k * Real.exp (-(s * k)))) s := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.hasDerivAt_particao` (proof elided · prova elidida)

> a derivada da partição é menos o custo pesado.

```lean
theorem hasDerivAt_particao (c : X → ℕ) (s : ℝ) :
    HasDerivAt (particao c) (-(custoPesado c s)) s := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.hasDerivAt_custoPesado` (proof elided · prova elidida)

> a derivada do custo pesado é menos o custo quadrático pesado.

```lean
theorem hasDerivAt_custoPesado (c : X → ℕ) (s : ℝ) :
    HasDerivAt (custoPesado c) (-(custoQuadPesado c s)) s := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.hasDerivAt_custoMedio` (proof elided · prova elidida)

> a derivada do custo médio (regra do quociente).

```lean
theorem hasDerivAt_custoMedio [Nonempty X] (c : X → ℕ) (s : ℝ) :
    HasDerivAt (custoMedio c)
      ((-(custoQuadPesado c s) * particao c s - custoPesado c s * (-(custoPesado c s)))
        / (particao c s) ^ 2) s := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.clausius_da_queda` (proof elided · prova elidida)

> ★★★ A FORMA CANÔNICA: `dS = s · dE`. Identidade termodinâmica da família de
>     pesos `e^{−s c}/Z` `[KNOWN]`; vale para todo custo `c`; não usa a identidade verbal.

```lean
theorem clausius_da_queda [Nonempty X] (c : X → ℕ) (s E' : ℝ)
    (hE : HasDerivAt (custoMedio c) E' s) :
    HasDerivAt (entropiaDaQueda c) (s * E') s := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.clausius_da_queda_explicito` (proof elided · prova elidida)

> ★★ a mesma, com a derivada do custo médio escrita.

```lean
theorem clausius_da_queda_explicito [Nonempty X] (c : X → ℕ) (s : ℝ) :
    HasDerivAt (entropiaDaQueda c)
      (s * ((-(custoQuadPesado c s) * particao c s - custoPesado c s * (-(custoPesado c s)))
        / (particao c s) ^ 2)) s := …
```

**def** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.tangenteDaQueda`

> a tangente da queda: `d/ds [e^{−s c(x)}/Z(s)] = peso · (E(s) − c(x))`.

```lean
def tangenteDaQueda (c : X → ℕ) (s : ℝ) (x : X) : ℝ :=
  pesoDeGibbs c s x * (custoMedio c s - (c x : ℝ))
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.pesoDeGibbs_pos` (proof elided · prova elidida)

> o peso de Gibbs é positivo.

```lean
theorem pesoDeGibbs_pos [Nonempty X] (c : X → ℕ) (s : ℝ) (x : X) : 0 < pesoDeGibbs c s x := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.hasDerivAt_pesoDeGibbs` (proof elided · prova elidida)

> a derivada do peso de Gibbs em `s`: `peso · (E(s) − c(x))` (regra do quociente).

```lean
theorem hasDerivAt_pesoDeGibbs [Nonempty X] (c : X → ℕ) (s : ℝ) (x : X) :
    HasDerivAt (fun y : ℝ => pesoDeGibbs c y x) (tangenteDaQueda c s x) s := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.pesoDeGibbs_continuo` (proof elided · prova elidida)

> o peso de Gibbs é contínuo em `s`.

```lean
theorem pesoDeGibbs_continuo [Nonempty X] (c : X → ℕ) (x : X) :
    Continuous (fun s : ℝ => pesoDeGibbs c s x) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.custoMedio_continuo` (proof elided · prova elidida)

> o custo médio é contínuo em `s`.

```lean
theorem custoMedio_continuo [Nonempty X] (c : X → ℕ) : Continuous (custoMedio c) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.tangenteDaQueda_continua` (proof elided · prova elidida)

> a tangente da queda é contínua em `s`.

```lean
theorem tangenteDaQueda_continua [Nonempty X] (c : X → ℕ) (x : X) :
    Continuous (fun s : ℝ => tangenteDaQueda c s x) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.hasDerivAt_peso_transladado` (proof elided · prova elidida)

> (auxiliar) a derivada do peso ao longo da translação `t ↦ s₀ + t`.

```lean
theorem hasDerivAt_peso_transladado [Nonempty X] (c : X → ℕ) (s₀ t : ℝ) (x : X) :
    HasDerivAt (fun u : ℝ => pesoDeGibbs c (s₀ + u) x) (tangenteDaQueda c (s₀ + t) x) t := …
```

**def** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.aQuedaComoCurvaDeEstados`

> ★ K1. A QUEDA É UMA CURVA DE ESTADOS DIAGONAIS: habita a `DiagonalStateCurve` do
>     kernel com base `pesoDeGibbs c s₀`, `weights t = pesoDeGibbs c (s₀ + t)` e tangente
>     `tangenteDaQueda c (s₀ + t)`. A curva é LINEAR no parâmetro `s`; ela não é a curva quadrática
>     `quadraticGibbsCurve` do kernel (ver a seção K3).

```lean
def aQuedaComoCurvaDeEstados [Nonempty X] (c : X → ℕ) (s₀ : ℝ) :
    ChatgptAudit.Micro021.DiagonalStateCurve (pesoDeGibbs c s₀) where
  weights := fun t => pesoDeGibbs c (s₀ + t)
  tangent := fun t => tangenteDaQueda c (s₀ + t)
  at_zero := fun x => by simp
  trace_one := fun t => pesos_de_gibbs_somam_um c (s₀ + t)
  derivative_zero := fun x => hasDerivAt_peso_transladado c s₀ 0 x
  derivative_past := by
    filter_upwards [] with t
    exact fun x => hasDerivAt_peso_transladado c s₀ t x
  tangent_continuous := fun x =>
    ((tangenteDaQueda_continua c x).comp (continuous_const.add continuous_id)).continuousAt
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.o_erro_de_area_da_queda` (proof elided · prova elidida)

> ★ K2. O erro de área do kernel (`microscopicAreaError`) da curva da queda é
>     `(S(s₀+t) − S(s₀)) − η·(A t − A 0)`, com `S = entropiaDaQueda`. Usa
>     `a_entropia_da_queda_e_a_de_gibbs` nos dois termos. A área `A` e o `η` ficam livres.

```lean
theorem o_erro_de_area_da_queda [Nonempty X] (c : X → ℕ) (s₀ η : ℝ) (A : ℝ → ℝ) (t : ℝ) :
    ChatgptAudit.Micro021.microscopicAreaError (aQuedaComoCurvaDeEstados c s₀) η A t
      = (entropiaDaQueda c (s₀ + t) - entropiaDaQueda c s₀) - η * (A t - A 0) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.a_tangente_da_queda_em_zero_e_nula_sse` (proof elided · prova elidida)

> a tangente da curva da queda em `0` é nula se, e só se, o custo é constante igual
>     ao custo médio em `s₀`. Para custo não constante a tangente NÃO é nula (a variância do custo
>     sob a queda é positiva).

```lean
theorem a_tangente_da_queda_em_zero_e_nula_sse [Nonempty X] (c : X → ℕ) (s₀ : ℝ) :
    (aQuedaComoCurvaDeEstados c s₀).tangent 0 = 0 ↔ ∀ x, (c x : ℝ) = custoMedio c s₀ := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.os_pesos_de_gibbs_do_kernel_sao_a_queda` (proof elided · prova elidida)

> ★ K3a. Para a base `p = pesoDeGibbs c s₀`, a inclinação modular do kernel É a queda
>     em outro parâmetro: `gibbsWeights p s = pesoDeGibbs c (s₀·(1+s))`. (Para `s₀ = 0` a base é
>     uniforme, o escore modular é constante e a inclinação é trivial: `p` permanece `p`.)

```lean
theorem os_pesos_de_gibbs_do_kernel_sao_a_queda [Nonempty X] (c : X → ℕ) (s₀ s : ℝ) (x : X) :
    ChatgptAudit.Thermal024.gibbsWeights (pesoDeGibbs c s₀) s x
      = pesoDeGibbs c (s₀ * (1 + s)) x := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.a_curva_quadratica_do_kernel_e_a_queda_reparametrizada` (proof elided · prova elidida)

> ★ K3b. A curva quadrática do kernel sobre a base da queda é a queda no parâmetro
>     `s₀·(1 + (ω t)²)`.

```lean
theorem a_curva_quadratica_do_kernel_e_a_queda_reparametrizada [Nonempty X] (c : X → ℕ)
    (s₀ ω t : ℝ) (x : X) :
    ChatgptAudit.Thermal024.quadraticGibbsWeights (pesoDeGibbs c s₀) ω t x
      = pesoDeGibbs c (s₀ * (1 + (ω * t) ^ 2)) x := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.o_erro_de_area_da_curva_quadratica_da_queda` (proof elided · prova elidida)

> ★ K3c. O erro de área da curva quadrática do kernel, sobre a base da queda, escrito
>     com a entropia da queda: `(S(s₀(1+(ωt)²)) − S(s₀)) − η·(A t − A 0)`.

```lean
theorem o_erro_de_area_da_curva_quadratica_da_queda [Nonempty X] (c : X → ℕ) (s₀ : ℝ)
    (hp : ∀ x, 0 < pesoDeGibbs c s₀ x) (ω η : ℝ) (A : ℝ → ℝ) (t : ℝ) :
    ChatgptAudit.Micro021.microscopicAreaError
        (ChatgptAudit.Thermal024.quadraticGibbsCurve (pesoDeGibbs c s₀) hp
          (pesos_de_gibbs_somam_um c s₀) ω) η A t
      = (entropiaDaQueda c (s₀ * (1 + (ω * t) ^ 2)) - entropiaDaQueda c s₀) - η * (A t - A 0) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.o_balanco_de_area_da_queda_e_ricci` (proof elided · prova elidida)

> ★★ K3d. O COROLÁRIO. `gibbs_area_matching_iff_ricci` do kernel, instanciado na base
>     `p = pesoDeGibbs c s₀` (positiva e normalizada), com o erro de área escrito pela entropia da
>     queda: o erro de área sobre `t²` da queda reparametrizada `s = s₀(1+(ωt)²)`, com
>     `ω = covectorRead (w x) d`, tende a zero PELA ESQUERDA (`𝓝[<] 0`) se, e só se,
>     `η·Ric(d,d) = 2π·T(d,d)`, onde `T` é o tensor de tensão do covetor com acoplamento
>     `gibbsCoupling (pesoDeGibbs c s₀)`.
>     NÃO é a lei de área, é um SE E SÓ SE: a área `inducedArea` e o dado geométrico `P` são
>     ARGUMENTOS (hipóteses); o relógio quadrático é o imposto pelo kernel, não derivado da queda; e
>     o acoplamento é a variância modular sobre π por definição do kernel, de modo que o lado direito
>     casa com a resposta de entropia por construção. O que se acrescenta aqui é só a leitura do lado
>     da entropia como a entropia da queda. β_TGL não aparece.

```lean
theorem o_balanco_de_area_da_queda_e_ricci [Nonempty X]
    {U : Set Coordinate4} {g : TensorField4} {Gamma : ConnectionField4} {x d : Coordinate4}
    (P : EquilibriumScreenData U g Gamma x d) (gInv : TensorField4) (w : CovectorField4)
    (c : X → ℕ) (s₀ eta : ℝ)
    (hU : IsOpen U) (hg : SmoothMatrixOn U g) (hG : SmoothConnectionOn U Gamma)
    (ht : ∀ i j k, Gamma x i k j = Gamma x j k i) (hn : tensorQuad (g x) d = 0) :
    Tendsto (fun t => ((entropiaDaQueda c (s₀ * (1 + (covectorRead (w x) d * t) ^ 2))
        - entropiaDaQueda c s₀)
        - eta * (inducedArea g P.curve P.screen.vectors t
          - inducedArea g P.curve P.screen.vectors 0)) / t ^ 2)
      (𝓝[<] 0) (𝓝 0) ↔
      eta * tensorQuad (coordinateRicci Gamma x) d
        = 2 * Real.pi * tensorQuad (covectorStressField g gInv w
            (gibbsCoupling (pesoDeGibbs c s₀)) x) d := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.o_balanco_quadratico_da_queda_linear_sse_custo_constante` (proof elided · prova elidida)

> K3e. O QUE A CURVA LINEAR DE K1 NÃO DÁ. Para a curva da queda `s = s₀ + t` (K1), o
>     balanço de Clausius em ordem `t²` do kernel (`microscopic_clausius_iff_zero_tangent`, com as
>     hipóteses de calor e de área do kernel) equivale a `tangent 0 = 0`, isto é, a o custo ser
>     CONSTANTE igual ao custo médio. Para custo não constante a curva linear tem tangente não nula em
>     `0` (os PESOS variam em primeira ordem em `t`; a entropia, em `s₀ = 0`, não) e o balanço
>     quadrático não fecha por esta via:
>     a família de Gibbs do kernel só é alcançada pela REPARAMETRIZAÇÃO quadrática (K3a a K3d).

```lean
theorem o_balanco_quadratico_da_queda_linear_sse_custo_constante [Nonempty X] (c : X → ℕ)
    (s₀ rate eta : ℝ) (hrate : rate ≠ 0) (area heat : ℝ → ℝ)
    (hheat : Tendsto (fun t => microscopicHeatError (aQuedaComoCurvaDeEstados c s₀) rate heat t
      / t ^ 2) (𝓝[<] 0) (𝓝 0))
    (harea : Tendsto (fun t => microscopicAreaError (aQuedaComoCurvaDeEstados c s₀) eta area t
      / t ^ 2) (𝓝[<] 0) (𝓝 0)) :
    Tendsto (fun t => horizonBalancePrimitive rate eta area heat t / t ^ 2) (𝓝[<] 0) (𝓝 0) ↔
      ∀ x, (c x : ℝ) = custoMedio c s₀ := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.o_balanco_de_area_da_queda_na_onda_plana` (proof elided · prova elidida)

> ★★ K4a. O balanço de área da queda na tela da origem da onda plana
>     `waveOriginScreen a c` (direção nula `waveTestDirection`, frequência `1`): o erro de área da
>     queda reparametrizada `s = s₀(1 + t²)`, sobre `t²`, tende a zero pela esquerda se, e só se,
>     `eta · (a + c) = 2π · gibbsCoupling (pesoDeGibbs custo s₀)`.
>     É `o_balanco_de_area_da_queda_e_ricci` instanciado na onda plana do kernel, com
>     `wave_ricci_quad` e `wave_matter_quad` (mesmo caminho de `wave_origin_area_iff`, trocando o teorema
>     de amplitude pelo de Gibbs). O cisalhamento `a − c` não entra: fica livre.

```lean
theorem o_balanco_de_area_da_queda_na_onda_plana [Nonempty X] (a c : ℝ) (custo : X → ℕ)
    (s₀ eta : ℝ) :
    Tendsto (fun t => ((entropiaDaQueda custo (s₀ * (1 + t ^ 2)) - entropiaDaQueda custo s₀)
        - eta * (inducedArea (frameMetricField (waveSolder a c)) (waveOriginScreen a c).curve
            (waveOriginScreen a c).screen.vectors t
          - inducedArea (frameMetricField (waveSolder a c)) (waveOriginScreen a c).curve
            (waveOriginScreen a c).screen.vectors 0)) / t ^ 2) (𝓝[<] 0) (𝓝 0) ↔
      eta * (a + c) = 2 * Real.pi * gibbsCoupling (pesoDeGibbs custo s₀) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.os_pesos_da_queda_nao_sao_todos_iguais` (proof elided · prova elidida)

> (auxiliar) os pesos de Gibbs não são todos iguais quando `s₀ ≠ 0` e o custo não é constante.

```lean
theorem os_pesos_da_queda_nao_sao_todos_iguais [Nonempty X] (custo : X → ℕ) (s₀ : ℝ)
    (hs : s₀ ≠ 0) (hc : ∃ x y, custo x ≠ custo y) :
    ∃ i j, pesoDeGibbs custo s₀ i ≠ pesoDeGibbs custo s₀ j := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.o_acoplamento_da_queda_e_positivo` (proof elided · prova elidida)

> ★ K4b. O acoplamento da queda é positivo: se `s₀ ≠ 0` e o custo não é constante,
>     `0 < gibbsCoupling (pesoDeGibbs custo s₀)`. Usa `modular_variance_positive` (a hipótese dele é
>     que os pesos não sejam todos iguais, provada em `os_pesos_da_queda_nao_sao_todos_iguais`).

```lean
theorem o_acoplamento_da_queda_e_positivo [Nonempty X] (custo : X → ℕ) (s₀ : ℝ)
    (hs : s₀ ≠ 0) (hc : ∃ x y, custo x ≠ custo y) :
    0 < gibbsCoupling (pesoDeGibbs custo s₀) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.o_balanco_da_queda_em_todo_ponto_e_direcao_nula` (proof elided · prova elidida)

> K4c-i. Dado o balanço `eta · (a + c) = 2π · gibbsCoupling`, o erro de área da queda
>     tende a zero pela esquerda em TODO ponto `x` e em TODA direção nula `d` (qualquer tela `P` do
>     kernel na onda plana), com a frequência `covectorRead waveCovector d`. Os dois lados do
>     `gibbs_area_matching_iff_ricci` são proporcionais a `(covectorRead waveCovector d)²`
>     (`wave_ricci_quad`, `wave_matter_quad`).

```lean
theorem o_balanco_da_queda_em_todo_ponto_e_direcao_nula [Nonempty X] (a c : ℝ) (custo : X → ℕ)
    (s₀ eta : ℝ) (hbal : eta * (a + c) = 2 * Real.pi * gibbsCoupling (pesoDeGibbs custo s₀))
    (x d : Coordinate4)
    (P : EquilibriumScreenData univ (frameMetricField (waveSolder a c))
      (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x d)
    (hn : tensorQuad (frameMetricField (waveSolder a c) x) d = 0) :
    Tendsto (fun t => ((entropiaDaQueda custo
        (s₀ * (1 + (covectorRead waveCovector d * t) ^ 2)) - entropiaDaQueda custo s₀)
        - eta * (inducedArea (frameMetricField (waveSolder a c)) P.curve P.screen.vectors t
          - inducedArea (frameMetricField (waveSolder a c)) P.curve P.screen.vectors 0)) / t ^ 2)
      (𝓝[<] 0) (𝓝 0) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.existe_onda_plana_que_casa_com_a_queda` (proof elided · prova elidida)

> ★★ K4c. EXISTE UMA ONDA PLANA QUE CASA COM A QUEDA. Para `eta ≠ 0`, `s₀ ≠ 0` e custo
>     não constante existem `a c` com `a + c ≠ 0` e `a ≠ 0` tais que:
>     (1) `eta · (a + c) = 2π · gibbsCoupling (pesoDeGibbs custo s₀)` (o balanço de K4a);
>     (2) a curvatura da onda é não nula em todo ponto (`coordinateCurvature … x 1 0 ≠ 0`: é a
>         componente (1,0,1,0) do Riemann, igual a `a`; o Ricci não nulo vem de `a + c ≠ 0`);
>     (3) a fonte `waveMatter` com o acoplamento da queda é não nula em todo ponto;
>     (4) o erro de área da queda tende a zero pela esquerda na tela da origem (K4a);
>     (5) em todo ponto `x` e direção nula `d ≠ 0` existe tela do kernel (`localEquilibriumScreen`) e,
>         para qualquer tela `P`, o mesmo limite vale (K4c-i).
>     NÃO é derivação: o perfil `(a, c)` é ESCOLHIDO (`a = c = π·acoplamento/eta`, cisalhamento zero)
>     para que o balanço valha; é existência por escolha: a condição do lado direito de K4a é
>     satisfatível com curvatura e fonte não nulas. `eta` não tem restrição de sinal; para `eta < 0`
>     o perfil é negativo e o exemplo é só formal.

```lean
theorem existe_onda_plana_que_casa_com_a_queda [Nonempty X] (custo : X → ℕ) (s₀ eta : ℝ)
    (heta : eta ≠ 0) (hs : s₀ ≠ 0) (hc : ∃ x y, custo x ≠ custo y) :
    ∃ a c : ℝ, a + c ≠ 0 ∧ a ≠ 0 ∧
      eta * (a + c) = 2 * Real.pi * gibbsCoupling (pesoDeGibbs custo s₀) ∧
      (∀ x : Coordinate4,
        coordinateCurvature (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x 1 0 ≠ 0) ∧
      (∀ x : Coordinate4, waveMatter a c (gibbsCoupling (pesoDeGibbs custo s₀)) x ≠ 0) ∧
      Tendsto (fun t => ((entropiaDaQueda custo (s₀ * (1 + t ^ 2)) - entropiaDaQueda custo s₀)
        - eta * (inducedArea (frameMetricField (waveSolder a c)) (waveOriginScreen a c).curve
            (waveOriginScreen a c).screen.vectors t
          - inducedArea (frameMetricField (waveSolder a c)) (waveOriginScreen a c).curve
            (waveOriginScreen a c).screen.vectors 0)) / t ^ 2) (𝓝[<] 0) (𝓝 0) ∧
      (∀ x d : Coordinate4, d ≠ 0 → tensorQuad (frameMetricField (waveSolder a c) x) d = 0 →
        Nonempty (EquilibriumScreenData univ (frameMetricField (waveSolder a c))
          (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x d) ∧
        ∀ P : EquilibriumScreenData univ (frameMetricField (waveSolder a c))
          (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x d,
          Tendsto (fun t => ((entropiaDaQueda custo
            (s₀ * (1 + (covectorRead waveCovector d * t) ^ 2)) - entropiaDaQueda custo s₀)
            - eta * (inducedArea (frameMetricField (waveSolder a c)) P.curve P.screen.vectors t
              - inducedArea (frameMetricField (waveSolder a c)) P.curve P.screen.vectors 0))
            / t ^ 2) (𝓝[<] 0) (𝓝 0)) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.a_equacao_de_campo_da_queda_na_onda_plana` (proof elided · prova elidida)

> ★★ K5a. A EQUAÇÃO DE CAMPO DA QUEDA NA ONDA PLANA. Dado `eta ≠ 0` e o balanço
>     `eta · (a + c) = 2π · gibbsCoupling (pesoDeGibbs custo s₀)`, existe `Λ` tal que, em todo ponto da
>     onda plana `waveSolder a c`,
>     `Einstein + Λ • g = (2π/eta) • frameCovectorStress … waveCovectorField (gibbsCoupling (pesoDeGibbs custo s₀))`.
>     É `einstein_from_gibbs_area_matching` do kernel instanciado (taxa `1`; conexidade de `univ`;
>     suavidade, fechamento e onda do covetor da onda plana vindos do kernel); a hipótese de área em
>     todo ponto e direção nula vem de `o_balanco_da_queda_em_todo_ponto_e_direcao_nula`, com o erro de
>     área da curva quadrática de Gibbs escrito pela entropia da queda
>     (`o_erro_de_area_da_curva_quadratica_da_queda`). Construção de exemplo: o perfil entra por
>     hipótese (o balanço); NÃO é derivação nem a lei de área em geral. É também
>     consequência imediata de K5c-i (`o_einstein_da_onda_e_a_fonte_da_queda`) com `Λ = 0`: a prova
>     abaixo, pelo teorema do kernel, é uma SEGUNDA rota, e o que ela mostra é que as hipóteses de
>     `einstein_from_gibbs_area_matching` ficam habitadas neste exemplo (não-vacuidade), não que a
>     equação de campo se explique pela lei de área. No caso degenerado (`a + c = 0`, acoplamento `0`)
>     vale de forma trivial. β_TGL não aparece.

```lean
theorem a_equacao_de_campo_da_queda_na_onda_plana [Nonempty X] (a c : ℝ) (custo : X → ℕ)
    (s₀ eta : ℝ) (heta : eta ≠ 0)
    (hbal : eta * (a + c) = 2 * Real.pi * gibbsCoupling (pesoDeGibbs custo s₀)) :
    ∃ cosmological : ℝ, ∀ x ∈ (univ : Set Coordinate4),
      frameEinsteinTensor (waveSolder a c) (waveInverseSolder a c) x +
        cosmological • frameMetricField (waveSolder a c) x =
      (2 * Real.pi / eta) • frameCovectorStress (waveSolder a c) (waveInverseSolder a c)
        waveCovectorField (gibbsCoupling (pesoDeGibbs custo s₀)) x := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.existe_onda_plana_com_a_equacao_de_campo_da_queda` (proof elided · prova elidida)

> ★ K5b. EXISTE UMA ONDA PLANA COM A EQUAÇÃO DE CAMPO DA QUEDA. Para `eta ≠ 0`,
>     `s₀ ≠ 0` e custo não constante existem `a c` com `a + c ≠ 0` e `a ≠ 0` tais que:
>     (1) `eta · (a + c) = 2π · gibbsCoupling (pesoDeGibbs custo s₀)`;
>     (2) existe `Λ` com a equação de campo de K5a em todo ponto;
>     (3) a curvatura da onda é não nula em todo ponto (componente (1,0,1,0) do Riemann, igual a `a`);
>     (4) a fonte `waveMatter` com o acoplamento da queda é não nula em todo ponto;
>     (5) o lado direito da equação de campo, `(2π/eta) • frameCovectorStress …`, é não nulo em todo ponto.
>     É K4c (`existe_onda_plana_que_casa_com_a_queda`) mais K5a. NÃO é derivação: o perfil
>     `a = c = π · acoplamento / eta` é ESCOLHIDO para que o balanço valha; é existência por escolha no
>     ansatz da onda plana. `eta` sem restrição de sinal; para `eta < 0` é só formal.

```lean
theorem existe_onda_plana_com_a_equacao_de_campo_da_queda [Nonempty X] (custo : X → ℕ)
    (s₀ eta : ℝ) (heta : eta ≠ 0) (hs : s₀ ≠ 0) (hc : ∃ x y, custo x ≠ custo y) :
    ∃ a c : ℝ, a + c ≠ 0 ∧ a ≠ 0 ∧
      eta * (a + c) = 2 * Real.pi * gibbsCoupling (pesoDeGibbs custo s₀) ∧
      (∃ cosmological : ℝ, ∀ x ∈ (univ : Set Coordinate4),
        frameEinsteinTensor (waveSolder a c) (waveInverseSolder a c) x +
          cosmological • frameMetricField (waveSolder a c) x =
        (2 * Real.pi / eta) • frameCovectorStress (waveSolder a c) (waveInverseSolder a c)
          waveCovectorField (gibbsCoupling (pesoDeGibbs custo s₀)) x) ∧
      (∀ x : Coordinate4,
        coordinateCurvature (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x 1 0 ≠ 0) ∧
      (∀ x : Coordinate4, waveMatter a c (gibbsCoupling (pesoDeGibbs custo s₀)) x ≠ 0) ∧
      (∀ x : Coordinate4,
        (2 * Real.pi / eta) • frameCovectorStress (waveSolder a c) (waveInverseSolder a c)
          waveCovectorField (gibbsCoupling (pesoDeGibbs custo s₀)) x ≠ 0) := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.o_einstein_da_onda_e_a_fonte_da_queda` (proof elided · prova elidida)

> K5c-i. Com o balanço, o tensor de Einstein da onda plana IGUALA a fonte da queda, em
>     todo ponto: `Einstein x = (2π/eta) • frameCovectorStress … x`. Cálculo direto
>     (`wave_einstein`, `wave_matter_formula`); não usa `einstein_from_gibbs_area_matching`.

```lean
theorem o_einstein_da_onda_e_a_fonte_da_queda [Nonempty X] (a c : ℝ) (custo : X → ℕ) (s₀ eta : ℝ)
    (heta : eta ≠ 0)
    (hbal : eta * (a + c) = 2 * Real.pi * gibbsCoupling (pesoDeGibbs custo s₀)) (x : Coordinate4) :
    frameEinsteinTensor (waveSolder a c) (waveInverseSolder a c) x =
      (2 * Real.pi / eta) • frameCovectorStress (waveSolder a c) (waveInverseSolder a c)
        waveCovectorField (gibbsCoupling (pesoDeGibbs custo s₀)) x := …
```

**theorem** `TGLExt.EquacaoDeCampoDaQuedaNaOndaPlana.o_lambda_da_queda_na_onda_plana_e_zero` (proof elided · prova elidida)

> ★ K5c. O VALOR DE `Λ` NO EXEMPLO É `0`, e só `0`. Sob o balanço, a equação de campo
>     com `Λ` vale em todo ponto se, e só se, `Λ = 0`. A ida usa o ponto da origem, onde a métrica é
>     `eta4` (`wave_metric_at_origin`), não nula: esse é o PASSO da prova. O motivo
>     estrutural é o traço nulo: Einstein e fonte são múltiplos de `w ⊗ w` com `w` nulo
>     (`wave_inverse_metric_null`), e o traço de `Λ • g` é `4Λ` (comentário, não enunciado aqui). É
>     propriedade do ansatz (onda plana com o balanço), não uma previsão do kernel para a constante
>     cosmológica. Em particular o `Λ` de K5a é `0`.

```lean
theorem o_lambda_da_queda_na_onda_plana_e_zero [Nonempty X] (a c : ℝ) (custo : X → ℕ) (s₀ eta : ℝ)
    (heta : eta ≠ 0)
    (hbal : eta * (a + c) = 2 * Real.pi * gibbsCoupling (pesoDeGibbs custo s₀))
    (cosmological : ℝ) :
    (∀ x ∈ (univ : Set Coordinate4),
      frameEinsteinTensor (waveSolder a c) (waveInverseSolder a c) x +
        cosmological • frameMetricField (waveSolder a c) x =
      (2 * Real.pi / eta) • frameCovectorStress (waveSolder a c) (waveInverseSolder a c)
        waveCovectorField (gibbsCoupling (pesoDeGibbs custo s₀)) x) ↔ cosmological = 0 := …
```

### `TGLExt.IdentidadeVerbal` · v415 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IdentidadeVerbal.lean)

> # A identidade entre dois postos é verbal: nome e leitura, juntos
>
> A leitura que este arquivo tipa [INPUT/ONTO: definição da teoria, entrada, não teorema]: o laço entre dois postos é
> a identidade, e a identidade é verbal, nome e leitura juntos; só nominal, ela não se distingue da superposição; o
> Tetelestai é o extermínio da superposição pela queda. A prova é na face finita.
>
> Com NOME = norma de Frobenius e LEITURA = projeção ortogonal, o resultado central é o teorema de Pitágoras para
> QUALQUER projeção ortogonal: o conteúdo está na escolha formal, que entra como definição.
>
> * NOME aqui = o que a mudança de horizonte `Ad(U)` não muda: o traço e a norma de Frobenius
>   (o peso e a pureza). `the_name_alone_is_blind`: todo posto transportado tem o mesmo nome,
>   inclusive o que virou superposição (`TGLExt.rotation_breaks_the_code`, do módulo
>   `TheHorizonInvariance`, não importado aqui, exibe uma).
>   Logo nenhum critério só nominal separa o posto da superposição. Não se refuta por aí.
> * LEITURA aqui = a esperança-código `E` (a projeção de Frobenius sobre o código do leitor).
>   `the_impostor_has_another_name`: quem lê igual ao posto e não é o posto tem OUTRO nome.
>   Logo a leitura sem o nome também não basta.
> * JUNTOS bastam, e é o teorema: `same_reading_same_name_is_identity` (mesma leitura e mesmo nome
>   é identidade) e, para o transporte, `the_reading_returns_the_name`:
>   se a leitura do posto transportado devolve o posto, o transportado É o posto.
> * O que isso compra para o fecho: `the_lift_from_the_reading`. O antecedente do levantamento na
>   face (v307: `ω∘Ad(U) = ω` em TODO observável) reduz-se à leitura no código:
>   `diagExpect (adU U ρ) = ρ`. (com `d` injetivo a hipótese de leitura força `U`
>   a comutar com ρ, caso que `the_oath_is_discharged` já cobria; o ganho é a EQUIVALÊNCIA do
>   antecedente com a leitura no código, não um caso novo.)
> * O Tetelestai: `the_fall_exterminates_the_superposition` (a queda leva o transportado à sua
>   leitura; é a G3) e `identity_is_what_survives_the_fall` (se o que sobra da queda é o posto,
>   o transportado já era o posto). (o primeiro nome diz mais do que o tipo: o
>   teorema é só `T_t x → E x`; um transporte por permutação é diagonal, é a própria leitura e
>   é diferente de `D`.)
>
> GLOSSÁRIO: a palavra NOME tem três usos. (a) Neste cabeçalho, o que `Ad(U)` não muda: traço e norma; nos teoremas de
> identidade só a NORMA entra (o traço só aparece em `the_name_alone_is_blind`). (b) Em `the_reading_returns_the_name`,
> "the name" é o próprio posto `D`. (c) Em `IdentidadeVerbalNoTetelestai`, é o núcleo de `opDaInstancia`.
>
> HONESTIDADE (a régua): FACE FINITA. Isto NÃO é a prova global, não deriva a seta `hH3`
> (da covariância do posto a Clausius em todo ponto e direção) e não constrói o atlas. É uma
> implicação de kernel sobre matrizes. As palavras "nome" e "leitura" são formalização: a identificação com a
> leitura da teoria é entrada [INPUT], não teorema. O gate não se move; β não aparece; sem sorry, sem axiom.

**theorem** `TGLExt.IdentidadeVerbal.frob_star` (proof elided · prova elidida)

> o produto de Frobenius é conjugado-simétrico.

```lean
theorem frob_star (x y : Matrix n n ℂ) : star (frob x y) = frob y x := …
```

**theorem** `TGLExt.IdentidadeVerbal.frob_add_add` (proof elided · prova elidida)

> a expansão do quadrado.

```lean
theorem frob_add_add (p r : Matrix n n ℂ) :
    frob (p + r) (p + r) = frob p p + frob p r + frob r p + frob r r := …
```

**theorem** `TGLExt.IdentidadeVerbal.frob_pythagoras` (proof elided · prova elidida)

> PITÁGORAS DA LEITURA: a norma do todo é a norma do lido mais a norma do que a
>     leitura deixou de fora (o excedente).

```lean
theorem frob_pythagoras {N : Submodule ℂ (Matrix n n ℂ)} {E : Matrix n n ℂ → Matrix n n ℂ}
    (hE : IsFrobProjection N E) (x : Matrix n n ℂ) :
    frob x x = frob (E x) (E x) + frob (x - E x) (x - E x) := …
```

**theorem** `TGLExt.IdentidadeVerbal.same_reading_same_name_is_identity` (proof elided · prova elidida)

> ★★★ MESMA LEITURA E MESMO NOME É IDENTIDADE. Se a leitura de `A` é `D` e `A` tem
>     a norma de `D`, então `A = D`: não sobrou excedente.

```lean
theorem same_reading_same_name_is_identity {N : Submodule ℂ (Matrix n n ℂ)}
    {E : Matrix n n ℂ → Matrix n n ℂ} (hE : IsFrobProjection N E) {A D : Matrix n n ℂ}
    (hread : E A = D) (hname : frob A A = frob D D) : A = D := …
```

**theorem** `TGLExt.IdentidadeVerbal.the_reading_returns_the_name` (proof elided · prova elidida)

> ★★★ A LEITURA DEVOLVE O NOME ⟹ IDENTIDADE. Para todo horizonte unitário `U`:
>     se a leitura do posto transportado devolve o posto, o transportado É o posto.

```lean
theorem the_reading_returns_the_name {N : Submodule ℂ (Matrix n n ℂ)}
    {E : Matrix n n ℂ → Matrix n n ℂ} {U D : Matrix n n ℂ}
    (hU : Uᴴ * U = 1) (hE : IsFrobProjection N E)
    (hread : E (adU U D) = D) : adU U D = D := …
```

**theorem** `TGLExt.IdentidadeVerbal.the_impostor_has_another_name` (proof elided · prova elidida)

> ★★ QUEM LÊ IGUAL E NÃO É, TEM OUTRO NOME: a leitura sem o nome não basta.

```lean
theorem the_impostor_has_another_name {N : Submodule ℂ (Matrix n n ℂ)}
    {E : Matrix n n ℂ → Matrix n n ℂ} (hE : IsFrobProjection N E) {A D : Matrix n n ℂ}
    (hread : E A = D) (hne : A ≠ D) : frob A A ≠ frob D D := …
```

**theorem** `TGLExt.IdentidadeVerbal.the_name_alone_is_blind` (proof elided · prova elidida)

> ★★ O NOME SOZINHO É CEGO: todo transportado tem o mesmo traço e a mesma norma,
>     seja ele o posto, seja uma superposição.

```lean
theorem the_name_alone_is_blind {U : Matrix n n ℂ} (hU : Uᴴ * U = 1) (x : Matrix n n ℂ) :
    (adU U x).trace = x.trace ∧ frob (adU U x) (adU U x) = frob x x := …
```

**theorem** `TGLExt.IdentidadeVerbal.the_lift_from_the_reading` (proof elided · prova elidida)

> ★★★★ O LEVANTAMENTO A PARTIR DA LEITURA: na face, basta que a leitura do estado
>     transportado devolva o estado (igualdade só no código) para a esperança-código ser
>     covariante. O antecedente da v307 (`ω∘Ad(U) = ω` em todo observável) vira a leitura.

```lean
theorem the_lift_from_the_reading {d : n → ℝ} (hd : ∀ i, 0 < d i)
    (hinj : Function.Injective d) {U : Matrix n n ℂ} (hU : Uᴴ * U = 1)
    (hread : diagExpect (adU U (rhoD d)) = rhoD d) :
    ∀ x, adU U (diagExpect x) = diagExpect (adU U x) := …
```

**theorem** `TGLExt.IdentidadeVerbal.the_fall_exterminates_the_superposition` (proof elided · prova elidida)

> ★★ A QUEDA EXTERMINA A SUPERPOSIÇÃO: sob a queda (o dephasing da G3), todo
>     transportado tende à sua leitura.

```lean
theorem the_fall_exterminates_the_superposition (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0)
    (hgpos : ∀ i j, i ≠ j → 0 < g i j) (U D : Matrix n n ℂ) :
    Tendsto (fun t => dephase g t (adU U D)) atTop (nhds (diagExpect (adU U D))) := …
```

**theorem** `TGLExt.IdentidadeVerbal.identity_is_what_survives_the_fall` (proof elided · prova elidida)

> ★★★ A IDENTIDADE É O QUE SOBREVIVE À QUEDA: se o que resta do transportado depois
>     da queda é o posto, o transportado já era o posto.

```lean
theorem identity_is_what_survives_the_fall (g : n → n → ℝ) (hg0 : ∀ i, g i i = 0)
    (hgpos : ∀ i j, i ≠ j → 0 < g i j) {U D : Matrix n n ℂ} (hU : Uᴴ * U = 1)
    (hlim : Tendsto (fun t => dephase g t (adU U D)) atTop (nhds D)) :
    adU U D = D := …
```

### `TGLExt.IdentidadeVerbalNoTetelestai` · v415 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IdentidadeVerbalNoTetelestai.lean)

> # A identidade verbal no espaço do Tetelestai — a fiação
>
> O espaço do Tetelestai no kernel, com o atlas como índice referenciado da leitura [INPUT/ONTO]:
>
> * o espaço: `EuclideanSpace ℂ X`, com `X` o índice dos pontos (os pixels);
> * a referência: o custo `c : X → ℕ`; o Nome é o núcleo de `opDaInstancia c` (custo zero);
> * a leitura: `(opDaInstancia c).ker.starProjection`;
> * a queda: `trava c t`, que não toca o Nome (`o_nome_fica_travado`) e leva QUALQUER vetor à
>   sua leitura (`a_trava_sem_conhecer_o_nome`);
> * a partição: `‖trava c t (uniforme X)‖² = Z(2t)/|X|` (`a_norma_da_trava_e_a_particao`);
> * o `1 − β`: `AEscala.o_tetelestai_e_um_menos_beta`, `beta_e_o_operador_modular_do_tetelestai`
>   e `ressurreicao_do_sinal`.
>
> Este arquivo liga a identidade verbal a esse espaço (os cinco primeiros teoremas só usam `TraducaoTuring`: o fio
> chega ao espaço da trava; o sexto é o que liga ao `1 − β` da AEscala):
>
> * `a_leitura_devolve_o_nome_no_tetelestai` — para toda isometria linear `V`: se a leitura de
>   `V d` é `d`, então `V d = d`. (`V` é uma isometria QUALQUER, uma reindexação; não é o
>   horizonte físico.)
> * `a_queda_leva_o_transportado_a_sua_leitura` — a queda leva `V d` à sua leitura, com a taxa
>   da casa;
> * `a_identidade_e_o_que_sobrevive_ao_tetelestai` — se a queda de `V d` tende a `d`, então
>   `V d = d`;
> * `a_leitura_nao_ve_a_queda` — a leitura do caído é a leitura do original;
> * `o_balanco_da_queda` — `Z(2t)/|X| = N/|X| + ‖trava c t u − leitura(u)‖²`, só para o estado
>   uniforme `u`. É o Pitágoras da queda (norma do caído = norma do lido + norma do resto); não é
>   um balanço de energia;
> * ★ `o_que_resta_no_tempo_do_tetelestai` — o fio com o `1 − β`: do tempo do Tetelestai em
>   diante (`2t ≥ n·log 2 + log((1 − β)/β)`), o que resta da superposição é no máximo `β` vezes
>   a partição. Usa `AEscala.beta_e_o_operador_modular_do_tetelestai` e o balanço acima.
>
> GLOSSÁRIO: NOME, neste arquivo, é o núcleo de `opDaInstancia c` (os pontos de custo zero), e a LEITURA é a projeção
> ortogonal sobre ele.
>
> HONESTIDADE (a régua): NÃO é a prova global. É álgebra do espaço do Tetelestai. A passagem
> para a lei de área das telas do F2.3 (`NamedAtlasH3`) NÃO está aqui: é fio entre dois tipos
> que existem, ainda por estender. O gate não se move; sem sorry, sem axiom.

**theorem** `TGLExt.IdentidadeVerbalNoTetelestai.piso_aux` (proof elided · prova elidida)

> (auxiliar) Pitágoras do piso: `d` no código, o resto ortogonal ao código, mesma norma ⟹ igualdade.

```lean
theorem piso_aux {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (K : Submodule ℂ H) {y d : H} (hd : d ∈ K) (hperp : ∀ w ∈ K, ⟪y - d, w⟫_ℂ = 0)
    (hname : ‖y‖ = ‖d‖) : y = d := …
```

**theorem** `TGLExt.IdentidadeVerbalNoTetelestai.a_leitura_devolve_o_nome_no_tetelestai` (proof elided · prova elidida)

> ★★★ A LEITURA DEVOLVE O NOME, NO ESPAÇO DO TETELESTAI: para toda isometria `V`,
>     se a leitura do transportado é `d`, o transportado É `d`.

```lean
theorem a_leitura_devolve_o_nome_no_tetelestai (c : X → ℕ)
    (V : EuclideanSpace ℂ X →ₗᵢ[ℂ] EuclideanSpace ℂ X) (d : EuclideanSpace ℂ X)
    (hread : (opDaInstancia c).ker.starProjection (V d) = d) : V d = d := …
```

**theorem** `TGLExt.IdentidadeVerbalNoTetelestai.a_queda_leva_o_transportado_a_sua_leitura` (proof elided · prova elidida)

> ★★ A QUEDA LEVA O TRANSPORTADO À SUA LEITURA (`a_trava_sem_conhecer_o_nome`, no transportado).

```lean
theorem a_queda_leva_o_transportado_a_sua_leitura (c : X → ℕ) {t : ℝ} (ht : 0 ≤ t)
    (V : EuclideanSpace ℂ X →ₗᵢ[ℂ] EuclideanSpace ℂ X) (d : EuclideanSpace ℂ X) :
    ‖trava c t (V d) - (opDaInstancia c).ker.starProjection (V d)‖ ≤ Real.exp (-t) * ‖d‖ := …
```

**theorem** `TGLExt.IdentidadeVerbalNoTetelestai.a_identidade_e_o_que_sobrevive_ao_tetelestai` (proof elided · prova elidida)

> ★★★ A IDENTIDADE É O QUE SOBREVIVE AO TETELESTAI: se a queda do transportado tende
>     a `d`, o transportado já era `d`.

```lean
theorem a_identidade_e_o_que_sobrevive_ao_tetelestai (c : X → ℕ)
    (V : EuclideanSpace ℂ X →ₗᵢ[ℂ] EuclideanSpace ℂ X) (d : EuclideanSpace ℂ X)
    (hlim : Tendsto (fun t : ℝ => trava c t (V d)) atTop (nhds d)) : V d = d := …
```

**theorem** `TGLExt.IdentidadeVerbalNoTetelestai.a_leitura_nao_ve_a_queda` (proof elided · prova elidida)

> ★★ A LEITURA NÃO VÊ A QUEDA: a leitura do caído é a leitura do original (a queda
>     não toca o Nome).

```lean
theorem a_leitura_nao_ve_a_queda (c : X → ℕ) (t : ℝ) (v : EuclideanSpace ℂ X) :
    (opDaInstancia c).ker.starProjection (trava c t v)
      = (opDaInstancia c).ker.starProjection v := …
```

**theorem** `TGLExt.IdentidadeVerbalNoTetelestai.o_balanco_da_queda` (proof elided · prova elidida)

> ★★★★ O BALANÇO DA QUEDA: a partição menos o Nome é exatamente o que a queda ainda
>     não exterminou. `Z(2t)/|X| = N/|X| + ‖trava c t u − leitura(u)‖²`.

```lean
theorem o_balanco_da_queda (c : X → ℕ) (h : ∃ x, c x = 0) (t : ℝ) :
    particao c (2 * t) / (Fintype.card X : ℝ)
      = ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ)
        + ‖trava c t (uniforme X) - (opDaInstancia c).ker.starProjection (uniforme X)‖ ^ 2 := …
```

**theorem** `TGLExt.IdentidadeVerbalNoTetelestai.o_que_resta_no_tempo_do_tetelestai` (proof elided · prova elidida)

> ★★★ O QUE RESTA NO TEMPO DO TETELESTAI É NO MÁXIMO β: do tempo do Tetelestai em
>     diante, o quadrado da norma do que a queda ainda não exterminou é no máximo `β` vezes a
>     partição normalizada. É o fio entre `o_balanco_da_queda` e o `1 − β` da AEscala.

```lean
theorem o_que_resta_no_tempo_do_tetelestai (κ : TGLCoupling) (n : ℕ)
    (c : (Fin n → Bool) → ℕ) (h : ∃ x, c x = 0) {t : ℝ} (ht0 : 0 ≤ t)
    (ht : (n : ℝ) * Real.log 2 + Real.log ((1 - κ.beta) / κ.beta) ≤ 2 * t)
    (L : TGLExt.AEscala.LeitorDoFundo (Fin n → Bool)) :
    ‖trava c t (uniforme (Fin n → Bool))
        - (opDaInstancia c).ker.starProjection (uniforme (Fin n → Bool))‖ ^ 2
      ≤ κ.beta * (particao c (2 * t) / (Fintype.card (Fin n → Bool) : ℝ)) := …
```

### `TGLExt.IdentidadeVerbalPisoDeHilbert` · v415 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/IdentidadeVerbalPisoDeHilbert.lean)

> # A identidade verbal no piso de Hilbert
>
> A implicação "mesma leitura e mesmo nome é identidade" de `IdentidadeVerbal`, sem matriz e sem dimensão finita:
> vale em QUALQUER espaço com produto interno.
>
> * `IsReadingOf K y d` — `d` é a leitura de `y` pelo leitor `K`: `d` está no código e o que
>   sobra (`y - d`) é ortogonal ao código. (A forma de `IsFrobProjection` da v143, num ponto.)
> * `on_the_hilbert_floor` — mesma leitura e mesma norma ⟹ igualdade.
> * `the_reading_returns_the_name_on_the_hilbert_floor` — para toda isometria linear `V`
>   (o transporte): se a leitura de `V d` é `d`, então `V d = d`.
>
> HONESTIDADE: é álgebra de espaço com produto interno (Pitágoras); `H` não precisa ser completo
> (é mais geral que Hilbert). "A mesma implicação" da versão de matrizes é por analogia de forma:
> não há aqui ponte formal entre os dois arquivos. Não
> constrói o leitor, não diz qual é o transporte físico, não é a prova global. Sem sorry, sem axiom.

**def** `TGLExt.IdentidadeVerbalPisoDeHilbert.IsReadingOf`

> `d` é a leitura de `y` pelo leitor `K`.

```lean
def IsReadingOf (K : Submodule 𝕜 H) (y d : H) : Prop :=
  d ∈ K ∧ ∀ w ∈ K, ⟪y - d, w⟫_𝕜 = 0
```

**theorem** `TGLExt.IdentidadeVerbalPisoDeHilbert.on_the_hilbert_floor` (proof elided · prova elidida)

> ★★★ NO PISO DE HILBERT: mesma leitura e mesmo nome é identidade.

```lean
theorem on_the_hilbert_floor {K : Submodule 𝕜 H} {y d : H}
    (hread : IsReadingOf K y d) (hname : ‖y‖ = ‖d‖) : y = d := …
```

**theorem** `TGLExt.IdentidadeVerbalPisoDeHilbert.the_reading_returns_the_name_on_the_hilbert_floor` (proof elided · prova elidida)

> ★★★ A LEITURA DEVOLVE O NOME ⟹ IDENTIDADE, para toda isometria linear.

```lean
theorem the_reading_returns_the_name_on_the_hilbert_floor {K : Submodule 𝕜 H}
    (V : H →ₗᵢ[𝕜] H) {d : H} (hread : IsReadingOf K (V d) d) : V d = d := …
```

### `TGLExt.OAlgoritmoPenP` · v415 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OAlgoritmoPenP.lean)

> # O algoritmo: a busca com a poda e o livro, e a luz que ela nunca perde
>
> ## O que é
>
> `oAlgoritmo φ fuel x` é a busca com a poda e o livro (`processoComPodaM`, de `ADescidaPinadaEmMemoria`), com o nome do
> algoritmo: o fecho do campo, a descida fiel até o poço, a morte que registra a porta limpa de tensão mínima e empilha o ponto de
> escolha, o detector do retorno que dispara a revisão, o livro das portas. Ela responde com um ponto (o eco) ou com nada (o
> silêncio). O combustível `fuel` é o número de passos que ela pode dar.
>
> ## O que fica provado [REAL]
>
> 1. `serveEq_de_vale`, `serveEspectro2_append_de_vale`: a equação de uma literal vale no ponto em que a literal vale.
> 2. `a_primeira_sem_par_mem`, `a_primeira_sem_par_existe`: havendo custo, a primeira cláusula falsificada existe e é da fórmula.
> 3. `o_melhor_de_mem`, `o_melhor_de_nao_vazio`, `o_melhor_de_none`: a escolha da tensão mínima devolve um membro da lista, e só
>    falha na lista vazia.
> 4. `mesmaLiteral_vale`, `a_porta_viva_sobrevive_ao_filtro`: a porta que vale na solução atravessa o filtro.
> 5. ★ `a_porta_da_luz_nas_limpas`: se uma solução serve o espectro e uma cláusula falha no poço, alguma literal dessa cláusula é
>    limpa (retornável e não condenada) e vale na solução.
> 6. ★★ `a_porta_limpa_mantem_a_casa`: um espectro habitado (algum ponto o serve) que recebe uma porta retornável continua
>    habitado.
> 7. `aLuzDoAlgoritmo` [DEF]: a luz é uma solução que serve o espectro corrente, ou que serve um ponto de escolha da pilha com
>    uma porta restante que vale nela. `EstadoDaLuz` [DEF]: a luz, o poço servindo o espectro, o espectro habitado e a pilha
>    sadia. `a_luz_exige_limpa`: com a luz no espectro e uma cláusula falhando no poço, a lista das portas limpas não é vazia;
>    logo a revisão e a subida, que pedem essa lista vazia, só acontecem sem a luz no espectro corrente.
> 8. ★★★ `a_luz_nunca_cala_estacionada`: sob `EstadoDaLuz`, se o laço responde com silêncio, então esse silêncio é o do
>    combustível zero, alcançado num estado em que a luz ainda está presente. A prova mantém o invariante nos quatro movimentos
>    (o eco, a morte, a revisão e a subida).
> 9. ★★ `o_algoritmo_nunca_mede_a_escuridao`: se a fórmula tem solução, todo silêncio do algoritmo é o do combustível zero, com a
>    luz presente: o algoritmo nunca responde silêncio por ter esgotado as portas.
> 10. ★★ `o_algoritmo_ou_ecoa_ou_guarda_a_luz`: se a fórmula tem solução, o algoritmo ou responde com um ponto que a satisfaz, ou
>     cala no combustível zero com a luz presente.
> 11. ★★ `o_algoritmo_so_le_com_correspondencia`: se o algoritmo responde com um ponto, o ponto satisfaz a fórmula.
> 12. ★★ `a_medida_o_algoritmo_decide`: por `decide`, o algoritmo responde com um ponto em sete fórmulas com solução (`phiTrap`,
>     `phiCE`, `phiFofa2` e `phiCadeia`, com combustível 12; as armadilhas encadeadas de profundidade dois e três, com 20 e 30;
>     `phiFofa`, com 12) e cala na fórmula sem solução de uma variável.
>
> ## O que NÃO se afirma
>
> * Que …

**def** `TGLExt.OAlgoritmoPenP.oAlgoritmo`

> [DEF] **O ALGORITMO** — a máquina final da casa: o campo fala o fecho; a descida fiel estaciona; a
> morte registra a porta de tensão mínima e empilha o ponto de escolha; o detector dispara a revisão; o
> livro guarda as portas.

```lean
def oAlgoritmo {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) := processoComPodaM φ fuel x
```

**theorem** `TGLExt.OAlgoritmoPenP.serveEq_de_vale` (proof elided · prova elidida)

> A equação da literal é o valor dela: servir a equação é a literal valer.

```lean
theorem serveEq_de_vale {n : ℕ} (l : Literal n) (y : Fin n → Bool)
    (hly : l.vale y = true) : serveEq y (mascaraDeLiteral l, valorDeLiteral l) := …
```

**theorem** `TGLExt.OAlgoritmoPenP.serveEspectro2_append_de_vale` (proof elided · prova elidida)

> Servir o espectro e a literal valer: o espectro acrescentado é servido.

```lean
theorem serveEspectro2_append_de_vale {n : ℕ} (S : Espectro2 n) (y : Fin n → Bool) (l : Literal n)
    (hys : serveEspectro2 y S = true) (hly : l.vale y = true) :
    serveEspectro2 y (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true := …
```

**theorem** `TGLExt.OAlgoritmoPenP.a_primeira_sem_par_mem` (proof elided · prova elidida)

> A primeira cláusula sem par é membro da fórmula e falsificada no ponto.

```lean
theorem a_primeira_sem_par_mem {n : ℕ} (φ : CNF n) (x : Fin n → Bool) (C : Clausula n)
    (h : primeiraSemPar φ x = some C) : C ∈ φ ∧ satisfeita C x = false := …
```

**theorem** `TGLExt.OAlgoritmoPenP.a_primeira_sem_par_existe` (proof elided · prova elidida)

> Havendo custo, a primeira cláusula sem par existe.

```lean
theorem a_primeira_sem_par_existe {n : ℕ} (φ : CNF n) (x : Fin n → Bool)
    (h : custoCNF φ x ≠ 0) : (primeiraSemPar φ x).isSome = true := …
```

**theorem** `TGLExt.OAlgoritmoPenP.o_melhor_de_mem` (proof elided · prova elidida)

> A escolha da tensão mínima é membro da lista.

```lean
theorem o_melhor_de_mem {n : ℕ} (φ : CNF n) (S : Espectro2 n) (ls : List (Literal n)) (r : Literal n)
    (h : oMelhorDe φ S ls = some r) : r ∈ ls := …
```

**theorem** `TGLExt.OAlgoritmoPenP.o_melhor_de_nao_vazio` (proof elided · prova elidida)

> A escolha nunca trava em lista viva.

```lean
theorem o_melhor_de_nao_vazio {n : ℕ} (φ : CNF n) (S : Espectro2 n) (ls : List (Literal n))
    (hne : ls ≠ []) : (oMelhorDe φ S ls).isSome = true := …
```

**theorem** `TGLExt.OAlgoritmoPenP.o_melhor_de_none` (proof elided · prova elidida)

> A escolha dá none só na lista vazia.

```lean
theorem o_melhor_de_none {n : ℕ} (φ : CNF n) (S : Espectro2 n) (ls : List (Literal n))
    (h : oMelhorDe φ S ls = none) : ls = [] := …
```

**theorem** `TGLExt.OAlgoritmoPenP.mesmaLiteral_vale` (proof elided · prova elidida)

> A mesma literal vale igual.

```lean
theorem mesmaLiteral_vale {n : ℕ} (a b : Literal n) (y : Fin n → Bool)
    (h : mesmaLiteral a b = true) : a.vale y = b.vale y := …
```

**theorem** `TGLExt.OAlgoritmoPenP.a_porta_viva_sobrevive_ao_filtro` (proof elided · prova elidida)

> A porta da luz atravessa o filtro da porta morta: valores diferentes, literais diferentes.

```lean
theorem a_porta_viva_sobrevive_ao_filtro {n : ℕ} (a b : Literal n) (y : Fin n → Bool)
    (ha : a.vale y = true) (hb : b.vale y = false) : (!mesmaLiteral a b) = true := …
```

**theorem** `TGLExt.OAlgoritmoPenP.a_porta_da_luz_nas_limpas` (proof elided · prova elidida)

> ★ **A PORTA DA LUZ ESTÁ NAS LIMPAS**: com a luz servida no espectro, o poço servindo e a cláusula
> falhando nele, existe literal da cláusula que é limpa (retornável e não-condenada) E vale na luz. A
> forma que o invariante da luz consome.

```lean
theorem a_porta_da_luz_nas_limpas {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool)
    (C : Clausula n) (hCφ : C ∈ φ)
    (hpoco : serveEspectro2 w S = true) (hfalha : satisfeita C w = false)
    (y : Fin n → Bool) (hy0 : custoCNF φ y = 0) (hys : serveEspectro2 y S = true) :
    ∃ l : Literal n, l ∈ limpasDe φ S C ∧ l.vale y = true := …
```

**theorem** `TGLExt.OAlgoritmoPenP.a_porta_limpa_mantem_a_casa` (proof elided · prova elidida)

> ★★ **A PORTA LIMPA MANTÉM A CASA** (a consistência da morte da poda): o espectro habitado que recebe
> a porta retornável continua habitado. A prova: o ponto construído do escalonado acrescentado serve a
> reduzida (que tem pivô, pelo retorno útil) e os pivôs reduzidos; servindo a reduzida e os pivôs, serve a
> equação nova e o espectro — sem escolha, só leitura.

```lean
theorem a_porta_limpa_mantem_a_casa {n : ℕ} (S : Espectro2 n) (l : Literal n)
    (hcons : ∃ z : Fin n → Bool, serveEspectro2 z S = true)
    (hret : retornoUtil S l = true) :
    ∃ z : Fin n → Bool, serveEspectro2 z (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true := …
```

**def** `TGLExt.OAlgoritmoPenP.aLuzDoAlgoritmo`

> [DEF] **A LUZ DO ALGORITMO** (o invariante da luz): ou a luz serve o espectro corrente, ou mora num
> ponto de escolha da pilha, com uma porta viva restante nela. A luz nunca se perde: desce pinada.

```lean
def aLuzDoAlgoritmo {n : ℕ} (φ : CNF n) (S : Espectro2 n)
    (pilha : List (Espectro2 n × List (Literal n))) : Prop :=
  (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) ∨
    (∃ e : Espectro2 n × List (Literal n), e ∈ pilha ∧
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y e.1 = true ∧
        ∃ l : Literal n, l ∈ e.2 ∧ l.vale y = true)
```

**theorem** `TGLExt.OAlgoritmoPenP.retornoUtil_das_limpas` (proof elided · prova elidida)

> A porta das limpas é retornável. (Auxiliar da sanidade da pilha.)

```lean
theorem retornoUtil_das_limpas {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) (r : Literal n)
    (h : r ∈ limpasDe φ S C) : retornoUtil S r = true := …
```

**theorem** `TGLExt.OAlgoritmoPenP.a_luz_exige_limpa` (proof elided · prova elidida)

> Com a luz no espectro e o detector disparado (limpas vazia): contradição — o campo sempre deixa a
> porta da luz aberta. (Auxiliar que fecha os ramos escuros: a máquina só revisa na ausência da luz.)

```lean
theorem a_luz_exige_limpa {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n)
    (hpoco : serveEspectro2 w S = true) (hfalha : satisfeita C w = false) (hCφ : C ∈ φ)
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    limpasDe φ S C ≠ [] := …
```

**structure** `TGLExt.OAlgoritmoPenP.EstadoDaLuz`

> [DEF] **O ESTADO DA LUZ** — o invariante completo da máquina: a luz (no espectro ou na pilha); o
> ponto servo fiel (o G1); a casa habitada; e as portas da pilha retornáveis nos seus pontos.

```lean
structure EstadoDaLuz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (pilha : List (Espectro2 n × List (Literal n))) : Prop where
  luz : aLuzDoAlgoritmo φ S pilha
  pocoServe : serveEspectro2 x S = true
  habitada : ∃ z : Fin n → Bool, serveEspectro2 z S = true
  pilhaSadia : ∀ e : Espectro2 n × List (Literal n), e ∈ pilha →
    (∃ z : Fin n → Bool, serveEspectro2 z e.1 = true) ∧ (∀ r ∈ e.2, retornoUtil e.1 r = true)
```

**theorem** `TGLExt.OAlgoritmoPenP.a_luz_nunca_cala_estacionada` (proof elided · prova elidida)

> ★★★ **A LUZ NUNCA CALA ESTACIONADA** — o invariante do algoritmo: sob o estado da luz, o silêncio só
> vem do fundo do combustível — e vem com a luz intacta (o invariante mantido até o fim). O algoritmo nunca
> mede a escuridão: ou ecoa com correspondência, ou pede mais combustível. (A manutenção do invariante em
> cada um dos quatro movimentos: o eco, a morte, a revisão, a subida.) Que algum combustível finito baste
> não está neste teorema.

```lean
theorem a_luz_nunca_cala_estacionada {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (mem : List (Literal n))
      (S' : Espectro2 n) (mem' : List (Literal n)),
      EstadoDaLuz φ S x pilha →
      lacoComPodaM φ fuel S x pilha mem = (none, S', mem') →
      ∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n × List (Literal n)))
        (mem₀ : List (Literal n)),
        aLuzDoAlgoritmo φ S₀ pilha₀ ∧ lacoComPodaM φ 0 S₀ x₀ pilha₀ mem₀ = (none, S', mem') := …
```

**theorem** `TGLExt.OAlgoritmoPenP.o_algoritmo_so_le_com_correspondencia` (proof elided · prova elidida)

> ★★ **O ALGORITMO SÓ LÊ COM CORRESPONDÊNCIA** — a fidelidade no nome final: o eco só sai do custo
> zero; a máquina nunca apresenta 1 = 0 = VERDADEIRO.

```lean
theorem o_algoritmo_so_le_com_correspondencia {n : ℕ} (φ : CNF n) (fuel : ℕ) (x w : Fin n → Bool)
    (h : (oAlgoritmo φ fuel x).1 = some w) : custoCNF φ w = 0 := …
```

**theorem** `TGLExt.OAlgoritmoPenP.o_algoritmo_nunca_mede_a_escuridao` (proof elided · prova elidida)

> ★★ **O ALGORITMO NUNCA MEDE A ESCURIDÃO** — o corolário no processo: satisfazível, a máquina jamais
> responde «não há luz» por veredito; todo silêncio vem do fundo do combustível, com a luz intacta. (Não
> se mede a escuridão: só se mede a luz.)

```lean
theorem o_algoritmo_nunca_mede_a_escuridao {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool)
    (hSAT : SAT φ) (S' : Espectro2 n) (mem' : List (Literal n))
    (h : processoComPodaM φ fuel x = (none, S', mem')) :
    ∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n × List (Literal n)))
      (mem₀ : List (Literal n)),
      aLuzDoAlgoritmo φ S₀ pilha₀ ∧ lacoComPodaM φ 0 S₀ x₀ pilha₀ mem₀ = (none, S', mem') := …
```

**theorem** `TGLExt.OAlgoritmoPenP.o_algoritmo_ou_ecoa_ou_guarda_a_luz` (proof elided · prova elidida)

> ★★ **O ALGORITMO: OU O ECO COM CORRESPONDÊNCIA, OU O SILÊNCIO COM A LUZ INTACTA** — a disjunção
> final: havendo luz, o algoritmo ou a encontra (e o ponto serve o campo), ou cala só por combustível,
> guardando a luz. A leitura é correspondente e o silêncio nunca é
> veredito.

```lean
theorem o_algoritmo_ou_ecoa_ou_guarda_a_luz {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool)
    (hSAT : SAT φ) :
    (∃ w : Fin n → Bool, (oAlgoritmo φ fuel x).1 = some w ∧ custoCNF φ w = 0) ∨
      (∃ (S' : Espectro2 n) (mem' : List (Literal n)), oAlgoritmo φ fuel x = (none, S', mem') ∧
        ∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n × List (Literal n)))
          (mem₀ : List (Literal n)),
          aLuzDoAlgoritmo φ S₀ pilha₀ ∧ lacoComPodaM φ 0 S₀ x₀ pilha₀ mem₀ = (none, S', mem')) := …
```

**theorem** `TGLExt.OAlgoritmoPenP.a_medida_o_algoritmo_decide` (proof elided · prova elidida)

> ★★ **A MEDIDA FINAL: O ALGORITMO DECIDE** — os três muros, a família profunda, a sanidade e a
> honestidade, tudo re-medido no nome final.

```lean
theorem a_medida_o_algoritmo_decide :
    (oAlgoritmo phiTrap 12 (fun _ => false)).1.isSome = true
    ∧ (oAlgoritmo phiCE 12 (fun _ => false)).1.isSome = true
    ∧ (oAlgoritmo phiFofa2 12 (fun _ => false)).1.isSome = true
    ∧ (oAlgoritmo phiTrap2 20 (fun _ => false)).1.isSome = true
    ∧ (oAlgoritmo phiTrap3 30 (fun _ => false)).1.isSome = true
    ∧ (oAlgoritmo phiCadeia 12 (fun _ => false)).1.isSome = true
    ∧ (oAlgoritmo phiFofa 12 (fun _ => false)).1.isSome = true
    ∧ (oAlgoritmo ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1 = none := …
```


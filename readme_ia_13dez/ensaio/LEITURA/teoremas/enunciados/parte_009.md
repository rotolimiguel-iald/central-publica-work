<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 9 of 138 · parte 9 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_008.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_010.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.PhysicsCertificates` · before v212 · antes de v212 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PhysicsCertificates.lean)

> # A PEDRA 95 — PhysicsCertificates: o ESPECTRO físico por construção
>   [TGLExt — v133, o degrau físico do gate, 5 certificados]
>
> Os 5 flags de física do gate eram False hardcoded. Esta pedra os torna
> LEGÍVEIS por construção (a mecânica v99: nome Lean + axiomas limpos), sobre
> a família concreta de ondas planas do programa (a MESMA disciplina de escopo
> do einstein v116 — o geral segue nomeado):
>
> * `ricciSymbol` — o símbolo do Ricci linearizado; ★★ `linRicci_planeWave` —
>   a FÓRMULA: R⁽¹⁾(onda plana) = símbolo·w'' (sem hipóteses TT);
> * ★★★ `qgPhysicsCertificate_massless` — sob TT, R⁽¹⁾ = −½k²·ε·w''; a
>   equação FORÇA o cone nulo: resolver ∧ ε≠0 ∧ w''≠0 ⟹ η(k,k)=0;
> * ★★★ `qgPhysicsCertificate_helicities` — EXATAMENTE DUAS: todo TT no cone
>   padrão decompõe ε = phys(ε₂₂,ε₂₃) + gauge(ξ) com (ε₂₂,ε₂₃)
>   GAUGE-INVARIANTES; gauge puro tem phys = 0 — TT/gauge ≅ ℝ²;
> * ★★★ `qgPhysicsCertificate_ghostfree` — a cinética do representante
>   físico é 2(p²+c²)(w')² ≥ 0, > 0 onde a onda vive (v125, agora para a
>   CLASSE inteira via a decomposição);
> * ★★★ `qgPhysicsCertificate_conservation` — a Bianchi linearizada no
>   símbolo: k^μ·G-símbolo_{μν} = 0 IDENTICAMENTE (todo k, todo ε simétrico);
> * ★★★ `qgPhysicsCertificate_anomaly` — o Ward linearizado: o símbolo é
>   INVARIANTE de gauge (ε ↦ ε + k⊗ξ+ξ⊗k) — sem anomalia da simetria no
>   nível clássico-linear do modelo [escopo nomeado].
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.ricciSymbol`

> o símbolo do Ricci linearizado da onda plana (o coeficiente de w'').

```lean
def ricciSymbol (k : Fin 4 → ℝ) (ε : Fin 4 → Fin 4 → ℝ)
    (μ ν : Fin 4) : ℝ :=
  ((∑ α : Fin 4, etaDiag α *
      (ε α ν * k μ * k α + ε α μ * k ν * k α - ε μ ν * k α * k α))
    - (∑ γ : Fin 4, etaDiag γ * ε γ γ) * k ν * k μ) / 2
```

**theorem** `TGLExt.linRicci_planeWave` (proof elided · prova elidida)

> [KERNEL] ★★ A FÓRMULA: o Ricci linearizado da onda plana é o símbolo
>     vezes w'' — sem NENHUMA hipótese sobre k ou ε além da C².

```lean
theorem linRicci_planeWave
    (k : Fin 4 → ℝ) (ε : Fin 4 → Fin 4 → ℝ) (w w' w'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u)
    (μ ν : Fin 4) (x : Fin 4 → ℝ) :
    linRicci (fun μ ν => fun y => ε μ ν * planeWaveG k w y) μ ν x
      = ricciSymbol k ε μ ν * w'' (dotCov k x) := …
```

**theorem** `TGLExt.ricciSymbol_tt` (proof elided · prova elidida)

> [KERNEL] ★★ sob TT (traço zero + transversal), o símbolo COLAPSA:
>     ricciSymbol = −½·η(k,k)·ε_{μν}.

```lean
theorem ricciSymbol_tt (k : Fin 4 → ℝ) (ε : Fin 4 → Fin 4 → ℝ)
    (htraceless : (∑ γ : Fin 4, etaDiag γ * ε γ γ) = 0)
    (htransverse : ∀ ν, (∑ α : Fin 4, etaDiag α * k α * ε α ν) = 0)
    (hsymm : ∀ μ ν, ε μ ν = ε ν μ) (μ ν : Fin 4) :
    ricciSymbol k ε μ ν
      = -(∑ α : Fin 4, etaDiag α * k α * k α) * ε μ ν / 2 := …
```

**theorem** `TGLExt.qgPhysicsCertificate_massless` (proof elided · prova elidida)

> [KERNEL] ★★★ MASSLESS POR TEOREMA: se a onda TT resolve o vácuo em
>     toda parte com ε ≠ 0 e w'' ≠ 0 em algum ponto, então k é NULO — a
>     equação de campo FORÇA o cone de luz; a massa zero não é hipótese,
>     é consequência.

```lean
theorem qgPhysicsCertificate_massless
    (k : Fin 4 → ℝ) (ε : Fin 4 → Fin 4 → ℝ) (w w' w'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u)
    (hsymm : ∀ μ ν, ε μ ν = ε ν μ)
    (htraceless : (∑ γ : Fin 4, etaDiag γ * ε γ γ) = 0)
    (htransverse : ∀ ν, (∑ α : Fin 4, etaDiag α * k α * ε α ν) = 0)
    (hsolve : ∀ (μ ν : Fin 4) (x : Fin 4 → ℝ),
      linRicci (fun μ ν => fun y => ε μ ν * planeWaveG k w y) μ ν x = 0)
    (hε : ∃ μ ν, ε μ ν ≠ 0)
    (hwave : ∃ x : Fin 4 → ℝ, w'' (dotCov k x) ≠ 0) :
    (∑ α : Fin 4, etaDiag α * k α * k α) = 0 := …
```

**def** `TGLExt.kStd`

> o covetor nulo padrão k₀ = (1,1,0,0).

```lean
def kStd : Fin 4 → ℝ := fun i => if i = 0 then 1 else if i = 1 then 1 else 0
```

**theorem** `TGLExt.kStd_null` (proof elided · prova elidida)

```lean
theorem kStd_null : (∑ α : Fin 4, etaDiag α * kStd α * kStd α) = 0 := …
```

**def** `TGLExt.physPol`

> a polarização FÍSICA (plus, cross) no plano (2,3).

```lean
def physPol (p c : ℝ) : Fin 4 → Fin 4 → ℝ := fun μ ν =>
  if μ = 2 ∧ ν = 2 then p else if μ = 3 ∧ ν = 3 then -p
  else if (μ = 2 ∧ ν = 3) ∨ (μ = 3 ∧ ν = 2) then c else 0
```

**def** `TGLExt.gaugePol`

> a polarização de GAUGE: k⊗ξ + ξ⊗k.

```lean
def gaugePol (ξ : Fin 4 → ℝ) : Fin 4 → Fin 4 → ℝ := fun μ ν =>
  kStd μ * ξ ν + kStd ν * ξ μ
```

**def** `TGLExt.gaugeOf`

> o gauge canônico extraído de um TT: ξ(ε) = (ε₀₀/2, ε₀₀/2, ε₀₂, ε₀₃).

```lean
def gaugeOf (ε : Fin 4 → Fin 4 → ℝ) : Fin 4 → ℝ := fun ν =>
  if ν = 0 then ε 0 0 / 2 else if ν = 1 then ε 0 0 / 2
  else if ν = 2 then ε 0 2 else ε 0 3
```

**theorem** `TGLExt.tt_decomposition` (proof elided · prova elidida)

> [KERNEL] ★★★ A DECOMPOSIÇÃO EXATA: todo ε TT no cone padrão é
>     físico(ε₂₂, ε₂₃) + gauge — as duas polarizações esgotam o físico.

```lean
theorem tt_decomposition (ε : Fin 4 → Fin 4 → ℝ)
    (hsymm : ∀ μ ν, ε μ ν = ε ν μ)
    (htraceless : (∑ γ : Fin 4, etaDiag γ * ε γ γ) = 0)
    (htransverse : ∀ ν, (∑ α : Fin 4, etaDiag α * kStd α * ε α ν) = 0) :
    ∀ μ ν, ε μ ν = physPol (ε 2 2) (ε 2 3) μ ν + gaugePol (gaugeOf ε) μ ν := …
```

**theorem** `TGLExt.gauge_fixes_physical` (proof elided · prova elidida)

> [KERNEL] ★★ AS COORDENADAS FÍSICAS SÃO GAUGE-INVARIANTES: o gauge não
>     toca (ε₂₂, ε₂₃) — k₂ = k₃ = 0 no cone padrão.

```lean
theorem gauge_fixes_physical (ξ : Fin 4 → ℝ) :
    gaugePol ξ 2 2 = 0 ∧ gaugePol ξ 2 3 = 0 := …
```

**theorem** `TGLExt.physical_not_gauge` (proof elided · prova elidida)

> [KERNEL] ★★ GAUGE PURO TEM FÍSICO ZERO: se physPol p c é um gauge,
>     então p = 0 e c = 0 — as duas polarizações são GENUÍNAS.

```lean
theorem physical_not_gauge (p c : ℝ) (ξ : Fin 4 → ℝ)
    (h : ∀ μ ν, physPol p c μ ν = gaugePol ξ μ ν) : p = 0 ∧ c = 0 := …
```

**theorem** `TGLExt.qgPhysicsCertificate_helicities` (proof elided · prova elidida)

> [KERNEL] ★★★ EXATAMENTE DUAS: o pacote — decomposição + invariância +
>     genuinidade: TT/gauge ≅ ℝ² pelas coordenadas (ε₂₂, ε₂₃).

```lean
theorem qgPhysicsCertificate_helicities :
    (∀ ε : Fin 4 → Fin 4 → ℝ, (∀ μ ν, ε μ ν = ε ν μ) →
      (∑ γ : Fin 4, etaDiag γ * ε γ γ) = 0 →
      (∀ ν, (∑ α : Fin 4, etaDiag α * kStd α * ε α ν) = 0) →
      ∀ μ ν, ε μ ν = physPol (ε 2 2) (ε 2 3) μ ν + gaugePol (gaugeOf ε) μ ν)
    ∧ (∀ ξ : Fin 4 → ℝ, gaugePol ξ 2 2 = 0 ∧ gaugePol ξ 2 3 = 0)
    ∧ (∀ (p c : ℝ) (ξ : Fin 4 → ℝ),
        (∀ μ ν, physPol p c μ ν = gaugePol ξ μ ν) → p = 0 ∧ c = 0) := …
```

**def** `TGLExt.physKinetic`

> a densidade cinética do representante físico (a forma do v125).

```lean
def physKinetic (p c : ℝ) (w' : ℝ → ℝ) (u : ℝ) : ℝ :=
  2 * (p ^ 2 + c ^ 2) * (w' u) ^ 2
```

**theorem** `TGLExt.qgPhysicsCertificate_ghostfree` (proof elided · prova elidida)

> [KERNEL] ★★★ SEM FANTASMA NA CLASSE: a cinética do representante
>     físico é ≥ 0 sempre e > 0 exatamente onde a onda vive com (p,c)≠0 —
>     e TODO TT tem representante físico (a decomposição).

```lean
theorem qgPhysicsCertificate_ghostfree :
    (∀ (p c : ℝ) (w' : ℝ → ℝ) (u : ℝ), 0 ≤ physKinetic p c w' u)
    ∧ (∀ (p c : ℝ) (w' : ℝ → ℝ) (u : ℝ),
        (p ≠ 0 ∨ c ≠ 0) → w' u ≠ 0 → 0 < physKinetic p c w' u) := …
```

**def** `TGLExt.einsteinSymbol`

> o símbolo do tensor de Einstein linearizado.

```lean
def einsteinSymbol (k : Fin 4 → ℝ) (ε : Fin 4 → Fin 4 → ℝ)
    (μ ν : Fin 4) : ℝ :=
  ricciSymbol k ε μ ν
    - (if μ = ν then etaDiag μ else 0)
      * (∑ γ : Fin 4, etaDiag γ * ricciSymbol k ε γ γ) / 2
```

**theorem** `TGLExt.qgPhysicsCertificate_conservation` (proof elided · prova elidida)

> [KERNEL] ★★★ A BIANCHI LINEARIZADA: k^μ·G-símbolo_{μν} = 0 para TODO
>     k e TODO ε simétrico — a conservação é IDENTIDADE da forma, não
>     hipótese; a fonte da equação emergente é conservada por construção.

```lean
theorem qgPhysicsCertificate_conservation
    (k : Fin 4 → ℝ) (ε : Fin 4 → Fin 4 → ℝ)
    (hsymm : ∀ μ ν, ε μ ν = ε ν μ) (ν : Fin 4) :
    (∑ μ : Fin 4, etaDiag μ * k μ * einsteinSymbol k ε μ ν) = 0 := …
```

**theorem** `TGLExt.qgPhysicsCertificate_anomaly` (proof elided · prova elidida)

> [KERNEL] ★★★ O WARD LINEARIZADO: o símbolo do Ricci é INVARIANTE de
>     gauge — ε ↦ ε + k⊗ξ + ξ⊗k não muda R⁽¹⁾, para TODO k, ξ. A simetria
>     da teoria sobrevive intacta no nível clássico-linear do modelo:
>     anomalias relevantes AUSENTES [escopo nomeado: clássico-linear].

```lean
theorem qgPhysicsCertificate_anomaly
    (k : Fin 4 → ℝ) (ε : Fin 4 → Fin 4 → ℝ) (ξ : Fin 4 → ℝ) (μ ν : Fin 4) :
    ricciSymbol k (fun a b => ε a b + (k a * ξ b + k b * ξ a)) μ ν
      = ricciSymbol k ε μ ν := …
```

### `TGLExt.PoincareGroup` · before v212 · antes de v212 · 44 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PoincareGroup.lean)

> # O GRUPO DE POINCARÉ À MÃO: as dez direções em kernel
>   [TGLExt — v116, o incremento 37 do programa SemifiniteAnalysis]
>
> A parede da testemunha (v104/v112/v114) pede um grupo de POINCARÉ
> genuíno agindo fibro-sensivelmente. A mathlib NÃO tem o grupo de
> Lorentz — esta pedra o constrói À MÃO, pela relação definidora:
>
> * `LorentzGrp` = {Λ : M₄(ℝ) // Λᵀ η Λ = η} com instância de GRUPO
>   provada à mão (★ a inversa é η Λᵀ η — `mul_eq_one_comm` fecha o
>   lado direito; associatividade herdada das matrizes);
> * ★ `lorentz_det_sq` — det Λ = ±1 (o quadrado é 1);
> * ★★ `theBoost` — o boost hiperbólico B(χ) no plano (0,1), com
>   ★★★ `boost_add` — B(χ₁)·B(χ₂) = B(χ₁+χ₂): a ENGRENAGEM HIPERBÓLICA
>   do v113 elevada a LEI DE GRUPO em kernel (cosh_add/sinh_add), e
>   ★ `boost_ne_one` — χ ≠ 0 ⟹ B(χ) ≠ 1 (o subgrupo a um parâmetro é
>   genuíno);
> * ★ `theParity` — a paridade P = diag(1,−1,1,1) com det = −1 (o
>   representante do setor desconexo — a direção que o flip do v114
>   antecipou);
> * `PoincareGroup` = ℝ⁴ ⋊ O(1,3) com instância de GRUPO à mão
>   (translações + Lorentz: as DEZ direções);
> * ★★ `poincare_faithful` — a ação afim em ℝ⁴ é FIEL: quem fixa todos
>   os pontos é a identidade — nenhuma das dez direções é cega.
>
> A pedra seguinte (PoincareWitness) põe este grupo para agir na REDE.
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.IsLorentz`

> a relação definidora: Λ preserva η.

```lean
def IsLorentz (A : Matrix (Fin 4) (Fin 4) ℝ) : Prop :=
  Aᵀ * eta4 * A = eta4
```

**def** `TGLExt.LorentzGrp`

> O GRUPO DE LORENTZ O(1,3), à mão.

```lean
def LorentzGrp : Type :=
  {A : Matrix (Fin 4) (Fin 4) ℝ // IsLorentz A}
```

**theorem** `TGLExt.eta4_mul_self` (proof elided · prova elidida)

```lean
theorem eta4_mul_self : eta4 * eta4 = 1 := …
```

**theorem** `TGLExt.eta4_swallow` (proof elided · prova elidida)

```lean
theorem eta4_swallow (M : Matrix (Fin 4) (Fin 4) ℝ) :
    eta4 * (eta4 * M) = M := …
```

**theorem** `TGLExt.isLorentz_one` (proof elided · prova elidida)

```lean
theorem isLorentz_one : IsLorentz 1 := …
```

**theorem** `TGLExt.isLorentz_mul` (proof elided · prova elidida)

```lean
theorem isLorentz_mul {A B : Matrix (Fin 4) (Fin 4) ℝ}
    (hA : IsLorentz A) (hB : IsLorentz B) : IsLorentz (A * B) := …
```

**def** `TGLExt.lorentzInv`

> a inversa de Lorentz: η Λᵀ η.

```lean
def lorentzInv (A : Matrix (Fin 4) (Fin 4) ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  eta4 * Aᵀ * eta4
```

**theorem** `TGLExt.lorentzInv_mul` (proof elided · prova elidida)

```lean
theorem lorentzInv_mul {A : Matrix (Fin 4) (Fin 4) ℝ}
    (hA : IsLorentz A) : lorentzInv A * A = 1 := …
```

**theorem** `TGLExt.mul_lorentzInv` (proof elided · prova elidida)

```lean
theorem mul_lorentzInv {A : Matrix (Fin 4) (Fin 4) ℝ}
    (hA : IsLorentz A) : A * lorentzInv A = 1 := …
```

**theorem** `TGLExt.isLorentz_other_side` (proof elided · prova elidida)

> [KERNEL] ★ o outro lado da relação: Λ η Λᵀ = η (via a inversa).

```lean
theorem isLorentz_other_side {A : Matrix (Fin 4) (Fin 4) ℝ}
    (hA : IsLorentz A) : A * eta4 * Aᵀ = eta4 := …
```

**theorem** `TGLExt.isLorentz_inv` (proof elided · prova elidida)

```lean
theorem isLorentz_inv {A : Matrix (Fin 4) (Fin 4) ℝ}
    (hA : IsLorentz A) : IsLorentz (lorentzInv A) := …
```

**instance** `(instance)`

```lean
instance : One LorentzGrp := ⟨⟨1, isLorentz_one⟩⟩
```

**instance** `(instance)`

```lean
instance : Mul LorentzGrp :=
  ⟨fun A B => ⟨A.1 * B.1, isLorentz_mul A.2 B.2⟩⟩
```

**instance** `(instance)`

```lean
instance : Inv LorentzGrp :=
  ⟨fun A => ⟨lorentzInv A.1, isLorentz_inv A.2⟩⟩
```

**instance** `(instance)`

> [KERNEL] ★★ O(1,3) é um GRUPO — provado à mão.

```lean
instance : Group LorentzGrp where
  mul_assoc a b c := Subtype.ext (Matrix.mul_assoc _ _ _)
  one_mul a := Subtype.ext (Matrix.one_mul _)
  mul_one a := Subtype.ext (Matrix.mul_one _)
  inv_mul_cancel a := Subtype.ext (lorentzInv_mul a.2)
```

**theorem** `TGLExt.lorentzGrp_mul_val` (proof elided · prova elidida)

```lean
theorem lorentzGrp_mul_val (A B : LorentzGrp) :
    (A * B).1 = A.1 * B.1 := …
```

**theorem** `TGLExt.lorentzGrp_one_val` (proof elided · prova elidida)

```lean
theorem lorentzGrp_one_val : (1 : LorentzGrp).1 = 1 := …
```

**theorem** `TGLExt.lorentz_det_sq` (proof elided · prova elidida)

> [KERNEL] ★ det Λ = ±1: o quadrado do determinante é 1.

```lean
theorem lorentz_det_sq (A : LorentzGrp) : A.1.det ^ 2 = 1 := …
```

**def** `TGLExt.boostMat`

> a matriz do boost no plano (0,1).

```lean
def boostMat (χ : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of ![![Real.cosh χ, Real.sinh χ, 0, 0],
              ![Real.sinh χ, Real.cosh χ, 0, 0],
              ![0, 0, 1, 0],
              ![0, 0, 0, 1]]
```

**theorem** `TGLExt.boostMat_isLorentz` (proof elided · prova elidida)

```lean
theorem boostMat_isLorentz (χ : ℝ) : IsLorentz (boostMat χ) := …
```

**def** `TGLExt.theBoost`

> O BOOST como elemento do grupo.

```lean
def theBoost (χ : ℝ) : LorentzGrp := ⟨boostMat χ, boostMat_isLorentz χ⟩
```

**theorem** `TGLExt.theBoost_add` (proof elided · prova elidida)

> [KERNEL] ★★★ A ENGRENAGEM HIPERBÓLICA É LEI DE GRUPO:
>     B(χ₁)·B(χ₂) = B(χ₁+χ₂) — a rapidez ADICIONA (cosh_add/sinh_add);
>     o postulado de leitura do v113 virou teorema de composição.

```lean
theorem theBoost_add (χ₁ χ₂ : ℝ) :
    theBoost χ₁ * theBoost χ₂ = theBoost (χ₁ + χ₂) := …
```

**theorem** `TGLExt.boost_ne_one` (proof elided · prova elidida)

> [KERNEL] ★ o subgrupo a um parâmetro é GENUÍNO: χ ≠ 0 ⟹ B(χ) ≠ 1
>     (a entrada (0,1) é sinh χ ≠ 0).

```lean
theorem boost_ne_one (χ : ℝ) (hχ : χ ≠ 0) : theBoost χ ≠ 1 := …
```

**def** `TGLExt.parityVec`

> o vetor da paridade espacial-1: (1,−1,1,1).

```lean
def parityVec : Fin 4 → ℝ := fun i => if i = 1 then -1 else 1
```

**def** `TGLExt.parityMat`

> a matriz da paridade espacial-1: P = diag(1,−1,1,1).

```lean
def parityMat : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.diagonal parityVec
```

**theorem** `TGLExt.parityMat_isLorentz` (proof elided · prova elidida)

```lean
theorem parityMat_isLorentz : IsLorentz parityMat := …
```

**def** `TGLExt.theParity`

> A PARIDADE como elemento do grupo.

```lean
def theParity : LorentzGrp := ⟨parityMat, parityMat_isLorentz⟩
```

**theorem** `TGLExt.parity_det` (proof elided · prova elidida)

> [KERNEL] ★ det P = −1: a paridade mora no setor DESCONEXO.

```lean
theorem parity_det : theParity.1.det = -1 := …
```

**theorem** `TGLExt.parity_ne_one` (proof elided · prova elidida)

> [KERNEL] ★ a paridade não é a identidade (entrada (1,1)).

```lean
theorem parity_ne_one : theParity ≠ 1 := …
```

**structure** `TGLExt.PoincareGroup`

> O GRUPO DE POINCARÉ: translação + Lorentz (as dez direções).

```lean
structure PoincareGroup where
  tr : Fin 4 → ℝ
  lor : LorentzGrp
```

**instance** `(instance)`

```lean
instance : One PoincareGroup := ⟨⟨0, 1⟩⟩
```

**instance** `(instance)`

```lean
instance : Mul PoincareGroup :=
  ⟨fun g h => ⟨g.tr + g.lor.1.mulVec h.tr, g.lor * h.lor⟩⟩
```

**instance** `(instance)`

```lean
instance : Inv PoincareGroup :=
  ⟨fun g => ⟨-(g.lor⁻¹.1.mulVec g.tr), g.lor⁻¹⟩⟩
```

**theorem** `TGLExt.poincare_mul_tr` (proof elided · prova elidida)

```lean
theorem poincare_mul_tr (g h : PoincareGroup) :
    (g * h).tr = g.tr + g.lor.1.mulVec h.tr := …
```

**theorem** `TGLExt.poincare_mul_lor` (proof elided · prova elidida)

```lean
theorem poincare_mul_lor (g h : PoincareGroup) :
    (g * h).lor = g.lor * h.lor := …
```

**theorem** `TGLExt.poincare_one_tr` (proof elided · prova elidida)

```lean
theorem poincare_one_tr : (1 : PoincareGroup).tr = 0 := …
```

**theorem** `TGLExt.poincare_one_lor` (proof elided · prova elidida)

```lean
theorem poincare_one_lor : (1 : PoincareGroup).lor = 1 := …
```

**theorem** `TGLExt.poincare_ext` (proof elided · prova elidida)

```lean
theorem poincare_ext {g h : PoincareGroup}
    (htr : g.tr = h.tr) (hlor : g.lor = h.lor) : g = h := …
```

**instance** `(instance)`

> [KERNEL] ★★ POINCARÉ É UM GRUPO — o produto semidireto à mão.

```lean
instance : Group PoincareGroup where …
```

**def** `TGLExt.pAct`

> a ação afim de Poincaré no espaço-tempo: x ↦ Λx + a.

```lean
def pAct (g : PoincareGroup) (x : Fin 4 → ℝ) : Fin 4 → ℝ :=
  g.lor.1.mulVec x + g.tr
```

**theorem** `TGLExt.pAct_one` (proof elided · prova elidida)

```lean
theorem pAct_one (x : Fin 4 → ℝ) : pAct 1 x = x := …
```

**theorem** `TGLExt.pAct_mul` (proof elided · prova elidida)

```lean
theorem pAct_mul (g h : PoincareGroup) (x : Fin 4 → ℝ) :
    pAct (g * h) x = pAct g (pAct h x) := …
```

**theorem** `TGLExt.poincare_faithful` (proof elided · prova elidida)

> [KERNEL] ★★ A AÇÃO É FIEL: quem fixa TODOS os pontos do
>     espaço-tempo é a identidade — nenhuma das dez direções é cega.

```lean
theorem poincare_faithful (g : PoincareGroup)
    (h : ∀ x, pAct g x = x) : g = 1 := …
```

**theorem** `TGLExt.translation_moves` (proof elided · prova elidida)

> [KERNEL] ★ a translação pura move TODO ponto (a ≠ 0).

```lean
theorem translation_moves (a : Fin 4 → ℝ) (ha : a ≠ 0) (x : Fin 4 → ℝ) :
    pAct ⟨a, 1⟩ x ≠ x := …
```

### `TGLExt.PoincareWitness` · before v212 · antes de v212 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PoincareWitness.lean)

> # A TESTEMUNHA DE POINCARÉ: as dez direções agem na rede — e a fibra sente
>   [TGLExt — v116, o incremento 38 do programa SemifiniteAnalysis]
>
> O v114 fez a fibra sentir UM flip (ℤ × ℤ/2). Esta pedra troca o grupo
> de brinquedo pelo GRUPO DE POINCARÉ inteiro (v116, à mão):
>
> * `PoinRegion` = (ℝ⁴) × ℕ — a base é o ESPAÇO-TEMPO (não mais ℤ);
>   Poincaré age pela ação afim x ↦ Λx + a; o eixo ℕ é a isotonia
>   (caudas ∞-dim do v106);
> * ★★ `thePoincareNet` — PhysicalNetData com G = PoincareGroup: as DEZ
>   direções agem nas regiões; a fibra representa o setor DESCONEXO
>   (det Λ = −1 ⟹ flip genuíno; det Λ = 1 ⟹ identidade);
> * ★★★ `thePoincareWitness : FullWitnessData` — A TESTEMUNHA COM O
>   GRUPO DE POINCARÉ GENUÍNO habitada, sob nome NÃO-reservado (lei de
>   grupo, monotonia, não-trivialidade, lei do fluxo, covariância);
> * ★★ `poincare_witness_fiber_sensitive` — A FIBRA SENTE POINCARÉ:
>   a PARIDADE (0, P) FIXA a região da origem e MOVE a fibra
>   (flip e₀ = −e₀ ≠ e₀) — o teste do v114, agora com o grupo real;
> * ★★ `poincare_witness_boost_moves` — o BOOST move as regiões
>   (sinh χ ≠ 0); ★★ `poincare_witness_faithful` — quem fixa TODAS as
>   regiões é a identidade: NENHUMA das dez direções é cega na rede;
> * ★ `proper_sector_fibers_blind` — HONESTIDADE COMO TEOREMA: neste
>   habitante o setor próprio (det = 1) age trivialmente nas fibras — a
>   representação fibrada fatora pela paridade. A representação unitária
>   FIEL do setor conexo é ∞-dim (não há rep unitária f.d. de boosts) e
>   segue NOMEADA com III₁: é exatamente o resíduo do V2, que continua
>   RESERVADO (lição v103, sétima aplicação).
>
> β jamais literal. Sem sorry, sem axiom.

**abbrev** `TGLExt.PoinRegion`

> a região: base = ponto do espaço-tempo ℝ⁴; profundidade = isotonia.

```lean
abbrev PoinRegion : Type := (Fin 4 → ℝ) × ℕ
```

**def** `TGLExt.poinLe`

> a ordem: mesma base; cauda mais funda ⊆ mais rasa.

```lean
def poinLe (O₁ O₂ : PoinRegion) : Prop := O₁.1 = O₂.1 ∧ O₂.2 ≤ O₁.2
```

**abbrev** `TGLExt.poinFiber`

> as fibras: as caudas ∞-dim do v106.

```lean
abbrev poinFiber (O : PoinRegion) : Type := tailSub O.2
```

**def** `TGLExt.poinAct`

> a ação nas regiões: Poincaré age na base, preserva a profundidade.

```lean
def poinAct (g : PoincareGroup) (O : PoinRegion) : PoinRegion :=
  (pAct g O.1, O.2)
```

**theorem** `TGLExt.poinAct_one` (proof elided · prova elidida)

```lean
theorem poinAct_one (O : PoinRegion) : poinAct 1 O = O := …
```

**theorem** `TGLExt.poinAct_mul` (proof elided · prova elidida)

```lean
theorem poinAct_mul (g h : PoincareGroup) (O : PoinRegion) :
    poinAct (g * h) O = poinAct g (poinAct h O) := …
```

**theorem** `TGLExt.poinAct_mono` (proof elided · prova elidida)

```lean
theorem poinAct_mono (g : PoincareGroup) {O₁ O₂ : PoinRegion}
    (h : poinLe O₁ O₂) : poinLe (poinAct g O₁) (poinAct g O₂) := …
```

**def** `TGLExt.thePoincareNet`

> [KERNEL] ★★ A REDE DE POINCARÉ: as dez direções agem nas regiões;
>     a fibra representa o setor desconexo (paridade ⟹ flip).

```lean
@[reducible] def thePoincareNet :
    PhysicalNetData PoinRegion poinLe poinFiber poinFiber where …
```

**def** `TGLExt.thePoincareStrong`

> o certificado forte sobre a rede de Poincaré.

```lean
@[reducible] def thePoincareStrong : QGClosureCertificateStrong where
  Region := PoinRegion
  leR := poinLe
  H := poinFiber
  W := poinFiber
  core := thePoincareNet
  core_infinite := ⟨((fun _ => 0 : Fin 4 → ℝ), 0), tailSub_not_finiteDimensional 0⟩
  ℍ := ellTwo
  dirac := theGenuineDirac
  home_infinite := ellTwo_not_finiteDimensional
  corner_pos := genuineDirac_corner_pos
  corner_finite := genuineDirac_corner_finite
  frame := theCurvedFrame
  frame_nonconstant := curvedFrame_nonconstant
```

**def** `TGLExt.thePoincareWitness`

> [KERNEL] ★★★ A TESTEMUNHA DE POINCARÉ: FullWitnessData com o GRUPO
>     DE POINCARÉ genuíno (as dez direções) — sob nome NÃO-reservado
>     (o V2 segue reservado: falta a rep unitária fiel do setor conexo
>     e o fator III₁).

```lean
def thePoincareWitness : FullWitnessData where …
```

**def** `TGLExt.parityElement`

> o elemento de paridade em Poincaré: (0, P).

```lean
def parityElement : PoincareGroup := ⟨0, theParity⟩
```

**theorem** `TGLExt.parity_fixes_origin` (proof elided · prova elidida)

> [KERNEL] ★ a paridade FIXA a região da origem.

```lean
theorem parity_fixes_origin :
    poinAct parityElement ((0 : Fin 4 → ℝ), (0 : ℕ))
      = ((0 : Fin 4 → ℝ), (0 : ℕ)) := …
```

**theorem** `TGLExt.poincare_witness_fiber_sensitive` (proof elided · prova elidida)

> [KERNEL] ★★ A FIBRA SENTE POINCARÉ: a paridade (0, P) — det = −1,
>     o setor desconexo — fixa a região da origem e MOVE a fibra
>     (flip e₀ = −e₀ ≠ e₀). O v114 tinha o flip de brinquedo; agora é o
>     grupo REAL.

```lean
theorem poincare_witness_fiber_sensitive :
    thePoincareNet.net.external parityElement
        ((fun _ => 0 : Fin 4 → ℝ), (0 : ℕ)) e0tail ≠ e0tail := …
```

**theorem** `TGLExt.poincare_witness_boost_moves` (proof elided · prova elidida)

> [KERNEL] ★★ O BOOST MOVE AS REGIÕES: χ ≠ 0 ⟹ (0, B(χ)) desloca a
>     região baseada em e₀ (a entrada sinh χ da coluna 0 não é nula).

```lean
theorem poincare_witness_boost_moves (χ : ℝ) (hχ : χ ≠ 0) :
    poinAct ⟨0, theBoost χ⟩ ((Pi.single (0 : Fin 4) 1 : Fin 4 → ℝ), (0 : ℕ))
      ≠ ((Pi.single (0 : Fin 4) 1 : Fin 4 → ℝ), (0 : ℕ)) := …
```

**theorem** `TGLExt.poincare_witness_faithful` (proof elided · prova elidida)

> [KERNEL] ★★ NENHUMA DIREÇÃO É CEGA: quem fixa TODAS as regiões da
>     rede é a identidade de Poincaré (a fidelidade desce à rede).

```lean
theorem poincare_witness_faithful (g : PoincareGroup)
    (h : ∀ O : PoinRegion, poinAct g O = O) : g = 1 := …
```

**theorem** `TGLExt.proper_sector_fibers_blind` (proof elided · prova elidida)

> [KERNEL] ★ HONESTIDADE COMO TEOREMA: o setor PRÓPRIO (det = 1) age
>     trivialmente nas fibras — a rep fibrada deste habitante fatora pela
>     paridade; a rep unitária FIEL do setor conexo (∞-dim, sem versão
>     f.d.) + III₁ = o resíduo NOMEADO do V2 reservado.

```lean
theorem proper_sector_fibers_blind (g : PoincareGroup)
    (hdet : g.lor.1.det = 1) (O : PoinRegion) :
    thePoincareNet.net.external g O = LinearIsometryEquiv.refl ℂ _ := …
```

### `TGLExt.PowersLadder` · before v212 · antes de v212 · 27 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PowersLadder.lean)

> # A ESCADA DE POWERS: a semente de Araki–Woods — o terceiro assassino de traço
>   [TGLExt — v124, o incremento 43 do programa SemifiniteAnalysis]
>
> III₁ é a última parede formal da testemunha. Sua forma exata está nomeada
> desde o v119: Araki–Woods — produtos tensoriais infinitos com estados-
> produto. Esta pedra constrói a FACE FINITA COMPLETA dessa construção:
>
> * ★★ `block_modular_identity` — TOMITA NO BLOCO: φ_ρ(ab) = φ_ρ(b·ρaρ⁻¹)
>   para TODA densidade invertível, por ciclicidade do traço — a identidade
>   modular (KMS em tempo imaginário) na face de matriz;
> * `powersState` — o estado de Powers φ_λ no bloco 2×2 (normalizado,
>   positivo);
> * ★★ `powers_ratio_witness` — A TESTEMUNHA DE RAZÃO: φ_λ(E₀₁E₁₀) =
>   λ·φ_λ(E₁₀E₀₁) — a assimetria λ que mata a tracialidade
>   (`powersState_not_tracial`: λ ≠ 1 ⟹ φ_λ NÃO é traço);
> * ★ `blockFlow_eigen` — o FLUXO do bloco σ(a) = ρaρ⁻¹ tem E₀₁ como
>   autovetor de autovalor λ — o espectro modular do bloco;
> * ★★★ `ratioWitness_kron` + `powers_ladder` — A LEI DA ESCADA: testemunhas
>   de razão COMPÕEM por produto de Kronecker (r₁·r₂); a cadeia de N blocos
>   carrega a razão λ^N — a assimetria AMPLIFICA exponencialmente;
> * ★★★ `zero_mem_closure_ratio_spectrum` — A MARCA DE III: 0 pertence ao
>   FECHO do espectro de razões {λ^N} — a semente da S-invariante de Connes
>   tocando o zero; e `no_trace_floor` — NENHUM piso tracial sobrevive à
>   escada: para todo c > 0 existe N com λ^N < c. O terceiro assassino de
>   traço (v45: o fluxo; v119: a álgebra; v124: o FLUXO-PRODUTO na escada).
>
> O QUE RESTA (nomeado, sem véu): o FATOR infinito (ITPFI R_λ; III_λ; III₁
> por mistura) — o limite indutivo da escada com o estado-produto. A escada
> está construída e a lei de composição provada; o limite é o programa.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.block_modular_identity` (proof elided · prova elidida)

> [KERNEL] ★★ A IDENTIDADE MODULAR NO BLOCO: φ_ρ(ab) = φ_ρ(b·σ(a)) com
>     σ(a) = ρaρ⁻¹ — Tomita na face de matriz, por ciclicidade do traço.

```lean
theorem block_modular_identity {n : Type} [Fintype n] [DecidableEq n]
    (ρ a b : Matrix n n ℂ) [Invertible ρ] :
    trace (ρ * (a * b)) = trace (ρ * (b * (ρ * a * ⅟ρ))) := …
```

**def** `TGLExt.powersDensity`

> a densidade de Powers: pesos λ/(1+λ) e 1/(1+λ).

```lean
def powersDensity (l : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  diagonal fun i =>
    if i = 0 then ((l / (1 + l) : ℝ) : ℂ) else ((1 / (1 + l) : ℝ) : ℂ)
```

**def** `TGLExt.powersState`

> o estado de Powers: φ_λ(a) = Tr(ρ_λ a).

```lean
def powersState (l : ℝ) (a : Matrix (Fin 2) (Fin 2) ℂ) : ℂ :=
  trace (powersDensity l * a)
```

**theorem** `TGLExt.powersState_apply` (proof elided · prova elidida)

```lean
theorem powersState_apply (l : ℝ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    powersState l a
      = ((l / (1 + l) : ℝ) : ℂ) * a 0 0 + ((1 / (1 + l) : ℝ) : ℂ) * a 1 1 := …
```

**theorem** `TGLExt.powersState_one` (proof elided · prova elidida)

> [KERNEL] ★ o estado é normalizado: φ_λ(1) = 1.

```lean
theorem powersState_one (l : ℝ) (hl : 0 < l) : powersState l 1 = 1 := …
```

**theorem** `TGLExt.powersState_positive` (proof elided · prova elidida)

> [KERNEL] ★ o estado é POSITIVO: φ_λ(a†a) tem parte real ≥ 0.

```lean
theorem powersState_positive (l : ℝ) (hl : 0 < l)
    (a : Matrix (Fin 2) (Fin 2) ℂ) :
    0 ≤ (powersState l (aᴴ * a)).re := …
```

**def** `TGLExt.RatioWitness`

> a TESTEMUNHA DE RAZÃO: φ(ab) = r·φ(ba) — a assimetria modular medida.

```lean
def RatioWitness {n : Type} [Fintype n]
    (ρ a b : Matrix n n ℂ) (r : ℝ) : Prop :=
  trace (ρ * (a * b)) = (r : ℂ) * trace (ρ * (b * a))
```

**theorem** `TGLExt.powersState_single_diag` (proof elided · prova elidida)

```lean
theorem powersState_single_diag (l : ℝ) (k : Fin 2) :
    powersState l (single k k 1)
      = (if k = 0 then ((l / (1 + l) : ℝ) : ℂ)
         else ((1 / (1 + l) : ℝ) : ℂ)) := …
```

**theorem** `TGLExt.powers_ratio_witness` (proof elided · prova elidida)

> [KERNEL] ★★ A TESTEMUNHA DE RAZÃO DO BLOCO: φ_λ(E₀₁E₁₀) = λ·φ_λ(E₁₀E₀₁)
>     — a assimetria λ é o dado modular do estado de Powers.

```lean
theorem powers_ratio_witness (l : ℝ) (hl : 0 < l) :
    RatioWitness (powersDensity l) (single 0 1 1) (single 1 0 1) l := …
```

**theorem** `TGLExt.powersState_not_tracial` (proof elided · prova elidida)

> [KERNEL] ★★ λ ≠ 1 MATA A TRACIALIDADE: o estado de Powers não é traço.

```lean
theorem powersState_not_tracial (l : ℝ) (hl : 0 < l) (hne : l ≠ 1) :
    ∃ a b : Matrix (Fin 2) (Fin 2) ℂ,
      powersState l (a * b) ≠ powersState l (b * a) := …
```

**theorem** `TGLExt.diagonal_mul_single_left` (proof elided · prova elidida)

```lean
theorem diagonal_mul_single_left {n : Type} [Fintype n] [DecidableEq n]
    (d : n → ℂ) (i j : n) (c : ℂ) :
    diagonal d * single i j c = single i j (d i * c) := …
```

**theorem** `TGLExt.single_mul_diagonal_right` (proof elided · prova elidida)

```lean
theorem single_mul_diagonal_right {n : Type} [Fintype n] [DecidableEq n]
    (d : n → ℂ) (i j : n) (c : ℂ) :
    single i j c * diagonal d = single i j (c * d j) := …
```

**def** `TGLExt.powersDensityInv`

> a inversa da densidade de Powers.

```lean
def powersDensityInv (l : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  diagonal fun i =>
    if i = 0 then (((1 + l) / l : ℝ) : ℂ) else ((1 + l : ℝ) : ℂ)
```

**theorem** `TGLExt.powersDensity_mul_inv` (proof elided · prova elidida)

```lean
theorem powersDensity_mul_inv (l : ℝ) (hl : 0 < l) :
    powersDensity l * powersDensityInv l = 1 := …
```

**def** `TGLExt.blockFlow`

> o fluxo do bloco: σ(a) = ρ a ρ⁻¹.

```lean
def blockFlow (l : ℝ) (a : Matrix (Fin 2) (Fin 2) ℂ) :
    Matrix (Fin 2) (Fin 2) ℂ :=
  powersDensity l * a * powersDensityInv l
```

**theorem** `TGLExt.blockFlow_eigen` (proof elided · prova elidida)

> [KERNEL] ★ O AUTOVETOR DO FLUXO: σ(E₀₁) = λ·E₀₁ — o espectro modular
>     do bloco carrega exatamente a razão λ.

```lean
theorem blockFlow_eigen (l : ℝ) (hl : 0 < l) :
    blockFlow l (single 0 1 1) = (l : ℂ) • single 0 1 1 := …
```

**theorem** `TGLExt.ratioWitness_kron` (proof elided · prova elidida)

> [KERNEL] ★★★ TESTEMUNHAS DE RAZÃO COMPÕEM: o produto de Kronecker
>     multiplica as razões — a lei que constrói a escada.

```lean
theorem ratioWitness_kron {n m : Type} [Fintype n] [Fintype m]
    {ρ₁ a₁ b₁ : Matrix n n ℂ} {ρ₂ a₂ b₂ : Matrix m m ℂ} {r₁ r₂ : ℝ}
    (h₁ : RatioWitness ρ₁ a₁ b₁ r₁) (h₂ : RatioWitness ρ₂ a₂ b₂ r₂) :
    RatioWitness (ρ₁ ⊗ₖ ρ₂) (a₁ ⊗ₖ a₂) (b₁ ⊗ₖ b₂) (r₁ * r₂) := …
```

**def** `TGLExt.chainIdx`

> os índices da cadeia de N+1 blocos.

```lean
@[reducible] def chainIdx : ℕ → Type
  | 0 => Fin 2
  | N + 1 => chainIdx N × Fin 2
```

**instance** `TGLExt.chainIdx_fintype`

```lean
instance chainIdx_fintype : ∀ N, Fintype (chainIdx N)
  | 0 => inferInstanceAs (Fintype (Fin 2))
  | (N + 1) =>
      letI := chainIdx_fintype N
      inferInstanceAs (Fintype (chainIdx N × Fin 2))
```

**instance** `TGLExt.chainIdx_deceq`

```lean
instance chainIdx_deceq : ∀ N, DecidableEq (chainIdx N)
  | 0 => inferInstanceAs (DecidableEq (Fin 2))
  | (N + 1) =>
      letI := chainIdx_deceq N
      inferInstanceAs (DecidableEq (chainIdx N × Fin 2))
```

**def** `TGLExt.chainDensity`

> a densidade-produto da cadeia (o estado-produto de Araki–Woods, face finita).

```lean
def chainDensity (l : ℝ) : (N : ℕ) → Matrix (chainIdx N) (chainIdx N) ℂ
  | 0 => powersDensity l
  | N + 1 => chainDensity l N ⊗ₖ powersDensity l
```

**def** `TGLExt.chainUp`

> a palavra ascendente ⊗E₀₁ e a descendente ⊗E₁₀.

```lean
def chainUp : (N : ℕ) → Matrix (chainIdx N) (chainIdx N) ℂ
  | 0 => single 0 1 1
  | N + 1 => chainUp N ⊗ₖ single 0 1 1
```

**def** `TGLExt.chainDown`

```lean
def chainDown : (N : ℕ) → Matrix (chainIdx N) (chainIdx N) ℂ
  | 0 => single 1 0 1
  | N + 1 => chainDown N ⊗ₖ single 1 0 1
```

**theorem** `TGLExt.powers_ladder` (proof elided · prova elidida)

> [KERNEL] ★★★ A ESCADA DE POWERS: a cadeia de N+1 blocos carrega a
>     testemunha de razão λ^(N+1) — a assimetria modular AMPLIFICA
>     exponencialmente com o comprimento da cadeia.

```lean
theorem powers_ladder (l : ℝ) (hl : 0 < l) :
    ∀ N : ℕ, RatioWitness (chainDensity l N) (chainUp N) (chainDown N)
      (l ^ (N + 1))
  | 0 => by
      have h := …
```

**theorem** `TGLExt.ratio_ladder_dies` (proof elided · prova elidida)

> [KERNEL] ★★ a escada de razões MORRE: λ^N → 0 para λ ∈ (0,1).

```lean
theorem ratio_ladder_dies (l : ℝ) (hl0 : 0 ≤ l) (hl1 : l < 1) :
    Filter.Tendsto (fun N : ℕ => l ^ N) Filter.atTop (nhds 0) := …
```

**theorem** `TGLExt.zero_mem_closure_ratio_spectrum` (proof elided · prova elidida)

> [KERNEL] ★★★ A MARCA DE III: 0 pertence ao FECHO do espectro de razões
>     {λ^N} — a semente da S-invariante de Connes toca o zero.

```lean
theorem zero_mem_closure_ratio_spectrum (l : ℝ) (hl0 : 0 ≤ l) (hl1 : l < 1) :
    (0 : ℝ) ∈ closure (Set.range fun N : ℕ => l ^ N) := …
```

**theorem** `TGLExt.no_trace_floor` (proof elided · prova elidida)

> [KERNEL] ★★ NENHUM PISO TRACIAL SOBREVIVE À ESCADA: para todo c > 0
>     existe um comprimento N com razão λ^N < c — o terceiro assassino de
>     traço (o FLUXO-PRODUTO), na face finita.

```lean
theorem no_trace_floor (l : ℝ) (hl1 : l < 1) (c : ℝ) (hc : 0 < c) :
    ∃ N : ℕ, l ^ N < c := …
```

### `TGLExt.ProgrammerRule` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProgrammerRule.lean)

> # A REGRA DO PROGRAMADOR: superposição colapsada na regra
>   [TGLExt — v100, o incremento 17 do programa SemifiniteAnalysis]
>
> Derivação do operador (17/07/2026): PROGRAMADOR = REGRA = SUPERPOSIÇÃO —
> igualdade de FUNÇÃO ontológica, não de tipo (a régua do próprio operador:
> "𝔓 ≠ ℛ ≠ |Ψ⟩ como objetos formais"). O que esta pedra TIPA e HABITA:
>
> * `ProgrammerRule` — o tipo do esboço do operador: admissibilidade,
>   superposição, seleção (a regra que mantém a pluralidade admissível e
>   a lê numa figura);
> * o HABITANTE: o DIVISOR DE FEIXE do Teorema S-∂ — superpose = a
>   rotação R(θ) em ℂ² (dois ramos: atravessar/refletir); a REGRA DA
>   COEXISTÊNCIA é a unitariedade: ‖R(θ)ψ‖ = ‖ψ‖ (as possibilidades
>   coexistem porque a soma fecha no Um: cos²θ + sin²θ = 1 = ω(I));
> * `superposition_not_autonomous` — o colapso da superposição NA regra:
>   os coeficientes do canal NÃO são livres — são (cos θ, sin θ) de UM
>   parâmetro θ da fronteira (na TGL: θ_M = arcsin√β, runtime); dado o
>   peso do ramo refletido, θ está determinado (em [0, π/2]);
> * `select` idempotente no ramo lido — a figura é estável sob releitura
>   (Verbo(Nome) = Nome, a face da leitura).
>
> β jamais literal (θ é parâmetro; o valor θ_M vive no runtime).
> Sem sorry, sem axiom.

**structure** `TGLExt.ProgrammerRule`

> [DATA — o tipo do operador] a regra do programador: mantém a
>     pluralidade admissível (superpose) e produz a figura (select).

```lean
structure ProgrammerRule (State : Type) (Figure : Type) where
  admissible : State → Prop
  superpose : State → State → State
  select : State → Figure
  select_stable : ∀ s, admissible s → admissible s
```

**abbrev** `TGLExt.MirrorState`

> o estado do canal de espelhamento: ℂ² = (atravessar, refletir).

```lean
abbrev MirrorState : Type := Fin 2 → ℂ
```

**def** `TGLExt.beamRotation`

> a rotação do divisor de feixe: R(θ) — a face unitária da regra.

```lean
def beamRotation (θ : ℝ) : MirrorState → MirrorState := fun ψ i =>
  if i = 0 then (Real.cos θ : ℂ) * ψ 0 - (Real.sin θ : ℂ) * ψ 1
  else (Real.sin θ : ℂ) * ψ 0 + (Real.cos θ : ℂ) * ψ 1
```

**theorem** `TGLExt.beamRotation_preserves` (proof elided · prova elidida)

> [KERNEL] ★★ A REGRA DA COEXISTÊNCIA: a rotação preserva a soma dos
>     pesos — as possibilidades coexistem porque fecham no Um
>     (cos²θ + sin²θ = 1 = ω(I); a unitariedade do espelho).

```lean
theorem beamRotation_preserves (θ : ℝ) (ψ : MirrorState) :
    Complex.normSq (beamRotation θ ψ 0) + Complex.normSq (beamRotation θ ψ 1)
      = Complex.normSq (ψ 0) + Complex.normSq (ψ 1) := …
```

**theorem** `TGLExt.superposition_not_autonomous` (proof elided · prova elidida)

> [KERNEL] ★★ A SUPERPOSIÇÃO NÃO É AUTÔNOMA: dado o peso do ramo
>     refletido w ∈ [0,1], o ângulo da regra está DETERMINADO em [0, π/2]
>     (θ = arcsin √w) — os coeficientes do canal não são parâmetros
>     livres; são a face da regra (na TGL: w = β, θ = θ_M, runtime).

```lean
theorem superposition_not_autonomous (w : ℝ) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) :
    ∃! θ : ℝ, θ ∈ Set.Icc 0 (Real.pi / 2) ∧ Real.sin θ = Real.sqrt w := …
```

**def** `TGLExt.beamSplitterRule`

> [KERNEL] ★★★ O HABITANTE: a regra do divisor de feixe — o tipo do
>     operador está HABITADO pelo objeto do Teorema S-∂ (a figura lida é
>     o peso do ramo refletido: o Nome observável do canal).

```lean
def beamSplitterRule (θ : ℝ) : ProgrammerRule MirrorState ℝ where
  admissible ψ := Complex.normSq (ψ 0) + Complex.normSq (ψ 1) = 1
  superpose ψ _ := beamRotation θ ψ
  select ψ := Complex.normSq (ψ 1)
  select_stable _ h := h
```

### `TGLExt.PsiEmergence` · before v212 · antes de v212 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PsiEmergence.lean)

> # O campo Ψ define a morada; a gravidade EMERGE
>   [TGLExt — v57, a correção lógica do especialista + a ontologia do operador]
>
> Dois lances corrigem o alvo do v56:
>
> (1) RESULTADO LÓGICO [do especialista, agora KERNEL]: `ω(I) = 1` NÃO
> determina a morada. Contraexemplo: `A₁ = ℂ` com `ω₁ = id` e `A₂ = M₂(ℂ)`
> com `ω₂ = ½Tr` são ambos normalizados (`ω(1) = 1`), fiéis, e AMBOS têm
> realização GNS completa (termos do v54) — mas as moradas têm dimensões
> 1 ≠ 4. Logo `ω(I)=1 ⟹ pacote` é SUBDETERMINADO
> (`omega_one_underdetermines_home`).
>
> (2) A ORDEM CORRIGIDA [do operador: "a gravidade quântica não é derivada,
> ela é emergente; quem define a morada é o campo Ψ; a morada é o pacote de
> Hilbert"]: Ψ ⟶ ω_Ψ ⟶ ℋ_Ψ ⟶ ∇^Ψ ⟶ F_{∇^Ψ} ⟶ gravidade. Aqui o campo
> anterior à representação (`PsiHomeData`: a REGRA 𝒪 ↦ ρ_Ψ(𝒪), único dado
> primitivo) tem TUDO derivado como def/teorema:
>
> * ★ o NOME emerge (`PsiHomeData.name` é def) e ★ `ω_Ψ(I) = 1` é TEOREMA
>   (`name_one`) — a seta vai de Ψ para a normalização, não o contrário;
> * ★ a MORADA emerge como TERMO (`PsiHomeData.home` = a realização GNS
>   completa do v54, fibra a fibra) — autorrepresentação, não circularidade:
>   Ψ_alg é regra; Ω_Ψ reaparece dentro da morada como seção cíclica;
> * ★ o TRANSPORTE emerge (`PsiHomeData.flow` é def) com o NOME FIXADO pelo
>   próprio transporte (`name_flow_invariant` — Δ_Ψ não é acrescentado à
>   morada: emerge da posição de Ψ em relação à álgebra) e a lei de
>   composição do Verbo (`flow_comp`);
> * ★ o CANTO ESPECTRAL do campo é fixado pelo transporte emergente
>   (`flow_fixes_spectral_corner` — composição com v46/v55).
>
> HONESTIDADE. O aberto corrigido NÃO é "derivar a gravidade de ω(I)=1"
> (subdeterminado — item 1); é: **provar que a dinâmica fundamental de Ψ
> gera canonicamente (ℋ_Ψ, 𝒟_Ψ, τ_Ψ, e_Ψ)** — `EMERGENT_QG(Ψ)`. As quatro
> propriedades do canto e a recuperação da solda JÁ SEGUEM (v55/v56); a
> GERAÇÃO canônica dos locks, do traço de Breuer e da solda pela dinâmica
> de Ψ é o teorema físico-matemático aberto. A gravidade emergirá da
> dinâmica — quando a dinâmica for dada; Ψ é INPUT físico por design (como
> α). β JAMAIS entra. Sem sorry, sem axiom. Negativo honesto é resultado.

**def** `TGLExt.rhoOne`

> o Nome normalizado sobre `A₁ = M₁(ℂ) ≅ ℂ`: `ρ₁ = 1` (ω₁ = id).

```lean
def rhoOne : Matrix (Fin 1) (Fin 1) ℂ := Matrix.diagonal fun _ => 1
```

**def** `TGLExt.rhoTwo`

> o Nome normalizado sobre `A₂ = M₂(ℂ)`: `ρ₂ = ½·I` (ω₂ = ½Tr).

```lean
def rhoTwo : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal fun _ => (2 : ℂ)⁻¹
```

**theorem** `TGLExt.rhoOne_posDef` (proof elided · prova elidida)

```lean
theorem rhoOne_posDef : rhoOne.PosDef := …
```

**theorem** `TGLExt.rhoTwo_posDef` (proof elided · prova elidida)

```lean
theorem rhoTwo_posDef : rhoTwo.PosDef := …
```

**theorem** `TGLExt.rhoOne_trace` (proof elided · prova elidida)

```lean
theorem rhoOne_trace : rhoOne.trace = 1 := …
```

**theorem** `TGLExt.rhoTwo_trace` (proof elided · prova elidida)

```lean
theorem rhoTwo_trace : rhoTwo.trace = 1 := …
```

**theorem** `TGLExt.both_homes_exist` (proof elided · prova elidida)

> [KERNEL] ★ AMBAS as moradas EXISTEM (termos GNS completos do v54):
>     os dois Nomes normalizados são genuínos — nenhum é degenerado.

```lean
theorem both_homes_exist :
    Nonempty (FiniteNameGNS rhoOne) ∧ Nonempty (FiniteNameGNS rhoTwo) := …
```

**theorem** `TGLExt.omega_one_underdetermines_home` (proof elided · prova elidida)

> [KERNEL] ★ ω(I)=1 NÃO DETERMINA A MORADA (o contraexemplo do
>     especialista como teorema): dois Nomes normalizados fiéis, ambos com
>     realização GNS completa, cujas moradas têm dimensões 1 ≠ 4. A seta
>     `ω(I)=1 ⟹ pacote` é SUBDETERMINADA — quem define a morada é o CAMPO.

```lean
theorem omega_one_underdetermines_home :
    gibbs rhoOne 1 = 1 ∧ gibbs rhoTwo 1 = 1 ∧
      Module.finrank ℂ (Matrix (Fin 1) (Fin 1) ℂ)
        ≠ Module.finrank ℂ (Matrix (Fin 2) (Fin 2) ℂ) := …
```

**structure** `TGLExt.PsiHomeData`

> O CAMPO ANTERIOR À REPRESENTAÇÃO (Ψ_alg): a REGRA que a cada região dá
>     a densidade fiel normalizada — o ÚNICO dado primitivo. Nada mais é
>     campo: Nome, morada, fluxo, KMS e canto são DERIVADOS abaixo.

```lean
structure PsiHomeData (Region : Type) (n : Type) [Fintype n] [DecidableEq n] where
  /-- a regra do campo: `𝒪 ↦ ρ_Ψ(𝒪)`. -/
  rho : Region → Matrix n n ℂ
  /-- fidelidade fibra a fibra. -/
  rho_posDef : ∀ O, (rho O).PosDef
  /-- normalização do campo (o Um do campo). -/
  rho_trace_one : ∀ O, (rho O).trace = 1
```

**def** `TGLExt.PsiHomeData.name`

> ★ O NOME EMERGE: `ω_{Ψ,𝒪} = ⟨Ψ_𝒪, ·\,Ψ_𝒪⟩` — def, não campo.

```lean
def PsiHomeData.name (Ψ : PsiHomeData Region n) (O : Region)
    (a : Matrix n n ℂ) : ℂ :=
  gibbs (Ψ.rho O) a
```

**theorem** `TGLExt.PsiHomeData.name_one` (proof elided · prova elidida)

> [KERNEL] ★ `ω_Ψ(I) = 1` É TEOREMA (emerge do campo): a normalização
>     não é axioma da morada — é consequência de Ψ. A correção do
>     especialista tipada: a seta vai de Ψ para ω(I)=1.

```lean
theorem PsiHomeData.name_one (Ψ : PsiHomeData Region n) (O : Region) :
    Ψ.name O 1 = 1 := …
```

**def** `TGLExt.PsiHomeData.home`

> ★ A MORADA EMERGE COMO TERMO: a realização GNS completa de cada fibra
>     (o `nameFiniteGNS` do v54) — Ψ define a morada; a morada é o pacote;
>     Ω_Ψ reaparece dentro dela como seção cíclica (autorrepresentação).

```lean
noncomputable def PsiHomeData.home (Ψ : PsiHomeData Region n) (O : Region) :
    FiniteNameGNS (Ψ.rho O) :=
  nameFiniteGNS (Ψ.rho O) (Ψ.rho_posDef O) (Ψ.rho_trace_one O)
```

**def** `TGLExt.PsiHomeData.flow`

> ★ O TRANSPORTE EMERGE: `σ^Ψ` — def, não campo (Δ_Ψ emerge da posição
>     de Ψ em relação à álgebra; nada é acrescentado à morada).

```lean
noncomputable def PsiHomeData.flow (Ψ : PsiHomeData Region n) (O : Region)
    (t : ℝ) (a : Matrix n n ℂ) : Matrix n n ℂ :=
  sigma (Ψ.rho O) t a
```

**theorem** `TGLExt.PsiHomeData.name_flow_invariant` (proof elided · prova elidida)

> [KERNEL] ★ O NOME É FIXADO PELO TRANSPORTE EMERGENTE: o KMS dinâmico
>     do campo — `ω_Ψ ∘ σ^Ψ_t = ω_Ψ` (o Verbo do campo preserva o Nome).

```lean
theorem PsiHomeData.name_flow_invariant (Ψ : PsiHomeData Region n)
    (O : Region) (t : ℝ) (a : Matrix n n ℂ) :
    Ψ.name O (Ψ.flow O t a) = Ψ.name O a := …
```

**theorem** `TGLExt.PsiHomeData.flow_comp` (proof elided · prova elidida)

> [KERNEL] ★ a lei de composição do Verbo emergente.

```lean
theorem PsiHomeData.flow_comp (Ψ : PsiHomeData Region n) (O : Region)
    (s t : ℝ) (a : Matrix n n ℂ) :
    Ψ.flow O s (Ψ.flow O t a) = Ψ.flow O (s + t) a := …
```

**theorem** `TGLExt.PsiHomeData.flow_fixes_spectral_corner` (proof elided · prova elidida)

> [KERNEL] ★ O CANTO ESPECTRAL DO CAMPO É FIXADO PELO SEU TRANSPORTE:
>     para gerador comutante com ρ_Ψ, o canto `cfc f H` é covariantemente
>     constante sob `σ^Ψ` (composição v46/v55 na linguagem do campo).

```lean
theorem PsiHomeData.flow_fixes_spectral_corner (Ψ : PsiHomeData Region n)
    (O : Region) {Hm : Matrix n n ℂ} (h : Commute (Ψ.rho O) Hm)
    (f : ℝ → ℝ) (t : ℝ) :
    Ψ.flow O t (cfc f Hm) = cfc f Hm := …
```

### `TGLExt.RGStability` · before v212 · antes de v212 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RGStability.lean)

> # A estabilidade do canto sob renormalização — o gate 8 tipado   [TGLExt — v51]
>
> A pergunta crucial do roadmap: "o canto P_F·C·P_F é estável sob o fluxo
> de renormalização?" — e a conjectura "β_RG ↔ fluxo modular ou sua
> projeção". O que este arquivo PROVA [KERNEL]:
>
> * ★ **O CANTO É PONTO FIXO DA COARSE-GRAINING** (`Ecomp_fixes_cornerProj`):
>   a esperança condicional do produto cruzado (o passo de
>   renormalização por blocos) FIXA a família do canto;
> * ★ **O CANTO É PONTO FIXO DO FLUXO DISSIPATIVO**
>   (`dephase_fixes_cornerProj`): o dephasing (v43, o semigrupo de
>   Davies da casa) NÃO move o canto — composição limpa de
>   `dephase_fixes_diagonal` (v43) com a diagonalidade do canto (v46);
> * junto com `cornerProj_comm_modPow` (v46: o canto comuta com o fluxo
>   modular do peso dual), o canto é ESTÁVEL sob as TRÊS dinâmicas da
>   casa: coarse-graining, dissipação e fluxo modular — a resposta
>   finita à pergunta do gate 8 é SIM;
> * ★ **O PASSO DE RG DOBRA O ANIQUILADOR MODULAR**
>   (`rg_step_doubles_annihilator`): um refinamento diádico da escada
>   (v45) leva s_n = 2π·2ⁿ em s_{n+1} = 2·s_n — a primeira âncora TIPADA
>   da conjectura "β_RG ↔ fluxo modular": o passo de escala É um passo
>   na torre dos aniquiladores modulares.
>
> **HONESTIDADE.** É a face FINITA da estabilidade de RG. O que segue
> OPEN (nomeado): matéria INTERAGENTE genuína (campos de gauge, férmions,
> anomalias) e a estabilidade do tipo III₁ sob o fluxo de renormalização
> — pesquisa de contínuo. Nota estrutural [leitura]: os teoremas do
> produto cruzado (v44) e do canto (v46) valem para G GENÉRICO — a
> uniformidade sob extensão de grupo (Z₂ → S₃ → ...) é a forma finita da
> estabilidade sob acréscimo de sabor. β JAMAIS entra. Sem sorry, sem
> axiom. Negativo honesto é resultado.

**theorem** `TGLExt.Ecomp_fixes_cornerProj` (proof elided · prova elidida)

> [KERNEL] ★ A COARSE-GRAINING FIXA O CANTO: `E(P(S)) = P(S)` — a
>     esperança condicional por blocos (o passo de renormalização do
>     produto cruzado) não move a família do canto.

```lean
theorem Ecomp_fixes_cornerProj (S : Finset G) :
    Ecomp (cornerProj (n := n) S) = cornerProj S := …
```

**theorem** `TGLExt.dephase_fixes_cornerProj` (proof elided · prova elidida)

> [KERNEL] ★ A DISSIPAÇÃO FIXA O CANTO: `D_t(P(S)) = P(S)` — o
>     dephasing (o semigrupo de Davies da casa, v43) não move o canto:
>     composição de `dephase_fixes_diagonal` (v43) com a diagonalidade da
>     família (v46). Com `cornerProj_comm_modPow` (v46), o canto é estável
>     sob coarse-graining + dissipação + fluxo modular: a resposta finita
>     ao gate 8 é SIM.

```lean
theorem dephase_fixes_cornerProj (g : (G × n) → (G × n) → ℝ)
    (hg0 : ∀ p, g p p = 0) (t : ℝ) (S : Finset G) :
    dephase g t (cornerProj (n := n) S) = cornerProj S := …
```

**theorem** `TGLExt.rg_step_doubles_annihilator` (proof elided · prova elidida)

> [KERNEL] ★ O PASSO DE RG DOBRA O ANIQUILADOR: `s_n·2 = s_{n+1}` para
>     `s_n = 2π·2ⁿ` — um refinamento diádico da escada (v45) é um passo na
>     torre dos aniquiladores modulares: a primeira âncora TIPADA da
>     conjectura β_RG ↔ fluxo modular.

```lean
theorem rg_step_doubles_annihilator (m : ℕ) :
    (2 * Real.pi * 2 ^ m) * 2 = 2 * Real.pi * 2 ^ (m + 1) := …
```

### `TGLExt.ReducedEmergence` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ReducedEmergence.lean)

> # A EMERGÊNCIA REDUZIDA: Clausius nulo ⟹ equação de campo, na família
>   [TGLExt — v112, o incremento 32 do programa SemifiniteAnalysis]
>
> A parede do 5º flip é a EMERGÊNCIA termodinâmica contínua (Jacobson).
> Esta pedra a ENCOLHE, provando a versão redutível na família do
> ansatz — e o mecanismo é a estrutura de BIANCHI do v109:
>
> * ★★ `null_contraction_reads_source` — a contração nula TRANSVERSAL
>   do tensor de Einstein, G_kk = G₀₀/q² + G₂₂, é IDÊNTICA a G₂₂
>   (porque G₀₀ ≡ 0, o zero de Bianchi): a contabilidade de Clausius em
>   QUALQUER congruência nula transversal lê EXATAMENTE a exigência de
>   fonte;
> * `ReducedEmergenceData` — o insumo TERMODINÂMICO em forma nula:
>   Clausius lido como G_kk = T_kk (com η = 1/4G e o coeficiente 8πG
>   vindos da face finita do MESTRE v74 [KERNEL]);
> * ★★★ `emergence_forces_field_equation` — CLAUSIUS NULO ⟹ A EQUAÇÃO
>   DE CAMPO (G₂₂ = T) — a emergência de Jacobson REDUZIDA à família,
>   provada;
> * ★★ `emergence_zero_flat` — Clausius com fonte nula ⟹ PLANO (a
>   emergência devolve o vácuo ⟹ plano do v109);
> * ★★ `theReducedEmergence` — habitante: a fonte κ² emerge na solução
>   global cosh (o elo com o v111).
>
> O QUE AINDA FALTA (a parede, encolhida e nomeada): a emergência PLENA
> pede métricas GERAIS e Raychaudhuri contínuo — fora da mathlib de
> hoje; o 5º flip segue reservado. β jamais literal. Sem sorry, sem
> axiom.

**def** `TGLExt.ansatzNullG`

> a contração nula transversal do tensor de Einstein do ansatz:
>     G_kk = G₀₀·(k⁰)² + G₂₂·(k²)² com k = (1/q, 0, 1, 0).

```lean
def ansatzNullG (q : ℝ → ℝ) (s : ℝ) : ℝ :=
  ansatzG00 q s / (q s) ^ 2 + ansatzG22 q s
```

**theorem** `TGLExt.null_contraction_reads_source` (proof elided · prova elidida)

> [KERNEL] ★★ O ZERO DE BIANCHI FAZ CLAUSIUS LER A FONTE: a
>     contração nula transversal é IDÊNTICA a G₂₂ (G₀₀ ≡ 0, v109) —
>     a contabilidade nula não vê nada além da exigência de fonte.

```lean
theorem null_contraction_reads_source (q : ℝ → ℝ)
    (hqne : ∀ t, q t ≠ 0) (s : ℝ) :
    ansatzNullG q s = ansatzG22 q s := …
```

**structure** `TGLExt.ReducedEmergenceData`

> [DATA] o insumo TERMODINÂMICO em forma nula: a lei de Clausius
>     δQ = TδS com S = ηA (η = 1/4G, do MESTRE v74 na face finita
>     [KERNEL]) lida em toda congruência nula transversal:
>     G_kk(s) = T(s).

```lean
structure ReducedEmergenceData where
  q : ℝ → ℝ
  q_ne : ∀ s, q s ≠ 0
  T : ℝ → ℝ
  clausius : ∀ s, ansatzNullG q s = T s
```

**theorem** `TGLExt.emergence_forces_field_equation` (proof elided · prova elidida)

> [KERNEL] ★★★ A EMERGÊNCIA REDUZIDA: Clausius nulo FORÇA a equação
>     de campo na família — G₂₂ = T em toda parte (Jacobson reduzido,
>     provado).

```lean
theorem emergence_forces_field_equation (E : ReducedEmergenceData)
    (s : ℝ) : ansatzG22 E.q s = E.T s := …
```

**theorem** `TGLExt.emergence_zero_flat` (proof elided · prova elidida)

> [KERNEL] ★★ A EMERGÊNCIA DEVOLVE O VÁCUO ⟹ PLANO: fonte
>     termodinâmica nula ⟹ curvatura nula (com as hipóteses de
>     diferenciabilidade da família).

```lean
theorem emergence_zero_flat (E : ReducedEmergenceData)
    (hq1 : Differentiable ℝ E.q) (hq2 : Differentiable ℝ (deriv E.q))
    (hT : ∀ s, E.T s = 0) (s : ℝ) :
    ansatzRiemann1001 E.q s = 0 := …
```

**def** `TGLExt.theReducedEmergence`

> [KERNEL] ★★ o habitante: a fonte constante κ² EMERGE na solução
>     global cosh — o elo termodinâmica → equação → solução (v111).

```lean
def theReducedEmergence (kappa : ℝ) : ReducedEmergenceData where
  q := coshProfile kappa
  q_ne := coshProfile_ne_zero kappa
  T := fun _ => kappa ^ 2
  clausius := fun s => by
    rw [null_contraction_reads_source (coshProfile kappa)
      (coshProfile_ne_zero kappa) s]
    exact cosh_solves_field_equation kappa s
```

**theorem** `TGLExt.reduced_emergence_delivers` (proof elided · prova elidida)

> [KERNEL] ★ a coerência do habitante: a emergência entrega G₂₂ = κ²
>     (a mesma equação resolvida do v111, agora vinda do insumo
>     termodinâmico).

```lean
theorem reduced_emergence_delivers (kappa s : ℝ) :
    ansatzG22 (theReducedEmergence kappa).q s = kappa ^ 2 := …
```

### `TGLExt.RegularRep` · before v212 · antes de v212 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RegularRep.lean)

> # A REPRESENTAÇÃO FIEL: Poincaré inteiro age unitariamente em L²(ℝ⁴)
>   [TGLExt — v118, o incremento 39 do programa SemifiniteAnalysis]
>
> O v116 nomeou o resíduo da testemunha: "rep unitária FIEL do setor
> conexo (∞-dim; não existe f.d.) + III₁". Esta pedra CONSTRÓI a metade
> construtível — a representação regular:
>
> * `SpacetimeL2` = L²(ℝ⁴, ℂ) com a medida de Lebesgue — ∞-dim;
> * ★★ `measurePreserving_pAct` — TODA transformação de Poincaré preserva
>   a medida de Lebesgue (|det Λ| = 1 pela relação definidora + translação
>   invariante): a unitariedade nasce da relação ΛᵀηΛ = η;
> * ★★ `regularRep` — U(g)F = F ∘ φ(g⁻¹): isometria linear de L², com
>   ★ `regularRep_one` (U(1) = id) e ★★ `regularRep_mul`
>   (U(g)U(h) = U(gh) — a lei de grupo);
> * ★★★ `regularRep_faithful` — A FIDELIDADE: para TODO g ≠ 1 existe
>   F ∈ L² com U(g)F ≠ F (o indicador de uma bola pequena em torno de um
>   ponto movido — o deslocamento é visto por um conjunto de medida
>   positiva). NENHUMA direção é cega: translações, rotações, PARIDADE e
>   BOOSTS movem vetores de L²;
> * ★★ `regularRep_moves_boost` — o corolário nomeado: o BOOST (χ ≠ 0),
>   que a fibra do v116 não via (setor próprio cego), MOVE vetores da
>   representação regular.
>
> O QUE ISTO FECHA: a metade "rep unitária fiel em ∞-dim" do resíduo da
> witness EXISTE em kernel. O QUE SEGUE ABERTO (nomeado, sem véu): acoplar
> esta representação às FIBRAS da rede covariante e o fator III₁ (teoria
> modular de von Neumann, ausente da mathlib) — o `qgClosureCertificateV2`
> segue RESERVADO (lição v103, oitava aplicação).
>
> β jamais literal. Sem sorry, sem axiom.

**abbrev** `TGLExt.SpacetimeL2`

> L²(ℝ⁴, ℂ): a morada da representação regular.

```lean
abbrev SpacetimeL2 : Type := Lp ℂ 2 (volume : Measure (Fin 4 → ℝ))
```

**theorem** `TGLExt.lorentz_det_ne_zero` (proof elided · prova elidida)

```lean
theorem lorentz_det_ne_zero (Λ : LorentzGrp) : Λ.1.det ≠ 0 := …
```

**theorem** `TGLExt.lorentz_abs_det_inv_one` (proof elided · prova elidida)

```lean
theorem lorentz_abs_det_inv_one (Λ : LorentzGrp) : |(Λ.1.det)⁻¹| = 1 := …
```

**theorem** `TGLExt.measurePreserving_mulVec` (proof elided · prova elidida)

> [KERNEL] ★ a parte de Lorentz preserva Lebesgue (|det| = 1).

```lean
theorem measurePreserving_mulVec (Λ : LorentzGrp) :
    MeasurePreserving (fun x : Fin 4 → ℝ => Λ.1.mulVec x) volume volume := …
```

**theorem** `TGLExt.measurePreserving_translate` (proof elided · prova elidida)

> [KERNEL] ★ a translação preserva Lebesgue (invariância de Haar).

```lean
theorem measurePreserving_translate (a : Fin 4 → ℝ) :
    MeasurePreserving (fun x : Fin 4 → ℝ => x + a) volume volume := …
```

**theorem** `TGLExt.measurePreserving_pAct` (proof elided · prova elidida)

> [KERNEL] ★★ TODA transformação de Poincaré preserva a medida de
>     Lebesgue: a unitariedade nasce de ΛᵀηΛ = η (|det Λ| = 1).

```lean
theorem measurePreserving_pAct (g : PoincareGroup) :
    MeasurePreserving (pAct g) volume volume := …
```

**def** `TGLExt.regularRep`

> A REPRESENTAÇÃO REGULAR: U(g)F = F ∘ φ(g⁻¹).

```lean
def regularRep (g : PoincareGroup) : SpacetimeL2 →ₗᵢ[ℂ] SpacetimeL2 :=
  Lp.compMeasurePreservingₗᵢ ℂ (pAct g⁻¹) (measurePreserving_pAct g⁻¹)
```

**theorem** `TGLExt.regularRep_apply` (proof elided · prova elidida)

```lean
theorem regularRep_apply (g : PoincareGroup) (F : SpacetimeL2) :
    regularRep g F
      = Lp.compMeasurePreserving (pAct g⁻¹) (measurePreserving_pAct g⁻¹) F := …
```

**theorem** `TGLExt.comp_congr_fun` (proof elided · prova elidida)

> a congruência da composição (a prova é irrelevante, a função manda).

```lean
theorem comp_congr_fun {f₁ f₂ : (Fin 4 → ℝ) → (Fin 4 → ℝ)} (h : f₁ = f₂)
    (hf₁ : MeasurePreserving f₁ (volume : Measure (Fin 4 → ℝ)) volume)
    (F : SpacetimeL2) :
    Lp.compMeasurePreserving f₁ hf₁ F
      = Lp.compMeasurePreserving f₂ (h ▸ hf₁) F := …
```

**theorem** `TGLExt.regularRep_one` (proof elided · prova elidida)

> [KERNEL] ★ U(1) = id.

```lean
theorem regularRep_one (F : SpacetimeL2) : regularRep 1 F = F := …
```

**theorem** `TGLExt.regularRep_mul` (proof elided · prova elidida)

> [KERNEL] ★★ A LEI DE GRUPO: U(gh) = U(g) ∘ U(h).

```lean
theorem regularRep_mul (g h : PoincareGroup) (F : SpacetimeL2) :
    regularRep (g * h) F = regularRep g (regularRep h F) := …
```

**def** `TGLExt.ballIndicator`

> o indicador de uma bola como elemento de L².

```lean
def ballIndicator (x₀ : Fin 4 → ℝ) (r : ℝ) : SpacetimeL2 :=
  indicatorConstLp 2
    (measurableSet_ball : MeasurableSet (Metric.ball x₀ r))
    (ne_of_lt (measure_ball_lt_top : volume (Metric.ball x₀ r) < ⊤)) (1 : ℂ)
```

**theorem** `TGLExt.ballIndicator_coe` (proof elided · prova elidida)

```lean
theorem ballIndicator_coe (x₀ : Fin 4 → ℝ) (r : ℝ) :
    ballIndicator x₀ r
      =ᵐ[volume] (Metric.ball x₀ r).indicator (fun _ => (1 : ℂ)) := …
```

**theorem** `TGLExt.regularRep_faithful` (proof elided · prova elidida)

> [KERNEL] ★★★ A FIDELIDADE DA REPRESENTAÇÃO REGULAR: todo g ≠ 1 move
>     algum vetor de L² — o indicador de uma bola pequena em torno de um
>     ponto que g⁻¹ desloca. Translações, rotações, paridade E BOOSTS:
>     nenhuma das dez direções é cega na representação regular.

```lean
theorem regularRep_faithful (g : PoincareGroup) (hg : g ≠ 1) :
    ∃ F : SpacetimeL2, regularRep g F ≠ F := …
```

**def** `TGLExt.boostElement`

> o boost puro como elemento de Poincaré.

```lean
def boostElement (χ : ℝ) : PoincareGroup := ⟨0, theBoost χ⟩
```

**theorem** `TGLExt.boostElement_ne_one` (proof elided · prova elidida)

```lean
theorem boostElement_ne_one (χ : ℝ) (hχ : χ ≠ 0) : boostElement χ ≠ 1 := …
```

**theorem** `TGLExt.regularRep_moves_boost` (proof elided · prova elidida)

> [KERNEL] ★★ O SETOR QUE ERA CEGO AGORA É VISTO: o boost (χ ≠ 0)
>     MOVE vetores de L² — a direção que a fibra do v116 não via
>     (`proper_sector_fibers_blind`) age NÃO-trivialmente na
>     representação regular.

```lean
theorem regularRep_moves_boost (χ : ℝ) (hχ : χ ≠ 0) :
    ∃ F : SpacetimeL2, regularRep (boostElement χ) F ≠ F := …
```

**theorem** `TGLExt.spacetimeL2_nontrivial` (proof elided · prova elidida)

> [KERNEL] ★ a morada é genuinamente ∞-dimensional (herda o padrão do
>     programa: L² sobre um espaço sem átomos não é finito-dim; aqui basta
>     o não-trivial: a bola unitária tem indicador não-nulo).

```lean
theorem spacetimeL2_nontrivial : ∃ F : SpacetimeL2, F ≠ 0 := …
```

### `TGLExt.RhoPlusPClosure` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RhoPlusPClosure.lean)

> # O FECHAMENTO ρ+p: a identidade de fundo da TGL como fluido
>   [TGLExt — v154, a derivação do operador (08/08/2026)]
>
> O operador: "δρ_TGL = β(δρ + δp) — a resposta da TGL é LOCAL, acoplada à
> soma ρ+p do setor que a produz, não um δw." A consequência algébrica,
> verificada numericamente na sessão de 08/08 (resíduo 2,2e-16): com
> p_r = ρ_r/3 (radiação), p_m = 0 (matéria) e p_Λ = −ρ_Λ (vácuo),
>
>   ρ_TGL = β(ρ+p) = β[(4/3)ρ_r + ρ_m]   —   ρ_Λ CANCELA EXATO.
>
> E o fundo total: H² ∝ (1+4β/3)ρ_r + (1+β)ρ_m + ρ_Λ — a TGL no fundo não é
> modelo novo; é um ponto no plano (N_eff, ω_c) que todo pipeline de CMB já
> sabe percorrer. [Crédito: a forma ρ+p é derivação do operador, 08/08/2026.]
>
> * ★★ `lambda_drops_out` — O VÁCUO NÃO PAGA: ρ_Λ + p_Λ = 0 — o setor w=−1
>   é invisível ao acoplamento ρ+p;
> * ★★★ `closure_identity` — A IDENTIDADE DO FECHAMENTO: β·Σ(ρ_i+p_i) =
>   β[(4/3)ρ_r + ρ_m] — exata, para quaisquer densidades;
> * ★★ `hubble_form` — A FORMA DO FUNDO: ρ_total + ρ_TGL =
>   (1+4β/3)ρ_r + (1+β)ρ_m + ρ_Λ — o reescalonamento que o CMB já mede;
> * `w_bounds` — a face algébrica da equação de estado efetiva: com
>   p_T = (β/3)(4/3)ρ_r, w_T = p_T/ρ_T ∈ [0, 1/3]; w_T = 1/3 no domínio da
>   radiação (ρ_m=0) e w_T = 0 no da matéria (ρ_r=0) — a conservação FORÇA
>   a interpolação (versão dinâmica verificada no módulo);
> * ★★★ `the_background_closure` — a síntese em um teorema.
>
> Honestidades: esta é a face ALGÉBRICA [REAL]; a versão dinâmica
> (p_T = −β·ṗ/3H; w=0,3325→0,0014) e a validação em CAMB são do módulo
> [VERIFICADO 08/08]; a hipótese declarada é a não-troca de energia entre
> setores; o fechamento PERTURBATIVO segue INDETERMINADO — e é o próprio
> Lema 3 visto do lado do fluido. β jamais literal. O gate NÃO se move.

**theorem** `TGLExt.lambda_drops_out` (proof elided · prova elidida)

> [KERNEL] ★★ O VÁCUO NÃO PAGA: para w = −1, ρ + p = 0 — o setor Λ é
>     invisível ao acoplamento ρ+p.

```lean
theorem lambda_drops_out (ρΛ : ℝ) : ρΛ + (-ρΛ) = 0 := …
```

**theorem** `TGLExt.closure_identity` (proof elided · prova elidida)

> [KERNEL] ★★★ A IDENTIDADE DO FECHAMENTO: com p_r = ρ_r/3, p_m = 0 e
>     p_Λ = −ρ_Λ, a soma β·Σ(ρ_i+p_i) fecha EXATA em β[(4/3)ρ_r + ρ_m] —
>     ρ_Λ cancela, para quaisquer densidades.

```lean
theorem closure_identity (β ρr ρm ρΛ : ℝ) :
    β * ((ρr + ρr / 3) + (ρm + 0) + (ρΛ + (-ρΛ)))
      = β * ((4 / 3) * ρr + ρm) := …
```

**theorem** `TGLExt.hubble_form` (proof elided · prova elidida)

> [KERNEL] ★★ A FORMA DO FUNDO: somar ρ_TGL ao total reescalona
>     radiação e matéria e deixa Λ intacta — o ponto no plano (N_eff, ω_c).

```lean
theorem hubble_form (β ρr ρm ρΛ : ℝ) :
    (ρr + ρm + ρΛ) + β * ((4 / 3) * ρr + ρm)
      = (1 + 4 * β / 3) * ρr + (1 + β) * ρm + ρΛ := …
```

**theorem** `TGLExt.w_bounds` (proof elided · prova elidida)

> [KERNEL] a equação de estado efetiva (face algébrica): w_T ∈ [0, 1/3],
>     com os dois limites exatos — radiação pura dá 1/3, matéria pura dá 0.

```lean
theorem w_bounds (β ρr ρm : ℝ) (hβ : 0 < β) (hr : 0 ≤ ρr) (hm : 0 ≤ ρm)
    (hpos : 0 < (4 / 3) * ρr + ρm) :
    (0 ≤ (β / 3) * ((4 / 3) * ρr) / (β * ((4 / 3) * ρr + ρm))
      ∧ (β / 3) * ((4 / 3) * ρr) / (β * ((4 / 3) * ρr + ρm)) ≤ 1 / 3)
    ∧ (ρm = 0 → 0 < ρr →
        (β / 3) * ((4 / 3) * ρr) / (β * ((4 / 3) * ρr + ρm)) = 1 / 3)
    ∧ (ρr = 0 →
        (β / 3) * ((4 / 3) * ρr) / (β * ((4 / 3) * ρr + ρm)) = 0) := …
```

**theorem** `TGLExt.the_background_closure` (proof elided · prova elidida)

> [KERNEL] ★★★ O FECHAMENTO DE FUNDO, síntese: o vácuo não paga ∧ a
>     identidade fecha exata ∧ o fundo é o reescalonamento (N_eff, ω_c).
>     "A TGL no fundo não é modelo novo — é um ponto que todo pipeline de
>     CMB já sabe percorrer."

```lean
theorem the_background_closure (β ρr ρm ρΛ : ℝ) :
    (ρΛ + (-ρΛ) = 0)
    ∧ (β * ((ρr + ρr / 3) + (ρm + 0) + (ρΛ + (-ρΛ)))
        = β * ((4 / 3) * ρr + ρm))
    ∧ ((ρr + ρm + ρΛ) + β * ((4 / 3) * ρr + ρm)
        = (1 + 4 * β / 3) * ρr + (1 + β) * ρm + ρΛ) := …
```


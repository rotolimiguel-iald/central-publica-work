<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 1 of 138 · parte 1 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: — · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_002.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGL` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL.lean)

### `TGL.AreaScale` · before v212 · antes de v212 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/AreaScale.lean)

> # Escala de area e equivalencia Planck--Newton   [KERNEL/UNCONDITIONAL, dadas as variaveis]
>
> `A(P) = kappa_A * tau(P)`. Com `S = 1/2`, `tau(P_F) = 1`:
>   `eta = S / kappa_A = 1/(2 kappa_A)`,  `2 pi / eta = 4 pi kappa_A`.
> Equivalencia: `2 pi / eta = 8 pi G  ↔  kappa_A = 2 G`  (para `G, kappa_A > 0`).
>
> ISTO NAO AFIRMA QUE `G` FOI DERIVADO. `G` e' entrada fisica medida; a igualdade
> e' uma equivalencia (calibracao) relativa a `G`.

**theorem** `TGL.AreaScale.eta_eq_one_over_two_kappa` (proof elided · prova elidida)

> Com `S = 1/2`: `eta = S / kappa = (1/2)/kappa = 1/(2 kappa)`.

```lean
theorem eta_eq_one_over_two_kappa (kappa : ℝ) :
    (1 / 2) / kappa = 1 / (2 * kappa) := …
```

**theorem** `TGL.AreaScale.newtonPlanck_equivalence` (proof elided · prova elidida)

> Equivalencia de Newton--Planck: `2 pi / (1/(2 kappa)) = 8 pi G  ↔  kappa = 2 G`.

```lean
theorem newtonPlanck_equivalence (kappa G : ℝ) (hk : 0 < kappa) (hG : 0 < G) :
    2 * Real.pi / (1 / (2 * kappa)) = 8 * Real.pi * G ↔ kappa = 2 * G := …
```

**theorem** `TGL.AreaScale.face_area_eq_G` (proof elided · prova elidida)

> Area por face: sob `kappa = 2G`, `A_face = kappa/2 = G`.

```lean
theorem face_area_eq_G (kappa G : ℝ) (h : kappa = 2 * G) : kappa / 2 = G := …
```

**theorem** `TGL.AreaScale.halfNat_over_two_faces_eq_quarter` (proof elided · prova elidida)

> Sob `kappa = 2G`: `eta = (1/2)/(2G) = 1/(4G)`.

```lean
theorem halfNat_over_two_faces_eq_quarter (G : ℝ) :
    (1 / 2) / (2 * G) = 1 / (4 * G) := …
```

### `TGL.Audit` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/Audit.lean)

The audit list of the kernel (`#print axioms` for every named declaration): not statements; read it raw. · A lista da auditoria do kernel; leia pelo raw.

> # Auditoria por kernel
>
> `#check` dos teoremas, `#print axioms` (deve reportar apenas `propext` /
> `Classical.choice` / `Quot.sound`; jamais `sorryAx`, `Lean.trustCompiler` ou
> axiomas customizados `TGL.*`), e as sentinelas de saida.

### `TGL.Basic` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/Basic.lean)

> # TGL kernel formalization -- root module (v22)
>
> Este arquivo apenas ancora o namespace `TGL`. Cada modulo de conteudo importa
> `Mathlib` e abre seu proprio subnamespace.
>
> Disciplina (v22): nenhum axioma customizado, nenhum `sorry`, nenhum `admit`,
> nenhum `native_decide`, nenhum `unsafe`. As hipoteses do teorema continuo
> aparecem como CAMPOS de uma estrutura (`ContinuousCornerWitness`,
> `TGLSpecificAQFTWitness`), nunca como axiomas globais.
>
> Niveis de estatuto:
>   [KERNEL/UNCONDITIONAL]           HalfNat, AreaScale, FiniteThreeLocks
>   [KERNEL/CONDITIONAL ON WITNESS]  ContinuousCornerAbstract, SpecificAQFTWitness
>   [KNOWN/EXTERNAL]                 BW, Reeh-Schlieder, classificacao III_1 (nao formalizados aqui)
>   [HABITADO v135]                  instancia de TGLSpecificAQFTWitness (theSpecificAQFTWitness;
>                                    honestidade declarada: U trivial; rep FIEL + cond. espectral seguem nomeadas)

### `TGL.ContinuousCornerAbstract` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/ContinuousCornerAbstract.lean)

> # Canto continuo abstrato   [KERNEL/CONDITIONAL ON EXPLICIT WITNESS]
>
> NAO se implementa Tomita--Takesaki aqui. Define-se uma INTERFACE minima como uma
> `structure` cujos campos sao as hipoteses (nenhum axioma global). Os teoremas sao
> incondicionais como LOGICA: para toda testemunha que satisfaz os campos, a
> conclusao segue. Mas NAO provam que a testemunha existe.

**structure** `TGL.ContinuousCorner.ContinuousCornerWitness`

> Testemunha abstrata do canto continuo: core (anel com estrela), traco em
>     `ℝ≥0∞`, projetor `P` auto-adjunto idempotente partido em duas faces
>     ortogonais de traco igual, com `trace P` positivo e finito.
>     As HIPOTESES sao CAMPOS -- nunca axiomas globais.

```lean
structure ContinuousCornerWitness where
  Core : Type
  [instRing : Ring Core]
  [instStar : StarRing Core]
  P : Core
  Pplus : Core
  Pminus : Core
  trace : Core → ENNReal
  P_selfAdjoint : star P = P
  P_idempotent : P * P = P
  Pplus_selfAdjoint : star Pplus = Pplus
  Pplus_idempotent : Pplus * Pplus = Pplus
  Pminus_selfAdjoint : star Pminus = Pminus
  Pminus_idempotent : Pminus * Pminus = Pminus
  split : Pplus + Pminus = P
  orthogonal : Pplus * Pminus = 0
  trace_additive_on_split : trace P = trace Pplus + trace Pminus
  trace_P_pos : 0 < trace P
  trace_P_finite : trace P < ⊤
  equal_face_trace : trace Pplus = trace Pminus
```

**def** `TGL.ContinuousCorner.ContinuousCornerWitness.normalizedTrace`

> Traco normalizado: `trace X / trace P`.

```lean
noncomputable def normalizedTrace (X : W.Core) : ENNReal := W.trace X / W.trace W.P
```

**theorem** `TGL.ContinuousCorner.ContinuousCornerWitness.normalizedTrace_P_eq_one` (proof elided · prova elidida)

> `normalizedTrace(P) = 1` (traco de `P` sobre traco de `P`, positivo e finito).

```lean
theorem normalizedTrace_P_eq_one : W.normalizedTrace W.P = 1 := …
```

**theorem** `TGL.ContinuousCorner.ContinuousCornerWitness.enn_self_div_two_self` (proof elided · prova elidida)

> Fato auxiliar em `ℝ≥0∞`: `a/(2a) = 1/2` para `a ≠ 0`, `a ≠ ⊤`.

```lean
private theorem enn_self_div_two_self (a : ENNReal) (ha0 : a ≠ 0) (hat : a ≠ ⊤) :
    a / (2 * a) = 1 / 2 := …
```

**theorem** `TGL.ContinuousCorner.ContinuousCornerWitness.equalFaces_normalizedTrace_half` (proof elided · prova elidida)

> As duas faces conjugadas tem traco normalizado `1/2`.

```lean
theorem equalFaces_normalizedTrace_half :
    W.normalizedTrace W.Pplus = 1 / 2 ∧ W.normalizedTrace W.Pminus = 1 / 2 := …
```

### `TGL.CoreSupport` · before v212 · antes de v212 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/CoreSupport.lean)

> # O fechamento por separacao de tipos   [KERNEL]   (v32 -- derivacao do operador, auditada)
>
> O ultimo erro era usar `P_F` para DOIS objetos: o SUPORTE que vive no core
> (`q_F ∈ C_W`, desce, e' a unidade do canto) e o ESPELHO que vive na construcao
> basica (`e_Nome ∈ ⟨R_F, e⟩`, NAO desce -- `jones_selector_not_descended` ja' o
> provava). Ligados por transporte: `E₁(e_Nome) = β·q_F`.
>
> O representante MINIMO da classe de kernel dos Three Locks e':
>
>     H₃L^min = 1 − q_F      [q_F·H = 0 ; q_F e' a projecao MAXIMA que anula H]
>
> Kernel-checked aqui:
>   - a algebra do representante minimo (aniquilacao + maximalidade + auto-adjunto);
>   - **`threeLocksFromSupport`**: DADO um suporte (projecao de traco 1 com faces de
>     meio-traco), os Three Locks sao HABITAVEIS -- um CONSTRUTOR de termo. O gap do
>     habitante pleno fica TIPADO como exatamente quatro entradas [KNOWN-COMPOSED]:
>     testemunha-base W + dados modulares D + core C + suporte q_F (BW; Takesaki;
>     II∞ hiperfinito difuso; indice de Jones ≥ 4 -- teoremas publicados, NAO
>     formalizados na mathlib);
>   - `realizationFromSupport`: o empacotamento ate' TGLModularRealization;
>   - o PRINCIPIO DE GAUGE DO NOME [DEF/AX, do operador]: Nome-equivalencia de
>     torres = mesmo indice e mesmo peso de Markov; os invariantes (peso, indice,
>     defeito de transporte) sao funcoes de classe [KERNEL]. O fisico e' a CLASSE;
>     o representante e' gauge.
>
> Estatutos (fora do fechamento interno, cada um com nome):
>   formalizacao Lean dos teoremas externos = certificacao formal [OPEN];
>   escolha fisica localizada/covariante do representante = realizacao fisica
>   [GAUGE, nao-matematico]; validacao experimental [INPUT futuro]; levantamento
>   ao espaco-tempo curvo = extensao geometrica [OPEN].
>   `full_TGL_witness_constructed` PERMANECE false ate' existir termo Lean pleno.

**theorem** `TGL.CoreSupport.support_annihilates` (proof elided · prova elidida)

> [KERNEL] O suporte aniquila o representante minimo: `q·(1−q) = 0`.

```lean
theorem support_annihilates (q : A) (hq2 : q * q = q) : q * (1 - q) = 0 := …
```

**theorem** `TGL.CoreSupport.hmin_selfadjoint` (proof elided · prova elidida)

> [KERNEL] O representante minimo e' auto-adjunto.

```lean
theorem hmin_selfadjoint (q : A) (hqs : star q = q) : star (1 - q : A) = 1 - q := …
```

**theorem** `TGL.CoreSupport.support_maximal` (proof elided · prova elidida)

> [KERNEL] MAXIMALIDADE: toda projecao que anula `1−q` esta' sob `q`
>     (`r·(1−q)=0 ⟹ r·q = r`) -- `q` E' a projecao espectral do zero, na forma
>     enunciavel.

```lean
theorem support_maximal (q r : A) (hr : r * (1 - q) = 0) : r * q = r := …
```

**def** `TGL.CoreSupport.threeLocksFromSupport`

> [KERNEL — v32, o CONSTRUTOR do fechamento] Dado o core (DADOS) e um SUPORTE
>     `q_F` (projecao nao-nula de traco 1, partida em duas faces ortogonais de
>     traco igual), os Three Locks sao HABITAVEIS com o representante minimo
>     `H₃L = 1 − q_F`. As hipoteses sao exatamente o que os teoremas EXTERNOS
>     [KNOWN: BW + Takesaki + II∞ difuso] fornecem -- o gap esta' TIPADO.

```lean
noncomputable def threeLocksFromSupport {W : TGLSpecificAQFTWitness}
    {D : WedgeModularData W} (C : ContinuousCoreData W D)
    (q qp qm : C.Core)
    (hq2 : q * q = q) (hqs : star q = q) (hqne : q ≠ 0)
    (htr1 : C.canonicalTrace q = 1)
    (hp2 : qp * qp = qp) (hps : star qp = qp)
    (hm2 : qm * qm = qm) (hms : star qm = qm)
    (hsum : qp + qm = q) (horto : qp * qm = 0)
    (htradd : C.canonicalTrace q = C.canonicalTrace qp + C.canonicalTrace qm)
    (htreq : C.canonicalTrace qp = C.canonicalTrace qm) :
    ThreeLocksCoreData W D C where …
```

**def** `TGL.CoreSupport.realizationFromSupport`

> [KERNEL] O empacotamento: com dimensao infinita + camadas + suporte, a
>     REALIZACAO MODULAR e' habitavel. O habitante pleno reduz-se a QUATRO
>     entradas [KNOWN-COMPOSED]: W, D, C, q_F.

```lean
noncomputable def realizationFromSupport {W : TGLSpecificAQFTWitness}
    (hinf : ¬ FiniteDimensional ℂ W.H)
    (D : WedgeModularData W) (C : ContinuousCoreData W D)
    (q qp qm : C.Core)
    (hq2 : q * q = q) (hqs : star q = q) (hqne : q ≠ 0)
    (htr1 : C.canonicalTrace q = 1)
    (hp2 : qp * qp = qp) (hps : star qp = qp)
    (hm2 : qm * qm = qm) (hms : star qm = qm)
    (hsum : qp + qm = q) (horto : qp * qm = 0)
    (htradd : C.canonicalTrace q = C.canonicalTrace qp + C.canonicalTrace qm)
    (htreq : C.canonicalTrace qp = C.canonicalTrace qm) :
    TGLModularRealization W where
  infiniteHilbert := hinf
  modular := D
  core := C
  threeLocks := threeLocksFromSupport C q qp qm hq2 hqs hqne htr1
    hp2 hps hm2 hms hsum horto htradd htreq
```

**def** `TGL.CoreSupport.nameGaugeEquiv`

> [DEF/AX] Nome-equivalencia: mesmo peso de Markov e mesmo indice.
>     O objeto fisico e' a CLASSE; o representante e' gauge.

```lean
def nameGaugeEquiv (T1 T2 : JonesTowerData N M Ext) : Prop :=
  T1.markovWeight = T2.markovWeight ∧ T1.indexVal = T2.indexVal
```

**theorem** `TGL.CoreSupport.nameGaugeEquiv_refl` (proof elided · prova elidida)

```lean
theorem nameGaugeEquiv_refl (T : JonesTowerData N M Ext) : nameGaugeEquiv T T := …
```

**theorem** `TGL.CoreSupport.nameGaugeEquiv_symm` (proof elided · prova elidida)

```lean
theorem nameGaugeEquiv_symm {T1 T2 : JonesTowerData N M Ext}
    (h : nameGaugeEquiv T1 T2) : nameGaugeEquiv T2 T1 := …
```

**theorem** `TGL.CoreSupport.nameGaugeEquiv_trans` (proof elided · prova elidida)

```lean
theorem nameGaugeEquiv_trans {T1 T2 T3 : JonesTowerData N M Ext}
    (h12 : nameGaugeEquiv T1 T2) (h23 : nameGaugeEquiv T2 T3) :
    nameGaugeEquiv T1 T3 := …
```

**theorem** `TGL.CoreSupport.transport_defect_gauge_invariant` (proof elided · prova elidida)

> [KERNEL] O DEFEITO DE TRANSPORTE e' invariante de gauge do Nome: torres
>     Nome-equivalentes tem o mesmo defeito `β(1−β)·1`. O contraste e' fisico;
>     o representante nao e'.

```lean
theorem transport_defect_gauge_invariant {T1 T2 : JonesTowerData N M Ext}
    (h : nameGaugeEquiv T1 T2) :
    transportDefect T1.upper T1.eJones = transportDefect T2.upper T2.eJones := …
```

### `TGL.FiniteThreeLocks` · before v212 · antes de v212 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/FiniteThreeLocks.lean)

> # Canto finito dos Three Locks   [KERNEL/UNCONDITIONAL, DIMENSAO FINITA]
>
> `H3L = Dc* Dc + Db* Db + Dz* Dz` em `EuclideanSpace ℂ (Fin n)`.
> Provado: auto-adjunto; forma quadratica `= ‖Dc x‖²+‖Db x‖²+‖Dz x‖²`; positivo
> semidefinido; `ker H3L = ker Dc ⊓ ker Db ⊓ ker Dz`. Traco normalizado do canto e
> das faces como razao de dimensoes (`tau_F(P_F)=1`, faces `=1/2`).
>
> ESTE E' UM TEOREMA FINITO-DIMENSIONAL. NAO E' UMA PROVA DE FATOR TIPO III_1.
>
> NOTA: o projetor ortogonal explicito `P_F` entra num segundo passo (a API de
> projecao ortogonal foi renomeada nesta mathlib; ver `TGL/Probe.lean`). O nucleo
> do teorema -- PSD e `ker = interseccao` -- nao depende dele.

**def** `TGL.FiniteThreeLocks.H3L`

> O operador dos Three Locks: soma de tres `D_i^* D_i`.

```lean
noncomputable def H3L : EuclideanSpace ℂ (Fin n) →ₗ[ℂ] EuclideanSpace ℂ (Fin n) :=
  LinearMap.adjoint Dc ∘ₗ Dc + LinearMap.adjoint Db ∘ₗ Db + LinearMap.adjoint Dz ∘ₗ Dz
```

**theorem** `TGL.FiniteThreeLocks.isSelfAdjoint_adjoint_comp_self` (proof elided · prova elidida)

> Cada `D^* D` e' auto-adjunto.

```lean
theorem isSelfAdjoint_adjoint_comp_self
    (D : EuclideanSpace ℂ (Fin n) →ₗ[ℂ] EuclideanSpace ℂ (Fin n)) :
    IsSelfAdjoint (LinearMap.adjoint D ∘ₗ D) := …
```

**theorem** `TGL.FiniteThreeLocks.H3L_isSelfAdjoint` (proof elided · prova elidida)

> `H3L` e' auto-adjunto.

```lean
theorem H3L_isSelfAdjoint : IsSelfAdjoint (H3L Dc Db Dz) := …
```

**theorem** `TGL.FiniteThreeLocks.H3L_quadratic_form` (proof elided · prova elidida)

> Forma quadratica: `⟪x, H3L x⟫ = ‖Dc x‖² + ‖Db x‖² + ‖Dz x‖²`.

```lean
theorem H3L_quadratic_form (x : EuclideanSpace ℂ (Fin n)) :
    RCLike.re (inner ℂ x (H3L Dc Db Dz x))
      = ‖Dc x‖ ^ 2 + ‖Db x‖ ^ 2 + ‖Dz x‖ ^ 2 := …
```

**theorem** `TGL.FiniteThreeLocks.H3L_posSemidefinite` (proof elided · prova elidida)

> `H3L` e' positivo semidefinido: `Re ⟪x, H3L x⟫ ≥ 0`.

```lean
theorem H3L_posSemidefinite (x : EuclideanSpace ℂ (Fin n)) :
    0 ≤ RCLike.re (inner ℂ x (H3L Dc Db Dz x)) := …
```

**theorem** `TGL.FiniteThreeLocks.mem_ker_H3L_iff` (proof elided · prova elidida)

> `x ∈ ker H3L ↔ Dc x = 0 ∧ Db x = 0 ∧ Dz x = 0`.

```lean
theorem mem_ker_H3L_iff (x : EuclideanSpace ℂ (Fin n)) :
    x ∈ LinearMap.ker (H3L Dc Db Dz) ↔ Dc x = 0 ∧ Db x = 0 ∧ Dz x = 0 := …
```

**theorem** `TGL.FiniteThreeLocks.ker_H3L_eq_threeLocks` (proof elided · prova elidida)

> `ker H3L = ker Dc ⊓ ker Db ⊓ ker Dz` (a interseccao dos Three Locks).

```lean
theorem ker_H3L_eq_threeLocks :
    LinearMap.ker (H3L Dc Db Dz)
      = LinearMap.ker Dc ⊓ LinearMap.ker Db ⊓ LinearMap.ker Dz := …
```

**def** `TGL.FiniteThreeLocks.PF`

> Projetor ortogonal sobre `ker H3L` -- o canto dos Three Locks.
>     (`Submodule.starProjection` e' a projecao ortogonal como endomorfismo.)

```lean
noncomputable def PF : EuclideanSpace ℂ (Fin n) →L[ℂ] EuclideanSpace ℂ (Fin n) :=
  (LinearMap.ker (H3L Dc Db Dz)).starProjection
```

**theorem** `TGL.FiniteThreeLocks.PF_isProjection` (proof elided · prova elidida)

> `P_F` e' idempotente: `P_F ∘ P_F = P_F`.

```lean
theorem PF_isProjection : IsIdempotentElem (PF Dc Db Dz) := …
```

**theorem** `TGL.FiniteThreeLocks.PF_apply_mem` (proof elided · prova elidida)

> A imagem de `P_F` esta no canto: `P_F x ∈ ker H3L`.

```lean
theorem PF_apply_mem (x : EuclideanSpace ℂ (Fin n)) :
    PF Dc Db Dz x ∈ LinearMap.ker (H3L Dc Db Dz) := …
```

**theorem** `TGL.FiniteThreeLocks.PF_isSelfAdjoint` (proof elided · prova elidida)

> `P_F` e' auto-adjunto: `⟪P_F u, v⟫ = ⟪u, P_F v⟫`.

```lean
theorem PF_isSelfAdjoint (u v : EuclideanSpace ℂ (Fin n)) :
    inner ℂ (PF Dc Db Dz u) v = inner ℂ u (PF Dc Db Dz v) := …
```

**theorem** `TGL.FiniteThreeLocks.PF_eq_self_iff` (proof elided · prova elidida)

> `P_F` fixa exatamente o canto: `P_F v = v ↔ v ∈ ker H3L`.

```lean
theorem PF_eq_self_iff (v : EuclideanSpace ℂ (Fin n)) :
    PF Dc Db Dz v = v ↔ v ∈ LinearMap.ker (H3L Dc Db Dz) := …
```

**def** `TGL.FiniteThreeLocks.cornerDim`

> Dimensao do canto (nucleo de `H3L`).

```lean
noncomputable def cornerDim : ℕ := Module.finrank ℂ (LinearMap.ker (H3L Dc Db Dz))
```

**theorem** `TGL.FiniteThreeLocks.normalizedCornerTrace_PF` (proof elided · prova elidida)

> `tau_F(P_F) = 1`: `Tr_F(P_F) = dim F`, logo `dim F / dim F = 1` (canto nao-trivial).

```lean
theorem normalizedCornerTrace_PF (h : 0 < cornerDim Dc Db Dz) :
    (cornerDim Dc Db Dz : ℝ) / (cornerDim Dc Db Dz : ℝ) = 1 := …
```

**theorem** `TGL.FiniteThreeLocks.equalConjugateFaces_halfTrace` (proof elided · prova elidida)

> Faces conjugadas iguais tem traco normalizado `1/2`.

```lean
theorem equalConjugateFaces_halfTrace
    (dplus dminus : ℕ)
    (hsplit : dplus + dminus = cornerDim Dc Db Dz)
    (heq : dplus = dminus) (hpos : 0 < cornerDim Dc Db Dz) :
    (dplus : ℝ) / (cornerDim Dc Db Dz : ℝ) = 1 / 2 := …
```

### `TGL.GravitonShadow` · before v212 · antes de v212 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/GravitonShadow.lean)

> # A sombra finita do graviton   [KERNEL]   (v29 -- bloco solo do codificador)
>
> A identificacao interna do operador ("o graviton e' o par dependente: a ligacao
> psionica carregando a prova de que e' o graviton") ganha sua SOMBRA FINITA
> kernel-checked: no qubit duplo `ℂ²⊗ℂ²` (indexado por `Fin 2 × Fin 2`), o
> projetor de BELL `P_G` (o estado de troca de paridades opostas) satisfaz,
> por prova de kernel:
>
>   P_G² = P_G ; P_G* = P_G ; Tr(P_G) = 1            [o projetor-testemunha]
>   ptr(P_G) = ½·1                                    [reducao = I/2]
>   CCI := 1 − Tr(ptr(P_G)²) = ½                      [a MEIA-NAT de emaranhamento]
>   P_G = unidade do proprio canto P_G·M·P_G          [I_F = P_G]
>
> E o CONTROLE que a correcao do operador exigiu: o estado PRODUTO (nao ligado)
> tem `CCI = 0` -- o produto simples nao liga; so' o estado de troca da' a
> Meia-Nat. A distincao Bell-vs-produto e' TEOREMA, nao frase.
>
> Estatutos: a sombra e' [KERNEL] em dimensao finita; a identificacao com o
> graviton FISICO e' [ONTO/CONJ]; o termo no core AQFT (P_G = P_F = e_Nome no
> continuo) segue [OPEN] -- e' exatamente o alvo modelo-especifico do v27.
> SEGUNDO habitante construido do programa (apos a torre da Meia-Nat, v28).

**def** `TGL.GravitonShadow.ptr`

> Traco parcial sobre o segundo fator: `ptr(X) i j = Σ_k X (i,k) (j,k)`.

```lean
noncomputable def ptr (X : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) :
    Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.of fun i j => ∑ k : Fin 2, X (i, k) (j, k)
```

**def** `TGL.GravitonShadow.bellProjector`

> O projetor de BELL: `|G⟩⟨G|` com `|G⟩ = (e₀₀ + e₁₁)/√2` -- entradas
>     RACIONAIS `½` nos pares diagonais (sem raizes: o projetor E' o estado,
>     operacionalmente).

```lean
noncomputable def bellProjector : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  Matrix.of fun p q => if p.1 = p.2 ∧ q.1 = q.2 then (2⁻¹ : ℂ) else 0
```

**def** `TGL.GravitonShadow.productProjector`

> O projetor do estado PRODUTO `|e₀⊗e₀⟩⟨e₀⊗e₀|` (o controle nao-ligado).

```lean
noncomputable def productProjector : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ :=
  Matrix.of fun p q => if p = (0, 0) ∧ q = (0, 0) then (1 : ℂ) else 0
```

**def** `TGL.GravitonShadow.e00`

> `|e₀⟩⟨e₀|` em `M₂` (a reducao do produto).

```lean
noncomputable def e00 : Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.of fun i j => if i = 0 ∧ j = 0 then (1 : ℂ) else 0
```

**theorem** `TGL.GravitonShadow.bell_idem` (proof elided · prova elidida)

> [KERNEL] O projetor de Bell e' idempotente.

```lean
theorem bell_idem : bellProjector * bellProjector = bellProjector := …
```

**theorem** `TGL.GravitonShadow.bell_star` (proof elided · prova elidida)

> [KERNEL] O projetor de Bell e' auto-adjunto.

```lean
theorem bell_star : star bellProjector = bellProjector := …
```

**theorem** `TGL.GravitonShadow.bell_trace_one` (proof elided · prova elidida)

> [KERNEL] `Tr(P_G) = 1` — a forma tracial de `ω(I)=1` no canto do graviton.

```lean
theorem bell_trace_one : Matrix.trace bellProjector = 1 := …
```

**theorem** `TGL.GravitonShadow.bell_reduced_half` (proof elided · prova elidida)

> [KERNEL] A reducao do Bell e' `I/2` — maximamente misturada.

```lean
theorem bell_reduced_half : ptr bellProjector = (2⁻¹ : ℂ) • 1 := …
```

**theorem** `TGL.GravitonShadow.bell_cci_half` (proof elided · prova elidida)

> [KERNEL] `CCI(Bell) = 1 − Tr(ρ²) = ½` — a MEIA-NAT de emaranhamento.

```lean
theorem bell_cci_half :
    1 - Matrix.trace (ptr bellProjector * ptr bellProjector) = 2⁻¹ := …
```

**theorem** `TGL.GravitonShadow.bell_corner_unit` (proof elided · prova elidida)

> [KERNEL] `P_G` e' a UNIDADE do proprio canto (`I_F = P_G`): o graviton nao e'
>     a identidade global — e' a identidade do lugar que ele mesmo abre.

```lean
theorem bell_corner_unit (y : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) :
    bellProjector * (bellProjector * y * bellProjector) = bellProjector * y * bellProjector ∧
    (bellProjector * y * bellProjector) * bellProjector = bellProjector * y * bellProjector := …
```

**theorem** `TGL.GravitonShadow.product_reduced_pure` (proof elided · prova elidida)

> [KERNEL — o CONTROLE] A reducao do estado PRODUTO e' pura (`|e₀⟩⟨e₀|`).

```lean
theorem product_reduced_pure : ptr productProjector = e00 := …
```

**theorem** `TGL.GravitonShadow.product_cci_zero` (proof elided · prova elidida)

> [KERNEL — o CONTROLE] `CCI(produto) = 0`: o produto simples NAO liga.
>     So' o estado de troca da' a Meia-Nat — a correcao do operador, agora teorema.

```lean
theorem product_cci_zero :
    1 - Matrix.trace (ptr productProjector * ptr productProjector) = 0 := …
```

**structure** `TGL.GravitonShadow.GravitonShadowWitness`

> A testemunha-sombra do graviton: o conteudo (o projetor de Bell) carregando
>     as provas de que realiza a forma gravitonica finita.

```lean
structure GravitonShadowWitness where
  PG : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ
  idem : PG * PG = PG
  selfadj : star PG = PG
  trace_one : Matrix.trace PG = 1
  reduced_half : ptr PG = (2⁻¹ : ℂ) • 1
  cci_half : 1 - Matrix.trace (ptr PG * ptr PG) = 2⁻¹
```

**def** `TGL.GravitonShadow.canonicalGravitonShadow`

> [KERNEL] O TERMO — o SEGUNDO habitante construido do programa.

```lean
noncomputable def canonicalGravitonShadow : GravitonShadowWitness where
  PG := bellProjector
  idem := bell_idem
  selfadj := bell_star
  trace_one := bell_trace_one
  reduced_half := bell_reduced_half
  cci_half := bell_cci_half
```

**theorem** `TGL.GravitonShadow.canonicalGravitonShadow_exists` (proof elided · prova elidida)

> O corolario existencial — SOMENTE via `⟨termo⟩`.

```lean
theorem canonicalGravitonShadow_exists : Nonempty GravitonShadowWitness := …
```

### `TGL.HalfNat` · before v212 · antes de v212 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/HalfNat.lean)

> # Meia-Nat (Half-Nat) -- ponto fixo auto-conjugado   [KERNEL/UNCONDITIONAL]
>
> A fronteira auto-conjugada `x = 1 - x` forca `x = 1/2`. O passo principal e'
> algebrico (2x = 1), demonstrado por `linarith` -- nao por `norm_num`.

**theorem** `TGL.HalfNat.halfNat_of_selfConjugate` (proof elided · prova elidida)

> A fronteira auto-conjugada `x = 1 - x` tem unico ponto fixo `x = 1/2`.

```lean
theorem halfNat_of_selfConjugate (x : ℝ) (h : x = 1 - x) : x = 1 / 2 := …
```

**theorem** `TGL.HalfNat.selfConjugate_halfNat_unique` (proof elided · prova elidida)

> Caracterizacao: `x = 1 - x ↔ x = 1/2`.

```lean
theorem selfConjugate_halfNat_unique (x : ℝ) : x = 1 - x ↔ x = 1 / 2 := …
```

### `TGL.HalfNatFresnel` · before v212 · antes de v212 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/HalfNatFresnel.lean)

> # Fresnel → Meia-Nat   [KERNEL]
>
> Teorema 1 [KERNEL/UNCONDITIONAL GIVEN LOSSLESS + PARITY]: numa fronteira sem
> perdas (`R + T = 1`) com paridade de faces (`R = T`), os pesos de Fresnel sao
> forcados a `1/2` -- o ponto fixo auto-conjugado na face optica.
>
> Teorema 2 [KERNEL/CONDITIONAL ON TOTAL ACTION NORMALIZATION]: com o peso de face
> `1/2` e a unidade modular total NORMALIZADA a `1` nat, a acao modular da face e'
> `1/2` nat. Isto NAO e' uma derivacao independente da normalizacao
> `totalAction = 1` -- e' a calibracao declarada [NORM].
>
> Controle numerico Shannon (`H(1/2,1/2) = log 2 ≠ 1/2`): mantido como controle
> conceitual REJEITADO da rota entropica; estatuto no um.py:
> `KNOWN_NUMERIC_CONTROL_NOT_KERNEL_PROVED` (nao formalizado aqui).

**theorem** `TGL.HalfNatFresnel.fresnel_selfConjugate_half` (proof elided · prova elidida)

> Fresnel auto-conjugado: sem perdas + paridade ⟹ pesos `1/2`.

```lean
theorem fresnel_selfConjugate_half (R T : ℝ)
    (hlossless : R + T = 1) (hparity : R = T) :
    R = 1 / 2 ∧ T = 1 / 2 := …
```

**theorem** `TGL.HalfNatFresnel.modular_action_halfNat` (proof elided · prova elidida)

> Calibracao da Meia-Nat: peso de face `1/2` sobre acao total normalizada a `1`
>     da' acao de face `1/2` nat. CONDICIONAL a `totalAction = 1` [NORM].

```lean
theorem modular_action_halfNat (faceWeight totalAction : ℝ)
    (hface : faceWeight = 1 / 2) (htotal : totalAction = 1) :
    faceWeight * totalAction = 1 / 2 := …
```

### `TGL.HalfNatJonesTower` · before v212 · antes de v212 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/HalfNatJonesTower.lean)

> # A torre de Jones da Meia-Nat   [KERNEL]   (v28 -- bloco solo do codificador)
>
> O PRIMEIRO HABITANTE construido de uma camada do programa: a torre finita
> `ℂ ⊆ (Fin 2 → ℂ) ⊆ M₂(ℂ)` com espelho `e = (1/2)·[[1,1],[1,1]]`, peso de
> Markov `1/2` e indice `2` -- um TERMO de `JonesTowerData`, campo a campo,
> sem sorry. Com o termo, os teoremas condicionais do v26 DISPARAM sobre ele:
> o espelho Meia-Nat NAO desce (selector_lives_upstairs INSTANCIADO).
>
> A EXPULSAO DO NOME [KERNEL]: no espelho finito do qubit de fronteira, o peso
> transportado e' `(b, 1−b)`; ele e' MARKOV (multiplo escalar da identidade)
> SE E SOMENTE SE `b = 1/2`. A Meia-Nat e' o UNICO peso de Markov finitamente
> realizavel neste espelho; o peso fisico `β ≠ 1/2` expulsa o espelho do Nome
> para o continuo -- coerente com o fato [KNOWN, ledger] de que indices de
> inclusoes multi-matriciais sao algebricos e `1/β` e' empirico (medido).
>
> Honestidade: este habitante valida as CAMADAS por exibicao (nao-vacuidade
> com conteudo real); ele NAO e' a inclusao-β dos Three Locks (peso 1/2 ≠ β;
> indice 2 ≠ 1/β). Os alvos modelo-especificos do v27 permanecem ABERTOS.

**abbrev** `TGL.HalfNatJonesTower.Nc`

```lean
abbrev Nc := ℂ
```

**abbrev** `TGL.HalfNatJonesTower.Md`

```lean
abbrev Md := Fin 2 → ℂ
```

**abbrev** `TGL.HalfNatJonesTower.Ex`

```lean
abbrev Ex := Matrix (Fin 2) (Fin 2) ℂ
```

**def** `TGL.HalfNatJonesTower.constIncl`

> Inclusao constante `ℂ → ℂ²`.

```lean
noncomputable def constIncl : Nc →⋆ₐ[ℂ] Md where
  toFun c := Function.const _ c
  map_one' := rfl
  map_mul' _ _ := rfl
  map_zero' := rfl
  map_add' _ _ := rfl
  commutes' _ := rfl
  map_star' _ := rfl
```

**def** `TGL.HalfNatJonesTower.E0`

> Esperanca inferior `E₀(f) = (f 0 + f 1)/2` (a media das duas faces).

```lean
noncomputable def E0 : Md →ₗ[ℂ] Nc where
  toFun f := (2⁻¹ : ℂ) * (f 0 + f 1)
  map_add' f g := by simp; ring
  map_smul' c f := by simp; ring
```

**def** `TGL.HalfNatJonesTower.lowerCE`

> Camada inferior: `ℂ ⊆ ℂ²` com a esperanca da media.

```lean
noncomputable def lowerCE : ConditionalExpectationData Nc Md where …
```

**def** `TGL.HalfNatJonesTower.diagIncl`

> Inclusao diagonal `ℂ² → M₂`.

```lean
noncomputable def diagIncl : Md →⋆ₐ[ℂ] Ex where
  toFun := Matrix.diagonal
  map_one' := Matrix.diagonal_one
  map_mul' f g := (Matrix.diagonal_mul_diagonal f g).symm
  map_zero' := Matrix.diagonal_zero
  map_add' f g := (Matrix.diagonal_add f g).symm
  commutes' c := by rw [Matrix.algebraMap_eq_diagonal]
  map_star' f := (Matrix.diagonal_conjTranspose f).symm
```

**def** `TGL.HalfNatJonesTower.E1`

> Esperanca superior `E₁(x) = diagonal de x` (compressao ao referencial).

```lean
noncomputable def E1 : Ex →ₗ[ℂ] Md where
  toFun x i := x i i
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
```

**def** `TGL.HalfNatJonesTower.upperCE`

> Camada superior: `ℂ² ⊆ M₂` com a compressao diagonal.

```lean
noncomputable def upperCE : ConditionalExpectationData Md Ex where …
```

**def** `TGL.HalfNatJonesTower.eHalf`

> O ESPELHO da Meia-Nat: `e = (1/2)·[[1,1],[1,1]]` (o vetor uniforme).

```lean
noncomputable def eHalf : Ex := Matrix.of fun _ _ => (2⁻¹ : ℂ)
```

**theorem** `TGL.HalfNatJonesTower.eHalf_idem` (proof elided · prova elidida)

```lean
theorem eHalf_idem : eHalf * eHalf = eHalf := …
```

**theorem** `TGL.HalfNatJonesTower.eHalf_star` (proof elided · prova elidida)

```lean
theorem eHalf_star : star eHalf = eHalf := …
```

**theorem** `TGL.HalfNatJonesTower.eHalf_jones` (proof elided · prova elidida)

> A relacao de Jones: `e · diag(f) · e = ι(ι₀(E₀ f)) · e`.

```lean
theorem eHalf_jones (f : Md) :
    eHalf * diagIncl f * eHalf = diagIncl (constIncl (E0 f)) * eHalf := …
```

**theorem** `TGL.HalfNatJonesTower.eHalf_weight` (proof elided · prova elidida)

> O peso de Markov do espelho: `E₁(e) = (1/2)·1` — a MEIA-NAT.

```lean
theorem eHalf_weight : upperCE.E eHalf = ((1 / 2 : ℝ) : ℂ) • (1 : Md) := …
```

**def** `TGL.HalfNatJonesTower.halfNatJonesTower`

> **O PRIMEIRO HABITANTE**: a torre de Jones da Meia-Nat, termo construido
>     campo a campo. Peso `1/2`, indice `2`.

```lean
noncomputable def halfNatJonesTower : JonesTowerData Nc Md Ex where
  lower := lowerCE
  upper := upperCE
  eJones := eHalf
  eJones_idem := eHalf_idem
  eJones_star := eHalf_star
  jones_relation := eHalf_jones
  markovWeight := 1 / 2
  markovWeight_pos := by norm_num
  markovWeight_lt_one := by norm_num
  dual_expectation_jones := eHalf_weight
  indexVal := 2
  index_eq_inverse_weight := by norm_num
```

**theorem** `TGL.HalfNatJonesTower.halfNatJonesTower_exists` (proof elided · prova elidida)

> O corolario existencial — SOMENTE via `⟨termo⟩`.

```lean
theorem halfNatJonesTower_exists :
    Nonempty (JonesTowerData Nc Md Ex) := …
```

**theorem** `TGL.HalfNatJonesTower.halfNat_mirror_not_descended` (proof elided · prova elidida)

> [KERNEL — v26 DISPARA no termo] O espelho da Meia-Nat NAO desce:
>     `selector_lives_upstairs` INSTANCIADO num habitante real.

```lean
theorem halfNat_mirror_not_descended :
    halfNatJonesTower.eJones ≠
      halfNatJonesTower.upper.incl (halfNatJonesTower.upper.E halfNatJonesTower.eJones) := …
```

**theorem** `TGL.HalfNatJonesTower.finite_markov_forces_half` (proof elided · prova elidida)

> [KERNEL — estatuto REFINADO na rodada 4 do especialista: o finito NAO expulsa
>     o Nome; ele separa o peso GEOMETRICO do peso TRACIAL de Markov]
>     O peso transportado do espelho-b do qubit e' `(b, 1−b)`; e' MARKOV (multiplo
>     escalar da identidade) ⟺ `b = 1/2`. O que se expulsa e' a IDENTIFICACAO do
>     β generico com o traco normalizado rank-one — nao o β em si, que vive
>     finitamente como RELACAO (`p·q_β·p = β·p`, ver NameRelation.lean, v30):
>     `FINITE_MARKOV_TRACE_EXPELS_ONLY_THE_GENERIC_TRACE_IDENTIFICATION`.

```lean
theorem finite_markov_forces_half (b : ℝ) :
    (∃ c : ℂ, (fun i : Fin 2 => if i = 0 then ((b : ℝ) : ℂ) else ((1 - b : ℝ) : ℂ)) =
      fun _ => c) ↔ b = 1 / 2 := …
```

### `TGL.Main` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/Main.lean)

> # Agregador do projeto TGL kernel (v22)
>
> Importa todos os modulos. A biblioteca `TGL` (raiz `TGL.lean`) tambem os importa;
> este arquivo existe para conformidade com a estrutura declarada do projeto.

### `TGL.ModularRealization` · before v212 · antes de v212 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/ModularRealization.lean)

> # Realizacao modular por DADOS   [KERNEL/CONDITIONAL]   full_witness_constructed = false
>
> v24 -- ESVAZIAR A QUARENTENA SEM FABRICAR A TESTEMUNHA.
>
> A antiga `TGLWitnessModularObligations` (campos `: Prop`) foi SUBSTITUIDA por tres
> camadas de DADOS dependentes: cada obrigacao modular agora exige o OBJETO concreto
> e EQUACOES concretas sobre ele -- nenhum campo-rotulo `: Prop` resta. Regra:
>
>     permitido : h : PF * PF = PF          (proposicao concreta sobre dados)
>     proibido  : wedge_typeIII1 : Prop     (forma vazia, preenchivel com True)
>
> O que a mathlib ainda NAO enuncia (tipo III_1, Bisognano--Wichmann como conteudo
> geometrico do fluxo, teoria de afiliacao ilimitada, split modular agindo no core)
> NAO virou campo `: Prop`: vive no LEDGER EXTERNO do um.py
> (`external_known_theorems`, status KNOWN_EXTERNAL_NOT_KERNEL_FORMALIZED) e so'
> migra para ca' quando ganhar enunciado concreto. Codificacoes minimas honestas
> usadas aqui: fluxo modular como grupo a um parametro de `StarAlgEquiv`; conjugacao
> modular como antiunitario involutivo `H ≃ₛₗᵢ[starRingEnd ℂ] H`; afiliacao de
> `H_3L` via TRANSFORMADA LIMITADA `H3Lt` com o lock de nucleo `PF * H3Lt = 0` e a
> maximalidade de `PF` entre os projetores que anulam `H3Lt`; escala dual do traco
> de Takesaki como equacao `trace (dualAction s x) = e^{-s} * trace x`.
>
> ALVO NOMEADO (TGL_FORM_EQUALS_CONTENT_WITNESS_THEOREM):
>     def canonicalFullTGLWitness : FullTGLWitness := ...   -- TERMO (nao construido)
>     theorem fullTGLWitness_exists : Nonempty FullTGLWitness := ⟨canonicalFullTGLWitness⟩
> A existencia e' COROLARIO do objeto construido, nunca substituta dele. E' proibido
> provar `Nonempty` por qualquer via que nao seja ⟨termo construido⟩.
>
>   -- No inhabitant of FullTGLWitness (nor of any layer) is constructed in v24.

**abbrev** `TGL.ModularRealization.Antiunitary`

> Antiunitario concreto: equivalencia isometrica conjugado-linear de `H`.

```lean
abbrev Antiunitary (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] :=
  H ≃ₛₗᵢ[starRingEnd ℂ] H
```

**structure** `TGL.ModularRealization.WedgeModularData`

> Camada 1A -- DADOS do fluxo modular da cunha: a algebra da cunha (igual, por
>     equacao, a `W.net rightWedge`), um grupo a um parametro de automorfismos-*, e
>     a conjugacao modular antiunitaria involutiva fixando o vacuo.
>     O CONTEUDO geometrico de Bisognano--Wichmann (fluxo = boosts) NAO e' enunciavel
>     hoje e permanece no ledger externo [OPEN].

```lean
structure WedgeModularData (W : TGLSpecificAQFTWitness) where
  wedgeAlgebra : VonNeumannAlgebra W.H
  wedgeAlgebra_eq : wedgeAlgebra = W.net rightWedge
  modularFlow : ℝ → (wedgeAlgebra.toStarSubalgebra ≃⋆ₐ[ℂ] wedgeAlgebra.toStarSubalgebra)
  modularFlow_zero : modularFlow 0 = StarAlgEquiv.refl
  modularFlow_add : ∀ s t : ℝ, modularFlow (s + t) = (modularFlow s).trans (modularFlow t)
  modularConjugation : Antiunitary W.H
  modularConjugation_involutive : ∀ ξ : W.H, modularConjugation (modularConjugation ξ) = ξ
  modularConjugation_vac : modularConjugation W.vac = W.vac
```

**structure** `TGL.ModularRealization.ContinuousCoreData`

> Camada 1B -- DADOS do core continuo (Takesaki): o tipo `Core` com estrutura
>     algebrico-estelar concreta, a inclusao *-algebrica injetiva da algebra da
>     cunha, a acao dual a um parametro, e o traco canonico em `ℝ≥0∞` com traco de
>     zero nulo, tracialidade, invariancia por estrela e a ESCALA DUAL de Takesaki
>     `trace (θ_s x) = e^{-s}·trace x`. A existencia do core significa que ESTES
>     dados foram fornecidos -- nao um rotulo `: Prop`.

```lean
structure ContinuousCoreData (W : TGLSpecificAQFTWitness) (D : WedgeModularData W) where
  Core : Type
  [instCoreRing : Ring Core]
  [instCoreStarRing : StarRing Core]
  [instCoreAlgebra : Algebra ℂ Core]
  embedding : D.wedgeAlgebra.toStarSubalgebra →⋆ₐ[ℂ] Core
  embedding_injective : Function.Injective embedding
  dualAction : ℝ → (Core ≃⋆ₐ[ℂ] Core)
  dualAction_zero : dualAction 0 = StarAlgEquiv.refl
  dualAction_add : ∀ s t : ℝ, dualAction (s + t) = (dualAction s).trans (dualAction t)
  canonicalTrace : Core → ENNReal
  trace_zero : canonicalTrace 0 = 0
  trace_tracial : ∀ x y : Core, canonicalTrace (x * y) = canonicalTrace (y * x)
  trace_star : ∀ x : Core, canonicalTrace (star x) = canonicalTrace x
  trace_dual_scaling : ∀ (s : ℝ) (x : Core),
    canonicalTrace ((dualAction s) x) = ENNReal.ofReal (Real.exp (-s)) * canonicalTrace x
```

**structure** `TGL.ModularRealization.ThreeLocksCoreData`

> Camada 1C -- DADOS dos Three Locks no core: a transformada limitada `H3Lt` de
>     `H_3L` (codificacao concreta minima da afiliacao: o operador ilimitado nao e'
>     elemento do anel; sua transformada limitada e'), o projetor `P_F` com o lock
>     de nucleo `PF * H3Lt = 0` e MAXIMALIDADE entre os projetores que anulam
>     `H3Lt` (= projecao espectral do zero, na forma enunciavel), traco positivo e
>     finito, e o split em duas faces ortogonais de traco igual. Covariancia de
>     Poincare e split pela conjugacao modular AGINDO NO CORE permanecem no ledger
>     externo [OPEN] (nao-enunciaveis sem representar o core em um Hilbert).
>     NO-GO (kernel-checked abaixo): `P_F` NAO pode ser exigido invariante pela
>     acao dual -- a escala de Takesaki forcaria `Tr(P_F) ∈ {0,∞}`; tal campo
>     tornaria este tipo VAZIO por definicao (0_abs fabricado por especificacao).

```lean
structure ThreeLocksCoreData (W : TGLSpecificAQFTWitness) (D : WedgeModularData W)
    (C : ContinuousCoreData W D) where
  H3Lt : C.Core
  H3Lt_selfAdjoint : star H3Lt = H3Lt
  PF : C.Core
  PF_selfAdjoint : star PF = PF
  PF_idempotent : PF * PF = PF
  PF_locks : PF * H3Lt = 0
  PF_maximal : ∀ q : C.Core, star q = q → q * q = q → q * H3Lt = 0 → q * PF = q
  PF_nonzero : PF ≠ 0
  PF_trace_pos : 0 < C.canonicalTrace PF
  PF_trace_finite : C.canonicalTrace PF < ⊤
  Pplus : C.Core
  Pminus : C.Core
  Pplus_selfAdjoint : star Pplus = Pplus
  Pplus_idempotent : Pplus * Pplus = Pplus
  Pminus_selfAdjoint : star Pminus = Pminus
  Pminus_idempotent : Pminus * Pminus = Pminus
  split : Pplus + Pminus = PF
  orthogonal : Pplus * Pminus = 0
  trace_split_additive : C.canonicalTrace PF = C.canonicalTrace Pplus + C.canonicalTrace Pminus
  equal_face_trace : C.canonicalTrace Pplus = C.canonicalTrace Pminus
```

**structure** `TGL.ModularRealization.TGLModularRealization`

> A realizacao modular COMPLETA de uma testemunha-base rigida: Hilbert de
>     dimensao infinita (condicao NECESSARIA, nao suficiente, para tipo III_1) +
>     as tres camadas de dados.

```lean
structure TGLModularRealization (W : TGLSpecificAQFTWitness) where
  infiniteHilbert : ¬ FiniteDimensional ℂ W.H
  modular : WedgeModularData W
  core : ContinuousCoreData W modular
  threeLocks : ThreeLocksCoreData W modular core
```

**abbrev** `TGL.ModularRealization.FullTGLWitness`

> A TESTEMUNHA FINAL: o par dependente (conteudo, prova de que realiza a forma).
>     `1_inscrito` = um TERMO `canonicalFullTGLWitness : FullTGLWitness`
>     (NAO construido em v24); `Nonempty` sera' apenas o corolario `⟨termo⟩`.

```lean
abbrev FullTGLWitness := Σ W : TGLSpecificAQFTWitness, TGLModularRealization W
```

**def** `TGL.ModularRealization.cornerOf`

> O canto continuo abstrato PRODUZIDO pela realizacao modular: a implicacao
>     condicional do v22 deixa de ter hipotese muda -- e' composicao real de dados.

```lean
noncomputable def cornerOf {W : TGLSpecificAQFTWitness} (R : TGLModularRealization W) :
    ContinuousCornerWitness where …
```

**theorem** `TGL.ModularRealization.dualInvariant_PF_no_go` (proof elided · prova elidida)

> [KERNEL] NO-GO da invariancia dual: se `P_F` fosse invariante pela acao dual
>     (ja' em `s = 1`), a escala de Takesaki `Tr(θ_s x) = e^{-s}·Tr(x)` daria
>     `Tr(P_F) = e^{-1}·Tr(P_F)` com `0 < Tr(P_F) < ∞` -- absurdo. Por isso
>     `PF_dual_invariant` NAO e' campo de `ThreeLocksCoreData`: o campo tornaria o
>     tipo vazio por definicao (a especificacao fabricaria `0_abs`). Detectado pelo
>     codificador ao redigir a pergunta ao especialista; agora e' teorema.

```lean
theorem dualInvariant_PF_no_go {W : TGLSpecificAQFTWitness} {D : WedgeModularData W}
    (C : ContinuousCoreData W D) (T : ThreeLocksCoreData W D C)
    (hinv : (C.dualAction 1) T.PF = T.PF) : False := …
```

**theorem** `TGL.ModularRealization.fullWitness_not_finiteDimensional` (proof elided · prova elidida)

> [KERNEL] Testemunha completa de dimensao finita e' IMPOSSIVEL (por tipo):
>     a camada exige `¬ FiniteDimensional`. Condicao necessaria para III_1 --
>     NAO e' uma prova de III_1.

```lean
theorem fullWitness_not_finiteDimensional (X : FullTGLWitness) :
    ¬ FiniteDimensional ℂ X.1.H := …
```

**theorem** `TGL.ModularRealization.fullWitness_core_nonempty` (proof elided · prova elidida)

> [KERNEL] O core de qualquer testemunha completa tem um termo canonico
>     concreto: a unidade do anel (sem choice).

```lean
theorem fullWitness_core_nonempty (X : FullTGLWitness) : Nonempty X.2.core.Core := …
```

**theorem** `TGL.ModularRealization.fullWitness_PF_nonzero_finite` (proof elided · prova elidida)

> [KERNEL/CONDITIONAL ON FullTGLWitness] `P_F` e' nao-nulo, de traco positivo e
>     finito -- lido dos DADOS, nao de rotulos.

```lean
theorem fullWitness_PF_nonzero_finite (X : FullTGLWitness) :
    X.2.threeLocks.PF ≠ 0 ∧
      0 < X.2.core.canonicalTrace X.2.threeLocks.PF ∧
      X.2.core.canonicalTrace X.2.threeLocks.PF < ⊤ := …
```

**theorem** `TGL.SpecificAQFT.continuousCorner_of_witness` (proof elided · prova elidida)

> Teorema CONDICIONAL (nome preservado desde v22; conteudo AGORA composicional):
>     toda realizacao modular de uma testemunha-base rigida produz o canto continuo
>     com traco normalizado `1`. Sem hipotese muda: o canto e' `cornerOf R`.

```lean
theorem continuousCorner_of_witness {W : TGLSpecificAQFTWitness}
    (R : TGLModularRealization W) :
    (cornerOf R).normalizedTrace (cornerOf R).P = 1 := …
```

**theorem** `TGL.SpecificAQFT.threeLocksCorner_of_witness` (proof elided · prova elidida)

> Teorema CONDICIONAL: as duas faces conjugadas do canto produzido tem traco
>     normalizado `1/2` (a Meia-Nat tracial da realizacao).

```lean
theorem threeLocksCorner_of_witness {W : TGLSpecificAQFTWitness}
    (R : TGLModularRealization W) :
    (cornerOf R).normalizedTrace (cornerOf R).Pplus = 1 / 2 ∧
      (cornerOf R).normalizedTrace (cornerOf R).Pminus = 1 / 2 := …
```

### `TGL.NameIndex` · before v212 · antes de v212 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/NameIndex.lean)

> # O Índice do Nome   [KERNEL]   (v27 -- rodada 3 do especialista, auditada)
>
> Tipagem final da intuicao do operador ("o indice do Nome = espelho; o contorno e'
> o indice e a paridade inversa o referencial"), corrigida pelo especialista:
> **o espelho nao e' numericamente o indice; o indice do Nome e' LIDO no espelho.**
>   e_Nome = projecao de Jones = espelho ; N_3L ⊂ C_W = contorno ;
>   Ind(E_3L) = resistencia do contorno ; J_ref = referencial ;
>   U_Π = J·J_ref = paridade inversa LINEARIZADA (produto de duas antiunitarias).
>
> DUAS CORRECOES FISCAIS ENCODADAS:
> (1) [REFUTED] a rota Haar/pontos-fixos NAO da' csc²θ universalmente (acao de grupo
>     finito ⟹ indice = ordem do grupo). A rota valida e' Pimsner-Popa: a constante
>     otima λ(E) e' o INVERSO do indice [KNOWN, Pimsner-Popa 1986; Kosaki 1986];
>     `λ(E_3L) = sin²θ` e' o ALVO MODELO-ESPECIFICO, nao um fato de Haar.
> (2) `index · sin²θ = 1` NAO pode ser campo (hipotetizaria a conclusao): aqui
>     `ppIndex := 1/ppBest` e' DEFINIDO e a equacao e' CONCLUSAO do teorema.
>
> Kernel-checked aqui:
>   - camada da PARIDADE INVERSA: dado γ (StarAlgEquiv linear, γ²=id -- a
>     linearizacao U_Π=J·J_ref vive a montante), a media E_Π=(x+γx)/2 e'
>     idempotente, unital, γ-invariante, fixa os fixos e e' bimodular sobre eles;
>   - camada PIMSNER-POPA: `IsPPLowerBound`, `ppBest = sSup`, `ppIndex = 1/ppBest`;
>     otimalidade ⟹ `ppBest = sin²θ` ⟹ **TEOREMA DO INDICE DO NOME**:
>     `ppIndex = csc²θ` e `ppIndex · sin²θ = 1` (CONCLUSOES);
>   - forma TEMPERLEY-LIEB escalar [UNCONDITIONAL]: δ=1/sinθ; δ⁻²=sin²θ;
>     amplitude → (quadrado) → peso → (inversao) → indice.
>
> [MODEL-SPECIFIC TARGET, nao provado aqui]: P_F = e_Nome; E₁(e_Nome)=sin²θ·1;
> sin²θ = constante PP otima de E_3L. Falhas nomeadas: mirror_not_jones,
> markov_weight_not_sin_squared, pimsner_popa_constant_not_optimal,
> reference_parity_not_involutive, no_expectation_exists, index_not_beta.
> Nenhuma instancia e' construida. β jamais literal (θ e' variavel).

**structure** `TGL.NameIndex.ParityData`

> Dados da PARIDADE INVERSA linearizada: `γ = Ad(U_Π)` com `U_Π = J·J_ref`
>     (produto de duas antiunitarias = linear). O dado exigido e' a involutividade:
>     a paridade inversa e' o referencial que compara `J` com `J_ref`.

```lean
structure ParityData (A : Type) [Ring A] [StarRing A] [Algebra ℂ A] where
  γ : A ≃⋆ₐ[ℂ] A
  γ_involutive : ∀ x : A, γ (γ x) = x
```

**def** `TGL.NameIndex.ParityData.average`

> A media de paridade: `E_Π(x) = (x + γ(x))/2` -- a esperanca do referencial.

```lean
noncomputable def average (x : A) : A := (2⁻¹ : ℂ) • (x + P.γ x)
```

**theorem** `TGL.NameIndex.ParityData.γ_average` (proof elided · prova elidida)

```lean
theorem γ_average (x : A) : P.γ (P.average x) = P.average x := …
```

**theorem** `TGL.NameIndex.ParityData.average_idem` (proof elided · prova elidida)

```lean
theorem average_idem (x : A) : P.average (P.average x) = P.average x := …
```

**theorem** `TGL.NameIndex.ParityData.average_of_fixed` (proof elided · prova elidida)

```lean
theorem average_of_fixed (x : A) (h : P.γ x = x) : P.average x = x := …
```

**theorem** `TGL.NameIndex.ParityData.average_unital` (proof elided · prova elidida)

```lean
theorem average_unital : P.average 1 = 1 := …
```

**theorem** `TGL.NameIndex.ParityData.average_bimodular` (proof elided · prova elidida)

> Bimodularidade sobre os pontos fixos: a media e' uma esperanca sobre o
>     subanel do referencial.

```lean
theorem average_bimodular (a b x : A) (ha : P.γ a = a) (hb : P.γ b = b) :
    P.average (a * x * b) = a * P.average x * b := …
```

**def** `TGL.NameIndex.IsPositiveElem`

> Elemento positivo em forma concreta: `x = y*·y`.

```lean
def IsPositiveElem {A : Type} [Ring A] [StarRing A] (x : A) : Prop :=
  ∃ y : A, x = star y * y
```

**def** `TGL.NameIndex.IsPPLowerBound`

> Cota inferior de Pimsner-Popa para uma esperanca (em DADOS): para todo
>     positivo `x`, `ι(E x) − λ·x` e' positivo (i.e. `E(x) ≥ λx`).

```lean
def IsPPLowerBound {M Ext : Type}
    [Ring M] [StarRing M] [Algebra ℂ M]
    [Ring Ext] [StarRing Ext] [Algebra ℂ Ext]
    (D : ConditionalExpectationData M Ext) (lam : ℝ) : Prop :=
  ∀ x : Ext, IsPositiveElem x → IsPositiveElem (D.incl (D.E x) - (lam : ℂ) • x)
```

**def** `TGL.NameIndex.ppBest`

> A MELHOR constante de Pimsner-Popa (supremo das cotas validas).

```lean
noncomputable def ppBest (D : ConditionalExpectationData M Ext) : ℝ :=
  sSup {lam : ℝ | IsPPLowerBound D lam}
```

**def** `TGL.NameIndex.ppIndex`

> O INDICE lido pela constante otima: `Ind = 1/ppBest`
>     [KNOWN, Pimsner-Popa 1986: o melhor λ e' o inverso do indice]. DEFINIDO,
>     jamais hipotetizado.

```lean
noncomputable def ppIndex (D : ConditionalExpectationData M Ext) : ℝ :=
  1 / ppBest D
```

**theorem** `TGL.NameIndex.ppBest_eq_of_optimal` (proof elided · prova elidida)

> Otimalidade fixa o supremo: se `b` e' cota valida e domina toda cota,
>     `ppBest = b`.

```lean
theorem ppBest_eq_of_optimal (D : ConditionalExpectationData M Ext) {b : ℝ}
    (hb : IsPPLowerBound D b)
    (hopt : ∀ lam : ℝ, IsPPLowerBound D lam → lam ≤ b) :
    ppBest D = b := …
```

**theorem** `TGL.NameIndex.name_index_eq_csc_sq` (proof elided · prova elidida)

> **O TEOREMA DO INDICE DO NOME** [KERNEL/CONDITIONAL ON DATA]: se `sin²θ` e'
>     cota PP valida E OTIMA da esperanca do contorno, o indice e' `csc²θ`.
>     A OTIMALIDADE e' indispensavel (sem ela so' se prova `Ind ≤ csc²θ`).

```lean
theorem name_index_eq_csc_sq (D : ConditionalExpectationData M Ext) (θ : ℝ)
    (hpp : IsPPLowerBound D (Real.sin θ ^ 2))
    (hopt : ∀ lam : ℝ, IsPPLowerBound D lam → lam ≤ Real.sin θ ^ 2) :
    ppIndex D = 1 / Real.sin θ ^ 2 := …
```

**theorem** `TGL.NameIndex.name_index_mul_sin_sq` (proof elided · prova elidida)

> A CONCLUSAO (jamais hipotese): `Ind · sin²θ = 1`. No angulo de Miguel
>     (`sin²θ_M = β`, com β = α√e em runtime -- variavel aqui):
>     `Ind(E_3L) = 1/β`.

```lean
theorem name_index_mul_sin_sq (D : ConditionalExpectationData M Ext) (θ : ℝ)
    (hs : Real.sin θ ≠ 0)
    (hpp : IsPPLowerBound D (Real.sin θ ^ 2))
    (hopt : ∀ lam : ℝ, IsPPLowerBound D lam → lam ≤ Real.sin θ ^ 2) :
    ppIndex D * Real.sin θ ^ 2 = 1 := …
```

**theorem** `TGL.NameIndex.tl_loop_parameter_sq_inv` (proof elided · prova elidida)

> Forma Temperley-Lieb escalar [KERNEL/UNCONDITIONAL]: o parametro de loop
>     `δ = 1/sinθ` tem `δ⁻² = sin²θ` -- o peso Markov da primeira reflexao.

```lean
theorem tl_loop_parameter_sq_inv (θ : ℝ) (hs : Real.sin θ ≠ 0) :
    ((1 / Real.sin θ) ^ 2)⁻¹ = Real.sin θ ^ 2 := …
```

**theorem** `TGL.NameIndex.amplitude_weight_index_chain` (proof elided · prova elidida)

> A cadeia amplitude → peso → indice [KERNEL/UNCONDITIONAL]:
>     `amplitude² · indice = indice · peso = 1` com amplitude `= sinθ = √β`,
>     peso `= sin²θ = β`, indice `= δ² = csc²θ = 1/β`.

```lean
theorem amplitude_weight_index_chain (θ : ℝ) (hs : Real.sin θ ≠ 0) :
    (1 / Real.sin θ) ^ 2 * Real.sin θ ^ 2 = 1 := …
```

### `TGL.NameRelation` · before v212 · antes de v212 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/NameRelation.lean)

> # O Nome e' a relacao   [KERNEL]   (v30 -- correcao do especialista, auditada)
>
> CORRECAO DE ESTATUTO do v28: **o finito NAO expulsa o Nome** — ele expulsa a
> identificacao indevida entre o peso geometrico de retorno e o peso tracial de
> Markov. O Nome CABE no finito COMO RELACAO:
>
>     p·q_β·p = β·p   ;   q_β·p·q_β = β·q_β        [as relacoes locais TL, δ⁻² = β]
>
> com `p = [[1,0],[0,0]]` e `q_β = [[β,s],[s,1−β]]`, `s = √(β(1−β))` — β e' a
> SOBREPOSICAO GEOMETRICA entre os dois espelhos (`β = sin²θ_M`; o angulo
> principal φ satisfaz `cos²φ = β`, i.e. `φ = π/2 − θ_M`: a paridade inversa
> fornece o referencial complementar). O que o finito separa [KERNEL]:
>
>     peso geometrico de retorno = β   ;   peso tracial rank-one = 1/2
>     coincidem  ⟺  β = 1/2            [o refinamento honesto do v28]
>
> O Nome nao e' `p`, nem `q_β`, nem o numero β isolado: o Nome e' a IDENTIFICACAO
> `p —q_β→ p` com retorno ponderado — o Nome e' Verbo (seletor de defasagem
> algebrico). A matriz ISOLADA e' forma sem denotacao TGL (numeros sem a prova da
> referencia); o PAR com as provas e' conteudo carregando a forma.
>
> TERCEIRO HABITANTE [KERNEL]: a representacao FIEL de TL₃(δ), δ = 1/√β, em
> `M₃(ℝ) = ℝ ⊕ M₂(ℝ)`: `E₁ = 0⊕p`, `E₂ = 0⊕q_β`; os cinco elementos
> `{1, E₁, E₂, E₁E₂, E₂E₁}` sao linearmente independentes para `0<β<1`
> (dim TL₃ = C₃ = 5). β entra como PARAMETRO GENERICO — o valor fisico e' do
> runtime; jamais literal.
>
> Honestidades: a torre de Jones do core NAO esta construida (o proximo gerador
> nasce da PROXIMA construcao basica, nao de translacao modular automatica —
> `e_{i+1} ≠ θ_s(e_i)` sem prova); a falha mais provavel segue
> `INDEX_MATCHES_BUT_NOT_CANONICAL`. Pureza: rank-one NAO e' 0_abs — separa-se
> pureza FECHADA (separavel; CCI=0; autorreferencia) de pureza RELACIONAL
> (Bell; CCI=1/2); o que se expulsa e' a pureza sem alteridade e sem retorno.

**def** `TGL.NameRelation.s`

> A sobreposicao: `s = √(β(1−β))`.

```lean
noncomputable def s (b : ℝ) : ℝ := Real.sqrt (b * (1 - b))
```

**theorem** `TGL.NameRelation.s_sq` (proof elided · prova elidida)

```lean
theorem s_sq {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) : s b * s b = b * (1 - b) := …
```

**theorem** `TGL.NameRelation.s_ne_zero` (proof elided · prova elidida)

```lean
theorem s_ne_zero {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) : s b ≠ 0 := …
```

**def** `TGL.NameRelation.p`

> O primeiro espelho: `p = [[1,0],[0,0]]`.

```lean
noncomputable def p : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, 0]
```

**def** `TGL.NameRelation.qb`

> O espelho do Nome: `q_β = [[β,s],[s,1−β]]` (rank-one sobre `v_β`).

```lean
noncomputable def qb (b : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![b, s b; s b, 1 - b]
```

**theorem** `TGL.NameRelation.p_idem` (proof elided · prova elidida)

```lean
theorem p_idem : p * p = p := …
```

**theorem** `TGL.NameRelation.qb_idem` (proof elided · prova elidida)

```lean
theorem qb_idem {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) : qb b * qb b = qb b := …
```

**theorem** `TGL.NameRelation.pqp_eq` (proof elided · prova elidida)

> [KERNEL] O retorno ponderado: `p·q_β·p = β·p` — o Nome como Verbo.

```lean
theorem pqp_eq {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) : p * qb b * p = b • p := …
```

**theorem** `TGL.NameRelation.qpq_eq` (proof elided · prova elidida)

> [KERNEL] E no outro sentido: `q_β·p·q_β = β·q_β`.

```lean
theorem qpq_eq {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) :
    qb b * p * qb b = b • qb b := …
```

**theorem** `TGL.NameRelation.trace_p` (proof elided · prova elidida)

> Ambos os espelhos tem traco 1 (peso tracial normalizado 1/2 em `τ₂`).

```lean
theorem trace_p : Matrix.trace p = 1 := …
```

**theorem** `TGL.NameRelation.trace_qb` (proof elided · prova elidida)

```lean
theorem trace_qb (b : ℝ) : Matrix.trace (qb b) = 1 := …
```

**theorem** `TGL.NameRelation.geometric_eq_trace_weight_iff` (proof elided · prova elidida)

> [KERNEL — o refinamento honesto do v28] O peso geometrico coincide com o
>     peso tracial rank-one (1/2) SE E SOMENTE SE `β = 1/2`. O finito nao expulsa
>     o Nome: ele separa as duas quantidades.

```lean
theorem geometric_eq_trace_weight_iff {b : ℝ} :
    b • p = ((1 : ℝ) / 2) • p ↔ b = 1 / 2 := …
```

**def** `TGL.NameRelation.E1`

> `E₁ = 0 ⊕ p`.

```lean
noncomputable def E1 : Matrix (Fin 3) (Fin 3) ℝ := !![0, 0, 0; 0, 1, 0; 0, 0, 0]
```

**def** `TGL.NameRelation.E2`

> `E₂ = 0 ⊕ q_β`.

```lean
noncomputable def E2 (b : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![0, 0, 0; 0, b, s b; 0, s b, 1 - b]
```

**theorem** `TGL.NameRelation.E1_idem` (proof elided · prova elidida)

```lean
theorem E1_idem : E1 * E1 = E1 := …
```

**theorem** `TGL.NameRelation.E2_idem` (proof elided · prova elidida)

```lean
theorem E2_idem {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) : E2 b * E2 b = E2 b := …
```

**theorem** `TGL.NameRelation.tl_left` (proof elided · prova elidida)

> [KERNEL] A relacao TL local no nivel 3: `E₁E₂E₁ = β·E₁` (δ⁻² = β).

```lean
theorem tl_left {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) :
    E1 * E2 b * E1 = b • E1 := …
```

**theorem** `TGL.NameRelation.tl_right` (proof elided · prova elidida)

```lean
theorem tl_right {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) :
    E2 b * E1 * E2 b = b • E2 b := …
```

**theorem** `TGL.NameRelation.tl3_linearly_independent` (proof elided · prova elidida)

> [KERNEL — a FIDELIDADE] Os cinco elementos `{1, E₁, E₂, E₁E₂, E₂E₁}` sao
>     linearmente independentes para `0<β<1`: TL₃ (dim = C₃ = 5) entra FIEL em
>     `M₃(ℝ)`. O finito carrega a gramatica local do Nome com β generico.

```lean
theorem tl3_linearly_independent {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1)
    (c0 c1 c2 c3 c4 : ℝ)
    (h : c0 • (1 : Matrix (Fin 3) (Fin 3) ℝ) + c1 • E1 + c2 • E2 b
        + c3 • (E1 * E2 b) + c4 • (E2 b * E1) = 0) :
    c0 = 0 ∧ c1 = 0 ∧ c2 = 0 ∧ c3 = 0 ∧ c4 = 0 := …
```

**structure** `TGL.NameRelation.TLThreeInhabitant`

> O TERCEIRO HABITANTE: a gramatica TL local do Nome, com β GENERICO
>     (o valor fisico e' do runtime — jamais literal).

```lean
structure TLThreeInhabitant (b : ℝ) where
  hb0 : 0 < b
  hb1 : b < 1
  e1_idem : E1 * E1 = E1
  e2_idem : E2 b * E2 b = E2 b
  tl_l : E1 * E2 b * E1 = b • E1
  tl_r : E2 b * E1 * E2 b = b • E2 b
```

**def** `TGL.NameRelation.canonicalTLThree`

> [KERNEL] O TERMO — para TODO `0<β<1` (o Nome cabe no finito como relacao).

```lean
noncomputable def canonicalTLThree {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) :
    TLThreeInhabitant b where
  hb0 := hb0
  hb1 := hb1
  e1_idem := E1_idem
  e2_idem := E2_idem hb0 hb1
  tl_l := tl_left hb0 hb1
  tl_r := tl_right hb0 hb1
```

**theorem** `TGL.NameRelation.canonicalTLThree_exists` (proof elided · prova elidida)

> O corolario existencial — SOMENTE via `⟨termo⟩`.

```lean
theorem canonicalTLThree_exists {b : ℝ} (hb0 : 0 < b) (hb1 : b < 1) :
    Nonempty (TLThreeInhabitant b) := …
```

### `TGL.Probe` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/Probe.lean)

> # Probe -- API de projecao ortogonal (NAO importado pela biblioteca TGL)
>
> RESOLVIDO: a projecao ortogonal como endomorfismo e' `Submodule.starProjection`.
>   Submodule.starProjection            : (U : Submodule 𝕜 E) → [U.HasOrthogonalProjection] → E →L[𝕜] E
>   Submodule.starProjection_apply_mem  : U.starProjection x ∈ U
>   Submodule.starProjection_eq_self_iff: U.starProjection v = v ↔ v ∈ U
>   Submodule.isIdempotentElem_starProjection : IsIdempotentElem U.starProjection
>
> FALTA: o nome da AUTO-ADJUNCAO. Candidatos abaixo -- o que existir imprime a
> assinatura; os demais acusam "Unknown constant" (que e' a informacao desejada).
>
> Rodar:  lake env lean TGL/Probe.lean

### `TGL.Probe2` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/Probe2.lean)

> Probe de diagnostico (NAO importado pela biblioteca TGL, nao entra em selo).
>
> RESULTADO DA INVESTIGACAO (mathlib v4.31.0):
>   - `inner_self_eq_norm_sq_to_K : inner 𝕜 x x = (‖x‖ : 𝕜) ^ 2`  usa `RCLike.ofReal`;
>     misturar isso com `Complex.ofReal` no enunciado da a dois ATOMOS distintos e
>     `ring`/`rfl` nao fecham. Solucao: ficar em ℝ via `RCLike.re`.
>   - `inner_self_eq_norm_sq : RCLike.re (inner 𝕜 x x) = ‖x‖ ^ 2`  <-- a rota usada.
>   - `inner_self_nonneg : 0 ≤ RCLike.re (inner 𝕜 x x)`.

### `TGL.Probe3` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/Probe3.lean)

> # Probe3 -- descoberta de API para a rigidificacao (FASE B)   [DIAGNOSTICO]
>
> Verifica o que EXISTE na mathlib v4.31.0 antes de escrever a estrutura rigida:
> von Neumann algebras, star/adjoint em `H →L[ℂ] H`, SetLike, Dense+span,
> pecas de Minkowski. NAO importado por TGL.lean.

### `TGL.Probe4` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/Probe4.lean)

> # Probe4 -- API do exponencial de Banach para o Verbo (v25)   [DIAGNOSTICO]
>
> O teorema do especialista: `a * p = 0  ⟹  exp(a) * p = p`. Precisa de:
> exp em algebra de Banach, exp_eq_tsum, tsum_mul_right, tsum_eq_single.
> NAO importado por TGL.lean.

### `TGL.ProbeDegenerate` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/ProbeDegenerate.lean)

> # ProbeDegenerate -- segundo controle negativo (v23.1/v24)   [DIAGNOSTICO]
>
> Tenta habitar a testemunha-BASE rigida com um modelo FISICAMENTE VAZIO:
> `H = ℂ²` (finito), rede CONSTANTE, `U ≡ 1`. As paredes esperadas sao as
> fisicas: localidade (a rede constante nao-abeliana teria de comutar em pares
> tipo-espaco), cunha nao-abeliana (o exibidor trivial e' refutavel) e
> ciclicidade/separacao do vacuo. NAO importado por TGL.lean; fora do lake build.
>
> VEREDITO = returncode. Se este arquivo COMPILAR, a testemunha-base ainda admite
> modelo degenerado (negativo honesto a reportar). Se FALHAR, registra-se apenas
> que ESTE probe degenerado foi rejeitado -- nunca universalidade.

### `TGL.ProbeFiniteFullWitness` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/ProbeFiniteFullWitness.lean)

> # ProbeFiniteFullWitness -- controle negativo do v24   [DIAGNOSTICO]
>
> Tenta montar `TGLModularRealization` sobre um Hilbert de DIMENSAO FINITA --
> na formulacao mais afiada: mesmo dadas TODAS as outras camadas como hipoteses,
> a finitude SOZINHA deve bloquear (campo `infiniteHilbert : ¬ FiniteDimensional`).
> NAO importado por TGL.lean; fora do lake build. VEREDITO = returncode.
>
> Honestidade: a falha deste probe NAO afirma `TYPE_III1_PROVED` -- dimensao
> infinita e' condicao NECESSARIA, nao suficiente, para tipo III_1.

### `TGL.ProbeModularAPI` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/ProbeModularAPI.lean)

> # ProbeModularAPI -- sondagem para as camadas de DADOS modulares (v24)   [DIAGNOSTICO]
>
> Rodada 2: a rodada 1 mostrou que `Algebra ℂ ↥A` NAO e' sintetizada no subtipo da
> `VonNeumannAlgebra` (SetLike proprio), mas deve existir via `A.toStarSubalgebra`.
> Examples marcados noncomputable (instancias reais sao noncomputable -- irrelevante
> para campos de prova). NAO importado por TGL.lean.

### `TGL.ProbeNameIndexNoOptimal` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/ProbeNameIndexNoOptimal.lean)

> # ProbeNameIndexNoOptimal -- teste negativo 1 do especialista (v27)   [DIAGNOSTICO]
>
> Tenta provar o TEOREMA DO INDICE DO NOME **sem a otimalidade de Pimsner-Popa**
> (so' com a cota inferior). DEVE FALHAR: sem `pp_optimal` so' se obtem
> `Ind ≤ csc²θ`, jamais a igualdade. VEREDITO = returncode.
> NAO importado por TGL.lean; fora do lake build.

### `TGL.ProbePropOnlyModular` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/ProbePropOnlyModular.lean)

> # ProbePropOnlyModular -- controle negativo do v24   [DIAGNOSTICO]
>
> Tenta preencher a realizacao modular apenas com `True`/`trivial` (o golpe que
> matava a quarentena de `: Prop` do v23). Deve FALHAR porque as camadas agora
> exigem DADOS concretos (Core, fluxo, acao dual, traco, H3Lt, PF) e EQUACOES
> sobre esses dados. NAO importado por TGL.lean; fora do lake build.
> VEREDITO = returncode.

### `TGL.ProbeTrivial` · before v212 · antes de v212 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/ProbeTrivial.lean)

> # ProbeTrivial -- CONTROLE NEGATIVO   [DIAGNOSTICO; NAO importado por TGL.lean]
>
> Constroi explicitamente o habitante TRIVIAL da `TGLSpecificAQFTWitness` VIGENTE
> (`Region := Unit`, todos os campos `Prop` := `True`), sem `sorry` e sem `axiom`.
>
> SE ESTE ARQUIVO COMPILA, a estrutura atual e' trivialmente habitavel e o enunciado
> `Nonempty TGLSpecificAQFTWitness` e' VACUO (teorema de conteudo zero) -- prova
> [REAL], medida pelo kernel, do ponto fiscal do Stage 2.
>
> O CRITERIO DE SUCESSO DA RIGIDIFICACAO (FASE B) E' ESTE ARQUIVO DEIXAR DE COMPILAR.
> Se ele continuar compilando apos a FASE B, a rigidificacao foi cosmetica.
> Este arquivo e' o FALSIFICADOR do Stage 2. Nao e' um alvo a "consertar": quando a
> estrutura for rigidificada, o erro de compilacao aqui e' o resultado esperado.

**def** `TGL.ProbeTrivial.trivialWitness`

> O habitante trivial da estrutura FROUXA. Compilar = tipo frouxo [REAL].

```lean
def trivialWitness : TGLSpecificAQFTWitness where
  Region := Unit
  Algebra := fun _ => Unit
  Wedge := ()
  isHaagKastlerNet := True
  wedgeIsTypeIII1 := True
  bisognanoWichmann := True
  continuousCoreExists := True
  H3L_exists := True
  H3L_selfAdjoint := True
  H3L_affiliated := True
  zeroSpectralProjectionExists := True
  PF_belongsToCore := True
  PF_nonzero := True
  PF_finiteTrace := True
  PF_covariant := True
  PF_localized := True
  PF_basisIndependent := True
  modularConjugationSplitsPF := True
```

**theorem** `TGL.ProbeTrivial.loose_nonempty_is_vacuous` (proof elided · prova elidida)

> A consequencia vacua: `Nonempty` do tipo frouxo custa zero matematica.
>     E' exatamente o teorema que NAO pode ser o alvo do Stage 2.

```lean
theorem loose_nonempty_is_vacuous : Nonempty TGLSpecificAQFTWitness := …
```

### `TGL.SpecificAQFTWitness` · before v212 · antes de v212 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/SpecificAQFTWitness.lean)

> # Testemunha AQFT especifica RIGIDA   [KERNEL/CONDITIONAL]   witness_constructed = TRUE desde v135 (TGLExt/WedgeNet: theSpecificAQFTWitness; nesta v23 era false)
>
> v23 -- RIGIDIFICACAO (interface = luz = (forma = conteudo)).
>
> A versao v22 desta estrutura era uma lista de campos `: Prop` (forma SEM conteudo):
> trivialmente habitavel (`Region := Unit`, tudo `True`), como o controle negativo
> `TGL/ProbeTrivial.lean` PROVOU ao compilar. `Nonempty` daquele tipo era VACUO.
> (O original frouxo esta preservado em `SpecificAQFTWitness.lean.bak_v22_loose`.)
>
> Nesta versao a testemunha e' o CONTEUDO CARREGANDO A PROVA DE QUE E' A FORMA:
>
>     W  ~  Sigma_{x : Conteudo} Realiza(x, Forma)
>
>   [DATA]          massa `m`, espaco de Hilbert `H`, rede `net : regioes -> vN-algebras`,
>                   vacuo `vac`, translacoes `U` -- o conteudo fisico-matematico concreto.
>   [KERNEL-RIGID]  cada obrigacao e' uma PROPOSICAO CONCRETA sobre esses dados
>                   (isotonia, localidade em separacao tipo-espaco de Minkowski,
>                   covariancia por translacao, vacuo invariante/ciclico/separador,
>                   nao-abelianidade da cunha). Preencher exige matematica real.
>   [EXTERNAL-KNOWN / OPEN]  o residuo modular NAO-enunciavel na mathlib de hoje
>                   (tipo III_1, Bisognano--Wichmann, core de Takesaki, afiliacao de
>                   H_3L, projecao espectral do zero, traco canonico, covariancia de
>                   Poincare de P_F) fica QUARENTENADO em `TGLWitnessModularObligations`,
>                   nomeado campo a campo -- nunca `axiom`, nunca escondido.
>                   Formaliza-lo E' parte do teorema aberto.
>
>   -- No inhabitant of TGLSpecificAQFTWitness is constructed in v23.
>   -- ERRATA v304 (ao lado): desde a v135, TGLExt.theSpecificAQFTWitness O HABITA
>   -- (WedgeNet). O aberto que resta e a realizacao modular (TGLModularRealization).
>
> O criterio de rigidez e' MEDIDO, nao declarado: `TGL/ProbeTrivial.lean` (o habitante
> trivial da versao frouxa) DEVE deixar de compilar contra esta estrutura. Nenhum
> `sorry`/`axiom` aqui.

**def** `TGL.SpecificAQFT.minkowskiSq`

> Forma quadratica de Minkowski em `ℝ^{1,3}`, assinatura `(+,-,-,-)`. [DATA/geometria]

```lean
def minkowskiSq (v : Fin 4 → ℝ) : ℝ :=
  v 0 ^ 2 - v 1 ^ 2 - v 2 ^ 2 - v 3 ^ 2
```

**def** `TGL.SpecificAQFT.SpacelikeSep`

> Separacao tipo-espaco entre regioes: todo par de pontos e' spacelike.

```lean
def SpacelikeSep (O₁ O₂ : Set (Fin 4 → ℝ)) : Prop :=
  ∀ x ∈ O₁, ∀ y ∈ O₂, minkowskiSq (x - y) < 0
```

**def** `TGL.SpecificAQFT.rightWedge`

> Cunha direita de Rindler: `|x⁰| < x¹`.

```lean
def rightWedge : Set (Fin 4 → ℝ) := {x | |x 0| < x 1}
```

**def** `TGL.SpecificAQFT.leftWedge`

> Cunha esquerda: `|x⁰| < -x¹` (reflexao da direita).

```lean
def leftWedge : Set (Fin 4 → ℝ) := {x | |x 0| < -(x 1)}
```

**def** `TGL.SpecificAQFT.translate`

> Translacao de uma regiao por `a`.

```lean
def translate (a : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) : Set (Fin 4 → ℝ) :=
  (fun x => x + a) '' O
```

**theorem** `TGL.SpecificAQFT.wedges_spacelike` (proof elided · prova elidida)

> [KERNEL, incondicional] As duas cunhas sao tipo-espaco separadas -- geometria
>     de Minkowski provada pelo kernel, nao assumida.

```lean
theorem wedges_spacelike : SpacelikeSep rightWedge leftWedge := …
```

**structure** `TGL.SpecificAQFT.TGLSpecificAQFTWitness`

> A testemunha AQFT especifica RIGIDA: o conteudo (rede de von Neumann sobre
>     `ℝ^{1,3}`, vacuo, translacoes, massa) acompanhado das provas de que ele
>     realiza a forma. NENHUMA instancia e' construida em v23.

```lean
structure TGLSpecificAQFTWitness where
  -- [DATA] o conteudo fisico-matematico concreto
  /-- massa do campo escalar livre (dado fisico do modelo v21-A) -/
  m : ℝ
  /-- espaco de Hilbert do setor de vacuo -/
  H : Type
  [instNormed : NormedAddCommGroup H]
  [instInner : InnerProductSpace ℂ H]
  [instComplete : CompleteSpace H]
  /-- a rede local: regioes de `ℝ^{1,3}` → algebras de von Neumann em `B(H)` -/
  net : Set (Fin 4 → ℝ) → VonNeumannAlgebra H
  /-- o vetor de vacuo -/
  vac : H
  /-- representacao das translacoes de `ℝ^{1,3}` -/
  U : (Fin 4 → ℝ) → (H →L[ℂ] H)
  -- [KERNEL-RIGID] forma = conteudo: proposicoes concretas sobre os dados
  /-- v372 (decisao do operador 26/09, Q2; D-4 da bancada): o PESO DO NOME -- massa OU helicidade.
      Substitui `m_pos : 0 < m` (v371), que excluia por definicao a luz (m = 0). «Nome sem peso e mentira». -/
  helicity : ℤ
  peso_do_nome : 0 < m ∨ helicity ≠ 0
  vac_norm : ‖vac‖ = 1
  /-- isotonia (Haag--Kastler): regiao maior, algebra maior -/
  isotony : ∀ O₁ O₂ : Set (Fin 4 → ℝ), O₁ ⊆ O₂ →
    (net O₁ : Set (H →L[ℂ] H)) ⊆ (net O₂ : Set (H →L[ℂ] H))
  /-- localidade (Haag--Kastler): observaveis em regioes tipo-espaco comutam -/
  locality : ∀ O₁ O₂ : Set (Fin 4 → ℝ), SpacelikeSep O₁ O₂ →
    ∀ a ∈ net O₁, ∀ b ∈ net O₂, Commute a b
  /-- grupo de translacoes: identidade, aditividade, unitariedade -/
  U_zero : U 0 = 1
  U_add : ∀ v w : Fin 4 → ℝ, U (v + w) = U v * U w
  U_star : ∀ v : Fin 4 → ℝ, star (U v) = U (-v)
  /-- covariancia por translacao da rede -/
  covariance : ∀ (a : Fin 4 → ℝ) (O : Set (Fin 4 → ℝ)) (x : H →L[ℂ] H),
    x ∈ net O ↔ U a * x * U (-a) ∈ net (translate a O)
  /-- o vacuo e' invariante por translacao -/
  vac_invariant : ∀ a : Fin 4 → ℝ, U a vac = vac
  /-- a algebra da cunha e' nao-abeliana (exclui degenerados comutativos) -/
  wedge_nonabelian : ∃ a ∈ net rightWedge, ∃ b ∈ net rightWedge, a * b ≠ b * a
  /-- [EXTERNAL-KNOWN: Reeh--Schlieder, aqui ENUNCIADO concretamente]
      o vacuo e' ciclico para a algebra da cunha -/
  vac_cyclic_wedge :
    Dense ((Submodule.span ℂ
      ((fun T : H →L[ℂ] H => T vac) '' (net rightWedge : Set (H →L[ℂ] H))) :
        Submodule ℂ H) : Set H)
  /-- [EXTERNAL-KNOWN: Reeh--Schlieder] o vacuo e' separador para a cunha -/
  vac_separating_wedge : ∀ a ∈ net rightWedge, (a : H →L[ℂ] H) vac = 0 → a = 0
```

**theorem** `TGL.SpecificAQFT.wedge_locality` (proof elided · prova elidida)

> [KERNEL, condicional a `W` -- e aqui `W` e' USADO de verdade] Localidade das
>     cunhas: toda observavel da cunha direita comuta com toda da esquerda, pela
>     localidade de `W` aplicada ao teorema geometrico `wedges_spacelike`.

```lean
theorem wedge_locality (W : TGLSpecificAQFTWitness) :
    ∀ a ∈ W.net rightWedge, ∀ b ∈ W.net leftWedge, Commute a b := …
```


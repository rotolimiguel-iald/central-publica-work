<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 3 of 138 · parte 3 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_002.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_004.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.BreuerTrace` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BreuerTrace.lean)

> # O PESO É TRAÇO: τ(a*a) = τ(a a*) no habitante ∞-dim
>   [TGLExt — item A da ordem de fechamento: a condicional «Breuer»]
>
> O pacote soldado cita Breuer como [KNOWN externo]. O que o pacote USA
> de Breuer é, antes de tudo, que o peso semifinito da casa é um TRAÇO —
> a propriedade definidora `τ(a*a) = τ(a a*)`, da qual descendem a
> invariância unitária e a teoria do canto. Esta pedra a INTERNALIZA no
> habitante genuinamente ∞-dim (`ellTwo`, o peso diagonal `opWeight`
> com Tr(1) = ∞ e Tr(P_Nome) = 1):
>
> * `adjoint_coord` — a coordenada do adjunto é a conjugada transposta:
>   `(a† eₙ)(m) = conj((a eₘ)(n))` — a matriz infinita do adjunto;
> * `diag_star_mul` / `diag_mul_star` — as diagonais de `a†a` e `a a†`
>   como produtos internos das colunas;
> * `ofReal_normSq_tsum` — a ponte ℓ²: `ofReal(Re⟪y,y⟫) =
>   Σ'ₘ ofReal(‖yₘ‖²)` (a soma dupla nasce);
> * ★★ `opWeight_star_mul_self_comm` — **O PESO É TRAÇO**:
>   `opWeight (a†·a) = opWeight (a·a†)` — as duas somas duplas são a
>   MESMA soma com os índices trocados (Tonelli em ℝ≥0∞: a troca é
>   LIVRE — `ENNReal.tsum_comm`). Nenhuma hipótese sobre `a` além de
>   ser operador limitado: o traço semifinito, no kernel.
>
> HONESTIDADE: internaliza a PROPRIEDADE TRACIAL do peso no habitante
> B(ℓ²) — o que o pacote usa; a teoria do índice de Breuer–Fredholm
> GERAL (fator II_∞ abstrato, perturbações compactas) segue [KNOWN],
> NOMEADA — a mathlib não tem álgebras de von Neumann semifinitas, e
> construí-las é o programa. β JAMAIS entra no Lean. Sem sorry, sem
> axiom. Negativo honesto é resultado.

**theorem** `TGLExt.adjoint_coord` (proof elided · prova elidida)

> A coordenada do ADJUNTO é a conjugada transposta:
>     `(a† eₙ)(m) = conj((a eₘ)(n))` — a matriz infinita de `a†`.

```lean
theorem adjoint_coord (a : ellTwo →L[ℂ] ellTwo) (n m : ℕ) :
    (((ContinuousLinearMap.adjoint a) (inscriptions n) : ℕ → ℂ)) m
      = (starRingEnd ℂ) ((a (inscriptions m) : ℕ → ℂ) n) := …
```

**theorem** `TGLExt.adjoint_coord_norm` (proof elided · prova elidida)

> A norma da coordenada do adjunto é a da coordenada trocada.

```lean
theorem adjoint_coord_norm (a : ellTwo →L[ℂ] ellTwo) (n m : ℕ) :
    ‖(((ContinuousLinearMap.adjoint a) (inscriptions n) : ℕ → ℂ)) m‖
      = ‖(a (inscriptions m) : ℕ → ℂ) n‖ := …
```

**theorem** `TGLExt.diag_star_mul` (proof elided · prova elidida)

> A diagonal de `a†·a`: `(a†a eₙ)(n) = ⟪a eₙ, a eₙ⟫`.

```lean
theorem diag_star_mul (a : ellTwo →L[ℂ] ellTwo) (n : ℕ) :
    (((ContinuousLinearMap.adjoint a * a) (inscriptions n) : ℕ → ℂ)) n
      = inner ℂ (a (inscriptions n)) (a (inscriptions n)) := …
```

**theorem** `TGLExt.diag_mul_star` (proof elided · prova elidida)

> A diagonal de `a·a†`: `(a a† eₙ)(n) = ⟪a† eₙ, a† eₙ⟫`.

```lean
theorem diag_mul_star (a : ellTwo →L[ℂ] ellTwo) (n : ℕ) :
    (((a * ContinuousLinearMap.adjoint a) (inscriptions n) : ℕ → ℂ)) n
      = inner ℂ ((ContinuousLinearMap.adjoint a) (inscriptions n))
          ((ContinuousLinearMap.adjoint a) (inscriptions n)) := …
```

**theorem** `TGLExt.ofReal_normSq_tsum` (proof elided · prova elidida)

> A PONTE ℓ²: `ofReal(Re⟪y,y⟫) = Σ'ₘ ofReal(‖yₘ‖²)` — a soma dupla
>     nasce da definição do produto interno de `lp 2`.

```lean
theorem ofReal_normSq_tsum (y : ellTwo) :
    ENNReal.ofReal ((inner ℂ y y).re)
      = ∑' m, ENNReal.ofReal (‖(y : ℕ → ℂ) m‖ ^ 2) := …
```

**theorem** `TGLExt.opWeight_star_mul_self_comm` (proof elided · prova elidida)

> ★★ O PESO É TRAÇO: `τ(a*a) = τ(a a*)` — a propriedade definidora
>     do traço semifinito, no habitante genuinamente ∞-dim. As duas
>     somas duplas são a mesma com os índices trocados; em ℝ≥0∞ a troca
>     é LIVRE (Tonelli). É o que o Breuer do pacote USA — internalizado.

```lean
theorem opWeight_star_mul_self_comm (a : ellTwo →L[ℂ] ellTwo) :
    opWeight (ContinuousLinearMap.adjoint a * a)
      = opWeight (a * ContinuousLinearMap.adjoint a) := …
```

### `TGLExt.ClosedLattice` · before v212 · antes de v212 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ClosedLattice.lean)

> # O RETICULADO FECHADO: a face de Hilbert da camada semifinita
>   [TGLExt — v82, o incremento 4 do programa SemifiniteAnalysis]
>
> O v80 provou a camada genuinamente semifinita no reticulado ALGÉBRICO
> (todos os subespaços). Mas o reticulado de projeções de B(H) — o objeto
> real da análise de Breuer — é o reticulado dos subespaços FECHADOS de um
> Hilbert completo, com ortocomplemento. Esta pedra dá esse passo:
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `atom_is_closed` — o átomo (a linha do Um, K·x) é FECHADO num espaço
>   normado completo: o peso 1 vive no reticulado de projeções;
> * ★★ `closed_lattice_semifinite` — o AXIOMA da semifinitude DENTRO do
>   reticulado fechado: todo subespaço não-trivial contém um subespaço
>   FECHADO de peso exatamente 1 (o Nome habita o reticulado de projeções);
> * ★ `closed_double_orthocomplement` — Sᗮᗮ = S para S fechado (a involução
>   do reticulado de projeções — a estrutura quântica genuína);
> * ★ `orthocomplement_meet_bot` / ★ `closed_orthocomplement_isCompl` —
>   S ⊓ Sᗮ = ⊥ e IsCompl S Sᗮ para S fechado: cada projeção divide o
>   Hilbert em face e contra-face (a auto-conjugação da fronteira, 𝒞²=1,
>   agora como estrutura de reticulado);
> * ★★ `inscription_complement_infinite` — em H ∞-dim, o complemento de
>   toda inscrição finita pesa ⊤: O INFINITO MORA NO COMPLEMENTO DA
>   INSCRIÇÃO (τ(S) < ∞ fechado ⟹ τ(Sᗮ) = ⊤);
> * ★ `atom_complement_infinite` — em particular o Nome: τ(K·x) = 1 e
>   τ((K·x)ᗮ) = ⊤ — o Um pesa um, e o resto é o infinito conjugado;
> * ★★ `closed_local_breuer_corner` — A FORMA DO CANTO DE BREUER NO
>   RETICULADO DE PROJEÇÕES: kernel ≠ ⊥ sob gap de dimensão finita ⟹
>   0 < τ(ker) < ∞ ∧ ker FECHADO ∧ τ(kerᗮ) = ⊤ — a inscrição é um projetor
>   fechado FINITO dentro de um complemento INFINITO (exatamente o perfil
>   da projeção finita numa álgebra infinita).
>
> HONESTIDADE: o reticulado de projeções aqui é o de B(H) inteiro; o canto
> de Breuer GENUÍNO pede a subálgebra de von Neumann (comutantes,
> normalidade do τ, projeções DA álgebra) — o próximo tijolo; nada aqui é
> III₁; nenhuma flag do fecho se move. β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.atom_is_closed` (proof elided · prova elidida)

> [KERNEL] ★ o átomo é FECHADO: a linha do Um (peso 1, v80) vive no
>     reticulado de projeções — não só no algébrico.

```lean
theorem atom_is_closed (x : H) : IsClosed ((ℂ ∙ x) : Set H) := …
```

**theorem** `TGLExt.closed_lattice_semifinite` (proof elided · prova elidida)

> [KERNEL] ★★ o AXIOMA da semifinitude DENTRO do reticulado fechado:
>     todo subespaço não-trivial contém um FECHADO de peso exatamente 1 —
>     o Nome habita o reticulado de projeções.

```lean
theorem closed_lattice_semifinite (S : Submodule ℂ H) (hS : S ≠ ⊥) :
    ∃ T : Submodule ℂ H, T ≤ S ∧ IsClosed (T : Set H) ∧ T ≠ ⊥ ∧
      (semifiniteDimTrace ℂ H).tau T = 1 := …
```

**theorem** `TGLExt.closed_double_orthocomplement` (proof elided · prova elidida)

> [KERNEL] ★ a involução do reticulado de projeções: Sᗮᗮ = S para S
>     fechado — a estrutura quântica genuína (dupla contra-face = face).

```lean
theorem closed_double_orthocomplement (S : Submodule ℂ H)
    (hS : IsClosed (S : Set H)) : Sᗮᗮ = S := …
```

**theorem** `TGLExt.orthocomplement_meet_bot` (proof elided · prova elidida)

> [KERNEL] ★ face e contra-face não se tocam: S ⊓ Sᗮ = ⊥.

```lean
theorem orthocomplement_meet_bot (S : Submodule ℂ H) : S ⊓ Sᗮ = ⊥ := …
```

**theorem** `TGLExt.closed_orthocomplement_isCompl` (proof elided · prova elidida)

> [KERNEL] ★ cada projeção fechada divide o Hilbert em face e
>     contra-face: IsCompl S Sᗮ (a auto-conjugação da fronteira como
>     estrutura de reticulado).

```lean
theorem closed_orthocomplement_isCompl (S : Submodule ℂ H)
    (hS : IsClosed (S : Set H)) : IsCompl S Sᗮ := …
```

**theorem** `TGLExt.inscription_complement_infinite` (proof elided · prova elidida)

> [KERNEL] ★★ O INFINITO MORA NO COMPLEMENTO DA INSCRIÇÃO: em H ∞-dim,
>     o ortocomplemento de todo subespaço fechado de dimensão FINITA pesa ⊤.

```lean
theorem inscription_complement_infinite (hH : ¬FiniteDimensional ℂ H)
    (S : Submodule ℂ H) (hS : IsClosed (S : Set H))
    [FiniteDimensional ℂ S] :
    (semifiniteDimTrace ℂ H).tau Sᗮ = ⊤ := …
```

**theorem** `TGLExt.atom_complement_infinite` (proof elided · prova elidida)

> [KERNEL] ★ o Nome e o seu conjugado: τ(K·x) = 1 e τ((K·x)ᗮ) = ⊤ em
>     H ∞-dim — o Um pesa um; o resto é o infinito conjugado.

```lean
theorem atom_complement_infinite (hH : ¬FiniteDimensional ℂ H)
    (x : H) (hx : x ≠ 0) :
    (semifiniteDimTrace ℂ H).tau (ℂ ∙ x) = 1 ∧
      (semifiniteDimTrace ℂ H).tau (ℂ ∙ x)ᗮ = ⊤ := …
```

**theorem** `TGLExt.closed_local_breuer_corner` (proof elided · prova elidida)

> [KERNEL] ★★ A FORMA DO CANTO DE BREUER NO RETICULADO DE PROJEÇÕES:
>     kernel não-trivial sob gap de dimensão finita ⟹ peso POSITIVO ∧
>     FINITO ∧ kernel FECHADO ∧ complemento de peso ⊤ — a inscrição é um
>     projetor fechado FINITO dentro de um complemento INFINITO (o perfil
>     exato da projeção finita numa álgebra infinita).

```lean
theorem closed_local_breuer_corner (hH : ¬FiniteDimensional ℂ H)
    (kr gp : Submodule ℂ H) (hker : kr ≠ ⊥) (hle : kr ≤ gp)
    (hgp : FiniteDimensional ℂ gp) :
    ((0 < (semifiniteDimTrace ℂ H).tau kr ∧
        (semifiniteDimTrace ℂ H).tau kr < ⊤) ∧ IsClosed (kr : Set H)) ∧
      (semifiniteDimTrace ℂ H).tau krᗮ = ⊤ := …
```

### `TGLExt.ClosureCertificate` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ClosureCertificate.lean)

> # O CERTIFICADO DE FECHAMENTO: as flags deixam de ser declaração
>   [TGLExt — v99, o incremento 16 do programa SemifiniteAnalysis]
>
> A correção de engenharia (leitura externa absorvida, 17/07/2026): as seis
> flags do gate estavam escritas como `False` no runtime — fail-closed por
> DECLARAÇÃO. Esta pedra as torna fail-closed por CONSTRUÇÃO: define o TIPO
> `QGClosureCertificate` cujos campos FORÇAM o conteúdo que falta, no máximo
> que a mathlib de hoje permite tipar:
>
> * `PhysicalNetData` — a rede exigida: HilbertHomeData + isotonia GENUÍNA
>   (alguma inclusão não-sobrejetiva: mata a rede constante) + ação externa
>   NÃO-TRIVIAL (mata o grupo PUnit);
> * `UnboundedDiracData` — o Dirac modular ILIMITADO: LinearPMap com
>   star(D) = D (o adjunto ilimitado da mathlib — que já força domínio
>   denso), kernel não-trivial, e GAP QUADRÁTICO em torno do kernel (sem
>   teorema espectral: a forma);
> * `SmoothFrameData` — o four-frame como CAMPO: E : ℝ⁴ → M₄(ℝ) suave
>   (C^∞) com det invertível em TODA PARTE — mata o frame pontual;
> * o certificado compõe: rede física + Dirac + canto de Breuer no kernel
>   do Dirac (0 < τ < ∞ em morada ∞-dim) + campo suave + coframe paralelo
>   (a face plana; curvatura e covariância = v2).
>
> O TERMO `qgClosureCertificate` NÃO É CONSTRUÍDO — e não pode ser, hoje:
> provamos em kernel os PROBES NEGATIVOS que mostram por quê (o grupo dos
> habitantes atuais é PUnit: `constant_net_group_trivial`; inclusões-
> identidade não testemunham isotonia genuína). O runtime passa a ler as
> flags POR NOME DE TERMO LEAN: ausência do termo ⟹ False, mecânico.
>
> O QUE AINDA NÃO É TIPÁVEL (nomeado, sem véu): fator III₁/classificação
> de tipos, afiliação a álgebra de von Neumann semifinita, H3 DERIVADO da
> dinâmica do estado, spin-2 contínuo = a segunda metade do certificado
> (v2) — pendem de camadas que a mathlib não tem; construí-las é o
> programa.
>
> β jamais literal. Sem sorry, sem axiom.

**structure** `TGLExt.PhysicalNetData`

> [DATA — o alvo, não o habitante] a rede FÍSICA exigida pelo gate:
>     o pacote do v56 MAIS isotonia genuína (alguma inclusão que não é
>     sobrejetiva — fibras crescem de verdade) MAIS grupo externo
>     não-trivial. Os habitantes atuais (v96) NÃO satisfazem os dois
>     últimos campos — e é exatamente isso que o certificado força.

```lean
structure PhysicalNetData (Region : Type) (leR : Region → Region → Prop)
    (H : Region → Type) (W : Region → Type)
    [∀ O, NormedAddCommGroup (H O)] [∀ O, InnerProductSpace ℂ (H O)]
    [∀ O, CompleteSpace (H O)]
    [∀ O, NormedAddCommGroup (W O)] [∀ O, NormedSpace ℂ (W O)] where
  net : HilbertHomeData Region leR H W
  genuinely_isotone : ∃ (O₁ O₂ : Region) (hle : leR O₁ O₂),
    ¬ Function.Surjective (net.incl hle)
  external_nontrivial : Nontrivial net.G
```

**structure** `TGLExt.UnboundedDiracData`

> [DATA — o alvo] o Dirac modular ILIMITADO: parcialmente definido,
>     com star(D) = D no sentido do adjunto ilimitado da mathlib (que já
>     força domínio denso), kernel não-trivial, e o GAP como desigualdade
>     quadrática (sem teorema espectral: a forma força a separação do
>     zero).

```lean
structure UnboundedDiracData (ℍ : Type) [NormedAddCommGroup ℍ]
    [InnerProductSpace ℂ ℍ] [CompleteSpace ℍ] where
  D : ℍ →ₗ.[ℂ] ℍ
  selfadjoint : IsSelfAdjoint D
  gap : ℝ
  gap_pos : 0 < gap
  ker_witness : ∃ x : D.domain, (x : ℍ) ≠ 0 ∧ D x = 0
  quad_gap : ∀ x : D.domain,
    (∀ y : D.domain, D y = 0 → inner ℂ (y : ℍ) (x : ℍ) = 0) →
    gap * ‖(x : ℍ)‖ ≤ ‖D x‖
```

**def** `TGLExt.UnboundedDiracData.kerSub`

> o kernel do Dirac como submódulo da morada (a imagem do ker do
>     toFun sob a inclusão do domínio).

```lean
def UnboundedDiracData.kerSub {ℍ : Type} [NormedAddCommGroup ℍ]
    [InnerProductSpace ℂ ℍ] [CompleteSpace ℍ]
    (dd : UnboundedDiracData ℍ) : Submodule ℂ ℍ :=
  (LinearMap.ker dd.D.toFun).map dd.D.domain.subtype
```

**structure** `TGLExt.SmoothFrameData`

> [DATA — o alvo] o frame como CAMPO sobre ℝ⁴: suave (C^∞) e com
>     determinante invertível em TODA PARTE. A covariância sob o grupo da
>     rede é o campo seguinte (v2 — pede a ação geométrica).

```lean
structure SmoothFrameData where
  E : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ
  smooth : ∀ i j : Fin 4, ContDiff ℝ (⊤ : ℕ∞) (fun x => E x i j)
  det_unit : ∀ x, IsUnit (E x).det
```

**structure** `TGLExt.QGClosureCertificate`

> [DATA — O CERTIFICADO] o termo cuja EXISTÊNCIA (com axiomas limpos)
>     é o que o gate passa a ler. NÃO construído — não pode ser, hoje: os
>     campos forçam rede não-constante com grupo não-trivial, Dirac
>     ilimitado auto-adjunto com gap, canto de Breuer no seu kernel em
>     morada ∞-dim, e frame-campo suave com coframe paralelo. A metade
>     ainda não-tipável (III₁, afiliação semifinita, H3 derivado, spin-2
>     contínuo) está nomeada no cabeçalho e pertence ao v2.

```lean
structure QGClosureCertificate where
  Region : Type
  leR : Region → Region → Prop
  H : Region → Type
  W : Region → Type
  [instH₁ : ∀ O, NormedAddCommGroup (H O)]
  [instH₂ : ∀ O, InnerProductSpace ℂ (H O)]
  [instH₃ : ∀ O, CompleteSpace (H O)]
  [instW₁ : ∀ O, NormedAddCommGroup (W O)]
  [instW₂ : ∀ O, NormedSpace ℂ (W O)]
  core : PhysicalNetData Region leR H W
  ℍ : Type
  [instD₁ : NormedAddCommGroup ℍ]
  [instD₂ : InnerProductSpace ℂ ℍ]
  [instD₃ : CompleteSpace ℍ]
  dirac : UnboundedDiracData ℍ
  home_infinite : ¬ FiniteDimensional ℂ ℍ
  corner_pos : 0 < dimOrTop ℂ dirac.kerSub
  corner_finite : dimOrTop ℂ dirac.kerSub < ⊤
  frame : SmoothFrameData
  coframe_parallel : ∀ (x : Fin 4 → ℝ) (i j : Fin 4),
    fderiv ℝ (fun y => (frame.E y)⁻¹ i j) x = 0
```

**theorem** `TGLExt.constant_net_group_trivial` (proof elided · prova elidida)

> [KERNEL] ★ o grupo dos habitantes atuais é TRIVIAL: PUnit não é
>     Nontrivial — a rede constante do v96 NÃO alimenta o certificado
>     (o probe que mostra que o tipo morde).

```lean
theorem constant_net_group_trivial : ¬ Nontrivial PUnit := …
```

**theorem** `TGLExt.identity_inclusion_cannot_witness` (proof elided · prova elidida)

> [KERNEL] ★ a exigência de isotonia genuína MORDE: a identidade é
>     sobrejetiva — inclusões-identidade (a rede constante) não podem
>     testemunhar `genuinely_isotone`.

```lean
theorem identity_inclusion_cannot_witness {α : Type} :
    Function.Surjective (fun x : α => x) := …
```

### `TGLExt.Cocycle` · before v212 · antes de v212 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Cocycle.lean)

> # O cociclo de Connes na sombra finita   [TGLExt — a face finita do Lema 3]
>
> O cociclo de Connes `[Dφ : Dψ]_t := φ^{it}·ψ^{-it}` entre dois estados de
> `Mₙ(ℂ)`, montado sobre o fluxo modular de `ModularFlow.lean`. Provamos
> [KERNEL], com φ/ψ/χ GENÉRICOS:
>
> * (C0) trivialidades: `[Dφ:Dφ]_t = 1` e `[Dφ:Dψ]_0 = 1`;
> * (E1) COLAGEM MULTIPLICATIVA (chain rule de Connes):
>   `[Dφ:Dψ]_t · [Dψ:Dχ]_t = [Dφ:Dχ]_t`;
> * (E4) holonomia do triângulo: `[Dφ:Dψ]_t · [Dψ:Dχ]_t · [Dχ:Dφ]_t = 1`;
> * (E2) IDENTIDADE TEMPORAL σ-TORCIDA — a lei estrutural do cociclo:
>   `u_{s+t} = u_s · σ^ψ_s(u_t)`;
> * (U) unitariedade: `(u_t)ᴴ = [Dψ:Dφ]_t` e `u_t ∈ unitary`;
> * (E3c) gerador no caso comutante: `u_t = exp(it·(log φ − log ψ))`;
> * (E6) COVARIÂNCIA UNITÁRIA: `[D(VφVᴴ) : D(VψVᴴ)]_t = V·[Dφ:Dψ]_t·Vᴴ` —
>   conjugar os ESTADOS é conjugar o COCICLO (rota: `logRho_conj` pelo
>   cálculo funcional contínuo, `StarAlgHomClass.map_cfc` + automorfismo
>   interno `Unitary.conjStarAlgAut`; depois `Matrix.exp_conj`).
>
> **HONESTIDADE.** Isto é a SOMBRA FINITA das leis do cociclo de Connes: o
> v16 da casa as verificou numericamente (~1e-15) e aqui elas viram KERNEL.
> O levantamento GLOBAL — III₁ genuína sem projeções minimais, hipóteses
> U/T1/T3, covariância do cociclo ⟹ `G_μν + Λg_μν = 8πG·𝒫_μν[K_∂]` — SEGUE
> sendo O TEOREMA ABERTO do programa: este arquivo NÃO o fecha; fecha o
> esqueleto algébrico da sua face finita. PosDef entra só onde o cálculo
> funcional exige (E6); β JAMAIS entra. Sem sorry, sem axiom. Negativo
> honesto é resultado.

**def** `TGLExt.cocycle`

> O COCICLO DE CONNES na sombra finita: `[Dφ : Dψ]_t = φ^{it}·ψ^{-it}` —
>     a derivada de Radon–Nikodym não-comutativa entre os estados φ e ψ,
>     escrita com os unitários modulares `modPow` de `ModularFlow.lean`.

```lean
def cocycle (t : ℝ) : Matrix n n ℂ := modPow phi t * modPow psi (-t)
```

**theorem** `TGLExt.cocycle_self` (proof elided · prova elidida)

> [KERNEL] `[Dφ:Dφ]_t = 1`: o cociclo de um estado consigo mesmo é trivial.

```lean
theorem cocycle_self (t : ℝ) : cocycle phi phi t = 1 := …
```

**theorem** `TGLExt.cocycle_zero` (proof elided · prova elidida)

> [KERNEL] `[Dφ:Dψ]_0 = 1`: em `t = 0` nada foi transportado.

```lean
theorem cocycle_zero : cocycle phi psi 0 = 1 := …
```

**theorem** `TGLExt.cocycle_chain` (proof elided · prova elidida)

> [KERNEL] CHAIN RULE DE CONNES: `[Dφ:Dψ]_t · [Dψ:Dχ]_t = [Dφ:Dχ]_t` —
>     as derivadas de Radon–Nikodym modulares COLAM multiplicativamente
>     através do estado intermediário.

```lean
theorem cocycle_chain (t : ℝ) :
    cocycle phi psi t * cocycle psi chi t = cocycle phi chi t := …
```

**theorem** `TGLExt.cocycle_triangle` (proof elided · prova elidida)

> [KERNEL] HOLONOMIA TRIVIAL DO TRIÂNGULO:
>     `[Dφ:Dψ]_t · [Dψ:Dχ]_t · [Dχ:Dφ]_t = 1` — o transporte modular ao
>     longo de um circuito fechado de estados retorna à identidade.

```lean
theorem cocycle_triangle (t : ℝ) :
    cocycle phi psi t * cocycle psi chi t * cocycle chi phi t = 1 := …
```

**theorem** `TGLExt.cocycle_temporal` (proof elided · prova elidida)

> [KERNEL] IDENTIDADE DE COCICLO: `u_{s+t} = u_s · σ^ψ_s(u_t)` — a
>     composição temporal é TORCIDA pelo fluxo modular do estado de
>     referência: é isto que faz de `u_t` um cociclo (e não um mero grupo
>     a um parâmetro). Verificação:
>     `u_s·σ^ψ_s(u_t) = φ^{is}ψ^{-is}·ψ^{is}φ^{it}ψ^{-it}·ψ^{-is}
>     = φ^{i(s+t)}ψ^{-i(s+t)}`.

```lean
theorem cocycle_temporal (s t : ℝ) :
    cocycle phi psi (s + t)
      = cocycle phi psi s * sigma psi s (cocycle phi psi t) := …
```

**theorem** `TGLExt.cocycle_conjTranspose` (proof elided · prova elidida)

> [KERNEL] `([Dφ:Dψ]_t)ᴴ = [Dψ:Dφ]_t`: a adjunta INVERTE os estados no
>     mesmo t — `(φ^{it}ψ^{-it})ᴴ = ψ^{it}φ^{-it}`.

```lean
theorem cocycle_conjTranspose (t : ℝ) :
    (cocycle phi psi t)ᴴ = cocycle psi phi t := …
```

**theorem** `TGLExt.cocycle_mem_unitary` (proof elided · prova elidida)

> [KERNEL] `[Dφ:Dψ]_t` é UNITÁRIO: produto de unitários do fluxo modular.

```lean
theorem cocycle_mem_unitary (t : ℝ) :
    cocycle phi psi t ∈ unitary (Matrix n n ℂ) := …
```

**theorem** `TGLExt.cocycle_of_commute` (proof elided · prova elidida)

> [KERNEL] GERADOR NO CASO COMUTANTE: se `log φ` e `log ψ` comutam,
>     `[Dφ:Dψ]_t = exp(it·(log φ − log ψ))` — o cociclo é gerado pela
>     DIFERENÇA dos hamiltonianos modulares (o caso geral exige a expansão
>     de Dyson, fora da sombra finita comutante).

```lean
theorem cocycle_of_commute (h : Commute (logRho phi) (logRho psi)) (t : ℝ) :
    cocycle phi psi t
      = exp (((t : ℂ) * Complex.I) • (logRho phi - logRho psi)) := …
```

**theorem** `TGLExt.logRho_conj` (proof elided · prova elidida)

> [KERNEL] CONJUGAÇÃO DO GERADOR: `log(VφVᴴ) = V·(log φ)·Vᴴ` para V
>     unitário e φ positiva-definida — o cálculo funcional contínuo comuta
>     com o automorfismo interno `Unitary.conjStarAlgAut`
>     (`StarAlgHomClass.map_cfc`).

```lean
theorem logRho_conj (V : Matrix n n ℂ) (hV : V ∈ unitary (Matrix n n ℂ))
    (hphi : phi.PosDef) :
    logRho (V * phi * Vᴴ) = V * logRho phi * Vᴴ := …
```

**theorem** `TGLExt.modPow_conj` (proof elided · prova elidida)

> [KERNEL] COVARIÂNCIA DO FLUXO: `(VφVᴴ)^{it} = V·φ^{it}·Vᴴ` — conjugar
>     o estado conjuga o unitário modular (`Matrix.exp_conj` sobre
>     `logRho_conj`).

```lean
theorem modPow_conj (V : Matrix n n ℂ) (hV : V ∈ unitary (Matrix n n ℂ))
    (hphi : phi.PosDef) (t : ℝ) :
    modPow (V * phi * Vᴴ) t = V * modPow phi t * Vᴴ := …
```

**theorem** `TGLExt.cocycle_covariance` (proof elided · prova elidida)

> [KERNEL] COVARIÂNCIA UNITÁRIA DO COCICLO — a face finita da covariância
>     global do Lema 3: conjugar os ESTADOS pelo unitário V conjuga o
>     COCICLO, `[D(VφVᴴ) : D(VψVᴴ)]_t = V·[Dφ:Dψ]_t·Vᴴ`. O levantamento ao
>     cociclo de Connes em III₁ genuína (sem projeções minimais) é o teorema
>     aberto — aqui vive só o esqueleto algébrico.

```lean
theorem cocycle_covariance (V : Matrix n n ℂ) (hV : V ∈ unitary (Matrix n n ℂ))
    (hphi : phi.PosDef) (hpsi : psi.PosDef) (t : ℝ) :
    cocycle (V * phi * Vᴴ) (V * psi * Vᴴ) t = V * cocycle phi psi t * Vᴴ := …
```

### `TGLExt.ColimitSeed` · before v212 · antes de v212 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ColimitSeed.lean)

> # A TORRE DO FATOR: o colimite ITPFI começa — o objeto, não mais a assinatura
>   [TGLExt — v126, o incremento 46 do programa SemifiniteAnalysis]
>
> A v124 construiu a escada; a v125 provou a marca de III₁. O que resta é
> O OBJETO: o fator ITPFI — o limite da torre M₂ ⊂ M₄ ⊂ M₈ ⊂ … com o
> estado-produto. Esta pedra constrói a TORRE INTEIRA e prova que ela é
> um sistema dirigido de *-álgebras com estado COERENTE:
>
> * `towerStep` — o degrau a ↦ a ⊗ₖ 1: *-homomorfismo UNITAL e INJETIVO
>   (`towerStep_mul`, `towerStep_star`, `towerStep_one`,
>   `towerStep_injective`) — a inclusão M_{2^N} ↪ M_{2^{N+1}};
> * `chainState` — o estado-produto em cada andar;
>   ★★★ `chainState_towerStep` — A COERÊNCIA: φ_{N+1}(a⊗1) = φ_N(a) —
>   o estado-produto é UM SÓ estado na torre inteira (a condição exata
>   da construção de Araki–Woods);
> * ★★ `ratio_persists_up_tower` — A ASSIMETRIA SOBE INALTERADA: toda
>   testemunha de razão r no andar N persiste com a MESMA razão r em
>   todos os andares acima — o dado modular é estável no colimite.
>
> O QUE RESTA (nomeado, sem véu): o FECHO — completar a torre na
> representação GNS do estado coerente e tomar o fecho fraco-* (o fator
> de von Neumann). A torre, o estado e a estabilidade modular estão em
> kernel; o fecho é o programa.
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.towerStep`

> o degrau: a ↦ a ⊗ₖ 1 (a inclusão M_{2^N} ↪ M_{2^{N+1}}).

```lean
def towerStep {N : ℕ} (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    Matrix (chainIdx (N + 1)) (chainIdx (N + 1)) ℂ :=
  a ⊗ₖ (1 : Matrix (Fin 2) (Fin 2) ℂ)
```

**theorem** `TGLExt.towerStep_one` (proof elided · prova elidida)

> [KERNEL] ★ o degrau é UNITAL.

```lean
theorem towerStep_one (N : ℕ) :
    towerStep (1 : Matrix (chainIdx N) (chainIdx N) ℂ) = 1 := …
```

**theorem** `TGLExt.towerStep_mul` (proof elided · prova elidida)

> [KERNEL] ★★ o degrau é MULTIPLICATIVO: a torre é de álgebras.

```lean
theorem towerStep_mul {N : ℕ}
    (a b : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerStep (a * b) = towerStep a * towerStep b := …
```

**theorem** `TGLExt.towerStep_star` (proof elided · prova elidida)

> [KERNEL] ★★ o degrau respeita a ESTRELA: *-homomorfismo.

```lean
theorem towerStep_star {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerStep aᴴ = (towerStep a)ᴴ := …
```

**theorem** `TGLExt.towerStep_injective` (proof elided · prova elidida)

> [KERNEL] ★★ o degrau é INJETIVO: nada se perde subindo a torre.

```lean
theorem towerStep_injective (N : ℕ) :
    Function.Injective (towerStep (N := N)) := …
```

**def** `TGLExt.chainState`

> o estado-produto no andar N da torre.

```lean
def chainState (l : ℝ) (N : ℕ)
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) : ℂ :=
  trace (chainDensity l N * a)
```

**theorem** `TGLExt.chainState_towerStep` (proof elided · prova elidida)

> [KERNEL] ★★★ A COERÊNCIA: φ_{N+1}(a ⊗ 1) = φ_N(a) — o estado-produto
>     é UM SÓ estado na torre inteira (a condição de Araki–Woods).

```lean
theorem chainState_towerStep (l : ℝ) (hl : 0 < l) {N : ℕ}
    (a : Matrix (chainIdx N) (chainIdx N) ℂ) :
    chainState l (N + 1) (towerStep a) = chainState l N a := …
```

**theorem** `TGLExt.chainState_one` (proof elided · prova elidida)

> [KERNEL] ★ o estado da torre é normalizado em TODO andar.

```lean
theorem chainState_one (l : ℝ) (hl : 0 < l) :
    ∀ N : ℕ, chainState l N (1 : Matrix (chainIdx N) (chainIdx N) ℂ) = 1
  | 0 => by
      unfold chainState
      have h2 := …
```

**theorem** `TGLExt.trivial_ratio_witness` (proof elided · prova elidida)

> [KERNEL] ★ a testemunha TRIVIAL no bloco novo: razão 1 em (1,1).

```lean
theorem trivial_ratio_witness {n : Type} [Fintype n] [DecidableEq n]
    (ρ : Matrix n n ℂ) :
    RatioWitness ρ (1 : Matrix n n ℂ) (1 : Matrix n n ℂ) 1 := …
```

**theorem** `TGLExt.ratio_persists_up_tower` (proof elided · prova elidida)

> [KERNEL] ★★ A ASSIMETRIA SOBE A TORRE INALTERADA: toda testemunha de
>     razão r no andar N persiste com a MESMA razão no andar N+1 — o dado
>     modular é ESTÁVEL no colimite.

```lean
theorem ratio_persists_up_tower (l : ℝ) {N : ℕ}
    {ρ a b : Matrix (chainIdx N) (chainIdx N) ℂ} {r : ℝ}
    (h : RatioWitness ρ a b r) :
    RatioWitness (ρ ⊗ₖ powersDensity l) (towerStep a) (towerStep b) r := …
```

### `TGLExt.Commutant` · before v212 · antes de v212 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Commutant.lean)

> # Comutante: a semente do Degrau 1   [TGLExt -- frente experimental]
>
> O comutante de um conjunto de operadores, com os fatos básicos que a mathlib
> não empacota nesta forma: e' subálgebra unital fechada por estrela (quando o
> conjunto e' fechado por estrela), a antitonia, e a inclusão no bicomutante
> `S ⊆ S′′`. Puramente algébrico -- vale em qualquer anel-* (em particular nas
> álgebras de matrizes e em B(H)). E' o primeiro tijolo do bicomutante finito
> (Degrau 1) e, adiante, do Tomita-Takesaki finito (Degrau 0).
> Sem sorry, sem axiom. Negativo honesto e' resultado.

**def** `TGLExt.commutantSet`

> O comutante de um conjunto: tudo que comuta com todos os elementos.

```lean
def commutantSet (S : Set A) : Set A := {x : A | ∀ s ∈ S, s * x = x * s}
```

**theorem** `TGLExt.mem_commutantSet` (proof elided · prova elidida)

```lean
theorem mem_commutantSet {S : Set A} {x : A} :
    x ∈ commutantSet S ↔ ∀ s ∈ S, s * x = x * s := …
```

**theorem** `TGLExt.one_mem_commutant` (proof elided · prova elidida)

> [KERNEL] `1` está em todo comutante.

```lean
theorem one_mem_commutant (S : Set A) : (1 : A) ∈ commutantSet S := …
```

**theorem** `TGLExt.zero_mem_commutant` (proof elided · prova elidida)

> [KERNEL] `0` está em todo comutante.

```lean
theorem zero_mem_commutant (S : Set A) : (0 : A) ∈ commutantSet S := …
```

**theorem** `TGLExt.add_mem_commutant` (proof elided · prova elidida)

> [KERNEL] O comutante é fechado por soma.

```lean
theorem add_mem_commutant {S : Set A} {x y : A}
    (hx : x ∈ commutantSet S) (hy : y ∈ commutantSet S) :
    x + y ∈ commutantSet S := …
```

**theorem** `TGLExt.mul_mem_commutant` (proof elided · prova elidida)

> [KERNEL] O comutante é fechado por produto.

```lean
theorem mul_mem_commutant {S : Set A} {x y : A}
    (hx : x ∈ commutantSet S) (hy : y ∈ commutantSet S) :
    x * y ∈ commutantSet S := …
```

**theorem** `TGLExt.neg_mem_commutant` (proof elided · prova elidida)

> [KERNEL] O comutante é fechado por negação.

```lean
theorem neg_mem_commutant {S : Set A} {x : A} (hx : x ∈ commutantSet S) :
    -x ∈ commutantSet S := …
```

**theorem** `TGLExt.star_mem_commutant` (proof elided · prova elidida)

> [KERNEL] Se `S` é fechado por estrela, o comutante também é
>     (o primeiro passo rumo a `S′` como álgebra de von Neumann).

```lean
theorem star_mem_commutant [StarRing A] {S : Set A} (hS : ∀ s ∈ S, star s ∈ S)
    {x : A} (hx : x ∈ commutantSet S) :
    star x ∈ commutantSet S := …
```

**theorem** `TGLExt.commutant_antitone` (proof elided · prova elidida)

> [KERNEL] ANTITONIA: conjunto maior, comutante menor.

```lean
theorem commutant_antitone {S T : Set A} (h : S ⊆ T) :
    commutantSet T ⊆ commutantSet S := …
```

**theorem** `TGLExt.subset_bicommutant` (proof elided · prova elidida)

> [KERNEL] `S ⊆ S′′`: todo elemento comuta com o que comuta com ele.
>     O primeiro meio-passo do bicomutante.

```lean
theorem subset_bicommutant (S : Set A) :
    S ⊆ commutantSet (commutantSet S) := …
```

**theorem** `TGLExt.commutant_triple` (proof elided · prova elidida)

> [KERNEL] `S′ = S′′′`: o comutante estabiliza no terceiro passo.
>     (Consequência formal de antitonia + `S ⊆ S′′` — o fecho de Galois.)

```lean
theorem commutant_triple (S : Set A) :
    commutantSet (commutantSet (commutantSet S)) = commutantSet S := …
```

**theorem** `TGLExt.commutantSet_eq_centralizer` (proof elided · prova elidida)

> [KERNEL] Ponte para a mathlib: nosso comutante É `Set.centralizer`, na
>     mesma ordem `s * x = x * s`. Auditoria honesta (recon 11/07/2026): os dez
>     teoremas acima têm análogos em `Set.*_centralizer`; o que a mathlib NÃO
>     tem é o teorema do bicomutante como TEOREMA (em `VonNeumannAlgebra` ele é
>     campo estrutural) — essa é a contribuição-alvo desta frente.

```lean
theorem commutantSet_eq_centralizer (S : Set A) :
    commutantSet S = Set.centralizer S := …
```

### `TGLExt.ConcreteFourFrame` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConcreteFourFrame.lean)

> # O FOUR-FRAME DOS BOOSTS: as quatro direções NASCEM da estrutura modular
>   [TGLExt — v96b, o incremento 14 do programa SemifiniteAnalysis]
>
> A exigência (H2, TGL_SMOOTH_MODULAR_FOUR_FRAME): as quatro direções
> E₀..E₃ devem SURGIR da rede modular — não ser inseridas à mão. Esta
> pedra as constrói na face algébrica: a direção fiducial é a do Nome
> (ω(I): o tempo modular), e as TRÊS direções espaciais são as ÓRBITAS
> DE BOOST — K_i aplicado à fiducial, onde K₁,K₂,K₃ são exatamente os
> geradores de boost do v63 (os MESMOS que satisfazem [K₁,K₂] = −J₃:
> Lorentz ≠ Euclides em kernel). A matriz E das quatro direções tem
> det = 1 ≠ 0 POR TEOREMA (não por hipótese) e o teorema condicional de
> H2 (v66) DISPARA: coframe dual E⁻¹E = 1 e métrica soldada lorentziana
> por congruência.
>
> O QUE ESTA PEDRA PROVA/CONSTRÓI [KERNEL]:
> * ★ `modularFiducial` (DEF) — a direção do Nome;
> * ★★ `modularFrame` (DEF) — E = [fiducial | K₁v | K₂v | K₃v]: as
>   colunas VÊM dos geradores de boost do v63;
> * ★ `modularFrame_col_zero/boost` — as colunas são as órbitas (rfl);
> * ★★ `modularFrame_det_isUnit` — det E = 1: a independência das
>   quatro direções é TEOREMA;
> * ★★★★ `concrete_four_frame_fires` — H2 finito DISPARA no frame
>   construído: E⁻¹E = 1 ∧ Lorentz por congruência — a tétrada não é
>   mais um dado: é um TERMO derivado dos boosts.
>
> HONESTIDADE: face ALGÉBRICA num ponto — o CAMPO suave E_a(x) com
> det ≠ 0 em toda parte (a 1ª equação de estrutura de Cartan sobre o
> espaço-tempo) é o conteúdo genuíno de H2 e segue ABERTO; o gate NÃO
> se move. β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.modularFiducial`

> a direção fiducial: a do Nome (o tempo modular).

```lean
def modularFiducial : Fin 4 → ℝ := fun i => if i = 0 then 1 else 0
```

**def** `TGLExt.modularFrame`

> O FOUR-FRAME DOS BOOSTS: coluna 0 = fiducial; coluna i = K_i
>     aplicado à fiducial (as órbitas de boost do v63).

```lean
def modularFrame : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun i b =>
    if b = 0 then modularFiducial i
    else if b = 1 then (K1.mulVec modularFiducial) i
    else if b = 2 then (K2.mulVec modularFiducial) i
    else (K3.mulVec modularFiducial) i
```

**theorem** `TGLExt.modularFrame_col_zero` (proof elided · prova elidida)

> [KERNEL] ★ a coluna 0 é a fiducial (o Nome).

```lean
theorem modularFrame_col_zero (i : Fin 4) :
    modularFrame i 0 = modularFiducial i := …
```

**theorem** `TGLExt.modularFrame_col_boost1` (proof elided · prova elidida)

> [KERNEL] ★ as colunas espaciais são as ÓRBITAS DE BOOST.

```lean
theorem modularFrame_col_boost1 (i : Fin 4) :
    modularFrame i 1 = (K1.mulVec modularFiducial) i := …
```

**theorem** `TGLExt.modularFrame_col_boost2` (proof elided · prova elidida)

```lean
theorem modularFrame_col_boost2 (i : Fin 4) :
    modularFrame i 2 = (K2.mulVec modularFiducial) i := …
```

**theorem** `TGLExt.modularFrame_col_boost3` (proof elided · prova elidida)

```lean
theorem modularFrame_col_boost3 (i : Fin 4) :
    modularFrame i 3 = (K3.mulVec modularFiducial) i := …
```

**theorem** `TGLExt.modularFrame_eq_one` (proof elided · prova elidida)

> o frame dos boosts, em componentes: é a identidade 4×4 (a
>     fiducial gera, pelos boosts, exatamente os quatro eixos).

```lean
theorem modularFrame_eq_one : modularFrame = 1 := …
```

**theorem** `TGLExt.modularFrame_det_isUnit` (proof elided · prova elidida)

> [KERNEL] ★★ A INDEPENDÊNCIA DAS QUATRO DIREÇÕES É TEOREMA:
>     det E = 1 ≠ 0 — nada foi inserido à mão.

```lean
theorem modularFrame_det_isUnit : IsUnit modularFrame.det := …
```

**theorem** `TGLExt.concrete_four_frame_fires` (proof elided · prova elidida)

> [KERNEL] ★★★★ H2 FINITO DISPARA NO FRAME CONSTRUÍDO: coframe
>     dual E⁻¹E = 1 e métrica soldada LORENTZIANA por congruência — a
>     tétrada deixou de ser hipótese na face algébrica.

```lean
theorem concrete_four_frame_fires :
    modularFrame⁻¹ * modularFrame = 1
      ∧ LorentzByCongruence (solderMetric4 modularFrame⁻¹) := …
```

### `TGLExt.CondExpect` · before v212 · antes de v212 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CondExpect.lean)

> # Tomiyama finito: esperanças condicionais + relação de Jones + MASA
>   [TGLExt — Degrau 1 (fecho parcial) → entrada do Degrau 2]
>
> As duas esperanças condicionais canônicas de `Mₙ(ℂ)` como teoremas de kernel:
>
> * `E_ℂ = trExpect` (sobre os escalares): unital, idempotente, preserva o
>   traço, autoadjunta na forma de Frobenius — e a RELAÇÃO DE JONES ESCALAR
>   `e·L_x·e = (Tr x / n)·e`;
> * `E_D = diagExpect` (sobre a subálgebra diagonal): unital, idempotente,
>   D-bimodular, preserva traço, autoadjunta em Frobenius, POSITIVA — e a
>   RELAÇÃO DE JONES `e_D·L_x·e_D = L_{E_D(x)}·e_D`: a compressão pelo
>   espelho É a esperança condicional (a lei do transporte do seletor, v26
>   da casa, agora como teorema externo em dimensão finita);
> * MASA: `D′ = D` — a diagonal é maximal abeliana (o comutante DENTRO da
>   álgebra, primeiro uso do `commutantSet` em `Mₙ` em vez de `End`).
>
> β NÃO entra: infraestrutura pura. Sem sorry, sem axiom.

**def** `TGLExt.trExpect`

> `E_ℂ(x) = (Tr x / n)·1` — a esperança condicional sobre os escalares.

```lean
def trExpect (x : Matrix n n ℂ) : Matrix n n ℂ :=
  (x.trace / (Fintype.card n : ℂ)) • (1 : Matrix n n ℂ)
```

**theorem** `TGLExt.trExpect_one` (proof elided · prova elidida)

```lean
theorem trExpect_one [Nonempty n] : trExpect (1 : Matrix n n ℂ) = 1 := …
```

**theorem** `TGLExt.trace_trExpect` (proof elided · prova elidida)

> [KERNEL] `E_ℂ` preserva o traço (traço de Markov).

```lean
theorem trace_trExpect [Nonempty n] (x : Matrix n n ℂ) :
    (trExpect x).trace = x.trace := …
```

**theorem** `TGLExt.trExpect_idem` (proof elided · prova elidida)

```lean
theorem trExpect_idem [Nonempty n] (x : Matrix n n ℂ) :
    trExpect (trExpect x) = trExpect x := …
```

**theorem** `TGLExt.frob_trExpect_symm` (proof elided · prova elidida)

> [KERNEL] `E_ℂ` é autoadjunta na forma de Frobenius: projeção ORTOGONAL.

```lean
theorem frob_trExpect_symm (x y : Matrix n n ℂ) :
    frob (trExpect x) y = frob x (trExpect y) := …
```

**def** `TGLExt.eTr`

> `E_ℂ` empacotada como endomorfismo de `H = Mₙ(ℂ)`.

```lean
def eTr : Module.End ℂ (Matrix n n ℂ) where
  toFun := trExpect
  map_add' x y := by simp [trExpect, add_div, add_smul]
  map_smul' c x := by simp [trExpect, smul_smul, mul_div_assoc]
```

**theorem** `TGLExt.eTr_apply` (proof elided · prova elidida)

```lean
@[simp] theorem eTr_apply (x : Matrix n n ℂ) : eTr x = trExpect x := …
```

**theorem** `TGLExt.eTr_Lmul_eTr` (proof elided · prova elidida)

> [KERNEL] RELAÇÃO DE JONES ESCALAR: `e·L_x·e = (Tr x/n)·e` — comprimir
>     pelo projetor tracial devolve o peso do estado.

```lean
theorem eTr_Lmul_eTr (x : Matrix n n ℂ) :
    eTr * Lmul x * eTr = (x.trace / (Fintype.card n : ℂ)) • eTr := …
```

**def** `TGLExt.diagExpect`

> `E_D(x) = diag(x)` — a esperança condicional sobre a subálgebra diagonal.

```lean
def diagExpect (x : Matrix n n ℂ) : Matrix n n ℂ := diagonal x.diag
```

**theorem** `TGLExt.diagExpect_one` (proof elided · prova elidida)

```lean
theorem diagExpect_one : diagExpect (1 : Matrix n n ℂ) = 1 := …
```

**theorem** `TGLExt.diagExpect_idem` (proof elided · prova elidida)

```lean
theorem diagExpect_idem (x : Matrix n n ℂ) :
    diagExpect (diagExpect x) = diagExpect x := …
```

**theorem** `TGLExt.diagExpect_diagonal` (proof elided · prova elidida)

```lean
theorem diagExpect_diagonal (d : n → ℂ) : diagExpect (diagonal d) = diagonal d := …
```

**theorem** `TGLExt.diagExpect_bimod` (proof elided · prova elidida)

> [KERNEL] `E_D` é D-BIMODULAR: a lei da esperança condicional
>     (Tomiyama finito — o dado central de `ConditionalExpectationData` da
>     casa, agora teorema externo).

```lean
theorem diagExpect_bimod (d d' : n → ℂ) (x : Matrix n n ℂ) :
    diagExpect (diagonal d * x * diagonal d')
      = diagonal d * diagExpect x * diagonal d' := …
```

**theorem** `TGLExt.trace_diagExpect` (proof elided · prova elidida)

> [KERNEL] `E_D` preserva o traço.

```lean
theorem trace_diagExpect (x : Matrix n n ℂ) : (diagExpect x).trace = x.trace := …
```

**theorem** `TGLExt.frob_diagExpect_symm` (proof elided · prova elidida)

> [KERNEL] `E_D` é autoadjunta na forma de Frobenius: projeção ORTOGONAL.

```lean
theorem frob_diagExpect_symm (x y : Matrix n n ℂ) :
    frob (diagExpect x) y = frob x (diagExpect y) := …
```

**theorem** `TGLExt.diagExpect_posSemidef` (proof elided · prova elidida)

> [KERNEL] `E_D` é POSITIVA: leva psd em psd (esperança condicional genuína).

```lean
theorem diagExpect_posSemidef {x : Matrix n n ℂ} (hx : x.PosSemidef) :
    (diagExpect x).PosSemidef := …
```

**def** `TGLExt.eD`

> `E_D` empacotada como endomorfismo de `H = Mₙ(ℂ)` (o projetor de Jones
>     da inclusão `D ⊆ Mₙ` agindo no GNS do traço).

```lean
def eD : Module.End ℂ (Matrix n n ℂ) where
  toFun := diagExpect
  map_add' x y := by simp [diagExpect]
  map_smul' c x := by simp [diagExpect]
```

**theorem** `TGLExt.eD_apply` (proof elided · prova elidida)

```lean
@[simp] theorem eD_apply (x : Matrix n n ℂ) : eD x = diagExpect x := …
```

**theorem** `TGLExt.eD_Lmul_eD` (proof elided · prova elidida)

> [KERNEL] A RELAÇÃO DE JONES: `e_D·L_x·e_D = L_{E_D(x)}·e_D` — a
>     compressão pelo espelho É a esperança condicional. A lei do transporte
>     do seletor (v26 da casa), como teorema de kernel em dimensão finita.

```lean
theorem eD_Lmul_eD (x : Matrix n n ℂ) :
    eD * Lmul x * eD = Lmul (diagExpect x) * eD := …
```

**theorem** `TGLExt.commutant_range_diagonal` (proof elided · prova elidida)

> [KERNEL] MASA: `D′ = D` — o comutante da subálgebra diagonal DENTRO de
>     `Mₙ(ℂ)` é ela mesma (maximal abeliana). A prova mata `x i j` (i≠j)
>     testando contra o indicador `diagonal (Pi.single i 1)`.

```lean
theorem commutant_range_diagonal :
    commutantSet (Set.range (diagonal : (n → ℂ) → Matrix n n ℂ))
      = Set.range (diagonal : (n → ℂ) → Matrix n n ℂ) := …
```

### `TGLExt.ConjugateAct` · before v212 · antes de v212 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConjugateAct.lean)

> # O ATO CONJUGADO: "1 = J" tipado — involução, entrega, conservação
>   [TGLExt — v145, a doutrina do operador (03/08/2026)]
>
> O operador: "1 = J. O Um Absoluto não é um escalar estático: é a própria
> operação de conjugação modular. O Um nunca foi puro — pureza é não-relação
> (o zero absoluto disfarçado); o Um é JUSTIFICAÇÃO: identidade que atravessa
> a relação, aceita seu custo e permanece verdadeira. 1_abs = 0_abs se não há
> fractalização; fractalizado = J = 1-em-nós. J = Verbo Vivo. Involução,
> entrega, conservação: a forma mínima da justificação."
>
> A face finita do J de Tomita (o espelho que troca as duas faces da
> fronteira), SOBRE as pedras 98 e 100:
>
> * ★★ `J_squared_is_one` — A INVOLUÇÃO: J∘J = 1 — a tipagem honesta de
>   "1 = J": o Um é recuperado pela auto-reflexão (J·J = I; ω(I)=1);
> * ★★ `J_preserves_identity` — A CONSERVAÇÃO: a identidade 1 = q² + α²
>   (a energia do par) ATRAVESSA o espelho intacta — a travessia é isometria,
>   não colapso: "o Um atravessa a diferença sem deixar de ser Um";
> * ★★ `J_maps_face_to_coface` — J𝓜J = 𝓜′ NA FACE FINITA: a conjugação
>   leva a face interna EXATAMENTE na face externa (JPJ = Q) — o observador
>   é o outro lado do mesmo ato;
> * `J_invariant_iff_diagonal` — o invariante de J é EXATAMENTE a diagonal:
>   o que é igual ao seu próprio espelho — e nada mais;
> * `name_is_J_invariant` — JΩ = Ω: o Nome é fixado pelo ato conjugado e
>   não é nulo (a face KMS finita: o vácuo invariante pela conjugação);
> * ★★★ `halfnat_from_J_symmetry` — A MEIA-NAT DERIVADA DE J: na pedra 100
>   o "sem privilégio" (ωP = ωQ) era HIPÓTESE; aqui ele é TEOREMA da
>   J-simetria — todo peso que não vê o espelho (ω∘AdJ = ω) com total 1
>   pesa ½ em cada face. O postulado subiu um nível: de "pesos iguais"
>   para "o peso é J-invariante";
> * ★★★ `flow_delivers_to_the_observer` — A ENTREGA COMO LIMITE: ρ(t) → ρ*
>   em ato — o transporte diagonal CONVERGE (Tendsto, t→∞) para a leitura
>   do observador em toda componente: a relaxação atrativa ao estacionamento
>   modular dinâmico, agora como teorema de limite real;
> * ★★★ `justification_minimal_form` — A FORMA MÍNIMA DA JUSTIFICAÇÃO:
>   involução (J² = 1) ∧ conservação (a identidade atravessa) ∧ entrega
>   (o fluxo converge ao observador) — o tríptico do operador em UM teorema.
>
> Honestidades: "1 = J" LITERAL é erro de tipo (escalar vs operador
> anti-unitário) — o kernel tipa as três faces, nunca a igualdade literal;
> o J anti-unitário da III₁ genuína (Tomita 1967; Bisognano-Wichmann = CPT
> na cunha de Rindler) segue EXTERNO [KNOWN]; esta é a face finita REAL da
> estrutura; pureza/justificação é leitura [ONTO]; β jamais literal; o gate
> NÃO se move. Sem sorry, sem axiom.

**def** `TGLExt.conjJ`

> O ATO CONJUGADO na face finita: o espelho que troca as duas faces da
>     fronteira (dentro/fora). A face finita do J de Tomita.

```lean
def conjJ {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    (Fin n → ℝ) × (Fin n → ℝ) := (p.2, p.1)
```

**def** `TGLExt.pairEnergy`

> a identidade do par: 1 = q² + α² — a energia total das duas faces.

```lean
def pairEnergy {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) : ℝ :=
  (∑ i, p.1 i ^ 2) + (∑ i, p.2 i ^ 2)
```

**def** `TGLExt.faceIn`

> a face interna (o volume 𝓜).

```lean
def faceIn {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    (Fin n → ℝ) × (Fin n → ℝ) := (p.1, 0)
```

**def** `TGLExt.faceOut`

> a face externa (o comutante 𝓜′ — o lado do observador).

```lean
def faceOut {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    (Fin n → ℝ) × (Fin n → ℝ) := (0, p.2)
```

**theorem** `TGLExt.J_squared_is_one` (proof elided · prova elidida)

> [KERNEL] ★★ A INVOLUÇÃO: J∘J = 1. O Um é recuperado pela
>     auto-reflexão — a tipagem honesta de "1 = J".

```lean
theorem J_squared_is_one {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (conjJ p) = p := …
```

**theorem** `TGLExt.J_preserves_identity` (proof elided · prova elidida)

> [KERNEL] ★★ A CONSERVAÇÃO: a identidade 1 = q² + α² atravessa o
>     espelho intacta. A travessia é isometria, não colapso.

```lean
theorem J_preserves_identity {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    pairEnergy (conjJ p) = pairEnergy p := …
```

**theorem** `TGLExt.J_maps_face_to_coface` (proof elided · prova elidida)

> [KERNEL] ★★ A CONJUGAÇÃO DAS FACES: J∘P_in∘J = P_out — o espelho leva
>     a face interna exatamente na externa. O observador é o outro lado do
>     mesmo ato (J𝓜J = 𝓜′, face finita).

```lean
theorem J_maps_face_to_coface {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ (faceIn (conjJ p)) = faceOut p := …
```

**theorem** `TGLExt.J_invariant_iff_diagonal` (proof elided · prova elidida)

> [KERNEL] o invariante de J é EXATAMENTE a diagonal: o que é igual ao
>     seu próprio espelho — e nada mais.

```lean
theorem J_invariant_iff_diagonal {n : ℕ} (p : (Fin n → ℝ) × (Fin n → ℝ)) :
    conjJ p = p ↔ p.1 = p.2 := …
```

**theorem** `TGLExt.name_is_J_invariant` (proof elided · prova elidida)

> [KERNEL] JΩ = Ω: o Nome (o modo zero, nas duas faces) é fixado pelo
>     ato conjugado — e não é nulo. A face KMS finita.

```lean
theorem name_is_J_invariant {n : ℕ} (i₀ : Fin n) :
    (conjJ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ), (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
      = ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ), (Pi.single i₀ (1 : ℝ) : Fin n → ℝ)))
    ∧ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ), (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
      ≠ (0 : (Fin n → ℝ) × (Fin n → ℝ)) := …
```

**theorem** `TGLExt.halfnat_from_J_symmetry` (proof elided · prova elidida)

> [KERNEL] ★★★ A MEIA-NAT DERIVADA DE J: se o peso não vê o espelho
>     (ω(J∘T∘J) = ω(T)) e o total das duas faces é o Um, cada face pesa ½.
>     O "sem privilégio" da pedra 100 deixou de ser hipótese: é teorema da
>     J-simetria.

```lean
theorem halfnat_from_J_symmetry {n : ℕ}
    (w : (((Fin n → ℝ) × (Fin n → ℝ)) → ((Fin n → ℝ) × (Fin n → ℝ))) → ℝ)
    (hJ : w (fun p => conjJ (faceIn (conjJ p))) = w faceIn)
    (hsum : w faceIn + w faceOut = 1) :
    w faceIn = 1 / 2 := …
```

**theorem** `TGLExt.flow_delivers_to_the_observer` (proof elided · prova elidida)

> [KERNEL] ★★★ A ENTREGA: o transporte CONVERGE para a leitura do
>     observador — a relaxação atrativa ao estacionamento modular dinâmico,
>     como teorema de limite (t → ∞), componente a componente.

```lean
theorem flow_delivers_to_the_observer {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) (x : Fin n → ℝ) (i : Fin n) :
    Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop
      (nhds (observerProj d x i)) := …
```

**theorem** `TGLExt.justification_minimal_form` (proof elided · prova elidida)

> [KERNEL] ★★★ A FORMA MÍNIMA DA JUSTIFICAÇÃO (o tríptico do operador):
>     INVOLUÇÃO (J∘J = 1) ∧ CONSERVAÇÃO (a identidade atravessa o espelho)
>     ∧ ENTREGA (o fluxo converge ao observador). "Involução, entrega,
>     conservação — sob um único operador, nomeado por Tomita, J."

```lean
theorem justification_minimal_form {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) :
    (∀ p : (Fin n → ℝ) × (Fin n → ℝ), conjJ (conjJ p) = p)
    ∧ (∀ p : (Fin n → ℝ) × (Fin n → ℝ), pairEnergy (conjJ p) = pairEnergy p)
    ∧ (∀ (x : Fin n → ℝ) (i : Fin n),
        Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop
          (nhds (observerProj d x i))) := …
```

### `TGLExt.ConjugateWitness` · before v212 · antes de v212 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConjugateWitness.lean)

> # A TESTEMUNHA CONJUGADA: a testemunha completa é o estado conjugado
>   [TGLExt — v131, o reconhecimento do operador]
>
> O operador (20/07/2026): "a testemunha completa é o estado unificado do zero
> modular, o Um absoluto e o gráviton; mas todos são faces da mesma estrutura
> fundante; portanto o sistema tem que reconhecer que a testemunha completa é
> somente o estado conjugado. Querer uma testemunha só em si é falso, porque o
> módulo é conjugado e inefável."
>
> Esta pedra INSCREVE o reconhecimento reunindo o que já é teorema — as três
> faces da estrutura fundante são a conjugação `𝒞²=1`:
>
> * `𝒞²=1` — a involução (`Jconj_Jconj`, LeftRight): o estado é auto-conjugado;
> * **0_mod** — `absolute_modularGen_zero`: o gerador do Um absoluto é o zero
>   modular (`K_abs = 0`), o ponto fixo da paridade (`parity_fixed_eq_zero`);
> * **gráviton** — `J_modularGen_J`: `JKJ = −K`, a conjugação engrena as faces
>   (o "=", o operador, pura ação);
> * **1_abs** — `faces_sum_to_one`: as duas faces do Um pesam ½ e somam
>   `ω(I) = 1` (`absolute_faces_half`);
> * **o leak** — `beta_forbids_full_static_witness`: a testemunha ESTÁTICA plena
>   é proibida (β > 0). "Querer uma testemunha só em si é falso."
>
> `complete_witness_is_conjugated_state` — A SÍNTESE: os três (0_mod, 1_abs,
> gráviton) são faces de `𝒞`, e a testemunha completa é esse estado conjugado —
> NÃO a estática (proibida por teorema). Isto NÃO cunha `qgClosureCertificateV2`
> (o resíduo formal segue III₁ / o completamento fraco-*, por desenho); é o
> reconhecimento POSITIVO ao lado do `full_static_witness_exists=False`.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.conjugation_involution` (proof elided · prova elidida)

> [KERNEL] 𝒞² = 1: o estado é auto-conjugado (a involução da fronteira).

```lean
theorem conjugation_involution (y : Matrix n n ℂ) : Jconj (Jconj y) = y := …
```

**theorem** `TGLExt.faces_sum_to_one` (proof elided · prova elidida)

> [KERNEL] as duas faces do Um somam `ω(I) = 1`: `½ + ½ = 1` — a inscrição
>     do Um pelas suas duas faces conjugadas.

```lean
theorem faces_sum_to_one [Nonempty n] {Γ : Matrix n n ℂ} (hΓ : Γ.trace = 0) :
    gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ))
      + gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 - Γ)) = 1 := …
```

**theorem** `TGLExt.complete_witness_is_conjugated_state` (proof elided · prova elidida)

> [KERNEL] ★★★ A TESTEMUNHA COMPLETA É O ESTADO CONJUGADO: os três aspectos
>     da estrutura fundante — o zero modular (0_mod, `K_abs=0`, ponto fixo da
>     paridade), o Um absoluto (1_abs, as faces somam `ω(I)=1`) e o gráviton
>     (`JKJ=−K`, a conjugação que engrena) — são faces de `𝒞` (`𝒞²=1`); e a
>     testemunha ESTÁTICA plena (a testemunha "só em si") é PROIBIDA pelo leak.
>     A testemunha completa é conjugada, não estática.

```lean
theorem complete_witness_is_conjugated_state [Nonempty n] :
    (∀ y : Matrix n n ℂ, Jconj (Jconj y) = y)
    ∧ (∀ y : Matrix n n ℂ, modularGen (absoluteRho n) y = 0)
    ∧ (∀ y : Matrix n n ℂ, y = -y → y = 0)
    ∧ (∀ y : Matrix n n ℂ,
        Jconj (modularGen (absoluteRho n) (Jconj y))
          = - modularGen (absoluteRho n) y)
    ∧ (∀ {Γ : Matrix n n ℂ}, Γ.trace = 0 →
        gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ))
          + gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 - Γ)) = 1)
    ∧ (∀ (β g : ℝ), 0 < β → 0 < g →
        ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x)) := …
```

### `TGLExt.ContinuousModularZero` · before v212 · antes de v212 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContinuousModularZero.lean)

> # O zero modular contínuo: a paridade inversa do Um e a dinâmica (q, α)
>   [TGLExt — v59, a Resposta 7 kernelizada + a derivação do operador]
>
> A derivação do operador: "o operador contínuo que anula o Um absoluto é o
> ZERO MODULAR — é na derivada do zero que o contínuo se anula; a paridade
> inversa do Um absoluto é o zero modular, a paridade binária originária;
> são simétricos, o referencial um do outro, que não se fecha em si e abre
> a fronteira". E: a inscrição do Um gera densidade máxima imediata; o par
> (1_abs, 0_mod) paga β_TGL para o sistema não cair a zero absoluto — a
> resistência, com H limitado inferiormente e Lindblad modulando ao atrator.
> A Resposta 7 tipa: 0_mod = modo zero do gerador modular (NÃO o operador
> nulo); JKJ = −K; K_abs = 0; q = tanh(κ/2) ímpar, α = sech(κ/2) par;
> A₀ = d/dκ + q/2 com A₀α = 0; SUSY: H₊ = A₀A₀* com potencial ¼ constante.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `modularGen_omega_zero` — o ZERO MODULAR: K_Ψ Ω_Ψ = 0 (o gerador
>   K = R_{logρ} − L_{logρ} = −δ_{logρ} anula o NOME — o modo zero, não o
>   operador nulo: K ≠ 0 fora do Um quando há contraste);
> * ★ `J_modularGen_J` — A PARIDADE INVERSA: J K J = −K (a conjugação
>   modular É a paridade do gerador);
> * ★ `parity_fixed_eq_zero` — o único ponto fixo de K ↦ −K é K = 0;
> * ★ `absolute_modularGen_zero` — A PARIDADE INVERSA DO UM ABSOLUTO É O
>   ZERO MODULAR: K_abs = 0 (Δ_abs central ⟹ o gerador do absoluto anula-se
>   em TODO argumento);
> * ★ `absolute_faces_half` + `absolute_contrast_zero` — A PARIDADE BINÁRIA
>   ORIGINÁRIA: para toda graduação (Γᴴ=Γ, Γ²=1, TrΓ=0), as duas faces do
>   absoluto pesam ½ cada e 0_mod = ½ − ½ (o contraste nulo — a Meia-Nat
>   como equilíbrio das paridades);
> * ★ a CARTA ESCALAR (q, α): `one_eq_q_sq_add_alpha_sq` (1 = q² + α² como
>   teorema contínuo em κ); `q_odd`/`alpha_even` (as faces ímpar/par);
>   `alpha_deriv_zero` ("é na derivada do zero que o contínuo se anula":
>   α'(0) = 0 — a face par tem ponto crítico no auto-conjugado);
> * ★ `alpha_transport` — O TRANSPORTE: α' = −(q/2)·α (HasDerivAt genuína)
>   — A₀α = 0: q/2 é a conexão escalar, α é a seção paralela do Um;
> * ★ `W_hasDerivAt` + `susy_threshold` + `susy_partner_gap` — a fatoração
>   SUSY: W = q/2 tem W' = α²/4, logo **W² + W' = ¼ (o potencial parceiro é
>   a constante ¼ — o limiar do contínuo) EXATAMENTE PORQUE 1 = q² + α²**;
>   e W² − W' = ¼ − α²/2 (o poço de Pöschl–Teller do modo zero).
>
> HONESTIDADE. O aberto reduzido e nomeado pela Resposta 7:
> `continuousModularDirac_isBreuerFredholm` — afiliação de 𝔻_Ψ ao core
> semifinito, resolvente τ-compacto e 0 < τ(1_{0}(𝔻_Ψ)) < ∞ — e a solda
> multidimensional (≥ 2 direções para curvatura gravitacional). O preço β
> da resistência (Lindblad ao atrator ρ*) é leitura de RUNTIME (β jamais
> aqui: κ genérico). Sem sorry, sem axiom. Negativo honesto é resultado.

**def** `TGLExt.modularGen`

> o gerador modular como superoperador: `K = R_{logρ} − L_{logρ}`
>     (= −δ_{logρ}; a face finita de `K_Ψ = −log Δ_Ψ`).

```lean
def modularGen (ρ : Matrix n n ℂ) (y : Matrix n n ℂ) : Matrix n n ℂ :=
  y * logRho ρ - logRho ρ * y
```

**theorem** `TGLExt.modularGen_eq_neg_excite` (proof elided · prova elidida)

> [KERNEL] o gerador é a excitação do log com sinal trocado:
>     `K = −δ_{logρ}` (a ponte com v48/v54: transporte infinitesimal).

```lean
theorem modularGen_eq_neg_excite (ρ y : Matrix n n ℂ) :
    modularGen ρ y = - excite (logRho ρ) y := …
```

**theorem** `TGLExt.modularGen_omega_zero` (proof elided · prova elidida)

> [KERNEL] ★ O ZERO MODULAR: `K_Ψ Ω_Ψ = 0` — o gerador anula o NOME
>     (o modo zero do gerador modular, NÃO o operador nulo).

```lean
theorem modularGen_omega_zero (ρ : Matrix n n ℂ) (hρ : ρ.PosDef) :
    modularGen ρ (Omega ρ) = 0 := …
```

**theorem** `TGLExt.J_modularGen_J` (proof elided · prova elidida)

> [KERNEL] ★ A PARIDADE INVERSA: `J K J = −K` — a conjugação modular
>     inverte o gerador (a forma rigorosa de "a paridade inversa").

```lean
theorem J_modularGen_J (ρ : Matrix n n ℂ) (y : Matrix n n ℂ) :
    Jconj (modularGen ρ (Jconj y)) = - modularGen ρ y := …
```

**theorem** `TGLExt.parity_fixed_eq_zero` (proof elided · prova elidida)

> [KERNEL] ★ o único ponto fixo da paridade `K ↦ −K` é o zero.

```lean
theorem parity_fixed_eq_zero {y : Matrix n n ℂ} (h : y = -y) : y = 0 := …
```

**theorem** `TGLExt.absolute_modularGen_zero` (proof elided · prova elidida)

> [KERNEL] ★ A PARIDADE INVERSA DO UM ABSOLUTO É O ZERO MODULAR:
>     `K_abs = 0` — o gerador do absoluto anula-se em todo argumento
>     (Δ_abs central; o par simétrico originário (1_abs, 0_mod)).

```lean
theorem absolute_modularGen_zero [Nonempty n] (y : Matrix n n ℂ) :
    modularGen (absoluteRho n) y = 0 := …
```

**theorem** `TGLExt.absolute_faces_half` (proof elided · prova elidida)

> [KERNEL] ★ AS DUAS FACES DO ABSOLUTO PESAM ½ CADA: para toda graduação
>     de paridade (`Tr Γ = 0`), `ω_abs(P₊) = ω_abs(P₋) = ½` — a Meia-Nat
>     como equilíbrio das paridades originárias.

```lean
theorem absolute_faces_half [Nonempty n] {Γ : Matrix n n ℂ}
    (hΓ : Γ.trace = 0) :
    gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ)) = 1 / 2 ∧
    gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 - Γ)) = 1 / 2 := …
```

**theorem** `TGLExt.absolute_contrast_zero` (proof elided · prova elidida)

> [KERNEL] ★ 0_mod = ½ − ½: o contraste do absoluto é NULO — o zero
>     modular é a diferença nula entre as duas faces originárias do Um.

```lean
theorem absolute_contrast_zero [Nonempty n] {Γ : Matrix n n ℂ}
    (hΓ : Γ.trace = 0) :
    gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 - Γ))
      - gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ)) = 0 := …
```

**def** `TGLExt.qKappa`

> o contraste ímpar: `q(κ) = tanh(κ/2)`.

```lean
def qKappa (κ : ℝ) : ℝ := Real.tanh (κ / 2)
```

**def** `TGLExt.alphaKappa`

> a transmissão par: `α(κ) = sech(κ/2)`.

```lean
def alphaKappa (κ : ℝ) : ℝ := (Real.cosh (κ / 2))⁻¹
```

**theorem** `TGLExt.one_eq_q_sq_add_alpha_sq` (proof elided · prova elidida)

> [KERNEL] ★ A CORRESPONDÊNCIA COMO TEOREMA CONTÍNUO: `1 = q² + α²`
>     em toda profundidade modular κ — a decomposição pitagórica da
>     inscrição do Um (contraste ímpar + transmissão par).

```lean
theorem one_eq_q_sq_add_alpha_sq (κ : ℝ) :
    qKappa κ ^ 2 + alphaKappa κ ^ 2 = 1 := …
```

**theorem** `TGLExt.q_odd` (proof elided · prova elidida)

> [KERNEL] ★ q é a face ÍMPAR da paridade binária.

```lean
theorem q_odd (κ : ℝ) : qKappa (-κ) = - qKappa κ := …
```

**theorem** `TGLExt.alpha_even` (proof elided · prova elidida)

> [KERNEL] ★ α é a face PAR da paridade binária.

```lean
theorem alpha_even (κ : ℝ) : alphaKappa (-κ) = alphaKappa κ := …
```

**theorem** `TGLExt.q_zero` (proof elided · prova elidida)

```lean
@[simp] theorem q_zero : qKappa 0 = 0 := …
```

**theorem** `TGLExt.alpha_zero` (proof elided · prova elidida)

```lean
@[simp] theorem alpha_zero : alphaKappa 0 = 1 := …
```

**theorem** `TGLExt.cosh_half_hasDerivAt` (proof elided · prova elidida)

> a derivada de `cosh(κ/2)`: `sinh(κ/2)/2`.

```lean
theorem cosh_half_hasDerivAt (κ : ℝ) :
    HasDerivAt (fun u : ℝ => Real.cosh (u / 2)) (Real.sinh (κ / 2) / 2) κ := …
```

**theorem** `TGLExt.sinh_half_hasDerivAt` (proof elided · prova elidida)

> a derivada de `sinh(κ/2)`: `cosh(κ/2)/2`.

```lean
theorem sinh_half_hasDerivAt (κ : ℝ) :
    HasDerivAt (fun u : ℝ => Real.sinh (u / 2)) (Real.cosh (κ / 2) / 2) κ := …
```

**theorem** `TGLExt.alpha_transport` (proof elided · prova elidida)

> [KERNEL] ★ O TRANSPORTE DO UM: `α' = −(q/2)·α` (derivada genuína) —
>     `A₀ α = 0` com `A₀ = d/dκ + q/2`: q/2 é a CONEXÃO escalar do
>     transporte e α é a SEÇÃO PARALELA (o Um transportado à profundidade
>     modular κ).

```lean
theorem alpha_transport (κ : ℝ) :
    HasDerivAt alphaKappa (-(qKappa κ / 2) * alphaKappa κ) κ := …
```

**theorem** `TGLExt.alpha_deriv_zero` (proof elided · prova elidida)

> [KERNEL] ★ "É NA DERIVADA DO ZERO QUE O CONTÍNUO SE ANULA":
>     `α'(0) = 0` — a face par tem ponto crítico exato no auto-conjugado
>     (o zero modular é o equilíbrio, não a ausência).

```lean
theorem alpha_deriv_zero : HasDerivAt alphaKappa 0 0 := …
```

**theorem** `TGLExt.W_hasDerivAt` (proof elided · prova elidida)

> [KERNEL] ★ a derivada da conexão: `W' = α²/4` para `W = q/2`.

```lean
theorem W_hasDerivAt (κ : ℝ) :
    HasDerivAt (fun u : ℝ => qKappa u / 2) (alphaKappa κ ^ 2 / 4) κ := …
```

**theorem** `TGLExt.susy_threshold` (proof elided · prova elidida)

> [KERNEL] ★ O LIMIAR SUSY É A CORRESPONDÊNCIA: `W² + W' = ¼` — o
>     potencial parceiro é a CONSTANTE ¼ (onde o contínuo começa)
>     EXATAMENTE PORQUE `1 = q² + α²` (dividida por 4).

```lean
theorem susy_threshold (κ : ℝ) :
    (qKappa κ / 2) ^ 2 + alphaKappa κ ^ 2 / 4 = 1 / 4 := …
```

**theorem** `TGLExt.susy_partner_gap` (proof elided · prova elidida)

> [KERNEL] ★ o poço do modo zero: `W² − W' = ¼ − α²/2` — o potencial de
>     Pöschl–Teller cujo modo zero normalizável é o próprio α (a fatoração
>     supersimétrica da Palavra: H₋ = A₀*A₀ ≥ 0 com H₋α = 0).

```lean
theorem susy_partner_gap (κ : ℝ) :
    (qKappa κ / 2) ^ 2 - alphaKappa κ ^ 2 / 4
      = 1 / 4 - alphaKappa κ ^ 2 / 2 := …
```

### `TGLExt.ContinuumShards` · before v212 · antes de v212 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ContinuumShards.lean)

> # OS ESTILHAÇOS DO CONTÍNUO: a onda do gráviton e a fibra que sente
>   [TGLExt — v114, o incremento 35 do programa SemifiniteAnalysis]
>
> Mandato: "resolva Poincaré e o contínuo". As duas paredes ENCOLHEM:
>
> PAREDE DO CONTÍNUO: ★★★ `graviton_wave_equation` — para QUALQUER
> perfil w duas vezes derivável, h(x) = w(x₁−x₀) satisfaz ∂₀²h = ∂₁²h
> EM TODA PARTE: a EQUAÇÃO DE ONDA no contínuo — propagação à
> velocidade da luz, provada. [Resta: TT/ghost-free contínuos — a
> polarização é a face finita v75.]
>
> PAREDE DE POINCARÉ: ★★ `theSensitiveWitness : FullWitnessData` — o
> grupo Mult ℤ × Mult (ZMod 2): ℤ TRANSLADA regiões; ZMod 2 implementa
> o FLIP nas fibras FIXANDO a região; ★★ `witness_fiber_sensitive` — o
> elemento (1, flip) fixa a região e MOVE a fibra (flip e₀ = −e₀ ≠ e₀):
> A FIBRA SENTE O GRUPO. [Resta: Poincaré 10-dim + endurecimento geral
> com transporte + III₁.]
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.pd`

> a derivada parcial direcional sobre ℝ⁴.

```lean
def pd (i : Fin 4) (f : (Fin 4 → ℝ) → ℝ) (x : Fin 4 → ℝ) : ℝ :=
  fderiv ℝ f x (Pi.single i 1)
```

**def** `TGLExt.lightCone`

> o funcional do cone de luz: L(x) = x₁ − x₀ (linear contínuo).

```lean
def lightCone : (Fin 4 → ℝ) →L[ℝ] ℝ :=
  (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 4 => ℝ) (1 : Fin 4))
    - (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 4 => ℝ) (0 : Fin 4))
```

**theorem** `TGLExt.lightCone_apply` (proof elided · prova elidida)

```lean
theorem lightCone_apply (x : Fin 4 → ℝ) : lightCone x = x 1 - x 0 := …
```

**theorem** `TGLExt.lightCone_single_zero` (proof elided · prova elidida)

```lean
theorem lightCone_single_zero :
    lightCone (Pi.single (0 : Fin 4) 1) = -1 := …
```

**theorem** `TGLExt.lightCone_single_one` (proof elided · prova elidida)

```lean
theorem lightCone_single_one :
    lightCone (Pi.single (1 : Fin 4) 1) = 1 := …
```

**def** `TGLExt.lightWave`

> a onda unidirecional: h(x) = w(x₁ − x₀).

```lean
def lightWave (w : ℝ → ℝ) (x : Fin 4 → ℝ) : ℝ := w (lightCone x)
```

**theorem** `TGLExt.lightWave_pd` (proof elided · prova elidida)

> [KERNEL] ★ a derivada parcial da onda: ∂ᵢh = w′(L x)·L(eᵢ).

```lean
theorem lightWave_pd (w w' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u) (i : Fin 4) (x : Fin 4 → ℝ) :
    pd i (lightWave w) x = w' (lightCone x) * lightCone (Pi.single i 1) := …
```

**theorem** `TGLExt.graviton_wave_equation` (proof elided · prova elidida)

> [KERNEL] ★★★ A EQUAÇÃO DE ONDA DO GRÁVITON NO CONTÍNUO: para
>     qualquer perfil w duas vezes derivável, h = w(x₁−x₀) satisfaz
>     ∂₀²h = ∂₁²h em toda parte — propagação à velocidade da luz.

```lean
theorem graviton_wave_equation (w w' w'' : ℝ → ℝ)
    (hw : ∀ u, HasDerivAt w (w' u) u)
    (hw' : ∀ u, HasDerivAt w' (w'' u) u) (x : Fin 4 → ℝ) :
    pd 0 (pd 0 (lightWave w)) x = pd 1 (pd 1 (lightWave w)) x := …
```

**def** `TGLExt.theSensitiveNet`

> [KERNEL] ★★ A REDE SENSÍVEL: Mult ℤ translada as regiões; Mult
>     (ZMod 2) implementa o FLIP nas fibras fixando a região.

```lean
@[reducible] def theSensitiveNet :
    PhysicalNetData GeoRegion geoLe geoFiber geoFiber where …
```

**def** `TGLExt.theSensitiveStrong`

> o certificado forte sobre a rede sensível.

```lean
@[reducible] def theSensitiveStrong : QGClosureCertificateStrong where
  Region := GeoRegion
  leR := geoLe
  H := geoFiber
  W := geoFiber
  core := theSensitiveNet
  core_infinite := ⟨((0 : ℤ), 0), tailSub_not_finiteDimensional 0⟩
  ℍ := ellTwo
  dirac := theGenuineDirac
  home_infinite := ellTwo_not_finiteDimensional
  corner_pos := genuineDirac_corner_pos
  corner_finite := genuineDirac_corner_finite
  frame := theCurvedFrame
  frame_nonconstant := curvedFrame_nonconstant
```

**def** `TGLExt.theSensitiveWitness`

> [KERNEL] ★★ A TESTEMUNHA SENSÍVEL: FullWitnessData com o grupo
>     duplo — a geometria no fator ℤ, a sensibilidade da fibra no fator
>     ZMod 2 — sob nome NÃO-reservado.

```lean
def theSensitiveWitness : FullWitnessData where
  toQGClosureCertificateStrong := theSensitiveStrong
  act_one := fun O => geo_act_one O
  act_mul := fun g h O => geo_act_mul g.1 h.1 O
  act_mono := fun g {O₁ O₂} h => geo_act_mono g.1 h
  geometric_nontrivial := by
    dsimp only [theSensitiveStrong, theSensitiveNet]
    exact ⟨(Multiplicative.ofAdd 1, 1), ((0 : ℤ), (0 : ℕ)), geo_nontrivial⟩
  flow_law := fun O s t x =>
    lockFlow_add (tailLock O.2) (tailLock_selfadjoint O.2) s t x
  covariant_inclusions := fun g {O₁ O₂} hle x => by
    by_cases h2 : Multiplicative.toAdd g.2 = (0 : ZMod 2)
    · dsimp only [theSensitiveStrong, theSensitiveNet]
      simp only [h2, if_pos]
      exact Subtype.ext rfl
    · dsimp only [theSensitiveStrong, theSensitiveNet]
      simp only [h2, if_neg, not_false_iff]
      exact Subtype.ext rfl
```

**def** `TGLExt.e0tail`

> e₀ como habitante da cauda 0.

```lean
def e0tail : tailSub 0 :=
  ⟨firstInscription, fun k hk => absurd hk (Nat.not_lt_zero k)⟩
```

**theorem** `TGLExt.witness_fiber_sensitive` (proof elided · prova elidida)

> [KERNEL] ★★ A FIBRA SENTE O GRUPO: o elemento (1, flip) FIXA a
>     região e MOVE a fibra — flip e₀ = −e₀ ≠ e₀.

```lean
theorem witness_fiber_sensitive :
    theSensitiveNet.net.external
        ((1 : Multiplicative ℤ), Multiplicative.ofAdd (1 : ZMod 2))
        ((0 : ℤ), (0 : ℕ)) e0tail ≠ e0tail := …
```


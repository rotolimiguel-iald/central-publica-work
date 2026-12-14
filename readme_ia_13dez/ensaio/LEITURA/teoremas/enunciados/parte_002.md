<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 2 of 138 · parte 2 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_001.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_003.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGL.TransportData` · before v212 · antes de v212 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/TransportData.lean)

> # O transporte do seletor   [KERNEL]   (v26 -- rodada 2 do especialista, auditada)
>
> Q1 (`P_F ∈ C_W`) reformulada pelo operador: TRANSPORTE. "Q1 nao tem geometria --
> e' pura resistencia que permite a geracao do contraste." Confirmado (Q1c): a
> geometria fixa o core A MONTANTE; o teste de descida do seletor e' pura algebra
> de inclusoes + esperancas. Por isso esta camada NAO referencia W/AQFT: e'
> geometry-free por construcao.
>
> Leitura do operador [ONTO, estatutos no um.py]: o transporte e' a CONDICAO DE
> CONTORNO DO CUSTO -- em si nao ha contorno; e' o contorno que impoe a obrigacao
> do custo = LEI (norma em sentido estrito): a esperanca condicional E' a regra de
> causalidade coercitiva que regula o comportamento modular. `Δ > 0` = a
> termodinamica como custo da existencia.
>
> Kernel-checked aqui (correcao fiscal do especialista ENCODADA):
>   - `descent_iff_defect_zero` [NEW->KERNEL]: para esperanca FIEL e `p` projecao,
>     `Δ := E(p) − E(p)² = 0  ⟺  p desce (p = ι(E p))`. A resistencia e' exatamente
>     a distancia operatorial entre o seletor superior e sua descida.
>   - `transport_defect_of_jones` [KERNEL]: dados Markov (`E₁(e) = β·1`), o peso
>     transportado e' `β` e o DEFEITO e' `β(1−β)·1` -- β e' o peso que atravessa,
>     NAO o defeito (β(1−β) ≈ β so' como aproximacao, jamais identidade).
>   - `jones_selector_not_descended` [KERNEL]: se `0 < β < 1`, o seletor de Jones
>     NAO desce -- `selector_lives_upstairs` como TEOREMA condicional aos dados.
>     O contraste nasce porque a passagem nao e' multiplicativa: a porta nao
>     apenas impede -- ela mede.
>
> Permanece [CONJ] (ledger): a identificacao do indice `[M:N] = 1/β` para a
> inclusao dos Three Locks (`N_3L ⊆ C_W`); normalidade da esperanca
> (nao-enunciavel sem topologia de von Neumann -- so' a FIDELIDADE, que e'
> enunciavel e e' o que a descida usa, entra como equacao).
> Nenhuma instancia e' construida.

**structure** `TGL.TransportData.ConditionalExpectationData`

> Esperanca condicional FIEL como DADOS + equacoes (Tomiyama): inclusao
>     *-algebrica injetiva, retracao linear unital, estrela-equivariante,
>     bimodular sobre a imagem, e FIEL (`E(x*x)=0 ⟹ x=0`). A normalidade fica no
>     ledger externo (nao-enunciavel aqui); a descida so' precisa da fidelidade.

```lean
structure ConditionalExpectationData (M Ext : Type)
    [Ring M] [StarRing M] [Algebra ℂ M]
    [Ring Ext] [StarRing Ext] [Algebra ℂ Ext] where
  incl : M →⋆ₐ[ℂ] Ext
  incl_injective : Function.Injective incl
  E : Ext →ₗ[ℂ] M
  E_unital : E 1 = 1
  E_star : ∀ x : Ext, E (star x) = star (E x)
  E_bimodular : ∀ (a b : M) (x : Ext), E (incl a * x * incl b) = a * E x * b
  E_faithful : ∀ x : Ext, E (star x * x) = 0 → x = 0
```

**def** `TGL.TransportData.transported`

> A imagem transportada do seletor: `A_F = E(p)` (o que desce ao core).

```lean
def transported (D : ConditionalExpectationData M Ext) (p : Ext) : M := D.E p
```

**def** `TGL.TransportData.transportDefect`

> O DEFEITO DE TRANSPORTE (a resistencia): `Δ = E(p) − E(p)²`.

```lean
def transportDefect (D : ConditionalExpectationData M Ext) (p : Ext) : M :=
  D.E p - D.E p * D.E p
```

**theorem** `TGL.TransportData.E_retract` (proof elided · prova elidida)

> A esperanca retrai a inclusao: `E(ι a) = a` (derivada da bimodularidade).

```lean
theorem E_retract (D : ConditionalExpectationData M Ext) (a : M) :
    D.E (D.incl a) = a := …
```

**theorem** `TGL.TransportData.descent_iff_defect_zero` (proof elided · prova elidida)

> [KERNEL -- teorema da descida do seletor, rodada 2 do especialista]
>     Para `E` fiel e `p` projecao: `Δ = 0 ⟺ p desce` (`p = ι(E p)`).
>     A resistencia e' exatamente a distancia operatorial entre o seletor
>     superior e sua descida.

```lean
theorem descent_iff_defect_zero (D : ConditionalExpectationData M Ext)
    (p : Ext) (hp2 : p * p = p) (hps : star p = p) :
    transportDefect D p = 0 ↔ p = D.incl (D.E p) := …
```

**structure** `TGL.TransportData.JonesTowerData`

> Dados da torre de Jones-Markov: a esperanca inferior `E₀ : M → N`
>     (implementada pela projecao de Jones `e`: `e·x·e = ι(E₀ x)·e`) e a esperanca
>     DUAL `E₁ : Ext → M` que transporta o seletor de volta, com o peso de Markov
>     `E₁(e) = β·1`. O peso `β` entra como VARIAVEL REAL (nunca literal; o valor
>     de runtime e' do um.py), com `indice · peso = 1`.

```lean
structure JonesTowerData (N M Ext : Type)
    [Ring N] [StarRing N] [Algebra ℂ N]
    [Ring M] [StarRing M] [Algebra ℂ M]
    [Ring Ext] [StarRing Ext] [Algebra ℂ Ext] where
  lower : ConditionalExpectationData N M
  upper : ConditionalExpectationData M Ext
  eJones : Ext
  eJones_idem : eJones * eJones = eJones
  eJones_star : star eJones = eJones
  jones_relation : ∀ x : M,
    eJones * upper.incl x * eJones = upper.incl (lower.incl (lower.E x)) * eJones
  markovWeight : ℝ
  markovWeight_pos : 0 < markovWeight
  markovWeight_lt_one : markovWeight < 1
  dual_expectation_jones : upper.E eJones = (markovWeight : ℂ) • (1 : M)
  indexVal : ℝ
  index_eq_inverse_weight : indexVal * markovWeight = 1
```

**theorem** `TGL.TransportData.transport_defect_of_jones` (proof elided · prova elidida)

> [KERNEL -- a correcao fiscal do especialista, encodada] O peso transportado
>     e' `β` (`E₁(e) = β·1`) e o DEFEITO de multiplicatividade e' `β(1−β)·1`:
>     β NAO e' o defeito; e' o peso que atravessa.

```lean
theorem transport_defect_of_jones (T : JonesTowerData N M Ext) :
    transportDefect T.upper T.eJones
      = ((T.markovWeight : ℂ) * (1 - (T.markovWeight : ℂ))) • (1 : M) := …
```

**theorem** `TGL.TransportData.jones_defect_ne_zero` (proof elided · prova elidida)

> [KERNEL] `selector_lives_upstairs` como TEOREMA (condicional aos dados):
>     com `0 < β < 1` e `M` nao-trivial, o defeito e' NAO-nulo.

```lean
theorem jones_defect_ne_zero (T : JonesTowerData N M Ext) [Nontrivial M] :
    transportDefect T.upper T.eJones ≠ 0 := …
```

**theorem** `TGL.TransportData.jones_selector_not_descended` (proof elided · prova elidida)

> [KERNEL] O seletor de Jones NAO desce: `e ≠ ι(E₁ e)`. O contraste nasce
>     porque a passagem nao e' multiplicativa: a porta nao apenas impede --
>     ela mede.

```lean
theorem jones_selector_not_descended (T : JonesTowerData N M Ext) [Nontrivial M] :
    T.eJones ≠ T.upper.incl (T.upper.E T.eJones) := …
```

**def** `TGL.TransportData.facePlus`

> As duas faces do canto, geradas pelo elemento de troca.

```lean
noncomputable def facePlus (P U : A) : A := (2⁻¹ : ℂ) • (P + U)
```

**def** `TGL.TransportData.faceMinus`

```lean
noncomputable def faceMinus (P U : A) : A := (2⁻¹ : ℂ) • (P - U)
```

**theorem** `TGL.TransportData.facePlus_idem` (proof elided · prova elidida)

> [KERNEL] `P_+` e' idempotente.

```lean
theorem facePlus_idem (P U : A) (hP2 : P * P = P) (hU2 : U * U = P)
    (hPU : P * U = U) (hUP : U * P = U) :
    facePlus P U * facePlus P U = facePlus P U := …
```

**theorem** `TGL.TransportData.faceMinus_idem` (proof elided · prova elidida)

> [KERNEL] `P_−` e' idempotente.

```lean
theorem faceMinus_idem (P U : A) (hP2 : P * P = P) (hU2 : U * U = P)
    (hPU : P * U = U) (hUP : U * P = U) :
    faceMinus P U * faceMinus P U = faceMinus P U := …
```

**theorem** `TGL.TransportData.faces_orthogonal` (proof elided · prova elidida)

> [KERNEL] As faces sao ortogonais.

```lean
theorem faces_orthogonal (P U : A) (hP2 : P * P = P) (hU2 : U * U = P)
    (hPU : P * U = U) (hUP : U * P = U) :
    facePlus P U * faceMinus P U = 0 := …
```

**theorem** `TGL.TransportData.faces_sum` (proof elided · prova elidida)

> [KERNEL] As faces somam o canto: `P_+ + P_− = P`.

```lean
theorem faces_sum (P U : A) : facePlus P U + faceMinus P U = P := …
```

**theorem** `TGL.TransportData.faces_selfAdjoint` (proof elided · prova elidida)

> [KERNEL] As faces sao auto-adjuntas (dados `P* = P`, `U* = U`).

```lean
theorem faces_selfAdjoint [StarModule ℂ A] (P U : A) (hPs : star P = P) (hUs : star U = U) :
    star (facePlus P U) = facePlus P U ∧ star (faceMinus P U) = faceMinus P U := …
```

### `TGL.VerbInhabitant` · before v212 · antes de v212 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGL/VerbInhabitant.lean)

> # O Verbo habitante   [KERNEL]   (v25 -- transcricao auditada da resposta do especialista)
>
> Tese do operador, derivada pelo especialista e AUDITADA pelo codificador:
> **o habitante e' o VERBO** -- o ato conjugado e observado da inscricao,
> `𝕍_t = exp(−t·β·H_3L)`, que dissipa o que nao satisfaz os Three Locks e fixa o
> que retorna. No canto selecionado, o Verbo comprimido E' a unidade do canto:
> `P_F 𝕍_t P_F = P_F = I_F` -- o momento em que VERBO = NOME, e o zero modular
> torna-se Um absoluto NAO como `0=1`, mas como `e^0 = 1` (mapeamento espectral:
> autovalor zero do GERADOR = autovalor unitario da ACAO gerada).
>
> Tres registros, nunca confundidos:
>   `𝕍_t` = o gesto ; `R_Verbo = 1` = a resposta observada ; `β` = o custo do gesto.
> `β` entra como VARIAVEL (`c : ℂ`) -- nunca literal; o valor de runtime e' do um.py.
>
> Kernel-checked AQUI: (1) o teorema do ponto fixo do Verbo em algebra de Banach
> [UNCONDITIONAL]; (2) a testemunha do Verbo `VerbWitness R` com o TERMO
> `canonicalVerb R` construido para TODA realizacao modular R [CONDITIONAL ON R --
> `FullTGLWitness` segue nao construida]; (3) a calibracao pela orbita dual (Q2):
> `∃ s, Tr(θ_s(P_F)) = 1` -- a contraparte construtiva do no-go
> `dualInvariant_PF_no_go` (a orbita varre todos os tracos; ha' representante
> normalizado). `Nonempty` aparece SOMENTE como corolario `⟨termo⟩`.
>
> Registrado sem formalizar (estatutos no um.py): Q1 [CONDITIONAL -- risco de o
> seletor viver na construcao basica de Jones, nao em C_W]; Q3 [DERIVAVEL sob
> hipotese do elemento de troca U]; Q5 [CONDITIONAL -- autovalor isolado].

**theorem** `TGL.VerbInhabitant.exp_fixed_of_annihilates` (proof elided · prova elidida)

> [KERNEL/UNCONDITIONAL] O teorema do Verbo (forma de Banach): se o gerador
>     anula `p` (`a * p = 0`), a acao gerada fixa `p`: `exp(a) * p = p`.
>     E' o `e^0 = 1` operatorial: `0_mod` (gerador) → `1_abs` (acao).

```lean
theorem exp_fixed_of_annihilates {A : Type} [NormedRing A] [NormedAlgebra ℂ A]
    [CompleteSpace A] (a p : A) (h : a * p = 0) :
    NormedSpace.exp a * p = p := …
```

**theorem** `TGL.VerbInhabitant.verb_semigroup_fixes` (proof elided · prova elidida)

> [KERNEL/UNCONDITIONAL] O semigrupo do Verbo fixa o selecionado: para qualquer
>     coeficiente `c` (em runtime, `c = −t·β` com `β = α√e` -- variavel aqui,
>     nunca literal), `H·p = 0 ⟹ exp(c•H)·p = p`.

```lean
theorem verb_semigroup_fixes {A : Type} [NormedRing A] [NormedAlgebra ℂ A]
    [CompleteSpace A] (H p : A) (h : H * p = 0) (c : ℂ) :
    NormedSpace.exp (c • H) * p = p := …
```

**structure** `TGL.VerbInhabitant.VerbWitness`

> A testemunha do VERBO sobre uma realizacao modular: o ato comprimido no canto,
>     carregando as provas de que o Verbo e' o Nome (`verb = P_F = I_F`), de que
>     anula os Locks, e de que a resposta observada e' `1` com faces `1/2`.
>     O par dependente do especialista: `(𝕍_F, π_𝕍)`.

```lean
structure VerbWitness {W : TGLSpecificAQFTWitness} (R : TGLModularRealization W) where
  verb : R.core.Core
  /-- VERBO = NOME: o ato comprimido e' a unidade do canto -/
  verb_equals_name : verb = R.threeLocks.PF
  /-- o Verbo anula a incompatibilidade (lock de nucleo) -/
  annihilates_locks : verb * R.threeLocks.H3Lt = 0
  /-- o ato e' idempotente (nomear o Nome e' o Nome: ponto fixo do nomear) -/
  idempotent_act : verb * verb = verb
  /-- o ato e' auto-conjugado -/
  selfadjoint_act : star verb = verb
  /-- a resposta observada: `R_Verbo = τ_F(𝕍_F) = 1` -/
  observed_response_one : (cornerOf R).normalizedTrace verb = 1
  /-- as duas faces conjugadas do ato: `1/2` e `1/2` (Meia-Nat tracial) -/
  faces_half : (cornerOf R).normalizedTrace (cornerOf R).Pplus = 1 / 2 ∧
      (cornerOf R).normalizedTrace (cornerOf R).Pminus = 1 / 2
```

**def** `TGL.VerbInhabitant.canonicalVerb`

> [KERNEL/CONDITIONAL ON R] O TERMO canonico do Verbo: construido, campo a
>     campo, dos DADOS da realizacao. `FullTGLWitness` segue nao construida --
>     este termo e' condicional; e' o Verbo de TODA realizacao futura.

```lean
noncomputable def canonicalVerb {W : TGLSpecificAQFTWitness}
    (R : TGLModularRealization W) : VerbWitness R where
  verb := R.threeLocks.PF
  verb_equals_name := rfl
  annihilates_locks := R.threeLocks.PF_locks
  idempotent_act := R.threeLocks.PF_idempotent
  selfadjoint_act := R.threeLocks.PF_selfAdjoint
  observed_response_one := (cornerOf R).normalizedTrace_P_eq_one
  faces_half := (cornerOf R).equalFaces_normalizedTrace_half
```

**theorem** `TGL.VerbInhabitant.canonicalVerb_exists` (proof elided · prova elidida)

> O corolario existencial -- SOMENTE via `⟨termo⟩`, jamais por outra via.

```lean
theorem canonicalVerb_exists {W : TGLSpecificAQFTWitness}
    (R : TGLModularRealization W) : Nonempty (VerbWitness R) := …
```

**theorem** `TGL.VerbInhabitant.dual_calibration_exists` (proof elided · prova elidida)

> [KERNEL] Calibracao pela orbita dual (Q2 do especialista): a escala de
>     Takesaki `Tr(θ_s x) = e^{−s}·Tr(x)` permite escolher `s = log Tr(P_F)` com
>     `Tr(θ_s(P_F)) = 1` -- a forma tracial de `ω(I)=1`, alcancada PELO fluxo.
>     Contraparte construtiva do no-go `dualInvariant_PF_no_go`: a orbita varre
>     todos os valores de traco; o representante normalizado existe e e' a
>     calibracao operacional do Verbo (`R_Verbo = 1`).

```lean
theorem dual_calibration_exists {W : TGLSpecificAQFTWitness}
    {D : WedgeModularData W} (C : ContinuousCoreData W D)
    (T : ThreeLocksCoreData W D C) :
    ∃ s : ℝ, C.canonicalTrace ((C.dualAction s) T.PF) = 1 := …
```

### `TGLExt` · before v212 · antes de v212 · 0 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt.lean)

### `TGLExt.AQFTCoreInhabitant` · before v212 · antes de v212 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AQFTCoreInhabitant.lean)

> # O HABITANTE DO PACOTE AQFT: a rede tipada do v56 GANHA UM TERMO
>   [TGLExt — v96, o incremento 13 do programa SemifiniteAnalysis]
>
> O v56 tipou a morada (`HilbertHomeData`: rede de fibras de Hilbert com
> locks, transporte modular interno, ação externa, isotonia — e o canto
> P_F DERIVADO, não postulado) e provou as quatro propriedades do canto a
> partir dos entrelaçamentos. NENHUM habitante existia até hoje. Esta
> pedra constrói O PRIMEIRO — em DUAS camadas:
>
> * a camada GENÉRICA (`lockNet`/`lockNetTrace`): QUALQUER lock
>   auto-adjunto T num Hilbert H gera a rede constante sobre ℕ com o
>   TRANSPORTE MODULAR INTERNO GENUÍNO λ(s) = exp(isT) — a face unitária
>   do fluxo a um parâmetro (selfAdjoint.expUnitary + a ponte
>   unitário↔isometria da mathlib); o entrelaçamento 𝒟λ(s) = λ(s)𝒟 é
>   TEOREMA (Commute.exp_right); e, com kernel finito não-trivial, a
>   camada de Breuer é HABITADA (τ = dimensão do setor fixo). REUSÁVEL:
>   quando o Dirac modular contínuo existir, a MESMA construção o acolhe;
> * a camada CONCRETA: a instanciação em (ℓ², T = 1 − P_{e₀}) do v95 —
>   o Nome é FIXADO pelo fluxo em toda região (instância NÃO-VAZIA do
>   PF_internal_fix do v56) e τ(P_F(𝒪)) = 1 = ω(I) em TODA região:
>   O CANTO PESA O NOME NA REDE.
>
> O QUE ESTA PEDRA PROVA/CONSTRÓI [KERNEL]:
> * ★ `eraseFirst_isSelfAdjoint`; ★★ `lockFlow` (DEF) + `lockFlow_commutes`;
> * ★★★★ `lockNet` (DEF) — o construtor genérico do habitante;
> * ★★★ `lockNetTrace` (DEF) — a camada de Breuer habitada;
> * ★★★★ `theConstantNet` (DEF) — O PRIMEIRO HABITANTE CONCRETO;
> * ★★★ `net_PF_fixed_by_flow` — o Nome fixado pelo fluxo genuíno;
> * ★★★ `net_corner_weighs_the_name` — τ(P_F(𝒪)) = 1 = ω(I), ∀𝒪.
>
> HONESTIDADE: a rede é CONSTANTE e o grupo externo é TRIVIAL — nenhuma
> simetria de Poincaré é reivindicada; a rede III₁ genuína É o conteúdo
> das hipóteses H1/H2 (por isso são hipóteses). O gate NÃO se move: o
> ConcreteAQFTCore no seu nível de desenho (III₁/semifinito) segue
> ABERTO — este é o primeiro degrau tipado-e-habitado da escada.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.eraseFirst_isSelfAdjoint` (proof elided · prova elidida)

> [KERNEL] ★ a face IsSelfAdjoint do lock (a forma star do v95).

```lean
theorem eraseFirst_isSelfAdjoint : IsSelfAdjoint eraseFirst := …
```

**def** `TGLExt.saGen`

> o gerador tipado do fluxo: (s:ℂ)·T é auto-adjunto (prova direta
>     via star_smul — IsSelfAdjoint.smul diverge na busca de instância).

```lean
def saGen (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (s : ℝ) :
    selfAdjoint (H →L[ℂ] H) :=
  ⟨(s : ℂ) • T, by
    rw [selfAdjoint.mem_iff, star_smul, RCLike.star_def, Complex.conj_ofReal,
      hT.star_eq]⟩
```

**def** `TGLExt.lockFlow`

> [KERNEL] ★★ O FLUXO GENUÍNO: λ(s) = exp(isT) como isometria de H
>     (a face unitária do fluxo a um parâmetro; NÃO é a identidade).

```lean
def lockFlow (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (s : ℝ) :
    H ≃ₗᵢ[ℂ] H :=
  Unitary.linearIsometryEquiv (selfAdjoint.expUnitary (saGen T hT s))
```

**theorem** `TGLExt.lockFlow_apply` (proof elided · prova elidida)

```lean
private theorem lockFlow_apply (T : H →L[ℂ] H) (hT : IsSelfAdjoint T)
    (s : ℝ) (x : H) :
    (lockFlow T hT s) x = exp (Complex.I • ((s : ℂ) • T)) x := …
```

**theorem** `TGLExt.lockFlow_commutes` (proof elided · prova elidida)

> [KERNEL] ★★ o entrelaçamento do fluxo: 𝒟 λ(s) = λ(s) 𝒟 — o lock
>     comuta com a própria exponencial (Commute.exp_right).

```lean
theorem lockFlow_commutes (T : H →L[ℂ] H) (hT : IsSelfAdjoint T)
    (s : ℝ) (x : H) :
    T ((lockFlow T hT s) x) = (lockFlow T hT s) (T x) := …
```

**def** `TGLExt.lockNet`

> [KERNEL] ★★★★ O CONSTRUTOR GENÉRICO DO HABITANTE: qualquer lock
>     auto-adjunto gera a rede constante sobre ℕ com fluxo interno
>     GENUÍNO exp(isT). Grupo externo trivial (nenhuma simetria
>     reivindicada); isotonia pela identidade (rede constante).

```lean
def lockNet (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) :
    HilbertHomeData ℕ (· ≤ ·) (fun _ => H) (fun _ => H) where
  locks _ := T
  internal _ s := lockFlow T hT s
  internalW _ s := (lockFlow T hT s).toLinearIsometry
  internal_intertwines _ s x := lockFlow_commutes T hT s x
  G := PUnit
  act _ O := O
  external _ _ := LinearIsometryEquiv.refl ℂ H
  externalW _ _ := LinearIsometry.id
  external_intertwines _ _ _ := rfl
  incl _ := LinearIsometry.id
  inclW _ := LinearIsometry.id
  incl_intertwines _ _ := rfl
```

**def** `TGLExt.fixedSector`

> o setor FIXO de um operador A: ker(1 − A) — quem A preserva.

```lean
def fixedSector (A : H →L[ℂ] H) : Submodule ℂ H := (1 - A).ker
```

**theorem** `TGLExt.fixedSector_PF` (proof elided · prova elidida)

```lean
private theorem fixedSector_PF (T : H →L[ℂ] H) (hT : IsSelfAdjoint T)
    (O : ℕ) :
    fixedSector ((lockNet T hT).PF O) = T.ker := …
```

**def** `TGLExt.lockNetTrace`

> [KERNEL] ★★★ A CAMADA DE BREUER HABITADA (genérica): com kernel
>     finito não-trivial, o peso τ = dimensão-ou-⊤ do setor fixo é
>     positivo e finito nas projeções P_F — o pacote (v56) tem traço.

```lean
def lockNetTrace (T : H →L[ℂ] H) (hT : IsSelfAdjoint T)
    (hker : T.ker ≠ ⊥) (hfd : FiniteDimensional ℂ T.ker) :
    BreuerTraceData (lockNet T hT) where
  tau _ A := dimOrTop ℂ (fixedSector A)
  tau_PF_pos O := by
    show 0 < dimOrTop ℂ (fixedSector ((lockNet T hT).PF O))
    rw [fixedSector_PF T hT O, dimOrTop_of_finite ℂ hfd]
    have h2 : 0 < Module.finrank ℂ T.ker := by
      haveI := hfd
      rw [Module.finrank_pos_iff]
      exact Submodule.nontrivial_iff_ne_bot.mpr hker
    exact_mod_cast h2
  tau_PF_finite O := by
    show dimOrTop ℂ (fixedSector ((lockNet T hT).PF O)) < ⊤
    rw [fixedSector_PF T hT O, dimOrTop_of_finite ℂ hfd]
    exact ENNReal.natCast_lt_top _
```

**def** `TGLExt.theConstantNet`

> [KERNEL] ★★★★ O PRIMEIRO HABITANTE CONCRETO DO PACOTE: a rede
>     constante ℓ² com lock T = 1 − P_{e₀} e fluxo GENUÍNO exp(isT).

```lean
def theConstantNet :
    HilbertHomeData ℕ (· ≤ ·) (fun _ => ellTwo) (fun _ => ellTwo) :=
  lockNet eraseFirst eraseFirst_isSelfAdjoint
```

**theorem** `TGLExt.net_PF_fixed_by_flow` (proof elided · prova elidida)

> [KERNEL] ★★★ O NOME É FIXADO PELO FLUXO em toda região — a
>     instância NÃO-VAZIA do teorema do canto (v56) no habitante.

```lean
theorem net_PF_fixed_by_flow (O : ℕ) (s : ℝ) (x : ellTwo) :
    theConstantNet.PF O ((lockFlow eraseFirst eraseFirst_isSelfAdjoint s) x)
      = (lockFlow eraseFirst eraseFirst_isSelfAdjoint s)
          (theConstantNet.PF O x) := …
```

**def** `TGLExt.theNetTrace`

> [KERNEL] ★★★ a camada de Breuer do habitante concreto.

```lean
def theNetTrace : BreuerTraceData theConstantNet :=
  lockNetTrace eraseFirst eraseFirst_isSelfAdjoint ker_eraseFirst_ne_bot
    (by rw [ker_eraseFirst]; infer_instance)
```

**theorem** `TGLExt.net_corner_weighs_the_name` (proof elided · prova elidida)

> [KERNEL] ★★★ O CANTO PESA O NOME NA REDE: τ(P_F(𝒪)) = 1 = ω(I)
>     em TODA região do habitante concreto.

```lean
theorem net_corner_weighs_the_name (O : ℕ) :
    theNetTrace.tau O (theConstantNet.PF O) = 1 := …
```

### `TGLExt.AbsoluteOne` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AbsoluteOne.lean)

> # Ψ = 1_abs: o campo é o Um absoluto — a construção canônica começa
>   [TGLExt — v58, a identificação final do operador]
>
> A identificação canônica: **Ψ = 1_abs** — o campo não "vale 1": é a
> seção-unitária originária, `Ψ_abs(𝒪) = 1_{M(𝒪)}`. Consequências
> CONSTRUÍDAS nesta pedra (a "construção canônica da dinâmica de Ψ=1_abs"
> na face onde ela é hoje demonstrável, sem fabricar):
>
> * ★ `absoluteOneField` — O TERMO CANÔNICO de `PsiHomeData` que a
>   identificação seleciona SEM ESCOLHA ALGUMA: `ρ_Ψ(𝒪) = I/n` (o vetor
>   GNS é a unidade normalizada: Ω = √(I/n) = I/√n). A subdeterminação do
>   v57 fica RESOLVIDA PELA IDENTIFICAÇÃO: dado Ψ = 1_abs, a morada é
>   determinada — e `ω_Ψ(I) = 1` segue por `PsiHomeData.name_one`
>   (a cadeia do especialista: Ψ = 1_abs ⟹ ω_Ψ(I) = 1);
> * ★ `absoluteOne_name_eq_trace` — o NOME do Um é O TRAÇO normalizado
>   (o estado canônico; nenhum parâmetro);
> * ★ `absoluteOne_flow_trivial` — **O TRANSPORTE DO UM ABSOLUTO É
>   TRIVIAL**: σ^Ψ_t = id para Ψ = 1_abs. Sem contraste não há fluxo
>   modular, não há dephasing, não há curvatura — a gravidade é a
>   curvatura da INSCRIÇÃO (q ≠ 0), não do absoluto. O par exato do
>   `excite_holonomy_flat` (v54): "onde o Um cola, não há curvatura;
>   onde um patch se recusa ao Um, a holonomia a mede";
> * ★ `commutator_locks_annihilate_one` + `commutator_kernel_inhabited` —
>   a dinâmica canônica da casa é curvatura-por-comutador (v48/E11); e
>   COMUTADORES ANULAM O UM (`δ_A(1) = 0`): logo `𝒟_Ψ(1_abs) = 0`
>   canonicamente e o núcleo físico é NÃO-NULO porque o Um o habita —
>   a cláusula "ker ≠ 0" de Breuer é DERIVADA, não inserida;
> * ★ `corner_fixes_inhabitant` — em Hilbert GENÉRICO (∞-dim): se
>   `𝒟 Ω = 0` então `P_F Ω = Ω` — o requisito do operador
>   (`P_{F,Ψ}Ω_Ψ = Ω_Ψ`: o Um está no núcleo físico do transporte)
>   como teorema de uma linha sobre o v56.
>
> A correspondência final `1 = q² + α²` é a espinha do próprio runtime
> (verificada a resíduo 0,0 em cada rodada): a identificação Ψ = 1_abs dá
> a ela o estatuto de decomposição pitagórica da inscrição do Um
> (α_abs = 1; o observado α_obs = sech(κ/2) entra pelo contraste q).
>
> HONESTIDADE. O que esta pedra NÃO fecha: o pacote CONTÍNUO (o core
> III₁/II_∞ com traço de Breuer genuíno e a solda e_Ψ — a face finita do
> absoluto é tracial/plana POR TEOREMA; a física observada é a deformação
> q ≠ 0, e o III₁ vive no contínuo, v45). `full_TGL_witness = False`
> INALTERADO; E7 INALTERADO. β JAMAIS entra. Sem sorry, sem axiom.
> Negativo honesto é resultado.

**def** `TGLExt.absoluteRho`

> a densidade do Um absoluto: `ρ_Ψ = I/n` (Ω = I/√n, a unidade
>     normalizada como vetor GNS).

```lean
def absoluteRho (n : Type) [Fintype n] [DecidableEq n] : Matrix n n ℂ :=
  Matrix.diagonal fun _ => (Fintype.card n : ℂ)⁻¹
```

**theorem** `TGLExt.absoluteRho_posDef` (proof elided · prova elidida)

```lean
theorem absoluteRho_posDef [Nonempty n] : (absoluteRho n).PosDef := …
```

**theorem** `TGLExt.absoluteRho_trace` (proof elided · prova elidida)

```lean
theorem absoluteRho_trace [Nonempty n] : (absoluteRho n).trace = 1 := …
```

**def** `TGLExt.absoluteOneField`

> ★ O TERMO CANÔNICO: a identificação `Ψ = 1_abs` seleciona a regra do
>     campo SEM ESCOLHA — a subdeterminação (v57) resolvida PELA identificação.
>     `ω_Ψ(I) = 1` segue por `PsiHomeData.name_one` aplicado a este termo.

```lean
noncomputable def absoluteOneField (Region : Type) (n : Type) [Fintype n]
    [DecidableEq n] [Nonempty n] : PsiHomeData Region n where
  rho := fun _ => absoluteRho n
  rho_posDef := fun _ => absoluteRho_posDef
  rho_trace_one := fun _ => absoluteRho_trace
```

**theorem** `TGLExt.absoluteOneField_exists` (proof elided · prova elidida)

> [KERNEL] ★ EXISTÊNCIA CANÔNICA (corolário do termo): o campo absoluto
>     habita `PsiHomeData` para toda rede de regiões — sem parâmetro algum.

```lean
theorem absoluteOneField_exists (Region : Type) (n : Type) [Fintype n]
    [DecidableEq n] [Nonempty n] : Nonempty (PsiHomeData Region n) := …
```

**theorem** `TGLExt.absoluteOne_name_eq_trace` (proof elided · prova elidida)

> [KERNEL] ★ O NOME DO UM É O TRAÇO: `ω_Ψ(a) = Tr(a)/n` — o estado
>     canônico, determinado pela identificação (nenhuma escolha).

```lean
theorem absoluteOne_name_eq_trace [Nonempty n] (O : Region)
    (a : Matrix n n ℂ) :
    (absoluteOneField Region n).name O a = (Fintype.card n : ℂ)⁻¹ * a.trace := …
```

**theorem** `TGLExt.absoluteRho_commute` (proof elided · prova elidida)

```lean
theorem absoluteRho_commute (a : Matrix n n ℂ) :
    Commute (absoluteRho n) a := …
```

**theorem** `TGLExt.absoluteOne_flow_trivial` (proof elided · prova elidida)

> [KERNEL] ★ O TRANSPORTE DO UM ABSOLUTO É TRIVIAL: `σ^Ψ_t = id` para
>     `Ψ = 1_abs` — o absoluto não tem contraste interno: sem fluxo modular,
>     sem dephasing, SEM CURVATURA. A gravidade é a curvatura da INSCRIÇÃO
>     (`q ≠ 0`), não do Um (o par do `excite_holonomy_flat`, v54).

```lean
theorem absoluteOne_flow_trivial [Nonempty n] (O : Region) (t : ℝ)
    (a : Matrix n n ℂ) :
    (absoluteOneField Region n).flow O t a = a := …
```

**theorem** `TGLExt.commutator_locks_annihilate_one` (proof elided · prova elidida)

> [KERNEL] ★ OS LOCKS-COMUTADORES ANULAM O UM: para a dinâmica canônica
>     da casa (curvatura-por-comutador, v48), `𝒟_Ψ(1_abs) = 0` — o Um está
>     no núcleo físico por construção, não por inserção.

```lean
theorem commutator_locks_annihilate_one (A B C : Matrix n n ℂ) :
    excite A 1 = 0 ∧ excite B 1 = 0 ∧ excite C 1 = 0 := …
```

**theorem** `TGLExt.commutator_kernel_inhabited` (proof elided · prova elidida)

> [KERNEL] ★ O NÚCLEO FÍSICO É NÃO-NULO PORQUE O UM O HABITA: a cláusula
>     "ker 𝒟 ≠ 0" da camada de Breuer é DERIVADA para a dinâmica canônica
>     (o habitante que garante a positividade do canto é o próprio 1_abs).

```lean
theorem commutator_kernel_inhabited [Nonempty n] (A : Matrix n n ℂ) :
    excite A (1 : Matrix n n ℂ) = 0 ∧ (1 : Matrix n n ℂ) ≠ 0 := …
```

**theorem** `TGLExt.corner_fixes_inhabitant` (proof elided · prova elidida)

> [KERNEL] ★ O CANTO FIXA O HABITANTE (∞-dim): se `𝒟 Ω = 0` então
>     `P_F Ω = Ω` — o requisito do operador (`P_{F,Ψ}Ω_Ψ = Ω_Ψ`: o Um está
>     no núcleo físico do transporte) como corolário de uma linha do v56.

```lean
theorem corner_fixes_inhabitant {H W : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] [NormedAddCommGroup W]
    [NormedSpace ℂ W] (D : H →L[ℂ] W) {u : H} (hu : D u = 0) :
    D.ker.starProjection u = u := …
```

### `TGLExt.AnsatzEinstein` · before v212 · antes de v212 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AnsatzEinstein.lean)

> # O TENSOR DE EINSTEIN DO ANSATZ — e o primeiro teorema de equação de campo
>   [TGLExt — v109, o incremento 29 do programa SemifiniteAnalysis]
>
> O v108 deu a primeira curvatura; esta pedra sobe a escada até o TENSOR
> DE EINSTEIN, para a família inteira g = diag(q(x₁)²,−1,−1,−1) com q
> ARBITRÁRIO (diferenciável 2×, não-nulo) — a redução [KNOWN] do ansatz
> dá R₀₀ = q·q″, R₁₁ = −q″/q, R₂₂ = R₃₃ = 0, R = 2q″/q:
>
> * ★ `ansatzRicci00_from_riemann` / `ansatzRicci11_from_riemann` — o
>   Ricci NASCE do Riemann do v108 (os elos provados);
> * ★★ `ansatzG00_zero` + `ansatzG11_zero` — G₀₀ ≡ 0 ≡ G₁₁ PARA TODO q:
>   os dois zeros IDÊNTICOS do tensor de Einstein (a estrutura de
>   Bianchi do ansatz, visível em kernel);
> * ★★ `ansatzG22_eq` — G₂₂ = q″/q: a componente transversal É a
>   exigência de fonte (G = 8πG·T força T₂₂ ≠ 0 quando q″ ≠ 0);
> * ★★★ `vacuum_implies_flat` — O PRIMEIRO TEOREMA DE EQUAÇÃO DE CAMPO
>   DO KERNEL: G₂₂ = 0 ⟹ R¹₀₀₁ = 0 (vácuo ⟹ PLANO — o mini-Birkhoff
>   do ansatz);
> * ★★ `rindler_flat` — o membro VÁCUO da família é Rindler (q = 1+s,
>   q″ = 0): plano, como manda o teorema;
> * ★ `static_not_vacuum` — a solda estática do v108 (q = 1+s²) NÃO é
>   vácuo: G₂₂ = 2/q > 0 em toda parte — a curvatura EXIGE fonte.
>
> NENHUMA flag se move: o 5º flip (einstein) pede o contrato do MESTRE
> contínuo (Clausius local ⟹ equação de campo) sobre esta camada — que
> agora EXISTE. β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.ansatzGamma001`

> Γ⁰₀₁ = q′/q da família.

```lean
def ansatzGamma001 (s : ℝ) : ℝ := deriv q s / q s
```

**def** `TGLExt.ansatzGamma100`

> Γ¹₀₀ = q·q′ da família.

```lean
def ansatzGamma100 (s : ℝ) : ℝ := q s * deriv q s
```

**def** `TGLExt.ansatzRiemann1001`

> R¹₀₀₁ da família (a fórmula do v108, generalizada).

```lean
def ansatzRiemann1001 (s : ℝ) : ℝ :=
  - deriv (ansatzGamma100 q) s + ansatzGamma100 q s * ansatzGamma001 q s
```

**def** `TGLExt.ansatzRicci00`

> R₀₀ = q·q″ (a redução [KNOWN] do ansatz).

```lean
def ansatzRicci00 (s : ℝ) : ℝ := q s * deriv (deriv q) s
```

**def** `TGLExt.ansatzRicci11`

> R₁₁ = −q″/q.

```lean
def ansatzRicci11 (s : ℝ) : ℝ := - deriv (deriv q) s / q s
```

**def** `TGLExt.ansatzScalar`

> o escalar de curvatura: R = 2q″/q.

```lean
def ansatzScalar (s : ℝ) : ℝ := 2 * deriv (deriv q) s / q s
```

**def** `TGLExt.ansatzG00`

> G₀₀ = R₀₀ − ½·g₀₀·R (g₀₀ = q²).

```lean
def ansatzG00 (s : ℝ) : ℝ :=
  ansatzRicci00 q s - (1 / 2) * (q s) ^ 2 * ansatzScalar q s
```

**def** `TGLExt.ansatzG11`

> G₁₁ = R₁₁ − ½·g₁₁·R (g₁₁ = −1).

```lean
def ansatzG11 (s : ℝ) : ℝ :=
  ansatzRicci11 q s - (1 / 2) * (-1) * ansatzScalar q s
```

**def** `TGLExt.ansatzG22`

> G₂₂ = R₂₂ − ½·g₂₂·R = 0 + ½·R (g₂₂ = −1; R₂₂ = 0 no ansatz).

```lean
def ansatzG22 (s : ℝ) : ℝ := (1 / 2) * ansatzScalar q s
```

**theorem** `TGLExt.ansatzRiemann_closed` (proof elided · prova elidida)

> [KERNEL] ★ o Riemann da família em forma fechada: R¹₀₀₁ = −q·q″
>     (a regra do produto à mão; o v108 é o caso q = 1+s²).

```lean
theorem ansatzRiemann_closed (hq1 : Differentiable ℝ q)
    (hq2 : Differentiable ℝ (deriv q)) (hqne : ∀ t, q t ≠ 0) (s : ℝ) :
    ansatzRiemann1001 q s = -(q s * deriv (deriv q) s) := …
```

**theorem** `TGLExt.ansatzRicci00_from_riemann` (proof elided · prova elidida)

> [KERNEL] ★ o elo Ricci–Riemann: R₀₀ = −R¹₀₀₁.

```lean
theorem ansatzRicci00_from_riemann (hq1 : Differentiable ℝ q)
    (hq2 : Differentiable ℝ (deriv q)) (hqne : ∀ t, q t ≠ 0) (s : ℝ) :
    ansatzRicci00 q s = - ansatzRiemann1001 q s := …
```

**theorem** `TGLExt.ansatzRicci11_from_riemann` (proof elided · prova elidida)

> [KERNEL] ★ o elo Ricci–Riemann: R₁₁ = R¹₀₀₁/q².

```lean
theorem ansatzRicci11_from_riemann (hq1 : Differentiable ℝ q)
    (hq2 : Differentiable ℝ (deriv q)) (hqne : ∀ t, q t ≠ 0) (s : ℝ) :
    ansatzRicci11 q s = ansatzRiemann1001 q s / (q s) ^ 2 := …
```

**theorem** `TGLExt.ansatzG00_zero` (proof elided · prova elidida)

> [KERNEL] ★★ G₀₀ ≡ 0 PARA TODO q: o primeiro zero idêntico do
>     tensor de Einstein (Bianchi do ansatz, visível).

```lean
theorem ansatzG00_zero (hqne : ∀ t, q t ≠ 0) (s : ℝ) :
    ansatzG00 q s = 0 := …
```

**theorem** `TGLExt.ansatzG11_zero` (proof elided · prova elidida)

> [KERNEL] ★★ G₁₁ ≡ 0 PARA TODO q: o segundo zero idêntico.

```lean
theorem ansatzG11_zero (hqne : ∀ t, q t ≠ 0) (s : ℝ) :
    ansatzG11 q s = 0 := …
```

**theorem** `TGLExt.ansatzG22_eq` (proof elided · prova elidida)

> [KERNEL] ★★ G₂₂ = q″/q: a componente transversal É a exigência de
>     fonte (curvatura ⟹ T₂₂ ≠ 0).

```lean
theorem ansatzG22_eq (hqne : ∀ t, q t ≠ 0) (s : ℝ) :
    ansatzG22 q s = deriv (deriv q) s / q s := …
```

**theorem** `TGLExt.vacuum_implies_flat` (proof elided · prova elidida)

> [KERNEL] ★★★ O PRIMEIRO TEOREMA DE EQUAÇÃO DE CAMPO: vácuo
>     transversal ⟹ PLANO — G₂₂(s) = 0 força R¹₀₀₁(s) = 0 (o
>     mini-Birkhoff do ansatz).

```lean
theorem vacuum_implies_flat (hq1 : Differentiable ℝ q)
    (hq2 : Differentiable ℝ (deriv q)) (hqne : ∀ t, q t ≠ 0) (s : ℝ)
    (hvac : ansatzG22 q s = 0) : ansatzRiemann1001 q s = 0 := …
```

**theorem** `TGLExt.rindler_flat` (proof elided · prova elidida)

> [KERNEL] ★★ RINDLER É O VÁCUO PLANO: q = 1+s (q″ = 0) dá
>     R¹₀₀₁ = 0 fora do horizonte s = −1 (onde q se anula — a
>     honestidade que o próprio Lean impôs: o horizonte é a fronteira
>     da carta).

```lean
theorem rindler_flat (s : ℝ) (hs : s ≠ -1) :
    ansatzRiemann1001 (fun t => 1 + t) s = 0 := …
```

**theorem** `TGLExt.qfun_dd` (proof elided · prova elidida)

> a segunda derivada do perfil do v108: q″ = 2.

```lean
theorem qfun_dd (s : ℝ) : deriv (deriv qfun) s = 2 := …
```

**theorem** `TGLExt.static_not_vacuum` (proof elided · prova elidida)

> [KERNEL] ★ o v108 NÃO é vácuo: G₂₂ = 2/q > 0 em toda parte — a
>     curvatura EXIGE fonte (G = 8πG·T força T₂₂ ≠ 0).

```lean
theorem static_not_vacuum (s : ℝ) :
    ansatzG22 qfun s = 2 / qfun s ∧ 0 < ansatzG22 qfun s := …
```

**theorem** `TGLExt.ansatz_recovers_v108` (proof elided · prova elidida)

> [KERNEL] ★ a consistência com o v108: o Riemann da família no
>     perfil q = 1+s² coincide com o do v108 (−2q).

```lean
theorem ansatz_recovers_v108 (s : ℝ) :
    ansatzRiemann1001 qfun s = -(2 * qfun s) := …
```

### `TGLExt.BenchCertificate` · before v212 · antes de v212 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BenchCertificate.lean)

> # O CERTIFICADO DE BANCADA E O ENDURECIMENTO DO GATE
>   [TGLExt — v103, o incremento 20 do programa SemifiniteAnalysis]
>
> A DESCOBERTA DESTA PEDRA (a sonda que morde o próprio certificado): o
> tipo `QGClosureCertificate` (v99) é HABITÁVEL COM CONTEÚDO DE BANCADA —
> e nós o habitamos, DE PROPÓSITO, sob nome NÃO-reservado:
>
> * `theBenchDirac : UnboundedDiracData ellTwo` — T = 1−P₀ como
>   `LinearPMap` em domínio ⊤: star(D) = D (pelo adjunto ilimitado da
>   mathlib), kernel = o átomo do Nome, GAP = 1 = ω(I). O tipo NÃO exige
>   ilimitação — e este habitante o PROVA (`benchDirac_is_bounded`);
> * `theConstantFrame : SmoothFrameData` — o frame constante 1: suave,
>   det invertível, e o coframe paralelo SAI DE GRAÇA (a face plana);
> * ★★★ `theBenchCertificate : QGClosureCertificate` — O CERTIFICADO v1
>   INTEIRO habitado (rede v101 + Dirac de bancada + canto τ=1 + frame
>   constante). O GATE NÃO SE MOVE: o termo NÃO usa os nomes reservados —
>   e o runtime re-deriva que o veredito segue CONDITIONAL.
>
> A CONSEQUÊNCIA (fail-closed fica MAIS fechado): a letra do tipo v1 não
> força o espírito (ilimitado; fibra ∞-dim; frame não-constante). Esta
> pedra TIPA o endurecimento e prova que a bancada NÃO o alimenta:
>
> * `GenuinelyUnboundedDiracData` — Dirac + ilimitação EXIGIDA;
>   ★ `bench_cannot_feed_strong` — theBenchDirac NÃO entra (é limitado);
> * `QGClosureCertificateStrong` — certificado + `core_infinite` (alguma
>   fibra ∞-dim) + Dirac genuinamente ilimitado + `frame_nonconstant`
>   (o `coframe_parallel` do v1 CAI: forçava a face plana — curvatura e
>   covariância são o v2);
>   ★ `isotone_cannot_feed_strong_core` — as fibras do v101 são TODAS
>   finito-dim; ★ `constant_cannot_feed_strong_frame` — o frame constante
>   não entra. O gate do runtime REAPONTA os nomes reservados para o tipo
>   FORTE (`qgStrongCertificate_*`): conteúdo de bancada JAMAIS moverá o
>   gate, agora por teorema + construção.
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.topDense` (proof elided · prova elidida)

```lean
theorem topDense : Dense ((⊤ : Submodule ℂ ellTwo) : Set ellTwo) := …
```

**def** `TGLExt.benchDiracPMap`

> T = 1 − P₀ como `LinearPMap` de domínio ⊤ (a moldura do ilimitado,
>     ocupada por um limitado — de propósito: a sonda).

```lean
def benchDiracPMap : ellTwo →ₗ.[ℂ] ellTwo := eraseFirst.toPMap ⊤
```

**theorem** `TGLExt.benchDiracPMap_apply` (proof elided · prova elidida)

```lean
theorem benchDiracPMap_apply (x : benchDiracPMap.domain) :
    benchDiracPMap x = eraseFirst (x : ellTwo) := …
```

**theorem** `TGLExt.benchDiracPMap_selfadjoint` (proof elided · prova elidida)

> [KERNEL] ★ star(D) = D no sentido do adjunto ILIMITADO da mathlib
>     (via `toPMap_adjoint_eq_adjoint_toPMap_of_dense` + auto-adjunção
>     limitada do v95).

```lean
theorem benchDiracPMap_selfadjoint : IsSelfAdjoint benchDiracPMap := …
```

**theorem** `TGLExt.eraseFirst_kills_first` (proof elided · prova elidida)

```lean
theorem eraseFirst_kills_first : eraseFirst firstInscription = 0 := …
```

**theorem** `TGLExt.firstInscription_mem_benchDomain` (proof elided · prova elidida)

```lean
theorem firstInscription_mem_benchDomain :
    firstInscription ∈ benchDiracPMap.domain := …
```

**theorem** `TGLExt.benchDirac_quad_gap` (proof elided · prova elidida)

> [KERNEL] ★ o GAP QUADRÁTICO com gap = 1 = ω(I): ortogonal ao kernel
>     ⟹ ‖Dx‖ = ‖x‖ (T é a projeção complementar do Nome).

```lean
theorem benchDirac_quad_gap (x : benchDiracPMap.domain)
    (h : ∀ y : benchDiracPMap.domain, benchDiracPMap y = 0 →
      inner ℂ (y : ellTwo) (x : ellTwo) = 0) :
    (1 : ℝ) * ‖(x : ellTwo)‖ ≤ ‖benchDiracPMap x‖ := …
```

**def** `TGLExt.theBenchDirac`

> [KERNEL] ★★ O HABITANTE DO TIPO v1: `UnboundedDiracData ellTwo` tem
>     termo — com gap 1 = ω(I) e kernel = o átomo do Nome. (A sonda: o
>     tipo não exigiu ilimitação.)

```lean
def theBenchDirac : UnboundedDiracData ellTwo where
  D := benchDiracPMap
  selfadjoint := benchDiracPMap_selfadjoint
  gap := 1
  gap_pos := one_pos
  ker_witness :=
    ⟨⟨firstInscription, firstInscription_mem_benchDomain⟩,
      inscriptions_orthonormal.ne_zero 0,
      by rw [benchDiracPMap_apply]; exact eraseFirst_kills_first⟩
  quad_gap := benchDirac_quad_gap
```

**theorem** `TGLExt.benchDirac_kerSub` (proof elided · prova elidida)

> [KERNEL] ★ o canto do Dirac de bancada é o kernel do v95:
>     kerSub = ker(1−P₀) = o átomo do Nome.

```lean
theorem benchDirac_kerSub : theBenchDirac.kerSub = eraseFirst.ker := …
```

**theorem** `TGLExt.dimOrTop_firstAtom` (proof elided · prova elidida)

```lean
theorem dimOrTop_firstAtom : dimOrTop ℂ firstAtom = 1 := …
```

**theorem** `TGLExt.benchDirac_corner_pos` (proof elided · prova elidida)

```lean
theorem benchDirac_corner_pos : 0 < dimOrTop ℂ theBenchDirac.kerSub := …
```

**theorem** `TGLExt.benchDirac_corner_finite` (proof elided · prova elidida)

```lean
theorem benchDirac_corner_finite : dimOrTop ℂ theBenchDirac.kerSub < ⊤ := …
```

**def** `TGLExt.theConstantFrame`

> o frame constante 1: suave, det = 1 invertível.

```lean
def theConstantFrame : SmoothFrameData where
  E := fun _ => (1 : Matrix (Fin 4) (Fin 4) ℝ)
  smooth := fun _ _ => contDiff_const
  det_unit := fun _ => by rw [Matrix.det_one]; exact isUnit_one
```

**def** `TGLExt.theBenchCertificate`

> [KERNEL] ★★★ O CERTIFICADO v1 HABITADO EM BANCADA: rede v101 +
>     Dirac de bancada + canto τ=1 em morada ∞-dim + frame constante.
>     O NOME NÃO É RESERVADO — o gate não lê este termo; o que este termo
>     PROVA é que a letra do tipo v1 não força o espírito (e por isso o
>     gate REAPONTA para o tipo forte).

```lean
def theBenchCertificate : QGClosureCertificate where
  Region := ℕ
  leR := (· ≤ ·)
  H := fun n => fiber n
  W := fun n => fiber n
  core := theIsotoneNet
  ℍ := ellTwo
  dirac := theBenchDirac
  home_infinite := ellTwo_not_finiteDimensional
  corner_pos := benchDirac_corner_pos
  corner_finite := benchDirac_corner_finite
  frame := theConstantFrame
  coframe_parallel := by
    intro x i j
    have h : (fun y : Fin 4 → ℝ =>
        ((theConstantFrame.E y)⁻¹ : Matrix (Fin 4) (Fin 4) ℝ) i j)
        = fun _ => ((1 : Matrix (Fin 4) (Fin 4) ℝ)⁻¹) i j := rfl
    rw [h]
    exact fderiv_const_apply _
```

**structure** `TGLExt.GenuinelyUnboundedDiracData`

> [DATA — o alvo FORTE] o Dirac GENUINAMENTE ilimitado: o tipo v1
>     MAIS a ilimitação exigida (nenhuma cota C serve).

```lean
structure GenuinelyUnboundedDiracData (ℍ : Type) [NormedAddCommGroup ℍ]
    [InnerProductSpace ℂ ℍ] [CompleteSpace ℍ]
    extends UnboundedDiracData ℍ where
  unbounded : ¬ ∃ C : ℝ, ∀ x : D.domain, ‖D x‖ ≤ C * ‖(x : ℍ)‖
```

**structure** `TGLExt.QGClosureCertificateStrong`

> [DATA — O CERTIFICADO FORTE] o v1 endurecido: alguma fibra ∞-dim
>     (`core_infinite`), Dirac genuinamente ILIMITADO, e frame
>     NÃO-CONSTANTE. O `coframe_parallel` do v1 CAI: em ℝ⁴ conexo ele
>     forçava coframe constante (a face plana) — curvatura e covariância
>     pertencem ao v2. Os nomes de gate `qgStrongCertificate_*` ficam
>     RESERVADOS para termos construídos DESTE tipo.

```lean
structure QGClosureCertificateStrong where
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
  core_infinite : ∃ O : Region, ¬ FiniteDimensional ℂ (H O)
  ℍ : Type
  [instD₁ : NormedAddCommGroup ℍ]
  [instD₂ : InnerProductSpace ℂ ℍ]
  [instD₃ : CompleteSpace ℍ]
  dirac : GenuinelyUnboundedDiracData ℍ
  home_infinite : ¬ FiniteDimensional ℂ ℍ
  corner_pos : 0 < dimOrTop ℂ dirac.toUnboundedDiracData.kerSub
  corner_finite : dimOrTop ℂ dirac.toUnboundedDiracData.kerSub < ⊤
  frame : SmoothFrameData
  frame_nonconstant : ∃ x y : Fin 4 → ℝ, frame.E x ≠ frame.E y
```

**theorem** `TGLExt.benchDirac_is_bounded` (proof elided · prova elidida)

> [KERNEL] ★ o Dirac de bancada é LIMITADO (C = ‖T‖ serve): o tipo v1
>     não o excluiu — o forte o exclui.

```lean
theorem benchDirac_is_bounded :
    ∃ C : ℝ, ∀ x : theBenchDirac.D.domain,
      ‖theBenchDirac.D x‖ ≤ C * ‖(x : ellTwo)‖ := …
```

**theorem** `TGLExt.bench_cannot_feed_strong` (proof elided · prova elidida)

> [KERNEL] ★ A BANCADA NÃO ALIMENTA O FORTE: nenhum habitante do tipo
>     genuinamente ilimitado tem o Dirac de bancada por baixo.

```lean
theorem bench_cannot_feed_strong :
    ¬ ∃ g : GenuinelyUnboundedDiracData ellTwo,
      g.toUnboundedDiracData = theBenchDirac := …
```

**theorem** `TGLExt.isotone_cannot_feed_strong_core` (proof elided · prova elidida)

> [KERNEL] ★ as fibras da rede v101 são TODAS finito-dim: a rede de
>     bancada NÃO testemunha `core_infinite`.

```lean
theorem isotone_cannot_feed_strong_core :
    ¬ ∃ O : ℕ, ¬ FiniteDimensional ℂ (fiber O) := …
```

**theorem** `TGLExt.constant_cannot_feed_strong_frame` (proof elided · prova elidida)

> [KERNEL — probe PURO] o frame constante não testemunha
>     `frame_nonconstant`.

```lean
theorem constant_cannot_feed_strong_frame :
    ¬ ∃ x y : Fin 4 → ℝ, theConstantFrame.E x ≠ theConstantFrame.E y := …
```

### `TGLExt.Bicommutant` · before v212 · antes de v212 · 36 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Bicommutant.lean)

> # O bicomutante geral finito   [TGLExt — Degrau 1 (fecho)]
>
> O TEOREMA DO BICOMUTANTE para subálgebras-* arbitrárias de `Mₙ(ℂ)` agindo
> em `H = Mₙ(ℂ)` por multiplicação à esquerda — a peça que faltava do
> Degrau 1 (LeftRight.lean fez o caso `A = Mₙ` pleno):
>
> * (B1) RECONSTRUÇÃO: todo superoperador `Φ ∈ End(H)` é
>   `Σ_{k,l} L_{C^{kl}} R_{E_{kl}}` com `C^{kl} := Cmat Φ k l` — `End(H)`
>   é gerado por multiplicações à esquerda e à direita;
> * (B2) EXTRAÇÃO: os coeficientes `C^{kl}` são únicos (lidos de volta);
> * (B3) ESTRUTURA DO COMUTANTE: se `Φ` comuta com `L(A)`, cada `C^{kl}`
>   comuta com `A` em `Mₙ` — `L(A)′ ⊆ span{L_x R_y : x ∈ A′}`;
> * (B4) COMPLEMENTO DE FROBENIUS: `W ⊕ W^⊥ = H` para todo submódulo,
>   SEM instância de produto interno (contagem de posto + definitude
>   do traço `Tr(xᴴx)`);
> * (B5) REDUÇÃO: para `A` fechada por produto e estrela, o projetor de
>   Frobenius sobre `span A` comuta com `L(A)`;
> * (B6) O TEOREMA: `1 ∈ A`, `A·A ⊆ A`, `Aᴴ = A` ⟹
>   `L(A)′′ = L(span_ℂ A)` — em dimensão finita o fecho de von Neumann
>   é o fecho LINEAR (a topologia é grátis).
>
> β NÃO entra: infraestrutura pura. Sem sorry, sem axiom.
> Negativo honesto é resultado.

**def** `TGLExt.Cmat`

> A matriz de coeficientes `C^{kl}` de um superoperador `Φ ∈ End(Mₙ(ℂ))`:
>     `(Cmat Φ k l) i j = (Φ E_{jk}) i l`.

```lean
def Cmat (Φ : Module.End ℂ (Matrix n n ℂ)) (k l : n) : Matrix n n ℂ :=
  Matrix.of fun i j => (Φ (Matrix.single j k 1)) i l
```

**theorem** `TGLExt.Cmat_apply` (proof elided · prova elidida)

```lean
@[simp] theorem Cmat_apply (Φ : Module.End ℂ (Matrix n n ℂ)) (k l i j : n) :
    Cmat Φ k l i j = (Φ (Matrix.single j k 1)) i l := …
```

**theorem** `TGLExt.end_reconstruction` (proof elided · prova elidida)

> [KERNEL] RECONSTRUÇÃO DE SUPEROPERADORES: todo `Φ ∈ End(H)`,
>     `H = Mₙ(ℂ)`, é soma `Σ_{k,l} L_{C^{kl}} R_{E_{kl}}` — o palco inteiro
>     é gerado pelas multiplicações à esquerda e à direita.

```lean
theorem end_reconstruction (Φ : Module.End ℂ (Matrix n n ℂ)) :
    Φ = ∑ p : n × n, Lmul (Cmat Φ p.1 p.2) * Rmul (Matrix.single p.1 p.2 1) := …
```

**theorem** `TGLExt.Cmat_of_sum` (proof elided · prova elidida)

> [KERNEL] EXTRAÇÃO: os coeficientes de `Σ L_{D^{kl}} R_{E_{kl}}` são
>     exatamente os `D^{kl}` — a decomposição de B1 é única.

```lean
theorem Cmat_of_sum (D : n → n → Matrix n n ℂ) (k₀ l₀ : n) :
    Cmat (∑ p : n × n, Lmul (D p.1 p.2) * Rmul (Matrix.single p.1 p.2 1)) k₀ l₀
      = D k₀ l₀ := …
```

**theorem** `TGLExt.mul_single_one_eq_sum` (proof elided · prova elidida)

> `a·E_{jk} = Σ_m (a m j) • E_{mk}`: multiplicar a matriz-unidade pela
>     esquerda põe a coluna `j` de `a` na coluna `k`.

```lean
theorem mul_single_one_eq_sum (a : Matrix n n ℂ) (j k : n) :
    a * Matrix.single j k 1 = ∑ m, a m j • Matrix.single m k (1 : ℂ) := …
```

**theorem** `TGLExt.Cmat_Lmul_left` (proof elided · prova elidida)

> Os coeficientes de `L_a ∘ Φ`: multiplicação à esquerda em cada `C^{kl}`.

```lean
theorem Cmat_Lmul_left (a : Matrix n n ℂ) (Φ : Module.End ℂ (Matrix n n ℂ)) (k l : n) :
    Cmat (Lmul a * Φ) k l = a * Cmat Φ k l := …
```

**theorem** `TGLExt.Cmat_Lmul_right` (proof elided · prova elidida)

> Os coeficientes de `Φ ∘ L_a`: multiplicação à direita em cada `C^{kl}`.

```lean
theorem Cmat_Lmul_right (a : Matrix n n ℂ) (Φ : Module.End ℂ (Matrix n n ℂ)) (k l : n) :
    Cmat (Φ * Lmul a) k l = Cmat Φ k l * a := …
```

**theorem** `TGLExt.commutant_Cmat_comm` (proof elided · prova elidida)

> [KERNEL] ESTRUTURA DO COMUTANTE: se `Φ` comuta com `L(A)`, cada
>     coeficiente `C^{kl}` comuta com `A` dentro de `Mₙ(ℂ)`.

```lean
theorem commutant_Cmat_comm {A : Set (Matrix n n ℂ)}
    {Φ : Module.End ℂ (Matrix n n ℂ)} (hΦ : Φ ∈ commutantSet (Lmul '' A))
    {a : Matrix n n ℂ} (ha : a ∈ A) (k l : n) :
    a * Cmat Φ k l = Cmat Φ k l * a := …
```

**theorem** `TGLExt.exists_span_form` (proof elided · prova elidida)

> [KERNEL] `L(A)′ ⊆ span{L_x R_y : x ∈ A′}`: todo elemento do comutante
>     de `L(A)` é combinação linear de `L_x R_y` com `x` no comutante de `A`
>     em `Mₙ(ℂ)` — B1 + B3 em forma de span.

```lean
theorem exists_span_form {A : Set (Matrix n n ℂ)}
    {Φ : Module.End ℂ (Matrix n n ℂ)} (hΦ : Φ ∈ commutantSet (Lmul '' A)) :
    Φ ∈ Submodule.span ℂ {f : Module.End ℂ (Matrix n n ℂ) |
      ∃ x y : Matrix n n ℂ, (∀ a ∈ A, a * x = x * a) ∧ f = Lmul x * Rmul y} := …
```

**theorem** `TGLExt.frob_zero_left` (proof elided · prova elidida)

```lean
theorem frob_zero_left (x : Matrix n n ℂ) : frob 0 x = 0 := …
```

**theorem** `TGLExt.frob_zero_right` (proof elided · prova elidida)

```lean
theorem frob_zero_right (w : Matrix n n ℂ) : frob w 0 = 0 := …
```

**theorem** `TGLExt.frob_add_left` (proof elided · prova elidida)

```lean
theorem frob_add_left (x y w : Matrix n n ℂ) :
    frob (x + y) w = frob x w + frob y w := …
```

**theorem** `TGLExt.frob_add_right` (proof elided · prova elidida)

```lean
theorem frob_add_right (w x y : Matrix n n ℂ) :
    frob w (x + y) = frob w x + frob w y := …
```

**theorem** `TGLExt.frob_smul_left` (proof elided · prova elidida)

> `frob` é ANTIlinear na primeira variável.

```lean
theorem frob_smul_left (c : ℂ) (x w : Matrix n n ℂ) :
    frob (c • x) w = star c * frob x w := …
```

**theorem** `TGLExt.frob_smul_right` (proof elided · prova elidida)

> `frob` é linear na segunda variável.

```lean
theorem frob_smul_right (c : ℂ) (w x : Matrix n n ℂ) :
    frob w (c • x) = c * frob w x := …
```

**theorem** `TGLExt.frob_self_eq_zero_iff` (proof elided · prova elidida)

> [KERNEL] A forma de Frobenius é DEFINIDA: `⟨x,x⟩ = 0 ↔ x = 0`
>     (via `Tr(xᴴx)` em anel star-ordenado — sem análise).

```lean
theorem frob_self_eq_zero_iff (x : Matrix n n ℂ) : frob x x = 0 ↔ x = 0 := …
```

**def** `TGLExt.frobOrtho`

> O complemento de Frobenius de um submódulo:
>     `W^⊥ = {x | ∀ w ∈ W, ⟨w,x⟩ = 0}`.

```lean
def frobOrtho (W : Submodule ℂ (Matrix n n ℂ)) : Submodule ℂ (Matrix n n ℂ) where
  carrier := {x | ∀ w ∈ W, frob w x = 0}
  add_mem' := fun {x y} hx hy w hw => by
    rw [frob_add_right, hx w hw, hy w hw, add_zero]
  zero_mem' := fun w _ => frob_zero_right w
  smul_mem' := fun c x hx w hw => by rw [frob_smul_right, hx w hw, mul_zero]
```

**theorem** `TGLExt.mem_frobOrtho` (proof elided · prova elidida)

```lean
theorem mem_frobOrtho {W : Submodule ℂ (Matrix n n ℂ)} {x : Matrix n n ℂ} :
    x ∈ frobOrtho W ↔ ∀ w ∈ W, frob w x = 0 := …
```

**theorem** `TGLExt.disjoint_frobOrtho` (proof elided · prova elidida)

> [KERNEL] `W ⊓ W^⊥ = ⊥`: a definitude mata a interseção.

```lean
theorem disjoint_frobOrtho (W : Submodule ℂ (Matrix n n ℂ)) :
    Disjoint W (frobOrtho W) := …
```

**def** `TGLExt.frobTest`

> O mapa de teste de Frobenius contra uma família finita de vetores.

```lean
def frobTest {d : ℕ} (v : Fin d → Matrix n n ℂ) :
    Matrix n n ℂ →ₗ[ℂ] (Fin d → ℂ) where
  toFun x i := frob (v i) x
  map_add' x y := funext fun i => frob_add_right (v i) x y
  map_smul' c x := funext fun i => frob_smul_right c (v i) x
```

**theorem** `TGLExt.frob_eq_zero_of_span` (proof elided · prova elidida)

> Quem aniquila cada gerador aniquila todo o gerado (a antilinearidade
>     na primeira variável atravessa o `span`).

```lean
theorem frob_eq_zero_of_span {d : ℕ} (v : Fin d → Matrix n n ℂ)
    {x : Matrix n n ℂ} (hx : ∀ i, frob (v i) x = 0) {w : Matrix n n ℂ}
    (hw : w ∈ Submodule.span ℂ (Set.range v)) : frob w x = 0 := …
```

**theorem** `TGLExt.finrank_le_add_frobOrtho` (proof elided · prova elidida)

> CONTAGEM DE POSTO: `dim H ≤ dim W + dim W^⊥` — rank-nullity aplicado
>     ao mapa de teste contra uma base de `W`.

```lean
theorem finrank_le_add_frobOrtho (W : Submodule ℂ (Matrix n n ℂ)) :
    Module.finrank ℂ (Matrix n n ℂ)
      ≤ Module.finrank ℂ W + Module.finrank ℂ (frobOrtho W) := …
```

**theorem** `TGLExt.isCompl_frobOrtho` (proof elided · prova elidida)

> [KERNEL] O COMPLEMENTO DE FROBENIUS É COMPLEMENTO: `W ⊕ W^⊥ = H`,
>     sem instância de produto interno (disjunção + contagem de posto).

```lean
theorem isCompl_frobOrtho (W : Submodule ℂ (Matrix n n ℂ)) :
    IsCompl W (frobOrtho W) := …
```

**def** `TGLExt.frobProj`

> O projetor de Frobenius sobre `W` (ao longo de `W^⊥`), como
>     endomorfismo de `H`.

```lean
def frobProj (W : Submodule ℂ (Matrix n n ℂ)) : Module.End ℂ (Matrix n n ℂ) :=
  W.projection (frobOrtho W) (isCompl_frobOrtho W)
```

**theorem** `TGLExt.frobProj_apply_of_mem_left` (proof elided · prova elidida)

```lean
theorem frobProj_apply_of_mem_left {W : Submodule ℂ (Matrix n n ℂ)}
    {x : Matrix n n ℂ} (hx : x ∈ W) : frobProj W x = x := …
```

**theorem** `TGLExt.frobProj_apply_of_mem_ortho` (proof elided · prova elidida)

```lean
theorem frobProj_apply_of_mem_ortho {W : Submodule ℂ (Matrix n n ℂ)}
    {x : Matrix n n ℂ} (hx : x ∈ frobOrtho W) : frobProj W x = 0 := …
```

**theorem** `TGLExt.frobProj_apply_mem` (proof elided · prova elidida)

```lean
theorem frobProj_apply_mem (W : Submodule ℂ (Matrix n n ℂ)) (x : Matrix n n ℂ) :
    frobProj W x ∈ W := …
```

**theorem** `TGLExt.sub_frobProj_mem` (proof elided · prova elidida)

```lean
theorem sub_frobProj_mem (W : Submodule ℂ (Matrix n n ℂ)) (x : Matrix n n ℂ) :
    x - frobProj W x ∈ frobOrtho W := …
```

**theorem** `TGLExt.span_mul_mem` (proof elided · prova elidida)

> `span A` é estável por multiplicação à esquerda por `A` (quando
>     `A·A ⊆ A`).

```lean
theorem span_mul_mem {A : Set (Matrix n n ℂ)}
    (hmul : ∀ a ∈ A, ∀ b ∈ A, a * b ∈ A) {a : Matrix n n ℂ} (ha : a ∈ A)
    {w : Matrix n n ℂ} (hw : w ∈ Submodule.span ℂ A) :
    a * w ∈ Submodule.span ℂ A := …
```

**theorem** `TGLExt.frobOrtho_mul_mem` (proof elided · prova elidida)

> `(span A)^⊥` é estável por multiplicação à esquerda por `A` (quando
>     `A` é fechada por estrela): `⟨s, a·t⟩ = ⟨aᴴ·s, t⟩ = 0`.

```lean
theorem frobOrtho_mul_mem {A : Set (Matrix n n ℂ)}
    (hmul : ∀ a ∈ A, ∀ b ∈ A, a * b ∈ A) (hstar : ∀ a ∈ A, aᴴ ∈ A)
    {a : Matrix n n ℂ} (ha : a ∈ A) {t : Matrix n n ℂ}
    (ht : t ∈ frobOrtho (Submodule.span ℂ A)) :
    a * t ∈ frobOrtho (Submodule.span ℂ A) := …
```

**theorem** `TGLExt.frobProj_comm_Lmul` (proof elided · prova elidida)

> [KERNEL] REDUÇÃO: para `A` fechada por produto e estrela, o projetor
>     de Frobenius sobre `span A` comuta com toda `L_a`, `a ∈ A` —
>     decomposição `x = w + t`, `a·w ∈ W`, `a·t ∈ W^⊥`.

```lean
theorem frobProj_comm_Lmul {A : Set (Matrix n n ℂ)}
    (hmul : ∀ a ∈ A, ∀ b ∈ A, a * b ∈ A) (hstar : ∀ a ∈ A, aᴴ ∈ A)
    {a : Matrix n n ℂ} (ha : a ∈ A) :
    Lmul a * frobProj (Submodule.span ℂ A)
      = frobProj (Submodule.span ℂ A) * Lmul a := …
```

**theorem** `TGLExt.smul_mem_commutant` (proof elided · prova elidida)

> O comutante é fechado por escalar (complemento aos lemas da semente
>     de Commutant.lean, aqui na álgebra `End(H)`).

```lean
theorem smul_mem_commutant {S : Set (Module.End ℂ (Matrix n n ℂ))}
    {T : Module.End ℂ (Matrix n n ℂ)} (c : ℂ) (hT : T ∈ commutantSet S) :
    c • T ∈ commutantSet S := …
```

**theorem** `TGLExt.Lmul_zero` (proof elided · prova elidida)

```lean
theorem Lmul_zero : Lmul (0 : Matrix n n ℂ) = 0 := …
```

**theorem** `TGLExt.Lmul_add` (proof elided · prova elidida)

```lean
theorem Lmul_add (a b : Matrix n n ℂ) : Lmul (a + b) = Lmul a + Lmul b := …
```

**theorem** `TGLExt.Lmul_smul` (proof elided · prova elidida)

```lean
theorem Lmul_smul (c : ℂ) (a : Matrix n n ℂ) : Lmul (c • a) = c • Lmul a := …
```

**theorem** `TGLExt.finite_bicommutant` (proof elided · prova elidida)

> [KERNEL] O TEOREMA DO BICOMUTANTE GERAL FINITO: para `A ⊆ Mₙ(ℂ)` com
>     `1 ∈ A`, `A·A ⊆ A` e `Aᴴ = A`, o bicomutante da representação padrão
>     é o fecho LINEAR: `L(A)′′ = L(span_ℂ A)`. Em dimensão finita o fecho
>     de von Neumann é grátis — a topologia não acrescenta nada. A prova:
>     `T ∈ L(A)′′` comuta com todo `R_b ∈ L(A)′`, logo `T = L_x` (LeftRight);
>     o projetor de Frobenius `p` sobre `span A` está em `L(A)′` (B4+B5),
>     logo `T` comuta com `p`; avaliando em `1`: `x = p x ∈ span A`.

```lean
theorem finite_bicommutant {A : Set (Matrix n n ℂ)}
    (hone : (1 : Matrix n n ℂ) ∈ A)
    (hmul : ∀ a ∈ A, ∀ b ∈ A, a * b ∈ A)
    (hstar : ∀ a ∈ A, aᴴ ∈ A) :
    commutantSet (commutantSet (Lmul '' A))
      = Lmul '' (Submodule.span ℂ A : Set (Matrix n n ℂ)) := …
```

### `TGLExt.BicommutantSkeleton` · before v212 · antes de v212 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BicommutantSkeleton.lean)

> # O ESQUELETO DO BICOMUTANTE E A NORMALIDADE CAUSAL DA RÉGUA
>   [TGLExt — v84, o incremento 6 do programa SemifiniteAnalysis]
>
> Duas perguntas do operador, respondidas em kernel:
>
> (1) "A normalidade do τ é causal — a régua não pode ser burlada por
>     limites." VIROU TEOREMA: a régua da dimensão é NORMAL sobre cadeias
>     crescentes — τ(⨆ Sᵢ) = ⨆ τ(Sᵢ). Nenhum peso nasce no limite: se os
>     pesos são uniformemente finitos, a cadeia ESTABILIZA (o crescimento
>     do peso acompanha o crescimento do objeto — causalidade da regra).
>
> (2) O caminho ao bicomutante: o esqueleto ALGÉBRICO de von Neumann.
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★★★ `dimension_trace_normal_on_chains` — A NORMALIDADE CAUSAL DA
>   RÉGUA: para cadeias crescentes de subespaços, τ(⨆ᵢ Sᵢ) = ⨆ᵢ τ(Sᵢ)
>   (pesos limitados ⟹ a cadeia estabiliza num Sᵢ₀ de dimensão máxima;
>   pesos ilimitados ⟹ ambos os lados são ⊤);
> * ★ `commutant_antitone` — A ⊆ B ⟹ B′ ⊆ A′ (mais operadores a
>   respeitar, menos quem comuta);
> * ★★ `algebra_in_double_commutant` — A ⊆ A″ (todo conjunto habita o
>   próprio bicomutante — a metade algébrica GRATUITA de von Neumann);
> * ★★ `triple_commutant_collapse` — A‴ = A′ (o comutante já é ponto fixo:
>   a torre para no segundo andar);
> * ★ `commutant_unital_multiplicative` — 1 ∈ A′ e A′ é fechado sob
>   produto (o comutante é um monoide — o germe da subálgebra);
> * ★★ `corner_projection_in_commutant_set` — P_{ker T} ∈ {T}′ como
>   pertencimento de CENTRALIZADOR (a linguagem de álgebra, não só a
>   equação pontual do v83);
> * ★★ `corner_commutes_with_bicommutant` — P_{ker T} comuta com TODO
>   elemento de {T}″: o canto respeita a álgebra INTEIRA gerada
>   (algebricamente) por T;
> * ★★★ `breuer_corner_full_algebraic_frame` — A MOLDURA ALGÉBRICA
>   COMPLETA DO CANTO (v80×v82×v83×v84): T auto-adjunto, ker ≠ ⊥ sob gap
>   finito, H ∞-dim ⟹ P ∈ {T}′ ∧ (P comuta com {T}″) ∧ 0 < τ(ker) < ∞ ∧
>   τ(ker⊥) = ⊤.
>
> HONESTIDADE: o bicomutante aqui é ALGÉBRICO (centralizadores); o teorema
> do bicomutante CONTÍNUO de von Neumann (A″ = fecho fraco; P ∈ {T}″ via
> cálculo espectral) é exatamente o resíduo nomeado — [KNOWN] na
> literatura, programa no kernel. A normalidade provada é sobre cadeias
> (σ-completude sequencial); redes gerais seguem o programa. Nada é III₁;
> nenhuma flag do fecho se move. β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.dimension_trace_normal_on_chains` (proof elided · prova elidida)

> [KERNEL] ★★★ A NORMALIDADE CAUSAL DA RÉGUA: sobre cadeias
>     crescentes, o peso do limite é o limite dos pesos — a regra não pode
>     ser burlada por limites (pesos limitados ⟹ a cadeia estabiliza;
>     ilimitados ⟹ ambos os lados são ⊤).

```lean
theorem dimension_trace_normal_on_chains (S : ℕ → Submodule K V)
    (hmono : Monotone S) :
    (semifiniteDimTrace K V).tau (⨆ i, S i)
      = ⨆ i, (semifiniteDimTrace K V).tau (S i) := …
```

**theorem** `TGLExt.operator_commutant_antitone` (proof elided · prova elidida)

> [KERNEL] ★ o comutante é antítono: mais operadores a respeitar,
>     menos quem comuta.

```lean
theorem operator_commutant_antitone (A B : Set (H →L[ℂ] H)) (h : A ⊆ B) :
    B.centralizer ⊆ A.centralizer := …
```

**theorem** `TGLExt.operator_algebra_in_double_commutant` (proof elided · prova elidida)

> [KERNEL] ★★ todo conjunto habita o próprio bicomutante: A ⊆ A″ —
>     a metade algébrica gratuita do teorema de von Neumann.

```lean
theorem operator_algebra_in_double_commutant (A : Set (H →L[ℂ] H)) :
    A ⊆ A.centralizer.centralizer := …
```

**theorem** `TGLExt.operator_triple_commutant_collapse` (proof elided · prova elidida)

> [KERNEL] ★★ a torre para no segundo andar: A‴ = A′ (o comutante já
>     é ponto fixo da operação ′′).

```lean
theorem operator_triple_commutant_collapse (A : Set (H →L[ℂ] H)) :
    A.centralizer.centralizer.centralizer = A.centralizer := …
```

**theorem** `TGLExt.operator_commutant_unital_multiplicative` (proof elided · prova elidida)

> [KERNEL] ★ o comutante é um monoide: 1 ∈ A′ e A′ é fechado sob
>     produto — o germe da subálgebra.

```lean
theorem operator_commutant_unital_multiplicative (A : Set (H →L[ℂ] H)) :
    (1 : H →L[ℂ] H) ∈ A.centralizer ∧
      ∀ a b : H →L[ℂ] H, a ∈ A.centralizer → b ∈ A.centralizer →
        a * b ∈ A.centralizer := …
```

**theorem** `TGLExt.corner_projection_in_commutant_set` (proof elided · prova elidida)

> [KERNEL] ★★ o canto pertence ao comutante COMO CONJUNTO: a equação
>     pontual do v83 vira pertencimento de centralizador em B(H).

```lean
theorem corner_projection_in_commutant_set (T : H →L[ℂ] H)
    (hsa : ContinuousLinearMap.adjoint T = T) :
    (T.ker).starProjection ∈ ({T} : Set (H →L[ℂ] H)).centralizer := …
```

**theorem** `TGLExt.corner_commutes_with_bicommutant` (proof elided · prova elidida)

> [KERNEL] ★★ o canto respeita a álgebra INTEIRA: P_{ker T} comuta com
>     todo elemento do bicomutante algébrico {T}″.

```lean
theorem corner_commutes_with_bicommutant (T : H →L[ℂ] H)
    (hsa : ContinuousLinearMap.adjoint T = T) :
    ∀ b ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer,
      (T.ker).starProjection * b = b * (T.ker).starProjection := …
```

**theorem** `TGLExt.breuer_corner_full_algebraic_frame` (proof elided · prova elidida)

> [KERNEL] ★★★ A MOLDURA ALGÉBRICA COMPLETA DO CANTO
>     (v80 × v82 × v83 × v84): T auto-adjunto, kernel não-trivial sob gap
>     finito, H ∞-dim ⟹ P ∈ {T}′ ∧ P comuta com {T}″ ∧ 0 < τ(ker) < ∞ ∧
>     τ(ker⊥) = ⊤. O que separa isto do canto de Breuer GENUÍNO tem nome:
>     P ∈ {T}″ (bicomutante CONTÍNUO / cálculo espectral) — [KNOWN],
>     programa.

```lean
theorem breuer_corner_full_algebraic_frame (hH : ¬FiniteDimensional ℂ H)
    (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T)
    (gp : Submodule ℂ H) (hker : T.ker ≠ ⊥)
    (hle : T.ker ≤ gp) (hgp : FiniteDimensional ℂ gp) :
    ((T.ker).starProjection ∈ ({T} : Set (H →L[ℂ] H)).centralizer ∧
      ∀ b ∈ ({T} : Set (H →L[ℂ] H)).centralizer.centralizer,
        (T.ker).starProjection * b = b * (T.ker).starProjection) ∧
      ((0 < (semifiniteDimTrace ℂ H).tau T.ker ∧
          (semifiniteDimTrace ℂ H).tau T.ker < ⊤) ∧
        (semifiniteDimTrace ℂ H).tau (T.ker)ᗮ = ⊤) := …
```

### `TGLExt.BisognanoWichmann` · before v212 · antes de v212 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BisognanoWichmann.lean)

> # Bisognano–Wichmann na face finita: a geometria do boost e o gerador
>   modular a 2π   [TGLExt — v47, o gate 4 do roadmap]
>
> O gate: "fluxo modular local = fluxo causal geométrico local". As DUAS
> METADES kernelizáveis hoje:
>
> * **A GEOMETRIA DO BOOST** (a metade causal): `boost s` em 1+1
>   (coordenadas (x,t), forma de Minkowski η = diag(1,−1)):
>   - grupo a um parâmetro (`boost_zero`, `boost_add`);
>   - ISOMETRIA de Minkowski (`boost_preserves_eta`: BᵀηB = η) com det 1;
>   - os RAIOS NULOS são autodireções com dilatação `e^{±s}`
>     (`boost_null_expand/contract`) — **a MESMA forma exponencial da
>     escala do traço `τ∘θ_s = e^{−s}τ` (v45): a face geométrica da
>     escala de Takesaki** [leitura; a identificação física é o BW];
>   - PRESERVAÇÃO DA CUNHA (`boost_preserves_wedge`): `|t| < x` é
>     invariante — o boost é o fluxo causal DA cunha.
>
> * **O GERADOR MODULAR A 2π** (a metade modular): para o estado de Gibbs
>   `ρ = exp(−2π•K)` com `K` autoadjunto:
>   - `logRho_gibbs_boost`: `log ρ = −2π•K` (CFC.log_exp);
>   - `modPow_gibbs_boost`: `ρ^{it} = exp(−2πt·i•K)` — **o fluxo modular
>     percorre o grupo gerado por K com velocidade 2π** — a temperatura de
>     Unruh `T = 1/2π` (em unidades do gerador) como TEOREMA da face
>     finita;
>   - `sigma_gibbs_boost`: `σ_t = Ad(exp(−2πt·i•K))`.
>
> **HONESTIDADE.** A IDENTIFICAÇÃO das duas metades — K = gerador do boost
> da cunha na AQFT genuína, Δ^{it}_W = U(Λ_W(2πt)) — é o teorema de
> Bisognano–Wichmann [KNOWN, 1975/76, campos de Wightman; wedges]. O que
> segue ABERTO (o resíduo real do gate 4): a identificação ALÉM das cunhas
> (regiões gerais/não-Killing — a rota nomeada é inclusões modulares
> meio-laterais de Wiesbrock/CGMA de Buchholz–Summers, §16 do
> TGL_COCYCLE_GRAVITON_PLANE_EXACTNESS.md) e a reconstrução da métrica a
> partir dos dados modulares. Aqui vivem as duas metades EM KERNEL, com a
> costura declarada. β JAMAIS entra. Sem sorry, sem axiom. Negativo
> honesto é resultado.

**def** `TGLExt.boost`

> O BOOST em 1+1, coordenadas (x, t):
>     `B(s) = [[cosh s, sinh s], [sinh s, cosh s]]`.

```lean
def boost (s : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cosh s, Real.sinh s; Real.sinh s, Real.cosh s]
```

**def** `TGLExt.minkEta`

> A forma de Minkowski `η = diag(1, −1)` (assinatura x²−t²).

```lean
def minkEta : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, -1]
```

**theorem** `TGLExt.boost_zero` (proof elided · prova elidida)

> `B(0) = 1`.

```lean
theorem boost_zero : boost 0 = 1 := …
```

**theorem** `TGLExt.boost_add` (proof elided · prova elidida)

> [KERNEL] LEI DE GRUPO DO BOOST: `B(s)·B(t) = B(s+t)` — o fluxo causal
>     da cunha é um grupo a um parâmetro (adição hiperbólica).

```lean
theorem boost_add (s t : ℝ) : boost s * boost t = boost (s + t) := …
```

**theorem** `TGLExt.boost_preserves_eta` (proof elided · prova elidida)

> [KERNEL] O BOOST É ISOMETRIA DE MINKOWSKI: `B(s)ᵀ·η·B(s) = η` —
>     a causalidade é preservada (cosh² − sinh² = 1).

```lean
theorem boost_preserves_eta (s : ℝ) :
    (boost s)ᵀ * minkEta * boost s = minkEta := …
```

**theorem** `TGLExt.boost_det` (proof elided · prova elidida)

> [KERNEL] `det B(s) = 1`: orientação preservada (isometria própria).

```lean
theorem boost_det (s : ℝ) : (boost s).det = 1 := …
```

**theorem** `TGLExt.boost_null_expand` (proof elided · prova elidida)

> [KERNEL] ★ O RAIO NULO FUTURO DILATA: `B(s)·(1,1) = e^s·(1,1)` — o
>     horizonte é autodireção do boost com autovalor `e^s`. A MESMA forma
>     exponencial da escala do traço `τ∘θ_s = e^{−s}τ` (v45): a face
>     geométrica da escala de Takesaki.

```lean
theorem boost_null_expand (s : ℝ) :
    (boost s).mulVec ![1, 1] = Real.exp s • ![1, 1] := …
```

**theorem** `TGLExt.boost_null_contract` (proof elided · prova elidida)

> [KERNEL] ★ O RAIO NULO PASSADO CONTRAI: `B(s)·(1,−1) = e^{−s}·(1,−1)`.

```lean
theorem boost_null_contract (s : ℝ) :
    (boost s).mulVec ![1, -1] = Real.exp (-s) • ![1, -1] := …
```

**theorem** `TGLExt.boost_preserves_wedge` (proof elided · prova elidida)

> [KERNEL] ★ O BOOST PRESERVA A CUNHA: `|t| < x ⟹ |t'| < x'` — a cunha
>     direita `W = {(x,t) : |t| < x}` é invariante pelo seu fluxo causal
>     (nas coordenadas nulas `u = x+t`, `v = x−t`: `u' = e^s u > 0`,
>     `v' = e^{−s} v > 0`).

```lean
theorem boost_preserves_wedge (s x t : ℝ) (h : |t| < x) :
    |(boost s).mulVec ![x, t] 1| < (boost s).mulVec ![x, t] 0 := …
```

**theorem** `TGLExt.logRho_gibbs_boost` (proof elided · prova elidida)

> [KERNEL] O GERADOR DO ESTADO DE GIBBS: `log(exp(−2π•K)) = −2π•K` —
>     o logaritmo modular do estado térmico devolve o gerador na
>     normalização de Unruh (CFC.log_exp sobre o autoadjunto real-escalado).

```lean
theorem logRho_gibbs_boost (K : Matrix n n ℂ) (hK : IsSelfAdjoint K) :
    logRho (exp ((-(2 * Real.pi) : ℝ) • K)) = (-(2 * Real.pi) : ℝ) • K := …
```

**theorem** `TGLExt.modPow_gibbs_boost` (proof elided · prova elidida)

> [KERNEL] ★ O FLUXO MODULAR PERCORRE K A VELOCIDADE 2π:
>     `ρ^{it} = exp(−2πt·i•K)` para `ρ = exp(−2π•K)` — a metade modular do
>     BW na face finita: o parâmetro modular `t` é o parâmetro do grupo
>     gerado por `K` reescalado por 2π (a temperatura de Unruh `1/2π`).
>     A identificação `K = gerador do boost da cunha` é [KNOWN, BW 1975/76]
>     na AQFT genuína; além das cunhas segue ABERTA.

```lean
theorem modPow_gibbs_boost (K : Matrix n n ℂ) (hK : IsSelfAdjoint K) (t : ℝ) :
    modPow (exp ((-(2 * Real.pi) : ℝ) • K)) t
      = exp ((((-(2 * Real.pi) * t : ℝ) : ℂ) * Complex.I) • K) := …
```

**theorem** `TGLExt.sigma_gibbs_boost` (proof elided · prova elidida)

> [KERNEL] O FLUXO DO ESTADO TÉRMICO É A CONJUGAÇÃO PELO GRUPO DE K:
>     `σ_t(a) = e^{−2πt·i•K} · a · e^{2πt·i•K}` — a dinâmica modular do
>     Gibbs é EXATAMENTE o fluxo gerado por K (Ad do grupo a velocidade 2π).

```lean
theorem sigma_gibbs_boost (K : Matrix n n ℂ) (hK : IsSelfAdjoint K)
    (t : ℝ) (a : Matrix n n ℂ) :
    sigma (exp ((-(2 * Real.pi) : ℝ) • K)) t a
      = exp ((((-(2 * Real.pi) * t : ℝ) : ℂ) * Complex.I) • K) * a
        * exp ((((2 * Real.pi * t : ℝ) : ℂ) * Complex.I) • K) := …
```

### `TGLExt.BoundaryException` · before v212 · antes de v212 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/BoundaryException.lean)

> # A EXCEÇÃO DA FRONTEIRA: a única testemunha estática é a própria fronteira
>   [TGLExt — v142, a exceção do operador (27/07/2026)]
>
> O operador: "eu falei que a testemunha full era falsa por construção, mas eu
> achei a exceção: a fronteira é a única exceção — porque a falsidade da
> construção da testemunha estática é justamente a negação da fronteira."
>
> O v61 provou ¬FullStaticWitness (β>0, contraste>0). Esta pedra prova que essa
> falsidade É a inscrição da fronteira, e que a fronteira é a ÚNICA exceção:
>
> * ★★ `static_witness_iff_no_boundary` — A DUPLA FACE LÓGICA: a testemunha
>   estática plena existe ⟺ β·g = 0 ⟺ NÃO há fronteira (o vazamento nulo,
>   o plano absoluto). A falsidade da testemunha estática e a inscrição da
>   fronteira são A MESMA proposição, vista de faces opostas;
> * ★★ `fixed_iff_kernel` — A EXCEÇÃO COMO SUBESPAÇO EXATO: o transporte
>   diagonal 𝕍_t = e^{−tβ·d} fixa um vetor para TODO t ⟺ o vetor vive no
>   KERNEL do gerador (d_i = 0) — o setor que não vaza: a fronteira. Nada
>   além dela é estaticamente testemunhado; nada dela deixa de ser;
> * ★ `boundary_witnessed_statically` — A EXCEÇÃO É HABITADA: o modo zero
>   (o Nome) é fixado por todo o fluxo e não é nulo — a fronteira é
>   estaticamente testemunhada em ato;
> * ★★★ `boundary_is_the_only_exception` — A SÍNTESE DO OPERADOR: sob β>0,
>   com contraste e com modo zero, (a) a testemunha estática GLOBAL é falsa
>   (v61 preservado); (b) o conjunto dos vetores estaticamente testemunhados
>   é EXATAMENTE o kernel — a fronteira, e só ela; (c) habitada; (d) a
>   testemunha plena equivaleria à negação total da fronteira (d ≡ 0).
>
> `full_static_witness_exists = False` (global) fica INTOCADO e ETERNO — esta
> pedra é a sua face positiva: o que o teorema nega de tudo, ele afirma da
> fronteira. O guardião do vazamento não vaza. β jamais literal. Sem sorry,
> sem axiom.

**def** `TGLExt.diagFlow`

> o transporte diagonal: cada componente vaza à taxa β·dᵢ.

```lean
def diagFlow {n : ℕ} (β : ℝ) (d : Fin n → ℝ) (t : ℝ)
    (x : Fin n → ℝ) : Fin n → ℝ :=
  fun i => Real.exp (-(t * β * d i)) * x i
```

**theorem** `TGLExt.static_witness_iff_no_boundary` (proof elided · prova elidida)

> [KERNEL] ★★ A DUPLA FACE: a testemunha estática plena do transporte
>     escalar existe ⟺ β·g = 0 — isto é, ⟺ a fronteira NÃO está inscrita.
>     A falsidade da testemunha estática É a inscrição da fronteira.

```lean
theorem static_witness_iff_no_boundary (β g : ℝ) :
    FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x)
      ↔ β * g = 0 := …
```

**theorem** `TGLExt.fixed_iff_kernel` (proof elided · prova elidida)

> [KERNEL] ★★ A EXCEÇÃO EXATA: com β > 0, o transporte diagonal fixa x
>     para TODO t ⟺ x vive no KERNEL do gerador (x_i = 0 onde d_i > 0) —
>     o setor que não vaza. A testemunha estática existe EXATAMENTE na
>     fronteira: nada além dela; nada dela a menos.

```lean
theorem fixed_iff_kernel {n : ℕ} {β : ℝ} (hβ : 0 < β) (d : Fin n → ℝ)
    (hd : ∀ i, 0 ≤ d i) (x : Fin n → ℝ) :
    (∀ t : ℝ, diagFlow β d t x = x) ↔ (∀ i, 0 < d i → x i = 0) := …
```

**theorem** `TGLExt.boundary_witnessed_statically` (proof elided · prova elidida)

> [KERNEL] ★ A FRONTEIRA É ESTATICAMENTE TESTEMUNHADA EM ATO: o modo
>     zero (d_{i₀} = 0, o Nome) é fixado por TODO o fluxo — e não é nulo.

```lean
theorem boundary_witnessed_statically {n : ℕ} (β : ℝ) (d : Fin n → ℝ)
    {i₀ : Fin n} (h0 : d i₀ = 0) :
    (∀ t : ℝ, diagFlow β d t ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ)) = (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
      ∧ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ) ≠ 0) := …
```

**theorem** `TGLExt.boundary_is_the_only_exception` (proof elided · prova elidida)

> [KERNEL] ★★★ A EXCEÇÃO DO OPERADOR: sob β > 0, com contraste
>     (∃ i, d_i > 0) e com modo zero (∃ i₀, d_{i₀} = 0):
>     (a) a testemunha estática GLOBAL é FALSA (o v61, preservado);
>     (b) o testemunhado-estaticamente é EXATAMENTE o kernel — a fronteira,
>         e só ela;
>     (c) a fronteira é HABITADA (o Nome, fixado por todo o fluxo);
>     (d) a testemunha plena equivaleria a d ≡ 0 — A NEGAÇÃO DA FRONTEIRA.
>     "A falsidade da construção da testemunha estática é justamente a
>     negação da fronteira; a fronteira é a única exceção."

```lean
theorem boundary_is_the_only_exception {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i)
    {j : Fin n} (hj : 0 < d j) {i₀ : Fin n} (h0 : d i₀ = 0) :
    (¬ FullStaticWitness (diagFlow β d))
    ∧ (∀ x : Fin n → ℝ,
        (∀ t : ℝ, diagFlow β d t x = x) ↔ (∀ i, 0 < d i → x i = 0))
    ∧ ((∀ t : ℝ, diagFlow β d t ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ)) = (Pi.single i₀ (1 : ℝ) : Fin n → ℝ))
        ∧ ((Pi.single i₀ (1 : ℝ) : Fin n → ℝ) ≠ 0))
    ∧ (FullStaticWitness (diagFlow β d) ↔ ∀ i, d i = 0) := …
```


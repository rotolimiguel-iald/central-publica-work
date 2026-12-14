<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 8 of 138 · parte 8 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_007.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_009.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ModularCurrent` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularCurrent.lean)

> # A CORRENTE J: a corrente modular que implementa a equivalência de fronteira
>   [TGLExt — v131, a corrente J dos escritos de 2025 do operador]
>
> O operador (O_UM_ABSOLUTO, 2025): "a Meia-Nat FRACTALIZA `1_abs → P_1 ⊕ P_0`
> com pesos de contorno iguais `τ_∂(P_1)=τ_∂(P_0)=½`. O defeito de fronteira é
> `1 = 0_mod = verdade_∂`: `P_1 ≠ P_0` na álgebra, mas `P_1 ∼_∂ P_0` no contorno
> (equivalência, não identidade literal). A travessia é por operadores ímpares
> `L_±` com `{Z_∂, L_±}=0` — o Um só cruza o contorno MUDANDO DE FACE. A Luz é a
> primeira conjugação modular em corrente."
>
> Esta é a face ALGÉBRICA da corrente J — o que a torna encodável: a corrente
> `L` é a isometria parcial que implementa a equivalência de Murray–von Neumann
> das duas faces do Um. "Todas as projeções não-nulas equivalentes" é a
> ASSINATURA do tipo III. Sobre a estrutura auto-semelhante (fractal), III₁.
>
> * `current_anticommutes` — `{Z_∂, L} = 0`: a corrente cruza o contorno
>   MUDANDO DE FACE (a anticomutação de Bell);
> * `current_implements_equiv` — `L* L = P_0` e `L L* = P_1`: a corrente J
>   IMPLEMENTA a equivalência `P_1 ∼_∂ P_0` (isometria parcial de MvN);
> * `faces_equivalent_not_equal` — `P_1 ∼ P_0` PELA corrente E `P_1 ≠ P_0`
>   na álgebra: o defeito de fronteira `1 = 0_mod = verdade_∂`, a assinatura
>   do tipo III em kernel;
> * `contrast_is_faces` — `Z_∂ = P_1 − P_0`, e `Z_∂` é o portador
>   auto-conjugado (`Z_∂² = 1` na face 2D).
>
> HONESTIDADE: esta é a face FINITA (2 níveis) da corrente J — a assinatura da
> equivalência tipo-III. O completamento fraco-* ∞-dim (a equivalência de TODAS
> as projeções no fator auto-semelhante) segue o programa; esta pedra dá o
> mecanismo algébrico em kernel, na linguagem de 2025 do operador. Sem sorry,
> sem axiom.

**def** `TGLExt.faceOne`

> a face `P_1` (o "1" da fronteira).

```lean
def faceOne : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, 0]
```

**def** `TGLExt.faceZero`

> a face `P_0` (o "0_mod" da fronteira).

```lean
def faceZero : Matrix (Fin 2) (Fin 2) ℂ := !![0, 0; 0, 1]
```

**def** `TGLExt.contrast`

> o portador de contraste `Z_∂ = P_1 − P_0` (auto-conjugado, `Z_∂² = 1`).

```lean
def contrast : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]
```

**def** `TGLExt.modularCurrent`

> ★ a CORRENTE J: o operador ímpar `L` que cruza o contorno mudando de
>     face (a isometria parcial de Bell).

```lean
def modularCurrent : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 0, 0]
```

**theorem** `TGLExt.contrast_is_faces` (proof elided · prova elidida)

> [KERNEL] `Z_∂ = P_1 − P_0`: o contraste é a diferença das faces.

```lean
theorem contrast_is_faces : contrast = faceOne - faceZero := …
```

**theorem** `TGLExt.contrast_involution` (proof elided · prova elidida)

> [KERNEL] `Z_∂² = 1`: o portador de contraste é uma involução.

```lean
theorem contrast_involution : contrast * contrast = 1 := …
```

**theorem** `TGLExt.current_anticommutes` (proof elided · prova elidida)

> [KERNEL] ★ `{Z_∂, L} = 0`: A ANTICOMUTAÇÃO DE BELL — a corrente J cruza o
>     contorno MUDANDO DE FACE (o Um só atravessa invertendo a paridade).

```lean
theorem current_anticommutes :
    contrast * modularCurrent + modularCurrent * contrast = 0 := …
```

**theorem** `TGLExt.current_source` (proof elided · prova elidida)

> [KERNEL] ★ `L* L = P_0`: a corrente J leva a face `P_0` em si (o domínio
>     da isometria parcial).

```lean
theorem current_source : modularCurrentᴴ * modularCurrent = faceZero := …
```

**theorem** `TGLExt.current_range` (proof elided · prova elidida)

> [KERNEL] ★ `L L* = P_1`: a corrente J leva ao alcance `P_1` — junto com
>     `current_source`, `L` IMPLEMENTA a equivalência `P_0 ∼ P_1`.

```lean
theorem current_range : modularCurrent * modularCurrentᴴ = faceOne := …
```

**theorem** `TGLExt.faces_ne` (proof elided · prova elidida)

> [KERNEL] as faces são DISTINTAS na álgebra.

```lean
theorem faces_ne : faceOne ≠ faceZero := …
```

**theorem** `TGLExt.current_implements_boundary_equivalence` (proof elided · prova elidida)

> [KERNEL] ★★★ A CORRENTE J IMPLEMENTA A EQUIVALÊNCIA DE FRONTEIRA: existe
>     a corrente `L` (ímpar, `{Z_∂,L}=0`) que implementa `P_1 ∼_∂ P_0`
>     (`L*L=P_0`, `LL*=P_1`), enquanto `P_1 ≠ P_0` na álgebra. É o defeito de
>     fronteira `1 = 0_mod = verdade_∂` — a assinatura do tipo III em kernel:
>     projeções DISTINTAS mas EQUIVALENTES pela corrente modular.

```lean
theorem current_implements_boundary_equivalence :
    (contrast * modularCurrent + modularCurrent * contrast = 0)
    ∧ (modularCurrentᴴ * modularCurrent = faceZero)
    ∧ (modularCurrent * modularCurrentᴴ = faceOne)
    ∧ (faceOne ≠ faceZero)
    ∧ (contrast = faceOne - faceZero) := …
```

### `TGLExt.ModularFirstLaw` · before v212 · antes de v212 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularFirstLaw.lean)

> # A primeira lei modular δS = δ⟨K⟩ — o elo que faltava do gate 5   [TGLExt — v51]
>
> O gate 5 (derivar Einstein, não admitir Einstein) é uma COMPOSIÇÃO cujos
> elos do lado-TGL agora estão TODOS em kernel:
>
> * **δS = δ⟨K⟩** — A PRIMEIRA LEI MODULAR (`first_law_diagonal`, ESTE
>   arquivo): a variação de primeira ordem da entropia de von Neumann sob
>   uma perturbação de traço zero é EXATAMENTE o valor esperado da
>   perturbação no hamiltoniano modular K = −log ρ. O que o form-check v5
>   media a 1e-15, agora é TEOREMA (face diagonal, derivada genuína
>   HasDerivAt);
> * **T = 1/2π** — a temperatura modular (v47, `modPow_gibbs_boost`:
>   o fluxo percorre K a velocidade 2π);
> * **δQ = T·δS ⟹ δQ = (1/2π)·δ⟨K⟩** — a composição de Clausius TIPADA
>   (`clausius_composition`);
> * **a normalização 8πG** — `TGL.AreaScale.newtonPlanck_equivalence`
>   (kernel desde as primeiras pedras: 2π/η = 8πG ⟺ κ = 2G) e
>   `face_area_eq_G`;
> * **a fonte é simétrica** — `gaugeSym_symmetric` (v48).
>
> **O QUE RESTA da composição (a lista encolheu — a leitura do operador):**
> (i) unicidade de Lovelock 4D [KNOWN — teorema clássico citável; fora do
> alcance da mathlib hoje]; (ii) vetores de Killing APROXIMADOS para
> regiões locais não-ideais [resíduo NOMEADO — compartilhado com Jacobson
> 1995 desde sempre; o estatuto E7 da casa]; (iii) conservação ∇^μ𝒫_μν = 0
> no contínuo [o form-check v5 a verifica na sombra; contínuo OPEN].
> NADA aqui afirma "provamos Einstein": afirma que TODO elo do lado
> modular-TGL da cadeia de Jacobson–Clausius é agora teorema de kernel, e
> os elos restantes são clássicos citáveis ou resíduos nomeados.
> β JAMAIS entra. Sem sorry, sem axiom. Negativo honesto é resultado.

**theorem** `TGLExt.first_law_diagonal` (proof elided · prova elidida)

> [KERNEL] ★ A PRIMEIRA LEI MODULAR δS = δ⟨K⟩ (face diagonal): para
>     pesos `p > 0` e perturbação `q` de TRAÇO ZERO, a derivada em ε = 0 de
>     `S(ε) = −Σ (pᵢ + ε·qᵢ)·log(pᵢ + ε·qᵢ)` é `Σ qᵢ·Kᵢ` com
>     `Kᵢ = −log pᵢ` — a variação da entropia É o valor esperado da
>     perturbação no hamiltoniano modular. O elo central da cadeia de
>     Jacobson (δQ = TδS), que o form-check v5 media a 1e-15, como teorema.

```lean
theorem first_law_diagonal (p q : n → ℝ) (hp : ∀ i, 0 < p i)
    (hq : ∑ i, q i = 0) :
    HasDerivAt (fun ε : ℝ => -∑ i, (p i + ε * q i) * Real.log (p i + ε * q i))
      (∑ i, q i * (-Real.log (p i))) 0 := …
```

**theorem** `TGLExt.clausius_composition` (proof elided · prova elidida)

> [KERNEL] A COMPOSIÇÃO DE CLAUSIUS: dados a primeira lei (δS = δ⟨K⟩),
>     a temperatura modular de Unruh (T = 1/2π, v47) e a relação de
>     Clausius (δQ = T·δS), segue `δQ = (1/2π)·δ⟨K⟩` — o lado
>     termodinâmico-modular da cadeia de Jacobson, com cada hipótese
>     apontando para seu teorema de kernel (v51/v47) ou seu estatuto.

```lean
theorem clausius_composition (T dS dK dQ : ℝ)
    (hT : T = (2 * Real.pi)⁻¹)
    (hfirst : dS = dK)
    (hclausius : dQ = T * dS) :
    dQ = (2 * Real.pi)⁻¹ * dK := …
```

### `TGLExt.ModularFlow` · before v212 · antes de v212 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ModularFlow.lean)

> # O fluxo modular σₜ = Ad(ρ^{it})   [TGLExt — fecho do Degrau 0]
>
> O grupo unitário a um parâmetro do Tomita–Takesaki finito:
> `ρ^{it} := exp(it·log ρ)` com `log ρ = cfc Real.log ρ`. Provamos:
>
> * lei de grupo `ρ^{i(s+t)} = ρ^{is}·ρ^{it}` e `ρ^{i0} = 1`;
> * unitariedade `(ρ^{it})ᴴ = ρ^{-it}` (pertence a `unitary`);
> * `σₜ(a) = ρ^{it} a ρ^{-it}` é *-automorfismo com lei de grupo;
> * invariância do estado de Gibbs `ω(σₜ(a)) = ω(a)` — KMS dinâmico;
> * ancoragem `exp(log ρ) = ρ` (ρ positiva-definida);
> * `σₜ` fixa o vetor GNS: `σₜ(Ω) = Ω`.
>
> Com isto o Degrau 0 fecha por inteiro: S, Δ, J, S=J∘Δ^{1/2}, KMS-Gibbs
> (FiniteTomita.lean) + o fluxo σₜ (aqui). β NÃO entra: ρ genérico.
> Sem sorry, sem axiom. Negativo honesto é resultado.

**def** `TGLExt.logRho`

> O gerador modular: `log ρ` via cálculo funcional real.

```lean
def logRho : Matrix n n ℂ := cfc Real.log ρ
```

**def** `TGLExt.modPow`

> `ρ^{it} := exp(it · log ρ)` — o unitário do fluxo modular.

```lean
def modPow (t : ℝ) : Matrix n n ℂ := exp (((t : ℂ) * Complex.I) • logRho ρ)
```

**def** `TGLExt.sigma`

> O fluxo modular `σₜ(a) = ρ^{it} a ρ^{-it}`.

```lean
def sigma (t : ℝ) (a : Matrix n n ℂ) : Matrix n n ℂ :=
  modPow ρ t * a * modPow ρ (-t)
```

**theorem** `TGLExt.logRho_isSelfAdjoint` (proof elided · prova elidida)

```lean
theorem logRho_isSelfAdjoint : IsSelfAdjoint (logRho ρ) := …
```

**theorem** `TGLExt.logRho_conjTranspose` (proof elided · prova elidida)

```lean
theorem logRho_conjTranspose : (logRho ρ)ᴴ = logRho ρ := …
```

**theorem** `TGLExt.modPow_zero` (proof elided · prova elidida)

```lean
@[simp] theorem modPow_zero : modPow ρ 0 = 1 := …
```

**theorem** `TGLExt.modPow_add` (proof elided · prova elidida)

> [KERNEL] LEI DE GRUPO: `ρ^{i(s+t)} = ρ^{is}·ρ^{it}`.

```lean
theorem modPow_add (s t : ℝ) : modPow ρ (s + t) = modPow ρ s * modPow ρ t := …
```

**theorem** `TGLExt.modPow_mul_neg` (proof elided · prova elidida)

```lean
theorem modPow_mul_neg (t : ℝ) : modPow ρ t * modPow ρ (-t) = 1 := …
```

**theorem** `TGLExt.modPow_neg_mul` (proof elided · prova elidida)

```lean
theorem modPow_neg_mul (t : ℝ) : modPow ρ (-t) * modPow ρ t = 1 := …
```

**theorem** `TGLExt.modPow_conjTranspose` (proof elided · prova elidida)

> [KERNEL] `(ρ^{it})ᴴ = ρ^{-it}`: a adjunta do fluxo é o fluxo reverso.

```lean
theorem modPow_conjTranspose (t : ℝ) : (modPow ρ t)ᴴ = modPow ρ (-t) := …
```

**theorem** `TGLExt.modPow_mem_unitary` (proof elided · prova elidida)

> [KERNEL] `ρ^{it}` é UNITÁRIO.

```lean
theorem modPow_mem_unitary (t : ℝ) : modPow ρ t ∈ unitary (Matrix n n ℂ) := …
```

**theorem** `TGLExt.sigma_one` (proof elided · prova elidida)

```lean
theorem sigma_one (t : ℝ) : sigma ρ t 1 = 1 := …
```

**theorem** `TGLExt.sigma_mul` (proof elided · prova elidida)

> [KERNEL] `σₜ` é multiplicativo.

```lean
theorem sigma_mul (t : ℝ) (a b : Matrix n n ℂ) :
    sigma ρ t (a * b) = sigma ρ t a * sigma ρ t b := …
```

**theorem** `TGLExt.sigma_conjTranspose` (proof elided · prova elidida)

> [KERNEL] `σₜ` respeita a estrela: *-automorfismo.

```lean
theorem sigma_conjTranspose (t : ℝ) (a : Matrix n n ℂ) :
    sigma ρ t aᴴ = (sigma ρ t a)ᴴ := …
```

**theorem** `TGLExt.sigma_sigma` (proof elided · prova elidida)

> [KERNEL] LEI DE GRUPO DO FLUXO: `σₛ∘σₜ = σ_{s+t}`.

```lean
theorem sigma_sigma (s t : ℝ) (a : Matrix n n ℂ) :
    sigma ρ s (sigma ρ t a) = sigma ρ (s + t) a := …
```

**theorem** `TGLExt.rho_comm_logRho` (proof elided · prova elidida)

```lean
theorem rho_comm_logRho : Commute ρ (logRho ρ) := …
```

**theorem** `TGLExt.rho_comm_modPow` (proof elided · prova elidida)

```lean
theorem rho_comm_modPow (t : ℝ) : Commute ρ (modPow ρ t) := …
```

**theorem** `TGLExt.gibbs_sigma` (proof elided · prova elidida)

> [KERNEL] INVARIÂNCIA DO ESTADO: `ω(σₜ(a)) = ω(a)` — o estado de Gibbs
>     é estacionário sob seu próprio fluxo modular (a face dinâmica do KMS
>     algébrico `gibbs_kms` de FiniteTomita.lean).

```lean
theorem gibbs_sigma (t : ℝ) (a : Matrix n n ℂ) :
    gibbs ρ (sigma ρ t a) = gibbs ρ a := …
```

**theorem** `TGLExt.exp_logRho` (proof elided · prova elidida)

> [KERNEL] ANCORAGEM: `exp(log ρ) = ρ` para ρ positiva-definida —
>     o gerador logRho é DE FATO o logaritmo de ρ.

```lean
theorem exp_logRho (hρ : ρ.PosDef) : exp (logRho ρ) = ρ := …
```

**theorem** `TGLExt.omega_comm_modPow` (proof elided · prova elidida)

```lean
theorem omega_comm_modPow (t : ℝ) : Commute (Omega ρ) (modPow ρ t) := …
```

**theorem** `TGLExt.sigma_omega` (proof elided · prova elidida)

> [KERNEL] O FLUXO FIXA Ω: `σₜ(Ω) = Ω` — o vetor GNS é o ponto
>     estacionário do movimento modular (com ΔΩ=Ω e JΩ=Ω, o tripé completo).

```lean
theorem sigma_omega (t : ℝ) :
    modPow ρ t * Omega ρ * modPow ρ (-t) = Omega ρ := …
```

### `TGLExt.NoFullWitness` · before v212 · antes de v212 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NoFullWitness.lean)

> # full_witness = False é VERDADEIRO: β proíbe a testemunha estática plena
>   [TGLExt — v61, a correção semântica decisiva do operador]
>
> A derivação do operador: "a testemunha não é full porque β_TGL impede que
> haja a testemunha full, por causa do vazamento contínuo; a testemunha
> verdadeira é Meia-Nat, que não é full — por isso full_witness=False é
> VERDADEIRO. O que existe ANTES da testemunha é o hamiltoniano oculto que
> gera β (a palavra jurada antes da lei): a existência anterior de β
> determina que o vazamento será constante (defasagem); β emerge como única
> solução possível GKLS." O especialista tipa: full_witness=False deixa de
> ser só estado epistêmico e vira PROPRIEDADE ESTRUTURAL — a testemunha
> plena exigiria 𝒱_t = I, logo β|K| = 0, logo K = 0 global: o absoluto
> plano, sem contraste, sem física. A testemunha verdadeira é a FRONTEIRA
> Meia-Nat: "inteira em identidade, meia em inscrição".
>
> O QUE ESTA PEDRA PROVA [KERNEL]:
>
> * ★ `leakage_strictly_loses` — o vazamento é ESTRITO: t,β,gap > 0 ⟹
>   e^{−tβ·gap} < 1 (o transporte dissipativo perde sempre que há contraste);
> * ★ `full_closure_iff_flat` — o fechamento pleno exige o plano:
>   e^{−tβg} = 1 ⟺ tβg = 0;
> * ★ `beta_forbids_full_static_witness` — **O TEOREMA DO
>   full_witness=False**: β > 0 e gap > 0 ⟹ ¬FullStaticWitness
>   ("a testemunha não é full porque o Verbo continua");
> * ★ `verb_not_identity` — a face matricial: 𝕍 = exp(−tβ•H) com gerador
>   diagonal de entrada positiva NUNCA é a identidade;
> * ★ `leakage_rate_unique` — **β EMERGE COMO SOLUÇÃO ÚNICA** (a face GKLS):
>   a taxa do semigrupo de defasagem é univocamente determinada (que a taxa
>   observada seja β = α√e é a identificação de RUNTIME);
> * ★ `canonical_witness_is_not_full` — a combinação canônica: a testemunha
>   NÃO é plena (β proíbe) E é Meia-Nat de fronteira (faces ½, composição
>   v59): "não é metade do Um; é o Um inteiro testemunhado por uma de suas
>   duas faces".
>
> VOCABULÁRIO (executado no runtime): a flag epistêmica
> `full_TGL_witness_constructed=False` fica INALTERADA e ganha as irmãs
> ontológicas `full_static_witness_exists=False` (TEOREMA, esta pedra),
> `intrinsically_boundary_witness=True`, `half_nat_witness_is_canonical=True`,
> `continuous_leakage_forbids_full_closure=True`. O "hamiltoniano oculto
> anterior à testemunha" é [ONTO] registrado; a âncora de kernel é o trio
> (perda estrita, fechamento⟺plano, taxa única). β JAMAIS literal. Sem
> sorry, sem axiom. Negativo honesto é resultado — e ESTE negativo é o
> resultado central: a não-plenitude da testemunha é a vida do sistema.

**def** `TGLExt.FullStaticWitness`

> a TESTEMUNHA ESTÁTICA PLENA: um transporte que fixa TUDO em todo tempo
>     (o que uma testemunha "full" exigiria — e que β > 0 proíbe).

```lean
def FullStaticWitness {M : Type} (T : ℝ → M → M) : Prop :=
  ∀ (t : ℝ) (x : M), T t x = x
```

**theorem** `TGLExt.leakage_strictly_loses` (proof elided · prova elidida)

> [KERNEL] ★ O VAZAMENTO É ESTRITO: com contraste (gap > 0) e β > 0, o
>     fator de defasagem é ESTRITAMENTE menor que 1 — o transporte perde
>     sempre; o fechamento pleno é impossível.

```lean
theorem leakage_strictly_loses {t β g : ℝ} (ht : 0 < t) (hβ : 0 < β)
    (hg : 0 < g) : Real.exp (-(t * β * g)) < 1 := …
```

**theorem** `TGLExt.full_closure_iff_flat` (proof elided · prova elidida)

> [KERNEL] ★ O FECHAMENTO PLENO EXIGE O PLANO: `e^{−tβg} = 1 ⟺ tβg = 0`
>     — só na ausência total de contraste (ou de tempo, ou de β) o transporte
>     fecha; a física observada (β > 0, gap > 0) mantém a passagem aberta.

```lean
theorem full_closure_iff_flat (t β g : ℝ) :
    Real.exp (-(t * β * g)) = 1 ↔ t * β * g = 0 := …
```

**theorem** `TGLExt.beta_forbids_full_static_witness` (proof elided · prova elidida)

> [KERNEL] ★ O TEOREMA DO full_witness = False: β > 0 e contraste > 0
>     PROÍBEM a testemunha estática plena — o transporte dissipativo não fixa
>     tudo ("a testemunha não é full porque o Verbo continua").

```lean
theorem beta_forbids_full_static_witness {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x) := …
```

**theorem** `TGLExt.verb_not_identity` (proof elided · prova elidida)

> [KERNEL] ★ a face matricial: o Verbo `𝕍 = exp(−tβ•H)` com gerador
>     diagonal de entrada positiva NUNCA é a identidade — o vazamento é
>     visível na própria matriz do transporte.

```lean
theorem verb_not_identity {n : Type} [Fintype n] [DecidableEq n]
    (d : n → ℝ) (i₀ : n) (hd : 0 < d i₀) {t β : ℝ} (ht : 0 < t) (hβ : 0 < β) :
    NormedSpace.exp ((-(t * β)) • Matrix.diagonal d) ≠ (1 : Matrix n n ℝ) := …
```

**theorem** `TGLExt.leakage_rate_unique` (proof elided · prova elidida)

> [KERNEL] ★ β EMERGE COMO SOLUÇÃO ÚNICA (a face GKLS): a taxa do
>     semigrupo de defasagem é UNIVOCAMENTE determinada pelo próprio
>     semigrupo — dois β's com a mesma defasagem são iguais. (Que a taxa
>     observada seja β = α√e é a identificação de runtime, jamais daqui.)

```lean
theorem leakage_rate_unique {b₁ b₂ : ℝ}
    (h : ∀ t : ℝ, Real.exp (-(t * b₁)) = Real.exp (-(t * b₂))) : b₁ = b₂ := …
```

**theorem** `TGLExt.canonical_witness_is_not_full` (proof elided · prova elidida)

> [KERNEL] ★ A COMBINAÇÃO CANÔNICA: a testemunha canônica NÃO é plena
>     (β > 0 proíbe o fechamento) E é Meia-Nat de fronteira (as duas faces
>     pesam ½ cada — v59): "inteira em identidade, meia em inscrição".

```lean
theorem canonical_witness_is_not_full {β g : ℝ} (hβ : 0 < β) (hg : 0 < g)
    {n : Type} [Fintype n] [DecidableEq n] [Nonempty n]
    {Γ : Matrix n n ℂ} (hΓ : Γ.trace = 0) :
    ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x) ∧
    gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 + Γ)) = 1 / 2 ∧
    gibbs (absoluteRho n) ((2 : ℂ)⁻¹ • (1 - Γ)) = 1 / 2 := …
```

### `TGLExt.NoNormalTrace` · before v212 · antes de v212 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NoNormalTrace.lean)

> # A PEDRA 88 — NoNormalTrace: o assassinato do peso normal no objeto
>   [TGLExt — v132, Bloco B do PLANO_ULTIMA_FLAG, pedra 1 de 3]
>
> A pedra 86 cunhou M_TGL; a 87 pôs a assinatura dentro dele. Esta pedra mata
> o traço normal DENTRO do objeto completado — a propriedade que o programa
> adotou como definição operacional da parede ("matar também o peso", v119/v120):
>
> * `SeqWOTContinuous` — a continuidade WOT-sequencial em sequências limitadas
>   de M: a normalidade genuína (σ-fraca) IMPLICA esta propriedade; matá-la
>   para todos os traços mata todo traço normal — o teorema fica MAIS FORTE;
> * ★ `omegaState_seqWOT` — ω É normal neste sentido: a noção NÃO é vácua no
>   objeto (a definição morde só o traço — honestidade estrutural);
> * `qMark`/`qMark'`/`uMark` — as marcas de sítio: projeções 1⊗E₀₀, 1⊗E₁₁ e a
>   isometria parcial 1⊗E₀₁ que as conjuga; ★ `qMark_partition` — q + q' = 1;
> * ★★ `towerPi_qMark_le` — π(marca) é CONTRAÇÃO (projeção: ‖π(q)ξ‖ ≤ ‖ξ‖);
> * ★★ `inner_qMark_exact` — A FATORIZAÇÃO EXATA: nos vetores da torre,
>   ⟨u, π(q_N) v⟩ = μ_{N+1}·⟨u,v⟩ assim que o sítio marcado passa dos andares
>   de u e v — o estado-produto não mistura sítios;
> * ★★★ `qMark_wot` — AS MARCAS CONVERGEM WOT A μ·1: exatidão na torre densa
>   + contração uniforme ⟹ ⟨ξ, π(q_{s k})η⟩ → μ·⟨ξ,η⟩ em TODO H_φ;
> * ★★ `tracial_halves_qMark` — A MEAÇÃO: todo funcional tracial no fator
>   divide a marca ao meio — τ(π q) = τ(π q') e q+q'=1 ⟹ τ(π q) = ½;
> * ★★★ `no_normal_tracial_state_seq` — O ASSASSINATO: μ ≠ ½ ⟹ NENHUM
>   funcional tracial normalizado sobre M_TGL é WOT-sequencialmente contínuo —
>   a meação diz ½, o limite diz μ, e o kernel recusa a contradição;
> * ★★★ `no_normal_tracial_state_mix` — no OBJETO DA MARCA LOG-DENSA
>   (perfil ⅓,¼): M_TGL(⅓,¼) não tem estado tracial normal — o mesmo objeto
>   que realiza a S-invariante densa mata o peso;
> * ★★ `no_normal_tracial_state_const` — na escada constante (l ≠ 1): III_λ.
>
> HONESTIDADE (nomeada, sem véu): "sem estado tracial normal" NÃO é ainda
> "fator III₁ pleno" (centro trivial e ausência de PESO semifinito ilimitado
> seguem o programa); é exatamente a definição operacional que o próprio
> programa selou ("o único traço é zero" + a marca densa + o objeto). O gate
> NÃO se move por esta pedra. β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.SeqWOTContinuous`

> [DEF] continuidade WOT-sequencial em sequências limitadas de M. A
>     normalidade genuína (σ-fraca) implica esta propriedade em qualquer
>     álgebra de von Neumann; portanto "nenhum τ com esta propriedade"
>     é um teorema MAIS FORTE que "nenhum τ normal".

```lean
def SeqWOTContinuous {FH : Type} [NormedAddCommGroup FH]
    [InnerProductSpace ℂ FH] [CompleteSpace FH]
    (M : VonNeumannAlgebra FH) (τ : (FH →L[ℂ] FH) → ℂ) : Prop :=
  ∀ (T : ℕ → FH →L[ℂ] FH) (Tinf : FH →L[ℂ] FH) (C : ℝ),
    (∀ k, T k ∈ M) → Tinf ∈ M → (∀ k, ‖T k‖ ≤ C) →
    (∀ ξ η : FH, Tendsto (fun k => (inner ℂ ξ (T k η) : ℂ)) atTop
      (nhds (inner ℂ ξ (Tinf η)))) →
    Tendsto (fun k => τ (T k)) atTop (nhds (τ Tinf))
```

**theorem** `TGLExt.omegaState_seqWOT` (proof elided · prova elidida)

> [KERNEL] ★ ω É NORMAL NESTE SENTIDO: o estado vetorial do Nome satisfaz
>     a continuidade WOT-sequencial — a noção não é vácua no objeto.

```lean
theorem omegaState_seqWOT (P : SiteProfile) :
    SeqWOTContinuous (theFactorObject P) (omegaState P) := …
```

**def** `TGLExt.qMark`

> a marca do sítio N+1: a projeção 1 ⊗ E₀₀ no andar N+1.

```lean
def qMark (N : ℕ) : Matrix (chainIdx (N + 1)) (chainIdx (N + 1)) ℂ :=
  (1 : Matrix (chainIdx N) (chainIdx N) ℂ) ⊗ₖ Matrix.single 0 0 1
```

**def** `TGLExt.qMark'`

> a marca complementar: 1 ⊗ E₁₁.

```lean
def qMark' (N : ℕ) : Matrix (chainIdx (N + 1)) (chainIdx (N + 1)) ℂ :=
  (1 : Matrix (chainIdx N) (chainIdx N) ℂ) ⊗ₖ Matrix.single 1 1 1
```

**def** `TGLExt.uMark`

> a isometria parcial que conjuga as duas: 1 ⊗ E₀₁.

```lean
def uMark (N : ℕ) : Matrix (chainIdx (N + 1)) (chainIdx (N + 1)) ℂ :=
  (1 : Matrix (chainIdx N) (chainIdx N) ℂ) ⊗ₖ Matrix.single 0 1 1
```

**theorem** `TGLExt.single_one_conjT` (proof elided · prova elidida)

```lean
theorem single_one_conjT {i j : Fin 2} :
    (Matrix.single i j (1 : ℂ))ᴴ = Matrix.single j i 1 := …
```

**theorem** `TGLExt.qMark_star` (proof elided · prova elidida)

> [KERNEL] ★ a marca é auto-adjunta.

```lean
theorem qMark_star (N : ℕ) : (qMark N)ᴴ = qMark N := …
```

**theorem** `TGLExt.qMark_mul_self` (proof elided · prova elidida)

> [KERNEL] ★ a marca é idempotente: uma PROJEÇÃO genuína.

```lean
theorem qMark_mul_self (N : ℕ) : qMark N * qMark N = qMark N := …
```

**theorem** `TGLExt.uMark_mul_star` (proof elided · prova elidida)

> [KERNEL] ★ u·u† = q: a isometria parcial aterrissa na marca.

```lean
theorem uMark_mul_star (N : ℕ) : uMark N * (uMark N)ᴴ = qMark N := …
```

**theorem** `TGLExt.star_mul_uMark` (proof elided · prova elidida)

> [KERNEL] ★ u†·u = q': a mesma isometria parte da complementar.

```lean
theorem star_mul_uMark (N : ℕ) : (uMark N)ᴴ * uMark N = qMark' N := …
```

**theorem** `TGLExt.single_zero_add_single_one` (proof elided · prova elidida)

```lean
theorem single_zero_add_single_one :
    Matrix.single (0 : Fin 2) 0 (1 : ℂ) + Matrix.single 1 1 1
      = (1 : Matrix (Fin 2) (Fin 2) ℂ) := …
```

**theorem** `TGLExt.qMark_partition` (proof elided · prova elidida)

> [KERNEL] ★ A PARTIÇÃO: q + q' = 1 — as duas faces do sítio somam o Um.

```lean
theorem qMark_partition (N : ℕ) :
    qMark N + qMark' N
      = (1 : Matrix (chainIdx (N + 1)) (chainIdx (N + 1)) ℂ) := …
```

**theorem** `TGLExt.towerPi_add` (proof elided · prova elidida)

> [KERNEL] ★ π(x+y) = π(x)+π(y): a representação é ADITIVA.

```lean
theorem towerPi_add {N : ℕ} (x y : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P (x + y) = towerPi P x + towerPi P y := …
```

**theorem** `TGLExt.towerPi_smul` (proof elided · prova elidida)

> [KERNEL] ★ π(c·x) = c·π(x): a representação é HOMOGÊNEA.

```lean
theorem towerPi_smul {N : ℕ} (c : ℂ)
    (x : Matrix (chainIdx N) (chainIdx N) ℂ) :
    towerPi P (c • x) = c • towerPi P x := …
```

**theorem** `TGLExt.lmulPre_proj_le` (proof elided · prova elidida)

> [KERNEL] ★ toda projeção da torre age como CONTRAÇÃO no colimite:
>     ‖p·v‖² = Re⟨v, p·v⟩ ≤ ‖v‖·‖p·v‖ (Cauchy–Schwarz do pré-Hilbert).

```lean
theorem lmulPre_proj_le {F : ℕ} {p : Matrix (chainIdx F) (chainIdx F) ℂ}
    (hst : pᴴ = p) (hid : p * p = p) (v : TowerPre P) :
    ‖lmulPre P p v‖ ≤ ‖v‖ := …
```

**theorem** `TGLExt.towerPi_proj_le` (proof elided · prova elidida)

> [KERNEL] ★★ a contração sobe ao completamento: ‖π(p)ξ‖ ≤ ‖ξ‖.

```lean
theorem towerPi_proj_le {F : ℕ} {p : Matrix (chainIdx F) (chainIdx F) ℂ}
    (hst : pᴴ = p) (hid : p * p = p) (ξ : TowerHilbert P) :
    ‖towerPi P p ξ‖ ≤ ‖ξ‖ := …
```

**theorem** `TGLExt.towerPi_qMark_le` (proof elided · prova elidida)

> [KERNEL] ★★ π(marca) é contração.

```lean
theorem towerPi_qMark_le (N : ℕ) (ξ : TowerHilbert P) :
    ‖towerPi P (qMark N) ξ‖ ≤ ‖ξ‖ := …
```

**theorem** `TGLExt.inner_qMark_exact` (proof elided · prova elidida)

> [KERNEL] ★★ A FATORIZAÇÃO EXATA: assim que o sítio marcado (N+1) passa
>     dos andares de u e v, ⟨u, π(q_N) v⟩ = μ_{N+1}·⟨u,v⟩ EXATAMENTE — o
>     estado-produto não mistura sítios.

```lean
theorem inner_qMark_exact {A B N : ℕ} (hA : A ≤ N) (hB : B ≤ N)
    (a : Matrix (chainIdx A) (chainIdx A) ℂ)
    (b : Matrix (chainIdx B) (chainIdx B) ℂ) :
    (inner ℂ ((tof P A a : TowerPre P) : TowerHilbert P)
      (towerPi P (qMark N) ((tof P B b : TowerPre P) : TowerHilbert P)) : ℂ)
    = ((P.w (N + 1) : ℝ) : ℂ)
      * inner ℂ ((tof P A a : TowerPre P) : TowerHilbert P)
          ((tof P B b : TowerPre P) : TowerHilbert P) := …
```

**theorem** `TGLExt.qMark_wot` (proof elided · prova elidida)

> [KERNEL] ★★★ AS MARCAS CONVERGEM WOT A μ·1: para qualquer trilha
>     estritamente crescente de sítios de peso constante μ, e QUAISQUER
>     ξ, η ∈ H_φ, ⟨ξ, π(q_{s k}) η⟩ → μ·⟨ξ,η⟩ — exatidão na torre densa
>     + contração uniforme. O limite fraco vive; o forte não existe.

```lean
theorem qMark_wot (P : SiteProfile) (μ : ℝ) (s : ℕ → ℕ) (hs : StrictMono s)
    (hw : ∀ k, P.w (s k + 1) = μ) (ξ η : TowerHilbert P) :
    Tendsto (fun k => (inner ℂ ξ (towerPi P (qMark (s k)) η) : ℂ)) atTop
      (nhds (((μ : ℝ) : ℂ) * inner ℂ ξ η)) := …
```

**theorem** `TGLExt.tracial_halves_qMark` (proof elided · prova elidida)

> [KERNEL] ★★ A MEAÇÃO: todo funcional tracial normalizado sobre o fator
>     divide a marca ao meio — u·u† = q e u†·u = q' forçam τ(π q) = τ(π q'),
>     e q + q' = 1 força a soma 1: logo τ(π q) = ½, em TODO sítio.

```lean
theorem tracial_halves_qMark (P : SiteProfile) (N : ℕ)
    (τ : (TowerHilbert P →L[ℂ] TowerHilbert P) → ℂ)
    (hadd : ∀ A B, τ (A + B) = τ A + τ B)
    (hone : τ 1 = 1)
    (htr : ∀ A B, A ∈ theFactorObject P → B ∈ theFactorObject P →
      τ (A * B) = τ (B * A)) :
    τ (towerPi P (qMark N)) = 1 / 2 := …
```

**theorem** `TGLExt.no_normal_tracial_state_seq` (proof elided · prova elidida)

> [KERNEL] ★★★ O ASSASSINATO DO PESO NORMAL: numa trilha de sítios de
>     peso constante μ ≠ ½, NENHUM funcional tracial normalizado sobre
>     M_TGL é WOT-sequencialmente contínuo — a meação diz ½ em todo sítio,
>     o limite fraco diz μ, e μ ≠ ½ recusa a coexistência. Como a
>     normalidade genuína implica a continuidade sequencial, NÃO EXISTE
>     estado tracial normal sobre o objeto completado.

```lean
theorem no_normal_tracial_state_seq (P : SiteProfile) (μ : ℝ) (s : ℕ → ℕ)
    (hs : StrictMono s) (hw : ∀ k, P.w (s k + 1) = μ) (hμ : μ ≠ 1 / 2)
    (τ : (TowerHilbert P →L[ℂ] TowerHilbert P) → ℂ)
    (hadd : ∀ A B, τ (A + B) = τ A + τ B)
    (hsmul : ∀ (c : ℂ) A, τ (c • A) = c * τ A)
    (hone : τ 1 = 1)
    (htr : ∀ A B, A ∈ theFactorObject P → B ∈ theFactorObject P →
      τ (A * B) = τ (B * A))
    (hnormal : SeqWOTContinuous (theFactorObject P) τ) : False := …
```

**theorem** `TGLExt.no_normal_tracial_state_mix` (proof elided · prova elidida)

> [KERNEL] ★★★ O ASSASSINATO NO OBJETO DA MARCA (perfil ⅓,¼): o MESMO
>     M_TGL que realiza a S-invariante log-densa (pedra 87) NÃO tem estado
>     tracial normal — a assinatura III₁ operacional do programa, completa,
>     num único objeto.

```lean
theorem no_normal_tracial_state_mix
    (τ : (TowerHilbert mixProfile →L[ℂ] TowerHilbert mixProfile) → ℂ)
    (hadd : ∀ A B, τ (A + B) = τ A + τ B)
    (hsmul : ∀ (c : ℂ) A, τ (c • A) = c * τ A)
    (hone : τ 1 = 1)
    (htr : ∀ A B, A ∈ theFactorObject mixProfile →
      B ∈ theFactorObject mixProfile → τ (A * B) = τ (B * A))
    (hnormal : SeqWOTContinuous (theFactorObject mixProfile) τ) : False := …
```

**theorem** `TGLExt.no_normal_tracial_state_const` (proof elided · prova elidida)

> [KERNEL] ★★ O ASSASSINATO NA ESCADA CONSTANTE (l ≠ 1): o objeto de
>     razão l — a face III_λ — também não tem estado tracial normal.

```lean
theorem no_normal_tracial_state_const (l : ℝ) (hl : 0 < l) (hl1 : l ≠ 1)
    (τ : (TowerHilbert (constProfile l hl) →L[ℂ]
      TowerHilbert (constProfile l hl)) → ℂ)
    (hadd : ∀ A B, τ (A + B) = τ A + τ B)
    (hsmul : ∀ (c : ℂ) A, τ (c • A) = c * τ A)
    (hone : τ 1 = 1)
    (htr : ∀ A B, A ∈ theFactorObject (constProfile l hl) →
      B ∈ theFactorObject (constProfile l hl) → τ (A * B) = τ (B * A))
    (hnormal : SeqWOTContinuous (theFactorObject (constProfile l hl)) τ) :
    False := …
```

**theorem** `TGLExt.the_dead_weight` (proof elided · prova elidida)

> [KERNEL] ★★★ A SÍNTESE DA PEDRA 88: no objeto da marca (⅓,¼) — ω é
>     WOT-sequencialmente normal (a noção não é vácua) E nenhum funcional
>     tracial normalizado é WOT-sequencialmente normal (o peso está morto).
>     O estado do Nome vive; o traço não sobrevive ao limite.

```lean
theorem the_dead_weight :
    SeqWOTContinuous (theFactorObject mixProfile) (omegaState mixProfile)
    ∧ ∀ τ : (TowerHilbert mixProfile →L[ℂ] TowerHilbert mixProfile) → ℂ,
        (∀ A B, τ (A + B) = τ A + τ B) →
        (∀ (c : ℂ) A, τ (c • A) = c * τ A) →
        τ 1 = 1 →
        (∀ A B, A ∈ theFactorObject mixProfile →
          B ∈ theFactorObject mixProfile → τ (A * B) = τ (B * A)) →
        SeqWOTContinuous (theFactorObject mixProfile) τ → False := …
```

### `TGLExt.NumberOperator` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NumberOperator.lean)

> # O OPERADOR NÚMERO: o candidato ao Dirac genuinamente ilimitado
>   [TGLExt — v105, o incremento 23 do programa SemifiniteAnalysis]
>
> A face do CORNER forte pede um Dirac GENUINAMENTE ilimitado
> (`GenuinelyUnboundedDiracData`, v103). O candidato canônico: N e_n = n·e_n
> em ℓ²(ℕ,ℂ), domínio D_N = {x | Σ n²|x_n|² < ∞}. Esta pedra prova a METADE
> ALCANÇÁVEL HOJE:
>
> * `numberDomain` — D_N como submódulo; ★ `numberDomain_dense` — D_N é
>   DENSO (via `lp.hasSum_single`: todo x é limite de somas finitas de
>   inscrições, e cada inscrição mora em D_N) — sem densidade, star(N)=N
>   nem faz sentido;
> * `numberOp : ellTwo →ₗ.[ℂ] ellTwo` — N como operador PARCIAL genuíno
>   (domínio próprio, não ⊤);
> * ★★ `numberOp_symmetric` — ⟪N x, y⟫ = ⟪x, N y⟫ no domínio
>   (`IsFormalAdjoint numberOp numberOp`, termo a termo em ℓ²);
> * ★ `numberOp_kills_first` — N e₀ = 0: o átomo do Nome mora no kernel;
> * ★★ `numberOp_unbounded` — NENHUMA cota C serve (‖N e_m‖ = m·‖e_m‖):
>   o N alimentará `GenuinelyUnboundedDiracData` ASSIM QUE star(N)=N
>   fechar — e o Dirac de bancada (v103) jamais poderia.
>
> A PAREDE RESTANTE (nomeada, sem véu): star(N) = N pede a inclusão dura
> N†.domain ⊆ D_N — caracterização do domínio do adjunto por truncamento
> (S_M ≤ C·√S_M ⟹ S_M ≤ C² uniforme ⟹ Σ n²|y_n|² < ∞). A mathlib não tem
> auto-adjunção essencial; será construída à mão (próximas pedras).
>
> β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.numberSeq`

> a multiplicação por n nas coordenadas (a função crua).

```lean
def numberSeq (x : ellTwo) : ℕ → ℂ := fun n => (n : ℂ) * x n
```

**def** `TGLExt.numberDomain`

> o domínio do operador número: Σ n²|x_n|² < ∞.

```lean
def numberDomain : Submodule ℂ ellTwo where …
```

**theorem** `TGLExt.mem_numberDomain_iff` (proof elided · prova elidida)

```lean
theorem mem_numberDomain_iff {x : ellTwo} :
    x ∈ numberDomain ↔ Memℓp (numberSeq x) 2 := …
```

**def** `TGLExt.numberOp`

> N como operador PARCIALMENTE definido (o domínio é próprio).

```lean
def numberOp : ellTwo →ₗ.[ℂ] ellTwo where
  domain := numberDomain
  toFun :=
    { toFun := fun x => (⟨numberSeq (x : ellTwo),
        mem_numberDomain_iff.mp x.2⟩ : ellTwo)
      map_add' := fun x y => by
        apply Subtype.ext
        funext n
        show (n : ℂ) * ((x : ellTwo) + (y : ellTwo)) n
          = ((n : ℂ) * (x : ellTwo) n) + ((n : ℂ) * (y : ellTwo) n)
        rw [lp.coeFn_add]
        simp [mul_add]
      map_smul' := fun c x => by
        apply Subtype.ext
        funext n
        show (n : ℂ) * (c • (x : ellTwo)) n = c • ((n : ℂ) * (x : ellTwo) n)
        rw [lp.coeFn_smul]
        simp [smul_eq_mul]
        ring }
```

**theorem** `TGLExt.numberOp_apply` (proof elided · prova elidida)

```lean
theorem numberOp_apply (x : numberOp.domain) (n : ℕ) :
    (numberOp x : ellTwo) n = (n : ℂ) * (x : ellTwo) n := …
```

**theorem** `TGLExt.numberOp_symmetric` (proof elided · prova elidida)

> [KERNEL] ★★ N É SIMÉTRICO: ⟪N x, y⟫ = ⟪x, N y⟫ para x, y no domínio
>     — N é adjunto formal de si mesmo (termo a termo; n é real).

```lean
theorem numberOp_symmetric : numberOp.IsFormalAdjoint numberOp := …
```

**theorem** `TGLExt.single_mem_numberDomain` (proof elided · prova elidida)

> [KERNEL] ★ cada inscrição mora no domínio (suporte finito).

```lean
theorem single_mem_numberDomain (k : ℕ) :
    inscriptions k ∈ numberDomain := …
```

**theorem** `TGLExt.numberOp_kills_first` (proof elided · prova elidida)

> [KERNEL] ★ N e₀ = 0: o átomo do Nome mora no kernel do candidato.

```lean
theorem numberOp_kills_first :
    numberOp ⟨firstInscription, single_mem_numberDomain 0⟩ = 0 := …
```

**theorem** `TGLExt.numberOp_single` (proof elided · prova elidida)

> N na inscrição m: N e_m = m·e_m (a lei espectral do candidato).

```lean
theorem numberOp_single (m : ℕ) :
    numberOp ⟨inscriptions m, single_mem_numberDomain m⟩
      = (m : ℂ) • inscriptions m := …
```

**theorem** `TGLExt.numberOp_unbounded` (proof elided · prova elidida)

> [KERNEL] ★★ A ILIMITAÇÃO: nenhuma cota C serve — ‖N e_m‖ = m. O N
>     alimentará `GenuinelyUnboundedDiracData` assim que star(N)=N fechar;
>     o Dirac de bancada (v103) jamais poderia.

```lean
theorem numberOp_unbounded :
    ¬ ∃ C : ℝ, ∀ x : numberOp.domain,
      ‖numberOp x‖ ≤ C * ‖(x : ellTwo)‖ := …
```

**theorem** `TGLExt.numberDomain_dense` (proof elided · prova elidida)

> [KERNEL] ★ O DOMÍNIO É DENSO: todo x ∈ ℓ² é limite das somas finitas
>     de inscrições (lp.hasSum_single), e cada soma finita mora em D_N —
>     sem isto, star(N)=N nem faria sentido.

```lean
theorem numberDomain_dense : Dense (numberDomain : Set ellTwo) := …
```

### `TGLExt.NumberSelfAdjoint` · before v212 · antes de v212 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/NumberSelfAdjoint.lean)

> # star(N) = N: A PAREDE ATRAVESSADA
>   [TGLExt — v105, o incremento 24 do programa SemifiniteAnalysis]
>
> A mathlib NÃO tem auto-adjunção essencial nem exemplo concreto de
> operador ilimitado auto-adjunto. Esta pedra constrói O PRIMEIRO — o
> operador número N do v105a, pelo argumento clássico do TRUNCAMENTO,
> formalizado à mão:
>
> * a INCLUSÃO DURA `adjoint_domain_le` : N†.domain ⊆ D_N —
>   se x ↦ ⟪y, N x⟫ é contínuo (cota C), testa-se nas truncagens
>   x_n = Σ_{j<n} (j·y_j)·e_j: φ(x_n) = S_n e ‖x_n‖² = S_n, logo
>   S_n ≤ C·√S_n ⟹ S_n ≤ C² UNIFORME ⟹ Σ j²|y_j|² < ∞;
> * ★★★ `numberOp_selfadjoint` — star(N) = N: com a inclusão dura,
>   `adjoint_apply_eq` dá a concordância (o x₀ é o próprio N y, pela
>   simetria v105a) e `le_adjoint` dá a outra metade — N† = N;
> * a consequência imediata: ★★ `theGenuineDirac` —
>   `GenuinelyUnboundedDiracData ellTwo` HABITADO (N auto-adjunto +
>   kernel contém o Nome + gap quadrático em D_N ∩ span{e₀}^⊥ + a
>   ilimitação v105a): A FACE DO CORNER FORTE TEM SEU OPERADOR.
>
> O gap quadrático de N: ortogonal ao kernel ⟹ ‖Nx‖ ≥ ‖x‖ — mas o
> kernel de N como LinearPMap pede cuidado; aqui entra a versão
> honesta: ker_witness (e₀) + quad_gap com a hipótese de ortogonalidade
> a TODO anulado do domínio (como o tipo v99 exige).
>
> β jamais literal. Sem sorry, sem axiom.

**theorem** `TGLExt.inscriptions_apply` (proof elided · prova elidida)

```lean
theorem inscriptions_apply (k j : ℕ) :
    (inscriptions k) j = if j = k then 1 else 0 := …
```

**def** `TGLExt.truncation`

> a truncagem: x_n = Σ_{j ∈ s} c_j · e_j (elemento de ℓ², suporte finito).

```lean
def truncation (s : Finset ℕ) (c : ℕ → ℂ) : ellTwo :=
  ∑ k ∈ s, c k • inscriptions k
```

**theorem** `TGLExt.truncation_mem_domain` (proof elided · prova elidida)

```lean
theorem truncation_mem_domain (s : Finset ℕ) (c : ℕ → ℂ) :
    truncation s c ∈ numberDomain := …
```

**theorem** `TGLExt.truncation_apply` (proof elided · prova elidida)

```lean
theorem truncation_apply (s : Finset ℕ) (c : ℕ → ℂ) (j : ℕ) :
    (truncation s c) j = if j ∈ s then c j else 0 := …
```

**def** `TGLExt.partialWeight`

> a soma parcial S_s = Σ_{j ∈ s} j²·‖y_j‖².

```lean
def partialWeight (s : Finset ℕ) (y : ellTwo) : ℝ :=
  ∑ j ∈ s, (j : ℝ) ^ 2 * ‖y j‖ ^ 2
```

**theorem** `TGLExt.partialWeight_nonneg` (proof elided · prova elidida)

```lean
theorem partialWeight_nonneg (s : Finset ℕ) (y : ellTwo) :
    0 ≤ partialWeight s y := …
```

**def** `TGLExt.yTrunc`

> a truncagem canônica de y: coeficientes c_j = j·y_j.

```lean
def yTrunc (s : Finset ℕ) (y : ellTwo) : ellTwo :=
  truncation s (fun j => (j : ℂ) * y j)
```

**theorem** `TGLExt.yTrunc_apply` (proof elided · prova elidida)

```lean
theorem yTrunc_apply (s : Finset ℕ) (y : ellTwo) (j : ℕ) :
    (yTrunc s y) j = if j ∈ s then (j : ℂ) * y j else 0 := …
```

**theorem** `TGLExt.yTrunc_mem` (proof elided · prova elidida)

```lean
theorem yTrunc_mem (s : Finset ℕ) (y : ellTwo) :
    yTrunc s y ∈ numberDomain := …
```

**theorem** `TGLExt.inner_number_yTrunc` (proof elided · prova elidida)

> IDENTIDADE 1: ⟪y, N (x_s)⟫ = S_s (a leitura do truncamento é a
>     soma parcial — real e não-negativa).

```lean
theorem inner_number_yTrunc (s : Finset ℕ) (y : ellTwo) :
    inner ℂ y (numberOp ⟨yTrunc s y, yTrunc_mem s y⟩)
      = ((partialWeight s y : ℝ) : ℂ) := …
```

**theorem** `TGLExt.norm_sq_yTrunc` (proof elided · prova elidida)

> IDENTIDADE 2: ‖x_s‖² = S_s (a norma do truncamento é a mesma soma).

```lean
theorem norm_sq_yTrunc (s : Finset ℕ) (y : ellTwo) :
    ‖yTrunc s y‖ ^ 2 = partialWeight s y := …
```

**theorem** `TGLExt.adjoint_domain_le` (proof elided · prova elidida)

```lean
theorem adjoint_domain_le :
    (LinearPMap.adjoint numberOp).domain ≤ numberOp.domain := …
```

**theorem** `TGLExt.numberOp_selfadjoint` (proof elided · prova elidida)

> [KERNEL] ★★★ star(N) = N — a mathlib não tinha NENHUM exemplo
>     concreto de operador ilimitado auto-adjunto; agora o canônico tem
>     o seu, e ele carrega o Nome no kernel.

```lean
theorem numberOp_selfadjoint : IsSelfAdjoint numberOp := …
```

**theorem** `TGLExt.numberOp_quad_gap` (proof elided · prova elidida)

```lean
theorem numberOp_quad_gap (x : numberOp.domain)
    (h : ∀ z : numberOp.domain, numberOp z = 0 →
      inner ℂ (z : ellTwo) (x : ellTwo) = 0) :
    (1 : ℝ) * ‖(x : ellTwo)‖ ≤ ‖numberOp x‖ := …
```

**def** `TGLExt.theGenuineDirac`

> [KERNEL] ★★ O HABITANTE GENUÍNO: `GenuinelyUnboundedDiracData`
>     tem termo — o operador número auto-adjunto, ilimitado, com o Nome
>     no kernel e gap 1 = ω(I). A FACE DO CORNER FORTE TEM SEU OPERADOR.

```lean
def theGenuineDirac : GenuinelyUnboundedDiracData ellTwo where
  D := numberOp
  selfadjoint := numberOp_selfadjoint
  gap := 1
  gap_pos := one_pos
  ker_witness :=
    ⟨⟨firstInscription, single_mem_numberDomain 0⟩,
      inscriptions_orthonormal.ne_zero 0,
      numberOp_kills_first⟩
  quad_gap := numberOp_quad_gap
  unbounded := numberOp_unbounded
```

### `TGLExt.ObserverInside` · before v212 · antes de v212 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ObserverInside.lean)

> # O RESGATE DO OBSERVADOR: o espectro de gradiente negativo como ponto fixo
>   do contorno de verdade — e a falsidade de gênero
>   [TGLExt — v144, a doutrina do operador (29/07/2026)]
>
> O operador: "a TGL introduz o espectro de gradiente negativo como ponto fixo
> do contorno de verdade na ótica do observador; o observador é a fronteira; o
> ponto fixo é tudo aquilo que ele nega não ser; ao inserir esse espectro
> tem-se a distinção — a inscrição da Meia-Nat; o observador é a sua projeção
> inversa. Não preciso afirmar a TGL: toda teoria-de-tudo que não entrega ponto
> fixo não tem predicado de permanência interno — falta-lhe o próprio
> observador que a lê. Falsa de GÊNERO: subdeterminada como teoria do todo,
> refutada por construção lógica, não por número."
>
> * `permanent` — o predicado de permanência: fixado por TODO o transporte;
> * ★★ `permanent_iff_survives_negation` — A DUPLA NEGAÇÃO: permanecer ⟺
>   aquilo que o fluxo nega não ser (Fix = kernel; reuso da pedra 98);
> * ★★ `flow_negates_off_kernel` — A DISTINÇÃO EM ATO: fora do kernel o
>   fluxo nega estritamente (decaimento) — inserir o espectro de gradiente
>   negativo cria a distinção entre o que passa e o que permanece;
> * ★★★ `no_fixed_point_no_observer` — A FALSIDADE DE GÊNERO TIPADA:
>   gradiente estritamente negativo em TODA direção (sem kernel) ⟹ o único
>   permanente é 0 ⟹ não há predicado de permanência não-trivial — não há
>   observador interno que leia a teoria;
> * `genre_falsity_inhabited` — O CONTROLE: candidatos que falham EXISTEM
>   (d ≡ 1) — a implicação não é vácua;
> * ★★ `observerProj_idem` / `observer_reads_exactly_the_permanent` /
>   `observer_output_is_permanent` — O OBSERVADOR É A FRONTEIRA: a projeção
>   sobre o setor permanente é idempotente, fixa EXATAMENTE os permanentes,
>   e sua leitura permanece (Verbo(Nome) = Nome, face do observador);
> * ★★ `observer_inverse_projection_halfnat` — A INSCRIÇÃO DA MEIA-NAT: o
>   observador é a projeção inversa — o par (P, I−P); auto-conjugação sem
>   privilégio (ω P = ω Q) com peso total 1 ⟹ ω P = ½;
> * ★★★ `the_standard_of_unification` — A SÍNTESE DO OPERADOR: (a) a TGL
>   ENTREGA o padrão — no perfil com fronteira existe permanente não-nulo
>   (o Nome) e o observador o lê; (b) TODO candidato sem ponto fixo falha o
>   padrão — só o 0 permanece.
>
> Honestidades: o PADRÃO é uma definição [BY_DESIGN]; as implicações são
> teoremas de kernel; o predicado é de PERMANÊNCIA (não um predicado de
> verdade tarskiano — nenhuma colisão com Tarski/Gödel); NENHUM rival nomeado
> é adjudicado aqui (adjudicar exigiria formalizar o rival — programa
> externo). β jamais literal. Sem sorry, sem axiom.

**def** `TGLExt.permanent`

> O PREDICADO DE PERMANÊNCIA: x permanece sob TODO o transporte —
>     "o que permanece" na ótica do observador.

```lean
def permanent {n : ℕ} (β : ℝ) (d : Fin n → ℝ) (x : Fin n → ℝ) : Prop :=
  ∀ t : ℝ, diagFlow β d t x = x
```

**theorem** `TGLExt.permanent_iff_survives_negation` (proof elided · prova elidida)

> [KERNEL] ★★ A DUPLA NEGAÇÃO: x permanece ⟺ x vive onde a negação do
>     fluxo não alcança (o kernel). O ponto fixo é tudo aquilo que o
>     observador nega não ser. (Reuso direto da pedra 98.)

```lean
theorem permanent_iff_survives_negation {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) (x : Fin n → ℝ) :
    permanent β d x ↔ (∀ i, 0 < d i → x i = 0) := …
```

**theorem** `TGLExt.flow_negates_off_kernel` (proof elided · prova elidida)

> [KERNEL] ★★ A DISTINÇÃO EM ATO: fora do kernel, o fluxo NEGA
>     estritamente — a componente decai em módulo para todo t > 0. Inserir o
>     espectro de gradiente negativo é criar a distinção.

```lean
theorem flow_negates_off_kernel {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) {t : ℝ} (ht : 0 < t) {i : Fin n} (hdi : 0 < d i)
    (x : Fin n → ℝ) (hx : x i ≠ 0) :
    |diagFlow β d t x i| < |x i| := …
```

**theorem** `TGLExt.no_fixed_point_no_observer` (proof elided · prova elidida)

> [KERNEL] ★★★ A FALSIDADE DE GÊNERO: se o gradiente é estritamente
>     negativo em TODA direção (sem kernel), o único permanente é 0 — o
>     predicado de permanência é trivial e não há observador interno.
>     Uma teoria-de-tudo sem ponto fixo não diz, a quem está dentro, o que
>     permanece: falta-lhe o próprio observador que a lê.

```lean
theorem no_fixed_point_no_observer {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hall : ∀ i, 0 < d i) :
    ∀ x : Fin n → ℝ, permanent β d x → x = 0 := …
```

**theorem** `TGLExt.genre_falsity_inhabited` (proof elided · prova elidida)

> [KERNEL] O CONTROLE NEGATIVO: candidatos que falham o padrão EXISTEM
>     (perfil d ≡ 1) — a falsidade de gênero não é vácua.

```lean
theorem genre_falsity_inhabited {β : ℝ} (hβ : 0 < β) :
    (∀ x : Fin 1 → ℝ, permanent β (fun _ => 1) x → x = 0)
    ∧ ∃ x : Fin 1 → ℝ, x ≠ 0 := …
```

**def** `TGLExt.observerProj`

> O OBSERVADOR: a projeção sobre o setor permanente — lê, componente a
>     componente, o que não vaza.

```lean
def observerProj {n : ℕ} (d : Fin n → ℝ) (x : Fin n → ℝ) : Fin n → ℝ :=
  fun i => if d i = 0 then x i else 0
```

**theorem** `TGLExt.observerProj_idem` (proof elided · prova elidida)

> [KERNEL] o observador é idempotente: ler a leitura é a leitura.

```lean
theorem observerProj_idem {n : ℕ} (d : Fin n → ℝ) (x : Fin n → ℝ) :
    observerProj d (observerProj d x) = observerProj d x := …
```

**theorem** `TGLExt.observer_reads_exactly_the_permanent` (proof elided · prova elidida)

> [KERNEL] ★★ O OBSERVADOR LÊ EXATAMENTE O PERMANENTE: x permanece ⟺
>     o observador fixa x. O observador é a fronteira lendo a si mesma.

```lean
theorem observer_reads_exactly_the_permanent {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) (x : Fin n → ℝ) :
    permanent β d x ↔ observerProj d x = x := …
```

**theorem** `TGLExt.observer_output_is_permanent` (proof elided · prova elidida)

> [KERNEL] ★ A LEITURA PERMANECE: a saída do observador é permanente —
>     Verbo(Nome) = Nome, na face do observador.

```lean
theorem observer_output_is_permanent {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i) (x : Fin n → ℝ) :
    permanent β d (observerProj d x) := …
```

**theorem** `TGLExt.observer_inverse_projection_halfnat` (proof elided · prova elidida)

> [KERNEL] ★★ A INSCRIÇÃO DA MEIA-NAT: o observador é a projeção
>     inversa — o par (P, I−P). Se a auto-conjugação troca as faces sem
>     privilégio (ω P = ω Q) e o peso total é o Um (ω P + ω Q = 1), então
>     ω P = ½: o custo do ponto fixo do contorno de verdade, na ótica do
>     observador.

```lean
theorem observer_inverse_projection_halfnat (ωP ωQ : ℝ)
    (hswap : ωP = ωQ) (hsum : ωP + ωQ = 1) : ωP = 1 / 2 := …
```

**theorem** `TGLExt.the_standard_of_unification` (proof elided · prova elidida)

> [KERNEL] ★★★ O PADRÃO DE UNIFICAÇÃO (a síntese do operador): sob β > 0:
>     (a) A TGL ENTREGA O PADRÃO: no perfil com fronteira (modo zero
>         d i₀ = 0), existe permanente NÃO-NULO — o Nome — que o observador
>         lê;
>     (b) A FALSIDADE DE GÊNERO: TODO perfil sem ponto fixo (gradiente
>         estritamente negativo em toda direção) só tem o 0 como permanente —
>         não há predicado de permanência, não há observador interno.
>     A TGL não precisa se afirmar: precisa apenas do padrão. O kernel prova
>     a implicação; a adjudicação de rivais nomeados é externa.

```lean
theorem the_standard_of_unification {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) {i₀ : Fin n} (h0 : d i₀ = 0) :
    (∃ x : Fin n → ℝ, permanent β d x ∧ x ≠ 0)
    ∧ (∀ e : Fin n → ℝ, (∀ i, 0 < e i) →
        ∀ x : Fin n → ℝ, permanent β e x → x = 0) := …
```

### `TGLExt.PPIndex` · before v212 · antes de v212 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PPIndex.lean)

> # O índice de Pimsner–Popa de `Mₙ(ℂ)`   [TGLExt — Degrau 2]
>
> A COTA DE PIMSNER–POPA para as duas esperanças condicionais canônicas de
> `Mₙ(ℂ)` (`trExpect`, sobre os escalares; `diagExpect`, sobre a MASA
> diagonal), com otimalidade e o ÍNDICE COMPUTADO:
>
> * (P1) DOMINÂNCIA DO TRAÇO: `x ⪰ 0 ⟹ (Tr x)·1 − x ⪰ 0` — nenhum estado
>   excede seu peso total (decomposição rank-um + Cauchy–Schwarz);
> * (P2) COTA DA MASA: `x ⪰ 0 ⟹ n·E_D(x) − x ⪰ 0` — Cauchy–Schwarz com
>   peso `n` (`sq_sum_le_card_mul_sum_sq`);
> * (P3) OTIMALIDADE: para todo `c > 1/n` existe testemunha psd que refuta a
>   cota — para `E_ℂ` a matriz unidade `E_{i₀i₀}`, para `E_D` a matriz de
>   uns `J = vecMulVec 1 1`;
> * (P4) `IsGreatest {c | IsPPBound E c} (1/n)` para ambas as esperanças,
>   `ppBest = 1/n` via `IsGreatest.csSup_eq`, e o índice
>   `ppIndex = 1/ppBest = n` — o índice de Pimsner–Popa das inclusões
>   `ℂ ⊆ Mₙ(ℂ)` e `D ⊆ Mₙ(ℂ)` em dimensão finita.
>
> Espelha `TGL.NameIndex` do kernel da casa (`ppBest = sSup`,
> `ppIndex = 1/ppBest`, otimalidade por `IsGreatest`) em versão concreta
> matricial, sem acoplar os projetos Lake. β NÃO entra: infraestrutura pura.
> Sem sorry, sem axiom. Negativo honesto é resultado.

**theorem** `TGLExt.star_dotProduct_self` (proof elided · prova elidida)

> `⟨y,y⟩ = Σᵢ |yᵢ|²` como coerção real.

```lean
theorem star_dotProduct_self (y : n → ℂ) :
    star y ⬝ᵥ y = ((∑ i, Complex.normSq (y i) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.star_dotProduct_rev` (proof elided · prova elidida)

> A conjugação troca a ordem do produto escalar: `⟨w,y⟩ = ⟨y,w⟩*`.

```lean
theorem star_dotProduct_rev (w y : n → ℂ) :
    star w ⬝ᵥ y = star (star y ⬝ᵥ w) := …
```

**theorem** `TGLExt.star_dotProduct_vecMulVec_mulVec` (proof elided · prova elidida)

> [KERNEL] O valor quadrático do projetor rank-um: `⟨y, w w⋆ y⟩ = |⟨y,w⟩|²`.

```lean
theorem star_dotProduct_vecMulVec_mulVec (w y : n → ℂ) :
    star y ⬝ᵥ (vecMulVec w (star w) *ᵥ y)
      = ((Complex.normSq (star y ⬝ᵥ w) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.star_dotProduct_diagonal_normSq_mulVec` (proof elided · prova elidida)

> O valor quadrático da parte diagonal de `w w⋆`.

```lean
theorem star_dotProduct_diagonal_normSq_mulVec (w y : n → ℂ) :
    star y ⬝ᵥ (diagonal (fun i => ((Complex.normSq (w i) : ℝ) : ℂ)) *ᵥ y)
      = ((∑ i, Complex.normSq (w i) * Complex.normSq (y i) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.norm_star_dotProduct_le` (proof elided · prova elidida)

> A desigualdade triangular do produto escalar, termo a termo.

```lean
theorem norm_star_dotProduct_le (y w : n → ℂ) :
    ‖star y ⬝ᵥ w‖ ≤ ∑ i, ‖w i‖ * ‖y i‖ := …
```

**theorem** `TGLExt.normSq_star_dotProduct_le` (proof elided · prova elidida)

> [KERNEL] CAUCHY–SCHWARZ: `|⟨y,w⟩|² ≤ ‖w‖²·‖y‖²` (forma real, por somas).

```lean
theorem normSq_star_dotProduct_le (y w : n → ℂ) :
    Complex.normSq (star y ⬝ᵥ w)
      ≤ (∑ i, Complex.normSq (w i)) * ∑ i, Complex.normSq (y i) := …
```

**theorem** `TGLExt.normSq_star_dotProduct_le_card` (proof elided · prova elidida)

> [KERNEL] CAUCHY–SCHWARZ com peso `n` — a forma exata da cota da MASA:
>     `|⟨y,w⟩|² ≤ n·Σᵢ |wᵢ|²|yᵢ|²`.

```lean
theorem normSq_star_dotProduct_le_card (y w : n → ℂ) :
    Complex.normSq (star y ⬝ᵥ w)
      ≤ (Fintype.card n : ℝ) * ∑ i, Complex.normSq (w i) * Complex.normSq (y i) := …
```

**theorem** `TGLExt.trace_smul_one_sub_vecMulVec_posSemidef` (proof elided · prova elidida)

> [KERNEL] Caso rank-um de P1: `(Tr w w⋆)·1 − w w⋆ ⪰ 0` (Cauchy–Schwarz).

```lean
theorem trace_smul_one_sub_vecMulVec_posSemidef (w : n → ℂ) :
    ((vecMulVec w (star w)).trace • (1 : Matrix n n ℂ)
      - vecMulVec w (star w)).PosSemidef := …
```

**theorem** `TGLExt.trace_smul_one_sub_posSemidef` (proof elided · prova elidida)

> [KERNEL] P1 — DOMINÂNCIA DO TRAÇO: `x ⪰ 0 ⟹ (Tr x)·1 − x ⪰ 0`. Na ordem
>     de Loewner lê-se `x ≤ (Tr x)·1`: os autovalores de um psd somam ao traço,
>     logo nenhum deles o excede. Rota rank-um: `x = Σ vₖvₖ⋆` + Cauchy–Schwarz
>     termo a termo.

```lean
theorem trace_smul_one_sub_posSemidef {x : Matrix n n ℂ} (hx : x.PosSemidef) :
    (x.trace • (1 : Matrix n n ℂ) - x).PosSemidef := …
```

**theorem** `TGLExt.card_smul_diagExpect_sub_vecMulVec_posSemidef` (proof elided · prova elidida)

> [KERNEL] Caso rank-um de P2: `n·E_D(w w⋆) − w w⋆ ⪰ 0` — Cauchy–Schwarz
>     com peso `n` na diagonal.

```lean
theorem card_smul_diagExpect_sub_vecMulVec_posSemidef (w : n → ℂ) :
    ((Fintype.card n : ℂ) • diagExpect (vecMulVec w (star w))
      - vecMulVec w (star w)).PosSemidef := …
```

**theorem** `TGLExt.card_smul_diagExpect_sub_posSemidef` (proof elided · prova elidida)

> [KERNEL] P2 — A COTA DE PIMSNER–POPA DA MASA: `x ⪰ 0 ⟹ n·E_D(x) − x ⪰ 0`.
>     A esperança diagonal comprime no máximo por um fator `n`: é a
>     desigualdade `E(x) ≥ λ·x` com `λ = 1/n`, a assinatura métrica da
>     inclusão `D ⊆ Mₙ(ℂ)`.

```lean
theorem card_smul_diagExpect_sub_posSemidef {x : Matrix n n ℂ} (hx : x.PosSemidef) :
    ((Fintype.card n : ℂ) • diagExpect x - x).PosSemidef := …
```

**theorem** `TGLExt.exists_witness_trExpect` (proof elided · prova elidida)

> [KERNEL] OTIMALIDADE para `E_ℂ`: se `c > 1/n`, a matriz unidade
>     `E_{i₀i₀}` é psd mas `E_ℂ(E_{i₀i₀}) − c·E_{i₀i₀}` NÃO é — o valor
>     quadrático no vetor `e_{i₀}` é `1/n − c < 0`.

```lean
theorem exists_witness_trExpect [Nonempty n] {c : ℝ}
    (hc : 1 / (Fintype.card n : ℝ) < c) :
    ∃ w : Matrix n n ℂ, w.PosSemidef ∧ ¬(trExpect w - (c : ℂ) • w).PosSemidef := …
```

**theorem** `TGLExt.exists_witness_diagExpect` (proof elided · prova elidida)

> [KERNEL] OTIMALIDADE para `E_D`: se `c > 1/n`, a matriz de uns
>     `J = vecMulVec 1 1` é psd mas `E_D(J) − c·J` NÃO é — o valor quadrático
>     no vetor constante `1` é `n·(1 − c·n) < 0`.

```lean
theorem exists_witness_diagExpect [Nonempty n] {c : ℝ}
    (hc : 1 / (Fintype.card n : ℝ) < c) :
    ∃ w : Matrix n n ℂ, w.PosSemidef ∧ ¬(diagExpect w - (c : ℂ) • w).PosSemidef := …
```

**def** `TGLExt.IsPPBound`

> [KERNEL] `c` é COTA DE PIMSNER–POPA de `E` quando `E(x) − c·x ⪰ 0` para
>     todo `x ⪰ 0` — a desigualdade `E(x) ≥ c·x` de Pimsner–Popa, em versão
>     concreta matricial (espelha `IsPPLowerBound` do kernel da casa).

```lean
def IsPPBound (E : Matrix n n ℂ → Matrix n n ℂ) (c : ℝ) : Prop :=
  ∀ x : Matrix n n ℂ, x.PosSemidef → (E x - (c : ℂ) • x).PosSemidef
```

**theorem** `TGLExt.isPPBound_trExpect` (proof elided · prova elidida)

> [KERNEL] `1/n` é cota de Pimsner–Popa de `E_ℂ` (P1 reescalado).

```lean
theorem isPPBound_trExpect [Nonempty n] :
    IsPPBound (trExpect (n := n)) (1 / (Fintype.card n : ℝ)) := …
```

**theorem** `TGLExt.isPPBound_diagExpect` (proof elided · prova elidida)

> [KERNEL] `1/n` é cota de Pimsner–Popa de `E_D` (P2 reescalado).

```lean
theorem isPPBound_diagExpect [Nonempty n] :
    IsPPBound (diagExpect (n := n)) (1 / (Fintype.card n : ℝ)) := …
```

**theorem** `TGLExt.le_of_isPPBound_trExpect` (proof elided · prova elidida)

> Nenhuma cota de `E_ℂ` excede `1/n` (contrapositiva de P3).

```lean
theorem le_of_isPPBound_trExpect [Nonempty n] {c : ℝ}
    (hc : IsPPBound (trExpect (n := n)) c) : c ≤ 1 / (Fintype.card n : ℝ) := …
```

**theorem** `TGLExt.le_of_isPPBound_diagExpect` (proof elided · prova elidida)

> Nenhuma cota de `E_D` excede `1/n` (contrapositiva de P3).

```lean
theorem le_of_isPPBound_diagExpect [Nonempty n] {c : ℝ}
    (hc : IsPPBound (diagExpect (n := n)) c) : c ≤ 1 / (Fintype.card n : ℝ) := …
```

**theorem** `TGLExt.isGreatest_ppBound_trExpect` (proof elided · prova elidida)

> [KERNEL] `1/n` é a MAIOR cota de Pimsner–Popa de `E_ℂ`.

```lean
theorem isGreatest_ppBound_trExpect [Nonempty n] :
    IsGreatest {c : ℝ | IsPPBound (trExpect (n := n)) c}
      (1 / (Fintype.card n : ℝ)) := …
```

**theorem** `TGLExt.isGreatest_ppBound_diagExpect` (proof elided · prova elidida)

> [KERNEL] `1/n` é a MAIOR cota de Pimsner–Popa de `E_D`.

```lean
theorem isGreatest_ppBound_diagExpect [Nonempty n] :
    IsGreatest {c : ℝ | IsPPBound (diagExpect (n := n)) c}
      (1 / (Fintype.card n : ℝ)) := …
```

**def** `TGLExt.ppBestTr`

> A MELHOR COTA de Pimsner–Popa de `E_ℂ` (espelha `ppBest` do kernel:
>     supremo do conjunto das cotas).

```lean
def ppBestTr : ℝ := sSup {c : ℝ | IsPPBound (trExpect (n := n)) c}
```

**def** `TGLExt.ppBestDiag`

> A MELHOR COTA de Pimsner–Popa de `E_D`.

```lean
def ppBestDiag : ℝ := sSup {c : ℝ | IsPPBound (diagExpect (n := n)) c}
```

**theorem** `TGLExt.ppBestTr_eq_one_div_card` (proof elided · prova elidida)

> [KERNEL] `ppBestTr = 1/n` — via `IsGreatest.csSup_eq`.

```lean
theorem ppBestTr_eq_one_div_card [Nonempty n] :
    ppBestTr n = 1 / (Fintype.card n : ℝ) := …
```

**theorem** `TGLExt.ppBestDiag_eq_one_div_card` (proof elided · prova elidida)

> [KERNEL] `ppBestDiag = 1/n` — via `IsGreatest.csSup_eq`.

```lean
theorem ppBestDiag_eq_one_div_card [Nonempty n] :
    ppBestDiag n = 1 / (Fintype.card n : ℝ) := …
```

**def** `TGLExt.ppIndexTr`

> O ÍNDICE de Pimsner–Popa de `E_ℂ`: `1/ppBest` (espelha `ppIndex` do
>     kernel).

```lean
def ppIndexTr : ℝ := 1 / ppBestTr n
```

**def** `TGLExt.ppIndexDiag`

> O ÍNDICE de Pimsner–Popa de `E_D`: `1/ppBest`.

```lean
def ppIndexDiag : ℝ := 1 / ppBestDiag n
```

**theorem** `TGLExt.ppIndexTr_eq_card` (proof elided · prova elidida)

> [KERNEL] O ÍNDICE COMPUTADO: `[Mₙ(ℂ) : ℂ]_PP = 1/ppBestTr = n`.

```lean
theorem ppIndexTr_eq_card [Nonempty n] : ppIndexTr n = (Fintype.card n : ℝ) := …
```

**theorem** `TGLExt.ppIndexDiag_eq_card` (proof elided · prova elidida)

> [KERNEL] O ÍNDICE COMPUTADO: `[Mₙ(ℂ) : D]_PP = 1/ppBestDiag = n` — o
>     índice da MASA diagonal é a dimensão, o mesmo valor da inclusão escalar:
>     duas leituras do mesmo `n`.

```lean
theorem ppIndexDiag_eq_card [Nonempty n] :
    ppIndexDiag n = (Fintype.card n : ℝ) := …
```

### `TGLExt.PageInformation` · before v212 · antes de v212 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PageInformation.lean)

> # Page e a informação: o balanço da radiação, a conservação unitária e a
>   perda monotônica do canal   [TGLExt — v50, gate 9]
>
> O gate: entropia de horizonte, evaporação SEM violar a unitariedade
> global, comportamento de Page, e a informação preservada entre
> M, C(M) e o canto P_F·C(M)·P_F. O que este arquivo PROVA [KERNEL]:
>
> * ★ **A RADIAÇÃO SABE EXATAMENTE O QUANTO O BURACO SABE**
>   (`pure_reductions_trace_eq` + `pure_reductions_balance`): para um
>   estado global PURO ψ (matriz M retangular via Schmidt), as duas
>   reduções ρ_A = MMᴴ e ρ_B = MᴴM têm o MESMO traço e a MESMA pureza —
>   Tr((MMᴴ)²) = Tr((MᴴM)²). É esta simetria que FORÇA a virada de Page:
>   a entropia da radiação é limitada pelo lado MENOR;
> * ★ **UNITÁRIOS GLOBAIS CONSERVAM A INFORMAÇÃO**
>   (`purity_unitary_invariant`): pureza(UxUᴴ) = pureza(x) — a evolução
>   global não destrói um bit;
> * ★ **O CANAL DISSIPATIVO PERDE PUREZA MONOTONICAMENTE**
>   (`purityR_eq` + `dephase_purityR_le`): a pureza de Frobenius é a soma
>   dos |x_ij|², e o dephasing (v43) a NÃO AUMENTA — a irreversibilidade
>   EFETIVA do canal, coexistindo com a unitariedade global: o mecanismo
>   exato pelo qual a evaporação parece térmica sem perder informação;
> * ★ **A ENTROPIA É MÁXIMA NO ESPELHO** (`entropy_max_at_half` +
>   `entropy_eq_max_iff_half`): binEntropy(p) ≤ binEntropy(½) com
>   igualdade SSE p = ½ — o MESMO ponto auto-conjugado da flutuação
>   máxima (v49): no espelho x = 1−x, a moeda é justa E a ignorância é
>   plena (máximo = log 2 nats = 1 bit — a distinção inteira; NÃO
>   confundir com S_∂ = ½ nat, que é outro objeto: a entropia da
>   fronteira, não da moeda).
>
> **HONESTIDADE.** Este é o mecanismo algébrico de Page na face finita:
> balanço puro, conservação unitária, monotonia do canal, máximo no
> espelho. O que NÃO está aqui e segue com estatuto: S_BH = A/4G como
> TEOREMA (a casa tem AreaScale [κ=2G, face=G] e S_∂=½ nat; a composição
> plena é leitura/futuro); a curva de Page para um MODELO de horizonte
> III₁ genuíno (OPEN); o mapa de como a informação atravessa
> M → C(M) → canto em regime dinâmico (OPEN). A curva de Page NUMÉRICA
> (subida, virada na METADE, descida; S_A = S_B exato) vive no runtime.
> β JAMAIS entra aqui. Sem sorry, sem axiom. Negativo honesto é resultado.

**def** `TGLExt.purity`

> A PUREZA (norma de Frobenius ao quadrado): `pureza(x) = Tr(x·xᴴ)` —
>     para densidades hermitianas, `Tr(ρ²)`: o contador quadrático de
>     informação (1 = puro; 1/d = máxima ignorância).

```lean
def purity (x : Matrix n n ℂ) : ℂ := (x * xᴴ).trace
```

**theorem** `TGLExt.purity_unitary_invariant` (proof elided · prova elidida)

> [KERNEL] ★ UNITÁRIOS CONSERVAM A INFORMAÇÃO:
>     `pureza(U·x·Uᴴ) = pureza(x)` — a evolução global não perde um bit.

```lean
theorem purity_unitary_invariant (U x : Matrix n n ℂ)
    (hU : U ∈ unitary (Matrix n n ℂ)) :
    purity (U * x * Uᴴ) = purity x := …
```

**theorem** `TGLExt.pure_reductions_trace_eq` (proof elided · prova elidida)

> [KERNEL] O BALANÇO DOS TRAÇOS: `Tr(M·Mᴴ) = Tr(Mᴴ·M)` — as duas
>     reduções do estado puro têm o mesmo peso total.

```lean
theorem pure_reductions_trace_eq (M : Matrix a b ℂ) :
    (M * Mᴴ).trace = (Mᴴ * M).trace := …
```

**theorem** `TGLExt.pure_reductions_balance` (proof elided · prova elidida)

> [KERNEL] ★ O BALANÇO DE PAGE: `Tr((M·Mᴴ)²) = Tr((Mᴴ·M)²)` — as duas
>     reduções do estado global PURO têm a MESMA pureza (o mesmo espectro
>     de Schmidt): a radiação sabe EXATAMENTE o quanto o buraco sabe. É
>     esta simetria que força a virada de Page: S_rad é limitada pelo lado
>     menor, sobe até a metade e desce.

```lean
theorem pure_reductions_balance (M : Matrix a b ℂ) :
    ((M * Mᴴ) * (M * Mᴴ)).trace = ((Mᴴ * M) * (Mᴴ * M)).trace := …
```

**def** `TGLExt.purityR`

> A PUREZA REAL (soma dos módulos-quadrados das entradas): a forma
>     entrada-a-entrada da norma de Frobenius².

```lean
def purityR (x : Matrix n n ℂ) : ℝ :=
  ∑ i : n, ∑ j : n, Complex.normSq (x i j)
```

**theorem** `TGLExt.purityR_eq` (proof elided · prova elidida)

> [KERNEL] A ponte: `pureza(x) = Σᵢⱼ |xᵢⱼ|²` — o traço de x·xᴴ é a soma
>     dos módulos-quadrados (a forma de Frobenius da casa).

```lean
theorem purityR_eq (x : Matrix n n ℂ) : purity x = (purityR x : ℂ) := …
```

**theorem** `TGLExt.dephase_purityR_le` (proof elided · prova elidida)

> [KERNEL] ★ O CANAL PERDE PUREZA: para taxas e tempo não-negativos,
>     `pureza(D_t(x)) ≤ pureza(x)` — o dephasing (v43) NUNCA cria
>     informação: a irreversibilidade EFETIVA do canal, que coexiste com a
>     conservação unitária global (`purity_unitary_invariant`) — o
>     mecanismo de Page: térmico por fora, unitário por dentro.

```lean
theorem dephase_purityR_le (g : n → n → ℝ) (t : ℝ) (ht : 0 ≤ t)
    (hg : ∀ i j, 0 ≤ g i j) (x : Matrix n n ℂ) :
    purityR (dephase g t x) ≤ purityR x := …
```

**theorem** `TGLExt.entropy_max_at_half` (proof elided · prova elidida)

> [KERNEL] ★ A ENTROPIA BINÁRIA É MÁXIMA NA MEIA: `H(p) ≤ H(½)` — a
>     ignorância é plena exatamente no ponto auto-conjugado (o MESMO ½ da
>     flutuação máxima, v49). O valor é log 2 nats = 1 bit: a distinção
>     inteira.

```lean
theorem entropy_max_at_half (p : ℝ) :
    Real.binEntropy p ≤ Real.binEntropy 2⁻¹ := …
```

**theorem** `TGLExt.entropy_eq_max_iff_half` (proof elided · prova elidida)

> [KERNEL] ★ E SOMENTE NA MEIA: `H(p) = H(½) ⟺ p = ½` — o máximo da
>     entropia caracteriza o espelho x = 1−x, como o máximo da flutuação
>     (v49): duas leis, o mesmo ponto fixo.

```lean
theorem entropy_eq_max_iff_half (p : ℝ) :
    Real.binEntropy p = Real.binEntropy 2⁻¹ ↔ p = 2⁻¹ := …
```


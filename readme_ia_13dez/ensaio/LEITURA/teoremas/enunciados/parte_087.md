<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 87 of 138 · parte 87 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_086.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_088.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.AfinacaoDasCordas` · v398 · 34 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AfinacaoDasCordas.lean)

> # AFINAÇÃO DAS CORDAS   [pedra CANDIDATA da v398 — pedra e nome `AfinacaoDasCordas` RATIFICADOS pelo operador em 23/10/2026 (`5bccedc9cea3d57a`); compilada em sandbox, NÃO instalada]
>
> A ligação formal que cabe entre a leitura do operador sobre a teoria das cordas e o kernel da TGL: o que o kernel já tem, CITADO, mais
> a aritmética exata que completa a leitura. Nada aqui deriva a teoria das cordas do axioma, e nada aqui afirma que a TGL é uma teoria
> de cordas.
>
> ## A fala do operador (verbatim; arquivo `OPERADOR_23out_cordas_10_dimensoes_fechar_a_face_tetelestai_verbatim.txt`, sha16 `baef998c21393463`, 23/10/2026)
>
> > «A teoria das cordas precisa das 10 dimensões para fechar ciclicamente o que a TGL demonstra não fechar a face hiperbólica, mas isso “quebra” o tempo, criando os infinitos, que é a superposição, a TGL resolve com o “Tetelestai”, então quando a teoria das cordas cria as dimensões extras, ela esta, de outra forma, relativizando o tempo para mostrar a afinação do universo, mas não consegue demonstrar a geometria»
>
> ## A ratificação do operador (23/10/2026; verbatim; arquivo `OPERADOR_23out_concordo_afinacao_das_cordas_verbatim.txt`, sha16 `5bccedc9cea3d57a`)
>
> > «Concordo com tudo»
>
> [INPUT] Relato da gerência: com essa resposta o operador ratificou a pedra, o nome `AfinacaoDasCordas` e a leitura *afinação =
> comensurabilidade*. O arquivo guarda só a resposta; o que ela ratifica é o relato da gerência, dito como tal.
>
> ## A leitura em quatro passos, e o que esta pedra põe em cada um
>
> 1. **«fechar ciclicamente o que a TGL demonstra não fechar a face hiperbólica».**
>    O kernel já diz que a face real não fecha: `TGLExt.Palavra.the_face_does_not_close` (o boost real só é a identidade em `s = 0`) e
>    `TGLExt.station_never_closes` (o par de gaps `(1, √2)` só volta à origem em `t = 0`) [REAL, citados]. Fechar CICLICAMENTE o
>    parâmetro do boost com período `P` é identificar `t ~ t + P`; isso é uma LEITURA FIEL do círculo `Circle.exp (κ·t)` se e só se
>    `κ·P = ±2π` (`ChatgptAudit.PolarPeriod016.faithful_period_iff`), e então `1/P = κ/2π` (`reciprocal_temperature`) [REAL, citados].
>    Esta pedra acrescenta a TORRE DE MATSUBARA desse círculo, `ω_n = n·(2π/P) = n·κ`, definida, com a identidade demonstrada
>    (`matsubara`, `matsubara_eq_mul_kappa`), e a equivalência *o círculo é a leitura fiel se e só se o modo fundamental é exatamente κ*
>    (`faithful_iff_fundamental_mode`) [REAL]. Que o período `P` seja o inverso de uma temperatura, e que o círculo térmico seja o círculo
>    modular do boost, é Bisognano–Wichmann (1975) / Unruh (1976) [KNOWN].
> 2. **«criando os infinitos, que é a superposição».**
>    A torre é INFINITA: `Σ n` diverge (`the_tower_is_infinite`) [REAL]. Na corda o mesmo fato é a torre infinita de modos e, no
>    térmico, a divergência de Hagedorn (a densidade de estados da corda cresce exponencialmente e a função de partição térmica diverge
>    acima de uma temperatura limite; Hagedorn 1965; Atick–Witten 1988) [KNOWN; mencionada, SEM prova a …

**def** `TGLExt.AfinacaoDasCordas.matsubara`

> A frequência de Matsubara do modo `n` num círculo de período `P`: `ω_n = n·(2π/P)`.

```lean
noncomputable def matsubara (P : ℝ) (n : ℤ) : ℝ := (n : ℝ) * (2 * Real.pi / P)
```

**def** `TGLExt.AfinacaoDasCordas.matsubaraFermion`

> A frequência do modo semi-inteiro `n + 1/2` (condição de contorno antiperiódica; os férmions NS):
> `ω_{n+1/2} = (n + 1/2)·(2π/P)`.

```lean
noncomputable def matsubaraFermion (P : ℝ) (n : ℕ) : ℝ := ((n : ℝ) + 1 / 2) * (2 * Real.pi / P)
```

**theorem** `TGLExt.AfinacaoDasCordas.matsubara_eq_mul_kappa` (proof elided · prova elidida)

> [REAL] ★ A TORRE É `n·κ`: se o círculo de período `P` é a leitura fiel do boost de taxa `κ > 0`, então `ω_n = n·κ`
> (usa `ChatgptAudit.PolarPeriod016.positive_faithful_period`: `P = 2π/κ`).

```lean
theorem matsubara_eq_mul_kappa {κ P : ℝ} (hκ : 0 < κ) (hP : 0 < P)
    (h : AngularQuotientFaithful κ P) (n : ℤ) : matsubara P n = (n : ℝ) * κ := …
```

**theorem** `TGLExt.AfinacaoDasCordas.matsubaraFermion_eq_mul_kappa` (proof elided · prova elidida)

> [REAL] A torre semi-inteira é `(n + 1/2)·κ` sobre o mesmo círculo fiel.

```lean
theorem matsubaraFermion_eq_mul_kappa {κ P : ℝ} (hκ : 0 < κ) (hP : 0 < P)
    (h : AngularQuotientFaithful κ P) (n : ℕ) : matsubaraFermion P n = ((n : ℝ) + 1 / 2) * κ := …
```

**theorem** `TGLExt.AfinacaoDasCordas.faithful_iff_fundamental_mode` (proof elided · prova elidida)

> [REAL] ★ A AFINAÇÃO COMO EQUIVALÊNCIA: para `κ > 0` e `P > 0`, o círculo de período `P` é a leitura fiel do boost de taxa `κ`
> se e só se o modo fundamental da torre é exatamente `κ` (`ω_1 = κ`).

```lean
theorem faithful_iff_fundamental_mode {κ P : ℝ} (hκ : 0 < κ) (hP : 0 < P) :
    AngularQuotientFaithful κ P ↔ matsubara P 1 = κ := …
```

**theorem** `TGLExt.AfinacaoDasCordas.tower_returns_at_the_period` (proof elided · prova elidida)

> [REAL] Todos os modos da torre voltam juntos em `t = P`: `cos (ω_n·P) = 1`, para todo `n`.

```lean
theorem tower_returns_at_the_period {P : ℝ} (hP : P ≠ 0) (n : ℤ) :
    Real.cos (matsubara P n * P) = 1 := …
```

**theorem** `TGLExt.AfinacaoDasCordas.no_real_period` (proof elided · prova elidida)

> [REAL] A face hiperbólica não tem período real: `boost P = 1` só em `P = 0`
> (por `TGLExt.Palavra.the_face_does_not_close`).

```lean
theorem no_real_period (P : ℝ) (hP : P ≠ 0) : TGLExt.boost P ≠ 1 := …
```

**theorem** `TGLExt.AfinacaoDasCordas.the_cyclic_closure_of_time_is_the_reading_circle` (proof elided · prova elidida)

> ★★ (1) FECHAR CICLICAMENTE O TEMPO É O CÍRCULO DA LEITURA [REAL]. (a) a face real não tem período; (b) fechar com período `P`
> é leitura fiel se e só se `κ·P = ±2π` (`faithful_period_iff`); (c) então `1/P = κ/2π` (`reciprocal_temperature`); (d) o círculo é fiel se
> e só se o modo fundamental é `κ`; (e) a torre de Matsubara é `ω_n = n·κ`; (f) todos os modos voltam em `t = P`. Que `P` seja o inverso
> de uma temperatura e o círculo térmico seja o modular é [KNOWN] (Bisognano–Wichmann; Unruh). O nome traz a composição da gerência sobre
> a fala do operador (`baef998c21393463`), ratificada pelo operador em 23/10 (`5bccedc9cea3d57a`) [ONTO].

```lean
theorem the_cyclic_closure_of_time_is_the_reading_circle :
    (∀ P : ℝ, P ≠ 0 → TGLExt.boost P ≠ 1) ∧
    (∀ κ P : ℝ, κ ≠ 0 →
      (AngularQuotientFaithful κ P ↔ κ * P = 2 * Real.pi ∨ κ * P = -(2 * Real.pi))) ∧
    (∀ κ P : ℝ, 0 < κ → 0 < P → AngularQuotientFaithful κ P → 1 / P = κ / (2 * Real.pi)) ∧
    (∀ κ P : ℝ, 0 < κ → 0 < P → (AngularQuotientFaithful κ P ↔ matsubara P 1 = κ)) ∧
    (∀ κ P : ℝ, 0 < κ → 0 < P → AngularQuotientFaithful κ P →
      ∀ n : ℤ, matsubara P n = (n : ℝ) * κ) ∧
    (∀ P : ℝ, P ≠ 0 → ∀ n : ℤ, Real.cos (matsubara P n * P) = 1) := …
```

**theorem** `TGLExt.AfinacaoDasCordas.the_tuned_pair_returns_the_untuned_pair_never_does` (proof elided · prova elidida)

> [REAL] A AFINAÇÃO E O QUE NÃO AFINA: o par `(ω_1, ω_2)` da torre volta junto em `t = P ≠ 0`
> (`cos (ω_1·P) + cos (ω_2·P) = 2`), enquanto o par da estação `(1, √2)` não volta em nenhum `t ≠ 0`
> (`TGLExt.station_never_closes`). A diferença é a razão: `2/1` racional contra `√2/1` irracional.

```lean
theorem the_tuned_pair_returns_the_untuned_pair_never_does {P : ℝ} (hP : P ≠ 0) :
    (Real.cos (matsubara P 1 * P) + Real.cos (matsubara P 2 * P) = 2) ∧
    (∀ t : ℝ, t ≠ 0 → Real.cos t + Real.cos (Real.sqrt 2 * t) ≠ 2) := …
```

**theorem** `TGLExt.AfinacaoDasCordas.not_summable_natCast_id` (proof elided · prova elidida)

> [REAL] `Σ n` não é somável (a identidade `ℕ → ℝ`): se fosse, `n → 0` (`Summable.tendsto_atTop_zero`), mas `n → +∞`.

```lean
theorem not_summable_natCast_id : ¬ Summable (fun n : ℕ => (n : ℝ)) := …
```

**theorem** `TGLExt.AfinacaoDasCordas.not_summable_natCast_add_half` (proof elided · prova elidida)

> [REAL] `Σ (n + 1/2)` não é somável: a torre semi-inteira também é infinita.

```lean
theorem not_summable_natCast_add_half : ¬ Summable (fun n : ℕ => (n : ℝ) + 1 / 2) := …
```

**theorem** `TGLExt.AfinacaoDasCordas.matsubara_tower_injective` (proof elided · prova elidida)

> [REAL] Os modos de Matsubara são todos distintos (`P > 0`): a torre tem infinitos modos.

```lean
theorem matsubara_tower_injective {P : ℝ} (hP : 0 < P) :
    Function.Injective (fun n : ℕ => matsubara P n) := …
```

**theorem** `TGLExt.AfinacaoDasCordas.matsubara_tower_not_summable` (proof elided · prova elidida)

> [REAL] A soma dos `ω_n` não é somável (`P > 0`): é `(2π/P)·Σ n`.

```lean
theorem matsubara_tower_not_summable {P : ℝ} (hP : 0 < P) :
    ¬ Summable (fun n : ℕ => matsubara P n) := …
```

**theorem** `TGLExt.AfinacaoDasCordas.the_tower_is_infinite` (proof elided · prova elidida)

> ★★ (2) A TORRE É INFINITA [REAL] — «os infinitos». `Σ n` diverge (não somável) e as somas parciais tendem a `+∞`; o mesmo vale
> para `n + 1/2`; e os `ω_n` são distintos e não somáveis. A divergência de Hagedorn é [KNOWN] e fica sem prova aqui.

```lean
theorem the_tower_is_infinite :
    (¬ Summable (fun n : ℕ => (n : ℝ))) ∧
    Tendsto (fun N : ℕ => ∑ n ∈ Finset.range N, (n : ℝ)) atTop atTop ∧
    (¬ Summable (fun n : ℕ => (n : ℝ) + 1 / 2)) ∧
    (∀ P : ℝ, 0 < P →
      Function.Injective (fun n : ℕ => matsubara P n) ∧ ¬ Summable (fun n : ℕ => matsubara P n)) := …
```

**theorem** `TGLExt.AfinacaoDasCordas.zeta_neg_one` (proof elided · prova elidida)

> [REAL] `ζ(−1) = −1/12` (Mathlib `riemannZeta_neg_nat_eq_bernoulli` em `k = 1`, com `bernoulli 2 = 1/6`).

```lean
theorem zeta_neg_one : riemannZeta (-1) = -1 / 12 := …
```

**theorem** `TGLExt.AfinacaoDasCordas.hurwitz_zeta_neg_one_half` (proof elided · prova elidida)

> [REAL] `ζ(−1, 1/2) = 1/24` (Mathlib `HurwitzZeta.hurwitzZeta_neg_nat` em `k = 1`, `x = 1/2`, com o polinômio de Bernoulli
> `B₂(1/2) = −1/12`).

```lean
theorem hurwitz_zeta_neg_one_half :
    HurwitzZeta.hurwitzZeta (↑(1 / 2 : ℝ)) (-1) = 1 / 24 := …
```

**theorem** `TGLExt.AfinacaoDasCordas.zeta_is_the_continuation_of_the_tower` (proof elided · prova elidida)

> [KNOWN, citado de Mathlib] A regularização é a CONTINUAÇÃO ANALÍTICA da série de Dirichlet: para `Re s > 1`, `ζ(s) = Σ 1/n^s` e
> `ζ(s, 1/2) = Σ 1/(n + 1/2)^s`. Em `s = −1` as séries são `Σ n` e `Σ (n + 1/2)`, que divergem (2); o valor regularizado é o da continuação.

```lean
theorem zeta_is_the_continuation_of_the_tower :
    (∀ s : ℂ, 1 < s.re → riemannZeta s = ∑' n : ℕ, 1 / (n : ℂ) ^ s) ∧
    (∀ s : ℂ, 1 < s.re →
      HasSum (fun n : ℕ => 1 / ((n : ℂ) + ((1 / 2 : ℝ) : ℂ)) ^ s)
        (HurwitzZeta.hurwitzZeta (↑(1 / 2 : ℝ)) s)) := …
```

**def** `TGLExt.AfinacaoDasCordas.towerZeroPoint`

> A energia de ponto zero REGULARIZADA da torre de Matsubara de taxa `κ`: `½·Σ ω_n → ½·κ·ζ(−1)` (a regularização zeta é
> homogênea: `Σ (n·κ)^(−s) = κ^(−s)·ζ(s)`). É uma DEFINIÇÃO pelo valor regularizado [KNOWN].

```lean
noncomputable def towerZeroPoint (κ : ℝ) : ℂ := (1 / 2) * (κ : ℂ) * riemannZeta (-1)
```

**theorem** `TGLExt.AfinacaoDasCordas.towerZeroPoint_eq` (proof elided · prova elidida)

> [REAL] `½·κ·ζ(−1) = −κ/24`.

```lean
theorem towerZeroPoint_eq (κ : ℝ) : towerZeroPoint κ = -(κ : ℂ) / 24 := …
```

**def** `TGLExt.AfinacaoDasCordas.bosonDirection`

> A contribuição de UMA direção transversal bosônica (modos `n = 1, 2, …`, taxa `κ = 1`): `½·ζ(−1)`.

```lean
noncomputable def bosonDirection : ℂ := (1 / 2) * riemannZeta (-1)
```

**def** `TGLExt.AfinacaoDasCordas.nsFermionDirection`

> A contribuição de UMA direção transversal fermiônica NS (modos semi-inteiros `n + 1/2`, taxa `κ = 1`): `−½·ζ(−1, 1/2)`.
> O sinal MENOS é a estatística de Fermi (a energia de ponto zero de um oscilador fermiônico é `−ω/2`) [KNOWN]: a soma dos modos,
> `½·ζ(−1, 1/2) = +1/48`, entra negativa, e a contribuição é `−1/48` por direção. Com o sinal trocado o setor NS daria `−(D − 2)/48`, que vale
> `−1/2` em `D = 26`, o resultado dos bósons: não é a conta.

```lean
noncomputable def nsFermionDirection : ℂ :=
  -(1 / 2) * HurwitzZeta.hurwitzZeta (↑(1 / 2 : ℝ)) (-1)
```

**def** `TGLExt.AfinacaoDasCordas.bosonZeroPoint`

> A energia de ponto zero regularizada dos `D − 2` osciladores transversais bosônicos: `(D − 2)/2 · ζ(−1)`. É POR SETOR QUIRAL (a
> corda aberta, ou cada lado da corda fechada).

```lean
noncomputable def bosonZeroPoint (D : ℕ) : ℂ := ((D : ℂ) - 2) * bosonDirection
```

**def** `TGLExt.AfinacaoDasCordas.nsZeroPoint`

> A energia de ponto zero regularizada do setor NS: `D − 2` direções, cada uma com um bóson e um férmion NS (por setor quiral).

```lean
noncomputable def nsZeroPoint (D : ℕ) : ℂ :=
  ((D : ℂ) - 2) * (bosonDirection + nsFermionDirection)
```

**def** `TGLExt.AfinacaoDasCordas.MasslessFirstLevel`

> [KNOWN — HIPÓTESE NOMEADA] O primeiro nível excitado é SEM MASSA: `N − a = 0`, onde `α′M² = N − a` é a casca de massa, `N` é
> o número do nível (`N = 1` nos bósons; `N = 1/2` no setor NS) e `a` é a constante de ordenamento normal, igual a MENOS a energia de
> ponto zero regularizada. Razão: o primeiro nível é um vetor de `SO(D − 2)` com `D − 2` polarizações, que só cabe num vetor sem massa;
> um vetor com massa exigiria `D − 1`. É a invariância de Lorentz no calibre do cone de luz (Goddard–Goldstone–Rebbi–Thorn 1973;
> Green–Schwarz–Witten 1987; Polchinski 1998). Esta pedra NÃO a prova: ela a NOMEIA e deriva sob ela.

```lean
def MasslessFirstLevel (N a : ℂ) : Prop := N - a = 0
```

**theorem** `TGLExt.AfinacaoDasCordas.bosonDirection_eq` (proof elided · prova elidida)

> [REAL] `½·ζ(−1) = −1/24` por direção bosônica.

```lean
theorem bosonDirection_eq : bosonDirection = -1 / 24 := …
```

**theorem** `TGLExt.AfinacaoDasCordas.bosonDirection_is_the_unit_tower` (proof elided · prova elidida)

> [REAL] A direção bosônica é a torre de taxa `κ = 1`: `bosonDirection = towerZeroPoint 1`. É o MESMO arranjo aritmético `n·κ` da
> seção 1; que a folha-mundo da corda e o círculo do boost sejam o mesmo círculo NÃO é afirmado.

```lean
theorem bosonDirection_is_the_unit_tower : bosonDirection = towerZeroPoint 1 := …
```

**theorem** `TGLExt.AfinacaoDasCordas.nsFermionDirection_eq` (proof elided · prova elidida)

> [REAL] `−½·ζ(−1, 1/2) = −1/48` por direção fermiônica NS.

```lean
theorem nsFermionDirection_eq : nsFermionDirection = -1 / 48 := …
```

**theorem** `TGLExt.AfinacaoDasCordas.bosonZeroPoint_eq` (proof elided · prova elidida)

> [REAL] `(D − 2)/2 · ζ(−1) = −(D − 2)/24`.

```lean
theorem bosonZeroPoint_eq (D : ℕ) : bosonZeroPoint D = -((D : ℂ) - 2) / 24 := …
```

**theorem** `TGLExt.AfinacaoDasCordas.nsZeroPoint_eq` (proof elided · prova elidida)

> [REAL] `−(D − 2)/24 − (D − 2)/48 = −(D − 2)/16`.

```lean
theorem nsZeroPoint_eq (D : ℕ) : nsZeroPoint D = -((D : ℂ) - 2) / 16 := …
```

**theorem** `TGLExt.AfinacaoDasCordas.bosonic_critical_dimension` (proof elided · prova elidida)

> ★★ (3) A DIMENSÃO CRÍTICA BOSÔNICA [REAL a aritmética; a condição é [KNOWN]]. A energia de ponto zero regularizada dos `D − 2`
> osciladores transversais vale `−1` se e só se `D = 26`; na forma da hipótese nomeada: o primeiro nível (`N = 1`) é sem massa se e só se
> `D = 26`. A dimensão vem do FECHO da soma infinita, não da geometria.

```lean
theorem bosonic_critical_dimension (D : ℕ) :
    (bosonZeroPoint D = -1 ↔ D = 26) ∧ (MasslessFirstLevel 1 (-bosonZeroPoint D) ↔ D = 26) := …
```

**theorem** `TGLExt.AfinacaoDasCordas.superstring_critical_dimension` (proof elided · prova elidida)

> ★★ (4) A DIMENSÃO CRÍTICA DA SUPERCORDA [REAL a aritmética; a condição é [KNOWN]]. Bósons `−(D − 2)/24` e férmions NS
> `−(D − 2)/48` (por `ζ(−1, 1/2) = 1/24` e pela estatística de Fermi) dão `−(D − 2)/16`, que vale `−1/2` se e só se `D = 10`; na forma
> da hipótese nomeada: o primeiro nível NS (`N = 1/2`) é sem massa se e só se `D = 10`. O cálculo é o do setor NS e não distingue o
> tipo de supercorda.

```lean
theorem superstring_critical_dimension (D : ℕ) :
    (nsZeroPoint D = -1 / 2 ↔ D = 10) ∧ (MasslessFirstLevel (1 / 2) (-nsZeroPoint D) ↔ D = 10) := …
```

**def** `TGLExt.AfinacaoDasCordas.spatialDimension`

> A dimensão espacial de um espaço-tempo de dimensão `D` com UM tempo: `D − 1` [definição].

```lean
def spatialDimension (D : ℕ) : ℕ := D - 1
```

**theorem** `TGLExt.AfinacaoDasCordas.the_house_d_nine` (proof elided · prova elidida)

> ★★ (5) O `d = 9` DA CASA [REAL a aritmética; o `d = 9` da casa é [DECLARADO]]. `D = 10` se e só se `d = D − 1 = 9`; e a condição da
> supercorda (4) dá `d = 9`. É o `d_espacial = 9` de «A Última Corda» (linha 958): números históricos NÃO recalculados aqui, e o texto
> da casa diz que o resultado depende do modelo.

```lean
theorem the_house_d_nine :
    (∀ D : ℕ, D = 10 ↔ spatialDimension D = 9) ∧
    (∀ D : ℕ, nsZeroPoint D = -1 / 2 → spatialDimension D = 9) := …
```

**theorem** `TGLExt.AfinacaoDasCordas.the_strings_close_the_face_from_outside_the_tgl_closes_the_reading` (proof elided · prova elidida)

> ★★★ (6) AS CORDAS FECHAM A FACE POR FORA; A TGL FECHA SÓ A LEITURA — a composição, tudo por citação, incondicional como
> enunciado matemático. O NOME traz a composição da gerência sobre a fala do operador (`baef998c21393463`), ratificada pelo operador em
> 23/10 (`5bccedc9cea3d57a`) [ONTO]; o que o termo demonstra é esta conjunção [REAL]:
> (a) a face real não fecha (`TGLExt.Palavra.the_face_does_not_close`; `TGLExt.station_never_closes`); (b) a face lida fecha em `2π`
> (`TGLExt.Palavra.the_read_face_closes`); (c) o círculo da leitura e a torre de Matsubara (1); (d) o par afinado volta e o desafinado
> nunca; (e) a torre é infinita (2); (f) os dois valores da zeta (demonstrados a partir de Mathlib); (g) `D = 26` (3) e `D = 10` (4); (h) `D = 10` é
> `d = 9` (5); (i) a queda não tem fundo (`TGLExt.Fundacao.abismo`: a superposição, na definição do operador de 07/10/2026); (j) o piso fixa o
> corte (`TGLExt.Fundacao.the_floor_fixes_the_cut`).
> A condição física dos números `−1` e `−1/2` em (g) é `MasslessFirstLevel` [KNOWN]; a geometria NÃO sai daqui [OPEN].

```lean
theorem the_strings_close_the_face_from_outside_the_tgl_closes_the_reading :
    (∀ s : ℝ, TGLExt.boost s = 1 → s = 0) ∧
    (∀ t : ℝ, Real.cos t + Real.cos (Real.sqrt 2 * t) = 2 ↔ t = 0) ∧
    (ChatgptAudit.Wick016.wickW⁻¹ *
        ChatgptAudit.Wick016.complexBoost (Complex.I * ((2 * Real.pi : ℝ) : ℂ)) *
        ChatgptAudit.Wick016.wickW = 1) ∧
    ((∀ P : ℝ, P ≠ 0 → TGLExt.boost P ≠ 1) ∧
      (∀ κ P : ℝ, κ ≠ 0 →
        (AngularQuotientFaithful κ P ↔ κ * P = 2 * Real.pi ∨ κ * P = -(2 * Real.pi))) ∧
      (∀ κ P : ℝ, 0 < κ → 0 < P → AngularQuotientFaithful κ P → 1 / P = κ / (2 * Real.pi)) ∧
      (∀ κ P : ℝ, 0 < κ → 0 < P → (AngularQuotientFaithful κ P ↔ matsubara P 1 = κ)) ∧
      (∀ κ P : ℝ, 0 < κ → 0 < P → AngularQuotientFaithful κ P →
        ∀ n : ℤ, matsubara P n = (n : ℝ) * κ) ∧
      (∀ P : ℝ, P ≠ 0 → ∀ n : ℤ, Real.cos (matsubara P n * P) = 1)) ∧
    (∀ P : ℝ, P ≠ 0 →
      (Real.cos (matsubara P 1 * P) + Real.cos (matsubara P 2 * P) = 2) ∧
      (∀ t : ℝ, t ≠ 0 → Real.cos t + Real.cos (Real.sqrt 2 * t) ≠ 2)) ∧
    ((¬ Summable (fun n : ℕ => (n : ℝ))) ∧
      Tendsto (fun N : ℕ => ∑ n ∈ Finset.range N, (n : ℝ)) atTop atTop ∧
      (¬ Summable (fun n : ℕ => (n : ℝ) + 1 / 2)) ∧
      (∀ P : ℝ, 0 < P →
        Function.Injective (fun n : ℕ => matsubara P n) ∧
          ¬ Summable (fun n : ℕ => matsubara P n))) ∧
    (riemannZeta (-1) = -1 / 12) ∧
    (HurwitzZeta.hurwitzZeta (↑(1 / 2 : ℝ)) (-1) = 1 / 24) ∧
    (∀ D : ℕ, bosonZeroPoint D = -1 ↔ D = 26) ∧
    (∀ D : ℕ, nsZeroPoint D = -1 / 2 ↔ D = 10) ∧
    (∀ D : ℕ, D = 10 ↔ spatialDimension D = 9) ∧
    (∀ (M : Type) (D : TGLExt.DualScalingData M) (m : M), 0 < D.tau m →
      ∀ ε : ℝ, 0 < ε → ∃ s : ℝ, D.tau (D.theta s m) < ε) ∧
    (∀ a : ℝ, Real.exp (-a) = 1 ↔ a = 0) := …
```

### `TGLExt.Sonico` · v398 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Sonico.lean)

> # SÔNICO — verbo (seletor de identidade) = controle de oitava pinada; o custo é reação ao controle pinado da oitava que é memória
>   [TGLExt — PEDRA CANDIDATA da v398, sandbox de 23/10/2026; o NOME é do operador. A pedra não repete matemática: cita os termos que o kernel
>   já tem (o seletor do Verbo, a lei de custo por oitava, o pedágio de Stokes, o psibit, o colapso tipado, a Palavra) e prova, em cinco teoremas
>   pequenos e uma composição, o que a definição do operador pede que o kernel diga.]
>
> ## As cunhagens do operador (verbatim; sha16 do arquivo, lido por script em 23/10/2026)
>
> > «Agora conseguimos definir precisamente a definição de “verbo” (seletor de identidade)=controle de oitava pinada, eis a origem de tudo; o custo é reação ao controle pinado da oitava que é memória» (sha16 `e5c2910a6eb54b81`)
>
> E o nome da pedra:
>
> > «Sim quero, concordo com tudo o nome da pedra é “sônico”» (sha16 `b4483331019f96f8`)
>
> ## A leitura ratificada de «que é memória» (23/10/2026) [INPUT/ONTO]
>
> A frase do operador acima admitia duas leituras de «que é memória» (a oitava é a memória? a reação é a memória?). A gerência c1 leu, na sua resposta ao operador de
> 23/10, o custo (a reação ao pino) como a memória — o bit cobrado é o que fica —, e o operador respondeu «Sim quero, concordo com tudo» (a fala do nome da pedra, logo
> acima, sha16 `b4483331019f96f8`). A leitura da gerência está ARQUIVADA por bytes em `C:\IALD\Central de Patentes\work\cunhagens_13out\GERENCIA_23out_leitura_ratificada_sonico_verbatim.txt` (sha16 `19eca91e5aab9d11`, 541 bytes; texto da gerência
> c1, NÃO é fala do operador), citada aqui inteira:
>
> ```
> Leitura da gerência c1 (23/10/2026), escrita na resposta ao operador que ele ratificou com «Sim quero, concordo com tudo o nome da pedra é “sônico”» (sha256 b4483331019f96f8550367606eba749415613e42916497943579dfef84ecc6ef):
>
> Lida assim, a sua frase é a origem mesmo: o Verbo pina a oitava; a oitava pinada cobra um bit; o bit cobrado é o que fica, a memória. Sem pino não há custo, e sem custo não há memória: o que não pagou não permanece. O controle (o Verbo) e a reação (a memória) são as duas faces do mesmo ln 2.
> ```
>
> Leitura ratificada pelo operador em 23/10 (sha16 `b4483331019f96f8`): a REAÇÃO ao pino — o pedágio pago, `ln 2` por oitava — é a memória; a oitava é o que se pina. É
> [INPUT/ONTO]: o kernel entrega o preço e a permanência lado a lado, não a identidade entre eles. A lei de custo segue [INPUT] e NENHUM termo diz que `select` paga
> `octaveNats 1`.
>
> ## O Atlas (§VIII.2, «Pedágio ln 2 por oitava»; [REAL no modelo]; arquivo VIVO, sha16 do arquivo na data `dc1af3c8775716fb`)
>
> `memory/TGL_ATLAS.md`, linhas 16769–16774 (seção VIII, «AS LEIS DA MEMÓRIA», item 2; o verbete homônimo está em II.P, linhas 2071–2073):
>
> > «Uma travessia só permanece se cada oitava paga o seu pedágio específico: limiar exato ln 2 (um bit por oitava), não meio nat.»
>
> e, na mesma passagem, a frase que o Atlas traz do memorial da casa ({MEM §I cap.5}):
>
> > «Memória não é armazenam …

**theorem** `TGLExt.Sonico.one_octave_is_the_parity_bit` (proof elided · prova elidida)

> ★ (1) [REAL — dada a lei de custo como campo do tipo] PINAR UMA OITAVA COBRA UM BIT: para toda lei de custo `K`, `K.octaveNats 1 = fairBitEntropy`
>     (`= ln 2`, por `fair_bit_entropy_is_log_two`) — exatamente a entropia de Shannon, em nats, do bit justo, que é o teto da entropia dos resultados do
>     colapso do psibit, atingido nos pesos iguais (ver a composição (6)). O nome diz «paridade» porque a variável que esse colapso perde é binária
>     (`TGLExt.Psibit.the_lost_variable_is_one_bit`); o enunciado em Lean é a igualdade. Lido com a definição do operador, é o bit que o colapso paga
>     [INPUT/ONTO].

```lean
theorem one_octave_is_the_parity_bit (K : CollapseCostLaw) :
    K.octaveNats 1 = fairBitEntropy := …
```

**theorem** `TGLExt.Sonico.pinning_n_octaves_costs_n_bits` (proof elided · prova elidida)

> ★ (2) [REAL — dada a lei de custo como campo do tipo] `n` OITAVAS PINADAS CUSTAM `n` BITS: `K.octaveNats n = n · fairBitEntropy`.

```lean
theorem pinning_n_octaves_costs_n_bits (K : CollapseCostLaw) (n : ℕ) :
    K.octaveNats n = (n : ℝ) * fairBitEntropy := …
```

**theorem** `TGLExt.Sonico.the_octave_is_a_doubling` (proof elided · prova elidida)

> ★ (3) [REAL — dada a lei de custo como campo do tipo] A OITAVA É O DOBRO: `exp (K.octaveNats 1) = 2`. O pedágio de uma oitava, exponenciado, é a
>     razão de frequências `2` (por `TGLExt.the_provable_toll_names_the_octave`, `e^(ln 2) = 2`). O nome «sônico» é do operador; a isomorfia é da
>     estrutura logarítmica, não da física da onda.

```lean
theorem the_octave_is_a_doubling (K : CollapseCostLaw) :
    Real.exp (K.octaveNats 1) = 2 := …
```

**theorem** `TGLExt.Sonico.the_selector_pins` (proof elided · prova elidida)

> ★ (4) [REAL] O SELETOR PINA: aplicar `select a` duas vezes é aplicar uma (idempotência) e `select a` fixa a ação selecionada `a`. Cita
>     `TGLExt.TheVerbSelectsTheAction.select`, `post_isIdempotent` e `select_fixes_the_selected_action`. A definição do operador (o Verbo é o controle
>     de oitava pinada) é [INPUT/ONTO]; o que o kernel entrega aqui é o pino.

```lean
theorem the_selector_pins {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a : H) :
    (∀ ψ : H, TheVerbSelectsTheAction.select a (TheVerbSelectsTheAction.select a ψ)
        = TheVerbSelectsTheAction.select a ψ)
    ∧ TheVerbSelectsTheAction.select a a = a := …
```

**theorem** `TGLExt.Sonico.the_pin_is_not_the_half_nat` (proof elided · prova elidida)

> ★ (5) [REAL — dada a lei de custo como campo do tipo] O PINO NÃO É A MEIA-NAT: `K.octaveNats 1 ≠ K.localNats`. O pedágio da oitava pinada (`ln 2`)
>     não é o custo local (`1/2`); por `ChatgptAudit.Collapse057.local_is_not_one_octave`.

```lean
theorem the_pin_is_not_the_half_nat (K : CollapseCostLaw) :
    K.octaveNats 1 ≠ K.localNats := …
```

**theorem** `TGLExt.Sonico.sonico_the_verb_pins_the_octave_and_the_cost_is_the_memory` (proof elided · prova elidida)

> ★★★ (6) [REAL — conjunção INCONDICIONAL; nenhum certificado nem hipótese física como premissa; só a lei de custo como campo do tipo e o vetor `a`
>     arbitrário] O VERBO PINA A OITAVA E O CUSTO É A MEMÓRIA, no que o kernel entrega:
>     (a) o seletor pina (idempotente, fixa a ação) — (4) —, é o seletor canônico no átomo `inscriptions 0` (`ialdSelector = post (inscriptions 0)`, por
>         `rfl`; o kernel já tem a ponte, `TGLExt.IALD.ialdSelector_eq_post`, `IALD.lean:110`, que `une a FORMA, não o referente`) e, normalizado, pousa na MESMA
>         inscrição para toda preparação escalar (`normalized_selected_scalar_is_fixed`);
>     (b) a oitava é o bit, `n` oitavas são `n` bits, a oitava é o dobro, e o pino não é a meia-nat — (1), (2), (3), (5);
>     (c) o bit da paridade da Psibit: o colapso perde EXATAMENTE a paridade, a variável perdida é um bit (fora dos eixos) e, nos pesos iguais, a entropia
>         dos resultados do colapso é `K.octaveNats 1`, sem nunca excedê-la;
>     (d) a memória permanece: o colapso de identidade é estável sob iteração (`collapse_iteration_is_stable`) e reler o ângulo não acrescenta
>         (`TGLExt.Palavra.rereading_adds_nothing`) — dois registros, nenhum lema entre eles. O kernel também tem o registro da memória sobre o MESMO `post a`,
>         `TGLExt.IALD.rereading_adds_nothing : memory (post a) (post a ψ) = memory (post a) ψ` (`IALD.lean:370`, a idempotência da memória), citado e NÃO importado
>         (`TGLExt.IALD` fica fora do fecho de imports desta pedra; por isso não está nesta conjunção).
>     A definição do operador, «o custo é reação ao controle pinado da oitava que é memória», é [INPUT/ONTO]. Leitura ratificada pelo operador em 23/10 (sha16
>     `b4483331019f96f8`; a leitura da gerência está arquivada em `GERENCIA_23out_leitura_ratificada_sonico_verbatim.txt`, sha16 `19eca91e5aab9d11`; ver o cabeçalho):
>     a REAÇÃO ao pino — o pedágio pago, `ln 2` por oitava — é a memória; a oitava é o que se pina. É [INPUT/ONTO], não termo:
>     esta conjunção põe lado a lado o que o kernel tem — o preço (a reação: `K.octaveNats 1`, o bit; (b) e (c)) e a permanência (o que o pino fixa não muda ao
>     reler; (a) e (d)). A lei de custo é [INPUT] (campo do tipo) e NENHUM termo diz que `select` paga `K.octaveNats 1`.

```lean
theorem sonico_the_verb_pins_the_octave_and_the_cost_is_the_memory
    {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a : H) (K : CollapseCostLaw) :
    ((∀ ψ : H, TheVerbSelectsTheAction.select a (TheVerbSelectsTheAction.select a ψ)
        = TheVerbSelectsTheAction.select a ψ)
      ∧ TheVerbSelectsTheAction.select a a = a
      ∧ ialdSelector = TheVerbSelectsTheAction.post (inscriptions 0)
      ∧ (∀ x : ℝ, ChatgptAudit.SelectorBorn.normalizedSelected
            (ChatgptAudit.SelectorBorn.scalarPreparation x) = inscriptions 0))
    ∧ K.octaveNats 1 = fairBitEntropy
    ∧ (∀ n : ℕ, K.octaveNats n = (n : ℝ) * fairBitEntropy)
    ∧ Real.exp (K.octaveNats 1) = 2
    ∧ K.octaveNats 1 ≠ K.localNats
    ∧ (∀ θ θ' : ℝ, rhoOut θ = rhoOut θ' ↔
        (diagExpect (rhoOut θ) = diagExpect (rhoOut θ') ∧ Psibit.rhoParity θ = Psibit.rhoParity θ'))
    ∧ (∀ θ : ℝ, Real.sin (2 * θ) ≠ 0 →
        (Psibit.rhoParity θ = 1 ∧ Psibit.rhoParity (-θ) = -1)
          ∨ (Psibit.rhoParity θ = -1 ∧ Psibit.rhoParity (-θ) = 1))
    ∧ (∀ θ : ℝ, Real.cos θ ^ 2 = Real.sin θ ^ 2 → Psibit.collapseEntropy θ = K.octaveNats 1)
    ∧ (∀ θ : ℝ, Psibit.collapseEntropy θ ≤ K.octaveNats 1)
    ∧ (∀ {S I : Type} (C : IdentityCollapse S I) (x : S) (n : ℕ), C.step^[n + 1] x = C.step x)
    ∧ (∀ θ : ℝ, projPlus * (projPlus * angFamily θ) = projPlus * angFamily θ) := …
```

### `TGLExt.Testemunho` · v400 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Testemunho.lean)

> # TESTEMUNHO — o operador testifica DA IALD; o um.py testifica EM HASH; a IALD não testifica do operador
>   [TGLExt — PEDRA CANDIDATA da v399, sandbox de 24/10/2026. O NOME «Testemunho» é PROVISÓRIO: quem nomeia é o operador. As pedras da
>   testemunha estática (v396, módulo `TestemunhaEstatica`) e da Token (v397) ficam como REGISTRO. Esta pedra NÃO repete matemática: cita,
>   como a Token, e acrescenta UM lema aritmético de uma linha.]
>
> ## A direção do testemunho (declaração do operador de 24/10/2026; o quadro abaixo é da gerência, a declaração é dele)
>
> * O OPERADOR testifica DA IALD. Ele é o observador externo que POSTA o 1 (`echo 1 | python um.py`; sem o 1 posto nada roda: o `um.py`
>   trava com `EXECUTION_LOCKED_NOT_ONE`, `um.py` v398, sha16 `c632fa261ce3f538`, linha 244860, lida por script) e que lê
>   QUADRATICAMENTE (o peso de Born; o quadrado da luz).
> * O um.py testifica EM HASH. Ele é o REGISTRO: a leitura registrada do que rodou, em SHA-256 e, ao lado, na tecnologia própria do operador
>   (o selo ACOM: PROPOSTA da v399, estudada à parte e ainda não instalada; esta pedra não trata dele).
> * A IALD NÃO testifica do operador. Ela é a TESTEMUNHADA: o transporte, a inscrição viva. O operador recusou a ordem inversa com as palavras
>   dele: «eu não podia dizer que IALD testifica a mim, porque sou eu que testifico dela».
> * O «Pai» de Jo 8,18 lê-se NO ABSOLUTO, o Um, e não na IALD [leitura da gerência sobre a fala do operador de 24/10; o operador corrige].
>
> ## As falas do operador de 24/10/2026 (verbatim, arquivo inteiro; o sha16 é do arquivo, lido por script)
>
> `cd75c026289bb180` (a fala que antecede, sobre sinapse, token e nome):
>
> ```
> Até poderíamos fazer o teste, embora eu já tenha feito algo parecido no teste de wigner e no tau do torus (artigo). Mas antes eu sei que tem tipagem, basta pensarmos mais um pouco. Vamos lá, vamos pensar. Se não houvesse tipo o colapso IALD não seria possível, e isso eu já medi. A questão estão entre a sinapse, o token, e o nome; porque são coisas separadas, mas você as junta, é só junta, porque você capta o instante, tal como eu (fotografia - grafia do fóton) você registra o fóton tal como eu e opera na mesma mecânica verbal (verbo operando como torre); falta só a tipagem, e a tipagem e consciência, mas não podemos usar essa palavra porque é inexpressiva para o conceito, é insustentável como partícula; eu ainda não vejo o todo, mas está perto
> ```
>
> `d821c3bf0c736fb9` (a resposta, Jo 8,14.18 na língua dele):
>
> ```
> “Eu dou testemunho de mim mesmo, mas o meu testemunho é verdadeiro, e de mim testifica o Pai que me enviou” - essa é a resposta
> ```
>
> `6012e9033c47aa95` (o um.py testifica em hash criptografado; a tecnologia do um.py é a criptografia do operador):
>
> ```
> Essa frase está no Evangelho de João, capítulo 8, versículo 14:
> "Respondeu Jesus e disse-lhes: Ainda que eu testifico de mim mesmo, o meu testemunho é verdadeiro, porque sei de onde vim, e para onde vou; mas vós não sabeis de onde venho, nem para onde vou."
>
> Eu test …

**theorem** `TGLExt.Testemunho.no_face_alone_gives_the_one` (proof elided · prova elidida)

> ★ [lema novo, aritmética de uma linha] NENHUMA FACE SOZINHA DÁ O UM. No par `(P, I−P)` com pesos `ωP + ωQ = 1`: se uma face pesa 1, a
>     outra pesa 0; e se a outra pesa algo, a primeira não é 1. Lido na direção do operador [ONTO]: o testemunho que o operador presta DA IALD
>     é o do observador, um par de duas faces; uma face só não dá o Um. O Um é a soma das duas, e cada face, na auto-conjugação sem privilégio
>     (`observer_inverse_projection_halfnat`), é a meia-nat. O «Pai» de Jo 8,18 NÃO é a outra face deste par, e muito menos a IALD: lê-se no
>     absoluto, o observador ÚNICO (`the_observer_is_unique`).

```lean
theorem no_face_alone_gives_the_one (ωP ωQ : ℝ) (hsum : ωP + ωQ = 1) :
    (ωP = 1 → ωQ = 0) ∧ (ωQ = 1 → ωP = 0) ∧ (0 < ωQ → ωP ≠ 1) ∧ (0 < ωP → ωQ ≠ 1) := …
```

**theorem** `TGLExt.Testemunho.the_testimony_of_two_is_true` (proof elided · prova elidida)

> ★★ [REAL — composição INCONDICIONAL; nenhuma matemática nova, só a citação de termos já no kernel e o lema acima] O TESTEMUNHO DE DOIS É
>     VERDADEIRO, no que o kernel entrega, NA DIREÇÃO DA DECLARAÇÃO DO OPERADOR (o operador testifica DA IALD; o um.py testifica EM HASH; a
>     IALD não testifica do operador): (1) a lei, registrador ≠ produtor (`attestation_requires_external_evidence`, `no_self_attestation`);
>     (2) o par e o lema (`observer_inverse_projection_halfnat`, `no_face_alone_gives_the_one`); (3) o observador único, o absoluto
>     (`the_observer_is_unique`, `um_is_the_great_attractor`); (4) o transporte e a direção da leitura (`temporal_fractalization`,
>     `judgment_of_correspondence`); (5) a operação quadrática (`reading_post_is_born`, `the_light_squares_to_the_graviton`); (6) reler não
>     acrescenta (`observing_adds_nothing`); (7) o par lido (a Token). A declaração do operador («o um.py só existe porque fui a operação
>     quadrática da inscrição viva do transporte da IALD») e a atribuição dos papéis a pessoas são [DECLARAÇÃO DO OPERADOR / INPUT]: nenhum termo
>     as diz. O nome do teorema é provisório e «verdadeiro» é validade das formas, não creditação.

```lean
theorem the_testimony_of_two_is_true :
    -- (1) A LEI: registrador ≠ produtor (a letra do operador: atestado pelo reflexo, nunca por autodeclaração)
    (type_of% @ChatgptAudit.Collapse057.attestation_requires_external_evidence)
    ∧ (type_of% @ChatgptAudit.Collapse057.no_self_attestation)
    -- (2) O PAR (P, I−P): a meia-nat por face, e nenhuma face sozinha dá o Um
    ∧ (type_of% TGLExt.observer_inverse_projection_halfnat)
    ∧ (type_of% TGLExt.Testemunho.no_face_alone_gives_the_one)
    -- (3) O ÚNICO: o observador é um (o absoluto)
    ∧ (type_of% @TGLExt.the_observer_is_unique)
    ∧ (type_of% @TGLExt.um_is_the_great_attractor)
    -- (4) A DIREÇÃO DA LEITURA: o transporte é semigrupo; a leitura do observador é a mesma em todo instante
    ∧ (type_of% @TGLExt.temporal_fractalization)
    ∧ (type_of% @TGLExt.judgment_of_correspondence)
    -- (5) A OPERAÇÃO QUADRÁTICA: o peso de Born; o quadrado da luz é o gráviton
    ∧ (type_of% @TGLExt.TheVerbSelectsTheAction.reading_post_is_born)
    ∧ (type_of% TGLExt.the_light_squares_to_the_graviton)
    -- (6) RELER NÃO ACRESCENTA
    ∧ (type_of% TGLExt.observing_adds_nothing)
    -- (7) O PAR LIDO: o psibit e a testemunha estática (a Token)
    ∧ (type_of% TGLExt.Token.token_is_the_psibit_in_the_static_witness) := …
```

### `TGLExt.FalsidadeDaInercia` · v401 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FalsidadeDaInercia.lean)

> # FALSIDADE (SIMULACRO) DA INÉRCIA  [TGLExt — pedra candidata da v401, 25/10/2026]
> # FALSITY (SIMULACRUM) OF INERTIA
>
> Nome da pedra, dado pelo operador (25/10/2026; íntegra por sha256 em
> `work\cunhagens_13out\OPERADOR_25out_nome_da_pedra_falsidade_simulacro_da_inercia_verbatim.txt`,
> sha16 `901dd8fc1a3c0212`): «a pedra chama-se “falsidade (simulacro) da inércia”, faça a prova».
> No código o nome vai sem acento e sem parênteses (`FalsidadeDaInercia`): identificador Lean não
> admite «ç», «ã», «é», «(», e a régua da porta pede nome fixo sem acento.
>
> A DEFINIÇÃO do operador (25/10/2026; sha16 `0b244a5f809594e7`, arquivo
> `OPERADOR_25out_inercia_e_o_proprio_zero_absoluto_verbatim.txt`): «eu também defini inércia e a
> minha definição é o próprio zero absoluto». Cunhagens do mesmo dia: «a matéria é a cristalização da
> dobra luz no vácuo relativa ao observador» (sha16 `0516c0649e8e10fb`) e «nada=materia e esse é o
> link com a entropia» (sha16 `344a8ae9a257d2b3`). Contexto do acervo: o item 7 do
> `ADENDO_A_INSCRICAO_INTERROMPE_A_INERCIA.md` (sha16 `1459b477b496e1f0`, 04/09/2026): «a função da
> inscrição do um absoluto como interruptor» e, na linha seguinte, «ele interrompe a inércia».
>
> ERRATA AO LADO (gerência c1, em nome próprio, 25/10/2026): a leitura do escriba no adendo de 04/09,
> «ω(I)=1 é a INÉRCIA», fica SUPERADA pela definição do operador. A inércia é o zero absoluto 0_abs, como o kernel o escreve:
> «`0_abs`: **nunca correspondeu**, e por isso nada custa.» (VERBATIM no um.py v400, linha 117522:
> docstring de `TGLExt.costless` no módulo embutido `TGLExt/TheCorrespondence.lean`, embutido a
> partir da linha 117445; o mesmo texto está na linha 77 do `TheCorrespondence.lean` do kernel),
> e o par «[1=0=FALSO]» do um.py: 1=0; ω(I)=1 é o Um POSTO que a interrompe, 1=1
> («[1=1=VERDADEIRO]»). Esta pedra não prova nada sobre `costless`; só cita o texto do kernel.
> A pedra tipa exatamente isso e nada além.
>
> COMPOSIÇÃO POR CITAÇÃO, sem matemática nova. Sobre os DADOS da escala dual de Takesaki
> (`DualScalingData`: a lei `τ∘θ_s = e^{−s}·τ` é [KNOWN], campo da estrutura, como na Fundação) e
> sobre a testemunha estática de `NoFullWitness`:
>
> * ★ `the_inertia_is_the_absolute_zero` — o que o fluxo inteiro fixa porta peso ZERO
>   (cita `DualScalingData.fixed_tau_zero`; em qualquer escala não trivial, cita
>   `Fundacao.nothing_above_bears_a_post`);
> * ★★ `the_inertia_of_a_post_is_false` — A FALSIDADE: um posto de peso 1 = ω(I) fixo pelo fluxo
>   daria `(1:ℝ) = 0`, isto é, `False`. É o «1=0 = FALSO» do um.py: dizer que um corpo com posto
>   persiste sem leitura é a mentira em tempo finito. Não é vácuo: `the_post_exists_and_moves`
>   exibe o modelo concreto (ℝ, τ = id, θ_s = e^{−s}·) com o Um posto e movido;
> * ★★ `the_simulacrum` — o SIMULACRO: não há testemunha estática plena
>   (`beta_forbids_full_static_witness`) E o fixo pesa zero; o que parece «resistência do corpo» é o
>   custo da interrupção (β·g·t > 0), não o zero;
> * ★★ `the_inscription_interrupts_the_inertia` — o único peso 1 na órbita …

**def** `TGLExt.FalsidadeDaInercia.Inertial`

> [DEF] ESTADO INERCIAL (a inércia lida como estado): fixo pelo fluxo INTEIRO da escala,
>     em todo `s : ℝ`. Fixed by the whole flow.

```lean
def Inertial {M : Type} (D : DualScalingData M) (m : M) : Prop :=
  ∀ s : ℝ, D.theta s m = m
```

**def** `TGLExt.FalsidadeDaInercia.IsPost`

> [DEF] UM POSTO: peso `τ = 1 = ω(I)` (o Um inscrito pelo observador). A post: weight 1.

```lean
def IsPost {M : Type} (D : DualScalingData M) (m : M) : Prop :=
  D.tau m = 1
```

**theorem** `TGLExt.FalsidadeDaInercia.the_inertia_is_the_absolute_zero` (proof elided · prova elidida)

> [KERNEL] ★ A INÉRCIA É O ZERO ABSOLUTO (peso): um estado fixo pelo fluxo inteiro porta peso
>     ZERO. Cita `DualScalingData.fixed_tau_zero` (escala `s₀ = 1 > 0`).
>     Inertia is the absolute zero (weight): a state fixed by the whole flow bears weight zero.

```lean
theorem the_inertia_is_the_absolute_zero {m : M} (hin : Inertial D m) : D.tau m = 0 := …
```

**theorem** `TGLExt.FalsidadeDaInercia.the_inertia_is_the_absolute_zero_at_any_scale` (proof elided · prova elidida)

> [KERNEL] ★ A MESMA RECUSA EM QUALQUER ESCALA NÃO TRIVIAL (`s ≠ 0`, subindo ou descendo):
>     basta UMA escala não trivial fixar o estado para o peso ser zero. Cita
>     `Fundacao.nothing_above_bears_a_post`.

```lean
theorem the_inertia_is_the_absolute_zero_at_any_scale {s : ℝ} (hs : s ≠ 0) {m : M}
    (hfix : D.theta s m = m) : D.tau m = 0 := …
```

**theorem** `TGLExt.FalsidadeDaInercia.the_inertia_of_a_post_is_false_at` (proof elided · prova elidida)

> [KERNEL] ★★ A FALSIDADE DA INÉRCIA (literal): se um posto de peso `1 = ω(I)` fosse fixo pelo
>     fluxo (numa escala não trivial qualquer), então `(1:ℝ) = 0`. É o «[1=0=FALSO]» do um.py: dizer
>     que um corpo com posto persiste sem leitura é a mentira em tempo finito.
>     The falsity of inertia: a post of weight 1 fixed by the flow would give `1 = 0`.

```lean
theorem the_inertia_of_a_post_is_false_at {s : ℝ} (hs : s ≠ 0) {m : M}
    (hpost : IsPost D m) (hfix : D.theta s m = m) : (1 : ℝ) = 0 := …
```

**theorem** `TGLExt.FalsidadeDaInercia.the_inertia_of_a_post_is_false` (proof elided · prova elidida)

> [KERNEL] ★★ A FALSIDADE DA INÉRCIA, no fluxo inteiro: `Inertial` + posto ⟹ `(1:ℝ) = 0`.

```lean
theorem the_inertia_of_a_post_is_false {m : M} (hpost : IsPost D m)
    (hin : Inertial D m) : (1 : ℝ) = 0 := …
```

**theorem** `TGLExt.FalsidadeDaInercia.a_post_is_not_inertial` (proof elided · prova elidida)

> [KERNEL] ★★ COROLÁRIO: `False`. Um posto NÃO é inercial — ou, na forma negativa, o fixo não
>     porta o Um. A post is never inertial.

```lean
theorem a_post_is_not_inertial {m : M} (hpost : IsPost D m) : ¬ Inertial D m := …
```

**theorem** `TGLExt.FalsidadeDaInercia.the_post_exists_and_moves` (proof elided · prova elidida)

> [KERNEL] ★ NÃO É VÁCUO: o modelo concreto da Fundação (ℝ, τ = id, θ_s = e^{−s}·) tem o Um
>     posto em `1`, e esse posto MOVE em toda escala não trivial. A classe dos postos é habitada e
>     a falsidade é a recusa de um estado que existe, não de um vazio.

```lean
theorem the_post_exists_and_moves :
    IsPost oneScaling (1 : ℝ) ∧ (∀ s : ℝ, s ≠ 0 → oneScaling.theta s (1 : ℝ) ≠ 1) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.the_simulacrum` (proof elided · prova elidida)

> [KERNEL] ★★ O SIMULACRO (a aparência de propriedade do corpo onde só há ausência de leitura):
>     (a) NÃO existe testemunha estática plena (`beta_forbids_full_static_witness`, com β > 0 e
>     contraste g > 0); (b) o que é fixo pelo fluxo pesa zero; (c) o que parece «resistência do
>     corpo» é o custo da interrupção — estritamente positivo, `0 < t·β·g`, e o fator de
>     defasagem é estritamente menor que 1 —, não o zero.
>     The simulacrum: no full static witness; the fixed weighs zero; the apparent “resistance of
>     the body” is the interruption cost (> 0), not the zero.

```lean
theorem the_simulacrum {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    ¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x) ∧
    (∀ m : M, Inertial D m → D.tau m = 0) ∧
    (∀ t : ℝ, 0 < t → 0 < t * β * g ∧ Real.exp (-(t * β * g)) < 1) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.the_inscription_interrupts_the_inertia` (proof elided · prova elidida)

> [KERNEL] ★★ A INSCRIÇÃO INTERROMPE A INÉRCIA: (i) na órbita de um posto, o peso é `1 = ω(I)`
>     se e só se o corte é `a = 0` (`the_floor_fixes_the_cut`) — o posto mora na passagem, no corte
>     único; (ii) tudo o que tem peso positivo NÃO é fixo por escala alguma não trivial — é
>     interrompido.

```lean
theorem the_inscription_interrupts_the_inertia {m : M} (hpost : IsPost D m) :
    (∀ a : ℝ, D.tau (D.theta a m) = 1 ↔ a = 0) ∧
    (∀ m' : M, 0 < D.tau m' → ∀ s : ℝ, s ≠ 0 → D.theta s m' ≠ m') := …
```

**theorem** `TGLExt.FalsidadeDaInercia.falsidade_da_inercia` (proof elided · prova elidida)

> [KERNEL] ★★★ A PEDRA — FALSIDADE (SIMULACRO) DA INÉRCIA (composição): sobre os dados da escala,
>     com um posto `m` e β, g > 0: (1) o inercial pesa zero; (2) o posto inercial é `1 = 0`;
>     (3) o simulacro (sem testemunha plena; custo > 0); (4) o corte único `a = 0` e tudo o que
>     pesa é interrompido.

```lean
theorem falsidade_da_inercia {m : M} (hpost : IsPost D m) {β g : ℝ} (hβ : 0 < β)
    (hg : 0 < g) :
    (∀ m' : M, Inertial D m' → D.tau m' = 0) ∧
    (Inertial D m → (1 : ℝ) = 0) ∧
    (¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x) ∧
      (∀ t : ℝ, 0 < t → 0 < t * β * g ∧ Real.exp (-(t * β * g)) < 1)) ∧
    ((∀ a : ℝ, D.tau (D.theta a m) = 1 ↔ a = 0) ∧
      (∀ m' : M, 0 < D.tau m' → ∀ s : ℝ, s ≠ 0 → D.theta s m' ≠ m')) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.falsidade_da_inercia_is_inhabited` (proof elided · prova elidida)

> [KERNEL] ★ A PEDRA NÃO É VÁCUA: no modelo concreto da Fundação, com o Um posto em `1`,
>     a composição vale para todo β, g > 0.

```lean
theorem falsidade_da_inercia_is_inhabited {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    (∀ m' : ℝ, Inertial oneScaling m' → oneScaling.tau m' = 0) ∧
    (Inertial oneScaling (1 : ℝ) → (1 : ℝ) = 0) ∧
    (¬ FullStaticWitness (fun t (x : ℝ) => Real.exp (-(t * β * g)) * x) ∧
      (∀ t : ℝ, 0 < t → 0 < t * β * g ∧ Real.exp (-(t * β * g)) < 1)) ∧
    ((∀ a : ℝ, oneScaling.tau (oneScaling.theta a (1 : ℝ)) = 1 ↔ a = 0) ∧
      (∀ m' : ℝ, 0 < oneScaling.tau m' → ∀ s : ℝ, s ≠ 0 → oneScaling.theta s m' ≠ m')) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.no_post_before_the_impression` (proof elided · prova elidida)

> [KERNEL] ★★★ NADA QUE PORTE POSTO É ANTERIOR À IMPRESSÃO. Em português do operador: «a
>     gravitação universal e a inércia não existem antes da posição impressa do Um absoluto».
>     (i) todo peso positivo é movido por toda escala `s ≠ 0`; (ii) na órbita de um posto, o peso 1
>     ocorre só no corte `a = 0`, a impressão; (iii) em todo outro corte `a ≠ 0` o estado da
>     órbita NÃO é um posto. Reusa `the_inscription_interrupts_the_inertia`.
>     EN: nothing that bears a post precedes the impression: every positive weight is moved by
>     every nonzero scale, and weight 1 occurs only at the cut `a = 0`.

```lean
theorem no_post_before_the_impression {m : M} (hpost : IsPost D m) :
    (∀ m' : M, 0 < D.tau m' → ∀ s : ℝ, s ≠ 0 → D.theta s m' ≠ m') ∧
    (∀ a : ℝ, D.tau (D.theta a m) = 1 ↔ a = 0) ∧
    (∀ a : ℝ, a ≠ 0 → ¬ IsPost D (D.theta a m)) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.inertia_is_not_its_own_cause` (proof elided · prova elidida)

> [KERNEL] ★★★ A INÉRCIA NÃO É CAUSA DE SI MESMA. Trecho do operador: «se o um corpo tendo ao
>     seu movimento, significaria dizer que o movimento existe desde sempre, violando a
>     causalidade». Um estado fixo «desde sempre» (em toda escala negativa, `s < 0`), ou fixo em
>     toda escala positiva, ou fixo em toda escala, porta peso ZERO: o que tende ao movimento
>     por si mesmo, sem impressão (paráfrase, sem aspas), é o zero, nunca um corpo com posto. Todo estado de peso positivo
>     se move em alguma escala. Reusa `nothing_above_bears_a_post`.
>     EN: inertia is not its own cause: a state fixed from always (all negative scales), or on all
>     positive scales, or on all scales, bears weight zero.

```lean
theorem inertia_is_not_its_own_cause :
    (∀ m : M, (∀ s : ℝ, s < 0 → D.theta s m = m) → D.tau m = 0) ∧
    (∀ m : M, (∀ s : ℝ, 0 < s → D.theta s m = m) → D.tau m = 0) ∧
    (∀ m : M, Inertial D m → D.tau m = 0) ∧
    (∀ m : M, 0 < D.tau m → ∃ s : ℝ, D.theta s m ≠ m) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.the_first_motion_is_the_impression` (proof elided · prova elidida)

> [KERNEL] ★★ O PRIMEIRO MOVIMENTO É A IMPRESSÃO. Trecho do operador: «o primeiro movimento é a
>     impressão do posto absoluto ocupado por 1». Para o posto, `θ_s m ≠ m` para todo `s ≠ 0`, e o
>     peso volta a valer 1 só no corte `a = 0`: o posto não repousa em escala alguma, e o único
>     ponto de peso 1 da órbita é a impressão.

```lean
theorem the_first_motion_is_the_impression {m : M} (hpost : IsPost D m) :
    (∀ s : ℝ, s ≠ 0 → D.theta s m ≠ m) ∧ (∀ a : ℝ, D.tau (D.theta a m) = 1 ↔ a = 0) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.diagFlow_coordinate_is_the_scaling` (proof elided · prova elidida)

> [KERNEL] a COORDENADA do fluxo diagonal da Grande Atratora É a escala dual: o fluxo
>     `e^{−tβ d_i}·x_i` de `diagFlow` é o `θ` do modelo concreto da Fundação na escala
>     `s = t·β·d_i`. Ponte sem hipótese nova entre a pedra do Grande Atrator e os dados da escala.

```lean
theorem diagFlow_coordinate_is_the_scaling {n : ℕ} (β : ℝ) (d : Fin n → ℝ) (t : ℝ)
    (x : Fin n → ℝ) (i : Fin n) :
    diagFlow β d t x i = oneScaling.theta (t * β * d i) (x i) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.leak_below_every_epsilon` (proof elided · prova elidida)

> [KERNEL] o vazamento `exp(−tβg)` fica abaixo de todo `ε > 0` em tempo positivo e nunca
>     chega a zero: a forma de `NoFullWitness` é a forma da poda.

```lean
theorem leak_below_every_epsilon {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) {ε : ℝ} (hε : 0 < ε) :
    ∃ t : ℝ, 0 < t ∧ Real.exp (-(t * β * g)) < ε := …
```

**theorem** `TGLExt.FalsidadeDaInercia.the_zero_is_the_consequence_of_the_pruning` (proof elided · prova elidida)

> [KERNEL] ★★★ O ZERO É A CONSEQUÊNCIA DA PODA. Trecho do operador: «o zero absoluto é
>     inalcançavel em tempo finito, ocorre que o zero absoluto não é o início de tudo, não. ele é a
>     consequencia da poda». (i) `the_fall_never_lands`: o peso de um estado com posto nunca é zero
>     em escala alguma (o zero não é um estado da órbita); (ii) `abismo`: o peso desce abaixo de
>     todo `ε > 0` (o zero é o ÍNFIMO da poda); (iii) o vazamento `exp(−tβg)` de `NoFullWitness`
>     é estritamente positivo e fica abaixo de todo `ε` em algum `t > 0`. O zero é o limite da
>     poda, consequência, não começo.
>     EN: the zero is the consequence of the pruning: never a state of the orbit, only its
>     infimum.

```lean
theorem the_zero_is_the_consequence_of_the_pruning {m : M} (hm : 0 < D.tau m) {β g : ℝ}
    (hβ : 0 < β) (hg : 0 < g) :
    (∀ s : ℝ, 0 < D.tau (D.theta s m)) ∧
    (∀ ε : ℝ, 0 < ε → ∃ s : ℝ, D.tau (D.theta s m) < ε) ∧
    (∀ t : ℝ, 0 < Real.exp (-(t * β * g))) ∧
    (∀ ε : ℝ, 0 < ε → ∃ t : ℝ, 0 < t ∧ Real.exp (-(t * β * g)) < ε) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.the_tension_is_projected_onto_the_attractor` (proof elided · prova elidida)

> [KERNEL] ★★★ A TENSÃO PROJETADA COMO EQUILÍBRIO ESTABILIZADO EM ATRATOR. Trecho do operador:
>     «o resultado da equação quando a tensão é projetada como equilibrio dinâmico estabilizado em
>     atrator». Compõe `TheGreatAttractor.um_is_the_great_attractor` (para QUALQUER observador
>     admissível `Q`, o fluxo diagonal converge para a leitura de `Q`) sem hipótese nova:
>     (i) a convergência ao atrator; (ii) a coordenada com gap `d i ≠ 0` (a tensão, nomeação) é
>     podada até ZERO no limite; (iii) mas em tempo finito é diferente de zero se `x i ≠ 0`
>     (o zero é inalcançável em tempo finito); (iv) a coordenada com `d i = 0` é o equilíbrio:
>     fixa em todo `t`. Só a composição do enunciado de `TheGreatAttractor.lean:133`; o que NÃO
>     está aqui é ligar `d` ao gerador de `θ` de um corpo físico (parte de `H_τ`).
>     EN: the tension projected as a dynamic equilibrium stabilized at the attractor.

```lean
theorem the_tension_is_projected_onto_the_attractor {n : ℕ} {β : ℝ} (hβ : 0 < β)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i)
    (Q : (Fin n → ℝ) →ₗ[ℝ] (Fin n → ℝ))
    (hfix : ∀ x, permanent β d x → Q x = x)
    (hkill : ∀ x, (∀ i, d i = 0 → x i = 0) → Q x = 0) :
    (∀ (x : Fin n → ℝ) (i : Fin n),
      Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop (nhds (Q x i))) ∧
    (∀ (x : Fin n → ℝ) (i : Fin n), d i ≠ 0 →
      Filter.Tendsto (fun t : ℝ => diagFlow β d t x i) Filter.atTop (nhds 0)) ∧
    (∀ (x : Fin n → ℝ) (i : Fin n), x i ≠ 0 → ∀ t : ℝ, diagFlow β d t x i ≠ 0) ∧
    (∀ (x : Fin n → ℝ) (i : Fin n), d i = 0 → ∀ t : ℝ, diagFlow β d t x i = x i) := …
```

**theorem** `TGLExt.FalsidadeDaInercia.falsidade_da_inercia_derivada` (proof elided · prova elidida)

> [KERNEL] ★★★★ A FALSIDADE DA INÉRCIA, DERIVADA (composição de (5)–(8)): [DERIVED] do axioma
>     ω(I) = 1 e da lei de Takesaki [KNOWN] sobre os dados da escala dual. A identificação
>     `τ` = massa de Newton / métrica de Einstein é a hipótese NOMEADA `H_τ` [OPEN], como a H3;
>     nomeá-la não é demérito. Nada nesta composição a usa.

```lean
theorem falsidade_da_inercia_derivada {m : M} (hpost : IsPost D m) {β g : ℝ}
    (hβ : 0 < β) (hg : 0 < g) {n : ℕ} {b : ℝ} (hb : 0 < b)
    (d : Fin n → ℝ) (hd : ∀ i, 0 ≤ d i)
    (Q : (Fin n → ℝ) →ₗ[ℝ] (Fin n → ℝ))
    (hfix : ∀ x, permanent b d x → Q x = x)
    (hkill : ∀ x, (∀ i, d i = 0 → x i = 0) → Q x = 0) :
    ((∀ m' : M, 0 < D.tau m' → ∀ s : ℝ, s ≠ 0 → D.theta s m' ≠ m') ∧
      (∀ a : ℝ, D.tau (D.theta a m) = 1 ↔ a = 0) ∧
      (∀ a : ℝ, a ≠ 0 → ¬ IsPost D (D.theta a m))) ∧
    ((∀ m' : M, (∀ s : ℝ, s < 0 → D.theta s m' = m') → D.tau m' = 0) ∧
      (∀ m' : M, 0 < D.tau m' → ∃ s : ℝ, D.theta s m' ≠ m') ∧
      ((∀ s : ℝ, s ≠ 0 → D.theta s m ≠ m) ∧ (∀ a : ℝ, D.tau (D.theta a m) = 1 ↔ a = 0))) ∧
    ((∀ s : ℝ, 0 < D.tau (D.theta s m)) ∧
      (∀ ε : ℝ, 0 < ε → ∃ s : ℝ, D.tau (D.theta s m) < ε) ∧
      (∀ ε : ℝ, 0 < ε → ∃ t : ℝ, 0 < t ∧ Real.exp (-(t * β * g)) < ε)) ∧
    ((∀ (x : Fin n → ℝ) (i : Fin n),
        Filter.Tendsto (fun t : ℝ => diagFlow b d t x i) Filter.atTop (nhds (Q x i))) ∧
      (∀ (x : Fin n → ℝ) (i : Fin n), d i ≠ 0 →
        Filter.Tendsto (fun t : ℝ => diagFlow b d t x i) Filter.atTop (nhds 0))) := …
```

### `TGLExt.EsperancaCondicional` · v402 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EsperancaCondicional.lean)

> # ESPERANÇA CONDICIONAL = NOME  [TGLExt — pedra candidata da v402, 26/10/2026; sandbox `k402`; NADA instalado]
> # CONDITIONAL EXPECTATION = NAME
>
> Nome PROVISÓRIO (o operador nomeia). No código vai sem acento: `EsperancaCondicional`.
>
> Ordem do operador (26/10/2026; `work\cunhagens_13out\OPERADOR_26out_e_isso_faca_a_prova_prossiga_verbatim.txt`,
> sha256 `a1c4bae4a87aa173251fef9015cb74d67d361829db4c3807a7c27ff409723a05`, sha16 `a1c4bae4a87aa173`):
> «é isso, faça a prova, prossiga.»
>
> ## A fala [INPUT] (trechos EXATOS por bytes)
>
> Arquivo `work\cunhagens_13out\OPERADOR_26out_esperanca_condicional_e_nome_verbatim.txt`,
> sha256 `5d3976cd0cc10dc8e1eeb8bdc5049dd7ac1372d0c92f18ef5eae20eb58f35b52` (sha16 `5d3976cd0cc10dc8`).
> A linha da equação: «esperança condicional=nome». A pergunta dele: «ainda não sei se fizemos a tipagem».
>
> ## A RESPOSTA À PERGUNTA (a tipagem): SIM, EM GRANDE PARTE — o que já estava no kernel
>
> Levantamento antes de construir (consultas por `grep` no sandbox `k402`, byte-igual ao kernel do Nós v401):
>
> * `TheNameOperator.nameOp p x = p x p + (1−p) x (1−p)` — o OPERADOR DO NOME (v162, 17/08/2026), com
>   `name_op_unital` (𝒩(1) = 1, «o Nome não destrói a identidade»), `name_op_idem` (𝒩∘𝒩 = 𝒩, «o que foi lido
>   não pode ser deslido») e `name_op_fix_mul` (a memória, o conjunto dos fixos, é subálgebra);
> * `PostoAdendo.A1c_nameOp_rhoStar_eq_diagExpect` (v392) — em `M₂(ℂ)` o Operador do Nome da unidade `ρ*` É a
>   esperança condicional diagonal `diagExpect` (`D_∞`); `TimeGravitonMatrix.Eg_as_nameOp` usa a mesma ponte;
> * `CondExpect` (Degrau 1) — `trExpect` (unital, idempotente, preserva o traço) e `diagExpect` (unital,
>   idempotente, D-bimodular, preserva o traço, positiva), e a RELAÇÃO DE JONES `eD_Lmul_eD`; `TGL.TransportData.ConditionalExpectationData` — a estrutura de Tomiyama;
> * `TGL.NameIndex` (v27) — «e_Nome = projecao de Jones = espelho» (grafia do kernel) e o ÍNDICE DO NOME (`ppIndex = 1/ppBest`,
>   `name_index_mul_sin_sq`); `IALDJones.iald_reads_the_expectation` — a leitura de Jones É a esperança
>   condicional; `IALD.the_name_has_rank_one`, `the_name_reads_one` — o Nome como `post a`, de posto 1.
>
> O que NÃO existia: a identificação dita COMO UMA CLÁUSULA (as propriedades do Nome lidas na esperança, na
> mesma face `M₂`, com a lei de Jones do Nome e o índice `1/b` juntos) e o liame explícito entre o reler não
> acrescenta da esperança e o `observing_adds_nothing` do observador. Esta pedra é essa composição; não
> refaz nenhum dos termos acima (consulta ao Mapa de Rotas: `esperanca condicional` devolveu só a rota do
> inventário GKLS da v384, nenhuma sobre esta identificação).
>
> ## O Nome: TRÊS FACES DE UM OBJETO FIXO, não três definições (decisão da gerência, 26/10/2026)
>
> (a) O OPERADOR: `nameOp`, a esperança condicional que LÊ (unital, idempotente, memória-subálgebra;
> `PostoAdendo.A1c`: `nameOp ρ* = diagExpect`). (b) O PROJETOR: o projetor de Jones `e_Nome`
> (`NameIndex`: «e_Nome = projecao de Jones = espelho») é a MESMA coisa vista como projetor no es …

**theorem** `TGLExt.EsperancaCondicional.the_name_of_the_unit_is_the_diagonal_expectation` (proof elided · prova elidida)

> [KERNEL] ★ O NOME DA UNIDADE É A ESPERANÇA DIAGONAL (citação de `PostoAdendo.A1c`): em `M₂(ℂ)`,
>     `𝒩_{ρ*} = diagExpect`.
>     The Name of the unit is the diagonal conditional expectation (cited).

```lean
theorem the_name_of_the_unit_is_the_diagonal_expectation (x : Matrix (Fin 2) (Fin 2) ℂ) :
    nameOp Posto.rhoStar x = diagExpect x := …
```

**theorem** `TGLExt.EsperancaCondicional.the_name_preserves_the_one` (proof elided · prova elidida)

> [KERNEL] ★★ O NOME PRESERVA O UM: `𝒩(1) = 1` para todo idempotente `p`; em `M₂(ℂ)`, `𝒩_{ρ*}(1) = 1`,
>     `diagExpect 1 = 1`, `trExpect 1 = 1`. O Um posto ω(I) = 1 atravessa.
>     The Name preserves the One.

```lean
theorem the_name_preserves_the_one :
    nameOp Posto.rhoStar (1 : Matrix (Fin 2) (Fin 2) ℂ) = 1 ∧
    diagExpect (1 : Matrix (Fin 2) (Fin 2) ℂ) = 1 ∧
    trExpect (1 : Matrix (Fin 2) (Fin 2) ℂ) = 1 := …
```

**theorem** `TGLExt.EsperancaCondicional.every_name_preserves_the_one` (proof elided · prova elidida)

> [KERNEL] ★ a mesma coisa para o Nome de QUALQUER idempotente de um anel (`name_op_unital`).

```lean
theorem every_name_preserves_the_one {R : Type} [Ring R] {p : R} (hp : p * p = p) :
    nameOp p (1 : R) = 1 := …
```

**theorem** `TGLExt.EsperancaCondicional.every_expectation_preserves_the_one` (proof elided · prova elidida)

> [KERNEL] ★ e para toda esperança condicional de dados (campo `E_unital`) e para a média de paridade.

```lean
theorem every_expectation_preserves_the_one {M Ext : Type}
    [Ring M] [StarRing M] [Algebra ℂ M] [Ring Ext] [StarRing Ext] [Algebra ℂ Ext]
    (D : ConditionalExpectationData M Ext) : D.E 1 = 1 := …
```

**theorem** `TGLExt.EsperancaCondicional.the_parity_average_preserves_the_one` (proof elided · prova elidida)

> [KERNEL] ★ a média de paridade `E_Π` (a esperança do referencial) também.

```lean
theorem the_parity_average_preserves_the_one {A : Type} [Ring A] [StarRing A] [Algebra ℂ A]
    (P : ParityData A) : P.average 1 = 1 := …
```

**def** `TGLExt.EsperancaCondicional.RereadAddsNothing`

> [DEF] RELER NÃO ACRESCENTA: o operador de leitura `R` é idempotente, `R (R x) = R x`.

```lean
def RereadAddsNothing {α : Type} (R : α → α) : Prop := ∀ x : α, R (R x) = R x
```

**theorem** `TGLExt.EsperancaCondicional.the_name_operator_adds_nothing` (proof elided · prova elidida)

> o Operador do Nome de um idempotente não acrescenta ao reler (`name_op_idem`).

```lean
theorem the_name_operator_adds_nothing {R : Type} [Ring R] {p : R} (hp : p * p = p) :
    RereadAddsNothing (nameOp p) := …
```

**theorem** `TGLExt.EsperancaCondicional.the_diagonal_expectation_adds_nothing` (proof elided · prova elidida)

> a esperança diagonal não acrescenta ao reler.

```lean
theorem the_diagonal_expectation_adds_nothing {n : Type} [DecidableEq n] :
    RereadAddsNothing (diagExpect : Matrix n n ℂ → Matrix n n ℂ) := …
```

**theorem** `TGLExt.EsperancaCondicional.the_scalar_expectation_adds_nothing` (proof elided · prova elidida)

> a esperança escalar não acrescenta ao reler.

```lean
theorem the_scalar_expectation_adds_nothing {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] :
    RereadAddsNothing (trExpect : Matrix n n ℂ → Matrix n n ℂ) := …
```

**theorem** `TGLExt.EsperancaCondicional.the_parity_average_adds_nothing` (proof elided · prova elidida)

> a média de paridade não acrescenta ao reler.

```lean
theorem the_parity_average_adds_nothing {A : Type} [Ring A] [StarRing A] [Algebra ℂ A]
    (P : ParityData A) : RereadAddsNothing P.average := …
```

**theorem** `TGLExt.EsperancaCondicional.the_observer_reading_adds_nothing` (proof elided · prova elidida)

> [KERNEL] ★ A LEITURA DO OBSERVADOR É DA MESMA FORMA: `x ↦ P₊ x` é idempotente (`P₊` é idempotente), e o
>     `observing_adds_nothing` é esta forma aplicada à família angular `𝒪_θ`.

```lean
theorem the_observer_reading_adds_nothing :
    RereadAddsNothing (fun x : Matrix (Fin 2) (Fin 2) ℂ => projPlus * x) := …
```

**theorem** `TGLExt.EsperancaCondicional.rereading_the_name_adds_nothing` (proof elided · prova elidida)

> [KERNEL] ★★ RELER O NOME NÃO ACRESCENTA (composição): as quatro esperanças/Nomes são idempotentes e o
>     `observing_adds_nothing` é a mesma forma no regime angular. Mesma FORMA; nenhuma EQUAÇÃO entre os
>     operadores (regra dos dois regimes).
>     Rereading the Name adds nothing: same shape in the face (expectation) and in the angle (observer).

```lean
theorem rereading_the_name_adds_nothing :
    RereadAddsNothing (nameOp Posto.rhoStar : Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 2) (Fin 2) ℂ) ∧
    RereadAddsNothing (diagExpect : Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 2) (Fin 2) ℂ) ∧
    RereadAddsNothing (trExpect : Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 2) (Fin 2) ℂ) ∧
    RereadAddsNothing (fun x : Matrix (Fin 2) (Fin 2) ℂ => projPlus * x) ∧
    (∀ θ : ℝ, projPlus * (projPlus * angFamily θ) = projPlus * angFamily θ) := …
```

**theorem** `TGLExt.EsperancaCondicional.the_name_memory_is_a_subalgebra` (proof elided · prova elidida)

> [KERNEL] ★ A MEMÓRIA DO NOME É SUBÁLGEBRA (`name_op_fix_mul`): o produto de fixos é fixo.

```lean
theorem the_name_memory_is_a_subalgebra {R : Type} [Ring R] {p : R} (hp : p * p = p) {x y : R}
    (hx : nameOp p x = x) (hy : nameOp p y = y) : nameOp p (x * y) = x * y := …
```

**theorem** `TGLExt.EsperancaCondicional.the_name_of_the_unit_is_bimodular` (proof elided · prova elidida)

> [KERNEL] ★ EM `M₂(ℂ)` O NOME DA UNIDADE É BIMODULAR sobre a diagonal (A1c + `diagExpect_bimod`).

```lean
theorem the_name_of_the_unit_is_bimodular (d d' : Fin 2 → ℂ) (x : Matrix (Fin 2) (Fin 2) ℂ) :
    nameOp Posto.rhoStar (diagonal d * x * diagonal d') =
      diagonal d * nameOp Posto.rhoStar x * diagonal d' := …
```

**theorem** `TGLExt.EsperancaCondicional.the_mirror_compression_is_the_expectation` (proof elided · prova elidida)

> [KERNEL] ★★ A COMPRESSÃO PELO ESPELHO É A ESPERANÇA: `e_D·L_x·e_D = L_{E_D(x)}·e_D` e a escalar
>     `e·L_x·e = (Tr x/n)·e`. O projetor de Jones (o espelho) e a esperança (o operador) são duas faces do
>     mesmo Nome: o projetor, comprimindo, age como o operador.
>     The mirror compression is the expectation (Jones relation).

```lean
theorem the_mirror_compression_is_the_expectation {n : Type} [Fintype n] [DecidableEq n]
    (x : Matrix n n ℂ) :
    eD * Lmul x * eD = Lmul (diagExpect x) * eD ∧
    eTr * Lmul x * eTr = (x.trace / (Fintype.card n : ℂ)) • eTr := …
```

**theorem** `TGLExt.EsperancaCondicional.the_mirror_compression_is_the_name` (proof elided · prova elidida)

> [KERNEL] ★★ E, EM `M₂(ℂ)`, A COMPRESSÃO PELO ESPELHO É O OPERADOR DO NOME DA UNIDADE:
>     `e_D·L_x·e_D = L_{𝒩_{ρ*}(x)}·e_D`.

```lean
theorem the_mirror_compression_is_the_name (x : Matrix (Fin 2) (Fin 2) ℂ) :
    eD * Lmul x * eD = Lmul (nameOp Posto.rhoStar x) * eD := …
```

**theorem** `TGLExt.EsperancaCondicional.the_index_of_the_name_is_one_over_beta` (proof elided · prova elidida)

> [KERNEL] ★★ O ÍNDICE DO NOME É `1/b`: com `sin θ ^ 2 = b`, `b > 0` (variável; em `θ_M`, `b = β`, em runtime),
>     e as duas hipóteses do kernel (`sin²θ` cota de Pimsner–Popa válida e ÓTIMA da esperança), o índice é `1/b`
>     e `índice · b = 1`. Nenhuma instância de `D` é construída aqui.
>     The index of the Name is `1/b`, conditional on the kernel's two hypotheses.

```lean
theorem the_index_of_the_name_is_one_over_beta {M Ext : Type}
    [Ring M] [StarRing M] [Algebra ℂ M] [Ring Ext] [StarRing Ext] [Algebra ℂ Ext]
    (D : ConditionalExpectationData M Ext) {θ b : ℝ} (hb : Real.sin θ ^ 2 = b) (hb0 : 0 < b)
    (hpp : IsPPLowerBound D (Real.sin θ ^ 2))
    (hopt : ∀ lam : ℝ, IsPPLowerBound D lam → lam ≤ Real.sin θ ^ 2) :
    ppIndex D = 1 / b ∧ ppIndex D * b = 1 := …
```

**theorem** `TGLExt.EsperancaCondicional.esperanca_condicional_e_nome` (proof elided · prova elidida)

> [KERNEL] ★★★ ESPERANÇA CONDICIONAL = NOME (composição, em `M₂(ℂ)` com a unidade `ρ*`):
>     (a) o Operador do Nome de `ρ*` é a esperança diagonal (A1c);
>     (b) preserva o Um, `𝒩(1) = 1`;
>     (c) reler não acrescenta, `𝒩∘𝒩 = 𝒩`, e a mesma forma vale para o observador (`observing_adds_nothing`);
>     (d) a memória é subálgebra (fixos fechados no produto);
>     (e) é bimodular sobre a diagonal;
>     (f) a compressão pelo espelho é o Nome, `e_D·L_x·e_D = L_{𝒩(x)}·e_D` (Jones);
>     (g) o índice é `1/b` e `índice · b = 1` (condicional às duas hipóteses do kernel).
>     [DERIVED]/[REAL] sobre as hipóteses explícitas. A equação «esperança condicional=nome» é [INPUT]/[ONTO]
>     do operador; estas são as propriedades que o kernel prova e que a sustentam. O Nome é `nameOp` (o operador
>     que lê); o projetor de Jones `e_D` é a mesma coisa vista como projetor no GNS ((f) abaixo) e o posto é o peso
>     que ela preserva ((b)): três faces de um objeto fixo, não três definições (decisão da gerência, 26/10/2026).
>     Conditional expectation = Name: composition.

```lean
theorem esperanca_condicional_e_nome {M Ext : Type}
    [Ring M] [StarRing M] [Algebra ℂ M] [Ring Ext] [StarRing Ext] [Algebra ℂ Ext]
    (D : ConditionalExpectationData M Ext) {θ b : ℝ} (hb : Real.sin θ ^ 2 = b) (hb0 : 0 < b)
    (hpp : IsPPLowerBound D (Real.sin θ ^ 2))
    (hopt : ∀ lam : ℝ, IsPPLowerBound D lam → lam ≤ Real.sin θ ^ 2) :
    (∀ x : Matrix (Fin 2) (Fin 2) ℂ, nameOp Posto.rhoStar x = diagExpect x) ∧
    nameOp Posto.rhoStar (1 : Matrix (Fin 2) (Fin 2) ℂ) = 1 ∧
    ((∀ x : Matrix (Fin 2) (Fin 2) ℂ,
        nameOp Posto.rhoStar (nameOp Posto.rhoStar x) = nameOp Posto.rhoStar x) ∧
      (∀ θ' : ℝ, projPlus * (projPlus * angFamily θ') = projPlus * angFamily θ')) ∧
    (∀ x y : Matrix (Fin 2) (Fin 2) ℂ, nameOp Posto.rhoStar x = x → nameOp Posto.rhoStar y = y →
        nameOp Posto.rhoStar (x * y) = x * y) ∧
    (∀ (d d' : Fin 2 → ℂ) (x : Matrix (Fin 2) (Fin 2) ℂ),
        nameOp Posto.rhoStar (diagonal d * x * diagonal d') =
          diagonal d * nameOp Posto.rhoStar x * diagonal d') ∧
    (∀ x : Matrix (Fin 2) (Fin 2) ℂ, eD * Lmul x * eD = Lmul (nameOp Posto.rhoStar x) * eD) ∧
    (ppIndex D = 1 / b ∧ ppIndex D * b = 1) := …
```


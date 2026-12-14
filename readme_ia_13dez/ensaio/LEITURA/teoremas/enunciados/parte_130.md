<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 130 of 138 · parte 130 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_129.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_131.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TorcaoNaOndaPlana` · v415 · 41 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TorcaoNaOndaPlana.lean)

> # A TORÇÃO NA ONDA PLANA (fiação)
>
> O QUE É. Fiação entre duas peças do kernel:
> * a torção tracial da Ponte Einstein–Cartan–Miguel (`TGLExt.TracialTorsion`: contorção
>   K^a_{bc} = δ^a_b A_c − g_{bc} A^a), e
> * a onda plana do lote 029 (`waveSolder a c`, métrica eta4 + H·w⊗w, conexão de Levi-Civita sem torção).
> Aqui o vetor da torção é posto ao longo da própria onda, A = lam • waveCovector. Calcula-se, na geometria
> em coordenadas do kernel (`coordinateRicci`, `geometricEinsteinTensor`), o Ricci, o escalar e o tensor de
> Einstein da conexão com torção: (a + c + 2·lam²) • w⊗w. Logo a onda CHATA com torção tem o tensor de
> Einstein da onda CURVA sem torção com a' + c' = 2·lam². Com a amplitude da Ponte,
> lam = thetaMiguel β / (3·ell) (a alfa = θ_M/((n−1)ℓ) de `TracialDissipativeTorsion.lean`, em n = 4),
> a soma dos perfis é 2·θ_M²/(9·ell²).
>
> O QUE ENTRA POR DEFINIÇÃO (não é provado aqui).
> * A forma da torção (tracial) e a sua amplitude θ_M/((n−1)ℓ): são a definição da Ponte.
> * A DIREÇÃO do vetor da torção (ao longo da onda) é dado de entrada [INPUT]; na onda chata é o caso de dado nulo
>   de `ADirecaoEDado`. O controle da torção temporal
>   mostra o que muda com a direção do tempo: aparece um termo proporcional a eta4.
> * A escala ell fica como entrada; `a_escala_que_resta_e_unica` diz que, dados eta > 0, o acoplamento > 0
>   e o ângulo > 0, existe exatamente uma.
> * O VALOR de `thetaMiguel β` não entra em nenhuma prova deste arquivo: só a
>   positividade (de β > 0). Quando `ell` percorre os reais positivos, `thetaMiguel β / (3·ell)` cobre TODAS
>   as amplitudes positivas; logo T6 é T5 com `lam` substituído, e T8 é a inversão elementar de `ell` (com
>   `eta` e o acoplamento livres). Nada aqui liga `ell` a β.
> * O vetor A é NULO e não tem norma invariante. Reescalar `waveCovector` por `s` (um boost ao longo da
>   onda) leva `lam` a `lam/s`, o acoplamento a `acoplamento/s²` e `ell` a `s·ell`; só a relação entre eles
>   é invariante. `lam` e `ell` só têm sentido na normalização fixa `waveCovector = (1,0,0,1)` da carta (a
>   componente temporal do covetor é 1). A amplitude θ_M/((n−1)ℓ) do kernel é escrita para um vetor UNITÁRIO
>   temporal (A = alfa·n); para a direção nula não há análogo invariante.
>
> O QUE NÃO É.
> * Não iguala as curvaturas completas: a igualdade é entre tensores de Einstein (e de Ricci).
> * Em T5 só a soma `a' + c'` é comparada: a diferença `a' − c'` (o cisalhamento) não é vista, e as
>   métricas diferem (`eta4` contra `eta4 + H·w⊗w`).
> * Não é a lei de área com torção: o teorema de área do kernel usa a conexão de Levi-Civita.
> * Não impõe equação de campo à torção: A é dado de fundo, sem fonte de spin. O Einstein daqui é
>   Ric − (R/2)·g com o Ricci da conexão com torção; não é a equação de Einstein–Cartan.
> * T7 tem o balanço como HIPÓTESE: só reescreve T4b com `wave_matter_formula`; não decide `a`, `c`,
>   `lam` nem `ell`. Não aparece termo cosmológico porque Einstein e fonte são múltiplos de w⊗w e a métrica
>   não é (comentário, não teorema deste arquivo).
> * N …

**theorem** `TGLExt.TorcaoNaOndaPlana.eta4_simetrica` (proof elided · prova elidida)

> A métrica de Minkowski do kernel é simétrica (auxiliar).

```lean
theorem eta4_simetrica (i j : Fin 4) : eta4 i j = eta4 j i := …
```

**def** `TGLExt.TorcaoNaOndaPlana.conexaoDaOndaComTorcao`

> D1. A conexão da onda plana com torção: `Gamma x i r j` é Γ^r_{ij} (i é a direção da
>     derivada). É a de Levi-Civita da onda (`waveConnection`) mais a contorção tracial
>     `δ^r_i A_j − g_{ij} A^r` com `A = lam • waveCovector`, escrita em forma polinomial explícita
>     (`g_{ij} = eta4 i j + H·w_i·w_j`, `A^r = lam · waveRaised r`).

```lean
def conexaoDaOndaComTorcao (a c lam : ℝ) : ConnectionField4 :=
  fun x i r j => waveConnection a c x i r j +
    lam * (TGLExt.TracialTorsion.kd r i * waveCovector j -
      (eta4 i j + waveProfile a c x * waveCovector i * waveCovector j) * waveRaised r)
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_levantamento_do_vetor_da_onda` (proof elided · prova elidida)

> O vetor da torção levantado pela métrica inversa da onda é `lam · waveRaised` (constante em x).

```lean
theorem o_levantamento_do_vetor_da_onda (a c lam : ℝ) (x : Coordinate4) (r : Fin 4) :
    TGLExt.TracialTorsion.raise
      (fun p q => inverseFrameMetricField (waveInverseSolder a c) x p q)
      (fun d => lam * waveCovector d) r = lam * waveRaised r := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_conexao_com_torcao_e_levi_civita_mais_a_contorcao_do_kernel` (proof elided · prova elidida)

> T0. A conexão com torção é, ponto a ponto, a de Levi-Civita do kernel mais a contorção
>     `Kmix` do kernel (`TGLExt.TracialTorsion`), aplicada às métricas do kernel e a `A = lam • waveCovector`.
>     Isto impede o homônimo: a parcela somada É a contorção do kernel.

```lean
theorem a_conexao_com_torcao_e_levi_civita_mais_a_contorcao_do_kernel (a c lam : ℝ) (x : Coordinate4)
    (i r j : Fin 4) :
    conexaoDaOndaComTorcao a c lam x i r j =
      frameLeviCivita (waveSolder a c) (waveInverseSolder a c) x i r j +
        TGLExt.TracialTorsion.Kmix (fun p q => frameMetricField (waveSolder a c) x p q)
          (fun p q => inverseFrameMetricField (waveInverseSolder a c) x p q)
          (fun d => lam * waveCovector d) r i j := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_torcao_da_onda_e_a_tracial` (proof elided · prova elidida)

> T1. A torção da conexão da onda é a torção tracial do kernel:
>     `Γ^r_{ij} − Γ^r_{ji} = T^r_{ij}` com `A = lam • waveCovector`.

```lean
theorem a_torcao_da_onda_e_a_tracial (a c lam : ℝ) (x : Coordinate4) (i r j : Fin 4) :
    conexaoDaOndaComTorcao a c lam x i r j - conexaoDaOndaComTorcao a c lam x j r i =
      TGLExt.TracialTorsion.torsion (fun d => lam * waveCovector d) r i j := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_torcao_da_onda_nao_e_nula` (proof elided · prova elidida)

> Controle de não-vacuidade: com `lam ≠ 0` a torção não é nula (a conexão de Levi-Civita da onda é sem
>     torção: `wave_connection_torsion_free`).

```lean
theorem a_torcao_da_onda_nao_e_nula (a c lam : ℝ) (hlam : lam ≠ 0) (x : Coordinate4) :
    conexaoDaOndaComTorcao a c lam x 0 0 3 - conexaoDaOndaComTorcao a c lam x 3 0 0 ≠ 0 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_vetor_da_torcao_na_onda_e_nulo` (proof elided · prova elidida)

> T2a. O vetor da torção posto ao longo da onda é NULO para a métrica inversa da onda:
>     `A_a A^a = 0`.

```lean
theorem o_vetor_da_torcao_na_onda_e_nulo (a c lam : ℝ) (x : Coordinate4) :
    TGLExt.TracialTorsion.normSq
      (fun p q => inverseFrameMetricField (waveInverseSolder a c) x p q)
      (fun d => lam * waveCovector d) = 0 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_vetor_da_torcao_e_covariantemente_constante` (proof elided · prova elidida)

> T2b. O covetor da onda é paralelo para a conexão de Levi-Civita da onda:
>     `Γ^e_{ij} w_e = 0`; logo `∇_i A_j = ∂_i A_j − Γ^e_{ij} A_e = 0` para `A = lam • waveCovector`.

```lean
theorem o_vetor_da_torcao_e_covariantemente_constante (a c : ℝ) (x : Coordinate4) (i j : Fin 4) :
    ∑ e, waveConnection a c x i e j * waveCovector e = 0 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.coordinatePartial_soma` (proof elided · prova elidida)

> Derivada parcial da soma (auxiliar).

```lean
theorem coordinatePartial_soma (f g : Coordinate4 → ℝ) (x : Coordinate4) (i : Fin 4)
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) :
    coordinatePartial (fun y => f y + g y) x i = coordinatePartial f x i + coordinatePartial g x i := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.coordinatePartial_afim` (proof elided · prova elidida)

> Derivada parcial de `u + v · f` (auxiliar).

```lean
theorem coordinatePartial_afim (u v : ℝ) (f : Coordinate4 → ℝ) (x : Coordinate4) (i : Fin 4)
    (hf : DifferentiableAt ℝ f x) :
    coordinatePartial (fun y => u + v * f y) x i = v * coordinatePartial f x i := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_jato_da_conexao_com_torcao` (proof elided · prova elidida)

> O primeiro jato da conexão com torção: o de `waveConnection` (linear em x,
>     `wave_connection_jet`) menos `lam · ∂_k H · w_i w_j w^r`, que vem da parte da contorção que depende
>     de x (a métrica `g_{ij} = eta4 i j + H w_i w_j`).

```lean
theorem o_jato_da_conexao_com_torcao (a c lam : ℝ) (x : Coordinate4) (k i r j : Fin 4) :
    connectionFirstJet (conexaoDaOndaComTorcao a c lam) x k i r j =
      waveConnection a c (Pi.single k 1) i r j -
        lam * coordinatePartial (waveProfile a c) x k *
          (waveCovector i * waveCovector j * waveRaised r) := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_ricci_da_onda_com_torcao` (proof elided · prova elidida)

> T3 ★. O Ricci da onda com torção ao longo da onda: `(a + c + 2·lam²) • w⊗w`. A parcela
>     `2·lam²` é a de `(n − 2)·A_b A_d` com `n = 4` na forma fechada da torção tracial do kernel
>     (`TGLExt.TracialTorsion.ricci_closed_form`); aqui ela sai do cálculo direto em `coordinateRicci`, e
>     T11 (mais abaixo) confere que a forma fechada do kernel dá o mesmo número.

```lean
theorem o_ricci_da_onda_com_torcao (a c lam : ℝ) (x : Coordinate4) :
    coordinateRicci (conexaoDaOndaComTorcao a c lam) x =
      (a + c + 2 * lam ^ 2) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_ricci_da_onda_chata_com_torcao` (proof elided · prova elidida)

> T3, caso chato (a = c = 0). O núcleo: o Ricci da torção ao longo da onda numa métrica
>     plana é `(2·lam²) • w⊗w`.

```lean
theorem o_ricci_da_onda_chata_com_torcao (lam : ℝ) (x : Coordinate4) :
    coordinateRicci (conexaoDaOndaComTorcao 0 0 lam) x =
      (2 * lam ^ 2) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_onda_chata_e_plana` (proof elided · prova elidida)

> A onda com `a = c = 0` é PLANA nas definições do kernel: a métrica é `eta4` em todo
>     ponto e a conexão de Levi-Civita é nula. É o que dá sentido a "onda chata" neste arquivo.

```lean
theorem a_onda_chata_e_plana (x : Coordinate4) :
    frameMetricField (waveSolder 0 0) x = eta4 ∧ ∀ i r j, waveConnection 0 0 x i r j = 0 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_escalar_da_onda_com_torcao` (proof elided · prova elidida)

> T4a. O escalar de curvatura da onda com torção é nulo.

```lean
theorem o_escalar_da_onda_com_torcao (a c lam : ℝ) (x : Coordinate4) :
    coordinateScalarCurvature (inverseFrameMetricField (waveInverseSolder a c))
      (conexaoDaOndaComTorcao a c lam) x = 0 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_einstein_da_onda_com_torcao` (proof elided · prova elidida)

> T4b. O tensor de Einstein da onda com torção: igual ao Ricci, `(a + c + 2·lam²) • w⊗w`.

```lean
theorem o_einstein_da_onda_com_torcao (a c lam : ℝ) (x : Coordinate4) :
    geometricEinsteinTensor (frameMetricField (waveSolder a c))
      (inverseFrameMetricField (waveInverseSolder a c)) (conexaoDaOndaComTorcao a c lam) x =
      (a + c + 2 * lam ^ 2) • Matrix.vecMulVec waveCovector waveCovector := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_matriz_da_onda_nao_e_nula` (proof elided · prova elidida)

> Auxiliar: `w⊗w` não é nula (entrada (0,0) = 1).

```lean
theorem a_matriz_da_onda_nao_e_nula : (Matrix.vecMulVec waveCovector waveCovector : Tensor4) ≠ 0 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_onda_plana_com_torcao_e_a_onda_plana_curva` (proof elided · prova elidida)

> T5 ★★. O Einstein da onda com torção (em x) é o Einstein de Levi-Civita de uma onda
>     curva sem torção (em x', perfil `a' c'`) se, e só se, `a' + c' = a + c + 2·lam²`.
>     Todo o conteúdo está em T4b: T5 só compara dois múltiplos da mesma matriz não nula. Só a soma
>     `a' + c'` é comparada; `a' − c'` não é vista; não é igualdade de métrica nem de curvatura completa.

```lean
theorem a_onda_plana_com_torcao_e_a_onda_plana_curva (a c lam a' c' : ℝ) (x x' : Coordinate4) :
    geometricEinsteinTensor (frameMetricField (waveSolder a c))
      (inverseFrameMetricField (waveInverseSolder a c)) (conexaoDaOndaComTorcao a c lam) x =
      frameEinsteinTensor (waveSolder a' c') (waveInverseSolder a' c') x' ↔
        a' + c' = a + c + 2 * lam ^ 2 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_onda_chata_com_torcao_e_a_onda_curva_sem_torcao` (proof elided · prova elidida)

> T5, corolário. A onda CHATA com torção tem o Einstein da onda CURVA sem torção com
>     `a' + c' = 2·lam²`.

```lean
theorem a_onda_chata_com_torcao_e_a_onda_curva_sem_torcao (lam a' c' : ℝ) (x x' : Coordinate4) :
    geometricEinsteinTensor (frameMetricField (waveSolder 0 0))
      (inverseFrameMetricField (waveInverseSolder 0 0)) (conexaoDaOndaComTorcao 0 0 lam) x =
      frameEinsteinTensor (waveSolder a' c') (waveInverseSolder a' c') x' ↔
        a' + c' = 2 * lam ^ 2 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_einstein_da_onda_chata_com_torcao_nao_e_nulo` (proof elided · prova elidida)

> Não-vacuidade no TENSOR: com `lam ≠ 0` o Einstein da onda chata com torção não é
>     nulo (é `(2·lam²) • w⊗w` e `w⊗w ≠ 0`).

```lean
theorem o_einstein_da_onda_chata_com_torcao_nao_e_nulo (lam : ℝ) (hlam : lam ≠ 0) (x : Coordinate4) :
    geometricEinsteinTensor (frameMetricField (waveSolder 0 0))
      (inverseFrameMetricField (waveInverseSolder 0 0)) (conexaoDaOndaComTorcao 0 0 lam) x ≠ 0 := …
```

**def** `TGLExt.TorcaoNaOndaPlana.amplitudeDaTorcao`

> A amplitude da torção da Ponte em dimensão 4: `alfa = θ_M / ((n − 1)·ℓ)` com `n = 4`
>     (cabeçalho de `TracialDissipativeTorsion.lean`), `θ_M = thetaMiguel β`. Entra por DEFINIÇÃO; a escala
>     `ell` é entrada. No kernel essa amplitude é escrita para um vetor unitário temporal; ao longo da
>     direção nula ela só tem sentido na normalização fixa de `waveCovector` (ver o cabeçalho).

```lean
def amplitudeDaTorcao (β ell : ℝ) : ℝ := thetaMiguel β / (3 * ell)
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_onda_plana_curva_e_o_angulo_de_miguel` (proof elided · prova elidida)

> T6. Com `lam = amplitudeDaTorcao β ell`, o Einstein da onda chata com torção é
>     `(2·θ_M²/(9·ell²)) • w⊗w` e iguala o da onda curva sem torção se, e só se, `a' + c'` é esse número.
>     (Vale também para `ell = 0`, caso degenerado em que os dois lados são zero em ℝ; o caso de interesse
>     é `ell ≠ 0`.) O VALOR de `thetaMiguel β` não é usado na prova: T6 é T5 com `lam` substituído.

```lean
theorem a_onda_plana_curva_e_o_angulo_de_miguel (β ell : ℝ) (a' c' : ℝ) (x x' : Coordinate4) :
    geometricEinsteinTensor (frameMetricField (waveSolder 0 0))
      (inverseFrameMetricField (waveInverseSolder 0 0))
      (conexaoDaOndaComTorcao 0 0 (amplitudeDaTorcao β ell)) x =
        (2 * thetaMiguel β ^ 2 / (9 * ell ^ 2)) • Matrix.vecMulVec waveCovector waveCovector ∧
    (geometricEinsteinTensor (frameMetricField (waveSolder 0 0))
      (inverseFrameMetricField (waveInverseSolder 0 0))
      (conexaoDaOndaComTorcao 0 0 (amplitudeDaTorcao β ell)) x =
        frameEinsteinTensor (waveSolder a' c') (waveInverseSolder a' c') x' ↔
          a' + c' = 2 * thetaMiguel β ^ 2 / (9 * ell ^ 2)) := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_curvatura_do_angulo_de_miguel_nao_e_nula` (proof elided · prova elidida)

> T6, não-vacuidade DO NÚMERO. Para `β > 0` e `ell ≠ 0` o número `2·θ_M²/(9·ell²)` não é
>     nulo. Para o tensor, ver `o_einstein_da_onda_chata_com_torcao_nao_e_nulo`.

```lean
theorem a_curvatura_do_angulo_de_miguel_nao_e_nula (β ell : ℝ) (hβ : 0 < β) (hell : ell ≠ 0) :
    2 * thetaMiguel β ^ 2 / (9 * ell ^ 2) ≠ 0 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_equacao_de_campo_na_onda_com_torcao` (proof elided · prova elidida)

> T7. Dado `eta ≠ 0` e o balanço `eta · (a + c + 2·lam²) = 2π · acoplamento`, o Einstein da
>     onda com torção é `(2π/eta)` vezes o tensor de matéria do covetor da onda
>     (`frameCovectorStress … waveCovectorField acoplamento`). O balanço é HIPÓTESE: T7 é T4b reescrito
>     com `wave_matter_formula`; não decide `a`, `c`, `lam` nem `ell`.

```lean
theorem a_equacao_de_campo_na_onda_com_torcao (a c lam eta acoplamento : ℝ) (x : Coordinate4)
    (heta : eta ≠ 0) (hbal : eta * (a + c + 2 * lam ^ 2) = 2 * Real.pi * acoplamento) :
    geometricEinsteinTensor (frameMetricField (waveSolder a c))
      (inverseFrameMetricField (waveInverseSolder a c)) (conexaoDaOndaComTorcao a c lam) x =
      (2 * Real.pi / eta) •
        frameCovectorStress (waveSolder a c) (waveInverseSolder a c) waveCovectorField
          acoplamento x := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_equacao_de_campo_na_onda_com_torcao_reciproca` (proof elided · prova elidida)

> T7, recíproca: se o Einstein da onda com torção é `(2π/eta)` vezes a matéria, vale o
>     balanço.

```lean
theorem a_equacao_de_campo_na_onda_com_torcao_reciproca (a c lam eta acoplamento : ℝ) (x : Coordinate4)
    (heta : eta ≠ 0)
    (h : geometricEinsteinTensor (frameMetricField (waveSolder a c))
      (inverseFrameMetricField (waveInverseSolder a c)) (conexaoDaOndaComTorcao a c lam) x =
      (2 * Real.pi / eta) •
        frameCovectorStress (waveSolder a c) (waveInverseSolder a c) waveCovectorField
          acoplamento x) :
    eta * (a + c + 2 * lam ^ 2) = 2 * Real.pi * acoplamento := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_escala_que_resta_e_unica` (proof elided · prova elidida)

> T8. Dados `eta > 0`, `acoplamento > 0` e o ângulo `theta > 0`, existe exatamente uma escala
>     `ell > 0` com `eta · 2·(theta/(3·ell))² = 2π · acoplamento` (o balanço de T7 com `a = c = 0` e a
>     amplitude da Ponte). A escala não é derivada aqui: é a que o balanço pede. É a inversão elementar
>     de `ell`; `eta` e o acoplamento são livres e nada liga `ell` a β; `ell` só tem sentido na normalização
>     fixa de `waveCovector` (ver o cabeçalho).

```lean
theorem a_escala_que_resta_e_unica (eta acoplamento theta : ℝ) (heta : 0 < eta)
    (hac : 0 < acoplamento) (hθ : 0 < theta) :
    ∃! ell : ℝ, 0 < ell ∧ eta * (2 * (theta / (3 * ell)) ^ 2) = 2 * Real.pi * acoplamento := …
```

**def** `TGLExt.TorcaoNaOndaPlana.nTemporal`

> O covetor temporal `n = (1, 0, 0, 0)` (controle).

```lean
def nTemporal : Coordinate4 := ![1, 0, 0, 0]
```

**def** `TGLExt.TorcaoNaOndaPlana.conexaoChataComTorcaoTemporal`

> T9. A conexão plana com a torção tracial ao longo do tempo: `Γ^r_{ij} = alfa·(δ^r_i n_j −
>     eta4 i j · n^r)`, com `n^r = nTemporal r` (aqui `eta4 · n = n`).

```lean
def conexaoChataComTorcaoTemporal (alfa : ℝ) : ConnectionField4 :=
  fun _ i r j => alfa * (TGLExt.TracialTorsion.kd r i * nTemporal j - eta4 i j * nTemporal r)
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_jato_da_conexao_temporal` (proof elided · prova elidida)

> Uma conexão constante tem jato nulo (controle).

```lean
theorem o_jato_da_conexao_temporal (alfa : ℝ) (x : Coordinate4) (k i : Fin 4) :
    connectionFirstJet (conexaoChataComTorcaoTemporal alfa) x k i = 0 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_ricci_da_torcao_temporal` (proof elided · prova elidida)

> T9. O Ricci da torção temporal: `2·alfa²·(n⊗n − eta4)`.

```lean
theorem o_ricci_da_torcao_temporal (alfa : ℝ) (x : Coordinate4) :
    coordinateRicci (conexaoChataComTorcaoTemporal alfa) x =
      (2 * alfa ^ 2) • (Matrix.vecMulVec nTemporal nTemporal - eta4) := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_escalar_da_torcao_temporal` (proof elided · prova elidida)

> T9. O escalar da torção temporal: `−6·alfa²`.

```lean
theorem o_escalar_da_torcao_temporal (alfa : ℝ) (x : Coordinate4) :
    coordinateScalarCurvature (fun _ => eta4) (conexaoChataComTorcaoTemporal alfa) x =
      -6 * alfa ^ 2 := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_einstein_da_torcao_temporal` (proof elided · prova elidida)

> T9 (controle). O Einstein da torção temporal em métrica plana: `2·alfa²·n⊗n + alfa²·eta4`.
>     Escrito como `Einstein + (−alfa²)·eta4 = 2·alfa²·n⊗n`: com a torção ao longo do TEMPO aparece o termo
>     proporcional a `eta4` (o que, ao longo da onda nula, não aparece: T4).

```lean
theorem o_einstein_da_torcao_temporal (alfa : ℝ) (x : Coordinate4) :
    geometricEinsteinTensor (fun _ => eta4) (fun _ => eta4) (conexaoChataComTorcaoTemporal alfa) x +
        (-alfa ^ 2) • eta4 = (2 * alfa ^ 2) • Matrix.vecMulVec nTemporal nTemporal := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.ricciOf_e_coordinateRicci` (proof elided · prova elidida)

> T10. A contração `ricciOf` da álgebra da torção (`TGLExt.TracialTorsion`) é o
>     `coordinateRicci` da geometria em coordenadas do kernel, para toda conexão `Gamma` (com
>     `Gam a c e := Gamma p c a e` e `dGam w a c e := connectionFirstJet Gamma p w c a e`).

```lean
theorem ricciOf_e_coordinateRicci (Gamma : ConnectionField4) (p : Coordinate4) (b d : Fin 4) :
    TGLExt.TracialTorsion.ricciOf (ι := Fin 4) (fun a c e => Gamma p c a e)
      (fun w a c e => connectionFirstJet Gamma p w c a e) b d = coordinateRicci Gamma p b d := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_metrica_da_onda_e_simetrica` (proof elided · prova elidida)

> A métrica da onda é simétrica (auxiliar).

```lean
theorem a_metrica_da_onda_e_simetrica (a c : ℝ) (x : Coordinate4) (i j : Fin 4) :
    frameMetricField (waveSolder a c) x i j = frameMetricField (waveSolder a c) x j i := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_metrica_da_onda_e_a_sua_inversa` (proof elided · prova elidida)

> A métrica da onda e a sua inversa, componente a componente (auxiliar).

```lean
theorem a_metrica_da_onda_e_a_sua_inversa (a c : ℝ) (x : Coordinate4) (i j : Fin 4) :
    (∑ k, frameMetricField (waveSolder a c) x i k *
        inverseFrameMetricField (waveInverseSolder a c) x k j = TGLExt.TracialTorsion.kd i j) ∧
    (∑ k, inverseFrameMetricField (waveInverseSolder a c) x i k *
        frameMetricField (waveSolder a c) x k j = TGLExt.TracialTorsion.kd i j) := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_metrica_da_onda_e_compativel` (proof elided · prova elidida)

> A conexão de Levi-Civita da onda é compatível com a métrica, em forma de componentes: vem do kernel
>     (`levi_civita_field_metric_compatible`), não de uma conta nova.

```lean
theorem a_metrica_da_onda_e_compativel (a c : ℝ) (x : Coordinate4) (i d b : Fin 4) :
    tensorFieldJet (frameMetricField (waveSolder a c)) x i d b =
      ∑ e, (waveConnection a c x i e d * frameMetricField (waveSolder a c) x e b +
            waveConnection a c x i e b * frameMetricField (waveSolder a c) x d e) := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_derivada_do_perfil_e_o_dobro_do_transverso` (proof elided · prova elidida)

> `∂_k H = 2·T_k`, com `T = waveTransverse` (auxiliar).

```lean
theorem a_derivada_do_perfil_e_o_dobro_do_transverso (a c : ℝ) (x : Coordinate4) (k : Fin 4) :
    coordinatePartial (waveProfile a c) x k = 2 * waveTransverse a c x k := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_soma_da_derivada_da_inversa` (proof elided · prova elidida)

> Troca de somas (auxiliar; é o passo `K1` de `TGLExt.TracialTorsion.covK_Kmix`).

```lean
theorem a_soma_da_derivada_da_inversa (gi dg : Fin 4 → Fin 4 → ℝ) (dgs : Fin 4 → Fin 4 → ℝ)
    (A : Fin 4 → ℝ) (a' : Fin 4)
    (hdgi : ∀ e, dgs a' e = -∑ f, ∑ h, gi a' f * dg f h * gi h e) :
    ∑ e, dgs a' e * A e =
      -∑ f, ∑ h, gi a' f * dg f h * TGLExt.TracialTorsion.raise gi A h := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.o_ricci_da_onda_com_torcao_pela_forma_fechada_do_kernel` (proof elided · prova elidida)

> T11, verificação cruzada. O Ricci da onda com torção sai também da FORMA FECHADA do kernel
>     (`TGLExt.TracialTorsion.ricci_of_tracial_connection`, em `n = 4`): Levi-Civita mais `(n − 2)·A_b A_d`,
>     porque nesta onda `∇A = 0` (T2b), `∇·A = 0` e `A² = 0` (T2a). Os dois caminhos (o cálculo direto de T3
>     e a forma fechada) dão o mesmo número.

```lean
theorem o_ricci_da_onda_com_torcao_pela_forma_fechada_do_kernel (a c lam : ℝ) (x : Coordinate4)
    (b d : Fin 4) :
    coordinateRicci (conexaoDaOndaComTorcao a c lam) x b d =
      coordinateRicci (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x b d +
        ((Fintype.card (Fin 4) : ℝ) - 2) * ((lam * waveCovector b) * (lam * waveCovector d)) := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.a_forma_fechada_da_onda_com_torcao_em_n4` (proof elided · prova elidida)

> T11, em `n = 4`: o mesmo resultado com o número escrito, `(n − 2) = 2`.

```lean
theorem a_forma_fechada_da_onda_com_torcao_em_n4 (a c lam : ℝ) (x : Coordinate4) (b d : Fin 4) :
    coordinateRicci (conexaoDaOndaComTorcao a c lam) x b d =
      coordinateRicci (frameLeviCivita (waveSolder a c) (waveInverseSolder a c)) x b d +
        2 * ((lam * waveCovector b) * (lam * waveCovector d)) := …
```

**theorem** `TGLExt.TorcaoNaOndaPlana.os_dois_caminhos_dao_o_mesmo_ricci` (proof elided · prova elidida)

> Os dois caminhos juntos: T11 (a forma fechada do kernel) mais `wave_ricci` (o Ricci de
>     Levi-Civita da onda) dão, entrada a entrada, o Ricci de T3, sem usar T3.

```lean
theorem os_dois_caminhos_dao_o_mesmo_ricci (a c lam : ℝ) (x : Coordinate4) (b d : Fin 4) :
    coordinateRicci (conexaoDaOndaComTorcao a c lam) x b d =
      (a + c + 2 * lam ^ 2) * (waveCovector b * waveCovector d) := …
```

### `TGLExt.ACompletudeDaPoda` · v416 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ACompletudeDaPoda.lean)

> # A completude da poda definitiva
>
> Com a fórmula satisfatível, o processo com a poda definitiva nunca chega ao terminal sem resposta: o silêncio é sempre falta de combustível, e o estado do fundo conserva a testemunha. Não dá a cota do combustível.

**def** `TGLExt.ACompletudeDaPoda.phiCicloDaPoda`

> [DEF] A testemunha do ciclo: uma fórmula insatisfatível em que o laço sem a poda definitiva repete o estado — o nó esgotado reabre e a mesma subárvore morta é revisitada.

```lean
def phiCicloDaPoda : CNF 4 :=
  [ [⟨⟨0, by decide⟩, false⟩, ⟨⟨1, by decide⟩, true⟩],
    [⟨⟨0, by decide⟩, true⟩, ⟨⟨3, by decide⟩, true⟩],
    [⟨⟨0, by decide⟩, true⟩, ⟨⟨1, by decide⟩, true⟩, ⟨⟨3, by decide⟩, false⟩],
    [⟨⟨0, by decide⟩, true⟩, ⟨⟨1, by decide⟩, false⟩, ⟨⟨2, by decide⟩, false⟩, ⟨⟨3, by decide⟩, true⟩],
    [⟨⟨0, by decide⟩, true⟩, ⟨⟨1, by decide⟩, false⟩],
    [⟨⟨0, by decide⟩, false⟩, ⟨⟨1, by decide⟩, false⟩],
    [⟨⟨0, by decide⟩, false⟩, ⟨⟨1, by decide⟩, false⟩] ]
```

**def** `TGLExt.ACompletudeDaPoda.conteudoDePoda`

> [DEF] O conteúdo do espectro na variável (o ponto da doutrina é o conteúdo, não a ordem).

```lean
def conteudoDePoda {n : ℕ} (S : Espectro2 n) (j : Fin n) : Option (ZMod 2) :=
  (S.find? (fun e => e.1 j)).map Prod.snd
```

**def** `TGLExt.ACompletudeDaPoda.mesmoPontoPoda`

> [DEF] O mesmo ponto da poda: os dois espectros fixam o mesmo conteúdo.

```lean
def mesmoPontoPoda {n : ℕ} (S₁ S₂ : Espectro2 n) : Bool :=
  (List.finRange n).all (fun j => decide (conteudoDePoda S₁ j = conteudoDePoda S₂ j))
```

**def** `TGLExt.ACompletudeDaPoda.mesmasPortasPoda`

> [DEF] A mesma lista de portas.

```lean
def mesmasPortasPoda {n : ℕ} : List (Literal n) → List (Literal n) → Bool
  | [], [] => true
  | a :: as, b :: bs => mesmaLiteral a b && mesmasPortasPoda as bs
  | _, _ => false
```

**def** `TGLExt.ACompletudeDaPoda.mesmaPilhaPoda`

> [DEF] A mesma pilha (por conteúdo e portas).

```lean
def mesmaPilhaPoda {n : ℕ} : List (Espectro2 n × List (Literal n)) →
    List (Espectro2 n × List (Literal n)) → Bool
  | [], [] => true
  | (S₁, D₁) :: p₁, (S₂, D₂) :: p₂ => mesmoPontoPoda S₁ S₂ && mesmasPortasPoda D₁ D₂ && mesmaPilhaPoda p₁ p₂
  | _, _ => false
```

**def** `TGLExt.ACompletudeDaPoda.mesmoEstadoPoda`

> [DEF] O mesmo estado do laço: o espectro corrente e a pilha.

```lean
def mesmoEstadoPoda {n : ℕ}
    (e₁ e₂ : Espectro2 n × List (Espectro2 n × List (Literal n))) : Bool :=
  mesmoPontoPoda e₁.1 e₂.1 && mesmaPilhaPoda e₁.2 e₂.2
```

**def** `TGLExt.ACompletudeDaPoda.lacoVelhoComDeteccao`

> [DEF] O laço VELHO com detecção: devolve `true` se o estado (espectro, pilha) se repete — o ciclo.

```lean
def lacoVelhoComDeteccao {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) →
      List (Espectro2 n × List (Espectro2 n × List (Literal n))) → Bool
  | 0, _, _, _, _ => false
  | fuel + 1, S, x, pilha, vistos =>
    if vistos.any (fun e => mesmoEstadoPoda e (S, pilha)) then true
    else
      let vistos' := …
```

**def** `TGLExt.ACompletudeDaPoda.detectaCicloPoda`

> [DEF] O detector do ciclo do processo velho.

```lean
def detectaCicloPoda {n : ℕ} (φ : CNF n) (fuel : ℕ) : Bool :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoVelhoComDeteccao φ fuel S₀ (ressurreicaoConstrutiva S₀) [] []
```

**theorem** `TGLExt.ACompletudeDaPoda.a_medida_o_ciclo_e_real` (proof elided · prova elidida)

> ★★ **A MEDIDA DA DOENÇA**: o laço velho CICLA na testemunha — o estado se repete dentro de doze passos: o nó esgotado reabre, e o silêncio honesto nunca chega (a fome se disfarça de ausência
> da luz).

```lean
theorem a_medida_o_ciclo_e_real : detectaCicloPoda phiCicloDaPoda 12 = true := …
```

**def** `TGLExt.ACompletudeDaPoda.revisar`

> [DEF] **A REVISÃO DEFINITIVA**: caminha a pilha saltando as entradas esgotadas (a poda consumada — o
> nó podado nunca reabre) até a primeira entrada com portas; devolve o espectro, a melhor porta e a pilha
> com a porta consumida. Nenhuma porta em toda a pilha: `none`, o silêncio honesto.

```lean
def revisar {n : ℕ} (φ : CNF n) : List (Espectro2 n × List (Literal n)) →
    Option (Espectro2 n × Literal n × List (Espectro2 n × List (Literal n)))
  | [] => none
  | (S', []) :: pilha' => revisar φ pilha'
  | (S', r₀ :: restantes) :: pilha' =>
    match oMelhorDe φ S' (r₀ :: restantes) with
    | some r => some (S', r, (S', (r₀ :: restantes).filter (fun q => !mesmaLiteral q r)) :: pilha')
    | none => revisar φ pilha'
```

**def** `TGLExt.ACompletudeDaPoda.lacoComPodaDefinitiva`

> [DEF] **O LAÇO COM A PODA DEFINITIVA**: a morte registra a melhor porta limpa e empilha o ponto de
> escolha; o detector do retorno-silêncio dispara a revisão definitiva (o morto fica morto); a pilha toda
> morta é o silêncio honesto.

```lean
def lacoComPodaDefinitiva {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) →
      (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x, _ => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x, pilha =>
    let w := …
```

**def** `TGLExt.ACompletudeDaPoda.processoComPodaDefinitivo`

> [DEF] O processo com a poda definitiva: o campo fala o fecho; o laço corre da pilha vazia.

```lean
def processoComPodaDefinitivo {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComPodaDefinitiva φ fuel S₀ (ressurreicaoConstrutiva S₀) []
```

**theorem** `TGLExt.ACompletudeDaPoda.revisar_some` (proof elided · prova elidida)

> ★ **A ANATOMIA DA REVISÃO**: achar é achar a primeira entrada viva, consumindo-lhe uma porta —
> antes dela, só entradas mortas (que ficam mortas).

```lean
theorem revisar_some {n : ℕ} (φ : CNF n) :
    ∀ (pilha : List (Espectro2 n × List (Literal n))) (S' : Espectro2 n) (r : Literal n)
      (pilha' : List (Espectro2 n × List (Literal n))),
      revisar φ pilha = some (S', r, pilha') →
      ∃ (antes depois : List (Espectro2 n × List (Literal n))) (restantes : List (Literal n)),
        pilha = antes ++ (S', restantes) :: depois ∧
        (∀ e ∈ antes, e.2 = []) ∧
        r ∈ restantes ∧
        pilha' = (S', restantes.filter (fun q => !mesmaLiteral q r)) :: depois := …
```

**theorem** `TGLExt.ACompletudeDaPoda.revisar_none` (proof elided · prova elidida)

> ★ **A REVISÃO VAZIA É A PILHA MORTA**: a revisão não acha porta se e só se toda entrada está
> esgotada.

```lean
theorem revisar_none {n : ℕ} (φ : CNF n) :
    ∀ (pilha : List (Espectro2 n × List (Literal n))),
      revisar φ pilha = none → ∀ e ∈ pilha, e.2 = [] := …
```

**theorem** `TGLExt.ACompletudeDaPoda.o_eco_da_poda_definitiva_e_fiel` (proof elided · prova elidida)

> ★★ **O ECO DA PODA DEFINITIVA É FIEL**: o laço só responde com ponto de custo zero — nunca inventa
> luz, revise o que revisar.

```lean
theorem o_eco_da_poda_definitiva_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (S' : Espectro2 n),
      lacoComPodaDefinitiva φ fuel S x pilha = (some w, S') → custoCNF φ w = 0 := …
```

**structure** `TGLExt.ACompletudeDaPoda.EstadoDaLuzComPoda`

> [DEF] **O ESTADO DA LUZ COM A PODA** — o invariante da completude: a luz serve o espectro corrente
> OU o ramo de alguma porta viva da pilha; o ponto servo fiel; a casa corrente e as casas da pilha
> habitadas; as portas da pilha retornáveis (o eixo novo existe).

```lean
structure EstadoDaLuzComPoda {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (pilha : List (Espectro2 n × List (Literal n))) : Prop where
  luz : (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) ∨
    (∃ e : Espectro2 n × List (Literal n), e ∈ pilha ∧ ∃ r : Literal n, r ∈ e.2 ∧
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
        serveEspectro2 y (e.1 ++ [(mascaraDeLiteral r, valorDeLiteral r)]) = true)
  pocoServe : serveEspectro2 x S = true
  habitada : ∃ z : Fin n → Bool, serveEspectro2 z S = true
  pilhaHabitada : ∀ e : Espectro2 n × List (Literal n), e ∈ pilha →
    ∃ z : Fin n → Bool, serveEspectro2 z e.1 = true
  portasLimpas : ∀ e : Espectro2 n × List (Literal n), e ∈ pilha → ∀ r ∈ e.2,
    retornoUtil e.1 r = true
```

**theorem** `TGLExt.ACompletudeDaPoda.o_estado_inicial_tem_luz_poda` (proof elided · prova elidida)

> ★ **O ESTADO INICIAL TEM LUZ**: com a luz na fórmula, o estado inicial (o fecho do campo, a pilha
> vazia) satisfaz o invariante.

```lean
theorem o_estado_inicial_tem_luz_poda {n : ℕ} (φ : CNF n) (hSAT : SAT φ) :
    EstadoDaLuzComPoda φ (fechoDoCampo φ (n + 2) [])
      (ressurreicaoConstrutiva (fechoDoCampo φ (n + 2) [])) [] := …
```

**theorem** `TGLExt.ACompletudeDaPoda.a_luz_nunca_cala_a_poda` (proof elided · prova elidida)

> ★★★ **A LUZ NUNCA CALA A PODA** — o motor da completude: com o invariante, o laço definitivo ou
> ecoa, ou chega ao terminal (o detector disparado com a pilha toda morta, que `o_terminal_da_poda_impossivel` exclui), ou desce ao fundo do combustível COM A LUZ INTACTA no estado.

```lean
theorem a_luz_nunca_cala_a_poda {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (res : Option (Fin n → Bool)) (S' : Espectro2 n),
      EstadoDaLuzComPoda φ S x pilha →
      lacoComPodaDefinitiva φ fuel S x pilha = (res, S') →
      res.isSome = true ∨
      (∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n × List (Literal n)))
        (C : Clausula n),
        EstadoDaLuzComPoda φ S₀ x₀ pilha₀ ∧ C ∈ φ ∧
        satisfeita C (descerGenerico passoFiel φ S₀ φ.length ([], x₀)).2 = false ∧
        limpasDe φ S₀ C = [] ∧ revisar φ pilha₀ = none) ∨
      (∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n × List (Literal n))),
        EstadoDaLuzComPoda φ S₀ x₀ pilha₀ ∧
        lacoComPodaDefinitiva φ 0 S₀ x₀ pilha₀ = (none, S')) := …
```

**theorem** `TGLExt.ACompletudeDaPoda.o_terminal_da_poda_impossivel` (proof elided · prova elidida)

> ★★ **O TERMINAL DA PODA É IMPOSSÍVEL COM A LUZ**: o detector disparado com a revisão vazia
> contradiz o invariante — a luz no espectro exige porta limpa (o bootstrap), e a luz na pilha é porta
> viva que a revisão acharia.

```lean
theorem o_terminal_da_poda_impossivel {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (pilha : List (Espectro2 n × List (Literal n))) (C : Clausula n)
    (hI : EstadoDaLuzComPoda φ S x pilha) (hCφ : C ∈ φ)
    (hfalha : satisfeita C (descerGenerico passoFiel φ S φ.length ([], x)).2 = false)
    (hlimp : limpasDe φ S C = []) (hrev : revisar φ pilha = none) : False := …
```

**theorem** `TGLExt.ACompletudeDaPoda.a_completude_da_poda` (proof elided · prova elidida)

> ★★★ **A COMPLETUDE DA PODA**: com a luz na fórmula, o silêncio do processo com a poda definitiva é
> SEMPRE a fome de combustível — e a luz está intacta no estado do fundo. A poda definitiva nunca perde a
> luz; o terminal (o silêncio honesto da pilha morta) é impossível enquanto há luz. A cota do combustível suficiente, o tamanho da árvore de revisões, está na pedra `ACotaDaPoda`.

```lean
theorem a_completude_da_poda {n : ℕ} (φ : CNF n) (hSAT : SAT φ) (fuel : ℕ) (x : Fin n → Bool) :
    (processoComPodaDefinitivo φ fuel x).1 = none →
    ∃ (S₀ : Espectro2 n) (x₀ : Fin n → Bool) (pilha₀ : List (Espectro2 n × List (Literal n))),
      EstadoDaLuzComPoda φ S₀ x₀ pilha₀ ∧
      lacoComPodaDefinitiva φ 0 S₀ x₀ pilha₀ = (none, (processoComPodaDefinitivo φ fuel x).2) := …
```

**theorem** `TGLExt.ACompletudeDaPoda.a_medida_a_poda_definitiva_cala` (proof elided · prova elidida)

> ★★ **A CURA MEDIDA NA TESTEMUNHA**: a poda definitiva CALA na testemunha do ciclo — o silêncio
> honesto chega (a pilha esgota de verdade: com o reparo, cada passo visita nó novo ou consome porta não
> tentada). Onde o laço velho girava para sempre, a poda definitiva decide.

```lean
theorem a_medida_a_poda_definitiva_cala :
    (processoComPodaDefinitivo phiCicloDaPoda 12 (fun _ => false)).1 = none := …
```

**theorem** `TGLExt.ACompletudeDaPoda.a_medida_a_poda_definitiva_atravessa_os_muros` (proof elided · prova elidida)

> ★★ **A PODA DEFINITIVA ATRAVESSA OS MUROS E A SANIDADE**: a armadilha do empate, o contraexemplo de três variáveis, a parede da paridade par, a fofa e a cadeia ecoam; a insatisfazível pequena cala.

```lean
theorem a_medida_a_poda_definitiva_atravessa_os_muros :
    (processoComPodaDefinitivo phiTrap 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiCE 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiFofa2 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiFofa 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo phiCadeia 12 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaDefinitivo ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1
        = none := …
```


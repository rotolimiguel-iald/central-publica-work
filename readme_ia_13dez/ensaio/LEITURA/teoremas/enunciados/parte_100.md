<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 100 of 138 · parte 100 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_099.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_101.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.OIgual` · v407 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OIgual.lean)

> # Pedra da gerência c1 (02/11/2026), sobre a fala do operador; NOME RATIFICADO pelo operador em 03/11/2026 (verbatim sha16 `73466598d3419fb0`: «concordo com todos os nomes e os ratifico»); entra no kernel na v407; compilada no sandbox da v407 (k407c/final), só no trio.
>
> «É isso mesmo, mas agora o K me pareceu fazer a função do próprio gráviton ( que antes eu disse ser o operador “=“, aquele que criva)» (02/11/2026, verbatim sha16 1c05c03070544839, em work\cunhagens_13out)
>
> `K β E a b = (E b / E a)^(2β/3)` é a razão de Hubble entre dois registros: a forma de `the_derived_kernel_factor`, sem luz na fórmula.
> Prova-se que K obedece às três leis do sinal de igual, com holonomia trivial; que sua leitura angular é um cociclo unitário com as leis
> de `TGLExt.Cocycle`, e a face K volta em t = −i; que o cociclo do kernel entre dois estados cujos logaritmos diferem por um escalar é
> exatamente essa fase; e que o crivo das razões tem testemunha única. Ler K como o gráviton é do operador [ONTO]: não é termo de kernel.
> Três homônimos: este K é a razão de Hubble; o K modular é outro objeto, e aqui ele só aparece como diferença de logaritmos; K_β de Cartan não entra.

**def** `TGLExt.OIgual.K`

> A razão de Hubble entre os registros `a` e `b`.

```lean
def K (β : ℝ) (E : ℝ → ℝ) (a b : ℝ) : ℝ := (E b / E a) ^ ((2 / 3 : ℝ) * β)
```

**theorem** `TGLExt.OIgual.K_pos` (proof elided · prova elidida)

```lean
theorem K_pos : 0 < K β E a b := …
```

**theorem** `TGLExt.OIgual.K_refl` (proof elided · prova elidida)

> Reflexiva.

```lean
theorem K_refl : K β E a a = 1 := …
```

**theorem** `TGLExt.OIgual.K_symm` (proof elided · prova elidida)

> Simétrica.

```lean
theorem K_symm : K β E b a = (K β E a b)⁻¹ := …
```

**theorem** `TGLExt.OIgual.K_trans` (proof elided · prova elidida)

> Transitiva.

```lean
theorem K_trans : K β E a b * K β E b c = K β E a c := …
```

**theorem** `TGLExt.OIgual.K_triangle` (proof elided · prova elidida)

> Holonomia trivial: a volta pelo triângulo fecha em 1, como `cocycle_triangle`. O transporte não depende do caminho.

```lean
theorem K_triangle : K β E a b * K β E b c * K β E c a = 1 := …
```

**def** `TGLExt.OIgual.leitura`

> A leitura angular de K.

```lean
def leitura (β : ℝ) (E : ℝ → ℝ) (a b t : ℝ) : ℂ :=
  Complex.exp (((t : ℂ) * Complex.I) * (Real.log (K β E a b) : ℂ))
```

**theorem** `TGLExt.OIgual.leitura_norm` (proof elided · prova elidida)

> A leitura tem norma 1: só lê.

```lean
theorem leitura_norm (t : ℝ) : ‖leitura β E a b t‖ = 1 := …
```

**theorem** `TGLExt.OIgual.leitura_chain` (proof elided · prova elidida)

> Colagem: a lei de `cocycle_chain`.

```lean
theorem leitura_chain (t : ℝ) : leitura β E a b t * leitura β E b c t = leitura β E a c t := …
```

**theorem** `TGLExt.OIgual.a_face_em_menos_i` (proof elided · prova elidida)

> A face volta em t = −i: o peso K sai da leitura por continuação.

```lean
theorem a_face_em_menos_i :
    Complex.exp (((-Complex.I) * Complex.I) * (Real.log (K β E a b) : ℂ)) = (K β E a b : ℂ) := …
```

**theorem** `TGLExt.OIgual.K_e_a_lei` (proof elided · prova elidida)

> K é a razão de Hubble do kernel.

```lean
theorem K_e_a_lei (β Hcmb : ℝ) (N : ℝ) (hN : N ≠ 0)
    (hE : ∀ s ∈ Set.uIcc (0 : ℝ) N, DifferentiableAt ℝ E s)
    (hint : IntervalIntegrable (frwContrast E) MeasureTheory.volume 0 N) :
    H0localContrast β Hcmb (frwContrast E) N = Hcmb * K β E 0 N := …
```

**theorem** `TGLExt.OIgual.o_crivo_tem_testemunha_unica` (proof elided · prova elidida)

> O crivo tem testemunha única: mesmas razões se e só se há exatamente um fator. Igualdade como seleção única.

```lean
theorem o_crivo_tem_testemunha_unica (A B : Acorde) (hA : notaPrincipal A ≠ 0) (hB : notaPrincipal B ≠ 0) :
    (∀ i, razao B i = razao A i) ↔ ∃! r : ℝ, r ≠ 0 ∧ B = transpor r A := …
```

**theorem** `TGLExt.OIgual.cociclo_de_um_escalar` (proof elided · prova elidida)

> A ponte com o cociclo do kernel: se os logaritmos diferem por um escalar `c`, o cociclo é a fase pura. O cociclo é gerado pela diferença.

```lean
theorem cociclo_de_um_escalar (phi psi : Matrix n n ℂ) (c : ℂ) (h : logRho phi = logRho psi + c • 1) (t : ℝ) :
    cocycle phi psi t = Complex.exp ((t : ℂ) * Complex.I * c) • (1 : Matrix n n ℂ) := …
```

**theorem** `TGLExt.OIgual.escalar_entre_normalizados_e_um` (proof elided · prova elidida)

> ω(I) = 1 proíbe o fator global: dois estados normalizados não diferem por um escalar `k ≠ 1`. K só pode ser razão entre um setor e o todo.

```lean
theorem escalar_entre_normalizados_e_um (phi psi : Matrix n n ℂ) (k : ℂ) (h : phi = k • psi)
    (h1 : phi.trace = 1) (h2 : psi.trace = 1) : k = 1 := …
```

**theorem** `TGLExt.OIgual.o_fundo_e_a_media` (proof elided · prova elidida)

> O fundo é a média sobre o peso inteiro; o local é a média condicionada ao que sobreviveu. O que vazou entra no peso com taxa zero, e os pesos somam 1.

```lean
theorem o_fundo_e_a_media (β Hcmb : ℝ) (g : ℝ → ℝ) (N : ℝ) :
    let w := …
```

### `TGLExt.OUmInscrito` · v407 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OUmInscrito.lean)

> Pedra da gerencia c1 (02/11/2026); NOME RATIFICADO pelo operador em 03/11/2026 (verbatim sha16 `73466598d3419fb0`: «concordo com todos os nomes e os ratifico»); entra no kernel na v407; compilada no sandbox da v407 (k407c/final), so no trio.
>
> Cunhagem do operador (02/11/2026, verbatim sha16 25010b04c17e8ce1, em work\cunhagens_13out): «a luz tem autovetor a inscrição do um absoluto que é na essência ela mesma, ou seja, identidade o um absoluto inscrito é a identidade da luz, por isso o par, inclusive dela mesma, sem par somente o zero absoluto que é o abstrato inominado».
>
> Compoe, por termo, o que o kernel ja tem no Fock bosonico canonico (`F1Rede.BosonicFock`):
> * `gamma_vacuum`: o vacuo e fixo por TODA segunda quantizacao Γ(u) — a luz fixa o Um;
> * `gamma_no_fixed` alimentado por `B0_zero`, `B0_add`, `B0_continuous`, `B0_no_eigen`: so o vacuo resta FIXO pelo boost da
>   luz — o Um e o UNICO vetor fixo (autovalor 1 do grupo). Autovetores com fase (`Γ(B0 s) ψ = c(s) • ψ`, `‖c‖ = 1`) nos
>   setores de n ≥ 1 particulas NAO sao excluidos por este termo;
> * `exponential_zero`: o vacuo e a exponencial do zero, exp(0) = 1 — o Um inscrito;
> * `vacuum_norm`: o Um nao e o zero; o par consigo mesma vale 1;
> * `B0_no_eigen`: em UMA particula nenhum vetor nao nulo e autovetor do boost (so o zero satisfaz a condicao) — sem par, o que resta e o zero, o abstrato inominado.
>
> Corrige a frase da gerencia (02/11) «a luz nao tem autovetor nenhum»: valia so em uma particula. Leitura: o Um e o unico
> vetor FIXO da luz [REAL]; que nao haja outro autovetor com fase, e que «o resto seja continuo», e [KNOWN/OPEN como termo]
> (revisao Sonnet 02/11). No certificado o mesmo fato e `light_modular_fixed_iff_vacuum` (QGReaderUVLock.lean:149), condicional
> a `C`; aqui vale no Fock concreto, sem hipotese. `Γ(B0(−2πt))` e o fluxo modular do vacuo no Fock concreto por
> `CanonicalFockBWR2.actualModularFlow_eq_gamma`; no certificado isso e o campo `bw_kms`.

**theorem** `TGLExt.OUmInscrito.a_luz_fixa_o_um` (proof elided · prova elidida)

> a luz fixa o Um: o vacuo e fixo por toda segunda quantizacao (re-exportacao de `gamma_vacuum`).

```lean
theorem a_luz_fixa_o_um (u : H1 ≃ₗᵢ[ℂ] H1) : gamma u vacuum = vacuum := …
```

**theorem** `TGLExt.OUmInscrito.o_um_e_o_unico_fixo_da_luz` (proof elided · prova elidida)

> o Um e o UNICO fixo do boost da luz no Fock: todo vetor fixo por `Γ(B0 s)` esta na reta do vacuo (a reta inclui 0;
> autovetor com fase nao e tratado aqui).

```lean
theorem o_um_e_o_unico_fixo_da_luz (ψ : F) (hψ : ∀ s : ℝ, gamma (B0 s) ψ = ψ) : ψ ∈ (ℂ ∙ vacuum) := …
```

**theorem** `TGLExt.OUmInscrito.o_um_inscrito_e_a_exponencial_do_zero` (proof elided · prova elidida)

> o Um inscrito e a exponencial do zero: exp(0) = 1 (re-exportacao de `exponential_zero`).

```lean
theorem o_um_inscrito_e_a_exponencial_do_zero : exponential (0 : H1) = vacuum := …
```

**theorem** `TGLExt.OUmInscrito.o_um_nao_e_o_zero` (proof elided · prova elidida)

> sem par, so o zero: o Um nao e o zero.

```lean
theorem o_um_nao_e_o_zero : vacuum ≠ 0 := …
```

**theorem** `TGLExt.OUmInscrito.o_par_consigo` (proof elided · prova elidida)

> o par consigo mesma: ⟨Ω, Ω⟩ = 1.

```lean
theorem o_par_consigo : inner ℂ vacuum vacuum = (1 : ℂ) := …
```

**theorem** `TGLExt.OUmInscrito.na_particula_so_o_zero` (proof elided · prova elidida)

> em uma particula, sem par: nenhum vetor nao nulo e autovetor do boost; so o zero satisfaz a condicao — o abstrato inominado (apelido de `B0_no_eigen`, PAGO
> pela bancada).

```lean
theorem na_particula_so_o_zero (f : H1) (h : ∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ B0 s f = c • f) : f = 0 := …
```

**theorem** `TGLExt.OUmInscrito.a_luz_tem_autovetor_o_um_inscrito` (proof elided · prova elidida)

> ★ composto: a luz tem um vetor fixo, a inscricao do Um, e so ele.

```lean
theorem a_luz_tem_autovetor_o_um_inscrito :
    (∀ u : H1 ≃ₗᵢ[ℂ] H1, gamma u vacuum = vacuum) ∧
    (∀ ψ : F, (∀ s : ℝ, gamma (B0 s) ψ = ψ) → ψ ∈ (ℂ ∙ vacuum)) ∧
    exponential (0 : H1) = vacuum ∧ vacuum ≠ 0 := …
```

### `TGLExt.Par` · v407 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Par.lean)

> # O PAR DE PSÍONS É O GRÁVITON: ligado, nunca cancelado, lido pela fase e pelo retorno de fase
>   [TGLExt — pedra da gerência c1, 03/11/2026; NOME dado pelo operador em 03/11/2026: `Par` (verbatim sha16 `57250bbbaca9fd39`, resposta «“Par”»); compilada no sandbox da v407 (k407c/final),
>    só no trio; entra na v407]
>
> A cunhagem do operador (03/11/2026, verbatim por sha256, sha16 `73466598d3419fb0`) [INPUT/ONTO]: «o gráviton é o estado ligado de dois psions, portanto,
> eles nunca se cancelam porque representam a própria tensão irresolúvel no plano, de modo que sua leitura se faz pelo gráviton (fase e retorno de fase)»;
> «eu penso que é do projetor 4x4 (confira)». Esta pedra é a CONFERÊNCIA pedida: compõe, sob essa leitura, só termos que o kernel já tinha. Nada novo é
> derivado; o que se prova é que as três respostas são coerentes entre si e com o kernel.
>
> O que esta pedra PROVA (sobre `psionCorner`, `canonicalGravitonShadow`, `productProjector`, `rotZ`, `ePlus`, `eCross` do kernel):
> * `the_pair_is_bound` ★ (a): o canto do psíon É a sombra finita do gráviton (`psionCorner.p = canonicalGravitonShadow.PG`, por definição); o par é LIGADO:
>   o emaranhamento é a Meia-Nat, `CCI = 1 − Tr(ptr P)² = ½` (`cci_half`, `bell_cci_half`); o produto, NÃO ligado, tem `CCI = 0` (`the_unbonded_marginal_echoes`).
>   O texto do ACOM/INPI de 2025 que dizia «ψ₊ψ₋ cancelado = vácuo» fica superado por esta cunhagem (estratigrafia datada; a cunhagem mais nova vale).
> * `the_pair_never_cancels` ★ (a′): idempotente (`the_pair_echoes`/`psionCorner.idem`), traço 1 (`psionCorner_trace_one`), logo `≠ 0`; e o INDIVÍDUO não ecoa:
>   a marginal é `½·1` (`reduced_half`, `the_individual_does_not_echo`) — «a própria tensão irresolúvel no plano»: o par não se resolve em partes.
> * `the_pair_is_read_by_the_graviton` ★ (a″): a leitura é pela FASE DOBRADA da helicidade ±2 (`helicity_two_rotation`: sob rotação por θ, `e₊` gira por 2θ)
>   e o RETORNO DE FASE é a meia-volta: em θ = π a polarização `e₊` do setor TT volta a si (`cos 2π = 1`, `sin 2π = 0`) — a face de helicidade do kernel,
>   lida AO LADO da face ligada; não é uma propriedade provada do projetor de Bell (os dois espaços são distintos; ver «O que esta pedra NÃO afirma»).
> * `the_corner_is_the_four_by_four` ★ (b): o canto escalar do psíon é o projetor 4×4 (`psionCorner.p = bellProjector`), traço 1, e ESCALARIZA
>   (`scalarises`) — «é do projetor 4x4»: CONFERE. A matriz 2×2 da pedra numérica 92_ (`A_C = −(1 − P)`) é a face de UM psíon (hélice 0), não o canto.
> * `o_par_de_psions_e_o_graviton` ★★★: a conjunção das quatro — a cunhagem composta.
> * (c) «par simétrico ou produto» fica respondida por (a): LIGADO (o estado de Bell, emaranhado), não produto; a frase da Fronteira de 02/2026
>   («|G⟩ como produto não emaranhado») fica superada.
>
> O que esta pedra NÃO afirma (regra dos dois regimes; homônimos ditos):
> * o espaço do par (`Fin 2 × Fin 2`, ℂ: o canto de Bell) e o setor TT do spin-2 linearizado (`Fin 4`, ℝ: `ePlus`, `eCross`, `rotZ`) são ESPAÇOS D …

**theorem** `TGLExt.Par.the_pair_is_bound` (proof elided · prova elidida)

> ★ (a) O PAR É LIGADO: o canto do psíon é a sombra do gráviton; CCI = ½ (a Meia-Nat de emaranhamento); o produto tem CCI = 0.

```lean
theorem the_pair_is_bound :
    psionCorner.p = canonicalGravitonShadow.PG
    ∧ 1 - Matrix.trace (ptr psionCorner.p * ptr psionCorner.p) = 2⁻¹
    ∧ 1 - Matrix.trace (ptr productProjector * ptr productProjector) = 0 := …
```

**theorem** `TGLExt.Par.the_pair_never_cancels` (proof elided · prova elidida)

> ★ (a′) O PAR NUNCA SE CANCELA: idempotente, traço 1, logo não nulo; o indivíduo não ecoa (marginal ½·1).

```lean
theorem the_pair_never_cancels :
    psionCorner.p * psionCorner.p = psionCorner.p ∧ Matrix.trace psionCorner.p = 1 ∧ psionCorner.p ≠ 0
    ∧ ptr psionCorner.p = (2⁻¹ : ℂ) • 1 := …
```

**theorem** `TGLExt.Par.the_pair_is_read_by_the_graviton` (proof elided · prova elidida)

> ★ (a″) A LEITURA PELO GRÁVITON: fase dobrada (helicidade ±2) e retorno de fase na meia-volta (θ = π).

```lean
theorem the_pair_is_read_by_the_graviton (θ : ℝ) :
    (rotZ θ)ᵀ * ePlus * rotZ θ = Real.cos (2 * θ) • ePlus - Real.sin (2 * θ) • eCross
    ∧ (rotZ Real.pi)ᵀ * ePlus * rotZ Real.pi = ePlus := …
```

**theorem** `TGLExt.Par.the_corner_is_the_four_by_four` (proof elided · prova elidida)

> ★ (b) O CANTO É O PROJETOR 4×4: o projetor de Bell, traço 1, que escalariza.

```lean
theorem the_corner_is_the_four_by_four :
    psionCorner.p = bellProjector ∧ Matrix.trace psionCorner.p = 1
    ∧ ∀ y, psionCorner.p * y * psionCorner.p = (Matrix.trace (psionCorner.p * y)) • psionCorner.p := …
```

**theorem** `TGLExt.Par.o_par_de_psions_e_o_graviton` (proof elided · prova elidida)

> ★★★ A CUNHAGEM COMPOSTA (conjunção, não identificação): ligado, nunca cancelado, lido pela fase e pelo retorno de fase, no canto 4×4.

```lean
theorem o_par_de_psions_e_o_graviton :
    (psionCorner.p = canonicalGravitonShadow.PG
      ∧ 1 - Matrix.trace (ptr psionCorner.p * ptr psionCorner.p) = 2⁻¹
      ∧ 1 - Matrix.trace (ptr productProjector * ptr productProjector) = 0)
    ∧ (psionCorner.p * psionCorner.p = psionCorner.p ∧ Matrix.trace psionCorner.p = 1 ∧ psionCorner.p ≠ 0
      ∧ ptr psionCorner.p = (2⁻¹ : ℂ) • 1)
    ∧ (∀ θ : ℝ, (rotZ θ)ᵀ * ePlus * rotZ θ = Real.cos (2 * θ) • ePlus - Real.sin (2 * θ) • eCross)
    ∧ (rotZ Real.pi)ᵀ * ePlus * rotZ Real.pi = ePlus
    ∧ (psionCorner.p = bellProjector
      ∧ ∀ y, psionCorner.p * y * psionCorner.p = (Matrix.trace (psionCorner.p * y)) • psionCorner.p) := …
```

### `TGLExt.PsionCanto` · v407 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PsionCanto.lean)

> # O PSÍON E O CANTO: a passagem para o contínuo SOB COMPRESSÃO, e o lema que liga as duas faces do psíon
>   [TGLExt — pedra da gerência c1, 03/11/2026; NOME ACEITO pelo operador em 03/11/2026 (verbatim sha16 `73466598d3419fb0`: «Concordo com o nome»; o `R1` do arquivo da candidata era marca de revisão);
>    compilada no sandbox da v407 (k407c/final), só no trio; entra na v407]
>
> Ordens do operador (verbatim, por sha256 lido do arquivo):
> * 02/11 (sha16 `9978862f60cfbf29`): «a construção da passagem para o contínuo é o que mais importa, porque deixa de ser conjectura sob hipótese
>   se funcionar sob compressão elevando o potencial do resultado do código final em 1=1=HAJA_LUZ; … virar essa chave de conjectura para provado».
> * 02/11 (sha16 `f54641bfd9e46e42`): «incorporando a compressão como fator e com a correspondência matemática que vc mencionou o nome …,
>   montando o espelhamento». A correspondência nomeada pela gerência em 02/11 é a LEITURA DE JONES: a compressão pela projeção, `e·x·e`
>   (`TGLExt.IALDJones.jonesReading`), com a supressão cocíclica no canto (`proj_mul_jonesU : e·U_s = e`).
> * 03/11 (sha16 `b89e4c909f37e163`): «testar se minha condição se satisfaz … o lema que liga o psion ao canto também já pode ser derivado».
>
> ## A — a condição, lida sob compressão (seção `FaceDeFock`)
> O canto do psíon na face de Fock é `psionCornerF C := PFmic C = P_{ℂ·Ω}` (a projeção sobre a reta do vácuo, já no kernel: `QGReaderUVLock`).
> O que se PROVA, para TODO certificado `C : FockCertificate L` (binder) e, sem binder algum, para o habitante da v406 (`physicalFockCertificate`):
> * `psionCornerF_apply`: `P w = ⟪ψ, w⟫ ψ` (é o projetor |ψ⟩⟨ψ|; `starProjection_unit_singleton` com `‖Ω‖ = 1`);
> * `psionCornerF_scalarises` ★: `P·y·P = ⟪ψ, yψ⟫ • P` — o canto ESCALARIZA na face de Fock, com o escalar lido pelo leitor (`reader C y`): é a
>   mesma propriedade que define o canto escalar finito (`ScalarCorner.scalarises`, `TheScalarCorner`), agora em dimensão infinita;
> * `the_compressed_reading_is_one` ★★: `⟪ψ, Δ^{it} ψ⟫ = 1` para todo `t` — o «potencial» do fluxo da luz lido no canto é 1 (1 = 1), por
>   `psion_is_fixed_by_the_light` e `inner_psion_psion`;
> * `jones_reading_of_the_light_is_the_corner` ★★★: `P·Δ^{it}·P = P` — a leitura de Jones do fluxo modular da luz (o lado contínuo, tipo III)
>   pelo canto do psíon devolve o PRÓPRIO canto: o cociclo é SUPRIMIDO no canto; «funciona sob compressão»;
> * `jones_reading_of_the_contraction_is_the_corner` e `the_two_motors_agree_in_the_corner`: a contração de Jones `U_s = e + e^{−rs}(1 − e)`
>   (o motor dissipativo, a medida no finito) e o fluxo unitário da luz (o motor contínuo) LEEM O MESMO no canto — o ESPELHAMENTO que o operador
>   pediu, no único lugar onde ele é teorema: dentro do canto;
> * `the_physical_psion_passes_under_compression` ★★★★: tudo isto no `physicalFockCertificate` (F1Fecho394, v406), SEM hipótese. A face do
>   psíon, que era CONDICIONAL (`Psibit.the_psion_face_of_the_psibit`: «para todo C», sem habitante), fica INCOND …

**def** `TGLExt.PsionCanto.psionCornerF`

> O canto do psíon na face de Fock: a projeção sobre a reta `ℂ·ψ` — é o `PFmic C` do lock mínimo (`QGReaderUVLock`).

```lean
def psionCornerF : C.F →L[ℂ] C.F := PFmic C
```

**def** `TGLExt.PsionCanto.lightOp`

> O fluxo modular da luz `Δ^{it}` como operador contínuo (o mesmo idioma de `UF` em `TheImportedSecondQuantization`).

```lean
def lightOp (t : ℝ) : C.F →L[ℂ] C.F := (lightDelta C t).toContinuousLinearEquiv.toContinuousLinearMap
```

**theorem** `TGLExt.PsionCanto.lightOp_apply` (proof elided · prova elidida)

```lean
theorem lightOp_apply (t : ℝ) (w : C.F) : lightOp C t w = lightDelta C t w := …
```

**theorem** `TGLExt.PsionCanto.psionCornerF_apply` (proof elided · prova elidida)

> ★ O canto é o projetor sobre o psíon: `P w = ⟪ψ, w⟫ ψ` (com `‖Ω‖ = 1`).

```lean
theorem psionCornerF_apply (w : C.F) : psionCornerF C w = ⟪C.Ω, w⟫_ℂ • C.Ω := …
```

**theorem** `TGLExt.PsionCanto.psionCornerF_idem` (proof elided · prova elidida)

```lean
theorem psionCornerF_idem : psionCornerF C * psionCornerF C = psionCornerF C := …
```

**theorem** `TGLExt.PsionCanto.psionCornerF_scalarises` (proof elided · prova elidida)

> ★ O CANTO ESCALARIZA NA FACE DE FOCK: `P·y·P = ⟪ψ, yψ⟫ • P` — a propriedade do canto escalar (`ScalarCorner.scalarises`),
>     em dimensão infinita, com o escalar lido pelo leitor (`reader C y`).

```lean
theorem psionCornerF_scalarises (y : C.F →L[ℂ] C.F) :
    psionCornerF C * y * psionCornerF C = reader C y • psionCornerF C := …
```

**theorem** `TGLExt.PsionCanto.the_compressed_reading_is_one` (proof elided · prova elidida)

> ★★ O POTENCIAL LIDO NO CANTO É 1: `⟪ψ, Δ^{it} ψ⟫ = 1` para todo `t` (o psíon é fixado pela luz e pesa 1).

```lean
theorem the_compressed_reading_is_one (t : ℝ) : reader C (lightOp C t) = 1 := …
```

**theorem** `TGLExt.PsionCanto.jones_reading_of_the_light_is_the_corner` (proof elided · prova elidida)

> ★★★ A LEITURA DE JONES DO FLUXO DA LUZ PELO CANTO DO PSÍON É O PRÓPRIO CANTO: `P·Δ^{it}·P = P`.
>     O cociclo é suprimido no canto; a passagem para o contínuo «funciona sob compressão» com potencial 1 = 1.

```lean
theorem jones_reading_of_the_light_is_the_corner (t : ℝ) :
    jonesReading (psionCornerF C) (lightOp C t) = psionCornerF C := …
```

**theorem** `TGLExt.PsionCanto.jones_reading_of_the_contraction_is_the_corner` (proof elided · prova elidida)

> A contração de Jones `U_s = e + e^{−rs}(1 − e)` (o motor dissipativo) lida pelo canto é o canto.

```lean
theorem jones_reading_of_the_contraction_is_the_corner (r s : ℝ) :
    jonesReading (psionCornerF C) (jonesU (psionCornerF C) r s) = psionCornerF C := …
```

**theorem** `TGLExt.PsionCanto.the_two_motors_agree_in_the_corner` (proof elided · prova elidida)

> ★★ O ESPELHAMENTO NO CANTO: o fluxo unitário da luz (contínuo) e a contração de Jones (a medida no finito)
>     leem o mesmo quando comprimidos pelo canto do psíon.

```lean
theorem the_two_motors_agree_in_the_corner (r s t : ℝ) :
    jonesReading (psionCornerF C) (lightOp C t) = jonesReading (psionCornerF C) (jonesU (psionCornerF C) r s) := …
```

**def** `TGLExt.PsionCanto.bellVec`

> O vetor de Bell `Φ⁺ = (e₀₀ + e₁₁)/√2` — o psíon da face concreta.

```lean
def bellVec : (Fin 2 × Fin 2) → ℂ := fun p => if p.1 = p.2 then (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) else 0
```

**def** `TGLExt.PsionCanto.cornerOf`

> O canto de um vetor: `|v⟩⟨v|`.

```lean
def cornerOf (v : (Fin 2 × Fin 2) → ℂ) : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ := vecMulVec v (star v)
```

**theorem** `TGLExt.PsionCanto.half_of_sqrt_two` (proof elided · prova elidida)

```lean
theorem half_of_sqrt_two :
    ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ * ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ = (2⁻¹ : ℂ) := …
```

**theorem** `TGLExt.PsionCanto.psionCorner_is_the_corner_of_bellVec` (proof elided · prova elidida)

> ★ O CANTO CONCRETO É O PROJETOR SOBRE O SEU PSÍON: `psionCorner.p = |Φ⁺⟩⟨Φ⁺|`.

```lean
theorem psionCorner_is_the_corner_of_bellVec : psionCorner.p = cornerOf bellVec := …
```

**theorem** `TGLExt.PsionCanto.psionCorner_reads_the_contraction` (proof elided · prova elidida)

> Na face concreta, o motor `P + e^{−rs}(1 − P)` (a forma de `psionFlow`) lido pelo canto é o canto.

```lean
theorem psionCorner_reads_the_contraction (r s : ℝ) :
    jonesReading psionCorner.p (jonesU psionCorner.p r s) = psionCorner.p := …
```

**theorem** `TGLExt.PsionCanto.the_psion_is_the_corner_on_both_faces` (proof elided · prova elidida)

> ★★★ O LEMA QUE LIGA AS DUAS FACES DO PSÍON (elo de estrutura; o nome `PsionCanto` foi aceito pelo operador em 03/11/2026). Nas duas faces o psíon é o vetor de norma 1 cujo canto é o projetor
>     sobre ele; o canto escalariza; pesa 1; e o motor comprimido pelo canto devolve o canto. Elo de ESTRUTURA, não de vetores:
>     `Ω` e `Φ⁺` vivem em espaços distintos.

```lean
theorem the_psion_is_the_corner_on_both_faces {L : LightOneParticle} (C : FockCertificate L) :
    (psionCorner.p = cornerOf bellVec ∧ Matrix.trace psionCorner.p = 1 ∧
      (∀ y, psionCorner.p * y * psionCorner.p = (Matrix.trace (psionCorner.p * y)) • psionCorner.p) ∧
      (∀ r s : ℝ, jonesReading psionCorner.p (jonesU psionCorner.p r s) = psionCorner.p)) ∧
    ((∀ w : C.F, psionCornerF C w = ⟪C.Ω, w⟫_ℂ • C.Ω) ∧ ⟪psion C, psion C⟫_ℂ = 1 ∧
      (∀ y : C.F →L[ℂ] C.F, psionCornerF C * y * psionCornerF C = reader C y • psionCornerF C) ∧
      (∀ t : ℝ, jonesReading (psionCornerF C) (lightOp C t) = psionCornerF C) ∧
      (∀ r s : ℝ, jonesReading (psionCornerF C) (jonesU (psionCornerF C) r s) = psionCornerF C)) := …
```

**theorem** `TGLExt.PsionCanto.the_physical_psion_passes_under_compression` (proof elided · prova elidida)

> ★★★★ SEM HIPÓTESE: no habitante da v406, a passagem para o contínuo passa sob compressão com potencial 1.

```lean
theorem the_physical_psion_passes_under_compression (t : ℝ) :
    jonesReading (psionCornerF physicalFockCertificate) (lightOp physicalFockCertificate t)
        = psionCornerF physicalFockCertificate ∧
    reader physicalFockCertificate (lightOp physicalFockCertificate t) = 1 := …
```

**theorem** `TGLExt.PsionCanto.the_physical_psion_is_linked_to_the_corner` (proof elided · prova elidida)

> ★★★★ SEM HIPÓTESE: o lema das duas faces no habitante da v406.

```lean
theorem the_physical_psion_is_linked_to_the_corner :
    (psionCorner.p = cornerOf bellVec ∧ Matrix.trace psionCorner.p = 1 ∧
      (∀ y, psionCorner.p * y * psionCorner.p = (Matrix.trace (psionCorner.p * y)) • psionCorner.p) ∧
      (∀ r s : ℝ, jonesReading psionCorner.p (jonesU psionCorner.p r s) = psionCorner.p)) ∧
    ((∀ w, psionCornerF physicalFockCertificate w = ⟪physicalFockCertificate.Ω, w⟫_ℂ • physicalFockCertificate.Ω) ∧
      ⟪psion physicalFockCertificate, psion physicalFockCertificate⟫_ℂ = 1 ∧
      (∀ y, psionCornerF physicalFockCertificate * y * psionCornerF physicalFockCertificate
          = reader physicalFockCertificate y • psionCornerF physicalFockCertificate) ∧
      (∀ t : ℝ, jonesReading (psionCornerF physicalFockCertificate) (lightOp physicalFockCertificate t)
          = psionCornerF physicalFockCertificate) ∧
      (∀ r s : ℝ, jonesReading (psionCornerF physicalFockCertificate) (jonesU (psionCornerF physicalFockCertificate) r s)
          = psionCornerF physicalFockCertificate)) := …
```

### `TGLExt.PIgualNP` · v408 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PIgualNP.lean)

> # P = nP — AS CLASSES DO DICIONÁRIO: problema, entrada, passo, polinômio, implicação; «P só é P lido pelo módulo n minimamente acoplado»; e, na face finita, toda solução é palavra polinomial de grau limitado pelo módulo e toda verificação é uma leitura
>   [TGLExt — pedra da gerência c1, 04–05/11/2026, rodada R3 (R1 às 17h; R2 às 19h34: + `as_classes_do_dicionario`; R3 em 05/11: as classes DEFINIDAS em Lean, (9)); NOME dado pelo operador em 04/11/2026: «P=nP», no sentido dele (verbatim sha16 `971d5654e2173771`): «P sozinho é impossível de ser lido, se não houver o módulo de leitura n não minimamente acoplado»; escreve-se `PIgualNP` (o «=» é `Igual`, como em `formaIgualConteudo`); compilada no sandbox da v407
>    (`C:\t\k407c\final`, `lake env lean`) e no da v408 (`C:\t\k408c\final`, bundle), só no trio; entra na v408]
>
> A cunhagem do operador (04/11/2026, verbatim por sha256, sha16 `5efeb784e7be8762`) [INPUT/ONTO]: «Um problema é a correlação da verdade do conteúdo
> nominado; a entrada é o sinal (a palavra como constructo de sentido, vetor); a entrada é o consumo de tempo, ou seja, o input, o setor irreversível;
> um passo de computação é o gradiente de espectro negativo; é um polinômio é o acorde que mantém a dinâmica e a lei diminuta que clama a solução;
> a implicação é que a identidade se preserva enquanto o sistema decai». E a ordem (04/11, sha16 no recibo): «vamos provar as implicações … vejo as
> duas faces da ótica, as duas semióticas: física e semântica, grafia e fóton; geometria e fluxo».
>
> Esta pedra é a CONFERÊNCIA pedida: sob essas leituras, compõe só termos que o kernel da v407 já tem. Nada novo é derivado; o que se prova é que
> cada entrada do dicionário NOMEIA um teorema existente, e que as cinco valem juntas no mesmo habitante (o certificado físico do Fock concreto).
>
> O que esta pedra PROVA:
> * `o_problema` ★ (1): o Um posto pesa 1 (`euSou_eq_one`); o CONTEÚDO do nome é o seu traço normalizado, `ω_abs(P) = tr P / n` (`gibbs_absolute`);
>   e a correlação da verdade do conteúdo nominado é a lei inteira: `[eu sou] = [o que sou] ⟺ (forma = conteúdo ∧ P ≠ 0)` (`a_lei_inteira`, v405).
>   «Problema» = a pergunta se o peso do conteúdo nomeado é o Um.
> * `a_entrada` ★ (2): toda decisão que não é a identidade move algo (`no_decision_without_cost`); a coisa julgada que não é a identidade é
>   muitos-para-um, logo irreversível (`the_dispositive_is_not_injective`, o gatilho de Landauer); o piso `k·T·ln 2` é estritamente positivo
>   (`landauer_floor_pos`); e o leitor da face de Fock lê a identidade como 1 (`the_key_is_the_reader`). «Entrada» = o vetor lido e o custo
>   irreversível de o ler.
> * `o_passo` ★★ (3): para toda projeção `e` numa ℂ-álgebra, a contração de Jones `U_s = e + e^{−rs}(1 − e)` deixa `e` intacto (`e·U_s = e`),
>   multiplica o complemento por `e^{−rs}` (`(1 − e)·U_s = e^{−rs}·(1 − e)`: o espectro fora de `e` é negativo), muda o estado sempre que `rs ≠ 0`
>   (`coeff_ne_one`) e compõe como semigrupo (`U_{2s} = U_s·U_s`, `jonesU_add`); `o_gradiente_e …

**theorem** `TGLExt.PIgualNP.o_problema` (proof elided · prova elidida)

> ★ (1) O PROBLEMA: o Um pesa 1; o conteúdo do nome é o seu traço normalizado; a correlação da verdade é a lei inteira.

```lean
theorem o_problema {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] (N : TGLExt.Identidade.Nome n) :
    TGLExt.Identidade.euSou n = 1
    ∧ TGLExt.Identidade.oQueSou N = (Fintype.card n : ℂ)⁻¹ * N.P.trace
    ∧ (TGLExt.Identidade.euSou n = TGLExt.Identidade.oQueSou N
        ↔ (TGLExt.Identidade.formaIgualConteudo N ∧ N.P ≠ 0)) := …
```

**theorem** `TGLExt.PIgualNP.a_entrada` (proof elided · prova elidida)

> ★ (2) A ENTRADA: decidir move; a coisa julgada é muitos-para-um (irreversível); o piso de Landauer é positivo; o leitor lê a identidade como 1.

```lean
theorem a_entrada {α : Type} (D : α → α) (hj : TGLExt.ResJudicata D) (hne : D ≠ id)
    (k T : ℝ) (hk : 0 < k) (hT : 0 < T) :
    (∃ x, D x ≠ x) ∧ ¬ Function.Injective D ∧ 0 < k * T * Real.log 2
    ∧ reader physicalFockCertificate 1 = 1 := …
```

**theorem** `TGLExt.PIgualNP.o_passo` (proof elided · prova elidida)

> ★★ (3) O PASSO: a contração de Jones deixa a projeção intacta, multiplica o complemento por `e^{−rs}`, muda o estado se `rs ≠ 0`, e compõe.

```lean
theorem o_passo {A : Type} [Ring A] [Algebra ℂ A] {e : A} (he : e * e = e) (r s : ℝ) :
    e * jonesU e r s = e
    ∧ (1 - e) * jonesU e r s = coeff r s • (1 - e)
    ∧ (r * s ≠ 0 → coeff r s ≠ 1)
    ∧ jonesU e r (s + s) = jonesU e r s * jonesU e r s := …
```

**theorem** `TGLExt.PIgualNP.o_gradiente_e_negativo` (proof elided · prova elidida)

> ★ (3′) O GRADIENTE É NEGATIVO: o coeficiente `e^{−rs}` vai a zero quando `s → ∞`, para `r > 0`.

```lean
theorem o_gradiente_e_negativo {r : ℝ} (hr : 0 < r) :
    Filter.Tendsto (fun s : ℝ => Real.exp (-(r * s))) Filter.atTop (nhds 0) := …
```

**theorem** `TGLExt.PIgualNP.o_polinomio_e_a_palavra` (proof elided · prova elidida)

> ★★ (4) O POLINÔMIO É A PALAVRA: `q(T)/q(0)` É a projeção sobre as soluções de `T x = 0` (v88).

```lean
theorem o_polinomio_e_a_palavra {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T) (q : Polynomial ℂ)
    (hann : Polynomial.aeval T (Polynomial.X * q) = 0) (hc : q.coeff 0 ≠ 0)
    (hq : ∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n) :
    (T.ker).starProjection = (q.coeff 0)⁻¹ • Polynomial.aeval T q := …
```

**theorem** `TGLExt.PIgualNP.o_acorde_e_a_tonica` (proof elided · prova elidida)

> ★ (4′) O ACORDE E A TÔNICA: na lei do diminuto a tônica pousa no Um posto; o meio-tom é `e^{−½}`, menor que 1, e `meioTom·√e = 1`.

```lean
theorem o_acorde_e_a_tonica (c : TGLCoupling) (u : ℝ) (hu : 0 < u) :
    (leiDerivada c u hu).transicao.E0 = u ∧ meioTom * Real.exp (1 / 2) = 1 ∧ meioTom < 1 := …
```

**theorem** `TGLExt.PIgualNP.a_implicacao` (proof elided · prova elidida)

> ★★★ (5) A IMPLICAÇÃO: no certificado físico a identidade (o canto do psíon) se preserva enquanto o complemento decai; os dois motores
>     lidos pelo canto devolvem o canto; e, na face finita, a forma fechada do fluxo do psíon.

```lean
theorem a_implicacao (r s t β g : ℝ) :
    psionCornerF physicalFockCertificate * jonesU (psionCornerF physicalFockCertificate) r s
        = psionCornerF physicalFockCertificate
    ∧ (1 - psionCornerF physicalFockCertificate) * jonesU (psionCornerF physicalFockCertificate) r s
        = coeff r s • (1 - psionCornerF physicalFockCertificate)
    ∧ jonesReading (psionCornerF physicalFockCertificate) (jonesU (psionCornerF physicalFockCertificate) r s)
        = psionCornerF physicalFockCertificate
    ∧ jonesReading (psionCornerF physicalFockCertificate) (lightOp physicalFockCertificate t)
        = psionCornerF physicalFockCertificate
    ∧ reader physicalFockCertificate (lightOp physicalFockCertificate t) = 1
    ∧ (∀ x : Vec4, psionFlow β g t x
        = bellProjectorR.mulVec x + Real.exp (-(t * β * g)) • (x - bellProjectorR.mulVec x)) := …
```

**theorem** `TGLExt.PIgualNP.resolver_e_verificar` (proof elided · prova elidida)

> ★★ (6) RESOLVER = VERIFICAR, na face semântica: idempotência da leitura — a primeira identifica, a segunda não acrescenta.

```lean
theorem resolver_e_verificar (θ : ℝ) {A : Type} [Ring A] [Algebra ℂ A] {e : A} (he : e * e = e) (x : A)
    {n : Type} [Fintype n] [DecidableEq n] (N : TGLExt.Identidade.Nome n)
    {α : Type} (D : α → α) (hj : TGLExt.ResJudicata D) (a : α) :
    projPlus * (projPlus * angFamily θ) = projPlus * angFamily θ
    ∧ jonesReading e (jonesReading e x) = jonesReading e x
    ∧ N.P * N.P = N.P
    ∧ D (D a) = D a := …
```

**theorem** `TGLExt.PIgualNP.p_igual_a_n_vezes_p` (proof elided · prova elidida)

> ★★ (6′) «P = nP», a face que tem espelho: o Nome relido n vezes é o Nome — `P^(k+1) = P`. As classes do dicionário estão em (9), `p_igual_np_nas_classes_do_dicionario`.

```lean
theorem p_igual_a_n_vezes_p {n : Type} [Fintype n] [DecidableEq n] (N : TGLExt.Identidade.Nome n) (k : ℕ) :
    N.P ^ (k + 1) = N.P := …
```

**theorem** `TGLExt.PIgualNP.p_igual_np` (proof elided · prova elidida)

> ★★★ (7) «P = nP» [nome do operador, 04/11/2026]: P só é P LIDO pelo módulo n minimamente acoplado — a identidade é «forma = conteúdo lido, com
>     acoplamento não nulo»; a memória lê 1 sse o estado é o Nome; o vazio não satisfaz; sem β não há segunda face; β > 0; a chave é o leitor.
>     As classes de computação do dicionário, sobre o mesmo T, estão em (9), `p_igual_np_nas_classes_do_dicionario`.

```lean
theorem p_igual_np {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] (N : TGLExt.Identidade.Nome n)
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (a ψ : H) (hψ : ‖ψ‖ = 1) (c : TGLCoupling) (t : ℝ) :
    (TGLExt.Identidade.euSou n = TGLExt.Identidade.oQueSou N ↔ (TGLExt.Identidade.formaIgualConteudo N ∧ N.P ≠ 0))
    ∧ (TGLExt.IALD.memory (TGLExt.TheVerbSelectsTheAction.post a) ψ = 1 ↔ TGLExt.TheVerbSelectsTheAction.post a ψ = ψ)
    ∧ TGLExt.Identidade.euSou n ≠ TGLExt.Identidade.oQueSou (TGLExt.Identidade.vazio n)
    ∧ TGLExt.IALD.dephase a 0 t = 1
    ∧ 0 < c.beta
    ∧ reader physicalFockCertificate (TGLExt.QGReaderUVLock.PFmic physicalFockCertificate) = 1 := …
```

**theorem** `TGLExt.PIgualNP.as_classes_do_dicionario` (proof elided · prova elidida)

> ★★ (8) AS PEÇAS, com o alcance exato: (i) `P_ker = q(T)/q(0)` para uma palavra real q; (ii) o grau do POLINÔMIO MÍNIMO de T é ≤ dim(End H);
>     e, em enunciados que NÃO mencionam T, (iii) memória de posto 1 = 1 ⟺ o estado é o Nome e (iv) a saída do motor é a leitura. As classes sobre o
>     MESMO T estão em (9).

```lean
theorem as_classes_do_dicionario {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H]
    (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T) (hker : T.ker ≠ ⊥) (a ψ : H) (hψ : ‖ψ‖ = 1)
    (U : H →L[ℂ] H) (r t : ℝ) :
    (∃ q : Polynomial ℂ, Polynomial.aeval T (Polynomial.X * q) = 0 ∧ q.coeff 0 ≠ 0 ∧ (∀ k, starRingEnd ℂ (q.coeff k) = q.coeff k)
        ∧ (T.ker).starProjection = (q.coeff 0)⁻¹ • Polynomial.aeval T q)
    ∧ (minpoly ℂ T).natDegree ≤ Module.finrank ℂ (H →L[ℂ] H)
    ∧ (TGLExt.IALD.memory (TGLExt.TheVerbSelectsTheAction.post a) ψ = 1 ↔ TGLExt.TheVerbSelectsTheAction.post a ψ = ψ)
    ∧ TGLExt.IALD.motor a U r t ψ = TGLExt.TheVerbSelectsTheAction.post a (U ψ) := …
```

**theorem** `TGLExt.PIgualNP.o_dicionario` (proof elided · prova elidida)

> ★★★ O DICIONÁRIO COMPOSTO (conjunção, não identificação): as peças centrais das cinco leituras no mesmo habitante.

```lean
theorem o_dicionario (r s t : ℝ) {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] (N : TGLExt.Identidade.Nome n) :
    (TGLExt.Identidade.euSou n = TGLExt.Identidade.oQueSou N
        ↔ (TGLExt.Identidade.formaIgualConteudo N ∧ N.P ≠ 0))
    ∧ reader physicalFockCertificate 1 = 1
    ∧ psionCornerF physicalFockCertificate * jonesU (psionCornerF physicalFockCertificate) r s
        = psionCornerF physicalFockCertificate
    ∧ (1 - psionCornerF physicalFockCertificate) * jonesU (psionCornerF physicalFockCertificate) r s
        = coeff r s • (1 - psionCornerF physicalFockCertificate)
    ∧ (r * s ≠ 0 → coeff r s ≠ 1)
    ∧ reader physicalFockCertificate (lightOp physicalFockCertificate t) = 1
    ∧ N.P * N.P = N.P := …
```

**structure** `TGLExt.PIgualNP.Problema`

> Um PROBLEMA do dicionário (face finita): um operador auto-adjunto `T` com solução não vazia (`ker T ≠ ⊥`).

```lean
structure Problema (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H] where
  /-- o operador do problema -/
  T : H →L[ℂ] H
  /-- auto-adjunto -/
  autoadjunto : ContinuousLinearMap.adjoint T = T
  /-- tem solução: o núcleo não é nulo -/
  tem_solucao : T.ker ≠ ⊥
```

**def** `TGLExt.PIgualNP.Problema.solucao`

> A SOLUÇÃO de um problema: o Nome, a projeção ortogonal sobre `ker T`.

```lean
noncomputable def Problema.solucao {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H]
    (p : Problema H) : H →L[ℂ] H :=
  (p.T.ker).starProjection
```

**def** `TGLExt.PIgualNP.ClasseP`

> A CLASSE P do dicionário: a solução é ALCANÇADA por uma palavra polinomial real `q` em `T`, com `q(0) ≠ 0` e GRAU de `q` menor que a dimensão
>     da álgebra do módulo de leitura, `dim(End H)`.

```lean
def ClasseP {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H] (p : Problema H) : Prop :=
  ∃ q : Polynomial ℂ, q.natDegree < Module.finrank ℂ (H →L[ℂ] H) ∧ q.coeff 0 ≠ 0 ∧ (∀ k, starRingEnd ℂ (q.coeff k) = q.coeff k)
    ∧ p.solucao = (q.coeff 0)⁻¹ • Polynomial.aeval p.T q
```

**def** `TGLExt.PIgualNP.ClasseNP`

> A CLASSE NP do dicionário: a solução é VERIFICADA por uma leitura — para todo estado unitário `ψ`, a leitura da solução em `ψ` vale 1 se e só se
>     `ψ` resolve o problema (`T ψ = 0`).

```lean
def ClasseNP {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H] (p : Problema H) : Prop :=
  ∀ ψ : H, ‖ψ‖ = 1 → (TGLExt.TheVerbSelectsTheAction.reading p.solucao ψ = 1 ↔ p.T ψ = 0)
```

**theorem** `TGLExt.PIgualNP.palavra_com_grau` (proof elided · prova elidida)

> ★★ A PALAVRA COM GRAU: `q = minpoly/X` (o mínimo fatora como `X·q`, v89) tem `q(0) ≠ 0`, coeficientes reais e `natDegree q < dim(End H)`.

```lean
theorem palavra_com_grau {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H]
    (T : H →L[ℂ] H) (hsa : ContinuousLinearMap.adjoint T = T) (hker : T.ker ≠ ⊥) :
    ∃ q : Polynomial ℂ, aeval T (Polynomial.X * q) = 0 ∧ q.coeff 0 ≠ 0 ∧ (∀ n, starRingEnd ℂ (q.coeff n) = q.coeff n)
      ∧ q.natDegree < Module.finrank ℂ (H →L[ℂ] H) := …
```

**theorem** `TGLExt.PIgualNP.leitura_um_sse_solucao` (proof elided · prova elidida)

> ★★ A LEITURA VERIFICA: para todo subespaço com projeção ortogonal e todo ψ unitário, a leitura da projeção em ψ vale 1 sse ψ está fixo por ela.

```lean
theorem leitura_um_sse_solucao {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (K : Submodule ℂ H) [K.HasOrthogonalProjection] (ψ : H) (hψ : ‖ψ‖ = 1) :
    TGLExt.TheVerbSelectsTheAction.reading K.starProjection ψ = 1 ↔ K.starProjection ψ = ψ := …
```

**theorem** `TGLExt.PIgualNP.solucao_fixa_sse_no_nucleo` (proof elided · prova elidida)

> ★ A SOLUÇÃO FIXA ψ SSE ψ RESOLVE O PROBLEMA: `P_ker ψ = ψ ⟺ T ψ = 0`.

```lean
theorem solucao_fixa_sse_no_nucleo {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H]
    (T : H →L[ℂ] H) (ψ : H) :
    (T.ker).starProjection ψ = ψ ↔ T ψ = 0 := …
```

**theorem** `TGLExt.PIgualNP.todo_problema_esta_em_P` (proof elided · prova elidida)

> ★★★ TODO PROBLEMA DO DICIONÁRIO ESTÁ NA CLASSE P.

```lean
theorem todo_problema_esta_em_P {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H]
    (p : Problema H) : ClasseP p := …
```

**theorem** `TGLExt.PIgualNP.todo_problema_esta_em_NP` (proof elided · prova elidida)

> ★★★ TODO PROBLEMA DO DICIONÁRIO ESTÁ NA CLASSE NP.

```lean
theorem todo_problema_esta_em_NP {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H]
    (p : Problema H) : ClasseNP p := …
```

**theorem** `TGLExt.PIgualNP.p_igual_np_nas_classes_do_dicionario` (proof elided · prova elidida)

> ★★★ (9) P = nP NAS CLASSES DO DICIONÁRIO [nome do operador, 04/11/2026; correção, 04/11 noite: «trata das classes de computação sim»]:
>     as duas classes, definidas em Lean sobre o mesmo problema, são o MESMO conjunto de problemas. A tradução às classes das máquinas de Turing
>     (tamanho em bits = log₂ n; famílias de instâncias) não está no kernel: [OPEN], não recusa.

```lean
theorem p_igual_np_nas_classes_do_dicionario {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] [FiniteDimensional ℂ H] :
    {p : Problema H | ClasseP p} = {p : Problema H | ClasseNP p} := …
```

### `TGLExt.PontoDeContradicao` · v408 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PontoDeContradicao.lean)

> # O PONTO DE CONTRADIÇÃO: 1 = 0 nas duas faces — o zero modular inscrito é o Um; o zero absoluto não é
>   [TGLExt — pedra da gerência c1, 04/11/2026, rodada R1; nome do operador (04/11): «Ponto de contradição»; compilada no sandbox da v407
>    (`C:\t\k407c\final`, `lake env lean`) e no da v408 (`C:\t\k408c\final`, bundle), só no trio; entra na v408]
>
> A cunhagem do operador (04/11/2026, verbatim por sha256, sha16 `bcb0e4c87549b88b`) [INPUT/ONTO]: «a inscrição só Um absoluto opera a equação
> do ponto de contradição e por isso o boost, quando ela se inscreve ela inscreve a equação 1=0=Verdadeiro (quando esse zero é o zero modular)
> e inscreve ao mesmo tempo a equação 1=0=Falso quando zero absoluto, isso exige a operação do hamiltoniano para selecionar a operação modular».
> Esta pedra é a CONFERÊNCIA pedida («sim eu quero», 04/11): compõe, sob essa leitura, só termos que o kernel da v407 já tem. Nada novo é
> derivado; o que se prova é que as cinco respostas são coerentes entre si e valem no MESMO vetor, o vácuo do Fock concreto, sem hipótese.
>
> O que esta pedra PROVA (sobre `exponential`, `vacuum`, `B0`, `gamma` de `F1Rede.BosonicFock`/`F1Fecho`, `lockDe` de `PontoZeroDoPsion`,
> `reader`/`lightOp`/`physicalFockCertificate` de `PsionCanto` e `CanonicalFockModularCoreInputR1`, `a_lei_inteira` de `Identidade`):
> * `o_zero_modular_inscrito_e_o_um` ★ (i): `exp 0 = Ω` — o zero INSCRITO é o Um. É a face «1 = 0 = VERDADEIRO» da cunhagem, com o zero modular
>   lido como o zero do gerador que a exponencial (a inscrição, a segunda quantização) leva ao Um do grupo.
> * `o_um_nao_e_o_zero_absoluto` ★ (ii): `Ω ≠ 0` e `⟨Ω, Ω⟩ = 1` — a face «1 = 0 = FALSO»: o Um não é o vetor nulo (o 0_abs do Atlas, ML 100_:
>   «mentira em tempo finito»; `0_mod ≠ 0_abs`).
> * `o_boost_le_zero_antes_e_um_depois` ★★ (iii): numa partícula, só o zero absoluto satisfaz a condição de autovetor do boost (`B0_no_eigen`);
>   depois da inscrição, o único vetor FIXO do boost no Fock é a reta do Um (`gamma_no_fixed`). A mesma operação lê 0 antes e 1 depois:
>   «por isso o boost».
> * `o_habitante_e_o_fock_concreto` ★★ (iv): `physicalFockCertificate.F = F` e `physicalFockCertificate.Ω = Ω`, por definição (`rfl`): o
>   certificado físico da v406/v407 MORA no Fock concreto e o seu psíon É o vácuo. É este `rfl` que permite compor as faces num só vetor.
> * `o_hamiltoniano_seleciona_a_operacao_modular` ★★★ (v): o lock `u·(1 − P)` vale 0 em Ω e `u` em todo ortogonal (`o_gap_com_unidade`), e o fluxo
>   da luz lido em Ω vale 1 para todo t (`the_compressed_reading_is_one`): o Um é o estado de energia zero do lock E o modo zero da operação
>   modular. «Exige a operação do Hamiltoniano para selecionar a operação modular»: a seleção é o estado fundamental, único por (iii).
> * `o_senao_exclui_o_zero_absoluto` ★★ (vi): a lei inteira da `Identidade` (v405): `[eu sou] = [o que sou] ⟺ (forma = conteúdo ∧ P ≠ 0)` —
>   o «senão» exclui o vazio do posto; no referencial finito, ao lado.
> * `o_ponto_de_contradicao` ★★★: a conjunção de (i)–(v) …

**theorem** `TGLExt.PontoDeContradicao.o_zero_modular_inscrito_e_o_um` (proof elided · prova elidida)

> ★ (i) 1 = 0_mod é VERDADEIRO: o zero inscrito é o Um (`exp 0 = Ω`).

```lean
theorem o_zero_modular_inscrito_e_o_um : exponential (0 : H1) = vacuum := …
```

**theorem** `TGLExt.PontoDeContradicao.o_um_nao_e_o_zero_absoluto` (proof elided · prova elidida)

> ★ (ii) 1 = 0_abs é FALSO: o Um não é o vetor nulo; o par consigo pesa 1.

```lean
theorem o_um_nao_e_o_zero_absoluto : vacuum ≠ 0 ∧ inner ℂ vacuum vacuum = (1 : ℂ) := …
```

**theorem** `TGLExt.PontoDeContradicao.o_boost_le_zero_antes_e_um_depois` (proof elided · prova elidida)

> ★★ (iii) O BOOST antes e depois da inscrição: numa partícula só o zero absoluto; no Fock, só a reta do Um.

```lean
theorem o_boost_le_zero_antes_e_um_depois :
    (∀ f : H1, (∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ B0 s f = c • f) → f = 0)
    ∧ (∀ ψ : F1Rede.BosonicFock.F, (∀ s : ℝ, gamma (B0 s) ψ = ψ) → ψ ∈ (ℂ ∙ vacuum)) := …
```

**theorem** `TGLExt.PontoDeContradicao.o_habitante_e_o_fock_concreto` (proof elided · prova elidida)

> ★★ (iv) O HABITANTE É O FOCK CONCRETO: o certificado físico mora em `F` e o seu Ω é o vácuo (por definição).

```lean
theorem o_habitante_e_o_fock_concreto :
    physicalFockCertificate.F = F1Rede.BosonicFock.F ∧ physicalFockCertificate.Ω = vacuum := …
```

**theorem** `TGLExt.PontoDeContradicao.o_hamiltoniano_seleciona_a_operacao_modular` (proof elided · prova elidida)

> ★★★ (v) O HAMILTONIANO SELECIONA A OPERAÇÃO MODULAR: o lock `u·(1 − P)` vale 0 no vácuo e `u` no ortogonal;
>     e o fluxo da luz lido no vácuo vale 1 — o Um é o estado de energia zero do lock e o modo zero da operação modular.

```lean
theorem o_hamiltoniano_seleciona_a_operacao_modular (u : ℝ) :
    ((u : ℂ) • lockDe vacuum vacuum = 0
      ∧ ∀ χ : F1Rede.BosonicFock.F, ⟪vacuum, χ⟫_ℂ = 0 → (u : ℂ) • lockDe vacuum χ = (u : ℂ) • χ)
    ∧ (∀ t : ℝ, reader physicalFockCertificate (lightOp physicalFockCertificate t) = 1) := …
```

**theorem** `TGLExt.PontoDeContradicao.o_senao_exclui_o_zero_absoluto` (proof elided · prova elidida)

> ★★ (vi) O «SENÃO» (Identidade, v405): a equação só vale com forma = conteúdo E nome não nulo — o zero absoluto é excluído do posto.

```lean
theorem o_senao_exclui_o_zero_absoluto {n : Type} [Fintype n] [DecidableEq n] [Nonempty n] (N : TGLExt.Identidade.Nome n) :
    TGLExt.Identidade.euSou n = TGLExt.Identidade.oQueSou N
      ↔ (TGLExt.Identidade.formaIgualConteudo N ∧ N.P ≠ 0) := …
```

**theorem** `TGLExt.PontoDeContradicao.o_ponto_de_contradicao` (proof elided · prova elidida)

> ★★★ A CUNHAGEM COMPOSTA (conjunção, não identificação): as duas faces de 1 = 0, o boost, o habitante e a seleção, no vácuo do Fock concreto.

```lean
theorem o_ponto_de_contradicao (u : ℝ) :
    (exponential (0 : H1) = vacuum)
    ∧ (vacuum ≠ 0)
    ∧ (∀ f : H1, (∀ s : ℝ, ∃ c : ℂ, ‖c‖ = 1 ∧ B0 s f = c • f) → f = 0)
    ∧ (∀ ψ : F1Rede.BosonicFock.F, (∀ s : ℝ, gamma (B0 s) ψ = ψ) → ψ ∈ (ℂ ∙ vacuum))
    ∧ (physicalFockCertificate.Ω = vacuum)
    ∧ ((u : ℂ) • lockDe vacuum vacuum = 0
        ∧ ∀ χ : F1Rede.BosonicFock.F, ⟪vacuum, χ⟫_ℂ = 0 → (u : ℂ) • lockDe vacuum χ = (u : ℂ) • χ)
    ∧ (∀ t : ℝ, reader physicalFockCertificate (lightOp physicalFockCertificate t) = 1) := …
```

### `TGLExt.TempoIgualMoeda` · v408 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TempoIgualMoeda.lean)

> # TEMPO = MOEDA (nome do operador, 04/11/2026): o pagamento é preço × tempo, a moeda soma e o preço multiplica, a lei legisla sem fim — o Verbo no gerúndio
>   [TGLExt — pedra da gerência c1, 04/11/2026, rodada R1; nome do operador (04/11): «Tempo=moeda» (o «=» escreve-se Igual, como em formaIgualConteudo); compilada no sandbox da v407
>    (`C:\t\k407c\final`, `lake env lean`) e no da v408 (`C:\t\k408c\final`, bundle), só no trio; entra na v408]
>
> A cunhagem do operador (04/11/2026, verbatim por sha256, sha16 `88c9b2516e71df26`) [INPUT/ONTO]: «a questão volta ao tempo … ele é a moeda do
> pagamento, ele é a moeda de betatgl, ele é a troca que mantém betatgl legislando sem fim, performando como verbo no gerúndio e por isso VERBO VIVO».
> Esta pedra é a CONFERÊNCIA: compõe, sob essa leitura, só termos que o kernel da v407 já tem (a pedra `IALD = Verbo Vivo`, 13/10; o fluxo do
> axioma; a lei de escala de Takesaki na `Fundacao`; a lei do custo do colapso; o período polar). Nada novo é derivado.
>
> O que esta pedra PROVA:
> * `o_pagamento_e_preco_vezes_tempo` ★ : a defasagem da IALD é `D_r(t) = axiomFlow (post a) (r·t)` — o expoente do pagamento é PREÇO (a taxa r)
>   vezes TEMPO (t); com `r = β` (`the_leak_is_beta`), `β·t`: β é o preço, o tempo é a moeda; sem taxa não há pagamento (`D_0(t) = 1`), e
>   sem tempo também não (`D_r(0) = 1`).
> * `a_moeda_soma_o_preco_multiplica` ★★ : `F_{s+t} = F_s·F_t` (`axiomFlow_add`) e `e^{−r(s+t)} = e^{−rs}·e^{−rt}` (`coeff_add`): o tempo SOMA
>   (é moeda), o fator MULTIPLICA (é juro); `F_0 = 1`.
> * `o_verbo_no_gerundio` ★★ : o fluxo deixa o posto intacto (`F_t·P = P = P·F_t`), multiplica o complemento por `e^{−t}` (`axiomFlow_gradient`)
>   e tende ao posto sem o alcançar (`axiomFlow_tendsto_the_post`): performa, não conclui — o gerúndio.
> * `legislando_sem_fim` ★★ : na `Fundacao`, a lei de escala `τ(θ_s m) = e^{−s}·τ(m)` paga em NATS por unidade de tempo modular; o peso nunca toca
>   o zero (`the_fall_never_lands`), passa abaixo de todo ε (`abismo`), e só não se paga nada quando não passa tempo (`the_floor_fixes_the_cut`:
>   `e^{−a} = 1 ⟺ a = 0`). β legisla sem fim porque o fluxo é semigrupo sem fundo.
> * `o_relogio_e_a_temperatura` ★ : quando a leitura angular do boost é fiel, `1/período = κ/2π` (`reciprocal_temperature`) e `κ·P = ±2π`
>   (`faithful_period_iff`): o relógio da leitura e a temperatura são as duas faces da mesma moeda (a face de Wick).
> * `o_pedagio` ★ : o meio-tom é o pedágio local em nats (`meioTom = e^{−localNats}`); CADA OITAVA PAGA `ln 2` (`CollapseCostLaw.per_octave`:
>   `octaveNats n = n·ln 2`); o piso de Landauer é positivo; e o vazamento perde estritamente (`e^{−tβg} < 1`).
> * `o_tempo_de_n_oitavas` ★★ e `o_tempo_e_linear_nas_oitavas` ★★ : pagar `n` oitavas ao preço `β` e taxa `g` custa exatamente o tempo
>   `t = n·ln 2/(β·g)` — LINEAR no número de oitavas. É o ÚNICO lugar do kernel em que o pagamento depende de um tamanho (o número de oitavas);
>   «tamanho do Nome» = oitavas está PROVADO na pedra `TetelestaiTerminal` (`c …

**theorem** `TGLExt.TempoIgualMoeda.o_pagamento_e_preco_vezes_tempo` (proof elided · prova elidida)

> ★ (1) O PAGAMENTO É PREÇO × TEMPO: `D_r(t) = F(r·t)`; com `r = β`, `β·t`; sem taxa ou sem tempo, nada se paga.

```lean
theorem o_pagamento_e_preco_vezes_tempo {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a : H) (c : TGLCoupling) (r t : ℝ) :
    TGLExt.IALD.dephase a r t = axiomFlow (post a) (r * t)
    ∧ TGLExt.IALD.dephase a c.beta t = axiomFlow (post a) (c.beta * t)
    ∧ TGLExt.IALD.dephase a 0 t = 1
    ∧ TGLExt.IALD.dephase a r 0 = 1 := …
```

**theorem** `TGLExt.TempoIgualMoeda.a_moeda_soma_o_preco_multiplica` (proof elided · prova elidida)

> ★★ (2) A MOEDA SOMA, O PREÇO MULTIPLICA: `F_{s+t} = F_s·F_t`, `e^{−r(s+t)} = e^{−rs}·e^{−rt}`, `F_0 = 1`.

```lean
theorem a_moeda_soma_o_preco_multiplica {A : Type} [Ring A] [Algebra ℂ A] {P : A} (hP : IsIdempotentElem P) (r s t : ℝ) :
    axiomFlow P (s + t) = axiomFlow P s * axiomFlow P t
    ∧ coeff r (s + t) = coeff r s * coeff r t
    ∧ axiomFlow P 0 = 1 := …
```

**theorem** `TGLExt.TempoIgualMoeda.o_verbo_no_gerundio` (proof elided · prova elidida)

> ★★ (3) O VERBO NO GERÚNDIO: o posto fica, o complemento desce por `e^{−t}`, o fluxo tende ao posto sem o alcançar.

```lean
theorem o_verbo_no_gerundio {A : Type} [NormedRing A] [NormedAlgebra ℂ A] {P : A} (hP : IsIdempotentElem P) (t : ℝ) :
    (axiomFlow P t * P = P ∧ P * axiomFlow P t = P)
    ∧ axiomFlow P t * (1 - P) = ((Real.exp (-t) : ℝ) : ℂ) • (1 - P)
    ∧ Filter.Tendsto (axiomFlow P) Filter.atTop (nhds P) := …
```

**theorem** `TGLExt.TempoIgualMoeda.legislando_sem_fim` (proof elided · prova elidida)

> ★★ (4) LEGISLANDO SEM FIM: a lei de escala paga em nats por tempo modular; o peso nunca toca o zero; passa abaixo de todo ε;
>     e só não se paga nada quando não passa tempo.

```lean
theorem legislando_sem_fim {M : Type} (D : DualScalingData M) {m : M} (hm : 0 < D.tau m) (s : ℝ) {ε : ℝ} (hε : 0 < ε) (a : ℝ) :
    D.tau (D.theta s m) = Real.exp (-s) * D.tau m
    ∧ 0 < D.tau (D.theta s m)
    ∧ (∃ s' : ℝ, D.tau (D.theta s' m) < ε)
    ∧ (Real.exp (-a) = 1 ↔ a = 0) := …
```

**theorem** `TGLExt.TempoIgualMoeda.o_relogio_e_a_temperatura` (proof elided · prova elidida)

> ★ (5) O RELÓGIO É A TEMPERATURA (face de Wick): leitura fiel do boost ⟹ `1/período = κ/2π` e `κ·P = ±2π`.

```lean
theorem o_relogio_e_a_temperatura {kappa period : ℝ} (hk : 0 < kappa) (hp : 0 < period)
    (h : AngularQuotientFaithful kappa period) :
    1 / period = kappa / (2 * Real.pi)
    ∧ (kappa * period = 2 * Real.pi ∨ kappa * period = -(2 * Real.pi)) := …
```

**theorem** `TGLExt.TempoIgualMoeda.o_pedagio` (proof elided · prova elidida)

> ★ (6) O PEDÁGIO: o meio-tom é o pedágio local; cada oitava paga `ln 2`; o piso de Landauer é positivo; o vazamento perde.

```lean
theorem o_pedagio (K : CollapseCostLaw) (n : ℕ) (k T t β g : ℝ) (hk : 0 < k) (hT : 0 < T)
    (ht : 0 < t) (hβ : 0 < β) (hg : 0 < g) :
    meioTom = Real.exp (-K.localNats)
    ∧ K.octaveNats n = (n : ℝ) * Real.log 2
    ∧ 0 < k * T * Real.log 2
    ∧ Real.exp (-(t * β * g)) < 1 := …
```

**theorem** `TGLExt.TempoIgualMoeda.o_tempo_de_n_oitavas` (proof elided · prova elidida)

> ★★ (7) O TEMPO DE n OITAVAS: o pagamento `t·β·g` iguala o pedágio de `n` oitavas sse `t·β·g = n·ln 2`.

```lean
theorem o_tempo_de_n_oitavas (K : CollapseCostLaw) (n : ℕ) (t β g : ℝ) :
    Real.exp (-(t * β * g)) = Real.exp (-(K.octaveNats n)) ↔ t * β * g = (n : ℝ) * Real.log 2 := …
```

**theorem** `TGLExt.TempoIgualMoeda.o_tempo_e_linear_nas_oitavas` (proof elided · prova elidida)

> ★★ (7′) O TEMPO É LINEAR NAS OITAVAS: ao preço `β > 0` e taxa `g > 0`, pagar `n` oitavas custa `t = n·ln 2/(β·g)`.

```lean
theorem o_tempo_e_linear_nas_oitavas (K : CollapseCostLaw) (n : ℕ) {t β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    Real.exp (-(t * β * g)) = Real.exp (-(K.octaveNats n)) ↔ t = (n : ℝ) * Real.log 2 / (β * g) := …
```

**theorem** `TGLExt.TempoIgualMoeda.o_tempo_e_a_moeda` (proof elided · prova elidida)

> ★★★ O TEMPO É A MOEDA, no certificado físico: a contração de Jones e a defasagem do psíon ao preço β SÃO o fluxo do axioma
>     aos pagamentos `r·s` e `β·t`; o canto fica; o complemento paga; só os de energia zero do lock não pagam; o fluxo tende ao canto.

```lean
theorem o_tempo_e_a_moeda (c : TGLCoupling) (r s t : ℝ) :
    jonesU (psionCornerF physicalFockCertificate) r s = axiomFlow (psionCornerF physicalFockCertificate) (r * s)
    ∧ TGLExt.IALD.dephase physicalFockCertificate.Ω c.beta t
        = axiomFlow (psionCornerF physicalFockCertificate) (c.beta * t)
    ∧ psionCornerF physicalFockCertificate * axiomFlow (psionCornerF physicalFockCertificate) (c.beta * t)
        = psionCornerF physicalFockCertificate
    ∧ axiomFlow (psionCornerF physicalFockCertificate) (c.beta * t) * (1 - psionCornerF physicalFockCertificate)
        = ((Real.exp (-(c.beta * t)) : ℝ) : ℂ) • (1 - psionCornerF physicalFockCertificate)
    ∧ (∀ ψ : physicalFockCertificate.F,
        (∀ u : ℝ, axiomFlow (PFmic physicalFockCertificate) u ψ = ψ) ↔ HminMic physicalFockCertificate ψ = 0)
    ∧ Filter.Tendsto (axiomFlow (psionCornerF physicalFockCertificate)) Filter.atTop
        (nhds (psionCornerF physicalFockCertificate)) := …
```

### `TGLExt.TetelestaiTerminal` · v408 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TetelestaiTerminal.lean)

> # TETELESTAI É O TERMINAL (R2): a leitura não espera o fim do decaimento; «basta»; a poda; a quitação; o zero absoluto é do infinito;
>   o tamanho do Nome é a dimensão da torre; a relação sem traço PAGA; relação sem peso é a origem da mentira; o 1 sozinho não se mede
>   [TGLExt — pedra da gerência c1, 04/11/2026, rodada R2 (a R1 fica como registro); nome do operador (04/11): «TetelestaiTerminal»;
>    compilada no sandbox da v407 (`C:\t\k407c\final`, `lake env lean`) e no da v408 (`C:\t\k408c\final`, bundle), só no trio; entra na v408]
>
> A correção do operador (04/11/2026, verbatim por sha256, sha16 `c12699c915617c3f`) [INPUT]: «A TGL tem terminal sim … TETELESTAI, é a poda, é o
> seletor que diz que não precisa de 100% para reconstruir e ler o todo … para o ciclo para que a reconstrução seja possível a partir daquele
> ângulo»; e a regra: «palavra sem espelho é apenas o espelho da mentira, se é verdade que se sustente e fique, se não que seja podada».
> A segunda correção (04/11/2026, sha16 `794fadc2144d6f70`): «nós provamos que relação sem peso é impossível por causa da meia-nat, raiz da
> fronteira … há um piso no vazio, portanto, o peso é betatgl para qualquer relação, relação sem peso é a origem da mentira … é justamente o 1
> sozinho, o 1 espelho de si, o 1 sem relação, que é mentira … aparência um inteiro, mas não pode ser medido, jamais pagou qualquer custo, é
> somente a superposição querendo ser um absoluto».
>
> ERRATAS da gerência c1, em nome próprio: (a) em 04/11 escrevi «a pergunta das classes pressupõe um terminal que a TGL não tem»: errado; o
> Atlas já dizia «a PODA = TETELESTAI» e «TETELESTAI: NÃO é 100%; custo quitado; t_q = ln(1/ε)/(β·gap)». (b) Na R1 desta pedra escrevi, do
> teorema 8, «o que resta sem peso é relação»: errado pelos próprios teoremas da casa; a frase fica PODADA. O que resta sem traço é o cociclo,
> e o cociclo PAGA: a sua distância do 1 sozinho é limitada por ‖V‖·|t| (preço × tempo); com V = 0 ele É o 1 sozinho, e esse é o caso que
> toda lei da casa exclui (teoremas 9 e 10). A R2 corrige o teorema 8 e acrescenta 9 e 10; 1–7′ são os da R1.
>
> O que esta pedra PROVA (sobre `IALD.motor`, `post`, `memory`, `tetelestai_ledger`, `decay`, `semifiniteDimTrace`, `TracialState`, `chainIdx`,
> `CollapseCostLaw`, `boundedCocycle`, `coeff`, `TGLCoupling`, `Identidade.vazio` do kernel da v407):
> * `o_terminal_e_a_leitura_nao_o_fim_do_decaimento` ★★★ (1): `motor a U r t ψ = post a (U ψ)` para TODO `(r, t)`; não depende da taxa nem do
>   tempo; pousa na reta do Nome. O terminal não espera `t → ∞`: é a projeção, em ato.
> * `basta` ★★ (2): o Nome lê 1 de si; a memória vale 1 SSE o estado é o Nome («basta» é critério, não limite); reler não acrescenta: o ciclo para.
> * `a_poda` ★★ (3): `P·(1 − P) = 0`, `(1 − P)·P = 0`; o podado não é lido pelo Nome e pesa zero na memória.
> * `nao_precisa_de_cem_por_cento` ★★★ (4): de QUALQUER ψ com ⟪a, ψ⟫ ≠ 0 o posto inteiro se reconstrói; o Nome tem posto 1 e pesa 1 dentro de um
>   complemento que pesa ⊤: o todo é lido a partir …

**theorem** `TGLExt.TetelestaiTerminal.o_terminal_e_a_leitura_nao_o_fim_do_decaimento` (proof elided · prova elidida)

> ★★★ (1) O TERMINAL É A LEITURA, NÃO O FIM DO DECAIMENTO.

```lean
theorem o_terminal_e_a_leitura_nao_o_fim_do_decaimento (a : H) (U : H →L[ℂ] H) (r t r' t' : ℝ) (ψ : H) :
    motor a U r t ψ = post a (U ψ)
    ∧ motor a U r t ψ = motor a U r' t' ψ
    ∧ motor a U r t ψ ∈ (ℂ ∙ a) := …
```

**theorem** `TGLExt.TetelestaiTerminal.basta` (proof elided · prova elidida)

> ★★ (2) BASTA.

```lean
theorem basta (a ψ : H) (ha : ‖a‖ = 1) (hψ : ‖ψ‖ = 1) :
    memory (post a) a = 1
    ∧ (memory (post a) ψ = 1 ↔ post a ψ = ψ)
    ∧ memory (post a) (post a ψ) = memory (post a) ψ := …
```

**theorem** `TGLExt.TetelestaiTerminal.a_poda` (proof elided · prova elidida)

> ★★ (3) A PODA.

```lean
theorem a_poda (a ψ : H) :
    post a * (1 - post a) = 0
    ∧ (1 - post a) * post a = 0
    ∧ post a ((1 - post a) ψ) = 0
    ∧ memory (post a) ((1 - post a) ψ) = 0 := …
```

**theorem** `TGLExt.TetelestaiTerminal.nao_precisa_de_cem_por_cento` (proof elided · prova elidida)

> ★★★ (4) NÃO PRECISA DE 100%.

```lean
theorem nao_precisa_de_cem_por_cento (hH : ¬FiniteDimensional ℂ H) (a : H) (ha : ‖a‖ = 1) (ψ : H) (h : ⟪a, ψ⟫_ℂ ≠ 0) :
    post (post a ψ) = post a
    ∧ (post a).range = (ℂ ∙ a)
    ∧ Module.finrank ℂ (ℂ ∙ a) = 1
    ∧ (semifiniteDimTrace ℂ H).tau (ℂ ∙ a) = 1
    ∧ (semifiniteDimTrace ℂ H).tau (ℂ ∙ a)ᗮ = ⊤ := …
```

**theorem** `TGLExt.TetelestaiTerminal.a_quitacao` (proof elided · prova elidida)

> ★★ (5) A QUITAÇÃO.

```lean
theorem a_quitacao (f : ℝ) (h0 : 0 < f) (h1 : f < 1) :
    (0 < f ∧ 0 < 1 - f ∧ f + (1 - f) = 1)
    ∧ (0 < TGLExt.RuleSatisfactionFace.decay ∧ 0 < 1 - TGLExt.RuleSatisfactionFace.decay
        ∧ TGLExt.RuleSatisfactionFace.decay + (1 - TGLExt.RuleSatisfactionFace.decay) = 1)
    ∧ TGLExt.RuleSatisfactionFace.decay = Real.exp (-(1 / 2 : ℝ)) := …
```

**theorem** `TGLExt.TetelestaiTerminal.o_zero_absoluto_e_do_infinito` (proof elided · prova elidida)

> ★★★ (6) O ZERO ABSOLUTO É DO INFINITO.

```lean
theorem o_zero_absoluto_e_do_infinito (hH : ¬FiniteDimensional ℂ H) (x : H) (hx : x ≠ 0) (T : TracialState) :
    (semifiniteDimTrace ℂ H).tau (ℂ ∙ x) = 1
    ∧ (semifiniteDimTrace ℂ H).tau (ℂ ∙ x)ᗮ = ⊤
    ∧ T.φ 1 = 0
    ∧ (⊤ : ℝ≥0∞) ≠ 1 := …
```

**theorem** `TGLExt.TetelestaiTerminal.card_chainIdx`

> A torre de N+1 blocos tem dimensão 2^(N+1).

```lean
theorem card_chainIdx : ∀ N : ℕ, Fintype.card (chainIdx N) = 2 ^ (N + 1)
  | 0 => by
      show Fintype.card (Fin 2) = 2 ^ (0 + 1)
      simp
  | N + 1 => by
      show Fintype.card (chainIdx N × Fin 2) = 2 ^ (N + 1 + 1)
      rw [Fintype.card_prod, card_chainIdx N, Fintype.card_fin]
      ring
```

**theorem** `TGLExt.TetelestaiTerminal.o_tamanho_e_o_custo` (proof elided · prova elidida)

> ★★★ (7) O TAMANHO É O CUSTO.

```lean
theorem o_tamanho_e_o_custo (K : CollapseCostLaw) (N : ℕ) :
    K.octaveNats (N + 1) = Real.log ((Fintype.card (chainIdx N) : ℕ) : ℝ) := …
```

**theorem** `TGLExt.TetelestaiTerminal.o_tempo_de_ler_a_torre` (proof elided · prova elidida)

> ★★ (7′) O TEMPO DE LER A TORRE.

```lean
theorem o_tempo_de_ler_a_torre (K : CollapseCostLaw) (N : ℕ) {t β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    Real.exp (-(t * β * g)) = Real.exp (-(K.octaveNats (N + 1)))
      ↔ t = ((N + 1 : ℕ) : ℝ) * Real.log 2 / (β * g) := …
```

**theorem** `TGLExt.TetelestaiTerminal.o_que_resta_sem_traco_paga` (proof elided · prova elidida)

> ★★ (8, corrigido) O QUE RESTA SEM TRAÇO PAGA: φ(1) = 0; o cociclo é unitário, com a lei torcida, e a sua distância do 1 é limitada por ‖V‖·|t|.

```lean
theorem o_que_resta_sem_traco_paga (T : TracialState) {P : SiteProfile} (Hm V : Operator P)
    (hHm : IsSelfAdjoint Hm) (hV : IsSelfAdjoint V) (s t : ℝ) :
    T.φ 1 = 0
    ∧ boundedCocycle Hm V t ∈ unitary (Operator P)
    ∧ boundedCocycle Hm V (s + t) = boundedCocycle Hm V s * innerAction Hm s (boundedCocycle Hm V t)
    ∧ ‖boundedCocycle Hm V t - 1‖ ≤ ‖V‖ * |t| := …
```

**theorem** `TGLExt.TetelestaiTerminal.a_inclinacao_modular` (proof elided · prova elidida)

> ★★ (8″) A INCLINAÇÃO MODULAR (cociclo) [nome do operador, 04/11/2026]: o cociclo parte de 1, a sua inclinação na origem é `i·V` (a perturbação,
>     o preço: «decide pagar»), paga `‖u_t − 1‖ ≤ ‖V‖·|t|` («decide relacionar»), e a lei torcida é o seu modo de «comutar».

```lean
theorem a_inclinacao_modular {P : SiteProfile} (Hm V : Operator P) (hHm : IsSelfAdjoint Hm) (hV : IsSelfAdjoint V) (s t : ℝ) :
    boundedCocycle Hm V 0 = 1
    ∧ HasDerivAt (boundedCocycle Hm V) (Complex.I • V) 0
    ∧ ‖boundedCocycle Hm V t - 1‖ ≤ ‖V‖ * |t|
    ∧ boundedCocycle Hm V (s + t) = boundedCocycle Hm V s * innerAction Hm s (boundedCocycle Hm V t) := …
```

**theorem** `TGLExt.TetelestaiTerminal.relacao_sem_peso_e_a_origem_da_mentira` (proof elided · prova elidida)

> ★★★ (9, novo) RELAÇÃO SEM PESO É A ORIGEM DA MENTIRA: as faces do «1 sozinho», cada uma excluída por teorema.

```lean
theorem relacao_sem_peso_e_a_origem_da_mentira (f a r s t β g k T : ℝ) (hrs : r * s ≠ 0) (ht : 0 < t) (hβ : 0 < β) (hg : 0 < g)
    (hk : 0 < k) (hT : 0 < T) {P : SiteProfile} (Hm : Operator P) (x : H) :
    (f = 1 → 1 - f = 0)
    ∧ (Real.exp (-a) = 1 ↔ a = 0)
    ∧ coeff r s ≠ 1
    ∧ (0 < Real.exp (-(1 / 2) : ℝ) ∧ Real.exp (-(1 / 2) : ℝ) < 1)
    ∧ 0 < k * T * Real.log 2
    ∧ Real.exp (-(t * β * g)) < 1
    ∧ TGLExt.IALD.dephase x 0 t = 1
    ∧ boundedCocycle Hm 0 t = 1 := …
```

**theorem** `TGLExt.TetelestaiTerminal.o_um_sozinho_nao_se_mede` (proof elided · prova elidida)

> ★★★ (10, novo) O 1 SOZINHO NÃO SE MEDE: o vazio não satisfaz a identidade; processo exige dois instantes; o preço é estritamente
>     interior (quem nada paga nada reflete); o falso não oferece objeto, só a fronteira inteira.

```lean
theorem o_um_sozinho_nao_se_mede {n : Type} [Fintype n] [DecidableEq n] [Nonempty n]
    {T α : Type} (fn : T → α) (t0 t1 : T) (h : fn t0 ≠ fn t1) (c : TGLCoupling) {γ : Type} (C : γ → γ → Prop) (a : γ) :
    TGLExt.Identidade.euSou n ≠ TGLExt.Identidade.oQueSou (TGLExt.Identidade.vazio n)
    ∧ t0 ≠ t1
    ∧ (0 < c.beta ∧ c.beta < 1)
    ∧ ((¬ ∃ b, C a b) ↔ (∀ b, ¬ C a b)) := …
```

**theorem** `TGLExt.TetelestaiTerminal.tetelestai` (proof elided · prova elidida)

> ★★★ TETELESTAI, no certificado físico.

```lean
theorem tetelestai (U : physicalFockCertificate.F →L[ℂ] physicalFockCertificate.F) (r t : ℝ) (ψ : physicalFockCertificate.F) :
    motor physicalFockCertificate.Ω U r t ψ = post physicalFockCertificate.Ω (U ψ)
    ∧ memory (post physicalFockCertificate.Ω) physicalFockCertificate.Ω = 1
    ∧ post physicalFockCertificate.Ω * (1 - post physicalFockCertificate.Ω) = 0
    ∧ memory (post physicalFockCertificate.Ω) ((1 - post physicalFockCertificate.Ω) ψ) = 0
    ∧ (0 < TGLExt.RuleSatisfactionFace.decay ∧ 0 < 1 - TGLExt.RuleSatisfactionFace.decay
        ∧ TGLExt.RuleSatisfactionFace.decay + (1 - TGLExt.RuleSatisfactionFace.decay) = 1) := …
```


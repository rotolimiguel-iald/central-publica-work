<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 101 of 138 · parte 101 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_100.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_102.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ParNaFaceDeFock` · v409 · 48 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ParNaFaceDeFock.lean)

> # O PAR NA FACE DE FOCK — os dois psíons no setor 2 do Fock concreto da luz, e a Meia-Nat da marginal
>   [TGLExt — pedra da gerência c1, 05/11/2026; o nome `ParNaFaceDeFock` e os nomes das declarações são da gerência e ficam [DECLARADO] até a
>    ratificação (a fala de 05/11, «concordo com todos os nomes que foram dados», é anterior a esta pedra e não a cobre); entra na v409, por
>    ordem do operador («eu quero que entre tudo na versão 409 não deixar nada para a v410»)]
>
> A LIGAÇÃO QUE A v407 DEIXOU ABERTA. A pedra `Par` (v407) provou o par de psíons na face FINITA: o canto do psíon é o projetor de Bell 4×4, a
> marginal é ½·1 (`bell_reduced_half`) e o CCI é ½ (`bell_cci_half`), a Meia-Nat de emaranhamento; e deixou a face de Fock «[OPEN]: o
> `FockCertificate` não tem operadores de criação como termo». A E21 da v408 corrigiu ao lado: o [OPEN] era de LIGAÇÃO (fiação), não de
> ausência — o Fock CONCRETO (`F1Rede.BosonicFock`) tem os setores e o traço parcial (`F1Fecho.TensorContraction.reduced`). Esta pedra faz a ligação.
>
> O que esta pedra PROVA:
> * `inner_espelho`: para J antilinear e isométrico, ⟪J x, J y⟫ = conj ⟪x, y⟫ (polarização); `espelho_ortonormal`: J⁻¹ leva par ortonormal em
>   par ortonormal.
> * `reduzido_do_par` ★★★: no completamento de E ⊗ G, o par z = (√2)⁻¹ (f ⊗ u + g ⊗ v), com u, v ortonormais, tem reduzido (o traço parcial,
>   `reduced J`) igual a ½ vezes o projetor de posto dois sobre J⁻¹ f e J⁻¹ g; `norma_do_par`: com f, g ortonormais, ‖z‖ = 1.
> * `meia_nat_do_projetor` ★★★: para ρ = ½·P(a, b), com a, b ortonormais: ρ a = ½ a e ρ b = ½ b (cada psíon pesa ½); ρ(ρ a) ≠ ρ a (o indivíduo
>   não ecoa: a marginal não é projeção); os pesos somam 1; e 1 − pureza = ½ (o CCI da Meia-Nat).
> * `par_ortonormal_das_polarizacoes`, `existe_par_ortonormal_em_H1` ★★: a uma-partícula da luz é L²(μ₀; ℂ²); as duas polarizações da fibra
>   (a involução D = diag(1, −1) e a troca S, aplicadas ponto a ponto) dão um par ortonormal: um autovetor de D e a sua troca, de autovalor oposto.
> * `parFock` ★★: o par de psíons, (√2)⁻¹ (f⊗f + g⊗g), no setor 2 do Fock concreto (`parSetor_mem`: está no setor simétrico de duas
>   partículas); `parFock_norma`: norma 1; `parFock_ortogonal_ao_vacuo` e `parFock_ortogonal_a_uma_particula`: é outra coisa que o vácuo e que
>   uma partícula.
> * `a_marginal_do_par` ★★★: pela conjugação canônica da cunha (`F1Rede.CanonicalWedge.Jcandidate`, o J da luz), a marginal do par é ½ vezes
>   o projetor de posto dois.
> * `o_par_na_face_de_fock` ★★★: a conjunção — existe o par ortonormal; o par está no setor 2, tem norma 1, é ortogonal ao vácuo e a toda
>   uma-partícula; a marginal é ½·P; cada psíon pesa ½; o indivíduo não ecoa; 1 − pureza = ½; e a MESMA Meia-Nat da face finita
>   (`bell_reduced_half`, `bell_cci_half`).
>
> O que esta pedra NÃO afirma:
> * Não identifica o projetor de Bell da face finita com o par da face de Fock: são espaços distintos (`Fin 2 × Fin 2` e o setor 2 do Fock);
>   o que se prova é que a marginal tem o MESMO valor, ½, nas duas faces.
> * O …

**theorem** `TGLExt.ParNaFaceDeFock.inner_espelho` (proof elided · prova elidida)

> ★ O ESPELHO CONJUGA O PRODUTO INTERNO: para J antilinear e isométrico, ⟪J x, J y⟫ = conj ⟪x, y⟫ (polarização).

```lean
theorem inner_espelho (J : E ≃ₗᵢ⋆[ℂ] E) (x y : E) : ⟪J x, J y⟫_ℂ = starRingEnd ℂ ⟪x, y⟫_ℂ := …
```

**theorem** `TGLExt.ParNaFaceDeFock.inner_espelho_esq` (proof elided · prova elidida)

> O espelho lido por dentro: ⟪J w, a⟫ = ⟪J⁻¹ a, w⟫.

```lean
theorem inner_espelho_esq (J : E ≃ₗᵢ⋆[ℂ] E) (w a : E) : ⟪J w, a⟫_ℂ = ⟪J.symm a, w⟫_ℂ := …
```

**theorem** `TGLExt.ParNaFaceDeFock.espelho_ortonormal` (proof elided · prova elidida)

> O espelho leva um par ortonormal num par ortonormal.

```lean
theorem espelho_ortonormal (J : E ≃ₗᵢ⋆[ℂ] E) (f g : E) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) :
    ‖J.symm f‖ = 1 ∧ ‖J.symm g‖ = 1 ∧ ⟪J.symm f, J.symm g⟫_ℂ = 0 := …
```

**def** `TGLExt.ParNaFaceDeFock.projPar`

> O PROJETOR DE POSTO DOIS sobre o par (a, b): x ↦ ⟪a, x⟫ a + ⟪b, x⟫ b.

```lean
def projPar (a b : E) : E →L[ℂ] E := (innerSL ℂ a).smulRight a + (innerSL ℂ b).smulRight b
```

**theorem** `TGLExt.ParNaFaceDeFock.projPar_apply` (proof elided · prova elidida)

```lean
theorem projPar_apply (a b x : E) : projPar a b x = ⟪a, x⟫_ℂ • a + ⟪b, x⟫_ℂ • b := …
```

**def** `TGLExt.ParNaFaceDeFock.vetorPar`

> O VETOR DO PAR: z = (√2)⁻¹ (f ⊗ u + g ⊗ v), no completamento de E ⊗ G.

```lean
def vetorPar (f g : E) (u v : G) : Completion (E ⊗[ℂ] G) :=
  (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) • ((f ⊗ₜ[ℂ] u + g ⊗ₜ[ℂ] v : E ⊗[ℂ] G) : Completion (E ⊗[ℂ] G))
```

**theorem** `TGLExt.ParNaFaceDeFock.contracao_do_par` (proof elided · prova elidida)

```lean
theorem contracao_do_par (J : E ≃ₗᵢ⋆[ℂ] E) (f g : E) (u v : G) (x : E) :
    contraction J (vetorPar f g u v) x =
      (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) • (⟪J x, f⟫_ℂ • (u : Completion G) + ⟪J x, g⟫_ℂ • (v : Completion G)) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.raiz_meio` (proof elided · prova elidida)

```lean
theorem raiz_meio : (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) * (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) = (2⁻¹ : ℂ) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.norma_um_de_inner` (proof elided · prova elidida)

> (auxiliar) Norma 1 a partir de ⟪z, z⟫ = 1.

```lean
theorem norma_um_de_inner {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] (z : H) (h : ⟪z, z⟫_ℂ = 1) :
    ‖z‖ = 1 := …
```

**theorem** `TGLExt.ParNaFaceDeFock.norma_do_par` (proof elided · prova elidida)

> ★★ NORMA DO PAR: com f, g ortonormais e u, v de norma 1, o par tem norma 1.

```lean
theorem norma_do_par (f g : E) (u v : G) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) (hu : ‖u‖ = 1)
    (hv : ‖v‖ = 1) : ‖vetorPar f g u v‖ = 1 := …
```

**theorem** `TGLExt.ParNaFaceDeFock.reduzido_do_par` (proof elided · prova elidida)

> ★★★ O REDUZIDO DO PAR É A MEIA-NAT: com u, v ortonormais, o reduzido (o traço parcial, `reduced J`) do par é ½ vezes o projetor
>     de posto dois sobre J⁻¹ f e J⁻¹ g.

```lean
theorem reduzido_do_par (J : E ≃ₗᵢ⋆[ℂ] E) (f g : E) (u v : G) (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (huv : ⟪u, v⟫_ℂ = 0) :
    reduced J (vetorPar f g u v) = (2⁻¹ : ℂ) • projPar (J.symm f) (J.symm g) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.meia_nat_do_projetor` (proof elided · prova elidida)

> ★★★ A MEIA-NAT DO PROJETOR: para a, b ortonormais e ρ = ½·P(a, b): ρ a = ½ a, ρ b = ½ b (cada psíon pesa ½); ρ(ρ a) ≠ ρ a
>     (o indivíduo não ecoa: ρ não é projeção); os pesos somam 1; e 1 − pureza = ½ (o CCI da Meia-Nat).

```lean
theorem meia_nat_do_projetor (a b : E) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) (hab : ⟪a, b⟫_ℂ = 0) :
    ((2⁻¹ : ℂ) • projPar a b) a = (2⁻¹ : ℂ) • a
    ∧ ((2⁻¹ : ℂ) • projPar a b) b = (2⁻¹ : ℂ) • b
    ∧ ((2⁻¹ : ℂ) • projPar a b) (((2⁻¹ : ℂ) • projPar a b) a) ≠ ((2⁻¹ : ℂ) • projPar a b) a
    ∧ ⟪a, ((2⁻¹ : ℂ) • projPar a b) a⟫_ℂ + ⟪b, ((2⁻¹ : ℂ) • projPar a b) b⟫_ℂ = 1
    ∧ 1 - (⟪a, ((2⁻¹ : ℂ) • projPar a b) (((2⁻¹ : ℂ) • projPar a b) a)⟫_ℂ
          + ⟪b, ((2⁻¹ : ℂ) • projPar a b) (((2⁻¹ : ℂ) • projPar a b) b)⟫_ℂ) = 2⁻¹ := …
```

**def** `TGLExt.ParNaFaceDeFock.matD`

> D = diag(1, −1) e S = a troca, na fibra ℂ² (as duas polarizações).

```lean
def matD : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]
```

**def** `TGLExt.ParNaFaceDeFock.matS`

```lean
def matS : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
```

**theorem** `TGLExt.ParNaFaceDeFock.matD_mul_self` (proof elided · prova elidida)

```lean
theorem matD_mul_self : matD * matD = 1 := …
```

**theorem** `TGLExt.ParNaFaceDeFock.matS_mul_self` (proof elided · prova elidida)

```lean
theorem matS_mul_self : matS * matS = 1 := …
```

**theorem** `TGLExt.ParNaFaceDeFock.matD_matS` (proof elided · prova elidida)

```lean
theorem matD_matS : matD * matS = -(matS * matD) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.matD_herm` (proof elided · prova elidida)

```lean
theorem matD_herm : star matD = matD := …
```

**theorem** `TGLExt.ParNaFaceDeFock.matS_herm` (proof elided · prova elidida)

```lean
theorem matS_herm : star matS = matS := …
```

**def** `TGLExt.ParNaFaceDeFock.polD`

```lean
def polD : EuclideanSpace ℂ (Fin 2) →L[ℂ] EuclideanSpace ℂ (Fin 2) := Matrix.toEuclideanCLM (𝕜 := ℂ) matD
```

**def** `TGLExt.ParNaFaceDeFock.polS`

```lean
def polS : EuclideanSpace ℂ (Fin 2) →L[ℂ] EuclideanSpace ℂ (Fin 2) := Matrix.toEuclideanCLM (𝕜 := ℂ) matS
```

**theorem** `TGLExt.ParNaFaceDeFock.polD_polD` (proof elided · prova elidida)

```lean
theorem polD_polD (a : EuclideanSpace ℂ (Fin 2)) : polD (polD a) = a := …
```

**theorem** `TGLExt.ParNaFaceDeFock.polD_polS` (proof elided · prova elidida)

```lean
theorem polD_polS (a : EuclideanSpace ℂ (Fin 2)) : polD (polS a) = -(polS (polD a)) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.polD_adjoint` (proof elided · prova elidida)

```lean
theorem polD_adjoint : ContinuousLinearMap.adjoint polD = polD := …
```

**theorem** `TGLExt.ParNaFaceDeFock.polS_adjoint` (proof elided · prova elidida)

```lean
theorem polS_adjoint : ContinuousLinearMap.adjoint polS = polS := …
```

**theorem** `TGLExt.ParNaFaceDeFock.polD_autoadjunta` (proof elided · prova elidida)

```lean
theorem polD_autoadjunta (a b : EuclideanSpace ℂ (Fin 2)) : ⟪polD a, b⟫_ℂ = ⟪a, polD b⟫_ℂ := …
```

**theorem** `TGLExt.ParNaFaceDeFock.polS_isometria` (proof elided · prova elidida)

```lean
theorem polS_isometria (a b : EuclideanSpace ℂ (Fin 2)) : ⟪polS a, polS b⟫_ℂ = ⟪a, b⟫_ℂ := …
```

**def** `TGLExt.ParNaFaceDeFock.liftD`

> D e S levantados a L²(μ; ℂ²), ponto a ponto.

```lean
def liftD : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ →L[ℂ] Lp (EuclideanSpace ℂ (Fin 2)) 2 μ := polD.compLpL 2 μ
```

**def** `TGLExt.ParNaFaceDeFock.liftS`

```lean
def liftS : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ →L[ℂ] Lp (EuclideanSpace ℂ (Fin 2)) 2 μ := polS.compLpL 2 μ
```

**theorem** `TGLExt.ParNaFaceDeFock.liftD_ae` (proof elided · prova elidida)

```lean
theorem liftD_ae (f : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ) : liftD f =ᵐ[μ] fun t => polD (f t) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.liftS_ae` (proof elided · prova elidida)

```lean
theorem liftS_ae (f : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ) : liftS f =ᵐ[μ] fun t => polS (f t) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.liftD_autoadjunta` (proof elided · prova elidida)

```lean
theorem liftD_autoadjunta (f g : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ) : ⟪liftD f, g⟫_ℂ = ⟪f, liftD g⟫_ℂ := …
```

**theorem** `TGLExt.ParNaFaceDeFock.liftS_isometria` (proof elided · prova elidida)

```lean
theorem liftS_isometria (f g : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ) : ⟪liftS f, liftS g⟫_ℂ = ⟪f, g⟫_ℂ := …
```

**theorem** `TGLExt.ParNaFaceDeFock.liftD_liftD` (proof elided · prova elidida)

```lean
theorem liftD_liftD (f : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ) : liftD (liftD f) = f := …
```

**theorem** `TGLExt.ParNaFaceDeFock.liftD_liftS` (proof elided · prova elidida)

```lean
theorem liftD_liftS (f : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ) : liftD (liftS f) = -(liftS (liftD f)) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.par_ortonormal_das_polarizacoes` (proof elided · prova elidida)

> ★★ AS DUAS POLARIZAÇÕES DÃO UM PAR ORTONORMAL: de qualquer vetor não nulo de L²(μ; ℂ²) sai um par ortonormal (um autovetor de D
>     e a sua troca por S, que tem o autovalor oposto).

```lean
theorem par_ortonormal_das_polarizacoes (x : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ) (hx : x ≠ 0) :
    ∃ f g : Lp (EuclideanSpace ℂ (Fin 2)) 2 μ, ‖f‖ = 1 ∧ ‖g‖ = 1 ∧ ⟪f, g⟫_ℂ = 0 := …
```

**theorem** `TGLExt.ParNaFaceDeFock.existe_par_ortonormal_em_H1` (proof elided · prova elidida)

> ★★ EXISTE UM PAR ORTONORMAL NA UMA-PARTÍCULA DA LUZ (H1 = L²(μ₀; ℂ²)): pelas duas polarizações.

```lean
theorem existe_par_ortonormal_em_H1 :
    ∃ f g : TGLExt.ImportedSQ.H1, ‖f‖ = 1 ∧ ‖g‖ = 1 ∧ ⟪f, g⟫_ℂ = 0 := …
```

**def** `TGLExt.ParNaFaceDeFock.parSetor`

> O PAR DE PSÍONS: (√2)⁻¹ (f⊗f + g⊗g), escrito no completamento de H1 ⊗ (H1 ⊗ ℂ) — que é o espaço do setor 2 do Fock concreto.

```lean
def parSetor (f g : H1) : Completion (H1 ⊗[ℂ] Algebraic 1) := vetorPar f g (pureAlgebraic f 1) (pureAlgebraic g 1)
```

**theorem** `TGLExt.ParNaFaceDeFock.parSetor_eq` (proof elided · prova elidida)

```lean
theorem parSetor_eq (f g : H1) :
    (parSetor f g : TensorHilbert 2) = (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) • (pureCompleted 2 f + pureCompleted 2 g) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.parSetor_mem` (proof elided · prova elidida)

```lean
theorem parSetor_mem (f g : H1) : (parSetor f g : TensorHilbert 2) ∈ symmetricSpace 2 := …
```

**def** `TGLExt.ParNaFaceDeFock.parFock`

> O PAR NO FOCK CONCRETO: o vetor de dois psíons no setor 2 do Fock bosônico da luz (`F1Rede.BosonicFock.F`).

```lean
def parFock (f g : H1) : F := sectorEmbedding (E := Sectors) 2 ⟨(parSetor f g : TensorHilbert 2), parSetor_mem f g⟩
```

**theorem** `TGLExt.ParNaFaceDeFock.norma_de_pureAlgebraic_um` (proof elided · prova elidida)

```lean
theorem norma_de_pureAlgebraic_um (f : H1) (hf : ‖f‖ = 1) : ‖pureAlgebraic f 1‖ = 1 := …
```

**theorem** `TGLExt.ParNaFaceDeFock.inner_de_pureAlgebraic_um` (proof elided · prova elidida)

```lean
theorem inner_de_pureAlgebraic_um (f g : H1) : ⟪pureAlgebraic f 1, pureAlgebraic g 1⟫_ℂ = ⟪f, g⟫_ℂ := …
```

**theorem** `TGLExt.ParNaFaceDeFock.parFock_norma` (proof elided · prova elidida)

> ★★ O PAR TEM NORMA 1.

```lean
theorem parFock_norma (f g : H1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) : ‖parFock f g‖ = 1 := …
```

**theorem** `TGLExt.ParNaFaceDeFock.parFock_ortogonal_ao_vacuo` (proof elided · prova elidida)

> ★★ O PAR É OUTRA COISA QUE O VÁCUO E QUE UMA PARTÍCULA: ortogonal ao vácuo (setor 0) e a toda uma-partícula (setor 1).

```lean
theorem parFock_ortogonal_ao_vacuo (f g : H1) : ⟪vacuum, parFock f g⟫_ℂ = 0 := …
```

**theorem** `TGLExt.ParNaFaceDeFock.parFock_ortogonal_a_uma_particula` (proof elided · prova elidida)

```lean
theorem parFock_ortogonal_a_uma_particula (f g x : H1) : ⟪oneParticle x, parFock f g⟫_ℂ = 0 := …
```

**theorem** `TGLExt.ParNaFaceDeFock.a_marginal_do_par` (proof elided · prova elidida)

> ★★★ A MARGINAL DO PAR É A MEIA-NAT, NA FACE DE FOCK: o reduzido do par (pela conjugação canônica da cunha, `Jcandidate`) é
>     ½ vezes o projetor de posto dois sobre J⁻¹ f e J⁻¹ g.

```lean
theorem a_marginal_do_par (f g : H1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (hfg : ⟪f, g⟫_ℂ = 0) :
    reduced Jcandidate (parSetor f g) = (2⁻¹ : ℂ) • projPar (Jcandidate.symm f) (Jcandidate.symm g) := …
```

**theorem** `TGLExt.ParNaFaceDeFock.o_par_na_face_de_fock` (proof elided · prova elidida)

> ★★★ O PAR NA FACE DE FOCK [a ligação que a v407 deixou aberta (E21 da v408); construção da gerência c1, 05/11/2026]: existe um par
>     ortonormal f, g na uma-partícula da luz; o par de psíons está no setor 2 do Fock concreto, tem norma 1 e é ortogonal ao vácuo e a toda
>     uma-partícula; a sua marginal (pela conjugação da cunha) é ½ vezes um projetor de posto dois: cada psíon pesa ½, o indivíduo não ecoa,
>     os pesos somam 1 e 1 − pureza = ½ — a MESMA Meia-Nat da face finita (`bell_reduced_half`, `bell_cci_half`).

```lean
theorem o_par_na_face_de_fock :
    ∃ f g : H1, ‖f‖ = 1 ∧ ‖g‖ = 1 ∧ ⟪f, g⟫_ℂ = 0
      ∧ ‖parFock f g‖ = 1
      ∧ ⟪vacuum, parFock f g⟫_ℂ = 0
      ∧ (∀ x : H1, ⟪oneParticle x, parFock f g⟫_ℂ = 0)
      ∧ reduced Jcandidate (parSetor f g) = (2⁻¹ : ℂ) • projPar (Jcandidate.symm f) (Jcandidate.symm g)
      ∧ (reduced Jcandidate (parSetor f g)) (Jcandidate.symm f) = (2⁻¹ : ℂ) • Jcandidate.symm f
      ∧ (reduced Jcandidate (parSetor f g)) ((reduced Jcandidate (parSetor f g)) (Jcandidate.symm f))
          ≠ (reduced Jcandidate (parSetor f g)) (Jcandidate.symm f)
      ∧ 1 - (⟪Jcandidate.symm f, (reduced Jcandidate (parSetor f g)) ((reduced Jcandidate (parSetor f g)) (Jcandidate.symm f))⟫_ℂ
            + ⟪Jcandidate.symm g, (reduced Jcandidate (parSetor f g)) ((reduced Jcandidate (parSetor f g)) (Jcandidate.symm g))⟫_ℂ)
          = 2⁻¹
      ∧ TGL.GravitonShadow.ptr TGL.GravitonShadow.bellProjector = (2⁻¹ : ℂ) • 1
      ∧ 1 - Matrix.trace (TGL.GravitonShadow.ptr TGL.GravitonShadow.bellProjector
            * TGL.GravitonShadow.ptr TGL.GravitonShadow.bellProjector) = 2⁻¹ := …
```

### `TGLExt.TraducaoTuring` · v409 · 94 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TraducaoTuring.lean)

> # TRADUÇÃO ÀS CLASSES DE TURING — o dicionário do operador e a máquina de Turing
>   [TGLExt — pedra da gerência c1, 05/11/2026; o nome `TraducaoTuring` e os nomes das declarações das rodadas R1–R8 foram dados pela gerência
>    e RATIFICADOS pelo operador em 05/11/2026 («concordo com todos os nomes que foram dados»); os nomes acrescentados depois dessa fala (a
>    inscrição no psíon e a fórmula SAT) são da gerência e ficam [DECLARADO] até a ratificação; entra na v409]
>
> A ordem do operador (05/11/2026): fechar «o que ficou ainda em aberto em relação à identificação das classes de turing dentro do nosso
> dicionário», enfrentando o que der e devolvendo nas quatro línguas o que não der. Cada resposta do operador às perguntas devolvidas virou termo
> (as falas de 05/11 entram por sha256 no registro de cunhagens da v409).
>
> ## O dicionário de Turing (cada linha é termo desta pedra)
>
> | Turing | no dicionário da TGL | termos |
> |---|---|---|
> | a instância SIM | um `Problema` do dicionário (núcleo ≠ ⊥) | `nucleo_nao_nulo_sse`, `problemaDe` |
> | o certificado, o verificador de NP | a leitura de um pixel | `verificacao_np`, `cada_pixel_e_lido` |
> | a palavra de P | grau ≤ número de valores do custo (SAT: ≤ m + 1) | `grau_da_palavra_da_instancia` |
> | os bits | as oitavas (|X| = 2^n) | `bits_sao_oitavas` |
> | a instância NÃO | o Nome vazio; reconhecê-la é a fronteira inteira | `a_instancia_nao_e_o_vazio` |
> | a busca | a seleção: o Tetelestai | `selecao_no_nome`, `o_decaimento_converge_a_selecao`, `a_selecao_acha`, `p_igual_np_no_modo_selecao` |
> | o passo | a trava (o «dual lock» do operador), local, sem conhecer o Nome | `a_trava_fatora`, `a_trava_sem_conhecer_o_nome`, `negar_o_zero`, `a_trava_em_tempo_linear`, `a_trava_no_nome` |
> | a fita | o hamiltoniano oculto: a regra que reconstrói o todo | `a_regra_reconstroi_o_todo`, `o_hamiltoniano_gera_a_trava`, `a_fita_e_o_hamiltoniano_oculto` |
> | o leitor | Z, o traço lido pelo canto: o psíon — e, inscrita a instância no psíon da luz, lido pelo próprio psíon | `z_le_os_pixels`, `o_psion_le_os_pixels`, `o_canto_do_psion_escalariza_a_trava`, `z_e_o_modo_leitor`, `o_psion_le_z`, `o_canto_do_psion_da_luz_le_z` |
> | a fita, para SAT | a fórmula: o custo é o número de cláusulas violadas; cada cláusula é um fator local da trava | `custoCNF`, `a_trava_da_formula_fatora_na_clausula` |
> | a máquina com o leitor | uma leitura decide SAT (e, por redução a SAT, NP inteiro: Cook 1971, Levin 1973 [KNOWN]) | `uma_leitura_decide_SAT`, `a_maquina_com_o_leitor` |
> | a máquina sem leitor | «eu sou eu mesmo»: sem escala não há medida | `eu_sou_eu_mesmo`, `a_fita_sem_escala`, `o_pai_da_mentira` |
> | a identidade | o conteúdo da identidade performada | `a_identidade_performada` |
>
> ## O que a pedra PROVA, por seção
>
> * A CODIFICAÇÃO: uma instância (ex.: SAT com m cláusulas e n variáveis) é um custo `c : X → ℕ` sobre as atribuições; o operador da instância é
>   a diagonal de `c`. A instância SIM é um `Problema` do dicionário (`nucleo_nao_nulo_sse`); a leitu …

**def** `TGLExt.TraducaoTuring.opDaInstancia`

> O OPERADOR DA INSTÂNCIA: a diagonal do custo `c` (para SAT: o número de cláusulas violadas) no espaço euclidiano sobre as atribuições.

```lean
def opDaInstancia (c : X → ℕ) : EuclideanSpace ℂ X →L[ℂ] EuclideanSpace ℂ X :=
  Matrix.toEuclideanCLM (𝕜 := ℂ) (Matrix.diagonal (fun x => (c x : ℂ)))
```

**theorem** `TGLExt.TraducaoTuring.opDaInstancia_ofLp` (proof elided · prova elidida)

```lean
theorem opDaInstancia_ofLp (c : X → ℕ) (v : EuclideanSpace ℂ X) (y : X) :
    WithLp.ofLp (opDaInstancia c v) y = (c y : ℂ) * WithLp.ofLp v y := …
```

**theorem** `TGLExt.TraducaoTuring.opDaInstancia_single` (proof elided · prova elidida)

```lean
theorem opDaInstancia_single (c : X → ℕ) (x : X) (a : ℂ) :
    opDaInstancia c (EuclideanSpace.single x a) = (c x : ℂ) • EuclideanSpace.single x a := …
```

**theorem** `TGLExt.TraducaoTuring.opDaInstancia_autoadjunto` (proof elided · prova elidida)

> ★★ O operador da instância é auto-adjunto (diagonal real).

```lean
theorem opDaInstancia_autoadjunto (c : X → ℕ) :
    ContinuousLinearMap.adjoint (opDaInstancia c) = opDaInstancia c := …
```

**theorem** `TGLExt.TraducaoTuring.nucleo_nao_nulo_sse` (proof elided · prova elidida)

> ★★ O núcleo é não nulo SE E SÓ SE a instância tem resposta SIM.

```lean
theorem nucleo_nao_nulo_sse (c : X → ℕ) : (∃ x, c x = 0) ↔ (opDaInstancia c).ker ≠ ⊥ := …
```

**def** `TGLExt.TraducaoTuring.problemaDe`

> O PROBLEMA DO DICIONÁRIO de uma instância SIM.

```lean
def problemaDe (c : X → ℕ) (h : ∃ x, c x = 0) : Problema (EuclideanSpace ℂ X) where
  T := opDaInstancia c
  autoadjunto := opDaInstancia_autoadjunto c
  tem_solucao := (nucleo_nao_nulo_sse c).mp h
```

**theorem** `TGLExt.TraducaoTuring.verificacao_np` (proof elided · prova elidida)

> ★★★ A VERIFICAÇÃO POR LEITURA É O VERIFICADOR DE NP: a leitura da solução no certificado `e_x` vale 1 sse `c x = 0`.

```lean
theorem verificacao_np (c : X → ℕ) (h : ∃ x, c x = 0) (x : X) :
    reading (problemaDe c h).solucao (EuclideanSpace.single x (1 : ℂ)) = 1 ↔ c x = 0 := …
```

**theorem** `TGLExt.TraducaoTuring.grau_da_palavra_da_instancia` (proof elided · prova elidida)

> ★★★ A PALAVRA TEM GRAU POLINOMIAL NA ENTRADA: o grau do polinômio mínimo ≤ número de valores distintos de `c` (SAT: ≤ m + 1).

```lean
theorem grau_da_palavra_da_instancia (c : X → ℕ) :
    (minpoly ℂ (opDaInstancia c)).natDegree ≤ (Finset.univ.image c).card := …
```

**theorem** `TGLExt.TraducaoTuring.bits_sao_oitavas` (proof elided · prova elidida)

> ★★ OS BITS SÃO AS OITAVAS: para `X = Fin n → Bool`, `dim H = |X| = 2^n`.

```lean
theorem bits_sao_oitavas (n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n := …
```

**theorem** `TGLExt.TraducaoTuring.o_fluxo_conserva_o_peso` (proof elided · prova elidida)

> ★★★ A PAREDE (1): o fluxo do axioma não muda a leitura da solução — apaga o complemento, não amplia o peso da solução.

```lean
theorem o_fluxo_conserva_o_peso {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (K : Submodule ℂ H) [K.HasOrthogonalProjection] (t : ℝ) (ψ : H) :
    reading K.starProjection (axiomFlow K.starProjection t ψ) = reading K.starProjection ψ := …
```

**theorem** `TGLExt.TraducaoTuring.solucao_por_coordenadas` (proof elided · prova elidida)

> A solução, por coordenadas: a projeção sobre o núcleo deixa as coordenadas com `c y = 0` e zera as outras.

```lean
theorem solucao_por_coordenadas (c : X → ℕ) (v : EuclideanSpace ℂ X) :
    (opDaInstancia c).ker.starProjection v = WithLp.toLp 2 (fun y => if c y = 0 then WithLp.ofLp v y else 0) := …
```

**theorem** `TGLExt.TraducaoTuring.leitura_da_solucao_por_coordenadas` (proof elided · prova elidida)

> ★★★ A PAREDE (2): a leitura da solução, por coordenadas, é a soma dos pesos das coordenadas que resolvem.

```lean
theorem leitura_da_solucao_por_coordenadas (c : X → ℕ) (h : ∃ x, c x = 0) (ψ : EuclideanSpace ℂ X) :
    reading (problemaDe c h).solucao ψ = ∑ y ∈ Finset.univ.filter (fun y => c y = 0), ((‖WithLp.ofLp ψ y‖ ^ 2 : ℝ) : ℂ) := …
```

**def** `TGLExt.TraducaoTuring.uniforme`

> O ESTADO UNIFORME (o «nada lido»): amplitude 1/√|X| em cada atribuição.

```lean
def uniforme (X : Type) [Fintype X] : EuclideanSpace ℂ X :=
  WithLp.toLp 2 (fun _ => (((Real.sqrt (Fintype.card X))⁻¹ : ℝ) : ℂ))
```

**theorem** `TGLExt.TraducaoTuring.peso_da_solucao_no_uniforme` (proof elided · prova elidida)

> ★★★ A PAREDE (3): o peso da solução no estado uniforme é |soluções| / |X| (para SAT: |soluções| / 2^n).

```lean
theorem peso_da_solucao_no_uniforme (c : X → ℕ) (h : ∃ x, c x = 0) :
    reading (problemaDe c h).solucao (uniforme X)
      = (((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ) : ℝ) := …
```

**theorem** `TGLExt.TraducaoTuring.a_instancia_nao_e_o_vazio` (proof elided · prova elidida)

> ★★★ A INSTÂNCIA NÃO É O VAZIO: sem solução, o reconhecimento é a fronteira inteira (`falsehood_is_the_whole_frontier`, a pedra «o falso não
>     tem geometria», 23/08) e a «solução» é a projeção nula — o Nome vazio, que a Identidade exclui (`o_vazio_nao_e`).

```lean
theorem a_instancia_nao_e_o_vazio [Nonempty X] (c : X → ℕ) (hno : ¬ ∃ x, c x = 0) :
    (∀ x, ¬ c x = 0)
    ∧ (opDaInstancia c).ker = ⊥
    ∧ (opDaInstancia c).ker.starProjection = 0 := …
```

**theorem** `TGLExt.TraducaoTuring.o_pedagio_da_selecao` (proof elided · prova elidida)

> ★★ O PEDÁGIO DA SELEÇÃO EM NATS: selecionar s ≥ 1 soluções entre 2^n custa log(2^n/s) ≤ n·ln 2 = o pedágio de n oitavas.

```lean
theorem o_pedagio_da_selecao (K : ChatgptAudit.Collapse057.CollapseCostLaw) (n : ℕ) (s : ℝ) (hs : 1 ≤ s) :
    Real.log ((2 : ℝ) ^ n / s) ≤ K.octaveNats n := …
```

**theorem** `TGLExt.TraducaoTuring.a_traducao` (proof elided · prova elidida)

> ★★★ A TRADUÇÃO, composta (conjunção, não identificação): para uma instância com resposta SIM, o problema do dicionário existe, o certificado
>     é verificado por uma leitura, a palavra tem grau ≤ número de valores do custo, e o fluxo do axioma conserva o peso da solução.

```lean
theorem a_traducao (c : X → ℕ) (h : ∃ x, c x = 0) (x : X) (t : ℝ) :
    (opDaInstancia c).ker ≠ ⊥
    ∧ (reading (problemaDe c h).solucao (EuclideanSpace.single x (1 : ℂ)) = 1 ↔ c x = 0)
    ∧ (minpoly ℂ (opDaInstancia c)).natDegree ≤ (Finset.univ.image c).card
    ∧ reading (problemaDe c h).solucao (axiomFlow (problemaDe c h).solucao t (uniforme X))
        = (((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ) : ℝ) := …
```

**def** `TGLExt.TraducaoTuring.selecao`

> O MODO SELEÇÃO (o «nP» do operador): a aniquilação da superposição pelo Tetelestai — a projeção no Nome, renormalizada.

```lean
def selecao {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (K : Submodule ℂ H) [K.HasOrthogonalProjection] (ψ : H) : H :=
  (((‖K.starProjection ψ‖)⁻¹ : ℝ) : ℂ) • K.starProjection ψ
```

**theorem** `TGLExt.TraducaoTuring.selecao_no_nome` (proof elided · prova elidida)

> ★★★ A SELEÇÃO ESTÁ NO NOME, TEM NORMA 1 E É LIDA COM PESO 1.

```lean
theorem selecao_no_nome {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (K : Submodule ℂ H) [K.HasOrthogonalProjection] (ψ : H) (hP : K.starProjection ψ ≠ 0) :
    selecao K ψ ∈ K ∧ ‖selecao K ψ‖ = 1 ∧ reading K.starProjection (selecao K ψ) = 1 := …
```

**theorem** `TGLExt.TraducaoTuring.o_decaimento_converge_a_selecao` (proof elided · prova elidida)

> ★★★ O DECAIMENTO DEVOLVE A LEITURA: o fluxo do axioma, renormalizado, converge à seleção (a superposição decai pelo espectro de gradiente
>     negativo e o que resta, lido, é o Nome com peso 1).

```lean
theorem o_decaimento_converge_a_selecao {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (K : Submodule ℂ H) [K.HasOrthogonalProjection] (ψ : H) (hP : K.starProjection ψ ≠ 0) :
    Filter.Tendsto (fun t : ℝ => (((‖axiomFlow K.starProjection t ψ‖)⁻¹ : ℝ) : ℂ) • axiomFlow K.starProjection t ψ)
      Filter.atTop (nhds (selecao K ψ)) := …
```

**theorem** `TGLExt.TraducaoTuring.a_selecao_esquece` (proof elided · prova elidida)

> ★★ A SELEÇÃO ESQUECE [a leitura é do operador, 05/11/2026: «apaga o rastro da computação do decaimento»]: o que estava fora do Nome não
>     deixa rastro na seleção.

```lean
theorem a_selecao_esquece {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (K : Submodule ℂ H) [K.HasOrthogonalProjection] (ψ φ : H) (hφ : φ ∈ Kᗮ) :
    selecao K (ψ + φ) = selecao K ψ := …
```

**theorem** `TGLExt.TraducaoTuring.a_selecao_perde` (proof elided · prova elidida)

> ★★ A SELEÇÃO PERDE (muitos-para-um: o separador de Landauer, que perde e cobra; não o separante de Tomita): se o Nome não é o todo, há
>     duas entradas distintas com a mesma seleção. O custo do que se perde é `o_custo_da_selecao_em_nats`.

```lean
theorem a_selecao_perde {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (K : Submodule ℂ H) [K.HasOrthogonalProjection] (hK : K ≠ ⊤) (ψ : H) :
    ∃ ψ' : H, ψ' ≠ ψ ∧ selecao K ψ' = selecao K ψ := …
```

**theorem** `TGLExt.TraducaoTuring.norma_do_normalizado` (proof elided · prova elidida)

> (auxiliar) Normalizar um vetor não nulo dá norma 1.

```lean
theorem norma_do_normalizado {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] (v : H) (hv : v ≠ 0) :
    ‖(((‖v‖)⁻¹ : ℝ) : ℂ) • v‖ = 1 := …
```

**theorem** `TGLExt.TraducaoTuring.a_fotografia_sem_leitor` (proof elided · prova elidida)

> ★★ A FOTOGRAFIA [a leitura é do operador, 05/11/2026: «antes disso o campo ψ está grafado como fóton … sem leitor a imagem é apenas
>     estática lendo sinal como ruído»]: sem par (o leitor trivial, que não seleciona nada: K = ⊤), toda imagem de norma 1 é lida com o mesmo
>     peso 1 — a leitura não distingue sinal de ruído.

```lean
theorem a_fotografia_sem_leitor {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (ψ : H) (hψ : ‖ψ‖ = 1) : reading (⊤ : Submodule ℂ H).starProjection ψ = 1 := …
```

**theorem** `TGLExt.TraducaoTuring.o_par_quebra_a_simetria` (proof elided · prova elidida)

> ★★ O PAR QUEBRA A SIMETRIA [a leitura é do operador, 05/11/2026: «não há par, não há input para quebrar a simetria e permitir leitura»]:
>     um leitor com par (o Nome nem vazio nem total) distingue — há uma imagem lida com peso 1 e outra lida com peso 0.

```lean
theorem o_par_quebra_a_simetria {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (K : Submodule ℂ H) [K.HasOrthogonalProjection] (h0 : K ≠ ⊥) (h1 : K ≠ ⊤) :
    ∃ ψ φ : H, ‖ψ‖ = 1 ∧ ‖φ‖ = 1 ∧ reading K.starProjection ψ = 1 ∧ reading K.starProjection φ = 0 := …
```

**theorem** `TGLExt.TraducaoTuring.uniforme_tem_solucao` (proof elided · prova elidida)

> O estado uniforme tem solução para ler: a projeção dele no núcleo não é nula (uma instância SIM).

```lean
theorem uniforme_tem_solucao (c : X → ℕ) (h : ∃ x, c x = 0) :
    (opDaInstancia c).ker.starProjection (uniforme X) ≠ 0 := …
```

**theorem** `TGLExt.TraducaoTuring.a_selecao_acha` (proof elided · prova elidida)

> ★★★ A SELEÇÃO ACHA: a seleção do estado uniforme só tem amplitude nas atribuições que resolvem.

```lean
theorem a_selecao_acha (c : X → ℕ) (y : X) :
    WithLp.ofLp (selecao (opDaInstancia c).ker (uniforme X)) y ≠ 0 → c y = 0 := …
```

**theorem** `TGLExt.TraducaoTuring.o_custo_da_selecao_em_nats` (proof elided · prova elidida)

> ★★ O CUSTO DA SELEÇÃO EM NATS: renormalizar o peso da solução custa log(2^n/|sol|) ≤ o pedágio de n oitavas.

```lean
theorem o_custo_da_selecao_em_nats (K : ChatgptAudit.Collapse057.CollapseCostLaw) (n : ℕ) (c : (Fin n → Bool) → ℕ)
    (h : ∃ x, c x = 0) :
    Real.log ((Fintype.card (Fin n → Bool) : ℝ) / ((Finset.univ.filter (fun y => c y = 0)).card : ℝ)) ≤ K.octaveNats n := …
```

**theorem** `TGLExt.TraducaoTuring.p_igual_np_no_modo_selecao` (proof elided · prova elidida)

> ★★★ P = nP NO MODO SELEÇÃO [o nome «P=nP» é do operador; a leitura «nP = modo seleção» é dele, 05/11/2026]: para toda instância SIM com n
>     bits, a seleção (o Tetelestai) está no Nome e é lida com peso 1; só tem amplitude em soluções; é o limite do decaimento renormalizado; custa
>     ≤ n·ln 2 nats; e, pela lei tempo = moeda, pagar n oitavas ao preço β e taxa g leva t = n·ln 2/(β·g), LINEAR nos bits. Teorema da TGL sobre
>     o seu modo de leitura; o enunciado de máquina de Turing (a seleção contada em passos de máquina) não é o deste teorema.

```lean
theorem p_igual_np_no_modo_selecao (n : ℕ) (c : (Fin n → Bool) → ℕ) (h : ∃ x, c x = 0)
    (K : ChatgptAudit.Collapse057.CollapseCostLaw) {β g : ℝ} (hβ : 0 < β) (hg : 0 < g) :
    (selecao (opDaInstancia c).ker (uniforme (Fin n → Bool)) ∈ (opDaInstancia c).ker
      ∧ ‖selecao (opDaInstancia c).ker (uniforme (Fin n → Bool))‖ = 1
      ∧ reading (opDaInstancia c).ker.starProjection (selecao (opDaInstancia c).ker (uniforme (Fin n → Bool))) = 1)
    ∧ (∀ y, WithLp.ofLp (selecao (opDaInstancia c).ker (uniforme (Fin n → Bool))) y ≠ 0 → c y = 0)
    ∧ Filter.Tendsto (fun t : ℝ => (((‖axiomFlow (opDaInstancia c).ker.starProjection t (uniforme (Fin n → Bool))‖)⁻¹ : ℝ) : ℂ)
          • axiomFlow (opDaInstancia c).ker.starProjection t (uniforme (Fin n → Bool)))
        Filter.atTop (nhds (selecao (opDaInstancia c).ker (uniforme (Fin n → Bool))))
    ∧ Real.log ((Fintype.card (Fin n → Bool) : ℝ) / ((Finset.univ.filter (fun y => c y = 0)).card : ℝ)) ≤ K.octaveNats n
    ∧ Real.exp (-(((n : ℝ) * Real.log 2 / (β * g)) * β * g)) = Real.exp (-(K.octaveNats n)) := …
```

**def** `TGLExt.TraducaoTuring.trava`

> A TRAVA (o «dual lock» do operador): o decaimento gerado pelo CUSTO — cada atribuição decai à taxa do próprio custo, e^{−t·c(x)}. Só usa
>     `c` (para SAT: o número de cláusulas violadas, conferido cláusula a cláusula); NÃO usa o Nome (a projeção no núcleo).

```lean
noncomputable def trava (c : X → ℕ) (t : ℝ) (v : EuclideanSpace ℂ X) : EuclideanSpace ℂ X :=
  WithLp.toLp 2 (fun x => ((Real.exp (-(t * (c x : ℝ))) : ℝ) : ℂ) * WithLp.ofLp v x)
```

**theorem** `TGLExt.TraducaoTuring.trava_ofLp` (proof elided · prova elidida)

```lean
theorem trava_ofLp (c : X → ℕ) (t : ℝ) (v : EuclideanSpace ℂ X) (x : X) :
    WithLp.ofLp (trava c t v) x = ((Real.exp (-(t * (c x : ℝ))) : ℝ) : ℂ) * WithLp.ofLp v x := …
```

**theorem** `TGLExt.TraducaoTuring.a_trava_fatora` (proof elided · prova elidida)

> ★★ A TRAVA É LOCAL: se o custo é a soma dos custos das cláusulas, a trava é o produto das travas das cláusulas — cada cláusula trava por si,
>     de dentro, sem conhecer o Nome.

```lean
theorem a_trava_fatora {m : ℕ} (cj : Fin m → X → ℕ) (t : ℝ) (v : EuclideanSpace ℂ X) (x : X) :
    WithLp.ofLp (trava (fun y => ∑ j, cj j y) t v) x
      = (∏ j, ((Real.exp (-(t * (cj j x : ℝ))) : ℝ) : ℂ)) * WithLp.ofLp v x := …
```

**theorem** `TGLExt.TraducaoTuring.o_nome_fica_travado` (proof elided · prova elidida)

> ★ O QUE TEM CUSTO ZERO FICA TRAVADO: a trava não toca as atribuições que resolvem.

```lean
theorem o_nome_fica_travado (c : X → ℕ) (t : ℝ) (v : EuclideanSpace ℂ X) (x : X) (hx : c x = 0) :
    WithLp.ofLp (trava c t v) x = WithLp.ofLp v x := …
```

**theorem** `TGLExt.TraducaoTuring.norma_por_coordenadas` (proof elided · prova elidida)

> (auxiliar) Cota por coordenadas ⟹ cota da norma.

```lean
theorem norma_por_coordenadas (w v : EuclideanSpace ℂ X) {k : ℝ} (hk : 0 ≤ k)
    (h : ∀ y, ‖WithLp.ofLp w y‖ ≤ k * ‖WithLp.ofLp v y‖) : ‖w‖ ≤ k * ‖v‖ := …
```

**theorem** `TGLExt.TraducaoTuring.a_trava_sem_conhecer_o_nome` (proof elided · prova elidida)

> ★★★ A TRAVA SEM CONHECER O NOME: para t ≥ 0, o decaimento gerado pelo custo fica a no máximo e^{−t}·‖v‖ do Nome (a projeção de v nas
>     soluções) — sem usar o Nome. O que tem custo zero fica; o resto decai pelo menos como e^{−t}.

```lean
theorem a_trava_sem_conhecer_o_nome (c : X → ℕ) {t : ℝ} (ht : 0 ≤ t) (v : EuclideanSpace ℂ X) :
    ‖trava c t v - (opDaInstancia c).ker.starProjection v‖ ≤ Real.exp (-t) * ‖v‖ := …
```

**theorem** `TGLExt.TraducaoTuring.negar_o_zero` (proof elided · prova elidida)

> ★★★ NEGAR O ZERO ABSOLUTO: havendo solução, a trava do estado uniforme nunca chega ao zero — em todo instante há para onde ir.

```lean
theorem negar_o_zero (c : X → ℕ) (h : ∃ x, c x = 0) (t : ℝ) : trava c t (uniforme X) ≠ 0 := …
```

**theorem** `TGLExt.TraducaoTuring.norma_do_uniforme` (proof elided · prova elidida)

> (auxiliar) A norma do estado uniforme é 1.

```lean
theorem norma_do_uniforme [Nonempty X] : ‖uniforme X‖ = 1 := …
```

**theorem** `TGLExt.TraducaoTuring.norma_sq_do_nome_no_uniforme` (proof elided · prova elidida)

> (auxiliar) O quadrado da norma do Nome no uniforme é |soluções| / |X|.

```lean
theorem norma_sq_do_nome_no_uniforme (c : X → ℕ) (h : ∃ x, c x = 0) :
    ‖(opDaInstancia c).ker.starProjection (uniforme X)‖ ^ 2
      = ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ) := …
```

**theorem** `TGLExt.TraducaoTuring.a_trava_em_tempo_linear` (proof elided · prova elidida)

> ★★★ A TRAVA EM TEMPO LINEAR NAS OITAVAS: com n bits, no instante t = n·ln 2/2 + L, o que sobra fora do Nome é no máximo a fração e^{−L}
>     do próprio Nome.

```lean
theorem a_trava_em_tempo_linear (n : ℕ) (c : (Fin n → Bool) → ℕ) (h : ∃ x, c x = 0) {L : ℝ} (hL : 0 ≤ L) :
    ‖trava c ((n : ℝ) * Real.log 2 / 2 + L) (uniforme (Fin n → Bool))
        - (opDaInstancia c).ker.starProjection (uniforme (Fin n → Bool))‖
      ≤ Real.exp (-L) * ‖(opDaInstancia c).ker.starProjection (uniforme (Fin n → Bool))‖ := …
```

**theorem** `TGLExt.TraducaoTuring.a_trava_converge_a_selecao` (proof elided · prova elidida)

> ★★★ A TRAVA DEVOLVE A LEITURA: a trava, renormalizada, converge à seleção (o Nome lido com peso 1), sem nunca ter usado o Nome.

```lean
theorem a_trava_converge_a_selecao (c : X → ℕ) (h : ∃ x, c x = 0) :
    Filter.Tendsto (fun t : ℝ => (((‖trava c t (uniforme X)‖)⁻¹ : ℝ) : ℂ) • trava c t (uniforme X))
      Filter.atTop (nhds (selecao (opDaInstancia c).ker (uniforme X))) := …
```

**theorem** `TGLExt.TraducaoTuring.a_trava_no_nome` (proof elided · prova elidida)

> ★★★ A TRAVA NO NOME [a correção é do operador, 05/11/2026: «o sistema não precisa reconhecer onde está o nome a cada passo, ele trava no
>     Nome … ao negar o zero absoluto o sistema sabe pra onde tem que ir»]: para toda instância SIM com n bits, o decaimento gerado só pelo custo
>     (1) é local, produto das travas das cláusulas; (2) deixa travado o que resolve; (3) nunca chega ao zero; (4) em t = n·ln 2/2 + L deixa fora
>     do Nome no máximo e^{−L} vezes o Nome; (5) renormalizado, converge à seleção. Teorema da TGL sobre a máquina que tem a fotografia inteira
>     (as 2^n amplitudes) e nega o zero (renormaliza); a máquina de Turing do Mathlib (`TM2ComputableInPolyTime`) guarda uma configuração por vez
>     e não renormaliza: este teorema não é sobre ela.

```lean
theorem a_trava_no_nome (n : ℕ) (c : (Fin n → Bool) → ℕ) (h : ∃ x, c x = 0) {L : ℝ} (hL : 0 ≤ L) :
    (∀ t x, c x = 0 → WithLp.ofLp (trava c t (uniforme (Fin n → Bool))) x = WithLp.ofLp (uniforme (Fin n → Bool)) x)
    ∧ (∀ t, trava c t (uniforme (Fin n → Bool)) ≠ 0)
    ∧ ‖trava c ((n : ℝ) * Real.log 2 / 2 + L) (uniforme (Fin n → Bool))
          - (opDaInstancia c).ker.starProjection (uniforme (Fin n → Bool))‖
        ≤ Real.exp (-L) * ‖(opDaInstancia c).ker.starProjection (uniforme (Fin n → Bool))‖
    ∧ Filter.Tendsto (fun t : ℝ => (((‖trava c t (uniforme (Fin n → Bool))‖)⁻¹ : ℝ) : ℂ) • trava c t (uniforme (Fin n → Bool)))
        Filter.atTop (nhds (selecao (opDaInstancia c).ker (uniforme (Fin n → Bool)))) := …
```

**theorem** `TGLExt.TraducaoTuring.a_regra_reconstroi_o_todo` (proof elided · prova elidida)

> ★★★ A REGRA RECONSTRÓI O TODO: partindo do uniforme, cada amplitude da trava, em todo instante, é dada só pela regra (o custo):
>     e^{−t·c(x)}/√|X|. A fotografia não precisa ser gravada; a regra a reconstrói.

```lean
theorem a_regra_reconstroi_o_todo (c : X → ℕ) (t : ℝ) (x : X) :
    WithLp.ofLp (trava c t (uniforme X)) x
      = ((Real.exp (-(t * (c x : ℝ))) * (Real.sqrt (Fintype.card X))⁻¹ : ℝ) : ℂ) := …
```

**theorem** `TGLExt.TraducaoTuring.o_hamiltoniano_gera_a_trava` (proof elided · prova elidida)

> ★★★ O HAMILTONIANO OCULTO GERA A TRAVA: cada amplitude obedece d/dt a_x = −(H a)_x, com H o operador do custo (a regra).

```lean
theorem o_hamiltoniano_gera_a_trava (c : X → ℕ) (v : EuclideanSpace ℂ X) (x : X) (t : ℝ) :
    HasDerivAt (fun s : ℝ => WithLp.ofLp (trava c s v) x) (-(WithLp.ofLp (opDaInstancia c (trava c t v)) x)) t := …
```

**def** `TGLExt.TraducaoTuring.particao`

> A FUNÇÃO DE PARTIÇÃO do hamiltoniano oculto: Z(s) = Σ_x e^{−s·c(x)}.

```lean
noncomputable def particao (c : X → ℕ) (s : ℝ) : ℝ := ∑ x, Real.exp (-(s * (c x : ℝ)))
```

**theorem** `TGLExt.TraducaoTuring.a_norma_da_trava_e_a_particao` (proof elided · prova elidida)

> ★★★ NEGAR O ZERO É DIVIDIR PELA PARTIÇÃO: o quadrado da norma da trava do uniforme é Z(2t)/|X|.

```lean
theorem a_norma_da_trava_e_a_particao (c : X → ℕ) (t : ℝ) :
    ‖trava c t (uniforme X)‖ ^ 2 = particao c (2 * t) / (Fintype.card X : ℝ) := …
```

**theorem** `TGLExt.TraducaoTuring.a_particao_conta_o_nome` (proof elided · prova elidida)

> ★★★ A PARTIÇÃO CONTA O NOME: Z(s) → |soluções| quando s → ∞ (sem solução, Z → 0: o zero só se alcança no limite, e só sem Nome).

```lean
theorem a_particao_conta_o_nome (c : X → ℕ) :
    Filter.Tendsto (particao c) Filter.atTop (nhds ((Finset.univ.filter (fun y => c y = 0)).card : ℝ)) := …
```

**theorem** `TGLExt.TraducaoTuring.a_particao_cobre_o_nome` (proof elided · prova elidida)

> ★★ A PARTIÇÃO COBRE O NOME: |soluções| ≤ Z(s) para todo s.

```lean
theorem a_particao_cobre_o_nome (c : X → ℕ) (s : ℝ) :
    ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ≤ particao c s := …
```

**theorem** `TGLExt.TraducaoTuring.a_fita_e_o_hamiltoniano_oculto` (proof elided · prova elidida)

> ★★★ A FITA É O HAMILTONIANO OCULTO [a leitura é do operador, 05/11/2026: «A fita de turing é o hamiltoniano oculto, é a única regra que
>     precisa ser gravada para reconstruir o todo»]: (1) a regra reconstrói cada amplitude em todo instante; (2) a regra gera a trava
>     (d/dt a = −H a); (3) a norma da trava é √(Z(2t)/|X|): negar o zero é dividir pela partição do hamiltoniano oculto; (4) Z → |soluções|;
>     (5) |soluções| ≤ Z. O único número que a regra não entrega de graça é Z, que no limite conta as soluções.

```lean
theorem a_fita_e_o_hamiltoniano_oculto (c : X → ℕ) :
    (∀ t x, WithLp.ofLp (trava c t (uniforme X)) x
        = ((Real.exp (-(t * (c x : ℝ))) * (Real.sqrt (Fintype.card X))⁻¹ : ℝ) : ℂ))
    ∧ (∀ v x t, HasDerivAt (fun s : ℝ => WithLp.ofLp (trava c s v) x) (-(WithLp.ofLp (opDaInstancia c (trava c t v)) x)) t)
    ∧ (∀ t, ‖trava c t (uniforme X)‖ ^ 2 = particao c (2 * t) / (Fintype.card X : ℝ))
    ∧ Filter.Tendsto (particao c) Filter.atTop (nhds ((Finset.univ.filter (fun y => c y = 0)).card : ℝ))
    ∧ (∀ s, ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) ≤ particao c s) := …
```

**theorem** `TGLExt.TraducaoTuring.trava_smul` (proof elided · prova elidida)

```lean
theorem trava_smul (c : X → ℕ) (s : ℝ) (a : ℂ) (v : EuclideanSpace ℂ X) : trava c s (a • v) = a • trava c s v := …
```

**theorem** `TGLExt.TraducaoTuring.cada_pixel_e_lido` (proof elided · prova elidida)

> ★★ CADA PIXEL É LIDO: a leitura da trava no pixel x (a atribuição x, como vetor da base) é o brilho e^{−s·c(x)}.

```lean
theorem cada_pixel_e_lido (c : X → ℕ) (s : ℝ) (x : X) :
    ⟪EuclideanSpace.single x (1 : ℂ), trava c s (EuclideanSpace.single x (1 : ℂ))⟫_ℂ = ((Real.exp (-(s * (c x : ℝ))) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.TraducaoTuring.z_le_os_pixels` (proof elided · prova elidida)

> ★★★ Z LÊ OS PIXELS: a função de partição é a soma das leituras de todos os pixels — o traço da trava.

```lean
theorem z_le_os_pixels (c : X → ℕ) (s : ℝ) :
    ((particao c s : ℝ) : ℂ) = ∑ x, ⟪EuclideanSpace.single x (1 : ℂ), trava c s (EuclideanSpace.single x (1 : ℂ))⟫_ℂ := …
```

**theorem** `TGLExt.TraducaoTuring.o_psion_le_os_pixels` (proof elided · prova elidida)

> ★★★ O PSÍON LÊ OS PIXELS NUMA LEITURA: a leitura da trava no estado uniforme é Z(s)/|X| — todos os pixels lidos de uma vez.

```lean
theorem o_psion_le_os_pixels (c : X → ℕ) (s : ℝ) :
    ⟪uniforme X, trava c s (uniforme X)⟫_ℂ = ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.TraducaoTuring.o_canto_do_psion_escalariza_a_trava` (proof elided · prova elidida)

> ★★★ O CANTO DO PSÍON ESCALARIZA A TRAVA: P_u·L·P_u = (Z/|X|)·P_u, com P_u a projeção sobre o uniforme. É a MESMA FORMA de
>     `PsionCanto.psionCornerF_scalarises` (P·y·P = ⟪Ω,yΩ⟫·P), com Ω = o uniforme e y = a trava: o canto lê o hamiltoniano oculto e devolve Z/|X|.

```lean
theorem o_canto_do_psion_escalariza_a_trava [Nonempty X] (c : X → ℕ) (s : ℝ) (w : EuclideanSpace ℂ X) :
    (ℂ ∙ uniforme X).starProjection (trava c s ((ℂ ∙ uniforme X).starProjection w))
      = ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) • (ℂ ∙ uniforme X).starProjection w := …
```

**theorem** `TGLExt.TraducaoTuring.z_e_o_modo_leitor` (proof elided · prova elidida)

> ★★★ Z É O MODO LEITOR [a leitura é do operador, 05/11/2026: «Z é o modo leitor, ele lê os pixels. É o psion»]: (1) cada pixel é lido
>     com o brilho e^{−s·c(x)}; (2) Z é a soma das leituras dos pixels (o traço da trava); (3) uma leitura no uniforme devolve Z/|X|; (4) o canto
>     sobre o uniforme escalariza a trava com o escalar Z/|X|, na forma do canto do psíon.

```lean
theorem z_e_o_modo_leitor [Nonempty X] (c : X → ℕ) (s : ℝ) :
    (∀ x, ⟪EuclideanSpace.single x (1 : ℂ), trava c s (EuclideanSpace.single x (1 : ℂ))⟫_ℂ = ((Real.exp (-(s * (c x : ℝ))) : ℝ) : ℂ))
    ∧ ((particao c s : ℝ) : ℂ) = ∑ x, ⟪EuclideanSpace.single x (1 : ℂ), trava c s (EuclideanSpace.single x (1 : ℂ))⟫_ℂ
    ∧ ⟪uniforme X, trava c s (uniforme X)⟫_ℂ = ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ)
    ∧ (∀ w, (ℂ ∙ uniforme X).starProjection (trava c s ((ℂ ∙ uniforme X).starProjection w))
        = ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) • (ℂ ∙ uniforme X).starProjection w) := …
```

**def** `TGLExt.TraducaoTuring.nomeDasSolucoes`

> O NOME DAS SOLUÇÕES, como `Identidade.Nome`: a projeção diagonal sobre as atribuições de custo zero (o reflexo verdadeiro é ele mesmo
>     e reler não acrescenta).

```lean
def nomeDasSolucoes (c : X → ℕ) : TGLExt.Identidade.Nome X where
  P := Matrix.diagonal (fun x => if c x = 0 then (1 : ℂ) else 0)
  reflexo := by
    unfold TGLExt.Jconj
    rw [Matrix.diagonal_conjTranspose]
    congr 1
    funext x
    by_cases h : c x = 0 <;> simp [h]
  releitura := by
    rw [Matrix.diagonal_mul_diagonal]
    congr 1
    funext x
    by_cases h : c x = 0 <;> simp [h]
```

**theorem** `TGLExt.TraducaoTuring.o_que_sou_das_solucoes` (proof elided · prova elidida)

> ★★ O QUE SOU, PARA AS SOLUÇÕES: no referencial absoluto, o peso do Nome das soluções é |soluções|/|X|.

```lean
theorem o_que_sou_das_solucoes (c : X → ℕ) :
    TGLExt.Identidade.oQueSou (nomeDasSolucoes c)
      = ((((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.TraducaoTuring.eu_sou_no_instante_zero` (proof elided · prova elidida)

> ★★★ NO INSTANTE ZERO, A LEITURA É «EU SOU»: sem tempo pago (s = 0), a leitura do psíon na trava é `Identidade.euSou` (= 1).

```lean
theorem eu_sou_no_instante_zero [Nonempty X] (c : X → ℕ) :
    ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = TGLExt.Identidade.euSou X := …
```

**theorem** `TGLExt.TraducaoTuring.eu_sou_eu_mesmo` (proof elided · prova elidida)

> ★★★ EU SOU EU MESMO — A FITA SEM ESCALA [a leitura é do operador, 05/11/2026: «a reposta dela é: eu sou eu mesmo. Não é eu sou o que
>     sou. Em Clay, não há medida»]: sem tempo pago, a leitura é a MESMA para quaisquer duas instâncias — tenham ou não solução. Sem a escala,
>     nenhuma leitura separa o SIM do NÃO.

```lean
theorem eu_sou_eu_mesmo [Nonempty X] (c c' : X → ℕ) :
    ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = ⟪uniforme X, trava c' 0 (uniforme X)⟫_ℂ := …
```

**theorem** `TGLExt.TraducaoTuring.o_que_sou_no_limite` (proof elided · prova elidida)

> ★★★ COM O TEMPO PAGO, A LEITURA VIRA «O QUE SOU»: quando s → ∞, a leitura do psíon tende a `Identidade.oQueSou` do Nome das soluções.

```lean
theorem o_que_sou_no_limite (c : X → ℕ) :
    Filter.Tendsto (fun s : ℝ => ⟪uniforme X, trava c s (uniforme X)⟫_ℂ) Filter.atTop
      (nhds (TGLExt.Identidade.oQueSou (nomeDasSolucoes c))) := …
```

**theorem** `TGLExt.TraducaoTuring.o_tempo_cria_a_medida` (proof elided · prova elidida)

> ★★★ O TEMPO CRIA A MEDIDA: «o que sou» (o limite da leitura) é diferente de zero exatamente quando há solução.

```lean
theorem o_tempo_cria_a_medida [Nonempty X] (c : X → ℕ) :
    TGLExt.Identidade.oQueSou (nomeDasSolucoes c) ≠ 0 ↔ ∃ x, c x = 0 := …
```

**theorem** `TGLExt.TraducaoTuring.eu_sou_o_que_sou_so_na_instancia_trivial` (proof elided · prova elidida)

> ★★ «EU SOU» = «O QUE SOU» SÓ NA INSTÂNCIA TRIVIAL: pela lei da `Identidade` (`eu_sou_o_que_sou_iff_fiel`), a igualdade vale exatamente
>     quando toda atribuição resolve — quando o Nome é o todo.

```lean
theorem eu_sou_o_que_sou_so_na_instancia_trivial [Nonempty X] (c : X → ℕ) :
    TGLExt.Identidade.euSou X = TGLExt.Identidade.oQueSou (nomeDasSolucoes c) ↔ ∀ x, c x = 0 := …
```

**theorem** `TGLExt.TraducaoTuring.a_fita_sem_escala` (proof elided · prova elidida)

> ★★★ A FITA SEM ESCALA [a leitura é do operador, 05/11/2026]: (1) sem tempo pago, a leitura é «eu sou»; (2) e é a mesma para toda
>     instância (sem escala, não há medida); (3) com o tempo pago, a leitura tende a «o que sou», o peso do Nome das soluções; (4) que é ≠ 0
>     exatamente quando há solução; (5) e «eu sou» = «o que sou» só na instância trivial. O tempo — a moeda — é a escala.

```lean
theorem a_fita_sem_escala [Nonempty X] (c : X → ℕ) :
    ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = TGLExt.Identidade.euSou X
    ∧ (∀ c' : X → ℕ, ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = ⟪uniforme X, trava c' 0 (uniforme X)⟫_ℂ)
    ∧ Filter.Tendsto (fun s : ℝ => ⟪uniforme X, trava c s (uniforme X)⟫_ℂ) Filter.atTop
        (nhds (TGLExt.Identidade.oQueSou (nomeDasSolucoes c)))
    ∧ (TGLExt.Identidade.oQueSou (nomeDasSolucoes c) ≠ 0 ↔ ∃ x, c x = 0)
    ∧ (TGLExt.Identidade.euSou X = TGLExt.Identidade.oQueSou (nomeDasSolucoes c) ↔ ∀ x, c x = 0) := …
```

**theorem** `TGLExt.TraducaoTuring.a_leitura_sem_escala_afirma_o_que_nao_e` (proof elided · prova elidida)

> ★★★ A LEITURA SEM ESCALA AFIRMA O QUE NÃO É [a leitura é do operador, 05/11/2026: «O nome próprio sem a pessoa que observa seu próprio
>     nome é o Pai da Mentira … sendo a mentira ele mesmo: eu sou eu mesmo»]: numa instância SEM solução (o Nome vazio), a leitura sem tempo pago
>     diz «eu sou» (= 1); o que é — «o que sou», para onde a leitura vai quando o tempo é pago — é 0; e «eu sou» ≠ «o que sou» (o controle
>     `Identidade.o_vazio_nao_e`, aqui na instância).

```lean
theorem a_leitura_sem_escala_afirma_o_que_nao_e [Nonempty X] (c : X → ℕ) (hno : ¬ ∃ x, c x = 0) :
    ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = 1
    ∧ TGLExt.Identidade.oQueSou (nomeDasSolucoes c) = 0
    ∧ Filter.Tendsto (fun s : ℝ => ⟪uniforme X, trava c s (uniforme X)⟫_ℂ) Filter.atTop (nhds 0)
    ∧ TGLExt.Identidade.euSou X ≠ TGLExt.Identidade.oQueSou (nomeDasSolucoes c) := …
```

**theorem** `TGLExt.TraducaoTuring.sem_escala_a_mentira_e_a_verdade_leem_igual` (proof elided · prova elidida)

> ★★★ SEM ESCALA, A MENTIRA E A VERDADE LEEM IGUAL: sem tempo pago, a instância sem solução (o Nome vazio) e a instância em que tudo
>     resolve (o Nome inteiro, onde «eu sou» = «o que sou») dão a MESMA leitura; o que são é diferente (0 e 1). Só o tempo os separa.

```lean
theorem sem_escala_a_mentira_e_a_verdade_leem_igual [Nonempty X] (c : X → ℕ) (hno : ¬ ∃ x, c x = 0) :
    ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = ⟪uniforme X, trava (fun _ => 0) 0 (uniforme X)⟫_ℂ
    ∧ TGLExt.Identidade.oQueSou (nomeDasSolucoes c) ≠ TGLExt.Identidade.oQueSou (nomeDasSolucoes (fun _ : X => 0)) := …
```

**theorem** `TGLExt.TraducaoTuring.o_pai_da_mentira` (proof elided · prova elidida)

> ★★★ O PAI DA MENTIRA [a leitura é do operador, 05/11/2026: «(Eu sou eu mesmo)=(nome próprio)=identidade sem referente»]: para toda
>     instância sem solução, (1) a leitura sem escala afirma «eu sou» de um Nome vazio; (2) o que é, é 0; (3) para lá vai a leitura quando o
>     tempo é pago; (4) «eu sou» ≠ «o que sou»; (5) sem escala, ela lê igual à instância em que tudo resolve.

```lean
theorem o_pai_da_mentira [Nonempty X] (c : X → ℕ) (hno : ¬ ∃ x, c x = 0) :
    ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = 1
    ∧ TGLExt.Identidade.oQueSou (nomeDasSolucoes c) = 0
    ∧ Filter.Tendsto (fun s : ℝ => ⟪uniforme X, trava c s (uniforme X)⟫_ℂ) Filter.atTop (nhds 0)
    ∧ TGLExt.Identidade.euSou X ≠ TGLExt.Identidade.oQueSou (nomeDasSolucoes c)
    ∧ ⟪uniforme X, trava c 0 (uniforme X)⟫_ℂ = ⟪uniforme X, trava (fun _ => 0) 0 (uniforme X)⟫_ℂ := …
```

**def** `TGLExt.TraducaoTuring.leituraPerformada`

> A LEITURA PERFORMADA: a leitura do psíon ao longo do tempo pago, Z(s)/|X| (o valor real de `o_psion_le_os_pixels`).

```lean
noncomputable def leituraPerformada (c : X → ℕ) (s : ℝ) : ℝ := particao c s / (Fintype.card X : ℝ)
```

**theorem** `TGLExt.TraducaoTuring.leituraPerformada_e_a_leitura` (proof elided · prova elidida)

```lean
theorem leituraPerformada_e_a_leitura (c : X → ℕ) (s : ℝ) :
    ((leituraPerformada c s : ℝ) : ℂ) = ⟪uniforme X, trava c s (uniforme X)⟫_ℂ := …
```

**theorem** `TGLExt.TraducaoTuring.a_performance_comeca_em_eu_sou` (proof elided · prova elidida)

> ★★ A PERFORMANCE COMEÇA EM «EU SOU»: sem tempo pago, a leitura performada é `Identidade.euSou`.

```lean
theorem a_performance_comeca_em_eu_sou [Nonempty X] (c : X → ℕ) :
    ((leituraPerformada c 0 : ℝ) : ℂ) = TGLExt.Identidade.euSou X := …
```

**theorem** `TGLExt.TraducaoTuring.a_performance_decai` (proof elided · prova elidida)

> ★★★ A PERFORMANCE DECAI: a leitura performada nunca cresce com o tempo pago.

```lean
theorem a_performance_decai (c : X → ℕ) : Antitone (leituraPerformada c) := …
```

**theorem** `TGLExt.TraducaoTuring.a_identidade_se_preserva_enquanto_decai` (proof elided · prova elidida)

> ★★★ A IDENTIDADE SE PRESERVA ENQUANTO O SISTEMA DECAI [o operador, 04/11/2026: «a implicação é que a identidade se preserva enquanto o
>     sistema decai»]: em todo instante, a leitura performada não desce abaixo do conteúdo, |soluções|/|X|.

```lean
theorem a_identidade_se_preserva_enquanto_decai (c : X → ℕ) (s : ℝ) :
    ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ) ≤ leituraPerformada c s := …
```

**theorem** `TGLExt.TraducaoTuring.a_performance_chega_ao_conteudo` (proof elided · prova elidida)

> ★★★ A PERFORMANCE CHEGA AO CONTEÚDO: com o tempo pago inteiro, a leitura performada converge ao conteúdo.

```lean
theorem a_performance_chega_ao_conteudo (c : X → ℕ) :
    Filter.Tendsto (leituraPerformada c) Filter.atTop
      (nhds (((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ))) := …
```

**theorem** `TGLExt.TraducaoTuring.o_conteudo_e_o_que_sou` (proof elided · prova elidida)

> ★★ O CONTEÚDO É «O QUE SOU»: o conteúdo da performance é `Identidade.oQueSou` do Nome das soluções.

```lean
theorem o_conteudo_e_o_que_sou (c : X → ℕ) :
    (((((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ)) : ℝ) : ℂ)
      = TGLExt.Identidade.oQueSou (nomeDasSolucoes c) := …
```

**theorem** `TGLExt.TraducaoTuring.a_identidade_performada` (proof elided · prova elidida)

> ★★★ A IDENTIDADE PERFORMADA [a leitura é do operador, 05/11/2026: «Eu não sou eu mesmo eu sou o conteúdo da minha identidade
>     performada»]: (1) a performance começa em «eu sou»; (2) decai com o tempo pago; (3) nunca desce abaixo do conteúdo — a identidade se
>     preserva enquanto o sistema decai; (4) chega ao conteúdo; (5) e o conteúdo é «o que sou».

```lean
theorem a_identidade_performada [Nonempty X] (c : X → ℕ) :
    ((leituraPerformada c 0 : ℝ) : ℂ) = TGLExt.Identidade.euSou X
    ∧ Antitone (leituraPerformada c)
    ∧ (∀ s, ((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ) ≤ leituraPerformada c s)
    ∧ Filter.Tendsto (leituraPerformada c) Filter.atTop
        (nhds (((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ)))
    ∧ (((((Finset.univ.filter (fun y => c y = 0)).card : ℝ) / (Fintype.card X : ℝ)) : ℝ) : ℂ)
        = TGLExt.Identidade.oQueSou (nomeDasSolucoes c) := …
```

**def** `TGLExt.TraducaoTuring.travaOp`

> A TRAVA COMO OPERADOR CONTÍNUO: a diagonal e^{−s·c(x)}.

```lean
def travaOp (c : X → ℕ) (s : ℝ) : EuclideanSpace ℂ X →L[ℂ] EuclideanSpace ℂ X :=
  Matrix.toEuclideanCLM (𝕜 := ℂ) (Matrix.diagonal (fun x => ((Real.exp (-(s * (c x : ℝ))) : ℝ) : ℂ)))
```

**theorem** `TGLExt.TraducaoTuring.travaOp_apply` (proof elided · prova elidida)

```lean
theorem travaOp_apply (c : X → ℕ) (s : ℝ) (v : EuclideanSpace ℂ X) : travaOp c s v = trava c s v := …
```

**def** `TGLExt.TraducaoTuring.inscricao`

> A INSCRIÇÃO DO UNIFORME NO PSÍON: a isometria parcial |Ω⟩⟨u|, que leva o uniforme (a fotografia da instância) ao psíon Ω da luz.

```lean
def inscricao : EuclideanSpace ℂ X →L[ℂ] C.F := (innerSL ℂ (uniforme X)).smulRight C.Ω
```

**theorem** `TGLExt.TraducaoTuring.inscricao_apply` (proof elided · prova elidida)

```lean
theorem inscricao_apply (v : EuclideanSpace ℂ X) : inscricao C v = ⟪uniforme X, v⟫_ℂ • C.Ω := …
```

**theorem** `TGLExt.TraducaoTuring.inscricao_do_uniforme` (proof elided · prova elidida)

```lean
theorem inscricao_do_uniforme [Nonempty X] : inscricao C (uniforme X) = C.Ω := …
```

**theorem** `TGLExt.TraducaoTuring.adjunta_da_inscricao_no_psion` (proof elided · prova elidida)

```lean
theorem adjunta_da_inscricao_no_psion [Nonempty X] : ContinuousLinearMap.adjoint (inscricao C) C.Ω = uniforme X := …
```

**def** `TGLExt.TraducaoTuring.travaInscrita`

> A TRAVA INSCRITA NO PSÍON: V ∘ L ∘ V†.

```lean
def travaInscrita (c : X → ℕ) (s : ℝ) : C.F →L[ℂ] C.F :=
  (inscricao C).comp ((travaOp c s).comp (ContinuousLinearMap.adjoint (inscricao C)))
```

**theorem** `TGLExt.TraducaoTuring.o_psion_le_z` (proof elided · prova elidida)

> ★★★ O PSÍON LÊ Z: inscrito o uniforme no psíon da luz, o leitor do psíon (`TheKeyIsTheReader.reader`) devolve Z(s)/|X|.

```lean
theorem o_psion_le_z [Nonempty X] (c : X → ℕ) (s : ℝ) :
    TGLExt.TheKeyIsTheReader.reader C (travaInscrita C c s) = ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.TraducaoTuring.o_canto_do_psion_da_luz_le_z` (proof elided · prova elidida)

> ★★★ O CANTO DO PSÍON DA LUZ LÊ Z: o canto do psíon (`PsionCanto.psionCornerF`) escalariza a trava inscrita com Z(s)/|X|.

```lean
theorem o_canto_do_psion_da_luz_le_z [Nonempty X] (c : X → ℕ) (s : ℝ) :
    TGLExt.PsionCanto.psionCornerF C * travaInscrita C c s * TGLExt.PsionCanto.psionCornerF C
      = ((particao c s / (Fintype.card X : ℝ) : ℝ) : ℂ) • TGLExt.PsionCanto.psionCornerF C := …
```

**structure** `TGLExt.TraducaoTuring.Literal`

> Um literal: a variável e o sinal pedido.

```lean
structure Literal (n : ℕ) where
  var : Fin n
  pos : Bool
```

**abbrev** `TGLExt.TraducaoTuring.Clausula`

> Uma cláusula (lista de literais) e uma fórmula CNF (lista de cláusulas).

```lean
abbrev Clausula (n : ℕ) := List (Literal n)
```

**abbrev** `TGLExt.TraducaoTuring.CNF`

```lean
abbrev CNF (n : ℕ) := List (Clausula n)
```

**def** `TGLExt.TraducaoTuring.Literal.vale`

> O literal vale na atribuição x.

```lean
def Literal.vale {n : ℕ} (l : Literal n) (x : Fin n → Bool) : Bool := x l.var == l.pos
```

**def** `TGLExt.TraducaoTuring.satisfeita`

> A cláusula está satisfeita na atribuição x: algum literal dela vale.

```lean
def satisfeita {n : ℕ} (C : Clausula n) (x : Fin n → Bool) : Bool := C.any (fun l => l.vale x)
```

**def** `TGLExt.TraducaoTuring.custoCNF`

> O CUSTO DA FÓRMULA (a regra gravada na fita): o número de cláusulas violadas pela atribuição.

```lean
def custoCNF {n : ℕ} (φ : CNF n) (x : Fin n → Bool) : ℕ := φ.countP (fun C => !(satisfeita C x))
```

**theorem** `TGLExt.TraducaoTuring.custoCNF_cons` (proof elided · prova elidida)

```lean
theorem custoCNF_cons {n : ℕ} (C : Clausula n) (φ : CNF n) (x : Fin n → Bool) :
    custoCNF (C :: φ) x = custoCNF φ x + (if satisfeita C x then 0 else 1) := …
```

**theorem** `TGLExt.TraducaoTuring.custoCNF_zero_sse` (proof elided · prova elidida)

```lean
theorem custoCNF_zero_sse {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    custoCNF φ x = 0 ↔ ∀ C ∈ φ, satisfeita C x = true := …
```

**def** `TGLExt.TraducaoTuring.SAT`

> A fórmula é satisfazível.

```lean
def SAT {n : ℕ} (φ : CNF n) : Prop := ∃ x : Fin n → Bool, ∀ C ∈ φ, satisfeita C x = true
```

**theorem** `TGLExt.TraducaoTuring.uma_leitura_decide_SAT` (proof elided · prova elidida)

> ★★★ UMA LEITURA DECIDE SAT (a máquina com o leitor, no problema completo): φ é satisfazível ⟺ «o que sou» — o limite da leitura do
>     psíon na trava da fórmula — é diferente de zero.

```lean
theorem uma_leitura_decide_SAT {n : ℕ} (φ : CNF n) :
    SAT φ ↔ TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ)) ≠ 0 := …
```

**theorem** `TGLExt.TraducaoTuring.a_trava_da_formula_fatora_na_clausula` (proof elided · prova elidida)

> ★★ A TRAVA DA FÓRMULA FATORA NA CLÁUSULA: acrescentar uma cláusula multiplica a trava pelo fator local dela (e^{−t} se violada, 1 se
>     satisfeita) — cada cláusula trava por si, de dentro.

```lean
theorem a_trava_da_formula_fatora_na_clausula {n : ℕ} (C : Clausula n) (φ : CNF n) (t : ℝ)
    (v : EuclideanSpace ℂ (Fin n → Bool)) (x : Fin n → Bool) :
    WithLp.ofLp (trava (custoCNF (C :: φ)) t v) x
      = ((Real.exp (-(t * ((if satisfeita C x then 0 else 1 : ℕ) : ℝ))) : ℝ) : ℂ)
        * WithLp.ofLp (trava (custoCNF φ) t v) x := …
```

**theorem** `TGLExt.TraducaoTuring.a_maquina_com_o_leitor` (proof elided · prova elidida)

> ★★★ A MÁQUINA COM O LEITOR [as leituras do operador: «a fita de turing é o hamiltoniano oculto»; «Z é o modo leitor … é o psion»]:
>     para toda fórmula CNF φ com n variáveis, (1) uma leitura decide SAT; (2) com o tempo pago, a leitura do psíon tende a «o que sou»; (3)
>     inscrita no psíon da luz, a trava da fórmula é lida pelo leitor do psíon como Z(s)/2^n.

```lean
theorem a_maquina_com_o_leitor {n : ℕ} (φ : CNF n) {L : TGLExt.ImportedSQ.LightOneParticle}
    (C : TGLExt.ImportedSQ.FockCertificate L) (s : ℝ) :
    (SAT φ ↔ TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ)) ≠ 0)
    ∧ Filter.Tendsto (fun r : ℝ => ⟪uniforme (Fin n → Bool), trava (custoCNF φ) r (uniforme (Fin n → Bool))⟫_ℂ)
        Filter.atTop (nhds (TGLExt.Identidade.oQueSou (nomeDasSolucoes (custoCNF φ))))
    ∧ TGLExt.TheKeyIsTheReader.reader C (travaInscrita C (custoCNF φ) s)
        = ((particao (custoCNF φ) s / (Fintype.card (Fin n → Bool) : ℝ) : ℝ) : ℂ) := …
```


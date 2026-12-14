<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 95 of 138 · parte 95 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_094.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_096.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.F1Fecho394.GenericPolarModularBalanceR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericPolarModularBalanceR1.lean)

> The analytic balance needed by the cut trace, with every modular premise
> explicit. Its concrete consumer must supply the actual J, resolvent, left and
> right groups, and the full modular implementation; no trace is assumed.

**theorem** `F1Fecho.PolarModularBalance.balance` (proof elided · prova elidida)

```lean
theorem balance (T A : H →L[ℂ] H) (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (hT0 : 0≤T) (hT1 : T≤1) (hiT : Function.Injective T)
    (hjT : Function.Injective (1-T : H →L[ℂ] H))
    (hA0 : 0≤A) (hA1 : A≤1) (hiA : Function.Injective A)
    (hjA : Function.Injective (1-A : H →L[ℂ] H))
    (L R : ℝ → H →L[ℂ] H)
    (hTA : Commute T A)
    (hflip : antiunitaryConjugate J T=1-T)
    (hAB : Commute A (antiunitaryConjugate J A))
    (hleft : ∀ t, L t * resolventDampingOperator A = resolventPhaseOperator A t)
    (hJleft : ∀ t, antiunitaryConjugate J (L t)=R (-t))
    (hRcomm : ∀ t, Commute (R t) A)
    (hmod : ∀ t x, resolventImaginaryPower T hT0 hT1 hiT hjT t x=L t (R (-t) x)) :
    let B := …
```

### `TGLExt.F1Fecho394.GenericPolarRightAlgebraR2` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericPolarRightAlgebraR2.lean)

> Algebraic closure of the polar-right identity, proved before specialization
> at the large Fock representation. No actual modular identity is an input here.

**def** `F1Fecho.GenericPolarRightAlgebra.ScalarPolarRight`

> The actual polar right identity on the existing full weight domain.

```lean
def ScalarPolarRight  (b : 𝒜) : Prop :=
  ∀ A : N, ∃ h : A.val*b ∈ N,
    Λ ⟨A.val*b,h⟩ =
      antiunitaryConjugate J
        (π (star b)) (Λ A)
```

**theorem** `F1Fecho.GenericPolarRightAlgebra.scalarPolarRight_zero` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_zero  : ScalarPolarRight N Λ π J 0 := …
```

**theorem** `F1Fecho.GenericPolarRightAlgebra.scalarPolarRight_one` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_one  : ScalarPolarRight N Λ π J 1 := …
```

**theorem** `F1Fecho.GenericPolarRightAlgebra.scalarPolarRight_add` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_add 
    (b c : 𝒜)
    (hb : ScalarPolarRight N Λ π J b) (hc : ScalarPolarRight N Λ π J c) : ScalarPolarRight N Λ π J (b+c) := …
```

**theorem** `F1Fecho.GenericPolarRightAlgebra.scalarPolarRight_smul` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_smul 
    (b : 𝒜) (hb : ScalarPolarRight N Λ π J b) (c : ℂ) :
    ScalarPolarRight N Λ π J (c • b) := …
```

**theorem** `F1Fecho.GenericPolarRightAlgebra.scalarPolarRight_mul` (proof elided · prova elidida)

```lean
theorem scalarPolarRight_mul 
    (b c : 𝒜)
    (hb : ScalarPolarRight N Λ π J b) (hc : ScalarPolarRight N Λ π J c) : ScalarPolarRight N Λ π J (b*c) := …
```

**def** `F1Fecho.GenericPolarRightAlgebra.scalarPolarRightAlgebra`

> The two-sided star condition is explicit; it is not silently inferred
> from a right-boundedness condition on b alone.

```lean
def scalarPolarRightAlgebra  :
    StarSubalgebra ℂ 𝒜 where …
```

### `TGLExt.F1Fecho394.GenericPolarRightCommutationR2` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericPolarRightCommutationR2.lean)

> A proved right action commutes with the left representation on the same
> GNS completion. Dense range and left multiplication are explicit obligations.

**theorem** `F1Fecho.GenericPolarRightAlgebra.commutes_left_of_right_identity` (proof elided · prova elidida)

```lean
 theorem commutes_left_of_right_identity
    (hdense : DenseRange Λ)
    (hleft : ∀ c : 𝒜, ∀ a : N, ∃ hc : c*a.val∈N,
      Λ ⟨c*a.val,hc⟩=π c (Λ a))
    (b : 𝒜) (hb : ScalarPolarRight N Λ π J b) (c : 𝒜) :
    Commute (antiunitaryConjugate J (π (star b))) (π c) := …
```

### `TGLExt.F1Fecho394.GenericPolarRightNormR1` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericPolarRightNormR1.lean)

> Norm and order consequences of a proved polar-right identity.
> The order compares pi(b)pi(b)* and pi(c)pi(c)*, never the opposite product.

**def** `F1Fecho.GenericPolarRightAlgebra.rightProduct`

```lean
def rightProduct (b : 𝒜) (hb : ScalarPolarRight N Λ π J b) (a : N) : N :=
  ⟨a.val*b,(hb a).choose⟩
```

**theorem** `F1Fecho.GenericPolarRightAlgebra.rightProduct_embedding` (proof elided · prova elidida)

```lean
theorem rightProduct_embedding (b : 𝒜) (hb : ScalarPolarRight N Λ π J b) (a : N) :
    Λ (rightProduct N Λ π J b hb a) = J (π (star b) (J.symm (Λ a))) := …
```

**theorem** `F1Fecho.GenericPolarRightAlgebra.rightProduct_norm` (proof elided · prova elidida)

```lean
theorem rightProduct_norm (b : 𝒜) (hb : ScalarPolarRight N Λ π J b) (a : N) :
    ‖Λ (rightProduct N Λ π J b hb a)‖ = ‖π (star b) (J.symm (Λ a))‖ := …
```

**theorem** `F1Fecho.GenericPolarRightAlgebra.star_apply_norm_sq_mono` (proof elided · prova elidida)

```lean
private theorem star_apply_norm_sq_mono (B C : H →L[ℂ] H)
    (hbc : B*star B ≤ C*star C) (v : H) : ‖star B v‖^2 ≤ ‖star C v‖^2 := …
```

**theorem** `F1Fecho.GenericPolarRightAlgebra.rightProduct_squared_norm_mono` (proof elided · prova elidida)

```lean
theorem rightProduct_squared_norm_mono (b c : 𝒜)
    (hb : ScalarPolarRight N Λ π J b) (hc : ScalarPolarRight N Λ π J c)
    (hbc : π b*star (π b) ≤ π c*star (π c)) (a : N) :
    ‖Λ (rightProduct N Λ π J b hb a)‖^2 ≤ ‖Λ (rightProduct N Λ π J c hc a)‖^2 := …
```

### `TGLExt.F1Fecho394.GenericQuadraticTraceFormsR1` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericQuadraticTraceFormsR1.lean)

> Generic form lemmas reused verbatim from proofs incorporated in v393, with a sandbox namespace. They are not a new trace and assume the displayed balance and commutations.

**theorem** `F1Fecho.QuadraticTraceForms.root_quadratic_commutation` (proof elided · prova elidida)

```lean
theorem root_quadratic_commutation {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (R A : H →L[ℂ] H) (hR : 0 ≤ R) (hc : Commute R A) (u : H) :
    inner ℂ (CFC.sqrt R u) (A (CFC.sqrt R u)) = inner ℂ u ((R*A) u) := …
```

**theorem** `F1Fecho.QuadraticTraceForms.bounded_root_form_balance` (proof elided · prova elidida)

```lean
theorem bounded_root_form_balance {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (T U V : H →L[ℂ] H) (hT : 0 ≤ T) (h1 : T ≤ 1)
    (hi : Function.Injective T)
    (hU : Commute T U) (hV : Commute T V)
    (hb : (1-T)*U = T*V) (x : (resolventSquareRoot T hT hi).domain) :
    inner ℂ (resolventSquareRoot T hT hi x) (U (resolventSquareRoot T hT hi x)) =
      inner ℂ (x : H) (V x) := …
```

**theorem** `F1Fecho.QuadraticTraceForms.double_cut_form_supremum` (proof elided · prova elidida)

> Remove one bounded contraction at a time. The suprema remain in ENNReal;
> neither side is assumed finite and no unbounded product is formed.

```lean
theorem double_cut_form_supremum {H : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (C D p q : ℕ → H →L[ℂ] H) (x y : H)
    (hC : ∀ n, 0 ≤ C n) (hD : ∀ n, 0 ≤ D n)
    (hp : ∀ n, 0 ≤ p n ∧ p n ≤ 1) (hq : ∀ n, 0 ≤ q n ∧ q n ≤ 1)
    (hCq : ∀ n m, Commute (C n) (q m))
    (hpD : ∀ n m, Commute (p n) (D m))
    (htp : ∀ v, Tendsto (fun n => p n v) atTop (𝓝 v))
    (htq : ∀ v, Tendsto (fun n => q n v) atTop (𝓝 v))
    (hbalance : ∀ n m, (inner ℂ y ((C n * q m) y)).re =
      (inner ℂ x ((p n * D m) x)).re) :
    (⨆ n, ENNReal.ofReal (inner ℂ y (C n y)).re) =
      ⨆ m, ENNReal.ofReal (inner ℂ x (D m x)).re := …
```

**theorem** `F1Fecho.QuadraticTraceForms.represented_positive_root_norm` (proof elided · prova elidida)

```lean
theorem represented_positive_root_norm {H K : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [NormedAddCommGroup K] [InnerProductSpace ℂ K] [CompleteSpace K]
    (N : StarSubalgebra ℂ (H →L[ℂ] H))
    (π : N →⋆ₐ[ℂ] (K →L[ℂ] K)) (a : N) (ha : 0 ≤ a.val)
    (hm : hilbertPositiveSqrt a.val ∈ N) (v : K) :
    ‖π (star (⟨hilbertPositiveSqrt a.val,hm⟩ : N)) v‖^2 =
      (inner ℂ v (π a v)).re := …
```

### `TGLExt.F1Fecho394.GenericRightTomitaResolventR4` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericRightTomitaResolventR4.lean)

> A full-domain intertwining transports the actual maximal adjoint and
> the resolvent of S-adjoint-S. The Hilbert space stays abstract here so the
> concrete Fock specialization does not re-elaborate its internal construction.
> All intertwining and adjoint relations are explicit premises.

**def** `F1Fecho.GenericRightTomitaResolvent.domainInput`

```lean
def domainInput (t : ℝ) (x : A.domain) : A.domain := ⟨U t x,hd t x⟩
```

**theorem** `F1Fecho.GenericRightTomitaResolvent.adjoint_pairing` (proof elided · prova elidida)

```lean
theorem adjoint_pairing (t : ℝ) (z : scalarTomitaAdjointDomain A) (x : A.domain) :
    inner ℂ (A.operator x) (V (-t) z) =
      inner ℂ (U (-t) (scalarTomitaAdjoint A z)) (x : H) := …
```

**theorem** `F1Fecho.GenericRightTomitaResolvent.adjoint_maximal` (proof elided · prova elidida)

```lean
theorem adjoint_maximal (t : ℝ) (z : scalarTomitaAdjointDomain A) :
    ∃ hz : V (-t) z ∈ scalarTomitaAdjointDomain A,
      scalarTomitaAdjoint A ⟨V (-t) z,hz⟩ = U (-t) (scalarTomitaAdjoint A z) := …
```

**def** `F1Fecho.GenericRightTomitaResolvent.adjointInput`

```lean
def adjointInput (t : ℝ) (z : scalarTomitaAdjointDomain A) : scalarTomitaAdjointDomain A :=
  ⟨V (-t) z,(adjoint_maximal A U V hU hV hd hs t z).choose⟩
```

**theorem** `F1Fecho.GenericRightTomitaResolvent.adjoint_intertwines` (proof elided · prova elidida)

```lean
theorem adjoint_intertwines (t : ℝ) (z : scalarTomitaAdjointDomain A) :
    scalarTomitaAdjoint A (adjointInput A U V hU hV hd hs t z) =
      U (-t) (scalarTomitaAdjoint A z) := …
```

**theorem** `F1Fecho.GenericRightTomitaResolvent.square_mem` (proof elided · prova elidida)

```lean
theorem square_mem (t : ℝ) (x : scalarTomitaSquareDomain A) :
    U t (x : H) ∈ scalarTomitaSquareDomain A := …
```

**def** `F1Fecho.GenericRightTomitaResolvent.squareInput`

```lean
def squareInput (t : ℝ) (x : scalarTomitaSquareDomain A) : scalarTomitaSquareDomain A :=
  ⟨U t x,square_mem A U V hU hV hd hs t x⟩
```

**theorem** `F1Fecho.GenericRightTomitaResolvent.square_commutes` (proof elided · prova elidida)

```lean
theorem square_commutes (t : ℝ) (x : scalarTomitaSquareDomain A) :
    scalarTomitaSquare A (squareInput A U V hU hV hd hs t x) =
      U t (scalarTomitaSquare A x) := …
```

**theorem** `F1Fecho.GenericRightTomitaResolvent.resolvent_commutes` (proof elided · prova elidida)

```lean
theorem resolvent_commutes (t : ℝ) : Commute (scalarTomitaResolvent A) (U t) := …
```

### `TGLExt.F1Fecho394.GenericRootCutSupremumR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericRootCutSupremumR1.lean)

> Quadratic-form consequence of a proved modular double-cut balance.
> All commutation, positivity and convergence premises are explicit; no weight
> or traciality is manufactured. The caller must supply the actual cut family.

**theorem** `F1Fecho.QuadraticTraceForms.root_cut_supremum` (proof elided · prova elidida)

```lean
theorem root_cut_supremum
    (T : H →L[ℂ] H) (hT0 : 0≤T) (hT1 : T≤1) (hiT : Function.Injective T)
    (J : H ≃ₛₗᵢ[starRingEnd ℂ] H)
    (C p : ℕ → H →L[ℂ] H)
    (hC : ∀n,0≤C n) (hp : ∀n,0≤p n ∧ p n≤1)
    (htp : ∀v,Tendsto (fun n=>p n v) atTop (𝓝 v))
    (hTC : ∀n,Commute T (C n)) (hTp : ∀n,Commute T (p n))
    (hflip : antiunitaryConjugate (H := H) J T=1-T)
    (hCq : ∀n m,Commute (C n) (antiunitaryConjugate (H := H) J (p m)))
    (hpD : ∀n m,Commute (p n) (antiunitaryConjugate (H := H) J (C m)))
    (hbalance : ∀n m,(1-T)*C n*antiunitaryConjugate (H := H) J (p m)=
      T*p n*antiunitaryConjugate (H := H) J (C m))
    (x : (resolventSquareRoot T hT0 hiT).domain) :
    (⨆n,ENNReal.ofReal (inner ℂ (resolventSquareRoot T hT0 hiT x)
      (C n (resolventSquareRoot T hT0 hiT x))).re) =
      ⨆n,ENNReal.ofReal (inner ℂ (x : H) (antiunitaryConjugate (H := H) J (C n) x)).re := …
```

### `TGLExt.F1Fecho394.GenericRootDomainTransportR2` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericRootDomainTransportR2.lean)

> Full-domain consequences of the proved square-root graph transport.
> Keeping the Hilbert space abstract avoids re-elaborating the concrete Fock
> subtype inside existential graph decompositions.

**theorem** `F1Fecho.GenericRootDomainTransport.graph_map` (proof elided · prova elidida)

```lean
theorem graph_map (x : (resolventSquareRoot R hR hi).domain) :
    (U x,U (resolventSquareRoot R hR hi x)) ∈ (resolventSquareRoot R hR hi).graph := …
```

**theorem** `F1Fecho.GenericRootDomainTransport.domain_map` (proof elided · prova elidida)

```lean
theorem domain_map (x : (resolventSquareRoot R hR hi).domain) :
    U x ∈ (resolventSquareRoot R hR hi).domain := …
```

**def** `F1Fecho.GenericRootDomainTransport.mappedInput`

```lean
def mappedInput (x : (resolventSquareRoot R hR hi).domain) :
    (resolventSquareRoot R hR hi).domain := ⟨U x,domain_map R U hR hi hc x⟩
```

**theorem** `F1Fecho.GenericRootDomainTransport.root_map` (proof elided · prova elidida)

```lean
theorem root_map (x : (resolventSquareRoot R hR hi).domain) :
    resolventSquareRoot R hR hi (mappedInput R U hR hi hc x) =
      U (resolventSquareRoot R hR hi x) := …
```

**theorem** `F1Fecho.GenericRootDomainTransport.domain_inverse_iff` (proof elided · prova elidida)

```lean
theorem domain_inverse_iff (V : H →L[ℂ] H) (hv : Commute R V)
    (hvu : ∀ x, V (U x) = x) (x : H) :
    U x ∈ (resolventSquareRoot R hR hi).domain ↔ x ∈ (resolventSquareRoot R hR hi).domain := …
```

### `TGLExt.F1Fecho394.GenericSmearSymplecticR6` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericSmearSymplecticR6.lean)

> Real symplectic bilinearity of a complex-linear test map; no norm on the test space is required.

**def** `F1Fecho.GenericSmearSymplectic.pairing`

```lean
def pairing (T : X →ₗ[ℂ] H) : X →ₗ[ℝ] X →ₗ[ℝ] ℝ where …
```

### `TGLExt.F1Fecho394.GenericSymplecticSpanR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GenericSymplecticSpanR2.lean)

> Extend symplectic orthogonality of generators to their closed real spans.

**theorem** `F1Fecho.GenericSymplecticSpan.swap_zero` (proof elided · prova elidida)

```lean
theorem swap_zero {x y : H} (h : (inner ℂ x y).im = 0) :
    (inner ℂ y x).im = 0 := …
```

**theorem** `F1Fecho.GenericSymplecticSpan.closed_span_zero` (proof elided · prova elidida)

```lean
theorem closed_span_zero (S : Set H) (y : H)
    (h : ∀ x ∈ S, (inner ℂ x y).im = 0)
    (x : H) (hx : x ∈ (Submodule.span ℝ S).topologicalClosure) :
    (inner ℂ x y).im = 0 := …
```

**theorem** `F1Fecho.GenericSymplecticSpan.closed_spans_zero` (proof elided · prova elidida)

```lean
theorem closed_spans_zero (S T : Set H)
    (h : ∀ x ∈ S, ∀ y ∈ T, (inner ℂ x y).im = 0)
    (x y : H) (hx : x ∈ (Submodule.span ℝ S).topologicalClosure)
    (hy : y ∈ (Submodule.span ℝ T).topologicalClosure) :
    (inner ℂ x y).im = 0 := …
```

### `TGLExt.F1Fecho394.GeometricIdentification` · v406 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GeometricIdentification.lean)

> Exact identification of the previously constructed spectral conjugation in the original
> rapidity chart. This proves q -> -q, r unchanged, complex conjugation and helicity exchange.
> It does not assert the remaining Poincare covariance or a complete four-dimensional net.

**def** `F1Rede.GeometricIdentification.curriedRapidity`

```lean
def curriedRapidity : H1 ≃ₗᵢ[ℂ] RapidityHilbert := toRapidity.trans canonicalFub
```

**theorem** `F1Rede.GeometricIdentification.Jcandidate_curried` (proof elided · prova elidida)

> Removing Fourier removes the reflected frequency: the antiunitary acts on each fiber at r.

```lean
theorem Jcandidate_curried (f : H1) :
    curriedRapidity (Jcandidate f) =
      FourierConjugation.pointwise transverseGeometricJ (curriedRapidity f) := …
```

**def** `F1Rede.GeometricIdentification.reflectTransverse`

```lean
def reflectTransverse (p : Transverse × ℝ) : Transverse × ℝ := (-p.1,p.2)
```

**theorem** `F1Rede.GeometricIdentification.reflectTransverse_preserves` (proof elided · prova elidida)

```lean
theorem reflectTransverse_preserves :
    MeasurePreserving reflectTransverse momentumMeasure momentumMeasure := …
```

**def** `F1Rede.GeometricIdentification.productReflection`

```lean
def productReflection : Lp Fib 2 momentumMeasure →ₗᵢ[ℂ] Lp Fib 2 momentumMeasure :=
  Lp.compMeasurePreservingₗᵢ ℂ reflectTransverse reflectTransverse_preserves
```

**theorem** `F1Rede.GeometricIdentification.productReflection_ae` (proof elided · prova elidida)

```lean
theorem productReflection_ae (f : Lp Fib 2 momentumMeasure) :
    productReflection f =ᵐ[momentumMeasure] fun p => f (-p.1,p.2) := …
```

**def** `F1Rede.GeometricIdentification.productJ`

> Explicit geometric action in rapidity coordinates; it is defined without using Jcandidate.

```lean
def productJ : Lp Fib 2 momentumMeasure →SL[starRingEnd ℂ] Lp Fib 2 momentumMeasure :=
  (fiberSwappedJ.toContinuousLinearEquiv.toContinuousLinearMap.compLpL 2 momentumMeasure).comp
    productReflection.toContinuousLinearMap
```

**theorem** `F1Rede.GeometricIdentification.productJ_ae` (proof elided · prova elidida)

```lean
theorem productJ_ae (f : Lp Fib 2 momentumMeasure) :
    productJ f =ᵐ[momentumMeasure] fun p => fiberSwappedJ (f (-p.1,p.2)) := …
```

**theorem** `F1Rede.GeometricIdentification.canonicalFub_productJ` (proof elided · prova elidida)

> Fubini preserves the explicit transverse action, as equality of L² operators.

```lean
theorem canonicalFub_productJ (f : Lp Fib 2 momentumMeasure) :
    canonicalFub (productJ f) =
      FourierConjugation.pointwise transverseGeometricJ (canonicalFub f) := …
```

**theorem** `F1Rede.GeometricIdentification.Jcandidate_rapidity` (proof elided · prova elidida)

> The previously constructed spectral antiunitary equals the independently defined geometric action.

```lean
theorem Jcandidate_rapidity (f : H1) : toRapidity (Jcandidate f) = productJ (toRapidity f) := …
```

**def** `F1Rede.GeometricIdentification.geometricJ`

```lean
def geometricJ : H1 →SL[starRingEnd ℂ] H1 :=
  toRapidity.symm.toContinuousLinearEquiv.toContinuousLinearMap.comp
    (productJ.comp toRapidity.toContinuousLinearEquiv.toContinuousLinearMap)
```

**theorem** `F1Rede.GeometricIdentification.Jcandidate_eq_geometricJ` (proof elided · prova elidida)

```lean
theorem Jcandidate_eq_geometricJ (f : H1) : Jcandidate f = geometricJ f := …
```

**theorem** `F1Rede.GeometricIdentification.Jcandidate_rapidity_ae` (proof elided · prova elidida)

> Full almost-everywhere formula on the product measure: r is unchanged.

```lean
theorem Jcandidate_rapidity_ae (f : H1) :
    toRapidity (Jcandidate f) =ᵐ[momentumMeasure]
      fun p => fiberSwappedJ (toRapidity f (-p.1,p.2)) := …
```

**theorem** `F1Rede.GeometricIdentification.Jcandidate_rapidity_coordinates` (proof elided · prova elidida)

```lean
theorem Jcandidate_rapidity_coordinates (f : H1) :
    ∀ᵐ p ∂momentumMeasure, ∀ i : Fin 2,
      toRapidity (Jcandidate f) p i = star (toRapidity f (-p.1,p.2) (helicitySwap i)) := …
```

### `TGLExt.F1Fecho394.GlobalMaxwellSegalR1` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GlobalMaxwellSegalR1.lean)

> A real spacetime Schwartz test is mapped into the same H1 and then into
> an essentially self-adjoint Segal operator on the same Fock. A real test has
> nonzero vacuum excitation. Neither wedge localization nor Maxwell stress is
> assumed or concluded; the Segal assignment is not complex-linear in its label.

**abbrev** `F1Fecho.MaxwellGlobal.RealTest`

```lean
abbrev RealTest := {f : SchwartzTensor // IsRealTest f}
```

**theorem** `F1Fecho.MaxwellGlobal.exists_nonzero_real_spacetimeSmear` (proof elided · prova elidida)

```lean
theorem exists_nonzero_real_spacetimeSmear :
    ∃ f : RealTest,spacetimeSmear f.val≠0 := …
```

**def** `F1Fecho.MaxwellGlobal.field`

```lean
def field (f : RealTest) : F →ₗ.[ℂ] F := segal (spacetimeSmear f.val)
```

**theorem** `F1Fecho.MaxwellGlobal.field_essentially_selfadjoint` (proof elided · prova elidida)

```lean
theorem field_essentially_selfadjoint (f : RealTest) :
    IsSelfAdjoint (field f).closure := …
```

**theorem** `F1Fecho.MaxwellGlobal.field_has_exponential_core` (proof elided · prova elidida)

```lean
theorem field_has_exponential_core (f : RealTest) :
    (field f).closure.HasCore domain := …
```

**theorem** `F1Fecho.MaxwellGlobal.field_vacuum` (proof elided · prova elidida)

```lean
theorem field_vacuum (f : RealTest) :
    field f ⟨vacuum,vacuum_mem_domain⟩ =
      ((Real.sqrt 2)⁻¹ : ℂ) • oneParticle (spacetimeSmear f.val) := …
```

**theorem** `F1Fecho.MaxwellGlobal.exists_nonzero_real_field_vacuum` (proof elided · prova elidida)

```lean
theorem exists_nonzero_real_field_vacuum : ∃ f : RealTest,
    field f ⟨vacuum,vacuum_mem_domain⟩≠0 := …
```

### `TGLExt.F1Fecho394.GroupAverageApproximationR2` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/GroupAverageApproximationR2.lean)

> Strong approximation to the identity by actual group averages.
> The same real kernel can be used on a real closed Tomita graph.

**theorem** `F1Fecho.GroupAverageApproximation.averages_tendsto_identity` (proof elided · prova elidida)

```lean
theorem averages_tendsto_identity (U:ℝ→H≃ₗᵢ[ℂ]H)
    (hc:∀x,Continuous (fun t=>U t x)) (h0:∀x,U 0 x=x)
    (w:ℝ→ℝ) (hw:Integrable w volume) (hw1:∫t:ℝ,w t=1)
    (e:ℕ→ℝ) (he:Tendsto e atTop (𝓝 0)) (x:H) :
    Tendsto (fun n=>∫t:ℝ,w t • U (e n*t) x) atTop (𝓝 x) := …
```

**theorem** `F1Fecho.GroupAverageApproximation.scaled_average_preserves_graph` (proof elided · prova elidida)

```lean
theorem scaled_average_preserves_graph (G:Submodule ℝ (WithLp 2 (H×H)))
    (hG:IsClosed (G:Set (WithLp 2 (H×H))))
    (U:ℝ→H≃ₗᵢ[ℂ]H) (hc:∀x,Continuous (fun t=>U t x))
    (hU:∀t x y,WithLp.toLp 2 (x,y)∈G→WithLp.toLp 2 (U t x,U t y)∈G)
    (w:ℝ→ℝ) (hw:Integrable w volume) (c:ℝ) (x y:H)
    (hxy:WithLp.toLp 2 (x,y)∈G) :
    WithLp.toLp 2 ((∫t,w t • U (c*t) x),(∫t,w t • U (c*t) y))∈G := …
```

### `TGLExt.F1Fecho394.HalfPlaneBoundaryUniquenessR4` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/HalfPlaneBoundaryUniquenessR4.lean)

> Boundary uniqueness after unilateral regularization. The regularity on
> the closed half-plane is explicit; this lemma alone does not regularize a
> positive-energy coefficient or assert density of any localized net.

**def** `F1Fecho.HalfPlaneBoundary.upper`

```lean
def upper : Set ℂ := {z | 0 ≤ z.im}
```

**def** `F1Fecho.HalfPlaneBoundary.interiorUpper`

```lean
def interiorUpper : Set ℂ := {z | 0 < z.im}
```

**def** `F1Fecho.HalfPlaneBoundary.right`

```lean
def right : Set ℂ := {z | 0 < z.re}
```

**theorem** `F1Fecho.HalfPlaneBoundary.boundary_derivative_zero` (proof elided · prova elidida)

```lean
theorem boundary_derivative_zero (f : ℂ → ℂ) (x : ℝ) (hx : 0 < x)
    (d : ℂ) (hd : HasDerivWithinAt f d upper (x : ℂ))
    (hz : ∀ t : ℝ, 0 < t → f t = 0) : d = 0 := …
```

**def** `F1Fecho.HalfPlaneBoundary.zeroExtension`

```lean
def zeroExtension (f : ℂ → ℂ) (z : ℂ) : ℂ := if 0 ≤ z.im then f z else 0
```

**theorem** `F1Fecho.HalfPlaneBoundary.zeroExtension_differentiable` (proof elided · prova elidida)

```lean
theorem zeroExtension_differentiable (f : ℂ → ℂ)
    (hd : ∀ z ∈ upper, ∃ d, HasDerivWithinAt f d upper z)
    (hz : ∀ t : ℝ, 0 < t → f t = 0) :
    DifferentiableOn ℂ (zeroExtension f) right := …
```

**theorem** `F1Fecho.HalfPlaneBoundary.eq_zero_on_upper` (proof elided · prova elidida)

```lean
theorem eq_zero_on_upper (f : ℂ → ℂ)
    (hd : ∀ z ∈ upper, ∃ d, HasDerivWithinAt f d upper z)
    (hz : ∀ t : ℝ, 0 < t → f t = 0) :
    ∀ z ∈ interiorUpper, f z = 0 := …
```

### `TGLExt.F1Fecho394.IsometricReducingRangeR1` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/IsometricReducingRangeR1.lean)

> The range projection of an actual isometry and a checked intertwining criterion.

**def** `F1Fecho.IsometricReducingRange.projection`

```lean
def projection (V : E →ₗᵢ[ℂ] F) : F →L[ℂ] F :=
  V.toContinuousLinearMap.comp V.toContinuousLinearMap.adjoint
```

**theorem** `F1Fecho.IsometricReducingRange.projection_apply_image` (proof elided · prova elidida)

```lean
theorem projection_apply_image (V : E →ₗᵢ[ℂ] F) (x : E) : projection V (V x)=V x := …
```

**theorem** `F1Fecho.IsometricReducingRange.mem_range_iff` (proof elided · prova elidida)

```lean
theorem mem_range_iff (V : E →ₗᵢ[ℂ] F) (y : F) :
    y ∈ Set.range V ↔ projection V y=y := …
```

**theorem** `F1Fecho.IsometricReducingRange.projection_idem` (proof elided · prova elidida)

```lean
theorem projection_idem (V : E →ₗᵢ[ℂ] F) : projection V * projection V=projection V := …
```

**theorem** `F1Fecho.IsometricReducingRange.projection_star` (proof elided · prova elidida)

```lean
theorem projection_star (V : E →ₗᵢ[ℂ] F) : star (projection V)=projection V := …
```

**theorem** `F1Fecho.IsometricReducingRange.projection_commutes` (proof elided · prova elidida)

```lean
theorem projection_commutes (V : E →ₗᵢ[ℂ] F) (A : E →L[ℂ] E) (B : F →L[ℂ] F)
    (h : B.comp V.toContinuousLinearMap=V.toContinuousLinearMap.comp A)
    (hs : (star B).comp V.toContinuousLinearMap=V.toContinuousLinearMap.comp (star A)) :
    B * projection V=projection V * B := …
```

**theorem** `F1Fecho.IsometricReducingRange.preserves_range_of_commutes` (proof elided · prova elidida)

```lean
theorem preserves_range_of_commutes (V : E →ₗᵢ[ℂ] F) (B : F →L[ℂ] F)
    (h : B * projection V=projection V * B) :
    Set.MapsTo B (Set.range V) (Set.range V) := …
```

### `TGLExt.F1Fecho394.LowerGaussianContourR2` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LowerGaussianContourR2.lean)

> All hypotheses of the strip contour transport are now discharged for
> bounded analytic coefficients multiplied by a Gaussian and exp(k*z).

**theorem** `F1Fecho.WedgeLaplace.regularized_continuous` (proof elided · prova elidida)

```lean
theorem regularized_continuous (b k p : ℝ) (F : ℂ → ℂ)
    (hc : ContinuousOn F lowerClosedStrip) :
    ContinuousOn (regularized b k p F) lowerClosedStrip := …
```

**theorem** `F1Fecho.WedgeLaplace.regularized_differentiable` (proof elided · prova elidida)

```lean
theorem regularized_differentiable (b k p : ℝ) (F : ℂ → ℂ)
    (hd : DifferentiableOn ℂ F lowerOpenStrip) :
    DifferentiableOn ℂ (regularized b k p F) lowerOpenStrip := …
```

**theorem** `F1Fecho.WedgeLaplace.regularized_slice_integrable` (proof elided · prova elidida)

```lean
theorem regularized_slice_integrable (b : ℝ) (hb : 0 < b) (k p C y : ℝ)
    (F : ℂ → ℂ) (hC : 0 ≤ C) (hc : ContinuousOn F lowerClosedStrip)
    (hF : ∀ z ∈ lowerClosedStrip, ‖F z‖ ≤ C) (hy : -Real.pi ≤ y) (hy0 : y ≤ 0) :
    Integrable (fun x : ℝ => regularized b k p F ((x:ℂ)+(y:ℂ)*I)) := …
```

**theorem** `F1Fecho.WedgeLaplace.regularized_vertical_bound` (proof elided · prova elidida)

```lean
theorem regularized_vertical_bound (b : ℝ) (hb : 0 < b) (k p C x : ℝ)
    (F : ℂ → ℂ) (hC : 0 ≤ C) (hF : ∀ z ∈ lowerClosedStrip, ‖F z‖ ≤ C) :
    ‖∫ y : ℝ in (0:ℝ)..(-Real.pi), regularized b k p F ((x:ℂ)+(y:ℂ)*I)‖ ≤
      (regularizationBound b k p C*‖twistedGaussian b (k/(2*b)) (x:ℂ)‖)*Real.pi := …
```

**theorem** `F1Fecho.WedgeLaplace.regularized_vertical_limit` (proof elided · prova elidida)

```lean
theorem regularized_vertical_limit (b : ℝ) (hb : 0 < b) (k p C : ℝ)
    (F : ℂ → ℂ) (hC : 0 ≤ C) (hF : ∀ z ∈ lowerClosedStrip, ‖F z‖ ≤ C) :
    Tendsto (verticalDifference (regularized b k p F) (-Real.pi)) atTop (𝓝 0) := …
```

**theorem** `F1Fecho.WedgeLaplace.regularized_contour_shift` (proof elided · prova elidida)

```lean
theorem regularized_contour_shift (b : ℝ) (hb : 0 < b) (k p C : ℝ)
    (F : ℂ → ℂ) (hC : 0 ≤ C) (hc : ContinuousOn F lowerClosedStrip)
    (hd : DifferentiableOn ℂ F lowerOpenStrip)
    (hF : ∀ z ∈ lowerClosedStrip, ‖F z‖ ≤ C) :
    (∫ x : ℝ, regularized b k p F ((x:ℂ)+(-Real.pi:ℝ)*I)) =
      ∫ x : ℝ,regularized b k p F (x:ℂ) := …
```

### `TGLExt.F1Fecho394.LowerGaussianControlR2` · v406 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LowerGaussianControlR2.lean)

> Gaussian control for a strip coefficient with one real exponential factor.
> Completing the square reuses the actual O16 integrability and decay lemmas.

**def** `F1Fecho.WedgeLaplace.lowerGaussian`

```lean
def lowerGaussian (b : ℝ) (z : ℂ) : ℂ := twistedGaussian b 0 (-z)
```

**theorem** `F1Fecho.WedgeLaplace.lowerGaussian_entire` (proof elided · prova elidida)

```lean
theorem lowerGaussian_entire (b : ℝ) : Differentiable ℂ (lowerGaussian b) := …
```

**theorem** `F1Fecho.WedgeLaplace.lowerGaussian_bound` (proof elided · prova elidida)

```lean
theorem lowerGaussian_bound (b : ℝ) (hb : 0 < b) (x y : ℝ)
    (hy : -Real.pi ≤ y) (hy0 : y ≤ 0) :
    ‖lowerGaussian b ((x:ℂ)+(y:ℂ)*I)‖ ≤ ‖twistedGaussian b 0 (x:ℂ)‖ := …
```

**theorem** `F1Fecho.WedgeLaplace.gaussian_exponential_complete_square` (proof elided · prova elidida)

```lean
theorem gaussian_exponential_complete_square (b : ℝ) (hb : b ≠ 0) (k x : ℝ) :
    Real.exp (k*x)*‖twistedGaussian b 0 (x:ℂ)‖ =
      Real.exp (k^2/(4*b))*‖twistedGaussian b (k/(2*b)) (x:ℂ)‖ := …
```

**def** `F1Fecho.WedgeLaplace.regularized`

```lean
def regularized (b k p : ℝ) (F : ℂ → ℂ) (z : ℂ) : ℂ :=
  exp ((-2*(Real.pi:ℂ)*I*(p:ℂ)+(k:ℂ))*z)*lowerGaussian b z*F z
```

**def** `F1Fecho.WedgeLaplace.regularizationBound`

```lean
def regularizationBound (b k p C : ℝ) : ℝ :=
  Real.exp (2*Real.pi*|p| *Real.pi)*Real.exp (k^2/(4*b))*C
```

**theorem** `F1Fecho.WedgeLaplace.regularized_strip_bound` (proof elided · prova elidida)

```lean
theorem regularized_strip_bound (b : ℝ) (hb : 0 < b) (k p C x y : ℝ)
    (F : ℂ → ℂ) (hC : 0 ≤ C) (hF : ∀ z ∈ lowerClosedStrip, ‖F z‖ ≤ C)
    (hy : -Real.pi ≤ y) (hy0 : y ≤ 0) :
    ‖regularized b k p F ((x:ℂ)+(y:ℂ)*I)‖ ≤
      regularizationBound b k p C*‖twistedGaussian b (k/(2*b)) (x:ℂ)‖ := …
```

### `TGLExt.F1Fecho394.LowerGaussianReflectionR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LowerGaussianReflectionR1.lean)

> The Gaussian regulator has the same lower-strip conjugate boundary as
> the physical coefficient. Removing it later requires a separate L2 limit.

**theorem** `F1Fecho.WedgeLaplace.lowerGaussian_reflect` (proof elided · prova elidida)

```lean
theorem lowerGaussian_reflect (b r : ℝ) :
    lowerGaussian b ((r:ℂ)-I*Real.pi)=star (lowerGaussian b r) := …
```

**theorem** `F1Fecho.WedgeLaplace.lowerGaussian_real_bound` (proof elided · prova elidida)

```lean
theorem lowerGaussian_real_bound (b : ℝ) (hb : 0 < b) (r : ℝ) :
    ‖lowerGaussian b r‖ ≤ Real.exp (b*Real.pi^2/4) := …
```

### `TGLExt.F1Fecho394.LowerStripContourR1` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LowerStripContourR1.lean)

> The existing O16 contour transport is reused with the actual weaker
> hypothesis available for supported Schwartz tests: continuity on the closed
> strip and complex differentiability in its interior, not entire analyticity.
> The vertical limit and horizontal integrability remain explicit here.

**theorem** `F1Fecho.WedgeLaplace.lower_rectangle_identity` (proof elided · prova elidida)

```lean
theorem lower_rectangle_identity (F : ℂ → ℂ)
    (hc : ContinuousOn F lowerClosedStrip)
    (hd : DifferentiableOn ℂ F lowerOpenStrip) (T : ℝ) :
    (∫ x : ℝ in -T..T, F (x : ℂ)) -
      (∫ x : ℝ in -T..T, F ((x : ℂ) + (-Real.pi : ℝ) * I)) +
      verticalDifference F (-Real.pi) T = 0 := …
```

**theorem** `F1Fecho.WedgeLaplace.lower_horizontal_integral_eq_of_vertical_limit` (proof elided · prova elidida)

```lean
theorem lower_horizontal_integral_eq_of_vertical_limit
    (F : ℂ → ℂ) (hc : ContinuousOn F lowerClosedStrip)
    (hd : DifferentiableOn ℂ F lowerOpenStrip)
    (h0 : Integrable (fun x : ℝ => F (x : ℂ)))
    (hw : Integrable (fun x : ℝ => F ((x : ℂ) + (-Real.pi : ℝ) * I)))
    (hv : Tendsto (verticalDifference F (-Real.pi)) atTop (𝓝 0)) :
    (∫ x : ℝ, F ((x : ℂ) + (-Real.pi : ℝ) * I)) = ∫ x : ℝ, F (x : ℂ) := …
```

### `TGLExt.F1Fecho394.LowerStripFourierBalanceR4` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LowerStripFourierBalanceR4.lean)

> The contour equality yields precisely the positive exp(2*pi^2*xi)
> Fourier weight used by the canonical half-modular graph. No L2 domain or
> boundary conjugation is assumed or inferred in this pointwise integral lemma.

**def** `F1Fecho.WedgeLaplace.regularizedReal`

```lean
def regularizedReal (b k : ℝ) (F : ℂ → ℂ) (x : ℝ) : ℂ :=
  exp ((k:ℂ)*(x:ℂ))*lowerGaussian b x*F x
```

**def** `F1Fecho.WedgeLaplace.regularizedLower`

```lean
def regularizedLower (b k : ℝ) (F : ℂ → ℂ) (x : ℝ) : ℂ :=
  exp ((k:ℂ)*((x:ℂ)+(-Real.pi:ℝ)*I))*
    lowerGaussian b ((x:ℂ)+(-Real.pi:ℝ)*I)*F ((x:ℂ)+(-Real.pi:ℝ)*I)
```

**theorem** `F1Fecho.WedgeLaplace.regularized_real_factor` (proof elided · prova elidida)

```lean
theorem regularized_real_factor (b k p x : ℝ) (F : ℂ → ℂ) :
    regularized b k p F (x:ℂ)=
      exp (-2*(Real.pi:ℂ)*I*(p:ℂ)*(x:ℂ))*regularizedReal b k F x := …
```

**theorem** `F1Fecho.WedgeLaplace.regularized_lower_factor` (proof elided · prova elidida)

```lean
theorem regularized_lower_factor (b k p x : ℝ) (F : ℂ → ℂ) :
    regularized b k p F ((x:ℂ)+(-Real.pi:ℝ)*I)=
      (Real.exp (-2*Real.pi^2*p):ℂ)*
        (exp (-2*(Real.pi:ℂ)*I*(p:ℂ)*(x:ℂ))*regularizedLower b k F x) := …
```

**theorem** `F1Fecho.WedgeLaplace.regularized_integral_balance` (proof elided · prova elidida)

```lean
theorem regularized_integral_balance (b : ℝ) (hb : 0 < b) (k p C : ℝ)
    (F : ℂ → ℂ) (hC : 0 ≤ C) (hc : ContinuousOn F lowerClosedStrip)
    (hd : DifferentiableOn ℂ F lowerOpenStrip)
    (hF : ∀ z ∈ lowerClosedStrip, ‖F z‖ ≤ C) :
    (Real.exp (2*Real.pi^2*p):ℂ)*
      (∫ x : ℝ, exp (-2*(Real.pi:ℂ)*I*(p:ℂ)*(x:ℂ))*regularizedReal b k F x) =
      ∫ x : ℝ, exp (-2*(Real.pi:ℂ)*I*(p:ℂ)*(x:ℂ))*regularizedLower b k F x := …
```

**theorem** `F1Fecho.WedgeLaplace.regularized_fourier_balance` (proof elided · prova elidida)

```lean
theorem regularized_fourier_balance (b : ℝ) (hb : 0 < b) (k p C : ℝ)
    (F : ℂ → ℂ) (hC : 0 ≤ C) (hc : ContinuousOn F lowerClosedStrip)
    (hd : DifferentiableOn ℂ F lowerOpenStrip)
    (hF : ∀ z ∈ lowerClosedStrip, ‖F z‖ ≤ C) :
    (Real.exp (2*Real.pi^2*p):ℂ)*𝓕 (regularizedReal b k F) p =
      𝓕 (regularizedLower b k F) p := …
```

### `TGLExt.F1Fecho394.LpClosedSubspaceCoreR3` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LpClosedSubspaceCoreR3.lean)

> Closed subspace valued L2 functions are approximated by interval vectors
> with values in any dense subset of the closed subspace. This is a graph-core
> lemma when the subspace is an actual closed real Tomita graph.

**theorem** `F1Fecho.LpClosedSubspaceCore.lift_interval` (proof elided · prova elidida)

```lean
theorem lift_interval (A:E→L[ℝ]E) (a b:ℝ) (v:E) :
    A.compLpL 2 (volume:Measure ℝ) (intervalVector a b v)=intervalVector a b (A v) := …
```

**theorem** `F1Fecho.LpClosedSubspaceCore.mem_of_intervals` (proof elided · prova elidida)

```lean
theorem mem_of_intervals (G:Submodule ℝ E) [G.HasOrthogonalProjection]
    (N:Submodule ℝ (Lp E 2 (volume:Measure ℝ)))
    (hN:IsClosed (N:Set (Lp E 2 (volume:Measure ℝ))))
    (hi:∀ a b v,v∈G→intervalVector a b v∈N)
    (f:Lp E 2 (volume:Measure ℝ)) (hf:∀ᵐ t:ℝ ∂volume,f t∈G) : f∈N := …
```

**theorem** `F1Fecho.LpClosedSubspaceCore.mem_of_dense_interval_values` (proof elided · prova elidida)

```lean
theorem mem_of_dense_interval_values (G:Submodule ℝ E) [G.HasOrthogonalProjection]
    (D:Set E) (hD:closure D=(G:Set E))
    (N:Submodule ℝ (Lp E 2 (volume:Measure ℝ)))
    (hN:IsClosed (N:Set (Lp E 2 (volume:Measure ℝ))))
    (hi:∀ a b v,v∈D→intervalVector a b v∈N)
    (f:Lp E 2 (volume:Measure ℝ)) (hf:∀ᵐ t:ℝ ∂volume,f t∈G) : f∈N := …
```

### `TGLExt.F1Fecho394.LpIntervalTotalVectorsR1` · v406 · 1 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LpIntervalTotalVectorsR1.lean)

> Interval generators from any total vector family; no separability assumption.

**theorem** `F1Fecho.LpIntervalTotalVectors.closed_submodule_eq_top_of_total` (proof elided · prova elidida)

```lean
theorem closed_submodule_eq_top_of_total
    (S : Submodule ℂ (Lp H 2 (volume : Measure ℝ)))
    (hS : IsClosed (S : Set (Lp H 2 (volume : Measure ℝ))))
    (W : Set H) (hW : ∀ v : H, (∀ w∈W, inner ℂ v w=0) → v=0)
    (hi : ∀ a b w, w∈W → intervalVector a b w ∈ S) : S=⊤ := …
```

### `TGLExt.F1Fecho394.LpIntervalTotalityR3` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LpIntervalTotalityR3.lean)

> Interval vectors are total in the actual vector-valued L2 space.
> Lebesgue differentiation supplies the missing analytic density argument;
> no totality or separability hypothesis is inserted for the value space.

**theorem** `F1Fecho.LpIntervalTotality.real_ae_zero` (proof elided · prova elidida)

```lean
theorem real_ae_zero {f : ℝ → ℝ} (hf : LocallyIntegrable f volume)
    (hz : ∀ a b, (∫ t : ℝ in a..b, f t)=0) : f =ᵐ[volume] 0 := …
```

**theorem** `F1Fecho.LpIntervalTotality.vector_eq_zero_of_intervals` (proof elided · prova elidida)

```lean
theorem vector_eq_zero_of_intervals (f : Lp E 2 (volume : Measure ℝ))
    (hz : ∀ a b, (∫ t : ℝ in a..b, f t)=0) : f=0 := …
```

**def** `F1Fecho.LpIntervalTotality.intervalVector`

```lean
def intervalVector (a b : ℝ) (v : H) : Lp H 2 (volume : Measure ℝ) :=
  indicatorConstLp (s:=Set.Ioc a b) 2 measurableSet_Ioc (by simp [Real.volume_Ioc]) v
```

**theorem** `F1Fecho.LpIntervalTotality.intervalVector_inner` (proof elided · prova elidida)

```lean
theorem intervalVector_inner (a b : ℝ) (v : H) (f : Lp H 2 (volume : Measure ℝ)) :
    inner ℂ (intervalVector a b v) f = inner ℂ v (∫ t in Set.Ioc a b, f t) := …
```

**theorem** `F1Fecho.LpIntervalTotality.eq_zero_of_interval_orthogonal` (proof elided · prova elidida)

```lean
theorem eq_zero_of_interval_orthogonal (f : Lp H 2 (volume : Measure ℝ))
    (hf : ∀ a b v, inner ℂ (intervalVector a b v) f=0) : f=0 := …
```

**theorem** `F1Fecho.LpIntervalTotality.closed_submodule_eq_top` (proof elided · prova elidida)

```lean
theorem closed_submodule_eq_top
    (S : Submodule ℂ (Lp H 2 (volume : Measure ℝ))) (hs : IsClosed (S : Set (Lp H 2 (volume : Measure ℝ))))
    (hi : ∀ a b v, intervalVector a b v ∈ S) : S=⊤ := …
```

### `TGLExt.F1Fecho394.LpPairTransportR3` · v406 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/LpPairTransportR3.lean)

> Exact continuous transport between coefficient pairs and Hilbert pair valued L2.
> No GNS representation or graph equality is assumed here.

**abbrev** `F1Fecho.LpPairTransport.PairH`

```lean
abbrev PairH (H:Type) := WithLp 2 (H×H)
```

**abbrev** `F1Fecho.LpPairTransport.PairLp`

```lean
abbrev PairLp (H:Type) [NormedAddCommGroup H] := Lp (PairH H) 2 (volume:Measure ℝ)
```

**def** `F1Fecho.LpPairTransport.leftMap`

```lean
def leftMap : H→L[ℂ]PairH H :=
  (WithLp.prodContinuousLinearEquiv 2 ℂ H H).symm.toContinuousLinearMap.comp
    (ContinuousLinearMap.inl ℂ H H)
```

**def** `F1Fecho.LpPairTransport.rightMap`

```lean
def rightMap : H→L[ℂ]PairH H :=
  (WithLp.prodContinuousLinearEquiv 2 ℂ H H).symm.toContinuousLinearMap.comp
    (ContinuousLinearMap.inr ℂ H H)
```

**def** `F1Fecho.LpPairTransport.fstMap`

```lean
def fstMap : PairLp H→L[ℂ]RegularHilbert H := (WithLp.fstL 2 ℂ H H).compLpL 2 volume
```

**def** `F1Fecho.LpPairTransport.sndMap`

```lean
def sndMap : PairLp H→L[ℂ]RegularHilbert H := (WithLp.sndL 2 ℂ H H).compLpL 2 volume
```

**def** `F1Fecho.LpPairTransport.pair`

```lean
def pair (f g:RegularHilbert H) : PairLp H :=
  (leftMap (H:=H)).compLpL 2 volume f+(rightMap (H:=H)).compLpL 2 volume g
```

**theorem** `F1Fecho.LpPairTransport.pair_ae` (proof elided · prova elidida)

```lean
theorem pair_ae (f g:RegularHilbert H) :
    pair f g =ᵐ[volume] fun a=>WithLp.toLp 2 (f a,g a) := …
```

**theorem** `F1Fecho.LpPairTransport.fst_pair` (proof elided · prova elidida)

```lean
theorem fst_pair (f g:RegularHilbert H) : fstMap (pair f g)=f := …
```

**theorem** `F1Fecho.LpPairTransport.snd_pair` (proof elided · prova elidida)

```lean
theorem snd_pair (f g:RegularHilbert H) : sndMap (pair f g)=g := …
```

**def** `F1Fecho.LpPairTransport.encode`

```lean
def encode (B:UnitaryFlow H) (f g:RegularHilbert H) : PairLp H :=
  pair f (CoefficientBoost.multiplier B 1 (CoefficientConjugation.reflection g))
```

**def** `F1Fecho.LpPairTransport.decode`

```lean
def decode (B:UnitaryFlow H) : PairLp H→L[ℂ](RegularHilbert H×RegularHilbert H) :=
  fstMap.prod (CoefficientConjugation.reflection.toLinearIsometry.toContinuousLinearMap.comp
    ((CoefficientBoost.multiplier B (-1)).comp sndMap))
```

**theorem** `F1Fecho.LpPairTransport.decode_encode` (proof elided · prova elidida)

```lean
theorem decode_encode (B:UnitaryFlow H) (f g:RegularHilbert H) :
    decode B (encode B f g)=(f,g) := …
```

**theorem** `F1Fecho.LpPairTransport.encode_ae` (proof elided · prova elidida)

```lean
theorem encode_ae (B:UnitaryFlow H) (f g:RegularHilbert H) :
    encode B f g =ᵐ[volume] fun a=>WithLp.toLp 2 (f a,B.U a (g (-a))) := …
```

### `TGLExt.F1Fecho394.MatrixCornerFromNilpotentR3` · v406 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MatrixCornerFromNilpotentR3.lean)

> R50 auxiliary candidate. Reuse the actual bounded polar factor to extract
> an orthogonal matrix corner from a nonzero square-zero operator in the same
> von Neumann algebra. This is an auxiliary implication, not yet a concrete
> Fock supplier: construction of the square-zero operator remains required.
> No trace, finiteness, factor type or matrix embedding is hypothesized here.
> The finite positive trace and its split are separate consumers.

**theorem** `F1Fecho.MatrixCornerFromNilpotent.rangeClosure_le_ker` (proof elided · prova elidida)

> Square-zero forces the closed range into the kernel.

```lean
theorem rangeClosure_le_ker (T : H →L[ℂ] H) (hTT : T*T=0) :
    T.range.topologicalClosure ≤ T.ker := …
```

**theorem** `F1Fecho.MatrixCornerFromNilpotent.polar_range_support` (proof elided · prova elidida)

> The polar has the same closed range; this support identity uses only
> the already constructed polar, not a chosen partial isometry.

```lean
theorem polar_range_support (T : H →L[ℂ] H) :
    T.range.topologicalClosure.starProjection * boundedPolar T = boundedPolar T := …
```

**theorem** `F1Fecho.MatrixCornerFromNilpotent.initial_support_mul_polar_zero` (proof elided · prova elidida)

```lean
theorem initial_support_mul_polar_zero (T : H →L[ℂ] H) (hTT : T*T=0) :
    T.kerᗮ.starProjection * boundedPolar T = 0 := …
```

**theorem** `F1Fecho.MatrixCornerFromNilpotent.matrix_corner_of_square_zero` (proof elided · prova elidida)

> A nonzero square-zero element supplies exactly the corner used by the
> finite-split construction. Existence of such an element in the Fock core
> is not asserted by this auxiliary theorem.

```lean
theorem matrix_corner_of_square_zero (N : VonNeumannAlgebra H)
    (T : H →L[ℂ] H) (hTm : T ∈ N) (hT : T ≠ 0) (hTT : T*T=0) :
    ∃ (e v : H →L[ℂ] H), e ∈ N ∧ v ∈ N ∧ IsStarProjection e ∧
      e ≠ 0 ∧ star v * v = e ∧ e * v = 0 := …
```

### `TGLExt.F1Fecho394.MaxwellBoostContractionR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellBoostContractionR1.lean)

> The global Cartesian Maxwell bivector and the real O16 screens give the
> same boosted tensor contraction off the null axis. This is a coefficient
> identity, including the covariant tensor indices and the inverse boost.

**theorem** `F1Fecho.MaxwellBoostContraction.realLift_mulVec` (proof elided · prova elidida)

```lean
theorem realLift_mulVec (A:Matrix (Fin 4) (Fin 4) ℝ) (p:Fin 4→ℝ) :
    (A.map Complex.ofReal).mulVec (realLift p)=realLift (A.mulVec p) := …
```

**theorem** `F1Fecho.MaxwellBoostContraction.contraction_transport` (proof elided · prova elidida)

```lean
theorem contraction_transport (A:Matrix (Fin 4) (Fin 4) ℝ)
    (p q:MomentumCoordinates) (hp:p.1≠0) (hq:q.1≠0) (j:Fin 2)
    (hm:A.mulVec (shellMomentum 0 p)=shellMomentum 0 q)
    (hs:A.mulVec (screen (inverseRapidityChart 0 p) j)=screen (inverseRapidityChart 0 q) j)
    (T:TensorValue) :
    (∑μ,∑ν,(cartesianStrength p j μ ν:ℂ)*pull (A.map Complex.ofReal) T μ ν)=
      ∑μ,∑ν,(cartesianStrength q j μ ν:ℂ)*T μ ν := …
```

**theorem** `F1Fecho.MaxwellBoostContraction.boost_contraction_ae` (proof elided · prova elidida)

```lean
theorem boost_contraction_ae (s:ℝ) :
    ∀ᵐ p ∂orbitalMeasure 0,∀j:Fin 2,∀T:TensorValue,
      (∑μ,∑ν,(cartesianStrength p j μ ν:ℂ)*
        pull ((theBoost s)⁻¹.val.map Complex.ofReal) T μ ν)=
      ∑μ,∑ν,(cartesianStrength (coordinateBoost 0 (-s) p) j μ ν:ℂ)*T μ ν := …
```

### `TGLExt.F1Fecho394.MaxwellCanonicalWedgeR2` · v406 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellCanonicalWedgeR2.lean)

> Genuine wedge-supported real Maxwell tests belong to the already built
> canonical KWR. The Gaussian is removed by strong convergence and closedness.
> This is one inclusion only: no reverse density, locality or wedge_glue is
> asserted by this module.

**def** `F1Fecho.MaxwellLocalization.regulatedCircular`

```lean
def regulatedCircular (n : ℕ) (f : SchwartzTensor) : H1 :=
  RapidityGaussian.regularize n (circularSmear f)
```

**theorem** `F1Fecho.MaxwellLocalization.regulatedCircular_sections` (proof elided · prova elidida)

```lean
theorem regulatedCircular_sections (n : ℕ) (f : SchwartzTensor) :
    ∀ᵐ q ∂(volume : Measure Transverse),
      (fun r : ℝ => toRapidity (regulatedCircular n f) (q,r)) =ᵐ[volume]
        fun r => circularFiber.symm (regularizedVector (width n) q f r) := …
```

**theorem** `F1Fecho.MaxwellLocalization.regulatedCircular_section_integrable` (proof elided · prova elidida)

```lean
theorem regulatedCircular_section_integrable (n : ℕ) (f : SchwartzTensor)
    (hf : supportedTensorRight f) :
    ∀ᵐ q ∂(volume : Measure Transverse),
      Integrable (fun r : ℝ => toRapidity (regulatedCircular n f) (q,r)) := …
```

**theorem** `F1Fecho.MaxwellLocalization.regulatedCircular_section_balance` (proof elided · prova elidida)

```lean
theorem regulatedCircular_section_balance (n : ℕ) (f : SchwartzTensor)
    (hf : supportedTensorRight f) (hreal : IsRealTest f) :
    ∀ᵐ q ∂(volume : Measure Transverse), ∀ p : ℝ,
      (Real.exp (2*Real.pi^2*p):ℂ) •
        𝓕 (fun r : ℝ => toRapidity (regulatedCircular n f) (q,r)) p =
      fiberSwappedJ (𝓕 (fun r : ℝ => toRapidity (regulatedCircular n f) (-q,r)) (-p)) := …
```

**theorem** `F1Fecho.MaxwellLocalization.regulatedCircular_mem_KWR` (proof elided · prova elidida)

```lean
theorem regulatedCircular_mem_KWR (n : ℕ) (f : SchwartzTensor)
    (hf : supportedTensorRight f) (hreal : IsRealTest f) :
    regulatedCircular n f ∈ KWR.toClosedSubmodule := …
```

**theorem** `F1Fecho.MaxwellLocalization.circularSmear_mem_KWR` (proof elided · prova elidida)

```lean
theorem circularSmear_mem_KWR (f : SchwartzTensor)
    (hf : supportedTensorRight f) (hreal : IsRealTest f) :
    circularSmear f ∈ KWR.toClosedSubmodule := …
```

### `TGLExt.F1Fecho394.MaxwellChartSmearingR4` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellChartSmearingR4.lean)

> A concrete momentum-space test-bivector map into the original H1.
> Tests are continuous compactly supported tensor functions in the regular
> rapidity chart (support away from the null coordinate axis). The coefficient
> is the contraction (1/2) F^{mu nu} test_{mu nu} in the existing real screen basis.
> This does not assert that every spacetime Schwartz tensor restricts to this
> class; that Fourier restriction and its global support properties are separate.

**abbrev** `F1Fecho.MaxwellSmearing.TestTensor`

```lean
abbrev TestTensor := C_c(MomentumCoordinates, Matrix (Fin 4) (Fin 4) ℂ)
```

**def** `F1Fecho.MaxwellSmearing.coefficient`

```lean
def coefficient (f : TestTensor) (y : MomentumCoordinates) : Fib :=
  WithLp.toLp 2 (fun j => (1/2:ℂ)*∑ μ,∑ ν,
    strength (momentum y) (realLift (screen y j)) μ ν * f y μ ν)
```

**theorem** `F1Fecho.MaxwellSmearing.coefficient_zero_at` (proof elided · prova elidida)

```lean
theorem coefficient_zero_at (f : TestTensor) (y : MomentumCoordinates) (hf : f y=0) :
    coefficient f y=0 := …
```

**theorem** `F1Fecho.MaxwellSmearing.coefficient_tsupport` (proof elided · prova elidida)

```lean
theorem coefficient_tsupport (f : TestTensor) : tsupport (coefficient f)⊆tsupport f := …
```

**theorem** `F1Fecho.MaxwellSmearing.coefficient_continuousAt` (proof elided · prova elidida)

```lean
theorem coefficient_continuousAt (f : TestTensor) (y : MomentumCoordinates) (hy : y.1≠0) :
    ContinuousAt (coefficient f) y := …
```

**theorem** `F1Fecho.MaxwellSmearing.coefficient_continuous` (proof elided · prova elidida)

```lean
theorem coefficient_continuous (f : TestTensor)
    (hreg : ∀ y∈tsupport f,y.1≠0) : Continuous (coefficient f) := …
```

**theorem** `F1Fecho.MaxwellSmearing.coefficient_compact` (proof elided · prova elidida)

```lean
theorem coefficient_compact (f : TestTensor) : HasCompactSupport (coefficient f) := …
```

**theorem** `F1Fecho.MaxwellSmearing.coefficient_memLp` (proof elided · prova elidida)

```lean
theorem coefficient_memLp (f : TestTensor)
    (hreg : ∀ y∈tsupport f,y.1≠0) : MemLp (coefficient f) 2 momentumMeasure := …
```

**def** `F1Fecho.MaxwellSmearing.smear`

```lean
def smear (f : TestTensor) (hreg : ∀ y∈tsupport f,y.1≠0) : H1 :=
  orbitalL2Inverse 0 ((coefficient_memLp f hreg).toLp (coefficient f))
```

**theorem** `F1Fecho.MaxwellSmearing.smear_rapidity_ae` (proof elided · prova elidida)

```lean
theorem smear_rapidity_ae (f : TestTensor) (hreg : ∀ y∈tsupport f,y.1≠0) :
    orbitalL2Pullback 0 (smear f hreg)=ᵐ[momentumMeasure] coefficient f := …
```

### `TGLExt.F1Fecho394.MaxwellComplexRapidityR3` · v406 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellComplexRapidityR3.lean)

> Actual analytic continuation of the already constructed p-wedge-screen
> bivector. At the lower endpoint both p and the screen reverse sign, leaving
> the bivector at reflected transverse momentum. No localization is assumed.

**def** `F1Fecho.MaxwellStrip.complexMomentum`

```lean
def complexMomentum (q : Fin 2 → ℝ) (z : ℂ) : Fin 4 → ℂ :=
  ![(transverseMass 0 q:ℂ)*Complex.cosh z,
    (transverseMass 0 q:ℂ)*Complex.sinh z,(q 0:ℂ),(q 1:ℂ)]
```

**def** `F1Fecho.MaxwellStrip.complexScreen`

```lean
def complexScreen (q : Fin 2 → ℝ) (j : Fin 2) (z : ℂ) : Fin 4 → ℂ :=
  ![![Complex.sinh z,Complex.cosh z,0,0],
    ![0,0,(-q 1/transverseMass 0 q:ℝ),(q 0/transverseMass 0 q:ℝ)]] j
```

**def** `F1Fecho.MaxwellStrip.analyticStrength`

```lean
def analyticStrength (q : Fin 2 → ℝ) (j : Fin 2) (μ ν : Fin 4) (z : ℂ) : ℂ :=
  strength (complexMomentum q z) (complexScreen q j z) μ ν
```

**theorem** `F1Fecho.MaxwellStrip.complexMomentum_real` (proof elided · prova elidida)

```lean
theorem complexMomentum_real (y : MomentumCoordinates) (hy : y.1 ≠ 0) :
    complexMomentum y.1 y.2=fun i => (shellMomentum 0 (rapidityChart 0 y) i:ℂ) := …
```

**theorem** `F1Fecho.MaxwellStrip.complexScreen_real` (proof elided · prova elidida)

```lean
theorem complexScreen_real (y : MomentumCoordinates) (j : Fin 2) :
    complexScreen y.1 j y.2=fun i => (screen y j i:ℂ) := …
```

**theorem** `F1Fecho.MaxwellStrip.analyticStrength_real` (proof elided · prova elidida)

```lean
theorem analyticStrength_real (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (j : Fin 2) (μ ν : Fin 4) :
    analyticStrength y.1 j μ ν y.2=(cartesianStrength (rapidityChart 0 y) j μ ν:ℂ) := …
```

**theorem** `F1Fecho.MaxwellStrip.complexMomentum_lower` (proof elided · prova elidida)

```lean
theorem complexMomentum_lower (q : Fin 2 → ℝ) (r : ℝ) :
    complexMomentum q ((r:ℂ)-Complex.I*Real.pi) = -complexMomentum (-q) r := …
```

**theorem** `F1Fecho.MaxwellStrip.complexScreen_lower` (proof elided · prova elidida)

```lean
theorem complexScreen_lower (q : Fin 2 → ℝ) (j : Fin 2) (r : ℝ) :
    complexScreen q j ((r:ℂ)-Complex.I*Real.pi) = -complexScreen (-q) j r := …
```

**theorem** `F1Fecho.MaxwellStrip.analyticStrength_lower` (proof elided · prova elidida)

```lean
theorem analyticStrength_lower (q : Fin 2 → ℝ) (j : Fin 2) (μ ν : Fin 4) (r : ℝ) :
    analyticStrength q j μ ν ((r:ℂ)-Complex.I*Real.pi)=analyticStrength (-q) j μ ν r := …
```

**theorem** `F1Fecho.MaxwellStrip.analyticStrength_entire` (proof elided · prova elidida)

```lean
theorem analyticStrength_entire (q : Fin 2 → ℝ) (j : Fin 2) (μ ν : Fin 4) :
    Differentiable ℂ (analyticStrength q j μ ν) := …
```

### `TGLExt.F1Fecho394.MaxwellContourR2` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellContourR2.lean)

> Gaussian-regularized contour equality for the actual Maxwell coefficient.
> Support pays scalar analyticity and polynomial rapidity growth pays the
> vector coefficient. No contour hypothesis is an input of the conclusion.

**theorem** `F1Fecho.MaxwellStrip.maxwell_term_mem_contourSpace` (proof elided · prova elidida)

```lean
theorem maxwell_term_mem_contourSpace (b : ℝ) (hb : 0 < b) (p : ℝ)
    (q : Fin 2 → ℝ) (f : SchwartzTensor) (hf : supportedTensorRight f)
    (j : Fin 2) (μ ν : Fin 4) :
    analyticStrength q j μ ν *
      scalarLaplace (transverseMass 0 q) (q 0) (q 1) (componentTest f μ ν)
      ∈ contourSpace b p := …
```

**theorem** `F1Fecho.MaxwellStrip.maxwellLaplace_mem_contourSpace` (proof elided · prova elidida)

```lean
theorem maxwellLaplace_mem_contourSpace (b : ℝ) (hb : 0 < b) (p : ℝ)
    (q : Fin 2 → ℝ) (f : SchwartzTensor) (hf : supportedTensorRight f) (j : Fin 2) :
    maxwellLaplace q f j ∈ contourSpace b p := …
```

### `TGLExt.F1Fecho394.MaxwellDivergenceSmearingR2` · v406 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellDivergenceSmearingR2.lean)

> The divergence equation survives the actual compact tensor-to-H1 map.
> The lower momentum contracts the upper on-shell bivector. This is the
> Fourier-side free Maxwell equation on the regular compact momentum domain;
> it does not assert spacetime-local support or a stress tensor.

**theorem** `F1Fecho.MaxwellSmearing.momentum_continuous` (proof elided · prova elidida)

```lean
theorem momentum_continuous : Continuous momentum := …
```

**def** `F1Fecho.MaxwellSmearing.lowerMomentum`

```lean
def lowerMomentum (y : MomentumCoordinates) (μ : Fin 4) : ℂ :=
  if μ=0 then momentum y μ else -momentum y μ
```

**theorem** `F1Fecho.MaxwellSmearing.lowerMomentum_continuous` (proof elided · prova elidida)

```lean
theorem lowerMomentum_continuous (μ : Fin 4) : Continuous (fun y => lowerMomentum y μ) := …
```

**theorem** `F1Fecho.MaxwellSmearing.real_screen_source_free` (proof elided · prova elidida)

```lean
theorem real_screen_source_free (y : MomentumCoordinates) (hy : y.1≠0)
    (j : Fin 2) (ν : Fin 4) :
    ∑ μ,lowerMomentum y μ*strength (momentum y) (realLift (screen y j)) μ ν=0 := …
```

**def** `F1Fecho.MaxwellSmearing.divergenceTest`

```lean
def divergenceTest (b : C_c(MomentumCoordinates,ℂ)) (ν : Fin 4) : TestTensor where
  toFun := fun y μ ρ => (if ρ=ν then 1 else 0)*lowerMomentum y μ*b y
  continuous_toFun := continuous_pi (fun μ => continuous_pi (fun ρ =>
    (continuous_const.mul (lowerMomentum_continuous μ)).mul b.continuous))
  hasCompactSupport' := b.hasCompactSupport.of_isClosed_subset (isClosed_tsupport _) (by
    apply closure_mono
    intro y hy
    change (fun μ ρ => (if ρ=ν then 1 else 0)*lowerMomentum y μ*b y)≠0 at hy
    change b y≠0
    intro hz
    apply hy
    ext μ ρ
    simp [hz])
```

**theorem** `F1Fecho.MaxwellSmearing.divergenceTest_tsupport` (proof elided · prova elidida)

```lean
theorem divergenceTest_tsupport (b : C_c(MomentumCoordinates,ℂ)) (ν : Fin 4) :
    tsupport (divergenceTest b ν)⊆tsupport b := …
```

**theorem** `F1Fecho.MaxwellSmearing.coefficient_divergenceTest_at` (proof elided · prova elidida)

```lean
theorem coefficient_divergenceTest_at (b : C_c(MomentumCoordinates,ℂ)) (ν : Fin 4)
    (y : MomentumCoordinates) (hy : y.1≠0) : coefficient (divergenceTest b ν) y=0 := …
```

**theorem** `F1Fecho.MaxwellSmearing.smear_zero_of_coefficient` (proof elided · prova elidida)

```lean
theorem smear_zero_of_coefficient (f : TestTensor) (hreg : ∀ y∈tsupport f,y.1≠0)
    (hz : coefficient f=0) : smear f hreg=0 := …
```

**theorem** `F1Fecho.MaxwellSmearing.smear_divergence_zero` (proof elided · prova elidida)

```lean
theorem smear_divergence_zero (b : C_c(MomentumCoordinates,ℂ)) (ν : Fin 4)
    (hb : ∀ y∈tsupport b,y.1≠0) :
    smear (divergenceTest b ν) (fun y hy => hb y (divergenceTest_tsupport b ν hy))=0 := …
```

### `TGLExt.F1Fecho394.MaxwellFourierBalanceR2` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellFourierBalanceR2.lean)

> Pointwise spectral balance of the genuine physical Maxwell coefficient,
> with its Gaussian regulator. L2 partial-Fourier transport and removal of the
> regulator remain separate obligations; this theorem does not assume them.

**def** `F1Fecho.MaxwellStrip.regularizedMaxwell`

```lean
def regularizedMaxwell (b : ℝ) (q : Fin 2 → ℝ) (f : SchwartzTensor)
    (j : Fin 2) (r : ℝ) : ℂ := lowerGaussian b r * maxwellLaplace q f j r
```

**theorem** `F1Fecho.MaxwellStrip.regularizedMaxwell_real` (proof elided · prova elidida)

```lean
theorem regularizedMaxwell_real (b : ℝ) (y : MomentumCoordinates) (hy : y.1 ≠ 0)
    (f : SchwartzTensor) (j : Fin 2) :
    regularizedMaxwell b y.1 f j y.2 = lowerGaussian b y.2 *
      globalCoefficient (physicalFourierCLM f) (rapidityChart 0 y) j := …
```

**theorem** `F1Fecho.MaxwellStrip.regularizedMaxwell_integrable` (proof elided · prova elidida)

```lean
theorem regularizedMaxwell_integrable (b : ℝ) (hb : 0 < b)
    (q : Fin 2 → ℝ) (f : SchwartzTensor) (hf : supportedTensorRight f) (j : Fin 2) :
    Integrable (regularizedMaxwell b q f j) := …
```

**theorem** `F1Fecho.MaxwellStrip.maxwell_lower_regulator` (proof elided · prova elidida)

```lean
theorem maxwell_lower_regulator (b : ℝ) (q : Fin 2 → ℝ) (hq : q ≠ 0)
    (f : SchwartzTensor) (hf : IsRealTest f) (j : Fin 2) :
    regularizedLower b 0 (maxwellLaplace q f j)=
      fun r => star (regularizedMaxwell b (-q) f j r) := …
```

**theorem** `F1Fecho.MaxwellStrip.maxwell_fourier_balance` (proof elided · prova elidida)

```lean
theorem maxwell_fourier_balance (b : ℝ) (hb : 0 < b) (q : Fin 2 → ℝ)
    (hq : q ≠ 0) (f : SchwartzTensor) (hf : supportedTensorRight f)
    (hr : IsRealTest f) (j : Fin 2) (p : ℝ) :
    (Real.exp (2*Real.pi^2*p):ℂ)*𝓕 (regularizedMaxwell b q f j) p =
      star (𝓕 (regularizedMaxwell b (-q) f j) (-p)) := …
```

### `TGLExt.F1Fecho394.MaxwellLocalizedInclusionR2` · v406 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellLocalizedInclusionR2.lean)

> The actual support-generated closed real subspace is contained in the
> canonical standard right wedge. Equality remains a distinct obligation.

**def** `F1Fecho.MaxwellLocalization.physicalRightWedge`

```lean
def physicalRightWedge : Set Spacetime := {x | |x 0| < x 1}
```

**theorem** `F1Fecho.MaxwellLocalization.localized_rightWedge_le_KWR` (proof elided · prova elidida)

```lean
theorem localized_rightWedge_le_KWR :
    localized physicalRightWedge ≤ KWR.toClosedSubmodule.toSubmodule := …
```

### `TGLExt.F1Fecho394.MaxwellLorentzContractionR5` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellLorentzContractionR5.lean)

> General Lorentz transport of the physical Maxwell contraction. The real
> screen cocycle is used with its actual inverse-transpose relation; no scalar
> replacement of the photon representation is made.

**theorem** `F1Fecho.MaxwellLorentzContraction.inverse_screen_coefficient` (proof elided · prova elidida)

```lean
theorem inverse_screen_coefficient (L:LorentzGrp) (x y:MomentumCoordinates) (i j:Fin 2) :
    screenCoefficient (lorentzLinear L⁻¹) y x i j=
      screenCoefficient (lorentzLinear L) x y j i := …
```

**theorem** `F1Fecho.MaxwellLorentzContraction.contraction_lorentz` (proof elided · prova elidida)

```lean
theorem contraction_lorentz (L:LorentzGrp) (p q:MomentumCoordinates)
    (hp:p.1≠0) (hq:q.1≠0)
    (hm:lorentzLinear L⁻¹ (shellMomentum 0 p)=shellMomentum 0 q)
    (j:Fin 2) (T:TensorValue) :
    (∑μ,∑ν,(cartesianStrength p j μ ν:ℂ)*pull (L⁻¹.val.map Complex.ofReal) T μ ν)=
      ∑i:Fin 2,coefficientMatrix (lorentzLinear L)
        (inverseRapidityChart 0 q) (inverseRapidityChart 0 p) j i *
        (∑μ,∑ν,(cartesianStrength q i μ ν:ℂ)*T μ ν) := …
```

**theorem** `F1Fecho.MaxwellLorentzContraction.contraction_lorentz_ae` (proof elided · prova elidida)

```lean
theorem contraction_lorentz_ae (L:generatedLorentz) :
    ∀ᵐp ∂orbitalMeasure 0,∀j:Fin 2,∀T:TensorValue,
      (∑μ,∑ν,(cartesianStrength p j μ ν:ℂ)*pull (L⁻¹.val.val.map Complex.ofReal) T μ ν)=
        ∑i:Fin 2,transportMatrix L p j i *
          (∑μ,∑ν,(cartesianStrength (shellAction L⁻¹.val p) i μ ν:ℂ)*T μ ν) := …
```

### `TGLExt.F1Fecho394.MaxwellOnShellBivectorR2` · v406 · 15 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellOnShellBivectorR2.lean)

> Concrete on-shell Maxwell bivectors from the existing O16 transverse screens.
> The metric is (+---). Components of `strength` have upper indices; divergence
> contracts the first index with the lowered momentum. This is an algebraic
> on-shell construction, not yet a spacetime test-function map or stress tensor.

**def** `F1Fecho.MaxwellOnShell.pairing`

```lean
def pairing (p e : Fin 4 → ℂ) : ℂ := p 0*e 0-p 1*e 1-p 2*e 2-p 3*e 3
```

**def** `F1Fecho.MaxwellOnShell.strength`

```lean
def strength (p e : Fin 4 → ℂ) (μ ν : Fin 4) : ℂ := p μ*e ν-p ν*e μ
```

**theorem** `F1Fecho.MaxwellOnShell.strength_antisymmetric` (proof elided · prova elidida)

```lean
theorem strength_antisymmetric (p e : Fin 4 → ℂ) (μ ν : Fin 4) :
    strength p e μ ν = -strength p e ν μ := …
```

**theorem** `F1Fecho.MaxwellOnShell.strength_gauge` (proof elided · prova elidida)

```lean
theorem strength_gauge (p e : Fin 4 → ℂ) (a : ℂ) :
    strength p (e+a • p)=strength p e := …
```

**theorem** `F1Fecho.MaxwellOnShell.strength_bianchi` (proof elided · prova elidida)

```lean
theorem strength_bianchi (p e : Fin 4 → ℂ) (μ ν ρ : Fin 4) :
    p μ*strength p e ν ρ+p ν*strength p e ρ μ+p ρ*strength p e μ ν=0 := …
```

**theorem** `F1Fecho.MaxwellOnShell.strength_divergence` (proof elided · prova elidida)

```lean
theorem strength_divergence (p e : Fin 4 → ℂ) (ν : Fin 4) :
    pairing p (fun μ => strength p e μ ν)=pairing p p*e ν-p ν*pairing p e := …
```

**theorem** `F1Fecho.MaxwellOnShell.strength_source_free` (proof elided · prova elidida)

```lean
theorem strength_source_free (p e : Fin 4 → ℂ) (hp : pairing p p=0)
    (he : pairing p e=0) (ν : Fin 4) : pairing p (fun μ => strength p e μ ν)=0 := …
```

**def** `F1Fecho.MaxwellOnShell.momentum`

```lean
def momentum (y : MomentumCoordinates) : Fin 4 → ℂ :=
  fun i => (shellMomentum 0 (rapidityChart 0 y) i : ℂ)
```

**theorem** `F1Fecho.MaxwellOnShell.momentum_null` (proof elided · prova elidida)

```lean
theorem momentum_null (y : MomentumCoordinates) (hy : y.1≠0) :
    pairing (momentum y) (momentum y)=0 := …
```

**theorem** `F1Fecho.MaxwellOnShell.circular_transverse` (proof elided · prova elidida)

```lean
theorem circular_transverse (h : ℝ) (y : MomentumCoordinates) (hy : y.1≠0) :
    pairing (momentum y) (circularScreen h y)=0 := …
```

**def** `F1Fecho.MaxwellOnShell.circularStrength`

```lean
def circularStrength (h : ℝ) (y : MomentumCoordinates) :=
  strength (momentum y) (circularScreen h y)
```

**theorem** `F1Fecho.MaxwellOnShell.circular_source_free` (proof elided · prova elidida)

```lean
theorem circular_source_free (h : ℝ) (y : MomentumCoordinates) (hy : y.1≠0) (ν : Fin 4) :
    pairing (momentum y) (fun μ => circularStrength h y μ ν)=0 := …
```

**theorem** `F1Fecho.MaxwellOnShell.circular_bianchi` (proof elided · prova elidida)

```lean
theorem circular_bianchi (h : ℝ) (y : MomentumCoordinates) (μ ν ρ : Fin 4) :
    momentum y μ*circularStrength h y ν ρ+
      momentum y ν*circularStrength h y ρ μ+momentum y ρ*circularStrength h y μ ν=0 := …
```

**theorem** `F1Fecho.MaxwellOnShell.circular_01` (proof elided · prova elidida)

```lean
theorem circular_01 (h : ℝ) (y : MomentumCoordinates) (hy : y.1≠0) :
    circularStrength h y 0 1=(transverseMass 0 y.1:ℂ) := …
```

**theorem** `F1Fecho.MaxwellOnShell.circular_nonzero` (proof elided · prova elidida)

```lean
theorem circular_nonzero (h : ℝ) (y : MomentumCoordinates) (hy : y.1≠0) :
    circularStrength h y≠0 := …
```

### `TGLExt.F1Fecho394.MaxwellRapidityPolynomialR1` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellRapidityPolynomialR1.lean)

> The actual Maxwell bivector entries have finite exponential dependence
> on complex rapidity. This derives the growth class from p and the screens.

**theorem** `F1Fecho.MaxwellStrip.complexMomentum_mem` (proof elided · prova elidida)

```lean
theorem complexMomentum_mem (q : Fin 2 → ℝ) (i : Fin 4) :
    (fun z => complexMomentum q z i) ∈ span := …
```

**theorem** `F1Fecho.MaxwellStrip.complexScreen_mem` (proof elided · prova elidida)

```lean
theorem complexScreen_mem (q : Fin 2 → ℝ) (j : Fin 2) (i : Fin 4) :
    (fun z => complexScreen q j z i) ∈ span := …
```

**theorem** `F1Fecho.MaxwellStrip.analyticStrength_mem` (proof elided · prova elidida)

```lean
theorem analyticStrength_mem (q : Fin 2 → ℝ) (j : Fin 2) (μ ν : Fin 4) :
    analyticStrength q j μ ν ∈ span := …
```

### `TGLExt.F1Fecho394.MaxwellScreenDualTensorR2` · v406 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellScreenDualTensorR2.lean)

> Concrete right inverse of the actual antisymmetric tensor contraction,
> on the regular transverse chart. It uses components 01 and 23 of the already
> constructed p-wedge-screen bivectors. No spacetime extension is assumed.

**def** `F1Fecho.MaxwellGlobal.screenDualTensor`

```lean
def screenDualTensor (q : Transverse) (v : Fin 2→ℂ) : Matrix (Fin 4) (Fin 4) ℂ :=
  let r : ℂ:=transverseMass 0 q
  !![0,v 0/r,0,0; -v 0/r,0,0,0; 0,0,0,v 1/r; 0,0,-v 1/r,0]
```

**theorem** `F1Fecho.MaxwellGlobal.screenDualTensor_antisymmetric` (proof elided · prova elidida)

```lean
theorem screenDualTensor_antisymmetric (q : Transverse) (v : Fin 2→ℂ) (μ ν : Fin 4) :
    screenDualTensor q v μ ν= -screenDualTensor q v ν μ := …
```

**theorem** `F1Fecho.MaxwellGlobal.screenDualTensor_right_inverse` (proof elided · prova elidida)

```lean
theorem screenDualTensor_right_inverse (y : MomentumCoordinates) (hy : y.1≠0)
    (v : Fin 2→ℂ) (j : Fin 2) :
    (1/2:ℂ)*∑μ : Fin 4,∑ν : Fin 4,
      (cartesianStrength y j μ ν : ℂ)*screenDualTensor y.1 v μ ν=v j := …
```

### `TGLExt.F1Fecho394.MaxwellScreenIntertwinerR2` · v406 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellScreenIntertwinerR2.lean)

> The concrete O16 screen cocycle intertwines the physical bivector p wedge
>  epsilon. The longitudinal gauge remainder is eliminated algebraically.
>  No global Lorentz representation, test-function map or stress tensor is assumed.

**def** `F1Fecho.MaxwellOnShell.realStrength`

```lean
def realStrength (p e : Fin 4 → ℝ) (μ ν : Fin 4) : ℝ := p μ*e ν-p ν*e μ
```

**theorem** `F1Fecho.MaxwellOnShell.real_strength_screen_transport` (proof elided · prova elidida)

```lean
theorem real_strength_screen_transport
    (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ)) (x y : MomentumCoordinates)
    (hx : x.1≠0) (hy : y.1≠0)
    (gp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (gm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b) (j : Fin 2) (μ ν : Fin 4) :
    realStrength (g (shellMomentum 0 (rapidityChart 0 x))) (g (screen x j)) μ ν =
      screenCoefficient g x y 0 j*realStrength (shellMomentum 0 (rapidityChart 0 y)) (screen y 0) μ ν+
      screenCoefficient g x y 1 j*realStrength (shellMomentum 0 (rapidityChart 0 y)) (screen y 1) μ ν := …
```

**def** `F1Fecho.MaxwellOnShell.realLift`

```lean
def realLift (p : Fin 4 → ℝ) : Fin 4 → ℂ := fun i => (p i:ℂ)
```

**theorem** `F1Fecho.MaxwellOnShell.strength_of_real` (proof elided · prova elidida)

```lean
theorem strength_of_real (p e : Fin 4 → ℝ) (μ ν : Fin 4) :
    strength (realLift p) (realLift e) μ ν=(realStrength p e μ ν:ℂ) := …
```

**theorem** `F1Fecho.MaxwellOnShell.strength_screen_transport` (proof elided · prova elidida)

```lean
theorem strength_screen_transport
    (g : (Fin 4 → ℝ) →ₗ[ℝ] (Fin 4 → ℝ)) (x y : MomentumCoordinates)
    (hx : x.1≠0) (hy : y.1≠0)
    (gp : g (shellMomentum 0 (rapidityChart 0 x))=shellMomentum 0 (rapidityChart 0 y))
    (gm : ∀ a b,orbitPairing (g a) (g b)=orbitPairing a b) (j : Fin 2) (μ ν : Fin 4) :
    strength (realLift (g (shellMomentum 0 (rapidityChart 0 x)))) (realLift (g (screen x j))) μ ν =
      (screenCoefficient g x y 0 j:ℂ)*strength (momentum y) (realLift (screen y 0)) μ ν+
      (screenCoefficient g x y 1 j:ℂ)*strength (momentum y) (realLift (screen y 1)) μ ν := …
```

### `TGLExt.F1Fecho394.MaxwellShellGeometryR3` · v406 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/F1Fecho394/MaxwellShellGeometryR3.lean)

> Cartesian mass-shell geometry: properness and linear energy growth, before
> any integrability conclusion. The spatial coordinates are the canonical ones.

**def** `F1Fecho.MaxwellGlobal.shellEnergy`

```lean
def shellEnergy (y : MomentumCoordinates) : ℝ := energy (transverseMass 0 y.1) y.2
```

**abbrev** `F1Fecho.MaxwellGlobal.Spacetime`

```lean
abbrev Spacetime := EuclideanSpace ℝ (Fin 4)
```

**def** `F1Fecho.MaxwellGlobal.shellEmbedding`

```lean
def shellEmbedding (y : MomentumCoordinates) : Spacetime := WithLp.toLp 2 (shellMomentum 0 y)
```

**theorem** `F1Fecho.MaxwellGlobal.shellEnergy_nonneg` (proof elided · prova elidida)

```lean
theorem shellEnergy_nonneg (y : MomentumCoordinates) : 0≤ shellEnergy y := …
```

**theorem** `F1Fecho.MaxwellGlobal.shellEnergy_sq` (proof elided · prova elidida)

```lean
theorem shellEnergy_sq (y : MomentumCoordinates) :
    shellEnergy y^2=y.1 0^2+y.1 1^2+y.2^2 := …
```

**theorem** `F1Fecho.MaxwellGlobal.shellEnergy_continuous` (proof elided · prova elidida)

```lean
theorem shellEnergy_continuous : Continuous shellEnergy := …
```

**theorem** `F1Fecho.MaxwellGlobal.abs_spatial_le_energy` (proof elided · prova elidida)

```lean
theorem abs_spatial_le_energy (y : MomentumCoordinates) :
    |y.1 0|≤ shellEnergy y ∧ |y.1 1|≤ shellEnergy y ∧ |y.2|≤ shellEnergy y := …
```

**theorem** `F1Fecho.MaxwellGlobal.coordinate_norm_le_energy` (proof elided · prova elidida)

```lean
theorem coordinate_norm_le_energy (y : MomentumCoordinates) : ‖y‖≤ shellEnergy y := …
```

**theorem** `F1Fecho.MaxwellGlobal.energy_le_twice_coordinate_norm` (proof elided · prova elidida)

```lean
theorem energy_le_twice_coordinate_norm (y : MomentumCoordinates) : shellEnergy y≤2*‖y‖ := …
```

**theorem** `F1Fecho.MaxwellGlobal.shellEmbedding_continuous` (proof elided · prova elidida)

```lean
theorem shellEmbedding_continuous : Continuous shellEmbedding := …
```

**theorem** `F1Fecho.MaxwellGlobal.energy_le_embedding_norm` (proof elided · prova elidida)

```lean
theorem energy_le_embedding_norm (y : MomentumCoordinates) : shellEnergy y≤‖shellEmbedding y‖ := …
```

**theorem** `F1Fecho.MaxwellGlobal.shellEmbedding_proper_bound` (proof elided · prova elidida)

```lean
theorem shellEmbedding_proper_bound (y : MomentumCoordinates) : ‖y‖≤‖shellEmbedding y‖ := …
```


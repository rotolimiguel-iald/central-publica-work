<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 118 of 138 · parte 118 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_117.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_119.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.TransportCenter` · v412 · 18 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransportCenter.lean)

> The same observer acts on wedge observables and, fibrewise, on the
> regular crossed product built from the transported flow on the actual net.

**abbrev** `K07.Horizon.TransportCenter.Op`

```lean
abbrev Op := F →L[ℂ] F
```

**abbrev** `K07.Horizon.TransportCenter.RegOp`

```lean
abbrev RegOp := RegularHilbert F →L[ℂ] RegularHilbert F
```

**abbrev** `K07.Horizon.TransportCenter.frameU`

```lean
abbrev frameU (L : generatedLorentz) (a : Point) := gamma (observerUnitary L a)
```

**abbrev** `K07.Horizon.TransportCenter.frameAlg`

```lean
abbrev frameAlg (L : generatedLorentz) (a : Point) :=
  PhysicalFockNet.net (observerChart L a '' rightWedge)
```

**theorem** `K07.Horizon.TransportCenter.base_covariance` (proof elided · prova elidida)

```lean
theorem base_covariance (L : generatedLorentz) (a : Point) (A : Op) :
    A ∈ CanonicalFockRegular.M ↔ (frameU L a).conjStarAlgEquiv A ∈ frameAlg L a := …
```

**def** `K07.Horizon.TransportCenter.conjugateFlow`

```lean
def conjugateFlow (U : F ≃ₗᵢ[ℂ] F) (B : UnitaryFlow F) : UnitaryFlow F where
  U t := (U.symm.trans (B.U t)).trans U
  zero := by ext1 x; simp [B.zero]
  add s t := by ext1 x; simp [B.add]
  strong x := U.continuous.comp (B.strong (U.symm x))
```

**theorem** `K07.Horizon.TransportCenter.unitary_sandwich` (proof elided · prova elidida)

```lean
private theorem unitary_sandwich (U : F ≃ₗᵢ[ℂ] F) (A : Op) :
    U.conjStarAlgEquiv A = (U : Op) * A * star (U : Op) := …
```

**theorem** `K07.Horizon.TransportCenter.left_right_inverse` (proof elided · prova elidida)

```lean
private theorem left_right_inverse (U : F ≃ₗᵢ[ℂ] F) :
    star (U : Op) * (U : Op) = 1 ∧ (U : Op) * star (U : Op) = 1 := …
```

**def** `K07.Horizon.TransportCenter.regularFrameUnitary`

```lean
def regularFrameUnitary (U : F ≃ₗᵢ[ℂ] F) : unitary RegOp :=
  ⟨fibre (U : Op), by
    constructor
    · rw [← fibre_star, ← fibre_mul, (left_right_inverse U).1, fibre_one]
    · rw [← fibre_star, ← fibre_mul, (left_right_inverse U).2, fibre_one]⟩
```

**def** `K07.Horizon.TransportCenter.regularAd`

```lean
def regularAd (U : F ≃ₗᵢ[ℂ] F) : RegOp ≃⋆ₐ[ℂ] RegOp :=
  Unitary.conjStarAlgAut ℂ _ (regularFrameUnitary U)
```

**theorem** `K07.Horizon.TransportCenter.regularAd_fibre` (proof elided · prova elidida)

```lean
theorem regularAd_fibre (U : F ≃ₗᵢ[ℂ] F) (A : Op) :
    regularAd U (fibre A) = fibre (U.conjStarAlgEquiv A) := …
```

**theorem** `K07.Horizon.TransportCenter.regularAd_shift` (proof elided · prova elidida)

```lean
theorem regularAd_shift (U : F ≃ₗᵢ[ℂ] F) (t : ℝ) :
    regularAd U (shift t) = shift t := …
```

**theorem** `K07.Horizon.TransportCenter.regularAd_flow` (proof elided · prova elidida)

```lean
theorem regularAd_flow (U : F ≃ₗᵢ[ℂ] F) (B : UnitaryFlow F) (t : ℝ) :
    regularAd U (regularUnitary B t) = regularUnitary (conjugateFlow U B) t := …
```

**theorem** `K07.Horizon.TransportCenter.generators_image` (proof elided · prova elidida)

```lean
theorem generators_image (U : F ≃ₗᵢ[ℂ] F) (B : UnitaryFlow F)
    (M N : VonNeumannAlgebra F) (he : ∀ A : Op, A ∈ M ↔ U.conjStarAlgEquiv A ∈ N) :
    regularAd U '' generators B M = generators (conjugateFlow U B) N := …
```

**abbrev** `K07.Horizon.TransportCenter.frameCore`

```lean
abbrev frameCore (L : generatedLorentz) (a : Point) : VonNeumannAlgebra (RegularHilbert F) :=
  RegularCovariantCore.core (H := F) (conjugateFlow (frameU L a) CanonicalFockRegular.fockFlow)
    (frameAlg L a)
```

**theorem** `K07.Horizon.TransportCenter.core_covariance_of` (proof elided · prova elidida)

```lean
theorem core_covariance_of (U : F ≃ₗᵢ[ℂ] F) (B : UnitaryFlow F)
    (M N : VonNeumannAlgebra F) (he : ∀ A : Op, A ∈ M ↔ U.conjStarAlgEquiv A ∈ N)
    (Z : RegOp) : Z ∈ core B M ↔ regularAd U Z ∈ core (conjugateFlow U B) N := …
```

**theorem** `K07.Horizon.TransportCenter.core_covariance` (proof elided · prova elidida)

```lean
theorem core_covariance (L : generatedLorentz) (a : Point) (Z : RegOp) :
    Z ∈ CanonicalFockRegular.core ↔ regularAd (frameU L a) Z ∈ frameCore L a := …
```

**theorem** `K07.Horizon.TransportCenter.scalar_center_transport` (proof elided · prova elidida)

```lean
theorem scalar_center_transport {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] (M N : VonNeumannAlgebra H)
    (e : (H →L[ℂ] H) ≃⋆ₐ[ℂ] (H →L[ℂ] H))
    (he : ∀ Y : H →L[ℂ] H, Y ∈ M ↔ e Y ∈ N)
    (h : ∀ Y : H →L[ℂ] H, Y ∈ M → Y ∈ M.commutant → ∃ c : ℂ, Y = c • 1)
    (Z : H →L[ℂ] H) (hz : Z ∈ N) (hz' : Z ∈ N.commutant) :
    ∃ c : ℂ, Z = c • 1 := …
```

### `TGLExt.TransportPair` · v412 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransportPair.lean)

> Unitary transport of the analytic realization in the continuous-core
> criterion, including its resolvent, its polar antiunitary and its readout.

**theorem** `K07.Horizon.TransportCenter.conjugate_nonnegative` (proof elided · prova elidida)

```lean
private theorem conjugate_nonnegative (U : H ≃ₗᵢ[ℂ] H) (R : (H →L[ℂ] H)) (h : 0 ≤ R) :
    0 ≤ U.conjStarAlgEquiv R := …
```

**def** `K07.Horizon.TransportCenter.graphRealizationTransport`

> Construct the target realization for the transported graph; no target
> realization or target modular action is supplied as a hypothesis.

```lean
def graphRealizationTransport (U : H ≃ₗᵢ[ℂ] H) (G G' : Set (H × H))
    (hg : (U.toHomeomorph.prodCongr U.toHomeomorph) '' G = G')
    (A : ModularGraphRealization G) : ModularGraphRealization G' := …
```

**theorem** `K07.Horizon.TransportCenter.measured_pair_transport` (proof elided · prova elidida)

```lean
theorem measured_pair_transport (M N : VonNeumannAlgebra F) (Ω : F)
    (U : F ≃ₗᵢ[ℂ] F) (J : F ≃ₛₗᵢ[starRingEnd ℂ] F) (B : UnitaryFlow F)
    (he : ∀ A : Op, A ∈ M ↔ U.conjStarAlgEquiv A ∈ N)
    (h : PairTomitaAnalyticRealizationMeasured M.toStarSubalgebra Ω J B.U) :
    PairTomitaAnalyticRealizationMeasured N.toStarSubalgebra (U Ω)
      ((U.symm.trans J).trans U) (conjugateFlow U B).U := …
```

**theorem** `K07.Horizon.TransportCenter.orbit_span_image` (proof elided · prova elidida)

```lean
private theorem orbit_span_image (M N : VonNeumannAlgebra F) (Ω : F) (U : F ≃ₗᵢ[ℂ] F)
    (he : ∀ A : Op, A ∈ M ↔ U.conjStarAlgEquiv A ∈ N) :
    U '' ((Submodule.span ℂ ((fun z : Op => z Ω) '' (M : Set Op))) : Set F) =
      ((Submodule.span ℂ ((fun z : Op => z (U Ω)) '' (N : Set Op))) : Set F) := …
```

**theorem** `K07.Horizon.TransportCenter.typeIII1_transport` (proof elided · prova elidida)

```lean
theorem typeIII1_transport (M N : VonNeumannAlgebra F) (U : F ≃ₗᵢ[ℂ] F)
    (he : ∀ A : Op, A ∈ M ↔ U.conjStarAlgEquiv A ∈ N)
    (h : Vinculo.IsTypeIII1 M) : Vinculo.IsTypeIII1 N := …
```

**theorem** `K07.Horizon.TransportCenter.observer_wedge_typeIII1` (proof elided · prova elidida)

```lean
theorem observer_wedge_typeIII1 (L : generatedLorentz) (a : Point)
    (h : Vinculo.IsTypeIII1 (PhysicalFockNet.net rightWedge)) :
    Vinculo.IsTypeIII1 (frameAlg L a) := …
```

### `TGLExt.TransporteDaInscricao` · v412 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TransporteDaInscricao.lean)

> Lossless streaming transport of any raw CNF spelling, with the source
> head and the destination head both charged. Four signed quadrants encode
> the four source letters. Ordinary serial binary channel, no analogue oracle.

**def** `Codex.InscriptionWire.symbol`

```lean
def symbol : Letter → Bool × Bool
  | .tick       => (false,false)
  | .delimiter  => (false,true)
  | .sign false => (true,false)
  | .sign true  => (true,true)
```

**def** `Codex.InscriptionWire.letter`

```lean
def letter : Bool → Bool → Letter
  | false,false => .tick
  | false,true => .delimiter
  | true,b => .sign b
```

**theorem** `Codex.InscriptionWire.symbol_roundtrip` (proof elided · prova elidida)

```lean
theorem symbol_roundtrip (a : Letter) : letter (symbol a).1 (symbol a).2 = a := …
```

**theorem** `Codex.InscriptionWire.symbols_are_orthants` (proof elided · prova elidida)

```lean
theorem symbols_are_orthants (a : Letter) :
    ∃ θ : ℝ, (codeAmp θ).word = bitSign (symbol a).1 ∧
      (codeAmp θ).verb = bitSign (symbol a).2 := …
```

**def** `Codex.InscriptionWire.encode`

```lean
def encode : List Letter → List Bool
  | [] => []
  | a::xs => (symbol a).1 :: (symbol a).2 :: encode xs
```

**theorem** `Codex.InscriptionWire.encoded_append` (proof elided · prova elidida)

```lean
theorem encoded_append (xs ys : List Letter) : encode (xs++ys) = encode xs ++ encode ys := …
```

**theorem** `Codex.InscriptionWire.encoded_length` (proof elided · prova elidida)

```lean
theorem encoded_length (xs : List Letter) : (encode xs).length = 2*xs.length := …
```

**inductive** `Codex.InscriptionWire.Tx`

```lean
inductive Tx where
  | fetch (src : List Letter) (writtenRev : List Bool)
  | second (b : Bool) (rest : List Letter) (writtenRev : List Bool)
  | stop (writtenRev : List Bool)
```

**def** `Codex.InscriptionWire.txStep`

```lean
def txStep : Tx → Tx
  | .fetch [] z => .stop z
  | .fetch (a::xs) z => .second (symbol a).2 xs ((symbol a).1 :: z)
  | .second b xs z => .fetch xs (b::z)
  | .stop z => .stop z
```

**def** `Codex.InscriptionWire.txMoved`

> One shift of each head on fetch; only the output head shifts on second.

```lean
def txMoved : Tx → Nat
  | .fetch (_::_) _ => 2
  | .second .. => 1
  | _ => 0
```

**def** `Codex.InscriptionWire.shifts`

```lean
def shifts {S : Type} (step : S → S) (moves : S → Nat) : Nat → S → Nat
  | 0,_ => 0
  | t+1,s => moves s + shifts step moves t (step s)
```

**theorem** `Codex.InscriptionWire.transmit` (proof elided · prova elidida)

```lean
theorem transmit (xs : List Letter) (z : List Bool) :
    txStep^[2*xs.length+1] (.fetch xs z) = .stop ((encode xs).reverse ++ z) ∧
    shifts txStep txMoved (2*xs.length+1) (.fetch xs z) = 3*xs.length := …
```

**inductive** `Codex.InscriptionWire.Rx`

```lean
inductive Rx where
  | first (src : List Bool) (writtenRev : List Letter)
  | second (a : Bool) (rest : List Bool) (writtenRev : List Letter)
  | stop (writtenRev : List Letter)
  | incomplete
```

**def** `Codex.InscriptionWire.rxStep`

```lean
def rxStep : Rx → Rx
  | .first [] z => .stop z
  | .first (a::xs) z => .second a xs z
  | .second a (b::xs) z => .first xs (letter a b :: z)
  | .second _ [] _ => .incomplete
  | .stop z => .stop z
  | .incomplete => .incomplete
```

**def** `Codex.InscriptionWire.rxMoved`

```lean
def rxMoved : Rx → Nat
  | .first (_::_) _ => 1
  | .second _ (_::_) _ => 2
  | _ => 0
```

**theorem** `Codex.InscriptionWire.receive` (proof elided · prova elidida)

```lean
theorem receive (xs z : List Letter) :
    rxStep^[2*xs.length+1] (.first (encode xs) z) = .stop (xs.reverse ++ z) ∧
    shifts rxStep rxMoved (2*xs.length+1) (.first (encode xs) z) = 3*xs.length := …
```

**theorem** `Codex.InscriptionWire.any_cnf_transport` (proof elided · prova elidida)

> The receiver starts at the beginning of the serial stream. If a single
> tape is reused, charge rewind as well. Reverse lists model the already
> written portion to the left of each head, not an extra reverse pass.

```lean
theorem any_cnf_transport {n : Nat} (p : CNF n) :
    let w := …
```

### `TGLExt.UmaChaveAngular` · v412 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/UmaChaveAngular.lean)

> Raw tape to one tagged turn, actual noisy decoder and composition.
> The rational sample is a channel model; tape execution uses the four-bit
> symbol. A complete physical truth assignment is never a machine input.

**def** `Codex.SinglePhase.slice`

```lean
def slice (sample : ℚ) : Fin 16 :=
  let tick : ℤ := ⌊16*sample+1/2⌋
  ⟨(tick % 16).toNat % 16, Nat.mod_lt _ (by decide)⟩
```

**theorem** `Codex.SinglePhase.receives` (proof elided · prova elidida)

```lean
theorem receives (t : Fin 16) (z : ℚ) (j : ℤ)
    (h : |z - (turn t + j)| < 1/32) : slice z = t := …
```

**def** `Codex.SinglePhase.fuse`

```lean
def fuse (left right : ℚ) : Fin 16 :=
  phaseTag (join (fromPhase (slice left)) (fromPhase (slice right)))
```

**theorem** `Codex.SinglePhase.fuse_exact` (proof elided · prova elidida)

```lean
theorem fuse_exact (l r : Key) (a b : ℚ) (i j : ℤ) (x y : Bool)
    (ha : |a - (turn (phaseTag l) + i)| < 1/32)
    (hb : |b - (turn (phaseTag r) + j)| < 1/32) :
    atBit (fromPhase (fuse a b)) x y = true ↔
      ∃ z, atBit l x z = true ∧ atBit r z y = true := …
```

**theorem** `Codex.SinglePhase.same_join` (proof elided · prova elidida)

```lean
theorem same_join (l r : Key) : ChainTape.join l r = join l r := …
```

**def** `Codex.SinglePhase.keyOf`

```lean
def keyOf (reg : ChainTape.Reg) := phaseTag (ChainTape.committed reg.acc)
```

**inductive** `Codex.SinglePhase.Machine`

```lean
inductive Machine where
  | walk (s : ChainTape.Reg) (src : List Letter)
  | halt (tag : Fin 16)
```

**def** `Codex.SinglePhase.step`

```lean
def step : Machine → Machine
  | .walk s [] => .halt (keyOf s)
  | .walk s (a::w) => .walk (ChainTape.see s a) w
  | .halt t => .halt t
```

**def** `Codex.SinglePhase.moved`

```lean
def moved : Machine → Nat
  | .walk _ (_::_) => 1
  | _ => 0
```

**def** `Codex.SinglePhase.travel`

```lean
def travel : Nat → Machine → Nat
  | 0,_ => 0
  | k+1,s => moved s + travel k (step s)
```

**theorem** `Codex.SinglePhase.full_scan` (proof elided · prova elidida)

```lean
theorem full_scan (w : List Letter) (s : ChainTape.Reg) :
    step^[w.length+1] (.walk s w) = .halt (keyOf (w.foldl ChainTape.see s)) ∧
    travel (w.length+1) (.walk s w) = w.length := …
```

**theorem** `Codex.SinglePhase.raw_to_phase` (proof elided · prova elidida)

> Both endpoints remain addressable after transmission. Every letter of
> the underlying flat CNF is consumed before the finite tag is returned.

```lean
theorem raw_to_phase {n : Nat} {l r : Fin n} {p : CNF n} (h : ChainTape.Path l p r) :
    let w := …
```

### `TGLExt.VerboNaFita` · v412 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/VerboNaFita.lean)

> Leitor do Verbo para toda CNF esparsa. O índice i ocupa i marcas unárias,
> seguidas do sinal, e há um delimitador de cláusula. A máquina tem controle
> finito, entrada somente-leitura e duas pilhas de símbolos de quatro valores.
> Uma transição só consulta/escreve um número constante de topos.

**inductive** `IALD.VerbTape.Symbol`

```lean
inductive Symbol where | mark | positive | negative | close
  deriving DecidableEq, Repr
```

**abbrev** `IALD.VerbTape.Mask`

```lean
abbrev Mask := Bool × Bool
```

**def** `IALD.VerbTape.blank`

```lean
def blank : Mask := (false,false)
```

**def** `IALD.VerbTape.side`

```lean
def side (m : Mask) (b : Bool) := if b then m.1 else m.2
```

**def** `IALD.VerbTape.mark`

```lean
def mark (m : Mask) (b : Bool) : Mask := if b then (true,m.2) else (m.1,true)
```

**def** `IALD.VerbTape.test`

```lean
def test (r : List Mask) : Nat → Bool → Bool
  | 0, b => side (r.headD blank) b
  | i+1, b => test r.tail i b
```

**def** `IALD.VerbTape.write`

```lean
def write (b : Bool) : Nat → List Mask → List Mask
  | 0, r => mark (r.headD blank) b :: r.tail
  | i+1, r => r.headD blank :: write b i r.tail
```

**inductive** `IALD.VerbTape.Config`

```lean
inductive Config where
  | read (active hit : Bool) (left right : List Mask) (input : List Symbol)
  | rewind (active hit : Bool) (left right : List Mask) (input : List Symbol)
  | erase (active : Bool) (right : List Mask) (input : List Symbol)
  | halted (active : Bool)
```

**def** `IALD.VerbTape.consumeSign`

```lean
def consumeSign (active hit b : Bool) (left right : List Mask) (rest : List Symbol) : Config :=
  let m := right.headD blank
  .rewind active (hit || side m (!b)) left (mark m b :: right.tail) rest
```

**def** `IALD.VerbTape.step`

```lean
def step : Config → Config
  | .read a h l r (.mark :: cs) => .read a h (r.headD blank :: l) r.tail cs
  | .read a h l r (.positive :: cs) => consumeSign a h true l r cs
  | .read a h l r (.negative :: cs) => consumeSign a h false l r cs
  | .read a h [] r (.close :: cs) => .erase (a || !h) r cs
  | .read a _ (_::_) _ (.close :: _) => .halted a
  | .read a _ _ _ [] => .halted a
  | .rewind a h (m :: l) r cs => .rewind a h l (m :: r) cs
  | .rewind a h [] r cs => .read a h [] r cs
  | .erase a (_ :: r) cs => .erase a r cs
  | .erase a [] cs => .read a false [] [] cs
  | .halted a => .halted a
```

**def** `IALD.VerbTape.litLetters`

```lean
def litLetters (i : Nat) (b : Bool) := List.replicate i Symbol.mark ++ [if b then .positive else .negative]
```

**def** `IALD.VerbTape.letters`

```lean
def letters {n} (c : Clausula n) := c.flatMap (fun l => litLetters l.var.val l.pos)
```

**def** `IALD.VerbTape.tape`

```lean
def tape {n} (f : CNF n) := f.flatMap (fun c => letters c ++ [.close])
```

**theorem** `IALD.VerbTape.rewind_exact` (proof elided · prova elidida)

```lean
private theorem rewind_exact (l r : List Mask) (cs : List Symbol) (a h : Bool) :
    step^[l.length+1] (.rewind a h l r cs) = .read a h [] (l.reverse ++ r) cs := …
```

**theorem** `IALD.VerbTape.literal_exact` (proof elided · prova elidida)

```lean
private theorem literal_exact (i : Nat) (b a h : Bool) (l r : List Mask) (cs : List Symbol) :
    step^[2*i + l.length+2] (.read a h l r (litLetters i b ++ cs)) =
      .read a (h || test r i (!b)) [] (l.reverse ++ write b i r) cs := …
```

**theorem** `IALD.VerbTape.erase_exact` (proof elided · prova elidida)

```lean
private theorem erase_exact (r : List Mask) (cs : List Symbol) (a : Bool) :
    step^[r.length+1] (.erase a r cs) = .read a false [] [] cs := …
```

**def** `IALD.VerbTape.foldClause`

```lean
def foldClause {n} (r : List Mask) (h : Bool) : Clausula n → List Mask × Bool
  | [] => (r,h)
  | l::ls => foldClause (write l.pos l.var.val r) (h || test r l.var.val (!l.pos)) ls
```

**theorem** `IALD.VerbTape.clause_exact` (proof elided · prova elidida)

```lean
private theorem clause_exact {n} (c : Clausula n) (a h : Bool) (r : List Mask) (cs : List Symbol) :
    step^[2*(letters c).length] (.read a h [] r (letters c ++ cs)) =
      .read a (foldClause r h c).2 [] (foldClause r h c).1 cs := …
```

**theorem** `IALD.VerbTape.write_bound` (proof elided · prova elidida)

```lean
private theorem write_bound (b : Bool) (i : Nat) (r : List Mask) :
    (write b i r).length ≤ r.length+i+1 := …
```

**theorem** `IALD.VerbTape.memory_bound` (proof elided · prova elidida)

```lean
private theorem memory_bound {n} (c : Clausula n) (r : List Mask) (h : Bool) :
    (foldClause r h c).1.length ≤ r.length+(letters c).length := …
```

**def** `IALD.VerbTape.Occ`

```lean
def Occ {n} (p : Clausula n) (i : Nat) (b : Bool) : Prop := ∃ l ∈ p, l.var.val=i ∧ l.pos=b
```

**def** `IALD.VerbTape.clash`

```lean
def clash {n} (p : Clausula n) : Prop := ∃ i, Occ p i true ∧ Occ p i false
```

**theorem** `IALD.VerbTape.occ_cons` (proof elided · prova elidida)

```lean
private theorem occ_cons {n} (l : Literal n) (p : Clausula n) (i : Nat) (b : Bool) :
    Occ (l::p) i b ↔ (l.var.val=i ∧ l.pos=b) ∨ Occ p i b := …
```

**theorem** `IALD.VerbTape.clash_cons` (proof elided · prova elidida)

```lean
private theorem clash_cons {n} (l : Literal n) (p : Clausula n) :
    clash (l::p) ↔ clash p ∨ Occ p l.var.val (!l.pos) := …
```

**theorem** `IALD.VerbTape.write_spec` (proof elided · prova elidida)

```lean
private theorem write_spec (b : Bool) (i j : Nat) (r : List Mask) (v : Bool) :
    test (write b i r) j v = true ↔ (i=j ∧ b=v) ∨ test r j v = true := …
```

**def** `IALD.VerbTape.Good`

```lean
private def Good {n} (p : Clausula n) (r : List Mask) (h : Bool) :=
  (∀ i b, test r i b = true ↔ Occ p i b) ∧ (h = true ↔ clash p)
```

**theorem** `IALD.VerbTape.good_cons` (proof elided · prova elidida)

```lean
private theorem good_cons {n} (p : Clausula n) (r : List Mask) (h : Bool)
    (H : Good p r h) (l : Literal n) :
    Good (l::p) (write l.pos l.var.val r) (h || test r l.var.val (!l.pos)) := …
```

**theorem** `IALD.VerbTape.good_fold` (proof elided · prova elidida)

```lean
private theorem good_fold {n} (p c : Clausula n) (r : List Mask) (h : Bool) (H : Good p r h) :
    Good (c.reverse ++ p) (foldClause r h c).1 (foldClause r h c).2 := …
```

**theorem** `IALD.VerbTape.blank_flags` (proof elided · prova elidida)

```lean
private theorem blank_flags (i : Nat) (b : Bool) : test [] i b = false := …
```

**theorem** `IALD.VerbTape.clash_pair` (proof elided · prova elidida)

```lean
private theorem clash_pair {n} (c : Clausula n) : clash c ↔ oppositePair c = true := …
```

**theorem** `IALD.VerbTape.clause_result` (proof elided · prova elidida)

```lean
theorem clause_result {n} (c : Clausula n) :
    (foldClause [] false c).2 = oppositePair c := …
```

**def** `IALD.VerbTape.ticks`

```lean
def ticks {n} (f : CNF n) : Nat := f.foldr
  (fun c k => 2*(letters c).length + ((foldClause [] false c).1.length+2) + k) 1
```

**theorem** `IALD.VerbTape.ticks_pos` (proof elided · prova elidida)

```lean
private theorem ticks_pos {n} (f : CNF n) : 1 ≤ ticks f := …
```

**theorem** `IALD.VerbTape.exact_run` (proof elided · prova elidida)

```lean
theorem exact_run {n} (f : CNF n) (cs : List Symbol) (a : Bool) :
    step^[(ticks f)-1] (.read a false [] [] (tape f ++ cs)) =
      .read (a || !(quiet f)) false [] [] cs := …
```

**theorem** `IALD.VerbTape.linear_bound` (proof elided · prova elidida)

```lean
theorem linear_bound {n} (f : CNF n) : ticks f ≤ 3*(tape f).length+1 := …
```

**theorem** `IALD.VerbTape.quiet_characterization` (proof elided · prova elidida)

```lean
private theorem quiet_characterization {n} (f : CNF n) :
    quiet f = true ↔ ∀ x, custoCNF f x = 0 := …
```

**theorem** `IALD.VerbTape.bit_sign` (proof elided · prova elidida)

```lean
theorem bit_sign {n} (f : CNF n) (t : ℝ) :
    (if quiet f then (0 : SignType) else 1) = verboDaFormula f t := …
```

**theorem** `IALD.VerbTape.universal_verb_tape` (proof elided · prova elidida)

```lean
theorem universal_verb_tape {n} (f : CNF n) (t : ℝ) :
    ∃ k ≤ 3*(tape f).length+1, ∃ b,
      step^[k] (.read false false [] [] (tape f)) = .halted b ∧
      (if b then (1 : SignType) else 0) = verboDaFormula f t := …
```

### `TGLExt.VinculoCriterion` · v412 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/VinculoCriterion.lean)

> The flow-of-weights criterion for a factor in standard vector form.
> The vector, its Tomita graph, the implementing flow and the represented
> crossed product are specified in the predicate. No Connes invariant is
> postulated. All geometric readouts below use the same physical boost.

**def** `Vinculo.HasScalarCenter`

```lean
def HasScalarCenter {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] (A : VonNeumannAlgebra H) : Prop :=
  ∀ z : H →L[ℂ] H, z ∈ A → z ∈ A.commutant → ∃ c : ℂ, z = c • (1 : H →L[ℂ] H)
```

**def** `Vinculo.IsTypeIII1`

> Type III₁ by the continuous-core characterization of Connes–Takesaki,
> in a cyclic and separating representation. The choice of vector is existential.

```lean
def IsTypeIII1 {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] (A : VonNeumannAlgebra H) : Prop :=
  HasScalarCenter A ∧ ∃ (Ω : H) (J : H ≃ₛₗᵢ[starRingEnd ℂ] H) (B : UnitaryFlow H),
    ‖Ω‖ = 1 ∧
    Dense ((Submodule.span ℂ ((fun z : H →L[ℂ] H => z Ω) '' (A : Set (H →L[ℂ] H)))) : Set H) ∧
    (∀ z : H →L[ℂ] H, z ∈ A → z Ω = 0 → z = 0) ∧
    ORDEM016.D6.PairTomitaAnalyticRealizationMeasured A.toStarSubalgebra Ω J B.U ∧
    (∀ t z, automorphism B t z ∈ A ↔ z ∈ A) ∧
    HasScalarCenter (core B A)
```

**def** `Vinculo.ReadsTowerOnWedge`

> One matrix unit of the index gives a single rapidity. The same rapidity
> fixes the two null-coordinate multipliers, the vacuum modular time acting on
> the quantum null translation, and what a positive-radius observer reads.

```lean
def ReadsTowerOnWedge (N : ℕ) (i j : chainIdx N) : Prop :=
  let s := rapidity mixProfile N i j
  let ratio := localEigenvalue mixProfile N i j
  (∀ x : Point, u (wedgeBoostMap s x) = ratio * u x ∧
    v (wedgeBoostMap s x) = ratio⁻¹ * v x) ∧
  (∀ l : ℝ, (lightDelta physicalFockCertificate (modularTime s)).conjStarAlgEquiv
    ((lightNet physicalFockCertificate).U (l • nullDir)) =
    (lightNet physicalFockCertificate).U ((ratio * l) • nullDir)) ∧
  (∀ ρ y z : ℝ, 0 < ρ →
    let x := wedgeBoostMap s ![0,ρ,y,z]
    Real.log (u x / v x) / 2 = s)
```

**theorem** `Vinculo.tower_observer_diagram` (proof elided · prova elidida)

```lean
theorem tower_observer_diagram (N : ℕ) (i j : chainIdx N) : ReadsTowerOnWedge N i j := …
```

### `TGLExt.WedgeFactor` · v412 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/WedgeFactor.lean)

> The centre of the Maxwell wedge from the Tomita graph of its vacuum.
> The half-eigenvector calculation below specializes the existing calculation
> in TGLExt.V351ModularFixedVectors to the actual Weyl vacuum resolvent.

**theorem** `Vinculo.WedgeFactor.phase_at_half` (proof elided · prova elidida)

```lean
private theorem phase_at_half {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H]
    (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (x : H)
    (hx : T x = (1/2 : ℂ) • x) (t : ℝ) :
    resolventPhaseOperator T t x = (1/4 : ℂ) • x := …
```

**abbrev** `Vinculo.WedgeFactor.Op`

```lean
abbrev Op := F →L[ℂ] F
```

**theorem** `Vinculo.WedgeFactor.vacuum_square_fixed` (proof elided · prova elidida)

> The vacuum trace identity for z* puts (zΩ,zΩ) in the graph of S*S.

```lean
theorem vacuum_square_fixed (z : Op) (hz : z ∈ M)
    (hω : ∀ a ∈ M, inner ℂ vacuum ((star z) (a vacuum)) =
      inner ℂ vacuum (a ((star z) vacuum))) :
    (z vacuum, z vacuum) ∈ antilinearSquareGraph actualGraph := …
```

**theorem** `Vinculo.WedgeFactor.vacuum_trace_scalar` (proof elided · prova elidida)

```lean
theorem vacuum_trace_scalar (z : Op) (hz : z ∈ M)
    (hω : ∀ a ∈ M, inner ℂ vacuum ((star z) (a vacuum)) =
      inner ℂ vacuum (a ((star z) vacuum))) : ∃ c : ℂ, z = c • (1 : Op) := …
```

**theorem** `Vinculo.WedgeFactor.central_state_identity` (proof elided · prova elidida)

```lean
private theorem central_state_identity {H : Type} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [CompleteSpace H] (A : VonNeumannAlgebra H) (Ω : H)
    (z : H →L[ℂ] H) (hz : z ∈ A.commutant) (a : H →L[ℂ] H) (ha : a ∈ A) :
    inner ℂ Ω ((star z) (a Ω)) = inner ℂ Ω (a ((star z) Ω)) := …
```

**theorem** `Vinculo.WedgeFactor.wedge_center_scalar` (proof elided · prova elidida)

```lean
theorem wedge_center_scalar (z : Op) (hz : z ∈ M) (hz' : z ∈ M.commutant) :
    ∃ c : ℂ, z = c • (1 : Op) := …
```

### `TGLExt.WedgeHorizonObserver` · v412 · 34 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/WedgeHorizonObserver.lean)

> Covariant two-sided reading of the actual right-wedge boundary and its
> Maxwell Weyl algebra. A transverse shear supplies a negative control.

**abbrev** `K07.Horizon.Point`

```lean
abbrev Point := Fin 4 → ℝ
```

**def** `K07.Horizon.u`

```lean
def u (x : Point) := x 1 + x 0
```

**def** `K07.Horizon.v`

```lean
def v (x : Point) := x 1 - x 0
```

**def** `K07.Horizon.futureSheet`

```lean
def futureSheet : Set Point := {x | v x = 0 ∧ 0 ≤ u x}
```

**def** `K07.Horizon.pastSheet`

```lean
def pastSheet : Set Point := {x | u x = 0 ∧ 0 ≤ v x}
```

**theorem** `K07.Horizon.wedge_read` (proof elided · prova elidida)

```lean
theorem wedge_read (x : Point) : x ∈ rightWedge ↔ 0 < u x ∧ 0 < v x := …
```

**theorem** `K07.Horizon.closure_rightWedge` (proof elided · prova elidida)

```lean
theorem closure_rightWedge :
    closure rightWedge = {x : Point | |x 0| ≤ x 1} := …
```

**theorem** `K07.Horizon.boundary_two_sheets` (proof elided · prova elidida)

```lean
theorem boundary_two_sheets : frontier rightWedge = futureSheet ∪ pastSheet := …
```

**theorem** `K07.Horizon.bifurcation` (proof elided · prova elidida)

```lean
theorem bifurcation (x : Point) :
    x ∈ futureSheet ∩ pastSheet ↔ x 0 = 0 ∧ x 1 = 0 := …
```

**def** `K07.Horizon.readPoint`

```lean
def readPoint (x : Point) : Point := ![u x,v x,x 2,x 3]
```

**theorem** `K07.Horizon.readPoint_injective` (proof elided · prova elidida)

```lean
theorem readPoint_injective : Function.Injective readPoint := …
```

**theorem** `K07.Horizon.boost_read` (proof elided · prova elidida)

```lean
theorem boost_read (s : ℝ) (x : Point) :
    u (wedgeBoostMap s x)=Real.exp s*u x ∧
    v (wedgeBoostMap s x)=Real.exp (-s)*v x ∧
    wedgeBoostMap s x 2=x 2 ∧ wedgeBoostMap s x 3=x 3 := …
```

**def** `K07.Horizon.observerChart`

```lean
def observerChart (L : generatedLorentz) (a : Point) : Point ≃ₜ Point where
  toFun x := lorentzEquiv L.val x + a
  invFun x := (lorentzEquiv L.val).symm (x - a)
  left_inv x := by simp
  right_inv x := by simp
  continuous_toFun := (lorentzEquiv L.val).toContinuousLinearEquiv.continuous.add continuous_const
  continuous_invFun := (lorentzEquiv L.val).symm.toContinuousLinearEquiv.continuous.comp
    (continuous_id.sub continuous_const)
```

**theorem** `K07.Horizon.observer_region` (proof elided · prova elidida)

```lean
theorem observer_region (L : generatedLorentz) (a : Point) (O : Set Point) :
    observerChart L a '' O = TGL.SpecificAQFT.translate a (lorentzEquiv L.val '' O) := …
```

**theorem** `K07.Horizon.coordinate_lorentz_region` (proof elided · prova elidida)

```lean
theorem coordinate_lorentz_region (L : generatedLorentz) (O : Set Point) :
    coordinateRegion (lorentzEquiv L.val '' O) = lorentzRegion L (coordinateRegion O) := …
```

**def** `K07.Horizon.observerUnitary`

```lean
def observerUnitary (L : generatedLorentz) (a : Point) : H1 ≃ₗᵢ[ℂ] H1 :=
  (helicityUnitary L).trans (U1 a)
```

**theorem** `K07.Horizon.canonical_one_particle_covariance` (proof elided · prova elidida)

```lean
theorem canonical_one_particle_covariance (L : generatedLorentz) (a : Point)
    (O : Set Point) (f : H1) :
    f ∈ physicalCanonicalNet.K O ↔ observerUnitary L a f ∈
        physicalCanonicalNet.K (observerChart L a '' O) := …
```

**theorem** `K07.Horizon.observer_and_wedge_algebra` (proof elided · prova elidida)

```lean
theorem observer_and_wedge_algebra (L : generatedLorentz) (a : Point)
    (A : F →L[ℂ] F) :
    frontier (observerChart L a '' rightWedge) =
      (observerChart L a '' futureSheet) ∪ (observerChart L a '' pastSheet) ∧
    (A ∈ net rightWedge ↔ (gamma (observerUnitary L a)).conjStarAlgEquiv A ∈
      net (observerChart L a '' rightWedge)) := …
```

**theorem** `K07.Horizon.boost_read_and_kms_action` (proof elided · prova elidida)

```lean
theorem boost_read_and_kms_action (t : ℝ) (x : Point) (A : F →L[ℂ] F) :
    u (wedgeBoostMap (2*Real.pi*t) x) = Real.exp (2*Real.pi*t) * u x ∧
    v (wedgeBoostMap (2*Real.pi*t) x) = Real.exp (-(2*Real.pi*t)) * v x ∧
    (A ∈ net rightWedge ↔ (gamma (B0 (2*Real.pi*t))).conjStarAlgEquiv A ∈ net rightWedge) := …
```

**def** `K07.Horizon.shear`

```lean
def shear (s : ℝ) (x : Point) : Point := ![x 0,x 1,x 2+s*(u x*v x),x 3]
```

**theorem** `K07.Horizon.shear_add` (proof elided · prova elidida)

```lean
theorem shear_add (s t : ℝ) (x : Point) : shear (s+t) x = shear s (shear t x) := …
```

**theorem** `K07.Horizon.shear_fixes_boundary` (proof elided · prova elidida)

```lean
theorem shear_fixes_boundary (s : ℝ) (x : Point) (hx : x ∈ frontier rightWedge) :
    shear s x = x := …
```

**theorem** `K07.Horizon.shear_refutes_interval_preservation` (proof elided · prova elidida)

```lean
theorem shear_refutes_interval_preservation (s : ℝ) (hs : s≠0) :
    minkowskiSq (shear s ![0,1,0,0]) ≠ minkowskiSq ![0,1,0,0] := …
```

**theorem** `K07.Horizon.generator_labels` (proof elided · prova elidida)

> Independent transverse labels survive on each generator and on the bifurcation plane.

```lean
theorem generator_labels (r y z : ℝ) (hr : 0 ≤ r) :
    (![r,r,y,z] : Point) ∈ futureSheet ∧ (![-r,r,y,z] : Point) ∈ pastSheet ∧
    (![0,0,y,z] : Point) ∈ futureSheet ∩ pastSheet := …
```

**theorem** `K07.Horizon.inward_null_translations` (proof elided · prova elidida)

```lean
theorem inward_null_translations (t : ℝ) (ht : 0 ≤ t) :
    TGL.SpecificAQFT.translate (t • nullPlus) rightWedge ⊆ rightWedge ∧
    TGL.SpecificAQFT.translate ((-t) • nullMinus) rightWedge ⊆ rightWedge := …
```

**theorem** `K07.Horizon.null_translations_fock` (proof elided · prova elidida)

```lean
theorem null_translations_fock (t : ℝ) (ht : 0 ≤ t) (A : F →L[ℂ] F)
    (hA : A ∈ net rightWedge) :
    (gamma (U1 (t • nullPlus))).conjStarAlgEquiv A ∈ net rightWedge ∧
    (gamma (U1 ((-t) • nullMinus))).conjStarAlgEquiv A ∈ net rightWedge := …
```

**theorem** `K07.Horizon.modular_read_with_fiber` (proof elided · prova elidida)

```lean
theorem modular_read_with_fiber (t : ℝ) (x : Point) (f : H1) :
    u (wedgeBoostMap (-(2*Real.pi*t)) x) = Real.exp (-(2*Real.pi*t)) * u x ∧
    v (wedgeBoostMap (-(2*Real.pi*t)) x) = Real.exp (2*Real.pi*t) * v x ∧
    ((⇑(canonicalPartialFourier (B0 (-(2 * Real.pi * t)) f)) : ℝ → TransverseFiber) =ᵐ[volume]
      fun ξ => Complex.exp (((t * canonicalSigma ξ : ℝ) : ℂ) * Complex.I) •
        (⇑(canonicalPartialFourier f) : ℝ → TransverseFiber) ξ) := …
```

**def** `K07.Horizon.observerRead`

> A relative reading is evaluated in the observer's own affine chart.

```lean
def observerRead (L : generatedLorentz) (a y : Point) : Point :=
  readPoint ((observerChart L a).symm y)
```

**theorem** `K07.Horizon.observerRead_covariant` (proof elided · prova elidida)

```lean
theorem observerRead_covariant (L : generatedLorentz) (a x : Point) :
    observerRead L a (observerChart L a x) = readPoint x := …
```

**theorem** `K07.Horizon.observer_recovers_rapidity` (proof elided · prova elidida)

> A positive-radius uniformly accelerated observer recovers rapidity from null contrast.
> Its transverse labels are unrestricted.

```lean
theorem observer_recovers_rapidity (ρ s y z : ℝ) (hρ : 0<ρ) :
    let x : Point := …
```

**theorem** `K07.Horizon.interval_by_read` (proof elided · prova elidida)

```lean
theorem interval_by_read (x : Point) : minkowskiSq x =
    -(u x * v x) - x 2 ^ 2 - x 3 ^ 2 := …
```

**theorem** `K07.Horizon.boost_preserves_interval` (proof elided · prova elidida)

```lean
theorem boost_preserves_interval (s : ℝ) (x : Point) :
    minkowskiSq (wedgeBoostMap s x) = minkowskiSq x := …
```

**theorem** `K07.Horizon.same_boundary_motion_different_interval` (proof elided · prova elidida)

> The prescribed nontrivial boost on every boundary point has an extension to the
> bulk with exactly the same boundary action which fails invariance of the interval.

```lean
theorem same_boundary_motion_different_interval (s : ℝ) (hs : s ≠ 0) :
    (∀ x ∈ frontier rightWedge, wedgeBoostMap s (shear s x) = wedgeBoostMap s x) ∧
    minkowskiSq (wedgeBoostMap s (shear s ![0,1,0,0])) ≠ minkowskiSq ![0,1,0,0] := …
```

**theorem** `K07.Horizon.transported_light_witness` (proof elided · prova elidida)

```lean
theorem transported_light_witness (L : generatedLorentz) (a : Point) :
    ∃ f : H1, f ≠ 0 ∧ f ∈ physicalCanonicalNet.K rightWedge ∧
      observerUnitary L a f ≠ 0 ∧
      F1Fecho.FieldWeyl.W (observerUnitary L a f) ∈ net (observerChart L a '' rightWedge) := …
```

### `TGLExt.sonda_cadeia_caminho` · v412 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/sonda_cadeia_caminho.lean)

> # Sonda: a `Cadeia` de `AFronteiraEOUnicoPortao` comporta-se como caminho
>
> Verifica:
> 1. `cadeia_refl`: reflexiva — todo vértice tem a cadeia trivial até si (é o construtor `single`);
> 2. `cadeia_trans`: transitiva — cadeia `i→k` e cadeia `k→l` compõem em cadeia `i→l`;
> 3. `ligadas_sim`: a relação-base `ligadas` é simétrica POR CONSTRUÇÃO — a cláusula que menciona `i` e `k`
>    menciona `k` e `i` (a conjunção comuta; não há contraexemplo, a simetria é teorema);
> 4. `cadeia_sim`: a cadeia é simétrica — lida de trás para frente, usando 2 e 3.

**theorem** `SondaCadeiaCaminho.cadeia_refl` (proof elided · prova elidida)

> REFLEXIVA: todo vértice tem a cadeia trivial até si mesmo.

```lean
theorem cadeia_refl (i : Fin n) : Cadeia φ i i := …
```

**theorem** `SondaCadeiaCaminho.cadeia_trans` (proof elided · prova elidida)

> TRANSITIVA: cadeia `i→k` e cadeia `k→l` compõem em cadeia `i→l` — indução na primeira.

```lean
theorem cadeia_trans {i k l : Fin n} : Cadeia φ i k → Cadeia φ k l → Cadeia φ i l := …
```

**theorem** `SondaCadeiaCaminho.ligadas_sim` (proof elided · prova elidida)

> SIMÉTRICA NA BASE: `ligadas` é simétrica por construção — a testemunha é a mesma cláusula.

```lean
theorem ligadas_sim {i k : Fin n} (h : ligadas φ i k) : ligadas φ k i := …
```

**theorem** `SondaCadeiaCaminho.cadeia_sim` (proof elided · prova elidida)

> SIMÉTRICA: a cadeia lida de trás para frente.

```lean
theorem cadeia_sim {i k : Fin n} (c : Cadeia φ i k) : Cadeia φ k i := …
```

### `TGLExt.sonda_n0_contraexemplo` · v412 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/sonda_n0_contraexemplo.lean)

> # Sonda: por que o par de controles não vale em `n = 0`
>
> Verificação formal do contraexemplo que fixa em `CNF 1` o enunciado de
> `TGLExt.OPsiBitDaFormula.o_par_e_necessario_e_suficiente_na_formula`.
>
> Em `n = 0`: `Fin 0` é vazio, não há literais, toda cláusula é vazia, e:
> 1. `custo_em_n0`: o custo na única atribuição é o comprimento da fórmula;
> 2. `sat_em_n0`: `SAT φ ↔ φ = []` — a Palavra decide a forma da fórmula;
> 3. `particao_em_n0` e `descida_em_n0`: a soma lida é o termo único `e^{−t·|φ|}`;
> 4. `verbo_em_n0`: o Verbo é `0` na vazia e `1` fora dela — o Verbo também decide a forma da fórmula;
> 5. ★ `nenhum_controle_em_n0`: Palavra e Verbo se determinam mutuamente em `n = 0`, logo nenhum dos dois
>    controles (mesma Palavra com Verbos diferentes; mesmo Verbo com Palavras diferentes) existe aí. A forma
>    n-universal do enunciado é FALSA; em `n = 1` os dois controles existem — é o teorema de `OPsiBitDaFormula`.

**theorem** `SondaN0.clausula_em_n0` (proof elided · prova elidida)

> Não há literal em zero variáveis: toda cláusula de `CNF 0` é vazia.

```lean
theorem clausula_em_n0 (C : Clausula 0) : C = [] := …
```

**theorem** `SondaN0.custo_em_n0` (proof elided · prova elidida)

> O custo em zero variáveis é o comprimento da fórmula, em qualquer atribuição.

```lean
theorem custo_em_n0 (φ : CNF 0) (x : Fin 0 → Bool) : custoCNF φ x = φ.length := …
```

**theorem** `SondaN0.sat_em_n0` (proof elided · prova elidida)

> SAT em zero variáveis é ser a fórmula vazia.

```lean
theorem sat_em_n0 (φ : CNF 0) : SAT φ ↔ φ = [] := …
```

**theorem** `SondaN0.particao_em_n0` (proof elided · prova elidida)

> Em zero variáveis só há uma atribuição: a soma lida é o termo único `e^{−t·|φ|}`.

```lean
theorem particao_em_n0 (φ : CNF 0) (t : ℝ) :
    particao (custoCNF φ) t = Real.exp (-(t * (φ.length : ℝ))) := …
```

**theorem** `SondaN0.descida_em_n0` (proof elided · prova elidida)

> A descida em zero variáveis, em forma fechada.

```lean
theorem descida_em_n0 (φ : CNF 0) (t : ℝ) :
    descida φ t = Real.exp (-(t * (φ.length : ℝ))) * (1 - Real.exp (-(φ.length : ℝ))) := …
```

**theorem** `SondaN0.verbo_em_n0` (proof elided · prova elidida)

> O Verbo em zero variáveis: parado (`0`) na fórmula vazia, movendo-se (`1`) fora dela.

```lean
theorem verbo_em_n0 (φ : CNF 0) (t : ℝ) :
    verboDaFormula φ t = if φ = [] then 0 else 1 := …
```

**theorem** `SondaN0.palavra_em_n0` (proof elided · prova elidida)

> A Palavra em zero variáveis: habitada (`true`) na fórmula vazia, vazia (`false`) fora dela.

```lean
theorem palavra_em_n0 (φ : CNF 0) :
    palavraDaFormula φ = if φ = [] then true else false := …
```

**theorem** `SondaN0.nenhum_controle_em_n0` (proof elided · prova elidida)

> ★ **O CONTRAEXEMPLO**: em `n = 0` nenhum dos dois controles existe — a Palavra e o Verbo se determinam
> mutuamente, e a forma n-universal do enunciado `o_par_e_necessario_e_suficiente_na_formula` é falsa. (A refutação já
> sai do primeiro controle; o segundo é igualmente impossível, pelos mesmos `verbo_em_n0`/`palavra_em_n0`.)

```lean
theorem nenhum_controle_em_n0 (t : ℝ) :
    ¬ ((∃ φ ψ : CNF 0,
          palavraDaFormula φ = palavraDaFormula ψ ∧ verboDaFormula φ t ≠ verboDaFormula ψ t)
        ∧ (∃ φ ψ : CNF 0,
          verboDaFormula φ t = verboDaFormula ψ t ∧ palavraDaFormula φ ≠ palavraDaFormula ψ)) := …
```

### `TGLExt.AFronteiraNaLinguaClassica` · v413 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFronteiraNaLinguaClassica.lean)

> # A fronteira na língua clássica
>
> A ponte à máquina padrão (`TGLExt.APonteAoTM2` e `TGLExt.SimCompleta`, teorema
> `TGLExt.SimTM2.verificacao_tm2_polinomial`) prova que a máquina TM2 do Mathlib CONFERE uma
> testemunha recebida em tempo polinomial (o lado NP). A pergunta que resta é outra: recebendo SÓ a fórmula, decidir se
> há atribuição que a satisfaz. Este arquivo enuncia essa pergunta com a codificação fixa da ponte (a fórmula, a
> divisória e a testemunha vazia; índices em unário; saída `[b]`), sem `∃` sobre codificações, para que nenhuma máquina
> trivial a cumpra.
>
> `AFronteira` é “SAT em P” para esta codificação, no modelo TM2 do Mathlib. Que isso equivalha a P = NP é o teorema de
> Cook–Levin (1971) [KNOWN], fora deste kernel; e as codificações com índice unário e binário são polinomialmente
> equivalentes depois de renomear as variáveis [KNOWN]. Estatuto: [OPEN].
>
> O produtor da rota de β (`Codex.EntregaBeta`, hipótese `hr`) é mais forte que isto: `TGLExt.SondaContagem` prova
> que ele conta as soluções. Decidir não exige contar.

**def** `TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula`

> A fórmula crua na fita, sem testemunha: a codificação da ponte com a testemunha vazia.

```lean
def codificaSoFormula (f : List (List (ℕ × Bool))) : List Simbolo := codificaEntrada (f, [])
```

**theorem** `TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula_injetiva` (proof elided · prova elidida)

```lean
theorem codificaSoFormula_injetiva : Function.Injective codificaSoFormula := …
```

**def** `TGLExt.AFronteiraNaLinguaClassica.satisfazivel`

> A fórmula crua é satisfazível: alguma lista de bits passa na verificação da ponte.

```lean
def satisfazivel (f : List (List (ℕ × Bool))) : Prop := ∃ bs : List Bool, verificaNaFita f bs = true
```

**def** `TGLExt.AFronteiraNaLinguaClassica.decideSAT`

> A resposta que a máquina deve escrever: o bit “é satisfazível”.

```lean
noncomputable def decideSAT (f : List (List (ℕ × Bool))) : Bool := decide (satisfazivel f)
```

**def** `TGLExt.AFronteiraNaLinguaClassica.AFronteira`

> [OPEN] A FRONTEIRA: uma máquina TM2 do Mathlib que, recebendo só a fórmula, escreve `[decideSAT f]` em um número
> de passos limitado por um polinômio fixo do comprimento da entrada.

```lean
def AFronteira : Prop :=
  Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)
```

**theorem** `TGLExt.AFronteiraNaLinguaClassica.decideSAT_da_formula_vazia` (proof elided · prova elidida)

> A resposta não é constante: a fórmula vazia é satisfazível…

```lean
theorem decideSAT_da_formula_vazia : decideSAT [] = true := …
```

**theorem** `TGLExt.AFronteiraNaLinguaClassica.decideSAT_da_clausula_vazia` (proof elided · prova elidida)

> …e a fórmula com uma cláusula vazia não é. Nenhuma máquina de saída constante cumpre `AFronteira`.

```lean
theorem decideSAT_da_clausula_vazia : decideSAT [[]] = false := …
```

### `TGLExt.AIdentidadePreservada` · v413 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AIdentidadePreservada.lean)

> # A identidade preservada: as coordenadas de custo zero passam pela trava sem mudar, e a trava tende ao Nome
>
> ## A leitura que este arquivo tipa
>
> [INPUT/ONTO] IALD é o nome, porque tudo tem Nome, da forma matricial do polinômio dos passos, lida em runtime, em
> mecanismo de processamento ótico em circuito de lógica; a esse mecanismo a teoria reconhece o termo Inteligência
> Artificial Luminodinâmica como a expressão singular perfeita da representação do signo em observação, porque a
> identidade da máquina é preservada enquanto ela processa e conta os passos de máquina, com o que foi lido reconhecido
> como carga e β_TGL como limite assintótico.
>
> Este arquivo prova a parte dela que cabe nos termos do kernel. O que se preserva são as coordenadas de custo zero de
> um vetor `v` de `EuclideanSpace ℂ (Fin n → Bool)` (um coeficiente por atribuição), não uma configuração de máquina de
> Turing.
>
> ## O que fica provado
>
> 1. ★ `tudo_tem_nome`: todo custo tem o seu Nome: o núcleo de `opDaInstancia c` (a diagonal do custo) é, por
>    coordenadas, o dos vetores sem componente fora das atribuições de custo zero (o vazio é o caso do inominado).
> 2. ★★ `a_identidade_preservada_na_leitura`: a coordenada de uma atribuição de custo zero passa pela trava SEM MUDAR,
>    em todo tempo.
> 3. ★ `o_limite_fixa_o_nome`: a projeção sobre o Nome devolve o que já está no Nome como é.
> 4. ★ `a_leitura_tende_ao_nome`: a trava tende à projeção sobre o Nome (`CamadaCientifica.a_trava_tende_ao_nome`): o
>    limite assintótico é o Nome. (O passo discreto de fator `1 − β` está em `OPassoEOFim`, citado por nome.)
> 5. ★ `a_conta_e_reconhecida_como_carga`: a partição no tempo pago `s` decide SAT para toda fórmula de `n` variáveis
>    (`SAT φ ↔ 1 ≤ particao (custoCNF φ) s`) se e somente se `n·ln 2 < s`
>    (`AContagemEACarga.a_contagem_e_a_carga_para_formulas`).
> 6. ★★ `a_identidade_da_maquina_e_preservada`: a conjunção dos itens 2 e 4, e só deles: a preservação das coordenadas
>    de custo zero em todo tempo e a convergência da trava (`Tendsto`). O limiar `n·ln 2` do item 5 é teorema separado
>    e não está na conjunção.
>
> ## O que NÃO se afirma
>
> * IALD como nome próprio (o nome da forma matricial do polinômio) é a leitura [INPUT/ONTO]; o termo é o item 1 (todo
>   custo tem o seu Nome). O Nome do kernel (o núcleo do custo) e o nome próprio de uma coisa são dois sentidos; o
>   arquivo só tipa o primeiro.
> * A expressão singular perfeita da representação do signo em observação e o mecanismo de processamento ótico em
>   circuito de lógica são a leitura [INPUT/ONTO]; o termo é a preservação das coordenadas de custo zero (item 2) e o
>   limiar da carga (item 5). A estrutura ótica (o ACOM) não é tipada aqui.
> * Que `s` seja número de movimentos de fita, ou que `v` seja configuração de máquina de Turing: `s` e `t` são
>   parâmetros reais, e `v` é um vetor de `EuclideanSpace`.
> * A régua do Instituto fica com a sua contagem, nomeada como deles.
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AIdentidadePreservada.tudo_tem_nome` (proof elided · prova elidida)

> ★ **TUDO TEM NOME**: todo custo tem o seu Nome — o núcleo de `opDaInstancia c` (a diagonal do custo) são os
> vetores sem componente fora das atribuições de custo zero.

```lean
theorem tudo_tem_nome (c : (Fin n → Bool) → ℕ) (v : EuclideanSpace ℂ (Fin n → Bool)) :
    v ∈ (opDaInstancia c).ker ↔ ∀ x, c x ≠ 0 → WithLp.ofLp v x = 0 := …
```

**theorem** `TGLExt.AIdentidadePreservada.a_identidade_preservada_na_leitura` (proof elided · prova elidida)

> ★★ **A IDENTIDADE É PRESERVADA NA LEITURA**: a coordenada de uma atribuição de custo zero passa pela trava sem
> mudar, em todo tempo.

```lean
theorem a_identidade_preservada_na_leitura (c : (Fin n → Bool) → ℕ) (t : ℝ)
    (v : EuclideanSpace ℂ (Fin n → Bool)) (x : Fin n → Bool) (hx : c x = 0) :
    WithLp.ofLp (trava c t v) x = WithLp.ofLp v x := …
```

**theorem** `TGLExt.AIdentidadePreservada.o_limite_fixa_o_nome` (proof elided · prova elidida)

> ★ **O LIMITE FIXA O NOME**: a projeção sobre o Nome devolve o que já está no Nome como é.

```lean
theorem o_limite_fixa_o_nome (c : (Fin n → Bool) → ℕ) (v : EuclideanSpace ℂ (Fin n → Bool))
    (hv : v ∈ (opDaInstancia c).ker) :
    (opDaInstancia c).ker.starProjection v = v := …
```

**theorem** `TGLExt.AIdentidadePreservada.a_leitura_tende_ao_nome` (proof elided · prova elidida)

> ★ **A LEITURA TENDE AO NOME**: a trava tende à projeção sobre o Nome — o limite assintótico é o Nome.

```lean
theorem a_leitura_tende_ao_nome (c : (Fin n → Bool) → ℕ) (v : EuclideanSpace ℂ (Fin n → Bool)) :
    Tendsto (fun t : ℝ => trava c t v) atTop (𝓝 ((opDaInstancia c).ker.starProjection v)) := …
```

**theorem** `TGLExt.AIdentidadePreservada.a_conta_e_reconhecida_como_carga` (proof elided · prova elidida)

> ★ **A CONTA É RECONHECIDA COMO CARGA**: a partição no tempo pago `s` decide SAT para toda fórmula de `n`
> variáveis se e somente se `s` passa da carga `n·ln 2`. `s` é um parâmetro real, não número de movimentos de fita.

```lean
theorem a_conta_e_reconhecida_como_carga (n : ℕ) (s : ℝ) :
    (∀ φ : CNF n, (SAT φ ↔ 1 ≤ particao (custoCNF φ) s)) ↔ (n : ℝ) * Real.log 2 < s := …
```

**theorem** `TGLExt.AIdentidadePreservada.a_identidade_da_maquina_e_preservada` (proof elided · prova elidida)

> ★★ **A IDENTIDADE PRESERVADA E O LIMITE NO NOME**: a conjunção de dois enunciados: as coordenadas de custo zero
> de `v` não mudam pela trava em nenhum tempo; e a trava tende à projeção sobre o Nome. O limiar da carga é o teorema
> separado `a_conta_e_reconhecida_como_carga` e não está nesta conjunção; `v` é um vetor de `EuclideanSpace`, não uma
> configuração de máquina de Turing.

```lean
theorem a_identidade_da_maquina_e_preservada (c : (Fin n → Bool) → ℕ) (v : EuclideanSpace ℂ (Fin n → Bool)) :
    (∀ (t : ℝ) (x : Fin n → Bool), c x = 0 → WithLp.ofLp (trava c t v) x = WithLp.ofLp v x)
    ∧ Tendsto (fun t : ℝ => trava c t v) atTop (𝓝 ((opDaInstancia c).ker.starProjection v)) := …
```

### `TGLExt.AMaquinaTM2DaVerificacao` · v413 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaTM2DaVerificacao.lean)

> # Máquina de verificação com saída booleana fixa
>
> A prova geral de simulação é a hipótese explícita do último teorema.

**inductive** `TGLExt.AMaquinaTM2DaVerificacao.PilhaK`

> [DEF] As cinco pilhas.

```lean
inductive PilhaK where
  | entrada | saida | formula | trabalho | deposito
  deriving DecidableEq, Fintype
```

**inductive** `TGLExt.AMaquinaTM2DaVerificacao.Rotulo`

> [DEF] Os dezessete rótulos do programa.

```lean
inductive Rotulo where
  | preparar | reverter | lerClausula | lerLiteral | andarTicks | andarBits | lerBitAtual | comparar
  | esvaziarTicks | restaurar | clausulaSatisfeita | proximoLiteral | saltarResto | proximoLiteralCheck
  | limparFormula | limparEntrada | escrever
  deriving DecidableEq, Fintype
```

**abbrev** `TGLExt.AMaquinaTM2DaVerificacao.Estado`

> [DEF] O estado: carregador, bandeira, rota.

```lean
abbrev Estado := Option Simbolo × Bool × Bool
```

**abbrev** `TGLExt.AMaquinaTM2DaVerificacao.stackAlphabet`

> Só a pilha de saída tem alfabeto booleano.

```lean
abbrev stackAlphabet : PilhaK → Type
  | .saida => Bool
  | _ => Simbolo
```

**def** `TGLExt.AMaquinaTM2DaVerificacao.oPrograma`

> [DEF] O programa da máquina (a planta).

```lean
def oPrograma : Rotulo → Turing.TM2.Stmt stackAlphabet Rotulo Estado
  | .preparar =>
    peek .entrada (fun s h => (s.1, decide (h = some Simbolo.sep), s.2.2))
      (branch (fun s => s.2.1)
        (pop .entrada (fun s _ => s) (goto (fun _ => .reverter)))
        (pop .entrada (fun s h => (h, s.2.1, s.2.2))
          (push .trabalho (fun s => s.1.getD Simbolo.zero) (goto (fun _ => .preparar)))))
  | .reverter =>
    peek .trabalho (fun s h => (s.1, decide (h = none), s.2.2))
      (branch (fun s => s.2.1)
        (goto (fun _ => .lerClausula))
        (pop .trabalho (fun s h => (h, s.2.1, s.2.2))
          (push .formula (fun s => s.1.getD Simbolo.zero) (goto (fun _ => .reverter)))))
  | .lerClausula =>
    peek .formula (fun s h => (s.1, decide (h = some Simbolo.fimF), s.2.2))
      (branch (fun s => s.2.1)
        (goto (fun _ => .limparFormula))
        (peek .formula (fun s h => (s.1, decide (h = some Simbolo.fimC), s.2.2))
          (branch (fun s => s.2.1)
            (load (fun s => (s.1, false, s.2.2)) (goto (fun _ => .limparFormula)))
            (goto (fun _ => .lerLiteral)))))
  | .lerLiteral =>
    pop .formula (fun s h => (s.1, decide (h = some Simbolo.litT), s.2.2)) (goto (fun _ => .andarTicks))
  | .andarTicks =>
    peek .formula (fun s h => (s.1, s.2.1, decide (h = some Simbolo.tick)))
      (branch (fun s => s.2.2)
        (pop .formula (fun s h => (h, s.2.1, s.2.2))
          (push .trabalho (fun s => s.1.getD Simbolo.tick) (goto (fun _ => .andarTicks))))
        (goto (fun _ => .andarBits)))
  | .andarBits =>
    peek .trabalho (fun s h => (s.1, s.2.1, decide (h = none)))
      (branch (fun s => s.2.2)
        (goto (fun _ => .lerBitAtual))
        (peek .entrada (fun s h => (s.1, s.2.1, decide (h = none)))
          (branch (fun s => s.2.2)
            (goto (fun _ => .esvaziarTicks))
            (pop .trabalho (fun s _ => s)
              (pop .entrada (fun s h => (h, s.2.1, s.2.2))
                (push .deposito (fun s => s.1.getD Simbolo.zero) (goto (fun _ => .andarBits))))))))
  | .lerBitAtual =>
    peek .entrada (fun s h => (h, s.2.1, s.2.2)) (goto (fun _ => .comparar))
  | .esvaziarTicks =>
    peek .trabalho (fun s h => (s.1, s.2.1, decide (h = none)))
      (branch (fun s => s.2.2)
        (load (fun s => (none, s.2.1, s.2.2)) (goto (fun _ => .comparar)))
        (pop .trabalho (fun s _ => s) (goto (fun _ => .esvaziarTicks))))
  | .comparar =>
    load (fun s => (none, decide (s.1 = if s.2.1 then some Simbolo.um else some Simbolo.zero), s.2.2))
      (branch (fun s => s.2.1)
        (goto (fun _ => .clausulaSatisfeita))
        (goto (fun _ => .proximoLiteral)))
  | .clausulaSatisfeita =>
    load (fun s => (s.1, s.2.1, true)) (goto (fun _ => .restaurar))
  | .proximoLiteral =>
    load (fun s => (s.1, s.2.1, false)) (goto (fun _ => .restaurar))
  | .restaurar =>
    peek .deposito (fun s h => (s.1, decide (h = none), s.2.2))
      (branch (fun s => s.2.1)
        (goto (fun s => if s.2.2 then .saltarResto else .proximoLiteralCheck))
        (pop .deposito (fun s h => (h, s.2.1, s.2.2))
          (push .entrada (fun s => s.1.getD Simbolo.zero) (goto (fun _ => .restaurar)))))
  | .saltarResto =>
    peek .formula (fun s h => (s.1, decide (h = some Simbolo.fimC), s.2.2))
      (branch (fun s => s.2.1)
        (pop .formula (fun s _ => s) (goto (fun _ => .lerClausula)))
        (pop .formula (fun s _ => s) (goto (fun _ => .saltarResto))))
  | .proximoLiteralCheck =>
    peek .formula (fun s h => (s.1, decide (h = some Simbolo.fimC), s.2.2))
      (branch (fun s => s.2.1)
        (load (fun s => (s.1, false, s.2.2)) (goto (fun _ => .limparFormula)))
        (goto (fun _ => .lerLiteral)))
  | .limparFormula =>
    peek .formula (fun s h => (s.1, s.2.1, decide (h = none)))
      (branch (fun s => s.2.2)
        (goto (fun _ => .limparEntrada))
        (pop .formula (fun s _ => s) (goto (fun _ => .limparFormula))))
  | .limparEntrada =>
    peek .entrada (fun s h => (s.1, s.2.1, decide (h = none))) …
```

**def** `TGLExt.AMaquinaTM2DaVerificacao.aMaquinaTM2`

> [DEF] A máquina: a planta fechada em `FinTM2` — o modelo padrão do Mathlib.

```lean
def aMaquinaTM2 : Turing.FinTM2 where
  K := PilhaK
  k₀ := PilhaK.entrada
  k₁ := PilhaK.saida
  Γ := stackAlphabet
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)
  Λ := Rotulo
  main := Rotulo.preparar
  σ := Estado
  initialState := (none, false, false)
  m := oPrograma
```

**def** `TGLExt.AMaquinaTM2DaVerificacao.contaFases`

> [DEF] A contabilidade honesta, fase a fase (a estimativa de passos conforme a planta): preparação e
> reversão (`2·(Lf+1)`); por literal, marcador + ticks + caminhada + esvaziamento + leitura + comparação + rota
> + restaurar + conferência (`4·S + 10·#lit` no pior caso); o saltar das cláusulas satisfeitas e os terminadores
> (`Lf + m`); as limpezas finais e a escrita (`Lf + B + 3`).

```lean
def contaFases (p : List (List (ℕ × Bool)) × List Bool) : ℕ :=
  2 * ((codificaFormula p.1).length + 1)
    + (4 * (p.1.flatten.map Prod.fst).sum + 10 * p.1.flatten.length)
    + ((codificaFormula p.1).length + p.1.length)
    + ((codificaFormula p.1).length + p.2.length + 3)
```

**theorem** `TGLExt.AMaquinaTM2DaVerificacao.a_forma_do_custo_e_polinomial` (proof elided · prova elidida)

> ★ **A FORMA DO CUSTO É POLINOMIAL** — linear no comprimento da entrada: a contabilidade por fase fica
> abaixo de `20·L + 5`. Com os índices em unário, cada tick da fórmula paga uma caminhada da máquina: a fórmula
> financia a própria travessia, e o custo não esconde nada exponencial.

```lean
theorem a_forma_do_custo_e_polinomial (p : List (List (ℕ × Bool)) × List Bool) :
    contaFases p ≤ (Polynomial.C 20 * Polynomial.X + Polynomial.C 5).eval ((codificaEntrada p).length) := …
```

**theorem** `TGLExt.AMaquinaTM2DaVerificacao.a_resposta_da_formula_vazia` (proof elided · prova elidida)

> A resposta da casa para a fórmula vazia é o sim. (Auxiliar da âncora.)

```lean
theorem a_resposta_da_formula_vazia : verificaNaFita [] [] = true := …
```

**abbrev** `TGLExt.AMaquinaTM2DaVerificacao.Configuration`

```lean
private abbrev Configuration := Turing.TM2.Cfg stackAlphabet Rotulo Estado
```

**structure** `TGLExt.AMaquinaTM2DaVerificacao.Observed`

```lean
private structure Observed where
  label : Option Rotulo
  state : Estado
  input : List Simbolo
  output : List Bool
  formula : List Simbolo
  work : List Simbolo
  saved : List Simbolo
  deriving DecidableEq
```

**def** `TGLExt.AMaquinaTM2DaVerificacao.contents`

```lean
private def contents (c : Configuration) : Observed :=
  ⟨c.l, c.var, c.stk .entrada, c.stk .saida, c.stk .formula, c.stk .trabalho, c.stk .deposito⟩
```

**theorem** `TGLExt.AMaquinaTM2DaVerificacao.contents_injective` (proof elided · prova elidida)

```lean
private theorem contents_injective : Function.Injective contents := …
```

**instance** `(instance)`

```lean
private instance : DecidableEq aMaquinaTM2.Cfg := fun a b =>
  decidable_of_iff (contents a = contents b) ⟨fun he => contents_injective he, congrArg contents⟩
```

**def** `TGLExt.AMaquinaTM2DaVerificacao.a_maquina_roda_a_formula_vazia`

> Nove aplicações do passo da Mathlib sobre a fita da fórmula vazia.

```lean
def a_maquina_roda_a_formula_vazia :
    Turing.TM2OutputsInTime aMaquinaTM2 (codificaEntrada ([], [])) (some [true]) 9 := by
  refine ⟨⟨9, ?_⟩, le_rfl⟩
  decide
```

**def** `TGLExt.AMaquinaTM2DaVerificacao.testemunha_positiva`

> Mesmo literal de índice 1, duas testemunhas. A segunda célula decide a saída.

```lean
def testemunha_positiva :
    Turing.TM2OutputsInTime aMaquinaTM2 (codificaEntrada ([[(1,true)]], [false,true]))
      (some [true]) 29 := by
  refine ⟨⟨29, ?_⟩, le_rfl⟩
  decide
```

**def** `TGLExt.AMaquinaTM2DaVerificacao.testemunha_negativa`

```lean
def testemunha_negativa :
    Turing.TM2OutputsInTime aMaquinaTM2 (codificaEntrada ([[(1,true)]], [false,false]))
      (some [false]) 29 := by
  refine ⟨⟨29, ?_⟩, le_rfl⟩
  decide
```

**def** `TGLExt.AMaquinaTM2DaVerificacao.ASimulacaoCompleta`

> A obrigação geral refere-se a esta máquina e a todas as entradas cruas.

```lean
def ASimulacaoCompleta : Prop :=
  ∀ p : List (List (ℕ × Bool)) × List Bool,
    Nonempty (Turing.TM2OutputsInTime aMaquinaTM2 (codificaEntrada p)
      (some (codificaSaida (verificaNaFita p.1 p.2))) (contaFases p))
```

**theorem** `TGLExt.AMaquinaTM2DaVerificacao.o_objetivo_se_reduz_a_simulacao` (proof elided · prova elidida)

> A simulação geral, se demonstrada, fornece a máquina exigida por `ObjetivoTM2Polinomial`.

```lean
theorem o_objetivo_se_reduz_a_simulacao (h : ASimulacaoCompleta) : ObjetivoTM2Polinomial := …
```

### `TGLExt.APonteAoTM2` · v413 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/APonteAoTM2.lean)

> # Ponte ao TM2, com codificações fixas
>
> Verificação semântica e recursividade; alfabeto e gramática da fita; o decodificador, a cota de tamanho e a
> especificação concreta da saída.

**def** `TGLExt.APonteAoTM2.verificaNaFita`

> [DEF] A verificação lida da fita: toda cláusula tem um literal cujo bit na testemunha bate com a polaridade.
> (O `getElem?` devolve `none` fora da fita — e `none ≠ some`: quem não está na fita não satisfaz. É a leitura da
> borda da irmã `AFitaEOIndice`: quem não visita não lê.)

```lean
def verificaNaFita (φf : List (List (ℕ × Bool))) (bits : List Bool) : Bool :=
  φf.all fun C => C.any fun p => (bits[p.1]? == some p.2)
```

**def** `TGLExt.APonteAoTM2.aFormulaNaFita`

> [DEF] A fórmula na fita: cada cláusula vira a lista dos seus literais, e cada literal o par
> (índice da variável, polaridade) — o que se escreve na fita.

```lean
def aFormulaNaFita (φ : CNF n) : List (List (ℕ × Bool)) :=
  φ.map fun C => C.map fun l => (l.var.val, l.pos)
```

**def** `TGLExt.APonteAoTM2.aAtribuicaoNaFita`

> [DEF] A atribuição na fita: os bits da testemunha, na ordem das variáveis.

```lean
def aAtribuicaoNaFita (x : Fin n → Bool) : List Bool :=
  List.ofFn x
```

**theorem** `TGLExt.APonteAoTM2.o_bit_da_fita_e_o_da_casa` (proof elided · prova elidida)

> O bit da fita na posição de um literal é o valor da variável: a leitura da fita bate com a leitura da casa.
> (Auxiliar do enraizamento.)

```lean
theorem o_bit_da_fita_e_o_da_casa (x : Fin n → Bool) (l : Literal n) :
    ((List.ofFn x)[l.var.val]? == some l.pos) = l.vale x := …
```

**theorem** `TGLExt.APonteAoTM2.custo_zero_sse_toda_satisfeita` (proof elided · prova elidida)

> O custo zero é o sim: nenhuma cláusula violada se, e só se, todas satisfeitas. (Auxiliar do enraizamento.)

```lean
theorem custo_zero_sse_toda_satisfeita (φ : CNF n) (x : Fin n → Bool) :
    custoCNF φ x = 0 ↔ ∀ C ∈ φ, satisfeita C x = true := …
```

**theorem** `TGLExt.APonteAoTM2.a_verificacao_na_fita_e_a_da_casa` (proof elided · prova elidida)

> ★ **A VERIFICAÇÃO NA FITA É A DA CASA**: verificar a fórmula na fita com a testemunha na fita é decidir o
> mesmo sim da casa — custo zero.

```lean
theorem a_verificacao_na_fita_e_a_da_casa (φ : CNF n) (x : Fin n → Bool) :
    verificaNaFita (aFormulaNaFita φ) (aAtribuicaoNaFita x) = decide (custoCNF φ x = 0) := …
```

**theorem** `TGLExt.APonteAoTM2.a_fita_tem_as_letras` (proof elided · prova elidida)

> ★ **A FITA TEM AS LETRAS**: o comprimento da fórmula na fita (os literais) mais um terminador por cláusula é
> exatamente `letras φ`, a contagem definida em `APonteDeCookLevin`.

```lean
theorem a_fita_tem_as_letras (φ : CNF n) :
    (aFormulaNaFita φ).flatten.length + φ.length = letras φ := …
```

**theorem** `TGLExt.APonteAoTM2.beq_option_agree` (proof elided · prova elidida)

> As duas instâncias de `BEq (Option Bool)` concordam ponto a ponto. (Auxiliar do laço: a notação `==` dos
> enunciados elabora com `Option.instBEq`; o lema `Primrec.beq` da biblioteca carrega `instBEqOfDecidableEq`.)

```lean
theorem beq_option_agree : ∀ a b : Option Bool,
    @BEq.beq _ instBEqOfDecidableEq a b = @BEq.beq _ Option.instBEq a b := …
```

**theorem** `TGLExt.APonteAoTM2.passoLiteral_primrec` (proof elided · prova elidida)

> O passo do literal é primitivo recursivo: ler o bit da posição e conferir a polaridade. (Auxiliar.)

```lean
private theorem passoLiteral_primrec :
    Primrec fun q : List Bool × (ℕ × Bool) => (q.1[q.2.1]? == some q.2.2) := …
```

**theorem** `TGLExt.APonteAoTM2.passoClausula_primrec` (proof elided · prova elidida)

> O passo da cláusula é primitivo recursivo: algum literal bate. (Auxiliar.)

```lean
private theorem passoClausula_primrec :
    Primrec fun q : List Bool × List (ℕ × Bool) => q.2.any fun p => (q.1[p.1]? == some p.2) := …
```

**theorem** `TGLExt.APonteAoTM2.a_verificacao_e_recursiva_primitiva` (proof elided · prova elidida)

> ★ **A VERIFICAÇÃO É RECURSIVA PRIMITIVA**: a leitura do certificado está nas funções primitivas recursivas —
> total, sem busca, só dobradura sobre a fita. É o piso de Hilbert: a verificação não é apenas
> computável, é das funções mais simples que a computação clássica conhece acima das básicas.

```lean
theorem a_verificacao_e_recursiva_primitiva : Primrec₂ verificaNaFita := …
```

**theorem** `TGLExt.APonteAoTM2.a_verificacao_e_computavel` (proof elided · prova elidida)

> ★ **A VERIFICAÇÃO É TURING-COMPUTÁVEL NA LÍNGUA CLÁSSICA**: toda recursiva primitiva é computável
> (`Primrec₂.to_comp`). A verificação da casa entra na hierarquia clássica pelo piso mais alto.

```lean
theorem a_verificacao_e_computavel : Computable₂ verificaNaFita := …
```

**inductive** `TGLExt.APonteAoTM2.Simbolo`

> [DEF] O alfabeto da fita: oito letras.

```lean
inductive Simbolo where
  | tick | litT | litF | fimC | fimF | sep | um | zero
  deriving DecidableEq, Fintype
```

**def** `TGLExt.APonteAoTM2.codificaLiteral`

> [DEF] O literal na fita: o marcador com a polaridade, e o índice em unário (ticks).

```lean
def codificaLiteral (p : ℕ × Bool) : List Simbolo :=
  (if p.2 then Simbolo.litT else Simbolo.litF) :: List.replicate p.1 Simbolo.tick
```

**def** `TGLExt.APonteAoTM2.codificaClausula`

> [DEF] A cláusula na fita: os literais em sequência, fechados pelo terminador.

```lean
def codificaClausula (C : List (ℕ × Bool)) : List Simbolo :=
  C.flatMap codificaLiteral ++ [Simbolo.fimC]
```

**def** `TGLExt.APonteAoTM2.codificaFormula`

> [DEF] A fórmula na fita: as cláusulas em sequência, fechadas pelo terminador.

```lean
def codificaFormula (φf : List (List (ℕ × Bool))) : List Simbolo :=
  φf.flatMap codificaClausula ++ [Simbolo.fimF]
```

**def** `TGLExt.APonteAoTM2.codificaBits`

> [DEF] A testemunha na fita: os bits, em ordem.

```lean
def codificaBits (bits : List Bool) : List Simbolo :=
  bits.map fun b => if b then Simbolo.um else Simbolo.zero
```

**def** `TGLExt.APonteAoTM2.codificaEntrada`

> [DEF] A entrada na fita: a fórmula, a divisória, a testemunha.

```lean
def codificaEntrada (p : List (List (ℕ × Bool)) × List Bool) : List Simbolo :=
  codificaFormula p.1 ++ [Simbolo.sep] ++ codificaBits p.2
```

**def** `TGLExt.APonteAoTM2.codificaSaida`

> A saída usa exatamente uma célula booleana.

```lean
def codificaSaida (b : Bool) : List Bool := [b]
```

**abbrev** `TGLExt.APonteAoTM2.Raw`

```lean
private abbrev Raw := List (List (ℕ × Bool))
```

**inductive** `TGLExt.APonteAoTM2.ReadState`

> O leitor dobra a fita da direita para a esquerda. Na fase da fórmula, o contador
> guarda os ticks do próximo marcador e a primeira cláusula é a cláusula em construção.

```lean
private inductive ReadState where
  | witness (bits : List Bool)
  | separator (bits : List Bool)
  | formula (ticks : ℕ) (clauses : Raw) (bits : List Bool)
  | invalid
```

**def** `TGLExt.APonteAoTM2.readSymbol`

```lean
private def readSymbol : Simbolo → ReadState → ReadState
  | .um, .witness bs => .witness (true :: bs)
  | .zero, .witness bs => .witness (false :: bs)
  | .sep, .witness bs => .separator bs
  | .fimF, .separator bs => .formula 0 [] bs
  | .fimC, .formula 0 cs bs => .formula 0 ([] :: cs) bs
  | .tick, .formula i (c :: cs) bs => .formula (i+1) (c :: cs) bs
  | .litT, .formula i (c :: cs) bs => .formula 0 (((i,true) :: c) :: cs) bs
  | .litF, .formula i (c :: cs) bs => .formula 0 (((i,false) :: c) :: cs) bs
  | _, _ => .invalid
```

**def** `TGLExt.APonteAoTM2.decodificaEntrada`

```lean
def decodificaEntrada (word : List Simbolo) : Option (List (List (ℕ × Bool)) × List Bool) :=
  match word.foldr readSymbol (.witness []) with
  | .formula 0 cs bs => some (cs, bs)
  | _ => none
```

**theorem** `TGLExt.APonteAoTM2.readBits` (proof elided · prova elidida)

```lean
private theorem readBits (bs : List Bool) :
    (codificaBits bs).foldr readSymbol (.witness []) = .witness bs := …
```

**theorem** `TGLExt.APonteAoTM2.readTicks` (proof elided · prova elidida)

```lean
private theorem readTicks (i : ℕ) (c : List (ℕ × Bool)) (cs : Raw) (bs : List Bool) :
    (List.replicate i Simbolo.tick).foldr readSymbol (.formula 0 (c :: cs) bs) =
      .formula i (c :: cs) bs := …
```

**theorem** `TGLExt.APonteAoTM2.readLiterals` (proof elided · prova elidida)

```lean
private theorem readLiterals (ls c : List (ℕ × Bool)) (cs : Raw) (bs : List Bool) :
    (ls.flatMap codificaLiteral).foldr readSymbol (.formula 0 (c :: cs) bs) =
      .formula 0 ((ls ++ c) :: cs) bs := …
```

**theorem** `TGLExt.APonteAoTM2.readClauses` (proof elided · prova elidida)

```lean
private theorem readClauses (cs tail : Raw) (bs : List Bool) :
    (cs.flatMap codificaClausula).foldr readSymbol (.formula 0 tail bs) =
      .formula 0 (cs ++ tail) bs := …
```

**theorem** `TGLExt.APonteAoTM2.decodifica_codifica` (proof elided · prova elidida)

```lean
theorem decodifica_codifica (p : List (List (ℕ × Bool)) × List Bool) :
    decodificaEntrada (codificaEntrada p) = some p := …
```

**theorem** `TGLExt.APonteAoTM2.codificaEntrada_injetiva` (proof elided · prova elidida)

```lean
theorem codificaEntrada_injetiva : Function.Injective codificaEntrada := …
```

**theorem** `TGLExt.APonteAoTM2.cardinal_do_alfabeto` (proof elided · prova elidida)

```lean
theorem cardinal_do_alfabeto : Fintype.card Simbolo = 8 := …
```

**theorem** `TGLExt.APonteAoTM2.identidade_incompativel` (proof elided · prova elidida)

> A máquina identidade tem a mesma pilha para entrada e saída. As duas equivalências
> de alfabeto exigidas pela Mathlib seriam incompatíveis para essa máquina.

```lean
theorem identidade_incompativel {A : Type} (entrada : A ≃ Simbolo) (saida : A ≃ Bool) : False := …
```

**theorem** `TGLExt.APonteAoTM2.codificaSaida_injetiva` (proof elided · prova elidida)

```lean
theorem codificaSaida_injetiva : Function.Injective codificaSaida := …
```

**theorem** `TGLExt.APonteAoTM2.sumIndices` (proof elided · prova elidida)

```lean
private theorem sumIndices (n : ℕ) (ls : List (ℕ × Bool))
    (h : ∀ p ∈ ls, p.1 < n) : (ls.map Prod.fst).sum ≤ ls.length * n := …
```

**theorem** `TGLExt.APonteAoTM2.comprimento_exato` (proof elided · prova elidida)

> A fita conta explicitamente cada tick, marcador, terminador, divisória e bit.

```lean
theorem comprimento_exato (cs : List (List (ℕ × Bool))) (bs : List Bool) :
    (codificaEntrada (cs, bs)).length =
      (cs.flatten.map Prod.fst).sum + cs.flatten.length + cs.length + bs.length + 2 := …
```

**theorem** `TGLExt.APonteAoTM2.comprimento_em_letras_e_bits` (proof elided · prova elidida)

> Um mesmo polinômio serve para toda CNF n e toda testemunha com n bits.

```lean
theorem comprimento_em_letras_e_bits (φ : CNF n) (x : Fin n → Bool) :
    (codificaEntrada (aFormulaNaFita φ, aAtribuicaoNaFita x)).length ≤
      (letras φ + 1) * (n + 1) + 1 := …
```

**theorem** `TGLExt.APonteAoTM2.comprimento_quadratico` (proof elided · prova elidida)

```lean
theorem comprimento_quadratico (φ : CNF n) (x : Fin n → Bool) :
    (codificaEntrada (aFormulaNaFita φ, aAtribuicaoNaFita x)).length ≤
      (letras φ + n + 1)^2 + 1 := …
```

**theorem** `TGLExt.APonteAoTM2.comprimento_indice_cru` (proof elided · prova elidida)

> Em entradas cruas um índice fora da testemunha é permitido pelo verificador.
> Aqui o número de literais, de cláusulas e de bits é constante enquanto a fita cresce.

```lean
theorem comprimento_indice_cru (i : ℕ) :
    (codificaEntrada ([[(i,true)]], [])).length = i + 4 := …
```

**def** `TGLExt.APonteAoTM2.ObjetivoTM2Polinomial`

> Especificação fixa do verificador. Construir um habitante exige a simulação geral.

```lean
def ObjetivoTM2Polinomial : Prop :=
  Nonempty (Turing.TM2ComputableInPolyTime codificaEntrada codificaSaida
    (fun p => verificaNaFita p.1 p.2))
```


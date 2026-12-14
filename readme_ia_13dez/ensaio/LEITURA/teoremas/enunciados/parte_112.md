<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 112 of 138 · parte 112 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_111.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_113.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.LeituraCertificada` · v412 · 33 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeituraCertificada.lean)

> The second traversal updates the two witness bits and the coverage check
> in one finite control. Each transition reads the very same work-tape cell.

**def** `Codex.CertifiedRead.combinedOp`

```lean
def combinedOp : Op (Bits × Bool) where
  literal zero pos unit cell q :=
    (cell, (evalOp.literal zero pos unit cell q.1).2,
           (guardOp.literal zero pos unit cell q.2).2)
  boundary q := (evalOp.boundary q.1, guardOp.boundary q.2)
```

**def** `Codex.CertifiedRead.witnessState`

```lean
private def witnessState (st : St (Bits × Bool)) : St Bits :=
  ⟨st.bank,st.control.1,st.first,st.head⟩
```

**def** `Codex.CertifiedRead.guardState`

```lean
private def guardState (st : St (Bits × Bool)) : St Bool :=
  ⟨st.bank,st.control.2,st.first,st.head⟩
```

**theorem** `Codex.CertifiedRead.witnessStep` (proof elided · prova elidida)

```lean
private theorem witnessStep (a : Letter) (next : List Letter) (st : St (Bits × Bool)) :
    witnessState (TwoSweeps.update combinedOp a next st) =
      TwoSweeps.update evalOp a next (witnessState st) := …
```

**theorem** `Codex.CertifiedRead.guardStep` (proof elided · prova elidida)

```lean
private theorem guardStep (a : Letter) (next : List Letter) (st : St (Bits × Bool)) :
    guardState (TwoSweeps.update combinedOp a next st) =
      TwoSweeps.update guardOp a next (guardState st) := …
```

**theorem** `Codex.CertifiedRead.projectWitness` (proof elided · prova elidida)

```lean
private theorem projectWitness (w : List Letter) (st : St (Bits × Bool)) :
    witnessState (scan combinedOp w st) = scan evalOp w (witnessState st) := …
```

**theorem** `Codex.CertifiedRead.projectGuard` (proof elided · prova elidida)

```lean
private theorem projectGuard (w : List Letter) (st : St (Bits × Bool)) :
    guardState (scan combinedOp w st) = scan guardOp w (guardState st) := …
```

**def** `Codex.CertifiedRead.resumeTogether`

```lean
def resumeTogether (st : St Unit) : St (Bits × Bool) :=
  ⟨st.bank,(beginBits,true),true,(home st.head).1⟩
```

**def** `Codex.CertifiedRead.readTape`

> Computed bits and guard after the second sweep of the original spelling.

```lean
def readTape (w : List Letter) : (Bool × Bool) × Bool :=
  let q := (scan combinedOp (returned w).1 (resumeTogether (firstSweep w))).control
  (q.1.passed, q.2)
```

**theorem** `Codex.CertifiedRead.witness_projection` (proof elided · prova elidida)

```lean
theorem witness_projection (w : List Letter) : (readTape w).1 = SecondRead.read w := …
```

**theorem** `Codex.CertifiedRead.guard_projection` (proof elided · prova elidida)

```lean
theorem guard_projection {n : Nat} (p : CNF (n+1)) :
    (readTape (original p)).2 = true ↔ covered p := …
```

**def** `Codex.CertifiedRead.headMovements`

```lean
def headMovements (w : List Letter) : Nat :=
  travel profileOp w (start emptyBank ()) + (home (firstSweep w).head).2 +
    (returned w).2 + travel combinedOp (returned w).1 (resumeTogether (firstSweep w))
```

**theorem** `Codex.CertifiedRead.at_most_seven_per_letter` (proof elided · prova elidida)

```lean
theorem at_most_seven_per_letter (w : List Letter) : headMovements w ≤ 7*w.length := …
```

**def** `Codex.CertifiedRead.classify`

> A witnessed branch stays positive even if coverage is false.

```lean
def classify (observed : (Bool × Bool) × Bool) (b : Bool) : Option Bool :=
  if lane observed.1 b then some true else if observed.2 then some false else none
```

**theorem** `Codex.CertifiedRead.positive_iff` (proof elided · prova elidida)

```lean
theorem positive_iff (observed : (Bool × Bool) × Bool) (b : Bool) :
    classify observed b = some true ↔ lane observed.1 b = true := …
```

**theorem** `Codex.CertifiedRead.negative_iff` (proof elided · prova elidida)

```lean
theorem negative_iff (observed : (Bool × Bool) × Bool) (b : Bool) :
    classify observed b = some false ↔ lane observed.1 b = false ∧ observed.2 = true := …
```

**theorem** `Codex.CertifiedRead.unknown_iff` (proof elided · prova elidida)

```lean
theorem unknown_iff (observed : (Bool × Bool) × Bool) (b : Bool) :
    classify observed b = none ↔ lane observed.1 b = false ∧ observed.2 = false := …
```

**theorem** `Codex.CertifiedRead.positive_sound` (proof elided · prova elidida)

```lean
theorem positive_sound {n : Nat} (p : CNF (n+1)) (b : Bool)
    (h : classify (readTape (original p)) b = some true) : present p b := …
```

**theorem** `Codex.CertifiedRead.negative_sound` (proof elided · prova elidida)

```lean
theorem negative_sound {n : Nat} (p : CNF (n+1)) (b : Bool)
    (h : classify (readTape (original p)) b = some false) : ¬present p b := …
```

**theorem** `Codex.CertifiedRead.classified_when_covered` (proof elided · prova elidida)

```lean
theorem classified_when_covered {n : Nat} {p : CNF (n+1)} (g : covered p) (b : Bool) :
    classify (readTape (original p)) b =
      some (lane (SecondRead.read (original p)) b) := …
```

**theorem** `Codex.CertifiedRead.branch_search_exact` (proof elided · prova elidida)

```lean
theorem branch_search_exact {n : Nat} (p : CNF (n+1)) (b : Bool) :
    search p [⟨0,b⟩] = true ↔ present p b := …
```

**def** `Codex.CertifiedRead.resolve`

> The continuation is evaluated only on an unresolved branch.

```lean
def resolve {n : Nat} (p : CNF (n+1)) (b : Bool) (answer : Option Bool) : Bool :=
  match answer with
  | some v => v
  | none => BranchPresence.search p [⟨0,b⟩]
```

**theorem** `Codex.CertifiedRead.resolve_exact` (proof elided · prova elidida)

```lean
theorem resolve_exact {n : Nat} (p : CNF (n+1)) (b : Bool) :
    resolve p b (classify (readTape (original p)) b) = true ↔ present p b := …
```

**def** `Codex.CertifiedRead.exactWord`

```lean
def exactWord {n : Nat} (p : CNF (n+1)) : Bool :=
  let observed := readTape (original p)
  resolve p false (classify observed false) || resolve p true (classify observed true)
```

**theorem** `Codex.CertifiedRead.whole_word_exact` (proof elided · prova elidida)

```lean
theorem whole_word_exact {n : Nat} (p : CNF (n+1)) :
    exactWord p = palavraDaFormula p := …
```

**def** `Codex.CertifiedRead.decision`

> With no address, there is no pivot to label. The unmarked decision has
> the same Word semantics as the branch classifier and its continuation.

```lean
def decision : {n : Nat} → CNF n → Bool
  | 0,p => BranchPresence.search p []
  | _+1,p => exactWord p
```

**theorem** `Codex.CertifiedRead.decision_exact` (proof elided · prova elidida)

```lean
theorem decision_exact {n : Nat} (p : CNF n) : decision p = palavraDaFormula p := …
```

**def** `Codex.CertifiedRead.mixedExample`

> Pivot true has a witnessed branch. Pivot false remains open, even though
> the two branches receive the identical coverage result.

```lean
def mixedExample : CNF 3 :=
  [[⟨0,true⟩,⟨1,true⟩,⟨2,true⟩],[⟨0,true⟩,⟨1,false⟩,⟨2,false⟩]]
```

**theorem** `Codex.CertifiedRead.mixed_outcomes` (proof elided · prova elidida)

```lean
theorem mixed_outcomes :
    classify (readTape (original mixedExample)) false = none ∧
    classify (readTape (original mixedExample)) true = some true := …
```

**def** `Codex.CertifiedRead.linked`

```lean
def linked (equal : Bool) : CNF 2 :=
  [[⟨0,false⟩,⟨1,equal⟩],[⟨0,true⟩,⟨1,!equal⟩]]
```

**def** `Codex.CertifiedRead.forceSecond`

```lean
def forceSecond : Clausula 2 := [⟨1,true⟩]
```

**theorem** `Codex.CertifiedRead.before_unit_both_branches` (proof elided · prova elidida)

```lean
theorem before_unit_both_branches (equal b : Bool) : present (linked equal) b := …
```

**theorem** `Codex.CertifiedRead.unit_selects_opposite_branches` (proof elided · prova elidida)

```lean
theorem unit_selects_opposite_branches :
    readTape (original (linked true ++ [forceSecond])) = ((false,true),true) ∧
    readTape (original (linked false ++ [forceSecond])) = ((true,false),true) := …
```

### `TGLExt.LeituraComReuso` · v412 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeituraComReuso.lean)

> On a missed lane the dispatcher now runs the clause-skipping scan.
> On two misses it builds the layer once and queries it twice.

**def** `Codex.CachedDispatch.finish`

```lean
def finish {n : Nat} (p : CNF (n+1)) : PartialPair → Bool × Bool
  | (some a, some b) => (a,b)
  | (some a, none) => (a, BranchCache.branch (CoverCache.scan p (BranchCache.initial _)) 0 true)
  | (none, some b) => (BranchCache.branch (CoverCache.scan p (BranchCache.initial _)) 0 false,b)
  | (none, none) => CoverCache.read p 0
```

**theorem** `Codex.CachedDispatch.same_bit` (proof elided · prova elidida)

```lean
private theorem same_bit {n : Nat} (p : CNF (n+1)) (b : Bool) :
    BranchCache.branch (CoverCache.scan p (BranchCache.initial _)) 0 b =
      BranchCache.branch (BranchCache.run p (BranchCache.initial _)) 0 b := …
```

**theorem** `Codex.CachedDispatch.finish_eq` (proof elided · prova elidida)

```lean
theorem finish_eq {n : Nat} (p : CNF (n+1)) (q : PartialPair) :
    finish p q = ReuseDispatch.finish p q := …
```

**def** `Codex.CachedDispatch.word`

```lean
def word : {n : Nat} → CNF n → Bool
  | 0,p => ReuseDispatch.decision p
  | _+1,p => let q := finish p (physical (original p)); q.1 || q.2
```

**theorem** `Codex.CachedDispatch.word_exact` (proof elided · prova elidida)

```lean
theorem word_exact {n : Nat} (p : CNF n) : word p = palavraDaFormula p := …
```

**def** `Codex.CachedDispatch.chargedExtensions`

```lean
def chargedExtensions {n : Nat} (p : CNF n) : Nat :=
  if complete (physical (original p)) then 0 else CoverCache.extensions p (BranchCache.initial _)
```

**theorem** `Codex.CachedDispatch.no_extension_on_first_family` (proof elided · prova elidida)

```lean
theorem no_extension_on_first_family (k : Nat) :
    chargedExtensions (LiteralSearchCost.delayed k) = 0 := …
```

**theorem** `Codex.CachedDispatch.reached_cost` (proof elided · prova elidida)

```lean
theorem reached_cost (k : Nat) :
    2^(k+2) ≤ chargedExtensions (ReachedLayer.gateInput k) := …
```

### `TGLExt.LeituraDosPares` · v412 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeituraDosPares.lean)

> A read-only one-head machine for the pair-probe promise. It remembers the
> most recent literal result, and resets its three-way address class at every
> sign and separator. Membership in the promise is a hypothesis.

**def** `Codex.PairTape.decoded`

```lean
def decoded : Addr → Bool → Bool × Bool
  | .zero,s => (!s,s)
  | .one,s => (s,!s)
  | .large,_ => (true,true)
```

**structure** `Codex.PairTape.Reg`

```lean
structure Reg where
  address : Addr
  bits : Bool × Bool
```

**def** `Codex.PairTape.start`

```lean
def start : Reg := ⟨.zero,(true,true)⟩
```

**def** `Codex.PairTape.see`

```lean
def see (s : Reg) : Letter → Reg
  | .tick => ⟨bump s.address,s.bits⟩
  | .sign b => ⟨.zero,decoded s.address b⟩
  | .delimiter => ⟨.zero,s.bits⟩
```

**def** `Codex.PairTape.read`

```lean
def read (w : List Letter) := (w.foldl see start).bits
```

**inductive** `Codex.PairTape.Machine`

```lean
inductive Machine where
  | walk (r : Reg) (unread : List Letter)
  | halt (out : Bool × Bool)
```

**def** `Codex.PairTape.step`

```lean
def step : Machine → Machine
  | .walk r (a::w) => .walk (see r a) w
  | .walk r [] => .halt r.bits
  | .halt out => .halt out
```

**def** `Codex.PairTape.moved`

```lean
def moved : Machine → Nat
  | .walk _ (_::_) => 1
  | _ => 0
```

**def** `Codex.PairTape.travel`

```lean
def travel : Nat → Machine → Nat
  | 0,_ => 0
  | k+1,s => moved s + travel k (step s)
```

**theorem** `Codex.PairTape.one_head` (proof elided · prova elidida)

```lean
theorem one_head (w : List Letter) (r : Reg) :
    step^[w.length+1] (.walk r w) = .halt (w.foldl see r).bits ∧
    travel (w.length+1) (.walk r w) = w.length := …
```

**theorem** `Codex.PairTape.ticks` (proof elided · prova elidida)

```lean
private theorem ticks (j : Nat) (out : Bool × Bool) :
    (List.replicate j Letter.tick).foldl see ⟨.zero,out⟩ = ⟨classOf j,out⟩ := …
```

**theorem** `Codex.PairTape.zero_at_boundary` (proof elided · prova elidida)

```lean
private theorem zero_at_boundary {n : Nat} (p : CNF n) (r : Reg) (z : r.address=.zero) :
    ((original p).foldl see r).address = .zero := …
```

**theorem** `Codex.PairTape.unit_reads` (proof elided · prova elidida)

```lean
private theorem unit_reads {n : Nat} (l : Literal n) (r : Reg) (z : r.address=.zero) :
    ((spellClause [l]).foldl see r).bits = decoded (classOf l.var.val) l.pos := …
```

**theorem** `Codex.PairTape.last_unit` (proof elided · prova elidida)

```lean
theorem last_unit {n : Nat} (p : CNF n) (l : Literal n) :
    read (original (p++[[l]])) = decoded (classOf l.var.val) l.pos := …
```

**def** `Codex.PairTape.program`

```lean
def program {k : Nat} (i : Fin (k+1)) (b : Bool) := pairs (k+1) true ++ continuation i b
```

**theorem** `Codex.PairTape.pair_address` (proof elided · prova elidida)

```lean
private theorem pair_address {k : Nat} (i : Fin (k+1)) (b v : Bool) :
    (if v then (decoded (classOf (addr i b).val) true).2
          else (decoded (classOf (addr i b).val) true).1) =
      pairBit i b 0 false v := …
```

**theorem** `Codex.PairTape.pair_bits` (proof elided · prova elidida)

```lean
theorem pair_bits {k : Nat} (i : Fin (k+1)) (b v : Bool) :
    let out := …
```

**theorem** `Codex.PairTape.pair_on_tape` (proof elided · prova elidida)

> The public theorem takes the raw input; the equation states its promise
> and is used in the proof, never to skip reading any part of the input.

```lean
theorem pair_on_tape {k : Nat} (w : List Letter) (i : Fin (k+1)) (b : Bool)
    (promise : w = original (program i b)) :
    step^[w.length+1] (.walk start w) = .halt (read w) ∧
    travel (w.length+1) (.walk start w) = w.length ∧
    ∀ v : Bool, (if v then (read w).2 else (read w).1) = true ↔
      Compatible (program i b) [⟨addr (0 : Fin (k+1)) false,v⟩] := …
```

**theorem** `Codex.PairTape.pivot_is_zero` (proof elided · prova elidida)

```lean
theorem pivot_is_zero (k : Nat) : (addr (0 : Fin (k+1)) false).val = 0 := …
```

### `TGLExt.LeituraIntegrada` · v412 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeituraIntegrada.lean)

> The total reader first scans the raw tape. Its fallback selects global pivots
> from the formula and visits both branches. Count only visits to the Horn leaf reader
> in the second coordinate; the first scan has its own physical movement theorem.

**def** `Codex.IntegratedRead.read`

```lean
def read (p : CNF n) : Option Bool × Nat :=
  match FastScan.answer (original p) with
  | some b => (some b,0)
  | none => counted (pivots p) p
```

**theorem** `Codex.IntegratedRead.exact_read` (proof elided · prova elidida)

```lean
theorem exact_read (p : CNF n) : (read p).1 = some (palavraDaFormula p) := …
```

**def** `Codex.IntegratedRead.coupling`

```lean
def coupling (m : Nat) : Clausula (m+m) :=
  (List.finRange m).map (fun i => ⟨left i,false⟩)
```

**def** `Codex.IntegratedRead.coupled`

```lean
def coupled (m : Nat) : CNF (m+m) := coupling m :: disjointCNF m
```

**theorem** `Codex.IntegratedRead.common_label` (proof elided · prova elidida)

```lean
theorem common_label {m} (i : Fin m) : (⟨left i,false⟩ : Literal _) ∈ coupling m ∧
    (⟨left i,true⟩ : Literal _) ∈ pairClause i := …
```

**theorem** `Codex.IntegratedRead.no_pivot_added` (proof elided · prova elidida)

```lean
private theorem no_pivot_added (m : Nat) : pivots (coupled m) = pivots (disjointCNF m) := …
```

**theorem** `Codex.IntegratedRead.mixed_witness` (proof elided · prova elidida)

```lean
theorem mixed_witness (m : Nat) : palavraDaFormula (coupled (m+1)) = true := …
```

**theorem** `Codex.IntegratedRead.first_pass_undecided` (proof elided · prova elidida)

```lean
theorem first_pass_undecided (m : Nat) : FastScan.answer (original (coupled (m+1))) = none := …
```

**theorem** `Codex.IntegratedRead.coupled_visits` (proof elided · prova elidida)

```lean
theorem coupled_visits (m : Nat) :
    (read (coupled (m+1))).1 = some true ∧ 2^(m+1) ≤ (read (coupled (m+1))).2 := …
```

**theorem** `Codex.IntegratedRead.coupled_size` (proof elided · prova elidida)

```lean
theorem coupled_size (k : Nat) : (original (coupled k)).length ≤ k*(5*k+4)+1 := …
```

### `TGLExt.LeiturasComFolga` · v412 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeiturasComFolga.lean)

**abbrev** `IALD.LeiturasComFolga.Assignment`

```lean
abbrev Assignment (n : ℕ) := Fin n → Bool
```

**def** `IALD.LeiturasComFolga.signal`

```lean
noncomputable def signal {n : ℕ} (f : CNF n) (r : ℝ) (m : Assignment n → Bool) : ℝ :=
  ∑ x : Assignment n, if m x then r ^ custoCNF f x else 0
```

**def** `IALD.LeiturasComFolga.hasWitness`

```lean
def hasWitness {n : ℕ} (f : CNF n) (m : Assignment n → Bool) : Prop :=
  ∃ x, m x = true ∧ custoCNF f x = 0
```

**theorem** `IALD.LeiturasComFolga.all_witness` (proof elided · prova elidida)

```lean
theorem all_witness {n : ℕ} (f : CNF n) : hasWitness f (fun _ => true) ↔ SAT f := …
```

**theorem** `IALD.LeiturasComFolga.signal_yes` (proof elided · prova elidida)

```lean
theorem signal_yes {n : ℕ} (f : CNF n) (r : ℝ) (m : Assignment n → Bool)
    (hr : 0 ≤ r) (h : hasWitness f m) : 1 ≤ signal f r m := …
```

**theorem** `IALD.LeiturasComFolga.signal_no` (proof elided · prova elidida)

```lean
theorem signal_no {n : ℕ} (f : CNF n) (r : ℝ) (m : Assignment n → Bool)
    (hr : 0 ≤ r) (hr' : r ≤ 1) (h : ¬ hasWitness f m) :
    signal f r m ≤ (2:ℝ)^n * r := …
```

**theorem** `IALD.LeiturasComFolga.leitura_com_folga` (proof elided · prova elidida)

> Uma única leitura aproximada decide qualquer máscara, também a máscara de todos.

```lean
theorem leitura_com_folga {n : ℕ} (f : CNF n) (r : ℝ) (m : Assignment n → Bool)
    (hr : 0 ≤ r) (hr' : r ≤ 1) (y : ℝ)
    (herror : |y - signal f r m| < (1 - (2:ℝ)^n*r)/2) :
    (1 + (2:ℝ)^n*r)/2 ≤ y ↔ hasWitness f m := …
```

**def** `IALD.LeiturasComFolga.mask`

```lean
def mask {n : ℕ} (j : Option (Fin n)) (x : Assignment n) : Bool :=
  match j with
  | none => true
  | some i => x i
```

**theorem** `IALD.LeiturasComFolga.n_mais_uma_leituras` (proof elided · prova elidida)

> Uma leitura de existência mais uma por coordenada devolvem a solução isolada.
>     A decodificação só compara com um limiar comum, inclusive quando n = 0.

```lean
theorem n_mais_uma_leituras {n : ℕ} (f : CNF n) (r : ℝ) (hr : 0 ≤ r) (hr' : r ≤ 1)
    (x : Assignment n) (hx : custoCNF f x = 0)
    (hu : ∀ z, custoCNF f z = 0 → z = x)
    (y : Option (Fin n) → ℝ)
    (he : ∀ j, |y j - signal f r (mask j)| < (1-(2:ℝ)^n*r)/2) :
    (1+(2:ℝ)^n*r)/2 ≤ y none ∧
    (fun i => decide ((1+(2:ℝ)^n*r)/2 ≤ y (some i))) = x := …
```

**theorem** `IALD.LeiturasComFolga.sinal_do_passo` (proof elided · prova elidida)

```lean
theorem sinal_do_passo {n : ℕ} (f : CNF n) (β : ℝ) (k : ℕ) :
    signal f ((1-β)^k) (mask none) =
    ∑ x : Assignment n, (1-β)^(k * custoCNF f x) := …
```

**theorem** `IALD.LeiturasComFolga.cauda_uniforme` (proof elided · prova elidida)

> Uma folga uniforme: com kβ ≥ (n+2) log 2, a cauda é no máximo 1/4.

```lean
theorem cauda_uniforme (n k : ℕ) (β : ℝ) (_hp : 0 < β) (hb : β < 1)
    (hk : ((n:ℝ)+2)*Real.log 2 ≤ (k:ℝ)*β) :
    (2:ℝ)^n*(1-β)^k ≤ 1/4 := …
```

### `TGLExt.LimiteDasProjecoes` · v412 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LimiteDasProjecoes.lean)

> Existential support can agree on *every proper set of labels*. A single
> new unit clause can separate the profiles again. Each prefix below is one
> explicit clause with one occurrence per label, with no table of assignments.

**def** `Codex.ProjectionLimit.signedCNF`

```lean
def signedCNF (s : Fin n → Bool) : CNF n :=
  [(List.finRange n).map (fun j => (⟨j,s j⟩ : Literal n))]
```

**theorem** `Codex.ProjectionLimit.signed_read` (proof elided · prova elidida)

```lean
theorem signed_read (s x : Fin n → Bool) :
    passes (signedCNF s) x = true ↔ ∃ j, x j = s j := …
```

**def** `Codex.ProjectionLimit.support`

> A labeled possibility query. No claim of unit cost for computing it.

```lean
def support (p : CNF n) (S : Set (Fin n)) (u : Fin n → Bool) : Prop :=
  ∃ x, (∀ j ∈ S, x j = u j) ∧ passes p x = true
```

**def** `Codex.ProjectionLimit.Profile`

```lean
def Profile (n : Nat) := (S : Set (Fin n)) → (∃ j, j ∉ S) → (Fin n → Bool) → Prop
```

**def** `Codex.ProjectionLimit.profile`

```lean
def profile (p : CNF n) : Profile n := fun S _ u => support p S u
```

**theorem** `Codex.ProjectionLimit.all_proper_supports` (proof elided · prova elidida)

```lean
theorem all_proper_supports (s : Fin n → Bool) (S : Set (Fin n))
    (omits : ∃ j, j ∉ S) (u : Fin n → Bool) : support (signedCNF s) S u := …
```

**theorem** `Codex.ProjectionLimit.profiles_agree` (proof elided · prova elidida)

```lean
theorem profiles_agree (s t : Fin n → Bool) : profile (signedCNF s) = profile (signedCNF t) := …
```

**def** `Codex.ProjectionLimit.signedAt`

> Flipping this one literal changes which global assignment the clause forbids.

```lean
def signedAt (i : Fin n) (b : Bool) : Fin n → Bool := fun j => if j = i then b else true
```

**def** `Codex.ProjectionLimit.unitAt`

```lean
def unitAt (i : Fin n) (b : Bool) : Clausula n := [⟨i,b⟩]
```

**theorem** `Codex.ProjectionLimit.append_unit` (proof elided · prova elidida)

```lean
private theorem append_unit (p : CNF n) (x : Fin n → Bool) (j : Fin n) (b : Bool) :
    passes (p ++ [unitAt j b]) x = true ↔ passes p x = true ∧ x j = b := …
```

**theorem** `Codex.ProjectionLimit.one_clause_separates` (proof elided · prova elidida)

```lean
theorem one_clause_separates (i j : Fin n) :
    let S := …
```

**theorem** `Codex.ProjectionLimit.no_profile_update` (proof elided · prova elidida)

> There is no update of the proper support profile alone (even granting
> free access to all proper existential projections). It cannot retain every
> next proper profile. Distinct indexed states or witness counts may do more.

```lean
theorem no_profile_update (i j : Fin n) :
    ¬ ∃ advance : Profile n → Clausula n → Profile n,
        ∀ (p : CNF n) c, advance (profile p) c = profile (p ++ [c]) := …
```

**def** `Codex.ProjectionLimit.sealOthers`

> A common continuation, without enumerating masks.

```lean
def sealOthers (i : Fin n) : CNF n :=
  ((List.finRange n).filter (fun j => j != i)).map (fun j => unitAt j false)
```

**theorem** `Codex.ProjectionLimit.seal_iff` (proof elided · prova elidida)

```lean
private theorem seal_iff (i : Fin n) (x : Fin n → Bool) :
    passes (sealOthers i) x = true ↔ ∀ j, j ≠ i → x j = false := …
```

**theorem** `Codex.ProjectionLimit.after_common_suffix` (proof elided · prova elidida)

```lean
theorem after_common_suffix (i : Fin n) (b : Bool) (x : Fin n → Bool) :
    passes (signedCNF (signedAt i b) ++ sealOthers i) x = true ↔
      x i = b ∧ ∀ j, j ≠ i → x j = false := …
```

**theorem** `Codex.ProjectionLimit.surviving_branch` (proof elided · prova elidida)

```lean
theorem surviving_branch (i : Fin n) (b a : Bool) :
    palavraDaFormula (restrictVar i a (signedCNF (signedAt i b) ++ sealOthers i)) = true ↔ a = b := …
```

**theorem** `Codex.ProjectionLimit.all_pairs_in_three` (proof elided · prova elidida)

> The smallest three-label instance comparing *all pairs*.

```lean
theorem all_pairs_in_three (s t : Fin 3 → Bool) (i j : Fin 3) (u : Fin 3 → Bool) :
    support (signedCNF s) {i,j} u ↔ support (signedCNF t) {i,j} u := …
```

**def** `Codex.ProjectionLimit.parityCNF`

> Four clauses with opposite parity costs. These finite formulas are for the
> weighted obstruction only; the arbitrary-width support obstruction above uses one.

```lean
def parityCNF (q : Bool) : CNF 3 :=
  [[⟨0,true⟩,⟨1,true⟩,⟨2,q⟩],
   [⟨0,true⟩,⟨1,false⟩,⟨2,!q⟩],
   [⟨0,false⟩,⟨1,true⟩,⟨2,!q⟩],
   [⟨0,false⟩,⟨1,false⟩,⟨2,q⟩]]
```

**def** `Codex.ProjectionLimit.toggle`

```lean
private def toggle (j : Fin 3) (x : Fin 3 → Bool) : Fin 3 → Bool :=
  fun i => if i = j then !(x i) else x i
```

**theorem** `Codex.ProjectionLimit.toggle_twice` (proof elided · prova elidida)

```lean
private theorem toggle_twice (j : Fin 3) (x : Fin 3 → Bool) : toggle j (toggle j x) = x := …
```

**def** `Codex.ProjectionLimit.toggleEquiv`

```lean
private def toggleEquiv (j : Fin 3) : (Fin 3 → Bool) ≃ (Fin 3 → Bool) :=
  ⟨toggle j,toggle j,toggle_twice j,toggle_twice j⟩
```

**theorem** `Codex.ProjectionLimit.toggled_cost` (proof elided · prova elidida)

```lean
private theorem toggled_cost (j : Fin 3) (x : Fin 3 → Bool) :
    custoCNF (parityCNF false) x = custoCNF (parityCNF true) (toggle j x) := …
```

**def** `Codex.ProjectionLimit.weightedSlice`

> Conditional weighted sum on one labeled slice, used as a mathematical
> descriptor only. The weight may be any function of violation count.

```lean
noncomputable def weightedSlice (p : CNF 3) (S : Set (Fin 3)) (u : Fin 3 → Bool)
    (weight : Nat → ℝ) : ℝ := by
  classical
  exact ∑ x : Fin 3 → Bool,
    if ∀ i ∈ S, x i = u i then weight (custoCNF p x) else 0
```

**theorem** `Codex.ProjectionLimit.parity_partial_weights` (proof elided · prova elidida)

```lean
theorem parity_partial_weights (S : Set (Fin 3)) (omits : ∃ j, j ∉ S) (u : Fin 3 → Bool)
    (weight : Nat → ℝ) :
    weightedSlice (parityCNF false) S u weight = weightedSlice (parityCNF true) S u weight := …
```

**theorem** `Codex.ProjectionLimit.parity_opposite_branches` (proof elided · prova elidida)

```lean
theorem parity_opposite_branches (q a : Bool) :
    palavraDaFormula (restrictVar (2:Fin 3) a
      (parityCNF q ++ [unitAt 0 false,unitAt 1 false])) = true ↔ a = q := …
```

**theorem** `Codex.ProjectionLimit.parity_pair_changes_after_one` (proof elided · prova elidida)

> Even after the weighted agreement above, ONE new clause changes the
> pair feasibility query at (x₀=false,x₁=false) differently.

```lean
theorem parity_pair_changes_after_one :
    let S : Set (Fin 3) := …
```

### `TGLExt.LimiteDoCacheExplicito` · v412 · 28 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LimiteDoCacheExplicito.lean)

> A flat prefix chooses one of two positive literals in each disjoint pair.
> The suffix contains a negative clause on each pair, followed by one unit.
> All marked addresses remain live and have distinguishable continuation queries.

**def** `Codex.ExplicitCache.addr`

```lean
def addr (i : Fin k) (b : Bool) : Fin (2*k) :=
  ⟨2*i.val + (if b then 1 else 0), by have hi := i.isLt; split <;> omega⟩
```

**theorem** `Codex.ExplicitCache.addr_eq` (proof elided · prova elidida)

```lean
theorem addr_eq (i j : Fin k) (b c : Bool) : addr i b = addr j c ↔ i = j ∧ b = c := …
```

**def** `Codex.ExplicitCache.label`

```lean
def label (i : Fin k) (b s : Bool) : Literal (2*k) := ⟨addr i b,s⟩
```

**def** `Codex.ExplicitCache.pairClause`

```lean
def pairClause (s : Bool) (i : Fin k) : Clausula (2*k) := [label i false s,label i true s]
```

**def** `Codex.ExplicitCache.pairs`

```lean
def pairs (k : Nat) (s : Bool) : CNF (2*k) := (List.finRange k).map (pairClause s)
```

**def** `Codex.ExplicitCache.marks`

```lean
def marks (f : Fin k → Bool) : List (Literal (2*k)) :=
  ((List.finRange k).map (fun i => label i (f i) true)).reverse
```

**inductive** `Codex.ExplicitCache.Reaches`

> Exactly the choice transitions used by search, without its short circuit.

```lean
inductive Reaches {n : Nat} :
    CNF n → List (Literal n) → List (Literal n) → Prop where
  | done (ms) : Reaches [] ms ms
  | step {l c p ms result} : l ∈ c → Reaches p (l::ms) result → Reaches (c::p) ms result
```

**theorem** `Codex.ExplicitCache.reachesAlong` (proof elided · prova elidida)

```lean
private theorem reachesAlong (is : List (Fin k)) (f : Fin k → Bool) (ms : List (Literal (2*k))) :
    Reaches (is.map (pairClause true)) ms
      ((is.map (fun i => label i (f i) true)).reverse ++ ms) := …
```

**theorem** `Codex.ExplicitCache.keys_reachable` (proof elided · prova elidida)

```lean
theorem keys_reachable (f : Fin k → Bool) : Reaches (pairs k true) [] (marks f) := …
```

**theorem** `Codex.ExplicitCache.marked_iff` (proof elided · prova elidida)

```lean
theorem marked_iff (x : Fin (2*k) → Bool) (f : Fin k → Bool) :
    Agrees x (marks f) ↔ ∀ i, x (addr i (f i)) = true := …
```

**theorem** `Codex.ExplicitCache.pair_condition` (proof elided · prova elidida)

```lean
theorem pair_condition (x : Fin (2*k) → Bool) (s : Bool) :
    passes (pairs k s) x = true ↔ ∀ i : Fin k, x (addr i false) = s ∨ x (addr i true) = s := …
```

**def** `Codex.ExplicitCache.row`

```lean
def row (f : Fin k → Bool) (v : Fin (2*k)) : Bool :=
  (List.finRange k).any (fun j => addr j (f j) == v)
```

**theorem** `Codex.ExplicitCache.row_value` (proof elided · prova elidida)

```lean
theorem row_value (f : Fin k → Bool) (i : Fin k) (b : Bool) :
    row f (addr i b) = (f i == b) := …
```

**def** `Codex.ExplicitCache.continuation`

```lean
def continuation (i : Fin k) (b : Bool) : CNF (2*k) :=
  pairs k false ++ [[label i b true]]
```

**theorem** `Codex.ExplicitCache.needs` (proof elided · prova elidida)

```lean
private theorem needs {i : Fin k} {b : Bool} (x : Fin (2*k) → Bool) :
    passes (continuation i b) x = true ↔
      passes (pairs k false) x = true ∧ x (addr i b) = true := …
```

**theorem** `Codex.ExplicitCache.live_address` (proof elided · prova elidida)

```lean
theorem live_address (i j : Fin k) (b c : Bool) :
    ∃ clause ∈ continuation j c, ∃ l ∈ clause, l.var = addr i b := …
```

**theorem** `Codex.ExplicitCache.no_mark_forgotten` (proof elided · prova elidida)

```lean
theorem no_mark_forgotten (f : Fin k → Bool) (i : Fin k) (b : Bool)
    (l : Literal (2*k)) (h : l ∈ marks f) :
    ∃ clause ∈ continuation i b, ∃ lit ∈ clause, lit.var = l.var := …
```

**theorem** `Codex.ExplicitCache.continuation_reads_key` (proof elided · prova elidida)

> With these marks a completion must use exactly the chosen address in
> each pair. A unit therefore probes any specified coordinate of the key.

```lean
theorem continuation_reads_key (f : Fin k → Bool) (i : Fin k) (b : Bool) :
    Compatible (continuation i b) (marks f) ↔ f i = b := …
```

**theorem** `Codex.ExplicitCache.distinguishable` (proof elided · prova elidida)

```lean
theorem distinguishable {f g : Fin k → Bool} (ne : f ≠ g) :
    ∃ i : Fin k, Compatible (continuation i (f i)) (marks f) ∧
      ¬ Compatible (continuation i (f i)) (marks g) := …
```

**theorem** `Codex.ExplicitCache.distinct_row_count` (proof elided · prova elidida)

> Even if stored rows use opaque encodings, a separately indexed row for
> each choice must distinguish all choices when its state alone answers probes.
> This counts available row identities, not bits of an arbitrary encoding.

```lean
theorem distinct_row_count (slots : Nat) (encode : (Fin k → Bool) → Fin slots)
    (query : Fin slots → Fin k → Bool → Prop)
    (correct : ∀ f i b, query (encode f) i b ↔ Compatible (continuation i b) (marks f)) :
    2^k ≤ slots := …
```

**theorem** `Codex.ExplicitCache.explicit_cache_length` (proof elided · prova elidida)

> An actual materialized list containing all these keys has at least 2^k
> entries. Every such list traversal charges at least one cell per entry.

```lean
theorem explicit_cache_length (cache : List (List (Literal (2*k))))
    (materialized : ∀ f : Fin k → Bool, marks f ∈ cache) : 2^k ≤ cache.length := …
```

**theorem** `Codex.ExplicitCache.pair_letters` (proof elided · prova elidida)

```lean
private theorem pair_letters (i : Fin k) (s : Bool) :
    (spellClause (pairClause s i)).length ≤ 4*k+3 := …
```

**theorem** `Codex.ExplicitCache.lettersAlong` (proof elided · prova elidida)

```lean
private theorem lettersAlong (is : List (Fin k)) (s : Bool) :
    (original (is.map (pairClause s))).length ≤ is.length*(4*k+3) := …
```

**theorem** `Codex.ExplicitCache.prefix_letters` (proof elided · prova elidida)

```lean
theorem prefix_letters (k : Nat) (s : Bool) :
    (original (pairs k s)).length ≤ k*(4*k+3) := …
```

**theorem** `Codex.ExplicitCache.full_probe_letters` (proof elided · prova elidida)

> Length includes the positive prefix, the full negative suffix keeping
> each pair live, and the final distinguishing unit, all in unary spelling.

```lean
theorem full_probe_letters (i : Fin k) (b : Bool) :
    (original (pairs k true ++ continuation i b)).length ≤ 2*(k*(4*k+3)) + (2*k+2) := …
```

**theorem** `Codex.ExplicitCache.explicit_storage_cells` (proof elided · prova elidida)

> Charge at least one work-tape cell per separately materialized key.
> An implementation can also charge the full length of its row encoding.

```lean
theorem explicit_storage_cells (cache : List (List (Literal (2*k))))
    (materialized : ∀ f : Fin k → Bool, marks f ∈ cache)
    (width : List (Literal (2*k)) → Nat) (positive : ∀ row ∈ cache, 1 ≤ width row) :
    2^k ≤ (cache.map width).sum := …
```

**theorem** `Codex.ExplicitCache.square_exp` (proof elided · prova elidida)

```lean
private theorem square_exp (a : Nat) : (a+4)^2 ≤ 2^(a+4) := …
```

**theorem** `Codex.ExplicitCache.exceeds_polynomial` (proof elided · prova elidida)

> Every fixed polynomial in the complete unary input length is exceeded
> by the explicit cache for a member of this family.

```lean
theorem exceeds_polynomial (C d : Nat) :
    ∃ (k : Nat) (i : Fin k), ∀ (b : Bool) (cache : List (List (Literal (2*k)))),
      (∀ f : Fin k → Bool, marks f ∈ cache) →
        C*((original (pairs k true ++ continuation i b)).length+1)^d < cache.length := …
```

### `TGLExt.LimiteDoLeitor` · v412 · 4 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LimiteDoLeitor.lean)

> Quantified failure of every fixed polynomial bound for this particular
> two-branch traversal. The witness is an input on which complete traces exist.

**theorem** `Codex.ReaderBound.square_le_exp` (proof elided · prova elidida)

```lean
private theorem square_le_exp (a : Nat) : (a+4)^2 ≤ 2^(a+4) := …
```

**theorem** `Codex.ReaderBound.encoding_bound` (proof elided · prova elidida)

```lean
private theorem encoding_bound (k : Nat) (h : 1 ≤ k) :
    (original (coupled k)).length+1 ≤ 16*k^2 := …
```

**theorem** `Codex.ReaderBound.coeff_pow` (proof elided · prova elidida)

```lean
private theorem coeff_pow (s : Nat) : 16*((2:Nat)^s)^2 = 2^(4+2*s) := …
```

**theorem** `Codex.ReaderBound.exceeds_each_polynomial` (proof elided · prova elidida)

```lean
theorem exceeds_each_polynomial (C d : Nat) :
    ∃ m : Nat, ∃ t : Nat,
      Trace (pivots (coupled (m+1))) (coupled (m+1)) true t ∧
      ∀ (moves : Nat) (answer : Bool), Trace (pivots (coupled (m+1))) (coupled (m+1)) answer moves →
        C*((original (coupled (m+1))).length+1)^d < moves := …
```

### `TGLExt.LimiteDoReuso` · v412 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LimiteDoReuso.lean)

> A union of signed conjunctions cannot compress the disjoint-pair
> relation: every minimal model needs a different conjunction. The bound
> is independent of how the conjunctions are selected or simplified.

**def** `Codex.CubeLimit.meet`

```lean
def meet (x y : Fin n → Bool) (j : Fin n) := x j && y j
```

**theorem** `Codex.CubeLimit.fits_meet` (proof elided · prova elidida)

```lean
theorem fits_meet (s : Key n) {x y : Fin n → Bool}
    (hx : fits s x) (hy : fits s y) : fits s (meet x y) := …
```

**theorem** `Codex.CubeLimit.choice_passes` (proof elided · prova elidida)

```lean
theorem choice_passes (f : Fin k → Bool) : passes (pairs k true) (row f) = true := …
```

**theorem** `Codex.CubeLimit.meet_separates` (proof elided · prova elidida)

> The intersection of two minimal choices can satisfy the prefix only if
> the two choices agree at every pair.

```lean
theorem meet_separates (f g : Fin k → Bool)
    (h : passes (pairs k true) (meet (row f) (row g)) = true) : f = g := …
```

**theorem** `Codex.CubeLimit.any_exact_cube_layer` (proof elided · prova elidida)

> Every exact disjunction of cubes needs all 2^k different witnesses in
> separate cubes. This also permits negative marks and overlapping cubes.

```lean
theorem any_exact_cube_layer (rows : Layer (2*k))
    (exactModels : ∀ x, models rows x ↔ passes (pairs k true) x = true) :
    2^k ≤ rows.card := …
```

**theorem** `Codex.CubeLimit.scan_initial` (proof elided · prova elidida)

```lean
private theorem scan_initial (p : CNF n) (x : Fin n → Bool) :
    models (scan p (initial n)) x ↔ passes p x = true := …
```

**theorem** `Codex.CubeLimit.reached_after_skips` (proof elided · prova elidida)

```lean
theorem reached_after_skips (k : Nat) :
    2^k ≤ (scan (pairs k true) (initial (2*k))).card := …
```

**theorem** `Codex.CubeLimit.charged_if_countermodel` (proof elided · prova elidida)

```lean
private theorem charged_if_countermodel (rows : Layer n) (c : Clausula n)
    (x : Fin n → Bool) (already : models rows x) (violates : satisfeita c x = false) :
    covers rows c = false := …
```

**theorem** `Codex.CubeLimit.two_costs_append` (proof elided · prova elidida)

```lean
theorem two_costs_append (p q : CNF n) (rows : Layer n) :
    extensions (p++q) rows = extensions p rows + extensions q (scan p rows) ∧
    membershipBudget (p++q) rows = membershipBudget p rows + membershipBudget q (scan p rows) := …
```

**theorem** `Codex.CubeLimit.dispatched_extensions` (proof elided · prova elidida)

> On a real input whose physical classifiers both miss, the next negative
> clause is not covered. Counting the actual extensions of the skipping cache
> therefore still gives an exponential lower bound; checking costs are separate.

```lean
theorem dispatched_extensions (k : Nat) :
    Codex.ReuseDispatch.physical (original (Codex.ReachedLayer.gateInput k)) = (none,none) ∧
    2^(k+2) ≤ extensions (Codex.ReachedLayer.gateInput k) (initial _) := …
```

### `TGLExt.LocalizaARecusa` · v412 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LocalizaARecusa.lean)

> Locate and deliver the first failed clause on the raw input. While
> reading a record, append its letters on two fresh scratch tracks. At its
> delimiter, rewind the first scratch head and check the record against the
> supplied assignment. After an accepted clause that head is at its new
> blank and the assignment is back at its origin (the final literal ends
> in a sign, or the clause was empty). The other writer remains at the new
> blank. After a refusal, rewind the second track to present the full clause
> to the sender. Rewinds stop at the previous delimiter or the left margin.
> The reversed prefix is the zipper view of both identically written tracks.
> Payloads include the trailing delimiter. Lists in the result describe
> what is present on the output tape at its head.

**abbrev** `Codex.ClauseLocator.Output`

```lean
abbrev Output := Option (List Letter) × Nat
```

**def** `Codex.ClauseLocator.debit`

```lean
def debit (k : Nat) (o : Output) : Output := (o.1,k+o.2)
```

**def** `Codex.ClauseLocator.locate`

```lean
def locate (bits : List Bool) (written : List Letter) : List Letter → Output
  | [] => (none,0)
  | a::w =>
    if a = .delimiter then
      let checked := rewind (a::written) []
      let v := verify checked.1 bits
      if v.1 then debit (3+checked.2+v.2) (locate bits [] w)
      else
        let output := rewind (a::written) []
        (some output.1, 3+checked.2+v.2+output.2)
    else debit 3 (locate bits (a::written) w)
```

**theorem** `Codex.ClauseLocator.travel` (proof elided · prova elidida)

```lean
private theorem travel (bits w written) :
    (locate bits written w).2 ≤ 8*w.length+5*written.length := …
```

**theorem** `Codex.ClauseLocator.input_budget` (proof elided · prova elidida)

```lean
theorem input_budget (bits : List Bool) (w : List Letter) :
    (locate bits [] w).2 ≤ 8*w.length := …
```

**theorem** `Codex.ClauseLocator.before_delimiter` (proof elided · prova elidida)

```lean
private theorem before_delimiter (bits : List Bool) (z w : List Letter)
    (clean : Letter.delimiter ∉ z) (buf : List Letter) :
    (locate bits buf (z++w)).1 = (locate bits (z.reverse++buf) w).1 := …
```

**theorem** `Codex.ClauseLocator.first_failed` (proof elided · prova elidida)

```lean
theorem first_failed {n : Nat} (q : CNF n) (x : Fin n → Bool) :
    (locate (List.ofFn x) [] (original q)).1 =
      (q.find? (fun c => !(satisfeita c x))).map spellClause := …
```

### `TGLExt.MascarasDistintas` · v412 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MascarasDistintas.lean)

**def** `Codex.QueryWidth.unit`

```lean
def unit (i : Fin n) : Clausula n := [⟨i,true⟩]
```

**def** `Codex.QueryWidth.follow`

> An actual path of the two subqueries in run. A true choice takes the clause-miss branch.

```lean
def follow (M : Mask n) (choices : Fin n → Bool) : List (Fin n) → Mask n
  | [] => M
  | i :: tail =>
    follow (if choices i then miss M (unit i) else M) choices tail
```

**theorem** `Codex.QueryWidth.allow_true_after_miss` (proof elided · prova elidida)

```lean
theorem allow_true_after_miss (M : Mask n) (i k : Fin n) :
    allowed (miss M (unit i)) k true = (allowed M k true && !decide (k=i)) := …
```

**theorem** `Codex.QueryWidth.label_on_path` (proof elided · prova elidida)

```lean
theorem label_on_path (M : Mask n) (choices : Fin n → Bool) (is : List (Fin n)) (k : Fin n) :
    allowed (follow M choices is) k true = true ↔
      allowed M k true = true ∧ (k ∈ is → choices k = false) := …
```

**def** `Codex.QueryWidth.finalMask`

```lean
def finalMask (choices : Fin n → Bool) : Mask n := follow free choices (List.finRange n)
```

**def** `Codex.QueryWidth.terminalMasks`

> Trace of terminal queries of run, used only for the complexity proof.

```lean
def terminalMasks : CNF n → Mask n → List (Mask n)
  | [], M => [M]
  | c :: p, M => terminalMasks p M ++ terminalMasks p (miss M c)
```

**theorem** `Codex.QueryWidth.follow_is_terminal` (proof elided · prova elidida)

```lean
theorem follow_is_terminal (M : Mask n) (choices : Fin n → Bool) (is : List (Fin n)) :
    follow M choices is ∈ terminalMasks (is.map unit) M := …
```

**theorem** `Codex.QueryWidth.retained_choice` (proof elided · prova elidida)

```lean
theorem retained_choice (choices : Fin n → Bool) (k : Fin n) :
    allowed (finalMask choices) k true = true ↔ choices k = false := …
```

**theorem** `Codex.QueryWidth.finalMask_injective` (proof elided · prova elidida)

```lean
theorem finalMask_injective (n : ℕ) : Function.Injective (@finalMask n) := …
```

**theorem** `Codex.QueryWidth.distinct_terminal_masks` (proof elided · prova elidida)

> Each sequence of choices is an actual branch of run on the list of all distinct positive
> unit clauses, even if every pair of identical terminal queries is merged.

```lean
theorem distinct_terminal_masks (n : ℕ) :
    Fintype.card (Set.range (@finalMask n)) = 2^n := …
```

### `TGLExt.MinimoFuncionalDeEnergia` · v412 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MinimoFuncionalDeEnergia.lean)

> # O leitor que pousa e retorna é o fluxo do A_C: a trava é a exponencial da seletora
>
> ## A identificação que o arquivo prova
>
> O leitor que pousa e retorna é o mínimo funcional de energia, o `A_C` dos primeiros protocolos. Aqui “o leitor que pousa e
> retorna” é lido como o leitor da pedra `CamadaCientifica`, por ser ela a que prova o pouso e o retorno. Uma identificação
> se prova no kernel ou se poda: este arquivo a prova, no alcance dito abaixo.
>
> O que o kernel já tem (nenhuma ocorrência de `truthFlow`, `EquationOfTruth` ou `NormedSpace.exp` em `TraducaoTuring`,
> `AEscala` nem em `CamadaCientifica`):
>
> * **o A_C** (Atlas, verbete `A_C (funcional-Amor)`; pedra de bancada 80_): `A_C = −H`, nulo exatamente sobre o Nome,
>   negativo em todo o resto. No kernel, `TheEquationOfTruth`: a penalidade dos vínculos `H = Σ D†D` (`penalty`), a
>   seletora apofática `A_C = −H` (`selector_nonpos`), o fluxo `T H s = exp(−s·H)` (`truthFlow`, `T`), que fixa o núcleo
>   de `H` e tende à projeção sobre ele em dimensão finita;
> * **o leitor** (`TraducaoTuring`; `CamadaCientifica`): a trava `e^{−s·c(x)}` gerada pelo
>   custo `c`, com o operador da instância `opDaInstancia c` (a diagonal do custo); a `CamadaCientifica` prova que ela pousa no
>   Nome e retorna;
> * **no caso de custo 0 ou 1** a ponte entre a trava e uma exponencial já seguia de duas peças existentes
>   (`a_trava_binaria_e_o_fluxo_do_axioma`, na `CamadaCientifica`, e `axiomFlow_eq_exp`, em
>   `TheAxiomAndTheFalseWitness`). O que é próprio deste arquivo é o caso geral (custo natural qualquer), a forma de
>   gerador (a derivada), os fatos de energia e a ponte à penalidade dos vínculos.
>
> ## O que fica provado
>
> Quatro objetos distintos, para não confundir: o OPERADOR `A_C = −H`; o FUNCIONAL escalar `E(v) = re ⟨v, H v⟩`; o VALOR
> mínimo de `E`, que é 0; e o conjunto dos MINIMIZADORES, que é o núcleo de `H` (o Nome).
>
> 1. ★ `o_leitor_e_o_fluxo_da_seletora`: para todo custo `c` e todo tempo `s`, a trava LINEAR (antes de qualquer
>    normalização) é o fluxo da equação da verdade com `H` o operador do custo: `travaOp c s = T (opDaInstancia c) s`.
>    Na forma do A_C (`o_leitor_e_a_exponencial_do_a_c`): `travaOp c s = exp(s · A_C)`, com `A_C := −opDaInstancia c`
>    (`seletora`).
> 2. ★ `a_seletora_gera_o_leitor`: o A_C é o gerador da trava linear: a derivada de `s ↦ travaOp c s v` em `s` é
>    `A_C (travaOp c s v)`.
> 3. `a_seletora_e_nula_exatamente_no_nome`, `o_nome_por_coordenadas`: `A_C v = 0` se e somente se `v` está no núcleo do
>    custo, que é o Nome: os vetores sem componente fora das configurações de custo zero.
> 4. ★ `a_energia_do_custo`, `a_seletora_e_nao_positiva`, `a_energia_e_zero_exatamente_no_nome`: em TODO o espaço
>    vetorial, `E(v) = Σ c(x)·|v_x|²` é não negativo e vale zero exatamente no núcleo de `H`; logo `re ⟨v, A_C v⟩ ≤ 0`,
>    com igualdade só ali. `a_energia_zero_fora_do_vetor_nulo_exige_custo_zero`: num vetor não nulo (em particular num
>    estado de norma 1), energia zero exige que exista configuração de custo zer …

**def** `TGLExt.MinimoFuncionalDeEnergia.seletora`

> [DEF] **O A_C DA INSTÂNCIA**: a seletora apofática `A_C = −H` de `TheEquationOfTruth`, com `H` o operador do custo.

```lean
noncomputable def seletora (c : X → ℕ) : EuclideanSpace ℂ X →L[ℂ] EuclideanSpace ℂ X := -(opDaInstancia c)
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.trava_single` (proof elided · prova elidida)

> A trava num vetor de base: multiplica por `e^{−s·c(x)}`.

```lean
theorem trava_single (c : X → ℕ) (s : ℝ) (x : X) (a : ℂ) :
    trava c s (EuclideanSpace.single x a) = ((Real.exp (-(s * (c x : ℝ))) : ℝ) : ℂ) • EuclideanSpace.single x a := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.o_leitor_e_o_fluxo_da_seletora` (proof elided · prova elidida)

> ★ **O LEITOR É O FLUXO DA SELETORA.** Para todo custo e todo tempo, a trava é o fluxo `T H s = exp(−s·H)` da equação
> da verdade, com `H` o operador do custo.

```lean
theorem o_leitor_e_o_fluxo_da_seletora (c : X → ℕ) (s : ℝ) : travaOp c s = T (opDaInstancia c) s := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.o_leitor_e_a_exponencial_do_a_c` (proof elided · prova elidida)

> ★ **O LEITOR É A EXPONENCIAL DO A_C**: `travaOp c s = exp(s · A_C)`.

```lean
theorem o_leitor_e_a_exponencial_do_a_c (c : X → ℕ) (s : ℝ) :
    travaOp c s = NormedSpace.exp ((s : ℂ) • seletora c) := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.a_seletora_gera_o_leitor` (proof elided · prova elidida)

> ★ **O A_C GERA O LEITOR**: a derivada de `s ↦ travaOp c s v` em `s` é `A_C (travaOp c s v)`.

```lean
theorem a_seletora_gera_o_leitor (c : X → ℕ) (v : EuclideanSpace ℂ X) (s : ℝ) :
    HasDerivAt (fun t : ℝ => travaOp c t v) (seletora c (travaOp c s v)) s := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.a_seletora_e_nula_exatamente_no_nome` (proof elided · prova elidida)

> **O A_C É NULO EXATAMENTE NO NOME**: `A_C v = 0` se e somente se `v` está no núcleo do custo.

```lean
theorem a_seletora_e_nula_exatamente_no_nome (c : X → ℕ) (v : EuclideanSpace ℂ X) :
    seletora c v = 0 ↔ v ∈ (opDaInstancia c).ker := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.o_nome_por_coordenadas` (proof elided · prova elidida)

> **O NOME POR COORDENADAS**: o núcleo do custo são os vetores sem componente fora das configurações de custo zero.

```lean
theorem o_nome_por_coordenadas (c : X → ℕ) (v : EuclideanSpace ℂ X) :
    v ∈ (opDaInstancia c).ker ↔ ∀ x, c x ≠ 0 → WithLp.ofLp v x = 0 := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.a_energia_do_custo` (proof elided · prova elidida)

> ★ **O FUNCIONAL DE ENERGIA DO CUSTO**: `re ⟨v, H v⟩ = Σ c(x) · |v_x|²`.

```lean
theorem a_energia_do_custo (c : X → ℕ) (v : EuclideanSpace ℂ X) :
    RCLike.re ⟪v, opDaInstancia c v⟫_ℂ = ∑ x, (c x : ℝ) * ‖WithLp.ofLp v x‖ ^ 2 := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.a_seletora_e_nao_positiva` (proof elided · prova elidida)

> **O A_C É NÃO POSITIVO**: `re ⟨v, A_C v⟩ ≤ 0`.

```lean
theorem a_seletora_e_nao_positiva (c : X → ℕ) (v : EuclideanSpace ℂ X) : RCLike.re ⟪v, seletora c v⟫_ℂ ≤ 0 := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.a_energia_e_zero_exatamente_no_nome` (proof elided · prova elidida)

> ★ **A ENERGIA É ZERO EXATAMENTE NO NOME**: o mínimo do funcional é o Nome, e só ele.

```lean
theorem a_energia_e_zero_exatamente_no_nome (c : X → ℕ) (v : EuclideanSpace ℂ X) :
    RCLike.re ⟪v, opDaInstancia c v⟫_ℂ = 0 ↔ v ∈ (opDaInstancia c).ker := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.a_energia_zero_fora_do_vetor_nulo_exige_custo_zero` (proof elided · prova elidida)

> **ENERGIA ZERO NUM VETOR NÃO NULO EXIGE CUSTO ZERO**: fora do vetor nulo (em particular num estado de norma 1), o
> funcional só atinge o zero se existe configuração de custo zero.

```lean
theorem a_energia_zero_fora_do_vetor_nulo_exige_custo_zero (c : X → ℕ) (v : EuclideanSpace ℂ X) (hv : v ≠ 0)
    (h : RCLike.re ⟪v, opDaInstancia c v⟫_ℂ = 0) : ∃ x, c x = 0 := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.o_leitor_desce_a_energia` (proof elided · prova elidida)

> ★ **O LEITOR DESCE A ENERGIA**: em tempo não negativo, a energia do estado lido não passa da energia do estado.

```lean
theorem o_leitor_desce_a_energia (c : X → ℕ) (v : EuclideanSpace ℂ X) {t : ℝ} (ht : 0 ≤ t) :
    RCLike.re ⟪trava c t v, opDaInstancia c (trava c t v)⟫_ℂ ≤ RCLike.re ⟪v, opDaInstancia c v⟫_ℂ := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.com_custo_binario_a_seletora_e_menos_um_menos_p` (proof elided · prova elidida)

> **COM CUSTO BINÁRIO O A_C É `−(1 − P)`**, com `P` a projeção sobre o Nome: a forma de face da anatomia do A_C.

```lean
theorem com_custo_binario_a_seletora_e_menos_um_menos_p (c : X → ℕ) (hc : ∀ x, c x ≤ 1) :
    seletora c = -((1 : EuclideanSpace ℂ X →L[ℂ] EuclideanSpace ℂ X) - (opDaInstancia c).ker.starProjection) := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.a_penalidade_dos_vinculos_e_o_operador_do_custo` (proof elided · prova elidida)

> ★ **A PENALIDADE DOS VÍNCULOS É O OPERADOR DO CUSTO.** Se o custo é a soma de vínculos de custo 0 ou 1, a
> penalidade `Σ D†D` do kernel, com `D_j` a diagonal do vínculo `j`, é o operador do custo.

```lean
theorem a_penalidade_dos_vinculos_e_o_operador_do_custo {ι : Type} [Fintype ι] (cj : ι → X → ℕ)
    (h : ∀ j x, cj j x ≤ 1) :
    penalty (fun j => opDaInstancia (cj j)) = opDaInstancia (fun x => ∑ j, cj j x) := …
```

**def** `TGLExt.MinimoFuncionalDeEnergia.custoDaOcorrencia`

> [DEF] **O CUSTO DA OCORRÊNCIA `j` DA FÓRMULA**: 1 nas atribuições que violam a cláusula, 0 nas que a satisfazem.
> Cláusula repetida na lista é outra ocorrência e conta de novo, como em `custoCNF`.

```lean
def custoDaOcorrencia {n : ℕ} (φ : CNF n) (j : Fin φ.length) (x : Fin n → Bool) : ℕ :=
  if satisfeita (φ.get j) x then 0 else 1
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.o_custo_da_formula_e_a_soma_das_ocorrencias` (proof elided · prova elidida)

> O custo da fórmula é a soma dos custos das ocorrências.

```lean
theorem o_custo_da_formula_e_a_soma_das_ocorrencias {n : ℕ} (φ : CNF n) (x : Fin n → Bool) :
    custoCNF φ x = ∑ j : Fin φ.length, custoDaOcorrencia φ j x := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.o_operador_do_custo_da_formula_e_a_penalidade_das_clausulas` (proof elided · prova elidida)

> ★ **O OPERADOR DO CUSTO DA FÓRMULA É A PENALIDADE DOS VÍNCULOS DAS CLÁUSULAS**: `opDaInstancia (custoCNF φ)` é
> `Σ D†D`, com um vínculo por ocorrência de cláusula (o projetor diagonal das atribuições que a violam).

```lean
theorem o_operador_do_custo_da_formula_e_a_penalidade_das_clausulas {n : ℕ} (φ : CNF n) :
    opDaInstancia (custoCNF φ) = penalty (fun j : Fin φ.length => opDaInstancia (custoDaOcorrencia φ j)) := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.a_seletora_da_formula_e_a_seletora_apofatica` (proof elided · prova elidida)

> **O A_C DA FÓRMULA É A SELETORA APOFÁTICA DO KERNEL**: `A_C = −Σ D†D`, termo a termo.

```lean
theorem a_seletora_da_formula_e_a_seletora_apofatica {n : ℕ} (φ : CNF n) :
    seletora (custoCNF φ) = -penalty (fun j : Fin φ.length => opDaInstancia (custoDaOcorrencia φ j)) := …
```

**theorem** `TGLExt.MinimoFuncionalDeEnergia.o_nome_da_formula_e_a_intersecao_dos_nucleos` (proof elided · prova elidida)

> **O NOME DA FÓRMULA É A INTERSEÇÃO DOS NÚCLEOS DOS VÍNCULOS** (`ker_penalty` do kernel): uma violação não compensa
> outra.

```lean
theorem o_nome_da_formula_e_a_intersecao_dos_nucleos {n : ℕ} (φ : CNF n) :
    (opDaInstancia (custoCNF φ)).ker = ⨅ j : Fin φ.length, (opDaInstancia (custoDaOcorrencia φ j)).ker := …
```

### `TGLExt.MontagemDasGamas` · v412 · 62 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MontagemDasGamas.lean)

> ## 0. Complementos de Pauli e de Kronecker

**abbrev** `TGLExt.MontagemDasGamas.Mat2`

> Matrizes 2x2 complexas.

```lean
abbrev Mat2 := Matrix (Fin 2) (Fin 2) ℂ
```

**abbrev** `TGLExt.MontagemDasGamas.Mat4`

> Matrizes 4x4 complexas, indexadas por `Fin 2 × Fin 2`.

```lean
abbrev Mat4 := Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ
```

**theorem** `TGLExt.MontagemDasGamas.pauli_xz_anti` (proof elided · prova elidida)

> `σx σz + σz σx = 0`.

```lean
theorem pauli_xz_anti : pauliXMatrix * pauliZMatrix + pauliZMatrix * pauliXMatrix = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.pauli_yz_anti` (proof elided · prova elidida)

> `σy σz + σz σy = 0`.

```lean
theorem pauli_yz_anti : pauliYMatrix * pauliZMatrix + pauliZMatrix * pauliYMatrix = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.pauli_xy_anti` (proof elided · prova elidida)

> `σx σy + σy σx = 0`, a partir de `pauli_xy` e `pauli_yx` do kernel.

```lean
theorem pauli_xy_anti : pauliXMatrix * pauliYMatrix + pauliYMatrix * pauliXMatrix = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.pauli_zx_anti` (proof elided · prova elidida)

> `σz σx + σx σz = 0`.

```lean
theorem pauli_zx_anti : pauliZMatrix * pauliXMatrix + pauliXMatrix * pauliZMatrix = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.pauli_zy_anti` (proof elided · prova elidida)

> `σz σy + σy σz = 0`.

```lean
theorem pauli_zy_anti : pauliZMatrix * pauliYMatrix + pauliYMatrix * pauliZMatrix = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.pauli_yxy` (proof elided · prova elidida)

> `σy σx σy = -σx`.

```lean
theorem pauli_yxy : pauliYMatrix * pauliXMatrix * pauliYMatrix = (-1 : ℂ) • pauliXMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.pauli_yzy` (proof elided · prova elidida)

> `σy σz σy = -σz`.

```lean
theorem pauli_yzy : pauliYMatrix * pauliZMatrix * pauliYMatrix = (-1 : ℂ) • pauliZMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.pauli_x_map_star` (proof elided · prova elidida)

> A conjugacao complexa entrada a entrada fixa `σx`.

```lean
theorem pauli_x_map_star : pauliXMatrix.map star = pauliXMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.pauli_z_map_star` (proof elided · prova elidida)

> A conjugacao complexa entrada a entrada fixa `σz`.

```lean
theorem pauli_z_map_star : pauliZMatrix.map star = pauliZMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.pauli_y_map_star` (proof elided · prova elidida)

> A conjugacao complexa entrada a entrada leva `σy` em `-σy`.

```lean
theorem pauli_y_map_star : pauliYMatrix.map star = (-1 : ℂ) • pauliYMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.one_map_star` (proof elided · prova elidida)

> A conjugacao complexa entrada a entrada fixa a identidade 2x2.

```lean
theorem one_map_star : (1 : Mat2).map star = 1 := …
```

**theorem** `TGLExt.MontagemDasGamas.kron_mul_kron` (proof elided · prova elidida)

> O produto de dois Kronecker e o Kronecker dos produtos (forma de reescrita).

```lean
theorem kron_mul_kron (A A' B B' : Mat2) : (A ⊗ₖ B) * (A' ⊗ₖ B') = (A * A') ⊗ₖ (B * B') := …
```

**theorem** `TGLExt.MontagemDasGamas.kron_map_star` (proof elided · prova elidida)

> A conjugacao entrada a entrada passa ao Kronecker.

```lean
theorem kron_map_star (A B : Mat2) : (A ⊗ₖ B).map star = A.map star ⊗ₖ B.map star := …
```

**theorem** `TGLExt.MontagemDasGamas.neg_kron` (proof elided · prova elidida)

> O sinal sai do fator da esquerda de um Kronecker.

```lean
theorem neg_kron (A B : Mat2) : (-A) ⊗ₖ B = -(A ⊗ₖ B) := …
```

**theorem** `TGLExt.MontagemDasGamas.kron_neg` (proof elided · prova elidida)

> O sinal sai do fator da direita de um Kronecker.

```lean
theorem kron_neg (A B : Mat2) : A ⊗ₖ (-B) = -(A ⊗ₖ B) := …
```

**theorem** `TGLExt.MontagemDasGamas.anti_kron_esq` (proof elided · prova elidida)

> Anticomutacao de dois Kronecker quando os fatores da esquerda anticomutam e os da direita
> comutam.

```lean
theorem anti_kron_esq (A A' B B' : Mat2) (hA : A * A' + A' * A = 0) (hB : B * B' = B' * B) :
    (A ⊗ₖ B) * (A' ⊗ₖ B') + (A' ⊗ₖ B') * (A ⊗ₖ B) = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.anti_kron_dir` (proof elided · prova elidida)

> Anticomutacao de dois Kronecker quando os fatores da esquerda comutam e os da direita
> anticomutam.

```lean
theorem anti_kron_dir (A A' B B' : Mat2) (hA : A * A' = A' * A) (hB : B * B' + B' * B = 0) :
    (A ⊗ₖ B) * (A' ⊗ₖ B') + (A' ⊗ₖ B') * (A ⊗ₖ B) = 0 := …
```

**def** `TGLExt.MontagemDasGamas.gam`

> As quatro gamas 4x4: `gam 0 = Γ₁ = σx⊗σx`, `gam 1 = Γ₂ = σy⊗σx`, `gam 2 = Γ₃ = σz⊗σx`,
> `gam 3 = Γ₄ = 1⊗σy` (o indice do Lean vai de 0 a 3; o do documento, de 1 a 4)
> (a ordem dos fatores e a do documento da montagem: primeiro o fator auxiliar `σ`, depois `τ`).

```lean
def gam : Fin 4 → Mat4
  | 0 => pauliXMatrix ⊗ₖ pauliXMatrix
  | 1 => pauliYMatrix ⊗ₖ pauliXMatrix
  | 2 => pauliZMatrix ⊗ₖ pauliXMatrix
  | 3 => (1 : Mat2) ⊗ₖ pauliYMatrix
```

**theorem** `TGLExt.MontagemDasGamas.gam_zero` (proof elided · prova elidida)

```lean
theorem gam_zero : gam 0 = pauliXMatrix ⊗ₖ pauliXMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_um` (proof elided · prova elidida)

```lean
theorem gam_um : gam 1 = pauliYMatrix ⊗ₖ pauliXMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_dois` (proof elided · prova elidida)

```lean
theorem gam_dois : gam 2 = pauliZMatrix ⊗ₖ pauliXMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_tres` (proof elided · prova elidida)

```lean
theorem gam_tres : gam 3 = (1 : Mat2) ⊗ₖ pauliYMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_sq` (proof elided · prova elidida)

> Cada gama ao quadrado e a identidade.

```lean
theorem gam_sq (j : Fin 4) : gam j * gam j = 1 := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_anti_01` (proof elided · prova elidida)

```lean
theorem gam_anti_01 : gam 0 * gam 1 + gam 1 * gam 0 = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_anti_02` (proof elided · prova elidida)

```lean
theorem gam_anti_02 : gam 0 * gam 2 + gam 2 * gam 0 = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_anti_12` (proof elided · prova elidida)

```lean
theorem gam_anti_12 : gam 1 * gam 2 + gam 2 * gam 1 = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_anti_03` (proof elided · prova elidida)

```lean
theorem gam_anti_03 : gam 0 * gam 3 + gam 3 * gam 0 = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_anti_13` (proof elided · prova elidida)

```lean
theorem gam_anti_13 : gam 1 * gam 3 + gam 3 * gam 1 = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_anti_23` (proof elided · prova elidida)

```lean
theorem gam_anti_23 : gam 2 * gam 3 + gam 3 * gam 2 = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_anti` (proof elided · prova elidida)

> Gamas distintas anticomutam.

```lean
theorem gam_anti (i j : Fin 4) (h : i ≠ j) : gam i * gam j + gam j * gam i = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_selfadjoint` (proof elided · prova elidida)

> Cada gama e autoadjunta.

```lean
theorem gam_selfadjoint (j : Fin 4) : (gam j)ᴴ = gam j := …
```

**def** `TGLExt.MontagemDasGamas.chi`

> A quiralidade `χ = -(Γ₁Γ₂Γ₃Γ₄)`.

```lean
def chi : Mat4 := -(gam 0 * gam 1 * gam 2 * gam 3)
```

**theorem** `TGLExt.MontagemDasGamas.chi_eq` (proof elided · prova elidida)

> A conta explicita: `χ = 1 ⊗ σz`.

```lean
theorem chi_eq : chi = (1 : Mat2) ⊗ₖ pauliZMatrix := …
```

**theorem** `TGLExt.MontagemDasGamas.chi_sq` (proof elided · prova elidida)

```lean
theorem chi_sq : chi * chi = 1 := …
```

**theorem** `TGLExt.MontagemDasGamas.chi_anti` (proof elided · prova elidida)

> `χ` anticomuta com cada gama.

```lean
theorem chi_anti (j : Fin 4) : chi * gam j + gam j * chi = 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.chi_selfadjoint` (proof elided · prova elidida)

```lean
theorem chi_selfadjoint : chiᴴ = chi := …
```

**def** `TGLExt.MontagemDasGamas.matC`

> A matriz `C = σy ⊗ 1`. (`J = C ∘ conjugacao` seria antilinear e nao e construido aqui.)

```lean
def matC : Mat4 := pauliYMatrix ⊗ₖ (1 : Mat2)
```

**theorem** `TGLExt.MontagemDasGamas.matC_sq` (proof elided · prova elidida)

```lean
theorem matC_sq : matC * matC = 1 := …
```

**theorem** `TGLExt.MontagemDasGamas.matC_conj_matC` (proof elided · prova elidida)

> `C · conj(C) = -1` (o sinal `ε = -1` de `J² = -1`).

```lean
theorem matC_conj_matC : matC * matC.map star = -1 := …
```

**theorem** `TGLExt.MontagemDasGamas.matC_inverte_gam_0` (proof elided · prova elidida)

```lean
theorem matC_inverte_gam_0 : matC * (gam 0).map star * matC = -gam 0 := …
```

**theorem** `TGLExt.MontagemDasGamas.matC_inverte_gam_1` (proof elided · prova elidida)

```lean
theorem matC_inverte_gam_1 : matC * (gam 1).map star * matC = -gam 1 := …
```

**theorem** `TGLExt.MontagemDasGamas.matC_inverte_gam_2` (proof elided · prova elidida)

```lean
theorem matC_inverte_gam_2 : matC * (gam 2).map star * matC = -gam 2 := …
```

**theorem** `TGLExt.MontagemDasGamas.matC_inverte_gam_3` (proof elided · prova elidida)

```lean
theorem matC_inverte_gam_3 : matC * (gam 3).map star * matC = -gam 3 := …
```

**theorem** `TGLExt.MontagemDasGamas.matC_inverte_gam` (proof elided · prova elidida)

> `C · conj(Γⱼ) · C = -Γⱼ` (o sinal de `J Γⱼ J⁻¹ = -Γⱼ`, com `C⁻¹ = C`).

```lean
theorem matC_inverte_gam (j : Fin 4) : matC * (gam j).map star * matC = -gam j := …
```

**theorem** `TGLExt.MontagemDasGamas.matC_fixa_chi` (proof elided · prova elidida)

> `C · conj(χ) · C = χ` (o sinal `ε'' = +1` de `Jχ = χJ`).

```lean
theorem matC_fixa_chi : matC * chi.map star * matC = chi := …
```

**theorem** `TGLExt.MontagemDasGamas.map_star_add` (proof elided · prova elidida)

```lean
theorem map_star_add (X Y : Mat4) : (X + Y).map star = X.map star + Y.map star := …
```

**theorem** `TGLExt.MontagemDasGamas.map_star_smul` (proof elided · prova elidida)

```lean
theorem map_star_smul (c : ℂ) (X : Mat4) : (c • X).map star = star c • X.map star := …
```

**theorem** `TGLExt.MontagemDasGamas.conjC_add` (proof elided · prova elidida)

```lean
theorem conjC_add (X Y : Mat4) :
    matC * (X + Y).map star * matC = matC * X.map star * matC + matC * Y.map star * matC := …
```

**theorem** `TGLExt.MontagemDasGamas.conjC_smul` (proof elided · prova elidida)

```lean
theorem conjC_smul (c : ℂ) (X : Mat4) :
    matC * (c • X).map star * matC = star c • (matC * X.map star * matC) := …
```

**def** `TGLExt.MontagemDasGamas.somaGamas`

> A combinacao linear `D(k) = Σⱼ kⱼ Γⱼ` das gamas, com `k` real. E so a soma; nao e o operador de
> Dirac em `L²`.

```lean
def somaGamas (k : Fin 4 → ℝ) : Mat4 := ∑ j, ((k j : ℝ) : ℂ) • gam j
```

**theorem** `TGLExt.MontagemDasGamas.matC_conj_somaGamas` (proof elided · prova elidida)

> `C · conj(D(k)) · C = D(-k)`. No nivel das gamas o sinal e `-1`; o `ε' = +1` de `J D = D J` e o
> produto desse `-1` pelo `-1` da reflexao de modos `k ↦ -k`, que e analise em `L²` e NAO esta aqui.

```lean
theorem matC_conj_somaGamas (k : Fin 4 → ℝ) :
    matC * (somaGamas k).map star * matC = somaGamas (fun j => -k j) := …
```

**theorem** `TGLExt.MontagemDasGamas.clifford_sq` (proof elided · prova elidida)

> Versao abstrata, em qualquer anel: se `Γᵢ² = 1`, as `Γ` distintas anticomutam e os
> coeficientes `kᵢ` comutam entre si e com as `Γ`, entao `(Σ kᵢΓᵢ)² = Σ kᵢ²`.

```lean
theorem clifford_sq {R : Type*} [Ring R] {ι : Type*} [Fintype ι] [DecidableEq ι]
    (Γ k : ι → R) (hΓ : ∀ i, Γ i * Γ i = 1)
    (hanti : ∀ i j, i ≠ j → Γ i * Γ j + Γ j * Γ i = 0)
    (hkΓ : ∀ i j, Commute (k i) (Γ j)) (hkk : ∀ i j, Commute (k i) (k j)) :
    (∑ i, k i * Γ i) * (∑ i, k i * Γ i) = ∑ i, k i * k i := …
```

**theorem** `TGLExt.MontagemDasGamas.somaGamas_sq` (proof elided · prova elidida)

> `D(k)² = (Σⱼ kⱼ²) · 1`, instancia concreta com as gamas 4x4.

```lean
theorem somaGamas_sq (k : Fin 4 → ℝ) :
    somaGamas k * somaGamas k = ((∑ j, (k j) ^ 2 : ℝ) : ℂ) • (1 : Mat4) := …
```

**def** `TGLExt.MontagemDasGamas.invSign`

> Sinal de uma quadrupla de posicoes pela contagem de inversoes (as seis comparacoes).

```lean
def invSign (a b c d : Fin 4) : ℤ :=
  (if a < b then 1 else -1) * (if a < c then 1 else -1) * (if a < d then 1 else -1) *
  (if b < c then 1 else -1) * (if b < d then 1 else -1) * (if c < d then 1 else -1)
```

**theorem** `TGLExt.MontagemDasGamas.sinal_por_inversoes` (proof elided · prova elidida)

> O sinal de cada uma das 24 permutacoes de `Fin 4` e a contagem de inversoes de
> `(τ 0, τ 1, τ 2, τ 3)` (verificado por `decide` sobre as 24 permutacoes).

```lean
theorem sinal_por_inversoes :
    ∀ τ : Equiv.Perm (Fin 4),
      ((Equiv.Perm.sign τ : ℤˣ) : ℤ) = invSign (τ 0) (τ 1) (τ 2) (τ 3) := …
```

**theorem** `TGLExt.MontagemDasGamas.reordena_produto` (proof elided · prova elidida)

> Em qualquer anel, se os `Γ` de indices distintos anticomutam, reordenar quatro deles
> distintos multiplica o produto pelo sinal da reordenacao.

```lean
theorem reordena_produto {R : Type*} [Ring R] (Γ : Fin 4 → R)
    (h : ∀ i j, i ≠ j → Γ i * Γ j = -(Γ j * Γ i)) (a b c d : Fin 4)
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d) (hbc : b ≠ c) (hbd : b ≠ d) (hcd : c ≠ d) :
    invSign a b c d • (Γ a * Γ b * Γ c * Γ d) = Γ 0 * Γ 1 * Γ 2 * Γ 3 := …
```

**theorem** `TGLExt.MontagemDasGamas.soma_permutacoes_anticomutativas` (proof elided · prova elidida)

> A soma sobre as 24 permutacoes, com o sinal da permutacao, de
> `Γ_{τ0} Γ_{τ1} Γ_{τ2} Γ_{τ3}` e `24 · Γ₀Γ₁Γ₂Γ₃`, em qualquer anel em que os `Γ` distintos
> anticomutam (so a anticomutacao entra; `Γᵢ² = 1` nao e usado).

```lean
theorem soma_permutacoes_anticomutativas {R : Type*} [Ring R] (Γ : Fin 4 → R)
    (h : ∀ i j, i ≠ j → Γ i * Γ j = -(Γ j * Γ i)) :
    ∑ τ : Equiv.Perm (Fin 4), ((Equiv.Perm.sign τ : ℤˣ) : ℤ) •
        (Γ (τ 0) * Γ (τ 1) * Γ (τ 2) * Γ (τ 3)) = (24 : ℤ) • (Γ 0 * Γ 1 * Γ 2 * Γ 3) := …
```

**theorem** `TGLExt.MontagemDasGamas.gam_anti_neg` (proof elided · prova elidida)

> As gamas distintas anticomutam, na forma `Γᵢ Γⱼ = -(Γⱼ Γᵢ)`.

```lean
theorem gam_anti_neg (i j : Fin 4) (hij : i ≠ j) : gam i * gam j = -(gam j * gam i) := …
```

**theorem** `TGLExt.MontagemDasGamas.soma_orientacao` (proof elided · prova elidida)

> A soma sobre as 24 permutacoes das gamas vale `-24 · χ`.

```lean
theorem soma_orientacao :
    ∑ τ : Equiv.Perm (Fin 4), ((Equiv.Perm.sign τ : ℤˣ) : ℤ) •
        (gam (τ 0) * gam (τ 1) * gam (τ 2) * gam (τ 3)) = (-24 : ℤ) • chi := …
```

**theorem** `TGLExt.MontagemDasGamas.soma_normalizada_sobre_as_permutacoes_e_chi` (proof elided · prova elidida)

> O somatorio sobre as 24 permutacoes de `sinal(τ) · Γ_{τ0} Γ_{τ1} Γ_{τ2} Γ_{τ3}`, normalizado por
> `-1/24` (isto e, `-1` sobre o numero de permutacoes), vale `χ`.

```lean
theorem soma_normalizada_sobre_as_permutacoes_e_chi :
    (-(1 / 24) : ℂ) • ∑ τ : Equiv.Perm (Fin 4), ((((Equiv.Perm.sign τ : ℤˣ) : ℤ) : ℂ)) •
        (gam (τ 0) * gam (τ 1) * gam (τ 2) * gam (τ 3)) = chi := …
```

### `TGLExt.MovimentosDoPlano` · v412 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/MovimentosDoPlano.lean)

> A lower bound in *physical head movements*, for the defined eager pivot
> reader and its unary Horn leaf machine. Every residual keeps a real clause.

**theorem** `Codex.PlanTravel.untouched` (proof elided · prova elidida)

```lean
private theorem untouched (c : Clausula n) (i : Fin n) (b : Bool)
    (h : ∀ l ∈ c, l.var ≠ i) : restrictClause i b c = some c := …
```

**theorem** `Codex.PlanTravel.parsed_nonempty` (proof elided · prova elidida)

```lean
private theorem parsed_nonempty {p : CNF n} {q : List (Rule n)}
    (hp : p ≠ []) (h : parseProgram p = some q) : q ≠ [] := …
```

**theorem** `Codex.PlanTravel.leaf_moves` (proof elided · prova elidida)

```lean
private theorem leaf_moves {q : List (Rule n)} {a : Bool} {t : Nat}
    (hn : q ≠ []) (hh : (run t (start q ∅)).mode = .halt a) :
    1 ≤ travel t (start q ∅) := …
```

**theorem** `Codex.PlanTravel.trace_moves_of_surviving_clause` (proof elided · prova elidida)

```lean
theorem trace_moves_of_surviving_clause {is : List (Fin n)} {p : CNF n} {ans : Bool} {m : Nat}
    (trace : Trace is p ans m) (c : Clausula n) (hc : c ∈ p)
    (outside : ∀ l ∈ c, l.var ∉ is) : 2^is.length ≤ m := …
```

**theorem** `Codex.PlanTravel.only_right` (proof elided · prova elidida)

```lean
private theorem only_right {k} {v : Fin (k+k)} (hv : v ∈ pivots (coupled k)) :
    ∃ i : Fin k, v = right i := …
```

**theorem** `Codex.PlanTravel.coupled_physical_lower` (proof elided · prova elidida)

> A trace exists by horn_moves_from_formula. This lower bound holds for *every*
> successful complete trace, so changing the stopping clocks cannot erase the cost.

```lean
theorem coupled_physical_lower (m : Nat) {moves : Nat} {answer : Bool}
    (t : Trace (pivots (coupled (m+1))) (coupled (m+1)) answer moves) :
    2^(m+1) ≤ moves := …
```


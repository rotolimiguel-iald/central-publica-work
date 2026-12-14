<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 116 of 138 · parte 116 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_115.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_117.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.RelacaoEmFase` · v412 · 48 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelacaoEmFase.lean)

> A finite wire code for relational composition over one shared live bit.
> The transmitted signs are executable. Angular representatives are a separate
> realization theorem over the canonical PsiBit orbit.

**abbrev** `Codex.OrthantRelation.Symbol`

> The coordinates give the signs for the false and true continuations.

```lean
abbrev Symbol := Bool × Bool
```

**abbrev** `Codex.OrthantRelation.Key`

```lean
abbrev Key := Symbol × Symbol
```

**abbrev** `Codex.OrthantRelation.Relation`

```lean
abbrev Relation := Bool → Bool → Bool
```

**def** `Codex.OrthantRelation.readRow`

```lean
def readRow (s : Symbol) (b : Bool) := if b then s.2 else s.1
```

**def** `Codex.OrthantRelation.atBit`

```lean
def atBit (k : Key) (a b : Bool) := readRow (if a then k.2 else k.1) b
```

**def** `Codex.OrthantRelation.encode`

```lean
def encode (r : Relation) : Key :=
  ((r false false,r false true),(r true false,r true true))
```

**theorem** `Codex.OrthantRelation.exact_coordinate` (proof elided · prova elidida)

```lean
theorem exact_coordinate (r : Relation) (a b : Bool) : atBit (encode r) a b = r a b := …
```

**theorem** `Codex.OrthantRelation.exact_key` (proof elided · prova elidida)

```lean
theorem exact_key (k : Key) : encode (atBit k) = k := …
```

**def** `Codex.OrthantRelation.angle`

> One fixed representative per orthant. The tape carries two bits selecting it.

```lean
noncomputable def angle : Symbol → ℝ
  | (false,false) => Real.pi - Real.pi / 4
  | (false,true) => Real.pi / 4 + Real.pi
  | (true,false) => Real.pi / 4
  | (true,true) => -(Real.pi / 4)
```

**def** `Codex.OrthantRelation.coord`

```lean
noncomputable def coord (b : Bool) : ℝ :=
  if b then Real.sqrt 2 / 2 else -(Real.sqrt 2 / 2)
```

**theorem** `Codex.OrthantRelation.signal` (proof elided · prova elidida)

```lean
theorem signal (s : Symbol) : v (angle s) = (coord s.1,coord s.2) := …
```

**theorem** `Codex.OrthantRelation.sign_margin` (proof elided · prova elidida)

```lean
private theorem sign_margin (b : Bool) (z : ℝ)
    (close : |z-coord b| < Real.sqrt 2 / 2) : SignType.sign z = bitSign b := …
```

**theorem** `Codex.OrthantRelation.robust_read` (proof elided · prova elidida)

> An absolute error strictly smaller than the margin in each received
> coordinate preserves both signs. This is a mathematical channel hypothesis.

```lean
theorem robust_read (s : Symbol) (received : ℝ × ℝ)
    (e₀ : |received.1 - (v (angle s)).1| < Real.sqrt 2 / 2)
    (e₁ : |received.2 - (v (angle s)).2| < Real.sqrt 2 / 2) :
    SignType.sign received.1 = bitSign s.1 ∧ SignType.sign received.2 = bitSign s.2 := …
```

**theorem** `Codex.OrthantRelation.exact_representative` (proof elided · prova elidida)

> These concrete representatives are canonical PsiBit amplitudes.

```lean
theorem exact_representative (s : Symbol) :
    (codeAmp (angle s)).word = bitSign s.1 ∧ (codeAmp (angle s)).verb = bitSign s.2 := …
```

**def** `Codex.OrthantRelation.phaseTag`

> A single 16-position ring is another digital carrier for the same four bits.

```lean
def phaseTag (k : Key) : Fin 16 :=
  Fin.ofNat 16 ((if k.1.1 then 8 else 0) + (if k.1.2 then 4 else 0) +
    (if k.2.1 then 2 else 0) + (if k.2.2 then 1 else 0))
```

**def** `Codex.OrthantRelation.fromPhase`

```lean
def fromPhase (t : Fin 16) : Key :=
  ((t.val.testBit 3,t.val.testBit 2),(t.val.testBit 1,t.val.testBit 0))
```

**theorem** `Codex.OrthantRelation.phase_roundtrip` (proof elided · prova elidida)

```lean
theorem phase_roundtrip (k : Key) : fromPhase (phaseTag k) = k := …
```

**theorem** `Codex.OrthantRelation.all_phase_tags` (proof elided · prova elidida)

```lean
theorem all_phase_tags (t : Fin 16) : phaseTag (fromPhase t) = t := …
```

**def** `Codex.OrthantRelation.turn`

```lean
def turn (t : Fin 16) : ℚ := (t.val : ℚ)/16
```

**theorem** `Codex.OrthantRelation.robust_sector` (proof elided · prova elidida)

> If a measured rational turn is within 1/32 revolution of a tag, any two
> compatible tags coincide. Arbitrary integer winding offsets are allowed.

```lean
theorem robust_sector (measured : ℚ) (u v : Fin 16) (i j : ℤ)
    (hu : |measured - (turn u + i)| < 1/32)
    (hv : |measured - (turn v + j)| < 1/32) : u = v := …
```

**def** `Codex.OrthantRelation.supported`

```lean
def supported (k : Key) (s : Bool) := ∃ t, atBit k s t = true
```

**def** `Codex.OrthantRelation.join`

> Two fixed-wire-input gates per middle value; no search over earlier assignments.

```lean
def join (left right : Key) : Key := encode (fun a c =>
  (atBit left a false && atBit right false c) || (atBit left a true && atBit right true c))
```

**theorem** `Codex.OrthantRelation.join_iff` (proof elided · prova elidida)

```lean
theorem join_iff (left right : Key) (a c : Bool) :
    atBit (join left right) a c = true ↔ ∃ b, atBit left a b = true ∧ atBit right b c = true := …
```

**def** `Codex.OrthantRelation.endToEnd`

```lean
def endToEnd : List Key → Bool → Bool → Prop
  | [], a,c => a=c
  | k::ks,a,c => ∃ b, atBit k a b = true ∧ endToEnd ks b c
```

**theorem** `Codex.OrthantRelation.path_iff` (proof elided · prova elidida)

```lean
theorem path_iff (ks : List Key) (initial : Key) (a c : Bool) :
    atBit (ks.foldl join initial) a c = true ↔ ∃ b, atBit initial a b = true ∧ endToEnd ks b c := …
```

**theorem** `Codex.OrthantRelation.two_canonical_rows` (proof elided · prova elidida)

> Only the orthant signs are encoded, not the input formula or amplitude magnitudes.

```lean
theorem two_canonical_rows (k : Key) :
    ∃ angle : Bool → ℝ, ∀ a,
      (codeAmp (angle a)).word = bitSign (atBit k a false) ∧
      (codeAmp (angle a)).verb = bitSign (atBit k a true) ∧
      decodeAmp (codeAmp (angle a)) = v (angle a) := …
```

**theorem** `Codex.OrthantRelation.no_single_orthant` (proof elided · prova elidida)

> A single sign pair cannot be an exact free-standing code for all binary relations.

```lean
theorem no_single_orthant :
    ¬ ∃ (compress : Key → Symbol) (restore : Symbol → Key), ∀ k, restore (compress k) = k := …
```

**def** `Codex.OrthantRelation.equalityCNF`

```lean
def equalityCNF : CNF 2 := [[⟨0,false⟩,⟨1,true⟩],[⟨0,true⟩,⟨1,false⟩]]
```

**def** `Codex.OrthantRelation.inequalityCNF`

```lean
def inequalityCNF : CNF 2 := [[⟨0,true⟩,⟨1,true⟩],[⟨0,false⟩,⟨1,false⟩]]
```

**def** `Codex.OrthantRelation.twoVarKey`

```lean
def twoVarKey (p : CNF 2) : Key :=
  encode (fun a b => passes p (fun i => if i.val=0 then a else b))
```

**def** `Codex.OrthantRelation.forbid`

```lean
def forbid (k : Key) (a b : Bool) : CNF 2 :=
  if atBit k a b then [] else [[⟨0,!a⟩,⟨1,!b⟩]]
```

**def** `Codex.OrthantRelation.materialize`

> Conjoin exactly the clauses forbidding the excluded endpoint pairs.

```lean
def materialize (k : Key) : CNF 2 :=
  forbid k false false ++ forbid k false true ++ forbid k true false ++ forbid k true true
```

**theorem** `Codex.OrthantRelation.all_keys_realized` (proof elided · prova elidida)

```lean
theorem all_keys_realized (k : Key) :
    twoVarKey (materialize k) = k ∧ (materialize k).length ≤ 4 := …
```

**theorem** `Codex.OrthantRelation.no_single_for_cnf` (proof elided · prova elidida)

> Even on two-variable binary CNFs, one orthant cannot recover the
> four endpoint queries from its signs alone.

```lean
theorem no_single_for_cnf :
    ¬ ∃ (compress : CNF 2 → Symbol) (restore : Symbol → Key), ∀ p, restore (compress p) = twoVarKey p := …
```

**theorem** `Codex.OrthantRelation.same_marginals_opposite_entry` (proof elided · prova elidida)

```lean
theorem same_marginals_opposite_entry :
    (∀ a : Bool, (supported (twoVarKey equalityCNF) a ↔ supported (twoVarKey inequalityCNF) a)) ∧
    (∀ b : Bool, ((∃ a, atBit (twoVarKey equalityCNF) a b = true) ↔
                     (∃ a, atBit (twoVarKey inequalityCNF) a b = true))) ∧
    atBit (twoVarKey equalityCNF) false false = true ∧
    atBit (twoVarKey inequalityCNF) false false = false := …
```

**def** `Codex.OrthantRelation.packet`

> Four consecutive bits carry the two orthants of one complete key.

```lean
def packet (k : Key) := [k.1.1,k.1.2,k.2.1,k.2.2]
```

**inductive** `Codex.OrthantRelation.Frame`

```lean
inductive Frame where
  | ready
  | first (a : Bool)
  | half (lo : Symbol)
  | third (lo : Symbol) (c : Bool)
```

**abbrev** `Codex.OrthantRelation.Register`

```lean
abbrev Register := Key × Frame
```

**def** `Codex.OrthantRelation.receive`

```lean
def receive (s : Register) (b : Bool) : Register :=
  match s.2 with
  | .ready => (s.1,.first b)
  | .first a => (s.1,.half (a,b))
  | .half row => (s.1,.third row b)
  | .third row c => (join s.1 (row,(c,b)),.ready)
```

**theorem** `Codex.OrthantRelation.receive_packet` (proof elided · prova elidida)

```lean
theorem receive_packet (k next : Key) :
    (packet next).foldl receive (k,.ready) = (join k next,.ready) := …
```

**def** `Codex.OrthantRelation.wire`

```lean
def wire (ks : List Key) := ks.flatMap packet
```

**theorem** `Codex.OrthantRelation.wire_exact` (proof elided · prova elidida)

```lean
theorem wire_exact (ks : List Key) (initial : Key) :
    (wire ks).foldl receive (initial,.ready) = (ks.foldl join initial,.ready) := …
```

**theorem** `Codex.OrthantRelation.wire_length` (proof elided · prova elidida)

```lean
theorem wire_length (ks : List Key) : (wire ks).length = 4 * ks.length := …
```

**inductive** `Codex.OrthantRelation.Machine`

```lean
inductive Machine where
  | walk (s : Register) (unread : List Bool)
  | halt (s : Register)
```

**def** `Codex.OrthantRelation.step`

```lean
def step : Machine → Machine
  | .walk s (b::w) => .walk (receive s b) w
  | .walk s [] => .halt s
  | .halt s => .halt s
```

**def** `Codex.OrthantRelation.travel`

```lean
def travel : Nat → Machine → Nat
  | 0,_ => 0
  | t+1, m => (match m with | .walk _ (_::_) => 1 | _ => 0) + travel t (step m)
```

**theorem** `Codex.OrthantRelation.travel_scan` (proof elided · prova elidida)

```lean
private theorem travel_scan (w : List Bool) (s : Register) :
    step^[w.length+1] (.walk s w) = .halt (w.foldl receive s) ∧
    travel (w.length+1) (.walk s w) = w.length := …
```

**theorem** `Codex.OrthantRelation.transmitted_chain` (proof elided · prova elidida)

> Moves from a stream of already computed keys. Proof of
> construction costs for a particular raw CNF string belongs to the source reader.

```lean
theorem transmitted_chain (ks : List Key) (initial : Key) :
    step^[4*ks.length+1] (.walk (initial,.ready) (wire ks)) =
        .halt (ks.foldl join initial,.ready) ∧
    travel (4*ks.length+1) (.walk (initial,.ready) (wire ks)) = 4*ks.length ∧
    ∀ a c, atBit (ks.foldl join initial) a c = true ↔
      ∃ b, atBit initial a b = true ∧ endToEnd ks b c := …
```

### `TGLExt.RelacaoFronteira` · v412 · 35 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RelacaoFronteira.lean)

> Leitor discreto da Palavra. Cada linha verdadeira da tabela representa uma atribuição
> da fronteira extensível ao prefixo. A implementação materializa a nova lista a partir
> da lista anterior. As duas leituras de uma variável são alternativas sobre o mesmo
> contexto; nenhuma cláusula é distribuída contra outra.

**abbrev** `IALD.RelacaoFronteira.Assignment`

```lean
abbrev Assignment (n : ℕ) := Fin n → Bool
```

**def** `IALD.RelacaoFronteira.agree`

```lean
def agree {n} (s : Finset (Fin n)) (x y : Assignment n) : Prop :=
  ∀ i ∈ s, x i = y i
```

**theorem** `IALD.RelacaoFronteira.restrictAgree` (proof elided · prova elidida)

```lean
private theorem restrictAgree {n} {s t : Finset (Fin n)} (h : s ⊆ t)
    {x y : Assignment n} (a : agree t x y) : agree s x y := …
```

**theorem** `IALD.RelacaoFronteira.flipAgree` (proof elided · prova elidida)

```lean
private theorem flipAgree {n} {s : Finset (Fin n)} {x y : Assignment n}
    (a : agree s x y) : agree s y x := …
```

**theorem** `IALD.RelacaoFronteira.chainAgree` (proof elided · prova elidida)

```lean
private theorem chainAgree {n} {s : Finset (Fin n)} {x y z : Assignment n}
    (a : agree s x y) (b : agree s y z) : agree s x z := …
```

**def** `IALD.RelacaoFronteira.keys`

```lean
def keys {n} (s : Finset (Fin n)) : List (Fin n) :=
  (List.finRange n).filter (fun i => decide (i ∈ s))
```

**theorem** `IALD.RelacaoFronteira.mem_keys` (proof elided · prova elidida)

```lean
@[simp] theorem mem_keys {n} {s : Finset (Fin n)} {i : Fin n} :
    i ∈ keys s ↔ i ∈ s := …
```

**def** `IALD.RelacaoFronteira.agrees`

```lean
def agrees {n} (s : Finset (Fin n)) (x y : Assignment n) : Bool :=
  (keys s).all (fun i => x i == y i)
```

**theorem** `IALD.RelacaoFronteira.agrees_spec` (proof elided · prova elidida)

```lean
@[simp] theorem agrees_spec {n} (s : Finset (Fin n)) (x y : Assignment n) :
    agrees s x y = true ↔ agree s x y := …
```

**def** `IALD.RelacaoFronteira.enumerate`

```lean
def enumerate {n} : List (Fin n) → List (Assignment n)
  | [] => [fun _ => false]
  | i :: tail => (enumerate tail).flatMap (fun z => [Function.update z i false, Function.update z i true])
```

**theorem** `IALD.RelacaoFronteira.enumerate_complete` (proof elided · prova elidida)

```lean
private theorem enumerate_complete {n} (is : List (Fin n)) (x : Assignment n) :
    ∃ y ∈ enumerate is, ∀ i ∈ is, y i = x i := …
```

**def** `IALD.RelacaoFronteira.cells`

```lean
def cells {n} (s : Finset (Fin n)) : List (Assignment n) := enumerate (keys s)
```

**theorem** `IALD.RelacaoFronteira.cells_cover` (proof elided · prova elidida)

```lean
theorem cells_cover {n} (s : Finset (Fin n)) (x : Assignment n) :
    ∃ y ∈ cells s, agree s y x := …
```

**theorem** `IALD.RelacaoFronteira.enumerate_length` (proof elided · prova elidida)

```lean
private theorem enumerate_length {n} (is : List (Fin n)) :
    (enumerate is).length = 2 ^ is.length := …
```

**theorem** `IALD.RelacaoFronteira.cells_length` (proof elided · prova elidida)

```lean
theorem cells_length {n} (s : Finset (Fin n)) :
    (cells s).length = 2 ^ s.card := …
```

**def** `IALD.RelacaoFronteira.lookup`

```lean
def lookup {n} (s : Finset (Fin n)) (rows : List (Assignment n)) (x : Assignment n) : Bool :=
  rows.any (fun y => agrees s y x)
```

**theorem** `IALD.RelacaoFronteira.lookup_spec` (proof elided · prova elidida)

```lean
@[simp] theorem lookup_spec {n} (s : Finset (Fin n)) (rows : List (Assignment n)) (x : Assignment n) :
    lookup s rows x = true ↔ ∃ y ∈ rows, agree s y x := …
```

**theorem** `IALD.RelacaoFronteira.lookup_transport` (proof elided · prova elidida)

```lean
private theorem lookup_transport {n} {s : Finset (Fin n)} {rows : List (Assignment n)}
    {x y : Assignment n} (ha : agree s x y) (hx : lookup s rows x = true) :
    lookup s rows y = true := …
```

**def** `IALD.RelacaoFronteira.bag`

```lean
def bag {n} (s t : Finset (Fin n)) (c : Clausula n) := s ∪ t ∪ varsClausula c
```

**def** `IALD.RelacaoFronteira.advance`

> Restrição à célula seguinte, teste da cláusula lida e projeção das variáveis esquecidas.

```lean
def advance {n} (s t : Finset (Fin n)) (c : Clausula n)
    (old : List (Assignment n)) : List (Assignment n) :=
  (cells t).filter (fun u => (cells (bag s t c)).any (fun z =>
    lookup s old z && satisfeita c z && agrees t z u))
```

**theorem** `IALD.RelacaoFronteira.advance_length` (proof elided · prova elidida)

```lean
theorem advance_length {n} (s t : Finset (Fin n)) (c : Clausula n) (old : List (Assignment n)) :
    (advance s t c old).length ≤ 2 ^ t.card := …
```

**theorem** `IALD.RelacaoFronteira.advance_spec` (proof elided · prova elidida)

```lean
theorem advance_spec {n} (s t : Finset (Fin n)) (c : Clausula n)
    (old : List (Assignment n)) (u : Assignment n) :
    lookup t (advance s t c old) u = true ↔
    ∃ z, lookup s old z = true ∧ satisfeita c z = true ∧ agree t z u := …
```

**def** `IALD.RelacaoFronteira.boundary`

```lean
def boundary {n} (p rest : CNF n) := varsDas p ∩ varsDas rest
```

**theorem** `IALD.RelacaoFronteira.boundary_eq_kimi` (proof elided · prova elidida)

```lean
theorem boundary_eq_kimi {n} (φ : CNF n) (j : ℕ) :
    boundary (φ.take j) (φ.drop j) = fronteira φ j := …
```

**def** `IALD.RelacaoFronteira.valid`

```lean
def valid {n} (p rest : CNF n) (rows : List (Assignment n)) : Prop :=
  ∀ u, lookup (boundary p rest) rows u = true ↔
    ∃ x, passes p x = true ∧ agree (boundary p rest) x u
```

**theorem** `IALD.RelacaoFronteira.prefix_congr` (proof elided · prova elidida)

```lean
private theorem prefix_congr {n} (p : CNF n) {x y : Assignment n}
    (h : agree (varsDas p) x y) : passes p x = passes p y := …
```

**theorem** `IALD.RelacaoFronteira.holds_append` (proof elided · prova elidida)

```lean
private theorem holds_append {n} (p : CNF n) (c : Clausula n) (x : Assignment n) :
    passes (p ++ [c]) x = (passes p x && satisfeita c x) := …
```

**theorem** `IALD.RelacaoFronteira.advance_valid` (proof elided · prova elidida)

> A preservação das correlações: a mesma atribuição satisfaz o prefixo e a cláusula.
> Quando duas testemunhas concordam no corte, colam-se nas variáveis compartilhadas.

```lean
theorem advance_valid {n} (p rest : CNF n) (c : Clausula n) (rows : List (Assignment n))
    (H : valid p (c :: rest) rows) :
    valid (p ++ [c]) rest
      (advance (boundary p (c :: rest)) (boundary (p ++ [c]) rest) c rows) := …
```

**def** `IALD.RelacaoFronteira.zero`

```lean
def zero {n : ℕ} : Assignment n := fun _ => false
```

**theorem** `IALD.RelacaoFronteira.initial_valid` (proof elided · prova elidida)

```lean
theorem initial_valid {n} (rest : CNF n) : valid [] rest [zero] := …
```

**def** `IALD.RelacaoFronteira.scan`

> Leitor em ordem de cláusulas. A tabela é uma lista materializada de células aceitas.

```lean
def scan {n} (p : CNF n) (rows : List (Assignment n)) : CNF n → List (Assignment n)
  | [] => rows
  | c :: rest => scan (p ++ [c])
      (advance (boundary p (c :: rest)) (boundary (p ++ [c]) rest) c rows) rest
```

**theorem** `IALD.RelacaoFronteira.scan_spec` (proof elided · prova elidida)

```lean
theorem scan_spec {n} (p rest : CNF n) (rows : List (Assignment n)) (h : valid p rest rows) :
    lookup ∅ (scan p rows rest) zero = true ↔ SAT (p ++ rest) := …
```

**def** `IALD.RelacaoFronteira.read`

> Nenhuma atribuição global nem peso é entrada do leitor.

```lean
def read {n} (φ : CNF n) : Bool := lookup ∅ (scan [] [zero] φ) zero
```

**theorem** `IALD.RelacaoFronteira.read_spec` (proof elided · prova elidida)

```lean
theorem read_spec {n} (φ : CNF n) : read φ = true ↔ SAT φ := …
```

**theorem** `IALD.RelacaoFronteira.read_word` (proof elided · prova elidida)

```lean
theorem read_word {n} (φ : CNF n) (s : ℝ) (hs : (n:ℝ) * Real.log 2 < s) :
    read φ = true ↔ palavra (custoCNF φ) s := …
```

### `TGLExt.RestricaoGlobal` · v412 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RestricaoGlobal.lean)

**def** `Codex.SharedBranch.restrictClause`

> Assign a single label in all its occurrences. Surviving labels keep their addresses.

```lean
def restrictClause (i : Fin n) (b : Bool) (c : Clausula n) : Option (Clausula n) :=
  if c.any (fun l => l.var == i && l.pos == b) then none
  else some (c.filter (fun l => l.var != i))
```

**def** `Codex.SharedBranch.restrictVar`

```lean
def restrictVar (i : Fin n) (b : Bool) (p : CNF n) : CNF n :=
  p.filterMap (restrictClause i b)
```

**def** `Codex.SharedBranch.restrictMany`

```lean
def restrictMany (is : List (Fin n)) (x : Fin n → Bool) (p : CNF n) : CNF n :=
  is.foldl (fun q i => restrictVar i (x i) q) p
```

**theorem** `Codex.SharedBranch.partition_read` (proof elided · prova elidida)

```lean
private theorem partition_read (i : Fin n) (b : Bool) (c : Clausula n) (x : Fin n → Bool) :
    satisfeita c (Function.update x i b) =
      (c.any (fun l => l.var == i && l.pos == b) ||
        satisfeita (c.filter (fun l => l.var != i)) x) := …
```

**theorem** `Codex.SharedBranch.clause_read` (proof elided · prova elidida)

```lean
theorem clause_read (i : Fin n) (b : Bool) (c : Clausula n) (x : Fin n → Bool) :
    (restrictClause i b c).elim true (fun r => satisfeita r x) =
      satisfeita c (Function.update x i b) := …
```

**theorem** `Codex.SharedBranch.branch_read` (proof elided · prova elidida)

```lean
theorem branch_read (i : Fin n) (b : Bool) (p : CNF n) (x : Fin n → Bool) :
    passes (restrictVar i b p) x = passes p (Function.update x i b) := …
```

**theorem** `Codex.SharedBranch.word_split` (proof elided · prova elidida)

```lean
theorem word_split (i : Fin n) (p : CNF n) :
    palavraDaFormula p =
    (palavraDaFormula (restrictVar i false p) || palavraDaFormula (restrictVar i true p)) := …
```

**theorem** `Codex.SharedBranch.filter_cost` (proof elided · prova elidida)

```lean
private theorem filter_cost (i : Fin n) (c : Clausula n) :
    ((c.filter (fun l => l.var != i)).flatMap spell).length ≤ (c.flatMap spell).length := …
```

**theorem** `Codex.SharedBranch.restrict_size` (proof elided · prova elidida)

```lean
theorem restrict_size (i : Fin n) (b : Bool) (p : CNF n) :
    (original (restrictVar i b p)).length ≤ (original p).length := …
```

### `TGLExt.RotulosAfins` · v412 · 47 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RotulosAfins.lean)

**abbrev** `IALD.RotulosAfins.Assignment`

```lean
abbrev Assignment (n : Nat) := Fin n → Bool
```

**inductive** `IALD.RotulosAfins.Row`

> Forma afim d xor Σ cᵢxᵢ. Uma equação exige seu valor falso (= zero).

```lean
inductive Row : Nat → Type where
  | offset (d : Bool) : Row 0
  | col {n} (coeff : Bool) (tail : Row n) : Row (n+1)
```

**def** `IALD.RotulosAfins.value`

```lean
def value : {n : Nat} → Row n → Assignment n → Bool
  | _, .offset b, _ => b
  | _, .col c r, x => Bool.xor (c && x 0) (value r (fun i => x i.succ))
```

**def** `IALD.RotulosAfins.xorRows`

> XOR bit a bit. Contam-se duas leituras e uma escrita por posição,
>     inclusive o termo constante.

```lean
def xorRows : {n : Nat} → Row n → Row n → Row n × Nat
  | _, .offset a,.offset b => (.offset (Bool.xor a b),3)
  | _, .col a r,.col b s =>
    let result := xorRows r s
    (.col (Bool.xor a b) result.1,result.2+3)
```

**theorem** `IALD.RotulosAfins.xor_value` (proof elided · prova elidida)

```lean
theorem xor_value {n} (r s : Row n) (x : Assignment n) :
    value (xorRows r s).1 x = Bool.xor (value r x) (value s x) := …
```

**theorem** `IALD.RotulosAfins.xor_work` (proof elided · prova elidida)

```lean
theorem xor_work {n} (r s : Row n) : (xorRows r s).2 = 3*(n+1) := …
```

**inductive** `IALD.RotulosAfins.Label`

> done true conserva uma contradição 1=0. No slot de índice i, some tail
>     representa Xᵢ = valor(tail); none deixa esse bit livre.

```lean
inductive Label : Nat → Type where
  | done (inconsistent : Bool) : Label 0
  | slot {n} (pivot : Option (Row n)) (lower : Label n) : Label (n+1)
```

**def** `IALD.RotulosAfins.fits`

```lean
def fits : {n : Nat} → Label n → Assignment n → Bool
  | _, .done b,_ => !b
  | _, .slot p l,x =>
    (p.elim true (fun row => x 0 == value row (fun i => x i.succ))) &&
      fits l (fun i => x i.succ)
```

**def** `IALD.RotulosAfins.blank`

```lean
def blank : (n : Nat) → Label n
  | 0 => .done false
  | k+1 => .slot none (blank k)
```

**theorem** `IALD.RotulosAfins.blank_fits` (proof elided · prova elidida)

```lean
theorem blank_fits (n : Nat) (x : Assignment n) : fits (blank n) x = true := …
```

**def** `IALD.RotulosAfins.insertRow`

> Medidor de trabalho sobre linhas densas. Quatro unidades por inspeção
>     de slot/coefficient e reconstrução do controle; uma cópia da cauda
>     custa duas operações por bit. A soma de linhas também cobra cada bit.

```lean
def insertRow : {n : Nat} → Row n → Label n → Label n × Nat
  | _, .offset a,.done b => (.done (a || b),3)
  | _, .col false r,.slot p l =>
    let v := insertRow r l
    (.slot p v.1, v.2+4)
  | _+1, .col true r,.slot none l =>
    (.slot (some r) l,4+2*((fun {m} (_ : Row m) => m+1) r))
  | _, .col true r,.slot (some p) l =>
    let add := xorRows r p
    let v := insertRow add.1 l
    (.slot (some p) v.1,v.2+add.2+4)
```

**theorem** `IALD.RotulosAfins.insert_spec` (proof elided · prova elidida)

```lean
theorem insert_spec {n} (eqn : Row n) (s : Label n) (x : Assignment n) :
    fits (insertRow eqn s).1 x = (fits s x && !(value eqn x)) := …
```

**theorem** `IALD.RotulosAfins.insert_work` (proof elided · prova elidida)

```lean
theorem insert_work {n} (eqn : Row n) (s : Label n) :
    (insertRow eqn s).2 ≤ 4*(n+1)^2 := …
```

**def** `IALD.RotulosAfins.footprint`

```lean
def footprint : {n : Nat} → Label n → Nat
  | _, .done _ => 1
  | k+1, .slot p l => 1 + (p.elim 0 (fun _ => k+1)) + footprint l
```

**theorem** `IALD.RotulosAfins.compact_size` (proof elided · prova elidida)

```lean
theorem compact_size {n} (s : Label n) : footprint s ≤ (n+1)^2 := …
```

**def** `IALD.RotulosAfins.readWord`

> Um testemunho, obtido resolvendo os pivôs de trás para a frente.

```lean
def readWord : {n : Nat} → Label n → Bool
  | _, .done b => !b
  | _, .slot _ l => readWord l
```

**def** `IALD.RotulosAfins.witness`

```lean
def witness : {n : Nat} → Label n → Assignment n
  | _, .done _ => Fin.elim0
  | _, .slot p l =>
    let tail := witness l
    Fin.cases (p.elim false (fun r => value r tail)) tail
```

**theorem** `IALD.RotulosAfins.witness_fits` (proof elided · prova elidida)

```lean
theorem witness_fits {n} (s : Label n) : fits s (witness s) = readWord s := …
```

**theorem** `IALD.RotulosAfins.fits_implies_word` (proof elided · prova elidida)

```lean
theorem fits_implies_word {n} (s : Label n) (x : Assignment n) :
    fits s x = true → readWord s = true := …
```

**def** `IALD.RotulosAfins.run`

```lean
def run {n : Nat} : List (Row n) → Label n → Label n × Nat
  | [],s => (s,0)
  | eqn :: eqns,s =>
    let first := insertRow eqn s
    let rest := run eqns first.1
    (rest.1, first.2+rest.2)
```

**theorem** `IALD.RotulosAfins.run_spec` (proof elided · prova elidida)

```lean
theorem run_spec {n} (eqns : List (Row n)) (s : Label n) (x : Assignment n) :
    fits (run eqns s).1 x = (fits s x && eqns.all (fun r => !(value r x))) := …
```

**theorem** `IALD.RotulosAfins.run_work` (proof elided · prova elidida)

```lean
theorem run_work {n} (eqns : List (Row n)) (s : Label n) :
    (run eqns s).2 ≤ eqns.length * (4*(n+1)^2) := …
```

**theorem** `IALD.RotulosAfins.affine_word` (proof elided · prova elidida)

```lean
theorem affine_word {n} (eqns : List (Row n)) :
    readWord (run eqns (blank n)).1 = true ↔ ∃ x, eqns.all (fun r => !(value r x)) = true := …
```

**def** `IALD.RotulosAfins.constant`

```lean
def constant : (n : Nat) → Bool → Row n
  | 0,d => .offset d
  | n+1,d => .col false (constant n d)
```

**theorem** `IALD.RotulosAfins.constant_value` (proof elided · prova elidida)

```lean
@[simp] theorem constant_value (n : Nat) (d : Bool) (x : Assignment n) :
    value (constant n d) x = d := …
```

**def** `IALD.RotulosAfins.coordinate`

```lean
def coordinate : (n : Nat) → Fin n → Row n
  | 0,i => Fin.elim0 i
  | k+1,i => Fin.cases (.col true (constant k false)) (fun j => .col false (coordinate k j)) i
```

**theorem** `IALD.RotulosAfins.coord_value` (proof elided · prova elidida)

```lean
@[simp] theorem coord_value (n : Nat) (i : Fin n) (x : Assignment n) :
    value (coordinate n i) x = x i := …
```

**inductive** `IALD.RotulosAfins.Constraint`

> Sintaxe da classe de CNFs: pinos unitários e os pares de cláusulas que
>     exprimem igualdade ou oposição, em qualquer ordem e em qualquer grafo.

```lean
inductive Constraint (n : Nat) where
  | pin (i : Fin n) (b : Bool)
  | link (i j : Fin n) (p : Bool)
```

**def** `IALD.RotulosAfins.rowOf`

```lean
def rowOf {n} : Constraint n → Row n
  | .pin i b => (xorRows (coordinate n i) (constant n b)).1
  | .link i j p => (xorRows (xorRows (coordinate n i) (coordinate n j)).1 (constant n p)).1
```

**def** `IALD.RotulosAfins.cnfOf`

```lean
def cnfOf {n} : Constraint n → CNF n
  | .pin i b => [[⟨i,b⟩]]
  | .link i j p => [[⟨i,false⟩,⟨j,!p⟩],[⟨i,true⟩,⟨j,p⟩]]
```

**theorem** `IALD.RotulosAfins.literal_translation` (proof elided · prova elidida)

```lean
theorem literal_translation {n} (c : Constraint n) (x : Assignment n) :
    (!(value (rowOf c) x)) = passes (cnfOf c) x := …
```

**theorem** `IALD.RotulosAfins.translated_support` (proof elided · prova elidida)

```lean
theorem translated_support {n} (cs : List (Constraint n)) (x : Assignment n) :
    (cs.map rowOf).all (fun r => !(value r x)) = passes (cs.flatMap cnfOf) x := …
```

**theorem** `IALD.RotulosAfins.signed_CNF_word` (proof elided · prova elidida)

```lean
theorem signed_CNF_word {n} (cs : List (Constraint n)) (t : ℝ) (ht : (n:ℝ)*Real.log 2 < t) :
    readWord (run (cs.map rowOf) (blank n)).1 = true ↔ palavra (custoCNF (cs.flatMap cnfOf)) t := …
```

**def** `IALD.RotulosAfins.equalityLinks`

```lean
def equalityLinks (n : Nat) : List (Constraint (n+n)) :=
  (List.finRange n).map (fun i => .link (i.castAdd n) (Fin.natAdd n i) false)
```

**theorem** `IALD.RotulosAfins.equality_solutions` (proof elided · prova elidida)

```lean
theorem equality_solutions (n : Nat) (u v : Assignment n) :
    fits (run ((equalityLinks n).map rowOf) (blank (n+n))).1 (Fin.append u v) = true ↔
      passes (IALD.CorrelacoesDistintas.equalCNF n) (Fin.append u v) = true := …
```

**theorem** `IALD.RotulosAfins.join_pair` (proof elided · prova elidida)

> O resultado dos dois ramos sobre uma MESMA cauda é codificável nos dois
>     sinais da órbita. O pivô torna a leitura existencial exatamente o rótulo inferior.

```lean
theorem join_pair {n} (p : Option (Row n)) (l : Label n) (x : Assignment n) :
    (fits (.slot p l) (Fin.cases false x) || fits (.slot p l) (Fin.cases true x)) =
      fits l x := …
```

**theorem** `IALD.RotulosAfins.psibit_on_label` (proof elided · prova elidida)

```lean
theorem psibit_on_label {n} (s : Label (n+1)) (x : Assignment n) :
    ∃ θ : ℝ, (TGLExt.Psibit.codeAmp θ).word =
      bitSign (fits s (Fin.cases false x)) ∧ (TGLExt.Psibit.codeAmp θ).verb =
      bitSign (fits s (Fin.cases true x)) := …
```

**def** `IALD.RotulosAfins.triple`

```lean
def triple {n} (x y z : Assignment n) : Assignment n :=
  fun i => Bool.xor (Bool.xor (x i) (y i)) (z i)
```

**theorem** `IALD.RotulosAfins.triple_value` (proof elided · prova elidida)

```lean
theorem triple_value {n} (r : Row n) (x y z : Assignment n) :
    value r (triple x y z) = Bool.xor (Bool.xor (value r x) (value r y)) (value r z) := …
```

**theorem** `IALD.RotulosAfins.label_closed` (proof elided · prova elidida)

```lean
theorem label_closed {n} (s : Label n) (x y z : Assignment n)
    (hx : fits s x = true) (hy : fits s y = true) (hz : fits s z = true) :
    fits s (triple x y z) = true := …
```

**def** `IALD.RotulosAfins.two`

```lean
def two (a b : Bool) : Assignment 2 := Fin.cases a (fun _ => b)
```

**theorem** `IALD.RotulosAfins.ordinary_or_not_single_label` (proof elided · prova elidida)

> Esta parede diz respeito a rótulos AFINS singulares. Uma única cláusula
>     comum X₀∨X₁ já exige sair dessa classe se se quer conservar todo o suporte.

```lean
theorem ordinary_or_not_single_label :
    ¬ ∃ s : Label 2, ∀ x, fits s x = (x 0 || x 1) := …
```

**def** `IALD.RotulosAfins.scanWord`

> Leitura do bit final em uma passagem pelo rótulo serializado. A cauda
>     do pivô é atravessada (e cobrada) mesmo quando não é usada na resposta.

```lean
def scanWord : {n : Nat} → Label n → Bool × Nat
  | _, .done d => (!d,1)
  | k+1,.slot p l =>
    let z := scanWord l
    (z.1,1+(p.elim 0 (fun _ => k+1))+z.2)
```

**theorem** `IALD.RotulosAfins.scan_spec` (proof elided · prova elidida)

```lean
theorem scan_spec {n} (s : Label n) : scanWord s = (readWord s,footprint s) := …
```

**def** `IALD.RotulosAfins.decideRows`

```lean
def decideRows {n} (eqns : List (Row n)) : Bool × Nat :=
  let out := run eqns (blank n)
  let ans := scanWord out.1
  (ans.1, (n+1)+out.2+ans.2)
```

**theorem** `IALD.RotulosAfins.polynomial_affine` (proof elided · prova elidida)

```lean
theorem polynomial_affine {n} (eqns : List (Row n)) :
    ((decideRows eqns).1 = true ↔ ∃ x, eqns.all (fun r => !(value r x)) = true) ∧
    (decideRows eqns).2 ≤ (4*eqns.length+2)*(n+1)^2 := …
```

**theorem** `IALD.RotulosAfins.conflicting_tests` (proof elided · prova elidida)

> Depois de ligar x=y, duas continuações de pinos dão SIM e NÃO.

```lean
theorem conflicting_tests :
    (decideRows ([Constraint.link (0 : Fin 2) 1 false,.pin 0 false,.pin 1 false].map rowOf)).1 = true ∧
    (decideRows ([Constraint.link (0 : Fin 2) 1 false,.pin 0 false,.pin 1 true].map rowOf)).1 = false := …
```

### `TGLExt.RotulosCompartilhados` · v412 · 44 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RotulosCompartilhados.lean)

> A finite branching program over the labels of a CNF. One success
> continuation per clause. Relative addresses survive appending blocks.
> Instruction count, tape encoding and witness search are separate measures.

**abbrev** `IALD.RotulosCompartilhados.Assignment`

```lean
abbrev Assignment (n : Nat) := Fin n → Bool
```

**inductive** `IALD.RotulosCompartilhados.Op`

```lean
inductive Op (n : Nat) where
  | reject
  | test (lit : Literal n) (skip : Nat)
```

**def** `IALD.RotulosCompartilhados.block`

```lean
def block {n : Nat} : Clausula n → List (Op n)
  | [] => [.reject]
  | l :: c => .test l (c.length+1) :: block c
```

**def** `IALD.RotulosCompartilhados.emit`

```lean
def emit {n : Nat} (p : CNF n) := p.flatMap block
```

**theorem** `IALD.RotulosCompartilhados.block_length` (proof elided · prova elidida)

```lean
theorem block_length {n} (c : Clausula n) : (block c).length = c.length+1 := …
```

**theorem** `IALD.RotulosCompartilhados.append_clause` (proof elided · prova elidida)

> Existing relative targets still point to the same suffix when a new block
> is appended; no branch, address repair or copy of the instruction graph in the representation.

```lean
theorem append_clause {n} (p : CNF n) (c : Clausula n) :
    emit (p ++ [c]) = emit p ++ block c := …
```

**def** `IALD.RotulosCompartilhados.run`

> One transition per tested instruction. The empty suffix accepts.

```lean
def run {n : Nat} (p : List (Op n)) (x : Assignment n) : Bool × Nat :=
  match p with
  | [] => (true,1)
  | .reject :: _ => (false,1)
  | .test l k :: tail =>
    let q := if l.vale x then tail.drop k else tail
    let out := run q x
    (out.1,out.2+1)
```

**theorem** `IALD.RotulosCompartilhados.run_cost` (proof elided · prova elidida)

> Includes one possible final read of the end of the code. Counts dispatches,
> not random-access label lookups or movements of a one-tape simulator.

```lean
theorem run_cost {n} (p : List (Op n)) (x : Assignment n) : (run p x).2 ≤ p.length+1 := …
```

**theorem** `IALD.RotulosCompartilhados.shared_continuation` (proof elided · prova elidida)

```lean
theorem shared_continuation {n} (c : Clausula n) (rest : List (Op n)) (x : Assignment n) :
    (run (block c ++ rest) x).1 = (satisfeita c x && (run rest x).1) := …
```

**theorem** `IALD.RotulosCompartilhados.witness_reading` (proof elided · prova elidida)

```lean
theorem witness_reading {n} (p : CNF n) (x : Assignment n) :
    (run (emit p) x).1 = passes p x := …
```

**def** `IALD.RotulosCompartilhados.readPair`

> Two environments point into a single labeled body. The selected variable is
> overridden consistently at every occurrence; all other coordinates are shared.

```lean
def readPair {n} (body : List (Op n)) (i : Fin n) (x : Assignment n) : Bool × Bool :=
  ((run body (Function.update x i false)).1,(run body (Function.update x i true)).1)
```

**theorem** `IALD.RotulosCompartilhados.cofactor_pair` (proof elided · prova elidida)

```lean
theorem cofactor_pair {n} (p : CNF n) (i : Fin n) (x : Assignment n) :
    readPair (emit p) i x =
      (passes p (Function.update x i false),passes p (Function.update x i true)) := …
```

**theorem** `IALD.RotulosCompartilhados.psibit_branches` (proof elided · prova elidida)

> A single orbit point labels the two cofactors under one fixed environment.
> Each cofactor is read by executing exactly the same compiled program.

```lean
theorem psibit_branches {n} (p : CNF n) (i : Fin n) (x : Assignment n) :
    ∃ θ : ℝ, (codeAmp θ).word = bitSign (readPair (emit p) i x).1 ∧
      (codeAmp θ).verb = bitSign (readPair (emit p) i x).2 ∧
      decodeAmp (codeAmp θ) = v θ := …
```

**inductive** `IALD.RotulosCompartilhados.Mark`

> Fixed finite tape alphabet. Variable indices are binary in source and target.
> The sign ends the label. Only forward jumps use a unary offset.

```lean
inductive Mark | digit (b : Bool) | tick | sign (b : Bool) | stop | jumpEnd
```

**def** `IALD.RotulosCompartilhados.sourceLit`

```lean
def sourceLit {n} (l : Literal n) : List Mark :=
  l.var.val.bits.map Mark.digit ++ [.sign l.pos]
```

**theorem** `IALD.RotulosCompartilhados.label_binary_roundtrip` (proof elided · prova elidida)

```lean
theorem label_binary_roundtrip (i : Nat) : i.bits.foldr Nat.bit 0 = i := …
```

**def** `IALD.RotulosCompartilhados.sourceBlock`

```lean
def sourceBlock {n} (c : Clausula n) := c.flatMap sourceLit ++ [.stop]
```

**def** `IALD.RotulosCompartilhados.source`

```lean
def source {n} (p : CNF n) := p.flatMap sourceBlock
```

**def** `IALD.RotulosCompartilhados.serialize`

```lean
def serialize {n} : Op n → List Mark
  | .reject => [.stop]
  | .test l k => sourceLit l ++ List.replicate k .tick ++ [.jumpEnd]
```

**def** `IALD.RotulosCompartilhados.slack`

```lean
def slack {n} : Op n → Nat
  | .reject => 0
  | .test _ k => k+1
```

**def** `IALD.RotulosCompartilhados.extra`

```lean
def extra {n} (ops : List (Op n)) := (ops.map slack).sum
```

**theorem** `IALD.RotulosCompartilhados.serialized_block` (proof elided · prova elidida)

```lean
theorem serialized_block {n} (c : Clausula n) :
    ((block c).flatMap serialize).length = (sourceBlock c).length + extra (block c) := …
```

**theorem** `IALD.RotulosCompartilhados.extra_append` (proof elided · prova elidida)

```lean
private theorem extra_append {n} (a b : List (Op n)) : extra (a++b) = extra a + extra b := …
```

**theorem** `IALD.RotulosCompartilhados.serialized_size` (proof elided · prova elidida)

```lean
theorem serialized_size {n} (p : CNF n) :
    ((emit p).flatMap serialize).length = (source p).length + extra (emit p) := …
```

**theorem** `IALD.RotulosCompartilhados.op_slack_bound` (proof elided · prova elidida)

```lean
private theorem op_slack_bound {n} (c : Clausula n) (op : Op n) (hm : op ∈ block c) :
    slack op ≤ (block c).length+1 := …
```

**theorem** `IALD.RotulosCompartilhados.extra_le` (proof elided · prova elidida)

```lean
private theorem extra_le {n} (ops : List (Op n)) (m : Nat)
    (hm : ∀ op ∈ ops, slack op ≤ m) : extra ops ≤ ops.length * m := …
```

**theorem** `IALD.RotulosCompartilhados.body_length_le` (proof elided · prova elidida)

```lean
private theorem body_length_le {n} (c : Clausula n) :
    (block c).length ≤ (sourceBlock c).length := …
```

**theorem** `IALD.RotulosCompartilhados.total_length_le` (proof elided · prova elidida)

```lean
private theorem total_length_le {n} (p : CNF n) : (emit p).length ≤ (source p).length := …
```

**theorem** `IALD.RotulosCompartilhados.total_slack_bound` (proof elided · prova elidida)

```lean
private theorem total_slack_bound {n} (p : CNF n) (op : Op n) (h : op ∈ emit p) :
    slack op ≤ (emit p).length+1 := …
```

**theorem** `IALD.RotulosCompartilhados.polynomial_body` (proof elided · prova elidida)

```lean
theorem polynomial_body {n} (p : CNF n) :
    ((emit p).flatMap serialize).length ≤ (source p).length * ((source p).length + 2) := …
```

**def** `IALD.RotulosCompartilhados.scanCharge`

> Charge the compiler one per generated instruction, one per tail-list cell
> inspected for a jump length, and one per terminal inspection of such a length.

```lean
def scanCharge {n} : Clausula n → Nat
  | [] => 1
  | _ :: c => (c.length+2) + scanCharge c
```

**def** `IALD.RotulosCompartilhados.compileCharge`

> FlatMap additionally traverses each generated block to join it to the tail.

```lean
def compileCharge {n} (p : CNF n) :=
  (p.map (fun c => scanCharge c + (block c).length)).sum
```

**theorem** `IALD.RotulosCompartilhados.scan_formula` (proof elided · prova elidida)

```lean
private theorem scan_formula {n} (c : Clausula n) :
    scanCharge c = extra (block c)+1 := …
```

**theorem** `IALD.RotulosCompartilhados.compile_charge_formula` (proof elided · prova elidida)

```lean
theorem compile_charge_formula {n} (p : CNF n) :
    compileCharge p = extra (emit p) + p.length + (emit p).length := …
```

**theorem** `IALD.RotulosCompartilhados.block_count_le` (proof elided · prova elidida)

```lean
private theorem block_count_le {n} (p : CNF n) : p.length ≤ (emit p).length := …
```

**theorem** `IALD.RotulosCompartilhados.polynomial_compile_charge` (proof elided · prova elidida)

```lean
theorem polynomial_compile_charge {n} (p : CNF n) :
    compileCharge p ≤ (source p).length * ((source p).length+3) := …
```

**def** `IALD.RotulosCompartilhados.search`

```lean
def search : (n : Nat) → ((Fin n → Bool) → Bool) → Bool
  | 0, f => f Fin.elim0
  | n+1, f => search n (fun x => f (Fin.cases false x)) ||
               search n (fun x => f (Fin.cases true x))
```

**theorem** `IALD.RotulosCompartilhados.search_spec` (proof elided · prova elidida)

```lean
theorem search_spec (n : Nat) (f : (Fin n → Bool) → Bool) :
    search n f = true ↔ ∃ x, f x = true := …
```

**def** `IALD.RotulosCompartilhados.word`

```lean
def word {n} (body : List (Op n)) := search n (fun x => (run body x).1)
```

**def** `IALD.RotulosCompartilhados.probes`

> Explicit short-circuit traversal. The counter records complete assignments
> passed to the verifier, which is different from its code length.

```lean
def probes : (n : Nat) → ((Fin n → Bool) → Bool) → Bool × Nat
  | 0, f => (f Fin.elim0,1)
  | n+1, f =>
    let left := probes n (fun x => f (Fin.cases false x))
    if left.1 then left else
      let right := probes n (fun x => f (Fin.cases true x))
      (right.1, left.2 + right.2)
```

**theorem** `IALD.RotulosCompartilhados.probes_answer` (proof elided · prova elidida)

```lean
theorem probes_answer (n : Nat) (f : (Fin n → Bool) → Bool) :
    (probes n f).1 = search n f := …
```

**theorem** `IALD.RotulosCompartilhados.probes_empty` (proof elided · prova elidida)

```lean
theorem probes_empty (n : Nat) (f : (Fin n → Bool) → Bool) (h : ∀ x, f x = false) :
    probes n f = (false, 2^n) := …
```

**theorem** `IALD.RotulosCompartilhados.unsat_probes` (proof elided · prova elidida)

```lean
theorem unsat_probes {n} (p : CNF n) (hp : ¬ SAT p) :
    probes n (fun x => (run (emit p) x).1) = (false, 2^n) := …
```

**theorem** `IALD.RotulosCompartilhados.word_spec` (proof elided · prova elidida)

```lean
theorem word_spec {n} (p : CNF n) : word (emit p) = palavraDaFormula p := …
```

### `TGLExt.SegundaLeitura` · v412 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SegundaLeitura.lean)

> One physical work tape. The signs and the unit-clause obligations observed
> on the original input fix a common assignment away from the pivot.

**structure** `Codex.SecondRead.Bits`

```lean
structure Bits where
  passed : Bool × Bool
  clause : Bool × Bool
  deriving DecidableEq, Repr
```

**def** `Codex.SecondRead.beginBits`

```lean
def beginBits : Bits := ⟨(true,true),(false,false)⟩
```

**def** `Codex.SecondRead.choose`

```lean
def choose (zero b : Bool) (cell : Cell) := if zero then b else pick cell
```

**def** `Codex.SecondRead.readSign`

```lean
def readSign (zero pos : Bool) (cell : Cell) (bits : Bits) : Bits :=
  ⟨bits.passed,
   (bits.clause.1 || (choose zero false cell == pos),
    bits.clause.2 || (choose zero true cell == pos))⟩
```

**def** `Codex.SecondRead.endClause`

```lean
def endClause (bits : Bits) : Bits :=
  ⟨(bits.passed.1 && bits.clause.1,bits.passed.2 && bits.clause.2),(false,false)⟩
```

**def** `Codex.SecondRead.evalOp`

```lean
def evalOp : Op Bits :=
  ⟨fun zero pos _ cell bits => (cell,readSign zero pos cell bits),endClause⟩
```

**def** `Codex.SecondRead.bankValue`

```lean
def bankValue {n : Nat} (bank : Bank) (b : Bool) (i : Fin n) : Bool :=
  choose (i.val == 0) b (bank i.val)
```

**theorem** `Codex.SecondRead.literalState` (proof elided · prova elidida)

```lean
private theorem literalState {n : Nat} (l : Literal n) (u : Bool) (st : St Bits) :
    applyLit evalOp l u st =
    ⟨st.bank,readSign (l.var.val == 0) l.pos (st.bank l.var.val) st.control,false,0⟩ := …
```

**theorem** `Codex.SecondRead.literalList` (proof elided · prova elidida)

```lean
private theorem literalList {n : Nat} (ls : Clausula n) (st : St Bits) :
    (lits evalOp ls st).bank = st.bank ∧
    (lits evalOp ls st).control = ⟨st.control.passed,
      (st.control.clause.1 || satisfeita ls (bankValue st.bank false),
       st.control.clause.2 || satisfeita ls (bankValue st.bank true))⟩ := …
```

**theorem** `Codex.SecondRead.evalClauses` (proof elided · prova elidida)

```lean
private theorem evalClauses {n : Nat} (p : CNF n) (st : St Bits)
    (fresh : st.control.clause = (false,false)) :
    (clauses evalOp p st).control.passed =
      (st.control.passed.1 && passes p (bankValue st.bank false),
       st.control.passed.2 && passes p (bankValue st.bank true)) := …
```

**def** `Codex.SecondRead.firstSweep`

```lean
def firstSweep (w : List Letter) := scan profileOp w (start emptyBank ())
```

**def** `Codex.SecondRead.resume`

> The two components of home are the final position and its charged distance.
> The input head returns on the original, immutable tape.

```lean
def resume (st : St Unit) : St Bits :=
  ⟨st.bank,beginBits,true,(home st.head).1⟩
```

**def** `Codex.SecondRead.read`

```lean
def read (w : List Letter) := (scan evalOp (returned w).1 (resume (firstSweep w))).control.passed
```

**def** `Codex.SecondRead.movements`

```lean
def movements (w : List Letter) :=
  travel profileOp w (start emptyBank ()) + (home (firstSweep w).head).2 +
    (returned w).2 + travel evalOp (returned w).1 (resume (firstSweep w))
```

**theorem** `Codex.SecondRead.cost_with_position` (proof elided · prova elidida)

```lean
theorem cost_with_position {Q : Type} (o : Op Q) (w : List Letter) (st : St Q) :
    travel o w st + (scan o w st).head ≤ 3*w.length+st.head := …
```

**theorem** `Codex.SecondRead.seven_movements_per_letter` (proof elided · prova elidida)

```lean
theorem seven_movements_per_letter (w : List Letter) : movements w ≤ 7*w.length := …
```

**theorem** `Codex.SecondRead.values_from_tape` (proof elided · prova elidida)

```lean
theorem values_from_tape {n : Nat} (p : CNF (n+1)) :
    read (original p) = (passes p (value p false), passes p (value p true)) := …
```

**def** `Codex.SecondRead.lane`

```lean
def lane (bits : Bool × Bool) (b : Bool) : Bool := if b then bits.2 else bits.1
```

**theorem** `Codex.SecondRead.lane_is_witness` (proof elided · prova elidida)

```lean
theorem lane_is_witness {n : Nat} (p : CNF (n+1)) (b : Bool) :
    lane (read (original p)) b = passes p (value p b) := …
```

**theorem** `Codex.SecondRead.positive_is_sound` (proof elided · prova elidida)

```lean
theorem positive_is_sound {n : Nat} (p : CNF (n+1)) (b : Bool)
    (h : lane (read (original p)) b = true) : present p b := …
```

**theorem** `Codex.SecondRead.branches_exact` (proof elided · prova elidida)

```lean
theorem branches_exact {n : Nat} {p : CNF (n+1)} (h : covered p) (b : Bool) :
    lane (read (original p)) b = true ↔ present p b := …
```

**theorem** `Codex.SecondRead.word_exact` (proof elided · prova elidida)

```lean
theorem word_exact {n : Nat} {p : CNF (n+1)} (h : covered p) :
    ((read (original p)).1 || (read (original p)).2) = palavraDaFormula p := …
```

**theorem** `Codex.SecondRead.word_positive` (proof elided · prova elidida)

> A positive output on an arbitrary formula witnesses the Word.

```lean
theorem word_positive {n : Nat} (p : CNF (n+1))
    (hit : ((read (original p)).1 || (read (original p)).2) = true) :
    palavraDaFormula p = true := …
```

**theorem** `Codex.SecondRead.certified` (proof elided · prova elidida)

```lean
theorem certified {n : Nat} {p : CNF (n+1)} (h : covered p) :
    (∀ b : Bool, lane (read (original p)) b = true ↔ present p b) ∧
    (((read (original p)).1 || (read (original p)).2) = palavraDaFormula p) ∧
    movements (original p) ≤ 7 * (original p).length := …
```

**def** `Codex.SecondRead.crossed`

```lean
def crossed : CNF 3 :=
  [[⟨1,true⟩,⟨2,true⟩],[⟨1,false⟩,⟨2,false⟩]]
```

**theorem** `Codex.SecondRead.opposite_values_missing` (proof elided · prova elidida)

```lean
theorem opposite_values_missing :
    read (original crossed) = (false,false) ∧ (∀ b : Bool, present crossed b) := …
```

### `TGLExt.SeletorCompartilhado` · v412 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SeletorCompartilhado.lean)

> A second general route: keep one shared selector in the syntax. Join size is
> additive, and reading is faithful on each branch. Projection still quantifies a bit.

**def** `IALD.SeletorCompartilhado.guardClause`

```lean
def guardClause {n} (disable : Bool) (c : Clausula n) : Clausula (n+1) :=
  ⟨0,disable⟩ :: c.map (fun l => ⟨l.var.succ,l.pos⟩)
```

**def** `IALD.SeletorCompartilhado.join`

```lean
def join {n} (left right : CNF n) : CNF (n+1) :=
  left.map (guardClause true) ++ right.map (guardClause false)
```

**theorem** `IALD.SeletorCompartilhado.clause_read` (proof elided · prova elidida)

```lean
theorem clause_read {n} (off b : Bool) (c : Clausula n) (z : Fin n → Bool) :
    satisfeita (guardClause off c) (Fin.cases b z) = ((b == off) || satisfeita c z) := …
```

**theorem** `IALD.SeletorCompartilhado.branch_read` (proof elided · prova elidida)

```lean
theorem branch_read {n} (left right : CNF n) (b : Bool) (z : Fin n → Bool) :
    passes (join left right) (Fin.cases b z) = (if b then passes right z else passes left z) := …
```

**theorem** `IALD.SeletorCompartilhado.single_letter` (proof elided · prova elidida)

```lean
theorem single_letter {n} (a b : CNF n) (z : Fin n → Bool) :
    encode (passes (join a b) (Fin.cases false z)) (passes (join a b) (Fin.cases true z)) =
      encode (passes a z) (passes b z) := …
```

**theorem** `IALD.SeletorCompartilhado.projection_exact` (proof elided · prova elidida)

```lean
theorem projection_exact {n} (a b : CNF n) (z : Fin n → Bool) :
    (∃ s : Bool, passes (join a b) (Fin.cases s z) = true) ↔
    accepts (encode (passes a z) (passes b z)) = true := …
```

**def** `IALD.SeletorCompartilhado.literals`

```lean
def literals {n} (f : CNF n) := (f.map List.length).sum
```

**theorem** `IALD.SeletorCompartilhado.guarded_size` (proof elided · prova elidida)

```lean
private theorem guarded_size {n} (f : CNF n) (b : Bool) :
    literals (f.map (guardClause b)) = literals f + f.length := …
```

**theorem** `IALD.SeletorCompartilhado.additive_size` (proof elided · prova elidida)

```lean
theorem additive_size {n} (a b : CNF n) :
    (join a b).length = a.length + b.length ∧
    literals (join a b) = literals a + literals b + a.length + b.length := …
```

**theorem** `IALD.SeletorCompartilhado.reconstruct_relation` (proof elided · prova elidida)

> If the pair came from splitting an input, the guarded join realizes the
> original relation, including the bit split off, for the same common z.

```lean
theorem reconstruct_relation {n} (f : CNF (n+1)) (b : Bool) (z : Fin n → Bool) :
    passes (join (summarize f).1 (summarize f).2) (Fin.cases b z) =
      passes f (Fin.cases b z) := …
```

**theorem** `IALD.SeletorCompartilhado.shared_choice_can_depend_on_context` (proof elided · prova elidida)

> The same successful choice of selector need not work for every outside assignment.

```lean
theorem shared_choice_can_depend_on_context :
    let a : CNF 1 := …
```

### `TGLExt.SpinorToSolder` · v412 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SpinorToSolder.lean)

**abbrev** `SpinorToSolder.Four`

```lean
abbrev Four := Fin 4 → ℝ
```

**def** `SpinorToSolder.embed`

> The exact Hermitian embedding used here, in (t,x,y,z) order.

```lean
def embed (v : Four) : M2 := herm4 (v 0) (v 1) (v 2) (v 3)
```

**theorem** `SpinorToSolder.embed_eq_existing` (proof elided · prova elidida)

```lean
theorem embed_eq_existing (v : Four) :
    embed v = ChatgptAudit.Cone039.hermitianMatrix (v 0) (v 1) (v 2) (v 3) := …
```

**theorem** `SpinorToSolder.coordinates_embed` (proof elided · prova elidida)

```lean
theorem coordinates_embed (v : Four) :
    ChatgptAudit.Cone039.matrixCoordinates (embed v) = v := …
```

**theorem** `SpinorToSolder.embed_injective` (proof elided · prova elidida)

```lean
theorem embed_injective : Function.Injective embed := …
```

**theorem** `SpinorToSolder.determinant_eq_solder_form` (proof elided · prova elidida)

> The determinant and the v63 quadratic form agree on every vector.

```lean
theorem determinant_eq_solder_form (v : Four) :
    (embed v).det = (ChatgptAudit.tensorQuad eta4 v : ℂ) := …
```

**def** `SpinorToSolder.tangent`

> Tangent to the left-right congruence, with the ordinary (unnormalized) Hermitian matrix.

```lean
def tangent (A X : M2) : M2 := A * X + X * Aᴴ
```

**theorem** `SpinorToSolder.tangent_bracket` (proof elided · prova elidida)

> Commutators of two infinitesimal actions are the action of the matrix commutator.

```lean
theorem tangent_bracket (A B X : M2) :
    tangent A (tangent B X) - tangent B (tangent A X) = tangent (A * B - B * A) X := …
```

**theorem** `SpinorToSolder.congruence_expansion` (proof elided · prova elidida)

> Exact identity for the straight path through the identity with velocity A.

```lean
theorem congruence_expansion (s : ℝ) (A X : M2) :
    ((1 : M2) + s • A) * X * ((1 : M2) + s • A)ᴴ =
      X + s • tangent A X + (s*s) • (A * X * Aᴴ) := …
```

**theorem** `SpinorToSolder.congruence_derivative` (proof elided · prova elidida)

> A genuine real derivative, stated entrywise to avoid choosing a matrix norm.

```lean
theorem congruence_derivative (A X : M2) (i j : Fin 2) :
    HasDerivAt (fun s : ℝ => (((1 : M2) + s • A) * X * ((1 : M2) + s • A)ᴴ) i j)
      (tangent A X i j) 0 := …
```

**def** `SpinorToSolder.spinAxis`

> Order shared by the two bases: three boosts followed by three rotations.

```lean
def spinAxis : Fin 6 → M2 := ![Kx, Ky, Kz, Jx, Jy, Jz]
```

**def** `SpinorToSolder.solderAxis`

```lean
def solderAxis : Fin 6 → Matrix (Fin 4) (Fin 4) ℝ := ![K1, K2, K3, J1, J2, J3]
```

**theorem** `SpinorToSolder.six_axes` (proof elided · prova elidida)

> Each column calculation uses the Pauli and the actual v63 matrices, in the same order.

```lean
theorem six_axes (a : Fin 6) (v : Four) :
    tangent (spinAxis a) (embed v) = embed (solderAxis a *ᵥ v) := …
```

**def** `SpinorToSolder.spin`

```lean
def spin (c : Fin 6 → ℝ) : M2 :=
  c 0 • Kx + c 1 • Ky + c 2 • Kz + c 3 • Jx + c 4 • Jy + c 5 • Jz
```

**theorem** `SpinorToSolder.embed_add` (proof elided · prova elidida)

```lean
private theorem embed_add (u v : Four) : embed (u + v) = embed u + embed v := …
```

**theorem** `SpinorToSolder.embed_smul` (proof elided · prova elidida)

```lean
private theorem embed_smul (r : ℝ) (v : Four) : embed (r • v) = r • embed v := …
```

**theorem** `SpinorToSolder.tangent_add` (proof elided · prova elidida)

```lean
private theorem tangent_add (A B X : M2) :
    tangent (A+B) X = tangent A X + tangent B X := …
```

**theorem** `SpinorToSolder.tangent_smul` (proof elided · prova elidida)

```lean
private theorem tangent_smul (r : ℝ) (A X : M2) :
    tangent (r • A) X = r • tangent A X := …
```

**theorem** `SpinorToSolder.all_generators` (proof elided · prova elidida)

> Intertwining for arbitrary real linear combinations and arbitrary Hermitian coordinates.

```lean
theorem all_generators (c : Fin 6 → ℝ) (v : Four) :
    tangent (spin c) (embed v) = embed (lorentzRep c *ᵥ v) := …
```

**theorem** `SpinorToSolder.coordinates_tangent` (proof elided · prova elidida)

```lean
theorem coordinates_tangent (c : Fin 6 → ℝ) (v : Four) :
    ChatgptAudit.Cone039.matrixCoordinates (tangent (spin c) (embed v)) = lorentzRep c *ᵥ v := …
```

**theorem** `SpinorToSolder.coefficients_unique` (proof elided · prova elidida)

> The six coefficients can be recovered from the action on all Hermitian inputs.

```lean
theorem coefficients_unique {c d : Fin 6 → ℝ}
    (h : ∀ v : Four, tangent (spin c) (embed v) = tangent (spin d) (embed v)) : c = d := …
```

**theorem** `SpinorToSolder.spin_injective` (proof elided · prova elidida)

```lean
theorem spin_injective : Function.Injective spin := …
```

### `TGLExt.T1CompostoFinito` · v412 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/T1CompostoFinito.lean)

> # A T1 na face finita, num arquivo só: o fixo da média é o comutante da matriz das frequências, e é gerado por ela se e somente se as frequências são distintas (com níveis ≥ 0: o mesmo para a matriz dos níveis)
>
> ## O que o kernel já tem, e o que o arquivo acrescenta
>
> O kernel selado JÁ TEM a T1 na face finita, com outros nomes. `Ergodicity`: o estado `rhoD`, o fluxo dele, o semigrupo
> `dephase` (unidade, lei de semigrupo, limite da matriz inteira com taxas positivas) e o setor fixo do fluxo igual à
> diagonal quando nenhum peso se repete (`sigma_fixed_iff_diag`). `EquivariantSection`: a seção `specExpect` (unital,
> idempotente, cai no comutante) e o setor fixo do fluxo igual à seção, mesmo com pesos repetidos, para todos os tempos
> (`sigma_fixed_iff_specExpect`). `TheSingularExpectation`: o setor fixo do dephasing é a diagonal (todos os tempos,
> taxas positivas). `ErgodicMeanSection` e `AperiodicPhaseAverage`: as médias de Birkhoff e de Cesàro do fluxo tendem à
> seção, com blocos repetidos. `CondExpect`: `diagExpect` bimodular, positiva, preserva o traço.
>
> O esqueleto do composto (fixo da média = comutante; projeção por blocos; idempotência; limite) está em `T1_R2.lean`
> (entrega K05, arquivada, fora do kernel), nos níveis, com `k ≥ 0` e com o fluxo posto por definição. `T1GaussianSpectrum` e `T1SemigroupProjection` provam
> ingredientes; o composto num só termo é `fixo_sse_polinomio`, no módulo irmão.
>
> Este arquivo escreve o composto sobre `T1GaussianSpectrum`, com definições próprias. O módulo irmão `T1PontesAoKernel`
> liga cada definição daqui ao objeto do kernel, na saída e na entrada. NÃO são treze teoremas novos. Dos treze:
> quatro peças novas, três instâncias do kernel e seis lemas de apoio (`mult_add`, `mult_eq_one_iff`,
> `fixo_sse_entradas`, `comuta_sse_entradas`, `freq_injetiva_sse`, `esperanca_fixa_o_comutante`).
>
> Novo EM RELAÇÃO AO KERNEL (as peças (b) e (d) têm em `T1_R2.lean` os termos `fixed_gaussianFlow_iff` e
> `tendsto_gaussianFlow`, com o fluxo posto por definição; aqui saem da integral; (a) e o critério de (c) são termos de
> `T1GaussianSpectrum`):
>
> (a) a ligação da integral gaussiana ao dephasing: `media_entrada`. O kernel tinha a média de Cesàro do fluxo da torre e
>     a gaussiana escalar; a taxa do `dephase` era posta, não calculada;
> (b) o fixo de UMA só média de variância não nula é o comutante, mesmo com frequências repetidas:
>     `fixo_da_media_sse_comuta`. O kernel pedia todos os tempos e, no dephasing, taxas positivas;
> (c) o critério do polinômio aplicado ao fixo: `o_fixo_e_gerado_sse_espectro_simples`. O kernel tinha a diagonal
>     maximal abeliana e o controle de pesos iguais em `Fin 2`;
> (d) o limite com frequências repetidas: `a_media_tende_a_esperanca`. O kernel tinha o limite do dephasing sem
>     repetição e os de Birkhoff e Cesàro com repetição.
>
> São instâncias de teoremas do kernel (provado em `T1PontesAoKernel`): `media_compoe` (de `dephase_add`),
> `esperanca_idempotente` (de `specExpect_idem`), `esperanca_cai_no_comutante` (de …

**def** `TGLExt.T1CompostoFinito.freq`

> A frequência do nível `i`: `√(k i)`.

```lean
def freq (k : n → ℝ) (i : n) : ℂ := ((Real.sqrt (k i) : ℝ) : ℂ)
```

**def** `TGLExt.T1CompostoFinito.mult`

> O multiplicador da entrada `(i, j)` na média de variância `v`.

```lean
def mult (k : n → ℝ) (v : ℝ≥0) (i j : n) : ℝ :=
  Real.exp (-(v : ℝ) * (Real.sqrt (k i) - Real.sqrt (k j)) ^ 2 / 2)
```

**def** `TGLExt.T1CompostoFinito.mediaGaussiana`

> A média gaussiana das conjugações pelas fases do gerador (entrada a entrada).

```lean
def mediaGaussiana (k : n → ℝ) (v : ℝ≥0) (x : Matrix n n ℂ) : Matrix n n ℂ :=
  Matrix.of fun i j =>
    ∫ s : ℝ, (phaseMatrix k s * x * (phaseMatrix k s).conjTranspose) i j ∂gaussianReal 0 v
```

**def** `TGLExt.T1CompostoFinito.esperanca`

> A projeção sobre o comutante da matriz das frequências: guarda as entradas de frequências iguais e apaga as
> outras. É a `TGLExt.specExpect` do kernel nas frequências (`esperanca_e_specExpect`, no módulo `T1PontesAoKernel`).

```lean
def esperanca (k : n → ℝ) (x : Matrix n n ℂ) : Matrix n n ℂ :=
  Matrix.of fun i j => if Real.sqrt (k i) = Real.sqrt (k j) then x i j else 0
```

**theorem** `TGLExt.T1CompostoFinito.media_entrada` (proof elided · prova elidida)

```lean
theorem media_entrada (k : n → ℝ) (v : ℝ≥0) (x : Matrix n n ℂ) (i j : n) :
    mediaGaussiana k v x i j = ((mult k v i j : ℝ) : ℂ) * x i j := …
```

**theorem** `TGLExt.T1CompostoFinito.mult_add` (proof elided · prova elidida)

```lean
theorem mult_add (k : n → ℝ) (v w : ℝ≥0) (i j : n) :
    mult k v i j * mult k w i j = mult k (v + w) i j := …
```

**theorem** `TGLExt.T1CompostoFinito.media_compoe` (proof elided · prova elidida)

> A média compõe somando variâncias.

```lean
theorem media_compoe (k : n → ℝ) (v w : ℝ≥0) (x : Matrix n n ℂ) :
    mediaGaussiana k v (mediaGaussiana k w x) = mediaGaussiana k (v + w) x := …
```

**theorem** `TGLExt.T1CompostoFinito.mult_eq_one_iff` (proof elided · prova elidida)

```lean
theorem mult_eq_one_iff (k : n → ℝ) {v : ℝ≥0} (hv : v ≠ 0) (i j : n) :
    mult k v i j = 1 ↔ Real.sqrt (k i) = Real.sqrt (k j) := …
```

**theorem** `TGLExt.T1CompostoFinito.fixo_sse_entradas` (proof elided · prova elidida)

```lean
theorem fixo_sse_entradas (k : n → ℝ) {v : ℝ≥0} (hv : v ≠ 0) (x : Matrix n n ℂ) :
    mediaGaussiana k v x = x ↔ ∀ i j, Real.sqrt (k i) ≠ Real.sqrt (k j) → x i j = 0 := …
```

**theorem** `TGLExt.T1CompostoFinito.comuta_sse_entradas` (proof elided · prova elidida)

```lean
theorem comuta_sse_entradas (k : n → ℝ) (x : Matrix n n ℂ) :
    Commute (Matrix.diagonal (freq k)) x ↔
      ∀ i j, Real.sqrt (k i) ≠ Real.sqrt (k j) → x i j = 0 := …
```

**theorem** `TGLExt.T1CompostoFinito.fixo_da_media_sse_comuta` (proof elided · prova elidida)

> ★ **O FIXO DA MÉDIA É O COMUTANTE DA MATRIZ DAS FREQUÊNCIAS** (com níveis ≥ 0, da matriz dos níveis:
> `fixo_da_media_sse_comuta_nivel`, no módulo irmão).

```lean
theorem fixo_da_media_sse_comuta (k : n → ℝ) {v : ℝ≥0} (hv : v ≠ 0) (x : Matrix n n ℂ) :
    mediaGaussiana k v x = x ↔ Commute (Matrix.diagonal (freq k)) x := …
```

**theorem** `TGLExt.T1CompostoFinito.o_fixo_e_gerado_sse_espectro_simples` (proof elided · prova elidida)

> ★★ **O FIXO É GERADO PELA MATRIZ DAS FREQUÊNCIAS SE E SOMENTE SE O ESPECTRO É SIMPLES.** Todo ponto fixo da média é
> um polinômio na matriz das frequências exatamente quando as frequências são todas distintas.

```lean
theorem o_fixo_e_gerado_sse_espectro_simples (k : n → ℝ) {v : ℝ≥0} (hv : v ≠ 0) :
    (∀ x : Matrix n n ℂ, mediaGaussiana k v x = x →
        ∃ p : Polynomial ℂ, aeval (Matrix.diagonal (freq k)) p = x) ↔
      Function.Injective (freq k) := …
```

**theorem** `TGLExt.T1CompostoFinito.freq_injetiva_sse` (proof elided · prova elidida)

> Com níveis não negativos, frequências distintas são níveis distintos.

```lean
theorem freq_injetiva_sse (k : n → ℝ) (hk : ∀ i, 0 ≤ k i) :
    Function.Injective (freq k) ↔ Function.Injective k := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_idempotente` (proof elided · prova elidida)

> A projeção `esperanca` é idempotente.

```lean
theorem esperanca_idempotente (k : n → ℝ) (x : Matrix n n ℂ) :
    esperanca k (esperanca k x) = esperanca k x := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_cai_no_comutante` (proof elided · prova elidida)

> A projeção `esperanca` cai no comutante.

```lean
theorem esperanca_cai_no_comutante (k : n → ℝ) (x : Matrix n n ℂ) :
    Commute (Matrix.diagonal (freq k)) (esperanca k x) := …
```

**theorem** `TGLExt.T1CompostoFinito.esperanca_fixa_o_comutante` (proof elided · prova elidida)

> A projeção `esperanca` fixa o comutante.

```lean
theorem esperanca_fixa_o_comutante (k : n → ℝ) (x : Matrix n n ℂ)
    (h : Commute (Matrix.diagonal (freq k)) x) : esperanca k x = x := …
```

**theorem** `TGLExt.T1CompostoFinito.a_media_tende_a_esperanca` (proof elided · prova elidida)

> ★ **A MÉDIA TENDE À PROJEÇÃO.** Quando a variância cresce, a média gaussiana tende, entrada a entrada, à
> projeção `esperanca` sobre o comutante da matriz das frequências.

```lean
theorem a_media_tende_a_esperanca (k : n → ℝ) (x : Matrix n n ℂ) (i j : n) :
    Tendsto (fun t : ℝ => mediaGaussiana k (Real.toNNReal t) x i j) atTop
      (𝓝 (esperanca k x i j)) := …
```

### `TGLExt.T1GaussianSpectrum` · v412 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/T1GaussianSpectrum.lean)

> Gaussian conjugation in a diagonal basis, full support, and the
> finite-dimensional criterion for the commutant to be generated by one matrix.

**theorem** `K07.T1.scaled_weight_multiplier` (proof elided · prova elidida)

> The canonical normalized kernel has variance one half. The displayed
> scaling gives the decay rate for arbitrary nonnegative variance.

```lean
theorem scaled_weight_multiplier (v : ℝ≥0) (d : ℝ) :
    (∫ s : ℝ, (gaussianWeight s : ℂ) * modularPhase (Real.sqrt (2 * v) * s) d) =
      (Real.exp (-(v : ℝ) * d ^ 2 / 2) : ℂ) := …
```

**theorem** `K07.T1.gaussian_phase_integral` (proof elided · prova elidida)

> Characteristic multiplier for the Gaussian probability measure itself,
> including the zero-variance case.

```lean
theorem gaussian_phase_integral (v : ℝ≥0) (d : ℝ) :
    ∫ s : ℝ, modularPhase s d ∂gaussianReal 0 v =
      (Real.exp (-(v : ℝ) * d ^ 2 / 2) : ℂ) := …
```

**theorem** `K07.T1.gaussian_positive_on_opens` (proof elided · prova elidida)

```lean
theorem gaussian_positive_on_opens (m : ℝ) (v : ℝ≥0) (hv : v ≠ 0) :
    (gaussianReal m v).IsOpenPosMeasure := …
```

**def** `K07.T1.phaseMatrix`

> The diagonal unitary in the spectral basis of a positive generator.

```lean
def phaseMatrix (k : n → ℝ) (s : ℝ) : Matrix n n ℂ :=
  Matrix.diagonal (fun i => modularPhase s (Real.sqrt (k i)))
```

**theorem** `K07.T1.phaseMatrix_conjugation_entry` (proof elided · prova elidida)

```lean
theorem phaseMatrix_conjugation_entry (k : n → ℝ) (s : ℝ)
    (x : Matrix n n ℂ) (i j : n) :
    (phaseMatrix k s * x * (phaseMatrix k s).conjTranspose) i j =
      modularPhase s (Real.sqrt (k i) - Real.sqrt (k j)) * x i j := …
```

**theorem** `K07.T1.gaussian_conjugation_entry` (proof elided · prova elidida)

> Equality with the actual entrywise integral of unitary conjugations.

```lean
theorem gaussian_conjugation_entry (k : n → ℝ) (v : ℝ≥0)
    (x : Matrix n n ℂ) (i j : n) :
    (∫ s : ℝ, (phaseMatrix k s * x * (phaseMatrix k s).conjTranspose) i j
      ∂gaussianReal 0 v) =
      (Real.exp (-(v : ℝ) * (Real.sqrt (k i) - Real.sqrt (k j)) ^ 2 / 2) : ℂ) *
        x i j := …
```

**theorem** `K07.T1.aeval_diagonal` (proof elided · prova elidida)

> Polynomial functional calculus for a diagonal matrix, with the ordinary
> matrix `aeval` on the left.

```lean
theorem aeval_diagonal (k : n → ℂ) (p : Polynomial ℂ) :
    aeval (Matrix.diagonal k) p = Matrix.diagonal (fun i => p.eval (k i)) := …
```

**theorem** `K07.T1.commutant_generated_iff_injective` (proof elided · prova elidida)

```lean
theorem commutant_generated_iff_injective (k : n → ℂ) :
    (∀ x : Matrix n n ℂ, Commute (Matrix.diagonal k) x →
       ∃ p : Polynomial ℂ, aeval (Matrix.diagonal k) p = x) ↔
      Function.Injective k := …
```


<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 115 of 138 · parte 115 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_114.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_116.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ParesIndependentes` · v412 · 65 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ParesIndependentes.lean)

> A product of local binary relations. Each flat clause is assigned to one
> of the predefined disjoint pairs (Xᵢ,Yᵢ); the clause stream may interleave
> different pairs arbitrarily. The two rows of a relation are two sign pairs.
> Existential decoding examines four bits per pair, never a global truth table.

**structure** `IALD.ParesIndependentes.FlagPair`

```lean
structure FlagPair where
  word : Bool
  verb : Bool
```

**structure** `IALD.ParesIndependentes.Mask`

```lean
structure Mask where
  low : FlagPair
  high : FlagPair
```

**def** `IALD.ParesIndependentes.row`

```lean
def row (r : Mask) (a : Bool) := if a then r.high else r.low
```

**def** `IALD.ParesIndependentes.read`

```lean
def read (r : Mask) (a b : Bool) : Bool := if b then (row r a).verb else (row r a).word
```

**def** `IALD.ParesIndependentes.table`

```lean
def table (f : Bool → Bool → Bool) : Mask :=
  ⟨⟨f false false, f false true⟩,⟨f true false, f true true⟩⟩
```

**theorem** `IALD.ParesIndependentes.read_table` (proof elided · prova elidida)

```lean
@[simp] theorem read_table (f : Bool → Bool → Bool) (a b : Bool) :
    read (table f) a b = f a b := …
```

**theorem** `IALD.ParesIndependentes.two_psibits` (proof elided · prova elidida)

```lean
theorem two_psibits (r : Mask) (a : Bool) :
    ∃ θ : ℝ, (codeAmp θ).word = bitSign (read r a false) ∧
      (codeAmp θ).verb = bitSign (read r a true) ∧ decodeAmp (codeAmp θ) = v θ := …
```

**structure** `IALD.ParesIndependentes.LocalLit`

```lean
structure LocalLit where
  right : Bool
  pos : Bool
```

**def** `IALD.ParesIndependentes.literal`

```lean
def literal (l : LocalLit) (a b : Bool) := (if l.right then b else a) == l.pos
```

**def** `IALD.ParesIndependentes.localPass`

```lean
def localPass (c : List LocalLit) (a b : Bool) := c.any (fun l => literal l a b)
```

**def** `IALD.ParesIndependentes.meet`

```lean
def meet (u r : Mask) := table (fun a b => read u a b && read r a b)
```

**def** `IALD.ParesIndependentes.rule`

```lean
def rule (c : List LocalLit) := table (localPass c)
```

**def** `IALD.ParesIndependentes.probe`

> Short-circuit scan under one local valuation, with actual literal visits.

```lean
def probe : List LocalLit → Bool → Bool → Bool × Nat
  | [],_,_ => (false,0)
  | l::c,a,b =>
    if literal l a b then (true,1) else
      let tail := probe c a b
      (tail.1,tail.2+1)
```

**theorem** `IALD.ParesIndependentes.probe_answer` (proof elided · prova elidida)

```lean
theorem probe_answer (c : List LocalLit) (a b : Bool) :
    (probe c a b).1 = localPass c a b := …
```

**theorem** `IALD.ParesIndependentes.probe_visits` (proof elided · prova elidida)

```lean
theorem probe_visits (c : List LocalLit) (a b : Bool) : (probe c a b).2 ≤ c.length := …
```

**def** `IALD.ParesIndependentes.probeMask`

```lean
def probeMask (c : List LocalLit) : Mask × Nat :=
  let ff := probe c false false
  let ft := probe c false true
  let tf := probe c true false
  let tt := probe c true true
  (⟨⟨ff.1,ft.1⟩,⟨tf.1,tt.1⟩⟩,ff.2+ft.2+tf.2+tt.2)
```

**theorem** `IALD.ParesIndependentes.probed_mask` (proof elided · prova elidida)

```lean
theorem probed_mask (c : List LocalLit) : (probeMask c).1 = rule c := …
```

**theorem** `IALD.ParesIndependentes.probed_visits` (proof elided · prova elidida)

```lean
theorem probed_visits (c : List LocalLit) : (probeMask c).2 ≤ 4*c.length := …
```

**structure** `IALD.ParesIndependentes.LocalClause`

```lean
structure LocalClause (n : Nat) where
  addr : Fin n
  lits : List LocalLit
```

**inductive** `IALD.ParesIndependentes.State`

```lean
inductive State : Nat → Type where
  | nil : State 0
  | cons {n} (head : Mask) (tail : State n) : State (n+1)
```

**def** `IALD.ParesIndependentes.full`

```lean
def full : (n : Nat) → State n
  | 0 => .nil
  | n+1 => .cons (table (fun _ _ => true)) (full n)
```

**def** `IALD.ParesIndependentes.allows`

```lean
def allows : {n : Nat} → State n → (Fin n → Bool) → (Fin n → Bool) → Bool
  | _, .nil, _, _ => true
  | _, .cons m s, x, y =>
    read m (x 0) (y 0) && allows s (fun i => x i.succ) (fun i => y i.succ)
```

**theorem** `IALD.ParesIndependentes.full_allows` (proof elided · prova elidida)

```lean
theorem full_allows (n : Nat) (x y : Fin n → Bool) : allows (full n) x y = true := …
```

**def** `IALD.ParesIndependentes.insert`

> The counter records every state-list row visited, including the target row.

```lean
def insert : {n : Nat} → State n → Fin n → Mask → State n × Nat
  | 0,.nil,i,_ => i.elim0
  | _+1,.cons m s,i,r =>
    Fin.cases (.cons (meet m r) s,1) (fun j =>
      let next := insert s j r
      (.cons m next.1,next.2+1)) i
```

**theorem** `IALD.ParesIndependentes.insert_spec` (proof elided · prova elidida)

```lean
theorem insert_spec {n} (s : State n) (i : Fin n) (r : Mask) (x y : Fin n → Bool) :
    allows (insert s i r).1 x y = (allows s x y && read r (x i) (y i)) := …
```

**theorem** `IALD.ParesIndependentes.address_visits` (proof elided · prova elidida)

```lean
theorem address_visits {n} (s : State n) (i : Fin n) (r : Mask) :
    (insert s i r).2 = i.val+1 := …
```

**def** `IALD.ParesIndependentes.run`

```lean
def run {n} : List (LocalClause n) → State n → State n × Nat × Nat
  | [],s => (s,0,0)
  | c::p,s =>
    let mask := probeMask c.lits
    let step := insert s c.addr mask.1
    let tail := run p step.1
    (tail.1,step.2 + tail.2.1,mask.2 + tail.2.2)
```

**def** `IALD.ParesIndependentes.inputPass`

```lean
def inputPass {n} (p : List (LocalClause n)) (x y : Fin n → Bool) :=
  p.all (fun c => localPass c.lits (x c.addr) (y c.addr))
```

**theorem** `IALD.ParesIndependentes.stream_spec` (proof elided · prova elidida)

```lean
theorem stream_spec {n} (p : List (LocalClause n)) (s : State n) (x y : Fin n → Bool) :
    allows (run p s).1 x y = (allows s x y && inputPass p x y) := …
```

**def** `IALD.ParesIndependentes.live`

```lean
def live (m : Mask) := (m.low.word || m.low.verb) || (m.high.word || m.high.verb)
```

**theorem** `IALD.ParesIndependentes.live_spec` (proof elided · prova elidida)

```lean
theorem live_spec (m : Mask) : live m = true ↔ ∃ a b, read m a b = true := …
```

**def** `IALD.ParesIndependentes.decode`

```lean
def decode : {n : Nat} → State n → Bool
  | _,.nil => true
  | _,.cons m s => live m && decode s
```

**theorem** `IALD.ParesIndependentes.decode_spec` (proof elided · prova elidida)

```lean
theorem decode_spec {n} (s : State n) :
    decode s = true ↔ ∃ x y, allows s x y = true := …
```

**def** `IALD.ParesIndependentes.toLit`

```lean
def toLit {n} (i : Fin n) (l : LocalLit) : Literal (n+n) :=
  ⟨if l.right then Fin.natAdd n i else i.castAdd n,l.pos⟩
```

**def** `IALD.ParesIndependentes.flatten`

```lean
def flatten {n} (p : List (LocalClause n)) : CNF (n+n) :=
  p.map (fun c => c.lits.map (toLit c.addr))
```

**theorem** `IALD.ParesIndependentes.flat_pass` (proof elided · prova elidida)

```lean
theorem flat_pass {n} (p : List (LocalClause n)) (z : Fin (n+n) → Bool) :
    passes (flatten p) z = inputPass p (fun i => z (i.castAdd n)) (fun i => z (Fin.natAdd n i)) := …
```

**def** `IALD.ParesIndependentes.readWord`

```lean
def readWord {n} (p : List (LocalClause n)) := decode (run p (full n)).1
```

**theorem** `IALD.ParesIndependentes.word_eq` (proof elided · prova elidida)

```lean
theorem word_eq {n} (p : List (LocalClause n)) : readWord p = palavraDaFormula (flatten p) := …
```

**def** `IALD.ParesIndependentes.splitLit`

> Recognizer for an ordinary flat CNF when at least one pair is available.
> Only an empty clause uses the fallback pair, where it correctly erases all four bits.

```lean
def splitLit {n} (l : Literal (n+n)) : Fin n × LocalLit :=
  Fin.addCases (fun i => (i,⟨false,l.pos⟩)) (fun i => (i,⟨true,l.pos⟩)) l.var
```

**theorem** `IALD.ParesIndependentes.split_roundtrip` (proof elided · prova elidida)

```lean
theorem split_roundtrip {n} (l : Literal (n+n)) :
    toLit (splitLit l).1 (splitLit l).2 = l := …
```

**theorem** `IALD.ParesIndependentes.split_toLit` (proof elided · prova elidida)

```lean
theorem split_toLit {n} (i : Fin n) (l : LocalLit) : splitLit (toLit i l) = (i,l) := …
```

**def** `IALD.ParesIndependentes.groupAddr`

```lean
def groupAddr {n} (fallback : Fin n) : Clausula (n+n) → Fin n
  | [] => fallback
  | l::_ => (splitLit l).1
```

**def** `IALD.ParesIndependentes.group`

```lean
def group {n} (fallback : Fin n) (c : Clausula (n+n)) : LocalClause n :=
  ⟨groupAddr fallback c,c.map (fun l => (splitLit l).2)⟩
```

**def** `IALD.ParesIndependentes.withinPair`

```lean
def withinPair {n} (fallback : Fin n) (c : Clausula (n+n)) :=
  let addr := groupAddr fallback c
  c.all (fun l => (splitLit l).1 == addr)
```

**theorem** `IALD.ParesIndependentes.group_back` (proof elided · prova elidida)

```lean
theorem group_back {n} (fallback : Fin n) (c : Clausula (n+n)) (h : withinPair fallback c) :
    (group fallback c).lits.map (toLit (group fallback c).addr) = c := …
```

**theorem** `IALD.ParesIndependentes.every_emitted_clause_passes` (proof elided · prova elidida)

```lean
theorem every_emitted_clause_passes {n} (fallback : Fin n) (c : LocalClause n) :
    withinPair fallback (c.lits.map (toLit c.addr)) = true := …
```

**def** `IALD.ParesIndependentes.checkedWord`

```lean
def checkedWord {n} (fallback : Fin n) (p : CNF (n+n)) : Option Bool :=
  if p.all (withinPair fallback) then some (readWord (p.map (group fallback))) else none
```

**theorem** `IALD.ParesIndependentes.checked_sound` (proof elided · prova elidida)

```lean
theorem checked_sound {n} (fallback : Fin n) (p : CNF (n+n)) (b : Bool)
    (hb : checkedWord fallback p = some b) : b = palavraDaFormula p := …
```

**theorem** `IALD.ParesIndependentes.checked_complete` (proof elided · prova elidida)

```lean
theorem checked_complete {n} (fallback : Fin n) (p : List (LocalClause n)) :
    checkedWord fallback (flatten p) = some (palavraDaFormula (flatten p)) := …
```

**def** `IALD.ParesIndependentes.dataBits`

> The actual stored data bits in the state, excluding the fixed list spine.

```lean
def dataBits : {n : Nat} → State n → Nat
  | _,.nil => 0
  | _,.cons _ s => 4 + dataBits s
```

**theorem** `IALD.ParesIndependentes.storage` (proof elided · prova elidida)

```lean
theorem storage {n} (s : State n) : dataBits s = 4*n := …
```

**def** `IALD.ParesIndependentes.scans`

```lean
def scans {n} (p : List (LocalClause n)) := (p.map (fun c => c.addr.val+1)).sum
```

**def** `IALD.ParesIndependentes.literals`

```lean
def literals {n} (p : List (LocalClause n)) := (p.map (fun c => c.lits.length)).sum
```

**theorem** `IALD.ParesIndependentes.actual_scans` (proof elided · prova elidida)

```lean
theorem actual_scans {n} (p : List (LocalClause n)) (s : State n) :
    (run p s).2.1 = scans p := …
```

**theorem** `IALD.ParesIndependentes.actual_literal_visits` (proof elided · prova elidida)

```lean
theorem actual_literal_visits {n} (p : List (LocalClause n)) (s : State n) :
    (run p s).2.2 ≤ 4*literals p := …
```

**inductive** `IALD.ParesIndependentes.Symbol`

```lean
inductive Symbol where
  | tick | headerEnd | addressEnd | clauseEnd | side (b : Bool) | sign (b : Bool)
```

**def** `IALD.ParesIndependentes.encodeClause`

```lean
def encodeClause {n} (c : LocalClause n) : List Symbol :=
  List.replicate c.addr.val .tick ++ [.addressEnd] ++
    c.lits.flatMap (fun l => [.side l.right,.sign l.pos]) ++ [.clauseEnd]
```

**def** `IALD.ParesIndependentes.encode`

```lean
def encode {n} (p : List (LocalClause n)) : List Symbol :=
  List.replicate n .tick ++ [.headerEnd] ++ p.flatMap encodeClause
```

**theorem** `IALD.ParesIndependentes.encoding_size` (proof elided · prova elidida)

```lean
theorem encoding_size {n} (p : List (LocalClause n)) :
    (encode p).length = n+1 + scans p + 2*literals p + p.length := …
```

**def** `IALD.ParesIndependentes.charge`

> Upper charge rather than a raw transition count of a Turing machine.
> Eight operations per initialized/finally read row (filling/combining four
> bits), three per state row visited (read, advance/rebuild), fourteen per
> target (mask construction, intersection and control), and four full scans
> of each clause counting side, sign, branch and OR (16 per literal).

```lean
def charge {n} (p : List (LocalClause n)) :=
  8*(n+1) + 3*(run p (full n)).2.1 + 14*p.length + 4*(run p (full n)).2.2
```

**theorem** `IALD.ParesIndependentes.linear_charge` (proof elided · prova elidida)

```lean
theorem linear_charge {n} (p : List (LocalClause n)) : charge p ≤ 14*(encode p).length := …
```

**def** `IALD.ParesIndependentes.orPair`

> Three admissible rows in one ordinary disjunction; two later negative
> units, on the same pair, eliminate every remaining assignment.

```lean
def orPair : LocalClause 1 := ⟨0,[⟨false,true⟩,⟨true,true⟩]⟩
```

**def** `IALD.ParesIndependentes.noX`

```lean
def noX : LocalClause 1 := ⟨0,[⟨false,false⟩]⟩
```

**def** `IALD.ParesIndependentes.noY`

```lean
def noY : LocalClause 1 := ⟨0,[⟨true,false⟩]⟩
```

**theorem** `IALD.ParesIndependentes.three_then_none` (proof elided · prova elidida)

```lean
theorem three_then_none :
    rule orPair.lits = ⟨⟨false,true⟩,⟨true,true⟩⟩ ∧
    readWord [orPair,noX] = true ∧ readWord [orPair,noX,noY] = false := …
```

### `TGLExt.PerfilDeSinais` · v412 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PerfilDeSinais.lean)

> A branch-specific witness selected from the input. Four flags per address
> record the signs seen and the signs required by unit clauses.

**structure** `Codex.SignProfile.Cell`

```lean
structure Cell where
  seenPos : Bool
  seenNeg : Bool
  unitPos : Bool
  unitNeg : Bool
  deriving DecidableEq, Repr
```

**def** `Codex.SignProfile.blank`

```lean
def blank : Cell := ⟨false,false,false,false⟩
```

**def** `Codex.SignProfile.join`

```lean
def join (a b : Cell) : Cell := ⟨a.seenPos || b.seenPos, a.seenNeg || b.seenNeg,
  a.unitPos || b.unitPos, a.unitNeg || b.unitNeg⟩
```

**def** `Codex.SignProfile.mark`

```lean
def mark (pos unit : Bool) : Cell := ⟨pos,!pos,unit && pos,unit && !pos⟩
```

**theorem** `Codex.SignProfile.join_assoc` (proof elided · prova elidida)

```lean
theorem join_assoc (a b c : Cell) : join (join a b) c = join a (join b c) := …
```

**theorem** `Codex.SignProfile.join_blank` (proof elided · prova elidida)

```lean
@[simp] theorem join_blank (a : Cell) : join a blank = a := …
```

**theorem** `Codex.SignProfile.blank_join` (proof elided · prova elidida)

```lean
@[simp] theorem blank_join (a : Cell) : join blank a = a := …
```

**def** `Codex.SignProfile.occurs`

```lean
def occurs (j : Nat) (b : Bool) (c : Clausula n) :=
  c.any (fun l => l.var.val == j && l.pos == b)
```

**def** `Codex.SignProfile.flags`

```lean
def flags (ls : Clausula n) (unit : Bool) (j : Nat) : Cell :=
  ⟨occurs j true ls, occurs j false ls, unit && occurs j true ls, unit && occurs j false ls⟩
```

**def** `Codex.SignProfile.singleton`

```lean
def singleton (c : Clausula n) : Bool :=
  match c with | [_] => true | _ => false
```

**def** `Codex.SignProfile.profile`

```lean
def profile : CNF n → Nat → Cell
  | [],_ => blank
  | c :: p,j => join (flags c (singleton c) j) (profile p j)
```

**def** `Codex.SignProfile.allowed`

```lean
def allowed (c : Cell) : Bool := c.unitPos || c.unitNeg || !(c.seenPos && c.seenNeg)
```

**def** `Codex.SignProfile.pick`

```lean
def pick (c : Cell) : Bool := c.unitPos || (!c.unitNeg && c.seenPos)
```

**def** `Codex.SignProfile.value`

```lean
def value (p : CNF (n+1)) (b : Bool) (i : Fin (n+1)) : Bool :=
  if i.val = 0 then b else pick (profile p i.val)
```

**def** `Codex.SignProfile.covered`

```lean
def covered (p : CNF (n+1)) : Prop := ∀ j : Fin (n+1), j.val ≠ 0 → allowed (profile p j.val) = true
```

**def** `Codex.SignProfile.present`

```lean
def present (p : CNF (n+1)) (b : Bool) : Prop := ∃ x, x 0 = b ∧ passes p x = true
```

**theorem** `Codex.SignProfile.flags_cons` (proof elided · prova elidida)

```lean
theorem flags_cons (l : Literal n) (ls : Clausula n) (u : Bool) (j : Nat) :
    flags (l::ls) u j = join (if l.var.val = j then mark l.pos u else blank) (flags ls u j) := …
```

**theorem** `Codex.SignProfile.pos_seen` (proof elided · prova elidida)

```lean
private theorem pos_seen {p : CNF n} {c : Clausula n} {l : Literal n}
    (hc : c ∈ p) (hl : l ∈ c) (h : l.pos = true) : (profile p l.var.val).seenPos = true := …
```

**theorem** `Codex.SignProfile.neg_seen` (proof elided · prova elidida)

```lean
private theorem neg_seen {p : CNF n} {c : Clausula n} {l : Literal n}
    (hc : c ∈ p) (hl : l ∈ c) (h : l.pos = false) : (profile p l.var.val).seenNeg = true := …
```

**theorem** `Codex.SignProfile.forced` (proof elided · prova elidida)

```lean
private theorem forced {p : CNF n} (x : Fin n → Bool) (ok : passes p x = true)
    (i : Fin n) (b : Bool) :
    (if b then (profile p i.val).unitPos else (profile p i.val).unitNeg) = true → x i = b := …
```

**theorem** `Codex.SignProfile.dominates` (proof elided · prova elidida)

```lean
private theorem dominates {p : CNF (n+1)} (cls : covered p) (b : Bool)
    (x : Fin (n+1) → Bool) (pivot : x 0 = b) (sat : passes p x = true)
    {c : Clausula (n+1)} (hc : c ∈ p) {l : Literal (n+1)} (hl : l ∈ c)
    (hit : x l.var = l.pos) : value p b l.var = l.pos := …
```

**theorem** `Codex.SignProfile.witness_sound` (proof elided · prova elidida)

```lean
theorem witness_sound (p : CNF (n+1)) (b : Bool) (h : passes p (value p b) = true) : present p b := …
```

**theorem** `Codex.SignProfile.witness_complete` (proof elided · prova elidida)

```lean
theorem witness_complete {p : CNF (n+1)} (h : covered p) (b : Bool) :
    passes p (value p b) = true ↔ present p b := …
```

**theorem** `Codex.SignProfile.word_from_pair` (proof elided · prova elidida)

```lean
theorem word_from_pair (p : CNF (n+1)) :
    palavraDaFormula p = true ↔ present p false ∨ present p true := …
```

### `TGLExt.PhysicalCoreCenter` · v412 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PhysicalCoreCenter.lean)

> Central operators of the represented continuous core of the physical Maxwell wedge.

**abbrev** `K07.PhysicalCoreCenter.Op`

```lean
abbrev Op := F →L[ℂ] F
```

**abbrev** `K07.PhysicalCoreCenter.Reg`

```lean
abbrev Reg := RegularHilbert F
```

**abbrev** `K07.PhysicalCoreCenter.RegOp`

```lean
abbrev RegOp := Reg →L[ℂ] Reg
```

**theorem** `K07.PhysicalCoreCenter.commute_wedge_boost_scalar` (proof elided · prova elidida)

> Commutation on the cyclic vacuum orbit separates the commutant.

```lean
theorem commute_wedge_boost_scalar (A : Op)
    (hM : ∀ b ∈ M, A*b = b*A)
    (hB : ∀ t : ℝ, A * boostCLM fockFlow t = boostCLM fockFlow t * A) :
    ∃ c : ℂ, A = c • (1 : Op) := …
```

**theorem** `K07.PhysicalCoreCenter.central_commutes_boost` (proof elided · prova elidida)

> A central element commutes separately with the boost acting in the fibre:
>     the ordinary shift is already in the commutant of the regular model.

```lean
theorem central_commutes_boost (Z : RegOp) (hZ : Z ∈ core) (hZ' : Z ∈ core.commutant)
    (t : ℝ) : Z * fibre (boostCLM fockFlow t) = fibre (boostCLM fockFlow t) * Z := …
```

**theorem** `K07.PhysicalCoreCenter.central_fibre_slice_scalar` (proof elided · prova elidida)

> Every two-sided finite-set matrix coefficient of an actual central element
>     is scalar on the physical Fock space.

```lean
theorem central_fibre_slice_scalar (Z : RegOp) (hZ : Z ∈ core)
    (hZ' : Z ∈ core.commutant) (s t : FiniteFibreSet) :
    ∃ c : ℂ, fibreSlice Z s t = c • (1 : Op) := …
```

**theorem** `K07.PhysicalCoreCenter.central_commutes_all_fibres` (proof elided · prova elidida)

> The central operator commutes with *every* constant Fock operator,
>     including operators outside the represented wedge.

```lean
theorem central_commutes_all_fibres (Z : RegOp) (hZ : Z ∈ core)
    (hZ' : Z ∈ core.commutant) (B : Op) : Z * fibre B = fibre B * Z := …
```

### `TGLExt.PhysicalCoreFactor` · v412 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PhysicalCoreFactor.lean)

> Strong limits of physical boost coefficients determine the scalar centre
> of the actual regular core. The only geometric input of the final implication
> is an independently meaningful approximation of real characters.

**theorem** `K07.PhysicalCoreCenter.coefficientOp_tendsto_character` (proof elided · prova elidida)

> Rephase by the inverse character and apply dominated convergence in L².

```lean
theorem coefficientOp_tendsto_character (s : ℝ) (v : ℕ → F)
    (hn : ∀ n, ‖v n‖ ≤ 1)
    (hv : ∀ x, Tendsto (fun n => coefficient (v n) (v n) x) atTop
      (𝓝 (characterPhase s x))) (f : Reg) :
    Tendsto (fun n => coefficientOp (v n) (v n) f) atTop (𝓝 (characterMultiplier s f)) := …
```

**theorem** `K07.PhysicalCoreCenter.central_commutes_character` (proof elided · prova elidida)

> A single character in the pointwise closure is enough to force central
>     operators to commute with that dual character.

```lean
theorem central_commutes_character (s : ℝ) (v : ℕ → F)
    (hn : ∀ n, ‖v n‖ ≤ 1)
    (hv : ∀ x, Tendsto (fun n => coefficient (v n) (v n) x) atTop (𝓝 (characterPhase s x)))
    (Z : RegOp) (hZ : Z ∈ core) (hZ' : Z ∈ core.commutant) :
    Commute Z (characterMultiplier s) := …
```

**theorem** `K07.PhysicalCoreCenter.physical_core_center_from_boost_characters` (proof elided · prova elidida)

> The scalar-centre condition is the literal one on the concrete crossed
>     product. The hypothesis concerns only the physical boost on Fock vectors.

```lean
theorem physical_core_center_from_boost_characters
    (h : ∀ s : ℝ, ∃ v : ℕ → F, (∀ n, ‖v n‖ ≤ 1) ∧
      ∀ x, Tendsto (fun n => coefficient (v n) (v n) x) atTop (𝓝 (characterPhase s x)))
    (Z : RegOp) (hZ : Z ∈ core) (hZ' : Z ∈ core.commutant) :
    ∃ c : ℂ, Z = c • (1 : RegOp) := …
```

**theorem** `K07.PhysicalCoreCenter.physical_core_is_factor` (proof elided · prova elidida)

> The actual continuous core of the physical Maxwell wedge is a factor.

```lean
theorem physical_core_is_factor (Z : RegOp) (hZ : Z ∈ core) (hZ' : Z ∈ core.commutant) :
    ∃ c : ℂ, Z = c • (1 : RegOp) := …
```

**theorem** `K07.PhysicalCoreCenter.physical_core_center_eq_scalars` (proof elided · prova elidida)

> Literal equality of the centre and the scalar operators.

```lean
theorem physical_core_center_eq_scalars (Z : RegOp) :
    (Z ∈ core ∧ Z ∈ core.commutant) ↔ ∃ c : ℂ, Z = c • (1 : RegOp) := …
```

**def** `K07.PhysicalCoreCenter.logPeriods`

> Kernel of the dual action restricted to the centre of the continuous core.

```lean
def logPeriods : Set ℝ :=
  {s | ∀ Z : RegOp, Z ∈ core → Z ∈ core.commutant → dualAmbient s Z = Z}
```

**theorem** `K07.PhysicalCoreCenter.physical_log_periods` (proof elided · prova elidida)

```lean
theorem physical_log_periods (s : ℝ) : s ∈ logPeriods := …
```

**theorem** `K07.PhysicalCoreCenter.physical_flow_of_weights_spectrum` (proof elided · prova elidida)

> Concrete value of the Connes–Takesaki flow-of-weights formula.
> The general comparison with the intersection over all modular weights is
> the classification theorem, independent of this concrete computation.

```lean
theorem physical_flow_of_weights_spectrum :
    insert (0 : ℝ) (Real.exp '' logPeriods) = Set.Ici 0 := …
```

### `TGLExt.PhysicalCoreMultipliers` · v412 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PhysicalCoreMultipliers.lean)

> Matrix coefficients of the physical boost give centralizing multiplication
> operators on the same regular Hilbert space.

**def** `K07.PhysicalCoreCenter.coefficient`

```lean
def coefficient (u v : F) (x : ℝ) : ℂ := inner ℂ u (boostCLM fockFlow x v)
```

**theorem** `K07.PhysicalCoreCenter.coefficient_continuous` (proof elided · prova elidida)

```lean
theorem coefficient_continuous (u v : F) : Continuous (coefficient u v) := …
```

**theorem** `K07.PhysicalCoreCenter.coefficient_bound` (proof elided · prova elidida)

```lean
theorem coefficient_bound (u v : F) (x : ℝ) :
    ‖coefficient u v x‖ ≤ ‖u‖ * ‖v‖ := …
```

**def** `K07.PhysicalCoreCenter.coefficientOp`

```lean
def coefficientOp (u v : F) : RegOp :=
  F1Fecho.BoundedScalarL2.multiply (coefficient u v) (coefficient_continuous u v)
    (‖u‖*‖v‖) (mul_nonneg (norm_nonneg _) (norm_nonneg _)) (coefficient_bound u v)
```

**theorem** `K07.PhysicalCoreCenter.coefficientOp_ae` (proof elided · prova elidida)

```lean
theorem coefficientOp_ae (u v : F) (f : Reg) :
    coefficientOp u v f =ᵐ[volume] fun x => coefficient u v x • f x := …
```

**def** `K07.PhysicalCoreCenter.coefficientCLM`

> Applying the multiplier to any test vector gives a bounded linear map
> in the second physical vector. The bound is uniform on the unit ball of tests.

```lean
def coefficientCLM (u : F) (f : Reg) : F →L[ℂ] Reg := …
```

**def** `K07.PhysicalCoreCenter.ketBra`

```lean
private def ketBra (a b : F) : Op := (innerSL ℂ b).smulRight a
```

**theorem** `K07.PhysicalCoreCenter.ketBra_apply` (proof elided · prova elidida)

```lean
private theorem ketBra_apply (a b v : F) : ketBra a b v = inner ℂ b v • a := …
```

**theorem** `K07.PhysicalCoreCenter.coefficient_compression` (proof elided · prova elidida)

> A rank-one compression of the twisted commutant field extracts a
>     boost coefficient, pointwise on L².

```lean
private theorem coefficient_compression (a u : F) (D : Op) :
    coefficientOp u (D vacuum) * fibre (ketBra a vacuum) =
    (fibre (ketBra a u) * operatorFieldLift (twistedCommutantField fockFlow D)) *
      fibre (ketBra vacuum vacuum) := …
```

**theorem** `K07.PhysicalCoreCenter.right_vacuum_cyclic` (proof elided · prova elidida)

> The orbits of the complementary wedge are already dense in Fock space.
>     Hence bounded Weyl operators in the physical commutant have total orbit.

```lean
theorem right_vacuum_cyclic :
    Dense ((Submodule.span ℂ ((fun D : Op => D vacuum) '' (M.commutant : Set Op)) :
      Submodule ℂ F) : Set F) := …
```

**theorem** `K07.PhysicalCoreCenter.central_commutes_orbit_coefficient` (proof elided · prova elidida)

```lean
theorem central_commutes_orbit_coefficient (Z : RegOp) (hZ : Z ∈ core)
    (hZ' : Z ∈ core.commutant) (u : F) (D : Op) (hD : D ∈ M.commutant) :
    Commute Z (coefficientOp u (D vacuum)) := …
```

**theorem** `K07.PhysicalCoreCenter.central_commutes_coefficient` (proof elided · prova elidida)

```lean
theorem central_commutes_coefficient (Z : RegOp) (hZ : Z ∈ core)
    (hZ' : Z ∈ core.commutant) (u v : F) : Commute Z (coefficientOp u v) := …
```

### `TGLExt.PlanoDaFormula` · v412 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PlanoDaFormula.lean)

> Construct a sufficient plan from the flat clauses themselves. A variable
> selected by several clauses receives a single shared decision in the plan.

**def** `Codex.FormulaPlan.pivots`

```lean
def pivots (p : CNF n) : List (Fin n) :=
  (p.flatMap (fun c => (names c true).tail)).dedup
```

**def** `Codex.FormulaPlan.remaining`

```lean
def remaining (is : List (Fin n)) (c : Clausula n) : List (Fin n) :=
  names (c.filter (fun l => decide (l.var ∉ is))) true
```

**theorem** `Codex.FormulaPlan.remaining_restrict` (proof elided · prova elidida)

```lean
theorem remaining_restrict (i : Fin n) (is : List (Fin n)) (c : Clausula n) :
    remaining is (c.filter (fun l => l.var != i)) = remaining (i::is) c := …
```

**theorem** `Codex.FormulaPlan.covered_ready` (proof elided · prova elidida)

```lean
theorem covered_ready (is : List (Fin n)) (p : CNF n)
    (hc : ∀ c ∈ p, (remaining is c).length ≤ 1) : ready is p := …
```

**theorem** `Codex.FormulaPlan.remaining_names` (proof elided · prova elidida)

```lean
private theorem remaining_names (is : List (Fin n)) (c : Clausula n) :
    remaining is c = (names c true).filter (fun i => decide (i ∉ is)) := …
```

**theorem** `Codex.FormulaPlan.pivots_cover` (proof elided · prova elidida)

```lean
theorem pivots_cover (p : CNF n) (c : Clausula n) (hc : c ∈ p) :
    (remaining (pivots p) c).length ≤ 1 := …
```

**theorem** `Codex.FormulaPlan.decided_from_formula` (proof elided · prova elidida)

```lean
theorem decided_from_formula (p : CNF n) :
    readPlan (pivots p) p = some (palavraDaFormula p) := …
```

**theorem** `Codex.FormulaPlan.no_duplicate_pivots` (proof elided · prova elidida)

```lean
theorem no_duplicate_pivots (p : CNF n) : (pivots p).Nodup := …
```

**theorem** `Codex.FormulaPlan.horn_moves_from_formula` (proof elided · prova elidida)

```lean
theorem horn_moves_from_formula (p : CNF n) :
    ∃ m ≤ 2^(pivots p).length * (2*Codex.PolinomioPorEscolha.budget
      (Codex.PolinomioPorEscolha.original p).length),
      Trace (pivots p) p (palavraDaFormula p) m := …
```

### `TGLExt.PolinomioDoPsiBit` · v412 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PolinomioDoPsiBit.lean)

**theorem** `PsiNetworks.Tape.charged_letters` (proof elided · prova elidida)

```lean
theorem charged_letters (e : Net) : (code e).length + 1 = 3 * leaves e := …
```

**theorem** `PsiNetworks.Tape.fixed_polynomial_for_networks` (proof elided · prova elidida)

> One fixed finite alphabet, one physical head and one polynomial. Each leaf
>     supplies two explicit literals and each internal node one gluing letter.
>     The existential time quantifies actual iterations of the same local step.

```lean
theorem fixed_polynomial_for_networks (e : Net) (t : ℝ) :
    ∃ steps ≤ (code e).length ^ 2 + 1, ∃ w v : Bool,
      (run steps (initial e)).mode = .done w v ∧
      (w, if v then (1 : SignType) else 0) = psibitDaFormula (cnf e) t := …
```

**theorem** `IALD.CadeiasDeBolsas.fixed_width_psibit` (proof elided · prova elidida)

> Direct correspondence to the two channels of `OPsiBitDaFormula` at every real t.
>     A true quiet flag represents sign zero.

```lean
theorem fixed_width_psibit {k : Nat} (bags : List (Bag k)) (t : ℝ) :
    ∃ w q : Bool, step^[(tape bags).length+1]
        (.reading (ready (fun _ => true) true) (tape bags)) = .stopped w q ∧
      (w, if q then (0 : SignType) else 1) = psibitDaFormula (formula bags) t := …
```

### `TGLExt.PolinomioPorEscolha` · v412 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PolinomioPorEscolha.lean)

**inductive** `Codex.PolinomioPorEscolha.Letter`

```lean
inductive Letter where
  | tick | sign (positive : Bool) | delimiter
```

**def** `Codex.PolinomioPorEscolha.spell`

```lean
def spell (l : Literal n) : List Letter := List.replicate l.var.val .tick ++ [.sign l.pos]
```

**def** `Codex.PolinomioPorEscolha.spellClause`

```lean
def spellClause (c : Clausula n) := c.flatMap spell ++ [.delimiter]
```

**def** `Codex.PolinomioPorEscolha.original`

```lean
def original (p : CNF n) := p.flatMap spellClause
```

**def** `Codex.PolinomioPorEscolha.weight`

```lean
def weight (xs : List (Fin n)) : Nat := (xs.map (fun i => i.val+1)).sum
```

**theorem** `Codex.PolinomioPorEscolha.arg_length` (proof elided · prova elidida)

```lean
theorem arg_length (i : Fin n) (s : Sym) : (arg i s).length = i.val+1 := …
```

**theorem** `Codex.PolinomioPorEscolha.args_length` (proof elided · prova elidida)

```lean
theorem args_length (xs : List (Fin n)) : (args xs).length = weight xs := …
```

**theorem** `Codex.PolinomioPorEscolha.weight_member` (proof elided · prova elidida)

```lean
theorem weight_member (xs : List (Fin n)) (i : Fin n) (h : i ∈ xs) :
    i.val+1 ≤ weight xs := …
```

**theorem** `Codex.PolinomioPorEscolha.sign_partition` (proof elided · prova elidida)

```lean
theorem sign_partition (c : Clausula n) :
    weight (names c false)+weight (names c true) = (c.flatMap spell).length := …
```

**theorem** `Codex.PolinomioPorEscolha.alternative_length` (proof elided · prova elidida)

```lean
theorem alternative_length (c : Clausula n) (r : Rule n) (hr : r ∈ alternatives c) :
    (line r).length ≤ (spellClause c).length := …
```

**theorem** `Codex.PolinomioPorEscolha.selected_length` (proof elided · prova elidida)

```lean
theorem selected_length (p : CNF n) (q : List (Rule n)) (hq : q ∈ programs p) :
    (program q).length ≤ (original p).length := …
```

**theorem** `Codex.PolinomioPorEscolha.halt_persists` (proof elided · prova elidida)

```lean
theorem halt_persists (c : Cfg) (b : Bool) (h : c.mode = .halt b) (k : Nat) :
    run k c = c := …
```

**theorem** `Codex.PolinomioPorEscolha.halt_unique` (proof elided · prova elidida)

```lean
theorem halt_unique (c : Cfg) (k j : Nat) (a b : Bool) (ha : (run k c).mode = .halt a)
    (hb : (run j c).mode = .halt b) : a = b := …
```

**def** `Codex.PolinomioPorEscolha.budget`

```lean
def budget (L : Nat) := (L+1)*(3*L+2)
```

**theorem** `Codex.PolinomioPorEscolha.budget_le` (proof elided · prova elidida)

```lean
theorem budget_le (u v : Nat) (h : u ≤ v) : budget u ≤ budget v := …
```

**theorem** `Codex.PolinomioPorEscolha.every_candidate` (proof elided · prova elidida)

> O limite vale para TODAS as escolhas: a máquina responde
>     sim ou não em função da Palavra de cada programa selecionado.

```lean
theorem every_candidate (p : CNF n) (q : List (Rule n)) (hq : q ∈ programs p) :
    ∃ T ≤ budget (original p).length,
      travel T (start q ∅) ≤ 2 * budget (original p).length ∧
      (run T (start q ∅)).mode = .halt (checkProgram q) := …
```

**theorem** `Codex.PolinomioPorEscolha.word_iff_bounded_selection` (proof elided · prova elidida)

> Exatidão existencial para CADA CNF. A máquina determinista aqui verificada
>     parte da fita do candidato q. A condição q ∈ programs p pertence à relação
>     matemática entre a entrada e a escolha; não é uma checagem gratuita da máquina.

```lean
theorem word_iff_bounded_selection (p : CNF n) :
    palavraDaFormula p = true ↔
      ∃ q ∈ programs p, (program q).length ≤ (original p).length ∧
        ∃ T ≤ budget (original p).length,
          travel T (start q ∅) ≤ 2*budget (original p).length ∧
          (run T (start q ∅)).mode = .halt true := …
```

### `TGLExt.PontePalavraVerbo` · v412 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PontePalavraVerbo.lean)

**def** `IALD.PontePalavraVerbo.oppositePair`

> Há na cláusula um literal e o seu oposto. As duas buscas só percorrem a cláusula.

```lean
def oppositePair {n : ℕ} (c : Clausula n) : Bool :=
  c.any (fun l => c.any (fun k => k.var == l.var && k.pos != l.pos))
```

**def** `IALD.PontePalavraVerbo.avoiding`

```lean
def avoiding {n : ℕ} (c : Clausula n) (i : Fin n) : Bool :=
  c.any (fun k => k.var == i && !k.pos)
```

**theorem** `IALD.PontePalavraVerbo.oppositePair_spec` (proof elided · prova elidida)

```lean
theorem oppositePair_spec {n : ℕ} (c : Clausula n) :
    oppositePair c = true ↔ ∀ x, satisfeita c x = true := …
```

**def** `IALD.PontePalavraVerbo.quiet`

```lean
def quiet {n : ℕ} (f : CNF n) : Bool := f.all oppositePair
```

**theorem** `IALD.PontePalavraVerbo.quiet_update` (proof elided · prova elidida)

```lean
theorem quiet_update {n : ℕ} (f : CNF n) (c : Clausula n) :
    quiet (c :: f) = (oppositePair c && quiet f) := …
```

**theorem** `IALD.PontePalavraVerbo.quiet_spec` (proof elided · prova elidida)

```lean
theorem quiet_spec {n : ℕ} (f : CNF n) (s : ℝ) :
    quiet f = true ↔ verboCalado (custoCNF f) s := …
```

**def** `IALD.PontePalavraVerbo.bits`

> Os dois bits de `OPsibitEACompressao` calculados da sintaxe.

```lean
def bits {n : ℕ} (f : CNF n) : Bool × Bool := (solve n f, quiet f)
```

**def** `IALD.PontePalavraVerbo.syntaxRead`

> Uma leitura sem máscara e uma por coordenada, obtidas inteiramente da sintaxe.

```lean
def syntaxRead {n : ℕ} (f : CNF n) (j : Option (Fin n)) : Bool :=
  match j with
  | none => solve n f
  | some i => solve n ([⟨i,true⟩] :: f)
```

**theorem** `IALD.PontePalavraVerbo.syntax_recovers_unique` (proof elided · prova elidida)

```lean
theorem syntax_recovers_unique {n : ℕ} (f : CNF n) (x : Fin n → Bool)
    (hx : passes f x = true) (unique : ∀ z, passes f z = true → z = x) :
    syntaxRead f none = true ∧ (fun i => syntaxRead f (some i)) = x := …
```

**theorem** `IALD.PontePalavraVerbo.bits_spec` (proof elided · prova elidida)

```lean
theorem bits_spec {n : ℕ} (f : CNF n) (s : ℝ) (hs : (n:ℝ)*Real.log 2 < s) :
    ((bits f).1 = true ↔ palavra (custoCNF f) s) ∧
    ((bits f).2 = true ↔ verboCalado (custoCNF f) s) := …
```

**theorem** `IALD.PontePalavraVerbo.bits_on_orbit` (proof elided · prova elidida)

> Representação dos bits como sinais da órbita; o ângulo é um representante.
>     Esta convenção não identifica a derivada de uma órbita com a da partição.

```lean
theorem bits_on_orbit {n : ℕ} (f : CNF n) (s : ℝ) (hs : (n:ℝ)*Real.log 2 < s) :
    ∃ θ : ℝ, ((codeAmp θ).word = 1 ↔ palavra (custoCNF f) s) ∧
      ((codeAmp θ).verb = 1 ↔ verboCalado (custoCNF f) s) ∧
      decodeAmp (codeAmp θ) = v θ := …
```

**def** `IALD.PontePalavraVerbo.unitClause`

```lean
def unitClause (p : Bool) : Clausula 1 := [⟨0,p⟩]
```

**theorem** `IALD.PontePalavraVerbo.bits_alone_not_updatable` (proof elided · prova elidida)

> Mesmo par antes, Palavra diferente depois da mesma cláusula.

```lean
theorem bits_alone_not_updatable :
    ¬ ∃ u : (Bool × Bool) → Clausula 1 → Bool × Bool,
      ∀ (f : CNF 1) c, u (bits f) c = bits (c :: f) := …
```

### `TGLExt.PrecisaoDaChave` · v412 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PrecisaoDaChave.lean)

> Cost of one specific proposal: sending the dense truth word as a
> terminating binary fraction of a turn. Both source formulas have the same
> unary spelling length. The discrimination bound is for this sequential
> wire, without access to a separate source or a seek oracle.

**abbrev** `Codex.DenseAngle.Val`

```lean
abbrev Val (w : Nat) := Fin w → Bool
```

**def** `Codex.DenseAngle.top`

```lean
def top (w : Nat) : Val w := fun _ => true
```

**def** `Codex.DenseAngle.unitPos`

```lean
def unitPos {w : Nat} (i : Fin w) : Clausula w := [⟨i,true⟩]
```

**def** `Codex.DenseAngle.units`

```lean
def units (w : Nat) : CNF w := (List.finRange w).map unitPos
```

**def** `Codex.DenseAngle.source`

```lean
def source (n : Nat) (b : Bool) : CNF (n+1) := units (n+1) ++ [[⟨0,b⟩]]
```

**theorem** `Codex.DenseAngle.units_force` (proof elided · prova elidida)

```lean
theorem units_force {w : Nat} (x : Val w) : passes (units w) x = true ↔ x = top w := …
```

**theorem** `Codex.DenseAngle.source_accepts` (proof elided · prova elidida)

```lean
theorem source_accepts (n : Nat) (b : Bool) (x : Val (n+1)) :
    passes (source n b) x = true ↔ x=top _ ∧ b=true := …
```

**theorem** `Codex.DenseAngle.source_word` (proof elided · prova elidida)

```lean
theorem source_word (n : Nat) (b : Bool) : palavraDaFormula (source n b) = b := …
```

**theorem** `Codex.DenseAngle.unit_size` (proof elided · prova elidida)

```lean
private theorem unit_size {w : Nat} (xs : List (Fin w)) :
    (original (xs.map unitPos)).length ≤ xs.length*(w+1) := …
```

**theorem** `Codex.DenseAngle.source_size` (proof elided · prova elidida)

```lean
theorem source_size (n : Nat) (b : Bool) :
    (original (source n b)).length = (original (units (n+1))).length+2 ∧
    (original (source n b)).length ≤ (n+1)*(n+2)+2 := …
```

**def** `Codex.DenseAngle.other`

```lean
noncomputable def other (w : Nat) : List (Val w) := (Finset.univ.erase (top w)).toList
```

**def** `Codex.DenseAngle.wire`

```lean
noncomputable def wire {w : Nat} (p : CNF w) : List Bool :=
  (other w ++ [top w]).map (passes p)
```

**theorem** `Codex.DenseAngle.payload` (proof elided · prova elidida)

```lean
theorem payload (n : Nat) (b : Bool) :
    wire (source n b) = List.replicate ((other (n+1)).length) false ++ [b] := …
```

**theorem** `Codex.DenseAngle.digit_count` (proof elided · prova elidida)

```lean
theorem digit_count (n : Nat) : (other (n+1)).length+1 = 2^(n+1) := …
```

**def** `Codex.DenseAngle.turn`

> A rational turn in the terminating expansion at the public word length.

```lean
def turn : List Bool → ℚ
  | [] => 0
  | b::bs => ((if b then 1 else 0) + turn bs)/2
```

**theorem** `Codex.DenseAngle.turn_pad` (proof elided · prova elidida)

```lean
private theorem turn_pad (m : Nat) (b : Bool) :
    turn (List.replicate m false ++ [b]) = (if b then 1 else 0)*(1/2:ℚ)^(m+1) := …
```

**theorem** `Codex.DenseAngle.transmitted_angle` (proof elided · prova elidida)

```lean
theorem transmitted_angle (n : Nat) (b : Bool) :
    turn (wire (source n b)) = (if b then 1 else 0)*(1/2:ℚ)^(2^(n+1)) := …
```

**theorem** `Codex.DenseAngle.same_prefix` (proof elided · prova elidida)

> Even given the common length, the observed prefixes coincide.

```lean
theorem same_prefix (n t : Nat) (bound : t < 2^(n+1)) :
    (wire (source n false)).take t = (wire (source n true)).take t := …
```

**theorem** `Codex.DenseAngle.prefix_reader_fails` (proof elided · prova elidida)

```lean
theorem prefix_reader_fails (n t : Nat) (bound : t < 2^(n+1))
    (decode : List Bool → Bool) :
    ¬ ∀ b, decode ((wire (source n b)).take t) = palavraDaFormula (source n b) := …
```

### `TGLExt.ProdutoFinito` · v412 · 23 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProdutoFinito.lean)

**abbrev** `FiniteProductCandidate.Mat`

```lean
abbrev Mat (ι : Type*) := Matrix ι ι ℂ
```

**structure** `FiniteProductCandidate.EvenTriple`

> Concrete finite represented even triple on the standard complex Hilbert space ℂ^ι.
> The star subalgebra acts by its own matrices, so the representation is faithful.

```lean
structure EvenTriple (ι : Type*) [Fintype ι] [DecidableEq ι] where
  A : StarSubalgebra ℂ (Mat ι)
  D : Mat ι
  grade : Mat ι
  selfD : Dᴴ = D
  selfGrade : gradeᴴ = grade
  gradeSq : grade * grade = 1
  odd : grade * D + D * grade = 0
  evenAction : ∀ a ∈ A, grade * a = a * grade
```

**theorem** `FiniteProductCandidate.kronMult` (proof elided · prova elidida)

```lean
private theorem kronMult (A C : Mat ι) (B F : Mat κ) :
    (A ⊗ₖ B) * (C ⊗ₖ F) = (A * C) ⊗ₖ (B * F) := …
```

**def** `FiniteProductCandidate.simpleTensors`

```lean
def simpleTensors (S : EvenTriple ι) (T : EvenTriple κ) : Set (Mat (ι × κ)) :=
  {x | ∃ a ∈ S.A, ∃ b ∈ T.A, x = a ⊗ₖ b}
```

**def** `FiniteProductCandidate.productAlgebra`

```lean
def productAlgebra (S : EvenTriple ι) (T : EvenTriple κ) :=
  StarAlgebra.adjoin ℂ (simpleTensors S T)
```

**theorem** `FiniteProductCandidate.simpleTensor_mem` (proof elided · prova elidida)

```lean
theorem simpleTensor_mem (S : EvenTriple ι) (T : EvenTriple κ)
    {a : Mat ι} {b : Mat κ} (ha : a ∈ S.A) (hb : b ∈ T.A) :
    a ⊗ₖ b ∈ productAlgebra S T := …
```

**theorem** `FiniteProductCandidate.evenAction_product` (proof elided · prova elidida)

```lean
private theorem evenAction_product (S : EvenTriple ι) (T : EvenTriple κ)
    (x : Mat (ι × κ)) (hx : x ∈ productAlgebra S T) :
    (S.grade ⊗ₖ T.grade) * x = x * (S.grade ⊗ₖ T.grade) := …
```

**def** `FiniteProductCandidate.productD`

```lean
def productD (S : EvenTriple ι) (T : EvenTriple κ) : Mat (ι × κ) :=
  S.D ⊗ₖ (1 : Mat κ) + S.grade ⊗ₖ T.D
```

**theorem** `FiniteProductCandidate.productD_self` (proof elided · prova elidida)

```lean
theorem productD_self (S : EvenTriple ι) (T : EvenTriple κ) :
    (productD S T)ᴴ = productD S T := …
```

**theorem** `FiniteProductCandidate.productD_square` (proof elided · prova elidida)

```lean
theorem productD_square (S : EvenTriple ι) (T : EvenTriple κ) :
    productD S T * productD S T = (S.D * S.D) ⊗ₖ (1 : Mat κ) + (1 : Mat ι) ⊗ₖ (T.D * T.D) := …
```

**theorem** `FiniteProductCandidate.product_grade_odd` (proof elided · prova elidida)

```lean
theorem product_grade_odd (S : EvenTriple ι) (T : EvenTriple κ) :
    (S.grade ⊗ₖ T.grade) * productD S T + productD S T * (S.grade ⊗ₖ T.grade) = 0 := …
```

**def** `FiniteProductCandidate.product`

```lean
def product (S : EvenTriple ι) (T : EvenTriple κ) : EvenTriple (ι × κ) where
  A := productAlgebra S T
  D := productD S T
  grade := S.grade ⊗ₖ T.grade
  selfD := productD_self S T
  selfGrade := by rw [conjTranspose_kronecker, S.selfGrade, T.selfGrade]
  gradeSq := by rw [kronMult, S.gradeSq, T.gradeSq, one_kronecker_one]
  odd := product_grade_odd S T
  evenAction := evenAction_product S T
```

**theorem** `FiniteProductCandidate.product_square` (proof elided · prova elidida)

```lean
theorem product_square (S : EvenTriple ι) (T : EvenTriple κ) :
    (product S T).D ^ 2 = (S.D ^ 2) ⊗ₖ (1 : Mat κ) + (1 : Mat ι) ⊗ₖ (T.D ^ 2) := …
```

**def** `FiniteProductCandidate.planeD`

> The two-dimensional finite factors have the concrete even algebra commuting with Z.

```lean
def planeD (a b : ℝ) : Mat2 := (a : ℂ) • pauliXMatrix + (b : ℂ) • pauliYMatrix
```

**def** `FiniteProductCandidate.plane`

```lean
def plane (a b : ℝ) : EvenTriple (Fin 2) where
  A := StarSubalgebra.centralizer ℂ {pauliZMatrix}
  D := planeD a b
  grade := pauliZMatrix
  selfD := by simp [planeD, pauli_x_conjTranspose, pauli_y_conjTranspose]
  selfGrade := pauli_z_conjTranspose
  gradeSq := pauli_z_square
  odd := by
    have hx := congrArg (fun M : Mat2 => (a : ℂ) • M) pauli_zx_anti
    have hy := congrArg (fun M : Mat2 => (b : ℂ) • M) pauli_zy_anti
    simp only [smul_add, smul_zero] at hx hy
    simp only [planeD, mul_add, add_mul, mul_smul_comm, smul_mul_assoc]
    calc
      _ = ((a : ℂ) • (pauliZMatrix * pauliXMatrix) + (a : ℂ) • (pauliXMatrix * pauliZMatrix)) +
          ((b : ℂ) • (pauliZMatrix * pauliYMatrix) + (b : ℂ) • (pauliYMatrix * pauliZMatrix)) := by abel
      _ = _ := by rw [hx, hy, zero_add]
  evenAction := fun x hx => ((StarSubalgebra.mem_centralizer_iff ℂ).1 hx _ (Set.mem_singleton _)).1
```

**def** `FiniteProductCandidate.changeBasis`

> The real unitary change of basis permutes the coordinates: (u,v) ↦ (u,v+u) mod 2.

```lean
def changeBasis : (Fin 2 × Fin 2) ≃ (Fin 2 × Fin 2) where
  toFun := fun p => (p.1, p.2 + p.1)
  invFun := fun p => (p.1, p.2 + p.1)
  left_inv := by rintro ⟨u,v⟩; fin_cases u <;> fin_cases v <;> rfl
  right_inv := by rintro ⟨u,v⟩; fin_cases u <;> fin_cases v <;> rfl
```

**def** `FiniteProductCandidate.inGammaBasis`

```lean
def inGammaBasis := Matrix.reindexLinearEquiv ℂ ℂ changeBasis changeBasis
```

**theorem** `FiniteProductCandidate.bit_one_add_one` (proof elided · prova elidida)

```lean
private theorem bit_one_add_one : (1 : Fin 2) + 1 = 0 := …
```

**def** `FiniteProductCandidate.productGenerator`

```lean
def productGenerator : Fin 4 → Mat4
  | 0 => pauliXMatrix ⊗ₖ (1 : Mat2)
  | 1 => pauliYMatrix ⊗ₖ (1 : Mat2)
  | 2 => pauliZMatrix ⊗ₖ pauliXMatrix
  | 3 => pauliZMatrix ⊗ₖ pauliYMatrix
```

**theorem** `FiniteProductCandidate.productGenerator_eq_gam` (proof elided · prova elidida)

```lean
theorem productGenerator_eq_gam (j : Fin 4) : inGammaBasis (productGenerator j) = gam j := …
```

**theorem** `FiniteProductCandidate.productGrade_eq_chi` (proof elided · prova elidida)

```lean
theorem productGrade_eq_chi (a b c d : ℝ) :
    inGammaBasis (product (plane a b) (plane c d)).grade = chi := …
```

**theorem** `FiniteProductCandidate.productD_is_linear_symbol` (proof elided · prova elidida)

```lean
theorem productD_is_linear_symbol (k : Fin 4 → ℝ) :
    (product (plane (k 0) (k 1)) (plane (k 2) (k 3))).D =
    ∑ j, (k j : ℂ) • productGenerator j := …
```

**theorem** `FiniteProductCandidate.productD_eq_somaGamas` (proof elided · prova elidida)

> The actual product operator equals the full symbol of the gammas in this basis.

```lean
theorem productD_eq_somaGamas (k : Fin 4 → ℝ) :
    inGammaBasis (product (plane (k 0) (k 1)) (plane (k 2) (k 3))).D = somaGamas k := …
```

### `TGLExt.ProdutoTresUm` · v412 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProdutoTresUm.lean)

**structure** `FiniteProductCandidate.ScalarOdd`

> Finite ungraded triple with the scalar algebra ℂ acting by scalar matrices.

```lean
structure ScalarOdd (ι : Type*) where
  D : Mat ι
  selfD : Dᴴ = D
```

**def** `FiniteProductCandidate.spatial`

```lean
def spatial (x y z : ℝ) : ScalarOdd (Fin 2) where
  D := planeD x y + (z : ℂ) • pauliZMatrix
  selfD := by simp [planeD, pauli_x_conjTranspose, pauli_y_conjTranspose, pauli_z_conjTranspose]
```

**def** `FiniteProductCandidate.line`

```lean
def line (t : ℝ) : ScalarOdd Unit where
  D := fun _ _ => (t : ℂ)
  selfD := by ext i j; simp
```

**theorem** `FiniteProductCandidate.kronMultAux` (proof elided · prova elidida)

```lean
private theorem kronMultAux (a c : Mat ι) (b d : Mat2) :
    (a ⊗ₖ b) * (c ⊗ₖ d) = (a*c) ⊗ₖ (b*d) := …
```

**def** `FiniteProductCandidate.oddTimesLine`

> Product of two odd scalar triples for a one-dimensional second Hilbert space.
> The identification H⊗ℂ ≃ H removes the singleton index. The auxiliary ℂ² grades
> the product. The second operator is its sole matrix entry.

```lean
def oddTimesLine (S : ScalarOdd ι) (T : ScalarOdd Unit) : EvenTriple (ι × Fin 2) where …
```

**theorem** `FiniteProductCandidate.spatial_line_eq_somaGamas` (proof elided · prova elidida)

> Literal (3+1) finite symbol: the three Pauli coefficients belong to the
> spatial odd factor; the fourth is the operator on the time line.

```lean
theorem spatial_line_eq_somaGamas (k : Fin 4 → ℝ) :
    (oddTimesLine (spatial (k 0) (k 1) (k 2)) (line (k 3))).D = somaGamas k := …
```

**theorem** `FiniteProductCandidate.spatial_line_grade_eq_chi` (proof elided · prova elidida)

```lean
theorem spatial_line_grade_eq_chi (k : Fin 4 → ℝ) :
    (oddTimesLine (spatial (k 0) (k 1) (k 2)) (line (k 3))).grade = chi := …
```

**theorem** `FiniteProductCandidate.even_odd_symbols_agree` (proof elided · prova elidida)

```lean
theorem even_odd_symbols_agree (k : Fin 4 → ℝ) :
    inGammaBasis (product (plane (k 0) (k 1)) (plane (k 2) (k 3))).D =
      (oddTimesLine (spatial (k 0) (k 1) (k 2)) (line (k 3))).D := …
```

**theorem** `FiniteProductCandidate.spatial_line_unit_direction` (proof elided · prova elidida)

```lean
theorem spatial_line_unit_direction (j : Fin 4) :
    let k : Fin 4 → ℝ := …
```

### `TGLExt.ProjecaoDaFronteira` · v412 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ProjecaoDaFronteira.lean)

**def** `Codex.FrontierProjection.extendCell`

```lean
def extendCell (F : Finset (Fin n)) (v : ↥F → Bool) : Fin n → Bool :=
  fun i => if hi : i ∈ F then v ⟨i, hi⟩ else false
```

**theorem** `Codex.FrontierProjection.restrict_extend` (proof elided · prova elidida)

```lean
theorem restrict_extend (F : Finset (Fin n)) (v : ↥F → Bool) (i : ↥F) :
    extendCell F v i = v i := …
```

**theorem** `Codex.FrontierProjection.cell_eq_fiber` (proof elided · prova elidida)

> A cell in the summary of `OResumoEPsiBit` is exactly a fiber sum.

```lean
theorem cell_eq_fiber (φ : CNF n) (t : ℝ) (j : ℕ) (v : ↥(fronteira φ j) → Bool) :
    resumo φ t j (extendCell _ v) =
      ∑ x ∈ Finset.univ.filter (fun x => leituraDaFronteira φ j x = v),
        pesoDas (φ.take j) t x := …
```

**theorem** `Codex.FrontierProjection.weighted_projection` (proof elided · prova elidida)

> Read any real weight depending only on the labeled interface from the old table.

```lean
theorem weighted_projection (φ : CNF n) (t : ℝ) (j : ℕ)
    (g : (↥(fronteira φ j) → Bool) → ℝ) :
    (∑ x : Fin n → Bool, pesoDas (φ.take j) t x * g (leituraDaFronteira φ j x)) =
      ∑ v, resumo φ t j (extendCell _ v) * g v := …
```

**theorem** `Codex.FrontierProjection.total_projection` (proof elided · prova elidida)

```lean
theorem total_projection (φ : CNF n) (t : ℝ) (j : ℕ) :
    particao (custoCNF (φ.take j)) t =
      ∑ v : ↥(fronteira φ j) → Bool, resumo φ t j (extendCell (fronteira φ j) v) := …
```

**theorem** `Codex.FrontierProjection.append_supported_clause` (proof elided · prova elidida)

> Total after one clause when its variables are all on the old frontier.

```lean
theorem append_supported_clause (φ : CNF n) (t : ℝ) (j : ℕ) (C : Clausula n)
    (h : varsClausula C ⊆ fronteira φ j) :
    particao (custoCNF (φ.take j ++ [C])) t =
      ∑ v : ↥(fronteira φ j) → Bool, resumo φ t j (extendCell (fronteira φ j) v) *
        fator C t (extendCell (fronteira φ j) v) := …
```

### `TGLExt.PsiBitNaFronteira` · v412 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PsiBitNaFronteira.lean)

> A finite four-letter implementation for decision; an exact weighted contraction is
> a separate mathematical identity. No real operation is used by the discrete reader.

**inductive** `IALD.PsiBitNaFronteira.Letter`

```lean
inductive Letter | neither | left | right | both deriving DecidableEq, Repr
```

**def** `IALD.PsiBitNaFronteira.encode`

```lean
def encode : Bool → Bool → Letter
  | false, false => .neither
  | true, false => .left
  | false, true => .right
  | true, true => .both
```

**def** `IALD.PsiBitNaFronteira.bits`

```lean
def bits : Letter → Bool × Bool
  | .neither => (false,false)
  | .left => (true,false)
  | .right => (false,true)
  | .both => (true,true)
```

**theorem** `IALD.PsiBitNaFronteira.bits_encode` (proof elided · prova elidida)

```lean
@[simp] theorem bits_encode (a b : Bool) : bits (encode a b) = (a,b) := …
```

**def** `IALD.PsiBitNaFronteira.amplitude`

> A concrete amplitude on the canonical unit orbit for each letter.
> Its positive squared first coordinate is always 9/25; only the signs vary.

```lean
noncomputable def amplitude (a : Letter) : ℝ × ℝ :=
  (if (bits a).1 then 3/5 else -(3/5), if (bits a).2 then 4/5 else -(4/5))
```

**theorem** `IALD.PsiBitNaFronteira.canonical_reading` (proof elided · prova elidida)

```lean
theorem canonical_reading (a : Letter) :
    ∃ θ : ℝ, v θ = amplitude a ∧
      (codeAmp θ).word = bitSign (bits a).1 ∧
      (codeAmp θ).verb = bitSign (bits a).2 ∧
      (codeAmp θ).weight = 9/25 ∧ decodeAmp (codeAmp θ) = amplitude a := …
```

**def** `IALD.PsiBitNaFronteira.accepts`

```lean
def accepts : Letter → Bool
  | .neither => false
  | _ => true
```

**theorem** `IALD.PsiBitNaFronteira.accepts_encode` (proof elided · prova elidida)

```lean
@[simp] theorem accepts_encode (a b : Bool) : accepts (encode a b) = (a || b) := …
```

**def** `IALD.PsiBitNaFronteira.testRow`

```lean
def testRow {n} (s t : Finset (Fin n)) (c : Clausula n) (old : List (Assignment n))
    (target x : Assignment n) : Bool :=
  lookup s old x && satisfeita c x && agrees t x target
```

**theorem** `IALD.PsiBitNaFronteira.testRow_congr` (proof elided · prova elidida)

```lean
private theorem testRow_congr {n} (s t : Finset (Fin n)) (c : Clausula n)
    (old : List (Assignment n)) (target x y : Assignment n)
    (h : agree (bag s t c) x y) : testRow s t c old target x = testRow s t c old target y := …
```

**def** `IALD.PsiBitNaFronteira.letterAt`

> Both branches use exactly the same outside assignment z and new-row target u.

```lean
def letterAt {n} (s t : Finset (Fin n)) (c : Clausula n) (old : List (Assignment n))
    (u z : Assignment n) (i : Fin n) : Letter :=
  encode (testRow s t c old u (Function.update z i false))
         (testRow s t c old u (Function.update z i true))
```

**def** `IALD.PsiBitNaFronteira.visitPairs`

```lean
def visitPairs {n} (s t : Finset (Fin n)) (c : Clausula n) (old : List (Assignment n))
    (u : Assignment n) (i : Fin n) : Bool :=
  (cells ((bag s t c).erase i)).any (fun z => accepts (letterAt s t c old u z i))
```

**theorem** `IALD.PsiBitNaFronteira.visitPairs_spec` (proof elided · prova elidida)

```lean
theorem visitPairs_spec {n} (s t : Finset (Fin n)) (c : Clausula n) (old : List (Assignment n))
    (u : Assignment n) (i : Fin n) :
    visitPairs s t c old u i = true ↔ ∃ x, testRow s t c old u x = true := …
```

**def** `IALD.PsiBitNaFronteira.pairedAdvance`

```lean
def pairedAdvance {n} (s t : Finset (Fin n)) (c : Clausula n) (old : List (Assignment n)) :
    List (Assignment n) :=
  match c with
  | [] => []
  | l :: tail => (cells t).filter (fun u => visitPairs s t (l :: tail) old u l.var)
```

**theorem** `IALD.PsiBitNaFronteira.pairedAdvance_eq` (proof elided · prova elidida)

```lean
theorem pairedAdvance_eq {n} (s t : Finset (Fin n)) (c : Clausula n) (old : List (Assignment n)) :
    pairedAdvance s t c old = advance s t c old := …
```

**def** `IALD.PsiBitNaFronteira.pairedScan`

```lean
def pairedScan {n} (p : CNF n) (old : List (Assignment n)) : CNF n → List (Assignment n)
  | [] => old
  | c :: rest => pairedScan (p ++ [c])
      (pairedAdvance (boundary p (c :: rest)) (boundary (p ++ [c]) rest) c old) rest
```

**theorem** `IALD.PsiBitNaFronteira.pairedScan_eq` (proof elided · prova elidida)

```lean
theorem pairedScan_eq {n} (p rest : CNF n) (old : List (Assignment n)) :
    pairedScan p old rest = scan p old rest := …
```

**def** `IALD.PsiBitNaFronteira.word`

```lean
def word {n} (φ : CNF n) : Bool := lookup ∅ (pairedScan [] [zero] φ) zero
```

**theorem** `IALD.PsiBitNaFronteira.same_assignment_controls` (proof elided · prova elidida)

> The same x must extend across clauses. These are kernel reductions of the finite reader.

```lean
theorem same_assignment_controls :
    word ([[⟨0,true⟩],[⟨0,false⟩]] : CNF 1) = false ∧
    word ([[⟨0,true⟩,⟨1,true⟩],[⟨0,false⟩]] : CNF 2) = true ∧
    word ([[]] : CNF 0) = false ∧ word ([] : CNF 0) = true := …
```

**theorem** `IALD.PsiBitNaFronteira.word_spec` (proof elided · prova elidida)

```lean
theorem word_spec {n} (φ : CNF n) (s : ℝ) (hs : (n:ℝ)*Real.log 2 < s) :
    word φ = true ↔ TGLExt.OPsibitEACompressao.palavra (custoCNF φ) s := …
```

**theorem** `IALD.PsiBitNaFronteira.contexts_per_row` (proof elided · prova elidida)

> Per output candidate in a nonempty clause, each visited context has two branches;
> the routine may short-circuit. The allocated list of contexts has this exact length.

```lean
theorem contexts_per_row {n} (s t : Finset (Fin n)) (l : Literal n) (c : Clausula n) :
    2 * (cells ((bag s t (l :: c)).erase l.var)).length = 2 ^ (bag s t (l :: c)).card := …
```

**def** `IALD.PsiBitNaFronteira.jointValue`

> For exact weighted contraction, the two alternatives are paired in the SAME
> separator context; a future continuation is applied to the corresponding branch.

```lean
noncomputable def jointValue (code : IALD.ParPonderado.Reading) (future : ℝ × ℝ) : ℝ :=
  let w := IALD.ParPonderado.unpack code
  w.1 * future.1 + w.2 * future.2
```

**theorem** `IALD.PsiBitNaFronteira.weighted_pair_exact` (proof elided · prova elidida)

```lean
theorem weighted_pair_exact (w future : ℝ × ℝ) (h : 0 < w.1) :
    jointValue (IALD.ParPonderado.pack w) future = w.1 * future.1 + w.2 * future.2 := …
```

**theorem** `IALD.PsiBitNaFronteira.kimi_weight_pair` (proof elided · prova elidida)

```lean
theorem kimi_weight_pair {n} (p f : CNF (n+1)) (t : ℝ) (z : Fin n → Bool) :
    let x := …
```

### `TGLExt.Reagrupar` · v412 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Reagrupar.lean)

**abbrev** `Codex.FrontierUpdate.Assignment`

```lean
abbrev Assignment (n : ℕ) := Fin n → Bool
```

**abbrev** `Codex.FrontierUpdate.Cells`

```lean
abbrev Cells {n : ℕ} (D : Finset (Fin n)) := ↥D → Bool
```

**def** `Codex.FrontierUpdate.readAt`

```lean
def readAt (D : Finset (Fin n)) (x : Assignment n) : Cells D := fun i => x i
```

**def** `Codex.FrontierUpdate.fiber`

```lean
noncomputable def fiber (D : Finset (Fin n)) (u : Assignment n) (w : Assignment n → ℝ) : ℝ := by
  classical
  exact ∑ x ∈ Finset.univ.filter (fun x => ∀ i ∈ D, x i = u i), w x
```

**theorem** `Codex.FrontierUpdate.fiber_resumo` (proof elided · prova elidida)

```lean
theorem fiber_resumo (φ : CNF n) (t : ℝ) (j : ℕ) (u : Assignment n) :
    fiber (fronteira φ j) u (pesoDas (φ.take j) t) = resumo φ t j u := …
```

**theorem** `Codex.FrontierUpdate.read_extend` (proof elided · prova elidida)

```lean
theorem read_extend (D : Finset (Fin n)) (v : Cells D) :
    readAt D (extendCell D v) = v := …
```

**theorem** `Codex.FrontierUpdate.readAt_eq_iff` (proof elided · prova elidida)

```lean
theorem readAt_eq_iff (D : Finset (Fin n)) (x y : Assignment n) :
    readAt D x = readAt D y ↔ ∀ i ∈ D, x i = y i := …
```

**theorem** `Codex.FrontierUpdate.regroup` (proof elided · prova elidida)

> A weighted marginal after erasing labels outside G. All factors are constant on D-cells.

```lean
theorem regroup (D G : Finset (Fin n)) (hGD : G ⊆ D) (u : Assignment n)
    (w f : Assignment n → ℝ)
    (hf : ∀ x y, (∀ i ∈ D, x i = y i) → f x = f y) :
    fiber G u (fun x => w x * f x) =
      ∑ z ∈ Finset.univ.filter (fun z : Cells D => readAt G (extendCell D z) = readAt G u),
        fiber D (extendCell D z) w * f (extendCell D z) := …
```

**theorem** `Codex.FrontierUpdate.vars_append` (proof elided · prova elidida)

```lean
private theorem vars_append (p r : CNF n) :
    varsDas (p ++ r) = varsDas p ∪ varsDas r := …
```

**def** `Codex.FrontierUpdate.bag`

```lean
def bag (φ : CNF n) (j : ℕ) (C : Clausula n) := fronteira φ j ∪ varsClausula C
```

**theorem** `Codex.FrontierUpdate.cut_support` (proof elided · prova elidida)

> Every new frontier label comes either from the old frontier or the clause. The extra bag
> labels do not occur in the prefix. These are consequences of the actual syntax of the formula.

```lean
theorem cut_support (φ : CNF n) (j : ℕ) (hj : j < φ.length) :
    let C := …
```

### `TGLExt.RedeComoCNF` · v412 · 24 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RedeComoCNF.lean)

> Real CNF over numbered variables. Two fixed terminal indices and one fresh
> index per series node; parallel subtrees share endpoints, never internal indices.
> The numbering and both directions of witness transport are computable.

**def** `IALD.RedeComoCNF.joints`

```lean
def joints : Net → Nat
  | .clause _ _ => 0
  | .series l r => (joints l + joints r) + 1
  | .parallel l r => joints l + joints r
```

**def** `IALD.RedeComoCNF.leaves`

```lean
def leaves : Net → Nat
  | .clause _ _ => 1
  | .series l r | .parallel l r => leaves l + leaves r
```

**def** `IALD.RedeComoCNF.leftIndex`

```lean
private def leftIndex (n : Nat) {m : Nat} (i : Fin m) := Fin.castAdd n i
```

**def** `IALD.RedeComoCNF.rightIndex`

```lean
private def rightIndex (m : Nat) {n : Nat} (i : Fin n) := Fin.natAdd m i
```

**def** `IALD.RedeComoCNF.label`

```lean
def label {k : Nat} (p : Lit) (a b : Fin k) : Literal k :=
  ⟨if p.right then b else a,p.sign⟩
```

**def** `IALD.RedeComoCNF.emit`

```lean
def emit {k : Nat} : (e : Net) → Fin k → Fin k → (Fin (joints e) → Fin k) → CNF k
  | .clause p q, a,b,_ => [[label p a b,label q a b]]
  | .series l r, a,b,h =>
    let m := h (0 : Fin (joints l + joints r + 1))
    emit l a m (fun i => h (leftIndex (joints r) i).succ) ++
    emit r m b (fun i => h (rightIndex (joints l) i).succ)
  | .parallel l r, a,b,h =>
    emit l a b (fun i => h (leftIndex (joints r) i)) ++
    emit r a b (fun i => h (rightIndex (joints l) i))
```

**def** `IALD.RedeComoCNF.cnf`

```lean
def cnf (e : Net) : CNF (joints e + 2) := emit e 0 1 (fun i => i.succ.succ)
```

**def** `IALD.RedeComoCNF.unpack`

```lean
def unpack : (e : Net) → (Fin (joints e) → Bool) → Witness e
  | .clause _ _, _ => ()
  | .series l r, x =>
    (x (0 : Fin (joints l + joints r + 1)), unpack l (fun i => x (leftIndex (joints r) i).succ),
      unpack r (fun i => x (rightIndex (joints l) i).succ))
  | .parallel l r, x =>
    (unpack l (fun i => x (leftIndex (joints r) i)),
     unpack r (fun i => x (rightIndex (joints l) i)))
```

**def** `IALD.RedeComoCNF.pack`

```lean
def pack : (e : Net) → Witness e → Fin (joints e) → Bool
  | .clause _ _, _ => Fin.elim0
  | .series l r, w => Fin.cases w.1 (Fin.append (pack l w.2.1) (pack r w.2.2))
  | .parallel l r, w => Fin.append (pack l w.1) (pack r w.2)
```

**theorem** `IALD.RedeComoCNF.witness_roundtrip` (proof elided · prova elidida)

```lean
theorem witness_roundtrip (e : Net) (w : Witness e) : unpack e (pack e w) = w := …
```

**def** `IALD.RedeComoCNF.evaluate`

```lean
def evaluate {k : Nat} (p : CNF k) (x : Fin k → Bool) := p.all (fun c => satisfeita c x)
```

**theorem** `IALD.RedeComoCNF.eval_append` (proof elided · prova elidida)

```lean
private theorem eval_append {k : Nat} (f g : CNF k) (x : Fin k → Bool) :
    evaluate (f ++ g) x = (evaluate f x && evaluate g x) := …
```

**theorem** `IALD.RedeComoCNF.label_read` (proof elided · prova elidida)

```lean
private theorem label_read {k : Nat} (p : Lit) (a b : Fin k) (x : Fin k → Bool) :
    (label p a b).vale x = p.read (x a) (x b) := …
```

**theorem** `IALD.RedeComoCNF.emit_spec` (proof elided · prova elidida)

```lean
theorem emit_spec {k : Nat} (e : Net) (a b : Fin k) (h : Fin (joints e) → Fin k)
    (x : Fin k → Bool) :
    evaluate (emit e a b h) x = value e (x a) (x b) (unpack e (fun i => x (h i))) := …
```

**def** `IALD.RedeComoCNF.assignment`

```lean
def assignment (e : Net) (a b : Bool) (w : Witness e) : Fin (joints e + 2) → Bool :=
  Fin.cases a (Fin.cases b (pack e w))
```

**theorem** `IALD.RedeComoCNF.cnf_witness` (proof elided · prova elidida)

```lean
theorem cnf_witness (e : Net) (a b : Bool) (w : Witness e) :
    evaluate (cnf e) (assignment e a b w) = value e a b w := …
```

**theorem** `IALD.RedeComoCNF.all_values` (proof elided · prova elidida)

```lean
theorem all_values (e : Net) (z : Bool) :
    result (summary e) z = true ↔ ∃ x, evaluate (cnf e) x = z := …
```

**theorem** `IALD.RedeComoCNF.cost_zero` (proof elided · prova elidida)

```lean
private theorem cost_zero {k : Nat} (p : CNF k) (x : Fin k → Bool) :
    custoCNF p x = 0 ↔ evaluate p x = true := …
```

**theorem** `IALD.RedeComoCNF.network_word` (proof elided · prova elidida)

```lean
theorem network_word (e : Net) :
    result (summary e) true = palavraDaFormula (cnf e) := …
```

**theorem** `IALD.RedeComoCNF.network_verb` (proof elided · prova elidida)

```lean
theorem network_verb (e : Net) (t : ℝ) :
    result (summary e) false = true ↔ verboDaFormula (cnf e) t = 1 := …
```

**theorem** `IALD.RedeComoCNF.network_psibit` (proof elided · prova elidida)

```lean
theorem network_psibit (e : Net) (t : ℝ) :
    (result (summary e) true, if result (summary e) false then (1 : SignType) else 0) =
      psibitDaFormula (cnf e) t := …
```

**theorem** `IALD.RedeComoCNF.emit_size` (proof elided · prova elidida)

```lean
private theorem emit_size {k : Nat} (e : Net) (a b : Fin k) (h : Fin (joints e) → Fin k) :
    (emit e a b h).length = leaves e ∧ ∀ c ∈ emit e a b h, c.length = 2 := …
```

**theorem** `IALD.RedeComoCNF.variables_bound` (proof elided · prova elidida)

```lean
theorem variables_bound (e : Net) : joints e + 1 ≤ leaves e := …
```

**theorem** `IALD.RedeComoCNF.cnf_size` (proof elided · prova elidida)

```lean
theorem cnf_size (e : Net) :
    (cnf e).length = leaves e ∧ (∀ c ∈ cnf e, c.length = 2) ∧ joints e + 2 ≤ leaves e + 1 := …
```

### `TGLExt.RedesDeCadeias` · v412 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/RedesDeCadeias.lean)

**structure** `PsiNetworks.Lit`

```lean
structure Lit where
  right : Bool
  sign : Bool
  deriving Repr, DecidableEq, Fintype
```

**def** `PsiNetworks.Lit.read`

```lean
def Lit.read (l : Lit) (a b : Bool) : Bool := (if l.right then b else a) == l.sign
```

**inductive** `PsiNetworks.Net`

> Two-terminal clause networks. Series introduces one fresh Boolean junction.
>     Parallel identifies the two exterior terminals and keeps the interiors disjoint.

```lean
inductive Net where
  | clause (first second : Lit)
  | series (left right : Net)
  | parallel (left right : Net)
  deriving Repr
```

**def** `PsiNetworks.Witness`

```lean
def Witness : Net → Type
  | .clause _ _ => Unit
  | .series l r => Bool × Witness l × Witness r
  | .parallel l r => Witness l × Witness r
```

**def** `PsiNetworks.value`

```lean
def value (e : Net) (a b : Bool) : Witness e → Bool :=
  match e with
  | .clause p q => fun _ => p.read a b || q.read a b
  | .series l r => fun w => value l a w.1 w.2.1 && value r w.1 b w.2.2
  | .parallel l r => fun w => value l a b w.1 && value r a b w.2
```

**abbrev** `PsiNetworks.Table`

```lean
abbrev Table := Bool → Bool → Bool → Bool
```

**def** `PsiNetworks.anyBit`

```lean
def anyBit (f : Bool → Bool) : Bool := f false || f true
```

**theorem** `PsiNetworks.anyBit_spec` (proof elided · prova elidida)

```lean
theorem anyBit_spec (f : Bool → Bool) : anyBit f = true ↔ ∃ s, f s = true := …
```

**def** `PsiNetworks.atom`

```lean
def atom (p q : Lit) : Table := fun a b z => ((p.read a b || q.read a b) == z)
```

**def** `PsiNetworks.meet`

```lean
def meet (f g : Bool → Bool) (z : Bool) : Bool :=
  anyBit fun u => anyBit fun v => f u && g v && ((u && v) == z)
```

**def** `PsiNetworks.combine`

```lean
def combine (serial : Bool) (f g : Table) : Table := fun a b z =>
  if serial then anyBit (fun m => meet (f a m) (g m b) z)
  else meet (f a b) (g a b) z
```

**def** `PsiNetworks.summary`

```lean
def summary : Net → Table
  | .clause p q => atom p q
  | .series l r => combine true (summary l) (summary r)
  | .parallel l r => combine false (summary l) (summary r)
```

**theorem** `PsiNetworks.meet_spec` (proof elided · prova elidida)

```lean
theorem meet_spec {A B : Type} (f : A → Bool) (g : B → Bool)
    (s t : Bool → Bool) (hs : ∀ u, s u = true ↔ ∃ x, f x = u)
    (ht : ∀ v, t v = true ↔ ∃ y, g y = v) (z : Bool) :
    meet s t z = true ↔ ∃ x y, (f x && g y) = z := …
```

**theorem** `PsiNetworks.summary_spec` (proof elided · prova elidida)

```lean
theorem summary_spec (e : Net) (a b z : Bool) :
    summary e a b z = true ↔ ∃ w, value e a b w = z := …
```

**def** `PsiNetworks.result`

```lean
def result (t : Table) (z : Bool) : Bool := anyBit fun a => anyBit fun b => t a b z
```

**theorem** `PsiNetworks.result_spec` (proof elided · prova elidida)

```lean
theorem result_spec (e : Net) (z : Bool) :
    result (summary e) z = true ↔ ∃ a b w, value e a b w = z := …
```

### `TGLExt.ReguaNaFita` · v412 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ReguaNaFita.lean)

> Four fixed read-only-input scans, using the unary-address work head of
> TwoSweeps. A work cell stores two bits: occupied and required value. The
> shared names never become an input mask. A branch retains its first
> contradiction. Four initially blank work tracks avoid a reset of a used
> track; input rewinds between the four branch passes are charged.

**abbrev** `Codex.NamedBank.Control`

```lean
abbrev Control := Option Bool × Bool
```

**def** `Codex.NamedBank.stored`

```lean
def stored (c : Cell) (v : Bool) := {c with seenPos := true, seenNeg := v}
```

**def** `Codex.NamedBank.agrees`

```lean
def agrees (c : Cell) (v : Bool) := !c.seenPos || (c.seenNeg == v)
```

**def** `Codex.NamedBank.program`

```lean
def program (u v : Bool) : Op Control :=
  ⟨fun zero sign _ c st => match st.1 with
    | none => (c,some ((if zero then u else v) != sign),st.2)
    | some hot => if hot then (stored c sign,none,st.2 && agrees c sign)
                  else (c,none,st.2),
    fun st => (none,st.2)⟩
```

**def** `Codex.NamedBank.fits`

```lean
def fits (t : Bank) (f : Nat → Bool) := ∀ j, (t j).seenPos=true → f j = (t j).seenNeg
```

**def** `Codex.NamedBank.admits`

```lean
def admits (t : Bank) (ok : Bool) (f : Nat → Bool) := ok=true ∧ fits t f
```

**theorem** `Codex.NamedBank.insert_spec` (proof elided · prova elidida)

```lean
private theorem insert_spec (t : Bank) (ok : Bool) (j : Nat) (bit : Bool) (f : Nat → Bool) :
    admits (Function.update t j (stored (t j) bit)) (ok && agrees (t j) bit) f ↔
      admits t ok f ∧ f j=bit := …
```

**def** `Codex.NamedBank.endRow`

```lean
private def endRow (u v : Bool) (t : Bank) (ok : Bool) (r : Row n) : St Control :=
  if forced u v r then
    ⟨Function.update t r.name.val (stored (t r.name.val) r.sign),
      (none,ok && agrees (t r.name.val) r.sign),true,0⟩
  else ⟨t,(none,ok),true,0⟩
```

**theorem** `Codex.NamedBank.one` (proof elided · prova elidida)

```lean
private theorem one (a b : Fin n) (ha : a.val=0) (hb : 0<b.val) (u v : Bool)
    (s : St Control) (hs : s.control.1=none) (r : Row n) :
    finish (program u v) (lits (program u v) (clause a b r) s) =
      endRow u v s.bank s.control.2 r := …
```

**theorem** `Codex.NamedBank.end_none` (proof elided · prova elidida)

```lean
private theorem end_none (u v : Bool) (t : Bank) (ok : Bool) (r : Row n) :
    (endRow u v t ok r).control.1 = none := …
```

**theorem** `Codex.NamedBank.end_spec` (proof elided · prova elidida)

```lean
private theorem end_spec (u v : Bool) (t : Bank) (ok : Bool) (r : Row n) (f : Nat → Bool) :
    let s := …
```

**theorem** `Codex.NamedBank.accumulated` (proof elided · prova elidida)

```lean
private theorem accumulated (a b : Fin n) (ha : a.val=0) (hb : 0<b.val) (u v : Bool)
    (rs : List (Row n)) (s : St Control) (hs : s.control.1=none) (f : Nat → Bool) :
    admits (clauses (program u v) (formula a b rs) s).bank
      (clauses (program u v) (formula a b rs) s).control.2 f ↔ admits s.bank s.control.2 f ∧
      ∀ r ∈ rs, forced u v r=true → f r.name.val=r.sign := …
```

**def** `Codex.NamedBank.initial`

```lean
def initial : St Control := start emptyBank (none,true)
```

**def** `Codex.NamedBank.state`

```lean
def state (u v : Bool) (w : List Letter) := scan (program u v) w initial
```

**def** `Codex.NamedBank.branch`

```lean
def branch (u v : Bool) (w : List Letter) := (state u v w).control.2
```

**theorem** `Codex.NamedBank.obligations` (proof elided · prova elidida)

```lean
theorem obligations (a b : Fin n) (ha : a.val=0) (hb : 0<b.val) (u v : Bool) (rs : List (Row n)) :
    branch u v (original (formula a b rs))=true ↔
      ∃ f : Nat → Bool, ∀ r ∈ rs, forced u v r=true → f r.name.val=r.sign := …
```

**theorem** `Codex.NamedBank.evaluates` (proof elided · prova elidida)

```lean
private theorem evaluates (a b : Fin n) (rs : List (Row n)) (u v : Bool) (x : Fin n → Bool)
    (xa : x a=u) (xb : x b=v) :
    passes (formula a b rs) x=true ↔ ∀ r ∈ rs, forced u v r=true → x r.name=r.sign := …
```

**theorem** `Codex.NamedBank.branch_exact` (proof elided · prova elidida)

```lean
theorem branch_exact (a b : Fin n) (ha : a.val=0) (hb : 0<b.val) (rs : List (Row n))
    (fresh : ∀ r ∈ rs, r.name≠a ∧ r.name≠b) (u v : Bool) :
    branch u v (original (formula a b rs))=true ↔
      ∃ x : Fin n → Bool, x a=u ∧ x b=v ∧ passes (formula a b rs) x=true := …
```

**structure** `Codex.NamedBank.Output`

```lean
structure Output where
  table : ChainTape.Table
  moves : Nat
```

**def** `Codex.NamedBank.cost`

```lean
def cost (u v : Bool) (w : List Letter) := travel (program u v) w initial
```

**def** `Codex.NamedBank.read`

```lean
def read (w : List Letter) : Output :=
  let a := returned w
  let b := returned a.1
  let c := returned b.1
  ⟨((branch false false w,branch false true a.1),(branch true false b.1,branch true true c.1)),
   cost false false w + a.2 + cost false true a.1 + b.2 +
     cost true false b.1 + c.2 + cost true true c.1⟩
```

**theorem** `Codex.NamedBank.four_branch_moves` (proof elided · prova elidida)

```lean
theorem four_branch_moves (w : List Letter) : (read w).moves ≤ 15*w.length := …
```

**theorem** `Codex.NamedBank.contents_and_moves` (proof elided · prova elidida)

```lean
theorem contents_and_moves (a b : Fin n) (ha : a.val=0) (hb : 0<b.val)
    (rs : List (Row n)) (fresh : ∀ r ∈ rs, r.name≠a ∧ r.name≠b) :
    let w := …
```

**theorem** `Codex.NamedBank.stays_home` (proof elided · prova elidida)

```lean
private theorem stays_home (u v : Bool) (a b : Fin n) (rs : List (Row n))
    (s : St Control) (h : s.head=0) :
    (clauses (program u v) (formula a b rs) s).head=0 := …
```

**theorem** `Codex.NamedBank.exact_movements` (proof elided · prova elidida)

```lean
theorem exact_movements (a b : Fin n) (rs : List (Row n)) :
    let w := …
```


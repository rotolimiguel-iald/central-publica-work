<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 109 of 138 · parte 109 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_108.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_110.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.CruzamentosUniversais` · v412 · 57 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CruzamentosUniversais.lean)

> Linear padding from every flat CNF to one whose every clause crosses two
> predefined pairs. The pair convention is exactly the two-block numbering of
> ParesIndependentes. Two fresh left coordinates (0 and 1) lie in different
> pairs. The remaining original labels are shifted by two; the right copy
> provides the partners and is unconstrained.

**abbrev** `IALD.CruzamentosUniversais.width`

```lean
abbrev width (n : Nat) := (n+2)+(n+2)
```

**abbrev** `IALD.CruzamentosUniversais.Env`

```lean
abbrev Env (n : Nat) := Fin n → Bool
```

**def** `IALD.CruzamentosUniversais.a`

```lean
def a (n : Nat) : Fin (width n) := (0 : Fin (n+2)).castAdd (n+2)
```

**def** `IALD.CruzamentosUniversais.b`

```lean
def b (n : Nat) : Fin (width n) := (0 : Fin (n+1)).succ.castAdd (n+2)
```

**def** `IALD.CruzamentosUniversais.shift`

```lean
def shift {n} (i : Fin n) : Fin (width n) := i.succ.succ.castAdd (n+2)
```

**def** `IALD.CruzamentosUniversais.liftLit`

```lean
def liftLit {n} (l : Literal n) : Literal (width n) := ⟨shift l.var,l.pos⟩
```

**def** `IALD.CruzamentosUniversais.pad`

```lean
def pad {n} (c : Clausula n) : Clausula (width n) :=
  ⟨a n,true⟩ :: ⟨b n,true⟩ :: c.map liftLit
```

**def** `IALD.CruzamentosUniversais.guardClause`

```lean
def guardClause (n : Nat) (p q : Bool) : Clausula (width n) :=
  [⟨a n,p⟩,⟨b n,q⟩]
```

**def** `IALD.CruzamentosUniversais.guards`

```lean
def guards (n : Nat) : CNF (width n) :=
  [guardClause n false false,guardClause n false true,guardClause n true false]
```

**def** `IALD.CruzamentosUniversais.translate`

```lean
def translate {n} (p : CNF n) : CNF (width n) := p.map pad ++ guards n
```

**def** `IALD.CruzamentosUniversais.pair`

> A literal's pair index ignores which side it uses. Both halves use the
> same numbering, as in the flat recognizer of ParesIndependentes.

```lean
def pair {k} (l : Literal (k+k)) := (ParesIndependentes.splitLit l).1
```

**def** `IALD.CruzamentosUniversais.crosses`

```lean
def crosses {k} (c : Clausula (k+k)) :=
  ∃ l ∈ c, ∃ r ∈ c, pair l ≠ pair r
```

**theorem** `IALD.CruzamentosUniversais.distinct_pairs` (proof elided · prova elidida)

```lean
private theorem distinct_pairs (n : Nat) (p q : Bool) :
    pair (⟨a n,p⟩ : Literal (width n)) ≠ pair (⟨b n,q⟩ : Literal (width n)) := …
```

**theorem** `IALD.CruzamentosUniversais.first_two` (proof elided · prova elidida)

```lean
private theorem first_two {n} (p q : Bool) (rest : Clausula (width n)) :
    crosses (⟨a n,p⟩ :: ⟨b n,q⟩ :: rest) := …
```

**theorem** `IALD.CruzamentosUniversais.every_clause_crosses` (proof elided · prova elidida)

```lean
theorem every_clause_crosses {n} (p : CNF n) (c : Clausula (width n)) (hc : c ∈ translate p) :
    crosses c := …
```

**def** `IALD.CruzamentosUniversais.projectEnv`

```lean
def projectEnv {n} (z : Env (width n)) : Env n := fun i => z (shift i)
```

**def** `IALD.CruzamentosUniversais.extendEnv`

```lean
def extendEnv {n} (x : Env n) : Env (width n) :=
  Fin.append (Fin.cases false (Fin.cases false x)) (fun _ => false)
```

**theorem** `IALD.CruzamentosUniversais.extend_a` (proof elided · prova elidida)

```lean
@[simp] theorem extend_a {n} (x : Env n) : extendEnv x (a n) = false := …
```

**theorem** `IALD.CruzamentosUniversais.extend_b` (proof elided · prova elidida)

```lean
@[simp] theorem extend_b {n} (x : Env n) : extendEnv x (b n) = false := …
```

**theorem** `IALD.CruzamentosUniversais.project_extend` (proof elided · prova elidida)

```lean
@[simp] theorem project_extend {n} (x : Env n) : projectEnv (extendEnv x) = x := …
```

**theorem** `IALD.CruzamentosUniversais.guarded` (proof elided · prova elidida)

```lean
theorem guarded {n} (z : Env (width n)) :
    passes (guards n) z = true ↔ z (a n) = false ∧ z (b n) = false := …
```

**theorem** `IALD.CruzamentosUniversais.pad_boolean` (proof elided · prova elidida)

```lean
theorem pad_boolean {n} (c : Clausula n) (z : Env (width n))
    (ha : z (a n) = false) (hb : z (b n) = false) :
    satisfeita (pad c) z = satisfeita c (projectEnv z) := …
```

**theorem** `IALD.CruzamentosUniversais.all_padded` (proof elided · prova elidida)

```lean
private theorem all_padded {n} (p : CNF n) (z : Env (width n))
    (ha : z (a n) = false) (hb : z (b n) = false) :
    passes (p.map pad) z = passes p (projectEnv z) := …
```

**theorem** `IALD.CruzamentosUniversais.witness_exact` (proof elided · prova elidida)

```lean
theorem witness_exact {n} (p : CNF n) (z : Env (width n)) :
    passes (translate p) z = true ↔
      z (a n) = false ∧ z (b n) = false ∧ passes p (projectEnv z) = true := …
```

**theorem** `IALD.CruzamentosUniversais.word_preserved` (proof elided · prova elidida)

```lean
theorem word_preserved {n} (p : CNF n) :
    palavraDaFormula (translate p) = palavraDaFormula p := …
```

**theorem** `IALD.CruzamentosUniversais.clause_count` (proof elided · prova elidida)

```lean
theorem clause_count {n} (p : CNF n) : (translate p).length = p.length+3 := …
```

**inductive** `IALD.CruzamentosUniversais.Mark`

```lean
inductive Mark | tick | headerEnd | sign (b : Bool) | clauseEnd
```

**def** `IALD.CruzamentosUniversais.emitLit`

```lean
def emitLit {n} (l : Literal n) : List Mark := List.replicate l.var.val .tick ++ [.sign l.pos]
```

**def** `IALD.CruzamentosUniversais.emitClause`

```lean
def emitClause {n} (c : Clausula n) : List Mark := c.flatMap emitLit ++ [.clauseEnd]
```

**def** `IALD.CruzamentosUniversais.body`

```lean
def body {n} (p : CNF n) := p.flatMap emitClause
```

**def** `IALD.CruzamentosUniversais.input`

```lean
def input {n} (p : CNF n) : List Mark := List.replicate n .tick ++ [.headerEnd] ++ body p
```

**def** `IALD.CruzamentosUniversais.occ`

```lean
def occ {n} (p : CNF n) := (p.map List.length).sum
```

**theorem** `IALD.CruzamentosUniversais.shift_length` (proof elided · prova elidida)

```lean
private theorem shift_length {n} (l : Literal n) :
    (emitLit (liftLit l)).length = (emitLit l).length+2 := …
```

**theorem** `IALD.CruzamentosUniversais.shifted_list` (proof elided · prova elidida)

```lean
private theorem shifted_list {n} (c : Clausula n) :
    ((c.map liftLit).flatMap emitLit).length = (c.flatMap emitLit).length + 2*c.length := …
```

**theorem** `IALD.CruzamentosUniversais.pad_length` (proof elided · prova elidida)

```lean
private theorem pad_length {n} (c : Clausula n) :
    (emitClause (pad c)).length = (emitClause c).length + 2*c.length+3 := …
```

**theorem** `IALD.CruzamentosUniversais.map_length` (proof elided · prova elidida)

```lean
private theorem map_length {n} (p : CNF n) :
    (body (p.map pad)).length = (body p).length + 2*occ p + 3*p.length := …
```

**theorem** `IALD.CruzamentosUniversais.guards_length` (proof elided · prova elidida)

```lean
private theorem guards_length (n : Nat) : (body (guards n)).length = 12 := …
```

**theorem** `IALD.CruzamentosUniversais.encoded_size` (proof elided · prova elidida)

```lean
theorem encoded_size {n} (p : CNF n) :
    (input (translate p)).length = (input p).length + n + 2*occ p + 3*p.length + 16 := …
```

**theorem** `IALD.CruzamentosUniversais.literals_fit` (proof elided · prova elidida)

```lean
private theorem literals_fit {n} (c : Clausula n) : c.length ≤ (c.flatMap emitLit).length := …
```

**theorem** `IALD.CruzamentosUniversais.linear_size` (proof elided · prova elidida)

```lean
theorem linear_size {n} (p : CNF n) : (input (translate p)).length ≤ 4*(input p).length+16 := …
```

**inductive** `IALD.CruzamentosUniversais.Mode`

> Three finite control states. A step consumes one source symbol and writes
> a bounded chunk to the separate output tape. Both heads only move right.

```lean
inductive Mode | header | first | inside
```

**def** `IALD.CruzamentosUniversais.openTags`

```lean
def openTags : List Mark := [.sign true,.tick,.sign true]
```

**def** `IALD.CruzamentosUniversais.chunk`

```lean
def chunk : Mark → List Mark
  | .tick => [.tick]
  | .sign b => [.tick,.tick,.sign b]
  | .clauseEnd => [.clauseEnd]
  | .headerEnd => [.headerEnd]
```

**def** `IALD.CruzamentosUniversais.nextMode`

```lean
def nextMode : Mark → Mode
  | .clauseEnd => .first
  | _ => .inside
```

**def** `IALD.CruzamentosUniversais.step`

```lean
def step : Mode → Mark → Mode × List Mark
  | .header,.tick => (.header,[.tick,.tick])
  | .header,.headerEnd => (.first,[.tick,.tick,.tick,.tick,.headerEnd])
  | .header,_ => (.header,[])
  | .first,s => (nextMode s,openTags ++ chunk s)
  | .inside,s => (nextMode s,chunk s)
```

**def** `IALD.CruzamentosUniversais.scan`

> At end-of-input the machine writes the fixed twelve-symbol suffix.

```lean
def scan : Mode → List Mark → List Mark
  | _,[] => body (guards 0)
  | m,s::xs =>
    let q := step m s
    q.2 ++ scan q.1 xs
```

**theorem** `IALD.CruzamentosUniversais.begin_clause` (proof elided · prova elidida)

```lean
private theorem begin_clause (xs : List Mark) (h : xs ≠ []) :
    scan .first xs = openTags ++ scan .inside xs := …
```

**theorem** `IALD.CruzamentosUniversais.scan_digits` (proof elided · prova elidida)

```lean
private theorem scan_digits (k : Nat) (b₀ : Bool) (rest : List Mark) :
    scan .inside (List.replicate k .tick ++ .sign b₀ :: rest) =
      List.replicate (k+2) .tick ++ .sign b₀ :: scan .inside rest := …
```

**theorem** `IALD.CruzamentosUniversais.scan_literal` (proof elided · prova elidida)

```lean
private theorem scan_literal {n} (l : Literal n) (rest : List Mark) :
    scan .inside (emitLit l ++ rest) = emitLit (liftLit l) ++ scan .inside rest := …
```

**theorem** `IALD.CruzamentosUniversais.scan_inside` (proof elided · prova elidida)

```lean
private theorem scan_inside {n} (c : Clausula n) (rest : List Mark) :
    scan .inside (c.flatMap emitLit ++ .clauseEnd :: rest) =
      (c.map liftLit).flatMap emitLit ++ .clauseEnd :: scan .first rest := …
```

**theorem** `IALD.CruzamentosUniversais.scan_one` (proof elided · prova elidida)

```lean
private theorem scan_one {n} (c : Clausula n) (rest : List Mark) :
    scan .first (emitClause c ++ rest) = emitClause (pad c) ++ scan .first rest := …
```

**theorem** `IALD.CruzamentosUniversais.scan_body` (proof elided · prova elidida)

```lean
private theorem scan_body {n} (p : CNF n) : scan .first (body p) = body (translate p) := …
```

**theorem** `IALD.CruzamentosUniversais.scan_header` (proof elided · prova elidida)

```lean
private theorem scan_header (k : Nat) (rest : List Mark) :
    scan .header (List.replicate k .tick ++ .headerEnd :: rest) =
      List.replicate (2*k+4) .tick ++ .headerEnd :: scan .first rest := …
```

**theorem** `IALD.CruzamentosUniversais.transduction` (proof elided · prova elidida)

```lean
theorem transduction {n} (p : CNF n) : scan .header (input p) = input (translate p) := …
```

**def** `IALD.CruzamentosUniversais.moves`

> Count one right move for every symbol read or written, on the respective
> tape. Finite-control steps and termination testing are separate from moves.

```lean
def moves : Mode → List Mark → Nat
  | _,[] => 12
  | m,s::xs =>
    let q := step m s
    1 + q.2.length + moves q.1 xs
```

**theorem** `IALD.CruzamentosUniversais.movement_identity` (proof elided · prova elidida)

```lean
theorem movement_identity (m : Mode) (xs : List Mark) :
    moves m xs = xs.length + (scan m xs).length := …
```

**theorem** `IALD.CruzamentosUniversais.linear_head_moves` (proof elided · prova elidida)

```lean
theorem linear_head_moves {n} (p : CNF n) : moves .header (input p) ≤ 5*(input p).length+16 := …
```

### `TGLExt.CustoDaBuscaLiteral` · v412 · 22 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CustoDaBuscaLiteral.lean)

> Count leaf consistency checks in the direct short-circuit search. Each
> literal of an unsatisfied alternative is charged even with short-circuit.

**def** `Codex.LiteralSearchCost.firstSuccess`

```lean
def firstSuccess {α : Type} (visit : α → Bool × Nat) : List α → Bool × Nat
  | [] => (false,0)
  | a::ls =>
    let v := visit a
    if v.1 then v else
      let tail := firstSuccess visit ls
      (tail.1,v.2+tail.2)
```

**theorem** `Codex.LiteralSearchCost.first_spec` (proof elided · prova elidida)

```lean
theorem first_spec {α} (visit : α → Bool × Nat) (ls : List α) :
    (firstSuccess visit ls).1 = ls.any (fun l => (visit l).1) := …
```

**def** `Codex.LiteralSearchCost.traced`

```lean
def traced {n : Nat} : CNF n → List (Literal n) → Bool × Nat
  | [],ms => (consistent ms,1)
  | c::p,ms => firstSuccess (fun l => traced p (l::ms)) c
```

**theorem** `Codex.LiteralSearchCost.traced_spec` (proof elided · prova elidida)

```lean
theorem traced_spec {n} (p : CNF n) (ms : List (Literal n)) :
    (traced p ms).1 = search p ms := …
```

**def** `Codex.LiteralSearchCost.pos`

```lean
def pos (i : Fin 3) : Literal 3 := ⟨i,true⟩
```

**def** `Codex.LiteralSearchCost.neg`

```lean
def neg (i : Fin 3) : Literal 3 := ⟨i,false⟩
```

**def** `Codex.LiteralSearchCost.hard`

```lean
def hard : Nat → CNF 3
  | 0 => [[pos 2],[neg 2]]
  | k+1 => [pos 0,pos 1] :: hard k
```

**theorem** `Codex.LiteralSearchCost.contradiction` (proof elided · prova elidida)

```lean
private theorem contradiction (ms : List (Literal 3)) :
    consistent (neg 2 :: pos 2 :: ms) = false := …
```

**theorem** `Codex.LiteralSearchCost.visits_all_alternatives` (proof elided · prova elidida)

> No masking loop and no repeated literal inside a clause. Each alternative
> fails only after its recursive call. The count is of leaves of THIS search.

```lean
theorem visits_all_alternatives (k : Nat) (ms : List (Literal 3)) :
    traced (hard k) ms = (false,2^k) := …
```

**theorem** `Codex.LiteralSearchCost.input_letters` (proof elided · prova elidida)

```lean
theorem input_letters (k : Nat) : (original (hard k)).length = 4*k+8 := …
```

**def** `Codex.LiteralSearchCost.choiceClause`

```lean
def choiceClause : Clausula 4 := [⟨1,true⟩,⟨2,true⟩]
```

**def** `Codex.LiteralSearchCost.suffix`

```lean
def suffix : CNF 4 := [[⟨1,false⟩,⟨3,true⟩],[⟨1,false⟩,⟨3,false⟩]]
```

**def** `Codex.LiteralSearchCost.delayed`

```lean
def delayed : Nat → CNF 4
  | 0 => suffix
  | k+1 => choiceClause :: delayed k
```

**theorem** `Codex.LiteralSearchCost.forces_low` (proof elided · prova elidida)

```lean
private theorem forces_low (k : Nat) (x : Fin 4 → Bool) (h : passes (delayed k) x = true) :
    x 1 = false := …
```

**theorem** `Codex.LiteralSearchCost.every_branch_possible` (proof elided · prova elidida)

```lean
theorem every_branch_possible (k : Nat) (b : Bool) : SignProfile.present (delayed k) b := …
```

**theorem** `Codex.LiteralSearchCost.first_failed` (proof elided · prova elidida)

```lean
private theorem first_failed (k : Nat) (ms : List (Literal 4)) :
    (traced (delayed k) (⟨1,true⟩::ms)).1 = false := …
```

**theorem** `Codex.LiteralSearchCost.both_visited` (proof elided · prova elidida)

```lean
private theorem both_visited {α} (f : α → Bool × Nat) (a b : α) (h : (f a).1=false) :
    (firstSuccess f [a,b]).2 = (f a).2 + (f b).2 := …
```

**theorem** `Codex.LiteralSearchCost.first_charged` (proof elided · prova elidida)

```lean
private theorem first_charged {α} (f : α → Bool × Nat) (a : α) (ls : List α) :
    (f a).2 ≤ (firstSuccess f (a::ls)).2 := …
```

**theorem** `Codex.LiteralSearchCost.delayed_checks` (proof elided · prova elidida)

```lean
theorem delayed_checks (k : Nat) (ms : List (Literal 4)) :
    2^k ≤ (traced (delayed k) ms).2 := …
```

**theorem** `Codex.LiteralSearchCost.cell_one` (proof elided · prova elidida)

```lean
private theorem cell_one (k : Nat) : SignProfile.profile (delayed (k+1)) 1 =
    ⟨true,true,false,false⟩ := …
```

**theorem** `Codex.LiteralSearchCost.delayed_inconclusive` (proof elided · prova elidida)

```lean
theorem delayed_inconclusive (k : Nat) (b : Bool) :
    ¬SignProfile.covered (delayed (k+1)) ∧
      passes (delayed (k+1)) (SignProfile.value (delayed (k+1)) b) = false := …
```

**theorem** `Codex.LiteralSearchCost.delayed_letters` (proof elided · prova elidida)

```lean
theorem delayed_letters (k : Nat) : (original (delayed k)).length = 6*k+14 := …
```

### `TGLExt.CustoDaFaseDensa` · v412 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CustoDaFaseDensa.lean)

> Even after being given the densely encoded turn, bounded travel does
> not suffice for its truth bit. The head starts at address zero. All other
> deterministic computation and memory are free in the lower bound.

**inductive** `Codex.DenseWireCost.Direction`

```lean
inductive Direction where | stay | left | right
```

**def** `Codex.DenseWireCost.move`

```lean
def move : Direction → Nat → Nat
  | .stay,i => i
  | .left,i => i-1
  | .right,i => i+1
```

**def** `Codex.DenseWireCost.run`

> The transition can consume arbitrary local computation on the prior
> state and the single observed input cell; early halting can be padded.

```lean
def run {S : Type} (next : S → Option Bool → S × Direction) (w : List Bool) :
    Nat → S → Nat → S × Nat
  | 0,s,i => (s,i)
  | k+1,s,i =>
    let (s',dir) := next s w[i]?
    run next w k s' (move dir i)
```

**theorem** `Codex.DenseWireCost.get_prefix` (proof elided · prova elidida)

```lean
private theorem get_prefix {u v : List Bool} (t : Nat) (same : u.take t=v.take t) :
    ∀ j, j<t → u[j]? = v[j]? := …
```

**def** `Codex.DenseWireCost.charge`

```lean
def charge : Direction → Nat → Nat
  | .stay,_ | .left,0 => 0
  | .left,_+1 | .right,_ => 1
```

**theorem** `Codex.DenseWireCost.reach` (proof elided · prova elidida)

```lean
private theorem reach (d : Direction) (i : Nat) : move d i ≤ i+charge d i := …
```

**def** `Codex.DenseWireCost.headMoves`

```lean
def headMoves {S : Type} (next : S → Option Bool → S × Direction) (w : List Bool) :
    Nat → S → Nat → Nat
  | 0,_,_ => 0
  | k+1,s,i =>
    let p := next s w[i]?
    charge p.2 i + headMoves next w k p.1 (move p.2 i)
```

**theorem** `Codex.DenseWireCost.travel_local` (proof elided · prova elidida)

```lean
theorem travel_local {S : Type} (next : S → Option Bool → S × Direction)
    (u v : List Bool) (k : Nat) (s : S) (i : Nat)
    (agree : ∀ j, j ≤ i+headMoves next u k s i → u[j]?=v[j]?) :
    run next u k s i = run next v k s i ∧ (run next u k s i).2 ≤ i+headMoves next u k s i := …
```

**theorem** `Codex.DenseWireCost.charged_lower` (proof elided · prova elidida)

> An arbitrary number of stationary steps is free. A correct two-way
> reader has to travel to the final digit even on the all-zero message.

```lean
theorem charged_lower {S : Type} (next : S → Option Bool → S × Direction)
    (out : S → Option Bool → Bool) (s : S) (n ticks : Nat)
    (correct : ∀ b, (let w := wire (source n b); let (state,index) := run next w ticks s 0;
      out state w[index]?) = b) :
    2^(n+1) ≤ headMoves next (wire (source n false)) ticks s 0 + 1 := …
```

**theorem** `Codex.DenseWireCost.sq_exp` (proof elided · prova elidida)

```lean
private theorem sq_exp (a : Nat) : (a+5)^2 ≤ 2^(a+5) := …
```

**theorem** `Codex.DenseWireCost.no_fixed_dense_budget` (proof elided · prova elidida)

> The complete raw source has only quadratic unary length in w. For
> any proposed polynomial budget, even the two dense-wire sources above
> require more than that many moves of a single local input head.

```lean
theorem no_fixed_dense_budget (C d : Nat) :
    ∃ n : Nat, C*((original (source n false)).length+1)^d + 1 < 2^(n+1) := …
```

### `TGLExt.CustoDaTabela` · v412 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CustoDaTabela.lean)

> This concerns the explicitly materialized rows of this algorithm. The family is
> easy if its repeated long clause is handled symbolically.

**def** `IALD.CustoDaTabela.wide`

```lean
def wide (n : ℕ) : Clausula (n+1) := (List.finRange (n+1)).map (fun i => ⟨i,true⟩)
```

**theorem** `IALD.CustoDaTabela.wide_vars` (proof elided · prova elidida)

```lean
theorem wide_vars (n : ℕ) : varsClausula (wide n) = Finset.univ := …
```

**theorem** `IALD.CustoDaTabela.cut` (proof elided · prova elidida)

```lean
theorem cut (n : ℕ) : boundary [wide n] [wide n] = Finset.univ := …
```

**theorem** `IALD.CustoDaTabela.wide_passes` (proof elided · prova elidida)

```lean
theorem wide_passes (n : ℕ) (x : Assignment n) :
    passes [wide n] (Fin.cases true x) = true := …
```

**theorem** `IALD.CustoDaTabela.required_rows` (proof elided · prova elidida)

> After the first of two equal positive clauses, every assignment with first
> bit true is an actual, distinct *accepted* row, even if the table keeps only successes.

```lean
theorem required_rows (n : ℕ) (rows : List (Assignment (n+1)))
    (good : valid [wide n] [wide n] rows) : 2 ^ n ≤ rows.length := …
```

**def** `IALD.CustoDaTabela.firstRows`

```lean
def firstRows (n : ℕ) := advance (boundary [] [wide n,wide n]) (boundary [wide n] [wide n])
    (wide n) [zero]
```

**theorem** `IALD.CustoDaTabela.actual_rows` (proof elided · prova elidida)

```lean
theorem actual_rows (n : ℕ) : 2 ^ n ≤ (firstRows n).length := …
```

**inductive** `IALD.CustoDaTabela.Mark`

> Fixed finite alphabet. Unary indices, a sign terminating each literal, and one
> end marker per clause give a self-delimiting word. Variables are numbered from zero.

```lean
inductive Mark | tick | pos | neg | stop deriving DecidableEq
```

**def** `IALD.CustoDaTabela.encodeClause`

```lean
def encodeClause {n : ℕ} (c : Clausula n) : List Mark :=
  c.flatMap (fun l => List.replicate l.var.val .tick ++ [if l.pos then .pos else .neg]) ++ [.stop]
```

**def** `IALD.CustoDaTabela.input`

```lean
def input (n : ℕ) : List Mark := encodeClause (wide n) ++ encodeClause (wide n)
```

**theorem** `IALD.CustoDaTabela.literalTapeBound` (proof elided · prova elidida)

```lean
private theorem literalTapeBound {n : ℕ} (c : Clausula n) :
    (c.flatMap (fun l => List.replicate l.var.val Mark.tick ++ [if l.pos then .pos else .neg])).length ≤ c.length * n := …
```

**theorem** `IALD.CustoDaTabela.short_input` (proof elided · prova elidida)

```lean
theorem short_input (n : ℕ) : (input n).length ≤ 2*((n+1)^2+1) := …
```

**theorem** `IALD.CustoDaTabela.no_uniform_row_polynomial` (proof elided · prova elidida)

> An explicit failure of every input-length polynomial for THIS row materialization.

```lean
theorem no_uniform_row_polynomial (C d : ℕ) :
    ∃ n, C * (input n).length ^ d < (firstRows n).length := …
```

### `TGLExt.CustoDoPlano` · v412 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CustoDoPlano.lean)

**def** `Codex.PlanCounter.counted`

> Count a visit at the syntactic recognizer, even if the residual is empty.
> Both sides are evaluated. This count is distinct from head displacements.

```lean
def counted : List (Fin n) → CNF n → Option Bool × Nat
  | [],p => ((parseProgram p).map checkProgram,1)
  | i::is,p =>
    let l := counted is (restrictVar i false p)
    let r := counted is (restrictVar i true p)
    (both l.1 r.1,l.2+r.2)
```

**theorem** `Codex.PlanCounter.counted_spec` (proof elided · prova elidida)

```lean
theorem counted_spec (is : List (Fin n)) (p : CNF n) :
    counted is p = (readPlan is p,2^is.length) := …
```

**theorem** `Codex.PlanCounter.ready_all` (proof elided · prova elidida)

```lean
theorem ready_all (is : List (Fin n)) (p : CNF n) (h : ready is p) (x : Fin n → Bool) :
    ∃ q, parseProgram (restrictMany is x p) = some q := …
```

**theorem** `Codex.PlanCounter.many_visits` (proof elided · prova elidida)

```lean
theorem many_visits (m : Nat) :
    let p := …
```

**theorem** `Codex.PlanCounter.disjoint_input_size` (proof elided · prova elidida)

```lean
theorem disjoint_input_size (m : Nat) :
    (original (disjointCNF m)).length ≤ m*(4*m+3) := …
```

### `TGLExt.DesafioNaFitaOriginal` · v412 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DesafioNaFitaOriginal.lean)

> The receiver can retain one immutable copy of its formula. All failed
> clauses may be selected from that copy. Model selection belongs to the
> proposer. The cost below sums only the actual locator sweeps.

**def** `Codex.FixedChallenge.firstBad`

```lean
def firstBad (q : CNF n) (x : Assignment n) := q.find? (fun c => !(satisfeita c x))
```

**theorem** `Codex.FixedChallenge.inspect_first` (proof elided · prova elidida)

```lean
private theorem inspect_first (x : Assignment n) (q : CNF n) :
    (inspect x q).map Prod.fst = firstBad q x := …
```

**def** `Codex.FixedChallenge.fixedRun`

> Execution over a fixed right-hand spelling, including the actual
> locator cost of each proposal whose bit tape is ready at its origin.

```lean
def fixedRun (p : Proposer n) (base : CNF n) : Nat → CNF n → Report n × Nat
  | 0, _ => (⟨.exhausted,[],0⟩,0)
  | k+1, a =>
    match p a with
    | none => (⟨.unsat,[],1⟩,0)
    | some x =>
      let price := (locate (List.ofFn x) [] (original base)).2
      match firstBad base x with
      | none => (⟨.found x,[],1⟩,price)
      | some c =>
        let r := fixedRun p base k (c::a)
        (learned c r.1, price + r.2)
```

**theorem** `Codex.FixedChallenge.raw_reply` (proof elided · prova elidida)

```lean
theorem raw_reply (base : CNF n) (x : Assignment n) :
    (locate (List.ofFn x) [] (original base)).1 = (firstBad base x).map spellClause := …
```

**theorem** `Codex.FixedChallenge.drop_accepted` (proof elided · prova elidida)

```lean
private theorem drop_accepted (pre post : CNF n) (c : Clausula n) (x : Assignment n)
    (ok : satisfeita c x = true) :
    firstBad (pre ++ c :: post) x = firstBad (pre ++ post) x := …
```

**theorem** `Codex.FixedChallenge.couple` (proof elided · prova elidida)

```lean
private theorem couple (p : Proposer n) (hp : Exact p) (base : CNF n)
    (fuel : Nat) (a q : CNF n)
    (inv : ∀ y, passes a y = true → firstBad base y = firstBad q y) :
    (fixedRun p base fuel a).1 = run p fuel a q := …
```

**theorem** `Codex.FixedChallenge.same_protocol` (proof elided · prova elidida)

```lean
theorem same_protocol (p : Proposer n) (hp : Exact p) (a b : CNF n) :
    (fixedRun p b (b.length+1) a).1 = protocol p a b := …
```

**theorem** `Codex.FixedChallenge.all_sweeps` (proof elided · prova elidida)

```lean
theorem all_sweeps (p : Proposer n) (b : CNF n) (fuel : Nat) (a : CNF n) :
    (fixedRun p b fuel a).2 ≤ fuel * (8*(original b).length) := …
```

**abbrev** `Codex.FixedChallenge.Packet`

```lean
abbrev Packet := List Codex.PolinomioPorEscolha.Letter
```

**def** `Codex.FixedChallenge.rawRun`

> The receiver branches directly on the tape reader's returned packet.
> The proposer receives its accumulated packets, newest first. The accounting
> field charges locator heads only. No typed clause search runs in rawRun.

```lean
def rawRun (p : List Packet → Option (Assignment n)) (base : Packet) :
    Nat → List Packet → Verdict n × List Packet × Nat
  | 0, _ => (.exhausted,[],0)
  | k+1, a =>
    match p a with
    | none => (.unsat,[],0)
    | some x =>
      let z := locate (List.ofFn x) [] base
      match z.1 with
      | none => (.found x,[],z.2)
      | some c =>
        let r := rawRun p base k (c::a)
        (r.1,c::r.2.1,z.2+r.2.2)
```

**theorem** `Codex.FixedChallenge.packet_execution` (proof elided · prova elidida)

```lean
theorem packet_execution (p : Proposer n) (wire : List Packet → Option (Assignment n))
    (same : ∀ a : CNF n, wire (a.map spellClause) = p a)
    (b : CNF n) (fuel : Nat) (a : CNF n) :
    let r := …
```

### `TGLExt.DespachoDeReuso` · v412 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DespachoDeReuso.lean)

> Preserve the certificates from the first physical scanner. Rewind the
> same original input for a second physical scanner only if needed. An
> unresolved pair requests a shared reached-key layer. The movement bound
> ends at the interface to that last, finite-set computation.

**abbrev** `Codex.ReuseDispatch.PartialPair`

```lean
abbrev PartialPair := Option Bool × Option Bool
```

**def** `Codex.ReuseDispatch.pickLane`

```lean
def pickLane (p : PartialPair) (b : Bool) := if b then p.2 else p.1
```

**def** `Codex.ReuseDispatch.complete`

```lean
def complete (p : PartialPair) := p.1.isSome && p.2.isSome
```

**def** `Codex.ReuseDispatch.originalAnswers`

```lean
def originalAnswers (w : List Letter) : PartialPair :=
  let tape := readTape w
  (classify tape false, classify tape true)
```

**def** `Codex.ReuseDispatch.upgrade`

```lean
def upgrade (answer : Option Bool) (positive : Bool) : Option Bool :=
  match answer with
  | some v => some v
  | none => if positive then some true else none
```

**def** `Codex.ReuseDispatch.overlay`

```lean
def overlay (old : PartialPair) (more : Unit → Bool × Bool) : PartialPair :=
  if complete old then old else
    let q := more ()
    (upgrade old.1 q.1,upgrade old.2 q.2)
```

**def** `Codex.ReuseDispatch.physical`

```lean
def physical (w : List Letter) : PartialPair :=
  overlay (originalAnswers w) (fun _ => ReuseReader.read (returned w).1)
```

**theorem** `Codex.ReuseDispatch.overlay_lane` (proof elided · prova elidida)

```lean
private theorem overlay_lane (old : PartialPair) (more : Unit → Bool × Bool) (b : Bool) :
    pickLane (overlay old more) b = upgrade (pickLane old b) (lane (more ()) b) := …
```

**theorem** `Codex.ReuseDispatch.physical_lane` (proof elided · prova elidida)

```lean
theorem physical_lane (w : List Letter) (b : Bool) :
    pickLane (physical w) b =
      upgrade (classify (readTape w) b) (lane (ReuseReader.read w) b) := …
```

**theorem** `Codex.ReuseDispatch.old_answer_preserved` (proof elided · prova elidida)

```lean
theorem old_answer_preserved (w : List Letter) (b v : Bool)
    (h : classify (readTape w) b = some v) : pickLane (physical w) b = some v := …
```

**def** `Codex.ReuseDispatch.Valid`

```lean
private def Valid (answer : Option Bool) (goal : Prop) :=
  ∀ v, answer = some v → (v=true ↔ goal)
```

**theorem** `Codex.ReuseDispatch.old_valid` (proof elided · prova elidida)

```lean
private theorem old_valid {n : Nat} (p : CNF (n+1)) (b : Bool) :
    Valid (classify (readTape (original p)) b) (present p b) := …
```

**theorem** `Codex.ReuseDispatch.upgrade_valid` (proof elided · prova elidida)

```lean
private theorem upgrade_valid {answer : Option Bool} {bit : Bool} {goal : Prop}
    (old : Valid answer goal) (good : bit=true → goal) : Valid (upgrade answer bit) goal := …
```

**theorem** `Codex.ReuseDispatch.physical_valid` (proof elided · prova elidida)

```lean
theorem physical_valid {n : Nat} (p : CNF (n+1)) (b v : Bool)
    (cert : pickLane (physical (original p)) b = some v) : v=true ↔ present p b := …
```

**def** `Codex.ReuseDispatch.finish`

> Distinct branches are matched before evaluating the typed fallback.
> In the double miss there is one shared run, provided by BranchCache.read.

```lean
def finish {n : Nat} (p : CNF (n+1)) : PartialPair → Bool × Bool
  | (some a,some b) => (a,b)
  | (some a,none) => (a,BranchCache.branch (BranchCache.run p (BranchCache.initial _)) 0 true)
  | (none,some b) => (BranchCache.branch (BranchCache.run p (BranchCache.initial _)) 0 false,b)
  | (none,none) => BranchCache.read p 0
```

**def** `Codex.ReuseDispatch.branches`

```lean
def branches {n : Nat} (p : CNF (n+1)) := finish p (physical (original p))
```

**theorem** `Codex.ReuseDispatch.finish_lane` (proof elided · prova elidida)

```lean
private theorem finish_lane {n : Nat} (p : CNF (n+1)) (q : PartialPair) (b : Bool) :
    lane (finish p q) b = (pickLane q b).getD
      (BranchCache.branch (BranchCache.run p (BranchCache.initial _)) 0 b) := …
```

**theorem** `Codex.ReuseDispatch.branch_exact` (proof elided · prova elidida)

```lean
theorem branch_exact {n : Nat} (p : CNF (n+1)) (b : Bool) :
    lane (branches p) b = true ↔ present p b := …
```

**def** `Codex.ReuseDispatch.decision`

```lean
def decision : {n : Nat} → CNF n → Bool
  | 0,p => (original p).isEmpty
  | _+1,p => let q := branches p; q.1 || q.2
```

**theorem** `Codex.ReuseDispatch.word_zero` (proof elided · prova elidida)

```lean
private theorem word_zero (p : CNF 0) : (original p).isEmpty = palavraDaFormula p := …
```

**theorem** `Codex.ReuseDispatch.decision_exact` (proof elided · prova elidida)

```lean
theorem decision_exact {n : Nat} (p : CNF n) : decision p = palavraDaFormula p := …
```

**def** `Codex.ReuseDispatch.physicalMoves`

> Displacement of the physical portion only. The second reader starts on
> its own fresh work tapes after rewinding the original input head.

```lean
def physicalMoves (w : List Letter) :=
  if complete (originalAnswers w) then CertifiedRead.headMovements w else
    CertifiedRead.headMovements w + (returned w).2 + ReuseReader.movements (returned w).1
```

**theorem** `Codex.ReuseDispatch.before_cache_bound` (proof elided · prova elidida)

```lean
theorem before_cache_bound (w : List Letter) : physicalMoves w ≤ 23*w.length+4 := …
```

**theorem** `Codex.ReuseDispatch.delayed_avoids_cache` (proof elided · prova elidida)

```lean
theorem delayed_avoids_cache (k : Nat) :
    physical (original (delayed k)) = (some true,some true) := …
```

**theorem** `Codex.ReuseDispatch.delayed_cost` (proof elided · prova elidida)

```lean
theorem delayed_cost (k : Nat) :
    physicalMoves (original (delayed k)) ≤ 23*(6*k+14)+4 := …
```

### `TGLExt.DivisaoUniforme` · v412 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DivisaoUniforme.lean)

**def** `Codex.Fresh.agree`

```lean
def agree (S : Finset (Fin n)) (x y : Fin n → Bool) : Prop :=
  ∀ i ∈ S, x i = y i
```

**def** `Codex.Fresh.mass`

```lean
noncomputable def mass (S : Finset (Fin n)) (u : Fin n → Bool)
    (W : (Fin n → Bool) → ℝ) : ℝ := by
  classical
  exact ∑ x ∈ Finset.univ.filter (fun x => agree S x u), W x
```

**def** `Codex.Fresh.flipAt`

> Trocar só o bit i dá a bijeção entre as duas extensões.

```lean
private def flipAt (i : Fin n) (x : Fin n → Bool) : Fin n → Bool :=
  fun j => if j = i then !(x j) else x j
```

**theorem** `Codex.Fresh.flip_twice` (proof elided · prova elidida)

```lean
private theorem flip_twice (i : Fin n) (x : Fin n → Bool) :
    flipAt i (flipAt i x) = x := …
```

**def** `Codex.Fresh.flipEquiv`

```lean
private def flipEquiv (i : Fin n) : (Fin n → Bool) ≃ (Fin n → Bool) :=
  ⟨flipAt i, flipAt i, flip_twice i, flip_twice i⟩
```

**theorem** `Codex.Fresh.one_bit` (proof elided · prova elidida)

```lean
private theorem one_bit (F : Finset (Fin n)) (i : Fin n) (hi : i ∉ F)
    (u : Fin n → Bool) (W : (Fin n → Bool) → ℝ) (hw : ∀ x, W x = W (flipAt i x)) :
    2 * mass (insert i F) u W = mass F u W := …
```

**theorem** `Codex.Fresh.split_mass` (proof elided · prova elidida)

> Cada bit recém-exposto divide igualmente a massa. Vale para peso real
> arbitrário independente em conjunto dos bits frescos, inclusive peso assinado.

```lean
theorem split_mass (F D : Finset (Fin n)) (hFD : F ⊆ D) (u : Fin n → Bool)
    (W : (Fin n → Bool) → ℝ)
    (hW : ∀ x y, (∀ i, i ∉ D \ F → x i = y i) → W x = W y) :
    (2 : ℝ) ^ (D \ F).card * mass D u W = mass F u W := …
```

### `TGLExt.DuasPassagens` · v412 · 31 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DuasPassagens.lean)

> Read-only input, one work tape, two sweeps. At a sign the input head has
> advanced, so the delimiter test uses the symbol it is now on. A work head
> moves right once per tick and returns to its left marker at each sign.

**abbrev** `Codex.TwoSweeps.Bank`

```lean
abbrev Bank := Nat → Cell
```

**structure** `Codex.TwoSweeps.Op`

```lean
structure Op (Q : Type) where
  literal : Bool → Bool → Bool → Cell → Q → Cell × Q -- zero address, sign, unit
  boundary : Q → Q
```

**structure** `Codex.TwoSweeps.St`

```lean
structure St (Q : Type) where
  bank : Bank
  control : Q
  first : Bool
  head : Nat
```

**def** `Codex.TwoSweeps.home`

> Each recursive call moves the work head exactly one cell left.

```lean
def home : Nat → Nat × Nat
  | 0 => (0,0)
  | k+1 => let r := home k; (r.1,r.2+1)
```

**theorem** `Codex.TwoSweeps.home_trace` (proof elided · prova elidida)

```lean
@[simp] theorem home_trace (j : Nat) : home j = (0,j) := …
```

**def** `Codex.TwoSweeps.delimiterNext`

```lean
def delimiterNext : List Letter → Bool
  | .delimiter :: _ => true
  | _ => false
```

**def** `Codex.TwoSweeps.atSign`

```lean
def atSign {Q} (o : Op Q) (st : St Q) (s last : Bool) : St Q :=
  let v := o.literal (st.head == 0) s (st.first && last) (st.bank st.head) st.control
  ⟨Function.update st.bank st.head v.1,v.2,false,(home st.head).1⟩
```

**def** `Codex.TwoSweeps.update`

```lean
def update {Q} (o : Op Q) (a : Letter) (next : List Letter) (st : St Q) : St Q :=
  match a with
  | .tick => {st with head := st.head+1}
  | .sign s => atSign o st s (delimiterNext next)
  | .delimiter => {st with first := true, control := o.boundary st.control}
```

**def** `Codex.TwoSweeps.workMoves`

> Input advances one on every letter. Ticks also advance the work head;
> signs also rewind it. The length of the unread tail is never consulted.

```lean
def workMoves (j : Nat) : Letter → Nat
  | .tick => 1 | .sign _ => (home j).2 | .delimiter => 0
```

**def** `Codex.TwoSweeps.scan`

```lean
def scan {Q} (o : Op Q) : List Letter → St Q → St Q
  | [],st => st
  | a::w,st => scan o w (update o a w st)
```

**def** `Codex.TwoSweeps.travel`

```lean
def travel {Q} (o : Op Q) : List Letter → St Q → Nat
  | [],_ => 0
  | a::w,st => (1+workMoves st.head a) + travel o w (update o a w st)
```

**def** `Codex.TwoSweeps.past`

> Bookkeeping of the past of the SAME read-only input head during scan.
> The zipper is an observation. Returning to the left uses rewind, cell by cell.

```lean
def past : List Letter → List Letter → List Letter
  | [],left => left
  | a::w,left => past w (a::left)
```

**theorem** `Codex.TwoSweeps.past_spec` (proof elided · prova elidida)

```lean
theorem past_spec (w left : List Letter) : past w left = w.reverse ++ left := …
```

**def** `Codex.TwoSweeps.returned`

```lean
def returned (w : List Letter) := Codex.BranchCircuit.rewind (past w []) []
```

**theorem** `Codex.TwoSweeps.returned_spec` (proof elided · prova elidida)

```lean
theorem returned_spec (w : List Letter) : returned w = (w,w.length) := …
```

**theorem** `Codex.TwoSweeps.count_le` (proof elided · prova elidida)

```lean
theorem count_le {Q} (o : Op Q) (w : List Letter) (s : St Q) :
    travel o w s ≤ 3*w.length+s.head := …
```

**def** `Codex.TwoSweeps.applyLit`

> Macro at a literal boundary. Its index is used only to prove what raw scan
> computes. The executable scanner reaches it using the ticks of the input.

```lean
def applyLit {Q n} (o : Op Q) (l : Literal n) (unit : Bool) (s : St Q) : St Q :=
  let r := o.literal (l.var.val == 0) l.pos unit (s.bank l.var.val) s.control
  ⟨Function.update s.bank l.var.val r.1,r.2,false,0⟩
```

**def** `Codex.TwoSweeps.lits`

```lean
def lits {Q n} (o : Op Q) : Clausula n → St Q → St Q
  | [],s => s
  | l::ls,s => lits o ls (applyLit o l (s.first && ls.isEmpty) s)
```

**def** `Codex.TwoSweeps.finish`

```lean
def finish {Q} (o : Op Q) (s : St Q) : St Q := {s with first:=true,control:=o.boundary s.control}
```

**def** `Codex.TwoSweeps.clauses`

```lean
def clauses {Q n} (o : Op Q) : CNF n → St Q → St Q
  | [],s => s
  | c::p,s => clauses o p (finish o (lits o c s))
```

**theorem** `Codex.TwoSweeps.ticks` (proof elided · prova elidida)

```lean
private theorem ticks {Q} (o : Op Q) (k : Nat) (w : List Letter) (s : St Q) :
    scan o (List.replicate k .tick ++ w) s = scan o w {s with head:=s.head+k} := …
```

**theorem** `Codex.TwoSweeps.next_lit` (proof elided · prova elidida)

```lean
private theorem next_lit {n} (ls : Clausula n) (w : List Letter) :
    delimiterNext (ls.flatMap spell ++ .delimiter :: w) = ls.isEmpty := …
```

**theorem** `Codex.TwoSweeps.raw_lits` (proof elided · prova elidida)

```lean
private theorem raw_lits {Q n} (o : Op Q) (ls : Clausula n) (w : List Letter)
    (s : St Q) (h : s.head = 0) :
    scan o (ls.flatMap spell ++ .delimiter :: w) s =
    scan o (.delimiter :: w) (lits o ls s) := …
```

**theorem** `Codex.TwoSweeps.lits_home` (proof elided · prova elidida)

```lean
private theorem lits_home {Q n} (o : Op Q) (ls : Clausula n) (s : St Q) (h : s.head=0) :
    (lits o ls s).head=0 := …
```

**theorem** `Codex.TwoSweeps.raw_clauses` (proof elided · prova elidida)

```lean
theorem raw_clauses {Q n} (o : Op Q) (p : CNF n) (s : St Q) (h : s.head=0) :
    scan o (original p) s = clauses o p s := …
```

**def** `Codex.TwoSweeps.profileOp`

```lean
def profileOp : Op Unit :=
  ⟨fun _ pos unit cell _ => (join cell (mark pos unit),()),id⟩
```

**def** `Codex.TwoSweeps.start`

```lean
def start {Q} (t : Bank) (q : Q) : St Q := ⟨t,q,true,0⟩
```

**def** `Codex.TwoSweeps.emptyBank`

```lean
def emptyBank : Bank := fun _ => blank
```

**theorem** `Codex.TwoSweeps.profile_lits` (proof elided · prova elidida)

```lean
private theorem profile_lits {n} (ls : Clausula n) (s : St Unit) (j : Nat) :
    (lits profileOp ls s).bank j =
      join (s.bank j) (flags ls (s.first && singleton ls) j) := …
```

**theorem** `Codex.TwoSweeps.builds` (proof elided · prova elidida)

```lean
private theorem builds {n} (p : CNF n) (s : St Unit) (hs : s.first=true) (j : Nat) :
    (clauses profileOp p s).bank j = join (s.bank j) (profile p j) := …
```

**theorem** `Codex.TwoSweeps.builds_from_letters` (proof elided · prova elidida)

```lean
theorem builds_from_letters {n} (p : CNF n) :
    (scan profileOp (original p) (start emptyBank ())).bank = profile p := …
```

### `TGLExt.DuasPontasLivres` · v412 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/DuasPontasLivres.lean)

> A fresh last clause can constrain both old free endpoints. A delayed
> finite register remembers the relation before the current clause without
> requiring a boundary marker or a rewind of the original flat tape.

**structure** `Codex.ClosingEdge.Buffer`

```lean
structure Buffer where
  walk : ChainTape.Reg
  base : Table
  signs : Row
  last : Table
```

**def** `Codex.ClosingEdge.initial`

```lean
def initial : Buffer := ⟨clean freshKey,idTable,(false,false),idTable⟩
```

**def** `Codex.ClosingEdge.push`

```lean
def push (s : Buffer) (a : Letter) : Buffer :=
  let next := see s.walk a
  match a with
  | .tick => {s with walk := next}
  | .sign b => {s with walk := next, signs := (s.signs.2,b)}
  | .delimiter => ⟨next,committed next.acc,(false,false),both s.base (clauseTable s.signs)⟩
```

**def** `Codex.ClosingEdge.run`

> Advancing the head consumes exactly its current cell. All registers
> have constant finite size, including the saved pre-clause table.

```lean
def run (s : Buffer) : List Letter → Table × Nat
  | [] => (s.last,0)
  | a::w => let (out,k) := run (push s a) w; (out,k+1)
```

**theorem** `Codex.ClosingEdge.movement` (proof elided · prova elidida)

```lean
theorem movement (w : List Letter) (s : Buffer) :
    run s w = ((w.foldl push s).last,w.length) := …
```

**theorem** `Codex.ClosingEdge.walking` (proof elided · prova elidida)

```lean
private theorem walking (w : List Letter) (s : Buffer) :
    (w.foldl push s).walk = w.foldl see s.walk := …
```

**theorem** `Codex.ClosingEdge.boundary` (proof elided · prova elidida)

```lean
private theorem boundary {n : Nat} (p : CNF n) (s : Buffer) (base : s.base = committed s.walk.acc) :
    ((original p).foldl push s).base = committed ((original p).foldl push s).walk.acc := …
```

**theorem** `Codex.ClosingEdge.ticks` (proof elided · prova elidida)

```lean
private theorem ticks (n : Nat) (s : Buffer) :
    ((List.replicate n Letter.tick).foldl push s).base = s.base ∧
    ((List.replicate n Letter.tick).foldl push s).signs = s.signs := …
```

**theorem** `Codex.ClosingEdge.end_clause` (proof elided · prova elidida)

```lean
private theorem end_clause {n : Nat} (i j : Fin n) (b : Row) (s : Buffer) :
    ((spellClause (edge i j b)).foldl push s).last = both s.base (clauseTable b) := …
```

**theorem** `Codex.ClosingEdge.closed_visible` (proof elided · prova elidida)

```lean
private theorem closed_visible {n : Nat} (p : CNF n) (i j : Fin n) (u v : Bool) (signs : Row) :
    visible (p++[edge i j signs]) i j u v ↔
      visible p i j u v ∧ ((u == signs.1) || (v == signs.2)) = true := …
```

**theorem** `Codex.ClosingEdge.closed_path` (proof elided · prova elidida)

```lean
theorem closed_path {n : Nat} {i j : Fin n} {p : CNF n} (h : Path i p j) (signs : Row) :
    let q := …
```

**theorem** `Codex.ClosingEdge.closed_reception` (proof elided · prova elidida)

```lean
theorem closed_reception {n : Nat} {i j : Fin n} {p : CNF n} (h : Path i p j) (signs : Row)
    (z : ℚ) (k : ℤ) :
    let q := …
```

**theorem** `Codex.ClosingEdge.closing_example` (proof elided · prova elidida)

```lean
theorem closing_example :
    let signs := …
```

### `TGLExt.EcoDaAtribuicao` · v412 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EcoDaAtribuicao.lean)

> A general CNF on the original unary input tape; a finite, read-only bit
> tape supplied by the caller. The second head starts on its first bit. Its
> left boundary is the empty left stack. Reuse the local one-cell rewind.
> A move is one head moving by one cell; a tick moves both heads.

**def** `Codex.EcoDaAtribuicao.charge`

```lean
private def charge (k : Nat) (r : Bool × Nat) : Bool × Nat := (r.1,k+r.2)
```

**def** `Codex.EcoDaAtribuicao.scan`

> The output pairs the decision with the measured head movements.
> An exhausted echo at a required cell rejects. The left stack consists of
> the very bits traversed, in reverse order, and the right starts at the head.

```lean
def scan : List Letter → List Bool → List Bool → Bool → Bool → Bool × Nat
  | [], _, _, ok, _ => (ok, 0)
  | .tick :: _, _, [], _, _ => (false, 1)
  | .tick :: w, left, b :: right, ok, hit =>
    charge 2 (scan w (b :: left) right ok hit)
  | .sign _ :: _, _, [], _, _ => (false, 1)
  | .sign s :: w, left, b :: right, ok, hit =>
    let home := rewind left (b :: right)
    charge (1 + home.2) (scan w [] home.1 ok (hit || (b == s)))
  | .delimiter :: w, left, right, ok, hit =>
    charge 1 (scan w left right (ok && hit) false)
```

**def** `Codex.EcoDaAtribuicao.verify`

```lean
def verify (w : List Letter) (bits : List Bool) : Bool × Nat :=
  scan w [] bits true false
```

**theorem** `Codex.EcoDaAtribuicao.ticks` (proof elided · prova elidida)

```lean
private theorem ticks (pre right left : List Bool) (w : List Letter) (ok hit : Bool) :
    (scan (List.replicate pre.length .tick ++ w) left (pre ++ right) ok hit).1 =
      (scan w (pre.reverse ++ left) right ok hit).1 := …
```

**theorem** `Codex.EcoDaAtribuicao.at_literal` (proof elided · prova elidida)

```lean
private theorem at_literal {n : Nat} (l : Literal n) (x : Fin n → Bool)
    (w : List Letter) (ok hit : Bool) :
    (scan (spell l ++ w) [] (List.ofFn x) ok hit).1 =
      (scan w [] (List.ofFn x) ok (hit || l.vale x)).1 := …
```

**theorem** `Codex.EcoDaAtribuicao.clause` (proof elided · prova elidida)

```lean
private theorem clause {n : Nat} (c : Clausula n) (x : Fin n → Bool)
    (w : List Letter) (ok hit : Bool) :
    (scan (c.flatMap spell ++ w) [] (List.ofFn x) ok hit).1 =
      (scan w [] (List.ofFn x) ok (hit || satisfeita c x)).1 := …
```

**theorem** `Codex.EcoDaAtribuicao.formula` (proof elided · prova elidida)

```lean
private theorem formula {n : Nat} (p : CNF n) (x : Fin n → Bool) (ok : Bool) :
    (scan (original p) [] (List.ofFn x) ok false).1 = (ok && passes p x) := …
```

**theorem** `Codex.EcoDaAtribuicao.verify_assignment` (proof elided · prova elidida)

> Valid for every CNF, including n = 0, empty formulas and empty clauses.

```lean
theorem verify_assignment {n : Nat} (p : CNF n) (x : Fin n → Bool) :
    (verify (original p) (List.ofFn x)).1 = passes p x := …
```

**theorem** `Codex.EcoDaAtribuicao.travel` (proof elided · prova elidida)

```lean
private theorem travel (w : List Letter) (left right : List Bool) (ok hit : Bool) :
    (scan w left right ok hit).2 ≤ 3 * w.length + left.length := …
```

**theorem** `Codex.EcoDaAtribuicao.at_most_three` (proof elided · prova elidida)

> On either answer, at most three movements per original input symbol.
> The echo is already on the second tape; its production is outside this bound.

```lean
theorem at_most_three (w : List Letter) (bits : List Bool) :
    (verify w bits).2 ≤ 3*w.length := …
```

**theorem** `Codex.EcoDaAtribuicao.word_iff_echo` (proof elided · prova elidida)

> Existence of a length-n bit string accepted by this verifier.

```lean
theorem word_iff_echo {n : Nat} (p : CNF n) :
    palavraDaFormula p = true ↔
      ∃ bits : List Bool, bits.length = n ∧ (verify (original p) bits).1 = true := …
```

### `TGLExt.EliminacaoDePares` · v412 · 34 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/EliminacaoDePares.lean)

> Existentially eliminate a pivot once, preserving the same outside
> assignment on both branches. For binary clauses the resulting cache has a
> quadratic universe of keys. This module counts keys, not tape moves.

**instance** `(instance)`

```lean
local instance : DecidableEq (Literal n) := fun a b => by
  cases a with | mk i s =>
    cases b with | mk j t =>
      exact decidable_of_iff (i = j ∧ s = t) (by simp)
```

**def** `Codex.PairElimination.assign`

```lean
def assign (x : Fin n → Bool) (v : Fin n) (b : Bool) (i : Fin n) :=
  if i = v then b else x i
```

**def** `Codex.PairElimination.used`

```lean
def used (v : Fin n) (c : Clausula n) := c.any (fun l => l.var == v)
```

**def** `Codex.PairElimination.hit`

```lean
def hit (v : Fin n) (b : Bool) (c : Clausula n) :=
  c.any (fun l => l.var == v && l.pos == b)
```

**def** `Codex.PairElimination.cut`

```lean
def cut (v : Fin n) (c : Clausula n) := c.filter (fun l => !(l.var == v))
```

**theorem** `Codex.PairElimination.read_cut` (proof elided · prova elidida)

```lean
private theorem read_cut (v : Fin n) (b : Bool) (c : Clausula n) (x : Fin n → Bool) :
    satisfeita c (assign x v b) = (hit v b c || satisfeita (cut v c) x) := …
```

**theorem** `Codex.PairElimination.untouched` (proof elided · prova elidida)

```lean
private theorem untouched (v : Fin n) (c : Clausula n) (h : used v c = false) :
    cut v c = c := …
```

**theorem** `Codex.PairElimination.hit_used` (proof elided · prova elidida)

```lean
private theorem hit_used (v : Fin n) (b : Bool) (c : Clausula n)
    (h : hit v b c = true) : used v c = true := …
```

**def** `Codex.PairElimination.fixed`

```lean
def fixed (v : Fin n) (p : CNF n) := p.filter (fun c => !(used v c))
```

**def** `Codex.PairElimination.arm`

```lean
def arm (v : Fin n) (b : Bool) (p : CNF n) :=
  (p.filter (fun c => used v c && !(hit v b c))).map (cut v)
```

**theorem** `Codex.PairElimination.branch_spec` (proof elided · prova elidida)

```lean
private theorem branch_spec (v : Fin n) (b : Bool) (p : CNF n) (x : Fin n → Bool) :
    passes p (assign x v b) = (passes (fixed v p) x && passes (arm v b p) x) := …
```

**def** `Codex.PairElimination.join`

```lean
def join (p q : CNF n) := p.flatMap (fun a => q.map (fun b => a ++ b))
```

**theorem** `Codex.PairElimination.join_spec` (proof elided · prova elidida)

```lean
private theorem join_spec (p q : CNF n) (x : Fin n → Bool) :
    passes (join p q) x = (passes p x || passes q x) := …
```

**def** `Codex.PairElimination.eliminate`

```lean
def eliminate (v : Fin n) (p : CNF n) :=
  fixed v p ++ join (arm v false p) (arm v true p)
```

**theorem** `Codex.PairElimination.eliminate_exact` (proof elided · prova elidida)

> Both arms refer to exactly the same values outside the pivot.

```lean
theorem eliminate_exact (v : Fin n) (p : CNF n) (x : Fin n → Bool) :
    passes (eliminate v p) x = (passes p (assign x v false) || passes p (assign x v true)) := …
```

**def** `Codex.PairElimination.Binary`

```lean
def Binary (p : CNF n) := ∀ c ∈ p, c.length ≤ 2
```

**theorem** `Codex.PairElimination.shorter` (proof elided · prova elidida)

```lean
private theorem shorter (v : Fin n) (c : Clausula n) (h : used v c = true) :
    (cut v c).length < c.length := …
```

**theorem** `Codex.PairElimination.arm_short` (proof elided · prova elidida)

```lean
private theorem arm_short {v : Fin n} {p : CNF n} (h : Binary p)
    {b : Bool} {c : Clausula n} (hc : c ∈ arm v b p) : c.length ≤ 1 := …
```

**theorem** `Codex.PairElimination.binary_closed` (proof elided · prova elidida)

```lean
theorem binary_closed (v : Fin n) (p : CNF n) (h : Binary p) : Binary (eliminate v p) := …
```

**def** `Codex.PairElimination.alphabet`

```lean
def alphabet (n : Nat) : List (Literal n) :=
  (List.finRange n).flatMap (fun i => [⟨i,false⟩, ⟨i,true⟩])
```

**def** `Codex.PairElimination.keys`

```lean
def keys (n : Nat) : CNF n :=
  [[]] ++ (alphabet n).map (fun a => [a]) ++
    (alphabet n).flatMap (fun a => (alphabet n).map (fun b => [a,b]))
```

**def** `Codex.PairElimination.pack`

```lean
def pack (p : CNF n) : CNF n := (keys n).filter (fun c => decide (c ∈ p))
```

**theorem** `Codex.PairElimination.alphabet_full` (proof elided · prova elidida)

```lean
private theorem alphabet_full (a : Literal n) : a ∈ alphabet n := …
```

**theorem** `Codex.PairElimination.keys_full` (proof elided · prova elidida)

```lean
private theorem keys_full (c : Clausula n) (h : c.length ≤ 2) : c ∈ keys n := …
```

**theorem** `Codex.PairElimination.regular_length` (proof elided · prova elidida)

```lean
private theorem regular_length {α β : Type} (ls : List α) (f : α → List β) (m : Nat)
    (h : ∀ a, (f a).length = m) : (ls.flatMap f).length = ls.length*m := …
```

**theorem** `Codex.PairElimination.key_count` (proof elided · prova elidida)

```lean
theorem key_count (n : Nat) : (keys n).length = 1+2*n+(2*n)^2 := …
```

**theorem** `Codex.PairElimination.pack_bound` (proof elided · prova elidida)

```lean
theorem pack_bound (p : CNF n) : (pack p).length ≤ 1+2*n+(2*n)^2 := …
```

**theorem** `Codex.PairElimination.pack_exact` (proof elided · prova elidida)

```lean
theorem pack_exact (p : CNF n) (h : Binary p) (x : Fin n → Bool) :
    passes (pack p) x = passes p x := …
```

**def** `Codex.PairElimination.outside`

> Quantification over the eliminated coordinates at a fixed outside assignment.

```lean
def outside (vs : List (Fin n)) (x y : Fin n → Bool) :=
  ∀ i, i ∉ vs → y i = x i
```

**def** `Codex.PairElimination.reduce`

```lean
def reduce : List (Fin n) → CNF n → CNF n
  | [], p => p
  | v :: vs, p => reduce vs (pack (eliminate v p))
```

**theorem** `Codex.PairElimination.packed_binary` (proof elided · prova elidida)

```lean
private theorem packed_binary (p : CNF n) (h : Binary p) : Binary (pack p) := …
```

**theorem** `Codex.PairElimination.reduce_exact` (proof elided · prova elidida)

```lean
theorem reduce_exact (vs : List (Fin n)) (p : CNF n) (h : Binary p) (x : Fin n → Bool) :
    passes (reduce vs p) x = true ↔ ∃ y, outside vs x y ∧ passes p y = true := …
```

**def** `Codex.PairElimination.binaryDecision`

```lean
def binaryDecision (p : CNF n) := passes (reduce (List.finRange n) p) (fun _ => false)
```

**theorem** `Codex.PairElimination.binary_decision_correct` (proof elided · prova elidida)

```lean
theorem binary_decision_correct (p : CNF n) (h : Binary p) :
    binaryDecision p = TGLExt.OPsiBitDaFormula.palavraDaFormula p := …
```


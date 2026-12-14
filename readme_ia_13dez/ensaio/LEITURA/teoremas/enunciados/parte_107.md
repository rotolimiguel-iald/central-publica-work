<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 107 of 138 · parte 107 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_106.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_108.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ClausulaNoSeparador` · v412 · 59 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ClausulaNoSeparador.lean)

> Join along a still-free Boolean. A crossing clause uses one extra bit
> per side, recording whether a local witness can satisfy its share of the
> clause while using the same boundary value.

**def** `Codex.FreeSeparator.slice`

```lean
def slice (p : CNF n) (c : Clausula n) (owner : Bool) : Clausula n :=
  c.filter (fun l => appears p l.var == owner)
```

**theorem** `Codex.FreeSeparator.hit` (proof elided · prova elidida)

```lean
private theorem hit (p : CNF n) (c : Clausula n) (owner : Bool) (x : Fin n → Bool) :
    satisfeita (slice p c owner) x = true ↔
      ∃ l ∈ c, appears p l.var = owner ∧ x l.var = l.pos := …
```

**theorem** `Codex.FreeSeparator.append_pass` (proof elided · prova elidida)

```lean
private theorem append_pass (p q : CNF n) (x : Fin n → Bool) :
    passes (p++q) x = true ↔ passes p x = true ∧ passes q x = true := …
```

**theorem** `Codex.FreeSeparator.last_pass` (proof elided · prova elidida)

```lean
private theorem last_pass (p : CNF n) (c : Clausula n) (x : Fin n → Bool) :
    passes (p++[c]) x = true ↔ passes p x = true ∧ satisfeita c x = true := …
```

**theorem** `Codex.FreeSeparator.conditional_join` (proof elided · prova elidida)

> This formula is valid for any known separator assignment contained in
> ms. The entering clause may mention both blocks and entirely new variables.
> Every literal is assigned to the left if it occurs in p, to the right
> otherwise, matching the definition of the pasted assignment.

```lean
theorem conditional_join (p q : CNF n) (c : Clausula n) (ms : List (Literal n))
    (cut : splitAtLabels p q ms) :
    Compatible ((p++q)++[c]) ms ↔
      (Compatible (p++[slice p c true]) ms ∧ Compatible q ms) ∨
      (Compatible p ms ∧ Compatible (q++[slice p c false]) ms) := …
```

**def** `Codex.FreeSeparator.oneFree`

```lean
def oneFree (p q : CNF n) (ms : List (Literal n)) (s : Fin n) : Prop :=
  ∀ i, appears p i = true → appears q i = true → i=s ∨ ∃ l ∈ ms, l.var=i
```

**theorem** `Codex.FreeSeparator.fixed` (proof elided · prova elidida)

```lean
private theorem fixed (p q : CNF n) (ms : List (Literal n)) (s : Fin n) (b : Bool)
    (cut : oneFree p q ms s) : splitAtLabels p q (⟨s,b⟩::ms) := …
```

**theorem** `Codex.FreeSeparator.split_value` (proof elided · prova elidida)

```lean
private theorem split_value (p : CNF n) (ms : List (Literal n)) (s : Fin n) :
    Compatible p ms ↔ Compatible p (⟨s,false⟩::ms) ∨ Compatible p (⟨s,true⟩::ms) := …
```

**abbrev** `Codex.FreeSeparator.Flags`

> For fixed marks the first bit tells if the block has a witness at all.
> The second requires that witness to satisfy a literal of its clause slice.

```lean
abbrev Flags := Bool × Bool
```

**def** `Codex.FreeSeparator.flags`

```lean
def flags (p : CNF n) (c : Clausula n) (ms : List (Literal n)) : Flags :=
  (search p ms,search (p++[c]) ms)
```

**def** `Codex.FreeSeparator.joinFlags`

```lean
def joinFlags (left right : Flags) := (left.2 && right.1) || (left.1 && right.2)
```

**def** `Codex.FreeSeparator.row`

```lean
def row (p q : CNF n) (c : Clausula n) (ms : List (Literal n)) :=
  joinFlags (flags p (slice p c true) ms) (flags q (slice p c false) ms)
```

**theorem** `Codex.FreeSeparator.row_exact` (proof elided · prova elidida)

```lean
theorem row_exact (p q : CNF n) (c : Clausula n) (ms : List (Literal n))
    (cut : splitAtLabels p q ms) : row p q c ms = true ↔ Compatible ((p++q)++[c]) ms := …
```

**def** `Codex.FreeSeparator.update`

```lean
def update (p q : CNF n) (c : Clausula n) (ms : List (Literal n)) (s : Fin n) :=
  row p q c (⟨s,false⟩::ms) || row p q c (⟨s,true⟩::ms)
```

**theorem** `Codex.FreeSeparator.update_exact` (proof elided · prova elidida)

```lean
theorem update_exact (p q : CNF n) (c : Clausula n) (ms : List (Literal n)) (s : Fin n)
    (cut : oneFree p q ms s) : update p q c ms s = true ↔ Compatible ((p++q)++[c]) ms := …
```

**theorem** `Codex.FreeSeparator.branch_exact` (proof elided · prova elidida)

> A branch label uses a pivot mark in addition to the shared live value.
> They may be the same variable.

```lean
theorem branch_exact (p q : CNF n) (c : Clausula n) (pivot s : Fin n) (v : Bool)
    (cut : oneFree p q [⟨pivot,v⟩] s) :
    update p q c [⟨pivot,v⟩] s = true ↔
      ∃ x : Fin n → Bool, x pivot = v ∧ passes ((p++q)++[c]) x = true := …
```

**inductive** `Codex.FreeSeparator.Stage`

```lean
inductive Stage where
  | start
  | leftLive (a : Bool)
  | leftBoth (a h : Bool)
  | beforeHit (a h r : Bool)
  deriving DecidableEq
```

**abbrev** `Codex.FreeSeparator.Reg`

```lean
abbrev Reg := Bool × Stage
```

**def** `Codex.FreeSeparator.receive`

```lean
def receive (s : Reg) (bit : Bool) : Reg :=
  match s.2 with
  | .start => (s.1,.leftLive bit)
  | .leftLive a => (s.1,.leftBoth a bit)
  | .leftBoth a h => (s.1,.beforeHit a h bit)
  | .beforeHit a h r => (s.1 || joinFlags (a,h) (r,bit),.start)
```

**def** `Codex.FreeSeparator.packet`

```lean
def packet (l r : Flags) : List Bool := [l.1,l.2,r.1,r.2]
```

**def** `Codex.FreeSeparator.traverse`

```lean
def traverse : Reg → List Bool → Reg × Nat
  | s,[] => (s,0)
  | s,v::vs => let result := traverse (receive s v) vs; (result.1,result.2+1)
```

**theorem** `Codex.FreeSeparator.traverse_spec` (proof elided · prova elidida)

```lean
theorem traverse_spec (s : Reg) (vs : List Bool) :
    traverse s vs = (vs.foldl receive s,vs.length) := …
```

**def** `Codex.FreeSeparator.packets`

```lean
def packets (p q : CNF n) (c : Clausula n) (ms : List (Literal n)) (s : Fin n) :=
  let atValue := fun (v : Bool) =>
    let marks := (⟨s,v⟩ : Literal n)::ms
    packet (flags p (slice p c true) marks) (flags q (slice p c false) marks)
  atValue false ++ atValue true
```

**theorem** `Codex.FreeSeparator.eight_moves` (proof elided · prova elidida)

```lean
theorem eight_moves (p q : CNF n) (c : Clausula n) (ms : List (Literal n)) (s : Fin n) :
    traverse (false,.start) (packets p q c ms s) = ((update p q c ms s,.start),8) := …
```

**theorem** `Codex.FreeSeparator.packet_decides` (proof elided · prova elidida)

```lean
theorem packet_decides (p q : CNF n) (c : Clausula n) (ms : List (Literal n)) (s : Fin n)
    (cut : oneFree p q ms s) :
    let r := …
```

**def** `Codex.FreeSeparator.shifted`

```lean
def shifted (l : Literal n) : Literal (n+3) := ⟨l.var.succ.succ.succ,l.pos⟩
```

**def** `Codex.FreeSeparator.renamed`

```lean
def renamed (p : CNF n) : CNF (n+3) := p.map (List.map shifted)
```

**def** `Codex.FreeSeparator.sepVar`

```lean
def sepVar (n : Nat) : Fin (n+3) := ⟨0,by omega⟩
```

**def** `Codex.FreeSeparator.leftVar`

```lean
def leftVar (n : Nat) : Fin (n+3) := ⟨1,by omega⟩
```

**def** `Codex.FreeSeparator.rightVar`

```lean
def rightVar (n : Nat) : Fin (n+3) := ⟨2,by omega⟩
```

**def** `Codex.FreeSeparator.leftEdge`

```lean
def leftEdge (n : Nat) : Clausula (n+3) := [⟨sepVar n,true⟩,⟨leftVar n,true⟩]
```

**def** `Codex.FreeSeparator.rightEdge`

```lean
def rightEdge (n : Nat) : Clausula (n+3) := [⟨sepVar n,true⟩,⟨rightVar n,true⟩]
```

**def** `Codex.FreeSeparator.bridge`

```lean
def bridge (n : Nat) : Clausula (n+3) := [⟨leftVar n,false⟩,⟨rightVar n,false⟩]
```

**def** `Codex.FreeSeparator.wrapped`

```lean
def wrapped (p : CNF n) : CNF (n+3) := renamed p ++ [leftEdge n,rightEdge n,bridge n]
```

**theorem** `Codex.FreeSeparator.renamed_eval` (proof elided · prova elidida)

```lean
private theorem renamed_eval (p : CNF n) (y : Fin (n+3) → Bool) :
    passes (renamed p) y = passes p (fun i => y i.succ.succ.succ) := …
```

**def** `Codex.FreeSeparator.witness`

```lean
def witness (x : Fin n → Bool) : Fin (n+3) → Bool :=
  Fin.cases true (Fin.cases false (Fin.cases false x))
```

**theorem** `Codex.FreeSeparator.witness_bits` (proof elided · prova elidida)

```lean
private theorem witness_bits (x : Fin n → Bool) :
    witness x (sepVar n) = true ∧ witness x (leftVar n) = false ∧
      witness x (rightVar n) = false := …
```

**theorem** `Codex.FreeSeparator.wrapped_compatible` (proof elided · prova elidida)

```lean
theorem wrapped_compatible (p : CNF n) : Compatible (wrapped p) [] ↔ Compatible p [] := …
```

**theorem** `Codex.FreeSeparator.right_absent` (proof elided · prova elidida)

```lean
private theorem right_absent (p : CNF n) : appears (renamed p) (rightVar n) = false := …
```

**theorem** `Codex.FreeSeparator.genuinely_shared` (proof elided · prova elidida)

```lean
theorem genuinely_shared (p : CNF n) :
    oneFree (renamed p ++ [leftEdge n]) [rightEdge n] [] (sepVar n) ∧
    appears (renamed p ++ [leftEdge n]) (sepVar n) = true ∧
    appears [rightEdge n] (sepVar n) = true := …
```

**def** `Codex.FreeSeparator.emit`

```lean
def emit : Letter → List Letter
  | .sign v => [.tick,.tick,.tick,.sign v]
  | l => [l]
```

**theorem** `Codex.FreeSeparator.emit_lit` (proof elided · prova elidida)

```lean
private theorem emit_lit (l : Literal n) : (spell l).flatMap emit = spell (shifted l) := …
```

**theorem** `Codex.FreeSeparator.emit_clause` (proof elided · prova elidida)

```lean
private theorem emit_clause (c : Clausula n) :
    (spellClause c).flatMap emit = spellClause (c.map shifted) := …
```

**theorem** `Codex.FreeSeparator.emit_formula` (proof elided · prova elidida)

```lean
private theorem emit_formula (p : CNF n) : (original p).flatMap emit = original (renamed p) := …
```

**def** `Codex.FreeSeparator.trailer`

```lean
def trailer := original [leftEdge 0,rightEdge 0,bridge 0]
```

**theorem** `Codex.FreeSeparator.emitted` (proof elided · prova elidida)

```lean
theorem emitted (p : CNF n) :
    (original p).flatMap emit ++ trailer = original (wrapped p) := …
```

**def** `Codex.FreeSeparator.writeMoves`

> A letter written consumes one rightward output-head move; a consumed
> input letter consumes one rightward input-head move. No search or random
> access is part of this representation change.

```lean
def writeMoves : List Letter → Nat
  | [] => 0
  | _::rest => writeMoves rest + 1
```

**def** `Codex.FreeSeparator.copyMoves`

```lean
def copyMoves : List Letter → Nat
  | [] => writeMoves trailer
  | l::rest => 1 + writeMoves (emit l) + copyMoves rest
```

**theorem** `Codex.FreeSeparator.copy_bound` (proof elided · prova elidida)

```lean
theorem copy_bound (w : List Letter) :
    copyMoves w ≤ 5*w.length+15 := …
```

**theorem** `Codex.FreeSeparator.free_before` (proof elided · prova elidida)

> Both boundary values really are possible before the entering clause,
> provided the arbitrary original formula has a model.

```lean
theorem free_before (p : CNF n) (b : Bool) :
    Compatible (renamed p ++ [leftEdge n,rightEdge n]) [⟨sepVar n,b⟩] ↔ Compatible p [] := …
```

**theorem** `Codex.FreeSeparator.false_closed` (proof elided · prova elidida)

```lean
theorem false_closed (p : CNF n) : ¬ Compatible (wrapped p) [⟨sepVar n,false⟩] := …
```

**theorem** `Codex.FreeSeparator.true_after` (proof elided · prova elidida)

> The surviving boundary bit is exactly SAT of the source formula.

```lean
theorem true_after (p : CNF n) :
    Compatible (wrapped p) [⟨sepVar n,true⟩] ↔ Compatible p [] := …
```

**inductive** `Codex.FreeSeparator.Move`

> Event trace of a left-to-right transducer. Each event is one charged
> head move; a read moves the source head and a write moves the target head.
> The output trace is produced in order from the current symbol.

```lean
inductive Move where
  | read (a : Letter)
  | write (a : Letter)
```

**def** `Codex.FreeSeparator.transport`

```lean
def transport : List Letter → List Move
  | [] => trailer.map Move.write
  | a::w => .read a :: (emit a).map Move.write ++ transport w
```

**def** `Codex.FreeSeparator.written`

```lean
def written (step : Move) : Option Letter := match step with
  | .read _ => none
  | .write a => some a
```

**def** `Codex.FreeSeparator.consumed`

```lean
def consumed (step : Move) : Option Letter := match step with
  | .read a => some a
  | .write _ => none
```

**theorem** `Codex.FreeSeparator.writes` (proof elided · prova elidida)

```lean
private theorem writes (w : List Letter) :
    (w.map Move.write).filterMap written = w ∧
    (w.map Move.write).filterMap consumed = [] ∧ writeMoves w = w.length := …
```

**theorem** `Codex.FreeSeparator.transport_spec` (proof elided · prova elidida)

```lean
theorem transport_spec (w : List Letter) :
    (transport w).filterMap consumed = w ∧
    (transport w).filterMap written = (w.flatMap emit ++ trailer) ∧
    (transport w).length = copyMoves w := …
```

**theorem** `Codex.FreeSeparator.linear_embedding` (proof elided · prova elidida)

```lean
theorem linear_embedding (p : CNF n) :
    let steps := …
```

### `TGLExt.CoberturaAfin` · v412 · 14 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CoberturaAfin.lean)

**def** `IALD.CoberturaAfin.disjunctions`

```lean
def disjunctions (n : Nat) : CNF (n+n) :=
  List.ofFn (fun i : Fin n => [⟨i.castAdd n,true⟩,⟨Fin.natAdd n i,true⟩])
```

**def** `IALD.CoberturaAfin.Good`

```lean
def Good {n} (x : Assignment (n+n)) : Prop :=
  ∀ i : Fin n, x (i.castAdd n) = true ∨ x (Fin.natAdd n i) = true
```

**theorem** `IALD.CoberturaAfin.cnf_spec` (proof elided · prova elidida)

```lean
theorem cnf_spec (n : Nat) (x : Assignment (n+n)) :
    passes (disjunctions n) x = true ↔ Good x := …
```

**theorem** `IALD.CoberturaAfin.size` (proof elided · prova elidida)

```lean
theorem size (n : Nat) : (disjunctions n).length = n ∧
    ∀ c ∈ disjunctions n, c.length = 2 := …
```

**inductive** `IALD.CoberturaAfin.Tri`

```lean
inductive Tri where
  | low | high | both
```

**def** `IALD.CoberturaAfin.bits`

```lean
def bits : Tri → Bool × Bool
  | .low => (false,true)
  | .high => (true,false)
  | .both => (true,true)
```

**def** `IALD.CoberturaAfin.draw`

```lean
def draw {n} (u : Fin n → Tri) : Assignment (n+n) :=
  Fin.append (fun i => (bits (u i)).1) (fun j => (bits (u j)).2)
```

**theorem** `IALD.CoberturaAfin.draw_good` (proof elided · prova elidida)

```lean
theorem draw_good {n} (u : Fin n → Tri) : Good (draw u) := …
```

**def** `IALD.CoberturaAfin.Occurs`

```lean
def Occurs {n} (s : Label (n+n)) (i : Fin n) (v : Tri) : Prop :=
  ∃ x, fits s x = true ∧ x (i.castAdd n) = (bits v).1 ∧ x (Fin.natAdd n i) = (bits v).2
```

**theorem** `IALD.CoberturaAfin.draw_occurs` (proof elided · prova elidida)

```lean
theorem draw_occurs {n} (s : Label (n+n)) (u : Fin n → Tri)
    (hs : fits s (draw u) = true) (i : Fin n) : Occurs s i (u i) := …
```

**theorem** `IALD.CoberturaAfin.missing_value` (proof elided · prova elidida)

> As três testemunhas podem ser três atribuições diferentes. Seu XOR
>     ternário ainda pertence ao MESMO rótulo e quebraria a cláusula i.

```lean
theorem missing_value {n} (s : Label (n+n)) (sound : ∀ x, fits s x = true → Good x)
    (i : Fin n) : Occurs s i .low → Occurs s i .high → Occurs s i .both → False := …
```

**def** `IALD.CoberturaAfin.color`

> Um dos dois bits originais separa todos os símbolos realmente alcançados
>     naquela projeção. A escolha clássica é suficiente para o limite inferior.

```lean
noncomputable def color {n} (s : Label (n+n)) (i : Fin n) (v : Tri) : Bool := by
  classical
  exact if Occurs s i .low then (bits v).1 else (bits v).2
```

**theorem** `IALD.CoberturaAfin.color_injective_inside` (proof elided · prova elidida)

```lean
theorem color_injective_inside {n} (s : Label (n+n)) (sound : ∀ x, fits s x = true → Good x)
    (i : Fin n) (a b : Tri) (ha : Occurs s i a) (hb : Occurs s i b)
    (he : color s i a = color s i b) : a = b := …
```

**theorem** `IALD.CoberturaAfin.cover_lower_bound` (proof elided · prova elidida)

> Toda cobertura por K rótulos afins explícitos precisa de K·2ⁿ ≥ 3ⁿ.
>     Não impõe ordem de variáveis, pivôs, partição disjunta ou método de escolha.

```lean
theorem cover_lower_bound (n k : Nat) (labels : Fin k → Label (n+n))
    (correct : ∀ x, (∃ j, fits (labels j) x = true) ↔ passes (disjunctions n) x = true) :
    3^n ≤ k * 2^n := …
```

### `TGLExt.CompilaHornNaFita` · v412 · 41 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CompilaHornNaFita.lean)

**inductive** `IALD.CompilaHornNaFita.Phase`

```lean
inductive Phase where | scan | need | save | skip | issue | halt
```

**structure** `IALD.CompilaHornNaFita.Cfg`

```lean
structure Cfg where
  mode : Phase
  input : List Letter
  out : List Sym
  cur : Nat
  has : Bool
  saved : Nat
```

**def** `IALD.CompilaHornNaFita.step`

```lean
def step (c : Cfg) : Cfg := …
```

**def** `IALD.CompilaHornNaFita.run`

```lean
def run : Nat → Cfg → Cfg
  | 0,c => c
  | k+1,c => run k (step c)
```

**theorem** `IALD.CompilaHornNaFita.run_add` (proof elided · prova elidida)

```lean
theorem run_add (k j : Nat) (s : Cfg) : run (k+j) s = run j (run k s) := …
```

**theorem** `IALD.CompilaHornNaFita.one` (proof elided · prova elidida)

```lean
theorem one (s : Cfg) : run 1 s = step s := …
```

**def** `IALD.CompilaHornNaFita.ready`

```lean
def ready (ip : List Letter) (out : List Sym) (h : Option Nat) : Cfg :=
  ⟨.scan,ip,out,0,h.isSome,h.getD 0⟩
```

**theorem** `IALD.CompilaHornNaFita.ticks` (proof elided · prova elidida)

```lean
theorem ticks (k j : Nat) (ip : List Letter) (out : List Sym) (b : Bool) (z : Nat) :
    run k ⟨.scan,List.replicate k .tick ++ ip,out,j,b,z⟩ = ⟨.scan,ip,out,j+k,b,z⟩ := …
```

**theorem** `IALD.CompilaHornNaFita.need_trace` (proof elided · prova elidida)

```lean
theorem need_trace (k : Nat) (ip : List Letter) (out : List Sym) (b : Bool) (z : Nat) :
    run (k+1) ⟨.need,ip,out,k,b,z⟩ =
      ⟨.scan,ip,.need :: (List.replicate k .tick ++ out),0,b,z⟩ := …
```

**theorem** `IALD.CompilaHornNaFita.save_trace` (proof elided · prova elidida)

```lean
theorem save_trace (k z : Nat) (ip : List Letter) (out : List Sym) :
    run (k+1) ⟨.save,ip,out,k,true,z⟩ = ⟨.scan,ip,out,0,true,z+k⟩ := …
```

**theorem** `IALD.CompilaHornNaFita.skip_trace` (proof elided · prova elidida)

```lean
theorem skip_trace (k z : Nat) (ip : List Letter) (out : List Sym) :
    run (k+1) ⟨.skip,ip,out,k,true,z⟩ = ⟨.scan,ip,out,0,true,z⟩ := …
```

**theorem** `IALD.CompilaHornNaFita.issue_trace` (proof elided · prova elidida)

```lean
theorem issue_trace (z : Nat) (ip : List Letter) (out : List Sym) :
    run (z+1) ⟨.issue,ip,out,0,true,z⟩ =
      ready ip (.setBit :: (List.replicate z .tick ++ out)) none := …
```

**def** `IALD.CompilaHornNaFita.selectLit`

```lean
def selectLit (h : Option Nat) (l : Literal n) : Option Nat :=
  if l.pos then h.or (some l.var.val) else h
```

**def** `IALD.CompilaHornNaFita.bodyLit`

```lean
def bodyLit (l : Literal n) : List Sym := if l.pos then [] else arg l.var .need
```

**theorem** `IALD.CompilaHornNaFita.read_lit` (proof elided · prova elidida)

```lean
theorem read_lit (l : Literal n) (ip : List Letter) (out : List Sym) (h : Option Nat) :
    run (2*(spell l).length) (ready (spell l ++ ip) out h) =
       ready ip ((bodyLit l).reverse ++ out) (selectLit h l) := …
```

**theorem** `IALD.CompilaHornNaFita.read_lits` (proof elided · prova elidida)

```lean
theorem read_lits (cs : Clausula n) (ip : List Letter) (out : List Sym) (h : Option Nat) :
    run (2*(cs.flatMap spell).length) (ready (cs.flatMap spell ++ ip) out h) =
      ready ip ((cs.flatMap bodyLit).reverse ++ out) (cs.foldl selectLit h) := …
```

**theorem** `IALD.CompilaHornNaFita.body_eq` (proof elided · prova elidida)

```lean
theorem body_eq (c : Clausula n) : c.flatMap bodyLit = args (names c false) := …
```

**def** `IALD.CompilaHornNaFita.chosen`

```lean
def chosen (c : Clausula n) : Rule n := ⟨names c false,(names c true).head?⟩
```

**theorem** `IALD.CompilaHornNaFita.select_eq` (proof elided · prova elidida)

```lean
theorem select_eq (c : Clausula n) (h : Option Nat) :
    c.foldl selectLit h = h.or ((chosen c).head.map Fin.val) := …
```

**def** `IALD.CompilaHornNaFita.term`

```lean
def term : Option Nat → List Sym
  | none => [.deny]
  | some k => List.replicate k .tick ++ [.setBit]
```

**def** `IALD.CompilaHornNaFita.termTime`

```lean
def termTime : Option Nat → Nat
  | none => 1
  | some k => k+2
```

**theorem** `IALD.CompilaHornNaFita.delimiter` (proof elided · prova elidida)

```lean
theorem delimiter (h : Option Nat) (ip : List Letter) (out : List Sym) :
    run (termTime h) (ready (.delimiter :: ip) out h) = ready ip ((term h).reverse ++ out) none := …
```

**theorem** `IALD.CompilaHornNaFita.line_term` (proof elided · prova elidida)

```lean
theorem line_term (r : Rule n) :
    line r = args r.body ++ term (r.head.map Fin.val) := …
```

**def** `IALD.CompilaHornNaFita.clauseTime`

```lean
def clauseTime (c : Clausula n) :=
  2*(c.flatMap spell).length + termTime ((chosen c).head.map Fin.val)
```

**theorem** `IALD.CompilaHornNaFita.read_clause` (proof elided · prova elidida)

```lean
theorem read_clause (c : Clausula n) (ip : List Letter) (out : List Sym) :
    run (clauseTime c) (ready (spellClause c ++ ip) out none) =
      ready ip ((line (chosen c)).reverse ++ out) none := …
```

**def** `IALD.CompilaHornNaFita.totalTime`

```lean
def totalTime (p : CNF n) := (p.map clauseTime).sum
```

**theorem** `IALD.CompilaHornNaFita.compile` (proof elided · prova elidida)

```lean
theorem compile (p : CNF n) (ip : List Letter) (out : List Sym) :
    run (totalTime p) (ready (original p ++ ip) out none) =
      ready ip ((program (p.map chosen)).reverse ++ out) none := …
```

**theorem** `IALD.CompilaHornNaFita.chosen_mem` (proof elided · prova elidida)

```lean
theorem chosen_mem (c : Clausula n) : chosen c ∈ alternatives c := …
```

**theorem** `IALD.CompilaHornNaFita.term_bound` (proof elided · prova elidida)

```lean
theorem term_bound (c : Clausula n) :
    termTime ((chosen c).head.map Fin.val) ≤ (c.flatMap spell).length+2 := …
```

**theorem** `IALD.CompilaHornNaFita.time_bound` (proof elided · prova elidida)

```lean
theorem time_bound (p : CNF n) : totalTime p ≤ 3*(original p).length := …
```

**def** `IALD.CompilaHornNaFita.moves`

> Soma dos deslocamentos de entrada, saída e ambas as cabeças auxiliares.
>     O comprimento das listas e as diferenças são medidores, não operações do controle.

```lean
def moves (s t : Cfg) :=
  Nat.dist s.input.length t.input.length + Nat.dist s.out.length t.out.length +
    Nat.dist s.cur t.cur + Nat.dist s.saved t.saved
```

**def** `IALD.CompilaHornNaFita.travel`

```lean
def travel : Nat → Cfg → Nat | 0,_ => 0 | k+1,c => moves c (step c) + travel k (step c)
```

**theorem** `IALD.CompilaHornNaFita.one_step` (proof elided · prova elidida)

```lean
theorem one_step (c : Cfg) : moves c (step c) ≤ 2 := …
```

**theorem** `IALD.CompilaHornNaFita.travel_bound` (proof elided · prova elidida)

```lean
theorem travel_bound (k : Nat) (c : Cfg) : travel k c ≤ 2*k := …
```

**def** `IALD.CompilaHornNaFita.IsHorn`

```lean
def IsHorn (p : CNF n) := ∀ c ∈ p, (names c true).length ≤ 1
```

**theorem** `IALD.CompilaHornNaFita.unique_alternative` (proof elided · prova elidida)

```lean
theorem unique_alternative (c : Clausula n) (h : (names c true).length ≤ 1) :
    alternatives c = [chosen c] := …
```

**theorem** `IALD.CompilaHornNaFita.horn_select` (proof elided · prova elidida)

```lean
theorem horn_select (p : CNF n) (h : IsHorn p) : programs p = [p.map chosen] := …
```

**theorem** `IALD.CompilaHornNaFita.semantic` (proof elided · prova elidida)

```lean
theorem semantic (p : CNF n) (h : IsHorn p) :
    palavraDaFormula ((p.map chosen).map asClause) = palavraDaFormula p := …
```

**theorem** `IALD.CompilaHornNaFita.physical_compilation` (proof elided · prova elidida)

> A máquina começa com os símbolos de p e quatro cabeças em suas bordas.
>     O resultado da fita de saída, lida na ordem de escrita, é o programa Horn.
>     O limite vale também fora da classe, mas lá se escolhe apenas um candidato.

```lean
theorem physical_compilation (p : CNF n) :
    let c := …
```

**def** `IALD.CompilaHornNaFita.dock`

> Na troca de controle, a cabeça permanece à direita do último símbolo.
>     A próxima máquina precisa realmente rebobinar a fita que acabou de receber.

```lean
def dock (c : Cfg) : Codex.SparseHornTape.Cfg := ⟨.back,true,false,false,c.out,[],0,∅⟩
```

**theorem** `IALD.CompilaHornNaFita.flat_horn_stages` (proof elided · prova elidida)

> Composição dos três traços, partindo da CNF bruta Horn: compila, rebobina,
>     verifica. O orçamento inclui uma transição adicional de troca de controle.

```lean
theorem flat_horn_stages (p : CNF n) (horn : IsHorn p) :
    let g := …
```

### `TGLExt.ConjugacaoFinita` · v412 · 20 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConjugacaoFinita.lean)

**abbrev** `FiniteProductCandidate.Spin`

```lean
abbrev Spin := (Fin 2 × Fin 2) → ℂ
```

**abbrev** `FiniteProductCandidate.Modes`

```lean
abbrev Modes := Spin × Spin
```

**def** `FiniteProductCandidate.charge`

> Charge conjugation on one finite spinor.

```lean
def charge (v : Spin) : Spin := matC *ᵥ star v
```

**theorem** `FiniteProductCandidate.charge_add` (proof elided · prova elidida)

```lean
theorem charge_add (v w : Spin) : charge (v+w) = charge v + charge w := …
```

**theorem** `FiniteProductCandidate.charge_conjugate_linear` (proof elided · prova elidida)

```lean
theorem charge_conjugate_linear (z : ℂ) (v : Spin) :
    charge (z • v) = star z • charge v := …
```

**theorem** `FiniteProductCandidate.starVector` (proof elided · prova elidida)

```lean
private theorem starVector (M : Mat4) (v : Spin) :
    star (M *ᵥ v) = M.map star *ᵥ star v := …
```

**theorem** `FiniteProductCandidate.charge_square` (proof elided · prova elidida)

```lean
theorem charge_square (v : Spin) : charge (charge v) = -v := …
```

**theorem** `FiniteProductCandidate.c_unitary` (proof elided · prova elidida)

```lean
private theorem c_unitary : matCᴴ * matC = 1 := …
```

**def** `FiniteProductCandidate.herm`

> The standard Hermitian form in an orthonormal basis.

```lean
def herm (v w : Spin) : ℂ := star v ⬝ᵥ w
```

**theorem** `FiniteProductCandidate.charge_antiunitary` (proof elided · prova elidida)

```lean
theorem charge_antiunitary (v w : Spin) :
    herm (charge v) (charge w) = star (herm v w) := …
```

**theorem** `FiniteProductCandidate.charge_intertwines` (proof elided · prova elidida)

```lean
private theorem charge_intertwines (M N : Mat4) (h : matC * M.map star * matC = N) (v : Spin) :
    charge (M *ᵥ v) = N *ᵥ charge v := …
```

**theorem** `FiniteProductCandidate.charge_at_fixed_mode` (proof elided · prova elidida)

```lean
theorem charge_at_fixed_mode (k : Fin 4 → ℝ) (v : Spin) :
    charge ((somaGamas k) *ᵥ v) = (somaGamas (fun j => -k j)) *ᵥ charge v := …
```

**theorem** `FiniteProductCandidate.charge_grading` (proof elided · prova elidida)

```lean
theorem charge_grading (v : Spin) : charge (chi *ᵥ v) = chi *ᵥ charge v := …
```

**def** `FiniteProductCandidate.pairCharge`

> Finite direct sum of two labelled fibers k and −k. The exchange is specified explicitly.

```lean
def pairCharge (v : Modes) : Modes := (charge v.2, charge v.1)
```

**def** `FiniteProductCandidate.pairDirac`

```lean
def pairDirac (k : Fin 4 → ℝ) (v : Modes) : Modes :=
  (somaGamas k *ᵥ v.1, somaGamas (fun j => -k j) *ᵥ v.2)
```

**def** `FiniteProductCandidate.pairGrade`

```lean
def pairGrade (v : Modes) : Modes := (chi *ᵥ v.1, chi *ᵥ v.2)
```

**def** `FiniteProductCandidate.pairHerm`

```lean
def pairHerm (v w : Modes) : ℂ := herm v.1 w.1 + herm v.2 w.2
```

**theorem** `FiniteProductCandidate.pairCharge_antiunitary` (proof elided · prova elidida)

```lean
theorem pairCharge_antiunitary (v w : Modes) :
    pairHerm (pairCharge v) (pairCharge w) = star (pairHerm v w) := …
```

**theorem** `FiniteProductCandidate.pairCharge_semilinear` (proof elided · prova elidida)

```lean
theorem pairCharge_semilinear (z : ℂ) (v w : Modes) :
    pairCharge (v+w) = pairCharge v + pairCharge w ∧
    pairCharge (z • v) = star z • pairCharge v := …
```

**theorem** `FiniteProductCandidate.paired_signs` (proof elided · prova elidida)

> The KO-4 signs (-,+,+) on the explicitly doubled, finite system.

```lean
theorem paired_signs (k : Fin 4 → ℝ) (v : Modes) :
    pairCharge (pairCharge v) = -v ∧
    pairCharge (pairDirac k v) = pairDirac k (pairCharge v) ∧
    pairCharge (pairGrade v) = pairGrade (pairCharge v) := …
```

### `TGLExt.ConsultaPonderada` · v412 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConsultaPonderada.lean)

**def** `Codex.WeightedQueries.readReal`

> A cláusula só altera a massa da região onde falha.

```lean
noncomputable def readReal (t : ℝ) : CNF n → Mask n → ℝ
  | [], M => (volume M : ℝ)
  | c :: p, M => readReal t p M + (Real.exp (-t) - 1) * readReal t p (miss M c)
```

**def** `Codex.WeightedQueries.maskedWeight`

```lean
noncomputable def maskedWeight (t : ℝ) (p : CNF n) (M : Mask n) : ℝ := by
  classical
  exact ∑ x : Fin n → Bool, if compatible M x then pesoDas p t x else 0
```

**theorem** `Codex.WeightedQueries.readReal_correct` (proof elided · prova elidida)

```lean
theorem readReal_correct (t : ℝ) (p : CNF n) (M : Mask n) :
    readReal t p M = maskedWeight t p M := …
```

**def** `Codex.WeightedQueries.pin`

> Fixa somente as coordenadas indicadas, deixando ambos os ramos nas demais.

```lean
def pin (S : Finset (Fin n)) (u : Fin n → Bool) : Mask n := fun i =>
  if i ∈ S then encode (!(u i)) (u i) else .both
```

**theorem** `Codex.WeightedQueries.allowed_pin` (proof elided · prova elidida)

```lean
theorem allowed_pin (S : Finset (Fin n)) (u : Fin n → Bool) (i : Fin n) (b : Bool) :
    allowed (pin S u) i b = true ↔ (i ∈ S → b = u i) := …
```

**theorem** `Codex.WeightedQueries.compatible_pin` (proof elided · prova elidida)

```lean
theorem compatible_pin (S : Finset (Fin n)) (u x : Fin n → Bool) :
    compatible (pin S u) x ↔ ∀ i ∈ S, x i = u i := …
```

**theorem** `Codex.WeightedQueries.reads_frontier_cell` (proof elided · prova elidida)

> A mesma máscara consulta exatamente uma célula do resumo de `OResumoEPsiBit`, em qualquer corte.

```lean
theorem reads_frontier_cell (φ : CNF n) (t : ℝ) (j : ℕ) (u : Fin n → Bool) :
    readReal t (φ.take j) (pin (fronteira φ j) u) = resumo φ t j u := …
```

### `TGLExt.ConsultasRotuladas` · v412 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConsultasRotuladas.lean)

**abbrev** `Codex.LabeledQueries.Mask`

```lean
abbrev Mask (n : ℕ) := Fin n → Letter
```

**def** `Codex.LabeledQueries.allowed`

```lean
def allowed (M : Mask n) (i : Fin n) (b : Bool) : Bool :=
  if b then (bits (M i)).2 else (bits (M i)).1
```

**def** `Codex.LabeledQueries.compatible`

```lean
def compatible (M : Mask n) (x : Fin n → Bool) : Prop :=
  ∀ i, allowed M i (x i) = true
```

**def** `Codex.LabeledQueries.ban`

```lean
def ban (M : Mask n) (l : Literal n) : Mask n := fun i =>
  encode (allowed M i false && !(decide (i = l.var) && (false == l.pos)))
         (allowed M i true  && !(decide (i = l.var) && (true == l.pos)))
```

**theorem** `Codex.LabeledQueries.allowed_ban` (proof elided · prova elidida)

```lean
theorem allowed_ban (M : Mask n) (l : Literal n) (i : Fin n) (b : Bool) :
    allowed (ban M l) i b =
      (allowed M i b && !(decide (i = l.var) && (b == l.pos))) := …
```

**theorem** `Codex.LabeledQueries.compatible_ban` (proof elided · prova elidida)

```lean
theorem compatible_ban (M : Mask n) (l : Literal n) (x : Fin n → Bool) :
    compatible (ban M l) x ↔ compatible M x ∧ l.vale x = false := …
```

**def** `Codex.LabeledQueries.miss`

> A single labeled rectangle specifying exactly the assignments where the clause fails.

```lean
def miss (M : Mask n) (c : Clausula n) := c.foldl ban M
```

**theorem** `Codex.LabeledQueries.compatible_miss` (proof elided · prova elidida)

```lean
theorem compatible_miss (M : Mask n) (c : Clausula n) (x : Fin n → Bool) :
    compatible (miss M c) x ↔ compatible M x ∧ satisfeita c x = false := …
```

**def** `Codex.LabeledQueries.volume`

```lean
def volume (M : Mask n) : ℕ :=
  ∏ i, (∑ b : Bool, if allowed M i b then 1 else 0)
```

**def** `Codex.LabeledQueries.run`

> Executable query route. The second component counts base-volume evaluations of this recursion.

```lean
def run : CNF n → Mask n → ℕ × ℕ
  | [], M => (volume M, 1)
  | c :: p, M =>
    let a := run p M
    let b := run p (miss M c)
    (a.1 - b.1, a.2 + b.2)
```

**def** `Codex.LabeledQueries.count`

```lean
noncomputable def count (M : Mask n) (p : CNF n) : ℕ := by
  classical
  exact ∑ x : Fin n → Bool, if compatible M x ∧ passes p x = true then 1 else 0
```

**theorem** `Codex.LabeledQueries.volume_correct` (proof elided · prova elidida)

```lean
theorem volume_correct (M : Mask n) : volume M = count M [] := …
```

**theorem** `Codex.LabeledQueries.count_split` (proof elided · prova elidida)

```lean
theorem count_split (M : Mask n) (c : Clausula n) (p : CNF n) :
    count M (c :: p) + count (miss M c) p = count M p := …
```

**theorem** `Codex.LabeledQueries.run_exact` (proof elided · prova elidida)

```lean
theorem run_exact (p : CNF n) (M : Mask n) :
    (run p M).1 = count M p ∧ (run p M).2 = 2 ^ p.length := …
```

**def** `Codex.LabeledQueries.free`

```lean
def free : Mask n := fun _ => .both
```

**theorem** `Codex.LabeledQueries.reads_word` (proof elided · prova elidida)

```lean
theorem reads_word (p : CNF n) :
    decide (0 < (run p free).1) = palavraDaFormula p := …
```

### `TGLExt.ConteudoNaFita` · v412 · 45 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ConteudoNaFita.lean)

> A raw unary-CNF reader for two pivot stars. Clauses from the two stars
> can be interleaved and target names can recur in any order. The reader
> derives all signed obligations from literal signs for each pivot branch.
> One pass per possible address trades time for keeping just its two flags.
> The movement metric counts the original input head in both directions.
> The independent unary ruler and the sweep counter are auxiliary storage.

**structure** `Codex.NamedTape.Tape`

```lean
structure Tape where
  left : List Letter
  right : List Letter
```

**def** `Codex.NamedTape.back`

```lean
def back : Tape → Tape
  | ⟨a::rest,w⟩ => ⟨rest,a::w⟩
  | t => t
```

**def** `Codex.NamedTape.backMoves`

```lean
def backMoves (t : Tape) : Nat := if t.left.isEmpty then 0 else 1
```

**structure** `Codex.NamedTape.Visit`

```lean
structure Visit (σ : Type) where
  value : σ
  tape : Tape
  moves : Nat
```

**def** `Codex.NamedTape.roundTrip`

> Advance onto the right neighbour, run on that suffix, then move back
> one square on the tape returned by the recursive call. The left list is
> the reversed prefix in the mathematical representation of the head.

```lean
def roundTrip {σ : Type} (push : σ → Letter → σ) (s : σ)
    (l : List Letter) : List Letter → Visit σ
  | [] => ⟨s,⟨l,[]⟩,0⟩
  | a::w =>
    let r := roundTrip push (push s a) (a::l) w
    ⟨r.value,back r.tape,1+r.moves+backMoves r.tape⟩
```

**theorem** `Codex.NamedTape.roundTrip_spec` (proof elided · prova elidida)

```lean
theorem roundTrip_spec {σ : Type} (push : σ → Letter → σ) (s : σ) (l w : List Letter) :
    roundTrip push s l w = ⟨w.foldl push s,⟨l,w⟩,2*w.length⟩ := …
```

**structure** `Codex.NamedTape.Ruler`

```lean
structure Ruler where
  left : Nat
  pastEnd : Bool
  nonempty : Bool
  deriving DecidableEq
```

**def** `Codex.NamedTape.atWidth`

```lean
def atWidth (k t : Nat) : Ruler := ⟨k-t,decide (k<t),decide (0<t)⟩
```

**def** `Codex.NamedTape.tick`

```lean
def tick (r : Ruler) : Ruler := ⟨r.left-1,r.pastEnd || (r.left==0),true⟩
```

**def** `Codex.NamedTape.nameMatch`

```lean
def nameMatch (r : Ruler) := (r.left==0) && !r.pastEnd
```

**theorem** `Codex.NamedTape.tick_width` (proof elided · prova elidida)

```lean
private theorem tick_width (k t : Nat) : tick (atWidth k t) = atWidth k (t+1) := …
```

**theorem** `Codex.NamedTape.nameMatch_width` (proof elided · prova elidida)

```lean
private theorem nameMatch_width (k t : Nat) : nameMatch (atWidth k t) = decide (t=k) := …
```

**abbrev** `Codex.NamedTape.Flags`

```lean
abbrev Flags := Bool × Bool
```

**def** `Codex.NamedTape.insert`

```lean
def insert (s : Flags) (b : Bool) : Flags := if b then (s.1,true) else (true,s.2)
```

**def** `Codex.NamedTape.marked`

```lean
def marked (s : Flags) (b : Bool) := if b then s.2 else s.1
```

**structure** `Codex.NamedTape.Reg`

```lean
structure Reg where
  ruler : Ruler
  active : Option Bool
  flags : Flags
```

**def** `Codex.NamedTape.clean`

```lean
def clean (k : Nat) (flags : Flags) : Reg := ⟨atWidth k 0,none,flags⟩
```

**def** `Codex.NamedTape.see`

```lean
def see (k : Nat) (u v : Bool) (s : Reg) : Letter → Reg
  | .tick => {s with ruler := tick s.ruler}
  | .delimiter => clean k s.flags
  | .sign b => match s.active with
    | none => ⟨atWidth k 0,some ((if s.ruler.nonempty then v else u) != b),s.flags⟩
    | some hot => clean k (if hot && nameMatch s.ruler then insert s.flags b else s.flags)
```

**theorem** `Codex.NamedTape.ticks` (proof elided · prova elidida)

```lean
private theorem ticks (k : Nat) (u v : Bool) (hot : Option Bool) (flags : Flags) (t : Nat) :
    (List.replicate t Letter.tick).foldl (see k u v) ⟨atWidth k 0,hot,flags⟩ =
      ⟨atWidth k t,hot,flags⟩ := …
```

**structure** `Codex.NamedTape.Row`

```lean
structure Row (n : Nat) where
  secondPivot : Bool
  pivotSign : Bool
  name : Fin n
  sign : Bool
  deriving DecidableEq
```

**def** `Codex.NamedTape.pivot`

```lean
def pivot (a b : Fin n) (r : Row n) := if r.secondPivot then b else a
```

**def** `Codex.NamedTape.clause`

```lean
def clause (a b : Fin n) (r : Row n) : Clausula n := edge (pivot a b r) r.name (r.pivotSign,r.sign)
```

**def** `Codex.NamedTape.formula`

```lean
def formula (a b : Fin n) (rows : List (Row n)) : CNF n := rows.map (clause a b)
```

**def** `Codex.NamedTape.forced`

```lean
def forced (u v : Bool) (r : Row n) := (if r.secondPivot then v else u) != r.pivotSign
```

**def** `Codex.NamedTape.applyRow`

```lean
def applyRow (k : Nat) (u v : Bool) (s : Flags) (r : Row n) : Flags :=
  if forced u v r && decide (r.name.val=k) then insert s r.sign else s
```

**theorem** `Codex.NamedTape.one_row` (proof elided · prova elidida)

```lean
private theorem one_row (a b : Fin n) (ha : a.val=0) (hb : 0<b.val) (r : Row n)
    (k : Nat) (u v : Bool) (s : Flags) :
    (spellClause (clause a b r)).foldl (see k u v) (clean k s) =
      clean k (applyRow k u v s r) := …
```

**theorem** `Codex.NamedTape.rows_read` (proof elided · prova elidida)

```lean
private theorem rows_read (a b : Fin n) (ha : a.val=0) (hb : 0<b.val) (rows : List (Row n))
    (k : Nat) (u v : Bool) (s : Flags) :
    (original (formula a b rows)).foldl (see k u v) (clean k s) =
      clean k (rows.foldl (applyRow k u v) s) := …
```

**def** `Codex.NamedTape.Demand`

```lean
def Demand (rows : List (Row n)) (u v : Bool) (k : Nat) (s : Bool) : Prop :=
  ∃ r ∈ rows, forced u v r = true ∧ r.name.val = k ∧ r.sign = s
```

**theorem** `Codex.NamedTape.fold_mark` (proof elided · prova elidida)

```lean
private theorem fold_mark (rows : List (Row n)) (u v : Bool) (k : Nat) (s : Flags) (h : Bool) :
    marked (rows.foldl (applyRow k u v) s) h = true ↔ marked s h = true ∨ Demand rows u v k h := …
```

**def** `Codex.NamedTape.flags`

```lean
def flags (w : List Letter) (u v : Bool) (k : Nat) :=
  (w.foldl (see k u v) (clean k (false,false))).flags
```

**def** `Codex.NamedTape.consistent`

```lean
def consistent (s : Flags) := !(s.1 && s.2)
```

**theorem** `Codex.NamedTape.demands_on_tape` (proof elided · prova elidida)

```lean
theorem demands_on_tape (a b : Fin n) (ha : a.val=0) (hb : 0<b.val) (rs : List (Row n))
    (u v : Bool) (k : Nat) (s : Bool) :
    marked (flags (original (formula a b rs)) u v k) s = true ↔ Demand rs u v k s := …
```

**def** `Codex.NamedTape.survey`

> All passes start from the tape returned by the preceding pass.

```lean
def survey (u v : Bool) (t : Tape) : Nat → Visit Bool
  | 0 =>
    let r := roundTrip (see 0 u v) (clean 0 (false,false)) t.left t.right
    ⟨consistent r.value.flags,r.tape,r.moves⟩
  | k+1 =>
    let r := roundTrip (see (k+1) u v) (clean (k+1) (false,false)) t.left t.right
    let rest := survey u v r.tape k
    ⟨consistent r.value.flags && rest.value,rest.tape,r.moves+rest.moves⟩
```

**theorem** `Codex.NamedTape.survey_spec` (proof elided · prova elidida)

```lean
private theorem survey_spec (u v : Bool) (l w : List Letter) (k : Nat) :
    let r := …
```

**def** `Codex.NamedTape.reader`

```lean
def reader (u v : Bool) (w : List Letter) : Visit Bool :=
  let measured := roundTrip (fun x (_ : Letter) => x+1) 0 [] w
  let r := survey u v measured.tape measured.value
  ⟨r.value,r.tape,measured.moves+r.moves⟩
```

**theorem** `Codex.NamedTape.measure` (proof elided · prova elidida)

```lean
private theorem measure (s : Nat) (w : List Letter) :
    w.foldl (fun x (_ : Letter) => x+1) s = s+w.length := …
```

**theorem** `Codex.NamedTape.head_moves` (proof elided · prova elidida)

```lean
theorem head_moves (u v : Bool) (w : List Letter) :
    let r := …
```

**theorem** `Codex.NamedTape.name_bound` (proof elided · prova elidida)

```lean
private theorem name_bound (a b : Fin n) (rs : List (Row n)) (r : Row n) (h : r∈rs) :
    r.name.val ≤ (original (formula a b rs)).length := …
```

**theorem** `Codex.NamedTape.evaluations` (proof elided · prova elidida)

```lean
private theorem evaluations (a b : Fin n) (rs : List (Row n)) (u v : Bool) (x : Fin n → Bool)
    (xa : x a=u) (xb : x b=v) :
    passes (formula a b rs) x=true ↔ ∀ r ∈ rs, forced u v r=true → x r.name=r.sign := …
```

**theorem** `Codex.NamedTape.branch_exact` (proof elided · prova elidida)

```lean
theorem branch_exact (a b : Fin n) (ha : a.val=0) (hb : 0<b.val) (rs : List (Row n))
    (fresh : ∀ r ∈ rs, r.name ≠ a ∧ r.name ≠ b) (u v : Bool) :
    (reader u v (original (formula a b rs))).value=true ↔
      ∃ x : Fin n → Bool, x a=u ∧ x b=v ∧ passes (formula a b rs) x=true := …
```

**def** `Codex.NamedTape.predict`

> Two clauses encode the prediction z = seed XOR flip. For seed=false
> the first clause is active and for seed=true the second clause is active.

```lean
def predict (right : Bool) (z : Fin n) (flip : Bool) : List (Row n) :=
  [⟨right,true,z,flip⟩,⟨right,false,z,!flip⟩]
```

**theorem** `Codex.NamedTape.prediction_semantics` (proof elided · prova elidida)

```lean
theorem prediction_semantics (a b z : Fin n) (side flip : Bool) (x : Fin n → Bool) :
    passes (formula a b (predict side z flip)) x = true ↔
      x z = Bool.xor (if side then x b else x a) flip := …
```

**theorem** `Codex.NamedTape.common_name_parity` (proof elided · prova elidida)

```lean
theorem common_name_parity (a b z : Fin n) (l r : Bool) (x : Fin n → Bool)
    (h : passes (formula a b (predict false z l ++ predict true z r)) x = true) :
    Bool.xor (x a) (x b) = Bool.xor l r := …
```

**def** `Codex.NamedTape.sample`

```lean
private def sample (change : Bool) : List (Row 4) :=
  predict false 2 false ++ predict false 3 true ++
  predict true 3 (!change) ++ predict true 2 false
```

**theorem** `Codex.NamedTape.two_names_control` (proof elided · prova elidida)

```lean
theorem two_names_control :
    let p := …
```


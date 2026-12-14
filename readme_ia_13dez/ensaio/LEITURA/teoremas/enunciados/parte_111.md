<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 111 of 138 · parte 111 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_110.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_112.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.FitaDeUmaCabeca` · v412 · 34 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FitaDeUmaCabeca.lean)

**abbrev** `PsiNetworks.Tape.Pair`

```lean
abbrev Pair := Bool × Bool
```

**abbrev** `PsiNetworks.Tape.Quad`

```lean
abbrev Quad := Pair × Pair
```

**abbrev** `PsiNetworks.Tape.Mask`

```lean
abbrev Mask := Quad × Quad
```

**def** `PsiNetworks.Tape.pack`

```lean
def pack (f : Table) : Mask :=
  (((f false false false, f false false true), (f false true false, f false true true)),
   ((f true false false, f true false true), (f true true false, f true true true)))
```

**def** `PsiNetworks.Tape.pick`

```lean
def pick {A : Type} (p : A × A) (b : Bool) : A := if b then p.2 else p.1
```

**def** `PsiNetworks.Tape.unpack`

```lean
def unpack (s : Mask) (a b z : Bool) : Bool := pick (pick (pick s a) b) z
```

**theorem** `PsiNetworks.Tape.unpack_pack` (proof elided · prova elidida)

```lean
@[simp] theorem unpack_pack (f : Table) : unpack (pack f) = f := …
```

**inductive** `PsiNetworks.Tape.Letter`

```lean
inductive Letter where
  | first (lit : Lit)
  | second (lit : Lit)
  | join (serial : Bool)
  deriving DecidableEq, Fintype
```

**inductive** `PsiNetworks.Tape.Cell`

```lean
inductive Cell where
  | input (s : Letter)
  | gap
  | mark (v : Mask)
  deriving DecidableEq, Fintype
```

**inductive** `PsiNetworks.Tape.Mode`

```lean
inductive Mode where
  | scan (last : Mask)
  | nextLit (p : Lit)
  | saveAtom (v : Mask)
  | seekRight (serial : Bool)
  | seekLeft (serial : Bool) (right : Mask)
  | done (word verb : Bool)
  | invalid
  deriving DecidableEq, Fintype
```

**structure** `PsiNetworks.Tape.Config`

> One tape. The first list is the cells strictly to the left, in reverse order.
>     The second starts under the head. Its end is the physical end marker.

```lean
structure Config where
  mode : Mode
  before : List Cell
  afterHead : List Cell
```

**def** `PsiNetworks.Tape.left`

```lean
def left (q : Mode) : List Cell → List Cell → Config
  | h::t, s => ⟨q,t,h::s⟩
  | [], s => ⟨.invalid,[],s⟩
```

**def** `PsiNetworks.Tape.step`

> A transition reads the current cell, writes one finite symbol, moves at most
>     one place, and changes finite control. No address arithmetic or head jumps.

```lean
def step : Config → Config
  | ⟨.scan v, p, []⟩ => ⟨.done (result (unpack v) true) (result (unpack v) false),p,[]⟩
  | ⟨.scan v, p, .gap::s⟩ => ⟨.scan v,.gap::p,s⟩
  | ⟨.scan _, p, .input (.first a)::s⟩ => ⟨.nextLit a,.gap::p,s⟩
  | ⟨.nextLit a, p, .input (.second b)::s⟩ => left (.saveAtom (pack (atom a b))) p (.gap::s)
  | ⟨.saveAtom v, p, .gap::s⟩ => ⟨.scan v,.mark v::p,s⟩
  | ⟨.scan _, p, .input (.join k)::s⟩ => left (.seekRight k) p (.gap::s)
  | ⟨.seekRight k, p, .gap::s⟩ => left (.seekRight k) p (.gap::s)
  | ⟨.seekRight k, p, .mark r::s⟩ => left (.seekLeft k r) p (.gap::s)
  | ⟨.seekLeft k r, p, .gap::s⟩ => left (.seekLeft k r) p (.gap::s)
  | ⟨.seekLeft k r, p, .mark l::s⟩ =>
    let v := pack (combine k (unpack l) (unpack r))
    ⟨.scan v,.mark v::p,s⟩
  | ⟨.done w v,p,s⟩ => ⟨.done w v,p,s⟩
  | ⟨_,p,s⟩ => ⟨.invalid,p,s⟩
```

**def** `PsiNetworks.Tape.run`

```lean
def run : Nat → Config → Config
  | 0,c => c
  | n+1,c => run n (step c)
```

**theorem** `PsiNetworks.Tape.run_add` (proof elided · prova elidida)

```lean
theorem run_add (m n : Nat) (c : Config) : run (m+n) c = run n (run m c) := …
```

**def** `PsiNetworks.Tape.gaps`

```lean
def gaps : Nat → List Cell → List Cell
  | 0,p => p
  | n+1,p => .gap :: gaps n p
```

**theorem** `PsiNetworks.Tape.gaps_push` (proof elided · prova elidida)

```lean
theorem gaps_push (n : Nat) (p : List Cell) : gaps n (.gap::p) = .gap::gaps n p := …
```

**theorem** `PsiNetworks.Tape.gaps_add` (proof elided · prova elidida)

```lean
theorem gaps_add (m n : Nat) (p : List Cell) : gaps m (gaps n p) = gaps (m+n) p := …
```

**theorem** `PsiNetworks.Tape.forward` (proof elided · prova elidida)

```lean
theorem forward (n : Nat) (v : Mask) (p s : List Cell) :
    run n ⟨.scan v,p,gaps n s⟩ = ⟨.scan v,gaps n p,s⟩ := …
```

**theorem** `PsiNetworks.Tape.back_right` (proof elided · prova elidida)

```lean
theorem back_right (n : Nat) (k : Bool) (p s : List Cell) :
    run n (left (.seekRight k) (gaps n p) s) = left (.seekRight k) p (gaps n s) := …
```

**theorem** `PsiNetworks.Tape.back_left` (proof elided · prova elidida)

```lean
theorem back_left (n : Nat) (k : Bool) (r : Mask) (p s : List Cell) :
    run n (left (.seekLeft k r) (gaps n p) s) = left (.seekLeft k r) p (gaps n s) := …
```

**def** `PsiNetworks.Tape.leafCode`

```lean
def leafCode (a b : Lit) : List Cell := [.input (.first a), .input (.second b)]
```

**def** `PsiNetworks.Tape.joinCode`

```lean
def joinCode (serial : Bool) : Cell := .input (.join serial)
```

**def** `PsiNetworks.Tape.code`

```lean
def code : Net → List Cell
  | .clause a b => leafCode a b
  | .series l r => code l ++ code r ++ [joinCode true]
  | .parallel l r => code l ++ code r ++ [joinCode false]
```

**def** `PsiNetworks.Tape.holes`

> Number of erasures to the right of the stored value for a completed expression.

```lean
def holes : Net → Nat
  | .clause _ _ => 1
  | .series l r | .parallel l r => holes l + holes r + 2
```

**theorem** `PsiNetworks.Tape.size_code` (proof elided · prova elidida)

```lean
theorem size_code (e : Net) : (code e).length = holes e + 1 := …
```

**def** `PsiNetworks.Tape.joinTime`

```lean
def joinTime (l r : Nat) := 1+r+1+l+1+(l+r+2)
```

**theorem** `PsiNetworks.Tape.do_join` (proof elided · prova elidida)

```lean
theorem do_join (k : Bool) (lm rm old : Mask) (l r : Nat) (p s : List Cell) :
    run (joinTime l r) ⟨.scan old, gaps r (.mark rm :: gaps l (.mark lm :: p)), joinCode k :: s⟩ =
        let j := …
```

**def** `PsiNetworks.Tape.cost`

```lean
def cost : Net → Nat
  | .clause _ _ => 4
  | .series l r | .parallel l r => cost l + cost r + joinTime (holes l) (holes r)
```

**theorem** `PsiNetworks.Tape.eval_tape` (proof elided · prova elidida)

```lean
theorem eval_tape (e : Net) (old : Mask) (p s : List Cell) :
    run (cost e) ⟨.scan old,p,code e ++ s⟩ =
        ⟨.scan (pack (summary e)),gaps (holes e) (.mark (pack (summary e))::p),s⟩ := …
```

**theorem** `PsiNetworks.Tape.square_bound` (proof elided · prova elidida)

```lean
theorem square_bound (e : Net) : cost e ≤ (code e).length ^ 2 := …
```

**def** `PsiNetworks.Tape.initial`

```lean
def initial (e : Net) : Config := ⟨.scan (pack (fun _ _ _ => false)),[],code e⟩
```

**theorem** `PsiNetworks.Tape.one_head_fixed_polynomial` (proof elided · prova elidida)

```lean
theorem one_head_fixed_polynomial (e : Net) :
    cost e + 1 ≤ (code e).length ^ 2 + 1 ∧
    (run (cost e + 1) (initial e)).mode =
      .done (result (summary e) true) (result (summary e) false) := …
```

**theorem** `PsiNetworks.Tape.junction_control` (proof elided · prova elidida)

> The very same leaves agree or conflict depending on which terminals are shared.

```lean
theorem junction_control :
    let x : Net := …
```

### `TGLExt.FitaDoResiduo` · v412 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FitaDoResiduo.lean)

**inductive** `Codex.ResidualTape.Mode`

```lean
inductive Mode where
  | scan (ticks hit : Bool)
  | erase
  | halt
  deriving DecidableEq
```

**structure** `Codex.ResidualTape.Cfg`

> In scan mode the output head is on the first blank after the written text.
> In erase mode it is on the last letter (or the left endmarker when empty).
> The reversed field describes the physical tape; reversal is never a machine instruction.

```lean
structure Cfg where
  mode : Mode
  input : List Letter
  output : List Letter
```

**def** `Codex.ResidualTape.reading`

```lean
def reading (hit : Bool) (r o : List Letter) := Cfg.mk (.scan false hit) r o
```

**def** `Codex.ResidualTape.step`

```lean
def step (b : Bool) : Cfg → Cfg
  | c@⟨.halt, _, _⟩ => c
  | ⟨.scan _ _, [], o⟩ => ⟨.halt, [], o⟩
  | ⟨.scan _ h, .tick :: r, o⟩ => ⟨.scan true h, r, .tick :: o⟩
  | ⟨.scan true h, .sign s :: r, o⟩ => reading h r (.sign s :: o)
  | ⟨.scan false h, .sign s :: r, o⟩ => reading (h || (s == b)) r o
  | ⟨.scan _ true, .delimiter :: r, o⟩ => ⟨.erase, r, o⟩
  | ⟨.scan _ false, .delimiter :: r, o⟩ => reading false r (.delimiter :: o)
  | ⟨.erase, r, []⟩ => reading false r []
  | ⟨.erase, r, .delimiter :: o⟩ => reading false r (.delimiter :: o)
  | ⟨.erase, r, .tick :: o⟩ => ⟨.erase, r, o⟩
  | ⟨.erase, r, .sign _ :: o⟩ => ⟨.erase, r, o⟩
```

**def** `Codex.ResidualTape.run`

```lean
def run (b : Bool) : Nat → Cfg → Cfg
  | 0,c => c
  | k+1,c => run b k (step b c)
```

**theorem** `Codex.ResidualTape.run_add` (proof elided · prova elidida)

```lean
theorem run_add (b : Bool) (m k : Nat) (c : Cfg) : run b (m+k) c = run b k (run b m c) := …
```

**def** `Codex.ResidualTape.displacements`

> Physical displacements per transition, summing both heads. On a hit delimiter
> the input moves right and the output moves left. Every erase transition moves only the output head.

```lean
def displacements : Cfg → Nat
  | ⟨.halt,_,_⟩ | ⟨.scan _ _,[],_⟩ => 0
  | ⟨.erase,_,_⟩ | ⟨.scan false _,.sign _ :: _,_⟩ => 1
  | ⟨.scan _ _,_ :: _,_⟩ => 2
```

**def** `Codex.ResidualTape.travel`

```lean
def travel (b : Bool) : Nat → Cfg → Nat
  | 0,_ => 0
  | k+1,c => displacements c + travel b k (step b c)
```

**theorem** `Codex.ResidualTape.travel_le` (proof elided · prova elidida)

```lean
theorem travel_le (b : Bool) (k : Nat) (c : Cfg) : travel b k c ≤ 2*k := …
```

**theorem** `Codex.ResidualTape.walk_ticks` (proof elided · prova elidida)

```lean
private theorem walk_ticks (b h : Bool) (k : Nat) (seen : Bool) (r o : List Letter) :
    run b k ⟨.scan seen h, List.replicate k .tick ++ r, o⟩ =
      ⟨.scan (seen || decide (0 < k)) h, r, List.replicate k .tick ++ o⟩ := …
```

**theorem** `Codex.ResidualTape.one_token` (proof elided · prova elidida)

```lean
private theorem one_token (b h s : Bool) (k : Nat) (r o : List Letter) :
    run b (k+1) (reading h (List.replicate k .tick ++ .sign s :: r) o) =
    reading (h || (decide (k = 0) && (s == b))) r
      (if k = 0 then o else .sign s :: (List.replicate k .tick ++ o)) := …
```

**def** `Codex.ResidualTape.body`

```lean
private def body (c : Clausula (n+1)) := c.flatMap spell
```

**def** `Codex.ResidualTape.mark`

```lean
private def mark (b : Bool) (l : Literal (n+1)) := l.var == 0 && l.pos == b
```

**def** `Codex.ResidualTape.kept`

```lean
private def kept (c : Clausula (n+1)) := c.filter (fun l => l.var != 0)
```

**theorem** `Codex.ResidualTape.read_lit` (proof elided · prova elidida)

```lean
private theorem read_lit (b h : Bool) (l : Literal (n+1)) (r o : List Letter) :
    run b (spell l).length (reading h (spell l ++ r) o) =
    reading (h || mark b l) r (if l.var = 0 then o else (spell l).reverse ++ o) := …
```

**theorem** `Codex.ResidualTape.read_body` (proof elided · prova elidida)

```lean
private theorem read_body (b h : Bool) (c : Clausula (n+1)) (r o : List Letter) :
    run b (body c).length (reading h (body c ++ r) o) =
    reading (h || c.any (mark b)) r ((body (kept c)).reverse ++ o) := …
```

**theorem** `Codex.ResidualTape.no_delimiter` (proof elided · prova elidida)

```lean
private theorem no_delimiter (c : Clausula (n+1)) : .delimiter ∉ body c := …
```

**def** `Codex.ResidualTape.fenced`

```lean
private def fenced (o : List Letter) : Prop := o = [] ∨ ∃ t, o = .delimiter :: t
```

**theorem** `Codex.ResidualTape.erase_prefix` (proof elided · prova elidida)

```lean
private theorem erase_prefix (b : Bool) (r o w : List Letter) (hf : fenced o) (hw : .delimiter ∉ w) :
    run b (w.length+1) ⟨.erase, r, w ++ o⟩ = reading false r o := …
```

**theorem** `Codex.ResidualTape.body_kept_le` (proof elided · prova elidida)

```lean
private theorem body_kept_le (c : Clausula (n+1)) : (body (kept c)).length ≤ (body c).length := …
```

**def** `Codex.ResidualTape.chunk`

```lean
private def chunk (b : Bool) (c : Clausula (n+1)) :=
  (restrictClause 0 b c).elim [] spellClause
```

**theorem** `Codex.ResidualTape.chunk_fenced` (proof elided · prova elidida)

```lean
private theorem chunk_fenced (b : Bool) (c : Clausula (n+1)) (o : List Letter) (hf : fenced o) :
    fenced ((chunk b c).reverse ++ o) := …
```

**theorem** `Codex.ResidualTape.clause_trace` (proof elided · prova elidida)

```lean
private theorem clause_trace (b : Bool) (c : Clausula (n+1)) (r o : List Letter) (hf : fenced o) :
    ∃ k ≤ 2 * (spellClause c).length,
      run b k (reading false (spellClause c ++ r) o) = reading false r ((chunk b c).reverse ++ o) := …
```

**theorem** `Codex.ResidualTape.original_cons` (proof elided · prova elidida)

```lean
private theorem original_cons (b : Bool) (c : Clausula (n+1)) (p : CNF (n+1)) :
    original (restrictVar 0 b (c::p)) = chunk b c ++ original (restrictVar 0 b p) := …
```

**theorem** `Codex.ResidualTape.sweep` (proof elided · prova elidida)

```lean
private theorem sweep (b : Bool) (p : CNF (n+1)) (r o : List Letter) (hf : fenced o) :
    ∃ k ≤ 2 * (original p).length, run b k (reading false (original p ++ r) o) =
      reading false r ((original (restrictVar 0 b p)).reverse ++ o) := …
```

**theorem** `Codex.ResidualTape.restrict_on_tape` (proof elided · prova elidida)

> For every flat input on at least one named variable, the halted output tape
> spells the conditioned formula verbatim, including all surviving delimiters.

```lean
theorem restrict_on_tape (b : Bool) (p : CNF (n+1)) :
    ∃ T ≤ 2*(original p).length+1,
      travel b T (reading false (original p) []) ≤ 4*(original p).length+2 ∧
      run b T (reading false (original p) []) =
        ⟨.halt, [], (original (restrictVar 0 b p)).reverse⟩ := …
```

### `TGLExt.FitaHornEsparsa` · v412 · 26 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FitaHornEsparsa.lean)

**inductive** `Codex.SparseHornTape.Sym`

```lean
inductive Sym where | tick | need | setBit | deny deriving DecidableEq
```

**inductive** `Codex.SparseHornTape.Mode`

```lean
inductive Mode where | scan | home | back | halt (answer : Bool) deriving DecidableEq
```

**structure** `Codex.SparseHornTape.Cfg`

> The two half tapes are the input zipper. 'pos' denotes the physical position of the
> work head. The finite set is the tape support: the control can only read or set its current cell.

```lean
structure Cfg where
  mode : Mode
  fire : Bool
  changed : Bool
  bad : Bool
  left : List Sym
  right : List Sym
  pos : Nat
  tape : Finset Nat
```

**def** `Codex.SparseHornTape.step`

```lean
def step (a : Cfg) : Cfg := …
```

**def** `Codex.SparseHornTape.run`

```lean
def run : Nat → Cfg → Cfg
  | 0,c => c
  | k+1,c => run k (step c)
```

**theorem** `Codex.SparseHornTape.run_add` (proof elided · prova elidida)

```lean
theorem run_add (m k : Nat) (c : Cfg) : run (m+k) c = run k (run m c) := …
```

**def** `Codex.SparseHornTape.readCfg`

```lean
def readCfg (l r : List Sym) (s : Finset Nat) (a h b : Bool) :=
  Cfg.mk .scan a h b l r 0 s
```

**theorem** `Codex.SparseHornTape.home_trace` (proof elided · prova elidida)

```lean
private theorem home_trace (i : Nat) (l r : List Sym) (s : Finset Nat) (a h b : Bool) :
    run (i+1) ⟨.home,a,h,b,l,r,i,s⟩ = readCfg l r s a h b := …
```

**theorem** `Codex.SparseHornTape.ticks` (proof elided · prova elidida)

```lean
private theorem ticks (i j : Nat) (l r : List Sym) (s : Finset Nat) (a h b : Bool) :
    run i ⟨.scan,a,h,b,l,List.replicate i .tick ++ r,j,s⟩ =
    ⟨.scan,a,h,b,List.replicate i .tick ++ l,r,j+i,s⟩ := …
```

**def** `Codex.SparseHornTape.written`

```lean
def written (s : Mem n) : Finset Nat := s.image Fin.val
```

**theorem** `Codex.SparseHornTape.written_read` (proof elided · prova elidida)

```lean
@[simp] theorem written_read (s : Mem n) (i : Fin n) : i.val ∈ written s ↔ i ∈ s := …
```

**theorem** `Codex.SparseHornTape.written_insert` (proof elided · prova elidida)

```lean
@[simp] theorem written_insert (s : Mem n) (i : Fin n) :
    written (insert i s) = insert i.val (written s) := …
```

**def** `Codex.SparseHornTape.arg`

```lean
def arg (i : Fin n) (op : Sym) := List.replicate i.val .tick ++ [op]
```

**def** `Codex.SparseHornTape.args`

```lean
def args (is : List (Fin n)) := is.flatMap (fun i => arg i .need)
```

**def** `Codex.SparseHornTape.line`

```lean
def line (r : Rule n) := args r.body ++ r.head.elim [.deny] (fun i => arg i .setBit)
```

**def** `Codex.SparseHornTape.program`

```lean
def program (p : List (Rule n)) := p.flatMap line
```

**theorem** `Codex.SparseHornTape.arg_need` (proof elided · prova elidida)

```lean
private theorem arg_need (i : Fin n) (l r : List Sym) (s : Mem n) (a h b : Bool) :
    run (2*(arg i .need).length) (readCfg l (arg i .need ++ r) (written s) a h b) =
    readCfg ((arg i .need).reverse++l) r (written s) (a && decide (i ∈ s)) h b := …
```

**theorem** `Codex.SparseHornTape.arg_set` (proof elided · prova elidida)

```lean
private theorem arg_set (i : Fin n) (l r : List Sym) (s : Mem n) (a h b : Bool) :
    run (2*(arg i .setBit).length) (readCfg l (arg i .setBit ++ r) (written s) a h b) =
    readCfg ((arg i .setBit).reverse++l) r (written (if a then insert i s else s)) true
      (h || (a && !decide (i ∈ s))) b := …
```

**theorem** `Codex.SparseHornTape.args_trace` (proof elided · prova elidida)

```lean
private theorem args_trace (is : List (Fin n)) (l r : List Sym) (s : Mem n) (a h b : Bool) :
    run (2*(args is).length) (readCfg l (args is++r) (written s) a h b) =
    readCfg ((args is).reverse++l) r (written s) (a && is.all (fun i => decide (i ∈ s))) h b := …
```

**def** `Codex.SparseHornTape.changeBit`

```lean
def changeBit (r : Rule n) (s : Mem n) := active s r && r.head.elim false (fun i => !decide (i ∈ s))
```

**def** `Codex.SparseHornTape.failure`

```lean
def failure (r : Rule n) (s : Mem n) := active s r && r.head.isNone
```

**def** `Codex.SparseHornTape.costLine`

```lean
def costLine (r : Rule n) := 2*(args r.body).length+r.head.elim 1 (fun i => 2*(arg i .setBit).length)
```

**theorem** `Codex.SparseHornTape.line_trace` (proof elided · prova elidida)

```lean
theorem line_trace (r : Rule n) (l tail : List Sym) (s : Mem n) (h b : Bool) :
    run (costLine r) (readCfg l (line r++tail) (written s) true h b) =
      readCfg ((line r).reverse++l) tail (written (stepRule s r)) true
        (h || changeBit r s) (b || failure r s) := …
```

**def** `Codex.SparseHornTape.traceResult`

```lean
def traceResult : List (Rule n) → Mem n → Bool → Bool → Mem n × Bool × Bool
  | [],s,h,b => (s,h,b)
  | r::p,s,h,b => traceResult p (stepRule s r) (h || changeBit r s) (b || failure r s)
```

**def** `Codex.SparseHornTape.costPass`

```lean
def costPass (p : List (Rule n)) := (p.map costLine).sum
```

**theorem** `Codex.SparseHornTape.pass_trace` (proof elided · prova elidida)

```lean
theorem pass_trace (p : List (Rule n)) (l tail : List Sym) (s : Mem n) (h b : Bool) :
    let z := …
```

### `TGLExt.FitaPlanaAnterior` · v412 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FitaPlanaAnterior.lean)

**def** `Codex.FlatTapeBridge.symbol`

```lean
def symbol : Letter → IALD.VerbTape.Symbol
  | .tick => .mark
  | .sign b => if b then .positive else .negative
  | .delimiter => .close
```

**def** `Codex.FlatTapeBridge.letter`

```lean
def letter : IALD.VerbTape.Symbol → Letter
  | .mark => .tick
  | .positive => .sign true
  | .negative => .sign false
  | .close => .delimiter
```

**theorem** `Codex.FlatTapeBridge.same_alphabet` (proof elided · prova elidida)

```lean
theorem same_alphabet : Function.LeftInverse letter symbol ∧ Function.RightInverse letter symbol := …
```

**theorem** `Codex.FlatTapeBridge.same_tape` (proof elided · prova elidida)

```lean
theorem same_tape (p : CNF n) : (original p).map symbol = IALD.VerbTape.tape p := …
```

**theorem** `Codex.FlatTapeBridge.word_on_previous_letters` (proof elided · prova elidida)

> The same length L that charges the flat tape of `VerboNaFita` for the Verb also charges
>     the Word for every supplied legal choice, with no change in addresses or padding.

```lean
theorem word_on_previous_letters (p : CNF n) :
    let L := …
```

### `TGLExt.FockCharacters` · v412 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FockCharacters.lean)

> Approximate every character of the real line by unit vector coefficients
> of the physical boost on the one-particle sector of the actual Fock space.

**theorem** `Vinculo.FockCharacters.fibre_unit` (proof elided · prova elidida)

```lean
private theorem fibre_unit : ∃ v : AuditF13v31.TransverseFiber, ‖v‖ = 1 := …
```

**def** `Vinculo.FockCharacters.packet`

```lean
private def packet (a h : ℝ) (v : AuditF13v31.TransverseFiber) : RH :=
  (((Real.sqrt h)⁻¹ : ℝ) : ℂ) • intervalVector a (a+h) v
```

**theorem** `Vinculo.FockCharacters.raw_coefficient` (proof elided · prova elidida)

```lean
private theorem raw_coefficient (a h b : ℝ) (hh : 0 < h)
    (v : AuditF13v31.TransverseFiber) (hv : ‖v‖ = 1) :
    inner ℂ (intervalVector a (a+h) v) (characterMultiplier b (intervalVector a (a+h) v)) =
      ∫ y in a..a+h, characterPhase b y := …
```

**theorem** `Vinculo.FockCharacters.packet_coefficient` (proof elided · prova elidida)

```lean
private theorem packet_coefficient (a h b : ℝ) (hh : 0 < h)
    (v : AuditF13v31.TransverseFiber) (hv : ‖v‖ = 1) :
    inner ℂ (packet a h v) (characterMultiplier b (packet a h v)) =
      h⁻¹ • ∫ y in a..a+h, characterPhase b y := …
```

**theorem** `Vinculo.FockCharacters.packet_norm` (proof elided · prova elidida)

```lean
private theorem packet_norm (a h : ℝ) (hh : 0 < h)
    (v : AuditF13v31.TransverseFiber) (hv : ‖v‖ = 1) : ‖packet a h v‖ = 1 := …
```

**theorem** `Vinculo.FockCharacters.mean_tendsto` (proof elided · prova elidida)

```lean
private theorem mean_tendsto (a b : ℝ) :
    Tendsto (fun h : ℝ => h⁻¹ • ∫ y in a..a+h, characterPhase b y)
      (𝓝[≠] 0) (𝓝 (characterPhase b a)) := …
```

**theorem** `Vinculo.FockCharacters.fock_character_approximation` (proof elided · prova elidida)

```lean
theorem fock_character_approximation (s : ℝ) :
    ∃ ξ : ℕ → F, (∀ n, ‖ξ n‖ = 1) ∧ ∀ x : ℝ,
      Tendsto (fun n => inner ℂ (ξ n) (boostCLM fockFlow x (ξ n)))
        atTop (𝓝 (characterPhase s x)) := …
```

### `TGLExt.FronteiraDeTresLiterais` · v412 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/FronteiraDeTresLiterais.lean)

> A projected binary CNF is closed under coordinatewise majority, even
> with hidden auxiliary variables. A single elimination from width three
> already gives a relation outside this exact symbolic cache.

**def** `Codex.BinaryLimit.majority`

```lean
def majority (a b c : Bool) : Bool := (a && b) || (a && c) || (b && c)
```

**def** `Codex.BinaryLimit.merge`

```lean
def merge {ι : Type} (x y z : ι → Bool) (i : ι) := majority (x i) (y i) (z i)
```

**theorem** `Codex.BinaryLimit.literal_merge` (proof elided · prova elidida)

```lean
private theorem literal_merge (l : Literal n) (x y z : Fin n → Bool) :
    l.vale (merge x y z) = majority (l.vale x) (l.vale y) (l.vale z) := …
```

**theorem** `Codex.BinaryLimit.pair_merge` (proof elided · prova elidida)

```lean
private theorem pair_merge (a b c d e f : Bool)
    (h₁ : (a || d) = true) (h₂ : (b || e) = true) (h₃ : (c || f) = true) :
    (majority a b c || majority d e f) = true := …
```

**theorem** `Codex.BinaryLimit.clause_closed` (proof elided · prova elidida)

```lean
private theorem clause_closed (c : Clausula n) (width : c.length ≤ 2)
    (x y z : Fin n → Bool) (hx : satisfeita c x = true) (hy : satisfeita c y = true)
    (hz : satisfeita c z = true) : satisfeita c (merge x y z) = true := …
```

**theorem** `Codex.BinaryLimit.binary_majority` (proof elided · prova elidida)

```lean
theorem binary_majority (p : CNF n) (width : ∀ c ∈ p, c.length ≤ 2)
    (x y z : Fin n → Bool) (hx : passes p x = true) (hy : passes p y = true)
    (hz : passes p z = true) : passes p (merge x y z) = true := …
```

**def** `Codex.BinaryLimit.projected`

```lean
def projected {m : Nat} (p : CNF n) (display : Fin m → Fin n) (x : Fin m → Bool) :=
  ∃ y, passes p y = true ∧ ∀ i, y (display i) = x i
```

**theorem** `Codex.BinaryLimit.projected_majority` (proof elided · prova elidida)

```lean
theorem projected_majority {m : Nat} (p : CNF n) (w : ∀ c ∈ p, c.length ≤ 2)
    (display : Fin m → Fin n) (x y z : Fin m → Bool) :
    projected p display x → projected p display y → projected p display z →
      projected p display (merge x y z) := …
```

**def** `Codex.BinaryLimit.four`

```lean
def four (x : Fin 4 → Bool) := x 0 || x 1 || x 2 || x 3
```

**def** `Codex.BinaryLimit.exampleFormula`

```lean
def exampleFormula : CNF 5 :=
  [[⟨0,true⟩,⟨1,true⟩,⟨2,true⟩],[⟨0,false⟩,⟨3,true⟩,⟨4,true⟩]]
```

**theorem** `Codex.BinaryLimit.free_pivot` (proof elided · prova elidida)

```lean
theorem free_pivot (x : Fin 4 → Bool) :
    (∃ b, passes exampleFormula (Fin.cases b x) = true) ↔ four x = true := …
```

**theorem** `Codex.BinaryLimit.no_binary_replacement` (proof elided · prova elidida)

> No binary CNF with any number of existentially hidden variables has this projection.

```lean
theorem no_binary_replacement (p : CNF n) (w : ∀ c ∈ p, c.length ≤ 2) (display : Fin 4 → Fin n) :
    ¬ (∀ x, projected p display x ↔ four x = true) := …
```

### `TGLExt.GuardaDoPerfil` · v412 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GuardaDoPerfil.lean)

> A guard that can be run over the input, visiting only the unary addresses
> present there. Unvisited cells retain the blank profile and pass the test.

**def** `Codex.ProfileGuard.guardOp`

```lean
def guardOp : Op Bool :=
  ⟨fun zero _ _ cell q => (cell, q && (zero || allowed cell)), id⟩
```

**def** `Codex.ProfileGuard.eligible`

```lean
def eligible {n : Nat} (t : Bank) (l : Literal n) :=
  (l.var.val == 0) || allowed (t l.var.val)
```

**def** `Codex.ProfileGuard.visited`

```lean
def visited {n : Nat} (p : CNF n) (j : Nat) : Prop :=
  ∃ c ∈ p, ∃ l ∈ c, l.var.val = j
```

**theorem** `Codex.ProfileGuard.unvisited_blank` (proof elided · prova elidida)

```lean
theorem unvisited_blank {n : Nat} (p : CNF n) (j : Nat)
    (missing : ¬ visited p j) : profile p j = blank := …
```

**theorem** `Codex.ProfileGuard.onLiteral` (proof elided · prova elidida)

```lean
private theorem onLiteral {n : Nat} (l : Literal n) (u : Bool) (s : St Bool) :
    applyLit guardOp l u s = ⟨s.bank,s.control && eligible s.bank l,false,0⟩ := …
```

**theorem** `Codex.ProfileGuard.onList` (proof elided · prova elidida)

```lean
private theorem onList {n : Nat} (ls : Clausula n) (s : St Bool) :
    (lits guardOp ls s).bank = s.bank ∧
    (lits guardOp ls s).control = (s.control && ls.all (eligible s.bank)) := …
```

**theorem** `Codex.ProfileGuard.onClauses` (proof elided · prova elidida)

```lean
private theorem onClauses {n : Nat} (p : CNF n) (s : St Bool) :
    (clauses guardOp p s).control =
      (s.control && p.all (fun c => c.all (eligible s.bank))) := …
```

**theorem** `Codex.ProfileGuard.letters_guard` (proof elided · prova elidida)

```lean
theorem letters_guard {n : Nat} (p : CNF n) (t : Bank) :
    (scan guardOp (original p) (start t true)).control =
      p.all (fun c => c.all (eligible t)) := …
```

**theorem** `Codex.ProfileGuard.guard_exact` (proof elided · prova elidida)

```lean
theorem guard_exact {n : Nat} (p : CNF (n+1)) :
    (scan guardOp (original p) (start (profile p) true)).control = true ↔ covered p := …
```

### `TGLExt.GuardasNaFita` · v412 · 41 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/GuardasNaFita.lean)

**inductive** `IALD.GuardasNaFita.Rank`

```lean
inductive Rank where | zero | one | many
```

**def** `IALD.GuardasNaFita.rank`

```lean
def rank : Nat → Rank
  | 0 => .zero | 1 => .one | _+2 => .many
```

**def** `IALD.GuardasNaFita.inc`

```lean
def inc : Rank → Rank | .zero => .one | _ => .many
```

**theorem** `IALD.GuardasNaFita.inc_rank` (proof elided · prova elidida)

```lean
theorem inc_rank (n : Nat) : inc (rank n) = rank (n+1) := …
```

**inductive** `IALD.GuardasNaFita.Phase`

```lean
inductive Phase where
  | empty | firstZero (p : Bool) | firstOne (q : Bool)
  | both (p q : Bool) | other
```

**def** `IALD.GuardasNaFita.addLit`

```lean
def addLit : Phase → Rank → Bool → Phase
  | .empty,.zero,b => .firstZero b
  | .empty,.one,b => .firstOne b
  | .firstZero p,.one,q => .both p q
  | .firstOne q,.zero,p => .both p q
  | _,_,_ => .other
```

**structure** `IALD.GuardasNaFita.Marks`

```lean
structure Marks where
  ff : Bool
  ft : Bool
  tf : Bool
  tt : Bool
```

**def** `IALD.GuardasNaFita.blank`

```lean
def blank : Marks := ⟨false,false,false,false⟩
```

**def** `IALD.GuardasNaFita.seen`

```lean
def seen (m : Marks) : Bool → Bool → Bool
  | false,false => m.ff | false,true => m.ft | true,false => m.tf | true,true => m.tt
```

**def** `IALD.GuardasNaFita.flag`

```lean
def flag (m : Marks) : Option (Bool × Bool) → Marks
  | some (false,false) => {m with ff:=true}
  | some (false,true) => {m with ft:=true}
  | some (true,false) => {m with tf:=true}
  | some (true,true) => {m with tt:=true}
  | none => m
```

**def** `IALD.GuardasNaFita.extract`

```lean
def extract : Phase → Option (Bool × Bool) | .both a b => some (a,b) | _ => none
```

**structure** `IALD.GuardasNaFita.Registers`

```lean
structure Registers where
  phase : Phase
  count : Rank
  marks : Marks
```

**def** `IALD.GuardasNaFita.init`

```lean
def init (m : Marks) : Registers := ⟨.empty,.zero,m⟩
```

**def** `IALD.GuardasNaFita.next`

```lean
def next (s : Registers) : Letter → Registers
  | .tick => {s with count := inc s.count}
  | .sign b => ⟨addLit s.phase s.count b,.zero,s.marks⟩
  | .delimiter => init (flag s.marks (if s.count = .zero then extract s.phase else none))
```

**theorem** `IALD.GuardasNaFita.finite_control` (proof elided · prova elidida)

```lean
theorem finite_control : Fintype.card Registers = 480 := …
```

**def** `IALD.GuardasNaFita.finish`

```lean
def finish (m : Marks) := m.ff && m.ft && m.tf && m.tt
```

**inductive** `IALD.GuardasNaFita.Machine`

```lean
inductive Machine where | walk (s : Registers) (unread : List Letter) | halt (detected : Bool)
```

**def** `IALD.GuardasNaFita.step`

```lean
def step : Machine → Machine
  | .walk s (c::cs) => .walk (next s c) cs
  | .walk s [] => .halt (finish s.marks)
  | .halt b => .halt b
```

**theorem** `IALD.GuardasNaFita.exact_steps` (proof elided · prova elidida)

```lean
theorem exact_steps (w : List Letter) (s : Registers) :
    step^[w.length+1] (.walk s w) = .halt (finish (w.foldl next s).marks) := …
```

**def** `IALD.GuardasNaFita.addName`

```lean
def addName {n} (s : Phase) (l : Literal n) := addLit s (rank l.var.val) l.pos
```

**theorem** `IALD.GuardasNaFita.unary` (proof elided · prova elidida)

```lean
theorem unary (i : Nat) (p : Phase) (m : Marks) :
    (List.replicate i Letter.tick).foldl next ⟨p,.zero,m⟩ = ⟨p,rank i,m⟩ := …
```

**theorem** `IALD.GuardasNaFita.literal_read` (proof elided · prova elidida)

```lean
theorem literal_read {n} (l : Literal n) (p : Phase) (m : Marks) :
    (spell l).foldl next ⟨p,.zero,m⟩ = ⟨addName p l,.zero,m⟩ := …
```

**theorem** `IALD.GuardasNaFita.read_literals` (proof elided · prova elidida)

```lean
theorem read_literals {n} (c : Clausula n) (p : Phase) (m : Marks) :
    (c.flatMap spell).foldl next ⟨p,.zero,m⟩ = ⟨c.foldl addName p,.zero,m⟩ := …
```

**def** `IALD.GuardasNaFita.signature`

```lean
def signature {n} : Clausula n → Option (Bool × Bool)
  | [l,r] =>
    match rank l.var.val,rank r.var.val with
    | .zero,.one => some (l.pos,r.pos)
    | .one,.zero => some (r.pos,l.pos)
    | _,_ => none
  | _ => none
```

**theorem** `IALD.GuardasNaFita.other_absorbs` (proof elided · prova elidida)

```lean
theorem other_absorbs {n} (cs : Clausula n) : cs.foldl addName .other = .other := …
```

**theorem** `IALD.GuardasNaFita.parse_signature` (proof elided · prova elidida)

```lean
theorem parse_signature {n} (c : Clausula n) :
    extract (c.foldl addName .empty) = signature c := …
```

**theorem** `IALD.GuardasNaFita.clause_read` (proof elided · prova elidida)

```lean
theorem clause_read {n} (c : Clausula n) (m : Marks) :
    (spellClause c).foldl next (init m) = init (flag m (signature c)) := …
```

**def** `IALD.GuardasNaFita.collect`

```lean
def collect {n} (p : CNF n) (m : Marks) := p.foldl (fun s c => flag s (signature c)) m
```

**theorem** `IALD.GuardasNaFita.tape_read` (proof elided · prova elidida)

```lean
theorem tape_read {n} (p : CNF n) (m : Marks) :
    (original p).foldl next (init m) = init (collect p m) := …
```

**theorem** `IALD.GuardasNaFita.flag_spec` (proof elided · prova elidida)

```lean
theorem flag_spec (m : Marks) (v : Option (Bool × Bool)) (a b : Bool) :
    seen (flag m v) a b = true ↔ seen m a b = true ∨ v = some (a,b) := …
```

**theorem** `IALD.GuardasNaFita.collect_spec` (proof elided · prova elidida)

```lean
theorem collect_spec {n} (p : CNF n) (m : Marks) (a b : Bool) :
    seen (collect p m) a b = true ↔ seen m a b = true ∨ ∃ c ∈ p, signature c = some (a,b) := …
```

**def** `IALD.GuardasNaFita.detects`

```lean
def detects {n} (p : CNF n) := finish (collect p blank)
```

**theorem** `IALD.GuardasNaFita.detect_exact` (proof elided · prova elidida)

```lean
theorem detect_exact {n} (p : CNF n) :
    detects p = true ↔ ∀ a b, ∃ c ∈ p, signature c = some (a,b) := …
```

**theorem** `IALD.GuardasNaFita.tape_detects` (proof elided · prova elidida)

```lean
theorem tape_detects {n} (p : CNF n) :
    step^[(original p).length+1] (.walk (init blank) (original p)) = .halt (detects p) := …
```

**def** `IALD.GuardasNaFita.atName`

```lean
def atName {n} (x : Fin n → Bool) (k : Nat) : Bool := if h : k < n then x ⟨k,h⟩ else false
```

**theorem** `IALD.GuardasNaFita.at_index` (proof elided · prova elidida)

```lean
theorem at_index {n} (x : Fin n → Bool) (i : Fin n) : atName x i.val = x i := …
```

**theorem** `IALD.GuardasNaFita.coords` (proof elided · prova elidida)

```lean
theorem coords (k : Nat) : (rank k = .zero ↔ k=0) ∧ (rank k = .one ↔ k=1) := …
```

**theorem** `IALD.GuardasNaFita.signature_sat` (proof elided · prova elidida)

```lean
theorem signature_sat {n} (c : Clausula n) (a b : Bool) (x : Fin n → Bool)
    (hs : signature c = some (a,b)) (hx : satisfeita c x = true) :
    atName x 0 = a ∨ atName x 1 = b := …
```

**theorem** `IALD.GuardasNaFita.detection_safe` (proof elided · prova elidida)

```lean
theorem detection_safe {n} (p : CNF n) (h : detects p = true) : ¬ SAT p := …
```

**theorem** `IALD.GuardasNaFita.detects_family` (proof elided · prova elidida)

```lean
theorem detects_family (n : Nat) : detects (IALD.BuscaEmCruzamentos.family n) = true := …
```

**theorem** `IALD.GuardasNaFita.family_steps` (proof elided · prova elidida)

```lean
theorem family_steps (n : Nat) :
    let p := …
```

### `TGLExt.HandshakeDoNome` · v412 · 16 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/HandshakeDoNome.lean)

> A mathematical challenge fixes the two blocks, the new clause, the branch
> and an ordered list of shared variable names. A response carries the values
> in that order and whether its local witness meets its share of the clause.
> These are semantic contracts, not cryptographic security assumptions.

**structure** `Codex.NamedHandshake.Echo`

```lean
structure Echo where
  content : List Bool
  hit : Bool
```

**def** `Codex.NamedHandshake.reply`

```lean
def reply (ids : List (Fin n)) (part : Clausula n) (x : Fin n → Bool) : Echo :=
  ⟨ids.map x,satisfeita part x⟩
```

**def** `Codex.NamedHandshake.certified`

```lean
def certified (p : CNF n) (part : Clausula n) (ms : List (Literal n))
    (ids : List (Fin n)) (e : Echo) : Prop :=
  ∃ x, passes p x = true ∧ Agrees x ms ∧ reply ids part x = e
```

**def** `Codex.NamedHandshake.handshake`

```lean
def handshake (l r : Echo) := (l.content == r.content) && (l.hit || r.hit)
```

**def** `Codex.NamedHandshake.marks`

```lean
def marks (ids : List (Fin n)) (x : Fin n → Bool) : List (Literal n) :=
  ids.map (fun i => ⟨i,x i⟩)
```

**theorem** `Codex.NamedHandshake.equal_content` (proof elided · prova elidida)

```lean
theorem equal_content (ids : List (Fin n)) (x y : Fin n → Bool) :
    ids.map x = ids.map y ↔ ∀ i ∈ ids, x i = y i := …
```

**theorem** `Codex.NamedHandshake.mark_values` (proof elided · prova elidida)

```lean
private theorem mark_values (ids : List (Fin n)) (x y : Fin n → Bool) :
    Agrees y (marks ids x) ↔ ∀ i ∈ ids, x i = y i := …
```

**theorem** `Codex.NamedHandshake.combined` (proof elided · prova elidida)

```lean
private theorem combined (x : Fin n → Bool) (a b : List (Literal n)) :
    Agrees x (a++b) ↔ Agrees x a ∧ Agrees x b := …
```

**def** `Codex.NamedHandshake.covers`

```lean
def covers (p q : CNF n) (ms : List (Literal n)) (ids : List (Fin n)) : Prop :=
  ∀ i, appears p i = true → appears q i = true → i ∈ ids ∨ ∃ l ∈ ms, l.var=i
```

**theorem** `Codex.NamedHandshake.cutting` (proof elided · prova elidida)

```lean
private theorem cutting (p q : CNF n) (ms : List (Literal n)) (ids : List (Fin n))
    (x : Fin n → Bool) (h : covers p q ms ids) : splitAtLabels p q (marks ids x ++ ms) := …
```

**theorem** `Codex.NamedHandshake.split_hit` (proof elided · prova elidida)

```lean
private theorem split_hit (p : CNF n) (c : Clausula n) (x : Fin n → Bool)
    (h : satisfeita c x = true) :
    satisfeita (slice p c true) x = true ∨ satisfeita (slice p c false) x = true := …
```

**theorem** `Codex.NamedHandshake.semantic_handshake` (proof elided · prova elidida)

> Sound and complete for any number of shared names. The two echoes
> must each come from one valid whole local witness on the declared branch.

```lean
theorem semantic_handshake (p q : CNF n) (c : Clausula n) (ms : List (Literal n))
    (ids : List (Fin n)) (cut : covers p q ms ids) :
    Compatible ((p++q)++[c]) ms ↔ ∃ l r,
      certified p (slice p c true) ms ids l ∧ certified q (slice p c false) ms ids r ∧
      handshake l r = true := …
```

**def** `Codex.NamedHandshake.ledger`

```lean
def ledger (ls rs : List Echo) := ls.any (fun l => rs.any (handshake l))
```

**theorem** `Codex.NamedHandshake.supplied_ledgers` (proof elided · prova elidida)

```lean
theorem supplied_ledgers (p q : CNF n) (c : Clausula n) (ms : List (Literal n))
    (ids : List (Fin n)) (cut : covers p q ms ids) (ls rs : List Echo)
    (left : ∀ e, e ∈ ls ↔ certified p (slice p c true) ms ids e)
    (right : ∀ e, e ∈ rs ↔ certified q (slice p c false) ms ids e) :
    ledger ls rs = true ↔ Compatible ((p++q)++[c]) ms := …
```

**theorem** `Codex.NamedHandshake.reuse_same_content` (proof elided · prova elidida)

> Coalesce alternative witnesses for the SAME named word by OR of
> their hits, never by OR of individual variable values across witnesses.

```lean
theorem reuse_same_content (word : List Bool) (a b : Bool) (remote : Echo) :
    handshake ⟨word,a || b⟩ remote =
      (handshake ⟨word,a⟩ remote || handshake ⟨word,b⟩ remote) := …
```

**theorem** `Codex.NamedHandshake.content_example` (proof elided · prova elidida)

```lean
theorem content_example :
    let one : Echo := …
```

### `TGLExt.ImplicacoesCruzadas` · v412 · 31 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ImplicacoesCruzadas.lean)

**abbrev** `Codex.HornCross.Mem`

```lean
abbrev Mem (n : Nat) := Finset (Fin n)
```

**structure** `Codex.HornCross.Rule`

```lean
structure Rule (n : Nat) where
  body : List (Fin n)
  head : Option (Fin n)
```

**def** `Codex.HornCross.active`

```lean
def active (s : Mem n) (r : Rule n) := r.body.all (fun i => decide (i ∈ s))
```

**def** `Codex.HornCross.hit`

```lean
def hit (s : Mem n) (r : Rule n) := r.head.elim false (fun i => decide (i ∈ s))
```

**def** `Codex.HornCross.ok`

```lean
def ok (s : Mem n) (r : Rule n) := !active s r || hit s r
```

**def** `Codex.HornCross.stepRule`

```lean
def stepRule (s : Mem n) (r : Rule n) : Mem n :=
  if active s r then r.head.elim s (fun i => insert i s) else s
```

**def** `Codex.HornCross.sweep`

```lean
def sweep (p : List (Rule n)) (s : Mem n) := p.foldl stepRule s
```

**def** `Codex.HornCross.heads`

```lean
def heads (p : List (Rule n)) := (p.filterMap Rule.head).toFinset
```

**def** `Codex.HornCross.valid`

```lean
def valid (p : List (Rule n)) (s : Mem n) := p.all (ok s)
```

**def** `Codex.HornCross.asClause`

```lean
def asClause (r : Rule n) : Clausula n :=
  (r.body.map (fun i => ⟨i,false⟩)) ++ (r.head.toList.map (fun i => ⟨i,true⟩))
```

**def** `Codex.HornCross.readMem`

```lean
def readMem (s : Mem n) : Fin n → Bool := fun i => decide (i ∈ s)
```

**def** `Codex.HornCross.fromAssignment`

```lean
def fromAssignment (x : Fin n → Bool) : Mem n := Finset.univ.filter fun i => x i
```

**theorem** `Codex.HornCross.read_from` (proof elided · prova elidida)

```lean
@[simp] theorem read_from (x : Fin n → Bool) : readMem (fromAssignment x) = x := …
```

**theorem** `Codex.HornCross.active_iff` (proof elided · prova elidida)

```lean
theorem active_iff (s : Mem n) (r : Rule n) : active s r = true ↔ ∀ i ∈ r.body, i ∈ s := …
```

**theorem** `Codex.HornCross.hit_iff` (proof elided · prova elidida)

```lean
theorem hit_iff (s : Mem n) (r : Rule n) : hit s r = true ↔ ∃ i ∈ r.head, i ∈ s := …
```

**theorem** `Codex.HornCross.clause_eq` (proof elided · prova elidida)

```lean
theorem clause_eq (s : Mem n) (r : Rule n) : satisfeita (asClause r) (readMem s) = ok s r := …
```

**theorem** `Codex.HornCross.valid_eq` (proof elided · prova elidida)

```lean
theorem valid_eq (p : List (Rule n)) (s : Mem n) :
    passes (p.map asClause) (readMem s) = valid p s := …
```

**theorem** `Codex.HornCross.step_extends` (proof elided · prova elidida)

```lean
theorem step_extends (s : Mem n) (r : Rule n) : s ⊆ stepRule s r := …
```

**theorem** `Codex.HornCross.sweep_extends` (proof elided · prova elidida)

```lean
theorem sweep_extends (p : List (Rule n)) (s : Mem n) : s ⊆ sweep p s := …
```

**theorem** `Codex.HornCross.step_le_model` (proof elided · prova elidida)

```lean
theorem step_le_model (s t : Mem n) (r : Rule n) (hs : s ⊆ t) (hr : ok t r = true) :
    stepRule s r ⊆ t := …
```

**theorem** `Codex.HornCross.sweep_le_model` (proof elided · prova elidida)

```lean
theorem sweep_le_model (p : List (Rule n)) (s t : Mem n) (hs : s ⊆ t) (ht : valid p t = true) :
    sweep p s ⊆ t := …
```

**theorem** `Codex.HornCross.step_within` (proof elided · prova elidida)

```lean
theorem step_within (p : List (Rule n)) (r : Rule n) (hr : r ∈ p) (s : Mem n)
    (hs : s ⊆ heads p) : stepRule s r ⊆ heads p := …
```

**theorem** `Codex.HornCross.sweep_within` (proof elided · prova elidida)

```lean
theorem sweep_within (p : List (Rule n)) (s : Mem n) (hs : s ⊆ heads p) : sweep p s ⊆ heads p := …
```

**def** `Codex.HornCross.settle`

```lean
def settle (p : List (Rule n)) : Nat → Mem n → Mem n
  | 0, s => s
  | k+1, s => let u := sweep p s; if u = s then s else settle p k u
```

**theorem** `Codex.HornCross.stable` (proof elided · prova elidida)

```lean
theorem stable (p : List (Rule n)) (k : Nat) (s : Mem n) (hs : s ⊆ heads p)
    (hk : (heads p).card < s.card+k) : sweep p (settle p k s) = settle p k s := …
```

**theorem** `Codex.HornCross.settle_le_model` (proof elided · prova elidida)

```lean
theorem settle_le_model (p : List (Rule n)) (k : Nat) (s t : Mem n) (hs : s ⊆ t) (ht : valid p t = true) :
    settle p k s ⊆ t := …
```

**def** `Codex.HornCross.closure`

```lean
def closure (p : List (Rule n)) := settle p (p.length+1) ∅
```

**theorem** `Codex.HornCross.closure_stable` (proof elided · prova elidida)

```lean
theorem closure_stable (p : List (Rule n)) : sweep p (closure p) = closure p := …
```

**theorem** `Codex.HornCross.each_stable` (proof elided · prova elidida)

```lean
theorem each_stable (p : List (Rule n)) (s : Mem n) (he : sweep p s = s) :
    ∀ r ∈ p, stepRule s r = s := …
```

**theorem** `Codex.HornCross.closed_complete` (proof elided · prova elidida)

> A violated clause at a closed state must have empty head. Its body already fires in every model.

```lean
theorem closed_complete (p : List (Rule n)) (s t : Mem n) (st : s ⊆ t)
    (he : sweep p s = s) (ht : valid p t = true) : valid p s = true := …
```

**theorem** `Codex.HornCross.horn_word` (proof elided · prova elidida)

```lean
theorem horn_word (p : List (Rule n)) :
    valid p (closure p) = palavraDaFormula (p.map asClause) := …
```

### `TGLExt.InformacaoDoResumo` · v412 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/InformacaoDoResumo.lean)

**def** `IALD.InformacaoDoResumo.letters`

> Uma unidade por literal e uma por cláusula. Os índices conservam a largura original.

```lean
def letters {n : ℕ} (f : CNF n) : ℕ := (f.map (fun c => c.length + 1)).sum
```

**def** `IALD.InformacaoDoResumo.clauseSize`

```lean
def clauseSize {n : ℕ} (c : Option (Clausula n)) : ℕ := c.elim 0 (fun d => d.length + 1)
```

**theorem** `IALD.InformacaoDoResumo.restrict_size` (proof elided · prova elidida)

```lean
theorem restrict_size {n : ℕ} (b : Bool) (c : Clausula (n+1)) :
    clauseSize (restrictClause b c) ≤ c.length + 1 := …
```

**theorem** `IALD.InformacaoDoResumo.stream_letters` (proof elided · prova elidida)

```lean
theorem stream_letters {n : ℕ} (b : Bool) (f : CNF (n+1)) (s : Summary n) :
    letters (branch b (f.foldl update s)) ≤ letters (branch b s) + letters f := …
```

**theorem** `IALD.InformacaoDoResumo.prefix_size` (proof elided · prova elidida)

```lean
theorem prefix_size {n : ℕ} (f : CNF (n+1)) :
    letters (summarize f).1 + letters (summarize f).2 ≤ 2 * letters f := …
```

**def** `IALD.InformacaoDoResumo.isolate`

> Continuação que exige uma atribuição específica, com uma cláusula unitária por variável.

```lean
def isolate {n : ℕ} (x : Fin n → Bool) : CNF n :=
  List.ofFn (fun i : Fin n => [⟨i,x i⟩])
```

**theorem** `IALD.InformacaoDoResumo.isolate_spec` (proof elided · prova elidida)

```lean
theorem isolate_spec {n : ℕ} (x z : Fin n → Bool) :
    passes (isolate x) z = true ↔ z = x := …
```

**theorem** `IALD.InformacaoDoResumo.append_isolate` (proof elided · prova elidida)

```lean
theorem append_isolate {n : ℕ} (f : CNF n) (x : Fin n → Bool) :
    SAT (f ++ isolate x) ↔ passes f x = true := …
```

**theorem** `IALD.InformacaoDoResumo.all_continuations_iff` (proof elided · prova elidida)

> Dois prefixos suportam exatamente os mesmos futuros sse têm a mesma função verdade.

```lean
theorem all_continuations_iff {n : ℕ} (f g : CNF n) :
    (∀ future, SAT (f ++ future) ↔ SAT (g ++ future)) ↔
    (∀ x, passes f x = passes g x) := …
```

**theorem** `IALD.InformacaoDoResumo.same_state_preserves_assignments` (proof elided · prova elidida)

> Critério necessário para qualquer codificação e qualquer preço de acesso à sua memória.

```lean
theorem same_state_preserves_assignments {n : ℕ} {S : Type*}
    (initial : S) (step : S → Clausula n → S) (read : S → Bool)
    (ok : ∀ f : CNF n, read (f.foldl step initial) = true ↔ SAT f)
    {f g : CNF n} (collision : f.foldl step initial = g.foldl step initial) :
    ∀ x, passes f x = passes g x := …
```

### `TGLExt.LeitorDaFamilia` · v412 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeitorDaFamilia.lean)

> A single read head, fixed finite control, and no supplied assignment.
>     Address 0 is read on both polarities. The first occurrence of address 1
>     fixes its common value; larger addresses are always true.

**inductive** `Codex.FamilyHead.Addr`

```lean
inductive Addr where | zero | one | large
```

**def** `Codex.FamilyHead.bump`

```lean
def bump : Addr → Addr | .zero => .one | _ => .large
```

**def** `Codex.FamilyHead.classOf`

```lean
def classOf : Nat → Addr | 0 => .zero | 1 => .one | _+2 => .large
```

**def** `Codex.FamilyHead.assign`

```lean
def assign (b v : Bool) (i : Nat) := match classOf i with
  | .zero => b | .one => v | .large => true
```

**def** `Codex.FamilyHead.valAt`

```lean
def valAt (b v : Bool) (a : Addr) := match a with
  | .zero => b | .one => v | .large => true
```

**structure** `Codex.FamilyHead.Core`

```lean
structure Core where
  addr : Addr
  passed : Bool × Bool
  clause : Bool × Bool
```

**def** `Codex.FamilyHead.fixedStep`

```lean
def fixedStep (v : Bool) (s : Core) : Letter → Core
  | .tick => {s with addr := bump s.addr}
  | .sign p => ⟨.zero,s.passed,
      (s.clause.1 || (valAt false v s.addr == p),s.clause.2 || (valAt true v s.addr == p))⟩
  | .delimiter => ⟨.zero,(s.passed.1 && s.clause.1,s.passed.2 && s.clause.2),(false,false)⟩
```

**structure** `Codex.FamilyHead.Reg`

```lean
structure Reg where
  core : Core
  pin : Option Bool
```

**def** `Codex.FamilyHead.remember`

```lean
def remember (old : Option Bool) (a : Addr) (l : Letter) : Option Bool :=
  match old,a,l with
  | none,.one,.sign p => some p
  | _,_,_ => old
```

**def** `Codex.FamilyHead.readLetter`

```lean
def readLetter (s : Reg) (l : Letter) : Reg :=
  let v := remember s.pin s.core.addr l
  ⟨fixedStep (v.getD true) s.core l,v⟩
```

**def** `Codex.FamilyHead.start`

```lean
def start : Reg := ⟨⟨.zero,(true,true),(false,false)⟩,none⟩
```

**def** `Codex.FamilyHead.scanned`

```lean
def scanned (w : List Letter) := w.foldl readLetter start
```

**def** `Codex.FamilyHead.answer`

```lean
def answer (w : List Letter) := (scanned w).core.passed
```

**def** `Codex.FamilyHead.Compatible`

```lean
private def Compatible (v : Bool) : Option Bool → Prop
  | none => True | some a => v = a
```

**theorem** `Codex.FamilyHead.step_compatible` (proof elided · prova elidida)

```lean
private theorem step_compatible (v : Bool) (s : Reg) (a : Letter)
    (h : Compatible v (readLetter s a).pin) :
    Compatible v s.pin ∧ (readLetter s a).core = fixedStep v s.core a := …
```

**theorem** `Codex.FamilyHead.stream_compatible` (proof elided · prova elidida)

```lean
private theorem stream_compatible (v : Bool) (w : List Letter) (s : Reg)
    (h : Compatible v (w.foldl readLetter s).pin) :
    Compatible v s.pin ∧ (w.foldl readLetter s).core = w.foldl (fixedStep v) s.core := …
```

**theorem** `Codex.FamilyHead.ticks` (proof elided · prova elidida)

```lean
private theorem ticks (v : Bool) (k : Nat) (f c : Bool × Bool) :
    (List.replicate k Letter.tick).foldl (fixedStep v) ⟨.zero,f,c⟩ = ⟨classOf k,f,c⟩ := …
```

**theorem** `Codex.FamilyHead.literals` (proof elided · prova elidida)

```lean
private theorem literals {n : Nat} (v : Bool) (cs : Clausula n) (f c : Bool × Bool) :
    (cs.flatMap spell).foldl (fixedStep v) ⟨.zero,f,c⟩ =
    ⟨.zero,f,(c.1 || satisfeita cs (fun i => assign false v i.val),
             c.2 || satisfeita cs (fun i => assign true v i.val))⟩ := …
```

**theorem** `Codex.FamilyHead.formula` (proof elided · prova elidida)

```lean
private theorem formula {n : Nat} (v : Bool) (p : CNF n) (f : Bool × Bool) :
    (original p).foldl (fixedStep v) ⟨.zero,f,(false,false)⟩ =
    ⟨.zero,(f.1 && passes p (fun i => assign false v i.val),
            f.2 && passes p (fun i => assign true v i.val)),(false,false)⟩ := …
```

**theorem** `Codex.FamilyHead.answer_spec` (proof elided · prova elidida)

> Both bits share the same assignment to every address other than zero.

```lean
theorem answer_spec {n : Nat} (p : CNF n) :
    let v := …
```

**theorem** `Codex.FamilyHead.scan_accepts` (proof elided · prova elidida)

```lean
theorem scan_accepts {n : Nat} (p : CNF n) (hit : (answer (original p)).1 || (answer (original p)).2) :
    palavraDaFormula p = true := …
```

**inductive** `Codex.FamilyHead.Machine`

```lean
inductive Machine where
  | walk (state : Reg) (unread : List Letter)
  | halt (bits : Bool × Bool)
```

**def** `Codex.FamilyHead.step`

```lean
def step : Machine → Machine
  | .walk s (a::w) => .walk (readLetter s a) w
  | .walk s [] => .halt s.core.passed
  | .halt b => .halt b
```

**def** `Codex.FamilyHead.move`

```lean
def move : Machine → Nat
  | .walk _ (_::_) => 1
  | _ => 0
```

**def** `Codex.FamilyHead.travel`

```lean
def travel : Nat → Machine → Nat
  | 0,_ => 0
  | k+1,s => move s + travel k (step s)
```

**theorem** `Codex.FamilyHead.exactly_one_pass` (proof elided · prova elidida)

```lean
theorem exactly_one_pass (w : List Letter) (s : Reg) :
    step^[w.length+1] (.walk s w) = .halt (w.foldl readLetter s).core.passed ∧
    travel (w.length+1) (.walk s w) = w.length := …
```

**theorem** `Codex.FamilyHead.latch_kept` (proof elided · prova elidida)

```lean
private theorem latch_kept (w : List Letter) (s : Reg) (v : Bool) (h : s.pin = some v) :
    (w.foldl readLetter s).pin = some v := …
```

**theorem** `Codex.FamilyHead.coupled_header` (proof elided · prova elidida)

```lean
private theorem coupled_header (m : Nat) :
    ∃ tail, original (coupled (m+2)) = Letter.sign false :: .tick :: .sign false :: tail := …
```

**theorem** `Codex.FamilyHead.coupled_pin` (proof elided · prova elidida)

```lean
private theorem coupled_pin (m : Nat) : (scanned (original (coupled (m+2)))).pin = some false := …
```

**theorem** `Codex.FamilyHead.coupled_large` (proof elided · prova elidida)

```lean
private theorem coupled_large {m : Nat} (b : Bool) :
    passes (coupled (m+2)) (fun i => assign b false i.val) = true := …
```

**theorem** `Codex.FamilyHead.coupled_outputs` (proof elided · prova elidida)

> A single pass on the `coupled` family of `LeituraIntegrada`. For a lone pair only the
> false branch can satisfy; with two or more pairs both branches have a witness.

```lean
theorem coupled_outputs (m : Nat) :
    answer (original (coupled (m+1))) = (true,decide (0 < m)) := …
```

**theorem** `Codex.FamilyHead.coupled_linear` (proof elided · prova elidida)

```lean
theorem coupled_linear (m : Nat) :
    let p := …
```

**theorem** `Codex.FamilyHead.next_clause` (proof elided · prova elidida)

> At a clause boundary the control state continues in place.

```lean
theorem next_clause {n : Nat} (p : CNF n) (c : Clausula n) :
    scanned (original (p ++ [c])) = (spellClause c).foldl readLetter (scanned (original p)) := …
```

**theorem** `Codex.FamilyHead.survivor_transition` (proof elided · prova elidida)

> When the new clause first fixes the shared value at address 1, the previous
> two acceptance bits still describe the prefix at that new value.

```lean
theorem survivor_transition {n : Nat} (p : CNF n) (c : Clausula n) :
    let v := …
```

**def** `Codex.FamilyHead.lane`

```lean
def lane (bs : Bool × Bool) (b : Bool) := if b then bs.2 else bs.1
```

**def** `Codex.FamilyHead.HasBranch`

```lean
def HasBranch {n : Nat} (p : CNF n) (b : Bool) : Prop :=
  ∃ x : Fin n → Bool, (∀ i, i.val = 0 → x i = b) ∧ passes p x = true
```

**theorem** `Codex.FamilyHead.branch_witness` (proof elided · prova elidida)

```lean
theorem branch_witness {n : Nat} (p : CNF n) (b : Bool)
    (hit : lane (answer (original p)) b = true) : HasBranch p b := …
```

**theorem** `Codex.FamilyHead.coupled_exact_lanes` (proof elided · prova elidida)

> On this family the scan recovers the exact feasibility of each branch,
> including exclusion of the positive branch for the single pair.

```lean
theorem coupled_exact_lanes (m : Nat) (b : Bool) :
    lane (answer (original (coupled (m+1)))) b = true ↔ HasBranch (coupled (m+1)) b := …
```

### `TGLExt.LeitorDaFormula` · v412 · 25 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeitorDaFormula.lean)

**def** `IALD.LeitorDaFormula.passes`

```lean
def passes {n : ℕ} (f : CNF n) (x : Fin n → Bool) : Bool :=
  f.all (fun c => satisfeita c x)
```

**theorem** `IALD.LeitorDaFormula.sat_iff` (proof elided · prova elidida)

```lean
theorem sat_iff {n : ℕ} (f : CNF n) : SAT f ↔ ∃ x, passes f x = true := …
```

**def** `IALD.LeitorDaFormula.addLiteral`

```lean
def addLiteral {n : ℕ} (b : Bool) (l : Literal (n+1))
    (tail : Option (Clausula n)) : Option (Clausula n) :=
  Fin.cases (if b == l.pos then none else tail)
    (fun i => tail.map (fun c => ⟨i,l.pos⟩ :: c)) l.var
```

**def** `IALD.LeitorDaFormula.restrictClause`

```lean
def restrictClause {n : ℕ} (b : Bool) (c : Clausula (n+1)) : Option (Clausula n) :=
  c.foldr (addLiteral b) (some [])
```

**def** `IALD.LeitorDaFormula.readClause`

```lean
def readClause {n : ℕ} (o : Option (Clausula n)) (x : Fin n → Bool) : Bool :=
  o.elim true (fun c => satisfeita c x)
```

**theorem** `IALD.LeitorDaFormula.read_addLiteral` (proof elided · prova elidida)

```lean
theorem read_addLiteral {n : ℕ} (b : Bool) (l : Literal (n+1))
    (s : Option (Clausula n)) (x : Fin n → Bool) :
    readClause (addLiteral b l s) x =
      (l.vale (Fin.cases b x) || readClause s x) := …
```

**theorem** `IALD.LeitorDaFormula.restrictClause_spec` (proof elided · prova elidida)

```lean
theorem restrictClause_spec {n : ℕ} (b : Bool) (c : Clausula (n+1)) (x : Fin n → Bool) :
    readClause (restrictClause b c) x = satisfeita c (Fin.cases b x) := …
```

**abbrev** `IALD.LeitorDaFormula.Summary`

```lean
abbrev Summary (n : ℕ) := CNF n × CNF n
```

**def** `IALD.LeitorDaFormula.extendBranch`

```lean
def extendBranch {n : ℕ} (b : Bool) (s : CNF n) (c : Clausula (n+1)) : CNF n :=
  match restrictClause b c with
  | none => s
  | some d => d :: s
```

**def** `IALD.LeitorDaFormula.update`

```lean
def update {n : ℕ} (s : Summary n) (c : Clausula (n+1)) : Summary n :=
  (extendBranch false s.1 c, extendBranch true s.2 c)
```

**def** `IALD.LeitorDaFormula.summarize`

```lean
def summarize {n : ℕ} (f : CNF (n+1)) : Summary n := f.foldl update ([], [])
```

**theorem** `IALD.LeitorDaFormula.extend_spec` (proof elided · prova elidida)

```lean
theorem extend_spec {n : ℕ} (b : Bool) (s : CNF n) (c : Clausula (n+1))
    (x : Fin n → Bool) : passes (extendBranch b s c) x =
      (satisfeita c (Fin.cases b x) && passes s x) := …
```

**def** `IALD.LeitorDaFormula.branch`

```lean
def branch {n : ℕ} (b : Bool) (s : Summary n) : CNF n := if b then s.2 else s.1
```

**theorem** `IALD.LeitorDaFormula.stream_spec` (proof elided · prova elidida)

```lean
theorem stream_spec {n : ℕ} (b : Bool) (f : CNF (n+1)) (s : Summary n)
    (x : Fin n → Bool) : passes (branch b (f.foldl update s)) x =
      (passes f (Fin.cases b x) && passes (branch b s) x) := …
```

**theorem** `IALD.LeitorDaFormula.summarize_spec` (proof elided · prova elidida)

```lean
theorem summarize_spec {n : ℕ} (b : Bool) (f : CNF (n+1)) (x : Fin n → Bool) :
    passes (branch b (summarize f)) x = passes f (Fin.cases b x) := …
```

**def** `IALD.LeitorDaFormula.bitSign`

```lean
def bitSign (b : Bool) : SignType := if b then 1 else -1
```

**theorem** `IALD.LeitorDaFormula.leitura_psibit` (proof elided · prova elidida)

> Para cada contexto comum dos dois ramos, os sinais lidos são os de uma amplitude real
>     do PsiBit canônico e a decodificação recupera a amplitude da mesma órbita.

```lean
theorem leitura_psibit {n : ℕ} (f : CNF (n+1)) (x : Fin n → Bool) :
    ∃ θ : ℝ, (codeAmp θ).word = bitSign (passes (summarize f).1 x) ∧
      (codeAmp θ).verb = bitSign (passes (summarize f).2 x) ∧
      (codeAmp θ).word = bitSign (passes f (Fin.cases false x)) ∧
      (codeAmp θ).verb = bitSign (passes f (Fin.cases true x)) ∧
      decodeAmp (codeAmp θ) = v θ := …
```

**def** `IALD.LeitorDaFormula.merge`

> Disjunção dos dois ramos, mantendo a mesma atribuição nas demais variáveis.

```lean
def merge {n : ℕ} (s : Summary n) : CNF n :=
  s.1.flatMap (fun c => s.2.map (fun d => c ++ d))
```

**theorem** `IALD.LeitorDaFormula.merge_spec` (proof elided · prova elidida)

```lean
theorem merge_spec {n : ℕ} (s : Summary n) (x : Fin n → Bool) :
    passes (merge s) x = (passes s.1 x || passes s.2 x) := …
```

**theorem** `IALD.LeitorDaFormula.merge_size` (proof elided · prova elidida)

```lean
theorem merge_size {n : ℕ} (s : Summary n) :
    (merge s).length = s.1.length * s.2.length := …
```

**def** `IALD.LeitorDaFormula.eliminate`

```lean
def eliminate {n : ℕ} (f : CNF (n+1)) : CNF n := merge (summarize f)
```

**theorem** `IALD.LeitorDaFormula.branch_count` (proof elided · prova elidida)

> Em uma etapa, cada cláusula acrescenta no máximo uma cláusula a cada ramo.

```lean
theorem branch_count {n : ℕ} (b : Bool) (f : CNF (n+1)) (s : Summary n) :
    (branch b (f.foldl update s)).length ≤ (branch b s).length + f.length := …
```

**theorem** `IALD.LeitorDaFormula.eliminate_spec` (proof elided · prova elidida)

```lean
theorem eliminate_spec {n : ℕ} (f : CNF (n+1)) : SAT (eliminate f) ↔ SAT f := …
```

**def** `IALD.LeitorDaFormula.solve`

> Decisor sobre listas finitas, sem pesos, somas reais ou oráculo.

```lean
def solve : (n : ℕ) → CNF n → Bool
  | 0, f => passes f Fin.elim0
  | n+1, f => solve n (eliminate f)
```

**theorem** `IALD.LeitorDaFormula.solve_spec` (proof elided · prova elidida)

```lean
theorem solve_spec (n : ℕ) (f : CNF n) : solve n f = true ↔ SAT f := …
```

### `TGLExt.LeitorDeReuso` · v412 · 45 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeitorDeReuso.lean)

> A cache of obligations on each spoke, conditional on the one shared guard.
> Two fixed hypotheses use separate initially blank work tapes and the same
> rewound input. The final two bits always describe checked witnesses.

**def** `Codex.ReuseReader.prepare`

> Visit cell 1, pre-set the guard value, then home on the blank tape.

```lean
def prepare (h : Bool) : Bank × Nat :=
  (Function.update emptyBank 1 ⟨false,false,h,!h⟩,1+(home 1).2)
```

**def** `Codex.ReuseReader.record`

```lean
def record (cell : Cell) (v : Bool) : Cell := {cell with seenPos:=cell.seenPos || v}
```

**theorem** `Codex.ReuseReader.record_twice` (proof elided · prova elidida)

```lean
theorem record_twice (cell : Cell) (v : Bool) : record (record cell v) v = record cell v := …
```

**def** `Codex.ReuseReader.collect`

> A failed guard and a positive spoke record a positive requirement.
> An already present requirement is a cache hit, proved by record_twice.

```lean
def collect (h : Bool) : Op (Option Bool) :=
  ⟨fun _ pos _ cell st => match st with
    | none => (cell,some pos)
    | some guard => (record cell ((guard != h) && pos),none),
   fun _ => none⟩
```

**def** `Codex.ReuseReader.filled`

```lean
def filled (h : Bool) (w : List Letter) := scan (collect h) w (start (prepare h).1 none)
```

**def** `Codex.ReuseReader.again`

```lean
def again (h : Bool) (w : List Letter) : St Bits :=
  ⟨(filled h w).bank,beginBits,true,(home (filled h w).head).1⟩
```

**def** `Codex.ReuseReader.hypothesis`

```lean
def hypothesis (h : Bool) (w : List Letter) :=
  (scan evalOp (returned w).1 (again h w)).control.passed
```

**def** `Codex.ReuseReader.read`

```lean
def read (w : List Letter) : Bool × Bool :=
  let a := hypothesis false w
  let b := hypothesis true (returned w).1
  (a.1 || b.1,a.2 || b.2)
```

**def** `Codex.ReuseReader.hypCost`

```lean
def hypCost (h : Bool) (w : List Letter) :=
  (prepare h).2 + travel (collect h) w (start (prepare h).1 none) +
    (home (filled h w).head).2 + (returned w).2 + travel evalOp (returned w).1 (again h w)
```

**def** `Codex.ReuseReader.movements`

```lean
def movements (w : List Letter) := hypCost false w + (returned w).2 + hypCost true (returned w).1
```

**theorem** `Codex.ReuseReader.one_cost` (proof elided · prova elidida)

```lean
private theorem one_cost (h : Bool) (w : List Letter) : hypCost h w ≤ 7*w.length+2 := …
```

**theorem** `Codex.ReuseReader.linear_travel` (proof elided · prova elidida)

```lean
theorem linear_travel (w : List Letter) : movements w ≤ 15*w.length+4 := …
```

**theorem** `Codex.ReuseReader.literalState` (proof elided · prova elidida)

```lean
private theorem literalState {n : Nat} (l : Literal n) (u : Bool) (st : St Bits) :
    applyLit evalOp l u st =
    ⟨st.bank,readSign (l.var.val == 0) l.pos (st.bank l.var.val) st.control,false,0⟩ := …
```

**theorem** `Codex.ReuseReader.literalList` (proof elided · prova elidida)

```lean
private theorem literalList {n : Nat} (ls : Clausula n) (st : St Bits) :
    (lits evalOp ls st).bank = st.bank ∧
    (lits evalOp ls st).control = ⟨st.control.passed,
      (st.control.clause.1 || satisfeita ls (bankValue st.bank false),
       st.control.clause.2 || satisfeita ls (bankValue st.bank true))⟩ := …
```

**theorem** `Codex.ReuseReader.evalClauses` (proof elided · prova elidida)

```lean
private theorem evalClauses {n : Nat} (p : CNF n) (st : St Bits)
    (fresh : st.control.clause = (false,false)) :
    (clauses evalOp p st).control.passed =
      (st.control.passed.1 && passes p (bankValue st.bank false),
       st.control.passed.2 && passes p (bankValue st.bank true)) := …
```

**def** `Codex.ReuseReader.selected`

```lean
def selected {n : Nat} (p : CNF n) (h b : Bool) : Fin n → Bool :=
  bankValue (filled h (original p)).bank b
```

**theorem** `Codex.ReuseReader.hyp_witness` (proof elided · prova elidida)

```lean
theorem hyp_witness {n : Nat} (p : CNF n) (h b : Bool) :
    lane (hypothesis h (original p)) b = passes p (selected p h b) := …
```

**theorem** `Codex.ReuseReader.reuse_witnesses` (proof elided · prova elidida)

```lean
theorem reuse_witnesses {n : Nat} (p : CNF n) (b : Bool) :
    lane (read (original p)) b =
      (passes p (selected p false b) || passes p (selected p true b)) := …
```

**theorem** `Codex.ReuseReader.positive_sound` (proof elided · prova elidida)

```lean
theorem positive_sound {n : Nat} (p : CNF (n+1)) (b : Bool)
    (hit : lane (read (original p)) b = true) : present p b := …
```

**abbrev** `Codex.ReuseReader.Edge`

```lean
abbrev Edge (n : Nat) := Bool × Literal (n+2)
```

**def** `Codex.ReuseReader.guardLit`

```lean
def guardLit {n : Nat} (g : Bool) : Literal (n+2) := ⟨1,g⟩
```

**def** `Codex.ReuseReader.edgeClause`

```lean
def edgeClause {n : Nat} (e : Edge n) : Clausula (n+2) := [guardLit e.1,e.2]
```

**def** `Codex.ReuseReader.star`

```lean
def star {n : Nat} (es : List (Edge n)) := es.map edgeClause
```

**def** `Codex.ReuseReader.requires`

```lean
def requires {n : Nat} (e : Edge n) (h : Bool) (j : Nat) :=
    (e.1 != h) && e.2.pos && (e.2.var.val == j)
```

**def** `Codex.ReuseReader.votes`

```lean
def votes {n : Nat} (es : List (Edge n)) (h : Bool) (j : Nat) :=
  es.any (fun e => requires e h j)
```

**theorem** `Codex.ReuseReader.edge_step` (proof elided · prova elidida)

```lean
private theorem edge_step {n : Nat} (e : Edge n) (h : Bool) (st : St (Option Bool))
    (hs : st.control = none) (j : Nat) :
    (finish (collect h) (lits (collect h) (edgeClause e) st)).bank j =
      record (st.bank j) (requires e h j) := …
```

**theorem** `Codex.ReuseReader.cache_accumulates` (proof elided · prova elidida)

```lean
private theorem cache_accumulates {n : Nat} (es : List (Edge n)) (h : Bool)
    (st : St (Option Bool)) (hs : st.control=none) (j : Nat) :
    (clauses (collect h) (star es) st).bank j = record (st.bank j) (votes es h j) := …
```

**theorem** `Codex.ReuseReader.built_cache` (proof elided · prova elidida)

```lean
theorem built_cache {n : Nat} (es : List (Edge n)) (h : Bool) (j : Nat) :
    (filled h (original (star es))).bank j = record ((prepare h).1 j) (votes es h j) := …
```

**theorem** `Codex.ReuseReader.selected_on_star` (proof elided · prova elidida)

```lean
theorem selected_on_star {n : Nat} (es : List (Edge n)) (h b : Bool) (i : Fin (n+2)) :
    selected (star es) h b i =
      (if i.val = 0 then b else if i.val = 1 then h else votes es h i.val) := …
```

**theorem** `Codex.ReuseReader.required_literal` (proof elided · prova elidida)

```lean
private theorem required_literal {n : Nat} {es : List (Edge n)} (x : Fin (n+2) → Bool)
    (ok : passes (star es) x = true) {e : Edge n} (mem : e ∈ es)
    (active : e.1 ≠ x 1) : x e.2.var = e.2.pos := …
```

**theorem** `Codex.ReuseReader.star_witness` (proof elided · prova elidida)

```lean
private theorem star_witness {n : Nat} (es : List (Edge n)) (b : Bool)
    (x : Fin (n+2) → Bool) (pivot : x 0 = b) (ok : passes (star es) x = true) :
    passes (star es) (selected (star es) (x 1) b) = true := …
```

**theorem** `Codex.ReuseReader.exact_stars` (proof elided · prova elidida)

```lean
theorem exact_stars {n : Nat} (es : List (Edge n)) (b : Bool) :
    lane (read (original (star es))) b = true ↔ present (star es) b := …
```

**def** `Codex.ReuseReader.delayedEdges`

```lean
def delayedEdges : Nat → List (Edge 2)
  | 0 => [(false,⟨3,true⟩),(false,⟨3,false⟩)]
  | k+1 => (true,⟨2,true⟩)::delayedEdges k
```

**theorem** `Codex.ReuseReader.delayed_is_star` (proof elided · prova elidida)

```lean
theorem delayed_is_star (k : Nat) : delayed k = star (delayedEdges k) := …
```

**theorem** `Codex.ReuseReader.delayed_result` (proof elided · prova elidida)

```lean
theorem delayed_result (k : Nat) :
    read (original (delayed k)) = (true,true) ∧
    movements (original (delayed k)) ≤ 15*(6*k+14)+4 := …
```

**theorem** `Codex.ReuseReader.duplicate_cache` (proof elided · prova elidida)

```lean
theorem duplicate_cache {n : Nat} (e : Edge n) (es : List (Edge n)) (h : Bool) :
    (filled h (original (star (e::e::es)))).bank =
    (filled h (original (star (e::es)))).bank := …
```

**theorem** `Codex.ReuseReader.star_word` (proof elided · prova elidida)

```lean
theorem star_word {n : Nat} (es : List (Edge n)) :
    let p := …
```

**def** `Codex.ReuseReader.ticksIn`

```lean
def ticksIn : List Letter → Nat
  | [] => 0
  | .tick::w => ticksIn w + 1
  | .sign _::w => ticksIn w
  | .delimiter::w => ticksIn w
```

**theorem** `Codex.ReuseReader.travel_balance` (proof elided · prova elidida)

```lean
theorem travel_balance {Q : Type} (o : Op Q) (w : List Letter) (st : St Q) :
    travel o w st + (scan o w st).head = w.length + 2*ticksIn w + st.head := …
```

**theorem** `Codex.ReuseReader.ends_home` (proof elided · prova elidida)

```lean
private theorem ends_home {Q : Type} (o : Op Q) (u : List Letter) (s : Bool) (st : St Q) :
    (scan o (u++[.sign s,.delimiter]) st).head = 0 := …
```

**theorem** `Codex.ReuseReader.precise_hyp` (proof elided · prova elidida)

```lean
private theorem precise_hyp (h : Bool) (u : List Letter) (s : Bool) :
    let w := …
```

**theorem** `Codex.ReuseReader.ending` (proof elided · prova elidida)

```lean
private theorem ending (k : Nat) : ∃ u : List Letter, original (delayed k) = u++[.sign false,.delimiter] := …
```

**theorem** `Codex.ReuseReader.ticks_append` (proof elided · prova elidida)

```lean
private theorem ticks_append (u v : List Letter) : ticksIn (u++v) = ticksIn u+ticksIn v := …
```

**theorem** `Codex.ReuseReader.delayed_ticks` (proof elided · prova elidida)

```lean
private theorem delayed_ticks (k : Nat) : ticksIn (original (delayed k)) = 3*k+8 := …
```

**theorem** `Codex.ReuseReader.exact_delayed_moves` (proof elided · prova elidida)

```lean
theorem exact_delayed_moves (k : Nat) : movements (original (delayed k)) = 66*k+166 := …
```

### `TGLExt.LeitorGlobal` · v412 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/LeitorGlobal.lean)

> A fixed sequence of shared pivots is applied to every clause. The evaluator
> does not build a table of models. The independent cost certificate below charges
> the actual head moves of every Horn run, starting on its compiled program.

**theorem** `Codex.SharedReader.psibit_with_continuation` (proof elided · prova elidida)

> Each polarity reads the prefix and the continuation with the SAME pivot value
> and external assignment. The angle certifies the signs after both bits are read.

```lean
theorem psibit_with_continuation (i : Fin n) (p s : CNF n) (x : Fin n → Bool) :
    ∃ θ : ℝ,
      (codeAmp θ).word = bitSign (passes (restrictVar i false p ++ restrictVar i false s) x) ∧
      (codeAmp θ).verb = bitSign (passes (restrictVar i true p ++ restrictVar i true s) x) ∧
      (codeAmp θ).word = bitSign (passes (p++s) (Function.update x i false)) ∧
      (codeAmp θ).verb = bitSign (passes (p++s) (Function.update x i true)) ∧
      decodeAmp (codeAmp θ) = v θ := …
```

**def** `Codex.SharedReader.both`

```lean
def both (left right : Option Bool) : Option Bool :=
  match left,right with
  | some a,some b => some (a || b)
  | _,_ => none
```

**def** `Codex.SharedReader.readPlan`

```lean
def readPlan : List (Fin n) → CNF n → Option Bool
  | [],p => (parseProgram p).map checkProgram
  | i :: is,p => both (readPlan is (restrictVar i false p)) (readPlan is (restrictVar i true p))
```

**def** `Codex.SharedReader.ready`

```lean
def ready : List (Fin n) → CNF n → Prop
  | [],p => ∃ q, parseProgram p = some q
  | i :: is,p => ready is (restrictVar i false p) ∧ ready is (restrictVar i true p)
```

**theorem** `Codex.SharedReader.reader_spec` (proof elided · prova elidida)

```lean
theorem reader_spec (is : List (Fin n)) (p : CNF n) :
    (ready is p → readPlan is p = some (palavraDaFormula p)) ∧
    (¬ ready is p → readPlan is p = none) := …
```

**inductive** `Codex.SharedReader.Trace`

> Every leaf starts on the compiled unary Horn tape. The final field is the sum
> of physical movements of both heads, across *all* leaves visited by the plan.

```lean
inductive Trace : List (Fin n) → CNF n → Bool → Nat → Prop
  | leaf {p : CNF n} {q : List (Rule n)} {t : Nat} {a : Bool} :
      parseProgram p = some q → (run t (start q ∅)).mode = .halt a →
      Trace [] p a (travel t (start q ∅))
  | fork {i : Fin n} {is : List (Fin n)} {p : CNF n} {a b : Bool} {l r : Nat} :
      Trace is (restrictVar i false p) a l → Trace is (restrictVar i true p) b r →
      Trace (i :: is) p (a || b) (l+r)
```

**theorem** `Codex.SharedReader.cost_on_horn_tapes` (proof elided · prova elidida)

```lean
theorem cost_on_horn_tapes (is : List (Fin n)) (p : CNF n) (L : Nat)
    (hsize : (original p).length ≤ L) (hready : ready is p) :
    ∃ moves ≤ 2^is.length * (2*budget L), Trace is p (palavraDaFormula p) moves := …
```


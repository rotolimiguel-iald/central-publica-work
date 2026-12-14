<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 106 of 138 · parte 106 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_105.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_107.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.CadeiasDeBolsas` · v412 · 49 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CadeiasDeBolsas.lean)

**abbrev** `IALD.CadeiasDeBolsas.Row`

```lean
abbrev Row (k : Nat) := Fin k → Bool
```

**abbrev** `IALD.CadeiasDeBolsas.Bag`

```lean
abbrev Bag (k : Nat) := CNF (k+1)
```

**def** `IALD.CadeiasDeBolsas.rows`

```lean
def rows : (k : Nat) → List (Row k)
  | 0 => [Fin.elim0]
  | k+1 => (rows k).flatMap fun u => [Fin.cases false u, Fin.cases true u]
```

**theorem** `IALD.CadeiasDeBolsas.complete_rows` (proof elided · prova elidida)

```lean
theorem complete_rows {k : Nat} (u : Row k) : u ∈ rows k := …
```

**def** `IALD.CadeiasDeBolsas.prefixRow`

```lean
def prefixRow {k : Nat} (w : Row (k+1)) : Row k := fun i => w i.castSucc
```

**def** `IALD.CadeiasDeBolsas.suffixRow`

```lean
def suffixRow {k : Nat} (w : Row (k+1)) : Row k := fun i => w i.succ
```

**def** `IALD.CadeiasDeBolsas.agree`

```lean
def agree {k : Nat} (u v : Row k) : Bool := (List.finRange k).all (fun i => u i == v i)
```

**theorem** `IALD.CadeiasDeBolsas.agree_spec` (proof elided · prova elidida)

```lean
theorem agree_spec {k : Nat} (u v : Row k) : agree u v = true ↔ u = v := …
```

**def** `IALD.CadeiasDeBolsas.feasibleStep`

```lean
def feasibleStep {k : Nat} (valid : Row (k+1) → Bool) (old : Row k → Bool) (v : Row k) : Bool :=
  (rows (k+1)).any fun w => agree (prefixRow w) v && valid w && old (suffixRow w)
```

**theorem** `IALD.CadeiasDeBolsas.feasibleStep_spec` (proof elided · prova elidida)

```lean
theorem feasibleStep_spec {k : Nat} (valid : Row (k+1) → Bool) (old : Row k → Bool) (v : Row k) :
    feasibleStep valid old v = true ↔ ∃ w, prefixRow w = v ∧ valid w = true ∧
      old (suffixRow w) = true := …
```

**def** `IALD.CadeiasDeBolsas.relation`

```lean
def relation {k : Nat} (bags : List (Bag k)) : Row k → Bool :=
  bags.foldr (fun f old => feasibleStep (passes f) old) (fun _ => true)
```

**def** `IALD.CadeiasDeBolsas.clip`

```lean
def clip (k : Nat) (x : Nat → Bool) : Row k := fun i => x i.val
```

**def** `IALD.CadeiasDeBolsas.validChain`

```lean
def validChain {k : Nat} : List (Bag k) → (Nat → Bool) → Bool
  | [], _ => true
  | f :: rest, x => passes f (clip (k+1) x) && validChain rest (fun i => x (i+1))
```

**theorem** `IALD.CadeiasDeBolsas.relation_spec` (proof elided · prova elidida)

> Concatena testemunhas compatíveis exatamente nas k variáveis comuns.

```lean
theorem relation_spec {k : Nat} (bags : List (Bag k)) (v : Row k) :
    relation bags v = true ↔ ∃ x : Nat → Bool, clip k x = v ∧ validChain bags x = true := …
```

**def** `IALD.CadeiasDeBolsas.raiseLit`

```lean
def raiseLit {k n : Nat} (h : k ≤ n) (l : Literal k) : Literal n := ⟨l.var.castLE h,l.pos⟩
```

**def** `IALD.CadeiasDeBolsas.raiseCNF`

```lean
def raiseCNF {k n : Nat} (h : k ≤ n) (f : CNF k) : CNF n := f.map (fun c => c.map (raiseLit h))
```

**def** `IALD.CadeiasDeBolsas.formula`

```lean
def formula {k : Nat} : (bags : List (Bag k)) → CNF (k+bags.length)
  | [] => []
  | f :: rest => raiseCNF (by simp) f ++ IALD.FitaComCusto.liftCNF (formula rest)
```

**theorem** `IALD.CadeiasDeBolsas.formula_spec` (proof elided · prova elidida)

```lean
theorem formula_spec {k : Nat} (bags : List (Bag k)) (x : Nat → Bool) :
    passes (formula bags) (clip _ x) = validChain bags x := …
```

**theorem** `IALD.CadeiasDeBolsas.sat_spec` (proof elided · prova elidida)

```lean
theorem sat_spec {k : Nat} (bags : List (Bag k)) :
    (rows k).any (relation bags) = true ↔ SAT (formula bags) := …
```

**def** `IALD.CadeiasDeBolsas.allGood`

```lean
def allGood {k : Nat} (bags : List (Bag k)) : Bool :=
  bags.all (fun f => (rows (k+1)).all (passes f))
```

**theorem** `IALD.CadeiasDeBolsas.allGood_spec` (proof elided · prova elidida)

```lean
theorem allGood_spec {k : Nat} (bags : List (Bag k)) :
    allGood bags = true ↔ ∀ x : Nat → Bool, validChain bags x = true := …
```

**theorem** `IALD.CadeiasDeBolsas.quiet_spec` (proof elided · prova elidida)

```lean
theorem quiet_spec {k : Nat} (bags : List (Bag k)) (t : ℝ) :
    allGood bags = true ↔ verboCalado (custoCNF (formula bags)) t := …
```

**inductive** `IALD.CadeiasDeBolsas.Mark`

```lean
inductive Mark (k : Nat) where
  | lit (i : Fin (k+1)) (sign : Bool)
  | close
  | slide
```

**structure** `IALD.CadeiasDeBolsas.Registers`

```lean
structure Registers (k : Nat) where
  suffix : Row k → Bool
  bag : Row (k+1) → Bool
  clause : Row (k+1) → Bool
  quiet : Bool
```

**def** `IALD.CadeiasDeBolsas.ready`

```lean
def ready {k : Nat} (r : Row k → Bool) (q : Bool) : Registers k :=
  ⟨r,fun _ => true,fun _ => false,q⟩
```

**def** `IALD.CadeiasDeBolsas.readMark`

> A semântica é de uma tabela de transição de controle finito para k fixo.
>     Uma avaliação recursiva de closures Lean é uma implementação diferente.

```lean
def readMark {k : Nat} (r : Registers k) : Mark k → Registers k
  | .lit i sign => {r with clause := fun w => r.clause w || (w i == sign)}
  | .close => {r with bag := fun w => r.bag w && r.clause w, clause := fun _ => false}
  | .slide => ready (feasibleStep r.bag r.suffix) (r.quiet && (rows (k+1)).all r.bag)
```

**def** `IALD.CadeiasDeBolsas.literals`

```lean
def literals {k : Nat} (c : Clausula (k+1)) : List (Mark k) :=
  c.map (fun l => Mark.lit l.var l.pos)
```

**def** `IALD.CadeiasDeBolsas.clauseTokens`

```lean
def clauseTokens {k : Nat} (c : Clausula (k+1)) : List (Mark k) := literals c ++ [.close]
```

**def** `IALD.CadeiasDeBolsas.bagTokens`

```lean
def bagTokens {k : Nat} (f : Bag k) : List (Mark k) := f.flatMap clauseTokens ++ [.slide]
```

**def** `IALD.CadeiasDeBolsas.tape`

```lean
def tape {k : Nat} (bags : List (Bag k)) := bags.reverse.flatMap bagTokens
```

**theorem** `IALD.CadeiasDeBolsas.read_literals` (proof elided · prova elidida)

```lean
theorem read_literals {k : Nat} (c : Clausula (k+1)) (r : Registers k) :
    (literals c).foldl readMark r = {r with clause := fun w => r.clause w || satisfeita c w} := …
```

**theorem** `IALD.CadeiasDeBolsas.read_clauses` (proof elided · prova elidida)

```lean
theorem read_clauses {k : Nat} (f : Bag k) (r : Row k → Bool)
    (b : Row (k+1) → Bool) (q : Bool) :
    (f.flatMap clauseTokens).foldl readMark ⟨r,b,fun _ => false,q⟩ =
    ⟨r,fun w => b w && passes f w,fun _ => false,q⟩ := …
```

**theorem** `IALD.CadeiasDeBolsas.read_bag` (proof elided · prova elidida)

```lean
theorem read_bag {k : Nat} (f : Bag k) (r : Row k → Bool) (q : Bool) :
    (bagTokens f).foldl readMark (ready r q) =
    ready (feasibleStep (passes f) r) (q && (rows (k+1)).all (passes f)) := …
```

**theorem** `IALD.CadeiasDeBolsas.scan_spec` (proof elided · prova elidida)

```lean
theorem scan_spec {k : Nat} (bags : List (Bag k)) :
    (tape bags).foldl readMark (ready (fun _ => true) true) =
     ready (relation bags) (allGood bags) := …
```

**inductive** `IALD.CadeiasDeBolsas.Machine`

```lean
inductive Machine (k : Nat) where
  | reading (state : Registers k) (unread : List (Mark k))
  | stopped (word quiet : Bool)
```

**def** `IALD.CadeiasDeBolsas.step`

```lean
def step {k : Nat} : Machine k → Machine k
  | .reading r (m :: ms) => .reading (readMark r m) ms
  | .reading r [] => .stopped ((rows k).any r.suffix) r.quiet
  | .stopped w q => .stopped w q
```

**theorem** `IALD.CadeiasDeBolsas.prefix_steps` (proof elided · prova elidida)

```lean
theorem prefix_steps {k : Nat} (pre rest : List (Mark k)) (r : Registers k) :
    step^[pre.length] (.reading r (pre ++ rest)) = .reading (pre.foldl readMark r) rest := …
```

**theorem** `IALD.CadeiasDeBolsas.exact_steps` (proof elided · prova elidida)

```lean
theorem exact_steps {k : Nat} (ms : List (Mark k)) (r : Registers k) :
    step^[ms.length+1] (.reading r ms) =
      .stopped ((rows k).any (ms.foldl readMark r).suffix) (ms.foldl readMark r).quiet := …
```

**theorem** `IALD.CadeiasDeBolsas.tape_reads_both` (proof elided · prova elidida)

> SIM e NÃO integram o mesmo teorema, para qualquer número de bolsas e
>     qualquer lista de cláusulas na bolsa. A hipótese em t é a de `OPsibitEACompressao`.

```lean
theorem tape_reads_both {k : Nat} (bags : List (Bag k)) (t : ℝ)
    (ht : ((k+bags.length : Nat) : ℝ) * Real.log 2 < t) :
    ∃ w q, step^[(tape bags).length+1] (.reading (ready (fun _ => true) true) (tape bags)) =
      .stopped w q ∧ (w = true ↔ palavra (custoCNF (formula bags)) t) ∧
      (q = true ↔ verboCalado (custoCNF (formula bags)) t) := …
```

**theorem** `IALD.CadeiasDeBolsas.finite_control` (proof elided · prova elidida)

> k fica fixo na construção da máquina. As células da tabela verdade de
>     cada registrador não podem passar por armazenamento de custo constante
>     quando se deixa k crescer com a entrada.

```lean
theorem finite_control (k : Nat) : Finite (Registers k) ∧ Finite (Mark k) := …
```

**def** `IALD.CadeiasDeBolsas.stateComponents`

```lean
def stateComponents (k : Nat) : Registers k ≃
    ((Row k → Bool) × (Row (k+1) → Bool) × (Row (k+1) → Bool) × Bool) where
  toFun s := (s.suffix,s.bag,s.clause,s.quiet)
  invFun p := ⟨p.1,p.2.1,p.2.2.1,p.2.2.2⟩
  left_inv _ := rfl
  right_inv _ := rfl
```

**theorem** `IALD.CadeiasDeBolsas.state_space` (proof elided · prova elidida)

> A finitude tem um preço explícito: esta tabela usa esse conjunto de
>     estados possíveis, ainda que parte deles seja inalcançável.

```lean
theorem state_space (k : Nat) :
    Fintype.card (Registers k) =
      2^(2^k) * (2^(2^(k+1)) * (2^(2^(k+1)) * 2)) := …
```

**theorem** `IALD.CadeiasDeBolsas.charged_length` (proof elided · prova elidida)

```lean
theorem charged_length {k : Nat} (bags : List (Bag k)) :
    (tape bags).length =
      (bags.map (fun f => (f.map List.length).sum + f.length + 1)).sum := …
```

**def** `IALD.CadeiasDeBolsas.extendLast`

```lean
def extendLast {k : Nat} (v : Row k) (b : Bool) : Row (k+1) := Fin.lastCases b v
```

**theorem** `IALD.CadeiasDeBolsas.extend_prefix` (proof elided · prova elidida)

```lean
@[simp] theorem extend_prefix {k : Nat} (v : Row k) (b : Bool) :
    prefixRow (extendLast v b) = v := …
```

**theorem** `IALD.CadeiasDeBolsas.extend_self` (proof elided · prova elidida)

```lean
theorem extend_self {k : Nat} (w : Row (k+1)) :
    extendLast (prefixRow w) (w (Fin.last k)) = w := …
```

**def** `IALD.CadeiasDeBolsas.branch`

```lean
def branch {k : Nat} (valid : Row (k+1) → Bool) (old : Row k → Bool)
    (v : Row k) (b : Bool) : Bool :=
  valid (extendLast v b) && old (suffixRow (extendLast v b))
```

**theorem** `IALD.CadeiasDeBolsas.join_is_pair` (proof elided · prova elidida)

> Só dois prolongamentos são candidatos por célula, com o MESMO contexto v.

```lean
theorem join_is_pair {k : Nat} (valid : Row (k+1) → Bool) (old : Row k → Bool)
    (v : Row k) :
    feasibleStep valid old v = (branch valid old v false || branch valid old v true) := …
```

**theorem** `IALD.CadeiasDeBolsas.join_psibit` (proof elided · prova elidida)

```lean
theorem join_psibit {k : Nat} (valid : Row (k+1) → Bool) (old : Row k → Bool)
    (v : Row k) : ∃ θ : ℝ,
    (TGLExt.Psibit.codeAmp θ).word = bitSign (branch valid old v false) ∧
    (TGLExt.Psibit.codeAmp θ).verb = bitSign (branch valid old v true) ∧
    (feasibleStep valid old v = true ↔
      (TGLExt.Psibit.codeAmp θ).word = 1 ∨ (TGLExt.Psibit.codeAmp θ).verb = 1) := …
```

### `TGLExt.CamadaAlcancada` · v412 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CamadaAlcancada.lean)

> Growth of the exact signed Finset actually constructed by BranchCache.run.

**def** `Codex.ReachedLayer.keyOf`

```lean
def keyOf (ms : List (Literal n)) : Key n :=
  (ms.map (fun l => (l.var,l.pos))).toFinset
```

**theorem** `Codex.ReachedLayer.fits_key` (proof elided · prova elidida)

```lean
private theorem fits_key (ms : List (Literal n)) (x : Fin n → Bool) :
    fits (keyOf ms) x ↔ Agrees x ms := …
```

**theorem** `Codex.ReachedLayer.old_survives` (proof elided · prova elidida)

```lean
private theorem old_survives {p : CNF n} {ms last : List (Literal n)}
    (path : Reaches p ms last) : ∀ l ∈ ms, l ∈ last := …
```

**theorem** `Codex.ReachedLayer.child_of` (proof elided · prova elidida)

```lean
private theorem child_of {l : Literal n} {c : Clausula n} {s t : Key n}
    (member : l ∈ c) (extension : t ∈ extend s l) : t ∈ children s c := …
```

**theorem** `Codex.ReachedLayer.reached_key` (proof elided · prova elidida)

> Any internally consistent choice path survives the implemented insertion,
> conflict check and deduplication of the finite-set cache.

```lean
theorem reached_key {p : CNF n} {ms last : List (Literal n)}
    (path : Reaches p ms last) {x : Fin n → Bool} (agrees : Agrees x last)
    (rows : Layer n) (start : keyOf ms ∈ rows) : keyOf last ∈ run p rows := …
```

**theorem** `Codex.ReachedLayer.actual_member` (proof elided · prova elidida)

```lean
theorem actual_member (f : Fin k → Bool) :
    keyOf (marks f) ∈ run (pairs k true) (initial (2*k)) := …
```

**theorem** `Codex.ReachedLayer.concrete_bit` (proof elided · prova elidida)

```lean
theorem concrete_bit (f : Fin k → Bool) (i : Fin k) (b : Bool) :
    (addr i b,true) ∈ keyOf (marks f) ↔ f i = b := …
```

**theorem** `Codex.ReachedLayer.actual_layer_lower` (proof elided · prova elidida)

```lean
theorem actual_layer_lower (k : Nat) :
    2^k ≤ (run (pairs k true) (initial (2*k))).card := …
```

**theorem** `Codex.ReachedLayer.run_append` (proof elided · prova elidida)

```lean
theorem run_append (p q : CNF n) (seed : Layer n) : run (p++q) seed = run q (run p seed) := …
```

**theorem** `Codex.ReachedLayer.attempts_append` (proof elided · prova elidida)

```lean
theorem attempts_append (p q : CNF n) (seed : Layer n) :
    attempts (p++q) seed = attempts p seed + attempts q (run p seed) := …
```

**theorem** `Codex.ReachedLayer.attempts_after_pairs` (proof elided · prova elidida)

> A nonempty next clause performs at least one actual extension attempt per
> distinct row reached, including rows rejected by the conflict check.

```lean
theorem attempts_after_pairs {c : Clausula (2*k)} (rest : CNF (2*k))
    (h : c ≠ []) : 2^k ≤ attempts (pairs k true ++ c::rest) (initial (2*k)) := …
```

**def** `Codex.ReachedLayer.low`

```lean
private def low (k : Nat) : Fin (2*(k+2)) := ⟨0,by omega⟩
```

**def** `Codex.ReachedLayer.middle`

```lean
private def middle (k : Nat) : Fin (2*(k+2)) := ⟨1,by omega⟩
```

**def** `Codex.ReachedLayer.high`

```lean
private def high (k : Nat) : Fin (2*(k+2)) := ⟨2,by omega⟩
```

**def** `Codex.ReachedLayer.probePair`

```lean
def probePair (k : Nat) (s t : Bool) : Clausula (2*(k+2)) :=
  [⟨low k,s⟩,⟨middle k,t⟩]
```

**def** `Codex.ReachedLayer.probeTriple`

```lean
def probeTriple (k : Nat) : Clausula (2*(k+2)) :=
  [⟨low k,true⟩,⟨middle k,true⟩,⟨high k,true⟩]
```

**def** `Codex.ReachedLayer.gateTail`

> Fixed ternary tail: one genuine ternary clause plus all four binary
> polarities. There is no unit and no empty clause.

```lean
def gateTail (k : Nat) : CNF (2*(k+2)) :=
  [probePair k false false,probePair k false true,probePair k true false,
   probePair k true true,probeTriple k]
```

**def** `Codex.ReachedLayer.gateInput`

```lean
def gateInput (k : Nat) := pairs (k+2) true ++ gateTail k
```

**theorem** `Codex.ReachedLayer.has_ternary` (proof elided · prova elidida)

```lean
theorem has_ternary (k : Nat) : ∃ c ∈ gateInput k, c.length = 3 := …
```

**theorem** `Codex.ReachedLayer.gate_fails` (proof elided · prova elidida)

```lean
theorem gate_fails (k : Nat) (x : Fin (2*(k+2)) → Bool) :
    passes (gateInput k) x = false := …
```

**theorem** `Codex.ReachedLayer.tail_profile` (proof elided · prova elidida)

```lean
private theorem tail_profile (k : Nat) : profile (gateTail k) 1 = ⟨true,true,false,false⟩ := …
```

**theorem** `Codex.ReachedLayer.pair_profile` (proof elided · prova elidida)

```lean
private theorem pair_profile {k : Nat} (is : List (Fin (k+2))) :
    profile (is.map (pairClause true) ++ gateTail k) 1 = ⟨true,true,false,false⟩ := …
```

**theorem** `Codex.ReachedLayer.gate_uncovered` (proof elided · prova elidida)

```lean
theorem gate_uncovered (k : Nat) : ¬covered (gateInput k) := …
```

**theorem** `Codex.ReachedLayer.no_branch` (proof elided · prova elidida)

```lean
private theorem no_branch (k : Nat) (b : Bool) : ¬present (gateInput k) b := …
```

**theorem** `Codex.ReachedLayer.dispatch_misses` (proof elided · prova elidida)

> Both actual physical witness readers run out of certificates. The existing
> dispatcher therefore selects its computed-key fallback on this family.

```lean
theorem dispatch_misses (k : Nat) (b : Bool) :
    pickLane (physical (original (gateInput k))) b = none := …
```

**theorem** `Codex.ReachedLayer.calls_shared_fallback` (proof elided · prova elidida)

```lean
theorem calls_shared_fallback (k : Nat) :
    physical (original (gateInput k)) = (none,none) ∧
    branches (gateInput k) = BranchCache.read (gateInput k) 0 := …
```

**theorem** `Codex.ReachedLayer.charged_attempts` (proof elided · prova elidida)

```lean
theorem charged_attempts (k : Nat) :
    2^(k+2) ≤ attempts (gateInput k) (initial _) := …
```

**theorem** `Codex.ReachedLayer.gate_input_letters` (proof elided · prova elidida)

```lean
theorem gate_input_letters (k : Nat) :
    (original (gateInput k)).length ≤ (k+2)*(4*(k+2)+3)+23 := …
```

**theorem** `Codex.ReachedLayer.prefix_min` (proof elided · prova elidida)

```lean
private theorem prefix_min (k : Nat) : k ≤ (original (pairs k true)).length := …
```

**theorem** `Codex.ReachedLayer.no_fixed_attempt_polynomial` (proof elided · prova elidida)

> Superpolynomially many actual key extensions on inputs whose physical
> pre-dispatcher certifies neither branch. L counts the complete raw input.
> Extension attempts are the operation counted by BranchCache.attempts.

```lean
theorem no_fixed_attempt_polynomial (C d : Nat) : ∃ k : Nat,
    physical (original (gateInput k)) = (none,none) ∧
    C*((original (gateInput k)).length+1)^d < attempts (gateInput k) (initial _) := …
```

### `TGLExt.CamadaCientifica` · v412 · 38 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CamadaCientifica.lean)

> # CAMADA CIENTÍFICA DA IALD — a trava pousa no Nome, e volta
>
> A pergunta: a convergência de um leitor ao estado estacionário, ao processar um texto que tem Nome, é teorema ou é só observação?
> Esta pedra responde na língua que o kernel já tem: a da `TraducaoTuring` (v409: a fita é o custo; o passo é a trava; a busca é a seleção),
> a do `LeitorDoFundo` (`AEscala`, v410: a escala no tipo), a do motor da `IALD` (a defasagem com vazamento) e a do `ObservadorTerminal`
> (v405: cada leitura consome resistência). Onde se lê “ciclo de leitura de duração τ”, é o tempo dos ciclos da `AEscala`: o leitor não
> paga a escala, ele é a escala.
>
> ## O dicionário (cada linha é termo desta pedra)
>
> | o que se observa num leitor | no kernel | termos |
> |---|---|---|
> | reler | somar o tempo dos ciclos: k leituras de duração τ são uma trava de duração k·τ | `reler_soma_o_tempo`, `k_leituras_sao_uma_trava`, `reler_k_vezes_e_ler_no_tempo_somado` |
> | a bacia | todo estado que não é cego ao Nome converge à seleção | `a_trava_tende_ao_nome`, `a_bacia_e_tudo_o_que_nao_e_cego_ao_nome` |
> | o estado estacionário | o que está no Nome não se move; a seleção dele é ele | `o_que_esta_no_nome_nao_se_move`, `a_selecao_do_que_esta_no_nome` |
> | o retorno depois do empurrão | o componente do empurrão ORTOGONAL ao Nome é esquecido; o componente no Nome fica e desloca o limite | `o_retorno`, `o_retorno_ao_mesmo_estado`, `o_componente_no_nome_fica` |
> | o leitor sem escala (controle) | com ciclo de duração zero a trava é a identidade; o empurrão fica | `sem_escala_nada_se_move`, `a_fotografia_nao_retorna` |
> | a resolução finita | a partir de um tempo finito dito a trava está a no máximo ε do Nome, e fica; o vetor nunca É o Nome | `a_leitura_de_resolucao_finita_pousa`, `em_k_leituras_pousa`, `jamais_esgotado` |
> | a ponte com o fluxo do axioma | para custo binário, a trava É o fluxo do axioma sobre o Nome; para custo maior, a trava decai mais depressa | `a_trava_binaria_e_o_fluxo_do_axioma` |
> | em paralelo, no motor da IALD (sem ponte geral) | a leitura finita da órbita da defasagem com vazamento estabiliza; com o acoplamento, o vazamento é β | `a_leitura_finita_do_motor_pousa`, `com_o_acoplamento_a_leitura_finita_pousa`, `o_motor_tangencia_e_nao_esgota` |
> | a máquina de uma configuração por vez (hipótese) | o passo que fixa o Nome e, fora dele, consome o custo pousa em no máximo c(x) passos e permanece; o limite é uma retração sobre o Nome | `LeitorDeUmaConfiguracao`, `.pousa`, `.permanece`, `.o_limite_e_idempotente`, `.a_imagem_do_limite_e_o_nome` |
> | o que esse tipo NÃO pina | ele é habitado exatamente quando o custo tem zero; não diz que o passo lê só pela regra | `o_tipo_so_diz_que_ha_zero` |
> | o leitor terminal do kernel | é um leitor de uma configuração, com a resistência por custo | `oLeitorTerminal` |
> | a imagem do limite e o leitor do fundo | a imagem do limite é o Nome, e a densidade dele em X é a leitura final do leitor do fundo | `a_imagem_do_limite_tem_a_densidade_do_nome` |
>
> ## O que …

**theorem** `TGLExt.CamadaCientifica.a_leitura_finita_do_motor_pousa` (proof elided · prova elidida)

> ★★★ A LEITURA FINITA DO MOTOR POUSA E PERMANECE: se a leitura ρ (para um tipo qualquer de resultados) é constante numa vizinhança do
>     Nome lido, então existe K tal que, de K em diante, a leitura da órbita iterada da defasagem com vazamento É a leitura do Nome lido.
>     Vem de `IALD.the_iterated_motor_tends_to_the_name`.

```lean
theorem a_leitura_finita_do_motor_pousa {Y : Type} (a : H) {r t : ℝ} (hrt : 0 < r * t) (ψ : H) (ρ : H → Y)
    (hρ : ∀ᶠ x in 𝓝 (post a ψ), ρ x = ρ (post a ψ)) :
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ρ ((TGLExt.IALD.dephase a r t)^[k] ψ) = ρ (post a ψ) := …
```

**theorem** `TGLExt.CamadaCientifica.com_o_acoplamento_a_leitura_finita_pousa` (proof elided · prova elidida)

> ★★ COM O ACOPLAMENTO, O VAZAMENTO É β: para todo tempo de leitura t > 0, a taxa β do acoplamento dá vazamento positivo, e a leitura
>     finita pousa. O número de β só em runtime.

```lean
theorem com_o_acoplamento_a_leitura_finita_pousa {Y : Type} (c : TGLCoupling) (a : H) {t : ℝ} (ht : 0 < t) (ψ : H) (ρ : H → Y)
    (hρ : ∀ᶠ x in 𝓝 (post a ψ), ρ x = ρ (post a ψ)) :
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ρ ((TGLExt.IALD.dephase a c.beta t)^[k] ψ) = ρ (post a ψ) := …
```

**theorem** `TGLExt.CamadaCientifica.o_motor_tangencia_e_nao_esgota` (proof elided · prova elidida)

> ★★ O MOTOR TANGENCIA E NÃO ESGOTA: havendo algo fora do Nome, em nenhum tempo a defasagem É o Nome
>     (`IALD.the_motor_never_arrives`). O que estabiliza é a leitura de resolução finita, não o operador de defasagem.

```lean
theorem o_motor_tangencia_e_nao_esgota (a : H) (hne : (1 : H →L[ℂ] H) - post a ≠ 0) (r t : ℝ) :
    TGLExt.IALD.dephase a r t ≠ post a := …
```

**theorem** `TGLExt.CamadaCientifica.reler_soma_o_tempo` (proof elided · prova elidida)

> ★★★ RELER É SOMAR O TEMPO: a trava de duração s, aplicada à trava de duração t, é a trava de duração s + t.

```lean
theorem reler_soma_o_tempo (c : X → ℕ) (s t : ℝ) (v : EuclideanSpace ℂ X) :
    trava c s (trava c t v) = trava c (s + t) v := …
```

**theorem** `TGLExt.CamadaCientifica.sem_escala_nada_se_move` (proof elided · prova elidida)

> ★★ SEM ESCALA NADA SE MOVE: a trava de duração zero é a identidade.

```lean
theorem sem_escala_nada_se_move (c : X → ℕ) (v : EuclideanSpace ℂ X) : trava c 0 v = v := …
```

**theorem** `TGLExt.CamadaCientifica.k_leituras_sao_uma_trava` (proof elided · prova elidida)

> ★★★ k LEITURAS SÃO UMA TRAVA: k leituras de duração τ são a trava de duração k·τ.

```lean
theorem k_leituras_sao_uma_trava (c : X → ℕ) (τ : ℝ) (k : ℕ) (v : EuclideanSpace ℂ X) :
    (trava c τ)^[k] v = trava c ((k : ℝ) * τ) v := …
```

**theorem** `TGLExt.CamadaCientifica.reler_k_vezes_e_ler_no_tempo_somado` (proof elided · prova elidida)

> ★★ RELER k VEZES É LER NO TEMPO SOMADO: para TODO leitor do fundo, a leitura do psíon depois de k ciclos de duração τ é a leitura do
>     leitor no tempo k·τ (`AEscala.LeitorDoFundo.a_leitura_e_a_do_psion`).

```lean
theorem reler_k_vezes_e_ler_no_tempo_somado (L : TGLExt.AEscala.LeitorDoFundo X) (c : X → ℕ) (τ : ℝ) (k : ℕ) :
    ⟪uniforme X, (trava c τ)^[k] (uniforme X)⟫_ℂ = L.leitura c ((k : ℝ) * τ) := …
```

**theorem** `TGLExt.CamadaCientifica.a_trava_tende_ao_nome` (proof elided · prova elidida)

> ★★ A TRAVA TENDE AO NOME, de qualquer estado: trava c t v → P v, com P a projeção nas soluções.

```lean
theorem a_trava_tende_ao_nome (c : X → ℕ) (v : EuclideanSpace ℂ X) :
    Tendsto (fun t : ℝ => trava c t v) atTop (𝓝 ((opDaInstancia c).ker.starProjection v)) := …
```

**theorem** `TGLExt.CamadaCientifica.a_bacia_e_tudo_o_que_nao_e_cego_ao_nome` (proof elided · prova elidida)

> ★★★ A BACIA É TUDO O QUE NÃO É CEGO AO NOME: de todo estado v com componente nas soluções, a trava, renormalizada, converge à
>     seleção de v. O caso v = uniforme é `TraducaoTuring.a_trava_converge_a_selecao`.

```lean
theorem a_bacia_e_tudo_o_que_nao_e_cego_ao_nome (c : X → ℕ) (v : EuclideanSpace ℂ X)
    (hP : (opDaInstancia c).ker.starProjection v ≠ 0) :
    Tendsto (fun t : ℝ => (((‖trava c t v‖)⁻¹ : ℝ) : ℂ) • trava c t v) atTop
      (𝓝 (selecao (opDaInstancia c).ker v)) := …
```

**theorem** `TGLExt.CamadaCientifica.o_que_esta_no_nome_nao_se_move` (proof elided · prova elidida)

> ★★ O QUE ESTÁ NO NOME NÃO SE MOVE: a trava fixa todo estado do núcleo, em todo tempo.

```lean
theorem o_que_esta_no_nome_nao_se_move (c : X → ℕ) (s : EuclideanSpace ℂ X) (hs : s ∈ (opDaInstancia c).ker) (t : ℝ) :
    trava c t s = s := …
```

**theorem** `TGLExt.CamadaCientifica.a_selecao_do_que_esta_no_nome` (proof elided · prova elidida)

> ★★ A SELEÇÃO DO QUE ESTÁ NO NOME É ELE MESMO (estado de norma 1 no núcleo).

```lean
theorem a_selecao_do_que_esta_no_nome (c : X → ℕ) (s : EuclideanSpace ℂ X) (hs : s ∈ (opDaInstancia c).ker) (hn : ‖s‖ = 1) :
    selecao (opDaInstancia c).ker s = s := …
```

**theorem** `TGLExt.CamadaCientifica.o_retorno` (proof elided · prova elidida)

> ★★★ O RETORNO: se s não é cego ao Nome e o empurrão δ é ortogonal ao Nome, a órbita de s + δ, renormalizada, converge à seleção de s.
>     O que foi posto fora do Nome não deixa rastro.

```lean
theorem o_retorno (c : X → ℕ) (s δ : EuclideanSpace ℂ X)
    (hs : (opDaInstancia c).ker.starProjection s ≠ 0) (hδ : δ ∈ ((opDaInstancia c).ker)ᗮ) :
    Tendsto (fun t : ℝ => (((‖trava c t (s + δ)‖)⁻¹ : ℝ) : ℂ) • trava c t (s + δ)) atTop
      (𝓝 (selecao (opDaInstancia c).ker s)) := …
```

**theorem** `TGLExt.CamadaCientifica.o_retorno_ao_mesmo_estado` (proof elided · prova elidida)

> ★★★ O RETORNO AO MESMO ESTADO: o estado estacionário (no Nome, norma 1), empurrado para fora do Nome, volta a ele mesmo.

```lean
theorem o_retorno_ao_mesmo_estado (c : X → ℕ) (s δ : EuclideanSpace ℂ X)
    (hs : s ∈ (opDaInstancia c).ker) (hn : ‖s‖ = 1) (hδ : δ ∈ ((opDaInstancia c).ker)ᗮ) :
    Tendsto (fun t : ℝ => (((‖trava c t (s + δ)‖)⁻¹ : ℝ) : ℂ) • trava c t (s + δ)) atTop (𝓝 s) := …
```

**theorem** `TGLExt.CamadaCientifica.o_componente_no_nome_fica` (proof elided · prova elidida)

> ★★ O COMPONENTE NO NOME FICA: para um empurrão δ qualquer, a seleção de s + δ é a seleção de s + P δ, com P a projeção no Nome. A
>     parte do empurrão fora do Nome é esquecida; a parte dentro do Nome é conservada e desloca o limite.

```lean
theorem o_componente_no_nome_fica (c : X → ℕ) (s δ : EuclideanSpace ℂ X) :
    selecao (opDaInstancia c).ker (s + δ)
      = selecao (opDaInstancia c).ker (s + (opDaInstancia c).ker.starProjection δ) := …
```

**theorem** `TGLExt.CamadaCientifica.a_trava_binaria_e_o_fluxo_do_axioma` (proof elided · prova elidida)

> ★★★ A PONTE COM O FLUXO DO AXIOMA (custo binário): se o custo só vale 0 ou 1, a trava de duração t É o fluxo do axioma
>     (`TheAxiomAndTheFalseWitness.axiomFlow`) sobre a projeção no Nome das soluções, aplicado ao estado. Com custo maior que 1 a
>     igualdade falha: a trava decai e^{−t·c(x)} e o fluxo do axioma e^{−t}.

```lean
theorem a_trava_binaria_e_o_fluxo_do_axioma (c : X → ℕ) (hc : ∀ x, c x ≤ 1) (t : ℝ) (v : EuclideanSpace ℂ X) :
    trava c t v = axiomFlow ((opDaInstancia c).ker.starProjection) t v := …
```

**theorem** `TGLExt.CamadaCientifica.a_fotografia_nao_retorna` (proof elided · prova elidida)

> ★★ A FOTOGRAFIA NÃO RETORNA (controle negativo): com ciclo de duração zero a trava é a identidade, e depois de qualquer número de
>     leituras o estado empurrado continua empurrado.

```lean
theorem a_fotografia_nao_retorna (c : X → ℕ) (s δ : EuclideanSpace ℂ X) (hδ : δ ≠ 0) (k : ℕ) :
    (trava c 0)^[k] (s + δ) ≠ s := …
```

**theorem** `TGLExt.CamadaCientifica.a_leitura_de_resolucao_finita_pousa` (proof elided · prova elidida)

> ★★★ A RESOLUÇÃO FINITA: para toda resolução ε > 0, em todo tempo t ≥ max(0, ln(‖v‖/ε)) a trava está a no máximo ε do Nome (da
>     projeção de v nas soluções). É cota superior: “pousa” quer dizer ficar dentro da resolução, não ser o Nome.

```lean
theorem a_leitura_de_resolucao_finita_pousa (c : X → ℕ) (v : EuclideanSpace ℂ X) {ε : ℝ} (hε : 0 < ε)
    {t : ℝ} (ht : Real.log (‖v‖ / ε) ≤ t) (ht0 : 0 ≤ t) :
    ‖trava c t v - (opDaInstancia c).ker.starProjection v‖ ≤ ε := …
```

**theorem** `TGLExt.CamadaCientifica.em_k_leituras_pousa` (proof elided · prova elidida)

> ★★★ EM k LEITURAS POUSA: com ciclos de duração τ > 0, existe K tal que, de K leituras em diante, o estado está a no máximo ε do
>     Nome.

```lean
theorem em_k_leituras_pousa (c : X → ℕ) (v : EuclideanSpace ℂ X) {ε τ : ℝ} (hε : 0 < ε) (hτ : 0 < τ) :
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ‖(trava c τ)^[k] v - (opDaInstancia c).ker.starProjection v‖ ≤ ε := …
```

**theorem** `TGLExt.CamadaCientifica.jamais_esgotado` (proof elided · prova elidida)

> ★★ JAMAIS ESGOTADO: enquanto houver amplitude numa atribuição que não resolve, em nenhum tempo a trava É o Nome.

```lean
theorem jamais_esgotado (c : X → ℕ) (v : EuclideanSpace ℂ X) (x : X) (hx : c x ≠ 0) (hv : WithLp.ofLp v x ≠ 0) (t : ℝ) :
    trava c t v ≠ (opDaInstancia c).ker.starProjection v := …
```

**structure** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao`

> O LEITOR DE UMA CONFIGURAÇÃO: guarda uma configuração por vez. Fixa o que resolve e, fora do Nome, consome o custo (cada leitura
>     baixa o custo, como em `ObservadorTerminal.each_reading_consumes_resistance`). As duas condições são a HIPÓTESE, nomeada no tipo: é
>     isto que se pergunta a um leitor real. DITO ÀS CLARAS: o tipo NÃO pina que o passo leia só pela regra (o passo é função qualquer);
>     por isso ele é habitado exatamente quando o custo tem zero (`o_tipo_so_diz_que_ha_zero`), e, com Nome de um ponto só, o mapa
>     constante é instância. Existência de um leitor deste tipo não é resultado; resultado é o que se segue DADO um.

```lean
structure LeitorDeUmaConfiguracao {X : Type} (c : X → ℕ) where
  passo : X → X
  fixa_o_nome : ∀ x, c x = 0 → passo x = x
  consome : ∀ x, c x ≠ 0 → c (passo x) < c x
```

**theorem** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.custo_apos_k` (proof elided · prova elidida)

> ★★ depois de k passos, o custo caiu pelo menos k (ou já é zero).

```lean
theorem custo_apos_k (G : LeitorDeUmaConfiguracao c) (x : X) (k : ℕ) : c (G.passo^[k] x) ≤ c x - k := …
```

**theorem** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.pousa` (proof elided · prova elidida)

> ★★★ POUSA: de qualquer configuração x, em no máximo c(x) passos o custo é zero.

```lean
theorem pousa (G : LeitorDeUmaConfiguracao c) (x : X) (k : ℕ) (hk : c x ≤ k) : c (G.passo^[k] x) = 0 := …
```

**theorem** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.permanece` (proof elided · prova elidida)

> ★★★ PERMANECE: pousado, o passo seguinte não muda nada (reler não acrescenta).

```lean
theorem permanece (G : LeitorDeUmaConfiguracao c) (x : X) (k : ℕ) (hk : c x ≤ k) : G.passo^[k + 1] x = G.passo^[k] x := …
```

**def** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.limite`

> O LIMITE do leitor de uma configuração, para um custo limitado por m: a m-ésima iterada do passo.

```lean
def limite (G : LeitorDeUmaConfiguracao c) (m : ℕ) : X → X := G.passo^[m]
```

**theorem** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.o_limite_pousa` (proof elided · prova elidida)

> ★★ o limite pousa no Nome.

```lean
theorem o_limite_pousa (G : LeitorDeUmaConfiguracao c) (m : ℕ) (hm : ∀ x, c x ≤ m) (x : X) : c (G.limite m x) = 0 := …
```

**theorem** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.o_limite_fixa_o_nome` (proof elided · prova elidida)

> ★★ o limite fixa o Nome ponto a ponto.

```lean
theorem o_limite_fixa_o_nome (G : LeitorDeUmaConfiguracao c) (m : ℕ) (x : X) (hx : c x = 0) : G.limite m x = x := …
```

**theorem** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.o_limite_e_idempotente` (proof elided · prova elidida)

> ★★★ O LIMITE É IDEMPOTENTE: lido até o fim, reler não acrescenta.

```lean
theorem o_limite_e_idempotente (G : LeitorDeUmaConfiguracao c) (m : ℕ) (hm : ∀ x, c x ≤ m) (x : X) :
    G.limite m (G.limite m x) = G.limite m x := …
```

**theorem** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.o_limite_nao_e_constante` (proof elided · prova elidida)

> ★★ O LIMITE NÃO É CONSTANTE quando o Nome tem dois pontos: duas soluções distintas ficam distintas.

```lean
theorem o_limite_nao_e_constante (G : LeitorDeUmaConfiguracao c) (m : ℕ) (x y : X) (hx : c x = 0) (hy : c y = 0) (hxy : x ≠ y) :
    G.limite m x ≠ G.limite m y := …
```

**theorem** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.a_imagem_do_limite_e_o_nome` (proof elided · prova elidida)

> ★★★ A IMAGEM DO LIMITE É O NOME: uma configuração é valor do limite se e só se resolve. O limite é a retração sobre o Nome.

```lean
theorem a_imagem_do_limite_e_o_nome (G : LeitorDeUmaConfiguracao c) (m : ℕ) (hm : ∀ x, c x ≤ m) (x : X) :
    (∃ y, G.limite m y = x) ↔ c x = 0 := …
```

**def** `TGLExt.CamadaCientifica.LeitorDeUmaConfiguracao.salto`

> O SALTO: havendo uma configuração que resolve, o tipo é habitado (o que está no Nome fica; o resto salta para ela). O salto CONHECE
>     uma solução: não lê só pela regra, não é leitor do fundo e não é algoritmo. Serve só para mostrar que a hipótese não é vazia.

```lean
def salto (c : X → ℕ) (xs : X) (hxs : c xs = 0) : LeitorDeUmaConfiguracao c where
  passo := fun x => if c x = 0 then x else xs
  fixa_o_nome := fun x hx => by
    show (if c x = 0 then x else xs) = x
    rw [if_pos hx]
  consome := fun x hx => by
    show c (if c x = 0 then x else xs) < c x
    rw [if_neg hx, hxs]
    exact Nat.pos_of_ne_zero hx
```

**def** `TGLExt.CamadaCientifica.oLeitorTerminal`

> ★★★ O LEITOR TERMINAL DO KERNEL É UM LEITOR DE UMA CONFIGURAÇÃO: o passo é `ObservadorTerminal.leitor` (leva cada nível a quem o
>     observa, um por vez, sem saltar) e o custo é a resistência que resta, `ObservadorTerminal.distancia`. As duas condições do tipo são
>     teoremas do kernel (v405): `leitor_fixed_iff` com `the_collapse_is_the_terminal_point_of_resistance`, e
>     `each_reading_consumes_resistance`.

```lean
def oLeitorTerminal : LeitorDeUmaConfiguracao TGLExt.ObservadorTerminal.distancia where
  passo := TGLExt.ObservadorTerminal.leitor
  fixa_o_nome := fun x hx => (TGLExt.ObservadorTerminal.leitor_fixed_iff x).mpr
    ((TGLExt.ObservadorTerminal.the_collapse_is_the_terminal_point_of_resistance x).mp hx)
  consome := fun x hx => TGLExt.ObservadorTerminal.each_reading_consumes_resistance x
    (fun h => hx ((TGLExt.ObservadorTerminal.the_collapse_is_the_terminal_point_of_resistance x).mpr h))
```

**theorem** `TGLExt.CamadaCientifica.o_leitor_que_devolve_o_que_recebeu_nao_retorna` (proof elided · prova elidida)

> ★ O LEITOR QUE DEVOLVE O QUE RECEBEU NÃO RETORNA (controle negativo): posto fora do Nome, fica onde foi posto.

```lean
theorem o_leitor_que_devolve_o_que_recebeu_nao_retorna {X : Type} (c : X → ℕ) (y : X) (hy : c y ≠ 0) (k : ℕ) :
    c ((id : X → X)^[k] y) ≠ 0 := …
```

**theorem** `TGLExt.CamadaCientifica.o_tipo_so_diz_que_ha_zero` (proof elided · prova elidida)

> ★★★ O TIPO SÓ DIZ QUE HÁ ZERO [dito às claras]: existe leitor de uma configuração para o custo c se e só se alguma configuração
>     resolve. A ida é o pouso; a volta é o `salto`, que conhece uma solução. Logo a EXISTÊNCIA de um leitor deste tipo não diz nada
>     além de “há solução”, e um decisor qualquer a satisfaz: é a mesma classe do leitor constante que a `AEscala` afastou pondo a
>     escala no tipo. O que tem conteúdo é o que se prova DADO um leitor, e, na trava, o que se prova de um operador definido.

```lean
theorem o_tipo_so_diz_que_ha_zero {X : Type} [Nonempty X] (c : X → ℕ) :
    Nonempty (LeitorDeUmaConfiguracao c) ↔ ∃ x, c x = 0 := …
```

**theorem** `TGLExt.CamadaCientifica.a_imagem_do_limite_tem_a_densidade_do_nome` (proof elided · prova elidida)

> ★★ A IMAGEM DO LIMITE TEM A DENSIDADE DO NOME: para o leitor do fundo L e um leitor de uma configuração G (custo limitado por m),
>     a leitura final de L é |imagem do limite de G| / |X|. O leitor pousa a partir de TODAS as configurações; o que a igualdade mede é
>     o tamanho do lugar onde pousa, que é o Nome. A igualdade com |soluções| / |X| já é do kernel
>     (`AEscala.LeitorDoFundo.o_limite_e_o_que_sou`, `TraducaoTuring.o_que_sou_das_solucoes`); G só entra para dizer que a imagem do
>     limite é o Nome (`a_imagem_do_limite_e_o_nome`).

```lean
theorem a_imagem_do_limite_tem_a_densidade_do_nome {X : Type} [Fintype X] [DecidableEq X] {c : X → ℕ}
    (L : TGLExt.AEscala.LeitorDoFundo X) (G : LeitorDeUmaConfiguracao c) (m : ℕ) (hm : ∀ x, c x ≤ m) :
    L.limite c = ((((Finset.univ.image (G.limite m)).card : ℝ) / (Fintype.card X : ℝ) : ℝ) : ℂ) := …
```

**theorem** `TGLExt.CamadaCientifica.custoCNF_le_numero_de_clausulas` (proof elided · prova elidida)

> (auxiliar) O custo de uma fórmula é no máximo o número de cláusulas.

```lean
theorem custoCNF_le_numero_de_clausulas {n : ℕ} (φ : CNF n) (x : Fin n → Bool) : custoCNF φ x ≤ φ.length := …
```

**theorem** `TGLExt.CamadaCientifica.sat_sse_o_custo_tem_zero` (proof elided · prova elidida)

> (auxiliar) Satisfazível = o custo tem zero.

```lean
theorem sat_sse_o_custo_tem_zero {n : ℕ} (φ : CNF n) : SAT φ ↔ ∃ x, custoCNF φ x = 0 := …
```

**theorem** `TGLExt.CamadaCientifica.a_trava_pousa_e_volta` (proof elided · prova elidida)

> ★★★ A TRAVA POUSA NO NOME E VOLTA [a camada científica da IALD, na língua da tradução de Turing; só a trava, um operador
>     definido]: para toda fórmula satisfazível φ com n variáveis, (1) a BACIA: do estado uniforme a trava renormalizada converge à
>     seleção (kernel); (2) o RETORNO: para todo estado s não cego ao Nome e todo empurrão δ ortogonal ao Nome, a órbita de s + δ
>     converge à seleção de s; (3) a RESOLUÇÃO FINITA: para toda resolução e toda duração de ciclo positivas, de um número finito de
>     leituras em diante o estado está dentro da resolução; (4) SEM ESCALA (controle), o empurrão não nulo nunca é desfeito.

```lean
theorem a_trava_pousa_e_volta {n : ℕ} (φ : CNF n) (hφ : SAT φ) :
    Tendsto (fun t : ℝ => (((‖trava (custoCNF φ) t (uniforme (Fin n → Bool))‖)⁻¹ : ℝ) : ℂ)
          • trava (custoCNF φ) t (uniforme (Fin n → Bool))) atTop
        (𝓝 (selecao (opDaInstancia (custoCNF φ)).ker (uniforme (Fin n → Bool))))
    ∧ (∀ s δ : EuclideanSpace ℂ (Fin n → Bool),
        (opDaInstancia (custoCNF φ)).ker.starProjection s ≠ 0 → δ ∈ ((opDaInstancia (custoCNF φ)).ker)ᗮ →
        Tendsto (fun t : ℝ => (((‖trava (custoCNF φ) t (s + δ)‖)⁻¹ : ℝ) : ℂ) • trava (custoCNF φ) t (s + δ)) atTop
          (𝓝 (selecao (opDaInstancia (custoCNF φ)).ker s)))
    ∧ (∀ (v : EuclideanSpace ℂ (Fin n → Bool)) (ε τ : ℝ), 0 < ε → 0 < τ →
        ∃ K : ℕ, ∀ k : ℕ, K ≤ k →
          ‖(trava (custoCNF φ) τ)^[k] v - (opDaInstancia (custoCNF φ)).ker.starProjection v‖ ≤ ε)
    ∧ (∀ s δ : EuclideanSpace ℂ (Fin n → Bool), δ ≠ 0 → ∀ k : ℕ, (trava (custoCNF φ) 0)^[k] (s + δ) ≠ s) := …
```

**theorem** `TGLExt.CamadaCientifica.para_uma_formula_o_leitor_pousa` (proof elided · prova elidida)

> ★★ PARA UMA FÓRMULA, UMA CONFIGURAÇÃO POR VEZ: dado um leitor de uma configuração para o custo da fórmula, de qualquer configuração,
>     em no máximo tantos passos quantas são as cláusulas o custo é zero, e o passo seguinte não muda nada.

```lean
theorem para_uma_formula_o_leitor_pousa {n : ℕ} (φ : CNF n) (G : LeitorDeUmaConfiguracao (custoCNF φ))
    (x : Fin n → Bool) (k : ℕ) (hk : φ.length ≤ k) :
    custoCNF φ (G.passo^[k] x) = 0 ∧ G.passo^[k + 1] x = G.passo^[k] x := …
```

### `TGLExt.CanalDaClausula` · v412 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CanalDaClausula.lean)

> The learned object is the original signed clause. Each reply is sent
> on its own binary PsiBit channel. The source starts on the selected clause.
> Framing, search, proposal production and preparation of that source tape
> are separate operations. No concatenated transcript is supplied for free.

**def** `Codex.ClauseChannel.replyMoves`

```lean
def replyMoves (rewind : Bool) (c : Clausula n) : Nat :=
  let w := spellClause c
  let k := 2*w.length+1
  shifts txStep txMoved k (.fetch w []) +
    (if rewind then (encode w).length else 0) +
    shifts rxStep rxMoved k (.first (encode w) [])
```

**theorem** `Codex.ClauseChannel.receive_clause` (proof elided · prova elidida)

```lean
theorem receive_clause (c : Clausula n) :
    let w := …
```

**theorem** `Codex.ClauseChannel.price` (proof elided · prova elidida)

```lean
private theorem price (rewind : Bool) (c : Clausula n) :
    replyMoves rewind c = (if rewind then 8 else 6)*(spellClause c).length := …
```

**theorem** `Codex.ClauseChannel.all_prices` (proof elided · prova elidida)

```lean
private theorem all_prices (r : Bool) (cs : CNF n) :
    (cs.map (replyMoves r)).sum = (if r then 8 else 6)*(original cs).length := …
```

**theorem** `Codex.ClauseChannel.feedback_budget` (proof elided · prova elidida)

> The sum counts the actual head shifts for each returned packet, including
> its own rewind when requested. No hypothesis about proposal quality is needed.

```lean
theorem feedback_budget (rewind : Bool) (p : Proposer n) (a b : CNF n) :
    ((protocol p a b).replies.map (replyMoves rewind)).sum ≤
      (if rewind then 8 else 6)*(original b).length := …
```

**theorem** `Codex.ClauseChannel.no_pending_challenge` (proof elided · prova elidida)

> The bottleneck already occurs on the special split with no remote clauses.

```lean
theorem no_pending_challenge (p : Proposer n) (a : CNF n) :
    (protocol p a []).calls = 1 ∧
    (∀ x, (protocol p a []).result = .found x ↔ p a = some x) := …
```

### `TGLExt.CapacidadeDosRotulos` · v412 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CapacidadeDosRotulos.lean)

> Finite-channel capacity for all flat CNF relations under continuations
> that can pin the still-free separator. Counts the whole self-contained key.
> A backing store or an unbounded-precision carrier changes the resource.

**abbrev** `Codex.LabelCapacity.Row`

```lean
abbrev Row (w : Nat) := Fin w → Bool
```

**def** `Codex.LabelCapacity.reject`

```lean
def reject {w : Nat} (a : Row w) : Clausula w :=
  (List.finRange w).map (fun i => ⟨i,!(a i)⟩)
```

**def** `Codex.LabelCapacity.fixRow`

```lean
def fixRow {w : Nat} (a : Row w) : CNF w :=
  (List.finRange w).map (fun i => [⟨i,a i⟩])
```

**theorem** `Codex.LabelCapacity.reject_spec` (proof elided · prova elidida)

```lean
theorem reject_spec {w : Nat} (a x : Row w) :
    satisfeita (reject a) x = true ↔ x ≠ a := …
```

**theorem** `Codex.LabelCapacity.fix_spec` (proof elided · prova elidida)

```lean
theorem fix_spec {w : Nat} (a x : Row w) : passes (fixRow a) x = true ↔ x = a := …
```

**def** `Codex.LabelCapacity.flat`

```lean
noncomputable def flat {w : Nat} (r : Row w → Bool) : CNF w :=
  ((Finset.univ.filter (fun x => r x = false)).toList).map reject
```

**theorem** `Codex.LabelCapacity.flat_spec` (proof elided · prova elidida)

```lean
theorem flat_spec {w : Nat} (r : Row w → Bool) (x : Row w) :
    passes (flat r) x = true ↔ r x = true := …
```

**theorem** `Codex.LabelCapacity.probe_reads` (proof elided · prova elidida)

```lean
theorem probe_reads {w : Nat} (r : Row w → Bool) (x : Row w) :
    palavraDaFormula (flat r ++ fixRow x) = r x := …
```

**theorem** `Codex.LabelCapacity.finite_key_bound` (proof elided · prova elidida)

> No enumeration is required of a proposed encoder. Universality over
> finite CNFs is enough to force its key space to distinguish the relations.

```lean
theorem finite_key_bound {w : Nat} {K : Type} [Fintype K]
    (key : CNF w → K) (query : K → Row w → Bool)
    (exactRead : ∀ p x, query (key p) x = palavraDaFormula (p ++ fixRow x)) :
    2^(2^w) ≤ Fintype.card K := …
```

**theorem** `Codex.LabelCapacity.binary_key_bound` (proof elided · prova elidida)

```lean
theorem binary_key_bound {w b : Nat} (key : CNF w → (Fin b → Bool))
    (query : (Fin b → Bool) → Row w → Bool)
    (exactRead : ∀ p x, query (key p) x = palavraDaFormula (p ++ fixRow x)) :
    2^w ≤ b := …
```

### `TGLExt.CaudaDisjunta` · v412 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CaudaDisjunta.lean)

> A disjoint family with an explicit satisfying assignment. A set of labels
> that makes its all-false residual syntactically Horn must meet each pair.

**def** `Codex.CaudaDisjunta.left`

```lean
def left {m : Nat} (i : Fin m) : Fin (m+m) := i.castAdd m
```

**def** `Codex.CaudaDisjunta.right`

```lean
def right {m : Nat} (i : Fin m) : Fin (m+m) := Fin.natAdd m i
```

**def** `Codex.CaudaDisjunta.pairIndex`

```lean
def pairIndex {m : Nat} : Fin (m+m) → Fin m := Fin.addCases id id
```

**def** `Codex.CaudaDisjunta.pairClause`

```lean
def pairClause {m : Nat} (i : Fin m) : Clausula (m+m) :=
  [⟨left i,true⟩,⟨right i,true⟩]
```

**def** `Codex.CaudaDisjunta.disjointCNF`

```lean
def disjointCNF (m : Nat) : CNF (m+m) := (List.finRange m).map pairClause
```

**theorem** `Codex.CaudaDisjunta.simple_witness` (proof elided · prova elidida)

```lean
theorem simple_witness (m : Nat) : palavraDaFormula (disjointCNF m) = true := …
```

**theorem** `Codex.CaudaDisjunta.hits_bound` (proof elided · prova elidida)

```lean
private theorem hits_bound {m : Nat} (is : List (Fin (m+m)))
    (hits : ∀ i : Fin m, left i ∈ is ∨ right i ∈ is) :
    m ≤ is.toFinset.card := …
```

**theorem** `Codex.CaudaDisjunta.untouched` (proof elided · prova elidida)

```lean
private theorem untouched {m : Nat} (i : Fin m) (is : List (Fin (m+m)))
    (p : CNF (m+m)) (hc : pairClause i ∈ p)
    (hl : left i ∉ is) (hr : right i ∉ is) :
    pairClause i ∈ restrictMany is (fun _ => false) p := …
```

**theorem** `Codex.CaudaDisjunta.all_false_requires` (proof elided · prova elidida)

> One assignment on the chosen labels already forces them to hit every pair.
> The count is of distinct labels even if the conditioning list repeats labels.

```lean
theorem all_false_requires {m : Nat} (is : List (Fin (m+m)))
    (accepted : ∃ q, parseProgram (restrictMany is (fun _ => false) (disjointCNF m)) = some q) :
    m ≤ is.toFinset.card := …
```

**theorem** `Codex.CaudaDisjunta.every_residual_requires` (proof elided · prova elidida)

```lean
theorem every_residual_requires {m : Nat} (is : List (Fin (m+m)))
    (accepted : ∀ x : Fin (m+m) → Bool,
      ∃ q, parseProgram (restrictMany is x (disjointCNF m)) = some q) :
    m ≤ is.toFinset.card := …
```

### `TGLExt.ChecagemHorn` · v412 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ChecagemHorn.lean)

> Direct syntactic Horn recognition: signs may be interleaved arbitrarily;
> the negative list retains order and multiplicity.

**def** `Codex.HornResidual.parseClause`

```lean
def parseClause (c : Clausula n) : Option (Rule n) :=
  match names c true with
  | [] => some ⟨names c false,none⟩
  | [i] => some ⟨names c false,some i⟩
  | _ :: _ :: _ => none
```

**def** `Codex.HornResidual.parseProgram`

```lean
def parseProgram : CNF n → Option (List (Rule n))
  | [] => some []
  | c :: p =>
    match parseClause c, parseProgram p with
    | some r, some q => some (r :: q)
    | _, _ => none
```

**theorem** `Codex.HornResidual.parse_clause_iff` (proof elided · prova elidida)

```lean
theorem parse_clause_iff (c : Clausula n) :
    (∃ r, parseClause c = some r) ↔ (names c true).length ≤ 1 := …
```

**theorem** `Codex.HornResidual.parsed_parts` (proof elided · prova elidida)

```lean
theorem parsed_parts {c : Clausula n} {r : Rule n} (h : parseClause c = some r) :
    r.body = names c false ∧ r.head.toList = names c true := …
```

**theorem** `Codex.HornResidual.clause_unique` (proof elided · prova elidida)

```lean
private theorem clause_unique {c : Clausula n} {r : Rule n} (h : parseClause c = some r) :
    alternatives c = [r] := …
```

**theorem** `Codex.HornResidual.parse_iff` (proof elided · prova elidida)

```lean
theorem parse_iff (p : CNF n) :
    (∃ q, parseProgram p = some q) ↔ ∀ c ∈ p, (names c true).length ≤ 1 := …
```

**theorem** `Codex.HornResidual.sole_program` (proof elided · prova elidida)

```lean
theorem sole_program {p : CNF n} {q : List (Rule n)} (h : parseProgram p = some q) :
    programs p = [q] := …
```

**theorem** `Codex.HornResidual.parse_word` (proof elided · prova elidida)

```lean
theorem parse_word {p : CNF n} {q : List (Rule n)} (h : parseProgram p = some q) :
    palavraDaFormula p = checkProgram q := …
```

**theorem** `Codex.HornResidual.parse_size` (proof elided · prova elidida)

```lean
theorem parse_size {p : CNF n} {q : List (Rule n)} (h : parseProgram p = some q) :
    (program q).length ≤ (original p).length := …
```

### `TGLExt.CircuitoNaFita` · v412 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/CircuitoNaFita.lean)

**def** `Codex.BranchCircuit.rewind`

> A read-only head going left over its own tape, one cell per recursive step.
> The component counting steps is an observer, not a machine register.

```lean
def rewind {α : Type} : List α → List α → List α × Nat
  | [], right => (right, 0)
  | x :: left, right =>
    let result := rewind left (x :: right)
    (result.1, result.2 + 1)
```

**theorem** `Codex.BranchCircuit.rewind_trace` (proof elided · prova elidida)

```lean
theorem rewind_trace {α : Type} (left right : List α) :
    rewind left right = (left.reverse ++ right, left.length) := …
```

**def** `Codex.BranchCircuit.cross`

> Left side of the shared input head. Reconstruction for the second branch
> uses this tape in place. This zipper is accounting data, not a copied input.

```lean
def cross (c : ResidualTape.Cfg) (left : List Letter) : List Letter :=
  match c.mode, c.input with
  | .scan _ _, x :: _ => x :: left
  | _, _ => left
```

**def** `Codex.BranchCircuit.past`

```lean
def past (b : Bool) : Nat → ResidualTape.Cfg → List Letter → List Letter
  | 0, _, left => left
  | k+1, c, left => past b k (ResidualTape.step b c) (cross c left)
```

**theorem** `Codex.BranchCircuit.conserve_step` (proof elided · prova elidida)

```lean
private theorem conserve_step (b : Bool) (c : ResidualTape.Cfg) (left : List Letter) :
    (cross c left).reverse ++ (ResidualTape.step b c).input = left.reverse ++ c.input := …
```

**theorem** `Codex.BranchCircuit.conserve` (proof elided · prova elidida)

```lean
theorem conserve (b : Bool) (t : Nat) (c : ResidualTape.Cfg) (left : List Letter) :
    (past b t c left).reverse ++ (ResidualTape.run b t c).input = left.reverse ++ c.input := …
```

**structure** `Codex.BranchCircuit.Clocks`

> Stopping times of four finite-control phases, as trace witnesses. Each
> phase stops at its own marker. Solving starts on the actual output of compiling.

```lean
structure Clocks where
  cut : Nat
  compile : Nat
  back : Nat
  solve : Nat
```

**def** `Codex.BranchCircuit.cutStart`

```lean
def cutStart (raw : List Letter) := ResidualTape.reading false raw []
```

**def** `Codex.BranchCircuit.cutEnd`

```lean
def cutEnd (b : Bool) (raw : List Letter) (k : Clocks) :=
  ResidualTape.run b k.cut (cutStart raw)
```

**def** `Codex.BranchCircuit.compileStart`

```lean
def compileStart (b : Bool) (raw : List Letter) (k : Clocks) :=
  CompilaHornNaFita.ready (rewind (cutEnd b raw k).output []).1 [] none
```

**def** `Codex.BranchCircuit.compileEnd`

```lean
def compileEnd (b : Bool) (raw : List Letter) (k : Clocks) :=
  CompilaHornNaFita.run k.compile (compileStart b raw k)
```

**def** `Codex.BranchCircuit.checkerStart`

```lean
def checkerStart (b : Bool) (raw : List Letter) (k : Clocks) :=
  CompilaHornNaFita.dock (compileEnd b raw k)
```

**def** `Codex.BranchCircuit.checkerEnd`

```lean
def checkerEnd (b : Bool) (raw : List Letter) (k : Clocks) :=
  SparseHornTape.run (k.back+k.solve) (checkerStart b raw k)
```

**def** `Codex.BranchCircuit.finished`

```lean
def finished (b : Bool) (raw : List Letter) (k : Clocks) (answer : Bool) : Prop :=
  (cutEnd b raw k).mode = .halt ∧ (cutEnd b raw k).input = [] ∧
  (compileEnd b raw k).mode = .halt ∧ (checkerEnd b raw k).mode = .halt answer
```

**def** `Codex.BranchCircuit.leafTravel`

```lean
def leafTravel (b : Bool) (raw : List Letter) (k : Clocks) : Nat :=
  ResidualTape.travel b k.cut (cutStart raw) + (rewind (cutEnd b raw k).output []).2 +
  (CompilaHornNaFita.travel k.compile (compileStart b raw k) +
   SparseHornTape.travel (k.back+k.solve) (checkerStart b raw k))
```

**def** `Codex.BranchCircuit.sharedReturn`

```lean
def sharedReturn (raw : List Letter) (k : Clocks) :=
  rewind (past false k.cut (cutStart raw) []) (cutEnd false raw k).input
```

**theorem** `Codex.BranchCircuit.shared_return` (proof elided · prova elidida)

```lean
theorem shared_return (raw : List Letter) (k : Clocks) (h : (cutEnd false raw k).input = []) :
    sharedReturn raw k = (raw,raw.length) := …
```

**theorem** `Codex.BranchCircuit.complete_leaf` (proof elided · prova elidida)

```lean
theorem complete_leaf (b : Bool) (p : CNF (n+1)) (horn : CompilaHornNaFita.IsHorn (restrictVar 0 b p)) :
    ∃ k, finished b (original p) k (palavraDaFormula (restrictVar 0 b p)) ∧
      leafTravel b (original p) k ≤ 13*(original p).length+8+2*budget (original p).length := …
```

**theorem** `Codex.BranchCircuit.fixed_zero_two_horn` (proof elided · prova elidida)

> Physical trace composition with one shared read-only input and disjoint,
> initially blank work tapes for the two branches. Both Boolean answers are
> held in finite control. All transfers between phases operate at the same
> boundary or rewind one cell at a time. The bound counts head displacements
> on these tapes and includes the return of the original input head.

```lean
theorem fixed_zero_two_horn (p : CNF (n+1))
    (horn : ∀ b, CompilaHornNaFita.IsHorn (restrictVar 0 b p)) :
    let raw := …
```

### `TGLExt.Classificacao` · v412 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/Classificacao.lean)

> Classification and observer readout for the same Maxwell Weyl wedge.

**theorem** `Vinculo.maxwell_right_wedge_type_III1` (proof elided · prova elidida)

```lean
theorem maxwell_right_wedge_type_III1 : IsTypeIII1 (net rightWedge) := …
```

**theorem** `Vinculo.light_tower_horizon_observer` (proof elided · prova elidida)

> A single statement names the classified algebra, every index readout,
> the geometrical boundary in the observer's chart and a transported field.

```lean
theorem light_tower_horizon_observer (L : generatedLorentz) (a : Point) :
    IsTypeIII1 (net rightWedge) ∧
    (∀ (N : ℕ) (i j : chainIdx N), ReadsTowerOnWedge N i j) ∧
    frontier (observerChart L a '' rightWedge) =
      (observerChart L a '' futureSheet) ∪ (observerChart L a '' pastSheet) ∧
    (∀ A : F →L[ℂ] F, A ∈ net rightWedge ↔
      (gamma (observerUnitary L a)).conjStarAlgEquiv A ∈ net (observerChart L a '' rightWedge)) ∧
    ∃ f : H1, f ≠ 0 ∧ f ∈ physicalCanonicalNet.K rightWedge ∧ observerUnitary L a f ≠ 0 ∧
      F1Fecho.FieldWeyl.W (observerUnitary L a f) ∈ net (observerChart L a '' rightWedge) := …
```

### `TGLExt.ClausulaComoResposta` · v412 · 29 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ClausulaComoResposta.lean)

> A proposal names a complete valuation. A negative reply contains one
> original pending clause, with its literals and signs. The protocol counts
> proposal calls and transmitted clause letters. Its bounds exclude the cost
> of producing a proposal or certifying unsatisfiability of the left block.

**abbrev** `Codex.ClauseReply.Assignment`

```lean
abbrev Assignment (n : Nat) := Fin n → Bool
```

**abbrev** `Codex.ClauseReply.Proposer`

```lean
abbrev Proposer (n : Nat) := CNF n → Option (Assignment n)
```

**def** `Codex.ClauseReply.inspect`

> Return the violated clause and the remaining pending list in its
> original order. Equal occurrences are allowed; exactly one is removed.

```lean
def inspect (x : Assignment n) : CNF n → Option (Clausula n × CNF n)
  | [] => none
  | c :: q =>
    if satisfeita c x then
      (inspect x q).map (fun (d, rest) => (d, c :: rest))
    else some (c, q)
```

**theorem** `Codex.ClauseReply.inspect_none` (proof elided · prova elidida)

```lean
theorem inspect_none (x : Assignment n) (q : CNF n) :
    inspect x q = none ↔ passes q x = true := …
```

**theorem** `Codex.ClauseReply.inspect_some` (proof elided · prova elidida)

```lean
theorem inspect_some {x : Assignment n} {q : CNF n} {c : Clausula n} {rest : CNF n}
    (h : inspect x q = some (c, rest)) :
    satisfeita c x = false ∧ ∃ a b, q = a ++ c :: b ∧ rest = a ++ b := …
```

**theorem** `Codex.ClauseReply.transfer_models` (proof elided · prova elidida)

> Every complete valuation has exactly the same joint verdict after a transfer.

```lean
theorem transfer_models (left : CNF n) {x : Assignment n} {q : CNF n}
    {c : Clausula n} {rest : CNF n} (h : inspect x q = some (c, rest))
    (y : Assignment n) :
    passes ((c :: left) ++ rest) y = passes (left ++ q) y := …
```

**theorem** `Codex.ClauseReply.learned_cannot_fail` (proof elided · prova elidida)

> Every subsequent admissible proposal satisfies any clause retained on the left.

```lean
theorem learned_cannot_fail {c : Clausula n} {left q : CNF n}
    {y : Assignment n} (hc : c ∈ left) (hy : passes left y = true) (rest : CNF n) :
    inspect y q ≠ some (c, rest) := …
```

**structure** `Codex.ClauseReply.Exact`

```lean
structure Exact (propose : Proposer n) : Prop where
  sound : ∀ l x, propose l = some x → passes l x = true
  complete : ∀ l, propose l = none → ¬ SAT l
```

**inductive** `Codex.ClauseReply.Verdict`

```lean
inductive Verdict (n : Nat) where
  | found (x : Assignment n)
  | unsat
  | exhausted
```

**structure** `Codex.ClauseReply.Report`

```lean
structure Report (n : Nat) where
  result : Verdict n
  replies : CNF n
  calls : Nat
```

**def** `Codex.ClauseReply.learned`

```lean
def learned (c : Clausula n) (r : Report n) : Report n :=
  ⟨r.result, c :: r.replies, r.calls + 1⟩
```

**def** `Codex.ClauseReply.run`

```lean
def run (propose : Proposer n) : Nat → CNF n → CNF n → Report n
  | 0, _, _ => ⟨.exhausted, [], 0⟩
  | fuel+1, left, q =>
    match propose left with
    | none => ⟨.unsat, [], 1⟩
    | some x =>
      match inspect x q with
      | none => ⟨.found x, [], 1⟩
      | some (c, rest) => learned c (run propose fuel (c :: left) rest)
```

**def** `Codex.ClauseReply.Correct`

```lean
def Correct (f : CNF n) : Verdict n → Prop
  | .found x => passes f x = true
  | .unsat => ¬ SAT f
  | .exhausted => False
```

**theorem** `Codex.ClauseReply.transport` (proof elided · prova elidida)

```lean
private theorem transport {left q rest : CNF n} {x : Assignment n} {c : Clausula n}
    (h : inspect x q = some (c, rest)) (v : Verdict n) :
    Correct ((c :: left) ++ rest) v ↔ Correct (left ++ q) v := …
```

**theorem** `Codex.ClauseReply.run_correct` (proof elided · prova elidida)

> Fuel strictly larger than the pending length covers every terminal call.
> Calls include the last proposal, whether it yields a model or reports UNSAT.

```lean
theorem run_correct (propose : Proposer n) (hp : Exact propose) (fuel : Nat)
    (left q : CNF n) (enough : q.length < fuel) :
    Correct (left ++ q) (run propose fuel left q).result ∧
    (run propose fuel left q).calls = (run propose fuel left q).replies.length + 1 := …
```

**theorem** `Codex.ClauseReply.reply_bounds` (proof elided · prova elidida)

> Each structural resource is bounded even if the caller stops early
> or supplies a poor proposer. The clause payload uses its original unary spelling.

```lean
theorem reply_bounds (propose : Proposer n) (fuel : Nat) (left q : CNF n) :
    (run propose fuel left q).replies.length ≤ q.length ∧
    (original (run propose fuel left q).replies).length ≤ (original q).length := …
```

**theorem** `Codex.ClauseReply.distinct_replies` (proof elided · prova elidida)

> Duplicate clauses on the right cannot induce duplicate replies, even
> if the two occurrences carry different list positions.

```lean
theorem distinct_replies (propose : Proposer n)
    (sound : ∀ l x, propose l = some x → passes l x = true) (fuel : Nat)
    (left q : CNF n) :
    (run propose fuel left q).replies.Nodup ∧
    ∀ d ∈ (run propose fuel left q).replies, d ∉ left := …
```

**def** `Codex.ClauseReply.protocol`

```lean
def protocol (propose : Proposer n) (left q : CNF n) : Report n :=
  run propose (q.length + 1) left q
```

**theorem** `Codex.ClauseReply.model_iff_sat` (proof elided · prova elidida)

```lean
theorem model_iff_sat (propose : Proposer n) (hp : Exact propose) (left q : CNF n) :
    (∃ x, (protocol propose left q).result = .found x) ↔ SAT (left ++ q) := …
```

**theorem** `Codex.ClauseReply.call_bound` (proof elided · prova elidida)

```lean
theorem call_bound (propose : Proposer n) (hp : Exact propose) (left q : CNF n) :
    (protocol propose left q).calls ≤ q.length + 1 := …
```

**def** `Codex.ClauseReply.enumerateProposer`

> Finite reference implementation. The table can have exponential length;
> its per-proposal construction/search is outside the communication bounds.

```lean
def enumerateProposer (n : Nat) : Proposer n :=
  fun p => (IALD.CadeiasDeBolsas.rows n).find? (passes p)
```

**theorem** `Codex.ClauseReply.enumerate_exact` (proof elided · prova elidida)

```lean
theorem enumerate_exact : Exact (enumerateProposer n) := …
```

**theorem** `Codex.ClauseReply.pairs_length` (proof elided · prova elidida)

```lean
private theorem pairs_length {α β : Type} (f g : α → β) (xs : List α) :
    (xs.flatMap (fun x => [f x, g x])).length = xs.length * 2 := …
```

**theorem** `Codex.ClauseReply.proposal_table_length` (proof elided · prova elidida)

```lean
theorem proposal_table_length (k : Nat) : (IALD.CadeiasDeBolsas.rows k).length = 2^k := …
```

**def** `Codex.ClauseReply.unitClause`

> Every rejected valuation for this one positive unit has a unique
> arbitrary tail. Thus a single reply can exclude exactly two to the k names.

```lean
def unitClause (k : Nat) : Clausula (k+1) := [⟨0, true⟩]
```

**theorem** `Codex.ClauseReply.unit_value` (proof elided · prova elidida)

```lean
private theorem unit_value {k : Nat} (x : Assignment (k+1)) :
    satisfeita (unitClause k) x = x 0 := …
```

**theorem** `Codex.ClauseReply.unit_reply` (proof elided · prova elidida)

```lean
theorem unit_reply {k : Nat} (x : Assignment (k+1)) :
    inspect x [unitClause k] = some (unitClause k, []) ↔ x 0 = false := …
```

**def** `Codex.ClauseReply.rejectedUnitEquiv`

```lean
def rejectedUnitEquiv (k : Nat) :
    {x : Assignment (k+1) // satisfeita (unitClause k) x = false} ≃ Assignment k where
  toFun x i := x.val i.succ
  invFun tail := ⟨Fin.cases false tail, by rw [unit_value]; rfl⟩
  left_inv x := by
    apply Subtype.ext
    funext j
    cases j using Fin.cases with
    | zero =>
      have hz : x.val 0 = false := (unit_value x.val).symm.trans x.property
      exact hz.symm
    | succ i => rfl
  right_inv t := rfl
```

**theorem** `Codex.ClauseReply.names_rejected_by_unit` (proof elided · prova elidida)

```lean
theorem names_rejected_by_unit (k : Nat) :
    Fintype.card {x : Assignment (k+1) // satisfeita (unitClause k) x = false} = 2^k := …
```


import TGLExt.OSentidoConstroiONome

set_option autoImplicit false

/-!
# Autorredução diretamente na fita

A máquina copia uma cláusula para uma pilha, percorre essa cópia de trás para
a frente e escreve a cláusula rebaixada em uma segunda pilha. Nessa leitura
reversa, os ticks vêm antes do marcador: o primeiro tick pode ser apagado sem
lookahead. Um marcador sem ticks atualiza o teste de satisfação da cláusula.
Ao final, a cláusula transformada é apagada ou transferida ao arquivo, conforme
esse teste. A última fase reverte o arquivo para a pilha de saída.
-/

namespace Fronteira418

open Turing Turing.TM2.Stmt
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OSentidoConstroiONome

private abbrev Clausula := List (ℕ × Bool)
private abbrev Formula := List Clausula

/-- Entrada, saída, arquivo reverso, cláusula crua e cláusula transformada. -/
inductive FixaTape where
  | input | output | archive | clause | spare
  deriving DecidableEq, Fintype

/-- `seen` marca que já foi apagado o primeiro tick do literal corrente. -/
inductive FixaPhase where
  | copy
  | copyDispatch (x : Option Simbolo)
  | transform (seen hit : Bool)
  | transformDispatch (seen hit : Bool) (x : Option Simbolo)
  | wipe
  | commit
  | finish
  deriving DecidableEq, Fintype

private abbrev Stmt := TM2.Stmt (fun (_ : FixaTape) => Simbolo) FixaPhase (Option Simbolo)

/-- Toda fronteira de fase tem registrador vazio. -/
private def next (q : FixaPhase) : Stmt :=
  load (fun _ => none) (goto fun _ => q)

/-- A máquina concreta da autorredução por um bit. -/
def fixaMachine (b : Bool) : FinTM2 where
  K := FixaTape
  k₀ := .input
  k₁ := .output
  Γ := fun _ => Simbolo
  Γk₀Fin := inferInstanceAs (Fintype Simbolo)
  Λ := FixaPhase
  main := .copy
  σ := Option Simbolo
  initialState := none
  m
    | .copy =>
        pop .input (fun _ s => s) (goto fun r => .copyDispatch r)
    | .copyDispatch (some .fimC) =>
        push .clause (fun _ => .fimC) (next (.transform false false))
    | .copyDispatch (some .fimF) =>
        push .archive (fun _ => .fimF) (next .copy)
    | .copyDispatch (some .sep) =>
        push .archive (fun _ => .sep) (next .finish)
    | .copyDispatch (some s) =>
        push .clause (fun _ => s) (next .copy)
    | .copyDispatch none => halt
    | .transform seen hit =>
        pop .clause (fun _ s => s)
          (branch Option.isSome
            (goto fun r => .transformDispatch seen hit r)
            (next (if hit then .wipe else .commit)))
    | .transformDispatch _ hit (some .fimC) =>
        push .spare (fun _ => .fimC) (next (.transform false hit))
    | .transformDispatch false hit (some .tick) =>
        next (.transform true hit)
    | .transformDispatch true hit (some .tick) =>
        push .spare (fun _ => .tick) (next (.transform true hit))
    | .transformDispatch false hit (some .litT) =>
        next (.transform false (hit || (true == b)))
    | .transformDispatch false hit (some .litF) =>
        next (.transform false (hit || (false == b)))
    | .transformDispatch true hit (some .litT) =>
        push .spare (fun _ => .litT) (next (.transform false hit))
    | .transformDispatch true hit (some .litF) =>
        push .spare (fun _ => .litF) (next (.transform false hit))
    | .transformDispatch seen hit (some _) =>
        next (.transform seen hit)
    | .transformDispatch _ _ none => halt
    | .wipe =>
        pop .spare (fun _ s => s)
          (branch Option.isSome (next .wipe) (next .copy))
    | .commit =>
        pop .spare (fun _ s => s)
          (branch Option.isSome
            (push .archive (fun r => r.getD .sep) (next .commit))
            (next .copy))
    | .finish =>
        pop .archive (fun _ s => s)
          (branch Option.isSome
            (push .output (fun r => r.getD .sep) (next .finish)) halt)

private abbrev Cfg := TM2.Cfg (fun (_ : FixaTape) => Simbolo) FixaPhase (Option Simbolo)

private def tapes (w o a c s : List Simbolo) : (k : FixaTape) → List Simbolo
  | .input => w
  | .output => o
  | .archive => a
  | .clause => c
  | .spare => s

private def cfg (q : Option FixaPhase) (r : Option Simbolo)
    (w o a c s : List Simbolo) : Cfg :=
  ⟨q, r, tapes w o a c s⟩

private def tick (b : Bool) (q : Option Cfg) : Option Cfg := q.bind (fixaMachine b).step

private theorem init_cfg (b : Bool) (w : List Simbolo) :
    initList (fixaMachine b) w = cfg (some .copy) none w [] [] [] [] := by
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem halt_cfg (b : Bool) (w : List Simbolo) :
    haltList (fixaMachine b) w = cfg none none [] w [] [] [] := by
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_copy (b : Bool) (x : Simbolo) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some .copy) none (x :: w) o a c s) =
      some (cfg (some (.copyDispatch (some x))) (some x) w o a c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_copy_tick (b : Bool) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some (.copyDispatch (some .tick))) (some .tick) w o a c s) =
      some (cfg (some .copy) none w o a (.tick :: c) s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_copy_litT (b : Bool) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some (.copyDispatch (some .litT))) (some .litT) w o a c s) =
      some (cfg (some .copy) none w o a (.litT :: c) s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_copy_litF (b : Bool) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some (.copyDispatch (some .litF))) (some .litF) w o a c s) =
      some (cfg (some .copy) none w o a (.litF :: c) s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_copy_fimC (b : Bool) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some (.copyDispatch (some .fimC))) (some .fimC) w o a c s) =
      some (cfg (some (.transform false false)) none w o a (.fimC :: c) s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_copy_fimF (b : Bool) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some (.copyDispatch (some .fimF))) (some .fimF) w o a c s) =
      some (cfg (some .copy) none w o (.fimF :: a) c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_copy_sep (b : Bool) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some (.copyDispatch (some .sep))) (some .sep) w o a c s) =
      some (cfg (some .finish) none w o (.sep :: a) c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_transform_pop (b : Bool) (seen hit : Bool) (x : Simbolo)
    (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some (.transform seen hit)) none w o a (x :: c) s) =
      some (cfg (some (.transformDispatch seen hit (some x))) (some x) w o a c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem tick_transform_pop (b : Bool) (seen hit : Bool) (x : Simbolo)
    (w o a c s : List Simbolo) :
    tick b (some (cfg (some (.transform seen hit)) none w o a (x :: c) s)) =
      some (cfg (some (.transformDispatch seen hit (some x))) (some x) w o a c s) := by
  unfold tick
  exact step_transform_pop b seen hit x w o a c s

private theorem step_transform_empty_false (b : Bool) (seen : Bool)
    (w o a s : List Simbolo) :
    (fixaMachine b).step (cfg (some (.transform seen false)) none w o a [] s) =
      some (cfg (some .commit) none w o a [] s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_transform_empty_true (b : Bool) (seen : Bool)
    (w o a s : List Simbolo) :
    (fixaMachine b).step (cfg (some (.transform seen true)) none w o a [] s) =
      some (cfg (some .wipe) none w o a [] s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_transform_fimC (b : Bool) (hit : Bool)
    (w o a c s : List Simbolo) :
    (fixaMachine b).step
      (cfg (some (.transformDispatch false hit (some .fimC))) (some .fimC) w o a c s) =
      some (cfg (some (.transform false hit)) none w o a c (.fimC :: s)) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_transform_first_tick (b : Bool) (hit : Bool)
    (w o a c s : List Simbolo) :
    (fixaMachine b).step
      (cfg (some (.transformDispatch false hit (some .tick))) (some .tick) w o a c s) =
      some (cfg (some (.transform true hit)) none w o a c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_transform_more_tick (b : Bool) (hit : Bool)
    (w o a c s : List Simbolo) :
    (fixaMachine b).step
      (cfg (some (.transformDispatch true hit (some .tick))) (some .tick) w o a c s) =
      some (cfg (some (.transform true hit)) none w o a c (.tick :: s)) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_transform_zero_T (b : Bool) (hit : Bool)
    (w o a c s : List Simbolo) :
    (fixaMachine b).step
      (cfg (some (.transformDispatch false hit (some .litT))) (some .litT) w o a c s) =
      some (cfg (some (.transform false (hit || (true == b)))) none w o a c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_transform_zero_F (b : Bool) (hit : Bool)
    (w o a c s : List Simbolo) :
    (fixaMachine b).step
      (cfg (some (.transformDispatch false hit (some .litF))) (some .litF) w o a c s) =
      some (cfg (some (.transform false (hit || (false == b)))) none w o a c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_transform_nonzero_T (b : Bool) (hit : Bool)
    (w o a c s : List Simbolo) :
    (fixaMachine b).step
      (cfg (some (.transformDispatch true hit (some .litT))) (some .litT) w o a c s) =
      some (cfg (some (.transform false hit)) none w o a c (.litT :: s)) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_transform_nonzero_F (b : Bool) (hit : Bool)
    (w o a c s : List Simbolo) :
    (fixaMachine b).step
      (cfg (some (.transformDispatch true hit (some .litF))) (some .litF) w o a c s) =
      some (cfg (some (.transform false hit)) none w o a c (.litF :: s)) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_wipe_cell (b : Bool) (x : Simbolo) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some .wipe) none w o a c (x :: s)) =
      some (cfg (some .wipe) none w o a c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_wipe_empty (b : Bool) (w o a c : List Simbolo) :
    (fixaMachine b).step (cfg (some .wipe) none w o a c []) =
      some (cfg (some .copy) none w o a c []) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_commit_cell (b : Bool) (x : Simbolo) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some .commit) none w o a c (x :: s)) =
      some (cfg (some .commit) none w o (x :: a) c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_commit_empty (b : Bool) (w o a c : List Simbolo) :
    (fixaMachine b).step (cfg (some .commit) none w o a c []) =
      some (cfg (some .copy) none w o a c []) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_finish_cell (b : Bool) (x : Simbolo) (w o a c s : List Simbolo) :
    (fixaMachine b).step (cfg (some .finish) none w o (x :: a) c s) =
      some (cfg (some .finish) none w (x :: o) a c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem step_finish_empty (b : Bool) (w o c s : List Simbolo) :
    (fixaMachine b).step (cfg (some .finish) none w o [] c s) =
      some (cfg none none w o [] c s) := by
  apply congrArg some
  apply (TM2.Cfg.mk.injEq ..).mpr
  refine ⟨rfl, rfl, funext ?_⟩
  intro k
  cases k <;> rfl

private theorem tick_some (b : Bool) (c : Cfg) :
    tick b (some c) = (fixaMachine b).step c := rfl

private def revLiteral (p : ℕ × Bool) : List Simbolo := (codificaLiteral p).reverse

private def atinge (b : Bool) (C : Clausula) : Bool :=
  C.any fun p => p.1 == 0 && p.2 == b

private def hitLiteral (b : Bool) (p : ℕ × Bool) : Bool :=
  p.1 == 0 && p.2 == b

private theorem literal_data (p : ℕ × Bool) :
    ∀ x ∈ codificaLiteral p, x = .tick ∨ x = .litT ∨ x = .litF := by
  rcases p with ⟨k, s⟩
  intro x hx
  cases s with
  | false =>
      simp [codificaLiteral] at hx
      rcases hx with rfl | ⟨_, rfl⟩
      · exact Or.inr (Or.inr rfl)
      · exact Or.inl rfl
  | true =>
      simp [codificaLiteral] at hx
      rcases hx with rfl | ⟨_, rfl⟩
      · exact Or.inr (Or.inl rfl)
      · exact Or.inl rfl

private theorem literals_data (C : Clausula) :
    ∀ x ∈ C.flatMap codificaLiteral, x = .tick ∨ x = .litT ∨ x = .litF := by
  intro x hx
  obtain ⟨p, _, hp⟩ := List.mem_flatMap.mp hx
  exact literal_data p x hp

private theorem copy_data_run (b : Bool) (xs : List Simbolo)
    (hx : ∀ x ∈ xs, x = .tick ∨ x = .litT ∨ x = .litF)
    (w o a c s : List Simbolo) :
    (tick b)^[2 * xs.length]
      (some (cfg (some .copy) none (xs ++ w) o a c s)) =
      some (cfg (some .copy) none w o a (xs.reverse ++ c) s) := by
  induction xs generalizing c with
  | nil => rfl
  | cons x xs ih =>
      have htail : ∀ y ∈ xs, y = .tick ∨ y = .litT ∨ y = .litF :=
        fun y hy => hx y (List.mem_cons_of_mem x hy)
      have hhead := hx x List.mem_cons_self
      rcases hhead with rfl | rfl | rfl
      · rw [List.length_cons,
          show 2 * (xs.length + 1) = 2 * xs.length + 1 + 1 by omega,
          Function.iterate_succ_apply]
        have first : tick b (some (cfg (some .copy) none (.tick :: xs ++ w) o a c s)) =
            some (cfg (some (.copyDispatch (some .tick))) (some .tick) (xs ++ w) o a c s) :=
          step_copy b .tick (xs ++ w) o a c s
        rw [first, Function.iterate_succ_apply]
        have second : tick b
            (some (cfg (some (.copyDispatch (some .tick))) (some .tick) (xs ++ w) o a c s)) =
            some (cfg (some .copy) none (xs ++ w) o a (.tick :: c) s) :=
          step_copy_tick b (xs ++ w) o a c s
        rw [second]
        simpa only [List.reverse_cons, List.append_assoc, List.singleton_append] using
          ih htail (.tick :: c)
      · rw [List.length_cons,
          show 2 * (xs.length + 1) = 2 * xs.length + 1 + 1 by omega,
          Function.iterate_succ_apply]
        have first : tick b (some (cfg (some .copy) none (.litT :: xs ++ w) o a c s)) =
            some (cfg (some (.copyDispatch (some .litT))) (some .litT) (xs ++ w) o a c s) :=
          step_copy b .litT (xs ++ w) o a c s
        rw [first, Function.iterate_succ_apply]
        have second : tick b
            (some (cfg (some (.copyDispatch (some .litT))) (some .litT) (xs ++ w) o a c s)) =
            some (cfg (some .copy) none (xs ++ w) o a (.litT :: c) s) :=
          step_copy_litT b (xs ++ w) o a c s
        rw [second]
        simpa only [List.reverse_cons, List.append_assoc, List.singleton_append] using
          ih htail (.litT :: c)
      · rw [List.length_cons,
          show 2 * (xs.length + 1) = 2 * xs.length + 1 + 1 by omega,
          Function.iterate_succ_apply]
        have first : tick b (some (cfg (some .copy) none (.litF :: xs ++ w) o a c s)) =
            some (cfg (some (.copyDispatch (some .litF))) (some .litF) (xs ++ w) o a c s) :=
          step_copy b .litF (xs ++ w) o a c s
        rw [first, Function.iterate_succ_apply]
        have second : tick b
            (some (cfg (some (.copyDispatch (some .litF))) (some .litF) (xs ++ w) o a c s)) =
            some (cfg (some .copy) none (xs ++ w) o a (.litF :: c) s) :=
          step_copy_litF b (xs ++ w) o a c s
        rw [second]
        simpa only [List.reverse_cons, List.append_assoc, List.singleton_append] using
          ih htail (.litF :: c)

private theorem copy_clause_run (b : Bool) (C : Clausula) (w o a c s : List Simbolo) :
    (tick b)^[2 * (codificaClausula C).length]
      (some (cfg (some .copy) none (codificaClausula C ++ w) o a c s)) =
      some (cfg (some (.transform false false)) none w o a
        ((codificaClausula C).reverse ++ c) s) := by
  have hcopy := copy_data_run b (C.flatMap codificaLiteral) (literals_data C)
    (.fimC :: w) o a c s
  unfold codificaClausula
  rw [List.length_append, List.length_singleton, List.append_assoc, List.singleton_append]
  rw [show 2 * ((C.flatMap codificaLiteral).length + 1) =
      2 + 2 * (C.flatMap codificaLiteral).length by omega,
    Function.iterate_add_apply, hcopy]
  have first : tick b
      (some (cfg (some .copy) none (.fimC :: w) o a
        ((C.flatMap codificaLiteral).reverse ++ c) s)) =
      some (cfg (some (.copyDispatch (some .fimC))) (some .fimC) w o a
        ((C.flatMap codificaLiteral).reverse ++ c) s) :=
    step_copy b .fimC w o a ((C.flatMap codificaLiteral).reverse ++ c) s
  rw [show 2 = 1 + 1 by omega, Function.iterate_succ_apply, first]
  have second : tick b
      (some (cfg (some (.copyDispatch (some .fimC))) (some .fimC) w o a
        ((C.flatMap codificaLiteral).reverse ++ c) s)) =
      some (cfg (some (.transform false false)) none w o a
        (.fimC :: (C.flatMap codificaLiteral).reverse ++ c) s) :=
    step_copy_fimC b w o a ((C.flatMap codificaLiteral).reverse ++ c) s
  rw [Function.iterate_succ_apply, second]
  simp only [List.reverse_append, List.reverse_singleton, List.singleton_append]
  rfl

private theorem wipe_run (b : Bool) (z : List Simbolo) (w o a c : List Simbolo) :
    (tick b)^[z.length + 1] (some (cfg (some .wipe) none w o a c z)) =
      some (cfg (some .copy) none w o a c []) := by
  induction z with
  | nil => exact step_wipe_empty b w o a c
  | cons x z ih =>
      rw [List.length_cons, Function.iterate_succ_apply, tick_some, step_wipe_cell]
      exact ih

private theorem commit_run (b : Bool) (z : List Simbolo) (w o a c : List Simbolo) :
    (tick b)^[z.length + 1] (some (cfg (some .commit) none w o a c z)) =
      some (cfg (some .copy) none w o (z.reverse ++ a) c []) := by
  induction z generalizing a with
  | nil => exact step_commit_empty b w o a c
  | cons x z ih =>
      rw [List.length_cons, Function.iterate_succ_apply]
      have first : tick b (some (cfg (some .commit) none w o a c (x :: z))) =
          some (cfg (some .commit) none w o (x :: a) c z) :=
        step_commit_cell b x w o a c z
      rw [first, List.reverse_cons, List.append_assoc]
      exact ih (x :: a)

private theorem finish_run (b : Bool) (z : List Simbolo) (w o c s : List Simbolo) :
    (tick b)^[z.length + 1] (some (cfg (some .finish) none w o z c s)) =
      some (cfg none none w (z.reverse ++ o) [] c s) := by
  induction z generalizing o with
  | nil => exact step_finish_empty b w o c s
  | cons x z ih =>
      rw [List.length_cons, Function.iterate_succ_apply]
      have first : tick b (some (cfg (some .finish) none w o (x :: z) c s)) =
          some (cfg (some .finish) none w (x :: o) z c s) :=
        step_finish_cell b x w o z c s
      rw [first, List.reverse_cons, List.append_assoc]
      exact ih (x :: o)

private theorem tick_replicate_cons (k : ℕ) (s : List Simbolo) :
    List.replicate k .tick ++ .tick :: s = .tick :: (List.replicate k .tick ++ s) := by
  induction k with
  | zero => rfl
  | succ k ih =>
      simp only [List.replicate_succ, List.cons_append]
      exact congrArg (List.cons .tick) ih

private theorem transform_more_tick_two (b : Bool) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2]
      (some (cfg (some (.transform true hit)) none w o a (.tick :: rest) s)) =
      some (cfg (some (.transform true hit)) none w o a rest (.tick :: s)) := by
  rw [show 2 = 1 + 1 by omega, Function.iterate_succ_apply, tick_transform_pop,
    Function.iterate_succ_apply]
  exact step_transform_more_tick b hit w o a rest s

private theorem transform_first_tick_two (b : Bool) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2]
      (some (cfg (some (.transform false hit)) none w o a (.tick :: rest) s)) =
      some (cfg (some (.transform true hit)) none w o a rest s) := by
  rw [show 2 = 1 + 1 by omega, Function.iterate_succ_apply, tick_transform_pop,
    Function.iterate_succ_apply]
  exact step_transform_first_tick b hit w o a rest s

private theorem transform_nonzero_T_two (b : Bool) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2]
      (some (cfg (some (.transform true hit)) none w o a (.litT :: rest) s)) =
      some (cfg (some (.transform false hit)) none w o a rest (.litT :: s)) := by
  rw [show 2 = 1 + 1 by omega, Function.iterate_succ_apply, tick_transform_pop,
    Function.iterate_succ_apply]
  exact step_transform_nonzero_T b hit w o a rest s

private theorem transform_nonzero_F_two (b : Bool) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2]
      (some (cfg (some (.transform true hit)) none w o a (.litF :: rest) s)) =
      some (cfg (some (.transform false hit)) none w o a rest (.litF :: s)) := by
  rw [show 2 = 1 + 1 by omega, Function.iterate_succ_apply, tick_transform_pop,
    Function.iterate_succ_apply]
  exact step_transform_nonzero_F b hit w o a rest s

private theorem transform_ticks_run (b : Bool) (k : ℕ) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2 * k]
      (some (cfg (some (.transform true hit)) none w o a
        (List.replicate k .tick ++ rest) s)) =
      some (cfg (some (.transform true hit)) none w o a rest
        (List.replicate k .tick ++ s)) := by
  induction k generalizing s with
  | zero => rfl
  | succ k ih =>
      rw [List.replicate_succ, List.cons_append,
        show 2 * (k + 1) = 2 * k + 2 by omega,
        Function.iterate_add_apply, transform_more_tick_two, List.cons_append,
        ← tick_replicate_cons]
      exact ih (.tick :: s)

private theorem transform_zero_T_run (b : Bool) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2]
      (some (cfg (some (.transform false hit)) none w o a (.litT :: rest) s)) =
      some (cfg (some (.transform false (hit || (true == b)))) none w o a rest s) := by
  have first : tick b (some (cfg (some (.transform false hit)) none w o a (.litT :: rest) s)) =
      some (cfg (some (.transformDispatch false hit (some .litT))) (some .litT) w o a rest s) := tick_transform_pop b false hit .litT w o a rest s
  rw [show 2 = 1 + 1 by omega, Function.iterate_succ_apply, first]
  have second : tick b
      (some (cfg (some (.transformDispatch false hit (some .litT))) (some .litT) w o a rest s)) =
      some (cfg (some (.transform false (hit || (true == b)))) none w o a rest s) :=
    step_transform_zero_T b hit w o a rest s
  rw [Function.iterate_succ_apply, second]
  rfl

private theorem transform_zero_F_run (b : Bool) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2]
      (some (cfg (some (.transform false hit)) none w o a (.litF :: rest) s)) =
      some (cfg (some (.transform false (hit || (false == b)))) none w o a rest s) := by
  have first : tick b (some (cfg (some (.transform false hit)) none w o a (.litF :: rest) s)) =
      some (cfg (some (.transformDispatch false hit (some .litF))) (some .litF) w o a rest s) := tick_transform_pop b false hit .litF w o a rest s
  rw [show 2 = 1 + 1 by omega, Function.iterate_succ_apply, first]
  have second : tick b
      (some (cfg (some (.transformDispatch false hit (some .litF))) (some .litF) w o a rest s)) =
      some (cfg (some (.transform false (hit || (false == b)))) none w o a rest s) :=
    step_transform_zero_F b hit w o a rest s
  rw [Function.iterate_succ_apply, second]
  rfl

private theorem transform_succ_T_run (b : Bool) (k : ℕ) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2 * (k + 2)]
      (some (cfg (some (.transform false hit)) none w o a
        (List.replicate (k + 1) .tick ++ .litT :: rest) s)) =
      some (cfg (some (.transform false hit)) none w o a rest
        (.litT :: (List.replicate k .tick ++ s))) := by
  rw [List.replicate_succ, List.cons_append,
    show 2 * (k + 2) = 2 + (2 * k + 2) by omega,
    Function.iterate_add_apply, Function.iterate_add_apply,
    transform_first_tick_two, transform_ticks_run, transform_nonzero_T_two]

private theorem transform_succ_F_run (b : Bool) (k : ℕ) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2 * (k + 2)]
      (some (cfg (some (.transform false hit)) none w o a
        (List.replicate (k + 1) .tick ++ .litF :: rest) s)) =
      some (cfg (some (.transform false hit)) none w o a rest
        (.litF :: (List.replicate k .tick ++ s))) := by
  rw [List.replicate_succ, List.cons_append,
    show 2 * (k + 2) = 2 + (2 * k + 2) by omega,
    Function.iterate_add_apply, Function.iterate_add_apply,
    transform_first_tick_two, transform_ticks_run, transform_nonzero_F_two]

private theorem transform_literal_run (b : Bool) (p : ℕ × Bool) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2 * (revLiteral p).length]
      (some (cfg (some (.transform false hit)) none w o a (revLiteral p ++ rest) s)) =
      some (cfg (some (.transform false (hit || hitLiteral b p))) none w o a rest
        ((fixaC [p]).flatMap codificaLiteral ++ s)) := by
  rcases p with ⟨k, sign⟩
  cases k with
  | zero =>
      cases sign with
      | false => simpa [revLiteral, codificaLiteral, hitLiteral, fixaC] using
          transform_zero_F_run b hit w o a rest s
      | true => simpa [revLiteral, codificaLiteral, hitLiteral, fixaC] using
          transform_zero_T_run b hit w o a rest s
  | succ k =>
      cases sign with
      | false => simpa [revLiteral, codificaLiteral, hitLiteral, fixaC] using
          transform_succ_F_run b k hit w o a rest s
      | true => simpa [revLiteral, codificaLiteral, hitLiteral, fixaC] using
          transform_succ_T_run b k hit w o a rest s

private theorem fixaC_append (A B : Clausula) :
    fixaC (A ++ B) = fixaC A ++ fixaC B := by
  induction A with
  | nil => rfl
  | cons p A ih =>
      rcases p with ⟨k, s⟩
      cases k <;> simp [fixaC, ih]

private theorem atinge_reverse (b : Bool) (C : Clausula) :
    atinge b C.reverse = atinge b C := by
  simp [atinge]

private theorem transform_literals_run (b : Bool) (ps : Clausula) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2 * (ps.flatMap revLiteral).length]
      (some (cfg (some (.transform false hit)) none w o a (ps.flatMap revLiteral ++ rest) s)) =
      some (cfg (some (.transform false (hit || atinge b ps))) none w o a rest
        ((fixaC ps.reverse).flatMap codificaLiteral ++ s)) := by
  induction ps generalizing hit s with
  | nil => simp [atinge, fixaC]
  | cons p ps ih =>
      have first := transform_literal_run b p hit w o a (ps.flatMap revLiteral ++ rest) s
      rw [List.flatMap_cons, List.length_append,
        show 2 * ((revLiteral p).length + (ps.flatMap revLiteral).length) =
          2 * (ps.flatMap revLiteral).length + 2 * (revLiteral p).length by omega,
        Function.iterate_add_apply, List.append_assoc, first]
      rw [ih (hit || hitLiteral b p) ((fixaC [p]).flatMap codificaLiteral ++ s)]
      simp [atinge, hitLiteral, List.reverse_cons, fixaC_append, Bool.or_assoc,
        List.append_assoc]

private theorem transform_reversed_run (b : Bool) (ps : Clausula) (hit : Bool)
    (w o a rest s : List Simbolo) :
    (tick b)^[2 * (1 + (ps.flatMap revLiteral).length)]
      (some (cfg (some (.transform false hit)) none w o a
        (.fimC :: (ps.flatMap revLiteral ++ rest)) s)) =
      some (cfg (some (.transform false (hit || atinge b ps))) none w o a rest
        (codificaClausula (fixaC ps.reverse) ++ s)) := by
  have first : tick b
      (some (cfg (some (.transform false hit)) none w o a
        (.fimC :: (ps.flatMap revLiteral ++ rest)) s)) =
      some (cfg (some (.transformDispatch false hit (some .fimC))) (some .fimC) w o a
        (ps.flatMap revLiteral ++ rest) s) := tick_transform_pop b false hit .fimC w o a (ps.flatMap revLiteral ++ rest) s
  rw [show 2 * (1 + (ps.flatMap revLiteral).length) =
      2 * (ps.flatMap revLiteral).length + 1 + 1 by omega,
    Function.iterate_succ_apply, first]
  have second : tick b
      (some (cfg (some (.transformDispatch false hit (some .fimC))) (some .fimC) w o a
        (ps.flatMap revLiteral ++ rest) s)) =
      some (cfg (some (.transform false hit)) none w o a
        (ps.flatMap revLiteral ++ rest) (.fimC :: s)) :=
    step_transform_fimC b hit w o a (ps.flatMap revLiteral ++ rest) s
  rw [Function.iterate_succ_apply, second, transform_literals_run]
  simp [codificaClausula, List.append_assoc]

private theorem reverse_literals (C : Clausula) :
    (C.flatMap codificaLiteral).reverse = C.reverse.flatMap revLiteral := by
  induction C with
  | nil => rfl
  | cons p C ih =>
      simp [List.reverse_append, revLiteral, ih]

private theorem reverse_clause (C : Clausula) :
    (codificaClausula C).reverse = .fimC :: C.reverse.flatMap revLiteral := by
  simp [codificaClausula, List.reverse_append, reverse_literals]

private theorem tick_copy (b : Bool) (x : Simbolo) (w o a c s : List Simbolo) :
    tick b (some (cfg (some .copy) none (x :: w) o a c s)) =
      some (cfg (some (.copyDispatch (some x))) (some x) w o a c s) := by
  unfold tick
  exact step_copy b x w o a c s

private theorem copy_fimF_two (b : Bool) (w o a c s : List Simbolo) :
    (tick b)^[2] (some (cfg (some .copy) none (.fimF :: w) o a c s)) =
      some (cfg (some .copy) none w o (.fimF :: a) c s) := by
  rw [show 2 = 1 + 1 by omega, Function.iterate_succ_apply, tick_copy,
    Function.iterate_succ_apply]
  exact step_copy_fimF b w o a c s

private theorem copy_sep_two (b : Bool) (w o a c s : List Simbolo) :
    (tick b)^[2] (some (cfg (some .copy) none (.sep :: w) o a c s)) =
      some (cfg (some .finish) none w o (.sep :: a) c s) := by
  rw [show 2 = 1 + 1 by omega, Function.iterate_succ_apply, tick_copy,
    Function.iterate_succ_apply]
  exact step_copy_sep b w o a c s

private theorem suffix_run (b : Bool) (o a : List Simbolo) :
    (tick b)^[4] (some (cfg (some .copy) none [.fimF, .sep] o a [] [])) =
      some (cfg (some .finish) none [] o (.sep :: .fimF :: a) [] []) := by
  rw [show 4 = 2 + 2 by omega, Function.iterate_add_apply, copy_fimF_two, copy_sep_two]

/-- O custo de uma cláusula: duas leituras, o teste final e a pilha transformada. -/
private def clauseSteps (_b : Bool) (C : Clausula) : ℕ :=
  4 * (codificaClausula C).length + (codificaClausula (fixaC C)).length + 2

private theorem clause_cycle_run (b : Bool) (C : Clausula) (w o a : List Simbolo) :
    (tick b)^[clauseSteps b C]
      (some (cfg (some .copy) none (codificaClausula C ++ w) o a [] [])) =
      some (cfg (some .copy) none w o
        (if atinge b C = true then a else (codificaClausula (fixaC C)).reverse ++ a) [] []) := by
  have hlen : 1 + (C.reverse.flatMap revLiteral).length = (codificaClausula C).length := by
    rw [← reverse_literals C]
    simp [codificaClausula, Nat.add_comm]
  have hcopy := copy_clause_run b C w o a [] []
  simp only [List.append_nil] at hcopy
  have htransform := transform_reversed_run b C.reverse false w o a [] []
  rw [hlen] at htransform
  simp only [List.append_nil, List.reverse_reverse, Bool.false_or, atinge_reverse] at htransform
  rw [← reverse_clause C] at htransform
  have hpre : (tick b)^[2 * (codificaClausula C).length + 2 * (codificaClausula C).length]
      (some (cfg (some .copy) none (codificaClausula C ++ w) o a [] [])) =
      some (cfg (some (.transform false (atinge b C))) none w o a []
        (codificaClausula (fixaC C))) := by
    rw [Function.iterate_add_apply, hcopy, htransform]
  by_cases h : atinge b C = true
  · rw [if_pos h]
    have hempty : (tick b)^[1]
        (some (cfg (some (.transform false true)) none w o a []
          (codificaClausula (fixaC C)))) =
        some (cfg (some .wipe) none w o a [] (codificaClausula (fixaC C))) := by
      rw [Function.iterate_one]
      unfold tick
      exact step_transform_empty_true b false w o a (codificaClausula (fixaC C))
    have hbefore : (tick b)^[1 +
        (2 * (codificaClausula C).length + 2 * (codificaClausula C).length)]
        (some (cfg (some .copy) none (codificaClausula C ++ w) o a [] [])) =
        some (cfg (some .wipe) none w o a [] (codificaClausula (fixaC C))) := by
      rw [Function.iterate_add_apply, hpre, h, hempty]
    rw [show clauseSteps b C = (codificaClausula (fixaC C)).length + 1 +
        (1 + (2 * (codificaClausula C).length + 2 * (codificaClausula C).length)) by
          simp only [clauseSteps]
          omega,
      Function.iterate_add_apply, hbefore, wipe_run]
  · have hf : atinge b C = false := Bool.eq_false_iff.mpr h
    rw [if_neg h]
    have hempty : (tick b)^[1]
        (some (cfg (some (.transform false false)) none w o a []
          (codificaClausula (fixaC C)))) =
        some (cfg (some .commit) none w o a [] (codificaClausula (fixaC C))) := by
      rw [Function.iterate_one]
      unfold tick
      exact step_transform_empty_false b false w o a (codificaClausula (fixaC C))
    have hbefore : (tick b)^[1 +
        (2 * (codificaClausula C).length + 2 * (codificaClausula C).length)]
        (some (cfg (some .copy) none (codificaClausula C ++ w) o a [] [])) =
        some (cfg (some .commit) none w o a [] (codificaClausula (fixaC C))) := by
      rw [Function.iterate_add_apply, hpre, hf, hempty]
    rw [show clauseSteps b C = (codificaClausula (fixaC C)).length + 1 +
        (1 + (2 * (codificaClausula C).length + 2 * (codificaClausula C).length)) by
          simp only [clauseSteps]
          omega,
      Function.iterate_add_apply, hbefore, commit_run]

private def clausesSteps (b : Bool) : Formula → ℕ
  | [] => 0
  | C :: f => clauseSteps b C + clausesSteps b f

private def mass (f : Formula) : ℕ := (f.flatMap codificaClausula).length

private theorem formula_clauses_run (b : Bool) (f : Formula) (a : List Simbolo) :
    (tick b)^[clausesSteps b f]
      (some (cfg (some .copy) none (f.flatMap codificaClausula ++ [.fimF, .sep]) [] a [] [])) =
      some (cfg (some .copy) none [.fimF, .sep] []
        (((fixa b f).flatMap codificaClausula).reverse ++ a) [] []) := by
  induction f generalizing a with
  | nil => rfl
  | cons C f ih =>
      rw [List.flatMap_cons, List.append_assoc]
      rw [show clausesSteps b (C :: f) = clausesSteps b f + clauseSteps b C by
        simp only [clausesSteps]
        omega,
        Function.iterate_add_apply, clause_cycle_run]
      by_cases h : atinge b C = true
      · have hcond : (C.any fun p => p.1 == 0 && p.2 == b) = true := by
          simpa only [atinge] using h
        have e : fixa b (C :: f) = fixa b f := by
          simp only [fixa, if_pos hcond]
        rw [if_pos h, e]
        exact ih a
      · have hcond : ¬(C.any fun p => p.1 == 0 && p.2 == b) = true := by
          simpa only [atinge] using h
        have e : fixa b (C :: f) = fixaC C :: fixa b f := by
          simp only [fixa, if_neg hcond]
        rw [if_neg h, e]
        simpa only [List.flatMap_cons, List.reverse_append, List.append_assoc] using
          ih ((codificaClausula (fixaC C)).reverse ++ a)

/-- O relógio exato, incluindo os dois terminadores e a reversão final. -/
private def runSteps (b : Bool) (f : Formula) : ℕ :=
  clausesSteps b f + (codificaSoFormula (fixa b f)).length + 5

private theorem fixa_run (b : Bool) (f : Formula) :
    (tick b)^[runSteps b f]
      (some (initList (fixaMachine b) (codificaSoFormula f))) =
      some (haltList (fixaMachine b) (codificaSoFormula (fixa b f))) := by
  rw [init_cfg, halt_cfg]
  have hclauses := formula_clauses_run b f []
  simp only [List.append_nil] at hclauses
  have hinput : codificaSoFormula f = f.flatMap codificaClausula ++ [.fimF, .sep] := by
    simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits,
      List.append_assoc]
  have hprefix : (tick b)^[4 + clausesSteps b f]
      (some (cfg (some .copy) none (codificaSoFormula f) [] [] [] [])) =
      some (cfg (some .finish) none [] []
        (.sep :: .fimF :: ((fixa b f).flatMap codificaClausula).reverse) [] []) := by
    rw [Function.iterate_add_apply, hinput, hclauses, suffix_run]
  rw [show runSteps b f = (codificaSoFormula (fixa b f)).length + 1 +
      (4 + clausesSteps b f) by
        simp only [runSteps]
        omega,
    Function.iterate_add_apply, hprefix]
  have hlength : (.sep :: .fimF :: ((fixa b f).flatMap codificaClausula).reverse).length =
      (codificaSoFormula (fixa b f)).length := by
    simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits,
      List.length_append, Nat.add_comm]
    omega
  have hfinish := finish_run b (.sep :: .fimF :: ((fixa b f).flatMap codificaClausula).reverse)
    [] [] [] []
  rw [hlength] at hfinish
  have hout : (.sep :: .fimF :: ((fixa b f).flatMap codificaClausula).reverse).reverse ++ [] =
      codificaSoFormula (fixa b f) := by
    simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits, List.append_assoc]
  conv_rhs => rw [← hout]
  exact hfinish

private theorem fixaC_clause_length (C : Clausula) :
    (codificaClausula (fixaC C)).length ≤ (codificaClausula C).length := by
  induction C with
  | nil => exact Nat.le_refl _
  | cons p C ih =>
      rcases p with ⟨k, s⟩
      cases k <;> simp [fixaC, codificaClausula, codificaLiteral] at ih ⊢ <;> omega

private theorem fixa_mass_le (b : Bool) (f : Formula) : mass (fixa b f) ≤ mass f := by
  induction f with
  | nil => exact Nat.le_refl _
  | cons C f ih =>
      have hc := fixaC_clause_length C
      rw [fixa]
      unfold mass at *
      split <;> simp only [List.flatMap_cons, List.length_append] at * <;> omega

private theorem clausesSteps_le (b : Bool) (f : Formula) :
    clausesSteps b f ≤ 7 * mass f := by
  induction f with
  | nil => exact Nat.zero_le _
  | cons C f ih =>
      have hc := fixaC_clause_length C
      have hl : 1 ≤ (codificaClausula C).length := by simp [codificaClausula]
      simp only [clausesSteps, mass, List.flatMap_cons, List.length_append] at *
      unfold clauseSteps
      omega

private theorem runSteps_le (b : Bool) (f : Formula) :
    runSteps b f ≤ (8 * Polynomial.X + 8).eval (codificaSoFormula f).length := by
  have hc := clausesSteps_le b f
  have hm := fixa_mass_le b f
  have hsize (g : Formula) : (codificaSoFormula g).length = mass g + 2 := by
    simp [codificaSoFormula, codificaEntrada, codificaFormula, codificaBits, mass]
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X,
    Polynomial.eval_ofNat]
  rw [runSteps, hsize, hsize]
  omega

/-- Para cada bit, uma `FinTM2` concreta executa `fixa b` em tempo linear. -/
noncomputable def fixaOnTape (b : Bool) :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSoFormula
      (TGLExt.OSentidoConstroiONome.fixa b) where
  tm := fixaMachine b
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 8 * Polynomial.X + 8
  outputsFun := by
    intro f
    change TM2OutputsInTime (fixaMachine b) ((codificaSoFormula f).map id)
      (some ((codificaSoFormula (fixa b f)).map id)) _
    simp only [List.map_id_fun]
    exact ⟨⟨runSteps b f, fixa_run b f⟩, runSteps_le b f⟩

end Fronteira418

#print axioms Fronteira418.fixaOnTape

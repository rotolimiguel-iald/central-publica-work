import TGLExt.PonteCookLevin

set_option autoImplicit false

namespace GoalPNP.CertificateProjection

open Turing Turing.TM2.Stmt TGLExt.PonteCookLevin

variable {Γ : Type} [Fintype Γ] [DecidableEq Γ] (sep : Γ)

private abbrev Phase := Option Bool
private abbrev scan : Phase := none
private abbrev discard : Phase := some false
private abbrev restore : Phase := some true
private abbrev Statement (γ : Type) := TM2.Stmt (fun _ : Bool => γ) Phase (Option γ)

private def next (l : Phase) : Statement Γ := load (fun _ => none) (goto fun _ => l)

/-- Save the prefix, consume the entire certificate, then restore the input word. -/
def machine : FinTM2 where
  K := Bool
  k₀ := false
  k₁ := false
  Γ := fun _ => Γ
  Λ := Phase
  main := scan
  σ := Option Γ
  initialState := none
  m
    | none => pop false (fun _ s => s) (branch Option.isSome
        (branch (fun s => decide (s.getD sep = sep)) (next discard)
          (push true (fun s => s.getD sep) (next scan)))
        (next restore))
    | some false => pop false (fun _ s => s)
        (branch Option.isSome (next discard) (next restore))
    | some true => pop true (fun _ s => s) (branch Option.isSome
        (push false (fun s => s.getD sep) (next restore)) halt)

private abbrev Config (γ : Type) := TM2.Cfg (fun _ : Bool => γ) Phase (Option γ)
private def cfg (l : Option Phase) (w a : List Γ) : Config Γ :=
  ⟨l, none, fun k => cond k a w⟩

private theorem scan_cell {x : Γ} (hx : x ≠ sep) (w a : List Γ) :
    (machine sep).step (cfg (some scan) (x :: w) a) = some (cfg (some scan) w (x :: a)) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, next, cfg, hx]
  congr
  funext k
  cases k <;> rfl

private theorem scan_sep (w a : List Γ) :
    (machine sep).step (cfg (some scan) (sep :: w) a) = some (cfg (some discard) w a) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, next, cfg]
  congr
  funext k
  cases k <;> rfl

private theorem discard_cell (x : Γ) (w a : List Γ) :
    (machine sep).step (cfg (some discard) (x :: w) a) = some (cfg (some discard) w a) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, next, cfg]
  congr
  funext k
  cases k <;> rfl

private theorem discard_end (a : List Γ) :
    (machine sep).step (cfg (some discard) [] a) = some (cfg (some restore) [] a) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, next, cfg]
  congr
  funext k
  cases k <;> rfl

private theorem restore_cell (x : Γ) (w a : List Γ) :
    (machine sep).step (cfg (some restore) w (x :: a)) = some (cfg (some restore) (x :: w) a) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, next, cfg]
  congr
  funext k
  cases k <;> rfl

private theorem restore_end (w : List Γ) :
    (machine sep).step (cfg (some restore) w []) = some (cfg none w []) := by
  simp [FinTM2.step, TM2.step, TM2.stepAux, machine, cfg]
  congr
  funext k
  cases k <;> rfl

private def tick (q : Option (Config Γ)) : Option (Config Γ) := q.bind (machine sep).step
private theorem tick_some (c : Config Γ) : tick sep (some c) = (machine sep).step c := rfl

private theorem scan_run (p w a : List Γ) (h : sep ∉ p) :
    (tick sep)^[p.length + 1] (some (cfg (some scan) (p ++ sep :: w) a)) =
      some (cfg (some discard) w (p.reverse ++ a)) := by
  induction p generalizing a with
  | nil => simp [tick]; exact scan_sep sep w a
  | cons x xs ih =>
    have hx : x ≠ sep := fun e => h (e ▸ List.mem_cons_self)
    have ht : sep ∉ xs := fun e => h (List.mem_cons_of_mem _ e)
    rw [List.cons_append, List.length_cons, Function.iterate_succ_apply, tick_some,
      scan_cell sep hx, ih _ ht]
    simp

private theorem discard_run (w a : List Γ) :
    (tick sep)^[w.length + 1] (some (cfg (some discard) w a)) =
      some (cfg (some restore) [] a) := by
  induction w with
  | nil => simp [tick]; exact discard_end sep a
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply, tick_some, discard_cell, ih]

private theorem restore_run (a w : List Γ) :
    (tick sep)^[a.length + 1] (some (cfg (some restore) w a)) =
      some (cfg none (a.reverse ++ w) []) := by
  induction a generalizing w with
  | nil => simp [tick]; exact restore_end sep w
  | cons x xs ih =>
    rw [List.length_cons, Function.iterate_succ_apply, tick_some, restore_cell, ih]
    simp

private theorem enter (w : List Γ) : initList (machine sep) w = cfg (some scan) w [] := by
  unfold initList cfg
  congr
  funext k
  cases k <;> rfl

private theorem leave (w : List Γ) : haltList (machine sep) w = cfg none w [] := by
  unfold haltList cfg
  congr
  funext k
  cases k <;> rfl

/-- Read every cell of the suffix, including any extra separator in the suffix itself. -/
def outputs (p w : List Γ) (h : sep ∉ p) :
    TM2OutputsInTime (machine sep) (p ++ sep :: w) (some p)
      (2 * (p ++ sep :: w).length + 1) := by
  refine ⟨⟨(p.length + 1) + ((w.length + 1) + (p.length + 1)), ?_⟩, ?_⟩
  · change (tick sep)^[_] (some (initList (machine sep) _)) = some (haltList (machine sep) p)
    rw [enter, leave, Function.iterate_add_apply _ (p.length + 1) _,
      Function.iterate_add_apply _ (w.length + 1) (p.length + 1),
      scan_run sep p w [] h, List.append_nil, discard_run]
    have hr := restore_run sep p.reverse []
    rw [List.length_reverse, List.reverse_reverse, List.append_nil] at hr
    exact hr
  · simp only [List.length_append, List.length_cons]
    omega

noncomputable def projection {α : Type} (ea : α → List Γ) (bit : Bool → Γ)
    (h : ∀ a, sep ∉ ea a) : TM2ComputableInPolyTime (juntaNaFita ea sep bit) ea Prod.fst where
  tm := machine sep
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _
  time := 2 * Polynomial.X + 1
  outputsFun := by
    intro q
    change TM2OutputsInTime (machine sep) ((juntaNaFita ea sep bit q).map id)
      (some ((ea q.1).map id)) _
    simpa [juntaNaFita, List.append_assoc] using outputs sep (ea q.1) (q.2.map bit) (h q.1)

end GoalPNP.CertificateProjection

#print axioms GoalPNP.CertificateProjection.outputs
#print axioms GoalPNP.CertificateProjection.projection

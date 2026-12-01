import TGLExt.BootstrapReaderBridge

set_option autoImplicit false
set_option maxHeartbeats 3200000
set_option maxRecDepth 16384

/-!
Finite observation only: this file runs the already-proved `readStep` transition.
`none` means the fixed observation budget ended before a signal; it is never read as `false`.
The values for finitely many `k` do not establish an asymptotic lower bound.
-/

namespace TGLExt.BootstrapFamilyProbe

open TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open TGLExt.ODentroOuMorto TGLExt.BootstrapReadStep

def gadget (i : ℕ) : FormulaCrua :=
  let a := 4 * i
  let b := 4 * i + 1
  let c := 4 * i + 2
  let d := 4 * i + 3
  [[(a, true), (b, true)],
   [(a, false), (c, true)],
   [(b, false), (d, true)]]

def condemnedCore (k : ℕ) : FormulaCrua :=
  let u := 4 * k
  let v := 4 * k + 1
  [[(u, true), (v, true)],
   [(u, true), (v, false)],
   [(u, false), (v, true)],
   [(u, false), (v, false)]]

def familyRaw (k : ℕ) : FormulaCrua :=
  (List.range k).flatMap gadget ++ condemnedCore k

/-- `(steps, signal, terminal book length, terminal stack length)` within a fixed budget. -/
def firstSignalWithin {n : ℕ} (φ : CNF n) :
    ℕ → Config n → Option (ℕ × Bool × ℕ × ℕ)
  | 0, _ => none
  | fuel + 1, c =>
      match readStep φ c with
      | .inr b => some (1, b, c.livro.length, c.pilha.length)
      | .inl next =>
          match firstSignalWithin φ fuel next with
          | none => none
          | some (steps, b, book, stack) => some (steps + 1, b, book, stack)

def observeFamily (k budget : ℕ) : ℕ × ℕ × Option (ℕ × Bool × ℕ × ℕ) :=
  let raw := familyRaw k
  let φ := paraCNF raw
  (nomesDaFita raw, raw.length, firstSignalWithin φ budget (initialConfig φ))

/-- Terminal book projected only to the chosen literal; contexts remain deliberately uncollapsed. -/
def terminalChoicesWithin {n : ℕ} (φ : CNF n) :
    ℕ → Config n → Option (Bool × List (ℕ × Bool))
  | 0, _ => none
  | fuel + 1, c =>
      match readStep φ c with
      | .inr b => some (b, c.livro.map fun p => (p.2.var.val, p.2.pos))
      | .inl next => terminalChoicesWithin φ fuel next

def familyTerminalChoices (k budget : ℕ) : Option (Bool × List (ℕ × Bool)) :=
  let φ := paraCNF (familyRaw k)
  terminalChoicesWithin φ budget (initialConfig φ)

#eval observeFamily 0 256
#eval observeFamily 1 256
#eval observeFamily 2 256
#eval observeFamily 3 256
#eval familyTerminalChoices 1 256
#eval familyTerminalChoices 2 256
#eval familyTerminalChoices 3 256

end TGLExt.BootstrapFamilyProbe

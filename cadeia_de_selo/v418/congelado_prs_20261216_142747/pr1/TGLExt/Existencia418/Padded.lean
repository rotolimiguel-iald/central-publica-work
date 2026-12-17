import TGLExt.Existencia418.Three
import TGLExt.Existencia418.Reflect
open Exist418

/- Reconcile active schedules and the total schedule read from unary length.
   Estimate on unused variables too. Execute the selected schedule. -/
def compareUniverse (n : Nat) :=
  let f := newLabels n
  let d := f.map encode
  let live := down (3*n+1)
  let all := both f
  (n, unary f, estimate (choose live live.reverse d) (skeleton d),
    estimate all (skeleton d), volume all d, readBoth f)
#eval [0,1,4,8,14].map compareUniverse



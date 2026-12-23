import TGLExt.Existencia418.Three
import TGLExt.Existencia418.Reflect
open Exist418

/- Independent execution checks. The counts use the active universe 0..3n.
   The selected order alone materializes data. -/
def trial (n : Nat) :=
  let s := down (3*n+1)
  let d := (newLabels n).map encode
  let selected := choose s s.reverse d
  (n,estimate s (skeleton d),estimate s.reverse (skeleton d),
   volume selected d,width selected d,check selected d)




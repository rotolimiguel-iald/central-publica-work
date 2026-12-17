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

#eval [0,1,2,4,8,14,32].map trial
#eval [([] : Formula),[[]],[[(0,true)],[(0,false)]],newLabels 0,newLabels 3,
       triples 5,[[(2,false),(2,true)]], [[(1,true),(1,true)]]].map readBoth
#eval (List.range 7).map (fun n =>
  let f := triples (n+2)
  (n+2, unary f, estimate (both f) (skeleton (f.map encode)),readBoth f))



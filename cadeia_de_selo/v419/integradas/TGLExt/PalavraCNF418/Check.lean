import TGLExt.PalavraCNF418.Selectors
set_option autoImplicit false
namespace Word418
open Exist418 Basin418

def options2 : List Bits := [[false,false],[false,true],[true,false],[true,true]]
def oracle2 (f : Formula) : Bool := options2.any (checks f)
def exercise (f : Formula) : Bool :=
  match readPacket (packet (send 2 f)) with
  | some (some w) => (w.length == 2) && checks f w && oracle2 f
  | some none => !oracle2 f
  | none => false

def clauses2 : Formula :=
  [[],[(0,true)],[(0,false)],[(1,true)],[(1,false)],[(0,true),(1,true)],
   [(0,true),(1,false)],[(0,false),(1,true)],[(0,false),(1,false)]]
def subsets : Formula → List Formula
  | [] => [[]]
  | c::f => let a := subsets f; a ++ a.map (c :: ·)
def cases2 := subsets clauses2

end Word418


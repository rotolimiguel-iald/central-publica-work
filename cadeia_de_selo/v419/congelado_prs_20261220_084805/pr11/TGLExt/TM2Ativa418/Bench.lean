import TGLExt.TM2Ativa418.Machine
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica


-- This runs the actual Mathlib step. A fuel exhaustion is an explicit failure.
def evaluate : ℕ → Cf → ℕ → ℕ → Option (ℕ × ℕ × List Bool)
  | 0, _, _, _ => none
  | k+1, x, t, v =>
    match Turing.TM2.step decM x with
    | none => some (t,v,x.stk .sai)
    | some y => evaluate k y (t+1) (if x.l = some .dec then v+1 else v)

def demo (F : Raw) :=
  let w := codificaSoFormula F
  (w.length,evaluate 20000 (cf .ini none none false false true w [] [] []) 0 0)

def sample : ℕ → Raw
  | 0 => []
  | n+1 => [(n,true)]::[(n,false)]::sample n

#eval demo []
#eval demo [[]]
#eval demo [[(0,true),(1,true)],[(0,false),(1,true)]]
#eval demo [[(20,true)],[(20,false)]]
#eval demo [[(20,true)],[(3,false)]]
#eval (List.range 5).map fun n => demo (sample (n+1))

end Active418


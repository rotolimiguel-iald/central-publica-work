structure R2 where
  a : Bool
  b : Bool
  c : Bool

def f (v : R2) : R2 := { v with a := true, b := false }

#eval f ⟨false, false, false⟩

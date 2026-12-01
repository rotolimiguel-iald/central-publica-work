import ABateriaDaParede
open TGLExt.ABateriaDaParede TGLExt.TraducaoTuring

def litDeV (v : ℕ) (sgn : Bool) : Literal 3 := ⟨⟨v % 3, Nat.mod_lt _ (by decide)⟩, sgn⟩

def clausulaDe2 (s : ℕ) : Clausula 3 :=
  if s % 4 = 0 then [litDeV (s % 3) ((s / 3) % 2 == 1)]
  else if s % 4 = 1 then
    [litDeV 0 ((s / 3) % 2 == 1), litDeV 1 ((s / 6) % 2 == 1), litDeV 2 ((s / 12) % 2 == 1)]
  else
    let p := (s / 24) % 3
    let a := if p = 1 then 0 else if p = 2 then 1 else 0
    let b := if p = 1 then 2 else if p = 2 then 2 else 1
    [litDeV a ((s / 3) % 2 == 1), litDeV b ((s / 6) % 2 == 1)]

def geraCNF3b : ℕ → ℕ → CNF 3
  | _, 0 => []
  | s, k + 1 => clausulaDe2 s :: geraCNF3b (lcg s) k

-- procurar a mistura: 10 cláusulas, 16 sementes
#eval (List.range 16).map (fun i => (i, temLuz (geraCNF3b (i * 331 + 17) 10)))

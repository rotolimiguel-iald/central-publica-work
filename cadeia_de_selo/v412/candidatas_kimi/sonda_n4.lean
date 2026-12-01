import ABateriaDaParede2
open TGLExt.ABateriaDaParede TGLExt.TraducaoTuring

def litDeV4 (v : ℕ) (sgn : Bool) : Literal 4 := ⟨⟨v % 4, Nat.mod_lt _ (by decide)⟩, sgn⟩

def clausulaDe4 (s : ℕ) : Clausula 4 :=
  if s % 4 = 0 then [litDeV4 (s % 4) ((s / 4) % 2 == 1)]
  else if s % 4 = 1 then
    [litDeV4 0 ((s / 4) % 2 == 1), litDeV4 1 ((s / 8) % 2 == 1), litDeV4 2 ((s / 16) % 2 == 1)]
  else if s % 4 = 2 then
    [litDeV4 2 ((s / 4) % 2 == 1), litDeV4 3 ((s / 8) % 2 == 1), litDeV4 0 ((s / 16) % 2 == 1)]
  else
    let a := s % 4
    let b := (a + 1 + (s / 4) % 3) % 4
    [litDeV4 a ((s / 16) % 2 == 1), litDeV4 b ((s / 32) % 2 == 1)]

def geraCNF4 : ℕ → ℕ → CNF 4
  | _, 0 => []
  | s, k + 1 => clausulaDe4 s :: geraCNF4 (lcg s) k

def temLuz4 (φ : CNF 4) : Bool :=
  (cubo 4).any (fun x => decide (custoCNF φ x = 0))

-- a mistura por densidade: 8, 17, 24 cláusulas
#eval (List.range 8).map (fun i => (i, temLuz4 (geraCNF4 (i * 331 + 17) 8)))
#eval (List.range 8).map (fun i => (i, temLuz4 (geraCNF4 (i * 331 + 17) 17)))
#eval (List.range 8).map (fun i => (i, temLuz4 (geraCNF4 (i * 331 + 17) 24)))

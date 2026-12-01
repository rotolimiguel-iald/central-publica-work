import ABateriaMinima3
open TGLExt.ABateriaDaParedeN4 TGLExt.ABateriaDaParede TGLExt.TraducaoTuring

def litDeV5 (v : ℕ) (sgn : Bool) : Literal 5 := ⟨⟨v % 5, Nat.mod_lt _ (by decide)⟩, sgn⟩
def clausulaDe5 (s : ℕ) : Clausula 5 :=
  let t := s % 8
  if t = 0 then [litDeV5 (s % 5) ((s / 5) % 2 == 1)]
  else if t ≤ 3 then
    let a := s % 5
    let b := (a + 1 + (s / 5) % 4) % 5
    let c := (a + 2 + (s / 25) % 3) % 5
    [litDeV5 a ((s / 5) % 2 == 1), litDeV5 b ((s / 10) % 2 == 1), litDeV5 c ((s / 20) % 2 == 1)]
  else
    let a := s % 5
    let b := (a + 1 + (s / 5) % 4) % 5
    [litDeV5 a ((s / 5) % 2 == 1), litDeV5 b ((s / 10) % 2 == 1)]
def geraCNF5 : ℕ → ℕ → CNF 5
  | _, 0 => []
  | s, k + 1 => clausulaDe5 s :: geraCNF5 (xorshift s) k
def temLuz5 (φ : CNF 5) : Bool := (cubo 5).any (fun x => decide (custoCNF φ x = 0))

-- a mistura: 21 cláusulas (≈4,2 por variável)
#eval (List.range 12).map (fun i => (i, temLuz5 (geraCNF5 (i * 97 + 13) 21)))

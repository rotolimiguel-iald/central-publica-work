import ABateriaDaParede2
open TGLExt.ABateriaDaParede TGLExt.TraducaoTuring

def xorshift (s : ℕ) : ℕ :=
  let s1 := Nat.xor s (s * 8192) % 2147483648
  let s2 := Nat.xor s1 (s1 / 131072) % 2147483648
  Nat.xor s2 (s2 * 32) % 2147483648

def litDeV4 (v : ℕ) (sgn : Bool) : Literal 4 := ⟨⟨v % 4, Nat.mod_lt _ (by decide)⟩, sgn⟩
def clausulaDe4 (s : ℕ) : Clausula 4 :=
  if s % 8 = 0 then [litDeV4 (s % 4) ((s / 4) % 2 == 1)]
  else if s % 8 ≤ 3 then
    [litDeV4 0 ((s / 4) % 2 == 1), litDeV4 1 ((s / 8) % 2 == 1), litDeV4 2 ((s / 16) % 2 == 1)]
  else if s % 8 ≤ 5 then
    [litDeV4 2 ((s / 4) % 2 == 1), litDeV4 3 ((s / 8) % 2 == 1), litDeV4 0 ((s / 16) % 2 == 1)]
  else
    let a := s % 4
    let b := (a + 1 + (s / 4) % 3) % 4
    [litDeV4 a ((s / 16) % 2 == 1), litDeV4 b ((s / 32) % 2 == 1)]
def geraCNF4 : ℕ → ℕ → CNF 4
  | _, 0 => []
  | s, k + 1 => clausulaDe4 s :: geraCNF4 (xorshift s) k
def temLuz4 (φ : CNF 4) : Bool := (cubo 4).any (fun x => decide (custoCNF φ x = 0))

#eval (List.range 16).map (fun i => (i, temLuz4 (geraCNF4 (i * 97 + 13) 17)))

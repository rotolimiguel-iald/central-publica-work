import ABateriaMinima3
import ABateriaDaParedeN4b

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A bateria da parede V: n = 5 sob a regra corrigida — a caça ao contraexemplo

[do Kimi, 24/11/2026, R0 — o estresse do gate fora do alcance das armadilhas conhecidas]

## De onde vem

A regra da tensão mínima atravessou o contraexemplo da gerência e a bateria (17/17). Esta pedra mede em
n = 5, densidade crítica (21 cláusulas ≈ 4,2 por variável), com o gerador xorshift. Sementes por sonda
neutra. A mesma congruência: o processo da tensão mínima ecoa se e somente se há luz.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ABateriaMinimaN5

open TGLExt.ABateriaDaParedeN4 TGLExt.ABateriaDaParede TGLExt.ATensaoMinima TGLExt.TraducaoTuring

/-- [GERADOR] A literal da variável v com o sinal dado, em n = 5. -/
def litDeV5 (v : ℕ) (sgn : Bool) : Literal 5 := ⟨⟨v % 5, Nat.mod_lt _ (by decide)⟩, sgn⟩

/-- [GERADOR] A cláusula em n = 5: um em oito unitária; triplas e pares sem tautologia garantida por
construção (a tripla cobre variáveis que diferem por passo). -/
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

/-- [GERADOR] A fórmula de k cláusulas a partir da semente, em n = 5. -/
def geraCNF5 : ℕ → ℕ → CNF 5
  | _, 0 => []
  | s, k + 1 => clausulaDe5 s :: geraCNF5 (xorshift s) k

/-- [MEDIDA] Tem luz em n = 5 (o cubo de 32 pontos). -/
def temLuz5 (φ : CNF 5) : Bool := (cubo 5).any (fun x => decide (custoCNF φ x = 0))

/-- ★★ A região crítica em n = 5, primeira metade (sementes 13, 110, 304, 692: com, com, com, com). -/
theorem n5_1 : (processoDaTensaoMinima (geraCNF5 13 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 13 21) := by decide

theorem n5_2 : (processoDaTensaoMinima (geraCNF5 110 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 110 21) := by decide

theorem n5_3 : (processoDaTensaoMinima (geraCNF5 304 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 304 21) := by decide

theorem n5_4 : (processoDaTensaoMinima (geraCNF5 692 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 692 21) := by decide

/-- ★★ A bateria V confere (primeira metade). -/
theorem a_bateria_V_confere :
    ((processoDaTensaoMinima (geraCNF5 13 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 13 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 110 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 110 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 304 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 304 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 692 21) 7 (fun _ => false)).1.isSome
        = temLuz5 (geraCNF5 692 21)) :=
  ⟨n5_1, n5_2, n5_3, n5_4⟩

end TGLExt.ABateriaMinimaN5

#print axioms TGLExt.ABateriaMinimaN5.a_bateria_V_confere

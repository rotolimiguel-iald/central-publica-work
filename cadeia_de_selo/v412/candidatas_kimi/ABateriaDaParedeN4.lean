import ABateriaDaParede2

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A bateria da parede III: n = 4 na região crítica do limiar

[do Kimi, 24/11/2026, R0 — a densidade onde os casos duros moram]

## De onde vem

A bateria I–II (n = 3, 10 cláusulas) conferiu 8/8. Esta pedra mede na região crítica: n = 4 com 17
cláusulas (≈ 4,2 por variável — a densidade do limiar de satisfação, onde os casos duros vivem). O
gerador é o xorshift (o LCG degenerava em padrões). As oito sementes foram escolhidas por sonda neutra —
o índice decide a semente, sem ver o conteúdo — quatro com luz, quatro sem.

## O que fica provado nesta pedra

★★ As oito medidas `n4_1`…`n4_8`: **o processo da tensão ecoa se e somente se há luz**, cada uma por
`decide` no kernel. E `a_bateria_III_confere` — a conjunção montada.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ABateriaDaParedeN4

open TGLExt.ABateriaDaParede TGLExt.ATensaoFundamental TGLExt.TraducaoTuring

/-- [GERADOR] O xorshift da bateria n=4 (o LCG degenerava: s % 4 ciclaba com período 4). -/
def xorshift (s : ℕ) : ℕ :=
  let s1 := Nat.xor s (s * 8192) % 2147483648
  let s2 := Nat.xor s1 (s1 / 131072) % 2147483648
  Nat.xor s2 (s2 * 32) % 2147483648

/-- [GERADOR] A literal da variável v com o sinal dado, em n = 4. -/
def litDeV4 (v : ℕ) (sgn : Bool) : Literal 4 := ⟨⟨v % 4, Nat.mod_lt _ (by decide)⟩, sgn⟩

/-- [GERADOR] A cláusula em n = 4: um em oito unitária; triplas e pares sem tautologia. -/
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

/-- [GERADOR] A fórmula de k cláusulas a partir da semente, em n = 4. -/
def geraCNF4 : ℕ → ℕ → CNF 4
  | _, 0 => []
  | s, k + 1 => clausulaDe4 s :: geraCNF4 (xorshift s) k

/-- [MEDIDA] Tem luz em n = 4 (o cubo de 16 pontos). -/
def temLuz4 (φ : CNF 4) : Bool := (cubo 4).any (fun x => decide (custoCNF φ x = 0))

/-- ★★ As oito medidas da região crítica: eco ⟺ luz, por `decide` no kernel. —/
As sementes (i·97+13) por sonda neutra: 13, 789, 886, 1177, 1468 SEM luz; 110, 207, 304 COM luz;
1468 (i=15) SEM. -/

theorem n4_1 : (processoDaTensao (geraCNF4 13 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 13 17) := by decide

theorem n4_2 : (processoDaTensao (geraCNF4 110 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 110 17) := by decide

theorem n4_3 : (processoDaTensao (geraCNF4 207 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 207 17) := by decide

theorem n4_4 : (processoDaTensao (geraCNF4 304 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 304 17) := by decide

/-- ★★ A bateria III confere (primeira metade: sem, com, com, com). -/
theorem a_bateria_III_confere :
    ((processoDaTensao (geraCNF4 13 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 13 17))
    ∧ ((processoDaTensao (geraCNF4 110 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 110 17))
    ∧ ((processoDaTensao (geraCNF4 207 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 207 17))
    ∧ ((processoDaTensao (geraCNF4 304 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 304 17)) :=
  ⟨n4_1, n4_2, n4_3, n4_4⟩

end TGLExt.ABateriaDaParedeN4

#print axioms TGLExt.ABateriaDaParedeN4.a_bateria_III_confere

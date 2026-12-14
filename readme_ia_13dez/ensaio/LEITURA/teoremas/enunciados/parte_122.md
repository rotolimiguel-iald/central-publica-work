<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 122 of 138 · parte 122 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_121.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_123.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ABateriaDaParedeN4` · v415 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaDaParedeN4.lean)

> # A bateria da parede III: fórmulas de quatro variáveis e dezessete cláusulas
>
> ## O que é
>
> Um gerador reproduzível de fórmulas de quatro variáveis (um xorshift de semente fixa; cláusulas unitárias, pares e triplas, sem
> variável repetida), o teste `temLuz4` (o cubo dos 16 pontos) e, para quatro fórmulas de dezessete cláusulas, a congruência medida
> no kernel: o processo da tensão responde com eco se e só se a fórmula tem solução.
>
> ## O que fica provado [REAL]
>
> 1. O gerador (`xorshift`, `litDeV4`, `clausulaDe4`, `geraCNF4`) e o teste `temLuz4` [DEF].
> 2. ★★ `n4_1` a `n4_4`: para as sementes 13, 110, 207 e 304, o processo da tensão, partindo do ponto com todas as variáveis
>    falsas e com combustível 6, responde com eco exatamente quando a fórmula tem solução (por `decide`); três têm solução
>    (110, 207 e 304) e uma não (13).
> 3. ★★ `a_bateria_III_confere`: as quatro medidas juntas.
>
> ## O que NÃO se afirma
>
> * Que o processo da tensão responda com eco em toda fórmula de quatro variáveis que tem solução: a bateria é uma amostra, e a
>   fórmula de quatro variáveis da pedra `AMedidaDaHipoteseDaMontagem` tem solução e nela o processo responde com silêncio.
> * Que estas fórmulas estejam no limiar de satisfação do 3-SAT aleatório: o gerador mistura cláusulas unitárias, pares e triplas.
> * Que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.ABateriaDaParedeN4.xorshift`

> [GERADOR] O xorshift da bateria de quatro variáveis.

```lean
def xorshift (s : ℕ) : ℕ :=
  let s1 := Nat.xor s (s * 8192) % 2147483648
  let s2 := Nat.xor s1 (s1 / 131072) % 2147483648
  Nat.xor s2 (s2 * 32) % 2147483648
```

**def** `TGLExt.ABateriaDaParedeN4.litDeV4`

> [GERADOR] A literal da variável v com o sinal dado, em n = 4.

```lean
def litDeV4 (v : ℕ) (sgn : Bool) : Literal 4 := ⟨⟨v % 4, Nat.mod_lt _ (by decide)⟩, sgn⟩
```

**def** `TGLExt.ABateriaDaParedeN4.clausulaDe4`

> [GERADOR] A cláusula em n = 4: um em oito unitária; triplas e pares sem tautologia.

```lean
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
```

**def** `TGLExt.ABateriaDaParedeN4.geraCNF4`

> [GERADOR] A fórmula de k cláusulas a partir da semente, em n = 4.

```lean
def geraCNF4 : ℕ → ℕ → CNF 4
  | _, 0 => []
  | s, k + 1 => clausulaDe4 s :: geraCNF4 (xorshift s) k
```

**def** `TGLExt.ABateriaDaParedeN4.temLuz4`

> [MEDIDA] Tem luz em n = 4 (o cubo de 16 pontos).

```lean
def temLuz4 (φ : CNF 4) : Bool := (cubo 4).any (fun x => decide (custoCNF φ x = 0))
```

**theorem** `TGLExt.ABateriaDaParedeN4.n4_1` (proof elided · prova elidida)

> ★★ As medidas, fórmula a fórmula: o processo da tensão responde com eco exatamente quando a fórmula tem solução (por
> `decide`). As sementes são da forma i·97 + 13; têm solução 110, 207 e 304; não têm 13 e, na pedra seguinte, 789, 886, 1177 e
> 1468.

```lean
theorem n4_1 : (processoDaTensao (geraCNF4 13 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 13 17) := …
```

**theorem** `TGLExt.ABateriaDaParedeN4.n4_2` (proof elided · prova elidida)

```lean
theorem n4_2 : (processoDaTensao (geraCNF4 110 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 110 17) := …
```

**theorem** `TGLExt.ABateriaDaParedeN4.n4_3` (proof elided · prova elidida)

```lean
theorem n4_3 : (processoDaTensao (geraCNF4 207 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 207 17) := …
```

**theorem** `TGLExt.ABateriaDaParedeN4.n4_4` (proof elided · prova elidida)

```lean
theorem n4_4 : (processoDaTensao (geraCNF4 304 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 304 17) := …
```

**theorem** `TGLExt.ABateriaDaParedeN4.a_bateria_III_confere` (proof elided · prova elidida)

> ★★ A bateria III confere (primeira metade: sem, com, com, com).

```lean
theorem a_bateria_III_confere :
    ((processoDaTensao (geraCNF4 13 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 13 17))
    ∧ ((processoDaTensao (geraCNF4 110 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 110 17))
    ∧ ((processoDaTensao (geraCNF4 207 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 207 17))
    ∧ ((processoDaTensao (geraCNF4 304 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 304 17)) := …
```

### `TGLExt.ABateriaDaParedeN4b` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaDaParedeN4b.lean)

> # A bateria da parede IV: as outras quatro sementes de quatro variáveis
>
> ## O que é
>
> A continuação da pedra `ABateriaDaParedeN4`, com a mesma medida, nas sementes 789, 886, 1177 e 1468 (dezessete cláusulas cada);
> nenhuma das quatro fórmulas tem solução.
>
> ## O que fica provado [REAL]
>
> 1. ★★ `n4_5` a `n4_8`: para essas quatro sementes, o processo da tensão responde com eco exatamente quando a fórmula tem solução
>    (por `decide`); como nenhuma tem solução, nas quatro ele responde com silêncio.
> 2. ★★ `a_bateria_IV_confere`: as quatro medidas juntas.
>
> ## O que NÃO se afirma
>
> * Que o processo da tensão responda com eco em toda fórmula de quatro variáveis que tem solução: a bateria é uma amostra, e a
>   fórmula de quatro variáveis da pedra `AMedidaDaHipoteseDaMontagem` tem solução e nela o processo responde com silêncio.
> * Que estas fórmulas estejam no limiar de satisfação do 3-SAT aleatório: o gerador mistura cláusulas unitárias, pares e triplas.
> * Que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ABateriaDaParedeN4b.n4_5` (proof elided · prova elidida)

> ★★ A segunda metade da região crítica.

```lean
theorem n4_5 : (processoDaTensao (geraCNF4 789 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 789 17) := …
```

**theorem** `TGLExt.ABateriaDaParedeN4b.n4_6` (proof elided · prova elidida)

```lean
theorem n4_6 : (processoDaTensao (geraCNF4 886 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 886 17) := …
```

**theorem** `TGLExt.ABateriaDaParedeN4b.n4_7` (proof elided · prova elidida)

```lean
theorem n4_7 : (processoDaTensao (geraCNF4 1177 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 1177 17) := …
```

**theorem** `TGLExt.ABateriaDaParedeN4b.n4_8` (proof elided · prova elidida)

```lean
theorem n4_8 : (processoDaTensao (geraCNF4 1468 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 1468 17) := …
```

**theorem** `TGLExt.ABateriaDaParedeN4b.a_bateria_IV_confere` (proof elided · prova elidida)

> ★★ A bateria IV confere.

```lean
theorem a_bateria_IV_confere :
    ((processoDaTensao (geraCNF4 789 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 789 17))
    ∧ ((processoDaTensao (geraCNF4 886 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 886 17))
    ∧ ((processoDaTensao (geraCNF4 1177 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 1177 17))
    ∧ ((processoDaTensao (geraCNF4 1468 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 1468 17)) := …
```

### `TGLExt.ABateriaMinima` · v415 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaMinima.lean)

> # A bateria sob a tensão mínima I: três variáveis
>
> As quatro fórmulas de três variáveis e dez cláusulas de `ABateriaDaParede` (sementes 17, 1010, 1341 e 1672), mais `phiCE`, sob a
> regra da tensão mínima: o processo responde com eco exatamente quando a fórmula tem solução (por `decide`) [REAL].
>
> ## O que NÃO se afirma
>
> * Que a regra da tensão mínima responda com eco em toda fórmula que tem solução: a bateria é uma amostra, e a
>   fórmula da armadilha do empate (`OMapaDosMuros.phiTrap`) tem solução e nela a regra responde com silêncio.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ABateriaMinima.bm1` (proof elided · prova elidida)

> ★★ As oito de n = 3 sob a regra mínima.

```lean
theorem bm1 : (processoDaTensaoMinima (geraCNF3 17 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 17 10) := …
```

**theorem** `TGLExt.ABateriaMinima.bm2` (proof elided · prova elidida)

```lean
theorem bm2 : (processoDaTensaoMinima (geraCNF3 1010 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 1010 10) := …
```

**theorem** `TGLExt.ABateriaMinima.bm3` (proof elided · prova elidida)

```lean
theorem bm3 : (processoDaTensaoMinima (geraCNF3 1341 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 1341 10) := …
```

**theorem** `TGLExt.ABateriaMinima.bm4` (proof elided · prova elidida)

```lean
theorem bm4 : (processoDaTensaoMinima (geraCNF3 1672 10) 5 (fun _ => false)).1.isSome
    = temLuz (geraCNF3 1672 10) := …
```

**theorem** `TGLExt.ABateriaMinima.a_bateria_minima_I_confere` (proof elided · prova elidida)

> ★★ A bateria mínima I confere.

```lean
theorem a_bateria_minima_I_confere :
    ((processoDaTensaoMinima (geraCNF3 17 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 17 10))
    ∧ ((processoDaTensaoMinima (geraCNF3 1010 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 1010 10))
    ∧ ((processoDaTensaoMinima (geraCNF3 1341 10) 5 (fun _ => false)).1.isSome = temLuz (geraCNF3 1341 10))
    ∧ ((processoDaTensaoMinima (geraCNF3 1672 10) 5 (fun _ => false)).1.isSome
        = temLuz (geraCNF3 1672 10)) := …
```

**theorem** `TGLExt.ABateriaMinima.bmCE` (proof elided · prova elidida)

> ★★ `phiCE` na bateria: o processo da tensão mínima responde com eco.

```lean
theorem bmCE : (processoDaTensaoMinima phiCE 5 (fun _ => false)).1.isSome
    = temLuz phiCE := …
```

### `TGLExt.ABateriaMinima2` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaMinima2.lean)

> # A bateria sob a tensão mínima II: quatro variáveis, sementes 13, 110, 207 e 304
>
> As quatro fórmulas de quatro variáveis e dezessete cláusulas de `ABateriaDaParedeN4`, sob a regra da tensão mínima: o processo
> responde com eco exatamente quando a fórmula tem solução (por `decide`) [REAL].
>
> ## O que NÃO se afirma
>
> * Que a regra da tensão mínima responda com eco em toda fórmula que tem solução: a bateria é uma amostra, e a
>   fórmula da armadilha do empate (`OMapaDosMuros.phiTrap`) tem solução e nela a regra responde com silêncio.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ABateriaMinima2.bm5` (proof elided · prova elidida)

> ★★ A região crítica sob a regra mínima, primeira metade.

```lean
theorem bm5 : (processoDaTensaoMinima (geraCNF4 13 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 13 17) := …
```

**theorem** `TGLExt.ABateriaMinima2.bm6` (proof elided · prova elidida)

```lean
theorem bm6 : (processoDaTensaoMinima (geraCNF4 110 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 110 17) := …
```

**theorem** `TGLExt.ABateriaMinima2.bm7` (proof elided · prova elidida)

```lean
theorem bm7 : (processoDaTensaoMinima (geraCNF4 207 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 207 17) := …
```

**theorem** `TGLExt.ABateriaMinima2.bm8` (proof elided · prova elidida)

```lean
theorem bm8 : (processoDaTensaoMinima (geraCNF4 304 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 304 17) := …
```

**theorem** `TGLExt.ABateriaMinima2.a_bateria_minima_II_confere` (proof elided · prova elidida)

> ★★ A bateria mínima II confere (primeira metade).

```lean
theorem a_bateria_minima_II_confere :
    ((processoDaTensaoMinima (geraCNF4 13 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 13 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 110 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 110 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 207 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 207 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 304 17) 6 (fun _ => false)).1.isSome
        = temLuz4 (geraCNF4 304 17)) := …
```

### `TGLExt.ABateriaMinima3` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaMinima3.lean)

> # A bateria sob a tensão mínima III: quatro variáveis, sementes 789, 886, 1177 e 1468
>
> As quatro fórmulas de `ABateriaDaParedeN4b`, nenhuma com solução, sob a regra da tensão mínima: o processo responde com
> silêncio nas quatro (por `decide`) [REAL].
>
> ## O que NÃO se afirma
>
> * Que a regra da tensão mínima responda com eco em toda fórmula que tem solução: a bateria é uma amostra, e a
>   fórmula da armadilha do empate (`OMapaDosMuros.phiTrap`) tem solução e nela a regra responde com silêncio.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ABateriaMinima3.bm9` (proof elided · prova elidida)

> ★★ A última metade da região crítica sob a regra mínima.

```lean
theorem bm9 : (processoDaTensaoMinima (geraCNF4 789 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 789 17) := …
```

**theorem** `TGLExt.ABateriaMinima3.bm10` (proof elided · prova elidida)

```lean
theorem bm10 : (processoDaTensaoMinima (geraCNF4 886 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 886 17) := …
```

**theorem** `TGLExt.ABateriaMinima3.bm11` (proof elided · prova elidida)

```lean
theorem bm11 : (processoDaTensaoMinima (geraCNF4 1177 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 1177 17) := …
```

**theorem** `TGLExt.ABateriaMinima3.bm12` (proof elided · prova elidida)

```lean
theorem bm12 : (processoDaTensaoMinima (geraCNF4 1468 17) 6 (fun _ => false)).1.isSome
    = temLuz4 (geraCNF4 1468 17) := …
```

**theorem** `TGLExt.ABateriaMinima3.a_bateria_minima_III_confere` (proof elided · prova elidida)

> ★★ A bateria mínima III confere.

```lean
theorem a_bateria_minima_III_confere :
    ((processoDaTensaoMinima (geraCNF4 789 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 789 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 886 17) 6 (fun _ => false)).1.isSome = temLuz4 (geraCNF4 886 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 1177 17) 6 (fun _ => false)).1.isSome
        = temLuz4 (geraCNF4 1177 17))
    ∧ ((processoDaTensaoMinima (geraCNF4 1468 17) 6 (fun _ => false)).1.isSome
        = temLuz4 (geraCNF4 1468 17)) := …
```

### `TGLExt.ABateriaMinimaN5` · v415 · 9 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaMinimaN5.lean)

> # A bateria sob a tensão mínima IV: cinco variáveis, sementes 13, 110, 304 e 692
>
> Um gerador reproduzível de fórmulas de cinco variáveis e vinte e uma cláusulas (`geraCNF5`; cláusulas unitárias, pares e
> triplas), o teste `temLuz5` (o cubo de 32 pontos) e quatro medidas, todas com solução: o processo da tensão mínima responde com
> eco nas quatro (por `decide`) [REAL].
>
> ## O que NÃO se afirma
>
> * Que a regra da tensão mínima responda com eco em toda fórmula que tem solução: a bateria é uma amostra, e a
>   fórmula da armadilha do empate (`OMapaDosMuros.phiTrap`) tem solução e nela a regra responde com silêncio.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.ABateriaMinimaN5.litDeV5`

> [GERADOR] A literal da variável v com o sinal dado, em n = 5.

```lean
def litDeV5 (v : ℕ) (sgn : Bool) : Literal 5 := ⟨⟨v % 5, Nat.mod_lt _ (by decide)⟩, sgn⟩
```

**def** `TGLExt.ABateriaMinimaN5.clausulaDe5`

> [GERADOR] A cláusula em n = 5: um em oito unitária; triplas e pares sem tautologia garantida por
> construção (a tripla cobre variáveis que diferem por passo).

```lean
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
```

**def** `TGLExt.ABateriaMinimaN5.geraCNF5`

> [GERADOR] A fórmula de k cláusulas a partir da semente, em n = 5.

```lean
def geraCNF5 : ℕ → ℕ → CNF 5
  | _, 0 => []
  | s, k + 1 => clausulaDe5 s :: geraCNF5 (xorshift s) k
```

**def** `TGLExt.ABateriaMinimaN5.temLuz5`

> [MEDIDA] Tem luz em n = 5 (o cubo de 32 pontos).

```lean
def temLuz5 (φ : CNF 5) : Bool := (cubo 5).any (fun x => decide (custoCNF φ x = 0))
```

**theorem** `TGLExt.ABateriaMinimaN5.n5_1` (proof elided · prova elidida)

> ★★ A região crítica em n = 5, primeira metade (sementes 13, 110, 304, 692: com, com, com, com).

```lean
theorem n5_1 : (processoDaTensaoMinima (geraCNF5 13 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 13 21) := …
```

**theorem** `TGLExt.ABateriaMinimaN5.n5_2` (proof elided · prova elidida)

```lean
theorem n5_2 : (processoDaTensaoMinima (geraCNF5 110 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 110 21) := …
```

**theorem** `TGLExt.ABateriaMinimaN5.n5_3` (proof elided · prova elidida)

```lean
theorem n5_3 : (processoDaTensaoMinima (geraCNF5 304 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 304 21) := …
```

**theorem** `TGLExt.ABateriaMinimaN5.n5_4` (proof elided · prova elidida)

```lean
theorem n5_4 : (processoDaTensaoMinima (geraCNF5 692 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 692 21) := …
```

**theorem** `TGLExt.ABateriaMinimaN5.a_bateria_V_confere` (proof elided · prova elidida)

> ★★ A bateria V confere (primeira metade).

```lean
theorem a_bateria_V_confere :
    ((processoDaTensaoMinima (geraCNF5 13 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 13 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 110 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 110 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 304 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 304 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 692 21) 7 (fun _ => false)).1.isSome
        = temLuz5 (geraCNF5 692 21)) := …
```

### `TGLExt.ABateriaMinimaN5b` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaMinimaN5b.lean)

> # A bateria sob a tensão mínima V: cinco variáveis, sementes 207, 401, 498 e 595
>
> Quatro fórmulas do gerador de `ABateriaMinimaN5`, nenhuma com solução: o processo da tensão mínima responde com silêncio nas
> quatro (por `decide`) [REAL].
>
> ## O que NÃO se afirma
>
> * Que a regra da tensão mínima responda com eco em toda fórmula que tem solução: a bateria é uma amostra, e a
>   fórmula da armadilha do empate (`OMapaDosMuros.phiTrap`) tem solução e nela a regra responde com silêncio.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ABateriaMinimaN5b.n5_5` (proof elided · prova elidida)

> ★★ A região crítica em n = 5, segunda metade (sementes 207, 401, 498, 595: todas sem luz).

```lean
theorem n5_5 : (processoDaTensaoMinima (geraCNF5 207 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 207 21) := …
```

**theorem** `TGLExt.ABateriaMinimaN5b.n5_6` (proof elided · prova elidida)

```lean
theorem n5_6 : (processoDaTensaoMinima (geraCNF5 401 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 401 21) := …
```

**theorem** `TGLExt.ABateriaMinimaN5b.n5_7` (proof elided · prova elidida)

```lean
theorem n5_7 : (processoDaTensaoMinima (geraCNF5 498 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 498 21) := …
```

**theorem** `TGLExt.ABateriaMinimaN5b.n5_8` (proof elided · prova elidida)

```lean
theorem n5_8 : (processoDaTensaoMinima (geraCNF5 595 21) 7 (fun _ => false)).1.isSome
    = temLuz5 (geraCNF5 595 21) := …
```

**theorem** `TGLExt.ABateriaMinimaN5b.a_bateria_VI_confere` (proof elided · prova elidida)

> ★★ As quatro medidas juntas.

```lean
theorem a_bateria_VI_confere :
    ((processoDaTensaoMinima (geraCNF5 207 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 207 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 401 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 401 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 498 21) 7 (fun _ => false)).1.isSome = temLuz5 (geraCNF5 498 21))
    ∧ ((processoDaTensaoMinima (geraCNF5 595 21) 7 (fun _ => false)).1.isSome
        = temLuz5 (geraCNF5 595 21)) := …
```

### `TGLExt.ABateriaSobAMemoria1` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ABateriaSobAMemoria1.lean)

> # A bateria sob a busca com o livro I
>
> As quatro fórmulas de três variáveis de `ABateriaDaParede` (sementes 17, 1010, 1341 e 1672), `phiCE`, `phiFofa2`, `phiFofa` e
> `phiCadeia`, sob a busca com a poda e o livro: o processo responde com eco exatamente quando a fórmula tem solução, e responde
> com silêncio numa fórmula sem solução de uma variável (por `decide`) [REAL].
>
> ## O que NÃO se afirma
>
> * Que a busca responda com eco em toda fórmula que tem solução: a bateria é uma amostra, e isso segue [OPEN].
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.ABateriaSobAMemoria1.confereM3`

> [MEDIDA] A conferência sob a máquina final.

```lean
def confereM3 (φ : CNF 3) : Bool :=
  (processoComPodaM φ 12 (fun _ => false)).1.isSome == temLuz φ
```

**theorem** `TGLExt.ABateriaSobAMemoria1.a_bateria_n3_sob_a_memoria` (proof elided · prova elidida)

> ★★ A bateria n = 3 sob a máquina final: as quatro, todas conferem.

```lean
theorem a_bateria_n3_sob_a_memoria :
    confereM3 (geraCNF3 17 10) ∧ confereM3 (geraCNF3 1010 10)
      ∧ confereM3 (geraCNF3 1341 10) ∧ confereM3 (geraCNF3 1672 10) := …
```

**def** `TGLExt.ABateriaSobAMemoria1.confereM2`

> [MEDIDA] A conferência sob a máquina final, em n = 2.

```lean
def confereM2 (φ : CNF 2) : Bool :=
  (processoComPodaM φ 12 (fun _ => false)).1.isSome == (cubo 2).any (fun x => decide (custoCNF φ x = 0))
```

**theorem** `TGLExt.ABateriaSobAMemoria1.os_muros_sob_a_memoria` (proof elided · prova elidida)

> ★★ Os muros e o contraexemplo sob a máquina final: todos com luz, todos com eco.

```lean
theorem os_muros_sob_a_memoria :
    confereM3 phiCE ∧ confereM3 phiFofa2 ∧ confereM2 phiFofa ∧ confereM3 phiCadeia := …
```

**theorem** `TGLExt.ABateriaSobAMemoria1.a_honestidade_sob_a_memoria` (proof elided · prova elidida)

> ★★ A honestidade sob a máquina final: a insatisfazível cala.

```lean
theorem a_honestidade_sob_a_memoria :
    (processoComPodaM ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1 = none := …
```

### `TGLExt.ACartografiaDaParede` · v415 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ACartografiaDaParede.lean)

> # A cartografia da parede: duas regras locais medidas, e o lado útil existe
>
> ## O que é
>
> Depois da parede da máscara cheia (`AParedeDoLadoOposto`), esta pedra mede a regra que registra o eixo de um só literal da
> cláusula sem par, e mostra que, havendo solução que serve o espectro, algum lado útil sempre existe em todo eixo.
>
> ## O que fica provado [REAL]
>
> 1. ★ `a_luz_sempre_tem_um_lado`: havendo solução que serve o espectro, para todo eixo existe uma paridade cuja morte é útil
>    (a paridade dessa solução).
> 2. `a_medida_o_literal_guarda_na_fofa`: em `phiFofa`, o eixo da variável 0 com a paridade 1 é útil.
> 3. `phiFofa2` [DEF], de três variáveis, com a única solução (V, V, F) (`a_luz_existe_na_fofa2`); o canto falha uma cláusula
>    (`o_canto_nao_e_luz_2`); ★ toda solução lê zero no eixo da variável 2, a do primeiro literal da cláusula sem par no canto
>    (`a_luz_toda_fora_do_primeiro_literal`), e a morte com a paridade 1 nesse eixo não é útil
>    (`a_morte_do_primeiro_literal_mata_a_luz_2`).
> 4. ★★ `a_medida_o_laco_cala_na_fofa2`: a partir do canto, com combustível 4, o laço final responde em silêncio, embora a
>    fórmula tenha solução.
> 5. ★★ `a_parede_do_literal_unico`: existe fórmula com solução, ponto de custo não nulo e eixo de um só literal, fora do span,
>    em que a morte com a paridade oposta não é útil.
>
> ## O que NÃO se afirma
>
> * `a_luz_sempre_tem_um_lado` escolhe o lado pela própria solução; uma regra que escolha o lado útil sem conhecer a solução
>   não é dada; segue [OPEN].
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ACartografiaDaParede.a_luz_sempre_tem_um_lado` (proof elided · prova elidida)

> ★ **O TEOREMA DO LADO CERTO**: havendo luz servida, para TODO eixo existe um valor que guarda luz —
> a paridade da própria luz. A existência é trivial e construtiva; o conteúdo do gate é a LEITURA: computar
> o lado do campo, sem visitar a luz.

```lean
theorem a_luz_sempre_tem_um_lado {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool)
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    ∃ v : ZMod 2, morteUtil φ S a v := …
```

**def** `TGLExt.ACartografiaDaParede.mascaraX0`

> [MEDIDA] A máscara de uma variável: o eixo de um literal só.

```lean
def mascaraX0 : Fin 2 → Bool := fun i => decide (i = 0)
```

**theorem** `TGLExt.ACartografiaDaParede.a_medida_o_literal_guarda_na_fofa` (proof elided · prova elidida)

> Medida positiva: na fofa, o eixo da variável 0 no lado oposto ao canto GUARDA a luz. (A regra do
> literal único funciona aí — a parede dela é outra fórmula.)

```lean
theorem a_medida_o_literal_guarda_na_fofa : morteUtil phiFofa [] mascaraX0 (1 : ZMod 2) := …
```

**def** `TGLExt.ACartografiaDaParede.phiFofa2`

> [MEDIDA] A fórmula-armadilha 2: luz única no ponto das duas primeiras acesas; o canto falha só a
> primeira cláusula; todos os vizinhos do canto sem melhora; e a primeira literal da cláusula morta é x₂ —
> que a luz NÃO flipa.

```lean
def phiFofa2 : CNF 3 := [[⟨2, true⟩, ⟨0, true⟩, ⟨1, true⟩], [⟨2, false⟩], [⟨0, false⟩, ⟨1, true⟩],
  [⟨0, true⟩, ⟨1, false⟩]]
```

**def** `TGLExt.ACartografiaDaParede.mascaraX2`

> A máscara da primeira literal da cláusula morta da armadilha 2.

```lean
def mascaraX2 : Fin 3 → Bool := fun i => decide (i = 2)
```

**def** `TGLExt.ACartografiaDaParede.luzFofa2`

> A luz da armadilha 2: as duas primeiras acesas.

```lean
def luzFofa2 : Fin 3 → Bool := fun i => decide (i = 0) || decide (i = 1)
```

**theorem** `TGLExt.ACartografiaDaParede.a_luz_existe_na_fofa2` (proof elided · prova elidida)

> A luz existe na armadilha 2.

```lean
theorem a_luz_existe_na_fofa2 : custoCNF phiFofa2 luzFofa2 = 0 := …
```

**theorem** `TGLExt.ACartografiaDaParede.o_canto_nao_e_luz_2` (proof elided · prova elidida)

> O canto da armadilha 2 falha exatamente uma cláusula.

```lean
theorem o_canto_nao_e_luz_2 : custoCNF phiFofa2 (fun _ => false) = 1 := …
```

**theorem** `TGLExt.ACartografiaDaParede.a_luz_toda_fora_do_primeiro_literal` (proof elided · prova elidida)

> ★ **TODA A LUZ FORA DO PRIMEIRO LITERAL**: qualquer solução da armadilha 2 lê zero na máscara de
> x₂ — o lado oposto ao poço, nesse eixo, está vazio de luz.

```lean
theorem a_luz_toda_fora_do_primeiro_literal :
    ∀ y : Fin 3 → Bool, custoCNF phiFofa2 y = 0 → paridade2 y mascaraX2 = 0 := …
```

**theorem** `TGLExt.ACartografiaDaParede.a_morte_do_primeiro_literal_mata_a_luz_2` (proof elided · prova elidida)

> ★ A morte no lado oposto, no eixo da primeira literal, não guarda luz nenhuma na armadilha 2.

```lean
theorem a_morte_do_primeiro_literal_mata_a_luz_2 :
    ¬ morteUtil phiFofa2 [] mascaraX2 (1 : ZMod 2) := …
```

**theorem** `TGLExt.ACartografiaDaParede.a_medida_o_laco_cala_na_fofa2` (proof elided · prova elidida)

> ★★ **A MEDIDA DO PROCESSO NA ARMADILHA 2**: do canto, com fuel de sobra, o laço final responde
> SILÊNCIO — com a luz existente.

```lean
theorem a_medida_o_laco_cala_na_fofa2 :
    (lacoFinal phiFofa2 4 [] (fun _ => false)).1 = none := …
```

**theorem** `TGLExt.ACartografiaDaParede.a_parede_do_literal_unico` (proof elided · prova elidida)

> ★★ **A PAREDE DO LITERAL ÚNICO**: existe configuração — eixo de uma variável só, poço sem par,
> transversal ao espectro, luz existente — em que a morte no lado oposto não guarda luz nenhuma. A regra do
> literal único também não realiza o gate.

```lean
theorem a_parede_do_literal_unico :
    ∃ (φ : CNF 3) (w a : Fin 3 → Bool),
      (∃ i : Fin 3, a = fun j => decide (j = i))
      ∧ custoCNF φ w ≠ 0
      ∧ ¬ eixoNoSpanB (([] : Espectro2 3).map Prod.fst) a = true
      ∧ ¬ morteUtil φ [] a (paridade2 w a + 1)
      ∧ (∃ y : Fin 3 → Bool, custoCNF φ y = 0) := …
```

### `TGLExt.ACicloDoLiteral` · v415 · 30 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ACicloDoLiteral.lean)

> # A simulação da máquina TM2: o ciclo do literal — o coração da verificação
>
> ## O que é
>
> Sobre a máquina `aMaquinaTM2` e as configurações `cfg` de `AFasesDaMaquina`, o ciclo de UM literal: ler o
> marcador com a polaridade, caminhar os ticks (o índice em unário), caminhar os bits da testemunha até a posição,
> ler o bit, comparar com a polaridade, restaurar a testemunha na ordem original — e rotear: satisfeito leva a
> `saltarResto`, falha leva a `proximoLiteralCheck`. É o trecho em que a máquina lê o bit da testemunha.
>
> Os custos abaixo são LIMITES SUPERIORES: `EvalsToInTime f a b m` afirma que `b` é alcançado a partir de `a` em no
> máximo `m` passos (por isso vale `custo_mono`, que só aumenta `m`).
>
> ## O que fica provado
>
> 1. Os passos elementares do ciclo: `passo_lerLiteral`, `passo_andarTicks_move`, `passo_andarTicks_fim`,
>    `passo_andarBits_move`, `passo_andarBits_fimTicks`, `passo_andarBits_fimBits`, `passo_lerBitAtual`,
>    `passo_esvaziarTicks_move`, `passo_esvaziarTicks_fim`, `passo_comparar_satisfeito`, `passo_comparar_falha`,
>    `passo_clausulaSatisfeita`, `passo_proximoLiteral`, `passo_restaurar_move`, `passo_restaurar_fim`.
> 2. Os laços: `fase_andarTicks` (os ticks à pilha de trabalho), `fase_andarBits_coberto` (a caminhada dos bits
>    quando o índice cabe na testemunha, `i ≤ |E|`), `fase_andarBits_alem` (a testemunha acaba antes, `|E| < i`:
>    o bit é ausente), `fase_esvaziarTicks` (descartar os ticks que sobram), `fase_restaurar` (o depósito `X` volta
>    à entrada como `X.reverse ++ e`: a testemunha devolvida na ordem original).
> 3. ★ Os três ciclos completos do literal, com limite de custo: `ciclo_literal_satisfeito` (no máximo `3·i + 7`
>    passos, destino `saltarResto`), `ciclo_literal_falha` (o bit na posição não é o esperado, inclusive em
>    `i = |E|`, onde não há bit: no máximo `3·i + 7`, destino `proximoLiteralCheck`), `ciclo_literal_fora` (índice
>    além da testemunha, `|E| < i`: no máximo `2·i + |E| + 7`, destino `proximoLiteralCheck` — o `none` da borda
>    falha o literal; quando `E` é a testemunha codificada, é o teste `bits[i]? == some b` da `verificaNaFita`,
>    ver `o_teste_e_o_da_fita`). Nos três, partindo com as pilhas de trabalho e de depósito vazias e com o símbolo
>    seguinte da fórmula diferente de tick, a testemunha volta intacta e essas pilhas terminam vazias. A ordem dos
>    argumentos de `cfg` é: rótulo, estado, entrada, fórmula, trabalho, depósito, saída.
> 4. A ponte semântica do bit: `bit_na_fita` (o símbolo na posição `i` da testemunha codificada) e
>    `o_teste_e_o_da_fita` (`(codificaBits bits)[i]? = esperado b ↔ (bits[i]? == some b)`: o teste da máquina é o
>    teste por literal da `verificaNaFita`).
>
> ## O que NÃO se afirma
>
> * O laço das cláusulas (a composição dos ciclos com `lerClausula`, `saltarResto`, `proximoLiteralCheck`) não é
>   provado neste módulo.
> * Este módulo não afirma que SAT se decide em tempo polinomial: prova os passos e os limites de custo do ciclo de
>   um literal, com a testemunha dada na fita.
> * Na …

**def** `TGLExt.ACicloDoLiteral.esperado`

> O bit esperado pela polaridade, como símbolo da fita.

```lean
def esperado (b : Bool) : Option Simbolo := if b then some Simbolo.um else some Simbolo.zero
```

**theorem** `TGLExt.ACicloDoLiteral.ou_none` (proof elided · prova elidida)

> `x <|> none` é o próprio `x`. (Auxiliar dos estados dos laços.)

```lean
theorem ou_none (x : Option Simbolo) : (x <|> none) = x := …
```

**def** `TGLExt.ACicloDoLiteral.evals_congr_inicio`

> Igualdade no início: os passos são os mesmos, a partida é reescrita. (Auxiliar da composição.)

```lean
def evals_congr_inicio {a₁ a₂ : Turing.TM2.Cfg stackAlphabet Rotulo Estado}
    {c : Option (Turing.TM2.Cfg stackAlphabet Rotulo Estado)} {m : ℕ}
    (h : a₁ = a₂) (hE : EvalsToInTime aMaquinaTM2.step a₁ c m) : EvalsToInTime aMaquinaTM2.step a₂ c m :=
  h ▸ hE
```

**theorem** `TGLExt.ACicloDoLiteral.passo_lerLiteral` (proof elided · prova elidida)

> Ler o marcador: a polaridade vai à bandeira; o índice (os ticks) fica na pilha da fórmula.

```lean
theorem passo_lerLiteral (v : Estado) (e : List Simbolo) (i : ℕ) (b : Bool) (rest t d : List Simbolo)
    (sa : List Bool) :
    aMaquinaTM2.step (cfg .lerLiteral v e (codificaLiteral (i, b) ++ rest) t d sa)
      = some (cfg .andarTicks (v.1, b, v.2.2) e (List.replicate i Simbolo.tick ++ rest) t d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_andarTicks_move` (proof elided · prova elidida)

> A caminhada dos ticks com tick à vista: move-o à pilha de trabalho.

```lean
theorem passo_andarTicks_move (v : Estado) (e : List Simbolo) (rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .andarTicks v e (Simbolo.tick :: rest) t d sa)
      = some (cfg .andarTicks (some Simbolo.tick, v.2.1, true) e rest (Simbolo.tick :: t) d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_andarTicks_fim` (proof elided · prova elidida)

> A caminhada dos ticks no fim do índice (o próximo símbolo não é tick): vai caminhar os bits.

```lean
theorem passo_andarTicks_fim (v : Estado) (e rest t d : List Simbolo) (sa : List Bool)
    (ht : rest.head? ≠ some Simbolo.tick) :
    aMaquinaTM2.step (cfg .andarTicks v e rest t d sa)
      = some (cfg .andarBits (v.1, v.2.1, false) e rest t d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_andarBits_move` (proof elided · prova elidida)

> A caminhada dos bits com tick e bit à vista: o tick sai da pilha de trabalho, o bit vai ao depósito.

```lean
theorem passo_andarBits_move (v : Estado) (s : Simbolo) (restE rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .andarBits v (s :: restE) rest (Simbolo.tick :: t) d sa)
      = some (cfg .andarBits (some s, v.2.1, false) restE rest t (s :: d) sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_andarBits_fimTicks` (proof elided · prova elidida)

> A caminhada dos bits com os ticks pagos: vai ler o bit da posição.

```lean
theorem passo_andarBits_fimTicks (v : Estado) (e rest d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .andarBits v e rest [] d sa)
      = some (cfg .lerBitAtual (v.1, v.2.1, true) e rest [] d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_andarBits_fimBits` (proof elided · prova elidida)

> A caminhada dos bits com a testemunha esgotada antes dos ticks: vai esvaziar os ticks (o bit é ausente).

```lean
theorem passo_andarBits_fimBits (v : Estado) (rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .andarBits v [] rest (Simbolo.tick :: t) d sa)
      = some (cfg .esvaziarTicks (v.1, v.2.1, true) [] rest (Simbolo.tick :: t) d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_lerBitAtual` (proof elided · prova elidida)

> Ler o bit da posição: o carregador recebe a cabeça da testemunha restante (ou `none` na borda).

```lean
theorem passo_lerBitAtual (v : Estado) (e rest d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .lerBitAtual v e rest [] d sa)
      = some (cfg .comparar (e.head?, v.2.1, v.2.2) e rest [] d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_esvaziarTicks_move` (proof elided · prova elidida)

> Esvaziar os ticks com tick à vista: descarta-o.

```lean
theorem passo_esvaziarTicks_move (v : Estado) (e rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .esvaziarTicks v e rest (Simbolo.tick :: t) d sa)
      = some (cfg .esvaziarTicks (v.1, v.2.1, false) e rest t d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_esvaziarTicks_fim` (proof elided · prova elidida)

> Esvaziar os ticks no fim: o carregador fica `none` (o bit ausente) e vai comparar.

```lean
theorem passo_esvaziarTicks_fim (v : Estado) (e rest d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .esvaziarTicks v e rest [] d sa)
      = some (cfg .comparar (none, v.2.1, true) e rest [] d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_comparar_satisfeito` (proof elided · prova elidida)

> Comparar com acerto: a bandeira fica verdadeira e vai marcar a cláusula como satisfeita.

```lean
theorem passo_comparar_satisfeito (v : Estado) (e rest t d : List Simbolo) (sa : List Bool)
    (h : v.1 = (if v.2.1 then some Simbolo.um else some Simbolo.zero)) :
    aMaquinaTM2.step (cfg .comparar v e rest t d sa)
      = some (cfg .clausulaSatisfeita (none, true, v.2.2) e rest t d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_comparar_falha` (proof elided · prova elidida)

> Comparar sem acerto: a bandeira fica falsa e vai ao próximo literal.

```lean
theorem passo_comparar_falha (v : Estado) (e rest t d : List Simbolo) (sa : List Bool)
    (h : ¬ (v.1 = (if v.2.1 then some Simbolo.um else some Simbolo.zero))) :
    aMaquinaTM2.step (cfg .comparar v e rest t d sa)
      = some (cfg .proximoLiteral (none, false, v.2.2) e rest t d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_clausulaSatisfeita` (proof elided · prova elidida)

> Marcar a rota «satisfeito»: vai restaurar.

```lean
theorem passo_clausulaSatisfeita (v : Estado) (e rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .clausulaSatisfeita v e rest t d sa)
      = some (cfg .restaurar (v.1, v.2.1, true) e rest t d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_proximoLiteral` (proof elided · prova elidida)

> Marcar a rota «falhou»: vai restaurar.

```lean
theorem passo_proximoLiteral (v : Estado) (e rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .proximoLiteral v e rest t d sa)
      = some (cfg .restaurar (v.1, v.2.1, false) e rest t d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_restaurar_move` (proof elided · prova elidida)

> O restaurar com bit no depósito: devolve-o à entrada.

```lean
theorem passo_restaurar_move (v : Estado) (s : Simbolo) (e rest t d : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .restaurar v e rest t (s :: d) sa)
      = some (cfg .restaurar (some s, false, v.2.2) (s :: e) rest t d sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.passo_restaurar_fim` (proof elided · prova elidida)

> O restaurar no fim: segue a rota marcada.

```lean
theorem passo_restaurar_fim (v : Estado) (e rest t : List Simbolo) (sa : List Bool) :
    aMaquinaTM2.step (cfg .restaurar v e rest t [] sa)
      = some (cfg (if v.2.2 then Rotulo.saltarResto else Rotulo.proximoLiteralCheck)
          (v.1, true, v.2.2) e rest t [] sa) := …
```

**theorem** `TGLExt.ACicloDoLiteral.replicate_snoc` (proof elided · prova elidida)

> A acumulação dos ticks: mais um tick no fim da invertida é um tick no início da direta. (Auxiliar.)

```lean
theorem replicate_snoc (i : ℕ) (T : List Simbolo) :
    List.replicate i Simbolo.tick ++ (Simbolo.tick :: T) = (Simbolo.tick :: List.replicate i Simbolo.tick) ++ T := …
```

**def** `TGLExt.ACicloDoLiteral.fase_andarTicks`

> ★ O LAÇO DOS TICKS: o índice sai da pilha da fórmula para a pilha de trabalho. No máximo `i + 1` passos
> (um por tick, mais a detecção do fim).

```lean
def fase_andarTicks (v : Estado) (e : List Simbolo) (i : ℕ) (rest T d : List Simbolo) (sa : List Bool)
    (ht : rest.head? ≠ some Simbolo.tick) :
    EvalsToInTime aMaquinaTM2.step (cfg .andarTicks v e (List.replicate i Simbolo.tick ++ rest) T d sa)
      (some (cfg .andarBits ((List.replicate i Simbolo.tick).reverse.head? <|> v.1, v.2.1, false) e rest
        (List.replicate i Simbolo.tick ++ T) d sa)) (i + 1) := …
```

**def** `TGLExt.ACicloDoLiteral.fase_andarBits_coberto`

> ★ O LAÇO DOS BITS, COM O ÍNDICE NA TESTEMUNHA: `i` bits vão ao depósito (invertidos), a testemunha fica a
> partir da posição `i`. No máximo `i + 1` passos (um por bit, mais a detecção).

```lean
def fase_andarBits_coberto (v : Estado) (i : ℕ) (E rest D : List Simbolo) (sa : List Bool) (hi : i ≤ E.length) :
    EvalsToInTime aMaquinaTM2.step (cfg .andarBits v E rest (List.replicate i Simbolo.tick) D sa)
      (some (cfg .lerBitAtual ((E.take i).reverse.head? <|> v.1, v.2.1, true) (E.drop i) rest []
        ((E.take i).reverse ++ D) sa)) (i + 1) := …
```

**def** `TGLExt.ACicloDoLiteral.fase_andarBits_alem`

> ★ O LAÇO DOS BITS, COM O ÍNDICE ALÉM DA TESTEMUNHA: a testemunha esvazia-se inteira ao depósito, e os
> ticks que sobram ficam para o esvaziamento. No máximo `|E| + 1` passos (um por bit, mais a detecção).

```lean
def fase_andarBits_alem (v : Estado) (i : ℕ) (E rest D : List Simbolo) (sa : List Bool) (hi : E.length < i) :
    EvalsToInTime aMaquinaTM2.step (cfg .andarBits v E rest (List.replicate i Simbolo.tick) D sa)
      (some (cfg .esvaziarTicks (E.reverse.head? <|> v.1, v.2.1, true) [] rest
        (List.replicate (i - E.length) Simbolo.tick) (E.reverse ++ D) sa)) (E.length + 1) := …
```

**def** `TGLExt.ACicloDoLiteral.fase_esvaziarTicks`

> ★ O ESVAZIAMENTO DOS TICKS: descarta os que sobram, com o carregador `none` (o bit ausente). No máximo
> `j + 1` passos.

```lean
def fase_esvaziarTicks (v : Estado) (j : ℕ) (e rest D : List Simbolo) (sa : List Bool) :
    EvalsToInTime aMaquinaTM2.step (cfg .esvaziarTicks v e rest (List.replicate j Simbolo.tick) D sa)
      (some (cfg .comparar (none, v.2.1, true) e rest [] D sa)) (j + 1) := by
  induction j generalizing v with
  | zero =>
    exact evals_congr_inicio (by simp [List.replicate_zero]) (passo_unico (passo_esvaziarTicks_fim v e rest D sa))
  | succ j ih =>
    have h1 := passo_esvaziarTicks_move v e rest (List.replicate j Simbolo.tick) D sa
    have h2 := ih (v.1, v.2.1, false)
    exact evals_congr_inicio (by simp [List.replicate_succ])
      (EvalsToInTime.trans _ _ _ _ _ _ (passo_unico h1) h2)
```

**def** `TGLExt.ACicloDoLiteral.fase_restaurar`

> ★ O RESTAURAR: o depósito `X` volta à entrada como `X.reverse ++ e` (a ordem original) e a máquina segue a
> rota marcada. No máximo `|X| + 1` passos (um por símbolo, mais a detecção).

```lean
def fase_restaurar (v : Estado) (X e rest t : List Simbolo) (sa : List Bool) :
    EvalsToInTime aMaquinaTM2.step (cfg .restaurar v e rest t X sa)
      (some (cfg (if v.2.2 then Rotulo.saltarResto else Rotulo.proximoLiteralCheck)
        (X.reverse.head? <|> v.1, true, v.2.2) (X.reverse ++ e) rest t [] sa)) (X.length + 1) := …
```

**theorem** `TGLExt.ACicloDoLiteral.alcance_da_leitura` (proof elided · prova elidida)

> A testemunha tem a posição lida. (Auxiliar da composição.)

```lean
theorem alcance_da_leitura {E : List Simbolo} {i : ℕ} {w : Simbolo} (h : E[i]? = some w) :
    i < E.length := …
```

**def** `TGLExt.ACicloDoLiteral.ciclo_literal_satisfeito`

> ★ **O CICLO DO LITERAL COM ACERTO**: o bit na posição do índice é o esperado pela polaridade — a máquina vai
> a `saltarResto`, com a testemunha intacta e as pilhas de trabalho vazias. No máximo `3·i + 7` passos.

```lean
def ciclo_literal_satisfeito (v : Estado) (i : ℕ) (b : Bool) (rest E : List Simbolo) (sa : List Bool)
    (ht : rest.head? ≠ some Simbolo.tick) (hbit : E[i]? = esperado b) :
    EvalsToInTime aMaquinaTM2.step (cfg .lerLiteral v E (codificaLiteral (i, b) ++ rest) [] [] sa)
      (some (cfg .saltarResto ((E.take i).head?, true, true) E rest [] [] sa)) (3 * i + 7) := …
```

**def** `TGLExt.ACicloDoLiteral.ciclo_literal_falha`

> ★ **O CICLO DO LITERAL SEM ACERTO, NO ALCANCE** (`i ≤ |E|`): o bit na posição não é o esperado (em
> `i = |E|` não há bit) — a máquina vai a `proximoLiteralCheck`, com a testemunha intacta. No máximo `3·i + 7`
> passos.

```lean
def ciclo_literal_falha (v : Estado) (i : ℕ) (b : Bool) (rest E : List Simbolo) (sa : List Bool)
    (ht : rest.head? ≠ some Simbolo.tick) (hi : i ≤ E.length) (hne : E[i]? ≠ esperado b) :
    EvalsToInTime aMaquinaTM2.step (cfg .lerLiteral v E (codificaLiteral (i, b) ++ rest) [] [] sa)
      (some (cfg .proximoLiteralCheck ((E.take i).head?, true, false) E rest [] [] sa)) (3 * i + 7) := …
```

**def** `TGLExt.ACicloDoLiteral.ciclo_literal_fora`

> ★ **O CICLO DO LITERAL ALÉM DA TESTEMUNHA**: o índice não tem bit — o `none` da borda falha o literal, como
> na `verificaNaFita` — e a máquina vai a `proximoLiteralCheck`, com a testemunha intacta. No máximo
> `2·i + |E| + 7` passos.

```lean
def ciclo_literal_fora (v : Estado) (i : ℕ) (b : Bool) (rest E : List Simbolo) (sa : List Bool)
    (ht : rest.head? ≠ some Simbolo.tick) (hi : E.length < i) :
    EvalsToInTime aMaquinaTM2.step (cfg .lerLiteral v E (codificaLiteral (i, b) ++ rest) [] [] sa)
      (some (cfg .proximoLiteralCheck (E.head?, true, false) E rest [] [] sa)) (2 * i + E.length + 7) := …
```

**theorem** `TGLExt.ACicloDoLiteral.bit_na_fita` (proof elided · prova elidida)

> O bit na posição `i` da testemunha na fita é o mapeamento do bit da testemunha. (Auxiliar da ponte.)

```lean
theorem bit_na_fita (bits : List Bool) (i : ℕ) :
    (codificaBits bits)[i]? = (bits[i]?).map fun b => if b then Simbolo.um else Simbolo.zero := …
```

**theorem** `TGLExt.ACicloDoLiteral.o_teste_e_o_da_fita` (proof elided · prova elidida)

> ★ **O TESTE DA MÁQUINA É O TESTE DA FITA**: conferir o símbolo esperado na posição é o `==` da
> `verificaNaFita`.

```lean
theorem o_teste_e_o_da_fita (bits : List Bool) (i : ℕ) (b : Bool) :
    ((codificaBits bits)[i]? = esperado b) ↔ (bits[i]? == some b) := …
```

### `TGLExt.ACompletude` · v415 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ACompletude.lean)

> # O laço final: o eco fiel e a luz guardada sob a hipótese nomeada
>
> ## O que é
>
> O laço final (`lacoFinal`) desce fiel a partir do ponto dado; se o poço satisfaz a fórmula, responde com ele; se o eixo da
> morte no poço está no span dos eixos já lidos (`eixoNoSpanB`, a checagem computável), para em silêncio; senão, registra no
> espectro a paridade OPOSTA à do poço nesse eixo e recomeça do ponto que o resolvedor construtivo devolve. O combustível
> limita o número de voltas.
>
> ## O que fica provado [REAL]
>
> 1. `eixoNoSpanB_sadia`: se a checagem computável dispara, o eixo está no span dos eixos.
> 2. ★ `o_eco_do_laco_final_e_fiel`: quando o laço responde com um ponto, esse ponto tem custo zero (é testemunha).
> 3. ★ `o_laco_preserva_a_luz`: sob a hipótese nomeada `hgates` (em todo poço que não satisfaz e cujo eixo de morte está fora
>    do span, a morte com a paridade oposta é sadia), se o espectro inicial é servido por toda solução, todo espectro que o
>    laço alcança também é.
> 4. `a_completude_condicional`: se uma solução serve o espectro e todo ponto que serve o espectro é `x`, então `x` é
>    solução. Este teorema não envolve o laço nem a hipótese `hgates`.
>
> ## O que NÃO se afirma
>
> * Que o laço responda com eco quando há solução: ele pode parar em silêncio (eixo no span) ou esgotar o combustível; a
>   completude do laço segue [OPEN].
> * A hipótese `hgates` (a condição por morte em geral) não está provada.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.ACompletude.eixoNoSpanB`

> [DEF] A checagem do span, computável: o eixo é o xor de uma sub-lista dos eixos.

```lean
def eixoNoSpanB {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool) : Bool :=
  axes.sublists.any (fun sub => decide (xorComb sub = a))
```

**theorem** `TGLExt.ACompletude.eixoNoSpanB_sadia` (proof elided · prova elidida)

> ★ A checagem computável é sadia: se ela dispara, o eixo está mesmo no span. (Auxiliar do processo; a
> volta — a completude da checagem — é a invariância do xor por reordenação, nomeada.)

```lean
theorem eixoNoSpanB_sadia {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool) :
    eixoNoSpanB axes a = true → eixoNoSpan axes a := …
```

**def** `TGLExt.ACompletude.lacoFinal`

> [DEF] O laço final: desce fiel; se o poço satisfaz, o eco; senão, se o eixo da morte não é transversal,
> o silêncio; senão, a morte no lado OPOSTO (a paridade flipada) e a ressurreição construída. Devolve o eco
> (ou o silêncio) e o espectro final, para a contagem.

```lean
def lacoFinal {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      let a := eixoDaMorteDe φ w
      let v := paridade2 w a + 1
      if eixoNoSpanB (S.map Prod.fst) a then (none, S)
      else lacoFinal φ fuel (S ++ [(a, v)]) (ressurreicaoConstrutiva (S ++ [(a, v)]))
```

**theorem** `TGLExt.ACompletude.o_eco_do_laco_final_e_fiel` (proof elided · prova elidida)

> ★ O eco do laço final é fiel por construção: responde só com ponto de altura zero.

```lean
theorem o_eco_do_laco_final_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (S' : Espectro2 n),
      lacoFinal φ fuel S x = (some w, S') → custoCNF φ w = 0 := …
```

**theorem** `TGLExt.ACompletude.o_laco_preserva_a_luz` (proof elided · prova elidida)

> ★ **O LAÇO PRESERVA A LUZ**: sob a morte sadia e a transversalidade em cada poço, todo espectro
> alcançado pelo laço guarda toda solução; e a solução servida inicial segue servida.

```lean
theorem o_laco_preserva_a_luz {n : ℕ} (φ : CNF n)
    (hgates : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
      morteSadia φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1)) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      (∀ y : Fin n → Bool, custoCNF φ y = 0 → serveEspectro2 y S = true) →
      ∀ y : Fin n → Bool, custoCNF φ y = 0 →
        serveEspectro2 y (lacoFinal φ fuel S x).2 = true := …
```

**theorem** `TGLExt.ACompletude.a_completude_condicional` (proof elided · prova elidida)

> Se uma solução serve o espectro (`hcons`) e todo ponto que serve o espectro é `x` (`hunico`), então `x` é
> solução. Não envolve o laço nem a hipótese da morte sadia.

```lean
theorem a_completude_condicional {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hcons : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true)
    (hunico : ∀ y : Fin n → Bool, serveEspectro2 y S = true → y = x) :
    custoCNF φ x = 0 := …
```

### `TGLExt.ACompletudeFinal` · v415 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ACompletudeFinal.lean)

> # O ponto único que guarda a luz; o laço final, de novo
>
> ## O que fica provado [REAL]
>
> 1. ★ `o_poco_final_e_a_luz`: se todo ponto de custo zero serve o espectro (`hguarda`), algum ponto tem custo zero (`hcons`)
>    e todo ponto que serve o espectro é `x` (`hunico`), então `x` tem custo zero.
> 2. `a_completude_final`: sob a hipótese nomeada `hgates` e com o espectro inicial servido por toda solução, quando o laço
>    final responde com um ponto, esse ponto tem custo zero; e o espectro final é servido por toda solução. São as mesmas
>    duas propriedades de `AFechamentoFinal.o_fechamento`.
>
> ## O que NÃO se afirma
>
> * Que o laço chegue a um espectro servido por um único ponto, nem que responda com eco quando há solução: a completude do
>   laço segue [OPEN].
> * A hipótese `hgates` não está provada.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ACompletudeFinal.o_poco_final_e_a_luz` (proof elided · prova elidida)

> ★ **O POÇO FINAL É A LUZ**: quando o resíduo guarda toda solução e segue habitado e é único, o ponto é
> solução. (A forma do singleton, a ponte com a completude condicional.)

```lean
theorem o_poco_final_e_a_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hguarda : ∀ y : Fin n → Bool, custoCNF φ y = 0 → serveEspectro2 y S = true)
    (hcons : ∃ y : Fin n → Bool, custoCNF φ y = 0)
    (hunico : ∀ y : Fin n → Bool, serveEspectro2 y S = true → y = x) :
    custoCNF φ x = 0 := …
```

**theorem** `TGLExt.ACompletudeFinal.a_completude_final` (proof elided · prova elidida)

> Sob a hipótese `hgates` e com o espectro inicial servido por toda solução (`hguarda`): quando o laço final
> responde com um ponto, esse ponto tem custo zero; e o espectro final é servido por toda solução (as mesmas duas
> propriedades de `o_fechamento`). Não diz que o laço responda.

```lean
theorem a_completude_final {n : ℕ} (φ : CNF n)
    (hgates : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
      morteSadia φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1))
    (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (hguarda : ∀ y : Fin n → Bool, custoCNF φ y = 0 → serveEspectro2 y S = true) :
    (∀ w : Fin n → Bool, ∀ S' : Espectro2 n, lacoFinal φ fuel S x = (some w, S') → custoCNF φ w = 0)
      ∧ (∀ y : Fin n → Bool, custoCNF φ y = 0 →
          serveEspectro2 y (lacoFinal φ fuel S x).2 = true) := …
```

### `TGLExt.AContagemDaTensao` · v415 · 7 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AContagemDaTensao.lean)

> # A contagem da tensão: o laço registra no máximo n equações
>
> ## O que é
>
> A contagem das equações que o laço da tensão (`ATensaoFundamental.lacoDaTensao`) registra, pelo posto da base escalonada
> (`OPostoDoEscalonado`).
>
> ## O que fica provado [REAL]
>
> 1. `encontra_satisfaz`: o elemento que `find?` devolve satisfaz o predicado.
> 2. `lacoDaTensao_passo`: um passo do laço ou deixa o espectro como está (eco ou silêncio), ou registra uma literal de
>    retorno útil e segue do espectro acrescido.
> 3. `inserirEscalonado_length_ge`, `oEscalonado_mono_snoc`: a inserção nunca encolhe a base.
> 4. ★ `lacoDaTensao_rank_mono`: o posto não decresce ao longo do laço.
> 5. ★★ `a_tensao_conta_as_mortes`: as equações que o laço registra não passam do crescimento do posto.
> 6. ★★ `a_tensao_faz_no_maximo_n_mortes`: com qualquer combustível, o laço registra no máximo n equações além das do
>    espectro de partida.
>
> ## O que NÃO se afirma
>
> * Que o laço responda com eco em toda fórmula que tem solução: a completude em geral segue [OPEN].
> * O custo de cada passo na fita, ou que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AContagemDaTensao.encontra_satisfaz` (proof elided · prova elidida)

> O `find?` satisfaz o predicado. (Micro-lema da extração do guarda do laço.)

```lean
theorem encontra_satisfaz {α : Type} (p : α → Bool) :
    ∀ (l : List α) (a : α), l.find? p = some a → p a = true := …
```

**theorem** `TGLExt.AContagemDaTensao.lacoDaTensao_passo` (proof elided · prova elidida)

> ★ **O PASSO DO LAÇO, DE UMA VEZ**: ou o espectro não muda (eco ou silêncio), ou o laço registra uma literal de
> retorno útil (`retornoUtil`) e segue do espectro acrescido.

```lean
theorem lacoDaTensao_passo {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool) :
    (lacoDaTensao φ (fuel + 1) S x).2 = S ∨
      ∃ (l : Literal n), retornoUtil S l = true ∧
        (lacoDaTensao φ (fuel + 1) S x).2 =
          (lacoDaTensao φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
            (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))).2 := …
```

**theorem** `TGLExt.AContagemDaTensao.inserirEscalonado_length_ge` (proof elided · prova elidida)

> A inserção nunca encolhe a base.

```lean
theorem inserirEscalonado_length_ge {n : ℕ} (e : (Fin n → Bool) × ZMod 2) (ps : Espectro2 n) :
    (inserirEscalonado e ps).length ≥ ps.length := …
```

**theorem** `TGLExt.AContagemDaTensao.oEscalonado_mono_snoc` (proof elided · prova elidida)

> O posto do acrescentado não decresce.

```lean
theorem oEscalonado_mono_snoc {n : ℕ} (S : Espectro2 n) (e : (Fin n → Bool) × ZMod 2) :
    (oEscalonado (S ++ [e])).length ≥ (oEscalonado S).length := …
```

**theorem** `TGLExt.AContagemDaTensao.lacoDaTensao_rank_mono` (proof elided · prova elidida)

> ★ O posto não decresce ao longo do laço da tensão.

```lean
theorem lacoDaTensao_rank_mono {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      (oEscalonado (lacoDaTensao φ fuel S x).2).length ≥ (oEscalonado S).length := …
```

**theorem** `TGLExt.AContagemDaTensao.a_tensao_conta_as_mortes` (proof elided · prova elidida)

> ★★ **A CONTAGEM DA TENSÃO**: as equações que o laço registra não passam do crescimento do posto (cada registro
> cresce o posto de exatamente um).

```lean
theorem a_tensao_conta_as_mortes {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      ((lacoDaTensao φ fuel S x).2).length + (oEscalonado S).length
        ≤ S.length + (oEscalonado (lacoDaTensao φ fuel S x).2).length := …
```

**theorem** `TGLExt.AContagemDaTensao.a_tensao_faz_no_maximo_n_mortes` (proof elided · prova elidida)

> ★★ Com qualquer combustível, o laço da tensão registra no máximo n equações além das do espectro de partida; n é o
> número de variáveis.

```lean
theorem a_tensao_faz_no_maximo_n_mortes {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n)
    (x : Fin n → Bool) :
    ((lacoDaTensao φ fuel S x).2).length ≤ S.length + n := …
```

### `TGLExt.AContagemDaTensaoMinima` · v415 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AContagemDaTensaoMinima.lean)

> # A contagem e a montagem da tensão mínima
>
> ## O que é
>
> A contagem e a montagem condicional, escritas para o laço da tensão mínima: a literal escolhida é limpa; o laço registra no
> máximo n equações; e, sob a hipótese nomeada `hgate`, com solução que serve o espectro e combustível bastante, o laço responde
> com eco.
>
> ## O que fica provado [REAL]
>
> 1. `foldl_some_mem`: a dobra do mínimo devolve sempre um membro da lista ou a semente.
> 2. ★ `o_minimo_e_limpo`: a literal escolhida pelo mínimo é limpa (de retorno útil e não condenada).
> 3. `lacoDaTensaoMinima_passo` e `lacoDaTensaoMinima_passo_completo`: a análise do passo.
> 4. ★★ `a_tensao_minima_faz_no_maximo_n_mortes`: o laço registra no máximo n equações.
> 5. ★★ `o_processo_da_tensao_minima_ecoa` e `o_processo_minimo_completo_ecoa`: a montagem condicional, sob `hgate`.
>
> ## O que NÃO se afirma
>
> * Que `hgate` valha: ela é, por definição, a hipótese da montagem (`AMedidaDaHipoteseDaMontagem.HipoteseDaMontagem`) e é
>   falsa em fórmulas satisfazíveis de três e de quatro variáveis (`AMedidaDaPonteDoDecisor`); nelas a montagem vale no vazio.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AContagemDaTensaoMinima.foldl_some_mem` (proof elided · prova elidida)

> A dobra do mínimo devolve um membro da lista ou a semente. (Auxiliar da limpeza da escolha.)

```lean
theorem foldl_some_mem {n : ℕ} (φ : CNF n) (S : Espectro2 n) :
    ∀ (Cs : Clausula n) (acc : Option (Literal n)) (l : Literal n),
      (Cs.foldl (fun acc l => match acc with
          | none => some l
          | some m => if custoDoRetorno φ S l < custoDoRetorno φ S m then some l else some m)
        acc = some l) →
      acc = some l ∨ l ∈ Cs := …
```

**theorem** `TGLExt.AContagemDaTensaoMinima.o_minimo_e_limpo` (proof elided · prova elidida)

> ★ A literal escolhida pelo mínimo é limpa: retornável e não-condenada. (Auxiliar da contagem e da
> montagem.)

```lean
theorem o_minimo_e_limpo {n : ℕ} (φ : CNF n) (S : Espectro2 n) (C : Clausula n) (l : Literal n)
    (h : literalDoRetornoMinimo φ S C = some l) :
    retornoUtil S l = true ∧ condenadaNoCampo φ S l = false := …
```

**theorem** `TGLExt.AContagemDaTensaoMinima.lacoDaTensaoMinima_passo` (proof elided · prova elidida)

> A análise do passo do laço mínimo.

```lean
theorem lacoDaTensaoMinima_passo {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool) :
    (lacoDaTensaoMinima φ (fuel + 1) S x).2 = S ∨
      ∃ (l : Literal n), retornoUtil S l = true ∧
        (lacoDaTensaoMinima φ (fuel + 1) S x).2 =
          (lacoDaTensaoMinima φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
            (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))).2 := …
```

**theorem** `TGLExt.AContagemDaTensaoMinima.a_tensao_minima_conta_as_mortes` (proof elided · prova elidida)

> ★★ **A CONTAGEM DA TENSÃO MÍNIMA**: o laço corrigido registra no máximo n equações.

```lean
theorem a_tensao_minima_conta_as_mortes {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      ((lacoDaTensaoMinima φ fuel S x).2).length + (oEscalonado S).length
        ≤ S.length + (oEscalonado (lacoDaTensaoMinima φ fuel S x).2).length := …
```

**theorem** `TGLExt.AContagemDaTensaoMinima.a_tensao_minima_faz_no_maximo_n_mortes` (proof elided · prova elidida)

> ★★ O laço mínimo é finito: no máximo n mortes.

```lean
theorem a_tensao_minima_faz_no_maximo_n_mortes {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n)
    (x : Fin n → Bool) :
    ((lacoDaTensaoMinima φ fuel S x).2).length ≤ S.length + n := …
```

**theorem** `TGLExt.AContagemDaTensaoMinima.lacoDaTensaoMinima_passo_completo` (proof elided · prova elidida)

> A tricotomia do passo do laço mínimo, no nível do par.

```lean
theorem lacoDaTensaoMinima_passo_completo {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n)
    (x : Fin n → Bool) :
    (∃ w : Fin n → Bool, custoCNF φ w = 0 ∧ lacoDaTensaoMinima φ (fuel + 1) S x = (some w, S)) ∨
    (lacoDaTensaoMinima φ (fuel + 1) S x = (none, S)) ∨
    (∃ (l : Literal n) (C : Clausula n),
      primeiraSemPar φ (descerGenerico passoFiel φ S φ.length ([], x)).2 = some C ∧
      literalDoRetornoMinimo φ S C = some l ∧
      lacoDaTensaoMinima φ (fuel + 1) S x =
        lacoDaTensaoMinima φ fuel (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])
          (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))) := …
```

**theorem** `TGLExt.AContagemDaTensaoMinima.o_processo_da_tensao_minima_ecoa` (proof elided · prova elidida)

> ★★ **A MONTAGEM PARA O LAÇO CORRIGIDO**: sob o gate (toda literal limpa de cláusula morta preserva
> alguma luz), com luz servida e fuel cobrindo o que falta de posto + 1, o laço da tensão mínima ecoa.

```lean
theorem o_processo_da_tensao_minima_ecoa {n : ℕ} (φ : CNF n)
    (hgate : ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
      serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
      retornoUtil S l = true → condenadaNoCampo φ S l = false →
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true ∧
        serveEq y (mascaraDeLiteral l, valorDeLiteral l)) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      serveEspectro2 x S = true →
      (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) →
      (oEscalonado S).length + fuel ≥ n + 1 →
      (lacoDaTensaoMinima φ fuel S x).1.isSome = true := …
```

**theorem** `TGLExt.AContagemDaTensaoMinima.o_processo_minimo_completo_ecoa` (proof elided · prova elidida)

> ★★ **O PROCESSO MÍNIMO COMPLETO ECOA**: o corolário no processo inteiro.

```lean
theorem o_processo_minimo_completo_ecoa {n : ℕ} (φ : CNF n)
    (hgate : ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
      serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
      retornoUtil S l = true → condenadaNoCampo φ S l = false →
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true ∧
        serveEq y (mascaraDeLiteral l, valorDeLiteral l))
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0) :
    (processoDaTensaoMinima φ (n + 1) (fun _ => false)).1.isSome = true := …
```

### `TGLExt.AContagemDasMortes` · v415 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AContagemDasMortes.lean)

> # A contagem das mortes: a cadeia que divide é curta, e o contrato final
>
> ## O que é
>
> Uma cadeia de equações de paridade sobre o cubo de `n` bits divide quando cada equação nova toma os dois valores
> dentro do resíduo das anteriores (`divideSempre`). Este módulo conta: numa cadeia que divide, cada equação parte o
> resíduo ao meio, logo o resíduo vezes `2^(comprimento)` é `2ⁿ`, e uma cadeia que divide com resíduo não vazio tem
> comprimento no máximo `n`. A prova não usa posto nem módulos: usa a translação por xor (`fibras_iguais`, de
> `TGLExt.AMorteEARessurreicao`, isto é, a aditividade da paridade sobre `ZMod 2`) e a contagem.
>
> O módulo também nomeia um contrato, `AVerdadeFinal`, sobre uma dinâmica com passo, eixo da morte, ressurreição e eco,
> e prova `o_eco_e_a_luz` sob ele. Esse contrato não é cumprido por nenhuma dinâmica (ver «O que NÃO se afirma»).
>
> ## O que fica provado [REAL]
>
> 1. `recSnoc`: o princípio de indução por cauda em listas (provar para `[]` e herdar de `l` para `l ++ [a]`).
> 2. `card_cubo`: o cubo `Fin n → Bool` tem `2ⁿ` pontos.
> 3. `divideSempre_cauda`: se `S₀ ++ [e]` divide, `S₀` divide.
> 4. `a_morte_parte_o_residuo_qualquer_valor`: se o resíduo de `S` contém pontos de paridade 0 e de paridade 1 no eixo
>    `a`, então, para qualquer valor `v`, o dobro da cardinalidade do resíduo de `S ++ [(a, v)]` é a cardinalidade do
>    resíduo de `S`.
> 5. `a_cadeia_que_divide_mede`: se `divideSempre S`, a cardinalidade do resíduo de `S` vezes `2 ^ S.length` é `2ⁿ`.
> 6. `a_cadeia_que_divide_e_curta`: se `divideSempre S` e o resíduo de `S` é não vazio, então `S.length ≤ n`.
> 7. `o_veredito_verdadeiro_na_paz`: um ponto de custo zero testemunha `SAT φ`.
> 8. `o_eco_e_a_luz`: sob o contrato `AVerdadeFinal d`, existe `x` com `d.eco φ = some x` se e somente se `SAT φ`.
>    A prova usa só os campos `ecoFiel` e `ecoVem`.
>
> [DERIVED] As hipóteses de `a_cadeia_que_divide_e_curta` podem ser cumpridas: a cadeia vazia cumpre `divideSempre`
> (não há decomposição `[] = S₀ ++ [(a, v)] ++ S₁`) e o seu resíduo é o cubo inteiro, que é não vazio. O teorema não é
> vácuo. Este arquivo não prova um exemplo; a verificação é imediata.
>
> ## Leituras [INPUT/ONTO]
>
> * Cada equação da cadeia é lida como uma «morte», e o resíduo como a luz que resta; o limite `S.length ≤ n` é lido
>   como o posto do espaço de `n` bits obtido por contagem, e as `n + 1` leituras como `n` mortes mais a leitura final
>   do ponto único. [DERIVED] Que uma cadeia que divide de comprimento `n` deixe um ponto só segue de
>   `a_cadeia_que_divide_mede` com `S.length = n`; mas nenhum teorema aqui mostra que exista uma cadeia que divide de
>   comprimento `n`: o limite `n` não foi mostrado atingível.
> * Cada morte parte o resíduo ao meio: a perda por morte é lida como um bit, isto é, `ln 2` nat (o fator 2 de
>   `a_morte_parte_o_residuo_qualquer_valor`).
> * [OPEN] A tese de que `n + 1` leituras devolvem a solução (lida como o ACOM) não está provada neste módulo.
> * O eco é lido como a resposta do processo: a testemunha, ou o silên …

**theorem** `TGLExt.AContagemDasMortes.recSnoc` (proof elided · prova elidida)

> [REAL] O princípio de indução por cauda: provar para `[]` e herdar de `l` para `l ++ [a]`. (Auxiliar da
> cadeia.)

```lean
theorem recSnoc {α : Type} {motive : List α → Prop} (vazio : motive [])
    (snoc : ∀ (l : List α) (a : α), motive l → motive (l ++ [a])) : ∀ l, motive l := …
```

**theorem** `TGLExt.AContagemDasMortes.card_cubo` (proof elided · prova elidida)

> [REAL] O cubo de `n` bits tem `2ⁿ` pontos. (Auxiliar da contagem.)

```lean
theorem card_cubo : Fintype.card (Fin n → Bool) = 2 ^ n := …
```

**def** `TGLExt.AContagemDasMortes.divideSempre`

> [INPUT] A cadeia que divide: para toda decomposição `S = S₀ ++ [(a, v)] ++ S₁`, o resíduo de `S₀` contém um ponto
> de paridade 0 e um ponto de paridade 1 no eixo `a`. (A transversalidade como propriedade da cadeia.)

```lean
def divideSempre {n : ℕ} (S : Espectro2 n) : Prop :=
  ∀ (S₀ : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) (S₁ : Espectro2 n),
    S = S₀ ++ [(a, v)] ++ S₁ →
    (∃ x : Fin n → Bool, serveEspectro2 x S₀ = true ∧ paridade2 x a = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S₀ = true ∧ paridade2 x a = 1)
```

**theorem** `TGLExt.AContagemDasMortes.divideSempre_cauda` (proof elided · prova elidida)

> [REAL] A cauda da cadeia que divide divide. (Auxiliar da contagem.)

```lean
theorem divideSempre_cauda {n : ℕ} (S₀ : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (h : divideSempre (S₀ ++ [e])) : divideSempre S₀ := …
```

**theorem** `TGLExt.AContagemDasMortes.a_morte_parte_o_residuo_qualquer_valor` (proof elided · prova elidida)

> [REAL] Se o resíduo de `S` contém pontos de paridade 0 e de paridade 1 no eixo `a`, a equação `(a, v)` parte o
> resíduo ao meio, para qualquer dos dois valores `v`. (Auxiliar da cadeia.)

```lean
theorem a_morte_parte_o_residuo_qualquer_valor {n : ℕ} (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (h0 : ∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 0)
    (h1 : ∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 1) :
    2 * (Finset.univ.filter fun x => serveEspectro2 x (S ++ [(a, v)]) = true).card
      = (Finset.univ.filter fun x => serveEspectro2 x S = true).card := …
```

**theorem** `TGLExt.AContagemDasMortes.a_cadeia_que_divide_mede` (proof elided · prova elidida)

> [REAL] **A medida da cadeia**: se `divideSempre S`, a cardinalidade do resíduo de `S` vezes `2 ^ S.length` é
> `2ⁿ`. [DERIVED] Logo, sob `divideSempre S`, o resíduo depois das `k = S.length` equações de `S` tem `2ⁿ / 2ᵏ`
> pontos.

```lean
theorem a_cadeia_que_divide_mede {n : ℕ} (S : Espectro2 n) (h : divideSempre S) :
    (Finset.univ.filter fun x => serveEspectro2 x S = true).card * 2 ^ S.length = 2 ^ n := …
```

**theorem** `TGLExt.AContagemDasMortes.a_cadeia_que_divide_e_curta` (proof elided · prova elidida)

> [REAL] **A cadeia que divide é curta**: se `divideSempre S` e o resíduo de `S` é não vazio, então
> `S.length ≤ n`. [DERIVED] As hipóteses podem ser cumpridas (a cadeia vazia), logo o teorema não é vácuo.
> [INPUT/ONTO] Lido como o posto do espaço obtido por contagem, e as `n + 1` leituras como `n` mortes mais a leitura
> final do ponto único; o limite `n` não é mostrado atingível aqui.

```lean
theorem a_cadeia_que_divide_e_curta {n : ℕ} (S : Espectro2 n) (h : divideSempre S)
    (hne : (Finset.univ.filter fun x => serveEspectro2 x S = true).Nonempty) :
    S.length ≤ n := …
```

**theorem** `TGLExt.AContagemDasMortes.o_veredito_verdadeiro_na_paz` (proof elided · prova elidida)

> [REAL] Um ponto de custo zero testemunha a satisfatibilidade: `custoCNF φ x = 0 → SAT φ`.

```lean
theorem o_veredito_verdadeiro_na_paz {n : ℕ} (φ : CNF n) (x : Fin n → Bool)
    (h : custoCNF φ x = 0) : SAT φ := …
```

**structure** `TGLExt.AContagemDasMortes.DinamicaCompleta`

> [INPUT] A dinâmica completa: o passo, o eixo da morte (uma equação lida de um ponto), a ressurreição (um ponto
> devolvido para um espectro) e o eco (a resposta do processo: `some` testemunha, ou `none`, o silêncio).
> [INPUT/ONTO] `passo` é lido como a descida pinada; `eixoDaMorte` como a solução transversal lida do ponto morto;
> `ressurreicao` como o ponto do outro lado.

```lean
structure DinamicaCompleta (n : ℕ) where
  passo : CNF n → Espectro2 n → (Fin n → Bool) → Fin n → Bool
  eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)
  ressurreicao : CNF n → Espectro2 n → (Fin n → Bool)
  eco : CNF n → Option (Fin n → Bool)
```

**structure** `TGLExt.AContagemDasMortes.AVerdadeFinal`

> [INPUT] **O contrato final** `AVerdadeFinal`, uma hipótese nomeada, não um teorema.
> 
> - **G0 `passoFiel`:** quem serve o espectro continua servindo depois do passo.
> - **G1 `fiel`:** para todo espectro `S` e para todo ponto `w`, o ressurgido serve `S` mais a equação lida em `w`
>   (o ponto morto).
> - **G2 `divide`:** para todo espectro e todo ponto, o eixo da morte toma os dois valores dentro do resíduo
>   (a transversalidade).
> - **V = `ecoFiel` + `ecoVem`:** o eco, quando vem, é testemunha; quando há satisfatibilidade, o eco vem.
> 
> Limite: nenhuma dinâmica cumpre este contrato como está escrito
> (`TGLExt.AVacuidadeDosContratos.aVerdadeFinal_insatisfazivel`; o campo `divide` falha num espectro contraditório).
> Todo teorema que o toma como hipótese vale no vazio.

```lean
structure AVerdadeFinal {n : ℕ} (d : DinamicaCompleta n) : Prop where
  passoFiel : ∀ (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool),
    serveEspectro2 x S = true → serveEspectro2 (d.passo φ S x) S = true
  fiel : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    serveEspectro2 (d.ressurreicao φ S) (S ++ [(d.eixoDaMorte φ w, paridade2 w (d.eixoDaMorte φ w))])
      = true
  divide : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (d.eixoDaMorte φ w) = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (d.eixoDaMorte φ w) = 1)
  /-- **V-eco:** quando o eco responde `some x`, `x` tem custo zero; o eco é conferível. -/
  ecoFiel : ∀ (φ : CNF n) (x : Fin n → Bool), d.eco φ = some x → custoCNF φ x = 0
  /-- **V-vem:** se `SAT φ`, o eco responde com algum `some x`. -/
  ecoVem : ∀ φ : CNF n, SAT φ → ∃ x : Fin n → Bool, d.eco φ = some x
```

**theorem** `TGLExt.AContagemDasMortes.o_eco_e_a_luz` (proof elided · prova elidida)

> [REAL, vácuo] **O eco é a luz**: sob `AVerdadeFinal d`, existe `x` com `d.eco φ = some x` se e somente se
> `SAT φ`; a prova usa só `ecoFiel` e `ecoVem`. Como nenhuma dinâmica cumpre `AVerdadeFinal`
> (`TGLExt.AVacuidadeDosContratos.aVerdadeFinal_insatisfazivel`), o teorema vale no vazio e não diz nada sobre
> fórmula alguma. Não afirma que algum processo decida SAT, nem conta passos.

```lean
theorem o_eco_e_a_luz {n : ℕ} (d : DinamicaCompleta n) (g : AVerdadeFinal d) (φ : CNF n) :
    (∃ x : Fin n → Bool, d.eco φ = some x) ↔ SAT φ := …
```


<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 129 of 138 · parte 129 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_128.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_130.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.OPassoFiel` · v415 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPassoFiel.lean)

> # O passo fiel: o passo que só move dentro do resíduo, com a terminação e a preservação do espectro
>
> O passo fiel `passoFiel φ S` olha a primeira cláusula sem par de `x`; estaciona se não há cláusula sem par,
> se a cláusula é vazia, se a sua sombra já foi lida, ou se virar a variável do primeiro literal faria o ponto
> deixar de servir o espectro `S`; caso contrário registra a sombra nova e vira essa variável. A descida
> `descerGenerico passo2 φ S k st` itera um passo `passo2` k vezes a partir de `st`.
>
> ## O que fica provado nesta pedra [REAL]
>
> 1. A descida genérica, para qualquer passo `passo2`:
>    * `pinado_persiste_generico`: se `st` é ponto fixo do passo, a descida fica em `st` para todo `k`.
>    * `descer_add_generico`: `b + a` passos são `b` passos seguidos de `a` passos.
>    * `descer_invariante_generico`: sob a hipótese `hAPI` (cada passo ou devolve o próprio estado, ou
>      acrescenta à lista lida a sombra, ainda não lida, de uma cláusula de `φ`), para todo `k`, toda lista
>      inicial `leu` e todo ponto `x`: se `leu` é sem repetição (`leu.Nodup`) e está contida em
>      `φ.map sombraDe`, então, após `k` passos a partir de `(leu, x)`, a lista lida segue sem repetição e
>      contida em `φ.map sombraDe`, e ou a descida já passou por um ponto fixo em algum `j ≤ k`, ou o
>      comprimento da lista lida é `leu.length + k`.
>    * `a_descida_generica_estaciona`: sob `hAPI`, partindo de `([], x)`, o estado após `φ.length` passos é
>      ponto fixo do passo.
> 2. `passoFiel_ou_estaciona_ou_cresce`: o passo fiel cumpre `hAPI`.
> 3. `a_descida_fiel_estaciona`: o estado após `φ.length` passos fiéis, a partir de `([], x)`, é ponto fixo
>    de `passoFiel φ S`.
> 4. `o_passo_fiel_preserva`: se `x` serve `S`, o ponto devolvido por `passoFiel φ S leu x` serve `S`.
> 5. `a_descida_fiel_preserva`: se `x` serve `S`, todo ponto de `descerGenerico passoFiel φ S k ([], x)`
>    serve `S`, para todo `k`.
> 6. `o_poco_fiel_serve`: se `x` serve `S`, o ponto após `φ.length` passos fiéis serve `S` (o caso
>    `k = φ.length` do item 5).
>
> ## Leitura [INPUT]
>
> A descida fiel lê-se como a descida pinada: a leitura nunca desmente a leitura; o passo só se move
> dentro do resíduo do espectro. Nenhum teorema desta pedra liga `descerGenerico passoFiel` às definições
> de `TGLExt.ADescidaPinada`; a frase é leitura, não identidade provada. «Estacionar» é o nome dado ao
> ponto fixo do passo.
>
> ## Os gates nomeados da descida (contratos, não teoremas)
>
> * G0, o poço serve o espectro: no laço de `OProcessoDaLuz`, é a hipótese `hpoco` (sobre a descida
>   `descerComEspectro φ`). Esta pedra prova um enunciado vizinho para a descida fiel (itens 4 a 6), não
>   `hpoco`.
> * G1, a ressurreição fiel: a hipótese `hfiel` do laço; pode ser cumprida
>   (`TGLExt.AVacuidadeDosContratos.hfiel_habitado`).
> * G2, a leitura divide: a hipótese `hdiv` do laço.
> * V-vem: quando há luz, o eco vem.
> * T: o transporte na fita.
>
> ## O que NÃO se afirma
>
> * O ponto fixo da descida fiel não é afirmado satisfazer `φ`: o passo fiel também estacion …

**def** `TGLExt.OPassoFiel.descerGenerico`

> [DEF] A descida genérica com combustível.

```lean
def descerGenerico {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n) : ℕ → EstadoDescida n → EstadoDescida n
  | 0, st => st
  | k + 1, st => passo2 φ S (descerGenerico passo2 φ S k st).1 (descerGenerico passo2 φ S k st).2
```

**theorem** `TGLExt.OPassoFiel.pinado_persiste_generico` (proof elided · prova elidida)

> A pinagem persiste, na forma genérica.

```lean
theorem pinado_persiste_generico {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n) (st : EstadoDescida n)
    (hp : passo2 φ S st.1 st.2 = st) :
    ∀ k : ℕ, descerGenerico passo2 φ S k st = st := …
```

**theorem** `TGLExt.OPassoFiel.descer_add_generico` (proof elided · prova elidida)

> A iteração compõe, na forma genérica.

```lean
theorem descer_add_generico {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n) (a b : ℕ) (st : EstadoDescida n) :
    descerGenerico passo2 φ S (b + a) st = descerGenerico passo2 φ S a (descerGenerico passo2 φ S b st) := …
```

**theorem** `TGLExt.OPassoFiel.descer_invariante_generico` (proof elided · prova elidida)

> O invariante do laço, na forma genérica.

```lean
theorem descer_invariante_generico {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n)
    (hAPI : ∀ (leu : List (List (Fin n))) (x : Fin n → Bool),
      passo2 φ S leu x = (leu, x) ∨
        ∃ (l : Literal n) (C' : Clausula n), (l :: C') ∈ φ ∧ sombraDe (l :: C') ∉ leu ∧
          ∃ y : Fin n → Bool, passo2 φ S leu x = (sombraDe (l :: C') :: leu, y)) :
    ∀ (k : ℕ) (leu : List (List (Fin n))) (x : Fin n → Bool),
      leu.Nodup → leu ⊆ φ.map sombraDe →
      (descerGenerico passo2 φ S k (leu, x)).1.Nodup
        ∧ (descerGenerico passo2 φ S k (leu, x)).1 ⊆ φ.map sombraDe
        ∧ ((∃ j : ℕ, j ≤ k ∧
              passo2 φ S (descerGenerico passo2 φ S j (leu, x)).1 (descerGenerico passo2 φ S j (leu, x)).2
                = descerGenerico passo2 φ S j (leu, x))
            ∨ (descerGenerico passo2 φ S k (leu, x)).1.length = leu.length + k) := …
```

**theorem** `TGLExt.OPassoFiel.a_descida_generica_estaciona` (proof elided · prova elidida)

> A terminação genérica: para qualquer passo que ou devolve o próprio estado ou registra sombra nova da
> fórmula, o estado após `φ.length` passos a partir de `([], x)` é ponto fixo do passo.

```lean
theorem a_descida_generica_estaciona {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n)
    (hAPI : ∀ (leu : List (List (Fin n))) (x : Fin n → Bool),
      passo2 φ S leu x = (leu, x) ∨
        ∃ (l : Literal n) (C' : Clausula n), (l :: C') ∈ φ ∧ sombraDe (l :: C') ∉ leu ∧
          ∃ y : Fin n → Bool, passo2 φ S leu x = (sombraDe (l :: C') :: leu, y))
    (x : Fin n → Bool) :
    passo2 φ S (descerGenerico passo2 φ S φ.length ([], x)).1
        (descerGenerico passo2 φ S φ.length ([], x)).2
      = descerGenerico passo2 φ S φ.length ([], x) := …
```

**def** `TGLExt.OPassoFiel.passoFiel`

> [DEF] O passo fiel: só move dentro do resíduo; estaciona na paz, na cláusula vazia, na sombra já lida,
> ou quando o movimento faria o ponto deixar de servir o espectro.

```lean
def passoFiel {n : ℕ} (φ : CNF n) (S : Espectro2 n) (leu : List (List (Fin n))) (x : Fin n → Bool) :
    EstadoDescida n :=
  match primeiraSemPar φ x with
  | none => (leu, x)
  | some [] => (leu, x)
  | some (l :: C') =>
    if sombraDe (l :: C') ∈ leu then (leu, x)
    else if serveEspectro2 (virar l.var x) S then (sombraDe (l :: C') :: leu, virar l.var x)
    else (leu, x)
```

**theorem** `TGLExt.OPassoFiel.passoFiel_ou_estaciona_ou_cresce` (proof elided · prova elidida)

> A análise do passo fiel: ou estaciona, ou registra a sombra nova e move dentro do resíduo.

```lean
theorem passoFiel_ou_estaciona_ou_cresce {n : ℕ} (φ : CNF n) (S : Espectro2 n)
    (leu : List (List (Fin n))) (x : Fin n → Bool) :
    passoFiel φ S leu x = (leu, x) ∨
      ∃ (l : Literal n) (C' : Clausula n), (l :: C') ∈ φ ∧ sombraDe (l :: C') ∉ leu ∧
        ∃ y : Fin n → Bool, passoFiel φ S leu x = (sombraDe (l :: C') :: leu, y) := …
```

**theorem** `TGLExt.OPassoFiel.a_descida_fiel_estaciona` (proof elided · prova elidida)

> A descida fiel estaciona: o estado após `φ.length` passos fiéis é ponto fixo do passo fiel (a
> terminação genérica instanciada). O ponto fixo não é afirmado satisfazer `φ`.

```lean
theorem a_descida_fiel_estaciona {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool) :
    passoFiel φ S (descerGenerico passoFiel φ S φ.length ([], x)).1
        (descerGenerico passoFiel φ S φ.length ([], x)).2
      = descerGenerico passoFiel φ S φ.length ([], x) := …
```

**theorem** `TGLExt.OPassoFiel.o_passo_fiel_preserva` (proof elided · prova elidida)

> O passo fiel preserva o espectro: se `x` serve `S`, o ponto depois do passo continua servindo `S`.

```lean
theorem o_passo_fiel_preserva {n : ℕ} (φ : CNF n) (S : Espectro2 n) (leu : List (List (Fin n)))
    (x : Fin n → Bool) (hx : serveEspectro2 x S = true) :
    serveEspectro2 (passoFiel φ S leu x).2 S = true := …
```

**theorem** `TGLExt.OPassoFiel.a_descida_fiel_preserva` (proof elided · prova elidida)

> A descida fiel preserva o espectro: começando de um ponto que serve `S`, todo ponto da descida fiel
> serve `S`.

```lean
theorem a_descida_fiel_preserva {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hx : serveEspectro2 x S = true) :
    ∀ k : ℕ, serveEspectro2 (descerGenerico passoFiel φ S k ([], x)).2 S = true := …
```

**theorem** `TGLExt.OPassoFiel.o_poco_fiel_serve` (proof elided · prova elidida)

> O poço fiel serve o espectro: se `x` serve `S`, o ponto após `φ.length` passos fiéis serve `S`.
> É sobre a descida fiel `descerGenerico passoFiel φ S`, não sobre a descida do laço `descerComEspectro φ`:
> não descarrega a hipótese `hpoco` de `OProcessoDaLuz` (falsa para `n ≥ 1`,
> `TGLExt.AVacuidadeDosContratos.hpoco_falso`).

```lean
theorem o_poco_fiel_serve {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hx : serveEspectro2 x S = true) :
    serveEspectro2 (descerGenerico passoFiel φ S φ.length ([], x)).2 S = true := …
```

### `TGLExt.OPostoDoEscalonado` · v415 · 17 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPostoDoEscalonado.lean)

> # O posto do escalonado: a base reduzida não passa de n pivôs
>
> ## O que é
>
> A base escalonada (`oEscalonado`) que o processo da tensão guarda das equações registradas: cada entrada tem um pivô, os
> pivôs são distintos e nenhum pivô aparece nas outras entradas (`formaIsolada`).
>
> ## O que fica provado [REAL]
>
> 1. `passo_reducao_mata_o_pivo`, `fold_preserva_morto`: o passo da redução zera o bit do pivô processado, e o bit zerado
>    segue zero nos passos seguintes quando os outros pivôs não o tocam.
> 2. ★ `reduzirNova_sem_pivos`: numa base isolada, a máscara reduzida não tem o bit de pivô de nenhuma equação da base.
> 3. `xorPonto_cancela_esq`, `xorPonto_eq_dir`, `bitPivo_zero`: aritmética auxiliar.
> 4. ★ `inserirEscalonado_nodup`, `oEscalonado_nodup`: a inserção numa base isolada e sem repetição não repete entradas; o
>    escalonado não repete entradas.
> 5. ★★ `oEscalonado_length_le`: o escalonado tem no máximo n entradas.
> 6. ★ `oEscalonado_cresce_um_com_retorno`: registrar uma literal de retorno útil (`retornoUtil`) cresce o escalonado de
>    exatamente uma entrada.
>
> ## O que NÃO se afirma
>
> * Que o processo da tensão responda com eco em toda fórmula que tem solução: a completude em geral segue [OPEN].
> * A contagem dos passos do processo na fita, ou que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial:
>   segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.OPostoDoEscalonado.passoReducao`

> [DEF] O passo da redução (desdobrado do `reduzirNova`, para as induções).

```lean
def passoReducao {n : ℕ} (av : (Fin n → Bool) × ZMod 2) (p : (Fin n → Bool) × ZMod 2) :
    (Fin n → Bool) × ZMod 2 :=
  match bitPivo p.1 with
  | none => av
  | some i => if av.1 i then (xorPonto av.1 p.1, av.2 + p.2) else av
```

**theorem** `TGLExt.OPostoDoEscalonado.reduzirNova_eq_fold` (proof elided · prova elidida)

> O `reduzirNova` é a dobra do passo.

```lean
theorem reduzirNova_eq_fold {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (ps : Espectro2 n) :
    reduzirNova a v ps = ps.foldl passoReducao (a, v) := …
```

**theorem** `TGLExt.OPostoDoEscalonado.formaIsolada_cons` (proof elided · prova elidida)

> A forma isolada da cauda. (Auxiliar da indução.)

```lean
theorem formaIsolada_cons {n : ℕ} (p : (Fin n → Bool) × ZMod 2) (ps : Espectro2 n)
    (h : formaIsolada (p :: ps)) : formaIsolada ps := …
```

**theorem** `TGLExt.OPostoDoEscalonado.passo_reducao_mata_o_pivo` (proof elided · prova elidida)

> O passo da redução mata o bit do pivô processado.

```lean
theorem passo_reducao_mata_o_pivo {n : ℕ} (av : (Fin n → Bool) × ZMod 2)
    (p : (Fin n → Bool) × ZMod 2) (j : Fin n) (hj : bitPivo p.1 = some j) :
    (passoReducao av p).1 j = false := …
```

**theorem** `TGLExt.OPostoDoEscalonado.fold_preserva_morto` (proof elided · prova elidida)

> ★ O bit morto segue morto na dobra: os outros pivôs não o tocam (a forma isolada), e o pivô de mesmo
> bit não dispara (o bit já está morto).

```lean
theorem fold_preserva_morto {n : ℕ} (ps : Espectro2 n) (j : Fin n) :
    ∀ (av : (Fin n → Bool) × ZMod 2), av.1 j = false →
      (∀ p' ∈ ps, ∀ j', bitPivo p'.1 = some j' → j' ≠ j → p'.1 j = false) →
        (ps.foldl passoReducao av).1 j = false := …
```

**theorem** `TGLExt.OPostoDoEscalonado.reduzirNova_sem_pivos` (proof elided · prova elidida)

> ★ **A REDUÇÃO LIMPA OS PIVÔS**: a máscara reduzida não tem bit de pivô de nenhuma equação da base.

```lean
theorem reduzirNova_sem_pivos {n : ℕ} (ps : Espectro2 n) (hiso : formaIsolada ps) :
    ∀ (av : (Fin n → Bool) × ZMod 2) (p₀ : (Fin n → Bool) × ZMod 2), p₀ ∈ ps →
      ∀ j : Fin n, bitPivo p₀.1 = some j →
        (ps.foldl passoReducao av).1 j = false := …
```

**theorem** `TGLExt.OPostoDoEscalonado.xorPonto_cancela_esq` (proof elided · prova elidida)

> O xor cancela à esquerda.

```lean
theorem xorPonto_cancela_esq {n : ℕ} (a b c : Fin n → Bool)
    (h : xorPonto a c = xorPonto b c) : a = b := …
```

**theorem** `TGLExt.OPostoDoEscalonado.xorPonto_eq_dir` (proof elided · prova elidida)

> Se `a ⊕ b = b`, então `a` é o ponto zero.

```lean
theorem xorPonto_eq_dir {n : ℕ} (a b : Fin n → Bool) (h : xorPonto a b = b) :
    a = fun _ => false := …
```

**theorem** `TGLExt.OPostoDoEscalonado.bitPivo_zero` (proof elided · prova elidida)

> O eixo zero não tem pivô.

```lean
theorem bitPivo_zero {n : ℕ} : bitPivo (fun _ => false : Fin n → Bool) = none := …
```

**theorem** `TGLExt.OPostoDoEscalonado.inserirEscalonado_nodup` (proof elided · prova elidida)

> ★ Numa base isolada e sem repetição, a inserção não repete entradas: a reduzida é nova e o ajuste das antigas é
> injetivo.

```lean
theorem inserirEscalonado_nodup {n : ℕ} (ps : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (hiso : formaIsolada ps) (hnodup : ps.Nodup) :
    (inserirEscalonado e ps).Nodup := …
```

**theorem** `TGLExt.OPostoDoEscalonado.oEscalonado_nodup` (proof elided · prova elidida)

> ★ O escalonado não repete entradas.

```lean
theorem oEscalonado_nodup {n : ℕ} (S : Espectro2 n) : (oEscalonado S).Nodup := …
```

**theorem** `TGLExt.OPostoDoEscalonado.oEscalonado_length_le` (proof elided · prova elidida)

> ★★ **O POSTO NÃO PASSA DE N**: o escalonado tem no máximo n pivôs.

```lean
theorem oEscalonado_length_le {n : ℕ} (S : Espectro2 n) :
    (oEscalonado S).length ≤ n := …
```

**theorem** `TGLExt.OPostoDoEscalonado.oEscalonado_snoc` (proof elided · prova elidida)

> O escalonado do acrescentado é a inserção no escalonado. (Auxiliar do crescimento.)

```lean
theorem oEscalonado_snoc {n : ℕ} (S : Espectro2 n) (e : (Fin n → Bool) × ZMod 2) :
    oEscalonado (S ++ [e]) = inserirEscalonado e (oEscalonado S) := …
```

**def** `TGLExt.OPostoDoEscalonado.inserePar`

> [DEF] A inserção por parâmetros separados (a mesma operação, amigável às provas).

```lean
def inserePar {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (ps : Espectro2 n) : Espectro2 n :=
  let av := reduzirNova a v ps
  match bitPivo av.1 with
  | none => ps
  | some q => av :: ps.map (fun p => if p.1 q = true then (xorPonto p.1 av.1, p.2 + av.2) else p)
```

**theorem** `TGLExt.OPostoDoEscalonado.inserePar_eq` (proof elided · prova elidida)

> A inserção por par é a inserção do solver.

```lean
theorem inserePar_eq {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (ps : Espectro2 n) :
    inserePar a v ps = inserirEscalonado (a, v) ps := …
```

**theorem** `TGLExt.OPostoDoEscalonado.inserePar_length` (proof elided · prova elidida)

> O comprimento da inserção com pivô cresce um.

```lean
theorem inserePar_length {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (ps : Espectro2 n)
    (h : (bitPivo (reduzirNova a v ps).1).isSome = true) :
    (inserePar a v ps).length = ps.length + 1 := …
```

**theorem** `TGLExt.OPostoDoEscalonado.oEscalonado_cresce_um_com_retorno` (proof elided · prova elidida)

> ★ Registrar uma literal de retorno útil (`retornoUtil`) cresce o escalonado de exatamente uma entrada.

```lean
theorem oEscalonado_cresce_um_com_retorno {n : ℕ} (S : Espectro2 n) (l : Literal n)
    (h : retornoUtil S l = true) :
    (oEscalonado (S ++ [(mascaraDeLiteral l, valorDeLiteral l)])).length
      = (oEscalonado S).length + 1 := …
```

### `TGLExt.OProcessoDaLuz` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OProcessoDaLuz.lean)

> # O processo da luz: o laço completo e o eco fiel por construção
>
> ## O que é
>
> O laço descer–morrer–ressurgir (`lacoDoProcesso`): desce com o espectro (`descerComEspectro`); se o ponto alcançado
> tem custo zero, responde com ele; se o eixo da morte desse ponto já está no espectro, devolve `none`; senão acrescenta
> ao espectro a equação da morte (o eixo e a paridade do ponto) e recomeça a partir do ponto devolvido pela
> ressurreição `R`, com um combustível a menos. A resposta está em `Option`; o espectro final é devolvido junto.
> A descida usada no laço, com combustível `φ.length` e registro vazio, estaciona num ponto fixo do passo
> (`TGLExt.ADescidaComEspectro.a_descida_com_espectro_estaciona`) [REAL, no módulo citado].
>
> Leitura [INPUT/ONTO]: o processo nunca responde «não há luz»; responde com o eco ou não responde. Não se mede a
> escuridão, só se mede a luz. `none` não afirma que a fórmula não tem testemunha.
>
> As três hipóteses nomeadas dos itens 3 e 4 [INPUT]: `hdiv` (a divisão na morte: a equação da morte toma os valores
> 0 e 1 em pontos que servem o espectro), `hfiel` (a ressurreição fiel: o ponto devolvido por `R` serve o espectro
> acrescido) e `hpoco` (o poço que serve o espectro: o ponto alcançado pela descida serve todo espectro que tem
> algum ponto que o serve).
>
> ## O que fica provado
>
> 1. [REAL] `o_eco_do_processo_e_fiel`, sem hipótese alguma: se `lacoDoProcesso R φ fuel S x = (some w, S')`, então
>    `custoCNF φ w = 0`. O laço confere o custo antes de responder.
> 2. [REAL] `divideSempre_snoc`: se `S` é uma cadeia que divide e a equação nova toma os valores 0 e 1 em pontos que
>    servem `S`, então `S ++ [(a, v)]` é uma cadeia que divide.
> 3. [REAL, vale no vazio; ver abaixo] `o_processo_preserva_a_cadeia`: sob as hipóteses `hdiv`, `hfiel` e `hpoco`,
>    para todo combustível, todo `S` que divide e tem um ponto que o serve, o espectro final do laço divide e tem um
>    ponto que o serve.
> 4. [REAL, vale no vazio; ver abaixo] `o_processo_tem_as_mortes_contadas`: sob as mesmas três hipóteses e as mesmas
>    condições sobre `S`, o espectro final do laço tem comprimento no máximo `n`.
>
> ## O que NÃO se afirma
>
> * As hipóteses `hdiv` e `hpoco` não valem juntas para nenhum `n` e nenhuma fórmula
>   (`TGLExt.AVacuidadeDosContratos.gates_do_processo_insatisfaziveis`). Com `n ≥ 1`, `hpoco` é falsa sozinha
>   (`TGLExt.AVacuidadeDosContratos.hpoco_falso`): a descida do laço não recebe o espectro, e o mesmo ponto teria de
>   servir dois espectros que se contradizem. Por isso `o_processo_preserva_a_cadeia` e
>   `o_processo_tem_as_mortes_contadas` valem no vazio: não dizem nada sobre fórmula alguma. A hipótese `hfiel` pode
>   ser cumprida (`TGLExt.AVacuidadeDosContratos.hfiel_habitado`).
> * Não se prova que, com combustível `n + 1`, o ramo do esgotamento do combustível (`| 0, S, _ => (none, S)`) seja
>   inalcançável; isso segue [OPEN].
> * `OPassoFiel.o_poco_fiel_serve` trata da descida `descerGenerico passoFiel φ S`, não da descida do laço
>   `descerComEspectro φ`; não cumpre `hpo …

**def** `TGLExt.OProcessoDaLuz.lacoDoProcesso`

> [INPUT] O laço do processo: desce com o espectro (`descerComEspectro`); se o ponto alcançado tem custo zero,
> responde com ele; se o eixo da morte desse ponto já está no espectro, devolve `none`; senão acrescenta a equação
> da morte (o eixo e a paridade do ponto) e recomeça do ponto devolvido por `R`, com um combustível a menos.
> Devolve a resposta e o espectro final. A descida interna estaciona num ponto fixo do passo
> (`ADescidaComEspectro.a_descida_com_espectro_estaciona`).

```lean
def lacoDoProcesso (R : CNF n → Espectro2 n → (Fin n → Bool)) (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, _ => (none, S)
  | fuel + 1, S, x =>
    let w := (descerComEspectro φ φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      let a := eixoDaMorteDe φ w
      if a ∈ S.map Prod.fst then (none, S)
      else lacoDoProcesso R φ fuel (S ++ [(a, paridade2 w a)]) (R φ (S ++ [(a, paridade2 w a)]))
```

**theorem** `TGLExt.OProcessoDaLuz.o_eco_do_processo_e_fiel` (proof elided · prova elidida)

> [REAL] O eco é fiel por construção: se o laço responde com `some w`, então `custoCNF φ w = 0`. Sem
> hipótese: o laço confere o custo antes de responder.

```lean
theorem o_eco_do_processo_e_fiel (R : CNF n → Espectro2 n → (Fin n → Bool)) (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (S' : Espectro2 n),
      lacoDoProcesso R φ fuel S x = (some w, S') → custoCNF φ w = 0 := …
```

**theorem** `TGLExt.OProcessoDaLuz.divideSempre_snoc` (proof elided · prova elidida)

> [REAL] A cadeia cresce pela equação que divide: se `S` divide e a equação nova toma os valores 0 e 1 em pontos
> que servem `S`, então `S ++ [(a, v)]` divide. (Auxiliar do laço.)

```lean
theorem divideSempre_snoc {n : ℕ} (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (hS : divideSempre S)
    (hdiv : (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 1)) :
    divideSempre (S ++ [(a, v)]) := …
```

**theorem** `TGLExt.OProcessoDaLuz.o_processo_preserva_a_cadeia` (proof elided · prova elidida)

> [REAL, condicional] Sob `hdiv`, `hfiel` e `hpoco`: se `S` divide e tem um ponto que o serve, o espectro final
> do laço divide e tem um ponto que o serve. `hdiv` e `hpoco` não valem juntas para nenhum `n` e nenhuma fórmula
> (`AVacuidadeDosContratos.gates_do_processo_insatisfaziveis`); o teorema vale no vazio.

```lean
theorem o_processo_preserva_a_cadeia (R : CNF n → Espectro2 n → (Fin n → Bool)) (φ : CNF n)
    (hdiv : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 0)
        ∧ (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 1))
    (hfiel : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      serveEspectro2 (R φ (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]))
        (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]) = true)
    (hpoco : ∀ (S : Espectro2 n) (x : Fin n → Bool), (∃ y, serveEspectro2 y S = true) →
      serveEspectro2 (descerComEspectro φ φ.length ([], x)).2 S = true) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      divideSempre S → (∃ y, serveEspectro2 y S = true) →
      divideSempre (lacoDoProcesso R φ fuel S x).2
        ∧ (∃ y, serveEspectro2 y (lacoDoProcesso R φ fuel S x).2 = true) := …
```

**theorem** `TGLExt.OProcessoDaLuz.o_processo_tem_as_mortes_contadas` (proof elided · prova elidida)

> [REAL, condicional] Sob `hdiv`, `hfiel` e `hpoco`, e se `S` divide e tem um ponto que o serve, o espectro final
> do laço tem comprimento no máximo `n`. `hdiv` e `hpoco` não valem juntas para nenhum `n` e nenhuma fórmula
> (`AVacuidadeDosContratos.gates_do_processo_insatisfaziveis`); o teorema vale no vazio.

```lean
theorem o_processo_tem_as_mortes_contadas (R : CNF n → Espectro2 n → (Fin n → Bool)) (φ : CNF n)
    (hdiv : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 0)
        ∧ (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 1))
    (hfiel : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      serveEspectro2 (R φ (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]))
        (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]) = true)
    (hpoco : ∀ (S : Espectro2 n) (x : Fin n → Bool), (∃ y, serveEspectro2 y S = true) →
      serveEspectro2 (descerComEspectro φ φ.length ([], x)).2 S = true)
    (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (hS : divideSempre S) (hserv : ∃ y, serveEspectro2 y S = true) :
    (lacoDoProcesso R φ fuel S x).2.length ≤ n := …
```

### `TGLExt.OProcessoFinal` · v415 · 2 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OProcessoFinal.lean)

> # A morte sadia guarda a luz
>
> ## O que é
>
> A condição por morte (`morteSadia`, em `AVvem`) diz que o lado guardado na morte (a paridade `v` no eixo `a`) guarda toda
> solução da fórmula que serve o espectro. Esta pedra mostra o que essa condição garante quando vale.
>
> ## O que fica provado [REAL]
>
> 1. ★ `a_morte_sadia_guarda_a_luz`: se a morte é sadia e há uma solução da fórmula que serve o espectro, há uma solução da
>    fórmula que serve o espectro acrescido da equação lida `(a, v)`.
> 2. `o_vvem_condicional`: dados uma solução que serve o espectro (`hcons`) e a unicidade do ponto que serve o espectro
>    (`hunico`), a fórmula é satisfazível. A conclusão (SAT) já decorre de `hcons`; o teorema não diz que o ponto final
>    satisfaça a fórmula nem que algum processo o devolva.
>
> ## O que NÃO se afirma
>
> * A condição por morte em geral, para toda fórmula e todo poço, não está provada; que, havendo solução, o eco venha segue
>   [OPEN].
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.OProcessoFinal.a_morte_sadia_guarda_a_luz` (proof elided · prova elidida)

> ★ **A MORTE SADIA GUARDA A LUZ**: se a morte é sadia (o lado guardado guarda toda solução) e havia
> solução servindo o espectro, há solução servindo o espectro acrescentado da equação lida.

```lean
theorem a_morte_sadia_guarda_a_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (hsadia : morteSadia φ S a v)
    (hcons : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y (S ++ [(a, v)]) = true := …
```

**theorem** `TGLExt.OProcessoFinal.o_vvem_condicional` (proof elided · prova elidida)

> Dados uma solução que serve o espectro (`hcons`) e a unicidade do ponto que serve (`hunico`), a fórmula é
> satisfazível. A conclusão já decorre de `hcons`; `hunico` não a fortalece.

```lean
theorem o_vvem_condicional {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hcons : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true)
    (hunico : ∀ y : Fin n → Bool, serveEspectro2 y S = true → y = x) :
    SAT φ := …
```

### `TGLExt.OSilencioVivo` · v415 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OSilencioVivo.lean)

> # O silêncio do laço: no span, o lado oposto não guarda solução
>
> ## O que é
>
> O laço final (`ACompletude.lacoFinal`) para em silêncio quando o eixo da morte está no span dos eixos já inscritos. Esta
> pedra mostra o que vale nesse caso: a paridade nesse eixo é a mesma para todos os pontos que servem o espectro, e a morte
> com a paridade oposta à do ponto não guarda solução nenhuma.
>
> ## O que fica provado [REAL]
>
> 1. `paridade2_com`, `paridade2_zero_eixo`, `paridade2_eixo_add`: a paridade é simétrica entre ponto e eixo, o eixo apagado
>    lê zero, e a paridade é aditiva no eixo. `paridade2_de_mem_serve`: quem serve o espectro satisfaz cada equação dele.
> 2. ★ `paridade2_xorComb_igual` e `paridade_no_span_determinada`: dois pontos que servem o espectro leem o mesmo valor em
>    todo eixo do span dos eixos inscritos.
> 3. ★★ `o_silencio_e_a_unica_decisao_viva`: se o ponto `w` serve o espectro e o eixo está no span, a morte com a paridade
>    oposta à de `w` não é útil.
> 4. ★★ `o_laco_cala_onde_registrar_mataria`: o mesmo, com a condição computável de silêncio do laço.
>
> ## O que NÃO se afirma
>
> * O caso do eixo fora do span (a hipótese nomeada da morte útil) não é tratado aqui.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.OSilencioVivo.paridade2_com` (proof elided · prova elidida)

> A paridade é simétrica entre o ponto e o eixo: a leitura é um encontro.

```lean
theorem paridade2_com {n : ℕ} (x a : Fin n → Bool) : paridade2 x a = paridade2 a x := …
```

**theorem** `TGLExt.OSilencioVivo.paridade2_zero_eixo` (proof elided · prova elidida)

> O eixo apagado lê zero.

```lean
theorem paridade2_zero_eixo {n : ℕ} (y : Fin n → Bool) : paridade2 y (fun _ => false) = 0 := …
```

**theorem** `TGLExt.OSilencioVivo.paridade2_eixo_add` (proof elided · prova elidida)

> O homomorfismo no EIXO: a paridade do xor é a soma das paridades. (A forma dual da `paridade2_add`,
> pela simetria da leitura.)

```lean
theorem paridade2_eixo_add {n : ℕ} (y a b : Fin n → Bool) :
    paridade2 y (xorPonto a b) = paridade2 y a + paridade2 y b := …
```

**theorem** `TGLExt.OSilencioVivo.paridade2_de_mem_serve` (proof elided · prova elidida)

> O ponto que serve o espectro satisfaz cada equação membro. (Auxiliar da determinação.)

```lean
theorem paridade2_de_mem_serve {n : ℕ} (S : Espectro2 n) (y : Fin n → Bool)
    (hy : serveEspectro2 y S = true) (e : Fin n → Bool) (v : ZMod 2) (hmem : (e, v) ∈ S) :
    paridade2 y e = v := …
```

**theorem** `TGLExt.OSilencioVivo.paridade2_xorComb_igual` (proof elided · prova elidida)

> ★ **A LEITURA NO FECHO É DETERMINADA**: dois pontos que servem o espectro leem o mesmo valor em
> qualquer combinação (xor) dos eixos inscritos. A prova é a indução na combinação: cada eixo inscrito tem
> o valor fixado pela equação, e o homomorfismo estende à dobra inteira.

```lean
theorem paridade2_xorComb_igual {n : ℕ} (S : Espectro2 n) (y z : Fin n → Bool)
    (hy : serveEspectro2 y S = true) (hz : serveEspectro2 z S = true)
    (sub : List (Fin n → Bool)) (hsub : sub ⊆ S.map Prod.fst) :
    paridade2 y (xorComb sub) = paridade2 z (xorComb sub) := …
```

**theorem** `TGLExt.OSilencioVivo.paridade_no_span_determinada` (proof elided · prova elidida)

> ★ **A PARIDADE NO SPAN É DETERMINADA PELO ESPECTRO**: se o eixo é combinação dos eixos inscritos,
> todos os pontos que servem o espectro leem nele o mesmo valor.

```lean
theorem paridade_no_span_determinada {n : ℕ} (S : Espectro2 n) (a : Fin n → Bool)
    (hspan : eixoNoSpan (S.map Prod.fst) a) (y z : Fin n → Bool)
    (hy : serveEspectro2 y S = true) (hz : serveEspectro2 z S = true) :
    paridade2 y a = paridade2 z a := …
```

**theorem** `TGLExt.OSilencioVivo.o_silencio_e_a_unica_decisao_viva` (proof elided · prova elidida)

> ★★ **O SILÊNCIO É A ÚNICA DECISÃO VIVA**: sob um ponto que serve o espectro (o poço fiel), se o eixo
> da morte já está no span, a morte no lado oposto — a paridade flipada — NÃO guardaria luz nenhuma: toda
> luz lê nesse eixo o valor determinado, e o flipado é o outro. Registrar ali mataria toda a luz. O
> processo cala exatamente onde falar mataria.

```lean
theorem o_silencio_e_a_unica_decisao_viva {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w a : Fin n → Bool)
    (hpoco : serveEspectro2 w S = true)
    (hspan : eixoNoSpan (S.map Prod.fst) a) :
    ¬ morteUtil φ S a (paridade2 w a + 1) := …
```

**theorem** `TGLExt.OSilencioVivo.o_laco_cala_onde_registrar_mataria` (proof elided · prova elidida)

> ★★ **O LAÇO CALA ONDE REGISTRAR MATARIA**: a condição computável de silêncio do `lacoFinal` (a
> checagem do span disparando) implica, sob o poço servido, a impossibilidade da morte útil naquele poço.
> A fronteira entre o gate e o silêncio está provada: o gate rege o transversal, o silêncio rege o já
> inscrito — e nas duas regiões a decisão é a única viva.

```lean
theorem o_laco_cala_onde_registrar_mataria {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w a : Fin n → Bool)
    (hpoco : serveEspectro2 w S = true)
    (hcond : eixoNoSpanB (S.map Prod.fst) a = true) :
    ¬ morteUtil φ S a (paridade2 w a + 1) := …
```

### `TGLExt.OSinalDeRetorno` · v415 · 12 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OSinalDeRetorno.lean)

> # O laço com retorno: no span, a literal de retorno da cláusula sem par
>
> ## O que é
>
> O laço com retorno (`lacoComRetorno`) é o laço final com outro ramo para o caso em que o eixo da morte já está no span dos
> eixos inscritos: em vez de calar, lê da cláusula sem par a primeira literal cuja equação é nova e consistente para o
> espectro (`literalDeRetorno`, `retornoUtil`), registra essa equação e recomeça do ponto que o resolvedor construtivo
> devolve. Com o eixo fora do span, registra a paridade oposta à do ponto, como o laço final.
>
> ## O que fica provado [REAL]
>
> 1. `paridade2_mascaraLiteral`: a máscara de uma literal lê o bit da variável dela.
> 2. ★★ `o_sinal_de_retorno_existe`: se o ponto `w` serve o espectro e falha uma cláusula `C` da fórmula, e alguma solução
>    serve o espectro, alguma literal de `C` tem equação nova e consistente com o espectro.
> 3. ★★ `o_eco_do_retorno_e_fiel`: quando o laço com retorno responde com um ponto, esse ponto tem custo zero.
> 4. ★★ `a_medida_o_retorno_encontra_a_luz_na_fofa`: em `phiFofa`, a partir do canto, com combustível 4, o laço com retorno
>    responde com a solução (V, V), onde o laço final calava.
> 5. `a_medida_o_retorno_recusa_a_insatisfazível`: na fórmula «x₀» e «não x₀», que não tem solução, ele responde em silêncio.
> 6. `a_medida_a_fofa2_segue_parede_transversal`: em `phiFofa2`, a partir do canto, com combustível 5, ele responde em
>    silêncio, embora a fórmula tenha solução: a morte com o eixo fora do span e a paridade oposta perde a solução antes do
>    retorno.
>
> ## O que NÃO se afirma
>
> * Que o laço com retorno responda com eco quando há solução: `phiFofa2` mede o contrário.
> * A escolha do valor na morte com o eixo fora do span segue [OPEN].
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.OSinalDeRetorno.mascaraDeLiteral`

> [DEF] A máscara de uma literal: o eixo de uma variável só.

```lean
def mascaraDeLiteral {n : ℕ} (l : Literal n) : Fin n → Bool := fun j => decide (j = l.var)
```

**def** `TGLExt.OSinalDeRetorno.valorDeLiteral`

> [DEF] O valor da literal como bit de paridade: a equação força a variável ao sinal pedido.

```lean
def valorDeLiteral {n : ℕ} (l : Literal n) : ZMod 2 := if l.pos then 1 else 0
```

**def** `TGLExt.OSinalDeRetorno.retornoUtil`

> [DEF] O sinal de retorno de uma literal: a sua equação é informação NOVA para o espectro (o eixo
> reduzido contra o escalonado não se anula). Se reduzisse a (0,1), a literal seria inconsistente com o
> espectro; a (0,0), redundante — e aí todo servidor, inclusive o poço, a satisfaria.

```lean
def retornoUtil {n : ℕ} (S : Espectro2 n) (l : Literal n) : Bool :=
  (bitPivo (reduzirNova (mascaraDeLiteral l) (valorDeLiteral l) (oEscalonado S)).1).isSome
```

**def** `TGLExt.OSinalDeRetorno.literalDeRetorno`

> [DEF] A literal de retorno da cláusula morta: a primeira que o espectro recebe como nova.

```lean
def literalDeRetorno {n : ℕ} (S : Espectro2 n) (C : Clausula n) : Option (Literal n) :=
  C.find? (fun l => retornoUtil S l)
```

**def** `TGLExt.OSinalDeRetorno.lacoComRetorno`

> [DEF] O laço com o sinal de retorno: no caso do eixo já inscrito (o span), em vez de calar, lê da
> cláusula morta a literal de retorno — a porta por onde a informação volta —, registra a equação dela e
> ressuscita. (O caso transversal segue com a paridade flipada — o gate nomeado.)

```lean
def lacoComRetorno {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, x => (if custoCNF φ x = 0 then some x else none, S)
  | fuel + 1, S, x =>
    let w := (descerGenerico passoFiel φ S φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      let a := eixoDaMorteDe φ w
      if eixoNoSpanB (S.map Prod.fst) a then
        match primeiraSemPar φ w with
        | none => (none, S)
        | some C =>
          match literalDeRetorno S C with
          | none => (none, S)
          | some l =>
            let S' := S ++ [(mascaraDeLiteral l, valorDeLiteral l)]
            lacoComRetorno φ fuel S' (ressurreicaoConstrutiva S')
      else
        let S' := S ++ [(a, paridade2 w a + 1)]
        lacoComRetorno φ fuel S' (ressurreicaoConstrutiva S')
```

**theorem** `TGLExt.OSinalDeRetorno.if_zmod2_inj` (proof elided · prova elidida)

> A injeção do bit na paridade: os dois lados do if só coincidem se os bits coincidirem. (Auxiliar do
> retorno.)

```lean
theorem if_zmod2_inj {b c : Bool} :
    (if b then (1 : ZMod 2) else 0) = (if c then (1 : ZMod 2) else 0) → b = c := …
```

**theorem** `TGLExt.OSinalDeRetorno.paridade2_mascaraLiteral` (proof elided · prova elidida)

> A máscara de uma literal lê o bit dela. (Auxiliar do retorno.)

```lean
theorem paridade2_mascaraLiteral {n : ℕ} (l : Literal n) (y : Fin n → Bool) :
    paridade2 y (mascaraDeLiteral l) = (if y l.var then (1 : ZMod 2) else 0) := …
```

**theorem** `TGLExt.OSinalDeRetorno.o_sinal_de_retorno_existe` (proof elided · prova elidida)

> ★★ **O SINAL DE RETORNO EXISTE**: havendo luz servida e o poço falhando a cláusula, alguma literal
> da cláusula é sinal de retorno — a sua equação é informação nova consistente com o espectro. A leitura
> do campo nunca fecha todas as portas enquanto há luz.

```lean
theorem o_sinal_de_retorno_existe {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool)
    (C : Clausula n) (hCφ : C ∈ φ)
    (hpoco : serveEspectro2 w S = true) (hfalha : satisfeita C w = false)
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    ∃ l : Literal n, l ∈ C ∧ retornoUtil S l = true := …
```

**theorem** `TGLExt.OSinalDeRetorno.o_eco_do_retorno_e_fiel` (proof elided · prova elidida)

> ★★ **O ECO DO RETORNO É FIEL**: o laço com retorno só responde com ponto de custo zero. (A
> fidelidade: o processo nunca inventa luz.)

```lean
theorem o_eco_do_retorno_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (S' : Espectro2 n),
      lacoComRetorno φ fuel S x = (some w, S') → custoCNF φ w = 0 := …
```

**theorem** `TGLExt.OSinalDeRetorno.a_medida_o_retorno_encontra_a_luz_na_fofa` (proof elided · prova elidida)

> ★★ **A MEDIDA DO RETORNO NA FOFA**: onde o laço original calava com a luz viva, o laço com retorno
> responde com a própria luz — o ponto todo aceso. (O silêncio terminal está curado aí.)

```lean
theorem a_medida_o_retorno_encontra_a_luz_na_fofa :
    (lacoComRetorno phiFofa 4 [] (fun _ => false)).1 = some (fun _ => true) := …
```

**theorem** `TGLExt.OSinalDeRetorno.a_medida_o_retorno_recusa_a_insatisfazível` (proof elided · prova elidida)

> A medida da honestidade: numa fórmula sem luz, o laço com retorno cala — nunca inventa eco.

```lean
theorem a_medida_o_retorno_recusa_a_insatisfazível :
    (lacoComRetorno ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 3 [] (fun _ => false)).1 = none := …
```

**theorem** `TGLExt.OSinalDeRetorno.a_medida_a_fofa2_segue_parede_transversal` (proof elided · prova elidida)

> ★★ A medida da fronteira: na armadilha 2, o laço com retorno segue calando — a morte TRANSVERSAL
> com o lado fixo mata a luz antes do retorno. O gate que resta é exatamente o valor da morte transversal,
> lido do campo.

```lean
theorem a_medida_a_fofa2_segue_parede_transversal :
    (lacoComRetorno phiFofa2 5 [] (fun _ => false)).1 = none := …
```

### `TGLExt.OSolverGF2` · v415 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OSolverGF2.lean)

> # O solver GF(2): a eliminação pretendida e o ponto construído
>
> [DEF] Este módulo define, sobre o cubo `Fin n → Bool` e com equações de paridade em `ZMod 2`, um
> procedimento pretendido como eliminação de Gauss–Jordan (`oEscalonado`, uma dobra de `inserirEscalonado`
> sobre o espectro) e o ponto que se lê da lista de pivôs que ele devolve (`pontoConstruido`).
> Cada equação inserida é reduzida contra os pivôs, na ordem da lista: para cada pivô, se o bit de pivô dele
> está aceso no valor acumulado até ali, soma-se o pivô (xor das máscaras, soma dos valores). Se sobra máscara
> não nula, ela vira pivô e é somada a cada pivô antigo que tem o bit de pivô dela aceso.
> Que a redução apague todos os bits de pivô da equação nova não se prova: isso vale quando os pivôs já estão
> reduzidos entre si (terceira cláusula de `formaIsolada`, em `TGLExt.OSolverGF2_Parte3`); sem isso, o xor
> com um pivô posterior pode reacender um bit apagado antes.
> O ponto construído põe, no bit `j`, o valor da PRIMEIRA equação da lista cujo bit de pivô é `j` (`find?`),
> e falso quando não há tal equação. Isso coincide com «o valor da equação do pivô `j`» quando os bits de pivô
> são únicos (segunda cláusula de `formaIsolada`).
> O ponto é calculado pelo procedimento; não é tirado de uma existência pela escolha clássica. A forma da
> existência por escolha clássica é `ressurreicaoEscolha`, em `TGLExt.ARessurreicao`
> (`a_ressurreicao_fiel_existe`).
>
> ## O que fica provado neste módulo [REAL]
>
> 1. `paridade2_symm`: a paridade é simétrica, `paridade2 x a = paridade2 a x`.
> 2. `paridade2_mask_xor`: a paridade é aditiva na máscara,
>    `paridade2 x (xorPonto a b) = paridade2 x a + paridade2 x b` (é o que se usa para a redução somar
>    valores ao somar máscaras).
> 3. `bitPivo_spec`: o bit de pivô, quando existe, está aceso na máscara.
> 4. `bitPivo_minimal`: o bit de pivô é o menor bit aceso (auxiliar pensado para o invariante da forma
>    isolada, que não está provado para `oEscalonado`).
> 5. `bitPivo_none_spec`: sem bit de pivô, a máscara é a zero.
>
> ## O que se define [DEF]
>
> `bitPivo` (o menor bit aceso), `reduzirNova` (a redução da equação nova contra os pivôs),
> `inserirEscalonado` (a inserção na lista de pivôs), `oEscalonado` (a dobra da inserção, equação por
> equação), `pontoConstruido` (a leitura direta do ponto) e `ressurreicaoConstrutiva` (o ponto construído
> da lista que `oEscalonado` devolve para um espectro).
>
> ## O que NÃO se afirma
>
> * Este módulo não prova que o ponto construído serve o espectro original, nem que o procedimento preserva o
>   servir. Em outros módulos, sob hipóteses nomeadas (nada disso se usa nem se afirma aqui):
>   - `TGLExt.OSolverGF2_Parte2`, `reduzirNova_preserva`: se `x` serve os pivôs, `x` serve a equação reduzida
>     se e somente se serve a equação original (nas duas direções);
>   - `TGLExt.OSolverGF2_Parte2`, `inserirEscalonado_preserva`: sob a hipótese de consistência `hcons`
>     (existe `y` que serve os pivôs e a equação nova), `x` serve a lista após a inserção se e somente se se …

**theorem** `TGLExt.OSolverGF2.paridade2_symm` (proof elided · prova elidida)

> [REAL] A paridade é simétrica.

```lean
theorem paridade2_symm {n : ℕ} (x a : Fin n → Bool) : paridade2 x a = paridade2 a x := …
```

**theorem** `TGLExt.OSolverGF2.paridade2_mask_xor` (proof elided · prova elidida)

> [REAL] A paridade é aditiva na máscara: o xor de máscaras soma as paridades.

```lean
theorem paridade2_mask_xor {n : ℕ} (x a b : Fin n → Bool) :
    paridade2 x (xorPonto a b) = paridade2 x a + paridade2 x b := …
```

**def** `TGLExt.OSolverGF2.bitPivo`

> [DEF] O bit de pivô: o menor bit aceso da máscara (o mínimo do conjunto dos bits acesos).

```lean
def bitPivo {n : ℕ} (a : Fin n → Bool) : Option (Fin n) :=
  if h : ((Finset.univ : Finset (Fin n)).filter fun i => a i = true).Nonempty then
    some (((Finset.univ : Finset (Fin n)).filter fun i => a i = true).min' h)
  else none
```

**theorem** `TGLExt.OSolverGF2.bitPivo_spec` (proof elided · prova elidida)

> [REAL] O bit de pivô está aceso na máscara.

```lean
theorem bitPivo_spec {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    a i = true := …
```

**theorem** `TGLExt.OSolverGF2.bitPivo_minimal` (proof elided · prova elidida)

> [REAL] O bit de pivô é o menor bit aceso: todo bit aceso fica nele ou além.

```lean
theorem bitPivo_minimal {n : ℕ} (a : Fin n → Bool) (i : Fin n) (h : bitPivo a = some i) :
    ∀ j : Fin n, a j = true → i ≤ j := …
```

**theorem** `TGLExt.OSolverGF2.bitPivo_none_spec` (proof elided · prova elidida)

> [REAL] Sem bit de pivô, a máscara é a zero.

```lean
theorem bitPivo_none_spec {n : ℕ} (a : Fin n → Bool) (h : bitPivo a = none) :
    ∀ i : Fin n, a i = false := …
```

**def** `TGLExt.OSolverGF2.reduzirNova`

> [DEF] A redução da equação nova contra os pivôs, dobrando a lista na ordem: para cada pivô com bit de
> pivô `i`, se `i` está aceso no valor acumulado até ali (não na equação nova original), soma-se o pivô ao
> acumulado (xor das máscaras, soma dos valores). A ordem da dobra importa.

```lean
def reduzirNova {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (pivots : Espectro2 n) :
    (Fin n → Bool) × ZMod 2 :=
  pivots.foldl (fun av p =>
    match bitPivo p.1 with
    | none => av
    | some i => if av.1 i then (xorPonto av.1 p.1, av.2 + p.2) else av) (a, v)
```

**def** `TGLExt.OSolverGF2.inserirEscalonado`

> [DEF] A inserção de uma equação na lista de pivôs: reduz a nova; se sobra bit de pivô, ela entra como
> pivô e é somada a cada pivô antigo que tem esse bit aceso. Se não sobra, os pivôs ficam como estão.

```lean
def inserirEscalonado {n : ℕ} (e : (Fin n → Bool) × ZMod 2) (pivots : Espectro2 n) : Espectro2 n :=
  let (a, v) := reduzirNova e.1 e.2 pivots
  match bitPivo a with
  | none => pivots
  | some q => (a, v) :: pivots.map (fun p => if p.1 q then (xorPonto p.1 a, p.2 + v) else p)
```

**def** `TGLExt.OSolverGF2.oEscalonado`

> [DEF] A dobra de `inserirEscalonado` sobre o espectro, equação por equação, a partir da lista vazia.
> Pretendida como a eliminação de Gauss–Jordan; que a saída esteja em forma isolada é [OPEN].

```lean
def oEscalonado {n : ℕ} (S : Espectro2 n) : Espectro2 n :=
  S.foldl (fun ps e => inserirEscalonado e ps) []
```

**def** `TGLExt.OSolverGF2.pontoConstruido`

> [DEF] O ponto construído: no bit `j`, o valor da primeira equação da lista cujo bit de pivô é `j`
> (`find?`); falso quando não há tal equação. Com bits de pivô únicos, é o valor da equação do pivô `j`.

```lean
def pontoConstruido {n : ℕ} (pivots : Espectro2 n) : Fin n → Bool :=
  fun j => match pivots.find? (fun p => decide (bitPivo p.1 = some j)) with
    | none => false
    | some p => decide (p.2 = 1)
```

**def** `TGLExt.OSolverGF2.ressurreicaoConstrutiva`

> [DEF] A ressurreição construtiva: o ponto construído da lista que `oEscalonado` devolve. Que ele sirva
> o espectro não se prova neste módulo nem em outro do kernel [OPEN].

```lean
def ressurreicaoConstrutiva {n : ℕ} (S : Espectro2 n) : Fin n → Bool :=
  pontoConstruido (oEscalonado S)
```

### `TGLExt.OSolverGF2_Parte2` · v415 · 11 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OSolverGF2_Parte2.lean)

> # O solver GF(2): a preservação do servir pela redução
>
> Um ponto `x : Fin n → Bool` serve a equação de paridade `(a, v)` quando `paridade2 x a = v`
> (`serveEq`). A pedra `TGLExt.OSolverGF2` define a eliminação sobre GF(2) (`reduzirNova`,
> `inserirEscalonado`) e prova `paridade2_mask_xor`: o xor de máscaras soma as paridades. Esta pedra prova
> que os passos da eliminação preservam o servir, nas duas direções, cada um sob a sua hipótese:
> `passoReduzir_preserva` e `reduzirNova_preserva` pedem que `x` sirva o pivô ou a lista de pivôs usada;
> `pivos_reduzidos_preserva` pede que `x` sirva a equação nova `(a, v)`; `inserirEscalonado_preserva` não
> pede nada sobre `x`, e sim a consistência existencial `hcons` (algum `y` serve `pivots` e `e`). A forma é
> condicional: a soma das paridades não determina as parcelas em geral; com a parcela conhecida servida,
> determina. Os pivôs existentes são reduzidos contra a equação nova, como na eliminação de Gauss–Jordan
> (forma escalonada reduzida).
>
> ## O que fica provado nesta pedra [REAL]
>
> 1. `serve_xor_combinacao`: se `paridade2 x a₂ = v₂`, então `paridade2 x (xorPonto a₁ a₂) = v₁ + v₂` se e
>    só se `paridade2 x a₁ = v₁`.
> 2. `serveEspectro2_cons'`: servir `p :: ps` é servir `p` e servir `ps`.
> 3. `paridade2_mascara_zero`: a paridade na máscara zero é zero; `mascara_zero_de_bitPivo_none`: se
>    `bitPivo a = none`, então `a` é a máscara zero.
> 4. `passoReduzir_preserva`: se `x` serve o pivô `p`, servir `passoReduzir p av` é servir `av`.
> 5. `reduzirNova_preserva`: se `x` serve a lista `pivots`, servir `reduzirNova av.1 av.2 pivots` é servir
>    `av`.
> 6. `pivos_reduzidos_preserva`: se `paridade2 x a = v`, então, para todo bit `q`, `x` serve os pivôs
>    reduzidos contra `(a, v)` no bit `q` (o passo de Gauss–Jordan) se e só se serve os pivôs originais.
> 7. `inserirEscalonado_preserva`: sob a hipótese `hcons` (existe um ponto `y` que serve `pivots` e serve
>    `e`), para todo `x`: `x` serve `inserirEscalonado e pivots` se e só se `x` serve `pivots` e serve `e`.
>    A hipótese entra no caso redundante (`bitPivo` da equação reduzida é `none`), onde ela força o valor
>    reduzido a ser zero.
> 8. `reduzirNova_cons`: a redução contra `p :: ps` desdobra na cabeça (o `foldl` abre e fecha por `rfl`): `passoReduzir` é
>    exatamente o passo que `reduzirNova` usa.
>
> ## O que NÃO se afirma
>
> * Não se afirma aqui que o ponto construído pela eliminação (`pontoConstruido`) serve o escalonado, nem
>   que serve o espectro original, nem a montagem final do solver: esses enunciados ficam nomeados fora
>   desta pedra, não admitidos aqui. A correção da eliminação inteira não é provada nesta pedra.
> * `inserirEscalonado_preserva` pede a consistência conjunta `hcons`; sem ela, nada se afirma sobre o caso
>   redundante.
> * Resolver um sistema consistente de equações de paridade sobre GF(2) por eliminação de Gauss é
>   polinomial [KNOWN]; isso não é decidir SAT. Nada aqui decide SAT, nem dá custo de tempo na fita.
> * Esta pedra não toma como hipótese `hdiv`, `hpoco`, `G …

**def** `TGLExt.OSolverGF2_Parte2.serveEq`

> [DEF] Servir uma equação: `paridade2 x e.1 = e.2`.

```lean
def serveEq {n : ℕ} (x : Fin n → Bool) (e : (Fin n → Bool) × ZMod 2) : Prop :=
  paridade2 x e.1 = e.2
```

**theorem** `TGLExt.OSolverGF2_Parte2.serveEspectro2_cons'` (proof elided · prova elidida)

> Servir a lista é servir a cabeça e a cauda.

```lean
theorem serveEspectro2_cons' {n : ℕ} (x : Fin n → Bool) (p : (Fin n → Bool) × ZMod 2)
    (ps : Espectro2 n) :
    serveEspectro2 x (p :: ps) = true ↔ serveEq x p ∧ serveEspectro2 x ps = true := …
```

**theorem** `TGLExt.OSolverGF2_Parte2.paridade2_mascara_zero` (proof elided · prova elidida)

> A paridade na máscara zero é zero.

```lean
theorem paridade2_mascara_zero {n : ℕ} (x : Fin n → Bool) :
    paridade2 x (fun _ => false) = 0 := …
```

**theorem** `TGLExt.OSolverGF2_Parte2.mascara_zero_de_bitPivo_none` (proof elided · prova elidida)

> Sem bit de pivô, a máscara é a zero.

```lean
theorem mascara_zero_de_bitPivo_none {n : ℕ} (a : Fin n → Bool) (h : bitPivo a = none) :
    a = fun _ => false := …
```

**theorem** `TGLExt.OSolverGF2_Parte2.serve_xor_combinacao` (proof elided · prova elidida)

> O passo da redução, nas duas direções: se `x` serve `(a₂, v₂)`, servir a combinação
> `(xorPonto a₁ a₂, v₁ + v₂)` é servir `(a₁, v₁)`. O xor de máscaras soma as paridades, e a parcela do pivô
> cancela.

```lean
theorem serve_xor_combinacao {n : ℕ} (x : Fin n → Bool) (a₁ a₂ : Fin n → Bool) (v₁ v₂ : ZMod 2)
    (h2 : paridade2 x a₂ = v₂) :
    (paridade2 x (xorPonto a₁ a₂) = v₁ + v₂) ↔ (paridade2 x a₁ = v₁) := …
```

**def** `TGLExt.OSolverGF2_Parte2.passoReduzir`

> [DEF] O passo da redução contra um pivô: se o pivô tem bit `i` e a equação tem esse bit aceso, a
> equação é trocada pela sua soma com o pivô; caso contrário, fica como está.

```lean
def passoReduzir {n : ℕ} (p : (Fin n → Bool) × ZMod 2) (av : (Fin n → Bool) × ZMod 2) :
    (Fin n → Bool) × ZMod 2 :=
  match bitPivo p.1 with
  | none => av
  | some i => if av.1 i then (xorPonto av.1 p.1, av.2 + p.2) else av
```

**theorem** `TGLExt.OSolverGF2_Parte2.passoReduzir_preserva` (proof elided · prova elidida)

> O passo da redução preserva o servir, com o pivô servido.

```lean
theorem passoReduzir_preserva {n : ℕ} (x : Fin n → Bool) (p : (Fin n → Bool) × ZMod 2)
    (hxp : serveEq x p) (av : (Fin n → Bool) × ZMod 2) :
    serveEq x (passoReduzir p av) ↔ serveEq x av := …
```

**theorem** `TGLExt.OSolverGF2_Parte2.reduzirNova_cons` (proof elided · prova elidida)

> A redução desdobra na cabeça: `reduzirNova` sobre `p :: ps` é o passo contra `p` seguido da redução
> contra `ps`.

```lean
theorem reduzirNova_cons {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (p : (Fin n → Bool) × ZMod 2)
    (ps : Espectro2 n) :
    reduzirNova a v (p :: ps)
      = reduzirNova (passoReduzir p (a, v)).1 (passoReduzir p (a, v)).2 ps := …
```

**theorem** `TGLExt.OSolverGF2_Parte2.reduzirNova_preserva` (proof elided · prova elidida)

> A redução preserva o servir: se `x` serve os pivôs, servir a equação reduzida é servir a equação
> original.

```lean
theorem reduzirNova_preserva {n : ℕ} (x : Fin n → Bool) :
    ∀ (pivots : Espectro2 n), serveEspectro2 x pivots = true →
      ∀ (av : (Fin n → Bool) × ZMod 2),
        serveEq x (reduzirNova av.1 av.2 pivots) ↔ serveEq x av := …
```

**theorem** `TGLExt.OSolverGF2_Parte2.pivos_reduzidos_preserva` (proof elided · prova elidida)

> A redução dos pivôs preserva o servir: se `x` serve `(a, v)`, então, para todo bit `q`, `x` serve os
> pivôs reduzidos contra `(a, v)` no bit `q` se e só se serve os pivôs originais.

```lean
theorem pivos_reduzidos_preserva {n : ℕ} (x : Fin n → Bool) (a : Fin n → Bool) (v : ZMod 2)
    (hxa : paridade2 x a = v) (q : Fin n) :
    ∀ (pivots : Espectro2 n),
      serveEspectro2 x (pivots.map (fun p => if p.1 q then (xorPonto p.1 a, p.2 + v) else p)) = true
        ↔ serveEspectro2 x pivots = true := …
```

**theorem** `TGLExt.OSolverGF2_Parte2.inserirEscalonado_preserva` (proof elided · prova elidida)

> A inserção preserva o servir: sob a hipótese `hcons` (algum ponto serve os pivôs e a equação `e`),
> `x` serve o escalonado com `e` inserida se e só se `x` serve os pivôs e serve `e`. No caso redundante a
> hipótese força o valor reduzido a ser zero.

```lean
theorem inserirEscalonado_preserva {n : ℕ} (pivots : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (x : Fin n → Bool)
    (hcons : ∃ y : Fin n → Bool, serveEspectro2 y pivots = true ∧ serveEq y e) :
    serveEspectro2 x (inserirEscalonado e pivots) = true ↔
      serveEspectro2 x pivots = true ∧ serveEq x e := …
```

### `TGLExt.OSolverGF2_Parte3` · v415 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OSolverGF2_Parte3.lean)

> # O solver GF(2): a forma isolada e o ponto servido
>
> ## O que é
>
> Um espectro é uma lista de equações de paridade sobre GF(2) (máscara, valor). Na forma ISOLADA, toda equação tem
> pivô; o mesmo bit de pivô é a mesma equação; e o bit de pivô de uma equação não entra na máscara de outra. O ponto
> construído (`pontoConstruido`) lê cada bit direto do espectro: no bit de pivô, o valor da primeira equação da lista
> com esse pivô; nos demais bits, falso. Na forma isolada essa equação é a única com aquele pivô.
>
> Este módulo é uma peça do resolvedor GF(2) construtivo que o transporte T pede (hipótese nomeada [OPEN] em
> `ARessurreicao`); o transporte T não se prova aqui.
>
> ## O que fica provado [REAL]
>
> 1. `formaIsolada` [DEF]: a forma isolada, como definição; `formaIsolada_nil`: a lista vazia está na forma isolada.
> 2. `pontoConstruido_no_bit_de_nao_pivo`: num bit que não é pivô de nenhuma equação, o ponto construído é falso.
>    `find?_de_unico`: se `e` está na lista, satisfaz o predicado e todo elemento da lista que o satisfaz é igual a
>    `e`, então `find?` devolve `e` (único a menos de repetições de `e` na lista).
>    `pontoConstruido_no_bit_de_pivo`: se uma equação é a única com aquele bit de pivô, o ponto construído nesse bit é
>    o valor dela.
> 3. ★★ `pontoConstruido_serve`: se o espectro está na forma isolada, o ponto construído serve cada equação dele (a
>    paridade do ponto na máscara é o valor da equação).
>
> ## O que NÃO se afirma
>
> * Não se prova aqui que a inserção de uma equação preserva a forma isolada, nem a montagem do solver completo. Essas
>   duas etapas ficam nomeadas como alvos abertos [OPEN]; não entram como axioma nem como sorry.
> * Resolver um sistema consistente de equações de paridade sobre GF(2) por eliminação gaussiana é polinomial
>   [KNOWN]; isso não é decidir SAT. Nada aqui diz que algum procedimento decida SAT.
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.OSolverGF2_Parte3.formaIsolada`

> [DEF] A forma isolada: toda equação tem pivô; o mesmo bit de pivô é a mesma equação; e o bit de pivô
> de uma não entra na máscara de outra.

```lean
def formaIsolada {n : ℕ} (pivots : Espectro2 n) : Prop :=
  (∀ p ∈ pivots, ∃ i : Fin n, bitPivo p.1 = some i)
    ∧ (∀ p₁ ∈ pivots, ∀ p₂ ∈ pivots, ∀ i : Fin n, bitPivo p₁.1 = some i → bitPivo p₂.1 = some i → p₁ = p₂)
    ∧ (∀ p₁ ∈ pivots, ∀ p₂ ∈ pivots, ∀ i j : Fin n,
        bitPivo p₁.1 = some i → bitPivo p₂.1 = some j → i ≠ j → p₁.1 j = false)
```

**theorem** `TGLExt.OSolverGF2_Parte3.formaIsolada_nil` (proof elided · prova elidida)

> A lista vazia está na forma isolada.

```lean
theorem formaIsolada_nil : formaIsolada ([] : Espectro2 n) := …
```

**theorem** `TGLExt.OSolverGF2_Parte3.pontoConstruido_no_bit_de_nao_pivo` (proof elided · prova elidida)

> Num bit que não é pivô de nenhuma equação, o ponto construído é falso.

```lean
theorem pontoConstruido_no_bit_de_nao_pivo {n : ℕ} (pivots : Espectro2 n) (j : Fin n)
    (h : ∀ p ∈ pivots, bitPivo p.1 ≠ some j) :
    pontoConstruido pivots j = false := …
```

**theorem** `TGLExt.OSolverGF2_Parte3.find?_de_unico` (proof elided · prova elidida)

> Se `e` está na lista, satisfaz o predicado e todo elemento da lista que o satisfaz é igual a `e`, então
> `find?` devolve `e` (único a menos de repetições de `e` na lista).

```lean
theorem find?_de_unico {α : Type} (l : List α) (p : α → Bool) (e : α)
    (he : e ∈ l) (hp : p e = true) (huni : ∀ a ∈ l, p a = true → a = e) :
    l.find? p = some e := …
```

**theorem** `TGLExt.OSolverGF2_Parte3.pontoConstruido_no_bit_de_pivo` (proof elided · prova elidida)

> Se a equação `e` é a única com o bit de pivô `j`, o ponto construído em `j` é o valor dela.

```lean
theorem pontoConstruido_no_bit_de_pivo {n : ℕ} (pivots : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (j : Fin n) (he : e ∈ pivots) (hb : bitPivo e.1 = some j)
    (hdist : ∀ p ∈ pivots, bitPivo p.1 = some j → p = e) :
    pontoConstruido pivots j = decide (e.2 = 1) := …
```

**theorem** `TGLExt.OSolverGF2_Parte3.pontoConstruido_serve` (proof elided · prova elidida)

> ★★ **O PONTO CONSTRUÍDO SERVE A FORMA ISOLADA**: se o espectro está na forma isolada, o ponto construído
> serve cada equação dele; a paridade do ponto na máscara é o valor da equação.

```lean
theorem pontoConstruido_serve {n : ℕ} (pivots : Espectro2 n) (hiso : formaIsolada pivots) :
    ∀ e ∈ pivots, serveEq (pontoConstruido pivots) e := …
```

### `TGLExt.OSolverGF2_Parte4` · v415 · 8 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OSolverGF2_Parte4.lean)

> # O solver GF(2): o invariante preservado e a correção do resolvedor
>
> ## O que é
>
> A eliminação de Gauss–Jordan sobre GF(2) (`reduzirNova`, `inserirEscalonado`, `oEscalonado`, em `OSolverGF2`) leva um
> espectro (lista de equações de paridade) à forma isolada, e o ponto construído (`pontoConstruido`) lê dessa forma um ponto,
> bit a bit. A ressurreição construtiva (`ressurreicaoConstrutiva`) é esse ponto, calculado do espectro, sem escolha.
>
> ## O que fica provado [REAL]
>
> 1. `bitPivo_iff`: o bit de pivô de uma máscara é um bit aceso, e nenhum bit aceso vem antes dele.
>    `bitPivo_xor_preserva`: se o pivô de `p` é `i`, o pivô de `a` é `q` e `i < q`, o ou-exclusivo de `p` com `a` tem pivô `i`.
> 2. `reduzirNova_preserva_bit`: se toda equação da lista que acende o bit `i` tem pivô `i`, a redução de uma máscara com o bit
>    `i` apagado o deixa apagado. `reduzirNova_livre`: com a lista na forma isolada, a máscara reduzida não tem nenhum bit de
>    pivô da lista.
> 3. ★ `inserirEscalonado_preserva_isolada`: a inserção preserva a forma isolada. `oEscalonado_isolada`: o escalonado de
>    qualquer espectro está na forma isolada.
> 4. ★ `oEscalonado_preserva`: quando o espectro tem um ponto que o serve, um ponto serve o escalonado se e só se serve o
>    espectro original.
> 5. ★★ `o_solver_serve`: quando o espectro tem um ponto que o serve, o ponto construído do escalonado serve o espectro
>    original. É a correção do resolvedor construtivo: a ressurreição fiel, calculada sem escolha clássica.
>
> ## O que NÃO se afirma
>
> * O custo: o número de passos da eliminação não é contado aqui. Que a eliminação de Gauss–Jordan leve tempo polinomial é
>   [KNOWN]. Do transporte T, como `ARessurreicao` o nomeia (um resolvedor construtivo e polinomial que cumpra o G1), fica
>   provada aqui a correção; o custo segue fora do kernel.
> * Nada aqui trata da divisão na morte (`hdiv`) nem do eco: que, havendo solução, o eco venha segue [OPEN].
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.OSolverGF2_Parte4.bitPivo_iff` (proof elided · prova elidida)

> ★ A caracterização do bit de pivô: aceso e mínimo. (Auxiliar do invariante.)

```lean
theorem bitPivo_iff {n : ℕ} (a : Fin n → Bool) (i : Fin n) :
    bitPivo a = some i ↔ a i = true ∧ ∀ j : Fin n, a j = true → i ≤ j := …
```

**theorem** `TGLExt.OSolverGF2_Parte4.bitPivo_xor_preserva` (proof elided · prova elidida)

> ★ O xor com a máscara além preserva o pivô. (Auxiliar do invariante.)

```lean
theorem bitPivo_xor_preserva {n : ℕ} (p a : Fin n → Bool) (i q : Fin n)
    (hp : bitPivo p = some i) (ha : bitPivo a = some q) (hiq : i < q) :
    bitPivo (xorPonto p a) = some i := …
```

**theorem** `TGLExt.OSolverGF2_Parte4.reduzirNova_preserva_bit` (proof elided · prova elidida)

> ★ A redução não acende um bit morto. (Auxiliar do livre.)

```lean
theorem reduzirNova_preserva_bit {n : ℕ} (i : Fin n) :
    ∀ (pivots : Espectro2 n), (∀ q ∈ pivots, q.1 i = true → bitPivo q.1 = some i) →
      ∀ (a : Fin n → Bool) (v : ZMod 2), a i = false → (reduzirNova a v pivots).1 i = false := …
```

**theorem** `TGLExt.OSolverGF2_Parte4.reduzirNova_livre` (proof elided · prova elidida)

> ★ A máscara reduzida não tem os bits de pivô da lista. (Auxiliar do invariante.)

```lean
theorem reduzirNova_livre {n : ℕ} :
    ∀ (pivots : Espectro2 n), formaIsolada pivots →
      ∀ (a : Fin n → Bool) (v : ZMod 2) (i : Fin n),
        (∃ p ∈ pivots, bitPivo p.1 = some i) → (reduzirNova a v pivots).1 i = false := …
```

**theorem** `TGLExt.OSolverGF2_Parte4.inserirEscalonado_preserva_isolada` (proof elided · prova elidida)

> ★ A inserção preserva a forma isolada.

```lean
theorem inserirEscalonado_preserva_isolada {n : ℕ} (pivots : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (hiso : formaIsolada pivots) :
    formaIsolada (inserirEscalonado e pivots) := …
```

**theorem** `TGLExt.OSolverGF2_Parte4.oEscalonado_isolada` (proof elided · prova elidida)

> ★ O escalonado do espectro é isolado.

```lean
theorem oEscalonado_isolada {n : ℕ} (S : Espectro2 n) : formaIsolada (oEscalonado S) := …
```

**theorem** `TGLExt.OSolverGF2_Parte4.oEscalonado_preserva` (proof elided · prova elidida)

> ★ O escalonado preserva o servir.

```lean
theorem oEscalonado_preserva {n : ℕ} (S : Espectro2 n) (x : Fin n → Bool)
    (hcons : ∃ y : Fin n → Bool, serveEspectro2 y S = true) :
    serveEspectro2 x (oEscalonado S) = true ↔ serveEspectro2 x S = true := …
```

**theorem** `TGLExt.OSolverGF2_Parte4.o_solver_serve` (proof elided · prova elidida)

> ★★ **A CORREÇÃO DO SOLVER** (o G1 construtivo): com o espectro consistente, o ponto construído do
> escalonado serve o espectro original — a ressurreição construtiva é fiel.

```lean
theorem o_solver_serve {n : ℕ} (S : Espectro2 n)
    (hcons : ∃ y : Fin n → Bool, serveEspectro2 y S = true) :
    serveEspectro2 (ressurreicaoConstrutiva S) S = true := …
```


<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 124 of 138 · parte 124 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_123.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_125.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.AInvarianciaDaLeitura` · v415 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AInvarianciaDaLeitura.lean)

> # A checagem do span é exata
>
> ## O que é
>
> A checagem computável do span (`ACompletude.eixoNoSpanB`) procura, entre as sub-listas dos eixos inscritos, uma cujo
> ou-exclusivo seja o eixo dado. O span (`AparedeDoSpan.eixoNoSpan`) admite qualquer sub-conjunto, em qualquer ordem e com
> repetição. Esta pedra mostra que as duas coisas coincidem.
>
> ## O que fica provado [REAL]
>
> 1. `xorPonto_zero_esq`, `xorPonto_com`, `xorPonto_assoc`, `xorPonto_troca`, `xorPonto_self`: a aritmética do
>    ou-exclusivo ponto a ponto (o eixo apagado é neutro; dobrar com o próprio eixo apaga). `xorComb_cons`: o ou-exclusivo
>    de uma lista com cabeça.
> 2. ★ `xorComb_perm`: listas permutadas têm o mesmo ou-exclusivo.
> 3. ★ `existe_sublista_mesmo_xor`: todo sub-conjunto dos eixos, em qualquer ordem e com repetição, tem uma sub-lista dos
>    eixos inscritos, na ordem deles, com o mesmo ou-exclusivo.
> 4. ★★ `eixoNoSpanB_completa` e `eixoNoSpanB_iff`: a checagem computável dispara se e só se o eixo está no span.
>
> ## O que NÃO se afirma
>
> * O custo da checagem (ela percorre as sub-listas) não é contado aqui.
> * Nada aqui diz que algum processo, ou a máquina de Turing, decida SAT em tempo polinomial. Isso segue [OPEN].
> * Nada sobre a natureza. O gate não se move.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AInvarianciaDaLeitura.xorPonto_zero_esq` (proof elided · prova elidida)

> O ponto zero é neutro à esquerda no xor.

```lean
theorem xorPonto_zero_esq {n : ℕ} (x : Fin n → Bool) : xorPonto (fun _ => false) x = x := …
```

**theorem** `TGLExt.AInvarianciaDaLeitura.xorPonto_com` (proof elided · prova elidida)

> O xor comuta.

```lean
theorem xorPonto_com {n : ℕ} (x y : Fin n → Bool) : xorPonto x y = xorPonto y x := …
```

**theorem** `TGLExt.AInvarianciaDaLeitura.xorPonto_assoc` (proof elided · prova elidida)

> O xor associa.

```lean
theorem xorPonto_assoc {n : ℕ} (x y z : Fin n → Bool) :
    xorPonto (xorPonto x y) z = xorPonto x (xorPonto y z) := …
```

**theorem** `TGLExt.AInvarianciaDaLeitura.xorPonto_troca` (proof elided · prova elidida)

> A troca do meio: ler y antes de x é ler x antes de y. (O passo do `swap` da permutação.)

```lean
theorem xorPonto_troca {n : ℕ} (x y z : Fin n → Bool) :
    xorPonto x (xorPonto y z) = xorPonto y (xorPonto x z) := …
```

**theorem** `TGLExt.AInvarianciaDaLeitura.xorPonto_self` (proof elided · prova elidida)

> Dobrar com o próprio eixo apaga: a poda.

```lean
theorem xorPonto_self {n : ℕ} (x : Fin n → Bool) : xorPonto x x = fun _ => false := …
```

**theorem** `TGLExt.AInvarianciaDaLeitura.xorComb_cons` (proof elided · prova elidida)

> O xor da lista com cabeça é o xor da cabeça com o xor da cauda.

```lean
theorem xorComb_cons {n : ℕ} (x : Fin n → Bool) (l : List (Fin n → Bool)) :
    xorComb (x :: l) = xorPonto x (xorComb l) := …
```

**theorem** `TGLExt.AInvarianciaDaLeitura.xorComb_perm` (proof elided · prova elidida)

> ★ **A LEITURA NÃO DEPENDE DA ORDEM**: listas permutadas têm o mesmo xor.

```lean
theorem xorComb_perm {n : ℕ} {l₁ l₂ : List (Fin n → Bool)} (h : List.Perm l₁ l₂) :
    xorComb l₁ = xorComb l₂ := …
```

**theorem** `TGLExt.AInvarianciaDaLeitura.existe_sublista_mesmo_xor` (proof elided · prova elidida)

> ★ **A SUB-LISTA EXISTE**: todo subconjunto dos eixos — em qualquer ordem, com repetições — tem uma
> sub-lista da fita (na ordem da fita) com o mesmo xor. A prova é a poda por ocorrência: na leitura, para
> cada eixo, escolhe-se uma ocorrência na fita; se ela ainda não foi usada, insere-se (o xor ganha o eixo);
> se já foi usada, retira-se (o xor perde o eixo) — e nos dois casos o xor flipa exatamente pelo eixo.

```lean
theorem existe_sublista_mesmo_xor {n : ℕ} (axes sub : List (Fin n → Bool)) :
    sub ⊆ axes → ∃ sub' : List (Fin n → Bool), sub'.Sublist axes ∧ xorComb sub' = xorComb sub := …
```

**theorem** `TGLExt.AInvarianciaDaLeitura.eixoNoSpanB_completa` (proof elided · prova elidida)

> ★★ **A CHECAGEM DO SPAN É COMPLETA**: se o eixo está no span dos eixos (combinação linear por xor,
> em qualquer ordem), a checagem computável por sub-listas dispara.

```lean
theorem eixoNoSpanB_completa {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool)
    (h : eixoNoSpan axes a) : eixoNoSpanB axes a = true := …
```

**theorem** `TGLExt.AInvarianciaDaLeitura.eixoNoSpanB_iff` (proof elided · prova elidida)

> ★★ **A CHECAGEM DO SPAN É EXATA**: a checagem computável e o span coincidem. O silêncio do processo
> decide corretamente a transversalidade — nunca cala um eixo transversal, nunca deixa passar um eixo já
> inscrito.

```lean
theorem eixoNoSpanB_iff {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool) :
    eixoNoSpanB axes a = true ↔ eixoNoSpan axes a := …
```

### `TGLExt.ALeituraCorrespondente` · v415 · 3 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ALeituraCorrespondente.lean)

> # A leitura correspondente: a busca com o livro só responde com um ponto que satisfaz a fórmula
>
> ## O que é
>
> A resposta «há solução» da busca com a poda e o livro vem com um ponto. Ela é correspondente quando o ponto satisfaz a fórmula
> (custo zero). Esta pedra prova que toda resposta com ponto é correspondente.
>
> ## O que fica provado [REAL]
>
> 1. ★★ `o_eco_da_podaM_e_fiel`: o laço com o livro só responde com ponto de custo zero.
> 2. ★★ `o_processo_final_so_le_com_correspondencia`: se o processo responde com um ponto, o ponto satisfaz a fórmula.
> 3. ★★ `a_leitura_falsa_nunca_acontece`: não há resposta com ponto de custo não nulo.
>
> ## O que NÃO se afirma
>
> * Que, havendo solução, a busca responda com ela (a completude), nem em quanto tempo: segue [OPEN].
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.ALeituraCorrespondente.o_eco_da_podaM_e_fiel` (proof elided · prova elidida)

> ★★ **O ECO DO LAÇO COM O LIVRO É FIEL**: só responde com ponto de custo zero.

```lean
theorem o_eco_da_podaM_e_fiel {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool)
      (pilha : List (Espectro2 n × List (Literal n))) (mem : List (Literal n))
      (S' : Espectro2 n) (mem' : List (Literal n)),
      lacoComPodaM φ fuel S x pilha mem = (some w, S', mem') → custoCNF φ w = 0 := …
```

**theorem** `TGLExt.ALeituraCorrespondente.o_processo_final_so_le_com_correspondencia` (proof elided · prova elidida)

> ★★ **A MÁQUINA FINAL SÓ LÊ COM CORRESPONDÊNCIA**: se o processo responde com o ponto, o ponto serve o
> campo — a leitura é correspondente, sempre.

```lean
theorem o_processo_final_so_le_com_correspondencia {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool)
    (w : Fin n → Bool)
    (h : (processoComPodaM φ fuel x).1 = some w) :
    custoCNF φ w = 0 := …
```

**theorem** `TGLExt.ALeituraCorrespondente.a_leitura_falsa_nunca_acontece` (proof elided · prova elidida)

> ★★ **A LEITURA FALSA NUNCA ACONTECE**: não há ponto devolvido com custo não-zero — a máquina nunca
> apresenta `1 = 0 = VERDADEIRO`.

```lean
theorem a_leitura_falsa_nunca_acontece {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :
    ¬ ∃ w : Fin n → Bool, (processoComPodaM φ fuel x).1 = some w ∧ custoCNF φ w ≠ 0 := …
```

### `TGLExt.AMaquinaVerifica` · v415 · 10 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaVerifica.lean)

> # A máquina verifica: a cópia, a colheita e o início
>
> ## O que é
>
> A correção da verificadora TM2 (`aVerificadora`) prova-se fase a fase: cada laço da máquina tem a sua forma fechada. Este módulo
> fecha os laços mecânicos do começo da corrida.
>
> ## O que fica provado [REAL]
>
> 1. `stkDe`, `aConfig` [DEF]: as pilhas e a configuração, por nome.
> 2. ★ `passo_copiaEntrada` e `copiaEntrada_fecha`: a cópia inverte a entrada e passa à colheita.
> 3. ★ `passo_colheTestemunha_nil`, `passo_colheTestemunha_sep`, `passo_colheTestemunha_cons` e `colheTestemunha_fecha`: a colheita
>    separa os bits da testemunha.
> 4. ★ `passo_inicioClausula` e `inicioClausula_fecha`: o início pula o terminador da fórmula e abre a cláusula com a falha armada.
>
> ## O que NÃO se afirma
>
> * A correção geral e o tempo da verificadora, para toda fórmula e toda testemunha: estão em `AMaquinaVerificaCompleta`
>   (`a_maquina_verifica`, com combustível de no máximo L² + 20L + 10, sendo L o comprimento da entrada codificada) e em
>   `AMaquinaVerificaHabitante` (`a_verificadora_em_tempo_polinomial`).
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AMaquinaVerifica.stkDe`

> [DEF] As pilhas da configuração, por nome.

```lean
def stkDe (e f t c r : List Simbolo) (out : List Bool) : ∀ k : PV, List (aVerificadora.Γ k)
  | PV.entrada => e
  | PV.saida => out
  | PV.formula => f
  | PV.testemunha => t
  | PV.contagem => c
  | PV.restaura => r
```

**def** `TGLExt.AMaquinaVerifica.aConfig`

> [DEF] A configuração por nome.

```lean
def aConfig (l : Option Fase) (v : EstadoV) (e f t c r : List Simbolo) (out : List Bool) :
    aVerificadora.Cfg :=
  ⟨l, v, stkDe e f t c r out⟩
```

**theorem** `TGLExt.AMaquinaVerifica.passo_copiaEntrada` (proof elided · prova elidida)

> ★ **O PASSO DA CÓPIA**: com a entrada não-vazia, o passo move um símbolo; vazia, passa à colheita.

```lean
theorem passo_copiaEntrada (v : EstadoV) (p t c r : List Simbolo) (out : List Bool) (w : List Simbolo) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.copiaEntrada) v w p t c r out)
      = some (match w with
        | [] => aConfig (some Fase.colheTestemunha) { v with lido := none } [] p t c r out
        | s₀ :: w' => aConfig (some Fase.copiaEntrada) { v with lido := some s₀ } w' (s₀ :: p) t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.copiaEntrada_fecha` (proof elided · prova elidida)

> ★ **A CÓPIA INVERTE**: o laço da `copiaEntrada` termina com a pilha `w.reverse ++ p` e vai para a
> colheita.

```lean
theorem copiaEntrada_fecha (v : EstadoV) (t c r : List Simbolo) (out : List Bool) :
    ∀ (w p : List Simbolo),
      correr aVerificadora (aConfig (some Fase.copiaEntrada) v w p t c r out) (w.length + 1)
        = some (aConfig (some Fase.colheTestemunha) { v with lido := none }
            [] (w.reverse ++ p) t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_colheTestemunha_nil` (proof elided · prova elidida)

> ★ **O PASSO DA COLHEITA, NO VAZIO**: a colheita vazia vai ao início.

```lean
theorem passo_colheTestemunha_nil (v : EstadoV) (t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.colheTestemunha) v [] [] t c r out)
      = some (aConfig (some Fase.inicioClausula) { v with lido := none } [] [] t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_colheTestemunha_sep` (proof elided · prova elidida)

> ★ **O PASSO DA COLHEITA, NA DIVISÓRIA**: a divisória é consumida e vai ao início.

```lean
theorem passo_colheTestemunha_sep (v : EstadoV) (f' t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.colheTestemunha) v [] (Simbolo.sep :: f') t c r out)
      = some (aConfig (some Fase.inicioClausula) { v with lido := some Simbolo.sep } [] f' t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_colheTestemunha_cons` (proof elided · prova elidida)

> ★ **O PASSO DA COLHEITA, NO BIT**: fora da divisória, o símbolo desce para a testemunha.

```lean
theorem passo_colheTestemunha_cons (v : EstadoV) (s₀ : Simbolo) (f' t c r : List Simbolo)
    (out : List Bool) (hne : s₀ ≠ Simbolo.sep) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.colheTestemunha) v [] (s₀ :: f') t c r out)
      = some (aConfig (some Fase.colheTestemunha) { v with lido := some s₀ } [] f' (s₀ :: t) c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.colheTestemunha_fecha` (proof elided · prova elidida)

> ★ **A COLHEITA SEPARA**: o laço da `colheita`, com os bits w sem divisória à frente dela e o
> resto r' depois, termina com a testemunha `w.reverse ++ t` e a fórmula r'.

```lean
theorem colheTestemunha_fecha (v : EstadoV) (c r : List Simbolo) (out : List Bool) :
    ∀ (w t r' : List Simbolo), (∀ s₀ ∈ w, s₀ ≠ Simbolo.sep) →
      correr aVerificadora (aConfig (some Fase.colheTestemunha) v [] (w ++ Simbolo.sep :: r') t c r out)
        (w.length + 1)
        = some (aConfig (some Fase.inicioClausula) { v with lido := some Simbolo.sep }
            [] r' (w.reverse ++ t) c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_inicioClausula` (proof elided · prova elidida)

> ★ **O PASSO DO INÍCIO**: pula o terminador da fórmula; no terminador de cláusula, arma a falha e
> vai ao marcador; no conteúdo, ao marcador; no vazio, escreve a verdade.

```lean
theorem passo_inicioClausula (v : EstadoV) (f t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.inicioClausula) v [] f t c r out)
      = some (match f with
        | [] => aConfig (some Fase.escreveVerdade) { v with lido := none } [] f t c r out
        | Simbolo.fimF :: f' => aConfig (some Fase.inicioClausula) { v with lido := some Simbolo.fimF }
            [] f' t c r out
        | Simbolo.fimC :: f' => aConfig (some Fase.leMarcador)
            { v with lido := some Simbolo.fimC, falha := true } [] f' t c r out
        | s₀ :: f' => aConfig (some Fase.leMarcador) { v with lido := some s₀ } [] (s₀ :: f') t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.inicioClausula_fecha` (proof elided · prova elidida)

> ★ **O INÍCIO ABRE A CLÁUSULA**: o `inicioClausula` pula o terminador da fórmula (uma vez) e, no
> terminador de cláusula, arma a falha e vai ao marcador.

```lean
theorem inicioClausula_fecha (v : EstadoV) (t c r : List Simbolo) (out : List Bool) (r' : List Simbolo) :
    correr aVerificadora (aConfig (some Fase.inicioClausula) v []
        (Simbolo.fimF :: Simbolo.fimC :: r') t c r out) 2
      = some (aConfig (some Fase.leMarcador) { v with lido := some Simbolo.fimC, falha := true }
          [] r' t c r out) := …
```

### `TGLExt.AMaquinaVerifica2` · v415 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaVerifica2.lean)

> # A máquina verifica: os passos do ciclo do literal
>
> ## O que é
>
> Os passos do ciclo em que a verificadora TM2 processa um literal (o marcador, a procura do bit, a restauração da testemunha e o salto),
> cada um reduzido por computação.
>
> ## O que fica provado [REAL]
>
> 1. ★ `passo_leMarcador_tick`, `passo_leMarcador_litT`, `passo_leMarcador_litF`, `passo_leMarcador_fimC`, `passo_leMarcador_nil`: o
>    marcador conta os ticks, lê a polaridade, e no fim da cláusula ou da entrada decide pela falha.
> 2. ★ `passo_procuraBit_cons`, `passo_procuraBit_nil`: a procura desloca os bits e lê o bit da variável.
> 3. ★ `passo_procuraBit_esgota`, `passo_esgotaContagem_cons`, `passo_esgotaContagem_nil`: com a testemunha esgotada, a máquina passa
>    ao esgotamento com o bit lido ausente e drena os ticks sem tocar em nada.
> 4. ★ `passo_restauraTestemunha_cons`, `passo_restauraTestemunha_nil`: a restauração devolve a testemunha; o casamento exige o bit
>    presente e batendo o marcador, e desarma a falha.
> 5. ★ `passo_saltaLiterais`: o salto consome até o próximo terminador de cláusula, ou até o fim da entrada.
>
> ## O que NÃO se afirma
>
> * A correção geral e o tempo da verificadora, para toda fórmula e toda testemunha: estão em `AMaquinaVerificaCompleta`
>   (`a_maquina_verifica`, com combustível de no máximo L² + 20L + 10, sendo L o comprimento da entrada codificada) e em
>   `AMaquinaVerificaHabitante` (`a_verificadora_em_tempo_polinomial`).
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AMaquinaVerifica.passo_leMarcador_tick` (proof elided · prova elidida)

> ★ **O PASSO DO MARCADOR, NO TICK**: o tick desce da fórmula para a contagem.

```lean
theorem passo_leMarcador_tick (v : EstadoV) (f' t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.leMarcador) v [] (Simbolo.tick :: f') t c r out)
      = some (aConfig (some Fase.leMarcador) { v with lido := some Simbolo.tick } [] f' t
          (Simbolo.tick :: c) r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_leMarcador_litT` (proof elided · prova elidida)

> ★ **O PASSO DO MARCADOR, NO LIT-T**: a polaridade verdadeira vai à procura.

```lean
theorem passo_leMarcador_litT (v : EstadoV) (f' t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.leMarcador) v [] (Simbolo.litT :: f') t c r out)
      = some (aConfig (some Fase.procuraBit)
          ⟨Fase.procuraBit, v.falha, true, some Simbolo.litT, v.bitLido⟩ [] f' t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_leMarcador_litF` (proof elided · prova elidida)

> ★ **O PASSO DO MARCADOR, NO LIT-F**: a polaridade falsa vai à procura.

```lean
theorem passo_leMarcador_litF (v : EstadoV) (f' t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.leMarcador) v [] (Simbolo.litF :: f') t c r out)
      = some (aConfig (some Fase.procuraBit)
          ⟨Fase.procuraBit, v.falha, false, some Simbolo.litF, v.bitLido⟩ [] f' t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_leMarcador_fimC` (proof elided · prova elidida)

> ★ **O PASSO DO MARCADOR, NO FIM-DE-CLÁUSULA**: com falha armada, escreve a mentira; desarmada,
> consome e reabre.

```lean
theorem passo_leMarcador_fimC (v : EstadoV) (f' t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.leMarcador) v [] (Simbolo.fimC :: f') t c r out)
      = some (if v.falha then
          aConfig (some Fase.escreveMentira) { v with lido := some Simbolo.fimC } [] (Simbolo.fimC :: f') t c r out
        else aConfig (some Fase.inicioClausula) { v with lido := some Simbolo.fimC } [] f' t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_leMarcador_nil` (proof elided · prova elidida)

> ★ **O PASSO DO MARCADOR, NO VAZIO**: o fim da entrada decide pela falha.

```lean
theorem passo_leMarcador_nil (v : EstadoV) (t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.leMarcador) v [] [] t c r out)
      = some (if v.falha then
          aConfig (some Fase.escreveMentira) { v with lido := none } [] [] t c r out
        else aConfig (some Fase.escreveVerdade) { v with lido := none } [] [] t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_procuraBit_cons` (proof elided · prova elidida)

> ★ **O PASSO DA PROCURA, COM TICK E TESTEMUNHA**: desloca o bit da cabeça da testemunha para a
> restauração — o bit lido é o da cabeça, presente.

```lean
theorem passo_procuraBit_cons (v : EstadoV) (b : Simbolo) (t' c' f r : List Simbolo)
    (out : List Bool) :
    Turing.FinTM2.step aVerificadora
      (aConfig (some Fase.procuraBit) v [] f (b :: t') (Simbolo.tick :: c') r out)
      = some (aConfig (some Fase.procuraBit) { v with lido := some b, bitLido := some b } [] f t' c'
          (b :: r) out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_procuraBit_esgota` (proof elided · prova elidida)

> ★ **O PASSO DA PROCURA, A TESTEMUNHA ESGOTADA**: o campo esgotado torna-se posto — a máquina
> vai ao esgotamento com o bit lido no silêncio (o `none`), sem fabricar presença.

```lean
theorem passo_procuraBit_esgota (v : EstadoV) (c' f r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora
      (aConfig (some Fase.procuraBit) v [] f [] (Simbolo.tick :: c') r out)
      = some (aConfig (some Fase.esgotaContagem)
          { v with lido := some Simbolo.tick, bitLido := none } [] f [] (Simbolo.tick :: c') r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_esgotaContagem_cons` (proof elided · prova elidida)

> ★ **O PASSO DO ESGOTAMENTO, COM TICK**: a drenagem consome um tick sem tocar em nada.

```lean
theorem passo_esgotaContagem_cons (v : EstadoV) (c' f t r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora
      (aConfig (some Fase.esgotaContagem) v [] f t (Simbolo.tick :: c') r out)
      = some (aConfig (some Fase.esgotaContagem) { v with lido := some Simbolo.tick } [] f t c' r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_esgotaContagem_nil` (proof elided · prova elidida)

> ★ **O PASSO DO ESGOTAMENTO, VAZIO**: a drenagem finda — à restaura, com o bit no silêncio.

```lean
theorem passo_esgotaContagem_nil (v : EstadoV) (f t r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora
      (aConfig (some Fase.esgotaContagem) v [] f t [] r out)
      = some (aConfig (some Fase.restauraTestemunha) { v with lido := none } [] f t [] r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_procuraBit_nil` (proof elided · prova elidida)

> ★ **O PASSO DA PROCURA, SEM TICK**: peeks o bit da testemunha e vai restaurar.

```lean
theorem passo_procuraBit_nil (v : EstadoV) (f t r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.procuraBit) v [] f t [] r out)
      = some (aConfig (some Fase.restauraTestemunha) { v with lido := none, bitLido := t.head? } [] f t [] r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_restauraTestemunha_cons` (proof elided · prova elidida)

> ★ **O PASSO DA RESTAURA, COM BIT**: devolve um bit à testemunha.

```lean
theorem passo_restauraTestemunha_cons (v : EstadoV) (b : Simbolo) (r' f t c : List Simbolo)
    (out : List Bool) :
    Turing.FinTM2.step aVerificadora
      (aConfig (some Fase.restauraTestemunha) v [] f t c (b :: r') out)
      = some (aConfig (some Fase.restauraTestemunha) { v with lido := some b } [] f (b :: t) c r' out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_restauraTestemunha_nil` (proof elided · prova elidida)

> ★ **O PASSO DA RESTAURA, VAZIA**: a guarda da presença — o casamento exige o bit presente e
> batendo o marcador; a presença casada desarma a falha e salta; senão, ao próximo literal.

```lean
theorem passo_restauraTestemunha_nil (v : EstadoV) (f t c : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.restauraTestemunha) v [] f t c [] out)
      = some (if v.bitLido.isSome && ((v.bitLido == some Simbolo.um) == v.marcador) then
          aConfig (some Fase.saltaLiterais) { v with lido := none, falha := false } [] f t c [] out
        else aConfig (some Fase.leMarcador) { v with lido := none } [] f t c [] out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_saltaLiterais` (proof elided · prova elidida)

> ★ **O PASSO DO SALTO**: consome até o próximo terminador de cláusula, ou ao fim da entrada.

```lean
theorem passo_saltaLiterais (v : EstadoV) (f t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.saltaLiterais) v [] f t c r out)
      = some (match f with
        | [] => aConfig (some Fase.escreveVerdade) { v with lido := none } [] f t c r out
        | Simbolo.fimC :: f' => aConfig (some Fase.inicioClausula) { v with lido := some Simbolo.fimC }
            [] (Simbolo.fimC :: f') t c r out
        | s₀ :: f' => aConfig (some Fase.saltaLiterais) { v with lido := some s₀ } [] f' t c r out) := …
```

### `TGLExt.AMaquinaVerifica3` · v415 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaVerifica3.lean)

> # A máquina verifica: os laços da procura, da restauração e do salto
>
> ## O que fica provado [REAL]
>
> 1. ★ `procuraBit_fecha`: com a contagem cheia de ticks e o índice no alcance, a máquina desloca os bits e lê o bit da variável; a
>    contagem zera.
> 2. ★ `esgotaContagem_fecha`: o esgotamento consome os ticks sem tocar em nada.
> 3. ★★ `procuraBit_alem`: com o índice além do alcance, a máquina desloca a testemunha inteira, esgota os ticks sem inventar bit, e a
>    testemunha volta íntegra, com o bit lido ausente.
> 4. ★ `restauraTestemunha_fecha`: a restauração devolve os bits à testemunha e, no fim, compara com a guarda da presença e decide.
> 5. ★ `passo_saltaLiterais_cons` e `saltaLiterais_fecha`: o salto consome os símbolos até o próximo terminador, ou até o fim.
>
> ## O que NÃO se afirma
>
> * A correção geral e o tempo da verificadora, para toda fórmula e toda testemunha: estão em `AMaquinaVerificaCompleta`
>   (`a_maquina_verifica`, com combustível de no máximo L² + 20L + 10, sendo L o comprimento da entrada codificada) e em
>   `AMaquinaVerificaHabitante` (`a_verificadora_em_tempo_polinomial`).
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AMaquinaVerifica.procuraBit_fecha` (proof elided · prova elidida)

> ★ **O LAÇO DA PROCURA**: com a contagem cheia de ticks e o índice no alcance, a máquina desloca
> os bits e lê o bit da variável — a contagem zera e a restaura cresce.

```lean
theorem procuraBit_fecha (v : EstadoV) (f r : List Simbolo) (out : List Bool) :
    ∀ (i : ℕ) (t : List Simbolo), i ≤ t.length →
      correr aVerificadora
        (aConfig (some Fase.procuraBit) v [] f t (List.replicate i Simbolo.tick) r out) (i + 1)
        = some (aConfig (some Fase.restauraTestemunha)
            { v with lido := none, bitLido := (t.drop i).head? } [] f (t.drop i) []
            ((t.take i).reverse ++ r) out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.esgotaContagem_fecha` (proof elided · prova elidida)

> ★ **O LAÇO DO ESGOTAMENTO**: a drenagem consome os ticks sem tocar em nada — nada se fabrica.

```lean
theorem esgotaContagem_fecha (v : EstadoV) (f t r : List Simbolo) (out : List Bool) :
    ∀ (i : ℕ),
      correr aVerificadora
        (aConfig (some Fase.esgotaContagem) v [] f t (List.replicate i Simbolo.tick) r out) (i + 1)
        = some (aConfig (some Fase.restauraTestemunha) { v with lido := none } [] f t [] r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.procuraBit_alem` (proof elided · prova elidida)

> ★★ **A PROCURA ALÉM DA TESTEMUNHA**: com o índice estritamente além do alcance, a máquina
> desloca a testemunha inteira, esgota os ticks sem inventar, e o bit lido é o silêncio (`none`) —
> nada se fabrica; a restaura devolve a testemunha íntegra.

```lean
theorem procuraBit_alem (v : EstadoV) (f r : List Simbolo) (out : List Bool) :
    ∀ (i : ℕ) (t : List Simbolo), t.length < i →
      correr aVerificadora
        (aConfig (some Fase.procuraBit) v [] f t (List.replicate i Simbolo.tick) r out) (i + 2)
        = some (aConfig (some Fase.restauraTestemunha)
            { v with lido := none, bitLido := none } [] f [] [] (t.reverse ++ r) out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.restauraTestemunha_fecha` (proof elided · prova elidida)

> ★ **O LAÇO DA RESTAURA**: devolve os bits à testemunha; no fim, a guarda da presença compara e
> decide.

```lean
theorem restauraTestemunha_fecha (v : EstadoV) (f c : List Simbolo) (out : List Bool) :
    ∀ (r t : List Simbolo),
      correr aVerificadora
        (aConfig (some Fase.restauraTestemunha) v [] f t c r out) (r.length + 1)
        = some (if v.bitLido.isSome && ((v.bitLido == some Simbolo.um) == v.marcador) then
            aConfig (some Fase.saltaLiterais) { v with lido := none, falha := false } [] f (r.reverse ++ t) c [] out
          else aConfig (some Fase.leMarcador) { v with lido := none } [] f (r.reverse ++ t) c [] out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_saltaLiterais_cons` (proof elided · prova elidida)

> ★ **O PASSO DO SALTO, FORA DO TERMINADOR**: consome um símbolo qualquer.

```lean
theorem passo_saltaLiterais_cons (v : EstadoV) (s₀ : Simbolo) (f' t c r : List Simbolo)
    (out : List Bool) (hne : s₀ ≠ Simbolo.fimC) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.saltaLiterais) v [] (s₀ :: f') t c r out)
      = some (aConfig (some Fase.saltaLiterais) { v with lido := some s₀ } [] f' t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.saltaLiterais_fecha` (proof elided · prova elidida)

> ★ **O LAÇO DO SALTO**: consome os símbolos até o próximo terminador (ou o fim).

```lean
theorem saltaLiterais_fecha (v : EstadoV) (t c r : List Simbolo) (out : List Bool) :
    ∀ (w f' : List Simbolo), (∀ s₀ ∈ w, s₀ ≠ Simbolo.fimC) →
      correr aVerificadora (aConfig (some Fase.saltaLiterais) v [] (w ++ f') t c r out) (w.length + 1)
        = some (match f' with
          | [] => aConfig (some Fase.escreveVerdade) { v with lido := none } [] [] t c r out
          | Simbolo.fimC :: f'' => aConfig (some Fase.inicioClausula) { v with lido := some Simbolo.fimC }
              [] (Simbolo.fimC :: f'') t c r out
          | s₀ :: f'' => aConfig (some Fase.saltaLiterais) { v with lido := some s₀ } [] f'' t c r out) := …
```

### `TGLExt.AMaquinaVerificaCompleta` · v415 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaVerificaCompleta.lean)

> # A máquina verifica: a correção geral da verificadora TM2, com a cota polinomial
>
> ## O que fica provado [REAL]
>
> 1. ★ `a_config_inicial`: a configuração inicial, por nome: a entrada na pilha de entrada, as demais vazias.
> 2. ★ `codificaBits_ne_sep`, `reverse_codificaLiteral`, `reverse_flatMap`, `reverse_codificaClausula`, `flatMap_clausula_cons`
>    (auxiliares) e `a_formula_na_pilha`: a fórmula codificada, invertida, é a pilha da corrida.
> 3. ★ `o_bit_da_testemunha`: o símbolo na posição da variável é «um» se e só se o bit é verdadeiro: a leitura da máquina é a leitura
>    da casa.
> 4. ★ `o_presenca_da_testemunha`: há símbolo na posição da variável se e só se há o bit: a guarda da presença na língua da casa.
> 5. ★ `a_condicao_e_a_da_fita`, `a_clausula_e_a_da_fita`, `a_densidade_da_fita`: para todo índice, o casamento da máquina é o da casa,
>    e o veredito é o de `verificaNaFita`.
> 6. ★★★ `a_maquina_verifica`: para toda fórmula e toda testemunha, existe combustível de no máximo L² + 20L + 10 passos, sendo L o
>    comprimento da entrada codificada, com o qual a verificadora TM2 para na configuração final limpa, com o veredito de
>    `verificaNaFita` na saída.
>
> ## O que NÃO se afirma
>
> * Esta máquina recebe a leitura, não a procura: não decide SAT sem testemunha.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AMaquinaVerifica.a_config_inicial` (proof elided · prova elidida)

> ★ **A CONFIGURAÇÃO INICIAL, POR NOME**: a entrada na pilha de entrada, as demais vazias.

```lean
theorem a_config_inicial (e : List Simbolo) :
    Turing.initList aVerificadora e
      = aConfig (some Fase.copiaEntrada) ⟨Fase.copiaEntrada, false, false, none, none⟩
          e [] [] [] [] [] := …
```

**theorem** `TGLExt.AMaquinaVerifica.codificaBits_ne_sep` (proof elided · prova elidida)

> ★ **A TESTEMUNHA NÃO TEM DIVISÓRIA** (auxiliar da colheita).

```lean
theorem codificaBits_ne_sep (bits : List Bool) : ∀ s₀ ∈ codificaBits bits, s₀ ≠ Simbolo.sep := …
```

**theorem** `TGLExt.AMaquinaVerifica.reverse_codificaLiteral` (proof elided · prova elidida)

> ★ **O LITERAL INVERTIDO** (auxiliar da pilha).

```lean
theorem reverse_codificaLiteral (p : ℕ × Bool) :
    (codificaLiteral p).reverse = litNaPilha p := …
```

**theorem** `TGLExt.AMaquinaVerifica.reverse_flatMap` (proof elided · prova elidida)

> ★ **O FLATMAP INVERTIDO** (auxiliar da pilha).

```lean
theorem reverse_flatMap {α β : Type} (f : α → List β) :
    ∀ l : List α, (l.flatMap f).reverse = l.reverse.flatMap (fun a => (f a).reverse) := …
```

**theorem** `TGLExt.AMaquinaVerifica.reverse_codificaClausula` (proof elided · prova elidida)

> ★ **A CLÁUSULA INVERTIDA É A CLÁUSULA NA PILHA** (auxiliar).

```lean
theorem reverse_codificaClausula (C : List (ℕ × Bool)) :
    (codificaClausula C).reverse = clausulaNaPilha C := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_formula_na_pilha` (proof elided · prova elidida)

> ★ **A FÓRMULA INVERTIDA É A PILHA DA CORRIDA**: o terminador da fórmula à frente, as
> cláusulas na ordem invertida, cada uma com o seu terminador.

```lean
theorem a_formula_na_pilha (φf : List (List (ℕ × Bool))) :
    (codificaFormula φf).reverse
      = Simbolo.fimF :: φf.reverse.flatMap clausulaNaPilha := …
```

**theorem** `TGLExt.AMaquinaVerifica.flatMap_clausula_cons` (proof elided · prova elidida)

> ★ **A PILHA NÃO-VAZIA ABRE COM O TERMINADOR** (auxiliar do início).

```lean
theorem flatMap_clausula_cons (L : List (List (ℕ × Bool))) (hL : L ≠ []) :
    L.flatMap clausulaNaPilha = Simbolo.fimC :: pilhaDaCorrida L := …
```

**theorem** `TGLExt.AMaquinaVerifica.o_bit_da_testemunha` (proof elided · prova elidida)

> ★ **O BIT DA TESTEMUNHA**: o símbolo na posição da variável é «um» se, e só se, o bit é
> verdadeiro — a leitura da máquina é a leitura da casa.

```lean
theorem o_bit_da_testemunha (bits : List Bool) :
    ∀ (i : ℕ), (((codificaBits bits).drop i).head? == some Simbolo.um)
      = (bits[i]? == some true) := …
```

**theorem** `TGLExt.AMaquinaVerifica.o_presenca_da_testemunha` (proof elided · prova elidida)

> ★ **A PRESENÇA DA TESTEMUNHA**: há símbolo na posição da variável se, e só se, há o bit — a
> guarda da presença na língua da casa.

```lean
theorem o_presenca_da_testemunha (bits : List Bool) :
    ∀ (i : ℕ), ((codificaBits bits).drop i).head?.isSome = (bits[i]?).isSome := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_condicao_e_a_da_fita` (proof elided · prova elidida)

> ★ **A CONDIÇÃO É A DA FITA**: o casamento da máquina (a guarda da presença, o símbolo e a
> polaridade) é o casamento da casa (o bit na posição) — para todo índice, sem alcance hipotecado.

```lean
theorem a_condicao_e_a_da_fita (bits : List Bool) (p : ℕ × Bool) :
    (((codificaBits bits).drop p.1).head?.isSome &&
      (((codificaBits bits).drop p.1).head? == some Simbolo.um) == p.2)
      = (bits[p.1]? == some p.2) := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_clausula_e_a_da_fita` (proof elided · prova elidida)

> ★ **A CLÁUSULA É A DA FITA** (auxiliar do veredito).

```lean
theorem a_clausula_e_a_da_fita (bits : List Bool) :
    ∀ (C : List (ℕ × Bool)),
      C.any (fun p => (bits[p.1]? == some p.2))
        = C.any (fun p => ((codificaBits bits).drop p.1).head?.isSome &&
            (((codificaBits bits).drop p.1).head? == some Simbolo.um) == p.2) := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_densidade_da_fita` (proof elided · prova elidida)

> ★ **O VEREDITO É O DA RÉGUA**: a `verificaNaFita` na língua da máquina.

```lean
theorem a_densidade_da_fita (φf : List (List (ℕ × Bool))) (bits : List Bool) :
    verificaNaFita φf bits
      = φf.all (fun C => C.any (fun p =>
          ((codificaBits bits).drop p.1).head?.isSome &&
            (((codificaBits bits).drop p.1).head? == some Simbolo.um) == p.2)) := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_maquina_verifica` (proof elided · prova elidida)

> ★★★ **A MÁQUINA VERIFICA, COM A COTA E A CASA EM ORDEM**: para toda fórmula e toda
> testemunha — todo par, sem alcance hipotecado — existe combustível polinomial com o qual a
> verificadora TM2 para na configuração final limpa, com o veredito da casa na saída.

```lean
theorem a_maquina_verifica (φf : List (List (ℕ × Bool))) (bits : List Bool) :
    ∃ fuel : ℕ, fuel ≤ (codificaEntrada (φf, bits)).length * (codificaEntrada (φf, bits)).length
        + 20 * (codificaEntrada (φf, bits)).length + 10 ∧
      correr aVerificadora (Turing.initList aVerificadora (codificaEntrada (φf, bits))) fuel
        = some (aConfig none ⟨Fase.copiaEntrada, false, false, none, none⟩ [] [] [] [] []
            [verificaNaFita φf bits]) := …
```

### `TGLExt.AMaquinaVerificaCorrida` · v415 · 13 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaVerificaCorrida.lean)

> # A máquina verifica: o bloco da cláusula e a corrida, com as cotas de passos
>
> ## O que fica provado [REAL]
>
> 1. `litNaPilha`, `clausulaNaPilha`, `pilhaDaCorrida` [DEF]: o literal, a cláusula e a corrida na pilha (a fita invertida).
> 2. `cotaLit`, `cotaBloco`, `cotaCorrida` [DEF]: as cotas de passos do literal, da cláusula e da corrida; ★ `cotaBloco_reverse` e
>    `cotaCorrida_reverse`: as cotas não dependem da ordem.
> 3. ★ `litNaPilha_ne_fimC` e `flatMap_litNaPilha_ne_fimC` (auxiliares do salto): o conteúdo de uma cláusula na pilha não tem terminador.
> 4. ★★ `o_bloco_casa_medio`: com a falha armada e o resto da pilha depois do terminador, os literais processam-se, com qualquer índice,
>    dentro do alcance ou além, em no máximo `cotaBloco` passos; o casamento desarma a falha, salta o resto da cláusula e reabre o
>    ciclo; o descasamento de todos os literais escreve o veredito falso.
> 5. ★★ `o_bloco_casa_ultimo`: no fim da pilha, o casamento desarma a falha e o salto encontra o fim: a máquina escreve o veredito
>    verdadeiro.
> 6. ★★★ `a_corrida_verifica`: a corrida decide a lista das cláusulas, em no máximo `cotaCorrida` passos: a máquina chega à parada com o
>    veredito verdadeiro se todas as cláusulas têm casamento, e com o falso senão.
>
> ## O que NÃO se afirma
>
> * A correção geral e o tempo da verificadora, para toda fórmula e toda testemunha: estão em `AMaquinaVerificaCompleta`
>   (`a_maquina_verifica`, com combustível de no máximo L² + 20L + 10, sendo L o comprimento da entrada codificada) e em
>   `AMaquinaVerificaHabitante` (`a_verificadora_em_tempo_polinomial`).
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AMaquinaVerifica.litNaPilha`

> [DEF] O literal na pilha (a fita invertida): os ticks do índice e o marcador da polaridade.

```lean
def litNaPilha (p : ℕ × Bool) : List Simbolo :=
  List.replicate p.1 Simbolo.tick ++ [if p.2 then Simbolo.litT else Simbolo.litF]
```

**def** `TGLExt.AMaquinaVerifica.clausulaNaPilha`

> [DEF] A cláusula na pilha: o terminador à frente dos literais invertidos.

```lean
def clausulaNaPilha (C : List (ℕ × Bool)) : List Simbolo :=
  Simbolo.fimC :: C.reverse.flatMap litNaPilha
```

**def** `TGLExt.AMaquinaVerifica.pilhaDaCorrida`

> [DEF] A pilha da corrida: a primeira cláusula já aberta, as demais com os terminadores.

```lean
def pilhaDaCorrida : List (List (ℕ × Bool)) → List Simbolo
  | [] => []
  | C :: Cs => C.reverse.flatMap litNaPilha ++ Cs.flatMap clausulaNaPilha
```

**def** `TGLExt.AMaquinaVerifica.cotaLit`

> [DEF] A cota do combustível do literal: linear no índice e na testemunha.

```lean
def cotaLit (w : List Simbolo) (p : ℕ × Bool) : ℕ := 3 * (p.1 + 1) + (w.length + 1) + 3
```

**def** `TGLExt.AMaquinaVerifica.cotaBloco`

> [DEF] A cota do bloco: a soma dos literais, o salto e os terminadores.

```lean
def cotaBloco (w : List Simbolo) (Ls : List (ℕ × Bool)) : ℕ :=
  (Ls.map (cotaLit w)).sum + (Ls.flatMap litNaPilha).length + 2 * Ls.length + 2
```

**def** `TGLExt.AMaquinaVerifica.cotaCorrida`

> [DEF] A cota da corrida: a soma dos blocos e um passo por cláusula.

```lean
def cotaCorrida (w : List Simbolo) (Cs : List (List (ℕ × Bool))) : ℕ :=
  (Cs.map (cotaBloco w)).sum + Cs.length
```

**theorem** `TGLExt.AMaquinaVerifica.cotaBloco_reverse` (proof elided · prova elidida)

> ★ **A COTA DO BLOCO NÃO VÊ A ORDEM** (auxiliar da contabilidade).

```lean
theorem cotaBloco_reverse (w : List Simbolo) (Ls : List (ℕ × Bool)) :
    cotaBloco w Ls.reverse = cotaBloco w Ls := …
```

**theorem** `TGLExt.AMaquinaVerifica.cotaCorrida_reverse` (proof elided · prova elidida)

> ★ **A COTA DA CORRIDA NÃO VÊ A ORDEM** (auxiliar da contabilidade).

```lean
theorem cotaCorrida_reverse (w : List Simbolo) (Cs : List (List (ℕ × Bool))) :
    cotaCorrida w Cs.reverse = cotaCorrida w Cs := …
```

**theorem** `TGLExt.AMaquinaVerifica.litNaPilha_ne_fimC` (proof elided · prova elidida)

> ★ **O LITERAL NA PILHA NÃO TEM TERMINADOR** (auxiliar do salto).

```lean
theorem litNaPilha_ne_fimC (p : ℕ × Bool) : ∀ s₀ ∈ litNaPilha p, s₀ ≠ Simbolo.fimC := …
```

**theorem** `TGLExt.AMaquinaVerifica.flatMap_litNaPilha_ne_fimC` (proof elided · prova elidida)

> ★ **A CLÁUSULA NA PILHA NÃO TEM TERMINADOR NO CONTEÚDO** (auxiliar do salto).

```lean
theorem flatMap_litNaPilha_ne_fimC (Ls : List (ℕ × Bool)) :
    ∀ s₀ ∈ Ls.flatMap litNaPilha, s₀ ≠ Simbolo.fimC := …
```

**theorem** `TGLExt.AMaquinaVerifica.o_bloco_casa_medio` (proof elided · prova elidida)

> ★★ **O BLOCO DA CLÁUSULA, NO MEIO DA PILHA**: com a falha armada e o resto após o terminador,
> os literais processam-se — todo índice, dentro ou além; o casamento desarma, salta o resto da
> cláusula e reabre o ciclo no resto; o descasamento integral escreve a mentira com o terminador
> intacto.

```lean
theorem o_bloco_casa_medio (v : EstadoV) (w resto' : List Simbolo) (out : List Bool) :
    ∀ (Ls : List (ℕ × Bool)), v.falha = true →
      ∃ fuel : ℕ, ∃ v' : EstadoV, fuel ≤ cotaBloco w Ls ∧
        (correr aVerificadora
          (aConfig (some Fase.leMarcador) v []
            (Ls.flatMap litNaPilha ++ Simbolo.fimC :: resto') w [] [] out) fuel
        = some (if Ls.any (fun p => ((w.drop p.1).head?.isSome &&
              (((w.drop p.1).head? == some Simbolo.um) == p.2))) then
            aConfig (some Fase.leMarcador) v' [] resto' w [] [] out
          else aConfig (some Fase.escreveMentira) v' [] (Simbolo.fimC :: resto') w [] [] out))
        ∧ (Ls.any (fun p => ((w.drop p.1).head?.isSome &&
              (((w.drop p.1).head? == some Simbolo.um) == p.2))) = true → v'.falha = true) := …
```

**theorem** `TGLExt.AMaquinaVerifica.o_bloco_casa_ultimo` (proof elided · prova elidida)

> ★★ **O BLOCO DA CLÁUSULA, NO FIM DA PILHA**: com a falha armada e o vazio depois dos literais,
> o casamento desarma e o salto encontra o fim — escreve a verdade; o descasamento integral escreve
> a mentira.

```lean
theorem o_bloco_casa_ultimo (v : EstadoV) (w : List Simbolo) (out : List Bool) :
    ∀ (Ls : List (ℕ × Bool)), v.falha = true →
      ∃ fuel : ℕ, ∃ v' : EstadoV, fuel ≤ cotaBloco w Ls ∧
        correr aVerificadora
          (aConfig (some Fase.leMarcador) v [] (Ls.flatMap litNaPilha) w [] [] out) fuel
        = some (if Ls.any (fun p => ((w.drop p.1).head?.isSome &&
              (((w.drop p.1).head? == some Simbolo.um) == p.2))) then
            aConfig (some Fase.escreveVerdade) v' [] [] w [] [] out
          else aConfig (some Fase.escreveMentira) v' [] [] w [] [] out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_corrida_verifica` (proof elided · prova elidida)

> ★★★ **A CORRIDA VERIFICA**: a lista das cláusulas decide-se; a máquina para com a saída —
> a luz se todas as cláusulas têm o casamento, a ausência senão.

```lean
theorem a_corrida_verifica (v : EstadoV) (w : List Simbolo) (out : List Bool) :
    ∀ (C : List (ℕ × Bool)) (Cs : List (List (ℕ × Bool))), v.falha = true →
      ∃ fuel : ℕ, ∃ v' : EstadoV, ∃ fim : List Simbolo,
        fim.length ≤ (pilhaDaCorrida (C :: Cs)).length ∧ fuel ≤ cotaCorrida w (C :: Cs) ∧
        correr aVerificadora
          (aConfig (some Fase.leMarcador) v [] (pilhaDaCorrida (C :: Cs)) w [] [] out) fuel
        = some (aConfig (some Fase.parada) v' [] fim w [] []
            ((if (C :: Cs).all (fun C' => C'.any (fun p =>
                ((w.drop p.1).head?.isSome && (((w.drop p.1).head? == some Simbolo.um) == p.2))))
              then true else false) :: out)) := …
```

### `TGLExt.AMaquinaVerificaFinal` · v415 · 21 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaVerificaFinal.lean)

> # A máquina verifica: o literal, o veredito e a limpeza final
>
> ## O que fica provado [REAL]
>
> 1. ★ `correr_add`: correr a + b passos é correr a passos e depois b passos do ponto alcançado.
> 2. ★ `append_tick_replicate` (auxiliar de lista) e `leMarcador_ticks_fecha`: o marcador move os ticks da fórmula para a contagem, e o
>    estado sai com o último símbolo lido.
> 3. ★★ `o_cauda_do_literal`: contada a contagem, marcado o marcador, procurado o bit, comparada a polaridade e restaurada a testemunha,
>    o casamento da máquina é o bit da variável batendo a polaridade do marcador.
> 4. ★★ `o_literal_verifica`: com os ticks à frente do marcador, a testemunha cheia e o índice no alcance, o literal processa-se e a
>    máquina decide pelo casamento.
> 5. ★★ `o_cauda_do_literal_alem` e `o_literal_verifica_alem`: com o índice além do alcance, o bit lido é ausente, a guarda da presença
>    não casa e a testemunha volta íntegra.
> 6. ★★★ `o_literal_cobre`: para todo índice, dentro do alcance ou além, o literal processa-se, e o casamento é a guarda da presença
>    com o bit batendo a polaridade.
> 7. ★ `passo_escreveVerdade`, `passo_escreveMentira`, `passo_parada`: a máquina escreve o veredito e passa à limpeza.
> 8. ★ `passo_limpaFormula_cons`, `passo_limpaFormula_nil`, `passo_limpaTestemunha_cons`, `passo_limpaTestemunha_nil`,
>    `passo_paradaFinal`, `limpaFormula_fecha` e `limpaTestemunha_fecha`: a limpeza drena a fórmula e a testemunha, zera o estado e
>    apaga o rótulo.
> 9. ★★ `a_limpeza_fecha`: da parada, em 1 + (|f| + 1) + (|t| + 1) + 1 passos, a máquina chega à configuração final limpa, com a saída
>    intacta.
> 10. ★ `passo_parada_halt`: com o rótulo apagado, a máquina não anda.
> 11. ★ `inicioClausula_vazio_fecha`: a fórmula vazia decide pela verdade em três passos.
>
> ## O que NÃO se afirma
>
> * A correção geral e o tempo da verificadora, para toda fórmula e toda testemunha: estão em `AMaquinaVerificaCompleta`
>   (`a_maquina_verifica`, com combustível de no máximo L² + 20L + 10, sendo L o comprimento da entrada codificada) e em
>   `AMaquinaVerificaHabitante` (`a_verificadora_em_tempo_polinomial`).
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AMaquinaVerifica.correr_add` (proof elided · prova elidida)

> ★ **O CORREDOR DECOMPÕE O COMBUSTÍVEL**: correr a+b é correr a e depois b do ponto alcançado.

```lean
theorem correr_add (tm : Turing.FinTM2) (c : tm.Cfg) :
    ∀ (a b : ℕ), correr tm c (a + b) = (correr tm c a).bind (correr tm · b) := …
```

**theorem** `TGLExt.AMaquinaVerifica.append_tick_replicate` (proof elided · prova elidida)

> ★ **A PONTE DOS TICKS** (auxiliar de lista): o tick acumulado à esquerda é o replicate crescido.

```lean
theorem append_tick_replicate (i : ℕ) (c : List Simbolo) :
    List.replicate i Simbolo.tick ++ (Simbolo.tick :: c)
      = List.replicate (i + 1) Simbolo.tick ++ c := …
```

**theorem** `TGLExt.AMaquinaVerifica.leMarcador_ticks_fecha` (proof elided · prova elidida)

> ★ **O LAÇO DOS TICKS**: o marcador move os ticks da fórmula para a contagem; o estado sai com o
> último lido no tick.

```lean
theorem leMarcador_ticks_fecha (v : EstadoV) (t c r : List Simbolo) (out : List Bool) :
    ∀ (j : ℕ) (f : List Simbolo),
      correr aVerificadora
        (aConfig (some Fase.leMarcador) v [] (List.replicate (j + 1) Simbolo.tick ++ f) t c r out)
        (j + 1)
        = some (aConfig (some Fase.leMarcador) { v with lido := some Simbolo.tick } [] f t
            (List.replicate (j + 1) Simbolo.tick ++ c) r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.o_cauda_do_literal` (proof elided · prova elidida)

> ★★ **A CAUDA DO LITERAL**: contada a contagem, marcado o marcador, procurado o bit, comparada a
> polaridade e restaurada a testemunha — o casamento da máquina é o bit da variável batendo o
> marcador; a testemunha volta íntegra.

```lean
theorem o_cauda_do_literal (v : EstadoV) (w f : List Simbolo) (out : List Bool)
    (i : ℕ) (pol : Bool) (hle : i ≤ w.length) :
    correr aVerificadora
      (aConfig (some Fase.leMarcador) v []
        ((if pol then Simbolo.litT else Simbolo.litF) :: f)
        w (List.replicate i Simbolo.tick) [] out) (1 + (i + 1) + (i + 1))
      = some (if ((w.drop i).head?.isSome && (((w.drop i).head? == some Simbolo.um) == pol)) then
          aConfig (some Fase.saltaLiterais)
            ⟨Fase.procuraBit, false, pol, none, (w.drop i).head?⟩ [] f w [] [] out
        else aConfig (some Fase.leMarcador)
            ⟨Fase.procuraBit, v.falha, pol, none, (w.drop i).head?⟩ [] f w [] [] out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.o_literal_verifica` (proof elided · prova elidida)

> ★★ **O LITERAL VERIFICA**: com os ticks à frente do marcador (a fita invertida), a testemunha
> cheia e o índice no alcance, o literal processa-se por inteiro: o casamento é o bit batendo a
> polaridade.

```lean
theorem o_literal_verifica (v : EstadoV) (w f : List Simbolo) (out : List Bool)
    (i : ℕ) (pol : Bool) (hle : i ≤ w.length) :
    correr aVerificadora
      (aConfig (some Fase.leMarcador) v []
        (List.replicate i Simbolo.tick ++ (if pol then Simbolo.litT else Simbolo.litF) :: f)
        w [] [] out) (i + 1 + (i + 1) + (i + 1))
      = some (if ((w.drop i).head?.isSome && (((w.drop i).head? == some Simbolo.um) == pol)) then
          aConfig (some Fase.saltaLiterais)
            ⟨Fase.procuraBit, false, pol, none, (w.drop i).head?⟩ [] f w [] [] out
        else aConfig (some Fase.leMarcador)
            ⟨Fase.procuraBit, v.falha, pol, none, (w.drop i).head?⟩ [] f w [] [] out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.o_cauda_do_literal_alem` (proof elided · prova elidida)

> ★★ **A CAUDA DO LITERAL ALÉM DA TESTEMUNHA**: marcado o marcador e esgotada a procura sem
> inventar, o bit lido é o silêncio — a guarda da presença não casa nunca; a testemunha volta
> íntegra.

```lean
theorem o_cauda_do_literal_alem (v : EstadoV) (w f : List Simbolo) (out : List Bool)
    (i : ℕ) (pol : Bool) (hle : w.length < i) :
    correr aVerificadora
      (aConfig (some Fase.leMarcador) v []
        ((if pol then Simbolo.litT else Simbolo.litF) :: f)
        w (List.replicate i Simbolo.tick) [] out) (1 + (i + 2) + (w.length + 1))
      = some (aConfig (some Fase.leMarcador)
          ⟨Fase.procuraBit, v.falha, pol, none, none⟩ [] f w [] [] out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.o_literal_verifica_alem` (proof elided · prova elidida)

> ★★ **O LITERAL ALÉM DA TESTEMUNHA**: com os ticks à frente do marcador e o índice além do
> alcance, o bit lido é o silêncio e a guarda não casa — o literal não serve.

```lean
theorem o_literal_verifica_alem (v : EstadoV) (w f : List Simbolo) (out : List Bool)
    (i : ℕ) (pol : Bool) (hle : w.length < i) :
    correr aVerificadora
      (aConfig (some Fase.leMarcador) v []
        (List.replicate i Simbolo.tick ++ (if pol then Simbolo.litT else Simbolo.litF) :: f)
        w [] [] out) (i + 1 + (i + 2) + (w.length + 1))
      = some (aConfig (some Fase.leMarcador)
          ⟨Fase.procuraBit, v.falha, pol, none, none⟩ [] f w [] [] out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.o_literal_cobre` (proof elided · prova elidida)

> ★★★ **O LITERAL COBRE TODO ÍNDICE, COM A COTA**: dentro do alcance ou além, o literal
> processa-se com combustível limitado — a cota do literal é linear no índice e na testemunha.

```lean
theorem o_literal_cobre (v : EstadoV) (w f : List Simbolo) (out : List Bool)
    (i : ℕ) (pol : Bool) :
    ∃ fuel : ℕ, fuel ≤ 3 * (i + 1) + (w.length + 1) + 3 ∧
      correr aVerificadora
        (aConfig (some Fase.leMarcador) v []
          (List.replicate i Simbolo.tick ++ (if pol then Simbolo.litT else Simbolo.litF) :: f)
          w [] [] out) fuel
        = some (if ((w.drop i).head?.isSome && (((w.drop i).head? == some Simbolo.um) == pol)) then
            aConfig (some Fase.saltaLiterais)
              ⟨Fase.procuraBit, false, pol, none, (w.drop i).head?⟩ [] f w [] [] out
          else aConfig (some Fase.leMarcador)
              ⟨Fase.procuraBit, v.falha, pol, none, (w.drop i).head?⟩ [] f w [] [] out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_escreveVerdade` (proof elided · prova elidida)

> ★ **O PASSO DA VERDADE**: escreve a luz na saída e vai à parada.

```lean
theorem passo_escreveVerdade (v : EstadoV) (f t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.escreveVerdade) v [] f t c r out)
      = some (aConfig (some Fase.parada) v [] f t c r (true :: out)) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_escreveMentira` (proof elided · prova elidida)

> ★ **O PASSO DA MENTIRA**: escreve a ausência na saída e vai à parada.

```lean
theorem passo_escreveMentira (v : EstadoV) (f t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.escreveMentira) v [] f t c r out)
      = some (aConfig (some Fase.parada) v [] f t c r (false :: out)) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_parada` (proof elided · prova elidida)

> ★ **O PASSO DA PARADA**: a parada vai à limpeza da fórmula.

```lean
theorem passo_parada (v : EstadoV) (f t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.parada) v [] f t c r out)
      = some (aConfig (some Fase.limpaFormula) v [] f t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_limpaFormula_cons` (proof elided · prova elidida)

> ★ **O PASSO DA LIMPA-FÓRMULA, COM SÍMBOLO**: drena um símbolo da fórmula.

```lean
theorem passo_limpaFormula_cons (v : EstadoV) (s₀ : Simbolo) (f' t c r : List Simbolo)
    (out : List Bool) :
    Turing.FinTM2.step aVerificadora
      (aConfig (some Fase.limpaFormula) v [] (s₀ :: f') t c r out)
      = some (aConfig (some Fase.limpaFormula) { v with lido := some s₀ } [] f' t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_limpaFormula_nil` (proof elided · prova elidida)

> ★ **O PASSO DA LIMPA-FÓRMULA, VAZIA**: a fórmula limpa, à limpa-testemunha.

```lean
theorem passo_limpaFormula_nil (v : EstadoV) (t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora
      (aConfig (some Fase.limpaFormula) v [] [] t c r out)
      = some (aConfig (some Fase.limpaTestemunha) { v with lido := none } [] [] t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_limpaTestemunha_cons` (proof elided · prova elidida)

> ★ **O PASSO DA LIMPA-TESTEMUNHA, COM SÍMBOLO**: drena um símbolo da testemunha.

```lean
theorem passo_limpaTestemunha_cons (v : EstadoV) (s₀ : Simbolo) (t' f c r : List Simbolo)
    (out : List Bool) :
    Turing.FinTM2.step aVerificadora
      (aConfig (some Fase.limpaTestemunha) v [] f (s₀ :: t') c r out)
      = some (aConfig (some Fase.limpaTestemunha) { v with lido := some s₀ } [] f t' c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_limpaTestemunha_nil` (proof elided · prova elidida)

> ★ **O PASSO DA LIMPA-TESTEMUNHA, VAZIA**: a testemunha limpa, o estado zera-se — ao halt final.

```lean
theorem passo_limpaTestemunha_nil (v : EstadoV) (f c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora
      (aConfig (some Fase.limpaTestemunha) v [] f [] c r out)
      = some (aConfig (some Fase.paradaFinal)
          ⟨Fase.copiaEntrada, false, false, none, none⟩ [] f [] c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_paradaFinal` (proof elided · prova elidida)

> ★ **O PASSO DA PARADA FINAL**: o halt — o rótulo apaga-se com a casa limpa.

```lean
theorem passo_paradaFinal (v : EstadoV) (f t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig (some Fase.paradaFinal) v [] f t c r out)
      = some (aConfig none v [] f t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.limpaFormula_fecha` (proof elided · prova elidida)

> ★ **O LAÇO DA LIMPA-FÓRMULA**: drena a fórmula inteira.

```lean
theorem limpaFormula_fecha (v : EstadoV) (t c r : List Simbolo) (out : List Bool) :
    ∀ (f : List Simbolo),
      correr aVerificadora (aConfig (some Fase.limpaFormula) v [] f t c r out) (f.length + 1)
        = some (aConfig (some Fase.limpaTestemunha) { v with lido := none } [] [] t c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.limpaTestemunha_fecha` (proof elided · prova elidida)

> ★ **O LAÇO DA LIMPA-TESTEMUNHA**: drena a testemunha inteira; no fim, o estado zera-se.

```lean
theorem limpaTestemunha_fecha (v : EstadoV) (f c r : List Simbolo) (out : List Bool) :
    ∀ (t : List Simbolo),
      correr aVerificadora (aConfig (some Fase.limpaTestemunha) v [] f t c r out) (t.length + 1)
        = some (aConfig (some Fase.paradaFinal)
            ⟨Fase.copiaEntrada, false, false, none, none⟩ [] f [] c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_limpeza_fecha` (proof elided · prova elidida)

> ★★ **A LIMPEZA FECHA**: da parada à configuração final limpa — a fórmula e a testemunha
> drenadas, o estado zerado, o rótulo apagado: a casa em ordem para o `haltList` da Mathlib.

```lean
theorem a_limpeza_fecha (v : EstadoV) (f t c r : List Simbolo) (out : List Bool) :
    correr aVerificadora (aConfig (some Fase.parada) v [] f t c r out)
        (1 + (f.length + 1) + (t.length + 1) + 1)
      = some (aConfig none ⟨Fase.copiaEntrada, false, false, none, none⟩ [] [] [] c r out) := …
```

**theorem** `TGLExt.AMaquinaVerifica.passo_parada_halt` (proof elided · prova elidida)

> ★ **O PASSO PARADO**: com o rótulo apagado, a máquina não anda — o `none` da Mathlib.

```lean
theorem passo_parada_halt (v : EstadoV) (f t c r : List Simbolo) (out : List Bool) :
    Turing.FinTM2.step aVerificadora (aConfig none v [] f t c r out) = none := …
```

**theorem** `TGLExt.AMaquinaVerifica.inicioClausula_vazio_fecha` (proof elided · prova elidida)

> ★ **OS TRÊS PASSOS DO VAZIO**: a fórmula vazia decide a verdade — o terminador da fórmula, o
> fim da entrada, a luz escrita, a parada.

```lean
theorem inicioClausula_vazio_fecha (v : EstadoV) (t c r : List Simbolo) (out : List Bool) :
    correr aVerificadora (aConfig (some Fase.inicioClausula) v [] [Simbolo.fimF] t c r out) 3
      = some (aConfig (some Fase.parada) { v with lido := none } [] [] t c r (true :: out)) := …
```

### `TGLExt.AMaquinaVerificaHabitante` · v415 · 5 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaVerificaHabitante.lean)

> # A verificadora em tempo polinomial no modelo padrão
>
> ## O que é
>
> A ponte entre o corredor da casa (`correr`) e o iterador da Mathlib (`EvalsToInTime`), e com ela o habitante da especificação fixa
> `ObjetivoTM2Polinomial`: a máquina `aVerificadora`, com as codificações `codificaEntrada` e `codificaSaida`, computa
> `verificaNaFita` em tempo polinomial na definição da Mathlib (`Turing.TM2ComputableInPolyTime`), com o polinômio X² + 20X + 10. A
> codificação da entrada é injetiva (`APonteAoTM2.codificaEntrada_injetiva`).
>
> ## O que fica provado [REAL]
>
> 1. ★ `ponte_correr_para`: o corredor e o iterador da Mathlib (`(flip bind f)^[k]`) se encontram dentro do combustível.
> 2. ★ `a_mapa_entrada_id`, `a_mapa_saida_id`: os mapas dos alfabetos são a identidade.
> 3. ★ `a_config_final_e_o_haltList`: a configuração final limpa é o `haltList` da Mathlib.
> 4. ★★★ `a_verificadora_em_tempo_polinomial`: `Nonempty (Turing.TM2ComputableInPolyTime codificaEntrada codificaSaida
>    (fun p => verificaNaFita p.1 p.2))`, com o tempo X² + 20X + 10.
>
> Na língua de Cook–Levin, este é o verificador polinomial do certificado de SAT: SAT está em NP (Cook 1971) [KNOWN]. A mesma
> especificação já é habitada, com outra máquina, por `SimCompleta` (`verificacao_tm2_polinomial`) e por `OLacoDasClausulas`
> (`o_objetivo_cumprido`); este é um terceiro caminho, com a verificadora das duas guardas e o polinômio explícito.
>
> ## O que NÃO se afirma
>
> * Esta máquina recebe a leitura, não a procura: não decide SAT sem testemunha.
> * Que esta pedra seja termo do gate: o termo do gate é `a_maquina_com_o_leitor_decide_SAT`.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**theorem** `TGLExt.AMaquinaVerifica.ponte_correr_para` (proof elided · prova elidida)

> ★ **A PONTE DO CORREDOR AO ITERADOR**: o corredor da casa e o iterador do Mathlib
> (`(flip bind f)^[n]`) contam os mesmos passos — há um ponto de encontro dentro do combustível.

```lean
theorem ponte_correr_para (tm : Turing.FinTM2) (c₀ : tm.Cfg) :
    ∀ (n : ℕ), ∃ k ≤ n, (flip bind tm.step)^[k] c₀
      = correr tm c₀ n := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_mapa_entrada_id` (proof elided · prova elidida)

> ★ **O MAPA DA ENTRADA É A IDENTIDADE** (auxiliar do habitante).

```lean
theorem a_mapa_entrada_id (X : List Simbolo) :
    List.map aAuxDaVerificadora.inputAlphabet.invFun X = X := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_mapa_saida_id` (proof elided · prova elidida)

> ★ **O MAPA DA SAÍDA É A IDENTIDADE** (auxiliar do habitante).

```lean
theorem a_mapa_saida_id (X : List Bool) :
    List.map aAuxDaVerificadora.outputAlphabet.invFun X = X := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_config_final_e_o_haltList` (proof elided · prova elidida)

> ★ **A CONFIGURAÇÃO FINAL LIMPA É O HALTLIST** (auxiliar do habitante).

```lean
theorem a_config_final_e_o_haltList (b : Bool) :
    aConfig none ⟨Fase.copiaEntrada, false, false, none, none⟩ [] [] [] [] [] [b]
      = Turing.haltList aVerificadora [b] := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_verificadora_em_tempo_polinomial` (proof elided · prova elidida)

> ★★★ **A VERIFICADORA EM TEMPO POLINOMIAL**: o habitante do `ObjetivoTM2Polinomial` — a
> verificação do certificado de SAT é polinomial no modelo padrão, com as codificações fixas da
> casa.

```lean
theorem a_verificadora_em_tempo_polinomial :
    Nonempty (Turing.TM2ComputableInPolyTime codificaEntrada codificaSaida
      (fun p => verificaNaFita p.1 p.2)) := …
```

### `TGLExt.AMaquinaVerificaMedidas` · v415 · 19 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMaquinaVerificaMedidas.lean)

> # As medidas da fita e a cota da corrida
>
> ## O que fica provado [REAL]
>
> 1. `aSomaDosIndices`, `aSomaDosLiterais` [DEF]: a soma dos índices (com um por literal) e o número de literais da fórmula.
> 2. ★ `codificaLiteral_length`, `codificaClausula_length`, `codificaFormula_length`, `codificaEntrada_length`,
>    `flatMap_codificaClausula_length`, `codificaFormula_length_reverse`: os comprimentos das codificações na fita.
> 3. ★ `litNaPilha_length`, `flatMap_litNaPilha_length`, `flatMap_clausulaNaPilha_length`, `pilhaDaCorrida_length_le`: os comprimentos
>    na pilha; a pilha da corrida não é maior que a fórmula codificada.
> 4. ★ `sum_map_cotaLit`, `aSomaDosLiterais_le_indices`, `aSomaDosIndices_reverse`, `aSomaDosLiterais_reverse` (auxiliares da
>    contabilidade).
> 5. ★★ `cotaBloco_le` e `cotaCorrida_le`: as cotas do bloco e da corrida em termos da soma dos índices, do número de literais e do
>    comprimento da testemunha.
> 6. ★★ `a_cota_da_corrida_em_L`: com L o comprimento da entrada codificada, a corrida custa no máximo L² + 13L passos.
>
> ## O que NÃO se afirma
>
> * Uma cota de passos para decidir SAT: as medidas contam os passos da verificação de uma testemunha dada.
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AMaquinaVerifica.aSomaDosIndices`

> [DEF] A soma dos índices com o custo de um por literal.

```lean
def aSomaDosIndices (φf : List (List (ℕ × Bool))) : ℕ :=
  (φf.map (fun C => (C.map (fun p => p.1 + 1)).sum)).sum
```

**def** `TGLExt.AMaquinaVerifica.aSomaDosLiterais`

> [DEF] A soma dos literais.

```lean
def aSomaDosLiterais (φf : List (List (ℕ × Bool))) : ℕ := (φf.map List.length).sum
```

**theorem** `TGLExt.AMaquinaVerifica.codificaLiteral_length` (proof elided · prova elidida)

> ★ **A MEDIDA DO LITERAL NA FITA**.

```lean
theorem codificaLiteral_length (p : ℕ × Bool) :
    (codificaLiteral p).length = p.1 + 1 := …
```

**theorem** `TGLExt.AMaquinaVerifica.codificaClausula_length` (proof elided · prova elidida)

> ★ **A MEDIDA DA CLÁUSULA NA FITA**.

```lean
theorem codificaClausula_length (C : List (ℕ × Bool)) :
    (codificaClausula C).length = (C.map (fun p => p.1 + 1)).sum + 1 := …
```

**theorem** `TGLExt.AMaquinaVerifica.codificaFormula_length` (proof elided · prova elidida)

> ★ **A MEDIDA DA FÓRMULA NA FITA**.

```lean
theorem codificaFormula_length (φf : List (List (ℕ × Bool))) :
    (codificaFormula φf).length = aSomaDosIndices φf + φf.length + 1 := …
```

**theorem** `TGLExt.AMaquinaVerifica.codificaEntrada_length` (proof elided · prova elidida)

> ★ **A MEDIDA DA ENTRADA NA FITA**.

```lean
theorem codificaEntrada_length (φf : List (List (ℕ × Bool))) (bits : List Bool) :
    (codificaEntrada (φf, bits)).length = (codificaFormula φf).length + 1 + bits.length := …
```

**theorem** `TGLExt.AMaquinaVerifica.litNaPilha_length` (proof elided · prova elidida)

> ★ **A MEDIDA DO LITERAL NA PILHA**.

```lean
theorem litNaPilha_length (p : ℕ × Bool) : (litNaPilha p).length = p.1 + 1 := …
```

**theorem** `TGLExt.AMaquinaVerifica.flatMap_litNaPilha_length` (proof elided · prova elidida)

> ★ **A MEDIDA DO FLATMAP NA PILHA**.

```lean
theorem flatMap_litNaPilha_length (Ls : List (ℕ × Bool)) :
    (Ls.flatMap litNaPilha).length = (Ls.map (fun p => p.1 + 1)).sum := …
```

**theorem** `TGLExt.AMaquinaVerifica.sum_map_cotaLit` (proof elided · prova elidida)

> ★ **A SOMA COM A CONSTANTE** (auxiliar da contabilidade).

```lean
theorem sum_map_cotaLit (w : List Simbolo) :
    ∀ (C : List (ℕ × Bool)),
      (C.map (cotaLit w)).sum = 3 * (C.map (fun p => p.1 + 1)).sum + C.length * (w.length + 4) := …
```

**theorem** `TGLExt.AMaquinaVerifica.cotaBloco_le` (proof elided · prova elidida)

> ★★ **A COTA DO BLOCO EM TERMOS DOS ÍNDICES**.

```lean
theorem cotaBloco_le (w : List Simbolo) (C : List (ℕ × Bool)) :
    cotaBloco w C ≤ 4 * ((C.map (fun p => p.1 + 1)).sum) + C.length * (w.length + 6) + 2 := …
```

**theorem** `TGLExt.AMaquinaVerifica.cotaCorrida_le` (proof elided · prova elidida)

> ★★ **A COTA DA CORRIDA EM TERMOS DOS ÍNDICES**.

```lean
theorem cotaCorrida_le (w : List Simbolo) :
    ∀ (φf : List (List (ℕ × Bool))),
      cotaCorrida w φf ≤ 4 * aSomaDosIndices φf + aSomaDosLiterais φf * (w.length + 6)
        + 3 * φf.length := …
```

**theorem** `TGLExt.AMaquinaVerifica.aSomaDosLiterais_le_indices` (proof elided · prova elidida)

> ★ **OS LITERAIS SÃO MENORES QUE OS ÍNDICES** (cada literal custa ao menos um símbolo).

```lean
theorem aSomaDosLiterais_le_indices (φf : List (List (ℕ × Bool))) :
    aSomaDosLiterais φf ≤ aSomaDosIndices φf := …
```

**theorem** `TGLExt.AMaquinaVerifica.aSomaDosIndices_reverse` (proof elided · prova elidida)

> ★ **A SOMA DOS ÍNDICES NÃO VÊ A ORDEM** (auxiliar da contabilidade).

```lean
theorem aSomaDosIndices_reverse (Cs : List (List (ℕ × Bool))) :
    aSomaDosIndices Cs.reverse = aSomaDosIndices Cs := …
```

**theorem** `TGLExt.AMaquinaVerifica.aSomaDosLiterais_reverse` (proof elided · prova elidida)

> ★ **A SOMA DOS LITERAIS NÃO VÊ A ORDEM** (auxiliar da contabilidade).

```lean
theorem aSomaDosLiterais_reverse (Cs : List (List (ℕ × Bool))) :
    aSomaDosLiterais Cs.reverse = aSomaDosLiterais Cs := …
```

**theorem** `TGLExt.AMaquinaVerifica.flatMap_codificaClausula_length` (proof elided · prova elidida)

> ★ **A MEDIDA DO FLATMAP DAS CLÁUSULAS NA FITA** (auxiliar).

```lean
theorem flatMap_codificaClausula_length (Cs : List (List (ℕ × Bool))) :
    (Cs.flatMap codificaClausula).length = aSomaDosIndices Cs + Cs.length := …
```

**theorem** `TGLExt.AMaquinaVerifica.flatMap_clausulaNaPilha_length` (proof elided · prova elidida)

> ★ **A MEDIDA DO FLATMAP DAS CLÁUSULAS NA PILHA** (auxiliar).

```lean
theorem flatMap_clausulaNaPilha_length (Cs : List (List (ℕ × Bool))) :
    (Cs.flatMap clausulaNaPilha).length = aSomaDosIndices Cs + Cs.length := …
```

**theorem** `TGLExt.AMaquinaVerifica.codificaFormula_length_reverse` (proof elided · prova elidida)

> ★ **A MEDIDA DA FÓRMULA NÃO VÊ A ORDEM** (auxiliar da contabilidade).

```lean
theorem codificaFormula_length_reverse (Cs : List (List (ℕ × Bool))) :
    (codificaFormula Cs.reverse).length = (codificaFormula Cs).length := …
```

**theorem** `TGLExt.AMaquinaVerifica.pilhaDaCorrida_length_le` (proof elided · prova elidida)

> ★★ **A MEDIDA DA PILHA DA CORRIDA**: a pilha não passa da fita da fórmula.

```lean
theorem pilhaDaCorrida_length_le (Cs : List (List (ℕ × Bool))) :
    (pilhaDaCorrida Cs).length ≤ (codificaFormula Cs).length := …
```

**theorem** `TGLExt.AMaquinaVerifica.a_cota_da_corrida_em_L` (proof elided · prova elidida)

> ★★ **A COTA DA CORRIDA É QUADRÁTICA NA FITA**: com L o comprimento da entrada codificada,
> a corrida custa no máximo L² + 13L.

```lean
theorem a_cota_da_corrida_em_L (φf : List (List (ℕ × Bool))) (bits : List Bool) :
    cotaCorrida (codificaBits bits) φf
      ≤ (codificaEntrada (φf, bits)).length * (codificaEntrada (φf, bits)).length
        + 13 * (codificaEntrada (φf, bits)).length := …
```

### `TGLExt.AMedidaDaArvore` · v415 · 6 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AMedidaDaArvore.lean)

> # A medida da árvore: quantas revisões cada fórmula pede
>
> ## O que é
>
> O laço da busca com a poda, contado: devolve, junto da resposta, o número de revisões (voltas a um ponto de escolha com portas).
>
> ## O que fica provado [REAL]
>
> 1. `lacoComPodaC`, `processoComPodaC` [DEF]: o laço contado.
> 2. ★★ `a_medida_a_arvore_nos_muros`: `phiTrap` pede exatamente uma revisão; `phiCE` e `phiFofa2`, nenhuma (por `decide`).
> 3. ★★ `a_medida_a_arvore_na_bateria`: nenhuma revisão nas fórmulas pequenas `phiFofa` e `phiCadeia` e em duas fórmulas de
>    cinco variáveis (sementes 13, com solução, e 207, sem solução); numa fórmula sem solução de uma variável, o silêncio (por
>    `decide`).
> 4. ★★ `a_medida_o_contado_e_o_simples_concordam`: o laço contado responde com eco em `phiTrap`, `phiCE` e `phiFofa2`, como
>    o laço da busca (por `decide`).
>
> ## O que NÃO se afirma
>
> * Uma cota para o número de revisões em toda fórmula: segue [OPEN].
> * Que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial: segue [OPEN].
> * Nada sobre a natureza.
>
> Sem sorry, sem axioma novo.

**def** `TGLExt.AMedidaDaArvore.lacoComPodaC`

> [DEF] O laço com a poda, contado: devolve a resposta, o espectro, e o número de revisões (o detector
> do retorno-silêncio disparando com a pilha não-vazia).

```lean
def lacoComPodaC {n : ℕ} (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → List (Espectro2 n × List (Literal n)) → ℕ →
      (Option (Fin n → Bool)) × Espectro2 n × ℕ
  | 0, S, x, _, rev => (if custoCNF φ x = 0 then some x else none, S, rev)
  | fuel + 1, S, x, pilha, rev =>
    let w := …
```

**def** `TGLExt.AMedidaDaArvore.processoComPodaC`

> [DEF] O processo com a poda, contado.

```lean
def processoComPodaC {n : ℕ} (φ : CNF n) (fuel : ℕ) (x : Fin n → Bool) :=
  let S₀ := fechoDoCampo φ (n + 2) []
  lacoComPodaC φ fuel S₀ (ressurreicaoConstrutiva S₀) [] 0
```

**def** `TGLExt.AMedidaDaArvore.revisoesPedidas`

> [MEDIDA] As revisões pedidas por uma fórmula: o terceiro componente do processo contado.

```lean
def revisoesPedidas {n : ℕ} (φ : CNF n) (fuel : ℕ) : ℕ :=
  (processoComPodaC φ fuel (fun _ => false)).2.2
```

**theorem** `TGLExt.AMedidaDaArvore.a_medida_a_arvore_nos_muros` (proof elided · prova elidida)

> ★★ **A ÁRVORE NOS MUROS**: as revisões pedidas pelas três paredes — a poda trabalha exatamente onde o
> campo a guarda.

```lean
theorem a_medida_a_arvore_nos_muros :
    revisoesPedidas phiTrap 12 = 1
    ∧ revisoesPedidas phiCE 12 = 0
    ∧ revisoesPedidas phiFofa2 12 = 0 := …
```

**theorem** `TGLExt.AMedidaDaArvore.a_medida_a_arvore_na_bateria` (proof elided · prova elidida)

> ★★ **A ÁRVORE NA BATERIA**: as revisões numa amostra da bateria (a fofa, a cadeia, duas da varredura,
> a insatisfazível): a morte certa não pede poda nos casos fáceis.

```lean
theorem a_medida_a_arvore_na_bateria :
    revisoesPedidas phiFofa 12 = 0
    ∧ revisoesPedidas phiCadeia 12 = 0
    ∧ revisoesPedidas (geraCNF5 13 21) 12 = 0
    ∧ revisoesPedidas (geraCNF5 207 21) 12 = 0
    ∧ (processoComPodaC ([[⟨0, true⟩], [⟨0, false⟩]] : CNF 1) 12 (fun _ => false)).1 = none := …
```

**theorem** `TGLExt.AMedidaDaArvore.a_medida_o_contado_e_o_simples_concordam` (proof elided · prova elidida)

> ★★ A consistência: o laço contado e o laço simples respondem o mesmo nos muros.

```lean
theorem a_medida_o_contado_e_o_simples_concordam :
    (processoComPodaC phiTrap 10 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaC phiCE 10 (fun _ => false)).1.isSome = true
    ∧ (processoComPodaC phiFofa2 10 (fun _ => false)).1.isSome = true := …
```


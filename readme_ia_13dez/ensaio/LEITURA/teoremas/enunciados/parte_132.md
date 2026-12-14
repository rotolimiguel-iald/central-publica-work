<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 132 of 138 · parte 132 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_131.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_133.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

      (1 + (m.length + (j + 1)))
      = some (aConfigE (some FaseE.restauraPivM) { v with achou := some SimboloE.sep } e sa tr am av rest ap
          (List.replicate j SimboloE.tick ++ c) q pq q2 (List.replicate j SimboloE.tick ++ tb)
          ((m.map simboloDeBit).reverse ++ pm) (simboloDeValor y :: pv) apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.codificaMascara_eq_map_ofFn` (proof elided · prova elidida)

> ★ **A PONTE DA MÁSCARA**: a máscara codificada na fita é a lista de booleanos da função do solver,
> símbolo a símbolo.

```lean
theorem codificaMascara_eq_map_ofFn {n : ℕ} (a : Fin n → Bool) :
    codificaMascara a = (List.ofFn a).map simboloDeBit := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.valor_zmod2` (proof elided · prova elidida)

> ★ **A PONTE DO VALOR**: o xor dos valores como booleanos é a soma em ZMod 2 — a conjugação do valor
> na forma limpa.

```lean
theorem valor_zmod2 (x y : ZMod 2) : (decide (x = 1) != decide (y = 1)) = decide (x + y = 1) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.simboloDeValor_zmod2` (proof elided · prova elidida)

> ★ **A PONTE DO VALOR NOS SÍMBOLOS**: o símbolo do valor xorado é o símbolo da soma.

```lean
theorem simboloDeValor_zmod2 (x y : ZMod 2) :
    simboloDeValor ((x = 1) != (y = 1)) = simboloDeValor (((x + y : ZMod 2) = 1)) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.replicate_append_cons` (proof elided · prova elidida)

> ★ A contagem do replicate com cauda: o replicate crescido é o replicate com o símbolo na cauda.

```lean
theorem replicate_append_cons (i : ℕ) (s : SimboloE) (c : List SimboloE) :
    List.replicate (i + 1) s ++ c = List.replicate i s ++ (s :: c) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.list_split_at` (proof elided · prova elidida)

> ★ **A PONTE DA POSIÇÃO NA LISTA**: a lista se parte na posição i — os primeiros i, o bit da posição,
> o resto. (A forma que o teste do bit consome.)

```lean
theorem list_split_at (L : List Bool) (i : ℕ) (hi : i < L.length) :
    L = L.take i ++ L[i] :: L.drop (i + 1) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.getElem_ofFn_bool` (proof elided · prova elidida)

> ★ **A PONTE DO BIT DA FUNÇÃO**: o bit da máscara do solver na posição i é o i-ésimo da lista.

```lean
theorem getElem_ofFn_bool {n : ℕ} (a : Fin n → Bool) (i : ℕ) (hi : i < n) :
    (List.ofFn a)[i]'(by simp [hi]) = a ⟨i, hi⟩ := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.xorBits_eq_zipWith` (proof elided · prova elidida)

> ★ O xorBits é o zip com o xor: a forma da ponte com o solver.

```lean
theorem xorBits_eq_zipWith (w p : List Bool) (h : p.length = w.length) :
    xorBits w p = List.zipWith (fun a b => a != b) w p := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.zipWith_ofFn` (proof elided · prova elidida)

> ★ O zip de listas de funções é a lista da aplicação ponto a ponto.

```lean
theorem zipWith_ofFn {n : ℕ} (f : Bool → Bool → Bool) (a b : Fin n → Bool) :
    List.zipWith f (List.ofFn a) (List.ofFn b) = List.ofFn (fun i => f (a i) (b i)) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.xorBits_ofFn` (proof elided · prova elidida)

> ★★ **A PONTE DO XOR**: o xor alinhado na fita é o xorPonto do solver, bit a bit.

```lean
theorem xorBits_ofFn {n : ℕ} (a b : Fin n → Bool) :
    xorBits (List.ofFn a) (List.ofFn b) = List.ofFn (xorPonto a b) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_decidePivo_b0` (proof elided · prova elidida)

> ★★ **O LAÇO DA DECISÃO DO PIVÔ (OS B0)**: a varredura pula os b0 — ao trabalho, e a conta cresce em
> ticks — em `u` passos, ficando na fase.

```lean
theorem laco_decidePivo_b0 (u : ℕ)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa tr
        (List.replicate u SimboloE.b0 ++ (SimboloE.b1 :: rest)) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.decidePivo) { v with achou := achouApos (List.replicate u SimboloE.b0) a₀ } e sa
          (List.replicate u SimboloE.b0 ++ tr) (SimboloE.b1 :: rest) av pi ap
          (List.replicate u SimboloE.tick ++ c) q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_decidePivo_b1` (proof elided · prova elidida)

> ★★ **O BLOCO DA DECISÃO DO PIVÔ (O B1)**: encontrado o b1, à restauração da decisão.

```lean
theorem bloco_decidePivo_b1 (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa tr (SimboloE.b1 :: rest) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (1)
      = some (aConfigE (some FaseE.restauraDecide) { v with achou := some SimboloE.b1 } e sa tr (SimboloE.b1 :: rest) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_decidePivo_vazio` (proof elided · prova elidida)

> ★★ **O BLOCO DA DECISÃO DO PIVÔ (O ESVAZIO)**: a máscara anulou — ao descarte.

```lean
theorem bloco_decidePivo_vazio (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (1)
      = some (aConfigE (some FaseE.descarta) { v with achou := none } e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraDecide` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DA DECISÃO**: os b0 do trabalho voltam à máscara — em `u + 1` passos, à
> inserção do pivô.

```lean
theorem bloco_restauraDecide (u : ℕ)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraDecide) { v with achou := a₀ } e sa (List.replicate u SimboloE.b0) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (u + 1)
      = some (aConfigE (some FaseE.inserePivo) { v with achou := none } e sa [] (List.replicate u SimboloE.b0 ++ am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_testaBit_pos` (proof elided · prova elidida)

> ★★★ **O BLOCO DO TESTE DO BIT NA POSIÇÃO** (a forma da ponte embutida): a máscara do solver na fita,
> a conta em ticks da posição — os primeiros `i.val` bits ao trabalho (invertidos), o bit `ac i` lido ao
> bitT, e à restauração do teste.

```lean
theorem bloco_testaBit_pos {n : ℕ} (ac : Fin n → Bool) (i : Fin n)
    (v : EstadoE) (e sa tr av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.testaBit) v e sa tr ((List.ofFn ac).map simboloDeBit) av pi ap
        (List.replicate i.val SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr)
      (i.val + 1)
      = some (aConfigE (some FaseE.restauraTesta)
          { v with achou := some (simboloDeBit (ac i)), bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa
          (((List.take i.val (List.ofFn ac)).map simboloDeBit).reverse ++ tr)
          (simboloDeBit (ac i) :: (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit)) av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.ofFn_split_bool` (proof elided · prova elidida)

> ★ **A PONTE DA PARTIÇÃO DO OFN COM O BIT DA FUNÇÃO**: a lista da máscara se parte na posição do pivô
> com o bit `ac i` explícito.

```lean
theorem ofFn_split_bool {n : ℕ} (ac : Fin n → Bool) (i : Fin n) :
    List.ofFn ac = List.take i.val (List.ofFn ac) ++ ac i :: List.drop (i.val + 1) (List.ofFn ac) := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.encodePivo`

> [DEF] O pivô com a posição anotada, na codificação da pilha (o layout direto).

```lean
def encodePivo {n : ℕ} (t : (Fin n → Bool) × ZMod 2 × Fin n) : List SimboloE :=
  pivNaPilha (t.1, t.2.1) t.2.2
```

**def** `TGLExt.ACorrecaoDaEscalonadora.encodePivoInv`

> [DEF] O pivô com a posição anotada, na codificação invertida (o layout do auxPivots na remontagem).

```lean
def encodePivoInv {n : ℕ} (t : (Fin n → Bool) × ZMod 2 × Fin n) : List SimboloE :=
  SimboloE.sep :: ((List.replicate t.2.2.val SimboloE.tick) ++
    (((List.ofFn t.1).map simboloDeBit).reverse ++ [simboloDeValor (t.2.1 = 1)]))
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passoReduzir_bit_aceso` (proof elided · prova elidida)

> ★ O passo da redução com o bit aceso: a máscara xora o pivô e o valor soma.

```lean
theorem passoReduzir_bit_aceso {n : ℕ} (m : Fin n → Bool) (v₂ : ZMod 2) (av : (Fin n → Bool) × ZMod 2)
    (i : Fin n) (hp : bitPivo m = some i) (hb : av.1 i = true) :
    TGLExt.OSolverGF2_Parte2.passoReduzir (m, v₂) av = (xorPonto av.1 m, av.2 + v₂) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passoReduzir_bit_apagado` (proof elided · prova elidida)

> ★ O passo da redução com o bit apagado: a equação não muda.

```lean
theorem passoReduzir_bit_apagado {n : ℕ} (m : Fin n → Bool) (v₂ : ZMod 2) (av : (Fin n → Bool) × ZMod 2)
    (i : Fin n) (hp : bitPivo m = some i) (hb : av.1 i = false) :
    TGLExt.OSolverGF2_Parte2.passoReduzir (m, v₂) av = av := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoApagado`

> [DEF] O custo do ciclo de um pivô com o bit apagado.

```lean
def custoApagado (n i : ℕ) : ℕ :=
  1 + (n + (i + 1)) + ((n + 1) + ((i + 1) + ((i + 1) + ((1 + (n + (i + 1))) + 1))))
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoAceso`

> [DEF] O custo do ciclo de um pivô com o bit aceso.

```lean
def custoAceso (n i : ℕ) : ℕ :=
  1 + (n + (i + 1)) + ((n + 1) + ((i + 1) + ((i + 1) + ((n + 1) + ((n + 1) + ((1 + (n + (n + (i + 1)))) + 1))))))
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoCiclo`

> [DEF] O custo do ciclo dos pivôs: por pivô, o custo do seu caso (o bit da posição decide), com a
> equação evoluindo pelo passo da redução.

```lean
def custoCiclo {n : ℕ} (ac : Fin n → Bool) (vc : ZMod 2) :
    List ((Fin n → Bool) × ZMod 2 × Fin n) → ℕ
  | [] => 0
  | (mp, vp, ip) :: R' =>
    cond (ac ip) (custoAceso n ip.val) (custoApagado n ip.val) +
      custoCiclo (cond (ac ip) (xorPonto ac mp) ac) (cond (ac ip) (vc + vp) vc) R'
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_ciclo_pivo_apagado` (proof elided · prova elidida)

> ★★★ **O BLOCO DO CICLO DE UM PIVÔ (O BIT APAGADO)**: o pivô inteiro processado contra a equação
> corrente quando o bit da sua posição está apagado — a leitura, a restauração da máscara, o teste do bit,
> a restauração, e a remontagem sem xor — fechando no lePivo seguinte com a equação intacta. O invariante
> do `passoReduzir` quando o bit é falso: a equação não muda. As pilhas de trabalho são vazias nas bordas
> do ciclo (a forma do invariante).

```lean
theorem bloco_ciclo_pivo_apagado {n : ℕ} (mp : Fin n → Bool) (vp : ZMod 2) (i : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (hbit : ac i = false)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa ap₀ restENC : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          ((List.replicate i.val SimboloE.tick) ++ (SimboloE.sep :: restENC)))) ap₀ [] [] [] [] [] [] [] [] [] [] [])
      (1 + (n + (i.val + 1)) + ((n + 1) + ((i.val + 1) + ((i.val + 1) + ((1 + (n + (i.val + 1))) + 1)))))
      = some (aConfigE (some FaseE.lePivo) { v with achou := none, xored := false, bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] restENC
        (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.xorBits_length` (proof elided · prova elidida)

> ★ O comprimento do xor alinhado: preservado quando as listas têm o mesmo comprimento.

```lean
theorem xorBits_length (w p : List Bool) (h : p.length = w.length) :
    (xorBits w p).length = w.length := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_ciclo_pivo_aceso` (proof elided · prova elidida)

> ★★★ **O BLOCO DO CICLO DE UM PIVÔ (O BIT ACESO)**: o pivô inteiro processado contra a equação
> corrente quando o bit da sua posição está aceso — a leitura, a restauração da máscara, o teste do bit, o
> xor das máscaras (a conjugação), o xor dos valores, e a remontagem com xor — fechando no lePivo seguinte
> com a equação xorada. O invariante do `passoReduzir` quando o bit é verdadeiro: a máscara xora o pivô e o
> valor soma.

```lean
theorem bloco_ciclo_pivo_aceso {n : ℕ} (mp : Fin n → Bool) (vp : ZMod 2) (i : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (hbit : ac i = true)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa ap₀ restENC : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          ((List.replicate i.val SimboloE.tick) ++ (SimboloE.sep :: restENC)))) ap₀ [] [] [] [] [] [] [] [] [] [] [])
      (1 + (n + (i.val + 1)) + ((n + 1) + ((i.val + 1) + ((i.val + 1) + ((n + 1) + ((n + 1) + ((1 + (n + (n + (i.val + 1)))) + 1)))))))
      = some (aConfigE (some FaseE.lePivo)
          { v with achou := none, xored := true, bitT := ((some (simboloDeValor (vp = 1))) == some SimboloE.v1) } e sa []
        ((List.ofFn (xorPonto ac mp)).map simboloDeBit) [simboloDeValor ((vc + vp : ZMod 2) = 1)] restENC
        (SimboloE.sep :: ((List.replicate i.val SimboloE.tick) ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: ap₀)))) [] [] [] [] [] [] [] [] [] [] []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.encodePivoInv_append` (proof elided · prova elidida)

> ★ A borda da remontagem: o pivô invertido com a cauda, na forma do bloco do ciclo.

```lean
theorem encodePivoInv_append {n : ℕ} (t : (Fin n → Bool) × ZMod 2 × Fin n) (ap₀ : List SimboloE) :
    encodePivoInv t ++ ap₀
      = SimboloE.sep :: ((List.replicate t.2.2.val SimboloE.tick) ++
        (((List.ofFn t.1).map simboloDeBit).reverse ++ (simboloDeValor (t.2.1 = 1) :: ap₀))) := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.estadoDoCiclo`

> [DEF] O estado ao fim do ciclo: o achou apagado, e o bitT/xored do último pivô processado (a
> equação evoluindo pelo passo da redução).

```lean
def estadoDoCiclo {n : ℕ} (v : EstadoE) (ac : Fin n → Bool) :
    List ((Fin n → Bool) × ZMod 2 × Fin n) → EstadoE
  | [] => { v with achou := none }
  | (mp, vp, ip) :: R' =>
    estadoDoCiclo
      ⟨v.fase, none,
        cond (ac ip) ((some (simboloDeValor (vp = 1))) == some SimboloE.v1) (simboloDeBit (ac ip) == SimboloE.b1),
        (ac ip)⟩
      (cond (ac ip) (xorPonto ac mp) ac) R'
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.ciclo_dos_pivots` (proof elided · prova elidida)

> ★★★ **O CICLO DOS PIVÔS**: o laço inteiro da redução — para cada pivô da lista, a leitura, o teste do
> bit da posição, o xor (se aceso) e a remontagem — fechando no decidePivo, com a equação reduzida na
> máscara e no valor (o `reduzirNova` do solver, passo a passo na fita) e os pivôs remontados no auxPivots
> na codificação invertida. O coração da correção da escalonadora.

```lean
theorem ciclo_dos_pivots {n : ℕ} (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hpos : ∀ t ∈ R, bitPivo t.1 = some t.2.2)
    (ac : Fin n → Bool) (vc : ZMod 2)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa ap₀ : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (R.flatMap encodePivo) ap₀ [] [] [] [] [] [] [] [] [] [] [])
      (custoCiclo ac vc R + 1)
      = some (aConfigE (some FaseE.decidePivo) (estadoDoCiclo v ac R) e sa []
        ((List.ofFn (reduzirNova ac vc (R.map fun t => (t.1, t.2.1))).1).map simboloDeBit)
        [simboloDeValor ((reduzirNova ac vc (R.map fun t => (t.1, t.2.1))).2 = 1)]
        [] ((R.reverse).flatMap encodePivoInv ++ ap₀) [] [] [] [] [] [] [] [] [] [] []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_restauraInsere_mask` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA RESTAURAÇÃO DA INSERÇÃO (A MÁSCARA): a máscara reduzida desce ao maskRed — em `|w|`
> passos, ficando na fase.

```lean
theorem laco_restauraInsere_mask (w : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraInsere) { v with achou := a₀ } e sa tr ((w.map simboloDeBit) ++ rest) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.restauraInsere) { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa tr rest av pi ap c q pq q2 tb pm pv apm
          ((w.map simboloDeBit).reverse ++ mr) am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_restauraInsere_conta` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA RESTAURAÇÃO DA INSERÇÃO (A POSIÇÃO): a conta desce ao posQ em ticks — em `u` passos,
> ficando na fase.

```lean
theorem laco_restauraInsere_conta (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraInsere) { v with achou := a₀ } e sa tr [] av pi ap (List.replicate u SimboloE.tick) [] pq q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.restauraInsere) { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ } e sa tr [] av pi ap []
        [] (List.replicate u SimboloE.tick ++ pq) q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraInsere` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DA INSERÇÃO**: a máscara ao maskRed, a posição ao posQ, o valor ao valRed
> — e à restauração da máscara pela viagem de ida.

```lean
theorem bloco_restauraInsere (w : List Bool) (u : ℕ) (x : Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraInsere) { v with achou := a₀ } e sa tr ((w.map simboloDeBit) ++ []) [simboloDeValor x] pi ap
        (List.replicate u SimboloE.tick) [] [] q2 tb pm pv apm mr am2 vr)
      (w.length + (u + 1))
      = some (aConfigE (some FaseE.restauraAuxM) { v with achou := some (simboloDeValor x) } e sa tr [] [] pi ap [] []
        (List.replicate u SimboloE.tick) q2 tb pm pv apm ((w.map simboloDeBit).reverse ++ mr) am2 (simboloDeValor x :: vr)) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraAuxM` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DA MÁSCARA (IDA)**: o maskRed desce ao auxMask com a cópia no auxM2 — em
> `|w| + 1` passos.

```lean
theorem bloco_restauraAuxM (w : List Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraAuxM) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb pm pv apm (w.map simboloDeBit) am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraAuxM2) { v with achou := none } e sa tr ((w.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm []
          ((w.map simboloDeBit).reverse ++ am2) vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraAuxM2` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DA MÁSCARA (VOLTA)**: a cópia no auxM2 sobe ao maskRed na ordem original
> — em `|w| + 1` passos, à leitura da transformação.

```lean
theorem bloco_restauraAuxM2 (w : List Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraAuxM2) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb pm pv apm mr (w.map simboloDeBit) vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm
          ((w.map simboloDeBit).reverse ++ mr) [] vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_refillQ` (proof elided · prova elidida)

> ★★ **O BLOCO DO REFILL DE Q (IDA)**: a posição em `posQ` é copiada para `auxQ` e `auxQ2`;
> ao esvaziar, a máquina inicia a viagem de volta.

```lean
theorem bloco_refillQ (u : ℕ) (v : EstadoE)
    (e sa tr am av pi ap c q q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.refillQ) v e sa tr am av pi ap c q (List.replicate u SimboloE.tick) q2 tb pm pv apm mr am2 vr)
      (u + 1)
      = some (aConfigE (some FaseE.refillQ2) { v with achou := none } e sa tr am av pi ap c
          (List.replicate u SimboloE.tick ++ q) [] (List.replicate u SimboloE.tick ++ q2) tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_refillQ2` (proof elided · prova elidida)

> ★★ **O BLOCO DO REFILL DE Q (VOLTA)**: `auxQ2` restaura `posQ`, preservando a cauda `pq`,
> e a máquina passa ao teste do bit da transformação.

```lean
theorem bloco_refillQ2 (u : ℕ) (v : EstadoE)
    (e sa tr am av pi ap c q pq tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.refillQ2) v e sa tr am av pi ap c q pq (List.replicate u SimboloE.tick) tb pm pv apm mr am2 vr)
      (u + 1)
      = some (aConfigE (some FaseE.testaBitTransforma) { v with achou := none } e sa tr am av pi ap c q
          (List.replicate u SimboloE.tick ++ pq) [] tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_testaBitTransforma` (proof elided · prova elidida)

> ★★ **O BLOCO DO TESTE DO BIT DA TRANSFORMAÇÃO**: a cópia da posição consome a máscara do pivô
> antigo ao trabalho; no fim, o bit da posição é lido em `bitT`.

```lean
theorem bloco_testaBitTransforma (w : List Bool) (b₀ : Bool) (rest' : List SimboloE)
    (v : EstadoE) (e sa tr am av pi ap c pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.testaBitTransforma) v e sa tr am av pi ap c
        (List.replicate w.length SimboloE.tick) pq q2 tb ((w.map simboloDeBit) ++ (simboloDeBit b₀ :: rest')) pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraTesta2)
          { v with achou := some (simboloDeBit b₀), bitT := (simboloDeBit b₀ == SimboloE.b1) } e sa
          ((w.map simboloDeBit).reverse ++ tr) am av pi ap c [] pq q2 tb (simboloDeBit b₀ :: rest') pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraTesta2_aceso` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DO TESTE 2, COM O BIT ACESO**: o trabalho restaura a máscara do
> pivô antigo e a máquina entra no xor da transformação.

```lean
theorem bloco_restauraTesta2_aceso (w : List Bool) (v : EstadoE) (h : v.bitT = true)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.xorTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb ((w.map simboloDeBit).reverse ++ pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraTesta2_apagado` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DO TESTE 2, COM O BIT APAGADO**: sem xor, a máscara restaurada
> segue diretamente à remontagem da transformação.

```lean
theorem bloco_restauraTesta2_apagado (w : List Bool) (v : EstadoE) (h : v.bitT = false)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb ((w.map simboloDeBit).reverse ++ pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_xorTransforma` (proof elided · prova elidida)

> ★★ **O BLOCO DO XOR DA TRANSFORMAÇÃO**: o pivô antigo e a máscara reduzida são xorados ao
> trabalho, sem consumir a cópia em `maskRed`.

```lean
theorem bloco_xorTransforma (w p : List Bool) (hlen : p.length = w.length)
    (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.xorTransforma) v e sa tr (w.map simboloDeBit) av pi ap c q pq q2 tb
        (p.map simboloDeBit) pv [] mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraXor2)
          { v with achou := none, bitT := bitDoUltimoPivo v.bitT w } e sa
          (((xorBits p w).map simboloDeBit).reverse ++ tr) [] av pi ap c q pq q2 tb [] pv [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraXor2` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DO XOR 2**: o xor volta a `pivM`; o valor do pivô antigo
> xora o valor reduzido, e a máquina passa à recarga da máscara.

```lean
theorem bloco_restauraXor2 (w : List Bool) (x y : Bool)
    (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraXor2) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm
        (simboloDeValor y :: pv) apm mr am2 (simboloDeValor x :: vr))
      (w.length + 1)
      = some (aConfigE (some FaseE.refillAuxM)
          ⟨v.fase, some (simboloDeValor y),
            ((some (simboloDeValor x)) == some SimboloE.v1), v.xored⟩ e sa [] am av pi ap c q pq q2 tb
          ((w.map simboloDeBit).reverse ++ pm) (simboloDeValor (y != x) :: pv) apm mr am2
          (simboloDeValor x :: vr)) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_refillAuxM` (proof elided · prova elidida)

> ★★ **O BLOCO DA RECARGA DA MÁSCARA (IDA)**: `maskRed` restaura `auxMask` com a cópia em
> `auxM2`; esgotada a lista, começa a viagem de volta.

```lean
theorem bloco_refillAuxM (w : List Bool)
    (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.refillAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm
        (w.map simboloDeBit) am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.refillAuxM2) { v with achou := none } e sa tr
          ((w.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm []
          ((w.map simboloDeBit).reverse ++ am2) vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_refillAuxM2` (proof elided · prova elidida)

> ★★ **O BLOCO DA RECARGA DA MÁSCARA (VOLTA)**: `auxM2` restaura `maskRed` na ordem original
> e a máquina segue à remontagem da transformação.

```lean
theorem bloco_refillAuxM2 (w : List Bool)
    (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.refillAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr
        (w.map simboloDeBit) vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaTransforma) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm
          ((w.map simboloDeBit).reverse ++ mr) [] vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_pulaTransformaMask_ticks` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DOS TICKS RESTANTES DA REMONTAGEM: toda a posição sobe aos pivôs antes da
> máscara, ficando na fase.

```lean
theorem laco_pulaTransformaMask_ticks (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) { v with achou := a₀ } e sa tr am av pi ap c q pq q2
        (List.replicate u SimboloE.tick) pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.pulaTransformaMask)
          { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ } e sa tr am av
          (List.replicate u SimboloE.tick ++ pi) ap c q pq q2 [] pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_pulaTransformaMask` (proof elided · prova elidida)

> ★★ **O BLOCO DA MÁSCARA DA REMONTAGEM**: esgotados os ticks, a máscara do pivô antigo desce
> ao trabalho e a máquina passa ao valor.

```lean
theorem bloco_pulaTransformaMask (w : List Bool) (v : EstadoE)
    (e sa tr am av pi ap c q pq q2 pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) v e sa tr am av pi ap c q pq q2 []
        (w.map simboloDeBit) pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaTransformaValor) { v with achou := none } e sa
          ((w.map simboloDeBit).reverse ++ tr) am av pi ap c q pq q2 [] [] pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_pulaTransformaValor_trab` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DO VALOR DA REMONTAGEM (O TRABALHO): a máscara sobe aos pivôs na ordem inversa,
> ficando na fase de valor.

```lean
theorem laco_pulaTransformaValor_trab (w : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) { v with achou := a₀ } e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.pulaTransformaValor)
          { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa [] am av
          ((w.map simboloDeBit).reverse ++ pi) ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_pulaTransformaValor` (proof elided · prova elidida)

> ★★ **O BLOCO DO VALOR DA REMONTAGEM**: depois da máscara, o valor sobe aos pivôs e a máquina
> fecha o pivô antigo na fase `proximoTransforma`.

```lean
theorem bloco_pulaTransformaValor (w : List Bool) (y : Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) { v with achou := a₀ } e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm
        [simboloDeValor y] apm mr am2 vr)
      (w.length + 2)
      = some (aConfigE (some FaseE.proximoTransforma) { v with achou := none } e sa [] am av
          (simboloDeValor y :: ((w.map simboloDeBit).reverse ++ pi)) ap c q pq q2 tb pm [] apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_pulaTransforma` (proof elided · prova elidida)

> ★★★ **O BLOCO INTEIRO DA REMONTAGEM DA TRANSFORMAÇÃO**: separador, TODA a posição, máscara e
> valor. A forma final é o layout direto do pivô antigo, e a fase final é `proximoTransforma`.

```lean
theorem bloco_pulaTransforma (w : List Bool) (u : ℕ) (y : Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaTransforma) { v with achou := a₀ } e sa [] am av pi ap c q pq q2
        (List.replicate u SimboloE.tick) (w.map simboloDeBit) [simboloDeValor y] apm mr am2 vr)
      (1 + ((u - 1) + ((w.length + 1) + (w.length + 2))))
      = some (aConfigE (some FaseE.proximoTransforma) { v with achou := none } e sa [] am av
          (simboloDeValor y :: ((w.map simboloDeBit) ++
            (List.replicate u SimboloE.tick ++ (SimboloE.sep :: pi)))) ap c q pq q2 [] [] [] apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_leTransforma_ticks` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA LEITURA DA TRANSFORMAÇÃO (OS TICKS): a posição do pivô antigo sobe ao
> `ticksBuf`, ficando na fase.

```lean
theorem laco_leTransforma_ticks (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa tr am av pi
        (List.replicate u SimboloE.tick ++ rest) c q pq q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.leTransforma)
          { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ } e sa tr am av pi rest c q pq q2
          (List.replicate u SimboloE.tick ++ tb) pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_leTransforma_bits` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA LEITURA DA TRANSFORMAÇÃO (OS BITS): a máscara do pivô antigo desce a `pivM`,
> na ordem inversa à da fita, ficando na fase.

```lean
theorem laco_leTransforma_bits (w : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa tr am av pi
        ((w.map simboloDeBit) ++ rest) c q pq q2 tb pm pv apm mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.leTransforma)
          { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa tr am av pi rest c q pq q2 tb
          ((w.map simboloDeBit).reverse ++ pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_leTransforma` (proof elided · prova elidida)

> ★★★ **O BLOCO DA LEITURA DA TRANSFORMAÇÃO**: um pivô inteiro no layout invertido — separador,
> posição, máscara invertida e valor — fecha em `refillQ` com a máscara na ordem original.

```lean
theorem bloco_leTransforma (w : List Bool) (u : ℕ) (y : Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa tr am av pi
        (SimboloE.sep :: (List.replicate u SimboloE.tick ++
          (((w.map simboloDeBit).reverse) ++ (simboloDeValor y :: rest)))) c q pq q2 tb pm pv apm mr am2 vr)
      (1 + (u + (w.length + 1)))
      = some (aConfigE (some FaseE.refillQ) { v with achou := some (simboloDeValor y) } e sa tr am av pi rest c q pq q2
          (List.replicate u SimboloE.tick ++ tb) ((w.map simboloDeBit) ++ pm)
          (simboloDeValor y :: pv) apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_finaliza` (proof elided · prova elidida)

> ★★ **O BLOCO DA FINALIZAÇÃO**: os pivôs descem ao trabalho, na ordem inversa, e a máquina
> passa à transferência da saída.

```lean
theorem bloco_finaliza (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.finaliza) { v with achou := a₀ } e sa tr am av l ap c q pq q2 tb pm pv apm mr am2 vr)
      (l.length + 1)
      = some (aConfigE (some FaseE.transfereSaida) { v with achou := none } e sa
          (l.reverse ++ tr) am av [] ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_transfereSaida` (proof elided · prova elidida)

> ★★ **O BLOCO DA TRANSFERÊNCIA DA SAÍDA**: o trabalho sobe à saída na ordem inversa e o `halt`
> apaga o rótulo — a máquina para depois de `|l| + 1` passos.

```lean
theorem bloco_transfereSaida (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.transfereSaida) { v with achou := a₀ } e sa l am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (l.length + 1)
      = some (aConfigE none { v with achou := none } e (l.reverse ++ sa) [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_testaBitTransforma_pos` (proof elided · prova elidida)

> ★★ **O TESTE DO BIT DA TRANSFORMAÇÃO NA POSIÇÃO**: a varredura lê exatamente `ac i`, deixando
> os bits anteriores no trabalho e o bit da posição na cabeça da máscara restante.

```lean
theorem bloco_testaBitTransforma_pos {n : ℕ} (ac : Fin n → Bool) (i : Fin n)
    (v : EstadoE) (e sa tr am av pi ap c pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.testaBitTransforma) v e sa tr am av pi ap c
        (List.replicate i.val SimboloE.tick) pq q2 tb ((List.ofFn ac).map simboloDeBit) pv apm mr am2 vr)
      (i.val + 1)
      = some (aConfigE (some FaseE.restauraTesta2)
          { v with achou := some (simboloDeBit (ac i)), bitT := (simboloDeBit (ac i) == SimboloE.b1) } e sa
          (((List.take i.val (List.ofFn ac)).map simboloDeBit).reverse ++ tr) am av pi ap c [] pq q2 tb
          (simboloDeBit (ac i) :: (((List.ofFn ac).drop (i.val + 1)).map simboloDeBit)) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bitPivo_da_primeira_posicao_acesa` (proof elided · prova elidida)

> ★★ **A PONTE DO PRIMEIRO B1**: se `i` está aceso e todo índice anterior está apagado, então o
> primeiro `b1` da varredura é exatamente o `bitPivo` do solver.

```lean
theorem bitPivo_da_primeira_posicao_acesa {n : ℕ} (a : Fin n → Bool) (i : Fin n)
    (hai : a i = true) (hantes : ∀ j : Fin n, j < i → a j = false) :
    bitPivo a = some i := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bitPivo_de_nenhuma_posicao_acesa` (proof elided · prova elidida)

> ★ **A PONTE DO ESVAZIO**: se nenhuma posição está acesa, a varredura não encontra pivô.

```lean
theorem bitPivo_de_nenhuma_posicao_acesa {n : ℕ} (a : Fin n → Bool)
    (h : ∀ i : Fin n, a i = false) : bitPivo a = none := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_transferePivots_insereFinal` (proof elided · prova elidida)

> ★ O passo `transferePivots` seguido de `insereFinal`: começa a inserção da equação reduzida.

```lean
theorem bloco_transferePivots_insereFinal (v : EstadoE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.transferePivots) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) 2
      = some (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av (SimboloE.sep :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_drenaInsereFinal_posQ` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA INSERÇÃO FINAL (A POSIÇÃO): todos os ticks de `posQ` sobem aos pivôs.

```lean
theorem laco_drenaInsereFinal_posQ (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) { v with achou := a₀ } e sa tr am av pi ap c q
        (List.replicate u SimboloE.tick) q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.drenaInsereFinal)
          { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ } e sa tr am av
          (List.replicate u SimboloE.tick ++ pi) ap c q [] q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_drenaInsereFinal_mask` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA INSERÇÃO FINAL (A MÁSCARA): a máscara reduzida sobe aos pivôs na ordem inversa.

```lean
theorem laco_drenaInsereFinal_mask (w : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av pi ap c q q2 tb pm pv apm am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) { v with achou := a₀ } e sa tr am av pi ap c q [] q2 tb pm pv apm
        (w.map simboloDeBit) am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.drenaInsereFinal)
          { v with achou := achouApos (w.map simboloDeBit) a₀ } e sa tr am av
          ((w.map simboloDeBit).reverse ++ pi) ap c q [] q2 tb pm pv apm [] am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_drenaInsereFinal_auxMask` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA INSERÇÃO FINAL (A LIMPEZA): o restante de `auxMask` é drenado sem alterar os
> pivôs já remontados.

```lean
theorem laco_drenaInsereFinal_auxMask (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q q2 tb pm pv apm am2 : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) { v with achou := a₀ } e sa tr l av pi ap c q [] q2 tb pm pv apm [] am2 [])
      (l.length)
      = some (aConfigE (some FaseE.drenaInsereFinal)
          { v with achou := achouApos l a₀ } e sa tr [] av pi ap c q [] q2 tb pm pv apm [] am2 []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_drenaInsereFinal` (proof elided · prova elidida)

> ★★★ **O BLOCO DA INSERÇÃO FINAL**: posição, máscara reduzida e valor sobem aos pivôs; depois a
> máquina limpa `auxMask` e volta a `leEquacao`.

```lean
theorem bloco_drenaInsereFinal (w : List Bool) (u : ℕ) (y : Bool) (l : List SimboloE)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q q2 tb pm pv apm am2 : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) { v with achou := a₀ } e sa tr l av pi ap c q
        (List.replicate u SimboloE.tick) q2 tb pm pv apm ((w.map simboloDeBit).reverse) am2 [simboloDeValor y])
      (u + (w.length + (1 + (l.length + 1))))
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa tr [] av
          (simboloDeValor y :: ((w.map simboloDeBit) ++
            (List.replicate u SimboloE.tick ++ pi))) ap c q [] q2 tb pm pv apm [] am2 []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_descarta_trab` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DO DESCARTE (O TRABALHO): o trabalho é drenado, ficando na fase.

```lean
theorem laco_descarta_trab (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.descarta) { v with achou := a₀ } e sa l am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (l.length)
      = some (aConfigE (some FaseE.descarta) { v with achou := achouApos l a₀ } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_descarta_conta` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DO DESCARTE (A CONTA): a conta é drenada, ficando na fase.

```lean
theorem laco_descarta_conta (u : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.descarta) { v with achou := a₀ } e sa [] am av pi ap
        (List.replicate u SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr)
      (u)
      = some (aConfigE (some FaseE.descarta) { v with achou := achouApos (List.replicate u SimboloE.tick) a₀ }
          e sa [] am av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_descarta_auxPivots` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DO DESCARTE (OS PIVÔS): os pivôs preservados sobem de `auxPivots` a `pivots`.

```lean
theorem laco_descarta_auxPivots (l : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am pi q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.descarta) { v with achou := a₀ } e sa [] am [] pi l [] q pq q2 tb pm pv apm mr am2 vr)
      (l.length)
      = some (aConfigE (some FaseE.descarta) { v with achou := achouApos l a₀ } e sa [] am []
          (l.reverse ++ pi) [] [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_descarta` (proof elided · prova elidida)

> ★★★ **O BLOCO DO DESCARTE**: a equação redundante é apagada; os pivôs anteriores são preservados
> e a máquina volta a `leEquacao`.

```lean
theorem bloco_descarta (tr : List SimboloE) (u : ℕ) (x : Bool) (l : List SimboloE)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am pi q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.descarta) { v with achou := a₀ } e sa tr am [simboloDeValor x] pi l
        (List.replicate u SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr)
      (tr.length + (u + (1 + (l.length + 1))))
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa [] am []
          (l.reverse ++ pi) [] [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoTransformaPivoApagado`

> [DEF] O custo exato de transformar um pivô antigo cujo bit na nova posição está apagado.

```lean
def custoTransformaPivoApagado (n i ip : ℕ) : ℕ :=
  (1 + (ip + (n + 1))) +
    ((i + 1) + ((i + 1) + ((i + 1) + ((i + 1) +
      ((1 + ((ip - 1) + ((n + 1) + (n + 2)))) + 1)))))
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoTransformaPivoAceso`

> [DEF] O custo exato de transformar um pivô antigo cujo bit na nova posição está aceso.

```lean
def custoTransformaPivoAceso (n i ip : ℕ) : ℕ :=
  (1 + (ip + (n + 1))) +
    ((i + 1) + ((i + 1) + ((i + 1) + ((i + 1) +
      ((n + 1) + ((n + 1) + ((n + 1) + ((n + 1) +
        ((1 + ((ip - 1) + ((n + 1) + (n + 2)))) + 1)))))))))
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_apagado` (proof elided · prova elidida)

> ★★★ **UM PIVÔ ANTIGO INTEIRO, BIT APAGADO**: a leitura da transformação, a cópia e
> restauração da posição, o teste do bit do pivô antigo e a remontagem fecham novamente em
> `leTransforma`. O pivô, a equação reduzida e as três testemunhas `posQ`/`maskRed`/`valRed`
> permanecem byte a byte na codificação da máquina.

```lean
theorem bloco_transforma_pivo_apagado {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = false)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoApagado n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_aceso` (proof elided · prova elidida)

> ★★★ **UM PIVÔ ANTIGO INTEIRO, BIT ACESO**: a mesma órbita operacional, agora com o xor
> da máscara e a soma do valor em `ZMod 2`. A remontagem preserva a posição do pivô antigo, todos
> os ticks, a cauda e as três testemunhas da equação nova.

```lean
theorem bloco_transforma_pivo_aceso {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = true)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoAceso n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        (simboloDeValor ((vp + vc : ZMod 2) = 1) ::
          (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
            (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.transformaPivo`

> [DEF] A transformação exata de um pivô antigo pela nova equação, quando o bit novo está aceso.

```lean
def transformaPivo {n : ℕ} (ac : Fin n → Bool) (i : Fin n) (vc : ZMod 2)
    (t : (Fin n → Bool) × ZMod 2 × Fin n) :
    (Fin n → Bool) × ZMod 2 × Fin n :=
  if t.1 i then (xorPonto ac t.1, t.2.1 + vc, t.2.2) else t
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoCicloTransforma`

> [DEF] O custo exato de transformar toda a lista de pivôs antigos.

```lean
def custoCicloTransforma {n : ℕ} (ac : Fin n → Bool) (i : Fin n) (vc : ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  match R with
  | [] => 0
  | (mp, vp, ip) :: R' =>
    (if mp i then custoTransformaPivoAceso n i.val ip.val
      else custoTransformaPivoApagado n i.val ip.val) + custoCicloTransforma ac i vc R'
```

**def** `TGLExt.ACorrecaoDaEscalonadora.estadoDoCicloTransforma`

> [DEF] O estado exato depois de transformar toda a lista de pivôs antigos.

```lean
def estadoDoCicloTransforma {n : ℕ} (v : EstadoE) (ac : Fin n → Bool) (vc : ZMod 2)
    (i : Fin n) (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : EstadoE :=
  match R with
  | [] => { v with achou := none }
  | (mp, vp, ip) :: R' =>
    estadoDoCicloTransforma
      (if mp i then
        ⟨v.fase, none, (some (simboloDeValor (vc = 1))) == some SimboloE.v1, v.xored⟩
      else
        ⟨v.fase, none, simboloDeBit (mp i) == SimboloE.b1, v.xored⟩)
      ac vc i R'
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao` (proof elided · prova elidida)

> ★★★ O ciclo inteiro da transformação dos pivôs antigos: cada entrada invertida sai na
> codificação direta, transformada exatamente quando seu bit na posição do pivô novo está aceso.

```lean
theorem ciclo_da_transformacao {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa pi₀ : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] pi₀
        (R.flatMap encodePivoInv)
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoCicloTransforma ac i vc R + 1)
      = some (aConfigE (some FaseE.transferePivots)
        (estadoDoCicloTransforma v ac vc i R) e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)]
        ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo ++ pi₀)
        [] [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_apagado_av` (proof elided · prova elidida)

```lean
theorem bloco_transforma_pivo_apagado_av {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = false)
    (v : EstadoE) (a₀ : Option SimboloE) (av : List SimboloE)
    (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) av pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoApagado n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, (simboloDeBit (mp i) == SimboloE.b1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor (vp = 1) :: (((List.ofFn mp).map simboloDeBit) ++
          (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_transforma_pivo_aceso_av` (proof elided · prova elidida)

```lean
theorem bloco_transforma_pivo_aceso_av {n : ℕ}
    (mp : Fin n → Bool) (vp : ZMod 2) (ip : Fin n)
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n) (hbit : mp i = true)
    (v : EstadoE) (a₀ : Option SimboloE) (av : List SimboloE)
    (e sa pi rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) av pi
        (SimboloE.sep :: (List.replicate ip.val SimboloE.tick ++
          (((List.ofFn mp).map simboloDeBit).reverse ++ (simboloDeValor (vp = 1) :: rest))))
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoTransformaPivoAceso n i.val ip.val)
      = some (aConfigE (some FaseE.leTransforma)
          ⟨v.fase, none, ((some (simboloDeValor (vc = 1))) == some SimboloE.v1), v.xored⟩ e sa []
        ((List.ofFn ac).map simboloDeBit) av
        (simboloDeValor ((vp + vc : ZMod 2) = 1) ::
          (((List.ofFn (xorPonto ac mp)).map simboloDeBit) ++
            (List.replicate ip.val SimboloE.tick ++ (SimboloE.sep :: pi)))) rest
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.ciclo_da_transformacao_av` (proof elided · prova elidida)

```lean
theorem ciclo_da_transformacao_av {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (v : EstadoE) (a₀ : Option SimboloE) (av : List SimboloE)
    (e sa pi₀ : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leTransforma) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) av pi₀
        (R.flatMap encodePivoInv)
        [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)])
      (custoCicloTransforma ac i vc R + 1)
      = some (aConfigE (some FaseE.transferePivots)
        (estadoDoCicloTransforma v ac vc i R) e sa []
        ((List.ofFn ac).map simboloDeBit) av
        ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo ++ pi₀)
        [] [] [] (List.replicate i.val SimboloE.tick) [] [] [] [] []
        ((List.ofFn ac).map simboloDeBit).reverse [] [simboloDeValor (vc = 1)]) := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoRamoDecideSome`

```lean
def custoRamoDecideSome {n : ℕ} (ac : Fin n → Bool) (i : Fin n) (vc : ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  i.val + 1 + (i.val + 1) + 1 + (n + (i.val + 1)) + (n + 1) + (n + 1)
    + (custoCicloTransforma ac i vc R + 1) + 2 + (i.val + (n + (1 + (n + 1))))
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoRamoDecideNone`

```lean
def custoRamoDecideNone {n : ℕ} (ac : Fin n → Bool)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  3 * n + (R.flatMap encodePivoInv).length + 3
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_decidePivo_b0_ate_vazio` (proof elided · prova elidida)

> A variante terminal do laço de decisão: consome somente `b0`, até a máscara vazia.

```lean
theorem laco_decidePivo_b0_ate_vazio (u : ℕ)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa tr
        (List.replicate u SimboloE.b0) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      u
      = some (aConfigE (some FaseE.decidePivo)
          { v with achou := achouApos (List.replicate u SimboloE.b0) a₀ } e sa
          (List.replicate u SimboloE.b0 ++ tr) [] av pi ap
          (List.replicate u SimboloE.tick ++ c) q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.estadoDoCicloTransforma_achou_none` (proof elided · prova elidida)

```lean
theorem estadoDoCicloTransforma_achou_none {n : ℕ}
    (v : EstadoE) (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    (estadoDoCicloTransforma v ac vc i R).achou = none := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.estadoE_update_achou_none_eq_self` (proof elided · prova elidida)

```lean
theorem estadoE_update_achou_none_eq_self (v : EstadoE) (h : v.achou = none) :
    { v with achou := none } = v := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.ramo_decidePivo_some` (proof elided · prova elidida)

```lean
theorem ramo_decidePivo_some {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2) (i : Fin n)
    (hp : bitPivo ac = some i)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv)
        [] [] [] [] [] [] [] [] [] [] [])
      (custoRamoDecideSome ac i vc R)
      = some (aConfigE (some FaseE.leEquacao) (estadoDoCicloTransforma v ac vc i R) e sa [] [] []
        (encodePivo (ac, vc, i) ++
          ((R.map (transformaPivo ac i vc)).reverse.flatMap encodePivo))
        [] [] [] [] [] [] [] [] [] [] [] []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.ramo_decidePivo_none` (proof elided · prova elidida)

```lean
theorem ramo_decidePivo_none {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (ac : Fin n → Bool) (vc : ZMod 2)
    (hp : bitPivo ac = none)
    (v : EstadoE) (a₀ : Option SimboloE) (e sa : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.decidePivo) { v with achou := a₀ } e sa []
        ((List.ofFn ac).map simboloDeBit) [simboloDeValor (vc = 1)] []
        (R.flatMap encodePivoInv)
        [] [] [] [] [] [] [] [] [] [] [])
      (custoRamoDecideNone ac R)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa [] [] []
        ((R.flatMap encodePivoInv).reverse)
        [] [] [] [] [] [] [] [] [] [] [] []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.encodePivoInv_eq_reverse` (proof elided · prova elidida)

```lean
theorem encodePivoInv_eq_reverse {n : ℕ}
    (t : (Fin n → Bool) × ZMod 2 × Fin n) :
    encodePivoInv t = (encodePivo t).reverse := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.reverse_flatMap_encodePivoInv` (proof elided · prova elidida)

```lean
theorem reverse_flatMap_encodePivoInv {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    (R.reverse.flatMap encodePivoInv).reverse = R.flatMap encodePivo := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.map_reverse_reverse_anotado` (proof elided · prova elidida)

```lean
theorem map_reverse_reverse_anotado {α β : Type} (R : List α) (f : α → β) :
    (R.reverse.map f).reverse = R.map f := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.decodificaPivots_flatMap_encodePivo` (proof elided · prova elidida)

```lean
theorem decodificaPivots_flatMap_encodePivo {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    decodificaPivots (R.flatMap encodePivo) = R.map (fun t => (t.1, t.2.1)) := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.semAnotacoes`

```lean
def semAnotacoes {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : Espectro2 n :=
  R.map (fun t => (t.1, t.2.1))
```

**def** `TGLExt.ACorrecaoDaEscalonadora.inserirAnotado`

```lean
def inserirAnotado {n : ℕ} (e : (Fin n → Bool) × ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    List ((Fin n → Bool) × ZMod 2 × Fin n) :=
  let r := reduzirNova e.1 e.2 (semAnotacoes R)
  match bitPivo r.1 with
  | none => R
  | some i => (r.1, r.2, i) :: R.map (transformaPivo r.1 i r.2)
```

**def** `TGLExt.ACorrecaoDaEscalonadora.BemFormados`

```lean
def BemFormados {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : Prop :=
  TGLExt.OSolverGF2_Parte3.formaIsolada (semAnotacoes R) ∧
    ∀ t ∈ R, bitPivo t.1 = some t.2.2
```

**def** `TGLExt.ACorrecaoDaEscalonadora.processaAnotado`

```lean
def processaAnotado {n : ℕ} (S : Espectro2 n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    List ((Fin n → Bool) × ZMod 2 × Fin n) :=
  S.foldl (fun r e => inserirAnotado e r) R
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.semAnotacoes_inserirAnotado` (proof elided · prova elidida)

```lean
theorem semAnotacoes_inserirAnotado {n : ℕ}
    (e : (Fin n → Bool) × ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    semAnotacoes (inserirAnotado e R) = inserirEscalonado e (semAnotacoes R) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.BemFormados_preserva` (proof elided · prova elidida)

```lean
theorem BemFormados_preserva {n : ℕ}
    (e : (Fin n → Bool) × ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hR : BemFormados R) :
    BemFormados (inserirAnotado e R) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.BemFormados_nil` (proof elided · prova elidida)

```lean
theorem BemFormados_nil {n : ℕ} :
    BemFormados ([] : List ((Fin n → Bool) × ZMod 2 × Fin n)) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.semAnotacoes_processaAnotado` (proof elided · prova elidida)

```lean
theorem semAnotacoes_processaAnotado {n : ℕ}
    (S : Espectro2 n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    semAnotacoes (processaAnotado S R) =
      S.foldl (fun ps e => inserirEscalonado e ps) (semAnotacoes R) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.BemFormados_processaAnotado` (proof elided · prova elidida)

```lean
theorem BemFormados_processaAnotado {n : ℕ}
    (S : Espectro2 n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hR : BemFormados R) :
    BemFormados (processaAnotado S R) := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoUmaEquacao`

```lean
def custoUmaEquacao {n : ℕ} (ac : Fin n → Bool) (vc : ZMod 2)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) : ℕ :=
  let r := reduzirNova ac vc (semAnotacoes R)
  (n + 2) + (n + 2) + (custoCiclo ac vc R + 1) +
    (match bitPivo r.1 with
    | none => custoRamoDecideNone r.1 R.reverse
    | some i => custoRamoDecideSome r.1 i r.2 R.reverse)
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoEscalonadoraDesde`

```lean
def custoEscalonadoraDesde {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) (S : Espectro2 n) : ℕ :=
  match S with
  | [] =>
    1 + ((R.flatMap encodePivo).length + 1) + ((R.flatMap encodePivo).length + 1)
  | (ac, vc) :: S' =>
    custoUmaEquacao ac vc R +
      custoEscalonadoraDesde (inserirAnotado (ac, vc) R) S'
```

**def** `TGLExt.ACorrecaoDaEscalonadora.custoEscalonadora`

```lean
def custoEscalonadora {n : ℕ} (S : Espectro2 n) : ℕ :=
  custoEscalonadoraDesde [] S
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.estadoDoCiclo_achou_none` (proof elided · prova elidida)

```lean
theorem estadoDoCiclo_achou_none {n : ℕ} (v : EstadoE) (ac : Fin n → Bool)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n)) :
    (estadoDoCiclo v ac R).achou = none := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.equacao_da_escalonadora` (proof elided · prova elidida)

```lean
theorem equacao_da_escalonadora {n : ℕ}
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hR : BemFormados R)
    (ac : Fin n → Bool) (vc : ZMod 2)
    (v : EstadoE) (a₀ : Option SimboloE) (rest sa : List SimboloE) :
    ∃ vf : EstadoE, vf.achou = none ∧
      correrE aEscalonadora
        (aConfigE (some FaseE.leEquacao) { v with achou := a₀ }
          (codificaEquacao (ac, vc) ++ rest) sa [] [] []
          (R.flatMap encodePivo)
          [] [] [] [] [] [] [] [] [] [] [] [])
        (custoUmaEquacao ac vc R)
      = some (aConfigE (some FaseE.leEquacao) vf rest sa [] [] []
        ((inserirAnotado (ac, vc) R).flatMap encodePivo)
        [] [] [] [] [] [] [] [] [] [] [] []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.inducao_da_escalonadora` (proof elided · prova elidida)

```lean
theorem inducao_da_escalonadora {n : ℕ}
    (S : Espectro2 n)
    (R : List ((Fin n → Bool) × ZMod 2 × Fin n))
    (hR : BemFormados R)
    (v : EstadoE) (a₀ : Option SimboloE) (rest sa : List SimboloE) :
    ∃ vf : EstadoE, vf.achou = none ∧
      correrE aEscalonadora
        (aConfigE (some FaseE.leEquacao) { v with achou := a₀ }
          ((S.flatMap codificaEquacao) ++ (SimboloE.fim :: rest)) sa [] [] []
          (R.flatMap encodePivo)
          [] [] [] [] [] [] [] [] [] [] [] [])
        (custoEscalonadoraDesde R S)
      = some (aConfigE none vf rest
        ((processaAnotado S R).flatMap encodePivo ++ sa)
        [] [] [] [] [] [] [] [] [] [] [] [] [] [] [] []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.correcao_da_escalonadora` (proof elided · prova elidida)

```lean
theorem correcao_da_escalonadora {n : ℕ} (S : Espectro2 n) :
    (oEscalonadaMaquina (codificaEspectro S) (custoEscalonadora S)).map decodificaPivots =
      some (oEscalonado S) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.custo_escalonadora_polinomial` (proof elided · prova elidida)

```lean
theorem custo_escalonadora_polinomial :
    ∃ p : Polynomial ℕ, ∀ {n : ℕ} (S : Espectro2 n),
      custoEscalonadora S ≤ p.eval (codificaEspectro S).length := …
```


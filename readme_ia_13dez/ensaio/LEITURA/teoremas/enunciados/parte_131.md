<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# The statements of the kernel · os enunciados do kernel — part 131 of 138 · parte 131 de 138

Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o enunciado; a prova elidida.

- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_130.md · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/teoremas/enunciados/parte_132.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md

---

### `TGLExt.ACorrecaoDaEscalonadora` · v416 · 227 declarations · [raw](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/ACorrecaoDaEscalonadora.lean)

> # A correção da escalonadora
>
> Para toda entrada, a máquina do escalonado, com o combustível `custoEscalonadora`, devolve o escalonado (`correcao_da_escalonadora`); e existe um polinômio que cobre esse custo no comprimento da fita de entrada (`custo_escalonadora_polinomial`). É a eliminação sobre GF(2) na máquina padrão; não decide a fórmula plana arbitrária.

**def** `TGLExt.ACorrecaoDaEscalonadora.stkDeE`

> [DEF] As pilhas da escalonadora por nome: a `stkDeE` das 18 pilhas.

```lean
def stkDeE (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    PVE → List SimboloE
  | PVE.entrada => e
  | PVE.saida => sa
  | PVE.trabalho => tr
  | PVE.auxMask => am
  | PVE.auxVal => av
  | PVE.pivots => pi
  | PVE.auxPivots => ap
  | PVE.conta => c
  | PVE.auxQ => q
  | PVE.posQ => pq
  | PVE.auxQ2 => q2
  | PVE.ticksBuf => tb
  | PVE.pivM => pm
  | PVE.pivV => pv
  | PVE.auxPivM => apm
  | PVE.maskRed => mr
  | PVE.auxM2 => am2
  | PVE.valRed => vr
```

**def** `TGLExt.ACorrecaoDaEscalonadora.aConfigE`

> [DEF] A configuração da escalonadora por nome: a fase, o estado interno, as pilhas.

```lean
def aConfigE (l : Option FaseE) (v : EstadoE)
    (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    aEscalonadora.Cfg :=
  ⟨l, v, stkDeE e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr⟩
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_leEquacao_b0` (proof elided · prova elidida)

> O passo abre a máquina: o simp-set da casa.

```lean
theorem passo_leEquacao_b0 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.leEquacao) v (SimboloE.b0 :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := some SimboloE.b0 } e sa (SimboloE.b0 :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_leEquacao_fim` (proof elided · prova elidida)

> ★ O PASSO DO FIM: com o terminador na entrada, a leEquacao finaliza.

```lean
theorem passo_leEquacao_fim (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.leEquacao) v (SimboloE.fim :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.finaliza) { v with achou := some SimboloE.fim } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_leEquacao_sep` (proof elided · prova elidida)

> ★ O PASSO DO SEPARADOR: com o separador na entrada, a leEquacao fecha a equação e restaura o
> trabalho.

```lean
theorem passo_leEquacao_sep (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.leEquacao) v (SimboloE.sep :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := some SimboloE.sep } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraTrab_valor` (proof elided · prova elidida)

> ★ O PASSO DO VALOR NA RESTAURAÇÃO: o símbolo do valor no trabalho desce ao auxVal.

```lean
theorem passo_restauraTrab_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraTrab) v e sa (simboloDeValor b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := some (simboloDeValor b) } e sa tr am (simboloDeValor b :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraTrab_bit` (proof elided · prova elidida)

> ★ O PASSO DO BIT NA RESTAURAÇÃO: o bit da máscara no trabalho desce ao auxMask.

```lean
theorem passo_restauraTrab_bit (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraTrab) v e sa (simboloDeBit b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := some (simboloDeBit b) } e sa tr (simboloDeBit b :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraTrab_vazio` (proof elided · prova elidida)

> ★ O PASSO DO ESVAZIO NA RESTAURAÇÃO: o trabalho vazio passa à leitura do pivô.

```lean
theorem passo_restauraTrab_vazio (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraTrab) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_lePivo_valor` (proof elided · prova elidida)

> ★ O PASSO DO VALOR DO PIVÔ: a leitura do pivô começa pelo valor.

```lean
theorem passo_lePivo_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av (simboloDeValor b :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) { v with achou := some (simboloDeValor b) } e sa tr am av pi ap c q pq q2 tb pm (simboloDeValor b :: pv) apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_lePivo_bit` (proof elided · prova elidida)

> ★ O PASSO DO BIT DO PIVÔ: os bits da máscara do pivô descem ao pivM.

```lean
theorem passo_lePivo_bit (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av (simboloDeBit b :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) { v with achou := some (simboloDeBit b) } e sa tr am av pi ap c q pq q2 tb (simboloDeBit b :: pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_lePivo_tick` (proof elided · prova elidida)

> ★ O PASSO DO TICK DO PIVÔ: a posição anotada desce à conta (e à cópia).

```lean
theorem passo_lePivo_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av (SimboloE.tick :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) { v with achou := some SimboloE.tick } e sa tr am av pi ap (SimboloE.tick :: c) q pq q2 (SimboloE.tick :: tb) pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_lePivo_sep` (proof elided · prova elidida)

> ★ O PASSO DO SEPARADOR DO PIVÔ: fechado o pivô, à restauração da máscara.

```lean
theorem passo_lePivo_sep (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av (SimboloE.sep :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraPivM) { v with achou := some SimboloE.sep } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_lePivo_vazio` (proof elided · prova elidida)

> ★ O PASSO DO ESVAZIO DO PIVÔ: a pilha dos pivôs vazia passa à decisão.

```lean
theorem passo_lePivo_vazio (v : EstadoE) (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.lePivo) v e sa tr am av [] ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.decidePivo) { v with achou := none } e sa tr am av [] ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraPivM` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DO PIVM: a máscara lida volta à ordem original no auxPivM.

```lean
theorem passo_restauraPivM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraPivM) v e sa tr am av pi ap c q pq q2 tb (simboloDeBit b :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraPivM) { v with achou := some (simboloDeBit b) } e sa tr am av pi ap c q pq q2 tb pm pv (simboloDeBit b :: apm) mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraPivM_vazio` (proof elided · prova elidida)

> ★ O PASSO DO ESVAZIO DA RESTAURAÇÃO DO PIVM: à decisão do bit.

```lean
theorem passo_restauraPivM_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.restauraPivM) v e sa tr am av pi ap c q pq q2 tb [] pv apm mr am2 vr)
      = some (aConfigE (some FaseE.testaBit) { v with achou := none } e sa tr am av pi ap c q pq q2 tb [] pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_testaBit_tick` (proof elided · prova elidida)

> ★ O PASSO DO TICK NO TESTE DO BIT: a posição decrementa e o bit da máscara vai ao gravador.

```lean
theorem passo_testaBit_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.testaBit) v e sa tr (simboloDeBit b :: am) av pi ap (SimboloE.tick :: c) q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.testaBit) { v with achou := some (simboloDeBit b) } e sa (simboloDeBit b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_testaBit_fim` (proof elided · prova elidida)

> ★ O PASSO DO FIM DO TESTE DO BIT: esgotada a posição, o bit na cabeça da máscara é lido.

```lean
theorem passo_testaBit_fim (v : EstadoE) (e sa tr am av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) (am : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.testaBit) v e sa tr (simboloDeBit b :: am) av pi ap [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTesta)
          { v with achou := some (simboloDeBit b), bitT := ((simboloDeBit b == SimboloE.b1)) } e sa tr (simboloDeBit b :: am) av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraTesta` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DO TESTE: o gravador volta à máscara.

```lean
theorem passo_restauraTesta (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa (simboloDeBit b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTesta) { v with achou := some (simboloDeBit b) } e sa tr (simboloDeBit b :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraTesta_fim_aceso` (proof elided · prova elidida)

> ★ O PASSO DO FIM DA RESTAURAÇÃO DO TESTE, COM O BIT ACESO: ao xor.

```lean
theorem passo_restauraTesta_fim_aceso (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (h : v.bitT = true) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.xorMascara) { v with xored := true, achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_xorMascara_par` (proof elided · prova elidida)

> ★ O PASSO DO XOR DA MÁSCARA: o par alinhado vai ao gravador, e a cópia do pivô.

```lean
theorem passo_xorMascara_par (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b b' : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.xorMascara) v e sa tr (simboloDeBit b :: am) av pi ap c q pq q2 tb pm pv (simboloDeBit b' :: apm) mr am2 vr)
      = some (aConfigE (some FaseE.xorMascara)
          { v with achou := some (simboloDeBit b), bitT := (simboloDeBit b' == SimboloE.b1) } e sa
          (simboloDeBit (b != b') :: tr) am av pi ap c q pq q2 tb (simboloDeBit b' :: pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_xorMascara_fim` (proof elided · prova elidida)

> ★ O PASSO DO FIM DO XOR DA MÁSCARA: à restauração dos valores.

```lean
theorem passo_xorMascara_fim (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.xorMascara) v e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraXor) { v with achou := none } e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraXor` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DO XOR: o gravador volta à máscara.

```lean
theorem passo_restauraXor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraXor) v e sa (simboloDeBit b :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraXor) { v with achou := some (simboloDeBit b) } e sa tr (simboloDeBit b :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraXor_valor` (proof elided · prova elidida)

> ★ O PASSO DO VALOR NO XOR: o valor da equação xora o valor do pivô.

```lean
theorem passo_restauraXor_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraXor) v e sa [] am (simboloDeValor b :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo)
          ⟨v.fase, some (simboloDeValor b),
            (pv.head? == some SimboloE.v1), v.xored⟩ e sa [] am
          (simboloDeValor (((some (simboloDeValor b)) == some SimboloE.v1) !=
              (pv.head? == some SimboloE.v1)) :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaPivo_pivV` (proof elided · prova elidida)

> ★ O PASSO DO PULO DO PIVÔ (O VALOR): o valor do pivô desce à remontagem no auxPivots.

```lean
theorem passo_pulaPivo_pivV (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 tb pm (s :: pv) apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some s } e sa tr am av pi (s :: ap) c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaPivo_xor_pivM` (proof elided · prova elidida)

> ★ O PASSO DO PULO COM XOR (A MÁSCARA): com o xor feito, a cópia em pivM restaura no auxPivM.

```lean
theorem passo_pulaPivo_xor_pivM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm apm mr am2 vr : List SimboloE)
    (h : v.xored = true) (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 tb (s :: pm) [] apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm [] (s :: apm) mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaPivo_xor_auxPivM` (proof elided · prova elidida)

> ★ O PASSO DO PULO COM XOR (A RESTAURADA): a máscara restaurada desce à remontagem.

```lean
theorem passo_pulaPivo_xor_auxPivM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb apm mr am2 vr : List SimboloE)
    (h : v.xored = true) (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 tb [] [] (s :: apm) mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some s } e sa tr am av pi (s :: ap) c q pq q2 tb [] [] apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaPivo_xor_tick` (proof elided · prova elidida)

> ★ O PASSO DO PULO COM XOR (O TICK): a posição anotada desce à remontagem.

```lean
theorem passo_pulaPivo_xor_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb mr am2 vr : List SimboloE)
    (h : v.xored = true) (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 (t :: tb) [] [] [] mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some t } e sa tr am av pi (SimboloE.tick :: ap) c q pq q2 tb [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaPivo_xor_fim` (proof elided · prova elidida)

> ★ O PASSO DO PULO COM XOR (O FIM): fechada a entrada remontada, o separador e ao próximo pivô.

```lean
theorem passo_pulaPivo_xor_fim (v : EstadoE) (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE)
    (h : v.xored = true) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 [] [] [] [] mr am2 vr)
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi (SimboloE.sep :: ap) c q pq q2 [] [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaPivo_semxor_auxPivM` (proof elided · prova elidida)

> ★ O PASSO DO PULO SEM XOR (A MÁSCARA RESTAURADA): sem o xor, a máscara do pivô está no auxPivM
> (restaurada pelo restauraPivM) e vai direto à remontagem — a inversão vem da pilha.

```lean
theorem passo_pulaPivo_semxor_auxPivM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb apm mr am2 vr : List SimboloE)
    (h : v.xored = false) (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 tb [] [] (s :: apm) mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some s } e sa tr am av pi (s :: ap) c q pq q2 tb [] [] apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaPivo_semxor_tick` (proof elided · prova elidida)

> ★ O PASSO DO PULO SEM XOR (O TICK): a posição anotada desce à remontagem.

```lean
theorem passo_pulaPivo_semxor_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb mr am2 vr : List SimboloE)
    (h : v.xored = false) (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 (t :: tb) [] [] [] mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := some t } e sa tr am av pi (SimboloE.tick :: ap) c q pq q2 tb [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaPivo_semxor_fim` (proof elided · prova elidida)

> ★ O PASSO DO PULO SEM XOR (O FIM): o separador e ao próximo pivô.

```lean
theorem passo_pulaPivo_semxor_fim (v : EstadoE) (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE)
    (h : v.xored = false) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaPivo) v e sa tr am av pi ap c q pq q2 [] [] [] [] mr am2 vr)
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi (SimboloE.sep :: ap) c q pq q2 [] [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_proximoPivo` (proof elided · prova elidida)

> ★ O PASSO DO PRÓXIMO PIVÔ: ao ciclo da leitura do pivô.

```lean
theorem passo_proximoPivo (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.proximoPivo) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.lePivo) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_decidePivo_b1` (proof elided · prova elidida)

> ★ O PASSO DA DECISÃO DO PIVÔ (BIT ACESO): o primeiro b1 fixa a posição — à restauração.

```lean
theorem passo_decidePivo_b1 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.decidePivo) v e sa tr (SimboloE.b1 :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraDecide) { v with achou := some SimboloE.b1 } e sa tr (SimboloE.b1 :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_decidePivo_b0` (proof elided · prova elidida)

> ★ O PASSO DA DECISÃO DO PIVÔ (BIT APAGADO): o b0 desce ao trabalho e a posição cresce.

```lean
theorem passo_decidePivo_b0 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.decidePivo) v e sa tr (SimboloE.b0 :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.decidePivo) { v with achou := some SimboloE.b0 } e sa (SimboloE.b0 :: tr) am av pi ap (SimboloE.tick :: c) q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_decidePivo_vazio` (proof elided · prova elidida)

> ★ O PASSO DA DECISÃO DO PIVÔ (O ESVAZIO): a máscara anulou — ao descarte.

```lean
theorem passo_decidePivo_vazio (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.decidePivo) v e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := none } e sa tr [] av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraDecide` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DA DECISÃO: o trabalho volta à máscara.

```lean
theorem passo_restauraDecide (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraDecide) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraDecide) { v with achou := some s } e sa tr (s :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraDecide_vazio` (proof elided · prova elidida)

> ★ O PASSO DO FIM DA RESTAURAÇÃO DA DECISÃO: à inserção do pivô.

```lean
theorem passo_restauraDecide_vazio (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraDecide) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.inserePivo) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_inserePivo` (proof elided · prova elidida)

> ★ O PASSO DA INSERÇÃO DO PIVÔ: à restauração da inserção.

```lean
theorem passo_inserePivo (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.inserePivo) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraInsere) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraInsere_mask` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DA INSERÇÃO (A MÁSCARA): a máscara reduzida desce ao maskRed.

```lean
theorem passo_restauraInsere_mask (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraInsere) v e sa tr (s :: am) av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraInsere) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraInsere_conta` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DA INSERÇÃO (A POSIÇÃO): a conta desce ao posQ em ticks.

```lean
theorem passo_restauraInsere_conta (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraInsere) v e sa tr [] av pi ap (t :: c) q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraInsere) { v with achou := some t } e sa tr [] av pi ap c q (SimboloE.tick :: pq) q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraInsere_valor` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DA INSERÇÃO (O VALOR): o valor desce ao valRed e à restauração da máscara.

```lean
theorem passo_restauraInsere_valor (v : EstadoE) (e sa tr av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraInsere) v e sa tr [] (s :: av) pi ap [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraAuxM) { v with achou := some s } e sa tr [] av pi ap [] q pq q2 tb pm pv apm mr am2 (s :: vr)) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraInsere_vazio` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DA INSERÇÃO (O ESVAZIO): sem valor, à restauração da máscara.

```lean
theorem passo_restauraInsere_vazio (v : EstadoE) (e sa tr pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraInsere) v e sa tr [] [] pi ap [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraAuxM) { v with achou := none } e sa tr [] [] pi ap [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraAuxM` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DA MÁSCARA (IDA): o maskRed desce ao auxMask com a cópia no auxM2.

```lean
theorem passo_restauraAuxM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr)
      = some (aConfigE (some FaseE.restauraAuxM) { v with achou := some s } e sa tr (s :: am) av pi ap c q pq q2 tb pm pv apm mr (s :: am2) vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraAuxM_vazio` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DA MÁSCARA (FIM DA IDA): à viagem de volta.

```lean
theorem passo_restauraAuxM_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm [] am2 vr)
      = some (aConfigE (some FaseE.restauraAuxM2) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm [] am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraAuxM2` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DA MÁSCARA (VOLTA): a cópia no auxM2 sobe ao maskRed na ordem original.

```lean
theorem passo_restauraAuxM2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr (s :: am2) vr)
      = some (aConfigE (some FaseE.restauraAuxM2) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraAuxM2_vazio` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DA MÁSCARA (FIM DA VOLTA): à leitura da transformação.

```lean
theorem passo_restauraAuxM2_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr [] vr)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm mr [] vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_leTransforma_sep` (proof elided · prova elidida)

> ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O SEPARADOR): o sep do layout invertido é consumido.

```lean
theorem passo_leTransforma_sep (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi (SimboloE.sep :: ap) c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := some SimboloE.sep } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_leTransforma_tick` (proof elided · prova elidida)

> ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O TICK): a posição anotada sobe ao ticksBuf.

```lean
theorem passo_leTransforma_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi (SimboloE.tick :: ap) c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := some SimboloE.tick } e sa tr am av pi ap c q pq q2 (SimboloE.tick :: tb) pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_leTransforma_bit` (proof elided · prova elidida)

> ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O BIT): os bits da máscara do pivô antigo descem ao pivM.

```lean
theorem passo_leTransforma_bit (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi (simboloDeBit b :: ap) c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leTransforma) { v with achou := some (simboloDeBit b) } e sa tr am av pi ap c q pq q2 tb (simboloDeBit b :: pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_leTransforma_valor` (proof elided · prova elidida)

> ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O VALOR): fechado o pivô antigo, ao refill da cópia de q.

```lean
theorem passo_leTransforma_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi (simboloDeValor b :: ap) c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.refillQ) { v with achou := some (simboloDeValor b) } e sa tr am av pi ap c q pq q2 tb pm (simboloDeValor b :: pv) apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_leTransforma_vazio` (proof elided · prova elidida)

> ★ O PASSO DA LEITURA DA TRANSFORMAÇÃO (O ESVAZIO): esgotados os pivôs antigos, à transferência.

```lean
theorem passo_leTransforma_vazio (v : EstadoE) (e sa tr am av pi c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.leTransforma) v e sa tr am av pi [] c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.transferePivots) { v with achou := none } e sa tr am av pi [] c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_refillQ` (proof elided · prova elidida)

> ★ O PASSO DO REFILL DE Q (IDA): o posQ desce à cópia auxQ com o registro no auxQ2.

```lean
theorem passo_refillQ (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillQ) v e sa tr am av pi ap c q (t :: pq) q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.refillQ) { v with achou := some t } e sa tr am av pi ap c (SimboloE.tick :: q) pq (SimboloE.tick :: q2) tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_refillQ_vazio` (proof elided · prova elidida)

> ★ O PASSO DO REFILL DE Q (FIM DA IDA): à viagem de volta.

```lean
theorem passo_refillQ_vazio (v : EstadoE) (e sa tr am av pi ap c q q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillQ) v e sa tr am av pi ap c q [] q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.refillQ2) { v with achou := none } e sa tr am av pi ap c q [] q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_refillQ2` (proof elided · prova elidida)

> ★ O PASSO DO REFILL DE Q (VOLTA): o registro no auxQ2 restaura o posQ.

```lean
theorem passo_refillQ2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillQ2) v e sa tr am av pi ap c q pq (t :: q2) tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.refillQ2) { v with achou := some t } e sa tr am av pi ap c q (SimboloE.tick :: pq) q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_refillQ2_vazio` (proof elided · prova elidida)

> ★ O PASSO DO REFILL DE Q (FIM DA VOLTA): ao teste do bit da transformação.

```lean
theorem passo_refillQ2_vazio (v : EstadoE) (e sa tr am av pi ap c q pq tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillQ2) v e sa tr am av pi ap c q pq [] tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.testaBitTransforma) { v with achou := none } e sa tr am av pi ap c q pq [] tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_testaBitTransforma_tick` (proof elided · prova elidida)

> ★ O PASSO DO TESTE DO BIT DA TRANSFORMAÇÃO (O TICK): a posição decrementa e o bit vai ao trabalho.

```lean
theorem passo_testaBitTransforma_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.testaBitTransforma) v e sa tr am av pi ap c (t :: q) pq q2 tb (s :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.testaBitTransforma) { v with achou := some s } e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_testaBitTransforma_fim` (proof elided · prova elidida)

> ★ O PASSO DO TESTE DO BIT DA TRANSFORMAÇÃO (O FIM): esgotada a posição, o bit na cabeça é lido.

```lean
theorem passo_testaBitTransforma_fim (v : EstadoE) (e sa tr am av pi ap c pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.testaBitTransforma) v e sa tr am av pi ap c [] pq q2 tb (s :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTesta2)
          { v with achou := some s, bitT := (s == SimboloE.b1) } e sa tr am av pi ap c [] pq q2 tb (s :: pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraTesta2` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DO TESTE 2: o trabalho volta à máscara do pivô antigo.

```lean
theorem passo_restauraTesta2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraTesta2) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb (s :: pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraTesta2_fim_aceso` (proof elided · prova elidida)

> ★ O PASSO DO FIM DA RESTAURAÇÃO DO TESTE 2, COM O BIT ACESO: ao xor da transformação.

```lean
theorem passo_restauraTesta2_fim_aceso (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (h : v.bitT = true) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.xorTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraTesta2_fim_apagado` (proof elided · prova elidida)

> ★ O PASSO DO FIM DA RESTAURAÇÃO DO TESTE 2, COM O BIT APAGADO: ao pulo da transformação.

```lean
theorem passo_restauraTesta2_fim_apagado (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (h : v.bitT = false) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta2) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_xorTransforma_par` (proof elided · prova elidida)

> ★ O PASSO DO XOR DA TRANSFORMAÇÃO: o par alinhado (pivô antigo, máscara reduzida) vai ao trabalho.

```lean
theorem passo_xorTransforma_par (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b b' : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.xorTransforma) v e sa tr (simboloDeBit b' :: am) av pi ap c q pq q2 tb (simboloDeBit b :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.xorTransforma)
          { v with achou := some (simboloDeBit b), bitT := (simboloDeBit b' == SimboloE.b1) } e sa
          (simboloDeBit (b != b') :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_xorTransforma_fim` (proof elided · prova elidida)

> ★ O PASSO DO FIM DO XOR DA TRANSFORMAÇÃO: à restauração do xor 2.

```lean
theorem passo_xorTransforma_fim (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.xorTransforma) v e sa tr am av pi ap c q pq q2 tb [] pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraXor2) { v with achou := none } e sa tr am av pi ap c q pq q2 tb [] pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraXor2` (proof elided · prova elidida)

> ★ O PASSO DA RESTAURAÇÃO DO XOR 2: o trabalho volta à máscara do pivô antigo.

```lean
theorem passo_restauraXor2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraXor2) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.restauraXor2) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb (s :: pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraXor2_valor` (proof elided · prova elidida)

> ★ O PASSO DO VALOR NO XOR 2: o valor do pivô antigo xora o valor reduzido.

```lean
theorem passo_restauraXor2_valor (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (b b' : Bool) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraXor2) v e sa [] am av pi ap c q pq q2 tb pm (simboloDeValor b :: pv) apm mr am2 (simboloDeValor b' :: vr))
      = some (aConfigE (some FaseE.refillAuxM)
          ⟨v.fase, some (simboloDeValor b),
            ((some (simboloDeValor b')) == some SimboloE.v1), v.xored⟩ e sa [] am av pi ap c q pq q2 tb pm
          (simboloDeValor (((some (simboloDeValor b)) == some SimboloE.v1) !=
              ((some (simboloDeValor b')) == some SimboloE.v1)) :: pv) apm mr am2 (simboloDeValor b' :: vr)) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_refillAuxM` (proof elided · prova elidida)

> ★ O PASSO DO REFILL DA MÁSCARA (IDA): o maskRed desce ao auxMask com a cópia no auxM2.

```lean
theorem passo_refillAuxM (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr)
      = some (aConfigE (some FaseE.refillAuxM) { v with achou := some s } e sa tr (s :: am) av pi ap c q pq q2 tb pm pv apm mr (s :: am2) vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_refillAuxM_vazio` (proof elided · prova elidida)

> ★ O PASSO DO REFILL DA MÁSCARA (FIM DA IDA): à viagem de volta.

```lean
theorem passo_refillAuxM_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillAuxM) v e sa tr am av pi ap c q pq q2 tb pm pv apm [] am2 vr)
      = some (aConfigE (some FaseE.refillAuxM2) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm [] am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_refillAuxM2` (proof elided · prova elidida)

> ★ O PASSO DO REFILL DA MÁSCARA (VOLTA): a cópia no auxM2 sobe ao maskRed na ordem original.

```lean
theorem passo_refillAuxM2 (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr (s :: am2) vr)
      = some (aConfigE (some FaseE.refillAuxM2) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm pv apm (s :: mr) am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_refillAuxM2_vazio` (proof elided · prova elidida)

> ★ O PASSO DO REFILL DA MÁSCARA (FIM DA VOLTA): ao pulo da transformação.

```lean
theorem passo_refillAuxM2_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.refillAuxM2) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr [] vr)
      = some (aConfigE (some FaseE.pulaTransforma) { v with achou := none } e sa tr am av pi ap c q pq q2 tb pm pv apm mr [] vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaTransforma_tick` (proof elided · prova elidida)

> ★ O PASSO DO PULO DA TRANSFORMAÇÃO (O TICK): o separador sobe, e a posição anotada desce.

```lean
theorem passo_pulaTransforma_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransforma) v e sa tr am av pi ap c q pq q2 (t :: tb) pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := some t } e sa tr am av (SimboloE.tick :: SimboloE.sep :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaTransforma_vazio` (proof elided · prova elidida)

> ★ O PASSO DO PULO DA TRANSFORMAÇÃO (SEM TICKS): só o separador sobe.

```lean
theorem passo_pulaTransforma_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransforma) v e sa tr am av pi ap c q pq q2 [] pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := none } e sa tr am av (SimboloE.sep :: pi) ap c q pq q2 [] pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaTransformaMask_tick` (proof elided · prova elidida)

> ★ O PASSO DO TICK RESTANTE DA REMONTAGEM: antes da máscara, a posição inteira sobe aos pivôs.

```lean
theorem passo_pulaTransformaMask_tick (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) v e sa tr am av pi ap c q pq q2 (t :: tb) pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := some t } e sa tr am av
        (SimboloE.tick :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaTransformaMask` (proof elided · prova elidida)

> ★ O PASSO DA MÁSCARA DO PULO DA TRANSFORMAÇÃO: esgotados os ticks, a máscara desce ao trabalho.

```lean
theorem passo_pulaTransformaMask (v : EstadoE) (e sa tr am av pi ap c q pq q2 pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) v e sa tr am av pi ap c q pq q2 [] (s :: pm) pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaMask) { v with achou := some s } e sa (s :: tr) am av pi ap c q pq q2 [] pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaTransformaMask_vazio` (proof elided · prova elidida)

> ★ O PASSO DA MÁSCARA DO PULO DA TRANSFORMAÇÃO (O ESVAZIO): sem ticks nem máscara, ao valor.

```lean
theorem passo_pulaTransformaMask_vazio (v : EstadoE) (e sa tr am av pi ap c q pq q2 pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaMask) v e sa tr am av pi ap c q pq q2 [] [] pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaValor) { v with achou := none } e sa tr am av pi ap c q pq q2 [] [] pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaTransformaValor_trab` (proof elided · prova elidida)

> ★ O PASSO DO VALOR DO PULO DA TRANSFORMAÇÃO (O TRABALHO): a máscara invertida sobe aos pivôs.

```lean
theorem passo_pulaTransformaValor_trab (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaValor) { v with achou := some s } e sa tr am av (s :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaTransformaValor_pivV` (proof elided · prova elidida)

> ★ O PASSO DO VALOR DO PULO DA TRANSFORMAÇÃO (O PIVV): o valor transformado sobe aos pivôs.

```lean
theorem passo_pulaTransformaValor_pivV (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) v e sa [] am av pi ap c q pq q2 tb pm (s :: pv) apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaTransformaValor) { v with achou := some s } e sa [] am av (s :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_pulaTransformaValor_vazio` (proof elided · prova elidida)

> ★ O PASSO DO VALOR DO PULO DA TRANSFORMAÇÃO (O ESVAZIO): ao próximo pivô antigo.

```lean
theorem passo_pulaTransformaValor_vazio (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.pulaTransformaValor) v e sa [] am av pi ap c q pq q2 tb pm [] apm mr am2 vr)
      = some (aConfigE (some FaseE.proximoTransforma) { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm [] apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_proximoTransforma` (proof elided · prova elidida)

> ★ O PASSO DO PRÓXIMO TRANSFORMA: ao ciclo da leitura da transformação.

```lean
theorem passo_proximoTransforma (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.proximoTransforma) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leTransforma) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_transferePivots` (proof elided · prova elidida)

> ★ O PASSO DA TRANSFERÊNCIA DOS PIVÔS: à inserção final.

```lean
theorem passo_transferePivots (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.transferePivots) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.insereFinal) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_insereFinal` (proof elided · prova elidida)

> ★ O PASSO DA INSERÇÃO FINAL: o separador da entrada nova sobe aos pivôs.

```lean
theorem passo_insereFinal (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.insereFinal) v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av (SimboloE.sep :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_drenaInsereFinal_posQ` (proof elided · prova elidida)

> ★ O PASSO DO DRENO DA INSERÇÃO FINAL (A POSIÇÃO): os ticks do posQ sobem aos pivôs.

```lean
theorem passo_drenaInsereFinal_posQ (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av pi ap c q (t :: pq) q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.drenaInsereFinal) { v with achou := some t } e sa tr am av (SimboloE.tick :: pi) ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_drenaInsereFinal_mask` (proof elided · prova elidida)

> ★ O PASSO DO DRENO DA INSERÇÃO FINAL (A MÁSCARA): o maskRed sobe aos pivôs.

```lean
theorem passo_drenaInsereFinal_mask (v : EstadoE) (e sa tr am av pi ap c q q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av pi ap c q [] q2 tb pm pv apm (s :: mr) am2 vr)
      = some (aConfigE (some FaseE.drenaInsereFinal) { v with achou := some s } e sa tr am av (s :: pi) ap c q [] q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_drenaInsereFinal_valor` (proof elided · prova elidida)

> ★ O PASSO DO DRENO DA INSERÇÃO FINAL (O VALOR): o valRed sobe aos pivôs.

```lean
theorem passo_drenaInsereFinal_valor (v : EstadoE) (e sa tr am av pi ap c q q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr am av pi ap c q [] q2 tb pm pv apm [] am2 (s :: vr))
      = some (aConfigE (some FaseE.drenaInsereFinal) { v with achou := some s } e sa tr am av (s :: pi) ap c q [] q2 tb pm pv apm [] am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_drenaInsereFinal_auxMask` (proof elided · prova elidida)

> ★ O PASSO DO DRENO DA INSERÇÃO FINAL (A LIMPEZA): o restante do auxMask é drenado.

```lean
theorem passo_drenaInsereFinal_auxMask (v : EstadoE) (e sa tr am av pi ap c q q2 tb pm pv apm am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr (s :: am) av pi ap c q [] q2 tb pm pv apm [] am2 [])
      = some (aConfigE (some FaseE.drenaInsereFinal) { v with achou := some s } e sa tr am av pi ap c q [] q2 tb pm pv apm [] am2 []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_drenaInsereFinal_vazio` (proof elided · prova elidida)

> ★ O PASSO DO DRENO DA INSERÇÃO FINAL (O ESVAZIO): ao ciclo da leitura da equação.

```lean
theorem passo_drenaInsereFinal_vazio (v : EstadoE) (e sa tr av pi ap c q q2 tb pm pv apm am2 : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.drenaInsereFinal) v e sa tr [] av pi ap c q [] q2 tb pm pv apm [] am2 [])
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa tr [] av pi ap c q [] q2 tb pm pv apm [] am2 []) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_descarta_trab` (proof elided · prova elidida)

> ★ O PASSO DO DESCARTE (O TRABALHO): o trabalho é drenado.

```lean
theorem passo_descarta_trab (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := some s } e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_descarta_conta` (proof elided · prova elidida)

> ★ O PASSO DO DESCARTE (A CONTA): a conta é drenada.

```lean
theorem passo_descarta_conta (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (t : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa [] am av pi ap (t :: c) q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := some t } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_descarta_auxVal` (proof elided · prova elidida)

> ★ O PASSO DO DESCARTE (O AUXVAL): o valor é drenado.

```lean
theorem passo_descarta_auxVal (v : EstadoE) (e sa am av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa [] am (s :: av) pi ap [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := some s } e sa [] am av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_descarta_auxPivots` (proof elided · prova elidida)

> ★ O PASSO DO DESCARTE (OS PIVÔS): os pivôs de auxPivots sobem aos pivôs.

```lean
theorem passo_descarta_auxPivots (v : EstadoE) (e sa am pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa [] am [] pi (s :: ap) [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.descarta) { v with achou := some s } e sa [] am [] (s :: pi) ap [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_descarta_vazio` (proof elided · prova elidida)

> ★ O PASSO DO DESCARTE (O ESVAZIO): limpo tudo, ao ciclo da leitura da equação.

```lean
theorem passo_descarta_vazio (v : EstadoE) (e sa am pi q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.descarta) v e sa [] am [] pi [] [] q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := none } e sa [] am [] pi [] [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_finaliza` (proof elided · prova elidida)

> ★ O PASSO DA FINALIZAÇÃO: os pivôs descem ao trabalho (a primeira passagem da drenagem).

```lean
theorem passo_finaliza (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.finaliza) v e sa tr am av (s :: pi) ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.finaliza) { v with achou := some s } e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_finaliza_vazio` (proof elided · prova elidida)

> ★ O PASSO DA FINALIZAÇÃO (O ESVAZIO): à transferência da saída.

```lean
theorem passo_finaliza_vazio (v : EstadoE) (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.finaliza) v e sa tr am av [] ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.transfereSaida) { v with achou := none } e sa tr am av [] ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_transfereSaida` (proof elided · prova elidida)

> ★ O PASSO DA TRANSFERÊNCIA DA SAÍDA: o trabalho sobe à saída (a segunda passagem da drenagem).

```lean
theorem passo_transfereSaida (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.transfereSaida) v e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.transfereSaida) { v with achou := some s } e (s :: sa) tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_transfereSaida_para` (proof elided · prova elidida)

> ★★ O PASSO DA PARADA: esgotado o trabalho, o halt apaga o rótulo — a máquina está parada.

```lean
theorem passo_transfereSaida_para (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.transfereSaida) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE none { v with achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_paradaE_halt` (proof elided · prova elidida)

> ★★ O PASSO PARADO: com o rótulo apagado, a máquina não anda — o `none` do Instituto.

```lean
theorem passo_paradaE_halt (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE none v e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr) = none := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.correrE_add` (proof elided · prova elidida)

> ★ **O CORREDOR DA ESCALONADORA DECOMPÕE O COMBUSTÍVEL**: correr a+b é correr a e depois b do ponto
> alcançado. (O espelho do `correr_add` da verificadora.)

```lean
theorem correrE_add (tm : Turing.FinTM2) (c : tm.Cfg) :
    ∀ (a b : ℕ), correrE tm c (a + b) = (correrE tm c a).bind (correrE tm · b) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_leEquacao_simbolo` (proof elided · prova elidida)

> ★ O PASSO DO SÍMBOLO NA LEITURA DA EQUAÇÃO: qualquer símbolo que não o fim nem o separador desce ao
> trabalho.

```lean
theorem passo_leEquacao_simbolo (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (s : SimboloE) (hf : s ≠ SimboloE.fim) (hs : s ≠ SimboloE.sep) :
    Turing.FinTM2.step aEscalonadora (aConfigE (some FaseE.leEquacao) v (s :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.leEquacao) { v with achou := some s } e sa (s :: tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.achouApos`

> [DEF] O achou ao fim de um dreno: o último símbolo processado, ou o que estava (a forma que deixa a
> indução dos dreno-laços compor sem dor).

```lean
def achouApos (w : List SimboloE) (a₀ : Option SimboloE) : Option SimboloE :=
  (w.getLast?).elim a₀ some
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.achouApos_cons` (proof elided · prova elidida)

> ★ O achou do dreno do cons: não depende do que estava — é o dreno da cauda com o novo registro.

```lean
theorem achouApos_cons (b : SimboloE) (w' : List SimboloE) (a₀ : Option SimboloE) :
    achouApos (b :: w') a₀ = achouApos w' (some b) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.replicate_tick_append` (proof elided · prova elidida)

> ★ A contagem dos ticks: o replicate crescido à esquerda é o replicate com o tick à direita.

```lean
theorem replicate_tick_append (i : ℕ) (ap : List SimboloE) :
    List.replicate (i + 1) SimboloE.tick ++ ap = List.replicate i SimboloE.tick ++ (SimboloE.tick :: ap) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.correrE_comp` (proof elided · prova elidida)

> ★ **A COMPOSIÇÃO DO CORREDOR**: corridas coladas somam o combustível.

```lean
theorem correrE_comp (tm : Turing.FinTM2) (n1 n2 : ℕ) (c1 c2 c3 : tm.Cfg)
    (h1 : correrE tm c1 n1 = some c2) (h2 : correrE tm c2 n2 = some c3) :
    correrE tm c1 (n1 + n2) = some c3 := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_leEquacao` (proof elided · prova elidida)

> ★★ **O LAÇO DA LEITURA DA EQUAÇÃO**: uma equação da entrada desce ao trabalho (invertida pela pilha)
> e o separador leva à restauração — em `|w| + 1` passos. O primeiro laço da correção.

```lean
theorem laco_leEquacao (w : List SimboloE) (hw : ∀ s ∈ w, s ≠ SimboloE.fim ∧ s ≠ SimboloE.sep)
    (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.leEquacao) v (w ++ SimboloE.sep :: e) sa tr am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := some SimboloE.sep } e sa (w.reverse ++ tr) am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_restauraTrab_bits` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA RESTAURAÇÃO DO TRABALHO (OS BITS): os bits da máscara descem ao auxMask na ordem
> original (a pilha inverte de volta), ficando na fase — em `|m|` passos.

```lean
theorem laco_restauraTrab_bits (m : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTrab) { v with achou := a₀ } e sa (m.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (m.length)
      = some (aConfigE (some FaseE.restauraTrab) { v with achou := achouApos (m.map simboloDeBit) a₀ } e sa []
          ((m.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraTrab` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DO TRABALHO** (a forma real do pipeline: o `codificaEquacao` põe a
> máscara antes do valor na entrada, e o trabalho recebe o valor no topo): o valor ao auxVal, os bits ao
> auxMask na ordem original, e à leitura do pivô — em `1 + (|m| + 1)` passos.

```lean
theorem bloco_restauraTrab (m : List Bool) (x : Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTrab) { v with achou := a₀ } e sa (simboloDeValor x :: (m.map simboloDeBit)) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (1 + (m.length + 1))
      = some (aConfigE (some FaseE.lePivo) { v with achou := none } e sa []
          ((m.map simboloDeBit).reverse ++ am) (simboloDeValor x :: av) pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraPivM` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DO PIVM**: a máscara do pivô lida volta à ordem original no auxPivM, e a
> máquina passa ao teste do bit, em `|p| + 1` passos.

```lean
theorem bloco_restauraPivM (p : List Bool)
    (v : EstadoE) (e sa tr am av pi ap c q pq q2 tb pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraPivM) v e sa tr am av pi ap c q pq q2 tb (p.map simboloDeBit) pv apm mr am2 vr)
      (p.length + 1)
      = some (aConfigE (some FaseE.testaBit) { v with achou := none } e sa tr am av pi ap c q pq q2 tb [] pv
          ((p.map simboloDeBit).reverse ++ apm) mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.passo_restauraTesta_fim_apagado` (proof elided · prova elidida)

> ★ O PASSO DO FIM DA RESTAURAÇÃO DO TESTE, COM O BIT APAGADO: sem xor, ao pulo do pivô.

```lean
theorem passo_restauraTesta_fim_apagado (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE)
    (h : v.bitT = false) :
    Turing.FinTM2.step aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      = some (aConfigE (some FaseE.pulaPivo) { v with xored := false, achou := none } e sa [] am av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraTesta_aceso` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DO TESTE, COM O BIT ACESO**: o gravador volta à máscara e a máquina entra
> no xor, com a marca de xor acesa — em `|w| + 1` passos.

```lean
theorem bloco_restauraTesta_aceso (w : List Bool) (v : EstadoE) (h : v.bitT = true)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.xorMascara) { v with xored := true, achou := none } e sa []
          ((w.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraTesta_apagado` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DO TESTE, COM O BIT APAGADO**: o gravador volta à máscara e a máquina vai
> ao pulo do pivô, com a marca de xor apagada — em `|w| + 1` passos.

```lean
theorem bloco_restauraTesta_apagado (w : List Bool) (v : EstadoE) (h : v.bitT = false)
    (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraTesta) v e sa (w.map simboloDeBit) am av pi ap c q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaPivo) { v with xored := false, achou := none } e sa []
          ((w.map simboloDeBit).reverse ++ am) av pi ap c q pq q2 tb pm pv apm mr am2 vr) := …
```

**def** `TGLExt.ACorrecaoDaEscalonadora.xorBits`

> [DEF] O xor alinhado das máscaras (a lista de bits da redução), amigável às provas.

```lean
def xorBits : List Bool → List Bool → List Bool
  | a :: w, b :: p => (a != b) :: xorBits w p
  | _, _ => []
```

**def** `TGLExt.ACorrecaoDaEscalonadora.bitDoUltimoPivo`

> [DEF] O bitT ao fim do xor da máscara: a comparação do último bit do pivô (a cada passo o xorMascara
> reescreve o bitT; o que fica é o do último).

```lean
def bitDoUltimoPivo (vb : Bool) : List Bool → Bool
  | [] => vb
  | b :: p' => bitDoUltimoPivo (simboloDeBit b == SimboloE.b1) p'
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_testaBit` (proof elided · prova elidida)

> ★★ **O BLOCO DO TESTE DO BIT**: a conta em ticks consome a máscara bit a bit ao trabalho, e no fim o
> bit da posição é lido ao bitT — em `|w| + 1` passos.

```lean
theorem bloco_testaBit (w : List Bool) (b₀ : Bool) (rest' : List SimboloE)
    (v : EstadoE) (e sa tr av pi ap q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.testaBit) v e sa tr ((w.map simboloDeBit) ++ (simboloDeBit b₀ :: rest')) av pi ap
        (List.replicate w.length SimboloE.tick) q pq q2 tb pm pv apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraTesta)
          { v with achou := some (simboloDeBit b₀), bitT := (simboloDeBit b₀ == SimboloE.b1) } e sa
          ((w.map simboloDeBit).reverse ++ tr) (simboloDeBit b₀ :: rest') av pi ap [] q pq q2 tb pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_xorMascara` (proof elided · prova elidida)

> ★★ **O BLOCO DO XOR DA MÁSCARA**: o xor alinhado das máscaras (a corrente e a do pivô) desce ao
> trabalho, a cópia do pivô refaz o pivM, e a máquina passa à restauração do xor — em `|w| + 1` passos.

```lean
theorem bloco_xorMascara (w p : List Bool) (hlen : p.length = w.length)
    (v : EstadoE) (e sa tr av pi ap c q pq q2 tb pm pv mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.xorMascara) v e sa tr (w.map simboloDeBit) av pi ap c q pq q2 tb pm pv (p.map simboloDeBit) mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.restauraXor) { v with achou := none, bitT := bitDoUltimoPivo v.bitT p } e sa
          (((xorBits w p).map simboloDeBit).reverse ++ tr) [] av pi ap c q pq q2 tb
          ((p.map simboloDeBit).reverse ++ pm) pv [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.valor_xor_normal` (proof elided · prova elidida)

> ★ O VALOR XORADO NA FORMA LIMPA: a comparação dos valores como símbolos é o xor dos booleanos.

```lean
theorem valor_xor_normal (x y : Bool) :
    simboloDeValor (((some (simboloDeValor x)) == some SimboloE.v1) != ((some (simboloDeValor y)) == some SimboloE.v1))
      = simboloDeValor (x != y) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_restauraXor` (proof elided · prova elidida)

> ★★ **O BLOCO DA RESTAURAÇÃO DO XOR**: o gravador (o xor da máscara) volta ao auxMask na ordem
> original, o valor da equação xora o valor do pivô, e a máquina vai ao pulo do pivô — em `|w| + 1` passos.

```lean
theorem bloco_restauraXor (w : List Bool) (x y : Bool)
    (v : EstadoE) (e sa am av pi ap c q pq q2 tb pm pv apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.restauraXor) v e sa (w.map simboloDeBit) am (simboloDeValor x :: av) pi ap c q pq q2 tb pm (simboloDeValor y :: pv) apm mr am2 vr)
      (w.length + 1)
      = some (aConfigE (some FaseE.pulaPivo)
          ⟨v.fase, some (simboloDeValor x),
            ((some (simboloDeValor y)) == some SimboloE.v1), v.xored⟩ e sa []
          ((w.map simboloDeBit).reverse ++ am) (simboloDeValor (x != y) :: av) pi ap c q pq q2 tb pm (simboloDeValor y :: pv) apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_pulaPivo_xor_pivM` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DO PULO COM XOR (O PIVM): a cópia da máscara do pivô volta ao auxPivM (a ordem
> original), ficando na fase — em `|w|` passos. O `achou` entra separado do resto do estado.

```lean
theorem laco_pulaPivo_xor_pivM (w : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = true)
    (e sa tr am av pi ap c q pq q2 tb apm mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb w [] apm mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos w a₀ } e sa tr am av pi ap c q pq q2 tb [] [] (w.reverse ++ apm) mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_pulaPivo_xor_auxPivM` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DO PULO COM XOR (O AUXPIVM): a máscara restaurada desce à remontagem (a inversão vem da
> pilha), ficando na fase — em `|w|` passos.

```lean
theorem laco_pulaPivo_xor_auxPivM (w : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = true)
    (e sa tr am av pi ap c q pq q2 tb mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb [] [] w mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos w a₀ } e sa tr am av pi (w.reverse ++ ap) c q pq q2 tb [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_pulaPivo_xor_ticks` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DO PULO COM XOR (OS TICKS): a posição anotada desce à remontagem em ticks — em `|u|`
> passos.

```lean
theorem laco_pulaPivo_xor_ticks (u : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = true)
    (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u [] [] [] mr am2 vr)
      (u.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos u a₀ } e sa tr am av pi
          (List.replicate u.length SimboloE.tick ++ ap) c q pq q2 [] [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_pulaPivo_semxor_auxPivM` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DO PULO SEM XOR (O AUXPIVM): a máscara restaurada vai direto à remontagem — em `|w|`
> passos.

```lean
theorem laco_pulaPivo_semxor_auxPivM (w : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = false)
    (e sa tr am av pi ap c q pq q2 tb mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 tb [] [] w mr am2 vr)
      (w.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos w a₀ } e sa tr am av pi (w.reverse ++ ap) c q pq q2 tb [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_pulaPivo_semxor_ticks` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DO PULO SEM XOR (OS TICKS): a posição anotada desce à remontagem — em `|u|` passos.

```lean
theorem laco_pulaPivo_semxor_ticks (u : List SimboloE) (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = false)
    (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u [] [] [] mr am2 vr)
      (u.length)
      = some (aConfigE (some FaseE.pulaPivo) { v with achou := achouApos u a₀ } e sa tr am av pi
          (List.replicate u.length SimboloE.tick ++ ap) c q pq q2 [] [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_pulaPivo_xor` (proof elided · prova elidida)

> ★★★ **O BLOCO DO PULO DO PIVÔ COM XOR**: a remontagem inteira do pivô corrente no auxPivots — o
> valor, a máscara (via pivM → auxPivM → auxPivots), os ticks, o separador — e ao próximo pivô.

```lean
theorem bloco_pulaPivo_xor (w u : List SimboloE) (sy : SimboloE)
    (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = true)
    (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u w [sy] [] mr am2 vr)
      (1 + (w.length + (w.length + (u.length + 1))))
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi
          (SimboloE.sep :: (List.replicate u.length SimboloE.tick ++ (w ++ (sy :: ap)))) c q pq q2 [] [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_pulaPivo_semxor` (proof elided · prova elidida)

> ★★★ **O BLOCO DO PULO DO PIVÔ SEM XOR**: a remontagem do pivô sem redução — o valor, a máscara
> direto do auxPivM, os ticks, o separador — e ao próximo pivô.

```lean
theorem bloco_pulaPivo_semxor (w u : List SimboloE) (sy : SimboloE)
    (v : EstadoE) (a₀ : Option SimboloE) (h : v.xored = false)
    (e sa tr am av pi ap c q pq q2 mr am2 vr : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.pulaPivo) { v with achou := a₀ } e sa tr am av pi ap c q pq q2 u [] [sy] w mr am2 vr)
      (1 + (w.length + (u.length + 1)))
      = some (aConfigE (some FaseE.proximoPivo) { v with achou := none } e sa tr am av pi
          (SimboloE.sep :: (List.replicate u.length SimboloE.tick ++ (w.reverse ++ (sy :: ap)))) c q pq q2 [] [] [] [] mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_lePivo_bits` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA LEITURA DO PIVÔ (OS BITS): os bits da máscara do pivô descem ao pivM — em `|m|`
> passos, ficando na fase.

```lean
theorem laco_lePivo_bits (m : List Bool) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa tr am av ((m.map simboloDeBit) ++ rest) ap c q pq q2 tb pm pv apm mr am2 vr)
      (m.length)
      = some (aConfigE (some FaseE.lePivo) { v with achou := achouApos (m.map simboloDeBit) a₀ } e sa tr am av rest ap c q pq q2 tb
          ((m.map simboloDeBit).reverse ++ pm) pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.tick_cons_replicate_append` (proof elided · prova elidida)

> ★ O tick na cabeça do replicate com cauda é o replicate com o tick na cauda.

```lean
theorem tick_cons_replicate_append (j : ℕ) (c : List SimboloE) :
    SimboloE.tick :: (List.replicate j SimboloE.tick ++ c)
      = List.replicate j SimboloE.tick ++ (SimboloE.tick :: c) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.laco_lePivo_ticks` (proof elided · prova elidida)

> ★★ O SUB-LAÇO DA LEITURA DO PIVÔ (OS TICKS): a posição anotada desce à conta e à cópia — em `j`
> passos, ficando na fase.

```lean
theorem laco_lePivo_ticks (j : ℕ) (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa tr am av (List.replicate j SimboloE.tick ++ rest) ap c q pq q2 tb pm pv apm mr am2 vr)
      (j)
      = some (aConfigE (some FaseE.lePivo) { v with achou := achouApos (List.replicate j SimboloE.tick) a₀ } e sa tr am av rest ap
          (List.replicate j SimboloE.tick ++ c) q pq q2 (List.replicate j SimboloE.tick ++ tb) pm pv apm mr am2 vr) := …
```

**theorem** `TGLExt.ACorrecaoDaEscalonadora.bloco_lePivo` (proof elided · prova elidida)

> ★★★ **O BLOCO DA LEITURA DO PIVÔ**: um pivô inteiro do layout direto — o valor ao pivV, a máscara ao
> pivM, os ticks à conta e à cópia, o separador consumido — e à restauração da máscara do pivô.

```lean
theorem bloco_lePivo (m : List Bool) (j : ℕ) (y : Bool)
    (v : EstadoE) (a₀ : Option SimboloE)
    (e sa tr am av ap c q pq q2 tb pm pv apm mr am2 vr rest : List SimboloE) :
    correrE aEscalonadora
      (aConfigE (some FaseE.lePivo) { v with achou := a₀ } e sa tr am av
        (simboloDeValor y :: ((m.map simboloDeBit) ++ ((List.replicate j SimboloE.tick) ++ (SimboloE.sep :: rest)))) ap c q pq q2 tb pm pv apm mr am2 vr)

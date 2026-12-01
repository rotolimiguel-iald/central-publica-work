import AVerificadoraTM2

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A máquina do escalonado — o coração GF(2) da passagem do Tipo II na máquina padrão (pedra 90)

[do Kimi, 26/11/2026, R3 — a primeira pedra da campanha da passagem: o solver GF(2) realizado na TM2]

## A passagem, na língua da casa

O Tipo II é o solver GF(2): o escalonado e a ressurreição que o processo da tensão consulta a cada
morte — o gate T do `GatesDaDescida`. A passagem fecha quando esse coração mora inteiro na máquina
padrão (Tipo I), com o custo contado no modelo TM2. Esta pedra realiza `oEscalonado` numa FinTM2.

## A lei dos layouts alternados

A pilha é LIFO: toda transferência inverte. Os pivôs moram em `pivots` no layout `[valor, máscara,
ticks, sep]` lido do topo, e em `auxPivots` no layout invertido — as transferências entre as duas pilhas
alternam e restauram a ordem, sem fase de inversão. O valor tem tipo próprio (`v0/v1`) para ser
distinguível dos bits da máscara; a posição de pivô vai em unário de ticks, com cópia para a
transformação.

## O que fica provado nesta pedra

1. `SimboloE`, as codificações e a decodificação dos pivôs anotados.
2. `aEscalonadora` — a FinTM2 do escalonado, espelhando `inserirEscalonado` passo a passo.
3. ★★ `a_medida_a_escalonadora_decide` — a máquina executada por `decide` bate com `oEscalonado` do
   solver GF(2), nos espectros da bateria.
4. A correção e a contagem polinomial ficam nas pedras seguintes, nomeadas na campanha.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AMaquinaDoEscalonado

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao

/-- O alfabeto do escalonado: os dois bits da máscara, os dois símbolos do valor, o separador, o
terminador e o tick do unário. -/
inductive SimboloE where
  | b0 | b1 | v0 | v1 | sep | fim | tick
  deriving DecidableEq, Fintype

/-- [DEF] A máscara na fita: os bits em ordem (a posição i é a i-ésima célula). -/
def codificaMascara {n : ℕ} (a : Fin n → Bool) : List SimboloE :=
  (List.finRange n).map (fun i => if a i then SimboloE.b1 else SimboloE.b0)

/-- [DEF] O valor na fita: o símbolo próprio. -/
def simboloDeValor (b : Bool) : SimboloE := if b then SimboloE.v1 else SimboloE.v0

/-- [DEF] A equação na fita: a máscara, o valor, o separador. -/
def codificaEquacao {n : ℕ} (e : (Fin n → Bool) × ZMod 2) : List SimboloE :=
  codificaMascara e.1 ++ [simboloDeValor (e.2 = 1), SimboloE.sep]

/-- [DEF] O espectro na fita: as equações em sequência, fechadas pelo terminador. -/
def codificaEspectro {n : ℕ} (S : Espectro2 n) : List SimboloE :=
  S.flatMap codificaEquacao ++ [SimboloE.fim]

/-- [DEF] A posição de pivô na pilha: o índice em unário. -/
def codificaPosicao {n : ℕ} (i : Fin n) : List SimboloE := List.replicate i.val SimboloE.tick

/-- [DEF] O bit como símbolo da máscara. -/
def simboloDeBit (b : Bool) : SimboloE := if b then SimboloE.b1 else SimboloE.b0

/-- [DEF] O pivô na pilha: o valor, a máscara (ordem original no topo da célula), a posição, o
separador — o layout estável lido do topo nesta ordem. -/
def pivNaPilha {n : ℕ} (p : (Fin n → Bool) × ZMod 2) (q : Fin n) : List SimboloE :=
  simboloDeValor (p.2 = 1) :: codificaMascara p.1 ++ codificaPosicao q ++ [SimboloE.sep]

/-- [DEF] A decodificação dos pivôs anotados (a correção consome): sem as posições, a lista de
equações. -/
def decodificaPivotsAux {n : ℕ} : ℕ → List SimboloE → Espectro2 n
  | 0, _ => []
  | _ + 1, [] => []
  | k + 1, s :: resto =>
    let v : ZMod 2 := if s = SimboloE.v1 then 1 else 0
    let mascara : Fin n → Bool := fun j => resto[j.val]? = some SimboloE.b1
    let apos := resto.drop n
    let depois := (apos.dropWhile (fun t => t = SimboloE.tick)).drop 1
    (mascara, v) :: decodificaPivotsAux k depois

/-- [DEF] A decodificação com o combustível do comprimento. -/
def decodificaPivots {n : ℕ} (l : List SimboloE) : Espectro2 n := decodificaPivotsAux l.length l

/-- As pilhas da escalonadora. -/
inductive PVE where
  | entrada | saida | trabalho | auxMask | auxVal | pivots | auxPivots | conta | auxQ | posQ | auxQ2
  | ticksBuf | pivM | pivV | auxPivM | maskRed | auxM2 | valRed
  deriving DecidableEq, Fintype

/-- As fases da escalonadora. -/
inductive FaseE where
  | leEquacao | restauraTrab | lePivo | restauraPivM | testaBit | restauraTesta | xorMascara | restauraXor
  | pulaPivo | proximoPivo | decidePivo | restauraDecide | inserePivo | restauraInsere | restauraAuxM
  | leTransforma | refillQ | refillQ2 | testaBitTransforma | restauraTesta2 | xorTransforma | restauraXor2
  | restauraAuxM2 | refillAuxM | refillAuxM2 | pulaTransforma | pulaTransformaMask
  | pulaTransformaValor | proximoTransforma | insereFinal | drenaInsereFinal | transferePivots | descarta | finaliza
  | transfereSaida
  deriving DecidableEq, Fintype

/-- O estado interno: a fase, o símbolo lido, e o flag do bit testado. -/
structure EstadoE where
  fase : FaseE
  achou : Option SimboloE
  bitT : Bool
  xored : Bool
  deriving DecidableEq, Fintype

/-- [DEF] **A ESCALONADORA** (TM2): a máquina do escalonado na língua padrão, pelos layouts alternados. -/
def aEscalonadora : Turing.FinTM2 where
  K := PVE
  k₀ := PVE.entrada
  k₁ := PVE.saida
  Γ := fun _ => SimboloE
  Λ := FaseE
  main := FaseE.leEquacao
  σ := EstadoE
  initialState := ⟨FaseE.leEquacao, none, false, false⟩
  m := fun l =>
    match l with
    -- 1. move a equação da entrada para o trabalho até o separador; no terminador, finaliza
    | FaseE.leEquacao =>
      pop PVE.entrada (fun s b => { s with achou := b })
        (branch (fun s => s.achou == some SimboloE.fim)
          (goto fun _ => FaseE.finaliza)
          (branch (fun s => s.achou == some SimboloE.sep)
            (goto fun _ => FaseE.restauraTrab)
            (push PVE.trabalho (fun s => s.achou.getD SimboloE.b0)
              (goto fun _ => FaseE.leEquacao))))
    -- 2. o trabalho descarrega: o sep descartado, o valor para auxVal; a máscara em auxMask (ordem
    -- original automática)
    | FaseE.restauraTrab =>
      peek PVE.trabalho (fun s b => { s with achou := b })
        (branch (fun s => s.achou == some SimboloE.v1 || s.achou == some SimboloE.v0)
          (pop PVE.trabalho (fun s b => { s with achou := b })
            (push PVE.auxVal (fun s => s.achou.getD SimboloE.b0)
              (goto fun _ => FaseE.restauraTrab)))
          (branch (fun s => s.achou.isSome)
            (pop PVE.trabalho (fun s b => { s with achou := b })
              (push PVE.auxMask (fun s => s.achou.getD SimboloE.b0)
                (goto fun _ => FaseE.restauraTrab)))
            (goto fun _ => FaseE.lePivo)))
    -- 3. lê um pivô: valor, máscara até os ticks, os ticks(+cópia), e o sep que fecha — e aí testa
    | FaseE.lePivo =>
      peek PVE.pivots (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (branch (fun s => s.achou == some SimboloE.sep)
            (pop PVE.pivots (fun s _ => s) (goto fun _ => FaseE.restauraPivM))
            (branch (fun s => s.achou == some SimboloE.tick)
              (pop PVE.pivots (fun s _ => s)
                (push PVE.conta (fun _ => SimboloE.tick)
                  (push PVE.ticksBuf (fun _ => SimboloE.tick) (goto fun _ => FaseE.lePivo))))
              (branch (fun s => s.achou == some SimboloE.v1 || s.achou == some SimboloE.v0)
                (pop PVE.pivots (fun s b => { s with achou := b })
                  (push PVE.pivV (fun s => s.achou.getD SimboloE.b0) (goto fun _ => FaseE.lePivo)))
                (pop PVE.pivots (fun s b => { s with achou := b })
                  (push PVE.pivM (fun s => s.achou.getD SimboloE.b0) (goto fun _ => FaseE.lePivo))))))
          (goto fun _ => FaseE.decidePivo))
    | FaseE.restauraPivM =>
      peek PVE.pivM (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.pivM (fun s b => { s with achou := b })
            (push PVE.auxPivM (fun s => s.achou.getD SimboloE.b0)
              (goto fun _ => FaseE.restauraPivM)))
          (goto fun _ => FaseE.testaBit))
    -- 4. o bit da máscara corrente na posição do pivô: a varredura decrementando a conta
    | FaseE.testaBit =>
      peek PVE.conta (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.conta (fun s _ => s)
            (pop PVE.auxMask (fun s b => { s with achou := b })
              (push PVE.trabalho (fun s => s.achou.getD SimboloE.b0)
                (goto fun _ => FaseE.testaBit))))
          (peek PVE.auxMask (fun s b => { s with achou := b })
            (load (fun s => { s with bitT := (s.achou == some SimboloE.b1) })
              (goto fun _ => FaseE.restauraTesta))))
    | FaseE.restauraTesta =>
      peek PVE.trabalho (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.trabalho (fun s b => { s with achou := b })
            (push PVE.auxMask (fun s => s.achou.getD SimboloE.b0) (goto fun _ => FaseE.restauraTesta)))
          (branch (fun s => s.bitT)
            (load (fun s => { s with xored := true }) (goto fun _ => FaseE.xorMascara))
            (load (fun s => { s with xored := false }) (goto fun _ => FaseE.pulaPivo))))
    -- 5. o xor alinhado da máscara com o pivô (e a cópia do pivô), e o xor dos valores
    | FaseE.xorMascara =>
      peek PVE.auxMask (fun s b => { s with achou := b })
        (branch (fun s => s.achou == some SimboloE.b1 || s.achou == some SimboloE.b0)
          (pop PVE.auxMask (fun s b => { s with achou := b })
            (pop PVE.auxPivM (fun s b => { s with bitT := (b == some SimboloE.b1) })
              (push PVE.trabalho (fun s =>
                  simboloDeBit ((s.achou == some SimboloE.b1) != s.bitT))
                (push PVE.pivM (fun s => simboloDeBit s.bitT)
                  (goto fun _ => FaseE.xorMascara)))))
          (goto fun _ => FaseE.restauraXor))
    | FaseE.restauraXor =>
      peek PVE.trabalho (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.trabalho (fun s b => { s with achou := b })
            (push PVE.auxMask (fun s => s.achou.getD SimboloE.b0) (goto fun _ => FaseE.restauraXor)))
          (peek PVE.auxVal (fun s b => { s with achou := b })
            (peek PVE.pivV (fun s b => { s with bitT := (b == some SimboloE.v1) })
              (pop PVE.auxVal (fun s b => { s with achou := b })
                (push PVE.auxVal (fun s =>
                    simboloDeValor ((s.achou == some SimboloE.v1) != s.bitT))
                  (goto fun _ => FaseE.pulaPivo))))))
    -- 6. remonta o pivô corrente em auxPivots: valor primeiro, depois máscara, ticks, sep
    | FaseE.pulaPivo =>
      peek PVE.pivV (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.pivV (fun s b => { s with achou := b })
            (push PVE.auxPivots (fun s => s.achou.getD SimboloE.b0) (goto fun _ => FaseE.pulaPivo)))
          (branch (fun s => s.xored)
            -- com xor: a cópia invertida em pivM restaura em auxPivM (ordem original) antes de remontar
            (peek PVE.pivM (fun s b => { s with achou := b })
              (branch (fun s => s.achou.isSome)
                (pop PVE.pivM (fun s b => { s with achou := b })
                  (push PVE.auxPivM (fun s => s.achou.getD SimboloE.b0)
                    (goto fun _ => FaseE.pulaPivo)))
                (peek PVE.auxPivM (fun s b => { s with achou := b })
                  (branch (fun s => s.achou.isSome)
                    (pop PVE.auxPivM (fun s b => { s with achou := b })
                      (push PVE.auxPivots (fun s => s.achou.getD SimboloE.b0)
                        (goto fun _ => FaseE.pulaPivo)))
                    (peek PVE.ticksBuf (fun s b => { s with achou := b })
                      (branch (fun s => s.achou.isSome)
                        (pop PVE.ticksBuf (fun s _ => s)
                          (push PVE.auxPivots (fun _ => SimboloE.tick)
                            (goto fun _ => FaseE.pulaPivo)))
                        (push PVE.auxPivots (fun _ => SimboloE.sep)
                          (goto fun _ => FaseE.proximoPivo))))))))
            -- sem xor: a máscara original está no auxPivM (restaurada pelo restauraPivM) e vai direto
            -- (a inversão vem da pilha). [Emendado em 27/11: o caminho sem xor lia o pivM, que o
            -- restauraPivM já drenou — a máscara se perdia. A doença medida na sonda_semxor.]
            (peek PVE.auxPivM (fun s b => { s with achou := b })
              (branch (fun s => s.achou.isSome)
                (pop PVE.auxPivM (fun s b => { s with achou := b })
                  (push PVE.auxPivots (fun s => s.achou.getD SimboloE.b0)
                    (goto fun _ => FaseE.pulaPivo)))
                (peek PVE.ticksBuf (fun s b => { s with achou := b })
                  (branch (fun s => s.achou.isSome)
                    (pop PVE.ticksBuf (fun s _ => s)
                      (push PVE.auxPivots (fun _ => SimboloE.tick)
                        (goto fun _ => FaseE.pulaPivo)))
                    (push PVE.auxPivots (fun _ => SimboloE.sep)
                      (goto fun _ => FaseE.proximoPivo))))))))

    | FaseE.proximoPivo =>
      goto fun _ => FaseE.lePivo
    -- 7. decide o pivô da máscara reduzida: o primeiro b1 fixa a posição; nenhum: descarta
    | FaseE.decidePivo =>
      peek PVE.auxMask (fun s b => { s with achou := b })
        (branch (fun s => s.achou == some SimboloE.b1)
          (goto fun _ => FaseE.restauraDecide)
          (branch (fun s => s.achou == some SimboloE.b0)
            (pop PVE.auxMask (fun s _ => s)
              (push PVE.trabalho (fun _ => SimboloE.b0)
                (push PVE.conta (fun _ => SimboloE.tick) (goto fun _ => FaseE.decidePivo))))
            (goto fun _ => FaseE.descarta)))
    | FaseE.restauraDecide =>
      peek PVE.trabalho (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.trabalho (fun s b => { s with achou := b })
            (push PVE.auxMask (fun s => s.achou.getD SimboloE.b0) (goto fun _ => FaseE.restauraDecide)))
          (goto fun _ => FaseE.inserePivo))
    -- 8. empilha a equação reduzida: sep, os ticks(+cópia para auxQ e posQ), a máscara(+cópia), o
    -- valor(+cópia para valRed)
    | FaseE.inserePivo =>
      goto fun _ => FaseE.restauraInsere
    | FaseE.restauraInsere =>
      peek PVE.auxMask (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.auxMask (fun s b => { s with achou := b })
            (push PVE.maskRed (fun s => s.achou.getD SimboloE.b0)
              (goto fun _ => FaseE.restauraInsere)))
          (peek PVE.conta (fun s b => { s with achou := b })
            (branch (fun s => s.achou.isSome)
              (pop PVE.conta (fun s _ => s)
                (push PVE.posQ (fun _ => SimboloE.tick)
                  (goto fun _ => FaseE.restauraInsere)))
              (peek PVE.auxVal (fun s b => { s with achou := b })
                (branch (fun s => s.achou.isSome)
                  (pop PVE.auxVal (fun s b => { s with achou := b })
                    (push PVE.valRed (fun s => s.achou.getD SimboloE.b0)
                      (goto fun _ => FaseE.restauraAuxM)))
                  (goto fun _ => FaseE.restauraAuxM))))))    | FaseE.restauraAuxM =>
      peek PVE.maskRed (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.maskRed (fun s b => { s with achou := b })
            (push PVE.auxMask (fun s => s.achou.getD SimboloE.b0)
              (push PVE.auxM2 (fun s => s.achou.getD SimboloE.b0)
                (goto fun _ => FaseE.restauraAuxM))))
          (goto fun _ => FaseE.restauraAuxM2))
    | FaseE.restauraAuxM2 =>
      peek PVE.auxM2 (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.auxM2 (fun s b => { s with achou := b })
            (push PVE.maskRed (fun s => s.achou.getD SimboloE.b0)
              (goto fun _ => FaseE.restauraAuxM2)))
          (goto fun _ => FaseE.leTransforma))
    -- 10. lê um pivô antigo de auxPivots (layout invertido): sep, ticks, máscara, valor
    | FaseE.leTransforma =>
      peek PVE.auxPivots (fun s b => { s with achou := b })
        (branch (fun s => s.achou == some SimboloE.sep)
          (pop PVE.auxPivots (fun s _ => s) (goto fun _ => FaseE.leTransforma))
          (branch (fun s => s.achou == some SimboloE.tick)
            (pop PVE.auxPivots (fun s _ => s)
              (push PVE.ticksBuf (fun _ => SimboloE.tick) (goto fun _ => FaseE.leTransforma)))
            (branch (fun s => s.achou == some SimboloE.b1 || s.achou == some SimboloE.b0)
              (pop PVE.auxPivots (fun s b => { s with achou := b })
                (push PVE.pivM (fun s => s.achou.getD SimboloE.b0)
                  (goto fun _ => FaseE.leTransforma)))
              (branch (fun s => s.achou == some SimboloE.v1 || s.achou == some SimboloE.v0)
                (pop PVE.auxPivots (fun s b => { s with achou := b })
                  (push PVE.pivV (fun s => s.achou.getD SimboloE.b0)
                    (goto fun _ => FaseE.refillQ)))
                (goto fun _ => FaseE.transferePivots)))))
    -- 11. recarrega a cópia de q (auxQ) a partir de posQ, preservando posQ em auxQ2
    | FaseE.refillQ =>
      peek PVE.posQ (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.posQ (fun s _ => s)
            (push PVE.auxQ (fun _ => SimboloE.tick)
              (push PVE.auxQ2 (fun _ => SimboloE.tick) (goto fun _ => FaseE.refillQ))))
          (goto fun _ => FaseE.refillQ2))
    | FaseE.refillQ2 =>
      peek PVE.auxQ2 (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.auxQ2 (fun s _ => s)
            (push PVE.posQ (fun _ => SimboloE.tick) (goto fun _ => FaseE.refillQ2)))
          (goto fun _ => FaseE.testaBitTransforma))
    -- 12. o bit da máscara do pivô antigo na posição q
    | FaseE.testaBitTransforma =>
      peek PVE.auxQ (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.auxQ (fun s _ => s)
            (pop PVE.pivM (fun s b => { s with achou := b })
              (push PVE.trabalho (fun s => s.achou.getD SimboloE.b0)
                (goto fun _ => FaseE.testaBitTransforma))))
          (peek PVE.pivM (fun s b => { s with achou := b })
            (load (fun s => { s with bitT := (s.achou == some SimboloE.b1) })
              (goto fun _ => FaseE.restauraTesta2))))
    | FaseE.restauraTesta2 =>
      peek PVE.trabalho (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.trabalho (fun s b => { s with achou := b })
            (push PVE.pivM (fun s => s.achou.getD SimboloE.b0)
              (goto fun _ => FaseE.restauraTesta2)))
          (branch (fun s => s.bitT)
            (goto fun _ => FaseE.xorTransforma)
            (goto fun _ => FaseE.pulaTransforma)))
    -- 13. o xor da máscara do pivô antigo com a reduzida, e o xor dos valores
    | FaseE.xorTransforma =>
      peek PVE.pivM (fun s b => { s with achou := b })
        (branch (fun s => s.achou == some SimboloE.b1 || s.achou == some SimboloE.b0)
          (pop PVE.pivM (fun s b => { s with achou := b })
            (pop PVE.auxMask (fun s b => { s with bitT := (b == some SimboloE.b1) })
              (push PVE.trabalho (fun s =>
                  simboloDeBit ((s.achou == some SimboloE.b1) != s.bitT))
                  (goto fun _ => FaseE.xorTransforma))))
          (goto fun _ => FaseE.restauraXor2))
    | FaseE.restauraXor2 =>
      peek PVE.trabalho (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.trabalho (fun s b => { s with achou := b })
            (push PVE.pivM (fun s => s.achou.getD SimboloE.b0) (goto fun _ => FaseE.restauraXor2)))
          (peek PVE.pivV (fun s b => { s with achou := b })
            (peek PVE.valRed (fun s b => { s with bitT := (b == some SimboloE.v1) })
              (pop PVE.pivV (fun s b => { s with achou := b })
                (push PVE.pivV (fun s =>
                    simboloDeValor ((s.achou == some SimboloE.v1) != s.bitT))
                  (goto fun _ => FaseE.refillAuxM))))))
    | FaseE.refillAuxM =>
      peek PVE.maskRed (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.maskRed (fun s b => { s with achou := b })
            (push PVE.auxMask (fun s => s.achou.getD SimboloE.b0)
              (push PVE.auxM2 (fun s => s.achou.getD SimboloE.b0)
                (goto fun _ => FaseE.refillAuxM))))
          (goto fun _ => FaseE.refillAuxM2))
    | FaseE.refillAuxM2 =>
      peek PVE.auxM2 (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.auxM2 (fun s b => { s with achou := b })
            (push PVE.maskRed (fun s => s.achou.getD SimboloE.b0)
              (goto fun _ => FaseE.refillAuxM2)))
          (goto fun _ => FaseE.pulaTransforma))
    -- 14. remonta o pivô antigo transformado em pivôs (abaixo do novo): valor, máscara invertida,
    -- ticks, sep
    | FaseE.pulaTransforma =>
      push PVE.pivots (fun _ => SimboloE.sep)
        (peek PVE.ticksBuf (fun s b => { s with achou := b })
          (branch (fun s => s.achou.isSome)
            (pop PVE.ticksBuf (fun s _ => s)
              (push PVE.pivots (fun _ => SimboloE.tick) (goto fun _ => FaseE.pulaTransformaMask)))
            (goto fun _ => FaseE.pulaTransformaMask)))
    | FaseE.pulaTransformaMask =>
      -- a posição inteira precisa sobreviver: depois do primeiro tick (pulaTransforma), drena os
      -- restantes antes de tocar a máscara. [Emenda de 28/11, medida com pivô de índice 2.]
      peek PVE.ticksBuf (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.ticksBuf (fun s _ => s)
            (push PVE.pivots (fun _ => SimboloE.tick) (goto fun _ => FaseE.pulaTransformaMask)))
          (peek PVE.pivM (fun s b => { s with achou := b })
            (branch (fun s => s.achou.isSome)
              (pop PVE.pivM (fun s b => { s with achou := b })
                (push PVE.trabalho (fun s => s.achou.getD SimboloE.b0)
                  (goto fun _ => FaseE.pulaTransformaMask)))
              (goto fun _ => FaseE.pulaTransformaValor))))
    | FaseE.pulaTransformaValor =>
      peek PVE.trabalho (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.trabalho (fun s b => { s with achou := b })
            (push PVE.pivots (fun s => s.achou.getD SimboloE.b0)
              (goto fun _ => FaseE.pulaTransformaValor)))
          (peek PVE.pivV (fun s b => { s with achou := b })
            (branch (fun s => s.achou.isSome)
              (pop PVE.pivV (fun s b => { s with achou := b })
                (push PVE.pivots (fun s => s.achou.getD SimboloE.b0)
                  (goto fun _ => FaseE.pulaTransformaValor)))
              (goto fun _ => FaseE.proximoTransforma))))
    | FaseE.proximoTransforma =>
      goto fun _ => FaseE.leTransforma
    -- 15. os pivôs reconstruídos: ao próximo ciclo da entrada
    | FaseE.transferePivots =>
      goto fun _ => FaseE.insereFinal
    | FaseE.insereFinal =>
      push PVE.pivots (fun _ => SimboloE.sep) (goto fun _ => FaseE.drenaInsereFinal)
    | FaseE.drenaInsereFinal =>
      peek PVE.posQ (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.posQ (fun s _ => s)
            (push PVE.pivots (fun _ => SimboloE.tick) (goto fun _ => FaseE.drenaInsereFinal)))
          (peek PVE.maskRed (fun s b => { s with achou := b })
            (branch (fun s => s.achou.isSome)
              (pop PVE.maskRed (fun s b => { s with achou := b })
                (push PVE.pivots (fun s => s.achou.getD SimboloE.b0)
                  (goto fun _ => FaseE.drenaInsereFinal)))
              (peek PVE.valRed (fun s b => { s with achou := b })
                (branch (fun s => s.achou.isSome)
                  (pop PVE.valRed (fun s b => { s with achou := b })
                    (push PVE.pivots (fun s => s.achou.getD SimboloE.b0)
                      (goto fun _ => FaseE.drenaInsereFinal)))
                  (peek PVE.auxMask (fun s b => { s with achou := b })
                    (branch (fun s => s.achou.isSome)
                      (pop PVE.auxMask (fun s _ => s) (goto fun _ => FaseE.drenaInsereFinal))
                      (goto fun _ => FaseE.leEquacao))))))))

    -- 16. a máscara anulou: a equação é redundante — volta a leEquacao com os pivôs de auxPivots
    | FaseE.descarta =>
      peek PVE.trabalho (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.trabalho (fun s _ => s) (goto fun _ => FaseE.descarta))
          (peek PVE.conta (fun s b => { s with achou := b })
            (branch (fun s => s.achou.isSome)
              (pop PVE.conta (fun s _ => s) (goto fun _ => FaseE.descarta))
              (peek PVE.auxVal (fun s b => { s with achou := b })
                (branch (fun s => s.achou.isSome)
                  (pop PVE.auxVal (fun s _ => s) (goto fun _ => FaseE.descarta))
                  (peek PVE.auxPivots (fun s b => { s with achou := b })
                    (branch (fun s => s.achou.isSome)
                      (pop PVE.auxPivots (fun s b => { s with achou := b })
                        (push PVE.pivots (fun s => s.achou.getD SimboloE.b0)
                          (goto fun _ => FaseE.descarta)))
                      (goto fun _ => FaseE.leEquacao))))))))
    -- 17. a saída: move os pivôs para a pilha de saída
    | FaseE.finaliza =>
      peek PVE.pivots (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.pivots (fun s b => { s with achou := b })
            (push PVE.trabalho (fun s => s.achou.getD SimboloE.b0) (goto fun _ => FaseE.finaliza)))
          (goto fun _ => FaseE.transfereSaida))
    | FaseE.transfereSaida =>
      peek PVE.trabalho (fun s b => { s with achou := b })
        (branch (fun s => s.achou.isSome)
          (pop PVE.trabalho (fun s b => { s with achou := b })
            (push PVE.saida (fun s => s.achou.getD SimboloE.b0) (goto fun _ => FaseE.transfereSaida)))
          halt)

/-- [DEF] O corredor: itera o passo até parar. -/
def correrE (tm : Turing.FinTM2) : tm.Cfg → ℕ → Option tm.Cfg
  | cfg, 0 => some cfg
  | cfg, k + 1 => match Turing.FinTM2.step tm cfg with
    | none => some cfg
    | some c' => correrE tm c' k

/-- [DEF] O veredito da escalonadora: a pilha da saída da configuração parada. -/
def oEscalonadaMaquina (entrada : List SimboloE) (fuel : ℕ) : Option (List SimboloE) :=
  (correrE aEscalonadora (Turing.initList aEscalonadora entrada) fuel).map (fun c => c.stk PVE.saida)

/-- Os espectros da bateria da passagem: a redução, o descarte, a transformação. -/
def e0_bat : Fin 2 → Bool := fun j => decide (j = (0 : Fin 2))
def e01_bat : Fin 2 → Bool := fun j => (decide (j = (0 : Fin 2)) || decide (j = (1 : Fin 2)))
def specRed : Espectro2 2 := [(e0_bat, 1), (e01_bat, 1)]
def specDesc : Espectro2 2 := [(e0_bat, 1), (e0_bat, 1)]
def specTransf : Espectro2 2 := [(e01_bat, 1), (e0_bat, 1)]

/-- Os espectros do caminho SEM xor (a emenda de 27/11): processar x₁=1 com o pivô {x₀,x₁} presente tem o
bit apagado na posição do pivô — a remontagem sem xor, que a bateria original não cobria. -/
def e1_bat : Fin 2 → Bool := fun j => decide (j = (1 : Fin 2))
def specSemXor : Espectro2 2 := [(e01_bat, 1), (e1_bat, 1)]
def specSemXor3 : Espectro2 2 := [(e01_bat, 1), (e1_bat, 1), (e0_bat, 1)]

/-- ★★ **A MEDIDA: A ESCALONADORA DECIDE** — a máquina executada por `decide` bate com o `oEscalonado`
do solver GF(2), em toda a bateria: o trivial, a equação única, a redução, o descarte da redundante, e
a transformação com o xor. -/
theorem a_medida_a_escalonadora_decide :
    (oEscalonadaMaquina (codificaEspectro ([] : Espectro2 1)) 400).map decodificaPivots
      = some ([] : Espectro2 1)
    ∧ (oEscalonadaMaquina (codificaEspectro ([(fun j => decide (j = (0 : Fin 1)), 1)] : Espectro2 1))
        1500).map decodificaPivots
      = some ([(fun j => decide (j = (0 : Fin 1)), 1)] : Espectro2 1)
    ∧ (oEscalonadaMaquina (codificaEspectro specRed) 4000).map decodificaPivots
      = some (oEscalonado specRed)
    ∧ (oEscalonadaMaquina (codificaEspectro specDesc) 4000).map decodificaPivots
      = some (oEscalonado specDesc)
    ∧ (oEscalonadaMaquina (codificaEspectro specTransf) 4000).map decodificaPivots
      = some (oEscalonado specTransf) := by
  decide

/-- ★★ **A MEDIDA DO CAMINHO SEM XOR** (a emenda de 27/11): a máquina emendada bate com o `oEscalonado`
no caminho que a bateria original não cobria — a remontagem do pivô sem redução, com a máscara viva. -/
theorem a_medida_a_escalonadora_decide_semxor :
    (oEscalonadaMaquina (codificaEspectro specSemXor) 8000).map decodificaPivots
      = some (oEscalonado specSemXor)
    ∧ (oEscalonadaMaquina (codificaEspectro specSemXor3) 12000).map decodificaPivots
      = some (oEscalonado specSemXor3) := by
  decide

end TGLExt.AMaquinaDoEscalonado

#print axioms TGLExt.AMaquinaDoEscalonado.a_medida_a_escalonadora_decide


namespace TGLExt.AMaquinaDoEscalonado

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing
open TGLExt.OSolverGF2 TGLExt.AVerificadoraTM2 TGLExt.AMorteEARessurreicao

/-- A máscara `{x₂}` e a máscara `{x₀,x₂}`: a segunda equação reduz ao pivô zero e obriga a
remontagem do pivô de índice 2 com os seus DOIS ticks. -/
def e2_pos : Fin 3 → Bool := fun j => decide (j = 2)
def e02_pos : Fin 3 → Bool := fun j => decide (j = 0) || decide (j = 2)
def specPos2 : Espectro2 3 := [(e2_pos, 1), (e02_pos, 1)]

/-- ★★ **A MEDIDA DA POSIÇÃO INTEIRA** (a emenda de 28/11): a fita final contém os dois ticks do
pivô `{x₂}`, não apenas as equações certas com a posição perdida. -/
theorem a_medida_a_transforma_preserva_dois_ticks :
    oEscalonadaMaquina (codificaEspectro specPos2) 20000 =
      some [SimboloE.v0, SimboloE.b1, SimboloE.b0, SimboloE.b0, SimboloE.sep,
        SimboloE.v1, SimboloE.b0, SimboloE.b0, SimboloE.b1,
        SimboloE.tick, SimboloE.tick, SimboloE.sep]
    ∧ (oEscalonadaMaquina (codificaEspectro specPos2) 20000).map decodificaPivots =
      some (oEscalonado specPos2) := by
  decide

end TGLExt.AMaquinaDoEscalonado

#print axioms TGLExt.AMaquinaDoEscalonado.a_medida_a_transforma_preserva_dois_ticks

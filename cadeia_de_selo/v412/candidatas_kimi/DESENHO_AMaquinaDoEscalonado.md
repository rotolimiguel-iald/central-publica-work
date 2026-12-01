# Desenho da máquina do escalonado (pedra 90) — a especificação das fases

## O objetivo

Realizar `oEscalonado S` numa FinTM2: a máquina lê o espectro da pilha de entrada e deixa os pivôs
anotados na pilha de saída, provado igual ao escalonado do solver GF(2), com a contagem polinomial.

## O alfabeto `SimboloE`

`b0, b1` (os bits), `sep` (o separador de equação), `fim` (o terminador do espectro), `tick` (o unário
das posições).

## As codificações

- `codificaMascara a` — os bits da máscara em ordem (a posição i é a i-ésima célula).
- `codificaEquacao e` — a máscara, o valor, o `sep`.
- `codificaEspectro S` — as equações em sequência, fechadas pelo `fim`.
- `pivNaPilha p q` — o pivô anotado na pilha: `[valor, máscara, posição(ticks), sep]`, o primeiro lido
  do topo.

## As pilhas (`PVE`)

`entrada` (o espectro restante), `trabalho` (a equação corrente), `auxTrab` (o gravador da máscara), `pivots`
(os pivôs anotados), `auxPivots` (os visitados), `auxMask` (a máscara na ordem original), `auxVal` (o
valor corrente), `conta` (a posição corrente em unário).

## As fases (`FaseE`) — a transição por equação

1. `leEquacao`: pop `entrada` → push `trabalho`, até `sep`. No `fim`: `finaliza`. O trabalho fica com
   `[sep, valor, máscara invertida]` no topo.
2. `restauraTrab`: pop `trabalho`: `sep` descartado; o valor → `auxVal`; os bits → `auxMask` (a máscara
   fica na ordem original no topo). Fim do trabalho → `bitPivoTrab`.
3. `bitPivoTrab`: varre `auxMask` → push `auxTrab` (o gravador); por `b0`, um tick na `conta`. No
   primeiro `b1`: a posição = o comprimento da `conta` (os ticks anteriores). Continua a varredura
   (preservando a máscara inteira no gravador). Fim da máscara → restaura `auxTrab` → `auxMask`, move a
   `conta` para `posTrab`, e vai `iniciaReducao`. Sem `b1` nenhum → `descarta`.
4. `iniciaReducao` = `lePivo`: peek `pivots`. Vazio → `decidePivo`. Com pivô: pop o valor → `pivV`, pop a
   máscara → `pivM`, pop os ticks da posição → `conta`, pop o `sep` (descartado). → `testaBit`. (O layout
   do pivô na pilha é `[valor, máscara, ticks, sep]` lido do topo nesta ordem.)
5. `testaBit`: varre `auxMask` → `auxTrab`, consumindo um tick da `conta` por símbolo. Com a `conta`
   esgotada, o peek no topo do `auxMask`: se `b1` → `xorMascara`; se `b0` → `pulaPivo`. Restaura
   `auxTrab` → `auxMask`.
6. `xorMascara`: xor alinhado de `auxMask` com `pivM` → `auxTrab` (e a cópia de `pivM` em `auxPivM` —
   dois empurros por símbolo: um para o xor e um para a cópia); `auxVal := auxVal xor pivV`. Restaura
   `auxTrab` → `auxMask`. → `pulaPivo`.
7. `pulaPivo` (com ou sem xor): remonta o pivô corrente em `auxPivots` com a anotação (o valor de
   `pivV`, a máscara restaurada, os ticks). → `proximoPivo`.
8. `proximoPivo`: de volta a `lePivo`. Esgotados os pivôs → `decidePivo` (com `pivots := auxPivots` na
   ordem restaurada — uma inversão final).
9. `decidePivo`: o bitPivo de `auxMask` (a máscara reduzida) — a varredura com a `conta`. Achou a
   posição q → `inserePivo`. Nenhum bit → `descarta`.
10. `inserePivo`: empilha a equação reduzida com a anotação `[valor(auxVal), máscara, posição(q), sep]`
    no topo de `pivots`, e mantém uma cópia da máscara reduzida em `auxMask` para a transformação. →
    `transformaPivots`.
11. `transformaPivots`: varre `auxPivots` (os pivôs antigos): para cada um, `testaBitTransforma` (o bit
    da máscara dele na posição q): aceso → `xorTransforma` (a máscara dele xor a reduzida; o valor dele
    xor o valor reduzido); apagado → passa. Remonta em `auxPivots2`. Esgotado → restaura a ordem e vai
    `leEquacao` (o próximo da entrada).
12. `descarta`: a equação reduzida não tem pivô (a máscara anulou): descartada — a informação era
    redundante. `pivots := auxPivots` restaurado e vai `leEquacao`.
13. `finaliza`: move os pivôs para a saída sem as anotações (descarta os ticks) e para.

## A correção a provar (o enunciado da pedra)

`decodificaPivots (oEscalonadaMaquina (codificaEspectro S) fuel) = oEscalonado S` — a máquina, dentro do
combustível polinomial, produz o escalonado do solver (espelhando `inserirEscalonado` passo a passo:
reduz a nova, decide o pivô da reduzida, insere e reduz os demais contra ela).

## A contagem

Por equação: a restauração O(n) + o bitPivo O(n) + por pivô O(n) + a transformação O(|pivôs|·n) +
restaurações. Total por equação O(|pivôs| · n) ≤ O(n²). Pelo espectro: O(|S| · n²) — polinomial no
tamanho da entrada, a forma da cota da casa.

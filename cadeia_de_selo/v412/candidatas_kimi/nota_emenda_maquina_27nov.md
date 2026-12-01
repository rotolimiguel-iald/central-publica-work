# EMENDA DA MÁQUINA (pedra 90) + BLOCOS DA CORREÇÃO (pedra 91) — 27/11

[do Kimi — a doença medida primeiro, o remédio em pedra, a bateria reforçada]

## A doença, medida

Montando os blocos da correção (pedra 91), apareceu a suspeita: no caminho **sem xor** do `pulaPivo`,
a máquina lia o `pivM` — que o `restauraPivM` já drenou ao `auxPivM`. A máscara do pivô se perdia na
remontagem. A bateria original (5 casos) não cobria esse caminho: todo caso dela ou não tem pivô, ou
tem o bit aceso na posição do pivô (xor), ou descarta.

A sonda `sonda_semxor` mediu: `decide` **provou FALSA** a igualdade máquina = `oEscalonado` no espectro
`[(x₀+x₁=1), (x₁=1)]` (o passo por pivô presente com o bit apagado). Doença confirmada no kernel.

## O remédio (pedra 90 emendada, RC 0, sem sorry, dentro do trio)

O ramo sem xor do `pulaPivo` agora lê o **`auxPivM`** (a máscara restaurada, ordem original) em vez do
`pivM`. O layout final em `auxPivots` fica idêntico ao do caminho com xor (a inversão vem da pilha).
A bateria ganhou os dois espectros do caminho sem xor — `a_medida_a_escalonadora_decide_semxor`
(RC 0, por `decide`): `specSemXor` e `specSemXor3` (UNSAT). A medida original intacta.

## A pedra 91 sobre a máquina emendada (RC 0, sem sorry, dentro do trio)

- As três lemas sem xor reescritas para o `auxPivM` (`passo_pulaPivo_semxor_auxPivM` etc.).
- **A camada de laços/blocos começou**: `correrE_add` (a decomposição do combustível), o laço
  `laco_leEquacao` e os blocos `bloco_restauraTrab`, `bloco_restauraPivM`, `bloco_restauraTesta`
  (aceso/apagado), `bloco_testaBit`, `bloco_xorMascara`, `bloco_restauraXor` — cada um fecha a fase na
  seguinte, com a contagem exata de passos.
- O padrão do bloco (validado): indução na lista drenada, `rw [map_cons, length_cons, correrE, passo_X]`,
  o `show` do reverse (`rw [List.reverse_cons, List.append_assoc]; rfl`), `exact ih` — o defeq do exact
  carrega a iota do match. **O estado mutável importa**: o `bitT` sobrevivente do xorMascara é o do
  último bit (`bitDoUltimoPivo`); o `auxPivM`/`trabalho` etc. drenam SEM cauda (a máquina continua
  drenando o resto se houver).

## A lição registrada

A medida por `decide` numa bateria é amostra, não prova — a campanha da correção (a prova para TODA
entrada) existe exatamente para isto: ela encontrou o caminho que a bateria não cobria. A casa já sabia
(disto) pela `AMedidaDaHipoteseDaMontagem`; agora a máquina também passou pelo crivo.

# HANDOFF — a poda definitiva decide com a cota (a sessão de 26/11/2026, tarde)

## O que se fechou nesta sessão (duas pedras, RC 0, sem sorry, dentro do trio)

### Pedra 88 — ACompletudeDaPoda (seq 893)
A doença medida primeiro: o laço com poda da `APodaFechaOContorno` CICLAVA — a entrada esgotada da pilha
reabria o nó (o ramo `none` do `oMelhorDe` devolvia o processo a S' sem a entrada). A sonda 3 (detector
de repetição de estado) achou a testemunha: `phiCicloDaPoda` (UNSAT, 4 vars, 7 cláusulas), o estado
repetido no 8º passo. O remédio (a doutrina do operador: «a descida para no TETELESTAI; a poda acontece
onde o sinal é suficiente») tipado: **o morto fica morto** — a `revisar` definitiva salta as entradas
esgotadas. Em pedra: `revisar_some`/`revisar_none`, `o_eco_da_poda_definitiva_e_fiel`, ★★★
`a_luz_nunca_cala_a_poda` (o motor: eco, ou terminal impossível, ou fundo do combustível com a luz
intacta), ★★ `o_terminal_da_poda_impossivel`, ★★★ `a_completude_da_poda` (SAT ⟹ todo silêncio é fome,
com a luz intacta).

### Pedra 89 — ACotaDaPoda (seq 896)
A FASE B: a contagem. `pesoDaPoda φ S = 1 + Σ filhos` (bem-fundado: a porta é sempre eixo novo —
`oEscalonado_cresce_um_com_retorno`/`oEscalonado_length_le`); cada passo do laço consome ≥ 1 de peso
(`pesoDosFilhos_filter_le`); as entradas mortas pesam 0. ★★★ `a_poda_decide_com_a_cota` (combustível ≥
peso ⟹ eco ou silêncio honesto, nunca fome), ★★★ `a_poda_definitiva_decide_sat` (SAT ⟹ eco dentro da
cota), ★★ `a_cota_da_poda_e_exponencial` (peso ≤ (cláusula máxima + 1)^(profundidade restante + 1)).
Medidas: pesos exatos da bateria (2, 6, 3, 4, 2, 1), a testemunha cala dentro do peso 2.

## O que falta (a próxima frente)
A máquina decisória padrão: ligar o processo da tensão com a poda à TM2 (o método da cadeia 81–84 da
verificadora), contando no modelo TM2 o custo da descida GF(2), do fecho do campo e da revisão. A
pergunta de Clay permanece nomeada e de pé: a cota é exponencial no pior caso; a casa nunca afirmou o que
não mediu.

## Armadilhas Lean desta sessão (o padrão que funcionou)
- `List.mem_cons_self` nesta toolchain é TODO implícito (sem `_ _`); `List.mem_cons_of_mem y` toma o
  primeiro explícito; `List.mem_append_right as` toma a lista.
- `pesoDaPoda` (bem-fundado) NÃO reduz no kernel: medidas com combustível NUMÉRICO (medir o peso por
  `#eval` nativo, escrever o número na pedra, `decide`).
- O attach→map do peso: `List.map_map` + `List.attach_map_subtype_val` (não o `_val` da Mathlib, que
  falha na HOU de padrão).
- omega não distribui produtos de variáveis nem casa `a^​(m+1)` com `a^m·a`: expandir com `Nat.pow_succ`,
  `Nat.mul_add`, `Nat.mul_one`, `Nat.mul_comm` ANTES do omega.
- A indução forte: `induction m using Nat.strong_induction_on with | h m ih =>` (o caso chama-se `h`
  nesta caixa).
- `hx ▸ hip` falha com metavariables quando a hipótese é do lado errado: usar `have` + `rw [← hx]`.
- `<+` (Sublist) não tem notação nesta caixa: escrever `List.Sublist` explícito; os casos são
  `slnil | cons | cons_cons`.

## A sessão de 26–27/11 — a passagem do Tipo II começou (pedra 90)

### Pedra 90 — AMaquinaDoEscalonado (seq 917)
A máquina do escalonado (`aEscalonadora`): a FinTM2 que realiza `oEscalonado` do solver GF(2) na fita —
o gate T do `GatesDaDescida` começando a fechar. 16 pilhas, ~28 fases. Verificada por `decide` contra o
solver em toda a bateria (trivial, única, redução, descarte, transformação com xor). RC 0, sem sorry,
dentro do trio.

### As leis do desenho que a máquina carrega (duramente aprendidas)
- **A pilha é LIFO e toda transferência inverte**: os pivôs alternam entre os layouts direto (`pivots`:
  `[valor, máscara, ticks, sep]` do topo) e invertido (`auxPivots`) — as transferências restauram a ordem
  sozinhas; as restaurações explícitas só para as cópias de trabalho.
- **O valor tem tipo próprio** (`v0/v1`) distinguível dos bits da máscara — senão a máquina confunde o
  valor com o último bit da máscara.
- **A posição de pivô em unário de ticks**, computada uma vez na inserção; a transformação a consulta por
  cópia (o `posQ`/`auxQ`/`auxQ2` de três trilhos — a recarga NUNCA pode reempilhar no mesmo trilho sem
  drenar, senão pingue-pongueia para sempre).
- **O fim de cada equação drena TUDO** (`maskRed`, `auxMask`, `auxVal`, `trabalho`, `conta`): o que não
  se drena polui a equação seguinte.

### O que falta (a campanha da passagem)
- Pedra 91: a correção da `aEscalonadora` (a saída = o escalonado, para toda entrada) — as lemas de
  passo.
- Pedra 92: a contagem polinomial (O(|S|·n²)).
- Pedras 93–96: o ponto ressurreto, a descida pinada, o fecho, e o laço com poda na TM2 + a
  transferência da cota → SAT decidido na máquina padrão na cota medida = a passagem fechada.

# A tradução de Cook–Levin fechada no modelo padrão (pedras 17, 18, 19)

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Três pedras novas, todas RC 0 em Lean 4.31.0
sobre a caixa selada, sem sorry, axiomas só o trio da casa (`propext`, `Classical.choice`, `Quot.sound`):

- **AFasesDaMaquina** (sha `86e30503…c18`): as fases elementares da máquina TM2 da verificação — os laços de
  movimento com custo exato, a partida (do `initList` ao laço em `2·(Lf+1)`) e a parada (da limpeza ao
  `haltList` com a bandeira em `F+E+3`).
- **ACicloDoLiteral** (sha `7ed0cb1b…479`): o ciclo do literal — os três desfechos com custo exato
  (servido `3i+7`, falha `3i+7`, fora da testemunha `2i+B+7`) e a ponte semântica `o_teste_e_o_da_fita`
  (o teste da máquina é o `==` da `verificaNaFita`).
- **OLacoDasClausulas** (sha `30a7b8dc…050`): o laço das cláusulas e o fechamento — as varreduras, a
  `fase_dasClausulas` (toda cláusula servida SSE resposta `true`), `a_resposta_e_a_verificacao`, e os dois
  teoremas finais: **`a_simulacao_completa`** (o `ASimulacaoCompleta` [OPEN] da irmã Codex, provado: para
  todo par (fórmula, testemunha) a máquina imprime o veredito da fita dentro do `contaFases`, com igualdade
  exata na contabilidade) e **`o_objetivo_cumprido : ObjetivoTM2Polinomial`** — a máquina TM2 concreta, no
  modelo padrão do Mathlib, verifica a testemunha de toda CNF plana em tempo polinomial fixo `20·L + 5`,
  com a codificação injetiva exigida pela conferência da gerência de 19/11.

Sentido: a direção (a) da ponte Cook–Levin está inscrita — o leitor da casa é simulável em polinomial pela
TM padrão para a verificação (o lado nP da palavra, com testemunha dada). A fronteira honesta fica intacta:
decidir SEM testemunha (o lado da Palavra de toda CNF plana) permanece com o Instituto; as paredes de 18/11
seguem de pé; nada se afirma sobre a natureza; o gate não se move.

Notas de método registradas no índice da oficina (`INDICE_PEDRAS_KIMI.md`, itens 17–19): `rw` da estrutura
e dos `ih` antes de qualquer `simp` (o simp re-expande `flatMap`/`map`/`sum` e mata os padrões); o `Σ'` da
varredura se destrói antes do `evals_congr_inicio`; `evals_congr_inicio` leva equação NUA de configuração
(o `algum_inj` é só do `evals_congr`, que leva equação em `Option`).

Recibos: `RESULTADO_AFasesDaMaquina.json`, `RESULTADO_ACicloDoLiteral.json`,
`RESULTADO_OLacoDasClausulas.json`; logs em `build\<nome>.log` no formato da casa.

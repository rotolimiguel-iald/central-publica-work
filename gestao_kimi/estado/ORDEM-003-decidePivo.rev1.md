---
id: ORDEM-003
estado: NOVA
acao: fechar_ramos_decide_pivo
modulo: ACorrecaoDaEscalonadora
titulo: Fechar os dois ramos de decidePivo — inserção da forma reduzida e descarte
revisao: 1
---

# ORDEM 003 — os dois ramos de decidePivo: some com inserção, none com descarte

A ORDEM-002 foi aceita: `ciclo_da_transformacao`, `transformaPivo`, `custoCicloTransforma` e
`estadoDoCicloTransforma` estão provados, com recibo `rc=0`, `sorry=false`, `axiomas_novos=false`.
A linha de base da fonte é sha256
`84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e`, lida do recibo mais recente
(`RESULTADO_ACorrecaoDaEscalonadora.json`, sha256
`865c049a6a405ce69ac58edbbf162909db3a87035e232ebc7a8bb7b536ab4248`). Não refaça nada do que já
está aceito.

## Objetivo

Fechar na `ACorrecaoDaEscalonadora.lean` os DOIS ramos da decisão do pivô novo, cobrindo a varredura
completa do `decidePivo` e o seu desfecho, reutilizando obrigatoriamente:

- `ciclo_da_transformacao` (ORDEM-002, já aceito);
- `bitPivo_da_primeira_posicao_acesa` e `bitPivo_de_nenhuma_posicao_acesa`;
- `bloco_restauraDecide`;
- `bloco_drenaInsereFinal`;
- `bloco_descarta`.

### 1. Ramo `some q` — inserção da forma reduzida

Quando a varredura encontra a primeira posição acesa, identifique o pivô novo por
`bitPivo_da_primeira_posicao_acesa`, restaure os bits varridos com `bloco_restauraDecide` e feche o
ramo com `bloco_drenaInsereFinal`, drenando as anotações de posição e inserindo a forma reduzida da
equação na fita de pivôs. A forma inserida é a produzida pela composição já aceita em
`ciclo_da_transformacao`, isto é, a equação depois da redução por todos os pivôs antigos. Exigências:

- a inserção respeita a semântica de `TGLExt.OSolverGF2.inserirEscalonado` no ramo em que o pivô
  existe;
- os pivôs antigos já presentes são preservados, na ordem e com as suas posições;
- as testemunhas (ticks de posição, máscaras e valores drenados) terminam exatamente nos lugares
  previstos pelos blocos, sem perda nem duplicação.

### 2. Ramo `none` — descarte

Quando nenhuma posição está acesa, identifique a ausência de pivô por
`bitPivo_de_nenhuma_posicao_acesa` e feche o ramo com `bloco_descarta`, descartando a equação
corrente. Exigências:

- nenhuma forma é inserida neste ramo;
- os pivôs antigos e as testemunhas são preservados conforme o invariante dos blocos aceitos;
- o custo contado é o do caminho efetivamente percorrido, sem passo fantasma.

### 3. Condições gerais

- Não introduza hipóteses novas escondidas: nada de existência de luz, consistência, alcance ou
  não-vacuidade além do que os próprios ramos fornecem.
- Não altere o que está aceito: ORDEM-001, ORDEM-002, os blocos e lemas citados permanecem
  intocados; esta ordem somente acrescenta.
- Sem `sorry`, sem `admit`, sem axioma, `opaque` ou `unsafe` novos.

## Integração com o executor

Esta ação é nova. Antes de executar qualquer coisa, registre `fechar_ramos_decide_pivo` em
`ACTION_SPECS`, com:

- módulo `ACorrecaoDaEscalonadora`;
- os teoremas esperados dos dois ramos (ramo `some` com inserção da forma reduzida; ramo `none` com
  descarte);
- referências semânticas: `ciclo_da_transformacao`, `bitPivo_da_primeira_posicao_acesa`,
  `bitPivo_de_nenhuma_posicao_acesa`, `bloco_restauraDecide`, `bloco_drenaInsereFinal`,
  `bloco_descarta` e `TGLExt.OSolverGF2.inserirEscalonado`;
- a linha de base sha256 `84d0af6ed329bd2f228a62ebf368f32ab6bdf45975f191785efd37b196d1822e`.

Estenda os testes para cobrir a ação nova, ordem inválida, não repetição após reinício e trava. Não
execute nada antes de o catálogo reconhecer a ação e o teste passar.

## Recibo e limite

Compile somente com `python compilar_pedra.py ACorrecaoDaEscalonadora`. Entregue fonte, recibo e log
com `rc=0`, `sorry: false`, `axiomas_novos: false`. Se não fechar, entregue a sonda mínima, o erro
integral e o estado exato como BLOQUEIO, sem `sorry` e sem axioma novo.

Limite: não avance automaticamente para a correção de topo, a cota da escalonadora ou a pedra 92. O
próximo passo é ordem do Kimi depois de aceitar estes dois ramos.

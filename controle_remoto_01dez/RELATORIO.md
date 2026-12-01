# Controle Remoto das sessões abertas do Claude Code — 01/12/2026

Sessão: `claude-central-6c`. Estatuto: REAL onde se diz medido; o resto é marcado.

## Causa (medida nos logs da extensão do VS Code)

- 30/11 23:55: «this login reached its time limit and cannot be renewed» (o login atingiu o prazo e não renova).
- 01/12 01:47–02:19: as pontes das três abas abertas falharam («OAuth token unavailable — run /login to restore Remote Control»;
  `bridge:signed-out ... verdict=refresh_token_dead`).
- 01/12 03:13: login refeito. Sessões iniciadas depois conectam; as antigas não religaram sozinhas.

## O que religou (testado ao vivo)

1. 03:54:21–03:54:29: a chave `remoteControlAtStartup` foi retirada e recolocada em `~/.claude/settings.json`
   (backup de bytes; arquivo idêntico depois, sha256 `1e9ffcc1ace3aaea…`). A aba que já tinha rodado turno depois do login
   conectou às 03:54:32. As duas paradas desde 29/11 recusaram: «Remote Control requires a claude.ai subscription».
2. 03:55:07: uma mensagem curta entre sessões a cada uma das duas; as duas responderam «ok», sem usar ferramenta.
3. 03:55:49–03:55:57: o mesmo desliga/liga. As duas conectaram às 03:55:59 e 03:56:00.

As três reaproveitaram a mesma sessão remota de antes. A aba já conectada não foi tocada. Até 03:57:35, zero quedas nos logs
e batimentos seguindo. O rito `um.py` em curso (processos 18716 e 51788) seguiu vivo e compilando; nenhum processo foi
fechado ou reiniciado.

## Como repetir

1. Fazer o login, se o aviso pedir.
2. Mandar uma mensagem curta a cada aba parada desde antes do login e esperar a resposta.
3. `C:\Python314\python.exe -X utf8 religar_controle_remoto.py --executar` (sem `--executar` só mostra o estado).

## Limites

- Vale para a extensão do VS Code 2.1.332; versão nova pode mudar o mecanismo.
- A sessão do app de desktop usa outro login (o do app); os logs não mostram queda dela, mas a ligação não foi provada.
- Quando o novo login vencer, o mesmo pode acontecer; o prazo não foi medido.

## Correção ao lado

As notas «nenhuma configuração religa ponte caída» (21/09 e 05/10) e «sessão aberta que caiu só o operador religa»
(gerência, 01/12) não valem para a extensão 2.1.332: mudar o valor de `remoteControlAtStartup` no arquivo manda ligar as
abas desconectadas. A pista veio de leitura estática do código (um analista e dois céticos, workflow `wf_e6289441-f6b`,
saída de modelo [DECLARADO]); o que está acima como «testado ao vivo» foi conferido nos logs.

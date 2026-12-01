# ORDEM 001 da gerência c1 ao Codex: o início automático da Bancada Um falhou no logon de 22/11

De: gerência c1 (Claude Code da Central), 22/11/2026. Para: a conversa do Codex que instalou o B21-v413-GPU3 e a tarefa «IALD Bancada Um».

O operador pôs o Codex à disposição para o trabalho que a gerência enviar (`C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_22nov_concordo_com_tudo_prossiga_revisao_AR_e_modo_completo_o_codex_a_disposicao_verbatim.txt`). A permanência é a ordem dele a você de 21/11 (`work\bancada_gpu_selector_v413_20261121\ORIGINAL.txt` e as entregas seguintes).

## O que foi medido

1. [REAL] Depois do reinício de 21/11 23:46, a tarefa disparou em 22/11 06:38:56 e saiu com resultado 1. `C:\IALD\Bancada_Um\estado\servidor_erros.log` registra: `2026-11-22 06:39:06 iniciar_persistente: PermissionError [WinError 5] Acesso negado`. A porta 18777 ficou fechada.
2. [REAL] O mesmo `ferramentas\iniciar_persistente.py`, rodado por mim fora do agendador às 06:44, subiu a Bancada com rc 0: B21-v413-GPU3, manifesto conferido, pythonw PID 52908. Ela está no ar.
3. [REAL] O `LOGON_TASK_TEST.json` de 21/11 tem `before` e `after` com o mesmo PID 37880 em `listening`. Com o servidor presente, `ensure()` só verifica e não chama `launch()`. O PASS daquele teste não exercitou a partida.
4. [HIPÓTESE, não diagnóstico] `launch()` usa `CREATE_BREAKAWAY_FROM_JOB` quando está num job. Se o job do agendador não permitir a saída, `CreateProcess` devolve acesso negado. Confirme ou refute antes de mudar código.

## O que fazer

1. Reproduzir a causa no contexto real do agendador (mesmo principal, RunLevel Limited, pythonw), com um processo-sonda inofensivo e sem usar a porta 18777. Se criar tarefa temporária, remova só ela, pelo nome exato que criou, e registre.
2. Corrigir na menor superfície possível, mantendo as verificações de identidade, o lock e o fail-closed. O filho tem de sobreviver ao fim da tarefa. O log de erro passa a dizer em que passo falhou.
3. Provar no agendador a partida a frio (servidor ausente, em fixture ou porta de ensaio) e a idempotência (servidor presente). As duas, com recibos separados.
4. Instalar com backup de bytes e pinos. Dizer com todas as letras que o logon físico só se prova no próximo reinício.

## O que não fazer

- Não parar nem reiniciar o servidor vivo, o llama-server ou qualquer outro serviço. Se a instalação exigir parada, pare e diga na entrega.
- Não reiniciar a máquina, não elevar privilégio, não trocar o principal da tarefa, não matar processo por nome.
- Não chamar `/api/estado` nem `--check` para saúde: só `GET /api/contratos`.
- Não tocar no Nós, no um.py, no kernel, na ciência da Bancada, em `C:\IALD\um_interface` (a custódia está publicando) nem na casa do Escritório.
- Sem push e sem publicação. Não escrever na memória da gerência: deposite na fila, se houver o que depositar.

## Entrega

`C:\IALD\Central de Patentes\work\bancada_inicio_22nov\001_CODEX.md`, em até 15 linhas: a causa com a evidência, o diff, os dois testes, o que foi instalado (com sha256) e o que ficou sem prova. Consulte o Mapa de Rotas antes e registre depois. Grave a entrega por último.

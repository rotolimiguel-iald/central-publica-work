# Integração da Bancada no Windows

## Entrega ao parent

O destino de `iniciar_persistente.py` é `C:\IALD\Bancada_Um\ferramentas\iniciar_persistente.py`. Incluir o script no plano operacional de instalação permite validar seus bytes também no registro da tarefa. Ele fica fora dos pinos científicos. O seletor, a política por fórmula e lote e as DLLs residem em disco. O processo lê esses dados quando inicia em modo normal, com a frequência da placa gerida pelo driver.

## Plano da transação

`deploy_bancada.py` recebe a operação `apply` ou `recover`, o caminho do plano dentro de W e o SHA-256 desse plano aprovado na revisão. Usar Python 3.14. Manter o plano e os helpers revisados disponíveis até encerrar a transação. O JSON contém uma lista `files` com estes campos por destino.

| Campo | Conteúdo |
|---|---|
| `source` | Caminho do candidato em W, absoluto ou relativo a W. |
| `destination` | Caminho de produção absoluto ou relativo a `C:\IALD\Bancada_Um`. |
| `before` | SHA-256 dos bytes em produção, ou `null` para arquivo novo. |
| `after` | SHA-256 dos bytes revisados do candidato. |

Incluir os arquivos da Bancada, os auxiliares operacionais aplicáveis e a linha de `canonical_contracts.json` preparada pelo parent. O helper instala o manifesto por último. A transação espera `B21-v413-20261121-R1` na entrada e `B21-v413-GPU1` na saída e confere os pinos do programa e do selo. A instalação de recursos do app/JEV pertence à transação própria do app.

## Manutenção e recuperação

O deploy e o lançador usam a mesma trava de arquivo, liberada pelo Windows ao terminar o processo. A intenção durável em `estado\sat_instalacao_pendente.json` impede autostart durante troca incompleta. Cada original alterado recebe backup de bytes ao lado. O helper confere o processo da porta, fecha a admissão pelo POST de manutenção e aguarda a drenagem pelo GET de atividades. Só encerra a identidade verificada com a porta vinculada e com um handle do processo aberto.

Em falha, o bloco `finally` reconcilia o processo e os pinos. Se a linha de base continua íntegra no processo original com a admissão aberta, a recuperação confirma o listener e encerra mantendo o PID. Se esse processo já entrou em quiescência, a recuperação acompanha a drenagem por GET. Se o candidato recebeu a porta, a recuperação drena o candidato, restaura os bytes e religa a linha de base. A intenção fica para `recover` se houver trabalho ativo além do prazo, perda de identidade ou queda do controlador. O encerramento arquiva a intenção, o resultado, a identidade do processo e as referências do contrato. O teste funcional da integração é etapa posterior do parent.

O atalho legado e `reiniciar_servidor.py` têm caminhos próprios de criação de processo. Durante a janela, usar exclusivamente o lançador controlado. Para garantir exclusão também em partidas manuais simultâneas fora da janela, o atalho precisa encaminhar a partida ao mesmo lançador. Um processo já em subida ou um dono desconhecido da porta impede uma segunda partida pelo helper.

## Registro da tarefa

Após instalar o lançador, `registrar_logon.ps1` recebe `-LauncherSha256` com o pino revisado e usa a conta interativa local de rotol. A tarefa única `IALD Bancada Um` chama o `pythonw.exe` existente ao logon, com privilégio limitado e `IgnoreNew`. Preserva em `scheduler_receipts` o XML de uma tarefa homônima já existente, reutiliza a definição equivalente e recusa divergência. O registro usa criação exclusiva. A saída do servidor continua em `estado\servidor.log` e `estado\servidor_erros.log`.

O gatilho cobre a entrada de rotol após o boot. O diagnóstico e a preparação dos scripts tiveram validação estática. A instalação, o teste de recuperação e a observação de um logon real são etapas distintas.

O registro cria a tarefa desabilitada e marca a tentativa no campo Source. Antes de habilitar, relê caminho, XML integral, SID, ação e estado desabilitado. Após habilitar, relê a definição efetiva. Os recibos em `scheduler_receipts` identificam a tentativa e a etapa que requer reconciliação se a leitura ou a ativação falhar.

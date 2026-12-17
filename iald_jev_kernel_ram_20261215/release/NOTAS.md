# JEV e índice Lean em RAM · instalador do piloto

[REAL] Unidade F9.APP_JEV_RAM_20261215. ACOM project e check na revisão 2, sem transição. A entrega contém código e ensaios. O plano final e a ativação ficam com o integrador.

| Artefato | SHA-256 |
|---|---|
| wallet_install.py | 00dedea7c6c5328418f692f0e0d53e17ebc3f93d06f570b9b54d99f4ab92a8e3 |
| test_infra.py | f67b7d9b1404601b9d44a953dc4d9f99fbc534eb56fb2ed4f291fdb4a468af5e |
| TESTS.json | 0037ea195cd1b82eef87d37d579d72c7840696847d7c5375fa7bc8350e5d090f |

## Base conferida

O instalador combina os valores after da RC14 e os cinco destinos de iald_carteira_jev_20261215/release/PLAN.json. Confere o recibo INSTALLED.json anterior, a mesma identidade científica, os valores before em comum, o instalador anterior, o motor R13, a transação, a manutenção e o verificador R4. O arquivo iald_retrieval.py não estava nos dois planos. Seu hash medido na produção está em lineage no recibo.

A lista permitida em stage é iald_science_snapshot.py, iald_kernel.py, iald_web_server.py e iald_retrieval.py. Apenas arquivos existentes com bytes diferentes compõem o delta. Ausência no estágio preserva o módulo. O check relê o estágio e rejeita divergência. O preflight do operador confere a base completa e a inatividade.

## Comandos no PowerShell do integrador

~~~powershell
Set-Location -LiteralPath 'C:\IALD\Central de Patentes\work\iald_jev_kernel_ram_20261215\release'
$python = 'C:\Python314\python.exe'
& $python -I -B -X utf8 .\test_infra.py
& $python -I -B -X utf8 .\wallet_install.py plan
& $python -I -B -X utf8 .\wallet_install.py check
~~~

O comando plan cria PLAN.json uma única vez. O check é estático. Revisão independente deve fornecer JSON com verdict igual a PASS, reviewer preenchido e plan_sha256 medido. Somente o integrador executa a sequência seguinte, com referência e autorização vigentes. Ajustar o caminho do parecer real. Conferir cada resultado antes de avançar.

~~~powershell
$review = (Resolve-Path -LiteralPath '..\review\REVIEW.json').Path
$go = (Get-FileHash -LiteralPath '.\PLAN.json' -Algorithm SHA256).Hash.ToLowerInvariant()
$approved = (Get-FileHash -LiteralPath $review -Algorithm SHA256).Hash.ToLowerInvariant()
& $python -I -B -X utf8 .\wallet_install.py preflight
if ($LASTEXITCODE -ne 0) { throw 'Preflight recusado' }
& $python -I -B -X utf8 .\wallet_install.py apply --go $go --review $review --review-sha256 $approved
~~~

## Proteções e interpretação

A identidade de quem revisou requer conferência externa ao instalador. O parecer deve corresponder ao novo plano e ao instalador desta pasta. A tolerância é de 240 segundos para cada inicialização, inclusive na recuperação. O supervisor precisa conservar PID e instante de criação. O novo filho precisa ter PID diferente, responder localmente e produzir um registro R4 novo com as rotas e os sete hashes esperados na base combinada.

O modo de leitura da carteira, o resumo financeiro wallet-jev-v2, a recusa de estados desconhecidos e pendências, a repetição das verificações sob trava antes da parada, os backups de bytes e a restauração condicional do código seguem o instalador anterior. O resumo atual é comparado ao início desta própria janela. O resumo da instalação anterior serve só para verificar a coerência do recibo histórico. Nunca restaurar banco, liquidar chamadas ou reenviar pedidos pelo instalador.

INSTALL_INTENT, FROZEN, BYTES, AFTER e INSTALLED documentam as fases. Divergência financeira, atividade ou perda de identidade impedem sucesso e podem impedir a reversão automática. Verificar ABORTED, UNVERIFIED, ROLLBACK ou RECOVERY_PENDING antes de qualquer nova operação. Não repetir apply automaticamente.

[REAL] 55 verificações sintéticas. O ensaio releu o recibo R4 histórico por hash. Para o novo startup, usou processo fictício, o próprio verificador R4 e sete pinos simulados. A troca e a reversão ocorreram em pasta temporária de release. O teste não depende de stage e não grava PLAN.json.

[OPEN] O registro R4 cobre o servidor e o módulo de snapshot, entre outros. O carregamento de iald_kernel.py e iald_retrieval.py em memória não é atestado por esse registro. A pré-carga, a duração real, o uso de RAM, o desempenho do JEV e a preservação financeira real exigem evidências próprias da execução autorizada.

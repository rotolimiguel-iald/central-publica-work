# ORDEM 001 — entrega Codex, 22/11/2026
[REAL] Causa reproduzida: job do Agendador com flags=0 recusa CREATE_BREAKAWAY_FROM_JOB (WinError5); sem essa flag, o filho sobrevive ao fim da tarefa (DIAGNOSIS.json).
Sonda com o mesmo principal, RunLevel Limited e pythonw -I -B; nenhuma elevação, reboot ou reinício de serviço.
Diff: PATCH.diff. Breakaway condicionado à política; kill-on-close sem saída permitida recusa. Lock/identidade preservados; log com etapa; saúde do logon só GET /api/contratos.
Partida a frio: COLD_TEST.json PASS, ausente→PID3960, rc0; filho vivo 28.37s depois do lançador/tarefa terminados.
Idempotência: IDEMPOTENCE_TEST.json PASS, mesmo PID/criação, uma única partida; filho vivo 27.12s após o segundo lançador terminar.
Revisão independente: review/REVIEW_R2.json PASS; negativos R1 do instalador corrigidos antes da instalação; resíduo LOW ctypes explícito no parecer.
Instalado somente: C:/IALD/Bancada_Um/ferramentas/iniciar_persistente.py.
SHA256 instalado: 8290aa36c033c2b48533a55ade86ad67ac1f4d67e3fd6aa69335c051fcf5f26c.
Backup byte a byte: C:/IALD/Bancada_Um/ferramentas/iniciar_persistente.py.bak_20261122_071725; SHA256 1891aec118e7d1bb0f603ef32dd6e8a0b11ea60bed06d05aed8f0d8cffa8cfa9.
Produção preservada: PID52908, B21-v413-GPU3, manifesto e servidor iguais; tarefa original inalterada. LastTaskResult=1 continua sendo o registro histórico do logon falho.
Limpeza: somente Sonda 40496718 e Fixture 40496718 removidas; nenhum filho de ensaio restante (CLEANUP_VERIFIED.json).
Mapa registrado e memória depositada na fila, sem escrever no índice da gerência (ROUTE_REGISTERED.json e DEPOSIT_RECEIPT.json).
[OPEN] O logon físico só se prova no próximo reinício. Os testes foram isolados na porta48777; não provam sobrevivência ilimitada ou outros encadeamentos de jobs.
Recibo técnico completo: TECHNICAL_DELIVERY.json; aceite independente: MISSION_ACCEPT.json.

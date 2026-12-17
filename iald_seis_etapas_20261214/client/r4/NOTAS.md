# Cliente R4 · R02

[REAL] Subtarefa client da unidade F9.APP_SEIS_ETAPAS_20261214. Consulta project da referência compartilhada na revisão 9, lease correspondente a CLAIM_client.json. Preflight informado pelo integrador [DECLARADO]. Parecer e ensaio de origem em review/REVIEW_R3.json e review/tests/review_client_r3.mjs.

## Integração

Usar somente [iald.js](iald.js) com [READY.json revisão 2](READY.json) em app/iald.js. O sinal foi emitido antes da bateria e conserva o campo tests=PENDING daquela hora. O resultado posterior está em [MANIFESTO.json](MANIFESTO.json). Nenhuma mudança em módulos de transporte, CSS, servidor ou RC3.

| Arquivo | SHA-256 |
|---|---|
| RC3 integrada e cópia R3 | f1d8ec7a56247b907ce65d84cc322f902fb302b8cfc188eaf4a81667e70fe6cd |
| R4 para integrar | 7a4667771960d2ba37d1a8d719e80935feb53094cbb699c4ff192764bc3c2a78 |

## Comportamento observado

[REAL] A falha do plano ou bloco sem ID e com attempted=false encerra a transferência local. O botão “Cancelar transferência” também fica acessível nessa etapa. O cliente relê a conta, geração, conversa, criação e request_id antes de decidir. O estado wire_stopped protege a retomada enquanto o histórico é gravado. delivered confirma a persistência antes de remover a pendência e o corpo local. Sem ACK ou cancelamento remoto de tarefa inexistente. Se a gravação falha, a intenção permanece para concluir apenas a gravação.

[REAL] O registro de tentativa do POST final vem antes da chamada. A perda de resposta ou 404 isolado mantém essa intenção pendente. A recuperação consulta a mesma identidade e a conversa pode ficar bloqueada enquanto o estado for incerto. Cancelamento remoto aguarda um ID confirmado. As recusas explícitas 403 e 410 continuam terminais. Tarefa admitida preserva o ACK normal.

| Caso no Chrome até a recarga | Planos | Blocos | POST final | GET por ID | ACK | Pendências |
|---|---:|---:|---:|---:|---:|---:|
| Falha no plano | 1 | 0 | 0 | 0 | 0 | 0 |
| Falha no bloco | 1 | 1 | 0 | 0 | 0 | 0 |
| Recarga no plano | 1 | 0 | 0 | 0 | 0 | 0 |
| Recarga no bloco | 1 | 1 | 0 | 0 | 0 | 0 |
| Cancelamento no plano | 1 | 0 | 0 | 0 | 0 | 0 |
| Cancelamento no bloco | 1 | 1 | 0 | 0 | 0 | 0 |
| Recusa 403 | 1 | 1 | 0 | 0 | 0 | 0 |
| Recusa 410 | 1 | 1 | 1 | 0 | 0 | 0 |
| Resposta final perdida | 1 | 1 | 1 | 1 | 0 | 1 |
| 404 final isolado | 1 | 1 | 1 | 1 | 0 | 1 |

O quadro termina antes da nova intenção humana. Os casos encerrados liberaram novo envio na mesma conversa. Ver [transferência interrompida](02-transfer-blockReload.png) e [cancelamento](02-transfer-planCancel.png).

## Evidências sintéticas

- [Ensaio adaptado do parecer](reference_r4.mjs) e [recibo](reference-02.json). A expectativa de reproduzir o bloqueio foi substituída por uma gravação, zero pendências locais e liberação da conversa nos casos anteriores ao despacho.
- [Controlador](wire_r4.mjs) e [recibo](wire-02.json) com 173 verificações. O estimador usa relógio fixo e perfil simulado, com falhas injetadas por etapa. Inclui recarga com cancelamento antigo e novo, falha ao salvar, troca de conta, tentativa concorrente, registro substituído e confirmação atrasada. [Repetição sem Web Locks](wire-03.json) produziu bytes idênticos. Trata-se da mesma bateria.
- [Navegador](qa.cjs) e [recibo](results-02.json) com 200 verificações e 14 capturas em Chrome 158.0.8127.38. Interceptação local de todas as rotas. Nos seis casos de interrupção de plano ou bloco, a tela mostrou uma só mensagem humana e o histórico conservou um aviso. A verificação controlou o clique e a recarga com a requisição ainda aberta.
- [Primeiro resultado](results-01.json) preservado. A revisão 1 passou nos casos de perda e recarga. Falhou ao procurar o botão de parada durante o plano porque apenas tarefas já admitidas tinham esse controle. A revisão 2 habilitou o cancelamento local e passou no mesmo ensaio. READY-01.json e iald.js.bak_01 são históricos e não entram na integração.

Reprodução local com Node v24.14.0, Chrome e Playwright local indicado por PLAYWRIGHT_LIB. Executar em client/r4 com identificador inédito.

~~~powershell
$env:TEMP = (Get-Location).Path
$env:TMP = $env:TEMP
$env:RUN_ID = [guid]::NewGuid().ToString('N')
node .\reference_r4.mjs
node .\wire_r4.mjs
node .\qa.cjs
~~~

[OPEN] A serialização entre abas usa Web Locks quando disponível. Os ensaios sem esse recurso cobrem intercalações determinísticas e não demonstram exclusão atômica geral entre processos. Sem servidor real, dispositivos físicos, chamadas de provedor, publicação ou revisão independente desta cópia.

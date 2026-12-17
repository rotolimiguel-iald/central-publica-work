# Cliente R3 do piloto IALD

[REAL] Subtarefa client da unidade F9.APP_SEIS_ETAPAS_20261214. Leitura project da referência compartilhada SESSION_REFERENCE.json, revisão 9, com lease correspondente ao CLAIM_client.json. Preflight do integrador [DECLARADO]. Sem transição, revisão independente, instalação ou publicação nesta entrega.

## Integração

Usar apenas [iald.js](iald.js) desta pasta no lugar de app/iald.js da RC2 integrada. Conferir o SHA-256 de origem antes da troca. Manter CSS e módulos integrados. O restante desta pasta é documentação e teste. Replicação e distribuição ficam com o integrador.

| Arquivo | SHA-256 medido |
|---|---|
| rc2/stage/app/iald.js | 6dfd41a2ad852d54af7292c8c95a9c64e055e21e5ab460b951d2872b1202cb9c |
| client/r3/iald.js | f1d8ec7a56247b907ce65d84cc322f902fb302b8cfc188eaf4a81667e70fe6cd |

[INPUT] GET /api/iald/pilot deve devolver account igual ao identificador opaco de /api/chat-jobs/session, enabled booleano e features como lista de strings. O servidor decide titular, vínculo, geração e recursos. Fornecer account também na simulação positiva da negociação wire. Manter resposta sem cache e as duas flags booleanas de recusa nos POSTs.

## R02

[REAL] Recusa explícita em POST direto de plano, bloco ou admissão final exige HTTP de erro com no_dispatch_this_submission=true e automatic_retry=false. Perda da sessão invalida o escopo. TerminalChatJobError com status failed guarda a recusa, a mensagem humana e o aviso de revisão manual. delivered espera o histórico ser salvo e remove o registro e o corpo local sem ACK de tarefa inexistente. Falha de gravação conserva a recusa para concluir a gravação sem repetir o transporte.

| Ensaio por intenção até a recarga | Blocos | POST final | GET da tarefa | ACK | Pendências |
|---|---:|---:|---:|---:|---:|
| [Bloco recusado](02-refusal-block.png) | 1 | 0 | 0 | 0 | 0 |
| [Admissão recusada](02-refusal-final.png) | 1 | 1 | 0 | 0 | 0 |
| 404 isolado | 1 | 1 | 1 | 0 | 1 |
| Resposta perdida | 1 | 1 | 1 | 0 | 1 |

[REAL] Após cada recusa explícita, a mensagem aparece uma vez e uma nova ação humana inicia outro envio. A simulação recusa também esse novo pedido. Sem prova de recusa, um 404 ou perda de resposta mantém a pendência da conversa. Na retomada do POST final só há consulta pelo mesmo identificador. Bloco incerto fica pausado. Não houve novo POST automático. O teste com tarefa admitida preservou um ACK.

## R04

[REAL] A conta retornada deve coincidir com a sessão vigente. A interface exige client e a negociação de transporte exige wire. Resposta atrasada de outra sessão não concede o piloto. A concessão visual é revalidada na identificação e renovada ao receber foco e no ciclo de 20 segundos em primeiro plano. Falha, ausência de account, revogação ou divergência retiram a concessão. O modo privado não exibe os recursos.

## Provas locais

- [wire-01.json](wire-01.json) registra 72 verificações com [wire_r3.mjs](wire_r3.mjs), adaptado das fronteiras de extração do ensaio independente em review/tests/review_client_rc2.mjs. O controlador usa armazenamento sintético, codecs locais e transporte interceptado.
- [results-02.json](results-02.json) registra 145 verificações de [qa.cjs](qa.cjs) no Chrome 158.0.8127.38, com 8 capturas. Inclui [desktop](02-web-chat.png), [iOS simulado](02-ios-reading.png) e [Android simulado](02-android-chat.png). Dimensões e hashes constam do recibo.
- [results-01.json](results-01.json) preserva a primeira falha do teste estático. O recorte de enviarTexto incluía a função alterada failedJobNotice. O ensaio corrigido termina na fronteira dessa função e exercita o aviso no navegador. O JS testado tem o mesmo hash nas duas rodadas.
- [MANIFESTO.json](MANIFESTO.json) registra SHA-256 dos arquivos, referências e ferramentas. A sintaxe dos três scripts foi conferida com node --check.

Para reproduzir nesta árvore, usar Node v24.14.0, Playwright local resolvido por PLAYWRIGHT_LIB e Chrome por CHROME_PATH ou instalação padrão. Em PowerShell dentro de client/r3, usar um RUN_ID novo para preservar resultados anteriores.

~~~powershell
$env:TEMP = (Get-Location).Path
$env:TMP = $env:TEMP
$env:RUN_ID = [guid]::NewGuid().ToString('N')
node .\wire_r3.mjs
node .\qa.cjs
~~~

[OPEN] A validação usou APIs e contas fictícias, sem chamadas a provedores. A vinculação real do servidor, os aplicativos nativos, os aparelhos físicos e a revisão independente ficam fora da medição.

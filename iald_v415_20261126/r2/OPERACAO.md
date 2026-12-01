# R2 PUB011 manual do titular · staging v415

**[REAL] Três destinos.** `PLAN.json` registra os bytes anteriores e propostos de `iald_r2_chat.py`, `iald_r2_pins.json` e `iald_motores.py`. A origem do pacote é o manifesto em `CANDIDATE_REFERENCE.json` do parent. A revisão R4 vincula o aplicativo a um commit, um manifesto e três unidades identificadas por papel, ID e SHA-256. A comparação do runtime exige a identidade completa do snapshot verificado pelo carregador. A mesma versão com outro manifesto produz recusa antes da geração.

**[REAL] Aviso e aceite.** O titular precisa aceitar a versão 2 no campo `consentimento_teste_r2_v415`. A rota exige a versão mostrada. Um registro anterior, de outro provedor ou de versão inesperada é insuficiente. A moderação configurada continua com seu aceite próprio. Os pinos do serviço PUB011, os pinos dos prompts de cliente, a guarda de titular e o seletor automático foram conferidos no alcance dos ensaios.

## Evidência

- `ADMISSION.json` contém as entradas contadas pelo template e tokenizador do próprio serviço em loopback, com perfil de cliente e atividade sintéticos. Cada total inclui 256 de saída e 256 de margem do servidor. O ensaio executa a preparação do payload. O conteúdo da resposta do modelo fica fora da medição.
- `ROUTE_TESTS.json` registra seleção, vínculo Apple simulado, bearer, consentimentos, moderação simulada, job e stream. O corpo do pedido veio do JavaScript de cliente atual. A rede foi bloqueada na suíte de rotas. `CONTRACT_TEST.json` cobre a preservação de decisões, pendências, contradições, erratas e critério ativo.
- `TRANSACTION_TESTS.json` registra as trocas em cópias, a restauração e as recusas de concorrência. O supervisor e a saúde do processo foram simulados.
- `DELIVERY.json` fixa os hashes dos artefatos e dependências operacionais. Os recibos referem-se a estes bytes. Uma nova rodada que produza recibos diferentes pede nova vinculação da revisão.

## Sequência para a coordenação

1. Concluir e verificar a ativação científica do parent, incluindo sua conferência de `PRESERVATION_BASELINE.json`. Essa baseline ainda inclui o `iald_motores.py` anterior. Registrar a correção R2 como transação posterior à entrega científica.
2. Revisar o diff dos três arquivos, âncoras, aviso, resultados e instalador. O revisor distinto fornece `r2/REVIEW.json` com `status="PASS"`, `reviewer`, `plan_sha256` e `delivery_sha256`, medidos nos arquivos finais. A identidade e a origem do parecer e do GO são verificadas pela coordenação no canal autorizado. Os campos JSON documentam o parecer.
3. No diretório `r2`, `C:/Python314/python.exe -B install.py check` confere estágio, caminhos e baseline sem iniciar manutenção. Após GO humano explícito para os bytes revisados, usar `C:/Python314/python.exe -B install.py apply --go <SHA256_DO_PLANO> --review-sha256 <SHA256_DO_PARECER>`.
4. A operação verifica o manifesto instalado, a identidade do catálogo, os hashes revisados e a fila ociosa. Registra intenção exclusiva, congela as admissões com o maintenance já instalado, revalida, faz os três backups de bytes ao lado dos destinos e troca cada temporário verificado sob CAS. O supervisor retoma o filho web após conferir o conjunto coerente. O recibo de saúde exige novo filho do mesmo supervisor e resposta HTTP local. Os serviços de inferência ficam fora dessa manutenção.
5. Em falha durante a troca, a rotina restaura os destinos reconhecidos a partir dos backups. Falha de saúde após a retomada permite reversão automática se o filho, o supervisor, a ociosidade e os hashes ainda corresponderem. Um terceiro conteúdo, backup divergente, ausência de filho verificável ou interrupção do processo exige conciliação da intenção, dos arquivos, dos backups e do estado do supervisor. Preservar os recibos e temporários e verificar o conjunto antes de retomar. O instalador recusa uma segunda aplicação com a mesma intenção.
6. Para reversão deliberada após sucesso, obter GO específico e usar `revert` com os mesmos parâmetros de hash. A reversão restaura apenas os três arquivos operacionais. Com ciência v415 ativa, a guarda anterior volta a recusar a R2. O restabelecimento do caminho manual deve constar da verificação posterior ao GO, inclusive o novo aceite pelo titular.

## Próxima versão pinada

Rever o candidato e o manifesto reais, conferir o objeto científico completo e selecionar a cadeia, o painel e as ressalvas integrais daquela versão. Atualizar a identidade e os três vínculos no JSON, a release operacional e a versão do aviso em motores. Uma revisão do manifesto ou do aviso dentro da mesma release também exige revisão explícita do consentimento. Reexecutar os controles com o candidato real, a recusa do manifesto anterior e a tokenização da atividade completa. O ensaio futuro em `test_admission.py` usa uma identidade sintética para verificar esse contrato de código. Cada pacote real precisa das próprias medidas.

O armazenamento de sessão deste trabalho foi isolado em `r2/session_state` por restrição de escrita. A referência local própria está em `r2/SESSION_REFERENCE.json`.

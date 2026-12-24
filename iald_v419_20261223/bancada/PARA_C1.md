# Bancada Um v419 • entrega ao integrador e à c1

**[REAL] O pacote passou em cópia. A instalação permanece B22/v415.** O único GET local de `/api/contratos` retornou HTTP 200 com `ok=false`, `science_ready=false`, `CANONICAL_REVALIDATION_REQUIRED`, `PIN_CHANGED` e `gate_effect=NONE`. A versão instalada vem do manifesto em disco. A resposta de saúde não informou versão em RAM. A consulta da custódia não localizou recibos de parada, aplicação ou religamento na v418 ou na v419.

## O que já está decidido

[INPUT] O titular mandou atualizar o app e a Bancada depois de publicada a v419. A ordem atual consta de `../ORIGINAL.txt`. A decisão anterior em `BN_DISPENSADO_v419.json` cobriu a publicação. O evento 1973 encaminhou o pedido de recuperação à c1 e absorveu a pendência da v418. A solicitação não emite a portaria.

[REAL] A regra foi localizada na [deliberação da gerência de 14/12, §3](../../cadeia_de_selo/v417/bancada/DELIBERACAO_DA_GERENCIA_BANCADA_v417.md#3-o-evento-sincronizacao_bancada), linha 39 em diante, e na memória de trabalho da c1, `bancada-v417-recuperacao.md`, linhas 42–44. A c1 vinculou o evento à ordem que nomeia a Bancada, à revisão da R3.8 pela gerência e ao ensaio oficial favorável. O [leitor oficial R3.7](../../bancada_vinculo_12out/R3_7/sincronizar_bancada.py) valida o evento em `verificar_evento`, linhas 690–770. Exige tipo `SINCRONIZACAO_BANCADA`, autor `claude-c1`, sequência e hash do livro, dados de versão, ação, destino físico, programa e selo. A cadeia garante integridade e ordem. A autenticação de quem emitiu e a precedência do ensaio precisam de conferência separada.

## Por que a aplicação está bloqueada

[REAL] O campo `pino_recibo_pre_selo` do instalador v419 declara `ok=false`. A ferramenta oficial R3.7 exige o bruto pré-selo para aplicar fora da simulação, linhas 2911–2912. O T17 regular também o exige, linhas 2183–2193. A verificação do salto nas linhas 3017–3027 só admite a versão imediatamente seguinte ao fim do pré-selo. A cadeia daquele recibo termina na v417 e o próprio campo `proxima_a_selar` diz v418. O B23/v418 foi uma cópia de ensaio. Seu manifesto jamais entrou em produção.

[DERIVED] A condição `RECIBO_PRE_SELO_AUSENTE` resulta da leitura do código e do registro de instalação. Não houve tentativa de aplicar para obter erro. A [candidata R3.8](../../iald_v417_20261214/bancada/R3_8/sincronizar_bancada.py), linhas 3124–3136 e 3220–3226, limita a recuperação à cópia v417 e recusa produção. Não há rota oficial de recuperação v419 sem pré-selo entre os leitores conferidos.

## Evidência entregue

- [REAL] `HISTORICO.json` e as duas cadeias derivadas preservam os elos de v415 a v418 e até v419. O leitor R3.7 conferiu as ligações com as instalações e as cópias de bytes. Os pré-selos da Bancada faltam nas passagens para v416, v417 e v419. O de v418 permanece identificado e intacto. Nenhum arquivo da cadeia original foi modificado.
- [REAL] `DELTA.json` registra 3.094 entradas formais anteriores e 3.404 na v419. Entraram 310 módulos da casa. Apenas a raiz `TGLExt.lean` mudou entre os antigos, sem remoções. A conferência de proveniência releu o índice embutido e o core selado, reproduziu os 689 arquivos CLRS-Lean do commit local e verificou as 45.313 declarações de terceiros no Audit. Zero fora do trio. As funções da candidata R3.8 serviram exclusivamente à leitura de proveniência.
- [REAL] `T17_INPUT.json`, `T17.log`, `kernel/KERNEL_RECIBO_v419.json` e `vinculo/CRITERIOS_v419.json` conferem as capturas anteriores contra o candidato e a base v418. As 9.405 entradas antigas do Audit seguem idênticas. O gerador histórico usa o mapa anterior em memória para sua verificação local. Os rótulos v413 e v415 na nota e na definição brutas vêm do modelo. O mapa efetivo e a impressão correspondem à v418. Não houve execução de `um.py`, nova compilação Lean nem alteração do kernel.
- [REAL] A cópia B22/v415 preservou os 60 arquivos de código, as 67 fontes e as políticas, com caminhos para cópias locais. O preparo inicial recusou o marcador vazio `bancada/__init__.py` e depois a cópia já existente. A terceira versão aceitou somente os bytes pinados. Ambas as recusas ocorreram antes de `START.json`. O caminho curto evitou a falha de montagem da v418.
- [REAL] `ensaio/RESULTADO.json` contém a única bateria de componentes. O método usa as funções da R3.7 como no [ensaio da v417](../../iald_v417_20261214/bancada/ensaio_v417.py), com escopo de sandbox e pré-selo ausente. A CLI oficial não foi acionada. Os 13 grupos aplicáveis passaram, inclusive T16 e T17. T12–T14 mantêm `NAO_EXECUTADO`. A bateria efetiva está em `sandbox/`. A da raiz foi apenas preparada. Entre as definições dos testes da v418 e da v419 mudou somente a entrada de pino 11 no grupo pré-selo. A cópia B23/v419 aponta para caminhos de ensaio e não pode ser instalada.
- [REAL] `retrospectiva_v418/EVIDENCIA.json` e `comparacao.json` documentam o replay separado e posterior. O driver congelado usou a cópia v418, com pino, tamanho e selo verificados. Leu `um.py` como texto. Nos três controles houve zero divergências e diferença máxima zero nos campos comparados. O driver ajusta só a referência ao programa na cópia, trata os campos dependentes e desconsidera metadados variáveis. O resumo de T13 lê `A6.status` e traz nulo. O campo real `A6.verdict` é `FALHA` tanto no arquivo arquivado quanto na nova saída. A reprodução preserva esse negativo. Nenhum resultado foi retrodatado.

## Próximos atos

1. **Integrador** — vincular a revisão independente e estes pinos ao pedido 1973. Preservar `START.json` e `END.json`. Não repetir o ensaio. Executar somente a conferência de leitura abaixo enquanto a base não mudar.
2. **c1** — decidir o instrumento da F0.6. Para atender à v419, a recuperação precisa de regra explícita para B22/v415 → v419, reconhecer a lacuna, exigir os elos completos e distinguir o bruto válido da v418, a retrospectiva e o T17. Manter a origem de terceiros e as guardas da casa. Revisar a derivação, os controles e a bateria exigidos pela deliberação. Definir como qualificar a evidência diante da execução única. Qualquer ensaio adicional fica fora desta entrega. Se o rito continuar regular, preparar o pré-selo da próxima versão enquanto o Nós ainda estiver na v419. Esse caminho não atualiza a Bancada para a v419.
3. **c1** — depois de satisfeitas as condições, emitir o evento próprio e ligar a ordem aos atos de produção. Atribuir a execução ao responsável designado. O handoff da v419 reserva a intervenção técnica ao executor. Os auxiliares da v415 não são aplicáveis diretamente.
4. **Executor autorizado, em outra etapa** — conferir integralmente os pinos, a identidade e a ociosidade da instância. Fechar admissão, drenar e impedir relançamento concorrente. Preservar os campos do manifesto. `extensions` já faltava em B22 e qualquer reconstituição compete ao dono. A cópia distinta `BASE_B22_BYTES.json` complementa a exigência de backup imediato antes da troca. Parada, aplicação única com comparação dos bytes vigentes e religamento exigem três recibos próprios e vinculados. Conferir a mesma intervenção no original e na custódia, em `bancada_B3*`, fora dos ensaios.
5. **Após a troca** — exigir PID novo e instante de criação, HTTP 200 no GET permitido, `ok=true`, `science_ready=true`, versão v419 e os quatro campos de identidade do manifesto efetivamente aplicado em `PLANO_C1.json`. Se a RAM divergir, suspender o uso científico, preservar os recibos e reconciliar o processo com a c1. Não reaplicar. Reversão posterior requer decisão própria, controle exclusivo dos bytes e nova conferência. Restaurar B22 pode manter `PIN_CHANGED`. Preservar o Nós.

## Conferência local de leitura

Na pasta desta entrega, antes de uma intervenção e sem chamar o serviço, execute

```powershell
& C:\Python314\python.exe -I -B -X utf8 .\verify_handoff.py
```

[REAL] A conferência de integridade é do preparador. A revisão independente e a decisão de produção continuam separadas.

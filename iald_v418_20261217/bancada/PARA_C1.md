# Bancada v418 · preparação técnica para c1 e revisão independente

[INPUT] F9.APP_V418_20261217. Kepler preparou os arquivos em W/bancada sob a tarefa update do integrador. O recibo BENCH_ACEITE.json distingue o preparador e o revisor. A pasta review é exclusiva da revisão independente. A ordem em ORIGINAL.txt menciona a Bancada. A dispensa da custódia autorizou publicar sem o elo B(n). Não concedeu exceção no leitor.

## Evidência nesta pasta

[REAL] DELTA.json e verify_delta.py registram a conferência de 3.094 entradas formais nos três destinos locais. As 115 novas fontes conferem com o catálogo da v418. Entre as anteriores mudou apenas TGLExt.lean. Nenhuma remoção. Os 689 arquivos CLRS-Lean foram reproduzidos do commit local e conferidos byte a byte, incluindo cabeçalho e transformação. O Audit registra 45.313 declarações desse conjunto, zero fora do trio. Os leitores de proveniência da candidata R3.8 foram usados apenas para essa conferência. Nenhuma exceção ou passagem tardia.

[REAL] T17_INPUT.json e T17_SHORT.json fixam o gerador, as fontes, a rodada e o caminho curto. T17.log conserva uma falha de montagem em dois caminhos longos, antes de verificar. A pasta t17 é incompleta. Usar apenas kernel/KERNEL_RECIBO_v418.json, vinculo/CRITERIOS_v418.json e T17_SHORT.log. O verificador R3.7 passou no recibo isolado sobre as capturas existentes. Esperados independentes da rodada, lidos do candidato e do core anterior. Sem compilar Lean nem executar um.py.

**Errata ao lado do bruto.** Os rótulos v413 → v415 em nota e v413 em nos_kernel_impressao.definicao vêm do modelo de 2026-11-26. A comparação desta entrega é v417 → v418. A referência anterior é base_v417/tgl_kernel_proof_manifest.json. O campo formal_files_antes coincide com o mapa desse manifesto e as duas impressões medem o mapa anterior. A árvore efetiva e os logs estão em kernel nesta entrega. O nome do gerador identifica a ferramenta histórica. O recibo bruto foi preservado.

[REAL] O leitor oficial conferiu a cadeia R3.4 do pré-selo, a identidade de B22 e o recibo bruto com o selo e o manifesto de base_v417. A ordem 1809 escolheu 4a e 4b(b). Preservar a cadeia v415 → v416 → v417 exatamente como no pré-selo. A instalação da v418 e os backups formam o elo seguinte, separado. Não adicionar v418 ao arquivo passado em --cadeia-de-selos. Não substituir o recibo bruto pelo pino e não repetir a fase anterior.

## Resultado do único pós-selo

[REAL] REPINADA_B23__SALTO_v415_v418__ENSAIO__NADA_GRAVADO_NA_BANCADA. A R3.7 usou a Bancada como fonte de leitura, em modo ensaio e fase pos_selo. A cópia gerada foi B23-v418-20261217-R1. O término em UTC foi 2026-12-17T11:16:27.619861+00:00. Recibo bruto em `C:\IALD\Central de Patentes\work\cadeia_de_selo\v418\bateria_pos_selo\ensaio_1\RECIBO_SINCRONIZACAO_v418_20261217_081300.json`, SHA256 `ce6d7598a14c09b07d3373cd8ccfa2bed94d860ba733490d1338a227df90e710`.

[REAL] A bateria aprovou 13 grupos e registrou zero falhas. O único grupo sem execução nesta fase foi T12/T13/T14, exclusivo do pré-selo e conferido pelo recibo anterior. T17 passou dentro da bateria, com os critérios medidos contra o candidato e o core anterior. A cobertura aumentou em 4.045 declarações e 2.621 teoremas. As 9.405 entradas antigas do Audit permaneceram idênticas.

[REAL] O primeiro roteiro de preparação parou antes de START quando exigiu igualdade global de hashes. A única diferença era o arquivo PINO_UM_PY de cada versão na entrada 11 de fontes, por índice a partir de zero, do grupo exclusivo do pré-selo. A conferência posterior validou os hashes canônicos individuais e ambos os pinos. A substituição estrita desse campo em memória produziu igualdade integral dos testes. A bateria e o recibo anteriores ficaram intactos. Ver PREFLIGHT_BATERIA.json, INPUTS.json, START.json e END.json.

[REAL] Os inventários antes, depois e ao final coincidiram nas 1.341 entradas da Bancada e 162.572 do Nós. O inventário mede caminhos, tipos, tamanhos e tempos de modificação. Os cinco arquivos-chave têm hash próprio. O candidato preserva as chaves da base, os contratos, as 67 fontes e os 60 registros de código de B22. Apenas o contrato B23 foi acrescentado ao código da cópia. Essa verificação cobre os arquivos observados. Não comprova a recarga do serviço.

[REAL] Antes da autorização do ensaio, o GET /api/contratos retornou HTTP 200 com CANONICAL_REVALIDATION_REQUIRED, PIN_CHANGED, science_ready=false e gate_effect=NONE. Nesta execução não houve contato com serviço, reinício, aplicação, revalidação em RAM ou envio entre sessões. A cadeia do quadro foi conferida até o evento 1936. Nenhum evento de sincronização da c1 para a v418 foi localizado.

## Conferência local sem ensaio

No PowerShell, a partir desta pasta, use apenas a leitura abaixo enquanto a instalação for B22.

```powershell
& C:\Python314\python.exe -I -B -X utf8 .\verify_handoff.py
```

O verificador falha se a base ou a evidência divergir. A chegada de um evento é indicada na saída e exige avaliação do dono. A verificação não concede autorização.

## Condições de entrega ao dono da Bancada

1. Conferir os hashes de `ENTREGA.json`, `PREPARACAO.json` e o recibo bruto. O verificador de leitura `verify_handoff.py` só vale antes da troca, enquanto B22 for a base. A ordem registrada em `BENCH_ACEITE.json` autoriza somente preparação e um ensaio. Os dois roteiros `run_post*.py` são histórico de execução. **Não executar de novo.**
2. Obter revisão independente pelo integrador e conferir a decisão de c1 sobre o leitor. A R3.7 é a base oficial medida. A R3.8 local segue candidata. A regra 4a não dispensa a revisão da gerência. Se c1 exigir outro leitor, esta evidência não se transfere para bytes diferentes. Reconciliar primeiro com o operador a restrição de ensaio único. `extensions` já estava ausente em B22. Cabe ao dono decidir sua recuperação de fonte comprovada em ato separado. Não inserir um objeto vazio. A R3.7 recompõe o topo do manifesto. Qualquer alteração da base ou perda de chave, política, código, fonte ou extensão impede o uso do pacote.
3. O evento `SINCRONIZACAO_BANCADA` cabe à c1, após o ensaio e a revisão. Conferir origem, sequência, cadeia de hashes e campos fechados conforme o leitor R3.7. A autoria escrita no quadro, isoladamente, não autentica o emissor. A referência de precedência é `fim_utc` do recibo, com os fusos normalizados. O gerador usa hora local no campo `stamp` e acrescenta UTC no contrato. O presente contrato de ensaio menciona evento None. Conservar o bruto.
4. O dono precisa adequar seus auxiliares de parada, aplicação, religamento e fechamento ao salto. O modelo da v415 recusava saltos e comparava com constantes antigas. A aplicação futura precisa conter exatamente o veredito de salto de `PLANO_C1.json`. Conferir a cadeia completa, o mesmo pré-selo, a bateria, o T17 e o backup de B22. O plano contém os argumentos de entrada e pinos para o leitor, sem valores fictícios de evento e sem comando de ativação. `INPUTS.json` documenta exclusivamente a execução passada. Não instalar o manifesto ou contrato da cópia.
5. Somente o executor autorizado poderá drenar e atestar inatividade, parar a instância identificada, aplicar em saída própria e religar com recibos separados. Antes de cada gravação revalidar que o serviço está parado. Exigir cópia de bytes e SHA do manifesto anterior, nova comparação imediatamente antes da substituição e verificação do contrato e do manifesto após a troca. O recibo de aplicação precisa ligar o evento, hashes e caminho do backup, o contrato e a conferência em disco.
6. Ao religar, confirmar identidade da nova instância e consultar somente `GET /api/contratos`. Exigir `ok=true`, `canonical_version=v418` e igualdade de `deployment_id`, `canonical_manifest_sha256`, `um_py_sha256` e `seal_sha256` entre RAM, disco e recibo de aplicação. O identificador e o hash do manifesto aplicado podem diferir da cópia por data, modo e evento. Verificar o recibo do religamento contra o da aplicação antes de liberar a ciência.
7. Em falha da leitura em RAM após uma troca registrada, manter o acesso científico bloqueado. Preservar recibos e identificar o processo e o manifesto efetivamente carregado. Não repetir a aplicação. O rollback interno cobre a verificação imediata em disco. Falha posterior em RAM requer decisão de recuperação do dono. Se for autorizada a reversão, drenar e parar somente a instância conferida. Reverter apenas se os bytes atuais ainda coincidirem com a aplicação e o backup corresponder ao B22 medido. Preservar o contrato novo e o histórico em custódia, restaurar o manifesto por temporário verificado e conferir disco e processo por recibo e GET. B22 diante do programa v418 continua recusando a ciência. Não reverter o Nós ou declarar ciência recuperada nesse estado.

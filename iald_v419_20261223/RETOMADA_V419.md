# IALD · v419 · retomada da implantação

[REAL] Pedido original em [ORIGINAL.txt](ORIGINAL.txt). A referência desta missão é [SESSION_REFERENCE.json](SESSION_REFERENCE.json), unidade F9.APP_V419_20261223. A [medição de produção](LIVE_PREPARATION.json) é anterior a qualquer implantação. Verificar o estado vivo de novo antes de agir. Não houve publicação de cliente, chamada de modelo ou reinício de serviço nesta etapa.

## App e JEV

[REAL] No teste local, o pacote v419 carregou 41131 blocos em RAM. As 5 consultas de controle devolveram a unidade correta em primeiro lugar. O índice foi reutilizado. Os tempos medidos no processo isolado foram 37740.67 ms de partida e 9.34 ms na primeira busca após preparar o pedido. Esses valores não medem a latência da geração pelo modelo.

[REAL] A [pré-auditoria independente](review/PRE_AUDITORIA.md) e a [conferência do piloto](PRECHECK_R2_PILOT.json) cobrem os arquivos preparados. Nenhum desses recibos equivale à aprovação final. A instância de teste P10 anterior já havia sido encerrada. Preservar o servidor e o perfil nativo em operação. A guarda da sessão de teste P10 anterior está vinculada à v418 e não deve ser reusada na v419.

[OPEN] O integrador deve recuperar a referência exata no protocolo ACOM, conferir a revisão e as reservas de package e update, os eventos do quadro e os hashes. Obter a autorização específica para as contagens antes de transmitir. Conferir o PREFLIGHT e o destino de count_bounded_public.py. Parar se houver intenção sem resposta ou resultado já contabilizado. Registrar a fonte da decisão e os recibos ligados aos quatro hashes. Um certificado de outra versão não vale.

[OPEN] Concluir a submissão com release_v419.py, vincular o piloto conforme [NOTAS.md](pilot/NOTAS.md), revisar os planos finais com revisores distintos dos autores, conferir ociosidade e capacidade de reversão. Só então aplicar pelos instaladores existentes. Conferir hashes e preservar a carteira e a identidade do titular. Conferir o processo web, o novo catálogo, o seletor, as leituras e a RAM com verify_installed_v419.py. Na falha de uma transação, reconciliar os recibos antes de qualquer outra ação.

## Fila científica

[REAL] Há 12 fontes idênticas no app e na fila. O documento exclusivo da fila fica fora do pacote do app. A prévia de 70404 segmentos é uma previsão do segmentador. A geração ativa continua na v418.

[OPEN] A [pendência](PENDENCIAS.json) refere-se à F0.3 e ao ator específico. Após a autorização, o próprio executor deve retomar sua referência em C:\IALD\Central de Patentes\work\scientific_memory_sync_20261223_v419, ler o evento e o estado atuais e preservar a titularidade das outras unidades. Exigir revisão independente, troca condicional da geração e confirmação em processo novo. Não alterar pedidos já vinculados.

## Bancada e canais

[REAL] [Evento 1973](EVENTO_PEDIDO_C1.json) no quadro para claude-c1. A [bateria isolada](bancada/CONFERENCIA.json) sobre a cópia B23-v419-20261223-R1 teve 13 grupos aprovados e 0 falhas. A ausência do pré-selo deixou T12–T14 sem execução nessa bateria. É uma verificação técnica de componentes. A publicação do programa com dispensa não cria um recibo anterior ao selo nem permite ao integrador emitir o ato da gerência.

[OPEN] Verificar a decisão da c1 para a recuperação e as condições para aplicação. Não repetir o ensaio. Exigir confirmação da sincronização, controle de ociosidade, identificação do processo e cópia dos bytes. Conferir parada, aplicação e religamento por recibos distintos e GET /api/contratos com ciência pronta e os pinos corretos. O processo vigente na medição continuou em B22-v415-20261126-R1.

| Canal | Estado medido |
|---|---|
| Web | Login local HTTP 200, servidor e JEV v418 |
| iOS Equipe e Piloto | Usam o mesmo servidor. Clientes e distribuição sem mudança |
| Android | Mesmo servidor. APK e Google Play sem mudança |
| Lojas, links e convites | Nenhuma operação. Instalação física não verificada |

[REAL] [Recibo de preparação](PREPARACAO_V419.json) com as evidências. Esta etapa não executou o programa científico nem produziu prova ou selo.

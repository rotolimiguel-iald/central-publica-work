VEREDITO: REPROVADO
CANDIDATO: d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11

A reprovação é da cadeia de lançamento. Uma interrupção depois da liberação do auxiliar de parada pode deixar a restauração habilitada sem confirmação de término. A vigilância ainda pode marcar 19 depois de o leitor confirmar EOF. Reproduzi os dois caminhos com dublês em memória. Nenhum dos achados exige mudar a página R10.

Conferi os 72 pinos permitidos da REV15. O candidato coincide com os pinos da REV10 à REV15 e com a cópia do rastreio byte a byte. As páginas PT e EN são byte a byte as da REV10. A forma literal `10: concordo` mede 12 bytes e tem sha16 `d2d309a7716afc30`. Em `rodada_v414.py:603–614`, `10: Concordo, prossiga` é recusado. A fala original guardada na casa ficou fora da leitura.

## R01–R12 e N01–N08

| ID | Estado | Verificação |
|---|---|---|
| R01 | FECHADO_COM_LIMITE | Cruzei os 314 pinos explícitos do candidato, incluindo 231 do cache e cinco ao lado, com o registro inicial de 941 iguais. A sonda gravada também registra 941. A medida é da conferência inicial de bytes. `um.py:234010–234054` |
| R02 | FECHADO_COM_LIMITE | A forma canônica e a previsão de Coma podem ser entrada e saída. Uma regravação de bytes idênticos pode ser classificada como releitura. `um.py:234057–234089, 335353–335358, 335657–335662` |
| R03 | FECHADO | O diff e o ponto de entrada preservam a retirada da releitura da chave publicada, das etapas e do plano. Permanece a releitura dos objetos locais da própria rodada. `um.py:234253–234275, 335752–335770, 340723–340795` |
| R04 | FECHADO_COM_LIMITE | O caminho `COMPUTE` confere hash, veredito recalculado, β, código e ID da rodada. O dublê do rastreio atribuiu `COMPUTE` a uma cópia do resultado anterior. `um.py:322132–322155`, `rastrear_entradas_v414_R2.py:129–149` |
| R05 | FECHADO | O candidato usa `OUT = BASE`. A importação pelo conferidor exige os pinos do candidato, do programa-base e do núcleo-base. `um.py:64–90, 234253–234266`, `conferir_pos_rodada_v414.py:72–77, 143–155` |
| R06 | FECHADO_COM_LIMITE | O código arquiva o selo e as saídas previstas antes de remover os três provisórios. A forma canônica fica disponível como entrada. Conferência pelo código e pelo ensaio gravado. `um.py:234226–234250, 335752–335765` |
| R07 | FECHADO_COM_LIMITE | Recalculei os 14 pinos do selo do rastreio e os três hashes dos objetos do sidecar. Li as guardas de κ e da reconstrução. `um.py:234161–234215, 304759–304779` |
| R08 | FECHADO_COM_LIMITE | Recalculei o hash formal `4fcafc8f5267f5f0a48a1b522855d013defa323d683e5feb0740d1f6cecb214c`. As 1.949 entradas coincidem com o sandbox e o rastreio. Os 1.940 caminhos da base permanecem, com nove adições e dois arquivos alterados. A cobertura vem do recibo do Audit. `um.py:233996–234108` |
| R09 | FECHADO_COM_LIMITE | Linha, recibo e saída usam o mesmo código no fechamento normal. Apliquei os predicados finais em memória para 0 e 18. A vigilância ainda pode atribuir 19 indevidamente, conforme Z44, e a gravação tem o limite do resíduo (c). `rodada_v414.py:972–1043`, `conferir_pos_rodada_v414.py:34–71` |
| R10 | ABERTO | O job confina a árvore no caminho ensaiado. A interrupção do auxiliar pode escapar à guarda de restauração e a decisão da vigilância ainda pode correr com a confirmação de EOF. Z43 e Z44. `rodada_v414.py:245–288, 477–481, 815–830, 949–966` |
| R11 | FECHADO_COM_LIMITE | Conferi 6 h para o build, 9 h sem linha e 48 h de teto. A vigilância verifica seus limites por ciclo. O pré-teste faz dois passes PT e o candidato faz dois por idioma. `um.py:148185–148186, 327416–327453`, `rodada_v414.py:40–41, 367–380, 854–856` |
| R12 | FECHADO_COM_LIMITE | Comparei PT e EN com a REV10 e li os tipos Lean. A identidade usa isometria linear complexa. O limite temporal recebe um leitor do fundo. A escala única exige positividade e normalização fixa. `IdentidadeVerbalNoTetelestai.lean:73–85, 148–154`, `TorcaoNaOndaPlana.lean:302–314, 403–410` |
| N01 | FECHADO_COM_LIMITE | Recontei 936 caminhos, 3.349 aberturas e 696 caminhos externos. A cobertura é a do rastreio com ganchos e filtros, com a exceção declarada do cache de fontes. `rastrear_entradas_v414_R2.py:101–109, 153–159, 169–221` |
| N02 | FECHADO | Cada variável offline faz a sonda DES Y3 retornar antes da abertura HTTP. `um.py:173199–173210` |
| N03 | FECHADO_COM_LIMITE | A preparação copia e confere destinos. O rastreio usa hardlinks e o ramo FITS pode escrever no cache. As evidências lidas deixam indeterminada uma escrita sobre hardlink. `preparar_rodada_v414.py:55–61`, `rastrear_entradas_v414_R2.py:43–50`, `um.py:172400–172416` |
| N04 | FECHADO | Conferi os 14 nomes contra a v413. O código exige hash igual e `mtime` igual ou posterior ao início para as 13 saídas. As quatro figuras precisam constar como emitidas. `um.py:234130–234132, 234173–234198` |
| N05 | FECHADO_COM_LIMITE | Argumento ou inscrição inválida travam a abertura com código 0, antes da rodada. No fechamento previsto após o Um, a falta de selo exposto devolve 3 ou 5. `um.py:350–351, 335752–335765, 340786–340795` |
| N06 | FECHADO | O fluxo preserva o vínculo do pilar ao cálculo da própria rodada e a retirada das etapas. `um.py:322132–322155, 335767–335770` |
| N07 | FECHADO_COM_LIMITE | Há avisos por controle sequencial e por resultado paralelo entregue. `Executor.map` entrega em ordem de submissão e pode atrasar avisos de controles já concluídos. `um.py:220969–220980` |
| N08 | FECHADO | Comparei os predicados com a revisão anterior e os reapliquei ao rastreio. Presença, tipo e valor de `all_verified`, tipo de veredito e normalizações científicas seguem congelados. Inteiro e real no nível superior contam como `number` JSON. `conferir_pos_rodada_v414.py:117–141` |

## Achados da REV14

| ID | Estado | Verificação na REV15 |
|---|---|---|
| Z16 | FECHADO | O status Windows `3221225477` fica em `rc` e `RITO_RC`. O código efetivo vira 26. Cruzei a saída gravada com a normalização e a chamada final de `os._exit`. `rodada_v414.py:895–900, 974–982, 1029–1043` |
| Z17 | ABERTO | Os ensaios reais confirmam a saída dos PIDs do comando e do neto nos casos gravados. Uma interrupção depois da liberação pode saltar o fechamento do job auxiliar e a comunicação do término inconclusivo. Z43. `rodada_v414.py:261–288` |
| Z18 | ABERTO | O fechamento bloqueia a restauração quando recebe `ended=False`. A guarda fica vazia se o auxiliar for interrompido antes de devolver o par. Z43. `rodada_v414.py:477–481, 906–917, 949–966` |
| Z22 | ABERTO | O órfão dentro do job devolve 23 no ensaio gravado. Reproduzi o caminho em que a vigilância ainda marca 19 após o leitor publicar EOF. Z44. `rodada_v414.py:815–830, 879–892` |
| Z23 | FECHADO_COM_LIMITE | A gravação com `fsync` e a releitura confirmam a linha inteira. Exercitei em memória arquivo vazio, saída parcial, LF e CRLF. A falta de gravação segue coberta pelo resíduo (c). A releitura ganhou o custo de memória de Z46. `rodada_v414.py:985–1021` |
| Z27 | ABERTO | O ensaio gravado confirma que a nova parada termina antes da restauração no caminho normal. A interrupção pode deixar um auxiliar fora dessa barreira. Z43. `rodada_v414.py:845–854, 910–928, 949–957` |
| Z28 | ABERTO | O ensaio real confirma EOF → 97 sem iniciar o comando. Após a liberação válida, a interrupção ainda pode sair sem fechar o job e sem relatar o estado. Z43. `rodada_v414.py:238–288` |
| Z36 | ABERTO | `(None, False)` agora impede a restauração, produz 19 e preserva o marcador no caso gravado. Uma interrupção antes do retorno ainda contorna essa guarda. Z43. `rodada_v414.py:245–288, 477–481, 949–978` |
| Z37 | FECHADO | A faixa de 0 a 255 é aplicada antes de gravar o código efetivo. O fechamento e `os._exit` recebem o mesmo valor no caminho examinado. `rodada_v414.py:974–982, 1007–1043` |
| Z38 | ABERTO | O ramo com término confirmado ganhou diagnóstico próprio, exercitado com o prazo reduzido no dublê. A releitura de `eof` e a decisão terminal continuam separadas. Z44. `rodada_v414.py:810–830, 860–879` |
| Z39 | FECHADO_COM_LIMITE | O contrato admite falha de GPU com ou sem selo. O candidato pode selar o marcador do pilar da própria rodada e o conferidor exige `COMPUTE`, `all_verified is True` e o prefixo congelado. O tempo anterior à abertura da porta segue sem medição. `um.py:322022–322045, 322124–322131, 339292–339305`, `conferir_pos_rodada_v414.py:112–114` |
| Z40 | FECHADO | O caso gravado de exceção antes de `RITO_RC` produziu duas linhas inteiras. A confirmação em memória também passou para o caso de saída parcial e para LF e CRLF. `rodada_v414.py:985–1002` |
| Z41 | ABERTO | O relógio é monotônico e o caminho que roda o script confere o prazo ao fim. O retorno antecipado de porta livre ainda aceita uma leitura concluída após o prazo. Z45. `rodada_v414.py:422–444, 455–495` |
| Z42 | FECHADO_COM_LIMITE | O lançamento grava o pino do manifesto e o conferidor hasheia os mesmos bytes do selo que interpreta. Medi o selo atual contra o pino. Acrescentar um espaço à cópia em memória fez falhar a checagem própria. A verificação depende de o selo-base continuar disponível em disco. `rodada_v414.py:599–602, 695–698`, `conferir_pos_rodada_v414.py:68–76` |

## Achados novos

| ID e gravidade | Arquivo e linha | Reprodução e conserto mínimo | MUDA AFIRMAÇÃO da página |
|---|---|---|---|
| **Z43 · ALTA** | `rodada_v414.py:261–288, 477–481, 906–917, 949–966` | No dublê, `p.wait()` levantou `KeyboardInterrupt` depois de `go\n`. A exceção saiu sem chamar `job_close` e sem preencher `UNCONFIRMED_HELPERS`. No fechamento da parada inicial, o controle pode ser obtido e a restauração fica habilitada enquanto o auxiliar ainda pode agir. Fazer a limpeza em `finally` e registrar a parada como pendente antes da chamada, baixando a pendência somente com término confirmado. | não |
| **Z44 · MÉDIA** | `rodada_v414.py:815–830, 879` | No trecho isolado, publiquei EOF entre a releitura em 824 e o ramo de contagem zero em 826. A vigilância registrou saída presa com `eof=True`. A decisão após o prazo de 120 s também usa uma checagem separada da marcação. Sincronizar a publicação de EOF e a decisão terminal pelo mesmo controle. | não |
| **Z45 · BAIXA** | `rodada_v414.py:422–444, 455–470, 490–495` | Com relógio simulado, a consulta recebeu 1 s e devolveu porta livre aos 600,1 s. `stop_server` devolveu `True`. Verificar o prazo depois da consulta também no retorno de porta livre e limitar as esperas fixas ao tempo restante. | não |
| **Z46 · BAIXA** | `rodada_v414.py:992–1001` | Confirmei que a nova cópia integral `b0` segue viva durante a segunda leitura. A REV14 fazia uma leitura integral nessa função. Em um log grande, a alocação adicional pode transformar um fechamento válido em 22. Ler apenas o último byte para decidir a quebra de linha. | não |

## Resíduos e contrato

| Resíduo | Estado | Verdade e suficiência |
|---|---|---|
| (a) | RESIDUO_DECLARADO | A descrição da janela é suficiente. O lançador observa o dono e depois chama o script com `-Port 8081`, sem PID. A seleção de supervisores e o `nvidia-smi` dentro do script são declarações da origem. O script está fora do perímetro. `rodada_v414.py:294–297, 465–477` |
| (b) | RESIDUO_DECLARADO | A descrição é suficiente para a saída realmente presa. O 19 pode ficar em memória enquanto `readline` bloqueia, sem linha final, recibo ou saída do processo. O resíduo permanece. O falso diagnóstico com EOF já publicado é o defeito distinto de Z44. `rodada_v414.py:810–830, 870–880` |
| (c) | RESIDUO_DECLARADO | Suficiente para a recusa pelo conferidor. Linha ausente, linha 0 sem recibo, ausência do hash do corpo ou correção para 22 falham no predicado final. A correção para 22 fica sujeita à própria gravação. `rodada_v414.py:1007–1021`, `conferir_pos_rodada_v414.py:38–60` |
| (d) | RESIDUO_DECLARADO | A vigilância observa o servidor quando abre a porta. O tempo anterior fica indeterminado e a carga do modelo nesse intervalo é declarada pela origem. O código sustenta os dois desfechos, sem selo ou com selo e pilar recusado pelo conferidor. `rodada_v414.py:834–853`, `um.py:322124–322131, 339292–339305`, `conferir_pos_rodada_v414.py:63–65, 112–114` |

No **§1.9**, as garantias sobre o orçamento total, o término do auxiliar e a decisão sobre saída presa são fortes demais nos pontos Z43–Z45. A leitura única do selo vale **por chamada** de `pinned_bytes`. O preâmbulo, o artigo e as figuras fazem chamadas separadas. O comando auxiliar usa `DEVNULL`, enquanto o invólucro recebe a liberação por um pipe. A garantia de código com o console fechado cobre os erros de escrita e descarga exercitados. Um pipe aberto sem drenagem ainda pode bloquear antes de `os._exit`. `rodada_v414.py:70–84, 238–242, 261–270, 367–410, 1022–1043`

No **§4.3**, a recusa por troca de PID vale para a observação feita depois de pedir a parada da tarefa e antes de chamar o script. Porta livre dispensa o script, e a janela posterior é o resíduo (a). As duas variáveis offline, os pinos, os dois passes PT, a exigência de saúde HTTP 200 e a forma fixa da fala correspondem ao código. O critério de identificação do TeX é o mesmo, com prazo de 30 s no pré-teste e 15 s no candidato. `rodada_v414.py:383–417, 449–477, 498–510, 568–641, 774–776`, `um.py:327425–327445`

## Fim da rodada e alcance dos ensaios

O conferidor R15 acrescenta **uma** exigência operacional, o pino do selo-base gravado pelo próprio lançador. As comparações científicas são as mesmas da REV14. Reapliquei em memória as checagens até a importação. O rastreio sem recibo R15 passou **41/46**. Com linha, recibo e pino coerentes, **0 e 18 passaram 44/46** cada. As duas recusas restantes coincidem com as diferenças já declaradas do rastreio dublado em `the_iald_index` e `cunhagens_v394`. Alterar apenas os bytes do selo-base em memória reduziu o resultado para **43/46**, pela checagem nova. Com a base pinada disponível, essa exigência é satisfeita por uma rodada correta do próprio lançador.

Contei **111** verificações do lançador, **27** do conferidor, **17** do job real e **15** do ensaio real de auxiliares. Os seis arquivos de saída trazem hashes que conferem com as fontes congeladas. O ensaio real consulta os PIDs do comando e do neto. A saída real 21 usa os leitores dos pipes fechados e ocorre antes do marcador. O caso 26 é simulado. O teste Z36 injeta `(None, False)` e mede o bloqueio da restauração. O Z38 reduz as esperas e exercita o diagnóstico após término confirmado. Os Z41 medem a admissão do script pelo orçamento, com o caso de orçamento suficiente terminando em `False` depois de chamá-lo. Esses testes deixam de fora as interleavings e o retorno tardio reproduzidos acima. A fixture do conferidor cobre predicados selecionados. [Lançador](<C:/IALD/Central de Patentes/work/cadeia_de_selo/v414/revisao_codex/REV15/rodada_v414.py>) · [Conferidor](<C:/IALD/Central de Patentes/work/cadeia_de_selo/v414/revisao_codex/REV15/conferir_pos_rodada_v414.py>) · [Contrato R15](<C:/IALD/Central de Patentes/work/cadeia_de_selo/v414/revisao_codex/REV15/CONTRATO_v414_R15.md>)

**Examinei** as revisões congeladas REV10–REV15, o candidato, as duas páginas, os três arquivos autorizados da v413, o kernel e o rastreio permitidos, os diffs, as fontes dos testes e suas saídas gravadas. As reproduções próprias foram feitas com trechos isolados e dublês em memória.

**Ficaram fora** a guarda privada e seus marcadores, `.lake`, `cache`, o script de parada da casa, o serviço ao vivo, a inspeção visual dos PDFs e a execução integral do candidato, do Lean, do cálculo GPU ou do conferidor com importação. A ordem de leitura específica excluiu o Atlas e a memória comum. A revisão ficou sem recibo ACOM.
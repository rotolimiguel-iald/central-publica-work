VEREDITO: REPROVADO
CANDIDATO: d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11

A reprovação é da cadeia de lançamento. A REV28 corrigiu os dois cenários originais de Z94, mas reproduzi outras interrupções que ainda deixam **saída 21 com o par em 0** ou **saída 21 sem par após `RITO_RC=0`**. Também reproduzi a morte da vigilância sem falha terminal nem pedido de encerramento. Nenhum achado muda uma afirmação da página R10.

### R01–R12 e N01–N08

| ID | Estado | Conferência |
|---|---|---|
| R01 | FECHADO_COM_LIMITE | Recontei 231 entradas de cache, 5 adjacentes e 78 da casa no manifesto. O selo do rastreio registra 941 conferências. A sonda gravada na pasta da rodada registra 941 iguais. `um.py:234022–234054` |
| R02 | FECHADO_COM_LIMITE | A forma canônica é entrada e saída. A previsão de Coma pode ser reemitida. `reread` documenta a releitura dos bytes. O consumo efetivo requer evidência própria. `um.py:234057,234226` |
| R03 | FECHADO | O diff e a entrada principal mostram a retirada da releitura por chave publicada, das seis etapas e do plano. A exposição confere os objetos da própria rodada. `um.py:234253,335752,340786` |
| R04 | FECHADO_COM_LIMITE | Conferi hash, código, β, veredito e ID exigidos no caminho `COMPUTE`. A GPU do rastreio foi dublada. `um.py:322132–322146` |
| R05 | FECHADO | `OUT = BASE`. A importação pelo conferidor exige os pinos do candidato, do programa-base e do núcleo-base. `um.py:86`, `conferir_pos_rodada_v414.py:72–76,144–150` |
| R06 | FECHADO_COM_LIMITE | A fonte põe as saídas anteriores de lado antes de apagar os provisórios e preserva a forma canônica de entrada. Localizei as quatro figuras anteriores arquivadas no rastreio. `um.py:234226–234250` |
| R07 | FECHADO_COM_LIMITE | Conferi tamanho e SHA-256 dos três objetos do sidecar e li as condições de verificação de κ e da reconstrução. A reconstrução da rodada completa permanece por executar. `um.py:234161–234215,304759` |
| R08 | FECHADO_COM_LIMITE | Recalculei `4fcafc8f5267f5f0a48a1b522855d013defa323d683e5feb0740d1f6cecb214c` a partir das 1.949 entradas, no sandbox e no rastreio. Contra a base, são 1.940 caminhos comuns, dois deles alterados, nove adições e `_check_damming.lean` só na base. A cobertura das declarações vem do Audit gravado. `um.py:147959–147997,233996–234006` |
| R09 | **ABERTO** | O conferidor vinculou ID, códigos inteiros e hash nos pares sintéticos. A identidade entre o par e a saída efetiva ainda falha em Z98. `rodada_v414.py:1404–1424,1467–1500`, `conferir_pos_rodada_v414.py:38–60` |
| R10 | **ABERTO** | Os caminhos de término examinados usam o job ou o handle próprio. As proteções de despacho e de espera final passaram nos casos gravados. O retorno do desprendido ainda pode divergir do par em Z98. `rodada_v414.py:768–815,1029–1059,1482–1500` |
| R11 | FECHADO_COM_LIMITE | Conferi build de até 6 h, estagnação de 9 h, teto de 48 h aferido nas sondagens, motor TeX comparado e dois passes por idioma no programa. A aferição depende de o controlador voltar a sondar. `rodada_v414.py:51–52,959–966,1192–1220`, `um.py:148185,327425–327452` |
| R12 | FECHADO_COM_LIMITE | Os tipos lidos sustentam, entre outros pontos, a isometria complexa e as hipóteses do Tetelestai, o custo por ato, a verificação TM2 com atribuição fornecida, a igualdade das classes do dicionário e a igualdade de tensores sob \(a′+c′=2\lambda^2\). `IdentidadeVerbalNoTetelestai.lean:73,148`, `OCustoEAIsometria.lean:65`, `SimCompleta.lean:144`, `PIgualNP.lean:370`, `TorcaoNaOndaPlana.lean:302` |
| N01 | FECHADO_COM_LIMITE | Recontei 936 caminhos e 3.349 leituras. Dos 696 caminhos externos observados, 695 têm SHA-256 correspondente nas entradas conferidas. A exceção é `fontlist-v3.11.0.json`. O alcance é o dos ganchos do rastreio. `rastrear_entradas_v414_R2.py:169` |
| N02 | FECHADO | Qualquer uma das duas variáveis offline antecipa a saída da sonda DES Y3. `um.py:173199–173202` |
| N03 | FECHADO_COM_LIMITE | A preparação copia e confere os destinos. O rastreio usa hardlinks para arquivos grandes e o ramo FITS pode escrever no cache. A ocorrência de escrita sobre hardlink permaneceu indeterminada. `preparar_rodada_v414.py:59`, `rastrear_entradas_v414_R2.py:48–50`, `um.py:172411` |
| N04 | FECHADO | Recalculei os 14 pinos do selo do rastreio. A fonte exige `mtime ≥ início` para as 13 saídas e inclui as quatro figuras na conferência da lista de emitidas. `um.py:234129–234132,234173–234198` |
| N05 | FECHADO_COM_LIMITE | Argumento ou inscrição inválida pode sair com 0 antes do rito. Depois do Um, o caminho final sem selo exposto sai com 3 ou 5. `um.py:350,335752–335760,340790–340792` |
| N06 | FECHADO | O pilar é disparado depois do Um e o caminho `COMPUTE` exige o ID desta rodada. `um.py:322143–322146,335767` |
| N07 | FECHADO_COM_LIMITE | Há progresso no controle sequencial e na entrega paralela. A entrega em ordem de submissão por `Executor.map` pode atrasar um aviso. `um.py:220969–220980` |
| N08 | FECHADO | O conferidor é idêntico ao R15. Reapliquei 46 checagens até o portão de importação. Com par admitido, só apareceram as diferenças do rastreio dublado previstas no §3. `conferir_pos_rodada_v414.py:117–144` |

### Achados novos

As linhas desta seção são de `rodada_v414.py` da REV28, salvo indicação.

| ID e gravidade | Arquivo e linha | Reprodução e conserto mínimo | MUDA AFIRMAÇÃO da página |
|---|---|---|---|
| **Z98 · MÉDIA** | `:804–815,1404–1424,1482–1483`. Contrato §1.9.6 | Executei `main()` e o trecho de fechamento extraído, com arquivos em memória. Uma `KeyboardInterrupt` injetada na linha 1409, depois da proteção de `log_flush`, deu **21 sem par**, com `RITO_RC=0` já gravado. Na linha 1482, antes de entrar em `log_safe`, deu **21 com linha 0 e registro 0**. A proteção da função de log resolve o erro **dentro** da chamada. A preparação da chamada e a passagem ao retorno continuam fora dela. Proteger a decisão e a emissão do par no mesmo caminho de fechamento e fazer o tratamento de saída preservar o código já persistido. | não |
| **Z99 · MÉDIA** | `:1118–1122,1169–1181,1346–1353`. Contrato §1.9.5 | Fiz `done.wait(60)` lançar `RuntimeError` em uma thread que executava a própria função `watch`. A thread morreu, a lista de falhas terminais ficou vazia e `end_req` permaneceu nulo. O fechamento só verifica se a thread segue viva, então esse caminho pode aceitar uma rodada que perdeu a vigilância. Mover a espera para dentro da proteção e tratar a saída anormal da thread pela mesma reconferência. | não |
| **Z100 · BAIXA** | `:1378–1403,1413–1419`. Contrato §1.9.6 | Injetei `KeyboardInterrupt` antes da restauração, na linha 1378. A guarda gravou a falha interna, manteve o marcador, evitou religar e produziu **saída e par 18**. A frase nova promete 21. O próprio fallback põe `restore_failed = True`, que tem precedência. Distinguir restauração não alcançada de restauração tentada e falha, ou explicitar essa precedência na frase. O conferidor recusa esse 18 por conter falha interna. | não |
| **Z101 · BAIXA** | `:544–548,945–950`. Contrato §1.9.1 | No PowerShell real, usando apenas strings sintéticas, a expressão R28 classificou `python.exe "C:\x\foo<U+00A0>um.py"` como outra rodada. O nome inteiro é `foo<U+00A0>um.py`. Também aceitou `python.exe tarefa.py<TAB>um.py`, em que `um.py` é argumento. A expressão R27 deu falso nos dois casos. Comparar o nome-base do argumento que designa o script, preservando a detecção de tabulação entre argumentos. | não |
| **Z102 · BAIXA** | `:49–50,782–803`, `teste_real_R28.py:276–280`. Contrato §1.9.4 | Executei em memória as funções de despacho e entrada, fazendo o chamador gravar antes de o desprendido executar. A primeira linha do destino compartilhado foi a do despacho. O teste real filtra previamente as linhas de início e, portanto, verifica presença, sem verificar a primeira posição no arquivo. Dizer que é a primeira linha enfileirada **pelo próprio desprendido**. Identificar como `stdout da rodada` o arquivo cuja última linha leva o código efetivo. | não |
| **Z103 · BAIXA** | `:155–176,185–198`. Contrato §1.9.5 | Com threads reais e destino em memória, simulei interrupção após `Thread.start()` criar o escritor e antes de registrar sua referência. O próximo `log()` criou outro escritor. Enfileirei A antes de B e observei **B, A**, com dois escritores vivos. Tornar a inicialização recuperável sem iniciar um segundo consumidor se o primeiro já nasceu. A falha de enfileiramento foi registrada. | não |

### Achados vivos da REV27

Nesta tabela, as linhas sem nome de arquivo são do lançador da REV28. Cruzei a fonte com os recibos pinados e com as sondas próprias indicadas acima.

| ID | Estado | Como verifiquei |
|---|---|---|
| Z17 | FECHADO_COM_LIMITE | O término usa o job ou o handle próprio. Os recibos reais conferem os PIDs de teste. O controlador precisa alcançar o término. `:1029–1059,1354–1364` |
| Z22 | FECHADO_COM_LIMITE | O pipe real ficou aberto pelo neto após a saída do pai. Os casos dublados distinguem 23 com término confirmado e 19 sem confirmação. `:1247–1273,1293–1304,1354–1364` |
| Z28 | FECHADO_COM_LIMITE | EOF sem `go\n` dá 97. O auxiliar ainda fora do job é encerrado e aguardado pelo próprio handle. Fonte e recibos reais conferidos. `:403–407,426–434,452–469` |
| Z38 | FECHADO_COM_LIMITE | A retenção externa detectada marca 19 e abandona a leitura. O par ainda depende das escritas finais. `:1256–1273,1467–1481` |
| Z41 | FECHADO_COM_LIMITE | Porta livre lida além do prazo recusa. A reserva de 260 s antecede o script. Fonte e casos gravados concordam. `:649–699` |
| Z43 | FECHADO_COM_LIMITE | A pendência antecede o script. O caso interrompido gravado deu 19 e impediu restauração. `:680–689,1378–1395` |
| Z48 | FECHADO_COM_LIMITE | Os recibos cobrem `pythonw.exe`, pedido relativo e console fechado. O caso de console fechado termina antes do par. `:740–815,1486–1500` |
| Z50 | FECHADO_COM_LIMITE | O controlador lê os bytes disponíveis. Entrega seguida de EOF deu 0 no caso gravado. As escritas síncronas seguem sujeitas a (g). `:1208–1246` |
| Z53 | FECHADO_COM_LIMITE | O teto volta a ser aferido na sondagem. O log administrativo usa fila e escritor próprio, com a ressalva de Z103. Stdout e tempos são síncronos. `:155–198,1208–1242` |
| Z55 | FECHADO_COM_LIMITE | Conferi caminhos absolutos, exclusão por caminho resolvido e uso do TeX comparado. Os recibos cobrem junção e busca na pasta da rodada. `:60–101,959–966` |
| Z56 | FECHADO_COM_LIMITE | O caso gravado de teto deu 19 sem ciclo da vigilância. O correspondente sem teto deu 23 por descendente. `:1216–1220,1268–1271,1417–1419` |
| Z59 | FECHADO_COM_LIMITE | Conferi flags, redirecionamento e registro manual de `TaskStop`. Ambos os filhos morreram com o pai vivo e ambos sobreviveram órfãos. O fechamento do job da sessão ficou fora daquele ensaio. `:740–792` |
| Z61 | FECHADO_COM_LIMITE | O controlador afere o teto. A vigilância lê o próprio relógio sob `adm` antes de admitir nova parada. Conferi o caso gravado com consulta em trânsito. `:1153–1165,1208–1220` |
| Z68 | FECHADO_COM_LIMITE | O prazo quieto começa em sondagem drenada e aberta posterior ao job vazio confirmado. O limite de bytes opera separadamente. `:1249–1267` |
| Z72 | FECHADO_COM_LIMITE | A marca e o sinal precedem o log de fechamento. A abertura presa do teste ocorre no escritor, fora da trava da fila. `:155–176,1322–1344` |
| Z74 | FECHADO_COM_LIMITE | A retentativa usa relógio monotônico e depende do retorno à sondagem ou à espera pós-EOF. `:1183–1190,1271–1289,1354–1358` |
| Z78 | FECHADO_COM_LIMITE | A árvore inconclusiva dá 19. A fixture conserva o marcador e `servidor_religado: false`. `:1354–1364,1378–1395` |
| Z81 | FECHADO_COM_LIMITE | A sondagem ilegível deu 19 e `RITO_RC=AUSENTE` quando o código do programa era inconclusivo. O novo caso de `OSError` na leitura também deu 19. `:1210–1228,1271–1307` |
| Z82 | FECHADO_COM_LIMITE | As esperas de saída compartilham um prazo. A fixture do chamador observou 30 em 0,3 s com orçamento reduzido. `:228–234,782–792,1495–1500` |
| Z86 | FECHADO_COM_LIMITE | O registro inclui as falhas copiadas na decisão e o aviso sobre linhas ainda pendentes. Um detalhe posterior à cópia fica fora. `:213–225,1404–1412` |
| Z87 | FECHADO_COM_LIMITE | Os dublês preservaram 30 após `Popen` devolver o processo, inclusive com falha de fechamento do redirecionamento ou interrupção no despacho. A criação sem retorno permanece declarada. `:768–792` |
| Z88 | FECHADO_COM_LIMITE | A exceção dentro de `exit_flush()` preserva o código decidido. A interrupção antes de entrar no último `log_safe` é o caminho distinto de Z98. `:795–815,1482–1500` |
| Z89 | RESIDUO_DECLARADO | A elegibilidade também é aferida na espera pós-EOF. No ciclo de abandono, `serve_end()` só tenta quando elegível. `:1183–1190,1271–1298` |
| Z90 | FECHADO_COM_LIMITE | As 11 falhas previamente inseridas chegaram ao registro. A mensagem resume as dez primeiras. O caso mede as falhas já conhecidas, conforme Z95. `:1409–1412` |
| Z94 | **ABERTO** | As duas contraprovas originais fecharam nos pontos injetados pela bateria. As sondas nas linhas 1409 e 1482 reproduziram os mesmos dois efeitos por outros pontos de interrupção. Z98. |
| Z95 | FECHADO_COM_LIMITE | O contrato agora delimita a lista ao que foi copiado antes da decisão, incluindo o esgotamento da espera. Resumo e lista são lidos separadamente. Um único instantâneo daria a ambos o mesmo corte. `:213–225,1409–1412` |
| Z96 | **ABERTO** | A tabulação passou nos dois lados de `um.py`. O teste adicional em PowerShell demonstrou falsa identificação de outro nome e de um argumento. Z101. `:544–548,945–950` |
| Z97 | **ABERTO** | O desprendido agora registra o próprio início com PID antes dos portões. A ordem global do arquivo compartilhado continua dependente do escalonamento. Z102. `:49–50,782–803` |

### Contrato, sete resíduos e fim da rodada

| Trecho | Estado | Conferência |
|---|---|---|
| §1.9.1 | **ABERTO** | A consulta conjunta do dono, os estados admitidos e a recusa de linha ilegível conferem. A frase sobre nome de arquivo inteiro excede o predicado em Z101. `:489–548,945–950` |
| §1.9.2–3 | FECHADO_COM_LIMITE | Conferem a identidade observada, o marcador restrito à restauração, os orçamentos e a pendência do auxiliar. O PID é exigido na parada inicial. Porta livre dispensa o script. `:627–700,973–991,1153–1165` |
| §1.9.4 | **ABERTO** | Conferem redirecionamento, liberação literal, uso de jobs, executáveis absolutos e comparação do TeX. A primeira linha do log compartilhado e a localização da linha do código precisam da precisão de Z102. A observação de `TaskStop` tem o alcance de Z59. `:403–469,740–815,959–966,1093–1105` |
| §1.9.5 | **ABERTO** | Conferem sondagem, teto, estagnação, retenção, tratamento do `OSError` e retentativa condicionada. A reconferência nova cobre a pausa entre consultas testada. A espera externa à guarda ainda pode matar a vigilância e uma interrupção na inicialização pode duplicar o escritor. Z99 e Z103. |
| §1.9.6 | **ABERTO** | Conferem a tomada do controle, o código ausente, a leitura da última linha, o hash em fluxo, a correção para 22, as 39 retentativas com espera e os critérios do conferidor. A guarda integral prometida e o código do erro anterior à restauração falham em Z98 e Z100. `:248–258,1322–1500`, `conferir_pos_rodada_v414.py:38–76` |
| §1.9.7 e §4.3 | FECHADO_COM_LIMITE | Conferem pinos, vínculo do parecer, forma da fala, portões de entradas, nove revisões Lean, limiar Mathlib, critério TeX, PID inicial e saúde na restauração. O modo offline é pedido pelas duas variáveis. A inspeção da condição `.lake` foi por fonte e recibo. `:83–88,126–141,703–715,850–966`, `um.py:234111–234125,327425–327452` |
| (a) | RESIDUO_DECLARADO | Verdadeiro e suficiente quanto à janela. A última observação fornece o PID ao lançador e o script recebe `-Port 8081`. Supervisores e `nvidia-smi` dentro do script permanecem **[DECLARADO]**. `:475–481,665–682` |
| (b) | RESIDUO_DECLARADO | Verdadeiro e suficiente junto de (c), (f) e (g). A retenção externa detectada dá 19 e a leitura para. A espera pela escrita administrativa tem prazo próprio. `:1256–1273,1404–1412,1467–1481` |
| (c) | RESIDUO_DECLARADO | Verdadeiro e suficiente para falha ou bloqueio nas escritas finais. O conferidor exige linha, registro, código admitido e hash coerentes. Z98 é uma interrupção em outro ponto. `:1427–1481`, `conferir_pos_rodada_v414.py:38–60` |
| (d) | RESIDUO_DECLARADO | Suficiente no alcance declarado. A vigilância observa a porta e o conferidor exige selo e pilar `COMPUTE` verificado. A ordem e a duração de carregamento do servidor permanecem **[DECLARADO]**. `:1125–1165`, `conferir_pos_rodada_v414.py:63–64,112–114` |
| (e) | RESIDUO_DECLARADO | Verdadeiro e suficiente para morte externa. O marcador conserva a previsão de restauração. Depois de persistido, o conferidor usa o par e não consulta a saída do processo. A escrita no console de teste precede a escrita do arquivo no escritor. `:155–176,998–1000,1393–1395`, `conferir_pos_rodada_v414.py:38–60` |
| (f) | RESIDUO_DECLARADO | Verdadeiro e suficiente junto do §1.9.5. Os 60 s contam após a tentativa falha. A tentativa no ciclo de abandono depende da elegibilidade, seguida das rechecagens do job e do fechamento. A frase isolada cita a sondagem, e a REV28 aplica o mesmo caminho ao `OSError` da leitura. `:1183–1190,1210–1228,1271–1304,1354–1364` |
| (g) | RESIDUO_DECLARADO | Verdadeiro e suficiente. Stdout e tempos são escritos na própria thread do controlador. Presa uma dessas escritas, ele deixa de aferir prazos e de cumprir o fim pedido até voltar. `:1233–1242,1276–1284` |

**Fim da rodada [REAL].** O conferidor coincide byte a byte com REV15 e REV27. Nos artefatos do rastreio, reapliquei **41/46 sem par, 44/46 com 0 ou 18 e 42/46 com 19**. Com 0 ou 18, divergiram apenas `all_verified` e o veredito de `cunhagens_v394` e `the_iald_index`, os casos já congelados no §3 para o rastreio dublado. Nesse alcance, não apareceu exigência nova nem diferença de veredito por congelar. A releitura após a importação e o `TUDO_BATE` integral dependem da rodada completa.

### Testes, identidade e perímetro

- **Bateria [REAL nos recibos pinados].** Recontei 182 verificações do lançador, 27 do conferidor, 17 do job real e 30 dos auxiliares reais. A contraprova REV27 registra 10 falhas, das quais nove são de comportamento e uma vem da ausência da constante de Z96. O teste real de Powershell confirma os predicados sobre objetos sintéticos. O pipe real confirma entrega, drenado aberto, fechado e retenção pelo neto. R28B injeta na pausa entre consultas, R28C injeta `OSError` e R28D injeta na espera da fila. R28A cobre falha de início e substituição de uma thread já morta. Em sonda própria, confirmei que o escritor sobrevive a `KeyboardInterrupt` numa escrita e entrega a linha seguinte. Z103 exercita a janela distinta entre nascer e registrar o escritor. As mudanças de expectativa de R22/R23 estão justificadas nos patches.
- **Identidade [REAL].** O candidato tem **51.107.717 bytes**, iguais aos da cópia do rastreio, e o SHA-256 medido coincide com os 19 manifestos de REV10 a REV28. As páginas PT e EN são byte a byte iguais às da REV10 em todas as 19 pastas, com SHA-256 abreviados `70ee192d96cbdc65` e `1ec882b2132990d9`. Conferi **132 de 136** pinos locais, todos corretos, e o pino externo do selo v413. As quatro exclusões foram os dois itens da guarda e os dois recibos de página. O literal `10: concordo` mediu **12 bytes**, SHA-256 abreviado `d2d309a7716afc30`. A forma anterior é recusada pelo teste de igualdade literal da fonte.
- **Escopo observado.** Examinei fontes, diffs, tipos Lean, artefatos e saídas gravadas. As sondas próprias usaram arquivos em memória, threads de teste e strings sintéticas em PowerShell. Nos caminhos modificados examinados, os alvos de encerramento continuam sendo o job e o handle próprios. Os defeitos reproduzidos atingem vigilância, admissão, ordem do log e correspondência do código com o par.
- **Fora da conferência.** Execução ou importação do candidato, recompilação Lean, repetição da bateria com processos reais, consultas à máquina ou ao serviço, rede, `.lake`, `cache`, guarda, marcadores privados e fala custodiada. Atlas e ACOM ficaram fora da lista de leitura autorizada. A revisão ficou sem recibo ACOM.
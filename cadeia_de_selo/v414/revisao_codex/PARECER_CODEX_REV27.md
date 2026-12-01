VEREDITO: REPROVADO
CANDIDATO: d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11

A reprovação recai sobre o lançador. Reproduzi em memória a gravação da última linha e do registro com **0**, seguida de uma interrupção ao enfileirar a mensagem final. O lançador devolveu **21** e deixou o par em **0**. O conferidor lê esse par sem consultar o código efetivo do processo. Os achados abaixo não mudam nenhuma afirmação da página R10.

### R01–R12 e N01–N08

| ID | Estado | Conferência |
|---|---|---|
| R01 | FECHADO_COM_LIMITE | Recontei 231 entradas de cache, 5 adjacentes e 78 da casa no manifesto. O selo do rastreio contém 941 linhas conferidas e a sonda gravada na pasta da rodada registrou 941 iguais. `um.py:234022` |
| R02 | FECHADO_COM_LIMITE | A forma canônica é entrada e saída. Coma pode reemitir a previsão. `reread` identifica releitura dos bytes. O consumo pela computação exige evidência própria. `um.py:234057`, `234226` |
| R03 | FECHADO | O diff e a entrada principal mostram a retirada da releitura por chave publicada, das seis etapas e do plano. A exposição verifica os objetos da própria rodada. `um.py:234253`, `335752`, `340786` |
| R04 | FECHADO_COM_LIMITE | Conferi as condições de hash, veredito, β, código e ID da rodada no caminho `COMPUTE`. A execução de GPU do rastreio foi dublada. `um.py:322132–322143` |
| R05 | FECHADO | `OUT = BASE`. O conferidor condiciona a importação aos pinos do candidato, do programa-base e do núcleo-base. `um.py:86`, `conferir_pos_rodada_v414.py:72–76`, `144–150` |
| R06 | FECHADO_COM_LIMITE | A fonte arquiva as saídas antes de apagar os provisórios e preserva a forma canônica de entrada. Localizei as quatro figuras anteriores arquivadas no rastreio. `um.py:234226` |
| R07 | FECHADO_COM_LIMITE | Recalculei tamanho e SHA-256 dos três objetos do sidecar e li as condições dos campos de κ e da reconstrução. A reconstrução desta rodada permanece por executar. `um.py:234161`, `304759` |
| R08 | FECHADO_COM_LIMITE | Recalculei o hash formal `4fcafc8f5267f5f0a48a1b522855d013defa323d683e5feb0740d1f6cecb214c` pelos bytes das 1.949 entradas, tanto no sandbox como no rastreio. Contra o mapa-base, há 1.940 caminhos comuns, dois alterados, nove adições e `_check_damming.lean` só na base. A cobertura de declarações vem do Audit gravado. `um.py:233996` |
| R09 | **ABERTO** | O vínculo entre ID, código inteiro e hash do par passou nas sondas de 0 e 18 e recusou 19. A identidade entre o par e a saída efetiva ainda falha em Z94. `rodada_v414.py:1404–1436`, `conferir_pos_rodada_v414.py:38–60` |
| R10 | **ABERTO** | Os encerramentos examinados usam o job ou o handle do próprio filho. As correções de Z87 e Z88 passaram nos caminhos testados. Z94 ainda quebra o retorno do desprendido. `rodada_v414.py:743–787`, `1001–1032`, `1419` |
| R11 | FECHADO_COM_LIMITE | Conferi o build de até 6 h, a estagnação de 9 h e o teto de 48 h aferido nas sondagens. O TeX prévio usa o executável comparado e o candidato faz dois passes por idioma. A aferição depende do retorno do controlador à sondagem. `rodada_v414.py:51–52`, `933–938`, `1168–1196`, `um.py:148185`, `327425–327452` |
| R12 | FECHADO_COM_LIMITE | Os tipos inspecionados sustentam a isometria linear complexa, as hipóteses do Tetelestai, o custo por ato, a verificação TM2 com atribuição fornecida, a igualdade de classes do dicionário e a igualdade de tensores sob \(a′+c′=2\lambda^2\). `IdentidadeVerbalNoTetelestai.lean:73,148`, `OCustoEAIsometria.lean:65`, `SimCompleta.lean:144`, `PIgualNP.lean:370`, `TorcaoNaOndaPlana.lean:302` |
| N01 | FECHADO_COM_LIMITE | Recontei 936 caminhos e 3.349 leituras. Dos 696 caminhos externos observados, 695 têm SHA-256 correspondente nas entradas conferidas. A exceção é `fontlist-v3.11.0.json`. A cobertura é a dos ganchos do rastreio. `rastrear_entradas_v414_R2.py:169` |
| N02 | FECHADO | Qualquer uma das duas variáveis offline antecipa a saída da sonda DES Y3. `um.py:173199–173202` |
| N03 | FECHADO_COM_LIMITE | A preparação copia e confere os destinos. O rastreio usa hardlinks para arquivos grandes e o ramo FITS pode escrever no cache. A ocorrência de escrita sobre hardlink ficou indeterminada. `preparar_rodada_v414.py:55`, `rastrear_entradas_v414_R2.py:43`, `um.py:172411` |
| N04 | FECHADO | Recalculei os 14 pinos do selo do rastreio. A fonte exige `mtime ≥ início` para as 13 saídas e a presença das quatro figuras na lista de emitidas. `um.py:234129`, `234173`, `234198` |
| N05 | FECHADO_COM_LIMITE | Argumento ou inscrição inválida pode sair com 0 antes do rito. Depois do Um, o caminho final sem selo exposto sai com 3 ou 5. `um.py:350`, `335752–335759`, `340790–340792` |
| N06 | FECHADO | O pilar é disparado depois do Um e o caminho `COMPUTE` exige o ID desta rodada. `um.py:322143`, `335767` |
| N07 | FECHADO_COM_LIMITE | Há progresso por controle sequencial e por entrega paralela. `Executor.map` entrega em ordem de submissão e pode atrasar um aviso. `um.py:220969–220980` |
| N08 | FECHADO | O conferidor coincide byte a byte com o R15. Reapliquei 46 checagens até o portão de importação. Com par aceito, só apareceram as diferenças de conteúdo que o §3 atribui ao rastreio dublado. `conferir_pos_rodada_v414.py:117–144` |

### Achados vivos da REV26

As linhas desta tabela referem-se a `rodada_v414.py` da REV27.

| ID | Estado | Como verifiquei |
|---|---|---|
| Z17 | FECHADO_COM_LIMITE | O fim usa o job ou o handle próprio. Os recibos reais verificam os PIDs de teste. O controlador precisa chegar ao encerramento. `:1001–1032`, `1301–1310` |
| Z22 | FECHADO_COM_LIMITE | No pipe real, o neto manteve a ponta de escrita aberta após a saída do pai. Os dublês deram 23 com fim confirmado e 19 sem confirmação. `:1197–1225`, `1253–1258`, `1354–1356` |
| Z28 | FECHADO_COM_LIMITE | EOF sem `go\n` dá 97. Antes de ser posto no job, o auxiliar é encerrado e aguardado pelo próprio handle. Conferi fonte e recibos. `:382–386`, `405–413`, `431–448` |
| Z38 | FECHADO_COM_LIMITE | Retenção externa detectada deu 19, abandono da leitura e par nos dublês. A emissão depende das escritas finais. `:1210–1227`, `1404–1418` |
| Z41 | FECHADO_COM_LIMITE | Porta livre lida depois do prazo recusa. A reserva de 260 s antecede o script. Conferi os ramos e os casos gravados. `:623–656` |
| Z43 | FECHADO_COM_LIMITE | A pendência é inscrita antes do script. O caso interrompido deu 19 e impediu a restauração. `:654–660`, `1324–1337` |
| Z48 | FECHADO_COM_LIMITE | Os recibos reais cobrem `pythonw.exe`, caminho relativo e console fechado. O ensaio de console fechado termina antes de haver par. `:714–787`, `1423–1436` |
| Z50 | FECHADO_COM_LIMITE | A sondagem lê os bytes disponíveis. A entrega seguida de EOF deu 0 no caso gravado. As escritas síncronas continuam sujeitas a (g). `:1168–1200` |
| Z53 | FECHADO_COM_LIMITE | O teto volta a ser aferido na próxima sondagem. O log administrativo usa um escritor próprio. Stdout e tempos permanecem síncronos. `:155–189`, `1168–1196` |
| Z55 | FECHADO_COM_LIMITE | Conferi caminhos absolutos, exclusão por caminho resolvido e uso do TeX comparado. Os recibos cobrem junção e busca na pasta da rodada. `:60–101`, `931–938` |
| Z56 | FECHADO_COM_LIMITE | O teto deu 19 sem ciclo da vigilância. O caso correspondente sem teto deu 23 por descendente. `:1176–1180`, `1222–1225`, `1354–1356` |
| Z59 | FECHADO_COM_LIMITE | Conferi flags e redirecionamento. No `TaskStop` registrado, ambos os filhos morreram com o pai vivo e ambos sobreviveram órfãos. O fechamento do job da sessão ficou fora daquele ensaio. `:720–744` |
| Z61 | FECHADO_COM_LIMITE | O controlador afere o teto independentemente da consulta. A vigilância lê o próprio relógio sob `adm` antes de admitir a parada. Conferi o caso com consulta em trânsito. `:1125–1135`, `1168–1180` |
| Z68 | FECHADO_COM_LIMITE | O prazo quieto começa na sondagem drenada e aberta posterior à confirmação de job vazio. O limite de bytes é separado. `:1206–1220` |
| Z72 | FECHADO_COM_LIMITE | A marca de fechamento e `done` precedem o log. A abertura presa ocorre no escritor. `:155–176`, `1276–1289` |
| Z74 | FECHADO_COM_LIMITE | A retentativa usa relógio monotônico e depende de o controlador voltar a sondar ou continuar na espera pós-EOF. `:1143–1150`, `1225`, `1240–1243`, `1301–1304` |
| Z78 | FECHADO_COM_LIMITE | Árvore inconclusiva marca 19 e impede a restauração. A fixture com restauração prevista preserva o marcador e `servidor_religado: false`. `:1301–1310`, `1324–1341` |
| Z81 | FECHADO_COM_LIMITE | A sondagem ilegível deu 19 e `RITO_RC=AUSENTE` quando a saída do programa ainda era inconclusiva. As tentativas dependem da elegibilidade. `:1172–1175`, `1225–1227`, `1240–1266` |
| Z82 | FECHADO_COM_LIMITE | As esperas compartilham o prazo. A fixture do chamador registrou `(30, 0,3 s)` com orçamento reduzido. `:207–213`, `760–766`, `1432–1435` |
| Z83 | FECHADO | A falha ao registrar o despacho preserva 30 depois do retorno bem-sucedido de `Popen`. `:743–766` |
| Z84 | RESIDUO_DECLARADO | (g) descreve as escritas síncronas e a suspensão do controlador durante a coleta. `:1188–1196`, `1231–1238` |
| Z85 | RESIDUO_DECLARADO | O texto agora cobre a espera pós-EOF e condiciona a tentativa no abandono à elegibilidade. A sonda em memória confirmou os dois caminhos. `:1143–1150`, `1225–1227`, `1240–1243` |
| Z86 | FECHADO_COM_LIMITE | A lista preserva as falhas conhecidas na decisão. O detalhe que chega depois dessa cópia permanece fora do registro. Z95. `:1344–1349` |
| Z87 | FECHADO_COM_LIMITE | O fechamento que lança e a interrupção ao registrar o despacho deram 30 nos dublês depois de `Popen` devolver o processo. A criação sem retorno de `Popen` continua sendo um caso incerto documentado. `:743–766` |
| Z88 | FECHADO_COM_LIMITE | A exceção em `exit_flush()` deixou `main()` devolver o 0 já decidido. A espera anterior à decisão e o enfileiramento final são caminhos distintos, demonstrados em Z94. `:781–787`, `1344–1345`, `1419`, `1432–1436` |
| Z89 | RESIDUO_DECLARADO | Com relógio em memória, `serve_end()` chamou o término em 0, 60, 120 e 180 s durante a espera simulada. Em um abandono aos 185 s, fez zero chamadas adicionais naquele ciclo. `:1143–1150`, `1225`, `1240–1243` |
| Z90 | FECHADO_COM_LIMITE | As 11 falhas previamente inseridas chegaram ao registro, e a mensagem resumiu as dez primeiras. A bateria não cobre a chegada tardia de detalhes. Z95. `:1344–1349` |
| Z91 | FECHADO | `ctl.acquire()` lançando deu 19, conservou o marcador e registrou `servidor_religado: false`, sem tentar religar. `:1281–1289`, `1326–1341` |
| Z92 | FECHADO | A consulta em trânsito lançou `KeyboardInterrupt` após o EOF. A revalidação descartou a falha tardia e o caso deu 0, sem falha terminal. O resultado de uma parada já admitida continua sendo tratado. `:1103–1122`, `1134–1141` |
| Z93 | FECHADO | O teste gravado executou o predicado no PowerShell real sobre objetos sintéticos: nula, vazia e branca deram `#3`, com a normal fora dessa contagem. Z96 atinge o outro predicado da mesma consulta. `:917–922` |

### Achados novos

| ID e gravidade | Arquivo e linha | Reprodução e conserto mínimo | MUDA AFIRMAÇÃO da página |
|---|---|---|---|
| **Z94 · MÉDIA** | `rodada_v414.py:781–787`, `1344–1345`, `1404–1436`. Contrato §1.9.5–6 | Executei o trecho de fechamento e `main()` com arquivos em memória. Uma interrupção no `log()` final, depois da persistência, deu **saída 21, linha 0, registro 0**. Em outro ensaio, uma interrupção na espera prévia `log_flush()` deu **21 sem par**, embora `RITO_RC=0` já estivesse gravado. Proteger o enfileiramento posterior à persistência para conservar o código decidido. Proteger a espera prévia para registrar a exceção como falha interna e prosseguir ao fechamento com o código correspondente. | não |
| **Z95 · BAIXA** | `rodada_v414.py:155–176`, `192–204`, `1344–1349`. Contrato §1.9.5 | Com o escritor real do código e um destino em memória, prendi uma escrita anterior à decisão, deixei vencer a espera e liberei a escrita para lançar `OSError`. O registro simulado ficou com o resumo do prazo. O detalhe do `OSError` entrou em `LOG_FAILED` depois da cópia. O 21 foi preservado. Especificar que `falhas_do_log` contém a lista completa **conhecida na decisão**, incluindo a contagem das linhas que permaneciam pendentes naquele instante. | não |
| **Z96 · BAIXA** | `rodada_v414.py:917–922`. Contrato §1.9.1 | Apliquei no PowerShell a expressão exata da fonte. `python.exe um.py` foi detectado. `python.exe<TAB>um.py` não foi detectado e a linha foi considerada legível. Com esse único processo na fixture, as duas contagens dão `#0/0` e o portão passa. Aceitar tabulação como separador nos dois lados de `um.py` e testar esses limites com a expressão usada no portão. | não |
| **Z97 · BAIXA** | `rodada_v414.py:745–755`, `822–939`, `1078`. Contrato §1.9.4 | Na ramificação em que a criação ocorre e `Popen` lança antes de devolver o processo, o chamador registra 27 sem PID. A entrada do desprendido segue pelos portões sem registrar que iniciou. A primeira linha explícita de início da rodada vem depois do Um. A afirmação de que o log do desprendido mostra o início é mais forte que o código. Qualificar a frase pelo ponto alcançado e pelo progresso do escritor. | não |

Os seis casos Python novos exercitam as falhas específicas que anunciam. A contraprova da REV26 falha exatamente nesses seis casos. Z88 exercita a espera de saída com `_main` dublado. Z90 começa com as falhas já conhecidas. O caso real de Z93 valida o predicado com objetos sintéticos, sem simular a enumeração CIM inteira. Os recibos pinados registram **173 verificações do lançador, 27 do conferidor, 17 do job real e 28 dos auxiliares reais**.

Não observei no delta R27 mudança de PID ou job alvo de encerramento. Os caminhos demonstrados que continuam abertos atingem o código de saída, a evidência do despacho e do log, e a detecção de outra rodada. O bloqueio de escrita durante a coleta permanece no alcance declarado de (g).

### Contrato e sete resíduos

| Trecho | Estado | Conferência |
|---|---|---|
| §1.9.1 | **ABERTO** | Conferem a consulta conjunta do dono, os estados admitidos da tarefa e o tratamento de linha de comando ilegível. A expressão para identificar outra rodada tem a lacuna Z96. `rodada_v414.py:468–519`, `917–922` |
| §1.9.2–3 | FECHADO_COM_LIMITE | Conferem a identidade fresca, o marcador só para restauração, os prazos e a pendência do auxiliar. A exigência do PID é da parada inicial. Na nova parada, o executável observado pode ter PID novo. A porta livre dispensa o script. `rodada_v414.py:623–674`, `945–963`, `1134–1135` |
| §1.9.4 | **ABERTO** | Conferem os ramos testados de 27 e 30, o redirecionamento, a liberação literal e os jobs. A garantia de evidência do início precisa da qualificação Z97. `rodada_v414.py:382–448`, `714–766`, `1058–1078` |
| §1.9.5 | **ABERTO** | Conferem as sondagens, os critérios de retenção, as admissões da vigilância e o prazo comum de saída. A espera anterior à decisão pode escapar ao fechamento e o detalhe de uma falha tardia pode ficar fora da lista. Z94 e Z95. |
| §1.9.6 | **ABERTO** | Conferem a exceção na tomada do controle, a precedência ordinária, o código ausente, o hash em fluxo, a correção para 22 e as 39 esperas de 250 ms na substituição. A promessa de identidade entre o par e a saída efetiva falha em Z94. `rodada_v414.py:227–237`, `1281–1289`, `1352–1436` |
| §1.9.7 e §4.3 | FECHADO_COM_LIMITE | Conferem os pinos, o pareamento de revisão e parecer, a forma da fala, os portões de entradas, as nove revisões Lean e o limiar Mathlib. Comparei o limiar e o critério TeX com os do candidato. O PID no §4.3 rege a parada inicial quando há dono para o script. A saúde do nativo é verificada no caminho de restauração. `rodada_v414.py:126–141`, `677–689`, `822–938`, `um.py:234111–234125`, `327425–327452` |
| (a) | RESIDUO_DECLARADO | Verdadeiro e suficiente quanto à janela: a última observação fornece o PID ao lançador, e a chamada ao script passa `-Port 8081`. O comportamento interno do script sobre supervisores e `nvidia-smi` fica **[DECLARADO]**. `rodada_v414.py:454–460`, `639–656` |
| (b) | RESIDUO_DECLARADO | Verdadeiro e suficiente em conjunto com (c), (f) e (g). A retenção externa detectada marca 19, abandona a leitura e deixa de capturar bytes posteriores. A fila administrativa tem prazo próprio. A emissão do par depende das escritas finais. `rodada_v414.py:1210–1227`, `1344–1349`, `1404–1418` |
| (c) | RESIDUO_DECLARADO | Verdadeiro e suficiente para falha ou bloqueio nas escritas finais. A sonda do conferidor recusou par ausente ou com código 19. O código também recusa 22 e códigos divergentes. `rodada_v414.py:1364–1418`, `conferir_pos_rodada_v414.py:38–60` |
| (d) | RESIDUO_DECLARADO | Suficiente no alcance declarado. A vigilância observa a porta e o conferidor exige selo e pilar `COMPUTE` verificado. A ordem e a duração do carregamento do servidor permanecem **[DECLARADO]**. `rodada_v414.py:1103–1135`, `conferir_pos_rodada_v414.py:63–64`, `112–114` |
| (e) | RESIDUO_DECLARADO | Verdadeiro e suficiente para morte externa. O marcador guarda a previsão de restauração e o conferidor usa o par persistido. O escritor imprime antes de escrever no arquivo e pode ficar preso no console de teste. Z94 demonstra uma divergência interna distinta. `rodada_v414.py:155–176`, `970–972`, `1339–1341`, `conferir_pos_rodada_v414.py:38–60` |
| (f) | RESIDUO_DECLARADO | Verdadeiro e suficiente. A tentativa é elegível após 60 s de uma tentativa falha, inclusive na espera pós-EOF. No abandono, o ciclo só tenta se estiver elegível. A releitura do job e a tentativa de fechamento têm caminhos próprios. Árvore sem confirmação mantém 19 e impede a restauração. `rodada_v414.py:1143–1150`, `1225–1258`, `1301–1329` |
| (g) | RESIDUO_DECLARADO | Verdadeiro e suficiente. O controlador grava e descarrega stdout e tempos no próprio fio. Enquanto essa escrita estiver presa, ele deixa de aferir e de executar o fim pedido pela vigilância. `rodada_v414.py:1137–1156`, `1188–1196`, `1231–1238` |

### Identidade, fim da rodada e perímetro

- **Identidade [REAL].** Medi **51.107.717 bytes** no candidato. A cópia do rastreio tem o mesmo SHA-256 e os 18 manifestos da REV10 à REV27 pinam esse valor. As duas páginas são byte a byte iguais nas 18 pastas, com SHA-256 abreviado `70ee192d96cbdc65` em PT e `1ec882b2132990d9` em EN. Conferi **127 de 131** pinos locais, todos corretos, e o pino externo do selo v413. As quatro exclusões foram os dois itens da guarda e os dois recibos de página. Calculei os **12 bytes** e o SHA-256 abreviado `d2d309a7716afc30` do literal `10: concordo`. A fala custodiada ficou fora da leitura.
- **Fim da rodada [REAL].** Reapliquei as checagens do conferidor em memória sobre os artefatos do rastreio, com pares sintéticos. Resultado **41/46 sem par, 44/46 com 0 ou 18 e 42/46 com 19**. Com 0 ou 18, só divergiram `all_verified` e o veredito de `cunhagens_v394` e `the_iald_index`, ambos previstos no §3 para o rastreio dublado. Nesse alcance não apareceu nova exigência nem diferença de veredito por congelar. A releitura após importação e o `TUDO_BATE` integral continuam pendentes da rodada completa.
- **Perímetro.** Examinei fontes, diffs, tipos Lean, artefatos e recibos locais. As sondas próprias usaram memória e strings sintéticas. A execução ou importação do candidato, a recompilação Lean, os processos reais da bateria, a rede, o serviço, `.lake`, `cache`, a guarda e seus marcadores ficaram fora. Atlas e ACOM também ficaram fora da lista de leitura autorizada. A revisão ficou sem recibo ACOM.
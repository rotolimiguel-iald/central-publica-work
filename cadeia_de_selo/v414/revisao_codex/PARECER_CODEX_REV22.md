VEREDITO: REPROVADO
CANDIDATO: d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11

| ID | Estado | Conferência |
|---|---|---|
| R01 | FECHADO_COM_LIMITE | Cruzei 231 pinos de cache, 5 adjacentes e 78 da casa com o manifesto. O selo do rastreio e a sonda gravada dão 941 entradas iguais, incluindo as tabelas do programa. A medida cobre disponibilidade e integridade dos bytes. `um.py:234022–234054` |
| R02 | FECHADO_COM_LIMITE | A forma canônica é entrada e saída. A previsão de Coma pode ter os dois papéis. Uma regravação idêntica pode aparecer como `reread`. `um.py:234057–234089, 234226–234250` |
| R03 | FECHADO | O diff e a entrada principal confirmam a retirada da releitura por chave publicada, das etapas e do plano. O fechamento confere os objetos locais da rodada. `um.py:234253–234275, 335752–335770, 340723–340795` |
| R04 | FECHADO_COM_LIMITE | Em `COMPUTE`, a cadeia confere hash, veredito recalculado, β, código e ID da rodada. O resultado da GPU no rastreio veio de um dublê. `um.py:322124–322155` |
| R05 | FECHADO | `OUT = BASE`. O portão de importação do conferidor exige os pinos do candidato, do programa-base e do núcleo-base. `um.py:64–90`, `conferir_pos_rodada_v414.py:72–77, 143–155` |
| R06 | FECHADO_COM_LIMITE | O arquivamento precede a remoção dos três provisórios. A forma canônica fica disponível como entrada. Encontrei as quatro figuras anteriores arquivadas no rastreio. `um.py:234226–234250` |
| R07 | FECHADO_COM_LIMITE | Recalculei os 14 pinos do selo e os hashes dos três objetos do sidecar. Conferi na fonte as condições sobre os campos de κ e a reconstrução publicada. `um.py:234161–234215, 304759–304779` |
| R08 | FECHADO_COM_LIMITE | Recalculei o hash formal `4fcafc8f5267f5f0a48a1b522855d013defa323d683e5feb0740d1f6cecb214c`. As 1.949 entradas coincidem com o sandbox e o rastreio. Permanecem os 1.940 caminhos da v413, com nove adições e dois arquivos alterados. A contagem de declarações vem do Audit gravado. `um.py:233996–234108` |
| R09 | FECHADO_COM_LIMITE | Quando o par é gravado, registro, última linha e `os._exit` usam o mesmo código efetivo. Reapliquei o pareamento e o hash do corpo. Aplicam-se os resíduos (c) e (e). Z75 trata do código atribuído ao **programa**, em campo distinto. `rodada_v414.py:1233–1321`, `conferir_pos_rodada_v414.py:38–60` |
| R10 | **ABERTO** | O encerramento continua dirigido ao job ou ao handle do próprio filho. O R22 ainda admite parada após o EOF, pode reprovar uma rodada correta e tem caminhos em que o fechamento fica pendente. Z70–Z74. |
| R11 | FECHADO_COM_LIMITE | Conferi 6 h para o build, 9 h sem linha e 48 h até a sondagem de EOF. O TeX prévio usa o executável comparado e o candidato faz dois passes por idioma. Os limites de fechamento constam de Z72 e Z74. `rodada_v414.py:51–52, 489–534, 848–855`, `um.py:148185, 327425–327445` |
| R12 | FECHADO_COM_LIMITE | Os tipos Lean sustentam a isometria linear complexa e as hipóteses do Tetelestai. O custo conta cláusulas, a TM2 recebe uma atribuição, a igualdade de classes é a do dicionário e a igualdade dos tensores exige \(a′+c′=2\lambda^2\). `IdentidadeVerbalNoTetelestai.lean:73,148`, `OCustoEAIsometria.lean:55–67`, `SimCompleta.lean:144`, `PIgualNP.lean:370`, `TorcaoNaOndaPlana.lean:302` |
| N01 | FECHADO_COM_LIMITE | Recontei 936 caminhos e 3.349 leituras. Dos 696 caminhos externos, 695 têm hash na lista inicial do selo. A exceção é `fontlist-v3.11.0.json`. A cobertura segue os ganchos e filtros do rastreio. `rastrear_entradas_v414_R2.py:169–221` |
| N02 | FECHADO | Qualquer uma das duas variáveis offline faz a sondagem DES Y3 retornar antes de HTTP. `um.py:173199–173210` |
| N03 | FECHADO_COM_LIMITE | A preparação copia e confere os destinos. O rastreio usa hardlinks para arquivos grandes. Há um ramo FITS que pode escrever no cache. A ocorrência de escrita sobre hardlink fica indeterminada. `preparar_rodada_v414.py:55–61`, `rastrear_entradas_v414_R2.py:43–50`, `um.py:172400–172418` |
| N04 | FECHADO | Os 14 nomes pinados coincidem com a base. As 13 saídas exigem hash igual e `mtime ≥ início`. As quatro figuras também precisam constar como emitidas. `um.py:234129–234132, 234173–234198` |
| N05 | FECHADO_COM_LIMITE | Argumento ou inscrição inválida termina com 0 antes do rito. Depois do Um, o fechamento sem selo exposto devolve 3 ou 5. `um.py:350–351, 335752–335765, 340786–340795` |
| N06 | FECHADO | O pilar é disparado depois do Um. Em `COMPUTE`, o resultado tem de corresponder ao ID da rodada. `um.py:322132–322155, 335752–335770` |
| N07 | FECHADO_COM_LIMITE | Há progresso por controle sequencial e por entrega paralela. `Executor.map` entrega em ordem de submissão e pode atrasar o aviso de um controle já concluído. `um.py:220969–220980` |
| N08 | FECHADO | Reapliquei as checagens até o portão de importação. As duas divergências de conteúdo do rastreio constam do §3. `conferir_pos_rodada_v414.py:117–144` |

### Achados novos

A reprovação é da cadeia de lançamento. Reproduzi os cenários abaixo com trechos da fonte congelada e dublês em memória, sem acionar o servidor ou um job real.

| ID e gravidade | Arquivo e linha | Reprodução e conserto mínimo | MUDA AFIRMAÇÃO da página |
|---|---|---|---|
| **Z70 · MÉDIA** | `rodada_v414.py:1022–1030, 1092–1094` | Pausei a vigilância dentro de `monotonic()`, depois de ela ler `eof=False` sob `adm`. O controlador publicou o EOF sem essa trava. Ao retomar, a vigilância chamou `stop_server` com `eof=True` e `closing=False`. Publicar o EOF sob a mesma trava e testar o estado dentro dela após ler o relógio. | não |
| **Z71 · MÉDIA** | `rodada_v414.py:1005–1019, 1092–1094` | Deixei a primeira consulta começar antes do EOF e retornar falha depois dele. A vigilância fez mais duas consultas depois do EOF e marcou falha terminal, que tem precedência 19 mesmo com `RITO_RC=0`. Revalidar o estado antes de cada tentativa e, sob `adm`, antes de transformar o resultado em pedido terminal. Preservar o resultado de uma parada já admitida. | não |
| **Z72 · MÉDIA** | `rodada_v414.py:151–163, 1022–1028, 1167–1175` | Retive a abertura do log da vigilância. Enquanto a gravação ficou pendente, `adm` impediu a marca do fechamento. O prazo de 1.200 s ainda nem tinha começado. Mover a impressão e a gravação para fora de `adm` e registrar a ordem da admissão em memória sob a trava. | não |
| **Z73 · MÉDIA** | `rodada_v414.py:1064–1094, 1097–1117` | A primeira sonda viu o pipe vazio e aberto. Entre a sonda e a leitura de job vazio, o último escritor entregou `x\n` e fechou. Na sonda seguinte, após uma pausa de 121 s, o controlador leu os dois bytes e marcou saída presa sem sondar de novo. A sonda seguinte veria EOF. Iniciar a medição com uma sonda feita após confirmar job vazio e drenar e sondar de novo antes de decidir pelo critério de 120 s. | não |
| **Z74 · MÉDIA** | `rodada_v414.py:918–949, 1038–1045, 1063–1119, 1130–1133` | Com pipe aberto e término jamais confirmado, observei cinco tentativas simuladas depois do teto. O controlador retoma o ciclo sem condição de saída nesse cenário. A falha fica em memória e as tentativas no log, sem código efetivo ou par final enquanto a condição persistir. Declarar expressamente a retentativa sem limite e a possível ausência do par, preservando a exigência de confirmar o job. | não |
| **Z75 · BAIXA** | `rodada_v414.py:1134–1157` | No caminho que abandona o pipe sem confirmar a saída do programa, `poll()` devolveu `None` e a fonte escreveu `RITO_RC=-1`. O 19 do lançador continua coerente, mas `-1` é um valor criado pelo lançador. Gravar a ausência do código no registro e identificá-la no trailer. | não |

### Pendências da REV21

As linhas abaixo são de `rodada_v414.py`. R10 permanece **ABERTO** pelos achados novos.

| ID | Estado | Conferência na REV22 |
|---|---|---|
| Z17 | FECHADO_COM_LIMITE | O controlador termina pelo job e, na segunda tentativa, pelo handle do próprio filho. Os ensaios de job consultaram os PIDs criados pelo teste. A falta persistente de confirmação é Z74. `265–294, 918–949` |
| Z22 | FECHADO_COM_LIMITE | O ensaio gravado cobre pai saído e neto segurando a saída. Com término confirmado e sem falha precedente, o resultado é 23. `1097–1115, 1138–1149, 1233–1237` |
| Z28 | FECHADO_COM_LIMITE | O invólucro exige liberação literal. O ensaio gravado deu 97 com EOF e confirmou saída sem executar o comando quando interrompido antes da inclusão no job. `324–398` |
| Z38 | FECHADO_COM_LIMITE | O dublê de saída mantida fora após o job esvaziar produziu 19 e gravou o par. O limiar temporal pode confundir saída final acumulada com retenção, conforme Z73. `1097–1117, 1284–1298` |
| Z41 | FECHADO_COM_LIMITE | Porta livre observada depois do orçamento recusa. O script exige 260 s restantes. Conferi os ramos e os testes gravados de orçamento curto e suficiente. `546–624` |
| Z43 | FECHADO_COM_LIMITE | O auxiliar fica pendente antes da chamada. Pendência sem baixa impede a restauração e dá 19. O teste de interrupção cobre esse caminho. `604–610, 1208–1225` |
| Z48 | FECHADO_COM_LIMITE | O despacho evita o console herdado. Os ensaios cobrem `pythonw.exe` e saída 21 com console fechado. A gravação síncrona continua sujeita ao limite de Z72. `664–688, 1306–1321` |
| Z50 | **ABERTO** | Sumiu a janela de `waiting=True` da REV21. Z73 reproduz outra recusa falsa durante a drenagem. `1064–1117` |
| Z53 | FECHADO_COM_LIMITE | O teto é reavaliado na sondagem durante a drenagem e após retornarem as tentativas de término. A decisão depende de a linha principal voltar a sondar. `1038–1045, 1063–1119` |
| Z55 | FECHADO_COM_LIMITE | O pedido relativo é resolvido antes do relançamento. O filtro usa caminhos resolvidos e o TeX comparado serve à identificação e aos passes. Conferi a fonte, a junção do dublê e a busca gravada na pasta da rodada. `65–101, 664–682, 848–855` |
| Z56 | FECHADO_COM_LIMITE | Os registros mostram 19 com teto ultrapassado, inclusive sem ciclo da vigilância. O controle sem teto dá 23. `1064–1075, 1112–1115, 1233–1237` |
| Z59 | FECHADO_COM_LIMITE | Flags, redirecionamento e `SystemRoot` absoluto conferem. No registro manual, os órfãos sobreviveram ao `TaskStop`. O fechamento do job da sessão ficou fora daquele ensaio. `60–62, 198–206, 664–688` |
| Z60 | FECHADO | O relógio começa antes do Um. A decisão usa o instante de início da sondagem que retorna EOF. Conferi o teste de liberação lenta e as sondas antes e depois do teto. `991–994, 1064–1094` |
| Z61 | FECHADO_COM_LIMITE | O controlador encaminha o fim pelo teto sem consultar a porta. A vigilância pode ter consulta em trânsito e testa o teto ao admitir nova parada. O teste Z66 gravado cobre uma consulta que atravessa o teto. `1005–1030, 1071–1075` |
| Z65 | FECHADO | A leitura de EOF e a decisão do teto agora estão na mesma linha de execução. A sonda iniciada dentro do teto aceitou EOF e a iniciada fora marcou 19. `1063–1094` |
| Z68 | FECHADO_COM_LIMITE | A corrida antiga entre retorno de `readline()` e publicação desapareceu. A decisão de retenção tem o novo falso positivo Z73. `1055–1117` |
| Z69 | FECHADO_COM_LIMITE | A marca `closing` e a admissão estão sob `adm`. O teste gravado confirma a ordem dessas marcas. Z70 é a corrida com a marca de EOF e Z72 é o bloqueio da trava pela gravação. `1022–1030, 1167–1175` |

### Contrato e fim da rodada

| Trecho | Estado | Verdade e suficiência |
|---|---|---|
| §1.9.1–4 | FECHADO_COM_LIMITE | Conferem consultas fail-closed, identidade observada, orçamentos e pendência do auxiliar, confinamento por job e relançamento. A verificação real abrange os processos dos ensaios gravados. Os efeitos internos do script da casa ficam no alcance de (a). |
| §1.9.5 | **ABERTO** | Conferem o controlador único, a regra do teto por início da sonda, o alvo do encerramento e a precedência terminal. Excedem o código as frases sobre ausência de nova parada ou consulta após o fim da saída, a trava curta e a identificação temporal de pipe retido. As retentativas podem durar indefinidamente. Z70–Z74. |
| §1.9.6 | **ABERTO** | Conferem a marca comum de fechamento, a precedência, a releitura da última linha, o hash em fluxo e as 39 esperas de 250 ms na substituição. O prazo pelo controle do servidor começa depois de uma aquisição sem prazo em `adm`. O caminho inconclusivo pode publicar um `RITO_RC` que o filho nunca devolveu. Z72 e Z75. |
| §1.9.7 e §4.3 | FECHADO_COM_LIMITE | Conferem os portões de parecer, manifesto, páginas, selo-base, entradas e TeX. Comparei o pino do manifesto Lean aos bytes embutidos. A fonte exige as nove revisões e o mesmo limiar de Mathlib. O literal fornecido tem 12 bytes e SHA-256 abreviado `d2d309a7716afc30`. O predicado admite CR/LF nas pontas e recusa a fala anterior. `rodada_v414.py:126–139, 739–857`, `um.py:234111–234125, 327425–327445` |
| (a) | RESIDUO_DECLARADO | Verdadeiro e suficiente quanto à janela. O lançador passa `-Port 8081` sem PID. A atuação do script sobre supervisores e a chamada a `nvidia-smi` ficam **[DECLARADO]**. `rodada_v414.py:404–410, 589–606` |
| (b) | **ABERTO** | A falha de confirmação e o descarte de bytes após abandonar a leitura são verdadeiros. A declaração é insuficiente quanto à retentativa sem par final e à distinção entre retenção e bytes finais acumulados. Z73 e Z74. |
| (c) | RESIDUO_DECLARADO | Verdadeiro e suficiente. Sem registro compatível, com 22 ou com códigos divergentes, o conferidor recusa. `rodada_v414.py:1284–1298`, `conferir_pos_rodada_v414.py:38–60` |
| (d) | RESIDUO_DECLARADO | Verdadeiro e suficiente no alcance declarado. A vigilância depende da porta. O carregamento antes da escuta e a duração ficam **[DECLARADO]**. O conferidor recusa selo ausente ou pilar sem `all_verified is True`. `rodada_v414.py:1005–1014`, `conferir_pos_rodada_v414.py:63–65, 112–114` |
| (e) | RESIDUO_DECLARADO | Verdadeiro e suficiente. A restauração precede o par final. O conferidor lê o par gravado e o código do processo fica fora da leitura. Escrita síncrona em console de teste com pipe sem dreno pode bloquear. `rodada_v414.py:151–155, 1208–1321`, `conferir_pos_rodada_v414.py:38–60` |

**Conferidor.** Os bytes são os mesmos da REV15 à REV22. O diff tem uma quebra de linha. Reapliquei 46 checagens até o portão de importação. Obtive **41/46** com o rastreio sem par, **44/46** com cada par sintético de código 0 e 18 e **42/46** com código 19, que falhou nas duas checagens do par. Com 0 e 18, as únicas recusas foram `all_verified` e veredito de `cunhagens_v394` e `the_iald_index`, já previstas no §3. As checagens exercitadas não revelaram exigência nova. A rodada real ainda precisa satisfazer essas duas comparações e a releitura final.

**Testes.** Conferi as fontes e suas saídas gravadas com **158 verificações do lançador, 27 do conferidor, 17 do job real e 27 dos auxiliares reais**. O ensaio do pipe real mede bytes, vazio com escritor aberto, EOF e herança da escrita pelo neto. Ele exercita as primitivas. Os testes integrados do controlador usam dublês. O caso dos 4 MiB usa um limiar reduzido de 100.000 bytes. O caso Z69 verifica a ordem das linhas de admissão e fechamento. O ensaio com oito threads verifica linhas inteiras, enquanto Z72 exercita uma gravação pendente durante a admissão.

**Examinei.** Recalculei **104 pinos** no escopo. O candidato tem **51.107.717 bytes**, coincide com a cópia do rastreio e com o pino de todas as revisões da REV10 à REV22. Comparei byte a byte as páginas da REV10 à REV22, com SHA-256 abreviado `70ee192d96cbdc65` em PT e `1ec882b2132990d9` em EN. Conferi os três arquivos autorizados da v413, os diffs, o lançador, o conferidor, as fontes formais pertinentes e as evidências gravadas.

**Ficaram fora.** Guarda privada e seus marcadores, `.lake`, `cache`, fala custodiada, recibo definitivo, script da casa, rede, serviço ao vivo e inspeção visual de PDFs. A primeira sonda do conferidor chegou a tentar importar a cópia do candidato no rastreio e parou na linha 54 por falta de `numpy`, antes do rito. Repeti a sonda com esse ramo removido. A rodada completa, a releitura final e os ensaios reais ficaram fora da execução desta revisão. O Atlas e a memória comum ficaram fora do perímetro, e a conferência ficou sem recibo ACOM.
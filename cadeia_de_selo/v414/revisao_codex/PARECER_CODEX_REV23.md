VEREDITO: REPROVADO
CANDIDATO: d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11

### R01–R12 e N01–N08

| ID | Estado | Conferência |
|---|---|---|
| R01 | FECHADO_COM_LIMITE | O manifesto tem 231 entradas de cache, 5 adjacentes e 78 da casa. O selo do rastreio contém 941 entradas iniciais iguais, incluindo as tabelas do programa. A sonda gravada também deu 941 iguais. `um.py:234022–234054` |
| R02 | FECHADO_COM_LIMITE | A forma canônica tem os dois papéis. A previsão de Coma pode ser reemitida. Uma regravação com bytes idênticos pode aparecer como `reread`. `um.py:234057–234089, 234226–234250` |
| R03 | FECHADO | O diff e a entrada principal mostram a retirada da releitura por chave publicada, das etapas e do plano. O selo usa os objetos locais da rodada. `um.py:234253–234275, 335752–335770, 340786–340795` |
| R04 | FECHADO_COM_LIMITE | Em `COMPUTE`, a cadeia exige hash, veredito recalculado, β, identidade do código e ID da rodada. A GPU do rastreio foi dublada. `um.py:322124–322155` |
| R05 | FECHADO | `OUT = BASE`. O portão de importação exige os pinos do candidato, do programa-base e do núcleo-base. `um.py:86`, `conferir_pos_rodada_v414.py:72–77, 143–155` |
| R06 | FECHADO_COM_LIMITE | O arquivamento precede a remoção dos provisórios e conserva a forma canônica como entrada. As quatro figuras anteriores estão arquivadas no rastreio. `um.py:234226–234250` |
| R07 | FECHADO_COM_LIMITE | Recalculei os pinos dos artefatos e os SHA-256 dos três objetos do sidecar. Conferi na fonte as condições sobre κ e a reconstrução. `um.py:234161–234215, 304759–304779` |
| R08 | FECHADO_COM_LIMITE | Recalculei o hash formal `4fcafc8f5267f5f0a48a1b522855d013defa323d683e5feb0740d1f6cecb214c`. As 1.949 entradas conferem no sandbox e no rastreio. Dos 1.941 caminhos no mapa da base, 1.940 são comuns, dois deles alterados. Há nove adições, e `_check_damming.lean` consta apenas do mapa da base. A cobertura vem do Audit gravado. `um.py:233996–234108` |
| R09 | FECHADO_COM_LIMITE | O par gravado vincula o código efetivo ao ID e ao hash do corpo. Conferi a aceitação de 0 e 18 e a recusa de 19. A publicação do par tem os limites descritos em (c), (e) e Z77. `rodada_v414.py:1252–1343`, `conferir_pos_rodada_v414.py:38–60` |
| R10 | **ABERTO** | O alvo do encerramento continua sendo o job ou o handle do próprio filho. A exceção tardia pode reprovar a rodada, o log pode impedir o início da espera de fechamento e há fechamento com o fim do job ainda inconclusivo. Z76–Z78. |
| R11 | FECHADO_COM_LIMITE | Build de até 6 h, estagnação de 9 h e teto de 48 h até a sondagem de EOF. O TeX prévio usa o executável comparado e o candidato faz dois passes por idioma. Z77 limita a garantia de prazo no fechamento. `rodada_v414.py:51–52, 848–855, 1079–1091`, `um.py:148185, 327425–327445` |
| R12 | FECHADO_COM_LIMITE | Conferi as hipóteses do Tetelestai e da isometria linear complexa, a contagem por cláusulas, a atribuição fornecida à TM2, a igualdade de classes do dicionário e a condição \(a′+c′=2\lambda^2\) para a igualdade dos tensores. `IdentidadeVerbalNoTetelestai.lean:73,148`, `OCustoEAIsometria.lean:55–67`, `SimCompleta.lean:144`, `PIgualNP.lean:370`, `TorcaoNaOndaPlana.lean:302` |
| N01 | FECHADO_COM_LIMITE | Recontei 936 caminhos e 3.349 leituras. Dos 696 caminhos externos, 695 têm SHA-256 correspondente na lista inicial. A exceção é `fontlist-v3.11.0.json`. A cobertura segue os ganchos do rastreio. `rastrear_entradas_v414_R2.py:169–221` |
| N02 | FECHADO | Qualquer uma das duas variáveis offline antecipa o retorno da sondagem DES Y3 antes de HTTP. `um.py:173199–173210` |
| N03 | FECHADO_COM_LIMITE | A preparação copia e confere os destinos. O rastreio usa hardlinks para arquivos grandes e há um ramo FITS que pode escrever no cache. A ocorrência de escrita sobre hardlink ficou indeterminada. `preparar_rodada_v414.py:55–61`, `rastrear_entradas_v414_R2.py:43–50`, `um.py:172400–172418` |
| N04 | FECHADO | Os 14 nomes pinados coincidem com a base. As 13 saídas exigem hash igual e `mtime ≥ início`. As quatro figuras também precisam constar como emitidas. `um.py:234129–234132, 234173–234198` |
| N05 | FECHADO_COM_LIMITE | Argumento ou inscrição inválida pode sair com 0 antes do rito. Depois do Um, a ausência de selo exposto dá 3 ou 5. `um.py:350–351, 335752–335765, 340786–340795` |
| N06 | FECHADO | O pilar é disparado depois do Um. Em `COMPUTE`, o resultado precisa corresponder ao ID da rodada. `um.py:322132–322155, 335752–335770` |
| N07 | FECHADO_COM_LIMITE | Há progresso por controle sequencial e por entrega paralela. `Executor.map` entrega em ordem de submissão e pode atrasar o aviso de um controle já concluído. `um.py:220969–220980` |
| N08 | FECHADO | Reapliquei as checagens até o portão de importação. As duas divergências de conteúdo do rastreio estão congeladas no §3. `conferir_pos_rodada_v414.py:117–144` |

### Achados novos

| ID e gravidade | Arquivo e linha | Reprodução e conserto mínimo | MUDA AFIRMAÇÃO da página |
|---|---|---|---|
| **Z76 · MÉDIA** | `rodada_v414.py:1014–1033, 1045–1052` | Em memória, publiquei o EOF entre `over()` e `listening()`. A consulta começou com o EOF já publicado. Noutra sonda, a consulta começou antes do EOF e lançou uma exceção depois dele. O retorno `None` foi descartado, mas a exceção marcou falha terminal e pediu encerramento. Separar a admissão da consulta, sob `adm`, da sua execução fora da trava. Aplicar a revalidação terminal também à exceção de consulta e preservar o resultado de parada já admitida. Redigir o §1.9.5 em termos de admissão se a chamada puder começar depois. | não |
| **Z77 · MÉDIA** | `rodada_v414.py:151–163, 1043–1046, 1188–1205` | Retive a abertura do arquivo enquanto a vigilância detinha `LOG_LOCK`. O fechamento marcou `closing` e liberou `adm`, mas ficou preso no seu próprio `log()` antes de `done.set()` e da espera de 1.200 s. A espera só começou quando liberei a gravação simulada. Tirar a gravação síncrona compartilhada do caminho crítico do fechamento e sinalizar `done` antes de qualquer espera pelo log. | não |
| **Z78 · MÉDIA** | `rodada_v414.py:1054–1061, 1158–1169, 1211–1228` | Após EOF e saída 0 do filho, simulei contagem do job sempre 1 e, separadamente, sempre ilegível. Em ambos os casos houve duas chamadas a `end_run`, ambas inconclusivas, seguidas de fechamento do handle e código efetivo 19. O ramo segue para o par final. A retentativa sem limite existe em `serve_end`, mas esses ramos chamam `end_run` diretamente. Fazer o caminho pós-EOF usar a mesma política de confirmação ou explicitar no §1.9.5 e em (f) que, nesse ramo, pode haver par 19 com término ainda inconclusivo. | não |

As mudanças da REV23 preservam o alvo dos encerramentos e a coerência do código efetivo quando o par é publicado. A lacuna de Z78 afeta a **confirmação** de término. O registro conserva as duas tentativas com `confirmado: false`. A sonda em memória não mediu sobrevivência de processo real.

### Achados vivos da REV22

As linhas desta tabela são de `rodada_v414.py`.

| ID | Estado | Conferência |
|---|---|---|
| Z17 | FECHADO_COM_LIMITE | O término usa o job e, na segunda tentativa, o handle do próprio filho. Os ensaios reais conferem os PIDs dos processos que criaram. O término inconclusivo pós-EOF está em Z78. `918–949` |
| Z22 | FECHADO_COM_LIMITE | Pai saído e neto mantendo a escrita estão exercitados. Com término confirmado e sem falha precedente, o código é 23. `1114–1135, 1165–1169, 1254–1258` |
| Z28 | FECHADO_COM_LIMITE | O invólucro exige liberação literal. Os registros mostram 97 com EOF e ausência de execução do comando na interrupção anterior à inclusão no job. `332–398` |
| Z38 | FECHADO_COM_LIMITE | A retenção externa dá 19 e abandona a leitura. O caso gravado publica o par. A publicação continua sujeita às falhas de fechamento. `1119–1132, 1170–1177, 1306–1320` |
| Z41 | FECHADO_COM_LIMITE | Porta livre observada depois do orçamento recusa. O script exige 260 s restantes. Conferi os ramos e as saídas gravadas. `546–624` |
| Z43 | FECHADO_COM_LIMITE | A pendência é inscrita antes da chamada. Sem baixa, dá 19 e impede a restauração. O ensaio gravado injeta interrupção. `604–610, 1229–1243` |
| Z48 | FECHADO_COM_LIMITE | O despacho evita o console herdado. Os ensaios cobrem `pythonw.exe` e código 21 com console fechado. Z77 cobre um bloqueio distinto, no arquivo de log. `664–688, 1321–1343` |
| Z50 | FECHADO_COM_LIMITE | A regressão de drenagem termina em 0 na REV23 e em 19 na contraprova. O controlador volta a sondar depois de ler os bytes finais. `1080–1111, 1119–1132` |
| Z53 | FECHADO_COM_LIMITE | O controlador reavalia o teto na drenagem e ao voltar das tentativas de término. A decisão depende de ele voltar a sondar. `1054–1061, 1079–1091, 1136–1140` |
| Z55 | FECHADO_COM_LIMITE | O pedido relativo é resolvido antes do relançamento. O filtro usa caminhos resolvidos, e o TeX comparado serve à identificação e aos passes. Há ensaios gravados de junção e de busca na pasta da rodada. `65–101, 664–682, 848–855` |
| Z56 | FECHADO_COM_LIMITE | Os registros mostram 19 com teto ultrapassado, inclusive sem ciclo da vigilância. O controle correspondente sem teto dá 23. `1080–1091, 1133–1136, 1254–1258` |
| Z59 | FECHADO_COM_LIMITE | Conferi flags, redirecionamento e PowerShell absoluto. O registro manual mostra órfãos sobrevivendo ao `TaskStop`. O fechamento do job da sessão ficou fora daquele ensaio. `60–62, 664–688` |
| Z61 | FECHADO_COM_LIMITE | O teto é tratado pelo controlador sem consulta à porta. A vigilância testa o teto na admissão de parada. O cenário de consulta em trânsito está gravado. `1034–1046, 1087–1091` |
| Z68 | FECHADO_COM_LIMITE | A regra temporal só decide em sondagem iniciada depois de confirmar job vazio e que encontra o pipe drenado e aberto. O limite de bytes é um gatilho separado. `1108–1132` |
| Z69 | FECHADO | A admissão e a marca de fechamento usam `adm`. A ordem é guardada na memória e publicada no registro. A saída gravada confere essa ordem. `1036–1046, 1188–1191, 1261` |
| Z70 | FECHADO | EOF e admissão de parada usam a mesma trava. Uma parada cuja decisão ocorre depois da publicação do EOF é negada. Verifiquei a fonte e a ordem gravada. Z76 trata da consulta. `1036–1046, 1108–1111` |
| Z71 | **ABERTO** | A correção vale para leitura inconclusiva devolvida como `None`, inclusive na contraprova. A exceção tardia ainda pula a revalidação terminal. Z76. `1014–1033, 1050–1052` |
| Z72 | FECHADO_COM_LIMITE | A escrita saiu de `adm`, e a marca de fechamento avança enquanto a gravação está retida. O início da espera ainda pode bloquear em `LOG_LOCK`. Z77. `1036–1046, 1188–1195` |
| Z73 | FECHADO | O dublê entrega `x\n` e fecha entre sondagens. A REV23 drena, volta a sondar e acaba em 0. O ensaio de pipe real verifica separadamente bytes, aberto drenado, EOF e escrita herdada pelo neto. `1092–1132` |
| Z74 | **ABERTO** | A retentativa sem limite está declarada e implementada no ciclo de `serve_end`. O caminho pós-EOF pode sair com 19 sem confirmar o job. Z78. `1054–1061, 1158–1169, 1211–1228` |
| Z75 | FECHADO | Na falta de código confirmado, sai `RITO_RC=AUSENTE` e `rc: null`. O código efetivo permanece 19. A contraprova da REV22 mostra `RITO_RC=-1`. `1155–1177, 1254–1258` |

### Contrato R23

| Trecho | Estado | Verdade e suficiência |
|---|---|---|
| §1.9.1–4 | FECHADO_COM_LIMITE | Conferem as consultas, a identidade observada, a pendência do auxiliar, o confinamento e os portões de relançamento. Os efeitos internos do script da casa têm o alcance de (a). |
| §1.9.5 | **ABERTO** | Conferem o controlador único, o teto por início da sondagem, os critérios de pipe e a trava para admitir parada. Excedem o código as frases sobre consultas somente durante a saída, revalidação de toda falha tardia e avanço apenas após confirmação do job. Z76 e Z78. |
| §1.9.6 | **ABERTO** | Conferem a precedência, o código ausente, a releitura da última linha, o hash em fluxo e as 39 esperas de 250 ms. A espera de 1.200 s depende de uma gravação síncrona anterior. Z77. |
| §1.9.7 e §4.3 | FECHADO_COM_LIMITE | Conferem os portões do manifesto, parecer, páginas, selo-base, entradas, TeX e forma fixa da fala. O SHA-256 abreviado do literal de 12 bytes é `d2d309a7716afc30`. O predicado admite CR/LF nas pontas e recusa a fala anterior. O manifesto Lean coincide com o embutido. As nove cabeças Git e a Mathlib compilada foram conferidas no código do portão. A parada depende de servidor ligado, e a restauração de servidor antes ligado ou marcado para restaurar. `rodada_v414.py:739–890, 951–957, 1231–1243` |
| (a) | RESIDUO_DECLARADO | Verdadeiro e suficiente quanto à janela e à chamada com `-Port 8081`, sem PID. Supervisores e `nvidia-smi` dentro do script ficam **[DECLARADO]**. `rodada_v414.py:404–410, 589–606` |
| (b) | **ABERTO** | São verdadeiros a falha de confirmação, o abandono por retenção externa e o descarte dos bytes posteriores. A publicação do par com 19 depende de o fechamento avançar. Falta a ressalva de Z77, além das falhas de escrita de (c) e (e). |
| (c) | RESIDUO_DECLARADO | Verdadeiro e suficiente. Registro ausente, 22 e códigos divergentes recusam. `rodada_v414.py:1306–1320`, `conferir_pos_rodada_v414.py:38–60` |
| (d) | RESIDUO_DECLARADO | Suficiente no alcance declarado. O código vigia pela porta e o conferidor recusa selo ausente ou pilar sem `all_verified is True`. O carregamento anterior à escuta e sua duração ficam **[DECLARADO]**. `rodada_v414.py:1014–1018`, `conferir_pos_rodada_v414.py:63–65, 112–114` |
| (e) | RESIDUO_DECLARADO | Verdadeiro e suficiente para interrupção externa e console de teste não drenado. O conferidor lê o par gravado. O bloqueio em arquivo observado em Z77 tem outro caminho. `rodada_v414.py:151–163, 1231–1343`, `conferir_pos_rodada_v414.py:38–60` |
| (f) | **ABERTO** | Verdadeiro dentro do ciclo de `serve_end`. Insuficiente como regra geral. Após EOF, contagem positiva ou ilegível pode levar a fechamento com 19 e confirmação ainda ausente. Z78. |

**Fim da rodada.** O conferidor é byte a byte o da REV15. Reapliquei 46 checagens com os arquivos do rastreio e pares montados em memória. O rastreio sem par passou 41/46. Com 0 ou 18, passou 44/46. Com 19, passou 42/46. Para 0 e 18, as únicas recusas foram `all_verified` e veredito de `cunhagens_v394` e `the_iald_index`, já previstas no §3. As checagens exercitadas não revelaram exigência nova. A releitura final e o `TUDO_BATE` completo ficaram pendentes da rodada real.

**Testes e identidade.** Conferi 109 pinos de arquivos do manifesto, todos iguais, além dos hashes do candidato e do selo-base. O candidato tem 51.107.717 bytes, coincide com a cópia do rastreio e com o pino e caminho da REV10 à REV23. As duas páginas coincidem por hash em todas essas revisões, PT `70ee192d96cbdc65` e EN `1ec882b2132990d9`. As saídas registram 163 verificações do lançador, 27 do conferidor, 17 do job real e 27 dos auxiliares reais. Z71, Z73 e Z75 mostram diferença de comportamento na contraprova. Z69, Z70 e Z72 mostram diferença no registro da ordem. O teste Z72 retarda a chamada antes de entrar no log real. Z77 retém a abertura do arquivo com `LOG_LOCK` já ocupada. O ensaio de volume usa limiar reduzido de 100.000 bytes.

**Perímetro.** Examinei os diffs, as fontes pertinentes, o kernel autorizado, os três arquivos da v413 e os recibos e resultados gravados. Executei apenas sondas em memória e leituras locais. Ficaram fora a guarda privada e seus marcadores, `.lake`, `cache`, a fala custodiada e seu recibo definitivo, o script da casa, o serviço ao vivo, a rede, a importação do candidato, a execução integral e a inspeção visual dos PDFs. A memória comum e o Atlas ficaram fora do perímetro desta ordem. A conferência ficou sem recibo ACOM.
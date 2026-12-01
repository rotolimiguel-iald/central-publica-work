VEREDITO: REPROVADO
CANDIDATO: d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11

A REV24 corrige a exceção tardia da consulta e impede o religamento do servidor quando o fim da árvore não foi confirmado. A reprovação fica no lançador e no contrato. O prazo de 30 s limita a espera **pela trava** do log. Em uma sonda em memória do fechamento, o controlador sinalizou `done`, obteve o controle do servidor e ficou bloqueado na abertura do próprio log, antes da espera pela vigilância. Os achados desta revisão **não mudam afirmações da página R10**.

### R01–R12 e N01–N08

| ID | Estado | Conferência |
|---|---|---|
| R01 | FECHADO_COM_LIMITE | Recontei 231 entradas de cache, 5 adjacentes e 78 da casa no manifesto. O selo do rastreio registra 941 iguais, incluindo tabelas internas. A sonda gravada também deu 941 iguais. `um.py:234022–234054` |
| R02 | FECHADO_COM_LIMITE | A forma canônica é entrada e saída. A previsão de Coma pode ser reemitida. Bytes idênticos podem constar como `reread`. `um.py:234057–234089, 234226–234250` |
| R03 | FECHADO | O diff e a entrada principal confirmam a retirada da releitura por chave publicada, das etapas e do plano. A exposição do selo usa os objetos da rodada. `um.py:234253–234275, 335752–335770, 340786–340795` |
| R04 | FECHADO_COM_LIMITE | Em `COMPUTE`, o código exige hash, veredito recalculado, β, identidade do código e ID da rodada. A GPU do rastreio foi dublada. `um.py:322124–322155` |
| R05 | FECHADO | `OUT = BASE`. O portão de importação exige os pinos do candidato, do programa-base e do núcleo-base. `um.py:86`, `conferir_pos_rodada_v414.py:72–77, 143–155` |
| R06 | FECHADO_COM_LIMITE | A fonte arquiva antes de apagar os provisórios e preserva a forma canônica como entrada. Vi as quatro figuras anteriores arquivadas no rastreio. `um.py:234226–234250` |
| R07 | FECHADO_COM_LIMITE | Recalculei os pinos e os SHA-256 dos três objetos do sidecar. Conferi na fonte as condições de κ e de reconstrução. `um.py:234161–234215, 304759–304779` |
| R08 | FECHADO_COM_LIMITE | Recalculei `4fcafc8f5267f5f0a48a1b522855d013defa323d683e5feb0740d1f6cecb214c` pelas 1.949 entradas no sandbox e no rastreio. Há 1.940 caminhos comuns à base, dois com bytes alterados, nove adições e `_check_damming.lean` só no mapa-base. A cobertura vem do Audit gravado. `um.py:233996–234108` |
| R09 | FECHADO_COM_LIMITE | Conferi o vínculo entre ID, código e hash do corpo, a aceitação de 0 e 18 e a recusa de 19. A emissão do par depende de o fechamento avançar. `rodada_v414.py:1284–1361`, `conferir_pos_rodada_v414.py:38–60` |
| R10 | **ABERTO** | O job e o handle do próprio filho continuam delimitando o alvo. A parada indevida após a exceção tardia foi corrigida. O bloqueio síncrono ainda pode impedir o controlador de encerrar a árvore ou concluir o fechamento. Z79. |
| R11 | FECHADO_COM_LIMITE | Build de até 6 h, estagnação de 9 h e teto de 48 h aferido pelo início da sondagem. O TeX prévio usa o executável comparado e o candidato faz dois passes por idioma. Os prazos dependem de o controlador voltar a sondar. `rodada_v414.py:51–52, 854–861, 1091–1103`, `um.py:148185, 327425–327445` |
| R12 | FECHADO_COM_LIMITE | Conferi no Lean as hipóteses do Tetelestai e da isometria linear complexa, a contagem por cláusulas, a atribuição fornecida à TM2, a igualdade de classes do dicionário e a condição \(a′+c′=2\lambda^2\) para a igualdade dos tensores. `IdentidadeVerbalNoTetelestai.lean:73,148`, `OCustoEAIsometria.lean:55–67`, `SimCompleta.lean:144`, `PIgualNP.lean:370`, `TorcaoNaOndaPlana.lean:302` |
| N01 | FECHADO_COM_LIMITE | Recontei 936 caminhos, 3.349 leituras e 695 correspondências SHA-256 entre 696 caminhos externos. A exceção é `fontlist-v3.11.0.json`. A cobertura se limita aos ganchos do rastreio. `rastrear_entradas_v414_R2.py:169–221` |
| N02 | FECHADO | Qualquer uma das duas variáveis offline antecipa o retorno da sondagem DES Y3. `um.py:173199–173210` |
| N03 | FECHADO_COM_LIMITE | A preparação copia e confere os destinos. O rastreio usa hardlinks para arquivos grandes e há um ramo FITS que pode escrever no cache. A ocorrência de escrita sobre hardlink ficou indeterminada. `preparar_rodada_v414.py:55–61`, `rastrear_entradas_v414_R2.py:43–50`, `um.py:172400–172418` |
| N04 | FECHADO | Os 14 nomes e os hashes conferem no rastreio. A fonte exige `mtime ≥ início` para as 13 saídas e presença das quatro figuras na lista de emitidas. `um.py:234129–234132, 234173–234198` |
| N05 | FECHADO_COM_LIMITE | Argumento ou inscrição inválida pode sair com 0 antes do rito. Depois do Um, a ausência de selo exposto dá 3 ou 5. `um.py:350–351, 335752–335765, 340786–340795` |
| N06 | FECHADO | O pilar é disparado depois do Um. Em `COMPUTE`, seu resultado precisa corresponder ao ID da rodada. `um.py:322132–322155, 335752–335770` |
| N07 | FECHADO_COM_LIMITE | Há progresso por controle sequencial e por entrega paralela. `Executor.map` entrega em ordem de submissão e pode atrasar o aviso de um controle já concluído. `um.py:220969–220980` |
| N08 | FECHADO | Reapliquei as 46 checagens até o portão de importação. As diferenças de conteúdo ficaram restritas às duas previstas no §3. `conferir_pos_rodada_v414.py:117–144` |

### Achados novos

| ID e gravidade | Arquivo e linha | Reprodução e conserto mínimo | MUDA AFIRMAÇÃO da página |
|---|---|---|---|
| **Z79 · MÉDIA** | `rodada_v414.py:152–169, 924–943, 1189–1217, 1340–1361`. `CONTRATO_v414_R24.md:21–24` | Executei o trecho do fechamento em memória com a trava livre e retive o `open()` do log depois da aquisição. A marca, `done` e a aquisição de `ctl` ocorreram. O `join` só começou quando liberei a abertura. Em outra sonda, uma segunda linha desistiu pela espera da trava enquanto a primeira continuava presa. A mesma chamada síncrona precede `job_terminate`. Retirar a gravação síncrona do log e do console do caminho de controle e encerramento, com espera limitada para entrega e falha explícita. Qualificar a emissão do par pela disponibilidade da escrita dos arquivos finais. | não |
| **Z80 · BAIXA** | `rodada_v414.py:1223–1266`. `CONTRATO_v414_R24.md:21–22` | Executei o trecho com filho saído e contagem ilegível. Com `was_on=True`, o registro trouxe `servidor_religado: false` e o marcador ficou. Com `was_on=False`, o campo ficou ausente e o marcador foi removido. Ambos registraram árvore inconclusiva e nenhum tentou religar. Qualificar no contrato o campo e a preservação do marcador pela existência de restauração prevista. | não |
| **Z81 · BAIXA** | `rodada_v414.py:1093–1098, 1148–1150, 1163–1181`. `CONTRATO_v414_R24.md:24(f)` | O caso gravado Z75 faz `pipe_peek()` devolver `None` com o término ainda inconclusivo. A leitura é abandonada sem EOF, o lançador segue ao fechamento e publica 19 com `RITO_RC=AUSENTE`. A retentativa sem limite vale enquanto o controlador continua sondando. Explicitar em (f) o abandono por falha de leitura, além do caminho após EOF. | não |

### Achados vivos da REV23

As linhas abaixo são de `rodada_v414.py`.

| ID | Estado | Como verifiquei |
|---|---|---|
| Z17 | FECHADO_COM_LIMITE | `924–955, 1223–1246`. O alvo é o job ou o handle do próprio filho. O ensaio real verifica os PIDs que criou. Z79 limita o avanço até esse encerramento. |
| Z22 | FECHADO_COM_LIMITE | `1126–1148, 1170–1181, 1272–1276`. O caso de pai saído e neto segurando o pipe dá 23 se o fim for confirmado e nenhuma falha precedente prevalecer. Conferi os casos gravados com e sem confirmação. |
| Z28 | FECHADO_COM_LIMITE | `338–404`. A liberação é literal. As saídas gravadas mostram 97 com EOF, ausência de execução antes da inclusão e saída do auxiliar pelo próprio handle. |
| Z38 | FECHADO_COM_LIMITE | `1133–1144, 1148–1162, 1284–1338`. A retenção externa causa 19 e abandono da leitura. O caso gravado emite o par. A garantia geral de emissão fica aberta em (b). |
| Z41 | FECHADO_COM_LIMITE | `552–629`. Conferi o ramo que recusa porta livre após o prazo, a guarda de 260 s antes do script e as saídas correspondentes. |
| Z43 | FECHADO_COM_LIMITE | `610–616, 1247–1264`. A pendência é inscrita antes da chamada. A interrupção gravada deixou a pendência, produziu 19 e impediu a restauração. |
| Z48 | FECHADO_COM_LIMITE | `670–694, 1340–1361`. Os ensaios gravados cobrem `pythonw.exe`, pedido relativo e código 21 com console fechado. O console desprendido ainda faz I/O síncrono. |
| Z50 | FECHADO_COM_LIMITE | `1091–1144`. O controlador lê os bytes disponíveis e volta a sondar. O caso de entrega final e fechamento dá 0. |
| Z53 | FECHADO_COM_LIMITE | `1066–1073, 1091–1103, 1148–1152`. O controlador volta a aferir o teto quando retoma a sondagem. Z79 pode impedir essa retomada. |
| Z55 | FECHADO_COM_LIMITE | `65–101, 680–688, 854–861`. Conferi o caminho absoluto do pedido, o filtro pelo caminho resolvido e o mesmo TeX na identificação e nos passes. Há ensaios de junção e busca na pasta da rodada. |
| Z56 | FECHADO_COM_LIMITE | `1091–1103, 1145–1148, 1272–1276`. Os registros mostram 19 com o teto ultrapassado, inclusive sem ciclo da vigilância. O controle correspondente dá 23. |
| Z59 | FECHADO_COM_LIMITE | `60–62, 670–694`. As flags, o redirecionamento e o PowerShell absoluto conferem. O registro manual observou órfãos sobrevivendo ao `TaskStop`. O fechamento do job da sessão ficou fora desse ensaio. |
| Z61 | FECHADO_COM_LIMITE | `1048–1058, 1091–1103`. O controlador trata o teto sem consulta à porta. A vigilância lê relógio e estado sob `adm` antes de admitir parada. Conferi o caso gravado com consulta em trânsito. |
| Z68 | FECHADO_COM_LIMITE | `1129–1144`. O prazo de retenção externa só decide em sondagem iniciada após job vazio e que encontra o pipe drenado e aberto. O limite de bytes é um gatilho separado. |
| Z71 | FECHADO | `1019–1045`. `None` e exceções ordinárias da consulta passam pela admissão por tentativa e pela revalidação antes de virarem falha terminal. Os casos gravados preservam 0 após EOF. |
| Z72 | FECHADO_COM_LIMITE | `1048–1058, 1200–1217`. A marca avança sem gravar sob `adm`, e `done` antecede o log do fechamento. Uma escrita feita pelo próprio controlador ainda pode prendê-lo. Z79. |
| Z74 | FECHADO_COM_LIMITE | `1066–1073, 1093–1098, 1148–1150, 1223–1233`. A retentativa continua durante a sondagem. Após EOF há fechamento limitado. Falha de leitura também pode encerrar a sondagem sem EOF. Z81. |
| Z76 | FECHADO | `1019–1045`. A admissão é sob a trava e a chamada ocorre fora dela. O caso gravado de exceção tardia dá 0 na R24 e 19 na REV23. |
| Z77 | **ABERTO** | `152–169, 1200–1217`. O caso anterior de espera pela trava foi corrigido e a espera por `ctl` começa antes do log do fechamento. A sonda Z79 reproduziu o bloqueio na própria abertura do log pelo controlador. |
| Z78 | FECHADO_COM_LIMITE | `1223–1266, 1272–1276`. A falta de confirmação dá 19, fica explícita no registro e impede religamento. O caso gravado com restauração prevista retém o marcador. Sem restauração prevista, vale Z80. |

### Contrato R24

| Trecho | Estado | Verdade e suficiência |
|---|---|---|
| §1.9.1–4 | FECHADO_COM_LIMITE | Conferem as consultas, a identidade observada, a pendência do auxiliar, o confinamento, a liberação literal e os portões de relançamento. Os efeitos internos do script da casa têm o alcance de (a). A saída imediata do chamador e os prazos de controle dependem do avanço do I/O síncrono. |
| §1.9.5 | **ABERTO** | Conferem o controlador único, a admissão por tentativa e a revalidação da exceção ordinária. Uma tentativa admitida pode começar após a publicação do EOF. Os 30 s limitam a aquisição da trava, e a própria gravação pode impedir o próximo passo. Z79–Z81 delimitam as frases sobre avanço, marcador e retentativas. |
| §1.9.6 | **ABERTO** | Conferem `done` antes do log do fechamento, as esperas parametrizadas, a precedência, o código ausente, a releitura da última linha, o hash em fluxo e as 39 esperas de 250 ms. A escrita síncrona ainda pode impedir que o fechamento chegue à próxima espera ou ao par final. O campo e o marcador dependem de restauração prevista. Z79–Z80. |
| §1.9.7 e §4.3 | FECHADO_COM_LIMITE | Conferem os portões de manifesto, parecer, páginas, selo-base e TeX. O manifesto Lean do sandbox coincide com o pino. Conferi no código a exigência das nove cabeças Git e da Mathlib compilada. O predicado da fala admite CR/LF nas pontas, aceita o literal de 12 bytes com SHA-256 abreviado `d2d309a7716afc30` e recusa a fala anterior. O religamento exige saúde quando há restauração prevista e as condições de segurança permitem. `rodada_v414.py:511–546, 633–645, 749–886, 1247–1264` |
| (a) | RESIDUO_DECLARADO | Verdadeiro e suficiente quanto à janela e à invocação com `-Port 8081` sem PID. Supervisores e `nvidia-smi` dentro do script ficam **[DECLARADO]**. `rodada_v414.py:410–416, 595–612` |
| (b) | **ABERTO** | São verdadeiros o 19 por confirmação falha ou retenção externa, o abandono e o descarte das escritas posteriores. A publicação do par depende de avanço do fechamento. A frase que exclui bloqueio por gravação presa é falsa no caso Z79. |
| (c) | RESIDUO_DECLARADO | Verdadeiro e suficiente. A correção pode deixar linha e registro em estados diferentes, e o conferidor recusa ausência, divergência ou 22. `rodada_v414.py:1324–1338`, `conferir_pos_rodada_v414.py:38–60` |
| (d) | RESIDUO_DECLARADO | Suficiente no alcance declarado. A vigilância consulta a porta e o conferidor recusa selo ausente ou pilar sem `all_verified is True`. O carregamento anterior à escuta e sua duração ficam **[DECLARADO]**. `rodada_v414.py:1019–1027`, `conferir_pos_rodada_v414.py:63–65, 112–114` |
| (e) | RESIDUO_DECLARADO | Verdadeiro e suficiente no alcance do par da rodada. O conferidor lê os arquivos gravados, sem observar a saída do processo. O console em pipe sem drenagem pode bloquear. A escrita síncrona no console do desprendido é o caminho adicional de Z79. `rodada_v414.py:152–169, 1324–1361`, `conferir_pos_rodada_v414.py:38–60` |
| (f) | **ABERTO** | A retentativa por `serve_end` e as tentativas limitadas após EOF conferem, assim como o 19 com árvore inconclusiva no fechamento. Falta o abandono por erro de leitura sem EOF, demonstrado em Z81. O fechamento do último handle pode ocorrer na saída do lançador quando a vigilância permanece viva. `rodada_v414.py:1066–1073, 1093–1098, 1223–1246` |

### Testes, fim da rodada e perímetro

- **Identidade.** O candidato tem 51.107.717 bytes e coincide com a cópia do rastreio. Os manifestos da REV10 à REV24 pinam o mesmo caminho e SHA-256. Recalculei as duas páginas em todas essas revisões. Os SHA-256 abreviados são `70ee192d96cbdc65` em PT e `1ec882b2132990d9` em EN. Conferi 115 pinos da REV24, todos iguais, e excluí o marcador da guarda privada. O pino do selo-base também confere.
- **Regressão e alcance dos testes.** As saídas pinadas registram 165 verificações do lançador, 27 do conferidor, 17 do job real e 27 dos auxiliares reais. A contraprova falha exatamente em Z76, Z77 e na árvore inconclusiva com restauração prevista. Em Z77, o teste retém uma trava de outra thread por 20 s, reduz o prazo de aquisição a 0,3 s e registra 2,6 s e sete linhas omitidas na R24. Ele exercita a espera pela trava. A gravação presa depois da aquisição foi exercitada na sonda Z79. O pipe real foi conferido separadamente com bytes, drenado e aberto, EOF e escrita mantida pelo neto. A contraprova da árvore demonstra a diferença no religamento, sem medir sobrevivência de um processo real nesse ramo.
- **Alvo e código.** O delta preserva as checagens de identidade antes de parar o servidor e usa o job e o handle do próprio filho para a árvore da rodada. A janela do resíduo (a) permanece. Quando o par é concluído, não encontrei divergência nova entre o código gravado e o caminho de saída, além dos estados de falha de gravação já declarados. Z79 pode impedir que o lançador chegue ao código de saída.
- **Fim da rodada.** O conferidor é byte a byte o da REV15. Reapliquei 46 checagens com os arquivos do rastreio e pares montados em memória. Sem par, passaram 41. Com 0 ou 18, passaram 44. Com 19, passaram 42. Em 0 e 18, as duas recusas restantes foram `all_verified` e veredito, ambas restritas a `cunhagens_v394` e `the_iald_index`, já congelados no §3. Não apareceu exigência nova nas checagens exercitadas. A releitura final e o `TUDO_BATE` integral dependem da rodada.
- **Perímetro.** Examinei fontes, diffs, kernel e rastreio autorizados, os três arquivos da v413 e as saídas gravadas. Fiz leituras e sondas em memória sem alterar arquivos. Ficaram fora a guarda privada e seus marcadores, `.lake`, `cache`, a fala custodiada e seu recibo definitivo, o script da casa, o serviço ao vivo, a rede, a importação e a execução integral do candidato, a recompilação Lean e a inspeção visual dos PDFs. O Atlas e a memória comum ficaram fora do perímetro expresso. A conferência ficou sem recibo ACOM.
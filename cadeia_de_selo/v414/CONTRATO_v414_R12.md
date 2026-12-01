# CONTRATO DA v414: R12 (CONGELADO PARA A CONFERÊNCIA; A PÁGINA R10 É PROPOSTA)

Gerência c1, 23/11/2026. Substitui o R11, que fica intacto, depois da REV11 (REPROVADO só na cadeia de lançamento). O R12 muda só o lançador, o conferidor e este contrato: o candidato e a página continuam os do R10, byte a byte. A decisão do autor da pergunta 9 continua (fala sha16 `36487aaa78466173`).
Base: `um.py` v413 selado (sha16 `c2e67bf2657a063e`). Candidato: `d148a3cccea3173c7af01326104545d83f55486db2c571a1c819c67adaef1c11`. Validade no kernel não é creditação. O gate não se move. Nenhum número novo da natureza entra.

## 1. Escopo

1. **O programa continua o programa inteiro.** Por decisão do autor, o `um.py` não lê chave publicada. A releitura pela chave custodiada, a leitura da máquina e a escolha do modo são da interface do Um. Saem do candidato a releitura, as seis etapas e o plano.
2. **Arquivo único.** O hash conta só o que o programa embute; os insumos que o rito H0DN da v411 decodifica de dentro do programa ficam embutidos, como sempre estiveram. Na pasta do kernel, fora de `.lake`, todo `*.lean` (inclusive `lakefile.lean`) e todo `lakefile.toml`, `lean-toolchain`, `README.md` ou `lake-manifest.json` que o programa não embute é listado em `foreign_not_counted`, não conta no hash e não entra na varredura; `ExtrairDeps.lean` sai por nome; o inventário não examina os demais arquivos da pasta. A inclusão das fontes da base se prova por caminho (pino do conjunto). A inclusão das declarações por nome é a medida do Audit do sandbox. O prazo do build passou de 1 h para 6 h, acima das 2 h medidas a frio; continua um prazo fixo. O pilar é calculado.
3. **Entradas.** São 941 entradas conferidas por sha256 antes do cálculo. Elas foram levantadas pelo rastreio R2 do caminho principal inteiro, sobre estes bytes, com memória de cálculo fria, sem rede e com os processos Python filhos anotados: 231 do cache, 5 ao lado do programa, 78 da casa lidas no lugar, mais as tabelas de fontes, verbatins e pré-registro do pilar do próprio programa. Dos 696 caminhos de fora da pasta que o rastreio viu, 695 estão cobertos; a exceção é o cache de fontes do matplotlib, que é do sistema. Diferença ou ausência não para o programa: fica escrita, e `arquivo_unico_v414` não sela. A lista não prova consumo. Algumas das cópias externas conferidas têm os mesmos bytes que o programa embute (os insumos do H0DN). Sem rede, antes de qualquer chamada ao Lake, o programa exige a Mathlib compilada nos pacotes (olean raiz acima de 64 KB e pelo menos 1.000 oleans) e, sem ela, recusa com erro visível.
4. **Selo no fim.** O selo anterior da pasta é posto de lado antes de qualquer escrita. Os objetos fecham em nome provisório. No início, logo depois do Um, primeiro o selo e as saídas pinadas de uma rodada anterior vão de lado, e só depois os provisórios órfãos (os dois `.provisorio.json` e o temporário do sidecar) são apagados; com um nome que nenhum item usou (renomeados, nunca apagados; a renomeação recusa sobrescrever), salvo o programa e a forma canônica, que também é entrada e é reemitida na rodada. Cada figura é gravada em temporário e só vai ao nome final se a gravação terminar; no selo, figura que não consta como emitida nesta rodada retém o selo. O selo só aparece com o autoteste aprovado, o conjunto exato dos 14 pinos do contrato (o programa, como entrada pinada, e 13 saídas, cada uma presente, igual ao pino e mais nova que o início da rodada, a forma canônica inclusive), e as duas testemunhas conferidas nos bytes da própria rodada. O núcleo e as outras saídas ficam no nome final durante a rodada: sem selo, não são selo. Sem selo exposto, a rodada termina com código diferente de zero.
5. **Consertos herdados, mínimos:** a sondagem de DES Y3 respeita o modo sem rede, a falha de gravação da previsão de Coma fica visível, e a bancada Lean imprime progresso por controle, sequencial e paralelo.
6. **Pedras e custo:** iguais ao R2. Nenhum código Lean mudou.
7. **Página R10 (proposta):** `DELTA_R3_R4.md` a `DELTA_R9_R10.md`. Só vale com a palavra do autor (pergunta 10).
8. **Insumo antigo da v410:** o pino sem leitor sai. **Guarda privada da casa:** limpa, sem isenção. A segunda testemunha confere os campos de κ e o campo publicado da reconstrução.
9. **O servidor nativo e o fim da rodada (lançador).**
   1. **Consultas.** As consultas de presença (porta, processos, PID, tarefa, outra rodada) listam o conjunto inteiro e filtram; a leitura do dono da porta lista os ouvintes e lê cada dono pelo PID, na mesma chamada. «Nada casa» é lista vazia; qualquer erro é leitura falha, nunca porta livre nem processo encerrado. O estado da tarefa só vale se for um dos conhecidos (`Ready`, `Running`, `Disabled`, `Queued`, ausente); `Unknown` ou outro é leitura falha.
   2. **Identidade.** Só a identidade observada pela própria execução (PID, nome e executável, numa consulta só) autoriza parada. O marcador de uma rodada anterior só diz o que religar. Servidor ligado sem identidade observada recusa (14).
   3. **Parada inicial.** Exige o PID observado. A tarefa tem de aceitar a parada e ser lida como `Ready` ou `Disabled`; depois, uma única observação: leitura falha, outro executável ou outro PID recusam; porta livre dispensa o script; o script tem prazo de 180 s; depois dele, PID vivo ou ilegível, ou porta ocupada, recusam (15).
   4. **A árvore da rodada.** O programa nasce dentro de um job object do Windows antes de receber o Um: ele lê o Um antes de criar qualquer processo, e nada no programa pede para sair do job. Todo descendente herda o job. Encerrar a rodada é encerrar o job inteiro, e ela só se dá por encerrada quando o job conta zero processos vivos e o programa saiu; isso vale também para um neto cujo pai já saiu. O job é fechado com KILL_ON_JOB_CLOSE: nada da rodada sobrevive ao lançador. Sem job criado, ou sem o programa dentro dele, não há rodada (20); o programa, que ainda esperava o Um, é encerrado pelo próprio handle. Não há `taskkill`.
   5. **Vigilância.** A cada 60 s a porta é lida, com até três tentativas. Porta ilegível, exceção, ou servidor de volta cuja nova parada recuse (ela exige o executável observado no início; sem ele, recusa) encerram o job, e o lançador sai com 19. Estagnação ou teto também encerram o job; a saída é então o código do programa, diferente de zero. Se o programa terminar e o job ainda tiver processo vivo, ou não puder ser lido, o job é encerrado do mesmo modo. Fim do job não confirmado em 60 s dá 19.
   6. **Fechamento e código efetivo.** No fechamento, cada passo é protegido (vigilância, fim do job, arquivos, restauração, marcador), e nenhuma exceção sai sem ser contada. O código é decidido uma vez, depois de todos: 19 (falha terminal), 18 (restauração falhou), 21 (falha interna do lançador, inclusive exceção depois do código do programa ou linha de log não gravada), a recusa, ou o código do programa. Primeiro, por arquivo temporário, o registro da rodada `RODADA_v414_<ID>.json`, com o ID da rodada e o hash do log sem a linha do lançador; depois, se o programa chegou a nascer, a última linha do log, `LANCADOR_RC=<código> RODADA_ID=<ID>`. Se o registro ou essa linha não puderem ser gravados, a saída não é zero (22). Recusa anterior ao programa tem registro e não tem linha no log. O conferidor seleciona o registro pelo ID da última linha e exige `RITO_RC=0`, `LANCADOR_RC=0`, código inteiro 0, nenhuma falha terminal ou interna e o hash do log sem a última linha.
   7. **Resíduos declarados.** (a) O script de parada da casa encerra o dono da porta e não recebe PID: fica a janela entre a última observação e o script. (b) Se algum processo do job não terminar com o fim do job, a confirmação falha e o código é 19; se esse processo segurar a saída do programa, a leitura do log fica presa e o lançador não chega à saída. O fim do job foi testado de verdade nesta máquina, com processos do próprio teste, inclusive um neto órfão segurando a saída (17 conferências).

## 2. Fora desta versão

- O neutrino: o autor o adiou porque os testes não estão feitos, e esse motivo continua.
- As duas peças do psíon: esperam a definição do autor sobre qual objeto é o psíon.
- A condensação, o relógio em segundos e a publicação. A publicação é da custódia.

## 3. Diferenças esperadas, congeladas antes da rodada

| O quê | Esperado |
|---|---|
| `um_version` | v414 |
| Escada | 18498 → 18742 |
| Hash formal | `4fcafc8f5267f5f0a48a1b522855d013defa323d683e5feb0740d1f6cecb214c`, 1949 entradas |
| Cobertura | 45015 declarações, 33617 teoremas, 0 fora do trio |
| Registros novos | `pedras_v414`, `custo_leitura_v414`, `arquivo_unico_v414`, `kh_n1_cobertura_v414` |
| Chaves novas do núcleo | os quatro registros, `guarda_frases_v414`, `external_inputs_before_v414` |
| Número dentro de veredito | só nas chaves congeladas no conferidor: a escada; os 1917 → 1926 arquivos varridos; em `estatuto_da_prova_v391`, 44676 → 45015 declarações e o sha16 do programa (medido no núcleo do rastreio) |
| `quantum_pillar_reuse_v386`, `quantum_pillar_reproducibility_v385` | podem mudar |
| `quantum_pillar_v384` | COMPUTE, mesmo prefixo de veredito, `all_verified` igual |
| `_V410_FONTES` | um pino a menos, sem leitor |
| Todo outro veredito; presença, tipo e valor de todo outro `all_verified`; tipo de toda chave | iguais aos da v413 |
| `the_iald_index` e `cunhagens_v394` | iguais aos da v413; no rastreio não selaram porque dependem da proveniência do Lean, que estava dublado |
| Artefatos pinados pelo selo | o mesmo conjunto da v413 |
| Gate, canais vivos | iguais |

## 4. Cadeia

1. Conferência de terceiro sobre estes bytes.
2. Resposta do autor à pergunta 10. O lançador recusa sem ela e sem a revisão aprovada, as duas pinadas por hash.
3. Uma rodada completa em `C:\t\k414c\rodada`, sem rede (o modo pedido ao programa pelas duas variáveis; não é isolamento de rede da máquina), como o rastreio, com o servidor nativo parado e religado. O lançador confere o executável do nativo pela porta, compila o artigo PT selado nos dois passes antes de parar o servidor e só dá o nativo por religado se ele responder saudável. O lançador lê PID, nome e executável do dono da porta numa consulta só, guarda no marcador só o executável a religar e recusa se o PID mudar antes da parada; o marcador nunca autoriza parada. O pedido de lançamento pina também o manifesto congelado da revisão aprovada (caminho e sha256); o lançador recusa se esse manifesto não pinar este candidato e os bytes atuais de `CANDIDATO_v414.json`, `MANIFESTO_DADO_DA_RODADA_v414.json`, `rodada_v414.py` e `conferir_pos_rodada_v414.py`. O lançador confere antes do disparo as nove revisões dos pacotes Lean (cabeça git resolvida, solta ou empacotada) contra o manifesto do sandbox, pinado ao que o candidato embute, e a Mathlib compilada pelo mesmo limiar do programa, identifica o motor TeX pelo mesmo critério do programa (MiKTeX, TeX Live ou pdfTeX; recusa se não identificar) e para o nativo como descrito no §1.9. A palavra do autor tem forma fixa: a fala dele, por bytes, admitidas só quebras de linha (CR, LF) nas pontas, tem de ser exatamente «10: concordo»; um recibo com decisão explícita (CONCORDA), preso por hash à fala, às duas línguas da página R10 e a este candidato, é pinado no pedido de lançamento.
4. Conferidor pós-rodada (com o registro e a linha do lançador, §1.9.6), guarda privada e releitura local dos bytes.
5. B(n) antes de instalar, pelo molde da v413. Se faltar autorização do autor, volta a ele.
6. Instalação com backup de bytes. Handoff à custódia por último, com o endereço da chave para a interface.

## 5. Partitura da rodada

- **Decide:** se o programa, com essas entradas, se completa e sela sem a árvore Lean do Nós, com a identidade formal prevista.
- **Não decide:** se um terceiro consegue baixar tudo, se duas execuções dão o mesmo número, se máquina menor consegue, nem nada da natureza, do gate ou da creditação.
- **Negativo:** hash divergente reprova o candidato. Entrada que falta ou rodada que não termina é parede medida. Nenhum dos dois falsifica a TGL.
- **O que os ensaios não exercitaram:** Lean e GPU foram dublados no rastreio R2 (2581 s, rc 0, 8 filhos anotados, nenhuma tentativa de rede) e no ensaio a seco (13 casos). O que só o Lean ou o trabalhador da GPU leem não foi rastreado. O lançador e o conferidor foram exercitados por dublês (68 casos do lançador, com a vigilância real em thread, e 17 do conferidor), o job object por processos reais do próprio teste (17 conferências), e as consultas por uma leitura real, só leitura, do PowerShell. O caminho bom do conferidor confere as checagens tocadas numa fixture, não o `TUDO_BATE` inteiro, que só a rodada dá.

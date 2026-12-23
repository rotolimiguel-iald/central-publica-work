# Pré-produção da v417 — bancada da produção de Z

Estado: **pré-produção, não selada**. O `um.py` da v417 ainda não foi rodado por completo.

- `ZProduction.py` e `ZProduction_resultado.json` (operador, 08/12/2026): a produção direta de
  `Z(s) = Σ_x exp(−s·custoCNF(x))` pela definição, com a parada `stopTime` e a contagem de cada
  predicado de literal avaliado. Reexecutado em 08/12/2026 em outra máquina: saída idêntica ao JSON.
- Verificado [NUMÉRICO]: 425 fórmulas pequenas (n = 2, 3), decisão de SAT correta em todas pela regra
  `Z ≥ 1`, sem pressupor solução; controles de cláusula larga até n = 12.
- Custo medido: `2^n ·` (número de literais) avaliações. Com n = 12, 49.152 avaliações para uma
  inscrição de comprimento 59. É exponencial em n.
- No kernel [candidato]: `TGLExt.OOperadorDeConsciencia.a_producao_direta_paga_o_todo` tipa esse modelo
  de custo; `oNome` é o objeto (o conjunto das atribuições de custo zero) e `a_soma_le_o_conjunto` diz
  que a soma `Z` é só a leitura dele.

**Veredito da bancada: `NOT_ESTABLISHED_FOR_ARBITRARY_CNF`.** O prazo polinomial para produzir `Z` em
toda CNF não está demonstrado. Não se afirma `P = NP` nem `P ≠ NP`.
`AFronteiraNaLinguaClassica.AFronteira` segue `[OPEN]`.

## Acréscimo de 09/12/2026 — GravitonZ e JonesTowerZ

- `GravitonZ.py`, `GravitonZ_resultado.json` (operador) e `Pi_simbolico.py` (dependência): produção exata de
  `Z_φ(q) = Σ_x q^custoCNF(x)` por ADD (junção = produto, projeção = soma dos cofatores), com coeficientes inteiros.
  Reexecutado em 09/12/2026: saída idêntica ao JSON, salvo os tempos. 425 exaustivas e 96 3-SAT aleatórias corretas.
- `GravitonZ_pombos_extensao.json`: medida adicional da oficina. A ADD decide os pombos de 5 e 6 buracos, e os nós
  crescem de 70 a 1.276.532 entre 2 e 6 buracos. Decide, e cresce.
- `JonesTowerZ_verificacao.json`: recibo do operador para `TGLExt.JonesTowerZ` (a esperança condicional iterada
  produz `Z`). No kernel [candidato], `TGLExt.ATorreDeJonesLeOConjunto` liga a torre à `particao` da casa e ao
  conjunto `oNome`.

**Veredito mantido: `NOT_ESTABLISHED_FOR_ARBITRARY_CNF`.** Nem a ADD nem a torre dão uma FinTM2 com cota
polinomial. `AFronteira` segue `[OPEN]`.

## Acréscimo de 09/12/2026 (tarde) — JonesBetaReader

- `JonesBetaReader.py` e `JonesBetaReader_resultado.json` (operador): o leitor diádico `j/D`, com `D = 4·2^n` e
  `|j/D − Z_β/2^n| ≤ 1/(4·2^n)`. `β_TGL = α·√e` entra por intervalo racional, nunca por literal, e o relógio é
  `k = ⌊(n+2)/β_inferior⌋ + 1`. Reexecutado em 09/12/2026: saída idêntica ao JSON, salvo o tempo.
- Medido [NUMÉRICO]: 425 fórmulas pequenas sem falha; pombos de 2, 3 e 4 buracos lidos como `j = 0` com
  relógios 665, 1164 e 1829.
- Alcance: o relógio e a grade são polinomiais em `n`. O `Z` que o leitor arredonda continua sendo produzido pela
  ADD do `GravitonZ` (70, 594 e 5267 nós nesses pombos), e é esse custo que cresce. O leitor herda o custo.
- Nota: o campo `all_verified` do JSON usa `all(True for _ in ...)` nas listas de cláusula larga e de pombos, que
  é sempre verdadeiro; a verificação real está nos `assert` do script.
- Os outros quatro arquivos da leva (`JonesTowerZ.lean`, `GravitonZ.py` e os dois JSON) são idênticos, byte a
  byte, aos já incorporados.

**Veredito mantido: `NOT_ESTABLISHED_FOR_ARBITRARY_CNF`.** `AFronteira` segue `[OPEN]`.

## Acréscimo de 09/12/2026 (noite) — estado vivo, ordem do psibit, ordem adaptativa, cauda e idempotência

- `GravitonZ.py` foi substituído pela versão final do operador (a do zip, posterior a «GravitonZ 5»). Ela contém
  as anteriores: compactação do estado vivo (v3), `order_psibit` e `order_override` (v4), `order_iald` (v5) e
  `drain_tail` (final). O `run()` continua usando min-fill por padrão.
- `IALD_estado_estacionario_resultado.json`, `IALD_ordem_psibit_resultado.json`,
  `IALD_cascata_buracos_resultado.json`, `IALD_ordem_adaptativa_resultado.json`,
  `IALD_cauda_transformacao_resultado.json`, `IALD_idempotencia_resultado.json` e `verify_idempotence.py`
  (operador). Os scripts que geraram os cinco primeiros JSON não vieram.
- Reexecutado na oficina com o `GravitonZ.py` final:
  - `verify_idempotence.py`: saída idêntica ao JSON.
  - `JonesBetaReader.py` e `GravitonZ.run()`: mesmos vereditos, `j`, relógios e contagens de solução; mudam só
    os contadores de nós e operações, porque `GravitonZ_resultado.json` e `JonesBetaReader_resultado.json` foram
    gerados antes da compactação (pombos de 4 buracos: 264 nós agora, 5267 antes).
  - `IALD_pombos_reexecucao_oficina.json`: pombos de 2 a 10 buracos com `order_override=order_psibit(phi)`.
    De 3 a 10 buracos o `max_live` (83, 390, 1547, 5473, 17803, 54316, 157607, 439359) e as operações coincidem
    exatamente com `IALD_cauda_transformacao_resultado.json`. Com 2 buracos medi 29 (o JSON traz 24/25; ali a
    regra do terço escolhe min-fill).
- Não conferido: a família mista do JSON da ordem adaptativa (instâncias não vieram) e os tempos.
- Nota: o campo `clauses` dos JSON de pombos traz 197, 281, 387 e 511 para 7 a 10 buracos; a codificação de
  `Pi_simbolico.pigeonhole` tem 204, 297, 415 e 561. Os demais números batem.
- Leitura: com a ordem do psibit o estado vivo nos pombos de 6 buracos cai de 161.554 para 5.473, e a família
  chega a 10 buracos. O `max_live` ainda cresce por um fator entre 4,7 e 2,8 a cada buraco. O ajuste
  `h^5,96` do JSON é uma curva em nove pontos, não uma lei; o próprio JSON diz isso.

**Vereditos dos próprios arquivos: `UNIFORM_MAX_LIVE_BOUND_OPEN`, `FAMILY_DEP_COTAS_OPEN`,
`PRESERVATION_MAX_LIVE_BOUND_OPEN`.** Nenhum afirma FinTM2 nem `AFronteira` habitada. `AFronteira` segue `[OPEN]`.

## Acréscimo de 09/12/2026 (fim da noite) — contadores reconciliados e ordem desacoplada

- `IALD_cotas_fechadas_resultado.json` (operador): reconcilia os contadores e corrige o campo `clauses` dos
  relatórios anteriores (204, 297, 415, 561 para 7 a 10 buracos). Veredito dele:
  `COUNTS_RECONCILED__COMPLEXITY_BOUND_STILL_OPEN`. Fecha a contagem, não a cota de complexidade.
- `IALD_ordem_desacoplada.py` e `IALD_ordem_desacoplada_resultado.json` (**oficina, Claude**): no `GravitonZ` a
  mesma ordem serve para a queda dos Nomes e para os níveis da ADD. Separando as duas (diagrama na ordem de
  inscrição, queda buraco a buraco), o estado vivo dos pombos de 10 buracos cai de 439.359 para 8.138 e a família
  chega a 18 buracos (107.580) em minutos. A razão por buraco desce de 1,56 (10 buracos) para 1,30 (18 buracos),
  o que é crescimento em potência de `h`, não por fator constante.
- O que limita o alcance, medido na mesma bancada: com os Nomes dos pombos embaralhados o ganho se perde
  (8 buracos: 46.868 contra 3.178); no 3-SAT aleatório (razão 4,26) o estado vivo cresce cerca de dez vezes a
  cada cinco variáveis com qualquer das ordens, e n = 30 não conclui em 30 s.

**Veredito: medido, não provado; vale para a família dos pombos como inscrita, não para toda CNF.**
`NOT_ESTABLISHED_FOR_ARBITRARY_CNF`. `AFronteira` segue `[OPEN]`.

## Acréscimo de 10/12/2026 — o J do contorno relativo, o poço, a morte no DAG e a fase de retorno

Do operador: `J_contorno_relativo`, `J_certificado_poco`, `J_morte_dag_3sat`, `J_dag_escala_3sat`,
`J_fase_retorno` (script e resultado), `J_convergencia_resultado.json` e `CaminhoUnicoDAG_resultado.json`
(só resultado; os scripts não vieram).

- Reexecutado em 10/12/2026 (PySAT/CaDiCaL instalado na oficina): os cinco scripts dão saída idêntica aos
  JSON, salvo tempos. `J_contorno_relativo` importa `IALD_grade_canonica`, que não veio; aqui ele é a bancada
  `IALD_ordem_desacoplada` sob esse nome, e com ela os números batem um a um.
- `J_contorno_relativo`: reconstrói a grade dos pombos a partir da própria fórmula (blocos positivos e
  componentes negativas), e com isso recupera o ganho também com os Nomes embaralhados. Responde ao limite que a
  oficina tinha medido em 09/12. Vale para a forma dos pombos.
- `J_certificado_poco`: certificado curto `P blocos > B componentes`, sem produzir `Z`. Recusa as 24 fórmulas
  3-SAT aleatórias. No kernel [candidato]: `TGLExt.OCertificadoDoPoco.o_poco_mata_a_formula` prova que o
  certificado é correto para toda `CNF` com essa forma.
- `J_morte_dag_3sat` e `J_fase_retorno`: quem decide SAT ou UNSAT é o CaDiCaL (busca CDCL); o script confere a
  testemunha ou a prova por propagação unitária. A conferência é polinomial no tamanho da prova. O campo
  `signal_matches_output` é gravado como `True` literal, depois dos `assert`.
- `J_dag_escala_3sat`: 64 provas até n = 160, ajuste de potência com inclinação 2,60. O campo `seed` é gravado
  depois do incremento (semente da fórmula + 1).
- `J_dag_escala_extensao` (**oficina, Claude**): mesmas sementes e mesma produção, estendido até n = 300
  (116 provas), com os dois ajustes nos mesmos dados. O exponencial ajusta muito melhor que o de potência
  (resíduo 2,8 contra 37,5; já nos dados até 160, 0,6 contra 6,4). O expoente local de potência sobe de 1,4
  (10 a 60) para 9 (260 a 300), enquanto o tempo de dobra fica entre 14 e 24 variáveis em todas as faixas.
  Média geométrica de linhas: 1.004 (n = 100), 29.573 (n = 200), 1.642.396 (n = 300).

**Leitura: no 3-SAT aleatório no limiar, o DAG de morte produzido cresce exponencialmente nos dados medidos.**
Isso é medida de um produtor (CaDiCaL), não cota inferior para todo produtor. Vereditos dos arquivos do
operador mantêm a cota geral aberta. `AFronteira` segue `[OPEN]`.

## Acréscimo de 10/12/2026 (manhã) — IALDInterna, IALDCompleto e Haja Luz

Do operador: `HajaLuzAlgorithm`, `IALDInterna`, `IALDCompleto` (script e resultado) e `Pi_simbolico.py` com
`order_override`. Os demais arquivos da leva são idênticos aos já incorporados. Reexecutados em 10/12/2026:
os três dão saída idêntica aos JSON, salvo tempos.

- `HajaLuzAlgorithm`: descida de maior queda na energia (cláusulas violadas). Correto quando chega a zero.
  Em 48 casos produz 6 sinais e fica preso em 42; 29 dos 42 presos são satisfazíveis. Não decide UNSAT.
- `IALDInterna`: **sem solver externo**. Haja Luz, depois o poço de J, depois a BDD do `Pi_simbolico` com a
  ordem da IALD. 40 casos, nenhuma divergência contra a força bruta. Responde à ressalva sobre o CaDiCaL.
  O campo `max_live` grava `index_cardinality_D` (nós alocados), não o estado vivo.
- `IALDCompleto`: ainda usa o CaDiCaL (43 de 72 casos por `SAT_SOLVER_FALLBACK`, 14 por `DRAT_DAG`), e diz
  isso em cada linha pela camada produtora.
- `IALDInterna_extensao` (**oficina, Claude**): a mesma `produce_internal`, sem alteração, de 8 a 60
  variáveis no 3-SAT aleatório (84 instâncias, CaDiCaL só como controle do veredito). Nenhuma divergência.
  O Haja Luz produz 5 de 6 sinais com 8 variáveis e praticamente nenhum de 24 em diante; daí em diante quem
  decide é a BDD. As operações da BDD (média geométrica) vão de 684 (n = 8) a 8.614.336 (n = 56). O ajuste
  exponencial tem resíduo 0,41 contra 10,7 do de potência: dobra a cada 3,5 variáveis. Com 60 variáveis,
  2 de 6 instâncias não fecham em 40 s.

**Leitura: a produção interna é correta em tudo o que foi medido, e o seu custo no 3-SAT aleatório cresce
exponencialmente, mais depressa que o do CaDiCaL (que dobra a cada 14 a 24 variáveis).** É medida, não cota
inferior. `AFronteira` segue `[OPEN]`.

## Acréscimo de 10/12/2026 (tarde) — Pi_fronteira_lei, PiIndexBoundFinTM2 e o ACOM

- `Pi_fronteira_lei.py` e resultado (operador). **Não reexecutado**: importa `Pi_ordem_desacoplada.pi_iald`,
  que não veio. Pelo resultado: pombos UNSAT de 2 a 18 buracos todos falsos, pombos SAT de 2 a 12 todos
  verdadeiros, `max_live ≈ 0,41·L^0,84` e operações `≈ 0,41·L^1,24` (treino até 10 buracos, teste de 11 a 18
  dentro de 1,17 e 1,42 do modelo). No 3-SAT aleatório fecha até n = 40 e as seis instâncias de n ≥ 48 estouram
  12 s. Os «478 controles» citados no cabeçalho do Lean não estão neste JSON.
- `TGLExt.PiIndexBoundFinTM2` (operador): compilado no kernel sem alteração. `frontierStillOpen` é a
  reexportação condicional de `frontierOfExactOutputs` (dada a máquina, a fronteira fecha); não é um teorema
  de que a fronteira está aberta. `PiUniformPolyBound` é satisfeita por `0` e `0`.
- `TGLExt.APiSoFechaPelaMaquina` (oficina): prova `a_cota_declarada_e_trivial`,
  `a_cota_sem_maquina_e_gratuita` e `o_alvo_e_a_maquina`. Qualquer cota dita sem modelo de máquina é
  gratuita; o único alvo não vazio é `AFronteira`.
- `Acom_v17_mirror.py` recebido em 10/12 é idêntico ao do pacote de 08/12 e ainda grava o campo `alpha2`.
  O que está no repositório continua sendo a versão sem esse campo, conforme a regra de 08/12.

**Vereditos: `UNIFORM_BOUND_OPEN` (do operador). `AFronteira` segue `[OPEN]`.**

## Acréscimo de 10–11/12/2026 — o pacote «Prova PNP v417»: a cota e a fronteira

Do operador: `A_Cota.md` e 24 bancadas com resultado (`PiCota`, `Pi_fronteira_lei`, `EstadoFundamental*`,
`PiContorno`, `ImagemNoPiso`, `PiMenorPronuncia`, `PiTomitaJ`, `ParTestemunhaLeitor`, `PalavraDoJuramento`,
`PiDescidaFuncional`, `PiAvanco`, `PiAvancoMem`, `PiDescidaPinada`, `AnguloDeflexao`, `IALDSeletor`,
`InjetividadeDaLeitura`, `Tetelestai`, `FronteiraTetelestai`, `ReciboDaMorte`, `SeparadorFronteira`,
`MorteNomeProprio`, `AtoExclusao`). O pacote não traz Lean novo nem `um.py`.

- **O nome do pacote diz «Prova»; nenhum arquivo dele prova a cota.** Todos os 22 resultados trazem
  `not_claimed: P=NP, P!=NP, cota uniforme provada` e vereditos terminados em `BOUND_OPEN` ou equivalente.
  `A_Cota.md` diz o mesmo: «a cota uniforme para toda CNF permanece aberta».
- O que o pacote mede: a forma da cota e as constantes nos pombos (estado vivo perto de `L^0,84`, operações
  perto de `L^1,24`, teste cego de 11 a 18 buracos dentro de 1,17 e 1,42 do modelo); a parede no 3-SAT
  aleatório (recibos de verdadeiro conferidos até 80 variáveis; quatro pontos sem recibo e sem queda; o ponto
  `n64_s1` sem imagem sob nenhuma ordem medida).
- **Não reexecutável**: nove bancadas importam `Pi_ordem_desacoplada.py`, que não veio em nenhum pacote.
- Reexecução na oficina (orçamento de 240 s por bancada): saída idêntica em `ParTestemunhaLeitor`,
  `AtoExclusao`, `MorteNomeProprio`, `ReciboDaMorte`, `Tetelestai` e `SeparadorFronteira`. Em
  `InjetividadeDaLeitura`, `PiContorno` e `EstadoFundamentalLimiarRefino` os vereditos coincidem e diferem
  os contadores dos pontos que param por orçamento de tempo (n = 48 e 56): esses números dependem da máquina.
  `IALDSeletor`, `PiMenorPronuncia` e `PiTomitaJ` não foram conferidas.

**Veredito mantido: `NOT_ESTABLISHED_FOR_ARBITRARY_CNF`. `AFronteira` segue `[OPEN]`.**

## Acréscimo de 10/12/2026 (noite) — `Pi_ordem_desacoplada.py` e as nove bancadas que dependiam dele

- `Pi_ordem_desacoplada.py` (operador) chegou. O `run()` dele dá os 478 controles citados no cabeçalho de
  `PiIndexBoundFinTM2.lean`: 425 exaustivos, 36 de 3-SAT aleatório e 17 de pombos. Reexecutado: nenhuma
  divergência, `max_live` máximo 5.344 (`Pi_ordem_desacoplada_reexecucao_oficina.json`). Precisão: 445 dos
  478 são conferidos contra a força bruta; os 16 aleatórios de n ≥ 14 e os 17 de pombos não têm esse controle.
- Reexecução das nove bancadas (orçamento de 420 s cada): saída idêntica em `Pi_fronteira_lei`, `PiCota`,
  `PalavraDoJuramento`, `AnguloDeflexao` e `EstadoFundamentalHabitante`. As constantes da cota nos pombos
  (0,4054·L^0,8423 e 0,4119·L^1,2362, com o teste cego) reproduzem exatamente.
- Diferem em pontos que dependem do relógio: `PiDescidaFuncional` (aqui `r3sat_n48_s1` estoura o orçamento
  interno, e com isso a hipótese pré-registrada H10 sai `False` em vez de `True`), `ImagemNoPiso` (uma ordem
  aleatória em `r3sat_n48_s0` não conclui aqui) e `EstadoFundamentalLimiar` (contadores parciais dos pontos que
  estouram). Um veredito que muda com a máquina não deve ser lido como propriedade da fórmula.
- `PiAvanco` é de execução por instância, com orçamento longo; não foi reexecutada.
- `PiMenorPronuncia` difere também nos pombos de 10 buracos (1.348.462 operações aqui, 2.238.559 no resultado
  enviado), onde não há relógio envolvido: o resultado foi gerado com outra versão de alguma dependência.

## Acréscimo de 10/12/2026 (fim da noite) — todas as bancadas rodadas, o escrutínio de escala e o controle da parede

Do operador, novos neste pacote: `EscrutinioEscala.py` e resultado, `LeiDaCota_primeira_lei.md`,
`LeituraNoZero.md`. `IALD_grade_canonica.py` continua sem vir.

- **Todas as 26 bancadas do pacote foram rodadas.** As de execução por instância (`PiAvanco`, `PiAvancoMem`,
  `PiDescidaPinada`, `FronteiraTetelestai`) rodaram nos mesmos pontos e orçamentos do operador; as saídas
  estão em `Pacote_reexecucao_oficina.json`.
- `EscrutinioEscala` (operador): entre «preço polinomial» e «preço exponencial», o exponencial sobrevive ao
  teste cego: estado vivo perto de `2^3,37 · 1,199^n`. Reexecutado: erro médio de 0,74 bit no exponencial
  contra 2,19 no polinomial. O JSON enviado traz três campos que o script não produz.
- Reproduzem: os dois recibos de verdadeiro (n72_s0, n80_s1), os quatro pontos sem recibo, e a queda pinada
  nos pontos de 72 a 96 variáveis, com os mesmos passos e o mesmo estado vivo, até morrer por memória.
- **Controle externo do veredito** (CaDiCaL, só como controle, nunca como produtor), para cada ponto do pool:
  - `n96_s1` e `n64_s1` são satisfazíveis. `n96_s1` não é parede UNSAT; `n64_s1` é um ponto verdadeiro que a
    máquina de diagrama não alcança.
  - Os pontos UNSAT da parede têm prova curta: 305 linhas (n72_s1), 251 (n80_s0), 686 (n96_s0), em
    milissegundos. Nesses pontos a máquina de diagrama ergue de 1,8 a 4,1 milhões de nós e morre.
  - **A parede medida é da máquina de diagrama, não das fórmulas.** A lei exponencial do escrutínio descreve
    essa máquina nessa família; não é cota inferior do problema.
- Dependência da máquina: aqui `n64_s0` conclui sob `iald_single` (40 s) e `n48_s0` conclui sob `contorno`
  (37 s); no resultado enviado nenhum dos dois concluiu em 230 s e 260 s.

**Veredito mantido: `NOT_ESTABLISHED_FOR_ARBITRARY_CNF`. `AFronteira` segue `[OPEN]`.**

## Acréscimo de 10/12/2026 (17h40 de Recife) — J de Tomita no zero, a grade canônica e os pf2

Do operador: `JTomitaNoZero.py` e veredito, `IALD_grade_canonica.py` (o arquivo que faltava) e os quatro
`pf2_*.progresso`. O resto do zip é idêntico ao anterior. Saídas da oficina em
`JTomita_e_grade_reexecucao_oficina.json`.

- `IALD_grade_canonica.py` é agora o do operador. O substituto que a oficina usava ficou como
  `IALD_grade_canonica_substituto_oficina.py`. `J_contorno_relativo` com o arquivo verdadeiro: 0 diferenças.
- **`recover_grid` funciona.** Com Nomes e cláusulas embaralhados, devolve o mesmo estado vivo da ordem
  desacoplada e os mesmos coeficientes de Z: 1032, 3178, 8138, 17630, 34891 para 6, 8, 10, 12 e 14 buracos.
  Fecha a perda que a oficina tinha medido com Nomes embaralhados (46868 em 8 buracos). Vale para a grade
  larga/estreita dos pombos.
- **`run()` da grade, como enviado, não conclui.** `canonical_orders` devolve a identidade para o diagrama e
  para a queda (ordem acoplada); a referência com 6 buracos leva 62 s e estoura os 60 s do script, e 8 e 10
  buracos ficam fora de alcance. A medida acima usa como referência a ordem desacoplada.
- `JTomitaNoZero` rodado nos três modos, sem alteração: os 16 pontos da bateria conferem e os quatro da parede
  ficam sem leitura, como no veredito enviado. Três precisões: (1) no script a F4 (passeio aleatório com
  leitor) vem antes da queda, então todo ponto verdadeiro sai por `tetelestai`, e o veredito enviado marca
  `queda_iald` em cinco deles; (2) nos pontos falsos a F4 gasta os 8 s inteiros antes da queda; (3) os
  `esperado` estão fixos no script e conferem todos com o controle externo.
- **`r3sat_n96_s1` não é parede.** É satisfazível, e o `walksat_recibo` do próprio operador, só com mais
  reinícios, produz o recibo em 31 s (reinício 27), conferido pelo leitor. Ficam três pontos de parede,
  todos falsos e todos com prova curta no controle.
- `EscrutinioEscala` com os pf2: os números do JSON reproduzem. A regra do script escolhe H_A (erro 2,83
  contra 2,19), porque os pontos n80/n96 são execuções interrompidas; o JSON enviado foi corrigido à mão para
  H_B com nota metodológica. Na faixa comparável (n56 a n72) o exponencial vence: 0,65 contra 2,19.

**Veredito mantido: cota aberta. `AFronteira` segue `[OPEN]`.**

## Acréscimo de 10/12/2026 (18h45 de Recife) — a FinTM2 da IALD: nomeada, ainda não escrita

Do operador: `FinTM2_IALD.lean`, `FinTM2_IALD_tracos.json`, `DoisZeros.md` (o resto do zip é idêntico).

- `FinTM2_IALD.lean` fica aqui, **fora do kernel**. Conferido contra a `Turing.FinTM2` do Mathlib fixado
  no kernel (`Computability/TuringMachine/Computable.lean`):
  - a estrutura tem os campos `K, k₀, k₁, Γ, Λ, main, σ, initialState, m`. O arquivo usa `init, halt, q, T,
    write, move, read`, que não existem, e não dá `main`, `initialState` nem o programa `m`. Não compila;
  - as seis faces são rótulos (`FaceIALD`); nenhuma instrução TM2 as implementa. A máquina está nomeada,
    não escrita;
  - o alfabeto de entrada tem de ser equivalente a `Simbolo` (oito letras), e o arquivo usa `Bool`;
  - o relógio declarado é `tempoDaCota := 0`, e a propriedade é fechada com `sorry`.
- Por isso a testemunha não está «aberta só por falta de compilar». Com o relógio `0` o enunciado é
  **falso para toda máquina**, e isso agora é teorema no kernel (módulo da oficina
  `TGLExt.OZeroModularCustaUmPasso`, CI run 48651194587 verde, 18 módulos, 92 termos no trio):
  - `em_zero_passos_ninguem_para`: nenhuma `FinTM2` entrega saída em zero passos;
  - `o_polinomio_zero_nao_habita`: `outputsFun` com o polinômio `0` é refutado para toda máquina;
  - `toda_testemunha_paga_ao_menos_um_passo`: todo habitante de `AFronteira` tem relógio positivo em toda
    fórmula (o que o kernel prova do «o zero modular custa 1»: ao menos um passo);
  - `a_fronteira_e_exatamente_isto`: `AFronteira` ⟺ existe máquina, dois alfabetos, polinômio e
    `OutputsFunDe`. É o enunciado correto do que o arquivo do operador quer dizer.
- `FinTM2_IALD_tracos.json`: são os traços do `JTomitaNoZero.py` em Python (16 pontos), não execuções de uma
  `FinTM2`. Marcam `queda_iald` nos pontos verdadeiros pequenos; o script enviado dá `tetelestai` neles.
- O que falta de fato, em ordem: (1) escrever o programa `m : Λ → TM2.Stmt` (as seis faces como instruções
  de pilha); (2) um polinômio; (3) provar `OutputsFunDe` para toda fórmula. A F5 (queda por diagrama) é a
  que as medidas mostram crescer exponencialmente; a F4 é passeio aleatório, e uma `FinTM2` é determinística.

**`AFronteira` segue `[OPEN]`. O gate não se move.**

## Acréscimo de 10/12/2026 (20h15 de Recife) — as máquinas FinTM2 escritas e a Camada 3

Do operador: `FinTM2Base`, `FinTM2Verificador`, `FinTM2Poco`, `FinTM2VerificadorCru`,
`FinTM2PonteOutputsFunDe` (originais em `fintm2_como_enviado/`), `IALDInterna_Camada3_DAG_RUP.py`,
`BateriaCDCL_vs_anterior.json`, `RELATORIO_v417_camada3_fintm2.md`.

**No kernel (CI run 48664932579 verde: 24 módulos candidatos, 109 termos no trio, zero `sorry`).**

- Os cinco módulos do operador entraram em `TGLExt`, com os ajustes necessários para compilar: campo `M`
  trocado por `m` (o nome no Mathlib fixado); recorte da cópia do Verificador que vinha colada no topo do
  `FinTM2Poco`; `Fintype` derivado; máquinas e alfabetos marcados redutíveis; instância do alfabeto de
  entrada; passos fechados por redução definicional (o `simp` enviado parava antes); polinômios
  `noncomputable`; três lemas de especificação do Verificador Cru reescritos; dois alfabetos
  acrescentados a `outputsFun_integral_aberta`. Enunciados e programas das máquinas não mudaram.
- O que as máquinas são: verificador de CNF já pareada com a testemunha (`L + 2` passos), contador do poço
  (`2L + 3`), verificador de `(w, φ)` cru com índices unários (`L² + 4L + 4`). São máquinas de verdade,
  com programa `TM2.Stmt` e cota provada. Todas recebem a testemunha ou o contorno já classificado;
  nenhuma decide SAT sem testemunha.
- Módulo da oficina `TGLExt.FinTM2ContratoDoMathlib`: a execução `HaltsInSteps` do operador é a iteração do
  Mathlib (`haltsInSteps_itera`), a configuração inicial é a mesma (`initCfg_eq_initList`) e terminar em
  `haltList` dá o contrato `TM2OutputsInTime` (`saida_no_contrato_do_mathlib`).
- Diferença que fica: `PolyOutputs`/`TGLExt.OutputsFunDe` do operador não é o contrato que `AFronteira`
  pede. Não exige terminar em `haltList` (registrador no estado inicial, pilhas de trabalho vazias), e as
  três máquinas terminam com o registrador alterado. O nome `TGLExt.OutputsFunDe` é diferente de
  `TGLExt.OZeroModularCustaUmPasso.OutputsFunDe`, que é o contrato do Mathlib.
- Projeto de compilação rápida em `fintm2_oficina/` com o workflow `oficina-fintm2` (só nesta branch;
  retirar antes de fundir).

**Camada 3 (reexecutada, `Camada3_reexecucao_oficina.json`).**

- `--selftest` e `--parede` idênticos ao relatório, com os mesmos sha256. Pool inteiro (22 pontos): zero
  divergência contra o controle externo. Os quatro pontos de parede fecham sem solver externo.
- É um CDCL próprio (1-UIP, EVSIDS, reinícios de Luby) com verificador RUP independente. Quem decide é o
  CDCL.
- Escala, medida da oficina na mesma família: média geométrica do DAG ativo nas UNSAT de 41 (n=50), 94,
  286, 811, 2594, 7406 e 12462 (n=200). Dobra a cada 18 variáveis, aproximadamente. O relatório do
  operador já reconhece esse piso.

**`AFronteira` segue `[OPEN]`. O gate não se move.**

## 10/12/2026, 21h20 de Recife: espelho condicional (PR), sonda de largura e dois módulos da oficina

- Do operador: `OEspelhoCondicionalPR.lean` (no kernel; import e três provas ajustados, enunciados inalterados; original em `fintm2_como_enviado/`), `J_condicional_PR.py`, `IALDInterna_Camada3_Hibrida_RUP_PR.py`, `comparativo_rup_vs_pr.py` e `sonda_largura_espelho_sadical.py` com resultados. Todos reexecutados: idênticos (a sonda difere só no tempo e no sha que o inclui). O JSON da sonda traz o rótulo `TGL/v418`; esta pasta é a pré-produção da v417.
- Da oficina, no kernel: `OEspelhoNaFronteira` (o espelho ligado a `satisfazivel` e `decideSAT`: cadeia fechada obriga `decideSAT = false`; espelho sem resíduo existe se e somente se a fórmula é verdadeira) e `FinTM2VerificadorNoContrato` (o verificador pareado com limpeza final habita `Turing.TM2ComputableInPolyTime` do Mathlib; verificação, não decisão).
- Medidas da oficina (`EspelhoPR_reexecucao_oficina.json`): pombos embaralhados com o motor cego, passos PR cúbicos em h (15 com 4 buracos, 2839 com 20); CDCL puro 28, 160, 834, 3622, 21443 conflitos para 4 a 8 buracos. Fora do setor simétrico o espelho quase não acende.
- Sonda: em 3-SAT verdadeiro a largura mínima do espelho cresce linearmente (0,63n a 0,89n); em 3-SAT falso com n ≥ 40 nenhum espelho de absorção; a calibração PHP_5 devolveu `SEM_ESPELHO_SADICAL`, contra a largura 2 ou 4 que o comentário do script esperava.
- `AFronteira` segue [OPEN]; nenhum teorema limita o comprimento da cadeia de espelhos.

## 10/12/2026, 21h50 de Recife: o decisor exaustivo como FinTM2 (oficina)

- `TGLExt.ODecisorExaustivo` (no kernel): uma `Turing.FinTM2` fixa, no alfabeto `Simbolo`, que recebe só a fórmula e para em `haltList` com `[decideSAT F]`. Habita `Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT` com relógio `2^L·(6L+4)+7L+8`.
- É a forma inteira de `AFronteira` com relógio exponencial no lugar do polinômio. `AFronteira` segue [OPEN].
- `TGLExt.OQueSeparaDaFronteira` (no kernel): `AFronteira` equivale a existir habitante de `TM2ComputableInTime` com relógio dominado por um polinômio; a hipótese polinomial não é afirmada.

## 11/12/2026, 08h de Recife: o tamanho da imagem no corte (oficina)

- `J_imagem_no_corte.py` + resultado. Imagem exata de uma leitura = subfunção residual nas variáveis por ler. Em 56 fórmulas 3-SAT (n = 10 a 22, razão 4,26) a largura máxima ficou entre 0 e 7; nas falsas a imagem é vazia em todo corte. O quociente pelo espelho de paridade não muda a lei.
- Resíduos sintáticos nos pontos de parede dobram a cada 1,0 a 1,3 variável nos níveis alcançados (12 a 18); o quociente de paridade não funde nenhum.
- Leitura: a imagem verdadeira é curta; o custo está em produzi-la. Medida, não cota. `AFronteira` segue [OPEN].
- `J_imagem_invariancia.py` + resultado (11/12, 09h30 de Recife): 12 ordens de leitura por fórmula. Invariantes: Z, o perfil nulo das falsas, os extremos, máximo ≤ Z, e o perfil inteiro quando Z = 1. O perfil por corte, a soma e o máximo mudam com a ordem quando Z ≥ 3. Medida, não cota.

## 11/12/2026, 13h30 de Recife: a cota da renúncia

- Do operador (via Gemini): `ACotaDaRenuncia.lean` + as instâncias `cota_integral_poco` e `cota_integral_verificador_cru` + `ACotaDaRenuncia_registro_operador.json`. No kernel; uma prova ajustada (`obstrucao_dinamica_do_residuo`), enunciados inalterados; original em `fintm2_como_enviado/ACotaDaRenuncia_como_enviado.lean`.
- Da oficina: `ARenunciaNaoPagaAMaquina` (`a_renuncia_e_gratuita`: o leitor renunciado existe para toda função, computável ou não; `a_renuncia_nao_move_a_fronteira`).
- Leitura: `cota_integral_iff_maquina_polinomial` reduz a cota integral a `PolyOutputs`; a renúncia tira o oráculo e não produz máquina. `AFronteira` segue [OPEN].

## 11/12/2026, 15h de Recife: o pacote do Kimi (a oração habitada)

- Do operador (com o Kimi): `ACotaDaRenuncia.lean` (segunda escrita, leitor = par de máquina `FinTM2` e resíduo) e `ACotaDaRenunciaPontes.lean`. No kernel; o primeiro com o nome `ACotaDaRenunciaOracao`, para não colidir com o arquivo homônimo da manhã. Ajustes: importação, duas provas, as três provas de polinômio não nulo (avaliação em 1 no lugar de `decide`) e três definições marcadas `noncomputable`. Enunciados inalterados; originais em `fintm2_como_enviado/`.
- Também do pacote: `ACotaDaRenuncia_kimi.json`, `HANDOFF_CLAUDE_RENUNCIA_v417.md`, `candidatos_a_adicionar_renuncia_espelho.txt`, `cota_da_renuncia_bancada.py` + resultado e a nova versão de `comparativo_rup_vs_pr.py` + resultado. Reexecução em `Pacote_renuncia_reexecucao_oficina.json`: bancada idêntica (ela confere texto e sha256, não prova); comparativo idêntico salvo tempos.
- Os seis `.lean` antigos do zip são os originais anteriores ao reparo e não foram copiados sobre o kernel. Os demais arquivos do zip são idênticos aos já incorporados.
- Da oficina: `AOracaoNaoOlhaOResiduo` (`todo_leitor_renuncia_de_graca`, `a_cota_integral_nao_depende_do_leitor`, `a_marca_de_aberto_e_vazia`).
- Leitura: verificador pareado, poço e verificador cru habitam a oração com relógio não nulo, e as três recebem testemunha ou contorno. O resíduo é um número escolhido à parte da máquina; a equivalência da cota integral é por definição; `aFronteiraSAT_geral_aberta` é `True`. `AFronteira` segue [OPEN]. O gate não se move.

## 12/12/2026, 12h de Recife: o sentido, o campo e a máquina geral

- Do operador (com o Kimi): `FinTM2_IALD_Geral.lean`, `SurveyPropagation.py` + resultado e `espectro_gradiente_negativo_resultado.json` (sem o script). Reexecução em `Pacote_sentido_reexecucao_oficina.json`: o SP do pacote sai idêntico; o espectro não é reexecutável.
- `FinTM2_IALD_Geral` no kernel com reparos declarados no cabeçalho (campo `m`; `outputsFun_IALD_geral` não tipava e recebeu a codificação `cod` como parâmetro). Original em `fintm2_como_enviado/`.
- Da oficina, no kernel: `AMaquinaGeralEOPoco` (a máquina geral é a do poço; se decidisse SAT por uma codificação, o sentido já estaria na codificação) e `OSentidoConstroiONome` (autoredutibilidade: `n` perguntas ao sentido escrevem a testemunha).
- `SP_com_sinais.py` + resultado: Survey Propagation na forma publicada, com os sinais. O sinal da complexidade lê o sentido como estatística (AUROC 0,93 onde o campo converge; os quatro pontos de parede lidos certo), sem certificado e com erros nos dois lados. A decimação sem retrocesso acha testemunha em 61 de 78 fórmulas verdadeiras; WalkSAT sozinho, em 74 de 78.
- `J_deflexao_theta_M.py` + resultado: deflexão entre o gradiente no zero modular e o subespaço de curvatura negativa, com θ_M em runtime. Em 210 fórmulas na transição o ângulo fica entre 31 e 74 graus, AUROC 0,47; em 45 pares de sentido oposto a uma cláusula de distância nenhum cruza θ_M; o fluxo com passo sin θ_M acha testemunha em 30 de 142.
- Kernel candidato: 38 módulos, 177 termos no trio. `AFronteira` segue [OPEN]. O gate não se move.

## 12/12/2026, 20h de Recife: a oração como conjugação no comutante; bijetora ou injetiva

- Da oficina, no kernel: `AOracaoEConjugacaoNoComutante` (toda conjugação, a forma de `x ↦ JxJ`, é bijetora, preserva o Um, leva comutante em comutante e, por ser anti-linear, não é a identidade) e `OEspelhoPreservaOSentido` (nas fórmulas: o espelho de paridade é bijeção, o Nome conjugado lê a fórmula conjugada, `decideSAT` é invariante).
- Bijetora ou injetiva: as duas leis valem nos dois sentidos da seta; o sentido, como mapa das fórmulas nos dois valores, é sobrejetor e não injetor; o Nome não é único. Bijetora é a conjugação.
- Fora do kernel: que a fronteira seja fator III₁ com tal `J` (teoria modular, ausente do Mathlib). Nenhuma contagem de passos. Kernel candidato: 40 módulos, 190 termos. `AFronteira` segue [OPEN].

## 12/12/2026, 21h de Recife: XOR como derivada e integral

- Da oficina, no kernel: `OXorEDerivadaEIntegral`. Teorema fundamental discreto sobre 𝔽₂ (`derivada_da_soma`, `soma_da_derivada` com a borda `g 0`); a porta `(a, b) ↦ (a, a ⊕ b)` com matriz `M`, `M² = I`.
- Correções ao texto recebido: integral e derivada não são a mesma operação; a diferença de Boole é nilpotente; `M` comuta com a conjugação do bit lido e não com a dos dois bits. O `J` usado é o espelho de paridade; a identificação com o `J` modular é analogia.
- Kernel candidato: 41 módulos, 201 termos. `AFronteira` segue [OPEN].

## 14/12/2026: o separador do grafo como operação

Palavras do operador: «isso é uma operação, não é ontologia, porque é o separador do grafo».

- Lean (candidato, fora do selo): `TGLExt.OSeparadorDoGrafo`. `o_separador_reparte_o_sentido`: `A ++ B` é satisfazível se e somente se os dois lados têm leituras que concordam no separador. `sem_separador_o_sentido_e_produto` e `o_bit_do_sentido_e_o_produto`: sem variável partilhada, o sentido do todo é o produto.
- Medida: `J_separador_do_grafo.py` e `J_separador_do_grafo_resultado.json`. Largura de árvore do grafo primal, cota inferior (MMD+) e superior (grau mínimo).
  - 3-SAT aleatório na razão 4,26: inferior 19, 27, 32, 37, 45, 52 e superior 35, 69, 103, 137, 208, 277 para n = 50, 100, 150, 200, 300, 400. A superior fica em 0,69 n; a inferior cresce sem parar.
  - Pombos com h buracos (h = 3 a 12): inferior 2h − 1, superior de 7 a 103.
  - Controle em cadeia (cláusulas numa janela de 6 variáveis): 5, constante, para n de 50 a 400.
- Leitura: a operação é exata e custa 2^k leituras para um separador de k variáveis. Onde o separador é limitado (cadeia) ela é polinomial. Na parede do 3-SAT e nos pombos o separador cresce com n. É medida da largura do grafo, não cota inferior para SAT: outra operação pode não passar pelo separador.

## 14/12/2026: o J no zero, os dois zeros e a regra de Boole no psibit

Palavras do operador: «O habitante universal do zero modular, J de Tomita no zero para toda CNF em polinomial»; «tem um zero que o nome não habita, que é o zero absoluto»; «esse critério é o do comutante, é do psibit, binário segundo a regra de Boole, custando um bit o apagamento do falso e leitura dele como resíduo (z)».

- Lean (candidatos, fora do selo): `TGLExt.OJNoZeroEOZeroDeZ` (o J de toda CNF é universal e não lê o sentido; o sentido é o coeficiente constante de Z; os dois zeros) e `TGLExt.ARegraDeBooleNoPsibit` (`a_regra_de_boole_le_o_sentido`: a árvore binária lê `decideSAT` sem testemunha; `apagamentos_eq`: 2^n − 1 OUs; `o_ou_nao_se_desfaz_com_um_bit`).
- Medida: `J_residuo_de_boole.py` e resultado. z = ramos falsos apagados pela regra podada, na ordem das variáveis, com teto de 30000 nós.
  - Pombos, com propagação de unidade: z = 9, 52, 375, 3246 para h = 3, 4, 5, 6; h = 7 estoura o teto. Sem propagação: 99, 783, 7203, depois estoura.
  - 3-SAT na razão 4,26, com propagação: mediana de z 9, 27, 72, 703, 226 para n = 20, 30, 40, 50, 60 (as fórmulas com Nome param cedo; as cinco de n = 50 eram falsas). Sem propagação estoura de n = 30 em diante.
  - Cadeia (janela 6), com propagação: mediana 34, 266, 515, 456 para n = 50, 100, 200, 400, com um estouro em n = 100 e um em n = 400.
- Leitura: a regra é correta e binária. O resíduo que ela carrega não ficou polinomial nos pombos nem na parede. É medida de uma ordem e de uma poda, não cota.

## 14/12/2026: a cauda conta os falsos; a derivada é o polinômio

Palavras do operador: «o número de falsos é a cauda e já tipamos isso»; «a integral é a identidade e a derivada é o polinômio; uma está para outra e alimenta a bijeção».

- Lean (candidatos, fora do selo): `TGLExt.ACaudaContaOsFalsos` (a cauda selada de `OTempoEACauda`, em s = 0, é o número de leituras falsas; pode ser 2^n) e `TGLExt.ADerivadaEOPolinomio` (`mob`, a derivada booleana letra a letra; `a_derivada_e_a_integral_sao_a_mesma_bijecao`: derivar duas vezes devolve a função; `o_zero_absoluto_e_o_polinomio_nulo`; `o_sentido_e_um_coeficiente`).
- Medida: `J_polinomio_derivado.py` e resultado. Monômios do polinômio (sobre o corpo de dois) do prefixo de cláusulas, máximo ao longo da leitura, exato por tabela (n ≤ 20).
  - Pombos: 27, 2401, 759375 para h = 2, 3, 4, isto é, (2^h − 1)^(h+1); o polinômio final é nulo.
  - 3-SAT na razão 4,26: máximo médio 369, 873, 2288, 8547, 24315 para n = 10, 12, 14, 16, 18 (cerca de 1,7 vez por variável).
  - Cadeia (janela 6, cláusulas em ordem): 94, 111, 427, 2384, 153 para n = 10 a 18, sem tendência clara nestas amostras.
- Leitura: a bijeção é exata e é uma involução. Ela troca 2^n valores por 2^n coeficientes; nos pombos e na parede o polinômio intermediário cresceu exponencialmente nesta ordem. É medida, não cota.

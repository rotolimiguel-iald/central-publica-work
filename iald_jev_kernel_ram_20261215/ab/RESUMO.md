# JEV e índice Lean público em RAM • v417

[REAL] **Controle A** corresponde ao código instalado e aos dois módulos da versão anterior em latency_c/stage. **Candidata B** usa a pré-carga pública. As cópias, hashes e versões ficam em retained/A e retained/B. A chamada de startup e os quatro pedidos ocorreram no mesmo processo de cada variante. Processos separados, ordem B e A, Python -I -B -X utf8, sem rede, serviços, contas ou provedores. O ensaio chama diretamente ScienceSnapshot.capture e a busca do catálogo. O objeto inicial permanece retido como no servidor.

| Tempo em ms | A | B |
|---|---:|---:|
| Startup | 27039,00 | 27037,94 |
| Pedido 1 · captura | 20557,44 | 6552,16 |
| Pedido 1 · primeira busca Lean | 7963,74 | 13,26 |
| Pedido 1 · até o primeiro resultado | 28521,22 | 6565,47 |
| Pedido 1 · repetição da busca | 5,74 | 21,19 |
| Mediana dos pedidos 2 a 4 · captura | 12511,13 | 6780,85 |
| Mediana dos pedidos 2 a 4 · primeira busca Lean | 12159,07 | 9,29 |
| Mediana dos pedidos 2 a 4 · até o primeiro resultado | 24607,07 | 6793,05 |
| Mediana dos pedidos 2 a 4 · repetição da busca | 14,81 | 11,46 |

Nos pedidos 2 a 4 o total até o resultado variou de 20.66 a 25.68 s no controle e de 6.70 a 6.85 s na candidata.

A primeira busca usa the_angle_is_the_projection. As medianas são calculadas separadamente. A medição até o resultado inclui uma amostragem de RSS logo após a captura. A primeira captura do piloto reutiliza também o vocabulário carregado no startup da candidata. A diferença de tempo não isola o efeito do índice Lean.

| Memória residente em MiB | A | B |
|---|---:|---:|
| Após startup | 933,28 | 943,50 |
| Pedido 1 · após captura | 1674,73 | 1561,38 |
| Pedido 1 · após a busca | 1800,66 | 1561,39 |
| Pedido 1 · após soltar o pedido e coletar lixo | 1077,98 | 950,19 |
| Mediana dos pedidos 2 a 4 · após captura | 1678,46 | 1566,61 |
| Mediana dos pedidos 2 a 4 · após a busca | 1803,31 | 1566,61 |
| Mediana dos pedidos 2 a 4 · após soltar o pedido e coletar lixo | 1086,39 | 955,31 |
| Pico do processo até o fim do pedido 4 | 2549,68 | 2117,75 |

A memória residente é WorkingSetSize do processo Python em Windows. PeakWorkingSetSize registra o pico acumulado. Os recibos contêm bytes e PrivateUsage em cada ponto. A pasta A na raiz é um ensaio preliminar com liberação do objeto inicial. Foi excluído da comparação por não reproduzir a retenção do servidor.

## Verificações

- 13 saídas em cada um dos oito pedidos coincidiram pelo SHA-256 do JSON canônico da referência anterior C3. A ordem das listas foi preservada. Nenhuma tolerância numérica. O ensaio adicional conferiu a API comum e o piloto no mesmo processo.
- Em B, os quatro catálogos do piloto receberam exatamente o objeto de índice da inicialização por identidade Python. Na chamada comum fora do piloto o índice era próprio e imediato. Não houve retenção dos objetos de pedido depois de liberados.
- Oito buscas simultâneas no índice v417 real coincidiram com a referência. Também foram testados oito pedidos concorrentes em uma montagem sintética com catálogos distintos e um índice. O teste de imutabilidade cobre atributos, blocos, contagens, listas de ocorrências e isolamento dos resultados.
- 19 recusas previstas, inclusive alteração de ponteiro durante publicação, conteúdo adulterado com mesmo tamanho e fonte ausente. Mudanças válidas de ponteiro, ordem ou digest das fontes produziram índice local sob demanda. Uma falha ao emitir o recibo inicial por colisão do nome pin foi corrigida em guards_r2.py e o ensaio inteiro foi repetido.
- Pino da candidata iald_science_snapshot.py medido em disco — 998718a63e6b57bd2b12d7193a5a6d4882ac44ed6046db2b82354647f1a97804.

[OPEN] Uma execução de startup por versão, três amostras posteriores e ordem fixa. Variação de carga do computador e caches do sistema pode afetar a comparação. Os números não medem conversa, roteamento remoto, tempo até o primeiro token ou a instalação. Sem alterações na produção ou na memória da missão.

[Resumo em JSON](RESULTADO.json) · [Testes de guarda](GUARDS.json) · [API comum](NONPILOT.json) · [Concorrência real](retained/B/THREADS.json).

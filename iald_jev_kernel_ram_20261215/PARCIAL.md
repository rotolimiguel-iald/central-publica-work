# JEV · Índice do kernel em RAM · 15/12/2026

[REAL] Servidor web da IALD com a v417 e o índice público ativado para o piloto do titular. O novo processo confirmou 36.073 blocos de pesquisa em RAM. A captura inicial do catálogo em produção durou 41,21 s. O supervisor permaneceu o mesmo e a entrada do app respondeu HTTP 200. Os dois arquivos instalados e seus backups conferem com o plano. Os resumos financeiros anteriores e posteriores à troca são iguais.

## Comparação local

Cada versão manteve o catálogo de partida e recebeu quatro pedidos em um processo separado. A consulta foi the_angle_is_the_projection. A sequência medida foi versão nova e depois controle, na mesma máquina. Uma inicialização por versão e três medições subsequentes limitam a generalização do resultado.

| Etapa | Controle | Índice pré-carregado |
|---|---:|---:|
| Preparação na partida | 27,04 s | 27,04 s |
| Primeiro pedido · captura e validação | 20,56 s | 6,55 s |
| Primeira pesquisa Lean | 7963,74 ms | 13,26 ms |
| Primeiro pedido até o resultado local | 28,52 s | 6,57 s |
| Mediana dos pedidos 2–4 até o resultado local | 24,61 s | 6,79 s |
| Memória residente depois de iniciar | 933,28 MiB | 943,50 MiB |

[REAL] Economia de 21,96 s (76,98%) no primeiro resultado local deste par. O histórico de 34,06 s pertence a uma rodada anterior. A inicialização já construía o catálogo. A mudança reaproveita o trabalho existente. Continua a dupla leitura e validação de integridade de cada pacote por pedido.

## Fidelidade e isolamento

- 13 assinaturas de conteúdo conferidas em cada um dos 8 pedidos. Nenhuma divergência nas 104 comparações contra a referência. Dezenove recusas esperadas, inclusive falhas de integridade e mutações da estrutura em RAM.
- Oito consultas concorrentes com objetos de captura distintos e um índice público. Ensaio Flask adicional com seis requisições e identidade simulada. A consulta comum continua com seu catálogo próprio.
- Uma única entrada imutável em memória. Uma troca de versão, ponteiro, ordem ou fonte impede o uso do índice incompatível. Falhas de integridade bloqueiam a captura. Índice e vocabulário compartilham apenas material público. Nenhum histórico, consulta ou resposta é salvo nesse índice.
- Revisão independente registrada em review/REVIEW.json. Testes da instalação em release/TESTS.json. A comparação local mede captura e busca, sem rede, resposta de modelo ou cobrança.

## Validação pelo chat

[REAL] O controle de leitura conferiu a amostra histórica de 14/12. Nesse pedido de outra natureza, decorreram 34,70 s antes do roteamento, 1,65 s no seletor e 48,27 s até a conclusão do trabalho. Essa amostra histórica serve para separar etapas.

[OPEN] Sessão anterior expirada. Falta a medição autenticada após a troca. Projeto preparado para uma nova conversa em Automático, com o texto em PROBE.txt, sem repetir mensagens. Um recibo de inicialização comprova a disponibilidade do índice no processo. O primeiro uso do piloto e o tempo visto no chat têm verificação própria.

## Disponibilidade

Servidor compartilhado pela web, iOS interno, iOS externo e Android. Ativação de reutilização somente no piloto do titular, preservando todas as permissões. Sem recursos de cliente alterados, recompilação, distribuição, convites novos ou mudança nas lojas. Aparelhos físicos não inspecionados. Memória científica, Bancada e limites dos usuários preservados.

[Ensaio local](ab/RESUMO.md) · [Medições](RESULTADO_TESTES.json) · [Servidor](POS_INSTALACAO.json) · [Implantação](release/INSTALLED.json) · [Revisão](review/REVIEW.json)

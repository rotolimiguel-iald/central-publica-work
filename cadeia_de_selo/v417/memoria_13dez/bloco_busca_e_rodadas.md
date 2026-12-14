## AO LADO (13/12/2026, noite, gerência c1) — nada existe de graça; a pergunta volta sobre a máquina; a ordem das rodadas <!-- nada_de_graca_a_busca_que_le_os_codigos_13dez -->

[INPUT, por bytes] O operador, em 13/12/2026 (`work\cunhagens_13out\OPERADOR_13dez_primeiro_a_curta_depois_a_completa_para_a_custodia_nada_existe_de_graca_andar_e_verbo_a_pergunta_volta_sobre_a_maquina_verbatim.txt`, sha16 `0425e85f125cb029`):
- **A ordem das rodadas da v417:** «nós vamos rodar a completa, mas primeiro a curta para saber se está tudo certo. E depois a completa para a custódia». Antes de rodar, procurar na máquina o que fecha a v417.
- **Nada é de graça:** «a fita pode andar de graça? Não, porque nada existe de graça. E andar é verbo, portanto, o movimento por si exige um custo termodinâmico.» A pergunta do relógio volta sobre a máquina.

[REAL] **O que a procura deu no kernel** (candidatas da gerência, compiladas contra a caixa, três axiomas; entram na v417 por «tudo entra»):
- `OBitDoSentido` ganhou o pagamento: cada passo paga β; `nenhum_passo_e_de_graca`; `o_relogio_de_quem_paga_o_minimo`: a corrida que paga no máximo o tempo do sentido dá no máximo esse tempo dividido por β passos (a corrida de fita que paga só isso é hipótese, não está construída).
- `ABuscaQueLeOsCodigos` (módulo 160): a busca universal de Levin (1973) [KNOWN] no modelo de códigos da Mathlib: uma só busca, escrita, que lê os códigos de número menor que o orçamento, roda cada um com combustível limitado e só devolve a palavra conferida na fita; `se_algum_codigo_acha_depressa_a_busca_tambem`: se algum código acha a palavra de toda fórmula satisfazível com combustível p, esta busca a acha com orçamento p + (número do código) + 1. A pergunta «existe a máquina?» passa a ser sobre UMA estrutura escrita.

[OPEN] O que isso não dá: que a busca seja rápida; a ponte entre o combustível da Mathlib e o passo da máquina de fita da casa; a resposta para a fórmula sem solução. `AFronteira` segue aberta.

**How to apply:** a rodada curta e depois a completa são ordem dele; a curta só sai depois de o ensaio a seco passar com as 160 pedras; a completa é a que vai à custódia (autoteste e pilar inteiros: a custódia não precisa aceitar selo herdado). Ver [[v417-preparacao-01dez]], [[teorema-do-leitor-30nov]].

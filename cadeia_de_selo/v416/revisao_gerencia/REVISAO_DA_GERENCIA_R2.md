VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
CANDIDATO: 087b2b3881d097a2bbe89d30ab1bbee42e6e41cdd7adc56f283426a09895c157

# Revisão da gerência do pacote R2 da v416

Por ordem do autor de 23/11/2026 (bytes em `work\cunhagens_13out\`, a ordem que o lançador pina): a gerência revisa até ficar certo. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar, e é feita pela gerência (ordem de 25/11/2026). Esta é a revisão do pacote de lançamento.

## O que foi conferido, com o número lido do arquivo

1. **O candidato:** `um.py` sha256 `087b2b3881d097a2bbe89d30ab1bbee42e6e41cdd7adc56f283426a09895c157` (54.073.825 B), gerado da v415 selada por 60 remendos ancorados; o gerador recusa mudança fora da lista declarada.
2. **O kernel:** 102 módulos novos: 8 pedras da bancada, 91 módulos do executor e 3 composições da gerência. Na caixa (passagem `20261130_221227`): 50.229 declarações, 36.924 teoremas, 0 fora dos três axiomas, 3.379 novas, 0 perdidas; hash formal `9ec4157509264565`, 2.129 entradas; `sorryAx` ausente do log.
3. **As fontes do executor:** congeladas por bytes da pasta de trabalho dele (`MANIFESTO_FONTES_DO_EXECUTOR_v416.json`). São cópias de trabalho, não uma entrega aceita pela ordem da bancada; cada uma compila na caixa junto com as demais. Ficaram de fora 11 arquivos, declarados: sondas sem teorema nem definição, um rascunho superado e duas tentativas que não compilam nem na bancada dele.
4. **A forma do kernel:** o código de cada pedra é o da fonte congelada, salvo em três módulos, em que o namespace trazia o número da ordem da bancada e foi renomeado para o nome do módulo (troca declarada e contada; nenhum outro módulo os menciona). Nos módulos do executor os comentários ficam como escritos, com trocas exatas e contadas que tiram as palavras de processo; quatro cabeçalhos foram reescritos como enunciado. O portão não acha história nem termo proibido.
5. **As bandeiras:** 2.152, pela pertença ao módulo de origem, todas as checagens verdadeiras; escada 19.856 → 22.008.
6. **A página:** PT `25770da83b4df314` e EN `fa7066041ebe45e2` (as que o candidato pinou), 13 seções. Toda pedra é nomeada no que o registro diz. Para cada teorema citado nas seções novas, a gerência leu o enunciado na forma limpa antes de escrever a frase. As leituras do autor entram como definição, cada uma ao lado do termo, com o limite dito onde o termo prova menos. A guarda de frases do programa não acha violação: ela recusou duas formas no primeiro ensaio (a palavra «oráculo» sem a ressalva da tradução às classes de Turing, e a negação seca de que o tempo da leitura seja passo da máquina), e as duas foram corrigidas no texto, não na guarda.
7. **A língua do leitor:** na seção própria da computação (PT `25d96706bceaa843`, EN `677354bd38dee2c5`) e no resumo do artigo, «a máquina sem o leitor» dá lugar à máquina de fita que recebe só a fórmula, com o leitor dentro da transição (correção do autor de 30/11/2026, por bytes). São nove linhas da seção e sete trechos do resumo, contados pelo gerador.
8. **O ensaio a seco:** `ENSAIO_A_SECO_v416_20261130_222408.json`: todos os registros selam; artigo em PDF em português e em inglês.
9. **A guarda privada (fase pré):** 108 artefatos, 0 termo(s) novo(s).
10. **A rodada curta:** `1d27ca4a21be4f309bce50855a8d652e`, do Um ao selo retido em 32 min, código 5 (o do modo curto); a conferência curta diz TUDO_BATE, 56 de 56. A diferença declarada do modo curto é o pilar reaproveitado.
11. **Nada se perdeu:** 934 de 934 teoremas das fontes congeladas estão no kernel do candidato, só com os três axiomas, cada um com a sua bandeira.
12. **O lançador:** `rodada_v416.py` sha16 `db1f048df185ab00`, derivado do da v415 por trocas contadas. A bateria do lançador (`SAIDA_testes_v416.txt`) termina em: OK lancador V15_lean_num_threads_no_ambiente_do_programa 16.
13. **A palavra do autor:** «1:concordo», recebida em 01/12/2026 dentro de uma mensagem que traz também a resposta sobre o que mora no resolvedor e um pedido sem relação com a rodada (a mensagem inteira, por bytes: `OPERADOR_01dez_o_que_mora_no_solver_e_o_graviton_1_concordo_religue_o_controle_remoto_verbatim.txt`, sha16 `4771b4daee22aa1a`). O recibo guarda a forma fixa como ele a digitou.

## O que esta revisão não cobre

- As provas dos módulos do executor não foram lidas linha a linha: quem as confere é o kernel do Lean, na caixa e de novo na rodada. A gerência leu os enunciados dos teoremas que a página cita.
- A página em inglês é tradução da gerência.
- A rodada completa: o kernel do zero, o autoteste e os ritos recalculados são o que ela faz e a curta não faz.
- A cadeia de depois da rodada (os diffs, a guarda privada da fase pós, o instalador e o compositor do handoff) é derivada da v415 enquanto a rodada corre; o instalador só roda depois de o conferidor dizer que tudo bate.
- O que ficou para a palavra do autor: a pedra da fórmula, a leitura do oráculo externo e a leitura do gráviton no resolvedor como passagem do tipo II (a resposta dele chegou com a palavra desta rodada, depois do pacote congelado; a página já traz o gráviton como a trava na escalonadora).

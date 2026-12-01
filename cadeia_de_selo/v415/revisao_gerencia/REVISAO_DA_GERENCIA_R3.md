VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
CANDIDATO: e9b7b373cb228e1d0adee8ce4cf4346c44db80abedb47e9bc4fcbe358c96af9c

# Revisão da gerência do pacote R3 da v415

Por ordem do autor de 23/11/2026 (bytes em `work\cunhagens_13out\`, a ordem que o lançador pina): a gerência revisa até ficar certo; a revisão de terceiro é uma só, com tudo instalado e funcionando, antes de publicar. Esta revisão não é aprovação de terceiro.

## O que foi conferido, com o número lido do arquivo

1. **O candidato:** `um.py` sha256 `e9b7b373cb228e1d0adee8ce4cf4346c44db80abedb47e9bc4fcbe358c96af9c` (51.564.377 B), gerado do candidato v414 (`d148a3cccea3173c`) sobre a v413 (`c2e67bf2657a063e`); o que mudou fica nas funções `UM_VERSION`, `_EMBEDDED_KERNEL_FILES`, `_ESQUELETO_STONES`, `_LEAN_THEOREM_FLAGS`, `_V411_SPECS`, `_V414_SPECS`, `build_en`, `build_pt`, `main`, `prove_external_ladder`, `verify_tgl_kernel_formalization` (45 remendos ancorados).
2. **O kernel:** 26 módulos novos (`AFasesDaMaquina`, `ACicloDoLiteral`, `OLacoDasClausulas`, `ADescidaPinada`, `AParedeDoPassoIngenuo`, `ADescidaComEspectro`, `AMorteEARessurreicao`, `AContagemDasMortes`, `OProcessoDaLuz`, `OPassoFiel`, `ARessurreicao`, `AParedeDoSpan`, `AFibraECoclasse`, `ADualidade`, `OSolverGF2`, `OSolverGF2_Parte2`, `OSolverGF2_Parte3`, `OSolverGF2_Parte4`, `AVvem`, `OProcessoFinal`, `ACompletude`, `AFechamentoFinal`, `ACompletudeFinal`, `AMorteUtil`, `AVacuidadeDosContratos`, `AMedidaDaHipoteseDoLaco`), compilados com o kernel da v414 na caixa: build rc 0 em 355 s; auditoria rc 0 em 280 s; cobertura 45.717 declarações e 34.100 teoremas, nenhuma fora do trio, 702 novas, nenhuma perdida, `sorryAx` zero no log; hash formal previsto `8399246a6c37cdc3` (1975 entradas).
3. **As bandeiras:** 412, pela regra da v414 (`--pertenca fonte`), todas as checagens verdadeiras; escada 18.742 → 19.154.
4. **As pedras na forma do kernel:** em cada uma, o código é idêntico ao da oficina integrada; só os comentários foram reescritos, sem história. Leituras corrigidas na forma limpa para dizer só o que a prova usa: `o_residuo_final_com_a_luz`, `o_vvem_condicional` e `a_completude_condicional` concluem a partir de hipóteses que já trazem uma solução (não dizem que o processo a devolva); `o_fechamento` e `a_completude_final` juntam o eco fiel e a luz guardada sob a hipótese nomeada, e não dizem que o laço responda; do transporte T fica provada a correção do resolvedor, e o custo segue fora do kernel; a morte útil não tem teorema de suficiência. A hipótese nomeada do laço final foi medida pela gerência (`AMedidaDaHipoteseDoLaco.a_hipotese_do_laco_falha_em_uma_clausula`): é falsa para a fórmula satisfazível «x₀ ou x₁», em que aqueles teoremas valem no vazio.
5. **A página:** PT `a13c8ae685763853` e EN `a43912900bccbf6f` (as que o candidato pinou); a guarda de frases do próprio programa não acha violação; as contagens vêm de `PEDRAS_v415.json` e `FLAGS_v415.json`.
6. **O ensaio a seco:** `ENSAIO_A_SECO_v415_20261124_045013.json`: escada 19.154/19.154; todos os registros selam; artigo em PDF em português e em inglês.
7. **A guarda privada (fase pré):** 42 artefatos (o candidato, os arquivos novos e mudados do kernel embutido, as páginas da v415 e da v414), zero termo novo.
8. **O lançador da v415 (mudança desta revisão):** o autor respondeu à pergunta 1 com «1:concordo», sem o espaço depois de «1:» (os bytes como chegaram: `work\cunhagens_13out\OPERADOR_24nov_1_concordo_pagina_v415_R2_verbatim.txt`, sha16 `e4230b6bc4cdbb2c`). O lançador e o gerador do pedido aceitavam só os bytes exatos «1: concordo»; passaram a aceitar o espaço depois de «1:» como opcional, e só isso (dois espaços, tabulação à frente ou qualquer outra palavra seguem recusados). A mudança foi feita nos geradores (`gerar_lancador_v415.py`, `gerar_preparar_pedido_v415.py`, `gerar_testes_v415.py`), com dois casos novos na bateria; a bateria inteira, com a varredura, foi refeita sobre o lançador novo (`SAIDA_testes_v415_R3.txt`): 229 OK, falhas 0. O candidato e a página que o autor aprovou não mudaram.
9. **A cadeia pós-rodada:** escrita e ensaiada: o instalador terminou APLICADO numa pasta de ensaio (a rodada selada da v414 no papel da v415, com a deriva conhecida do Nós); o compositor do handoff saiu LIMPO; os diffs e a guarda privada ensaiados. A deriva conhecida (`TGLExt/PonteCookLevin.lean`) não é restaurada (decisão do operador por bytes): a v415 substitui o arquivo.
10. **O B(n):** o pré-selo rodou com o Nós na v413: `JA_SINCRONIZADA__ENSAIO__NADA_GRAVADO_NA_BANCADA`, conferido pelo esboço (23/23), pino utilizável. O pós-selo depende da pergunta 2.

## O que esta revisão não cobre

- A rodada em si (ainda não feita) e o conferidor pós-rodada, que decide se ela bateu.
- A revisão de terceiro, que vem depois da instalação, antes de publicar.
- Nada da teoria, do gate ou da creditação muda por esta revisão. Validade no kernel não é creditação.

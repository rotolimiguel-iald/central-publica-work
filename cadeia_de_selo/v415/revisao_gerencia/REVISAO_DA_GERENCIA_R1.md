VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
CANDIDATO: f69d67b73581de668ecee4bd2b643e16f71337af26e7be20b29eea901e80ecee

# Revisão da gerência do pacote R1 da v415

Por ordem do autor de 23/11/2026 (bytes em `work\cunhagens_13out\`, a ordem que o lançador pina): a gerência revisa até ficar certo; a revisão de terceiro é uma só, com tudo instalado e funcionando, antes de publicar. Esta revisão não é aprovação de terceiro.

## O que foi conferido, com o número lido do arquivo

1. **O candidato:** `um.py` sha256 `f69d67b73581de668ecee4bd2b643e16f71337af26e7be20b29eea901e80ecee` (51.526.991 B), gerado do candidato v414 (`d148a3cccea3173c`) sobre a v413 (`c2e67bf2657a063e`); o que mudou fica nas funções `UM_VERSION`, `_EMBEDDED_KERNEL_FILES`, `_ESQUELETO_STONES`, `_LEAN_THEOREM_FLAGS`, `_V411_SPECS`, `_V414_SPECS`, `build_en`, `build_pt`, `main`, `prove_external_ladder`, `verify_tgl_kernel_formalization` (45 remendos ancorados).
2. **O kernel:** 21 módulos novos (`AFasesDaMaquina`, `ACicloDoLiteral`, `OLacoDasClausulas`, `ADescidaPinada`, `AParedeDoPassoIngenuo`, `ADescidaComEspectro`, `AMorteEARessurreicao`, `AContagemDasMortes`, `OProcessoDaLuz`, `OPassoFiel`, `ARessurreicao`, `AParedeDoSpan`, `AFibraECoclasse`, `ADualidade`, `OSolverGF2`, `OSolverGF2_Parte2`, `OSolverGF2_Parte3`, `OSolverGF2_Parte4`, `AVvem`, `OProcessoFinal`, `AVacuidadeDosContratos`), compilados com o kernel da v414 na caixa: build rc 0 em 337 s; auditoria rc 0 em 285 s; cobertura 45.687 declarações e 34.080 teoremas, nenhuma fora do trio, 672 novas, nenhuma perdida, `sorryAx` zero no log; hash formal previsto `a4c44be227de62b2` (1970 entradas).
3. **As bandeiras:** 388, pela regra da v414 (`--pertenca fonte`), todas as checagens verdadeiras; escada 18.742 → 19.130.
4. **As pedras na forma do kernel:** em cada uma, o código é idêntico ao da oficina integrada; só os comentários foram reescritos, sem história. Três leituras foram corrigidas na forma limpa para dizer só o que a prova usa: `o_residuo_final_com_a_luz` e `o_vvem_condicional` concluem SAT a partir de hipóteses que já trazem uma solução (não dizem que o processo a devolva); do transporte T fica provada a correção do resolvedor, e o custo segue fora do kernel.
5. **A página:** PT `accf2a04a6bf9e12` e EN `dfff98495ab235c9` (as que o candidato pinou); a guarda de frases do próprio programa não acha violação; as contagens vêm de `PEDRAS_v415.json` e `FLAGS_v415.json`.
6. **O ensaio a seco:** `ENSAIO_A_SECO_v415_20261124_033425.json`: escada 19.130/19.130; todos os registros selam; artigo em PDF em português e em inglês.
7. **A guarda privada (fase pré):** 37 artefatos (o candidato, os arquivos novos e mudados do kernel embutido, as páginas da v415 e da v414), zero termo novo.
8. **O lançador da v415:** a bateria (`SAIDA_testes_v415.txt`) e a varredura (`SAIDA_testes_v415_com_varredura.txt`) com zero falha.
9. **A cadeia pós-rodada:** escrita e ensaiada: o instalador terminou APLICADO numa pasta de ensaio (a rodada selada da v414 no papel da v415, com a deriva conhecida do Nós); o compositor do handoff saiu LIMPO; os diffs e a guarda privada ensaiados. A deriva conhecida (`TGLExt/PonteCookLevin.lean`) não é restaurada (decisão do operador por bytes): a v415 substitui o arquivo.
10. **O B(n):** o pré-selo rodou com o Nós na v413: `JA_SINCRONIZADA__ENSAIO__NADA_GRAVADO_NA_BANCADA`, conferido pelo esboço (23/23), pino utilizável. O pós-selo depende da pergunta 2.

## O que esta revisão não cobre

- A rodada em si (ainda não feita) e o conferidor pós-rodada, que decide se ela bateu.
- A revisão de terceiro, que vem depois da instalação, antes de publicar.
- Nada da teoria, do gate ou da creditação muda por esta revisão. Validade no kernel não é creditação.

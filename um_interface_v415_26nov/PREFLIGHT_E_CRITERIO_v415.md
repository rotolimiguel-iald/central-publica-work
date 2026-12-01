# Modo completo da Interface do Um na v415: critério, fixado antes da rodada

Gerência c1, 26/11/2026. Nenhuma rodada foi lançada. É o critério de 22/11 (`work\modo_completo_22nov\PREFLIGHT_E_CRITERIO.md`, sha16 `9c39f247d2b3c1ae`) com os valores da v415, lidos por script do selo em disco (`um_absoluto_selo.json`, sha256 `64e90ce9b8b967d5f433972f26d346c5c858c11629b5f997cc50208674535c72`).

## O que mudou desde 22/11

- [REAL, lido do `um.py` e do selo] A v415 traz o que faltava ao motor na v413: a identidade sai do `um.py` sozinho, em pasta vazia (`arquivo_unico_v414`); o prazo do build do kernel deixou de cortar a rodada a frio; sem as duas testemunhas o motor não entrega selo (`SEAL_WITHHELD`, saída 5); os insumos externos são conferidos por sha256 antes do cálculo (`external_inputs_v414`, 942 linhas na rodada selada, todas iguais).
- [REAL] A rodada selada da v415 saiu de pasta vazia, fora da interface, e calculou o pilar (`quantum_pillar_reuse_v386.reused` = false).
- A decisão do operador de 22/11 pelo desenho B (pilar calculado, IALD nativa parada durante a rodada) foi dada para a v413. Para a v415 é ato novo: pede a palavra dele.

## O que falta para poder lançar

1. A ordem corretiva da edição entregue e revista; a rodada usa o produto final, sem recompilar durante a rodada.
2. [DECLARADO pelo Codex, entrega 011] O Python que vai no pacote não traz `matplotlib`, `mpmath` nem `torch`: nesta máquina a rodada usa o Python doador, a configurar.
3. [DECLARADO pelo Codex, entrega 011] O insumo pinado `um_absoluto_forma_canonica.md`, na versão de antes da rodada, precisa voltar à origem dos insumos.
4. A IALD nativa parada durante a rodada e religada ao fim: o seletor exige 16 GiB livres de placa, e com a nativa no ar há cerca de 4 [DECLARADO pelo Codex, entrega 011: 4051 e 4207 MiB].

## PASSA só se todos valerem

1. A rodada sai pela ponte, em modo `complete`, com a inscrição do Um, e termina com saída 0. `SEAL_WITHHELD` (saída 5) é NÃO COMPLETOU.
2. `sha256(um.py)` = `7e2eee223c6d07258884a9e5acbb7014b6249b713aae31525a7301eb031225de`.
3. `result_hash` = `176a799423beef19cc1c310429aee4d70c9a7eaa05dfc85fc284693f68594ea2`.
4. `qg_closure_verdict` = `TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION` e `qg_closure_verdict_four_degrees` = `TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE`.
5. Teoremas limpos sobre esperados = 19856/19856.
6. O veredito do pilar calculado = `TGL_QUANTUM_PILLAR_V1__FIVE_JUMP_GKLS__ATTRACTOR_UNIQUE_ALL_672_ON_THE_GRID__T1_INSTRUMENT_RECOVERS_INJECTED_LAW_BLIND__CONTROLS_FAILED_AS_REQUIRED__IDENTITIES_HOLD__STRESS_21100_INSTANCES_21100_UNIQUE_ALL_IDENTITIES_CHECKED_IN_21100__NAME_IN_CORE_12_OF_12_ON_THE_GRID__FOLDS_WINDOW_6_OF_12_ON_THE_GRID__D128_UNIQUE__CPU_REFERENCE_AGREES__COMPUTED_NOT_MEASURED__GATE_UNTOUCHED`.
7. Os insumos externos conferidos pelo motor antes do cálculo, todos no estado igual.
8. O Nós, a cache canônica e o Python doador idênticos antes e depois (manifesto por script).

Não são critério: os sha256 do core, do selo, dos PDFs e do manifesto, que levam o carimbo de tempo.

## O que decide, o que não decide, o que o negativo significa

- **Decide:** se esta máquina, pela interface e fora do Nós, refaz a v415 com a mesma identidade.
- **Não decide:** nada sobre a natureza, o gate ou a creditação; nem que máquina menor consiga; nem que o instalador funcione em outro computador.
- **DIVERGE** (terminou, e algum de 2 a 7 falha): falsifica a reprodutibilidade do selo neste ambiente. Não é falsificação da TGL. Reporta-se o campo que divergiu, sem repetir até dar certo.
- **NÃO COMPLETOU** (1 falha por recurso, dependência, tempo ou selo retido): parede medida da interface.
- **INVÁLIDA** (8 falha): para tudo e restaura.

## Custo e limpeza

- Tempo de máquina: a rodada selada levou cerca de 5 horas; pela interface, a frio, espera-se o mesmo ou mais. A placa fica ocupada e a IALD nativa fica fora do ar nesse intervalo.
- Piso de cada recurso = pico medido, menos a linha de base onde couber, arredondado para cima ao GiB. Sem margem embutida. É medida de uma máquina só.
- As cópias de cache e de doador saem depois dos recibos, pelo caminho exato que a rodada criou.

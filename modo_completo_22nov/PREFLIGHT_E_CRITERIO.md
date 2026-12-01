# Modo completo da Interface do Um: preflight e critério, fixados antes da rodada

Gerência c1, 22/11/2026 07:00. Nenhuma rodada foi lançada. Os valores abaixo foram lidos do selo e do pilar em disco, por script.

## Por que não rodou hoje

- [REAL] O seletor real recusa esta máquina (`python`, `gpu`): a ponte esconde a pasta de usuário do Python, o seletor exige h5py (que o motor não importa) e a placa tinha 4,7 GiB livres contra o piso de 16.
- [REAL] O pilar selado foi calculado em 131 min, com 30927 de 32607 MiB livres no começo. A v413 o reaproveitou da cache. O pico de placa do cálculo não foi registrado.
- [REAL, lido do código] No reuso, a placa só faz um autoteste de matrizes pequenas. Uma rodada com reuso não mede o piso de GPU de quem não tem a cache.

## Os dois desenhos (decisão do operador)

- **A, dividindo a placa:** cache copiada com o pilar. Decide identidade e reprodução. Não decide o piso de GPU. Exige exceção ao piso de 16 GiB, porque o seletor recusaria.
- **B, com o pilar calculado:** cache copiada sem o pilar e servidor nativo parado durante a rodada, religado ao fim. Decide identidade, reprodução e piso de GPU. O piso do seletor não muda para rodar.

## PASSA só se todos valerem

1. A rodada sai pela ponte, em modo `complete`, com a inscrição do Um, e termina com rc 0.
2. `sha256(um.py)` = `c2e67bf2657a063e1050980b08f5ea87f9cdb21eada5591ea448f7487f70dc73`.
3. `result_hash` = `fa4bc45c5dcf04df8aa7469f2c6b0d590027cbb99086763ccc8ccb2d1f61831b`.
4. `qg_closure_verdict` = `TGL_QG_MODEL_FORMALLY_CLOSED__NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE`.
5. `n_theorems_clean`/`n_theorems_expected` = 18498/18498.
6. No desenho B, o veredito do pilar = `TGL_QUANTUM_PILLAR_V1__FIVE_JUMP_GKLS__ATTRACTOR_UNIQUE_ALL_672_ON_THE_GRID__T1_INSTRUMENT_RECOVERS_INJECTED_LAW_BLIND__CONTROLS_FAILED_AS_REQUIRED__IDENTITIES_HOLD__STRESS_21100_INSTANCES_21100_UNIQUE_ALL_IDENTITIES_CHECKED_IN_21100__NAME_IN_CORE_12_OF_12_ON_THE_GRID__FOLDS_WINDOW_6_OF_12_ON_THE_GRID__D128_UNIQUE__CPU_REFERENCE_AGREES__COMPUTED_NOT_MEASURED__GATE_UNTOUCHED`.
7. Nós, cache canônica e doador de origem idênticos antes e depois (manifesto por script).

Não são critério: os sha256 de core, selo, PDFs e manifesto, que levam o carimbo de tempo.

## O que decide, o que não decide, o que o negativo significa

- **Decide:** se esta máquina, pela interface e fora do Nós, refaz a v413 com a mesma identidade.
- **Não decide:** nada sobre a natureza, o gate ou a creditação; nem que máquina menor consiga.
- **DIVERGE** (terminou, e 2 a 6 falham): falsifica a reprodutibilidade do selo neste ambiente, que o código declara e que nunca foi medida com duas rodadas do mesmo programa. Não é falsificação da TGL. Reporta-se o campo que divergiu, sem repetir até dar certo.
- **NÃO COMPLETOU** (1 falha por recurso, rede, dependência ou tempo): parede medida da interface.
- **INVÁLIDA** (7 falha): para tudo e restaura.

## Pisos e limpeza

- Piso de cada recurso = pico medido, menos a linha de base onde couber, arredondado para cima ao GiB. Sem margem embutida: margem é decisão do operador. É medida de uma máquina só.
- As cópias de cache e de doador saem depois dos recibos, pelo caminho exato que a rodada criou.

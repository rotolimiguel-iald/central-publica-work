# Revisão da gerência c1: a R3.7 do sincronizador da Bancada e o ensaio pós-selo da v415 (26/11/2026, 12h44)

Quem construiu foi um ajudante da gerência; quem revisa e responde é a gerência c1. A troca na Bancada (parar, aplicar o B22, religar) NÃO foi feita: espera a palavra do operador na pergunta 3 de `RESPONDER_AQUI_um_py_v415.md`.

## O que foi lido e rodado pela gerência

1. **O diff inteiro** R3.6 → R3.7 (`bancada_vinculo_12out\R3_7\DIFF_R3_6_R3_7.patch`, sha16 `ee6de0a904da9be0`): 11 substituições ancoradas, +193 e −7 linhas. Só `verificar_kernel_recibo` muda; entram `_modulos_importados` e `conferir_residuo_fora_do_manifesto`. Rederivado: `CONFERE: R3.7 == derivacao da R3.6 pinada (11 substituicoes, +193 -7 linhas), sha16 a6f3daed816be38e`.
2. **A semântica**, conferida no código: contrato novo `KERNEL_RECIBO_R3_7` (o R3_4 inteiro e mais `residuo_fora_do_manifesto`); a chave só existe nele e nele é obrigatória; nos contratos R3_2, R3_4 e R3_6 qualquer arquivo removido segue recusado; no R3_7 os removidos têm de ser exatamente os declarados, e o próprio esboço confere cada um (fora de TGL/ e TGLExt/, nem raiz nem Audit; o sha do ANTES; nenhum `.lean` do manifesto novo o importa; a regra do arquivo único no selo lido; o disco do Nós; a declaração amarrada ao manifesto do kernel e ao `um.py` do Nós).
3. **A conferência do recibo pré-selo não mudou** (por identidade e por pino, não pelo hash do script): o recibo de 24/11, feito pela R3.6, segue valendo.
4. **As três baterias, rodadas pela gerência** em cópias: pinos e p00 15/15; executor 28/28; hermético 145/145 (`RESULTADO_ENSAIO_HERMETICO_BN_v415_20261126_123933.json`, sha16 `fbf28e339968fae7`). No hermético estão o caso positivo, os casos que têm de ser recusados (cada um recusado pela guarda certa) e as mutações (cada guarda desligada faz o caso dela deixar de ser recusado).
5. **Os insumos**: `KERNEL_RECIBO_v415.json` (sha16 `a40599cb50fb298a`, contrato R3_7, 88 pedras), `CRITERIOS_v415.json` (sha16 `26d35abdafe3f1f4`), `PINOS_BN_v415.json` (sha16 `b04f509248205631`, sem pendente; cada pino refeito contra o arquivo), `PRECONDICOES_BN_v415.json` (20 de 21, 0 falha, 1 pendente: a autorização do operador).
6. **O ensaio real** (passo 10, `bn_v415.sh`, só lê a produção): `REPINADA_B22__ENSAIO__NADA_GRAVADO_NA_BANCADA`, bateria `BATERIA_PASSA` (13 PASSA; T12_T13_T14_ATRATOR não se executa no pós-selo e vale pelo recibo pré-selo). O T17 passa no contrato R3_7 e diz o resíduo: nenhum dos 2023 `.lean` do manifesto o importa; no disco do Nós o arquivo está presente com o sha do ANTES. Recibo: `bancada_B3_ensaio_20261126_124037\RECIBO_SINCRONIZACAO_v415_20261126_124037.json` (sha16 `365d17f5bbad4efd`); manifesto candidato `B22-v415-20261126-R1`.
7. **A produção depois do ensaio**: `canonical_contracts.json` segue `B21-v413-GPU3`, sha16 `22f36d982c38f009`; a saúde diz `NO_AR_CONTRATO_VELHO`.

## Limites, ditos

- A busca de quem importa o resíduo lê a árvore só-fontes do recibo sem refazer o hash dos arquivos que não são pedra (o limite R36-02, já conhecido). O mesmo fato está medido na declaração, sobre as fontes embutidas no `um.py` selado, e a declaração é amarrada ao `um.py` do Nós.
- Os 596 controles da R3.5 não foram rodados contra a R3.7 (não tinham sido contra a R3.6). O que cobre o caminho antigo é o confinamento por AST (só uma função mudou) e os controles novos.
- O manifesto candidato leva a data do dia. Se a troca for feita noutro dia, a saúde e o passo 10 se refazem nesse dia.

## Errata ao lado e o nome

- O cabeçalho da R3.7 e a minha ordem ao ajudante dizem «cinco linhas de #print axioms». O arquivo tem cinco linhas: um `import` e quatro `#print axioms`. Não regenerei o esboço por isso; fica dito aqui.
- No Mapa de Rotas, o nome «R3.7» estava reservado aos achados R36-01 a R36-04. A R3.7 de hoje é só o contrato do resíduo; aqueles quatro seguem abertos e passam à revisão seguinte (R3.8).

## Arquivos

- `R3_7\sincronizar_bancada.py` sha256 `a6f3daed816be38e06290c767e07617fbc1905be921ddb30773fa43d03a67a20`; `R3_7\gerar_R3_7.py` sha16 `23c8d973273c78c2`; `R3_7\DIFERENCAS_R3_6_R3_7.json` sha16 `5a001e8993ce62fb`; base `R3_6\sincronizar_bancada.py` sha256 `bf5ad5c99d05fa574a8ba51ec41926a0f3e1af6b79910ff836924d839bea0433`.
- Declaração do resíduo: `RESIDUO_FORA_DO_MANIFESTO_v415.json` sha256 `512e70f3b9c141840d73ff27fe1f7a0b166f57bc36a7b684413762a77877277a`.

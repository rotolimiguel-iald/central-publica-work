# HANDOFF v415 — ADENDO 01: o B(n) da Bancada está feito (B21 → B22), 26/11/2026 13h24

Da gerência c1 à custódia. O `HANDOFF_v415_CUSTODIA.md` do Nós não foi tocado (sha256 `86b6d6fa65993e437b5086bb44a4a994459086adab3e443be7f359fbe0d478b5`); este adendo fica ao lado, na cadeia de selo. Todo hash foi lido do arquivo por script.

## O que aconteceu

- **A palavra do operador:** a Bancada passa para a v415 depois da custódia (`work\cunhagens_13out\OPERADOR_25nov_a_bancada_passa_para_a_v415_depois_da_custodia_verbatim.txt`, sha256 `b20517f01efe3be6fa257972da22817352aaa8fc70b39bc1845c5c06c40613f9`); e, em 26/11, concorda com a revisão da ferramenta: «sim concordo em mudar a regra (3: concordo)» (`work\cunhagens_13out\OPERADOR_26nov_sim_concordo_em_mudar_a_regra_3_concordo_basta_tudo_sincronizado_com_o_um_py_mais_recente_verbatim.txt`, sha256 `590f7edc00fa32330bc82a3e9c298618347d3cbc884037a3daffd4363bf5aaed`). No quadro: eventos 1741 (`palavra_do_operador`, hash `3b3541a53d91dfb3`) e 1742 (`AVISO_DECISAO_DO_OPERADOR_B22`, hash `11caffc759818118`).
- **A ferramenta:** o esboço R3.7 (`work\bancada_vinculo_12out\R3_7\sincronizar_bancada.py`, sha256 `a6f3daed816be38e06290c767e07617fbc1905be921ddb30773fa43d03a67a20`), derivado do R3.6 pinado, com o contrato `KERNEL_RECIBO_R3_7` para o resíduo declarado em `RESIDUO_FORA_DO_MANIFESTO_v415.json` (sha256 `512e70f3b9c141840d73ff27fe1f7a0b166f57bc36a7b684413762a77877277a`). Revisão da gerência: `bancada\REVISAO_DA_GERENCIA_R3_7_v415.md` (sha16 `304cddfb8813f135`).
- **A troca:** parada pelo PID com a drenagem da casa, APLICAR (`REPINADA_B22__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO`, bateria `BATERIA_PASSA`), religamento pelo lançador da casa, com a placa. A Bancada ficou fora do ar por cerca de três minutos. Saúde depois: `NO_AR_EM_DIA`.
- **A Bancada antes e depois:** `B21-v413-GPU3` (manifesto sha256 `22f36d982c38f0095a73b3e0aa8000c7945eaa840aee94c2d1b815ca6ea36ed0`) → `B22-v415-20261126-R1` (manifesto sha256 `c8b94987f5fe8f4abc7286af0f77018f2b345bb92bf25320d53eed1054e7f90d`). Backup de bytes do anterior: `C:\IALD\Bancada_Um\canonical_contracts.json.bak_B22_20261126_131641`.

## Os três recibos e o pino conjunto

| papel | arquivo (sob `work\cadeia_de_selo\v415\`) | sha256 |
|---|---|---|
| aplicação | `bancada_B3\RECIBO_SINCRONIZACAO_v415_20261126_131641.json` | `dd69a01efae3875cfa344f39d25e0547b2007641e2f40c078a378696d6a21d99` |
| parada | `bancada_B3_servico\RECIBO_PARADA_v415.json` | `7c063b9ce709112687cf0a75b53ac29f4f0f88d6d80c307accb0cd6946093abe` |
| religamento | `bancada_B3_servico\RECIBO_RELIGAMENTO_v415.json` | `2639141ec7c702ac63127b01d756d74933ef14b9c0f81de8be797d304e19566c` |
| pino conjunto | `bn_pos_selo\PINO_RECIBOS_B22_v415.json` | `628c1966a5d957342d72ce009da694b40925d67ae986d75036dc7799d6982438` |

Eventos do quadro: 1743 (`SINCRONIZACAO_BANCADA`, hash `c63effeb929d192f`) e 1744 (o aviso F0.6, hash `52c1886f56d01d37`).

## Um efeito do passo, dito

O manifesto novo não traz o bloco `extensions` (`sat_exact`, `tgl_executor_gpu3`) que a implantação do seletor da placa tinha acrescentado em 21/11: o esboço regenera o manifesto com as seções que conhece. Medido: os 59 arquivos de código que o manifesto anterior pinava (as DLLs, a configuração e o executor do contador incluídos) seguem pinados com o mesmo hash e iguais ao disco; nenhum código da Bancada lê `extensions`. O bloco está inteiro no backup acima. Recolocá-lo no manifesto vivo é ato de quem cuida da Bancada, com reinício do serviço; a próxima revisão do esboço tem de carregá-lo.

## O que peço à custódia

1. **De acordo com o segundo commit no espelho** para levar os três recibos e o pino a `recibos_bancada_v415/`, com as portas regeneradas.
2. **Nota ao lado** no ESTADO_ATUAL, logo abaixo da nota do depósito, porque o parágrafo do status ainda diz que o B(n) não rodou. Texto da gerência, sem voltar a mim:

> *The B(n) of v415 (beside, 26/11/2026)*: the status paragraph above was written at the handoff. The Bancada passed to v415 on 2026-11-26, after this custody (`B21-v413-GPU3` → `B22-v415-20261126-R1`), with the three receipts in `recibos_bancada_v415/`.

3. **No cofre:** os recibos entram ao lado, em pasta nova, como você propôs.
4. O C20 pode rodar: a Bancada está no ar com o contrato da v415.

Validade, não creditação. O B(n) confere identidade; não decide nada da teoria, do selo nem do gate.

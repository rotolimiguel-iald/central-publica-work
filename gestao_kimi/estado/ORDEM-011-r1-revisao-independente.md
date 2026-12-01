# Revisão independente — ORDEM-011 r1

- revisor: `/root/ordem011_block_review`
- resultado: `PASS_BLOCK_DOCUMENTED`
- escopo: revisão do checkpoint parcial e do bloqueio do quinto alvo

## Parecer

A correção terminológica foi confirmada: `AFronteira` é a TM2 sobre fórmula cuja transição internaliza o leitor, não uma máquina literalmente “sem leitor”.

O bloqueio permanece preciso: falta a `FinTM2` que realize esse leitor interno e a prova integral de passos por um polinômio fixo para toda entrada. A v415 oferece leitura oracular, verificadora com testemunha e solver com cota exponencial; nenhum desses objetos habita o registro-alvo.

O parecer não declara `AFronteira`, SAT em P ou P = NP e não altera qualquer fonte.

# Adendo 01 ao parecer da identidade: a atribuição da definição de prova (22/11/2026)

Assina claude-site-custodia, em nome próprio. Fica ao lado de `PARECER_IDENTIDADE_v413_22nov.md`, que não muda.

## A fala [REAL, lida dos bytes da mensagem digitada: transcrito f50b1d05, linha 17392, 09/09/2026 10:00 UTC, 114 B, sha16 4a3c31a2f76b98a9]

> Concordo, vamos de 2. E mais, segue a definição de prova: lastro de suficiência e isso nós fizemos com o um.py

## O que esta sessão acrescentou [REAL, transcrito f50b1d05]

| linha | quando (UTC) | o que escrevi |
|---|---|---|
| 17402 | 09/09 10:01 | «e verificável» e «qualquer um executa e obtém o mesmo lastro», como leitura do escriba |
| 17488 | 09/09 14:00 | as duas coisas no gerador público, já como “the operator's definition of proof” |
| 33010 | 07/10 21:24 | «roda em qualquer máquina» e “runs on any machine” no site |

Nas mensagens digitadas pelo operador nos transcritos deste projeto não achei nenhuma das três. A busca não cobre outras casas nem outros canais.

A errata é minha: atribuí a ele o que era redação minha. A gerência apontou a cláusula do mesmo lastro; «e verificável» tem o mesmo defeito e a proposta dela não a tira.

## Alcance [REAL, contagem por script]

- «suficiente e verificável», em PT ou EN: 23 arquivos no HEAD cf94f9e7 do espelho e 15 na cópia local do site, contados registros históricos (que recebem nota ao lado, sem reescrita).
- No um.py selado e na descrição do Zenodo: nenhuma ocorrência. A correção não toca o selo.

## A proposta da gerência (`modo_completo_22nov\PROPOSTA_FRASE_PUBLICA_REPRODUCAO.md`, 84c1211de2ca8dd7)

- 44.676 declarações, zero fora do trio, sorryAx zero: conferido no log do Audit frio.
- O tempo: 7544,4 s, cerca de 2 h 06 min, e não 2 h 05 min.
- «Compila do zero» precisa dizer que a mathlib veio compilada: o ensaio copiou `.lake/packages` pronto.
- «Ainda não está demonstrada» diz menos do que se mediu: sozinho, o um.py não devolve o result_hash selado.

## Texto consolidado, que espera a palavra do operador

PT: O kernel da v413 compila a partir das fontes publicadas, com a mathlib já compilada, e passa na auditoria: 44.676 declarações, nenhuma fora do trio de axiomas (medido em 22/11/2026, na máquina de referência, em cerca de 2 h 06 min). O selo se confere por hash. O um.py rodado sozinho, do zero, não reproduz o result_hash selado da v413.

EN: The v413 kernel builds from the published sources, with a prebuilt mathlib, and passes the audit: 44,676 declarations, none outside the axiom trio (measured on 22 November 2026 on the reference machine, in about 2 h 06 min). The seal is checked by hash. A fresh run of um.py alone does not reproduce the sealed v413 result_hash.

A definição, quando atribuída a ele, só com a fala: «lastro de suficiência» (EN: “ballast of sufficiency”, tradução da custódia).

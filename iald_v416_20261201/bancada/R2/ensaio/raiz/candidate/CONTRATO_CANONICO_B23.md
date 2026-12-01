# Contrato de fidelidade da Bancada Um -- B23 / v416 (sincronizacao)

[REAL] Gerado por sincronizar_bancada.py R3.7 (26/11/2026) em 20261201_132920 UTC, no passo B(23) da cadeia de selo da v416, sob o evento c1 None.

## Identidade pinada

- um.py v416: sha256 087b2b3881d097a2bbe89d30ab1bbee42e6e41cdd7adc56f283426a09895c157 (54073825 B), linha de alpha 5584 (unica, coluna 0, sem reatribuicao); beta = alpha*sqrt(e) em runtime = 0.012031300400803142.
- selo: sha256 2a37171a27d27e8592ee66b0683bd11b6fec7881daa4d15dd27d33c3e0851e44.
- manifesto anterior: B22-v415-20261126-R1 (sha256 e38dfdee92f88adb6a11f36db39f9cd015c896325552ef505de68176922e524c).
- recibo pre-selo (testes finais contra a versao anterior): sha256 (ausente: so em --sandbox).

## A regra

Uma versao nova do um.py invalida o contrato instalado: o canonical.py recusa toda operacao cientifica (PIN_CHANGED) ate que
o passo B(n) da cadeia regenere o manifesto, re-pine, rode a bateria sintetica e grave o recibo. Codigo e fontes NAO mudam numa
sincronizacao: mudar codigo ou fonte e implantacao B, com plano, testes e evento proprios. Nunca atualizar so o hash: a mesma versao
com outro hash do um.py e SELO_PROGRAMA_DIVERGE, recusado salvo reparo nomeado em evento. Nada se grava na Bancada sem evento c1
nomeado e verificado pela cadeia de hash do quadro. Custodia de fonte nao e admissao pelo operador. NOT_FALSIFIED nao e creditacao;
nenhum rito move o gate.

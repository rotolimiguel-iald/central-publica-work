# Contrato de fidelidade da Bancada Um -- B23 / v419 (sincronizacao)

[REAL] Gerado por sincronizar_bancada.py R3.7 (26/11/2026) em 20261223_190622 UTC, no passo B(23) da cadeia de selo da v419, sob o evento c1 None.

## Identidade pinada

- um.py v419: sha256 fd574ddcecdeee8386a802253235893d547bf39432a84b4d8ee9b3b25e503ab4 (74255245 B), linha de alpha 5584 (unica, coluna 0, sem reatribuicao); beta = alpha*sqrt(e) em runtime = 0.012031300400803142.
- selo: sha256 ee16f89a8c832b776d30670d09cafc826fc7ebdbb116b2e5a29d7003b391dece.
- manifesto anterior: B22-v415-20261126-R1 (sha256 35068f4f10ae88ef8bfb246e249bcd1f6515729fee5f4488288a0ab9b576e730).
- recibo pre-selo (testes finais contra a versao anterior): sha256 (ausente: so em --sandbox).

## A regra

Uma versao nova do um.py invalida o contrato instalado: o canonical.py recusa toda operacao cientifica (PIN_CHANGED) ate que
o passo B(n) da cadeia regenere o manifesto, re-pine, rode a bateria sintetica e grave o recibo. Codigo e fontes NAO mudam numa
sincronizacao: mudar codigo ou fonte e implantacao B, com plano, testes e evento proprios. Nunca atualizar so o hash: a mesma versao
com outro hash do um.py e SELO_PROGRAMA_DIVERGE, recusado salvo reparo nomeado em evento. Nada se grava na Bancada sem evento c1
nomeado e verificado pela cadeia de hash do quadro. Custodia de fonte nao e admissao pelo operador. NOT_FALSIFIED nao e creditacao;
nenhum rito move o gate.

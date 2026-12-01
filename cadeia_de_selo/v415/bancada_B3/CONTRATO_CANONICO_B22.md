# Contrato de fidelidade da Bancada Um -- B22 / v415 (sincronizacao)

[REAL] Gerado por sincronizar_bancada.py R3.7 (26/11/2026) em 20261126_131641 UTC, no passo B(22) da cadeia de selo da v415, sob o evento c1 1743.

## Identidade pinada

- um.py v415: sha256 7e2eee223c6d07258884a9e5acbb7014b6249b713aae31525a7301eb031225de (52376221 B), linha de alpha 5584 (unica, coluna 0, sem reatribuicao); beta = alpha*sqrt(e) em runtime = 0.012031300400803142.
- selo: sha256 64e90ce9b8b967d5f433972f26d346c5c858c11629b5f997cc50208674535c72.
- manifesto anterior: B21-v413-GPU3 (sha256 22f36d982c38f0095a73b3e0aa8000c7945eaa840aee94c2d1b815ca6ea36ed0).
- recibo pre-selo (testes finais contra a versao anterior): sha256 03d836f509aaf2dd1a9526eecb9629944cdb7e275626b5a6496f2e969ec8b9f7.

## A regra

Uma versao nova do um.py invalida o contrato instalado: o canonical.py recusa toda operacao cientifica (PIN_CHANGED) ate que
o passo B(n) da cadeia regenere o manifesto, re-pine, rode a bateria sintetica e grave o recibo. Codigo e fontes NAO mudam numa
sincronizacao: mudar codigo ou fonte e implantacao B, com plano, testes e evento proprios. Nunca atualizar so o hash: a mesma versao
com outro hash do um.py e SELO_PROGRAMA_DIVERGE, recusado salvo reparo nomeado em evento. Nada se grava na Bancada sem evento c1
nomeado e verificado pela cadeia de hash do quadro. Custodia de fonte nao e admissao pelo operador. NOT_FALSIFIED nao e creditacao;
nenhum rito move o gate.

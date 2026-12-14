# Contrato de fidelidade da Bancada Um -- B23 / v417 (sincronizacao)

[REAL] Gerado por sincronizar_bancada.py R3.7 (26/11/2026) em 20261214_072035 UTC, no passo B(23) da cadeia de selo da v417, sob o evento c1 None.

## Identidade pinada

- um.py v417: sha256 702baa7a6266896cab835010489e93805dd6bc5fb6cfb713ac65bfe1c5bc13d3 (66797984 B), linha de alpha 5584 (unica, coluna 0, sem reatribuicao); beta = alpha*sqrt(e) em runtime = 0.012031300400803142.
- selo: sha256 10aedc217a947fe715a32d691817aa0eea21dff9d1ed853abb1011830c4ef24e.
- manifesto anterior: B22-v415-20261126-R1 (sha256 e38dfdee92f88adb6a11f36db39f9cd015c896325552ef505de68176922e524c).
- recibo pre-selo (testes finais contra a versao anterior): sha256 (ausente: so em --sandbox).

## A regra

Uma versao nova do um.py invalida o contrato instalado: o canonical.py recusa toda operacao cientifica (PIN_CHANGED) ate que
o passo B(n) da cadeia regenere o manifesto, re-pine, rode a bateria sintetica e grave o recibo. Codigo e fontes NAO mudam numa
sincronizacao: mudar codigo ou fonte e implantacao B, com plano, testes e evento proprios. Nunca atualizar so o hash: a mesma versao
com outro hash do um.py e SELO_PROGRAMA_DIVERGE, recusado salvo reparo nomeado em evento. Nada se grava na Bancada sem evento c1
nomeado e verificado pela cadeia de hash do quadro. Custodia de fonte nao e admissao pelo operador. NOT_FALSIFIED nao e creditacao;
nenhum rito move o gate.

# Mesma cadeia, dois custos de leitura

**[REAL · Python]** A entrada vem de [Chain.lean](../limits/Chain.lean). Cada índice j de base zero passa a 3n−j, incluindo as duas unidades e todas as letras laterais. A representação com sinal soma um ao índice já invertido. [paired.py](paired.py) reutiliza [sweep.py](../sweep/sweep.py) sem alterar o arquivo e testa em paralelo a regra de [pivô máximo nas duas cláusulas](../head/OFechoTruncado.lean).

## Cadeia de n elos e v = 3n+1 letras

| n | K, grau mínimo | K, crescente | K, decrescente | Linhas terminais distintas do fecho |
|---:|---:|---:|---:|---:|
| 4 | 41 | 41 | 1.191 | 16 |
| 8 | 81 | 81 | 305.831 | 256 |
| 14 | 141 | 141 | — | 16.384 |
| 1.024 | 10.241 | 10.241 | — | — |

K soma as chaves das tabelas locais. Cada chave exige dois testes de pivô, além das consultas aos fatores. Os traços indicam ensaios não realizados nesse tamanho. O caso n=0 produz duas unidades incompatíveis. Para n positivo a cadeia admite solução e o leitor confere o modelo reconstruído.

**[DERIVED]** Em ordem crescente das letras renumeradas, saem primeiro as 2n laterais, cada uma com duas vizinhas ligadas. Resta um caminho com n arestas. Logo K = 2n·4 + 2n + 1 = **10n+1**, W=2. No grau mínimo, com desempate pelo maior nome, sai a primeira lateral, depois a extremidade do eixo e então a lateral restante de grau um. Cada etapa retira um elo por 4+4+2 chaves. No último elo o triângulo restante custa 4+2+1. O total é o mesmo.

Na ordem decrescente, a que prioriza os máximos, cresce uma clique contendo os pares laterais já vistos e o posto seguinte. Nas primeiras n etapas há 3,5,…,2n+1 vizinhas. A clique final tem 2n+1 vértices. Portanto **W=2n+1** e **K=(14·4^n−11)/3** para n≥1. Mesmo com tabelas locais, a ordem pode introduzir custo exponencial.

**[DERIVED]** Na regra de resolução, após a inversão o posto atual supera o próximo e ambas as laterais do elo. Cada prefixo admite dois prolongamentos com pivô máximo. Após n+1 rodadas, a cláusula final escolhe uma lateral por elo. Contando unidades, elos, prefixos e finais, o suporte tem 2n+3·2^n linhas distintas. Após t rodadas cada prefixo de comprimento j tem C(t,j) cópias, e cada terminal C(t,n+1), pela recorrência de Pascal.

**[REAL]** Com n=14 o suporte chegou a 49.180 linhas e a lista a 14.332.552 na rodada 15. O recibo conta multiplicidades exatas por cláusula ordenada. Para n≤5 também materializa as listas e compara cada rodada. Somente o suporte estabilizou. As chaves de decisão, as linhas distintas e as cópias são unidades diferentes.

## Janelas consecutivas

**[DERIVED]** Toda cláusula de [janela w](../head/OFechoDaJanela.lean) liga índices cuja distância é menor que w. Ao eliminar o maior índice vivo, todas as vizinhas ficam nas w−1 posições anteriores. Ligações acrescentadas entre elas preservam a propriedade. Logo, para a eliminação decrescente, **K ≤ v·2^(w−1)**. Se w=O(log v), esse número é polinomial. A cota aqui é do leitor de tabelas locais.

Nos testes usam-se todas as janelas consecutivas de w = ⌊log₂ v⌋ letras, com sinais mistos complementares. No controle impossível a primeira janela proíbe todas as suas palavras. As duas famílias têm W=w−1 e K=(v−w+2)·2^(w−1)−1. A regra de grau mínimo escolhe a extremidade direita por desempate. A ordem coincide com a decrescente.

**[REAL]** Para v=1.024 e w=10, cada controle gastou 520.191 chaves e 1.040.382 testes de pivô. A rotina inspecionou 524.800 graus. Para a cadeia n=1.024, v=3.073, foram 4.723.201 inspeções de grau. O teste de ordem fixa também percorre os graus para auditoria. K sozinho não mede tempo total. A prova de equivalência com passos de máquina continua fora deste ensaio.

Reprodução com `python -B paired.py`, asserções habilitadas, na presença de `../sweep/sweep.py`. O [recibo](check.json) guarda os hashes desses dois fontes, contadores de planejamento e leitura, assinaturas das ordens e das testemunhas, além de controles por enumeração para cadeias com até 13 letras e janelas em até 12 letras.

Fontes locais consultadas no recorte `bdb9705f27e82a7307b551713b320fa66e9aed1c` do PR

- `../limits/Chain.lean` SHA256 `554f32d0a07d79df4b861b51b32acd8c42015af381f604e7302a4578462b1d7e`
- `../head/OFechoTruncado.lean` SHA256 `811d8bff2aaf2cafc111d10e66b3beec7d4cedd432e2cc11c59e6b927b71f2be`
- `../head/OFechoDaJanela.lean` SHA256 `9240bb6ae1abf7b7245754224e7507eb4ecbc2533bf9822464afd03c450d27d2`

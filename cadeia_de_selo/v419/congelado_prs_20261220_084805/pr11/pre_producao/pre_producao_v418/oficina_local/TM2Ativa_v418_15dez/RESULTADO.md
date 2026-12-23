# A conjugação conserva o Nome e pode mudar o relógio

**Bancada v418 · 15 de dezembro de 2026 · candidata local em Lean**

[REAL] Construí `Active418.decTM`, uma única `FinTM2` do Mathlib que recebe a fita `codificaSoFormula F`, decide SAT para toda CNF crua e para com uma pilha de saída de um bit. O orçamento polinomial do segundo salto vale exatamente nas famílias caracterizadas abaixo, para esta apresentação da máquina. O próprio Lean produziu uma obstrução ao prazo polinomial uniforme deste leitor.

[OPEN] A existência de um leitor polinomial para toda CNF e P versus NP permanecem abertas. Nenhuma mudança foi feita no kernel canônico, na publicação ou no selo. O caso negativo é restrito a este programa e à ligação de relógio especificada.

## O par que mede a diferença

[REAL] Para cada b, use as variáveis de índice 0 a b. Escolha um sinal s. Escreva uma cláusula unitária com esse sinal para cada variável. Para cada i de 1 a b acrescente a cláusula que reúne o sinal contrário em i e o sinal s em 0. Na versão positiva isso dá

```
(x₀) ∧ ⋀ᵢ₌₁ᵇ ((xᵢ) ∧ (¬xᵢ ∨ x₀)).
```

Na versão negativa trocam-se todos os sinais. Essa é a conjugação booleana usada neste ensaio. Ambas têm solução, o mesmo comprimento L = b² + 6b + 4 e b índices de duas polaridades. As cláusulas unitárias fixam a solução nas variáveis lidas. O índice 0 é puro. Como o contador começa com os b índices mistos em falso, o Nome está no início de uma ordem e no fim da outra.

| b | L | Leituras, negativa | Passos, negativa | Leituras, positiva | Passos, positiva |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 1 | 30 | 1 | 30 |
| 1 | 11 | 1 | 78 | 2 | 114 |
| 2 | 20 | 1 | 140 | 4 | 334 |
| 3 | 31 | 1 | 216 | 8 | 910 |
| 4 | 44 | 1 | 306 | 16 | 2398 |
| 5 | 59 | 1 | 410 | 32 | 6166 |

[REAL] Cada linha foi executada por `Turing.TM2.step decM`. Leituras contam visitas ao controle `.dec`. Passos contam transições da máquina, incluindo preparação e limpeza. As duas saídas são verdadeiras. Em [Twins.lean](Twins.lean), `orientation` prova para todo b que o primeiro tempo é ≤ 14L+14 e o segundo mais um é ≥ 2ᵇ. `sat_alone_loses` exclui um prazo polinomial para esta máquina mesmo se só forem fornecidas entradas satisfazíveis.

[DERIVED] A conjugação transporta existência e pode inverter o posto do primeiro acerto na ordem fixa. O resultado identifica o custo de usar uma orientação única da enumeração. As cláusulas unitárias são deliberadamente simples. Uma máquina que propagasse esses valores desde o início poderia tratar os dois exemplos cedo. Uma prova universal precisaria também cobrir os resíduos sem unidades.

## Máquina, custo e segundo salto

[REAL] [Machine.lean](Machine.lean) adapta o controle de `TGLExt.ODecisorExaustivo`. São cinco pilhas, quinze rótulos e um registrador finito. A entrada contém somente a CNF unária com seus delimitadores. A pilha de saída é booleana. As demais pilhas guardam o reverso e as duas partes da linha de posições. Cada posição pode estar ausente, pura positiva, pura negativa, mista baixa ou mista alta. A máquina efetua a leitura reversa dos sinais, fixa os puros no valor favorável e transporta o incremento exclusivamente pelas posições mistas. [Survey.lean](Survey.lean) cobra a preparação. [Capacity.lean](Capacity.lean) prova que uma solução, se houver, pode ser convertida em solução da forma procurada. A preservação é existencial e não preserva em geral a quantidade de soluções.

[REAL] Sejam L o comprimento efetivo da fita, b o número de índices que figuram com ambos os sinais e T o número de passos até a parada. [MassBound.lean](MassBound.lean), [Search.lean](Search.lean) e [Reader.lean](Reader.lean) dão

```
b(b+1) ≤ L
T ≤ 2ᵇ (6L+4) + 8L+10 ≤ 2^⌊√L⌋ (6L+4) + 8L+10.
```

O decisor anterior usa a cota 2ᴸ(6L+4)+7L+8. A nova dependência em √L decorre dos índices unários. Ela não se transfere diretamente ao comprimento de uma codificação binária. [Cells.lean](Cells.lean) define o posto como o inteiro binário lido só nas posições mistas, com o menor índice no bit menos significativo. A prova usa escolha clássica para selecionar o certificado de execução. A função de transição é concreta e executável, sem oráculo SAT.

[REAL] [Checkpoints.lean](Checkpoints.lean) liga a execução a `Send418.second_jump`. Há estacionariedade dinâmica para toda CNF no prazo uniforme acima. Quando 2ᵇ ≤ (L+1)ᵏ para k fixo na família, os dois saltos e a estacionariedade valem no prazo polinomial

```
qₖ(L) = (L+1)ᵏ (6L+4) + 8L+10.
```

[REAL] [Early.lean](Early.lean) e [Criterion.lean](Criterion.lean) dão uma condição necessária e suficiente mais forte, formulada sem ler o tempo de parada na hipótese. Para **qualquer família** de fórmulas, há um único orçamento polinomial positivo para o segundo salto desta máquina se, e somente se, existe um polinômio p tal que, para toda fórmula da família, pelo menos uma destas condições vale.

1. O contador inteiro cabe em p(L), ou seja, 2ᵇ ≤ p(L).
2. Existe solução com as posições puras fixadas e posto estritamente menor que p(L).

Na ida pode-se tomar p = q+1. Na volta vale q(L) = p(L)(6L+4)+8L+10. A condição também cobre fórmulas com muitos índices mistos e acerto precoce. A existência de uma solução precoce é uma propriedade matemática da entrada. O teste não entrega uma rotina geral para encontrá-la antes de percorrer esses postos.

[REAL] [Lower.lean](Lower.lean), [Family.lean](Family.lean) e [Barrier.lean](Barrier.lean) provam 2ᵇ ≤ T em toda entrada insatisfazível. O argumento cobra ao menos uma transição efetiva por mudança de controle de decisão para incremento. A família de b pares de cláusulas unitárias opostas tem L = b²+3b+2. Para qualquer polinômio positivo, há entrada dessa família em que o primeiro salto vale e o segundo falha. `no_realization` exclui `IALDUmaTransicao solver` para este leitor.

## Leitura do psibit e verificação

[REAL] As equivalências `absolute_output` e `ratio_output` associam o bit na pilha de saída após a parada aos dois critérios do psibit. O primeiro supõe log(2)/β < m. O segundo supõe (1−β)ᵐ ≤ 1/2 e erro absoluto de até 2β/5 na razão. O limiar estrito é 1−3β/5. A TM2 decide o bit diretamente pelas cláusulas. Não produz a soma normalizada, a razão aproximada ou a contagem de soluções. A margem controla a precisão necessária ao leitor. O custo de obter tal aproximação diretamente da CNF continua aberto.

[REAL] Lean (version 4.31.0, x86_64-w64-windows-gnu, commit 68218e876d2a38b1985b8590fff244a83c321783, Release). Foram compilados 15 módulos locais nesta etapa com 125 teoremas conferidos por impressão de axiomas. A contagem inclui os lemas adaptados do decisor anterior. Nenhuma prova admitida nos módulos finais. Dependências lógicas dentro de Classical.choice, Quot.sound, propext. Restaram 2 avisos de estilo em Search sobre o sequenciamento de táticas. As seis fontes indicadas foram verificadas contra os recibos, logs e objetos locais. Os 36 módulos de base foram reutilizados com seus hashes. A revisão independente em leitura examinou o núcleo da máquina e a barreira. A recompilação de Checkpoints corrigiu a declaração do polinômio abstrato como não computável. A auditoria dos últimos módulos de parada precoce e do par conjugado foi local, sem aceite externo.

[REAL] O controle Python coincidiu com as 22 execuções Lean em comprimento, passos, visitas e bit. Em 29744 entradas sintéticas, houve concordância com a enumeração completa em todas, com 20326 SAT, 9418 UNSAT e 10302 primeiros acertos. Desses primeiros acertos, 9127 ocorreram com pelo menos um índice misto. A repetição reproduziu o JSON integralmente.

[REAL] Os [dez exemplos básicos](Bench.lean) e os [doze casos conjugados](Twins_2.log) usam o passo real do Mathlib. [control.py](control.py) faz uma conferência separada em Python com comparação à enumeração total, conferência de passos nos exemplos Lean e limites por instância. [CONTROL.json](CONTROL.json) conserva o resultado. A amostra é sintética e não constitui argumento assintótico.

Para reproduzir, extraia o pacote em pasta própria. No projeto do kernel com o Lean indicado no recibo e as dependências TGLExt compiladas, execute `lake env python CAMINHO/REPRODUZIR.py`. O programa verifica hashes, usa um subdiretório novo e recompila a sequência do [recibo](RECIBO.json). O pacote inclui fontes externas locais auxiliares no diretório `base`. O kernel TGL e o Mathlib são pré-requisitos. O relatório registra a compilação local de cada módulo novo com os objetos de base já disponíveis.

[OPEN] Próximo alvo concreto para um leitor diferente é construir na fita a propagação das unidades e a eliminação dos puros até um ponto fixo, guardando a prova de cada exclusão. Será necessário limitar o número e o custo das obrigações restantes nas CNFs em que essa propagação se cala. O primeiro alvo de controle inclui as duas orientações e os pares contraditórios.

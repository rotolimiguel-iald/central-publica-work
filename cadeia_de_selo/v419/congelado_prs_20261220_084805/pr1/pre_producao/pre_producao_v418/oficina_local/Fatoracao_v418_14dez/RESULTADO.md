# v418 · Quanto custa reduzir uma CNF a pares?

**[DERIVED]** A compressão exata por pares tem um critério necessário e suficiente para qualquer aridade finita. O leitor de CNF tem correção universal e uma cota polinomial por folha. Para certas famílias, a redução elimina a ramificação. Para o leitor bruto, há uma família cujo custo excede qualquer polinômio mesmo escolhendo a melhor ordem fixa.

**[OPEN]** Falta um decisor uniforme que construa a representação necessária e decida toda CNF em tempo polinomial. P versus NP continua aberto nesta bancada. Os arquivos são candidatos locais para a v418. Não houve alteração do programa, kernel canônico, selo, PR ou gate.

## 1. A parte que cabe nos pares

Considere um conjunto R de palavras booleanas sobre uma lista finita de índices. Guarde o bit de existência de alguma palavra e, para cada par i,j, os valores que aparecem juntos em alguma palavra de R. Permita i=j para registrar restrições unitárias. O bit de existência cobre inclusive a aridade zero. A reconstrução aceita x quando todas essas consultas permitem x.

**[REAL · Lean local]** [Majority.lean](Majority.lean), `pair_exact_iff`, prova que a reconstrução coincide com R se, e somente se, a maioria coordenada de quaisquer três palavras de R também pertence a R.

- Se a reconstrução é exata, para quaisquer duas posições da maioria há um dos três votantes que coincide em ambas. Logo a maioria passa em cada par.
- No outro sentido, para fazer coincidir uma lista com pelo menos duas posições, tome uma palavra que acerta a lista sem a primeira, outra que acerta a lista sem a segunda e uma que acerta as duas primeiras. Em cada posição ao menos duas acertam. A maioria pertence a R por hipótese. A indução `lift_agreement` completa a construção.
- Para uma cláusula positiva de três letras, 100, 010 e 001 satisfazem a cláusula e a maioria 000 a viola. O Lean prova essa falha em `positive_or_not_closed`. Mesmo todos os pares juntos podem admitir uma palavra proibida.

Cada combinação ausente em um par é uma cláusula binária. Por exemplo, proibir 01 em (x,y) dá x ∨ ¬y. Em aridade n a tabela pode ter no máximo 4n² entradas de pares ordenados. Essa é uma cota para **guardar** a tabela.

### Quanto custa descobrir uma entrada

**[REAL · Lean local]** [OneEntry.lean](OneEntry.lean), `one_entry_reduction`. Dada F arbitrária, desloque seus índices em duas posições e acrescente ¬a e ¬b a cada cláusula. Chame a fórmula obtida de G. Então

- G é satisfazível para toda F.
- N(G) = N(F) + 2ℓ + 3m ≤ 4N(F), onde ℓ conta ocorrências de literais e m conta cláusulas.
- O par a=b=1 admite uma extensão que satisfaz G se, e somente se, F é satisfazível.

| a | b | Admite extensão |
|---|---|---|
| 0 | 0 | Sempre |
| 0 | 1 | Sempre |
| 1 | 0 | Sempre |
| 1 | 1 | Exatamente quando F é SAT |

**[DERIVED]** Mesmo sabendo que G tem solução, um procedimento que encontre essa entrada para toda G já dá um procedimento de decisão de SAT. O tamanho cresce linearmente na codificação usada e a transformação se faz copiando e acrescentando símbolos. Não há aqui limite inferior de tempo para qualquer algoritmo. Também não se supõe que o conjunto de soluções de G seja fechado por maioria. A tabela projetada é binária por construção.

### Construção local efetivamente executada

**[REAL · Python]** [triples.py](triples.py) normaliza os literais e reúne cláusulas com o mesmo conjunto de três variáveis. Cada grupo tem oito palavras. As cláusulas marcam as proibidas e as projeções dos três pares definem uma candidata binária. A substituição só ocorre quando a tabela inteira coincide. Em caso de falha o grupo original continua presente. Essa igualdade local preserva todas as atribuições, mesmo com grupos sobrepostos. Um grupo vazio de soluções produz a cláusula vazia.

[verify_triples.json](verify_triples.json) e [verify_majority.json](verify_majority.json) conferem pelos dois critérios todas as 256 relações ternárias. **166 permitem a substituição e 90 exigem preservar informação adicional.** Essa contagem enumera relações, sem estimar frequência em entradas reais. Em 300 controles mistos a tabela global antes e depois coincidiu, com 169 SAT e 131 UNSAT. A construção G passou em 305 controles, com 96 SAT e 209 UNSAT na quarta entrada.

**[DERIVED]** Com g grupos, a rotina examina 8g palavras locais, com um número constante de operações por palavra depois de agrupar. Pode emitir até 12 cláusulas por grupo, antes de remover duplicatas. Normalizar, agrupar, percorrer os pares e escrever os resultados também custa trabalho. Comparações e varreduras diretas já dão cota polinomial para esta etapa. Quando toda a parte longa vira binária, a etapa seguinte tem cota polinomial. A prova formal da equivalência semântica e a prova da cota do leitor binário são distintas da verificação do código Python que as conecta.

## 2. Cota de decisão no leitor formal

**[REAL · Lean local]** As fórmulas usam o tipo e o verificador já empregados por `RelogioPago.lean`. N é o comprimento de `codificaSoFormula`, com índices unários de base zero. Assim N = 2 + m + Σ(i+1) sobre as ocorrências de índice i. Em Python os nomes começam em 1. Uma permutação pode mudar N.

Em [Eliminate.lean](Eliminate.lean), eliminamos a primeira variável. As cláusulas independentes são mantidas uma vez por ocorrência, antes da deduplicação. Nas tocadas, descartam-se as que contêm ambos os sinais dessa variável. Os dois lados restantes têm p e q cláusulas. Com u independentes, surgem R = u + pq linhas candidatas. O teorema `project_iff` prova a projeção existencial para cada sufixo do verificador.

O contador reserva m + R + R² unidades de linhas para leitura, geração e comparação, antes de descontar as duplicatas. Se B = m inicial + Σ max(0, Rᵢ − mᵢ), o teorema `paid_raw` prova W ≤ 1 + N(2B + B²). Se pq ≤ p+q em cada rodada, B fica no tamanho inicial. O termo B não tem cota polinomial geral aqui.

[Binary.lean](Binary.lean), `all_binary`, inclui cláusulas vazias, sinais, repetições e linhas unitárias. A projeção mantém comprimento ≤2. O catálogo de linhas ordenadas tem 1 + 2N(2N+1) posições. Defina

- M = N + 1 + 2N(2N+1)
- A = M + M²
- P(N) = 1 + N(1 + 8M + M + A + A²)

A cota binária é 1 + N(M + A + A²). Em [Hybrid.lean](Hybrid.lean) o leitor usa essa rotina quando todas as linhas são curtas. Fora disso, projeta se pq ≤ p+q. Se a projeção for cara, restringe a primeira variável e cobra **os dois ramos**, mesmo se um bastaria. Adiciona 1+8m por decisão.

**[REAL · Lean local]** `charged_decision` prova, para toda CNF F,

> resposta(F) = decideSAT(F)  
> W(F) ≤ L(F) · P(N)  
> L(F) ≤ 2^d(F)

L conta folhas e d conta o máximo de bifurcações em um caminho. P tem grau 9. `logarithmic_budget` dá uma cota polinomial quando 2^d ≤ (N+1)^a para a fixo. Isso não demonstra a hipótese para todas as fórmulas.

O contador mede trabalho em linhas. Não mede transições TM2 nem segundos. Ler índices, comparar literais, reconstruir testemunhas, escolher a ordem e manter estruturas de memória precisam de contabilidade própria. Linhas originais têm comprimento ≤ N e linhas novas deduplicadas têm no máximo 2N literais distintos. O código Python também inclui estratégias que não são `readRaw`.

## 3. Quando trocar a primeira letra resolve e quando a ordem é insuficiente

**[REAL · Lean local]** [FirstLetter.lean](lower/FirstLetter.lean) prova que se todas as cláusulas têm no máximo três literais e a primeira letra toca toda tripla, uma divisão inicial deixa somente linhas binárias. O leitor que força essa divisão paga no máximo 2P(N). No leitor híbrido, a hipótese adicional de que o teste de custo falha garante que ele toma essa divisão em vez da projeção.

**[REAL · Lean local]** [Trap.lean](Trap.lean), `two_orders`. Para k ≥ 1, use seis triplas por seletor xᵢ. Elas excluem os seis padrões em que xᵢ, a, b não são todos iguais. Acrescente (a ∨ b) e (¬a ∨ ¬b), obrigando a ≠ b. A fórmula é UNSAT. Tem 6k+2 cláusulas e N = 15k²+31k+10 na ordem original. Com os seletores primeiro, `trap_cost` dá pelo menos 2^k folhas e unidades de custo. Trocando a primeira letra por a, `two_orders` dá no máximo duas folhas e custo ≤ 2P(N′) com a mesma resposta. N′ mede a fita renomeada.

**[REAL · Lean local]** [Dense.lean](Dense.lean), `every_order_paid`. Exija os seis padrões proibidos acima em cada trio distinto de n ≥ 3 variáveis. Na escrita `Dense`, o literal de sinal único vem primeiro, os outros dois podem permutar. A propriedade admite cláusulas extras. Toda permutação das primeiras n letras preserva a presença dos trios exigidos. Restando pelo menos quatro letras, a próxima aparece em três ou mais linhas de cada sinal, de modo que pq > p+q. Fixar seu valor conserva todos os trios formados pelas outras letras. Seguem pelo menos 2^(n−3) folhas e unidades de custo **para toda ordem fixa** de `readRaw`.

**[DERIVED]** A instância que contém só essas linhas tem 6·C(n,3) cláusulas e N ≤ 2 + (1+3n)·6·C(n,3). Tem exatamente duas soluções, as palavras constantes. O custo inferior acima excede qualquer polinômio em N para esse leitor. A condição sobre a disposição dos literais e a cobrança dos dois ramos importam. A prova não abrange todo algoritmo de SAT. Neste exemplo a compressão ternária preserva as igualdades e reduz o problema a pares.

| Família | Custo observado antes | Custo observado depois |
|---|---|---|
| Seletores, k=12, UNSAT | 4.096 folhas, inclusive pela escolha gulosa de custo local | 2 folhas ao começar por a |
| Seletores, k=1.024, UNSAT | Original não executado nesse tamanho | 2 folhas por troca, ou 8.192 palavras locais e 1 chamada final por pares |
| Densa, n=10, SAT | 256 folhas em cada uma das duas ordens ensaiadas | 960 palavras locais, 90 cláusulas binárias e 1 chamada final |
| Densa, n=64, SAT | 249.984 cláusulas de entrada, sem executar a árvore bruta | 333.312 palavras locais, 4.032 cláusulas binárias e 1 chamada final |

**[REAL]** As colunas usam contadores diferentes. Uma chamada final não inclui na sua unidade o trabalho de construir e reduzir as tabelas. Os casos estão em [verify.json](verify.json), [verify_cover.json](verify_cover.json) e [verify_triples.json](verify_triples.json).

## 4. Relações espalhadas por vários trios

[quotient.py](quotient.py) encontra igualdades e oposições em cláusulas binárias complementares. Reconstrói testemunhas usando os sinais. No ciclo ímpar de 11 blocos a rotina detectou a contradição em duas rodadas, passando de 2.048 chamadas a uma.

[local_project.py](local_project.py) admite vizinhanças de até sete letras nesta rodada. Esse limite foi escolhido para o ensaio. Variáveis privadas só podem ser esquecidas se nenhuma ocorrência sai do bloco. O algoritmo guarda uma extensão para cada palavra permitida da fronteira, testa a representação binária e, em caso de falha, usa as palavras proibidas. Recusa uma substituição que aumente a quantidade de cláusulas. A reconstrução segue a ordem inversa.

**[REAL · Lean local]** [Woven.lean](Woven.lean) verifica a relação de um bloco com seis trios, cada qual proibindo três zeros e três uns. Os trios são (b,d,f), (b,e,g), (a,d,e), (a,f,g), (c,d,g), (c,e,f). A projeção nas letras a,b,c equivale a a=b=c. A ligação do mesmo tipo sobre (b,c,a′) impõe a′=¬a. Os teoremas `woven_even` e `woven_odd` provam a paridade do ciclo no modelo de composição das relações. A tradução do gerador Python para esse modelo não foi mecanizada.

**[REAL · Python]** Em [verify_local.json](verify_local.json) há cinco extensões para 000 e cinco para 111, nenhuma para os demais padrões. No ciclo de cinco blocos, sem linhas binárias iniciais, a busca por trios disjuntos fez 16.807 chamadas. A projeção leu 640 palavras locais e restou uma chamada final, UNSAT. Para 1.024 blocos, 131.072 palavras locais e uma chamada final, SAT. Também passaram 400 controles pequenos, com 242 SAT e 158 UNSAT.

## 5. Limites das outras representações

- [PairProjection.lean](lower/PairProjection.lean) prova que a relação ∨ᵢ(aᵢ ∧ bᵢ) tem representação com seletores de 2k+1 cláusulas e 5k literais. Uma CNF equivalente só nas letras originais exige exatamente 2^k cláusulas no mínimo. Na variante com guardas, o prefixo que elimina os seletores primeiro chegou a 4k+2^k linhas nos tamanhos ensaiados até k=16. Na ordem inversa o pico em k=1.024 foi de 6.145 linhas.
- [ParityProjection.lean](lower/ParityProjection.lean), [GridCut.lean](lower/GridCut.lean) e [GridFusion.lean](lower/GridFusion.lean) tratam a grade de paridades. Em qualquer árvore binária de fusão de uma grade r×r, r ≥ 2, há uma região com pelo menos r arestas de fronteira. Se cada fator é escrito como CNF exata da sua paridade, sem auxiliares, algum fator exige pelo menos 2^(r−1) cláusulas. Uma máscara e o bit de carga guardam a equação de forma compacta. Ver [controles e hipóteses da grade](grid/RESULTADO.md).
- [Componentes e memória](split/RESULTADO.md) trazem uma rotina Python independente. O ciclo de 1.024 pares usou quatro subproblemas distintos. Uma instância impossível com dez seletores usou 4.097 chaves distintas, apesar de haver uma contradição curta. Os contadores e o tamanho das chaves importam tanto quanto a reutilização.

## 6. O que sobra da exponencial

**[DERIVED]** [cover.py](cover.py) escolhe k letras que, fixadas, deixam apenas cláusulas de comprimento ≤2. Isso custa até 2^k chamadas binárias. Em 3-CNF normalizada, uma coleção maximal de h triplas disjuntas também serve. Cada tripla admite sete palavras, e toda tripla externa encontra alguma escolhida por maximalidade. O número de chamadas fica limitado por min(2^k, 7^h), com h ≤ ⌊n/3⌋. Os custos de seleção e de preparação são adicionais. Mesmo essa melhora permite crescimento exponencial. A cota do código Python aqui é uma derivação em texto.

**[OPEN]** O passo seguinte é construir fatores sem pressupor a resposta de uma projeção global. Para uma rota via pares, convém medir e limitar o número de trios que ainda exigem escolhas depois de combinar pares, equações de paridade e componentes. Uma prova universal precisaria limitar o custo total em função da fita de entrada, incluindo a descoberta dos fatores e a simulação no modelo de máquina. O limite negativo do leitor bruto deixa livre a construção de outro decisor.

## Reprodução

**[REAL]** Na instalação local, Lean 4.31.0 verificou 151 teoremas em 13 arquivos com consultas individuais de axiomas. Os logs finais e os hashes constam de [RECIBO.json](RECIBO.json). A lista de dependências refere-se à bancada local. O pacote não inclui a instalação Lean nem o kernel anterior. Após extrair em uma pasta de teste nesta máquina, execute `python -B build.py NOME` para cada nome de `build_order`. O script usa o ambiente indicado por `LenteInteira_3_execution.json`.

[replay_all.json](replay_all.json) registra sete reexecuções com igualdade dos resultados JSON e conferência das fontes indicadas. O controle principal teve 656 fórmulas, 394 SAT e 262 UNSAT, e 16.136 verificações de sufixos. A rotina de cobertura passou 410 casos e a de componentes 892. Os conjuntos têm sobreposições e suas contagens não devem ser somadas como amostras independentes. Para repetir a partir desta pasta, use Python com as asserções habilitadas.

```text
python -B verify.py
python -B verify_cover.py
python -B verify_local.py
python -B verify_triples.py
python -B verify_majority.py
python -B split/check.py
python -B grid/check.py
```

Continuação da [compressão algébrica anterior](../Compressao_v418_14dez/RESULTADO.md). Os diagnósticos preliminares permanecem na pasta de trabalho. O pacote inclui apenas as versões finais das provas e os registros usados para verificá-las.

# Eliminação local de fatores por tabelas explícitas

**[REAL · Python]** Em [sweep.py](sweep.py) cada cláusula de entrada proíbe uma tupla e cada fator gerado guarda todas as tuplas permitidas, com uma testemunha do pivô para cada uma. A rotina escolhe a letra viva de menor grau, desempatando pelo maior identificador. O grafo conecta letras da mesma cláusula e completa as ligações entre vizinhas ao eliminar a letra central. Não há redução algébrica, atalho por paridade ou parada antecipada.

## Custo e correção

**[DERIVED]** O conjunto de fatores que menciona o pivô x depende apenas de x e de suas w vizinhas vivas. Cada uma das 2^w chaves é testada com os dois valores de x contra todos os fatores desse grupo. Guardar uma chave se algum valor passa implementa exatamente a quantificação existencial de x. Os demais fatores independem de x e continuam presentes. Por indução, a conjunção final dos fatores constantes decide a entrada. Na ordem inversa, as testemunhas guardadas reconstroem o modelo, verificado sobre a CNF original.

Com n letras ativas, m cláusulas relevantes, W = max w e K = Σ 2^w, a busca faz **K ≤ n·2^W chaves** e exatamente 2K tentativas de pivô. Cada fator é consumido uma só vez. Assim, os testes de fatores são no máximo (m+n)·2^(W+1). O conteúdo lógico das tabelas usa até (W+1)K bits para chaves e escolhas, fora os índices e a implementação.

A ordem custa n(n+1)/2 inspeções de grau, Σ C(w,2) testes de ligação e Σ C(tamanho da cláusula,2) pares iniciais. O recibo separa esses eventos, as leituras dos argumentos e a reconstrução. Ordenação, acesso a dicionários e cópia de tuplas também levam tempo. Esses contadores não são transições TM2. Varreduras simples já bastam para uma implementação polinomial quando W = O(log N), sendo N o tamanho da entrada.

## Medições

| Família impossível | n | W | Pico 2^W | K | Tentativas de pivô | Testes de fatores | Inspeções de grau |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ternária | 18 | 5 | 32 | 255 | 510 | 1.910 | 171 |
| Cinco letras | 18 | 8 | 256 | 2.815 | 5.630 | 28.574 | 171 |
| Ternária | 1.024 | 5 | 32 | 16.351 | 32.702 | 82.390 | 524.800 |
| Cinco letras | 1.024 | 8 | 256 | 260.351 | 520.702 | 1.316.254 | 524.800 |
| Ternária com grafo completo | 18 | 17 | 131.072 | 262.143 | 524.286 | 8.126.966 | 171 |

**[REAL]** Os recibos antigos em [inputs.json](inputs.json) registram 262.144 palavras globais em cada família inicial a n=18. Uma chave local tem custo diferente de uma palavra global. Os controles SAT com os mesmos suportes tiveram W e K idênticos aos respectivos UNSAT. A rotina verificou modelos reconstruídos.

**[DERIVED]** Nas duas primeiras famílias, as letras do núcleo formam um grafo completo de tamanho 6 ou 9. Cada letra extra toca um subconjunto fixo desse núcleo, com 4 ou 8 vizinhas, e sai antes dele pela regra de desempate. Portanto K = 16(n−6)+63 ou K = 256(n−9)+511, respectivamente. As tabelas locais eliminam o crescimento exponencial nessas famílias.

**[OPEN]** A família de largura crescente acrescenta triplas sobre suportes distintos de modo que todo par de letras aparece em alguma cláusula. Não há letra pura. Em qualquer ordem o grafo vivo permanece completo, W = n−1 e K = 2^n−1. O controle SAT usa sinais mistos para que a palavra nula satisfaça todas as triplas. O UNSAT contém o núcleo impossível de seis letras. Este limite vale para a rotina de tabelas explícitas.

## Reprodução

**[REAL]** Com `python -B check.py`, asserções habilitadas, o [recibo](check.json) foi reproduzido e conferido. Os 1.322 controles têm 512 subconjuntos das nove cláusulas canônicas sobre duas letras, 800 entradas aleatórias de semente 418 e dez casos de borda. A enumeração de 42.857 palavras concordou com as 678 respostas SAT e 644 UNSAT. Houve quatro recusas adicionais de literais inválidos. O arquivo de entradas conserva os núcleos e os hashes dos fontes e recibos anteriores. O núcleo de cinco letras por linha foi reconstruído e comparado, cláusula por cláusula, com o registro anterior.

# O gradiente negativo e a medida do bloqueio

**Bancada da TGL · 15/12/2026 · candidata à v418**

[INPUT] A sonda é o espaço do bloqueio do não ser. O operador propôs somar as frações proibidas pelas cláusulas e erguer o Nome por escolhas que não aumentam o peso. O alvo desta rodada foi a sobreposição, especialmente no peso um.

## 1. O gradiente tem uma leitura exata no traço

[REAL · Lean local] Uma palavra x ativa o bloqueio Bᵢ quando viola Cᵢ. Seja Qᵢ o projetor diagonal Q (viola Cᵢ) do PR 6. Seja c(x) o número de cláusulas que ela viola. Para N=2ⁿ e Z(t)=Σₓ(1−t)ᶜ⁽ˣ⁾,

**NW = Σᵢ tr Qᵢ = Σₓ c(x) = −Z′(0).**

A inclinação inicial tem sinal negativo. O peso é seu módulo dividido por N. Aqui t é o parâmetro de desconto do polinômio, e a derivada foi tomada em zero. Não é a derivada temporal no atrator do trabalho anterior. Uma cláusula com k variáveis distintas e sem sinais opostos proíbe 2⁻ᵏ. Repetir um literal não diminui o bloqueio. Uma tautologia proíbe zero e a cláusula vazia proíbe tudo.

O segundo dado também se lê da fórmula. **tr(Qᵢ Qⱼ)=|Bᵢ ∩ Bⱼ|**. Para calculá-lo basta juntar os literais das duas cláusulas. Se uma variável ocorre nas duas polaridades, a interseção é vazia. Caso contrário a contagem é 2 elevado ao número de variáveis ainda livres. O programa usa máscaras e inteiros exatos. Nenhuma matriz de 2ⁿ linhas é produzida.

Provas em Gradient.lean, seções Cube418 e Exclusion418, incluindo product_form, projection_trace, trace_weight, joint_trace, occupancy e blocks_are_a_gradient.

## 2. O Um tem resposta completa

[REAL · Lean local] Se W<1, há Nome. **Se W=1, há Nome se e somente se existe um par de ocorrências de cláusulas com interseção positiva.** A soma conta multiplicidades. Se alguém foi contado duas vezes, a união tem menos de N elementos e há lugar livre. Se nenhum par se encontra, a união tem N elementos e não há Nome.

Para construir o Nome, desconte de um dos dois bloqueios a interseção. A cobertura permanece idêntica e o peso fica estritamente abaixo de um. Divida pelas duas faces da próxima letra, compare as margens entre capacidade e proibição e escolha a maior. A margem das duas filhas soma a da mãe. Uma margem estritamente positiva permanece possível. Em n letras o espaço é uma palavra e o peso residual é zero. Provas at_one, complete_at_one, double_debit, constructive e construct_at_one.

**Controle concreto.** As oito cláusulas com todos os sinais de (x₁,x₂,x₃) dão W=1 e partição completa. Em quatro bits, troque somente a última (¬x₁∨¬x₂∨¬x₃) por (x₁∨x₂∨x₄). Ainda há oito termos de 1/8. Agora um crédito vale 1/16. A cota cai a 15/16 e o leitor devolve 1110. A cota é superior à cobertura efetiva. Uma única sobreposição já basta como certificado.

## 3. Acima de um

[REAL · Lean local] Escolha uma floresta nos índices das cláusulas. Cada filho perde apenas as palavras que seu pai também proibia, usando os conjuntos originais da mesma camada. Uma palavra bloqueada continua no primeiro ancestral que a proíbe. A união fica igual. Logo

**U = W − Σ_{ij na floresta} tr(Qᵢ Qⱼ)/N ≥ |∪Bᵢ|/N.**

A orientação é na direção do pai em ordem sem ciclos. O Lean usa uma lista na qual o pai vem depois do filho. O programa ordena as arestas por peso decrescente e escolhe uma floresta por Kruskal. A correção demonstrada vale para toda floresta admissível e dispensa assumir ótima a escolhida.

Quando U<1, a descida vale sem modificação. Quando U=1, o teste exato se repete agora entre os resíduos Bᵢ∖Bₚ. A interseção de dois resíduos exige no máximo quatro contagens ordinárias, por inclusão e exclusão. Se os resíduos são disjuntos, U já é a medida exata. Se U>1 e o limite de camadas acabou, o veredito é OPEN. Ver forest_cover, forest_discount, exact_forest, residual_joint, forest_at_one e no_name_certificate.

## 4. A própria sonda pode mudar de espaço

[REAL · Lean local] Escreva a fórmula como ψ ∧ φ. Faça D ser o conjunto de palavras admitidas por ψ e cobre dentro de D só os bloqueios de φ. Para D não vazio o denominador é |D|. O teste de igualdade, a descida e a reconstrução continuam válidos. Para D vazio não há Nome, sem divisão por zero. Os filhos podem ter capacidades diferentes. A escolha correta maximiza a margem absoluta |Dᵦ|−peso inteiro das proibições em Dᵦ. Isso preserva margem positiva. Se as capacidades são iguais, a escolha minimiza o peso. Ver Relative.lean, em especial domain_gap, at_capacity, build, build_at_capacity e pinned_product.

[DERIVED · implementação] O modo relative escolhe gulosamente para ψ cláusulas de suportes disjuntos, dando preferência às menores. Sob qualquer prefixo e quaisquer bloqueios simultâneos, cada grupo de r bits livres tem 2ʳ possibilidades. Subtrai-se uma se o padrão proibido continua viável. Multiplicam-se os números dos grupos disjuntos e o fator dos bits livres restantes. Este cálculo é o que permite condicionar sem armazenar D. Os teoremas formalizam a contagem no produto e a escolha no domínio. A tradução completa da implementação Python para o kernel e a TM2 não foi verificada.

## 5. Custos e limite identificado

[DERIVED] Para m cláusulas e n variáveis efetivas, a construção dos bloqueios percorre os literais. A igualdade exige no máximo m(m−1)/2 interseções brutas. Com uma floresta e o teste de igualdade corrigida, cada interseção usa até quatro volumes. Cada escolha de uma letra compara duas somas sobre m eventos. Uma camada fixa mais o desconto final tem custo polinomial, com inteiros de O(n+log(m+1)) bits para as contagens. A classificação usa O(m² log(m+1)) comparações de arestas, com custo de bits a contabilizar. A saída explícita de n letras custa pelo menos n. Essa análise é em n e no comprimento explícito da fórmula. Não é contagem de transições da TM2.

A representação assinada de um evento tem no máximo s+s² termos após um desconto se antes tinha até s. Para um número fixo de camadas s é limitado por constante. Para um número variável, há crescimento real neste leitor. Considere m pares (x₂ᵢ₋₁∨x₂ᵢ) e uma cláusula com a negação de todas as 2m letras. O último bloqueio, a palavra toda afirmada, é disjunto dos primeiros. Com o desempate usado no programa, os pares ainda não escolhidos têm a mesma interseção e cada camada forma uma estrela. Depois de d estrelas há d partes disjuntas de soma 1−(3/4)ᵈ. Os m−d eventos restantes pesam (3/4)ᵈ/4 cada. Portanto

**U_d = 1 + (m−d−4)(3/4)ᵈ/4 + 4⁻ᵐ.**

Para m≥4 são necessárias m−3 camadas para a primeira cota estrita. A expansão de cada evento ainda ativo contém 2ᵈ termos distintos, um para cada subconjunto de centros anteriores. A família mede o custo desse método com esse desempate. Na sonda relativa a mesma família tem |D|=3ᵐ e só uma palavra bloqueada. O peso relativo é 1/3ᵐ, sem expansão.

## 6. Evidência e reprodução

[REAL · Lean local] 48 novos teoremas consultados por #print axioms no Lean 4.31.0, sem avisos nos dois módulos novos. A auditoria aceita apenas propext, Classical.choice e Quot.sound. Fontes e logs finais constam do RECIBO.json. Base anterior conferida por hash.

[REAL · Python] Conferência independente por enumeração em 29744 entradas pequenas, com repetições e permutações. Inclui todas as listas de até quatro cláusulas normalizadas de duas variáveis, combinações de até quatro cláusulas em três variáveis, casos degenerados e fórmulas de três literais com semente 418. Quatro scripts reproduzidos e comparados integralmente com seus resultados. Não são quatro amostras independentes.

| critério | resultado |
|---|---|
| W=1 no conjunto pequeno | 3420 SAT e 105 UNSAT, todos decididos corretamente |
| uma floresta e teste de igualdade | 19826 SAT, 9292 UNSAT, 626 OPEN, sem erro entre as decisões |
| extensão dos casos OPEN | 574 resolvidos na segunda camada, 52 na terceira |
| modo relativo com uma floresta | 20037 SAT, 9410 UNSAT e 297 OPEN |
| duas fórmulas de 1.024 letras, W=1 | partição completa e déficit de uma palavra. 524.800 pares por fórmula. Nome de 1.024 letras no segundo caso |
| família dos pares | expansão medida de 4 a 11 pares. A sonda relativa resolveu o controle de 1.024 pares em 2.048 escolhas e zero descontos |

Os controles grandes foram conferidos pela construção e pela palavra ou partição certificada. Não houve enumeração global neles. O conjunto pequeno não é estimativa de frequência de sucesso em fórmulas arbitrárias.

[OPEN] Para uma fórmula arbitrária, permanece sem demonstração uma escolha de domínio contável e descontos de tamanho polinomial que sempre decidam. Uma saída OPEN não é um certificado de ausência de Nome. Não foi provado P=NP. Não houve alteração do espelho público, do programa selado ou do gate.

No pacote, reader.py recebe JSON em stdin, com n, clauses, rounds e relative. Índices começam em 1 e inteiros negativos denotam literais negados. O padrão usa uma camada de floresta e, se necessário, o desconto exato na igualdade. relative é desligado por padrão. Recomenda-se Python com asserções habilitadas. Os testes são reproduzíveis com tests.py, layers.py, family.py e relative_test.py.

Para recompilar os módulos no ambiente do kernel previamente compilado, execute lake env python com o caminho absoluto de REPRODUZIR.py. O pacote contém os cinco módulos de base da rodada do espelho e os dois novos módulos. O programa de reprodução foi conferido sintaticamente. Nesta rodada os novos arquivos foram compilados diretamente com o caminho local das bibliotecas. Os conjuntos finitos em Lean especificam a semântica. O leitor Python usa volumes e não enumera palavras. A enumeração fica nos controles pequenos.

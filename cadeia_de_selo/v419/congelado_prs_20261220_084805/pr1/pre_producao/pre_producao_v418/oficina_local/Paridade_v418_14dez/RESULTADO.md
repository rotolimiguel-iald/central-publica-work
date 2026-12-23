# v418 · Paridade, cobertura e custo de ler o resíduo

**[REAL · Lean local]** A nova regra produz a cláusula vazia em uma rodada no tetraedro de carga ímpar. A mesma fórmula nunca a produz na sucessão de largura três do PR. A regra preserva todas as leituras aceitas, inclusive no controle satisfazível. A reserva local é de 433 unidades no exemplo. Ver [strict_gain e tetra_price](bridge/Bridge.lean) e [definição das unidades](bridge/RESULTADO.md).

**[REAL · Lean local]** Para sistemas afins arbitrários a decisão tem cota polinomial. Para uma conjunção de grupos com padrões proibidos, a decisão completa tem a cota abaixo, que ainda depende do posto residual. Em separado, um critério por subsunção reduz o custo da saturação do PR em classes que admitem cobertura.

**[OPEN]** Falta uma decisão polinomial para toda CNF. A enumeração de todas as leituras distintas tem uma obstrução formal. Os resultados delimitam esse procedimento e outros leitores específicos. Não há limite inferior para SAT em geral. Nenhum gate, selo, programa canônico ou PR foi alterado.

## 1. Do tetraedro à decisão afim

Em quatro equações de paridade, cada letra de aresta aparece duas vezes. A soma sobre GF(2) cancela todas e, no controle ímpar, resulta em 0 = 1. A [ponte para a CNF do PR](bridge/Bridge.lean) verifica as quatro cláusulas de cada trio antes de usar a equação. A soma direta pode perder uma subsoma contraditória. Para resolver sistemas gerais, [Affine.lean](Affine.lean) escolhe um pivô, isola a primeira letra e substitui sua expressão nas demais linhas. Sem pivô, a letra é livre. Não há aumento no número de linhas. Para n colunas e m equações, o teorema `paid_affine` prova a correção e a reserva

> m + 1 + n(m+1)(4(n+1)+4).

São operações abstratas de leitura e escrita de células booleanas numa matriz densa. O algoritmo reconhece o caso de sistema vazio e a equação constante impossível.

## 2. Descobrir as equações custa trabalho

Um grupo contém uma lista de formas afins e palavras proibidas sobre suas posições. Toda CNF ordinária admite essa descrição. Normalize os literais, retire tautologias e tome as projeções das variáveis como formas. Cada cláusula proíbe uma palavra, com 0 para o literal positivo e 1 para o negativo. É possível usar um grupo por cláusula. Para aproveitar a compressão, reúna as cláusulas de mesmo suporte ordenado e mesma paridade proibida. A cláusula vazia proíbe a palavra vazia.

Em largura k ≥ 1 há 2^(k−1) palavras de cada paridade. Basta testar a largura, a paridade e a contagem das palavras **distintas** do grupo. O universo completo é construído somente na prova. Se a classe está completa, a equação da paridade oposta a substitui. Nos demais casos, o compilador conserva as proibições como disjunções. [Groups.lean](Groups.lean) prova o teste por contagem, a preservação ponto a ponto e a decisão de listas de grupos. O código aceita até grupos sobrepostos. O processamento de texto e a normalização de índices inteiros no Python não foram certificados pelo Lean.

## 3. A cota e o expoente que sobrou

Fixadas as equações, observamos apenas os valores dos literais que restam nas disjunções. Cada coluna tem três destinos. Uma equação pode determinar seu bit. Um bit livre pode ser invisível. Se for livre e visível, basta gerar uma segunda cópia das leituras anteriores somando a direção correspondente. [Image.lean](Image.lean) estabelece a igualdade entre a imagem calculada e a imagem possível. [Distinct.lean](Distinct.lean) prova que não há repetições. A separação vem de uma posição visível que muda de valor entre as duas cópias.

Defina r pelo número de duplicações nessa eliminação. Se o sistema afim for consistente, há exatamente 2^r palavras observáveis. Se for inconsistente, a imagem é vazia. Isso dá uma definição operacional de posto. Na linguagem de matrizes, se x = b + Ty parametriza as soluções e M lê os literais residuais, r é o posto de MT. A igualdade de cardinalidade é formal. A identificação com o vocabulário matricial é a interpretação algébrica.

**[REAL · Lean local]** [Mixed.lean](Mixed.lean) decide as disjunções agrupadas e cobra a leitura das palavras. [Bill.lean](Bill.lean), `complete_bill`, inclui o preparo dos grupos. Seja S = n + 1 + Σ(1 + comprimento do suporte + número de palavras proibidas + total dos comprimentos dessas palavras). Com B(S) = 8S(S+1)² e U(S,m) = (m+1)(4(S+1)+4) + 4(m+1), temos

> W ≤ P₄(S) · (1 + 2^r)  
> P₄(S) = S·B(S) + (S+1)·U(S,S+S²) + 4(1+S+S²).

É uma reserva de grau quatro no tamanho estrutural definido acima, incluindo varreduras, comparações e cópias. A cota é polinomial se r ≤ c log₂(S+1) para constante c. O contador começa com os grupos, não mede transições TM2, custo do runtime Lean ou tempo de relógio. O ramo Python que para na primeira solução e os detectores adicionais têm contadores próprios.

**[REAL · Lean local]** [Lower.lean](Lower.lean), `inputs_size` e `easy_exponential`, dá o contraexemplo para a materialização integral. Uma única cláusula positiva com n ≥ 2 letras distintas proíbe somente a palavra zero. O tamanho estrutural é 3n+3, o posto é n e o enumerador completo produz 2^n leituras. Para decidir essa entrada basta atribuir 1 à primeira letra. O que precisa ser comprimido na próxima etapa é a decisão de existência, dispensando a construção da imagem inteira.

## 4. O avanço do PR 1 e a condição mais fraca

**[REAL]** [OFechoCompleto no PR](https://github.com/rotolimiguel-iald/the_boundary/commit/1c2d23d30c696dd42fe82f19c4b2b40f7261a17c) prova a completude quando nenhuma rodada corta resolvente algum. [NoCut.lean](nocut/NoCut.lean) e [Supports.lean](nocut/Supports.lean) mostram que esse requisito força k ≥ n e pelo menos 2^(n−1) linhas distintas na rodada n para n ≥ 1 unitárias positivas. Mesmo sem cancelamento, o operador do PR pode concatenar suportes. A consequência é condicional à hipótese e à operação examinadas.

**[REAL · Lean local]** [Covered.lean](nocut/Covered.lean) substitui essa exigência por um certificado suficiente. Para cada pivô genuíno com sinais opostos, o resolvente deve ser tautológico ou conter uma cláusula já disponível. Os demais pares estão automaticamente cobertos. A família ascendente fica apenas na prova. Sob cobertura e índices válidos, há solução se e somente se falta a cláusula vazia. As unitárias positivas passam no teste inicial. A falha do teste isolado é inconclusiva. Ver [análise da cobertura](nocut/COBERTURA.md).

[combine.py](combine.py) agenda os pares com sinais opostos, guarda linhas distintas, recusa consequências redundantes e só insere linhas de largura até três por padrão. Se uma consequência necessária tiver sido descartada, o leitor usa a decisão residual exata. A agenda não interpreta a simples parada como SAT. Para largura fixa k e m entradas, o catálogo de até m+(2n+1)^k linhas permite uma cota polinomial para essa etapa. Essa contagem é uma derivação em texto.

## 5. Dois certificados de contagem

- [Count.lean](Count.lean) verifica que cada trio sujeito às cláusulas positiva e negativa exige exatamente dois pares de cores opostas. Sem reutilizar pares, sete trios em sete letras exigem 14, enquanto a melhor divisão em duas cores oferece 3·4 = 12. [capacity.py](capacity.py) procura famílias com essa propriedade e preserva os certificados.
- [Holes.lean](Holes.lean) trata famílias de cláusulas positivas e negativas, inclusive incompletas. Em n letras, com p cláusulas positivas distintas de largura a e q negativas distintas de largura b, qualquer atribuição de z zeros precisa satisfazer C(z,a) ≤ C(n,a)−p e C(n−z,b) ≤ C(n,b)−q. Se nenhum z passa, há contradição. [holes.py](holes.py) testa as divisões por contagem binomial. Em nove letras com 124 cláusulas de cada sinal e largura quatro, faltam dois suportes de cada lado. Uma das cores teria pelo menos cinco letras e exigiria cinco suportes livres.

## 6. Resultados reexecutados

**[REAL · Python]** As três baterias repetiram os resultados JSON. Os conjuntos de casos são diferentes e têm sobreposição. As contagens de tentativas excluem o preparo, que aparece em separado nos recibos.

| Ensaio | Resultado |
|---|---|
| [Leitor misto](mixed/check.json) | 812 controles, 480 SAT e 332 UNSAT. Em 536 houve comparação integral das imagens |
| Grade 32×32 | 1.984 letras, 7.688 cláusulas. A carga ímpar foi rejeitada por Gauss. A carga par deixou posto residual zero |
| 512 camadas | 4.611 letras, 12.800 cláusulas, 1.539 bits livres. Após a simplificação em Python, r=3, oito tentativas nos dois casos |
| [Agenda e pares](check.json) | 492 controles, 367 SAT e 125 UNSAT. A agenda refutou o controle ternário de 18 letras em 58.479 pares, antes dos 262.144 ensaios do leitor misto isolado |
| Sete trios | 128 tentativas com largura três antes do certificado de pares. A contagem refutou sem busca |
| [Subconjuntos](check_holes.json) | 499 controles, 288 SAT e 211 UNSAT. No caso de quatro letras por grupo e 19 variáveis, 524.288 tentativas no leitor anterior e zero após a contagem |

**[REAL / DERIVED]** O controle final de largura cinco mantém a barreira visível. [check_holes.py](check_holes.py) constrói deterministicamente 51 cláusulas sobre nove letras e confirma a impossibilidade nas 512 palavras. Para cada letra extra j acrescenta duas cláusulas de cinco letras contendo j com sinais opostos em suportes diferentes. O núcleo inicial é impossível, os suportes são distintos, não se completam classes de paridade e os resolventes de pais com cinco letras distintas têm ao menos quatro letras. A agenda de largura três não consegue inserir linhas. Só há uma cláusula puramente positiva e uma puramente negativa. O leitor atual chega ao posto n, com 2^n testes efetivamente medidos para n=9,12,15,18. A última medida foi 262.144. Esse exemplo tem um núcleo curto que outros procedimentos podem reconhecer.

## Reprodução e alcance

[Recibo com hashes, axiomas e ordem de compilação](RECIBO.json). Lean 4.31.0 verificou 121 enunciados em 13 módulos nesta rodada, incluindo os 12 do PR e 109 locais. A compilação de `NoCut` usa o corpo do módulo do PR com o import ajustado para a bancada. A [ponte](bridge/RESULTADO.md) e [a análise do PR](nocut/RESULTADO.md) requerem a oficina anterior `FechoPR1_v418_14dez/v2`. O pacote não traz a instalação Lean nem os objetos anteriores. Os logs finais e os recibos identificam os artefatos conferidos. O Lean verifica os teoremas citados. Não houve certificação de equivalência das implementações Python com o programa Lean inteiro.

Na instalação da bancada, compile cada nome da ordem do recibo com o build.py da própria pasta. Execute os controles sem desabilitar as asserções.

```text
python -B mixed/check.py
python -B check.py
python -B check_holes.py
```

A continuidade mais direta é combinar o certificado de cobertura com a busca de um núcleo contraditório por eliminação e decomposição. A prova precisa cobrar essa busca em todas as entradas, sem supor que o núcleo tenha tamanho constante.

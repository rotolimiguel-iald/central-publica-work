# Fatoração por componentes e restrição de uma variável

**[REAL]** O decisor terminou todos os controles. Nos 892 casos pequenos, a enumeração independente concordou com as 518 respostas SAT e 374 UNSAT. Nos dois controles adicionais de nove variáveis, a enumeração encontrou 46 e zero soluções. O decisor visitou 8 e 16 subproblemas distintos, respectivamente. Não há limite de passos interpretado como resposta.

| Ensaio | Veredito | Chaves distintas D | Pedidos T | Acertos | Escolhas | Visitas de literais |
|---|---|---:|---:|---:|---:|---:|
| Ciclo deslocado, t=1024 | SAT | 4 | 1027 | 1023 | 2 | 47.108 |
| Guardas comuns, t=1024 | SAT | 7 | 1031 | 1024 | 5 | 182.272 |
| Seletores, t=10 | UNSAT | 4097 | 6144 | 2047 | 2048 | 2.181.036 |

## Correção e custo

**[DERIVED]** Cada chave remove tautologias e duplicatas, ordena as cláusulas por comprimento e ordem lexicográfica, ordena os literais por identificador absoluto e renumera as variáveis ativas em ordem crescente. O mapa inverso reconstrói as testemunhas. A chave reconhece renomeações crescentes e preserva distinções sintáticas entre certas fórmulas equivalentes. A árvore de prefixos lê cada literal e cada terminador de cláusula inclusive nos acertos.

Componentes sem variáveis comuns são satisfatíveis em conjunto exatamente quando todas admitem testemunhas. A união das testemunhas é consistente. Em uma componente conexa, uma unitária força o literal. Senão, a maior frequência total escolhe a variável, com desempate pelo menor índice. Tenta-se verdadeiro primeiro se ocorre o literal positivo, falso caso contrário. As duas restrições esgotam as possibilidades. Cada filho tem menos variáveis ativas. O algoritmo usa uma pilha explícita e verifica toda testemunha na entrada original.

Sejam n o número de identificadores distintos, m o número de cláusulas e N = 2 + m + Σ|literal| o tamanho na fita unária, com IDs assinados iniciados em 1. Se D chaves são calculadas, T ≤ 1 + max(2,n)D. Cada chave emite até duas restrições ou até n componentes. Os acertos não emitem filhos. Também T ≤ 2^(n+1)−1 por indução. No passo de fatoração em r≥2 partes de tamanhos nᵢ≥1, usa-se Σ2^nᵢ ≤ 2^(Σnᵢ), obtida de 2^a + 2^b ≤ 2^(a+b) para a,b≥1.

Há até NT consultas de tokens e 1+ND nós na árvore. O contador de visitas soma as passagens de entrada, normalização, renumeração, incidência, restrição e verificação, limitadas por N(2+2T+3D). O recibo também mede candidatos, uniões, buscas de representantes e remapeamento. A ordenação e operações internas da linguagem não entram nessas visitas.

Uma cota conservadora em RAM de palavras de O(log((N+1)(D+1))) bits é O((N+1)³ T), logo O((N+1)⁴(D+1)). Cada pedido trata até N literais, ordena até N linhas com comparações de até N símbolos e faz até O(N) acessos a tabelas locais ou transições de prefixo, cada uma com até 2n+1 rótulos possíveis nas transições. Até buscas lineares nessas tabelas e uniões ingênuas cabem nessa cota. Nas tabelas locais de entrada há no máximo N elementos. A memória é O((N+1)(D+1)) palavras, incluindo os modelos e a pilha. A análise é externa ao Lean e não conta passos TM2.

## O que torna os controles diferentes

**[DERIVED]** No ciclo, o seletor comum z deixa t binárias disjuntas, com a mesma chave. Nas guardas, p verdadeiro e q falso dispensam todas as guardas. Para t≥2, escolhe-se z₁ verdadeiro e restam duas unitárias e t−1 componentes idênticas após renumeração. O recibo usa 13 tamanhos de t=1 a t=1024 e confere as contagens previstas para t≥2.

**[DERIVED]** A família `families.adversary(t)` tem n=4t+2, m=9t+4 e N=48t²+53t+20. Os seletores são 1 até t, os marcadores t+1 até 4t, e p=4t+1, q=4t+2. Inclua as quatro escolhas de sinais de (p ∨ q), a cláusula (q ∨ y₁) e o caminho positivo entre marcadores consecutivos. Para cada seletor xᵢ, reserve a tripla consecutiva de marcadores i. Para cada par u<v dessa tripla, inclua (xᵢ ∨ u ∨ ¬v) e (¬xᵢ ∨ ¬u ∨ v).

Cada seletor ocorre seis vezes. Nenhuma outra variável ocorre mais. Enquanto houver seletor, o desempate o escolhe. A restrição mantém uma binária de sinais mistos por par, registrando a escolha, sem desligar o caminho nem gerar unitárias. A renumeração preserva a ordem de todos os marcadores. Assim cada prefixo dá uma chave diferente. A contradição em p,q força ambos os ramos. São 2^(t+1)−1 chaves até esgotar os seletores.

O próximo pivô é q, com cinco ocorrências contra no máximo quatro. Cada ramo produz um estado desconexo, com as duas unitárias opostas de p e ainda y₁ unitário se q for falso. São outros 2^(t+1) estados distintos, pois os sinais mistos continuam visíveis. A primeira componente, sempre a contradição unitária de p, e sua folha vazia acrescentam duas chaves. Logo **D=2^(t+2)+1 e T=3·2^(t+1)**. O recibo confere t de 1 a 10.

**[REAL/OPEN]** O controle independente `contradictory_square` localizou as quatro polaridades de p,q em todos os tamanhos. Em t=10, inspecionou as 94 cláusulas e agrupou 34 binárias, identificando o par (41,42). O crescimento superpolinomial em N é uma limitação desta estratégia. A família admite uma refutação curta. A questão geral de P e NP segue aberta.

## Reprodução

Nesta pasta, `python -B check.py` imprime o recibo JSON. `split_sat.solve(f)` recebe cláusulas com identificadores inteiros assinados não nulos. `families.py` contém os geradores e o controle independente. A busca exaustiva dos controles está confinada a `check.py` e limitada a 11 variáveis. O recibo `check.json` guarda os hashes dos programas e instâncias das famílias, dos modelos verificados e os contadores.

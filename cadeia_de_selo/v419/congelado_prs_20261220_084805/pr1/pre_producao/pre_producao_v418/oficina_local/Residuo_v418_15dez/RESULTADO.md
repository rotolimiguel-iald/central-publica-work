# A dobra, a travessia e o relógio da v418

**15 de dezembro de 2026 · Física/TGL · bancada local.** [REAL] Resultados candidatos compilados localmente. [OPEN] Falta um decisor TM2 com tempo polinomial uniforme para toda CNF. Os PRs, o programa original e o selo permanecem como estavam.

## O que muda para o fechamento

[DERIVED] Para saber se existe Nome basta conservar a união das continuações possíveis. Duas faces podem admitir as mesmas continuações até uma troca de sinais. Uma face também pode admitir todas as continuações da outra. No segundo caso, uma única leitura basta mesmo sem simetria. São testes realizados nas cláusulas antes de chamar o leitor nos filhos. A prova usa conjunção para reunir restrições de uma mesma atribuição e disjunção para eliminar uma letra existencialmente.

[REAL · Lean] A observação do operador sobre a projeção exige distinguir três medidas. Em [Cut.lean](Cut.lean), `three_measures` usa a função booleana da 2-CNF

> F(x,y) = ∧ᵢ (xᵢ ∨ yᵢ) ∧ ∧ᵢ≠ⱼ (yᵢ ∨ yⱼ).

O corte deixa x à esquerda e y à direita. A matriz tem uma linha por x e uma coluna por y, com entradas racionais 0 e 1. A prova formaliza o predicado das cláusulas diretamente. Não depende de uma amostragem de matrizes.

| Grandeza na mesma fórmula | Resultado para todo n | Por quê |
|---|---|---|
| Linhas distintas | 2ⁿ | A coluna com um único zero no lugar i devolve xᵢ. |
| Posto linear sobre ℚ | ≤ n+1 | A matriz inteira se fatora por n+1 coordenadas. Colunas com dois zeros se anulam. |
| Linhas suficientes para ∃x, para todo y | 1 | A linha x = 1ⁿ contém todas as demais. A projeção aceita exatamente os y com no máximo um zero. |

A última igualdade vale ponto a ponto em y, inclusive antes de escolher qualquer condição adicional sobre y. Assim, preservar toda leitura, gerar linearmente a matriz e preservar sua projeção existencial são três tarefas distintas. Uma matriz de paridade com duas saídas é um exemplo específico. Um sistema com várias restrições afins independentes pode transmitir vários bits. No leitor de camadas do PR, `camada` contabiliza fórmulas residuais distintas depois de normalizar o falso. A dimensão linear da matriz não paga automaticamente a construção dessas fórmulas.

## A dobra aplicada ao leitor

[REAL · Lean] Em [Pair.lean](Pair.lean), `involutive`, `conjugate_iff`, `opposite_faces` e `project_name` provam a involução booleana, a preservação da existência, a troca dos ramos e a eliminação exata por disjunção. Em [Orient.lean](Orient.lean), a primeira ocorrência de cada letra fixa sua orientação. `orient_invariant` dá a mesma fórmula após inverter quaisquer polaridades simultaneamente, preservada a ordem da inscrição. Essa normalização é uma escolha desta bancada.

[REAL · Lean] [ClockStar.lean](ClockStar.lean) importa a prova anterior `TresZeros`. Se a e b são as respostas das duas restrições, o bit comum da estrela é a ∧ b e o bit de diferença lido pelo psi-bit é a ⊕ b. Logo

> a ∨ b = (a ∧ b) ∨ (a ⊕ b).

`star_decides_iff` prova que o bit da estrela decide a existência precisamente quando a diferença é zero. `before_reading` deduz esse zero da igualdade das restrições orientadas, antes de resolver os filhos. A fórmula com uma única letra positiva tem faces com respostas diferentes. A estrela original do PR testa uma palavra e seu espelho numa fórmula. Aqui o mesmo operador booleano atua sobre os dois bits de existência. Isso não identifica as duas construções de entrada.

[ONTO] Leitura proposta para o meio da estrela — nada resta **de diferença** entre as duas respostas. O bit de diferença é uma definição nova desta aplicação. Em `Identidade.lean`, `euSou_eq_one` vale em dimensão não vazia e `eu_sou_o_que_sou_iff_nada_resta` anula o resto. Não localizei uma identificação literal entre esses objetos e o XOR. A relação `psion_quantum_is_twice_the_mass` e o fator de pilhas pertencem a enunciados diferentes. A ligação entre seus geradores continua em aberto.

### A conta antes e depois da projeção

[REAL · Lean] [Guard.lean](Guard.lean) encontra sem testemunha externa um conjunto de remoção com tamanho no máximo três vezes o de qualquer conjunto cuja eliminação deixe as cláusulas com até duas ocorrências. [Reader.lean](Reader.lean) tenta primeiro as primeiras letras das cláusulas longas, elimina repetições e verifica a condição. Se necessário, usa a construção geral. As folhas usam a resolução binária deduplicada de `Exist418.smallRead`. [NoTable.lean](NoTable.lean) prova sua correção e remove o obstáculo da família densa anterior com até oito folhas. Nenhuma dessas recursões exige uma tabela das atribuições do corte.

[REAL · Lean] [Fold.lean](Fold.lean) paga um filho quando as restrições orientadas coincidem. [Join.lean](Join.lean) também paga um só quando um conjunto de cláusulas contém o outro. Nesse caso fica a fórmula com menos exigências. A inclusão sintática é suficiente e pode perder oportunidades. Em [Projected.lean](Projected.lean), `every_formula` verifica o decisor resultante para toda CNF.

[REAL · Lean] [Two.lean](Two.lean) e [Schedule.lean](Schedule.lean) usam n trios de letras disjuntas e o mesmo conflito binário final de quatro cláusulas em duas outras letras. Em uma família cada trio está acompanhado pelo seu espelho. Na outra só há a cláusula positiva de cada trio. A escolha efetiva da ordem está provada em `automatic_order`. São controles de custo desses leitores, e o conflito comum também poderia ser reconhecido antecipadamente por outro algoritmo.

| Nós da árvore | Trios com espelhos | Trios só positivos |
|---|---:|---:|
| Igualdade após orientar | n+1 | 2ⁿ⁺¹−1 |
| Igualdade ou inclusão | n+1 | n+1 |
| n=10, antes e depois | 11 → 11 | 2.047 → 11 |

`projection_saves` prova a passagem para todo n. O comprimento unário M da segunda família satisfaz 2M = 9n²+17n+32. Os [controles de ordem](Reader_2.log) e [de projeção](Projected_1.log) medem a forma da árvore com folha constante para isolar o custo estrutural. A prova cobre a folha binária real. Os quatro controles de resposta no primeiro log executam o leitor com a folha binária.

[REAL · Lean] Com U postos de filho único, B de dois filhos, e d o maior número de bifurcações de dois filhos em um caminho, `projected_bound` dá

> N = 1 + U + 2B ≤ (3M+1) 2ᵈ.

M é o comprimento unário sem os dois marcadores da codificação. A reserva explícita `projectedBill` é polinomial se 2ᵈ ≤ (M+1)ᵃ com a uniforme. Ela cobre por definição unidades estruturais de varredura, comparações e candidatos binários. Compilar e cobrar todas as operações em transições de TM2 permanece em aberto. A profundidade d é do leitor e não foi identificada com o número de letras, de linhas ou com o posto da matriz.

[REAL] Rota auxiliar em [Peel.lean](Peel.lean), [Mirror.lean](Mirror.lean), [Cases.lean](Cases.lean) e [Stable.lean](Stable.lean). Uma atribuição parcial alternada elimina uma faixa de letras quando satisfaz as cláusulas tocadas e deixa as outras binárias. Uma inversão de sinal pode destruir a vantagem. A orientação corrige essa dependência. `remaining` demonstra um custo estrutural ainda superpolinomial para essa variante anterior. Esta cota inferior não se transfere ao leitor com inclusão.

## O relógio e a bacia

[REAL · PR] `OResiduoEORelogio` mede a recursão de Boole com poda. Com z folhas falsas, t nós visitados e n letras, z ≤ t ≤ 2z+n+1. [Tail.lean](tail/Tail.lean) prova que o comprimento e mesmo a função completa de custo das atribuições não determinam z. Em três famílias, o custo vale um para toda leitura e a cauda é 2ᵐ exp(−s) em todas. Os resíduos são 1, 2 e 2ᵐ. Ver [três árvores](tail/RESULTADO.md).

[REAL · Lean] Em [Basin.lean](Basin.lean) escolhi z(k) como uma observação natural da configuração no passo k. O teorema vale para qualquer observação dessa forma. A altura é um exemplo. O relógio soma as multiplicidades das visitas. Se P são os postos distintos efetivamente ocupados e R os retornos, T = P + R. `frontier_iff` dá uma condição necessária e suficiente — existir uma máquina correta e dois polinômios uniformes que limitem simultaneamente os postos e as visitas a cada posto. `local_ticket_suffices` admite etiquetas pequenas que distingam os retornos. Esse critério ainda requer uma construção. [ONTO] O programa fixo corresponde ao infinitivo e as aplicações sucessivas à conjugação. A analogia não fornece sozinha o limite de visitas.

[REAL · Lean] Em [ActualSteps.lean](machine/ActualSteps.lean), `no_polynomial_clock` exclui o relógio polinomial para a `decTM` **exaustiva** na apresentação e codificação examinadas. A prova conta transições reais até a parada. Para toda entrada insatisfatível de L símbolos, ela custa pelo menos 2ᴸ transições. O [pico de ocupação](machine/Space.lean) das cinco pilhas está entre 2L e 2L+1. Entrada e reversão, contador e tolerância transitória ou saída explicam a conta. [Returns.lean](Returns.lean) localiza ≥ 2ᴸ visitas ao mesmo rótulo com o mesmo vetor de alturas. O conteúdo do contador varia. [Meeting.lean](Meeting.lean) reúne na mesma entrada z = 1 para a poda, espaço linear e tempo exponencial da máquina. A conclusão exclui a simples troca de polinômio para essa apresentação, mantendo aberta a existência de outra máquina.

[REAL · Python] Em outra implementação, [eliminação simbólica por resolução](symbolic/RESULTADO.md), os controles com 1.002 fórmulas e 46.128 fibras passaram. A reprodução local conferiu o resultado JSON. Esse leitor e os leitores Lean usam algoritmos distintos.

## Tomita e a diagonal do par

[REAL · Lean local] Em [Diagonal.lean](Diagonal.lean), `diagonal_criterion` usa uma subálgebra complexa de operadores limitados em um espaço com produto interno complexo, um vetor Ω com MΩ denso e um operador antilinear contínuo J que fixa Ω. Provei a equivalência

> (∀ a,b ∈ M, ∀ x, J(a(J(bx))) = b(J(a(Jx))))  ↔  (∀ a ∈ M, J(a(J(aΩ))) = a(J(aΩ))).

O lado esquerdo expressa JMJ ⊆ M′ por avaliação em vetores. O lado direito pergunta se cada vetor aJ(aΩ) pertence ao espaço real fixo por J. A diferença D(a,b) = J(aJ(bΩ)) − bJ(aΩ) é antilinear em a e linear em b. As diagonais de a+b e a+ib dão as duas relações que anulam D(a,b). Depois a igualdade se estende de MΩ ao espaço inteiro pela continuidade. A volta usa JΩ = Ω. A equivalência não exige a hipótese J² = I.

[OPEN] Identificar o J concreto do PR 4 e demonstrar a diagonal ou uma caracterização suficiente do seu espaço real fixo. A involução por si só ainda deixa a diagonal por demonstrar. O J de Tomita e a inversão de sinais da CNF têm tipos distintos.

## Avanços remotos conferidos

- [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1). [Dobra](Novos/ADobraComoCondicaoDeLeitura.lean) com [compilação e auditoria](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/49534675536/job/152507756416). Sem letra nas duas polaridades e sem cláusula vazia, há Nome. Essa ressalva é indispensável. [Meio entre os triângulos](Novos/OMeioEntreOsTriangulos.lean) com [compilação](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/49535931335/job/152512081778). Quando ocupar o meio deixa apenas cláusulas de até dois literais, o teorema cobre as 2^|S| ocupações. [A estrela](Novos/AEstrela.lean) dá a simetria das palavras. A decisão com projeção desta bancada usa restrições booleanas próprias e liga a resposta ao mesmo predicado SAT. Não alego equivalência entre as implementações internas.
- [PR 4](https://github.com/rotolimiguel-iald/the_boundary/pull/4). A [rodada](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/49525524202) registra 156 candidatos e 156 auditados. [Conjugação](Novos/AConjugacaoDasDuasProjecoes.lean) e [involução](Novos/OJEUmaInvolucao.lean) usam simetria real e injetividade da diferença construída. Ver os [registros de auditoria](Novos/audit4.json).

## Verificação e alcance

[REAL] O [recibo](RECIBO.json) separa os módulos locais e as fontes consultadas nos PRs. São 216 declarações locais com `#print axioms` em 25 módulos desta bancada. Lean 4.31.0. Apenas propext, Classical.choice e Quot.sound quando necessários. Três alertas de argumento redundante de simplificação e um de nome obsoleto em Diagonal. O recibo inclui as versões finais bem-sucedidas. As tentativas anteriores permanecem na bancada. A prévia Quick e a cópia de OResiduoEORelogio do PR não entram na contagem. O recibo registra os módulos, as fontes e as dependências locais principais. A reprodução usa o ambiente local, os objetos do kernel, os módulos da bancada anterior e o Mathlib já instalados. O ZIP é uma entrega local de fontes e evidências e não inclui as dependências binárias. Não houve reconstrução integral da v418, integração ao kernel ou publicação.

[OPEN] Próximo alvo para a CNF — construir, a partir de cada corte, representantes que preservem a união de todas as continuações, cobrando também sua descoberta e atualização. A nova implementação elimina igualdade certificada e inclusão de cláusulas entre irmãos. Falta controlar o que sobrevive a esses dois testes ao longo de qualquer caminho, ou substituir a representação. Obter só um número pequeno de representantes após uma enumeração exponencial não fecha o relógio.

# A inscrição do psibit e a prova do segundo salto

15 de dezembro de 2026 · Física / TGL · Candidata de bancada para revisão da v418

[INPUT] O operador indicou a pasta Fronteira_v418_15dez. Os três módulos de origem são Fronteira.lean, UmaTransicao.lean e PsibitFonte.lean. Usei as definições dessa pasta e trabalhei numa cópia separada das dependências. Não alterei os três originais.

**[REAL · Lean local] Construí o envio e a imagem do psibit. Para qualquer decisor da interface fornecida e qualquer polinômio positivo, o primeiro salto é realizável. A compatibilidade do retorno com o ponto fixo da fonte é equivalente à cota real da fita.** O teorema de equivalência está em ClockBridge.lean. [OPEN] Falta exibir um mesmo decisor de SAT e um mesmo limite polinomial que satisfaçam o segundo salto para toda fórmula.

## 1. De onde veio cada peça

| Módulo recebido | O que o enunciado permite concluir |
|---|---|
| [Fronteira](base/Fronteira.lean) | A luz fornece a invariância sob certificado. A reconstrução conserva existência. A simulação exige um medidor de tempo uniforme, chamado Watch. |
| [UmaTransicao](base/UmaTransicao.lean) | A fonte tem relógio um. O compromisso salto é exigido em dois índices, zero e um. O segundo índice é o teste de estabilidade. |
| [PsibitFonte](base/PsibitFonte.lean) | A aplicação diagonal é idempotente. O retorno ocorre em um ciclo da fonte em matrizes complexas 2 por 2. |

[ONTO] Na nomenclatura do operador, o referente fica e a diferença de passagem morre. Nesta construção a inscrição fica na diagonal e a marca de passagem sai da diagonal. A leitura da marca informa a fase do ciclo. A verdade da fórmula exige a interpretação pela máquina.

## 2. Um único psibit, em aritmética exata

[REAL] Em [Packet.lean](Packet.lean), seja \(w=\mathrm{codificaSoFormula}(f)\) a entrada oficial sem testemunha. O alfabeto já tem oito símbolos. Atribuí os dígitos de 0 a 7 na ordem tick, litT, litF, fimC, fimF, sep, um e zero. Escolhi a codificação

\[
 N([])=1,\quad N(c::w)=8N(w)+d(c),\qquad
 \rho_f=\begin{pmatrix}
 1/4+1/(4N)&1/4\\
 1/4&3/4-1/(4N)
 \end{pmatrix}.
\]

A matriz e a sua diagonal são positivas semidefinidas e têm traço um. O estado é construído somente da lista de símbolos. A leitura \(N=\lfloor(4\operatorname{Re}\rho_{00}-1)^{-1}\rfloor\) recupera o endereço, e divisões por oito reconstituem a fita antes e depois da projeção. A composição de envio e projeção é injetiva nas fórmulas. O valor 1/4 na entrada fora da diagonal é a marca inicial. Seu valor final é zero.

O comprimento \(L=|w|\) dá \(8^L\le N<2\cdot8^L\) e \(4N<2^{3L+3}\). É uma representação racional com tamanho linear em bits. O número de algarismos necessários cresce com a entrada. O teorema formal não atribui custo unitário à leitura de um real de precisão arbitrária.

**[REAL] Parede medida.** [Robust.lean](Robust.lean) prova que o mesmo número \(3/8\) aproxima a primeira entrada da diagonal com erro de no máximo \(1/5\) para toda fórmula desta codificação. Um leitor com apenas esse número perturbado teria que devolver verdadeiro para a fórmula vazia e falso para a fórmula com uma cláusula vazia. O resultado vale para esta representação e esta garantia de erro. A margem na razão de dois feixes, medida na rodada Vão, tem outro denominador e outro significado.

## 3. A leitura com erro de um quinto

[REAL] Construí em [Robust.lean](Robust.lean) e [Bank.lean](Bank.lean) uma segunda realização com três psibits por símbolo. Escolhi os estados racionais

\[
 \rho_0=\begin{pmatrix}1/4&5/12\\5/12&3/4\end{pmatrix},\qquad
 \rho_1=\begin{pmatrix}3/4&5/12\\5/12&1/4\end{pmatrix}.
\]

As duas matrizes e suas projeções têm traço um e são positivas semidefinidas. Uma aplicação simultânea de diagExpect em todos os componentes conserva a inscrição e apaga as marcas. A fonte paralela possui \(3L\) psibits e relógio abstrato um. Ela é distinta do psibit único da seção anterior.

| Entrada observada | Antes | Depois | Regra com erro absoluto até 1/5 |
|---|---|---|---|
| Parte real da primeira diagonal | 1/4 ou 3/4 | 1/4 ou 3/4 | Um acima de 1/2, zero abaixo. Folga mínima 1/20. |
| Parte real fora da diagonal | 5/12 | 0 | Fechado abaixo de 5/24, aberto acima. Folga mínima 1/120. |

O teorema read_valid recupera a fita inteira e o estágio, dado o alinhamento dos símbolos e as cotas de erro nas entradas. O teorema bank_checkpoint liga essa leitura à configuração da fita. A definição realize_bank exige a cota de tempo da máquina. O modelo trata de números recebidos com erro limitado. Não se pressupõe medir exatamente uma matriz por uma única observação física nem ler duas grandezas em uma só cópia do estado.

[DERIVED] Para diagonais simétricas \(1/2\pm x\) e marca real comum \(y\ge0\), a positividade exige \(x^2+y^2\le1/4\). Distinguir os dois níveis diagonais e os dois níveis de marca com erro adversarial \(e\) exige \(e<x\) e \(2e<y\). [REAL] Em [Scope.lean](Scope.lean), exact_envelope prova que existem tais parâmetros exatamente quando \(20e^2<1\), para \(e\ge0\). É uma região para essa família de leituras escalares. O valor \(1/5\) fica no interior. A identificação de uma taxa física única a partir dele segue em aberto.

## 4. Onde a fita cobra tempo

[REAL] Escreva \(F\) para passoDaFita, que mantém a configuração terminal, e \(s_f\) para a configuração inicial de um Solver \(g\). A interface Solver já inclui que \(g\) termina com a saída correta em cada entrada. Não supõe tempo polinomial. Fixe \(Q=q(L)>0\). Em [ClockBridge.lean](ClockBridge.lean), imageAt decodifica a fita do estado recebido. Se a marca está presente, devolve a configuração inicial. Se foi apagada, executa o passo da máquina \(Q\) vezes com parada absorvente.

\[
 Y(\rho_f)=s_f,\qquad Y(\mathrm{diagExpect}(\rho_f))=F^Q(s_f).
\]

Nenhum desses dois ramos recebe o valor de SAT, uma testemunha ou o tempo real de término. O ramo fechado **executa** um bloco de \(Q\) passos. O trabalho desse bloco não desaparece na função de imagem.

- **Antes, índice zero.** O primeiro salto é realizado por \(r=Q\) para qualquer polinômio positivo.
- **Depois, índice um.** A fonte já está fixa. A simulação pede que exista \(1\le r\le Q\) com \(F^{Q+r}(s_f)=F^Q(s_f)\). Como estamos na trajetória determinística de uma execução que termina, qualquer repetição anterior à parada seria impossível.
- **Teste equivalente.** Basta observar se a transição da máquina em \(F^Q(s_f)\) devolve none. A inspeção local evita simular um segundo bloco. É a proposição one_tag_suffices.

Portanto second_jump prova, para a imagem construída,

\[
 \mathrm{Jump}(g,q,f,1)\ \Longleftrightarrow\
 T_g(f)\le q(|w|).
\]

Em [Pulse.lean](Pulse.lean), pulse vale um quando a máquina tem próximo passo e zero na parada. Para esse observável com expoente inicial zero, Watch com alcance \(Q>0\) é equivalente a \(T_g(f)\le Q\). O indicador lê o controle presente. A dificuldade fica no prazo de sua queda. Para a recíproca geral usei a desigualdade de Adaptive.lean já conferida na rodada anterior.

[REAL] Para a mesma máquina \(g\), com o acoplamento dado, os seguintes critérios são equivalentes.

1. Existe polinômio uniforme que limita os passos efetivos de \(g\).
2. IALDUmaTransicao de \(g\) admite um habitante.
3. SimulacaoIALD de \(g\) admite um habitante.
4. Dado um certificado de luz, Triade de \(g\) admite um habitante.

Os teoremas são same_machine, three_views, timed_iff_watch e triad_exact. A luz e a reconstrução permanecem proposições com papéis próprios. O campo de simulação carrega o custo que distingue as máquinas.

**[REAL] Controle adversarial formal.** first_only prova que para o decisor exaustivo, qualquer polinômio positivo admite o primeiro salto para todas as fórmulas, mas há uma fórmula em que o segundo falha. O quantificador é sobre essa apresentação da máquina. O teorema não exclui outros decisores.

## 5. Próxima etapa e recibo

[OPEN] A próxima construção deve escolher uma máquina concreta e demonstrar que ela atinge a parada em prazo polinomial. Uma rota é atribuir a cada configuração um número inteiro de obrigações pendentes, calculado a partir de suas pilhas e controle, limitado inicialmente por um polinômio, com queda estrita em um número polinomial de transições enquanto houver trabalho. É preciso cobrar nesse número a criação e a reutilização dos resíduos das cláusulas. Usar o tempo restante como definição do número só transferiria a cota para outra premissa.

[REAL] Lean (version 4.31.0, x86_64-w64-windows-gnu, commit 68218e876d2a38b1985b8590fff244a83c321783, Release). Seis módulos novos, 54 teoremas e três definições adicionais auditadas por impressão de axiomas, 57 termos ao todo. Nenhum aviso ou prova admitida nos seis logs finais. Dependências lógicas dentro de Classical.choice, Quot.sound, propext. As três fontes indicadas foram verificadas contra seus recibos de compilação, logs e objetos locais. Os 17 módulos de base foram reutilizados por hash. Os arquivos-fonte dessas dependências estão incluídos no pacote para reprodução.

[REAL] O controle Python usou frações exatas. Verificou 256 combinações dos oito símbolos, duas fases e erros extremos independentes nos três bits e na marca. Recuperou 755485 símbolos em 29744 entradas sintéticas, com comprimento máximo de 258 símbolos e até 777 bits no inteiro 4N. A repetição reproduziu o JSON integralmente. Esses números medem a codificação e a leitura de dados, sem medições físicas ou aferição de tempo de SAT.

A conferência numérica pode ser repetida com Python padrão executando control.py. Para recompilar os módulos extraídos, use o ambiente do kernel TGL com as dependências TGLExt instaladas e a mesma versão Lean. O arquivo [REPRODUZIR.py](REPRODUZIR.py) confere hashes, prepara uma pasta nova, recompila na ordem declarada e compara a auditoria de axiomas e o controle Python.

~~~powershell
lake env python C:/caminho/REPRODUZIR.py
~~~

[Recibo local](RECIBO.json) · [Controle racional](CONTROL.json) · [Axiomas da equivalência](ClockBridge_1.log)

Candidata local. Nenhuma alteração do kernel canônico, dos três originais, do selo ou do PR. A conclusão sobre tempo polinomial para toda CNF permanece aberta.

# v418 · Decidir se existe Nome

15 de dezembro de 2026 · Física / TGL · Candidatura de bancada para revisão

**[REAL · Lean]** Há um leitor que decide a existência para toda CNF sem pedir a enumeração prévia da imagem de posto r. O teorema [route_correct](Route.lean) identifica seu bit com a satisfatibilidade do PR. A cota polinomial de trabalho estrutural cobre toda 2-CNF e toda família de janela logarítmica com expoente fixo. A escolha de duas ordens também tem custo contabilizado.

**[OPEN]** A cota polinomial universal falha para esse procedimento. [explicit_counterfamily](Route.lean) dá uma família de largura três, tamanho de fita polinomial e custo pelo menos exponencial no número de letras do núcleo. O limite é da representação explícita usada pelo algoritmo. P versus NP continua em aberto. A execução é local. Nenhum selo, gate, arquivo científico canônico ou PR foi modificado.

## A pergunta que o leitor responde

Uma leitura completa escolhe um valor para cada letra. Para responder se há Nome, basta que alguma escolha sirva. Ao retirar a letra i, juntam-se somente os fatores em que ela ocorre. A fronteira S reúne as outras letras desses fatores. Para cada chave s sobre S, conserva-se um bit.

    T(s) = satisfaz o grupo com i falso OU satisfaz o grupo com i verdadeiro

A tabela guarda uma continuação possível sem guardar todas as leituras que a produzem. O restante da fórmula independe de i. As cláusulas de entrada guardam uma única linha proibida. Uma tabela nova tem as linhas permitidas em dados, sem chamada adiada ao leitor anterior. Cláusulas vazias, literais repetidos, tautologias e fórmula vazia estão incluídos na semântica.

**[REAL]** [Local](Local.lean) verifica a construção da tabela. [Decide](Decide.lean) prova que a consulta após o passo equivale a existir um dos dois valores do pivô. A indução vale para toda ordem que cubra os índices. [Tape](Tape.lean) faz a passagem para palavras finitas. [Link](Link.lean) confere a igualdade com `decideSAT` e o comprimento exato da codificação do PR.

## O resultado conjunto com o PR

**[REAL]** [maximum_pivot_separation](Latest.lean) compara a mesma instância, incluindo a ordem dos literais. Para n elos, use x₀ e ¬xₙ e, para i de 0 a n−1, as cláusulas seguintes.

    ¬xᵢ ∨ aᵢ ∨ xᵢ₊₁
    ¬xᵢ ∨ bᵢ ∨ xᵢ₊₁

Na numeração original, xᵢ tem índice i e as laterais ocupam n+1+2i e n+2+2i. Na entrada do teste, cada índice j passa a 3n−j. Isso põe o eixo no posto máximo dos dois pais. A ordem original também foi testada e fica estável para n positivo. A lei nova do PR torna a ordem parte do custo.

* **Fecho do PR.** Na rodada n+1, com largura completa 2(3n+1), há pelo menos 2ⁿ cláusulas distintas. Elas escolhem uma letra positiva de cada par. [Chain.exponential e actual_round](latestChain/Chain.lean) mostram que nem a cobertura de todas por subcláusulas implicadas permite um livro explícito menor. O enunciado é sobre o livro que precisa cobrir essa rodada. A cadeia tem letras puras e admite decisão imediata por outras vias.
* **Decisão local.** A reflexão das letras preserva o bit e dá uma ordem com fronteira máxima dois, no máximo 10n+1 chaves e reserva local até (6n+4)(30n+9)² para a fase de leitura sobre os 3n+1 índices ativos. [Reflect](Reflect.lean) e [Narrow](Narrow.lean) provam a construção. [Transfer](Transfer.lean) liga essa conta à entrada renumerada e ao leitor que considera os postos excedentes da fita.
* **Escolha prévia.** [forecast e min_volume](Plan.lean) calculam a quantidade exata de chaves K de cada uma das duas direções só com as listas de índices. A potência é um inteiro em binário. A ordem selecionada é a única executada com tabelas. A previsão minimiza K entre as duas direções consideradas. A ordem de grau mínimo do Python é uma medição adicional.

| Elos | Fecho com pivô máximo, linhas distintas | Das quais escolhas mínimas | K decrescente, previsto | K crescente, executado | K com postos excedentes |
|---:|---:|---:|---:|---:|---:|
| 8 | 784 | 256 | 305.831 | 81 | 924 |
| 14 | 49.180 | 16.384 | 1.252.698.791 | 141 | 2.622 |
| 32 | sem medição | sem medição | 86.084.805.677.311.240.871 | 321 | sem medição |

Fontes de bancada [Lean nos postos ativos](Execute_1.log), [Lean na fita completa](Padded_1.log), [controle da resolução](latestChain/check.json) e [ordens comparadas](paired/RESULTADO.md). A linha de 14 elos tem 43 letras ativas. A fita usa 2.526 símbolos. O agendamento conservador considera 2.524 índices. Os 2.481 índices excedentes custam uma chave cada. A forma geral verificada é K ≤ 10n+1 + (M−(3n+1)), com M igual ao comprimento da fita menos dois. A reserva [planned_chain](Transfer.lean) inclui as duas previsões. A coluna K decrescente registra uma previsão verificada estruturalmente, sem materializar a tabela bilionária. Cláusulas, chaves e transições de máquina são unidades diferentes.

## Onde a cota fecha

Seja M a soma de uma unidade por cláusula e j+1 unidades por literal de índice j. [encoding_size](Link.lean) dá comprimento de fita M+2. Para uma ordem de s postos, escreva wᵢ para o número de vizinhas vivas no passo i, W para o máximo e K para a soma de 2 elevado a wᵢ.

**[REAL · Lean]** [Charge](Charge.lean) e [Plan](Plan.lean) verificam K ≤ s·2ᵂ e a reserva para as duas previsões e a fase de tabelas, com k um teto para o menor K das direções.

    B(M,k) = 2M(1+2M)² + (2M+2)(1+2M+2k)²

O primeiro termo reserva as comparações de índices por varreduras quadráticas dos escopos nas duas previsões. O segundo cobre o contador de configuração, geração local, sondagens de fatores e comparações de linhas inteiras, inclusive uma reserva para os dois sinais e chaves rejeitadas. Cada unidade é estrutural. O custo da comparação de uma palavra, a aritmética dos inteiros, a movimentação de fitas e a tradução para TM2 ainda exigem refinamento para uma prova de tempo no modelo da máquina.

**[REAL · Lean]** [Window](Window.lean) e [log_window_on_pr](Latest.lean) usam diretamente a condição `janelaC w` do PR. Se as posições de quaisquer dois literais da mesma cláusula distam menos de w, a eliminação decrescente conserva essa propriedade e deixa no máximo w−1 vizinhas, com subtração em naturais. Assim K ≤ M·2^(w−1). Se 2^(w−1) ≤ (M+1)^a para um a fixo na família, basta k=M(M+1)^a em B. Escolher a separadamente por instância perderia a uniformidade.

**[REAL · Lean]** O ramo binário de [Route](Route.lean) usa resolução deduplicada. Para Q=M+(2M+1)², `binary_work` limita cada rodada a M·Q² candidatos e o prazo a Q+1. A reserva binária conta candidatos. A triagem acrescenta (M+1)². [Multiplicity](latestCost/Multiplicity.lean) também reduz de 4w para 2w a largura suficiente para a resolução em janela. Nesse ramo alternativo um catálogo com m+v(2w+1)^(2w) linhas cobre a entrada de m cláusulas em v postos. [Detalhes e escopo](latestCost/RESULTADO.md).

## Onde reaparece o exponencial

**[REAL · Lean]** Em [Three](Three.lean), para cada i≠j abaixo de n, acrescente à cláusula ¬xᵢ ∨ xⱼ a letra de índice n, afirmada se i=0 e negada nos demais casos. Há n(n−1) triplas e M ≤ n²(3n+2). Todas admitem a leitura nula. As n letras originais formam um grafo completo. [all_orders](AllOrders.lean) prova que, mesmo começando por outros índices, a primeira eliminação relevante tem pelo menos n−1 vizinhas e gera ao menos 2^(n−1) chaves. O ramo binário é inaplicável às triplas. [explicit_counterfamily](Route.lean) reúne essas informações no leitor efetivo.

**[DERIVED]** Logo a simples troca de ordem, inclusive por uma ordem ótima, não basta para universalizar essas tabelas explícitas. Provar que este contador cresce sem cota polinomial na entrada não dá um limite inferior para outros algoritmos de SAT. Um novo leitor pode descartar fatores constantes ou reconhecer implicações sem materializar a tabela. A etapa científica seguinte é construir uma representação compacta fechada sob conjunção e eliminação existencial e cobrar seu reconhecimento, suas transformações e a consulta final em toda entrada.

## Controles e evolução do PR

**[REAL]** [Bancada Python](sweep/RESULTADO.md) com 1.322 fórmulas e 42.857 palavras de controle, 678 SAT, 644 UNSAT e zero divergências. As duas instâncias impossíveis com 18 letras, antes com 262.144 tentativas globais, consumiram 255 e 2.815 chaves, 510 e 5.630 testes de pivô, respectivamente. Houve ainda 171 inspeções de grau em cada uma. Para 1.024 letras, as duas famílias consumiram 16.351 e 260.351 chaves, com 524.800 inspeções de grau. A janela de 1.024 letras e w=10 usou 520.191 chaves [nos controles SAT e UNSAT](paired/check.json). Essa comparação conta operações de naturezas diferentes. Nenhum fator de aceleração de relógio é inferido.

**[REAL]** O [PR nº 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1) foi revisto pelo inventário de 132 commits e 437 arquivos, sem comentários nem revisões na consulta. [Primeiro recorte](pr/PR.json), [mudança do pivô e oficinas](PR2.json) e [última revisão consultada](PR3.json). A última mudança afetou quatro recibos de memória. Os oito fontes matemáticos deste teste foram conferidos por identificador Git e SHA-256 [no manifesto](head/sources.json). Os quatro grupos da [verificação das oficinas](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/49524150251) passaram após a correção do filtro de comentários. Os resultados das verificações anteriores permanecem nos recibos, inclusive falhas intermediárias.

* O fecho inteiro não corta em largura 2v. O prazo conta sucessões até estabilizar a pertinência. A exigência atual de sinais opostos e índice máximo em ambos os pais invalida o uso anterior das unitárias positivas como exemplo de explosão.
* O [tetraedro ímpar do PR](head/OTerceiroLadoNaoFecha.lean) é impossível e nunca escreve a vazia na largura três. Largura de cláusula e janela de índices são hipóteses diferentes.
* Na fórmula binária (y ∨ ¬x) ∧ (¬y ∨ x), a pertinência estabiliza em três linhas distintas já na primeira rodada. A lista bruta, se executada até a rodada 28, tem pelo menos 2^(2^26) entradas pelo teorema [at_deadline](latestCost/Multiplicity.lean). A deduplicação a cada rodada preserva a decisão. As pastas `pr`, `limits` e [Joint](Joint.lean) conservam a análise histórica anterior ao pivô máximo e não entram na contagem atual.

## Auditoria e reprodução local

**[REAL]** Lean 4.31.0. Foram auditados 256 nomes de teoremas distintos, 77 do agregado do PR e 179 locais. Cada declaração foi consultada por `#print axioms`. A união dos axiomas está contida em propext, Classical.choice e Quot.sound. Nenhuma dependência de sorryAx nos logs finais. As seis baterias Python foram repetidas em processos novos [com resultados conferidos](replay.json). As declarações auxiliares repetidas, os controles Std alternativos e a análise histórica ficam fora dessa soma. Este relatório descreve uma bancada local e não equivale a selo de produção.

O [recibo](RECIBO.json) fixa hashes, versão, dependências e ordem dos módulos. Na instalação local da IALD, gere o agregado com `python -B head/combine.py`, compile cada módulo de subpasta com o `build.py` da pasta, e os módulos da raiz com `python -B build.py Nome`. Para Latest e Route use `python -B build_final.py Nome`. Os auxiliares consultam a configuração Lean já existente da bancada. O pacote inclui fontes, scripts e evidências, sem binários da cadeia Mathlib ou materiais canônicos completos. As consultas de axiomas verificam os enunciados Lean. A correspondência entre o programa Python, o contador estrutural e os passos de uma máquina física continua com os limites indicados acima.

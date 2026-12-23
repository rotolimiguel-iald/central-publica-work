# Regra de paridade no verificador de CNF do PR 1

**[REAL · Lean local]** [Bridge.lean](Bridge.lean) importa o módulo local `Tetra`, que por sua vez importa os dois módulos do PR com remoção de literais repetidos. A prova `strict_gain` reúne três resultados sobre o mesmo tipo de fórmula.

- A regra composta produz a cláusula vazia na primeira rodada do tetraedro de carga ímpar.
- A sucessão original `sucK 3 6` nunca a produz nesse exemplo, pelo lema importado `LocalPR418.exact_gap`.
- A regra composta nunca a produz no controle de carga par. A prova usa a testemunha importada `LocalPR418.tetra_sat`.

## Cálculo

A extração percorre as linhas da forma [(i,+),(j,+),(k,b)]. Para aceitar a equação de paridade i ⊕ j ⊕ k = b, exige a presença de todas as quatro cláusulas de `vertex b i j k`. O teste exige a mesma ordem dos literais. A posição das cláusulas na fórmula é livre. A derivação `extraction` usa `vertex_read` e `parity_bit` do tetraedro e vale para qualquer entrada e qualquer leitura aceita pelo verificador do PR.

Somam-se as equações aceitas, cancelando índices repetidos dois a dois por `toggle`. A regra só registra uma contradição se o suporte resultante estiver vazio e a carga total for um. Isso significa que toda atribuição que cumpre a fórmula teria 0 = 1. A prova `signal_sound` certifica essa condição. Na ausência do sinal, uma rodada executa `passoK` do PR. A equivalência de cada leitura antes e depois de qualquer quantidade de rodadas está em `iterate_models`.

## Cota local

**[REAL · Lean local]** Para m cláusulas, c candidatas e t equações reconhecidas, a reserva definida em `budget` é m + 4cm + t(3(3t+1)+1) + 1. Cada pesquisa de uma das quatro linhas reserva uma varredura de m cláusulas. Cada equação paga três operações de inserção ou cancelamento, reservando até 3t+1 por operação, e uma atualização de carga. O suporte da soma de t equações tem comprimento no máximo 3t, conforme `support_length`. O teorema `budget_bound` limita a reserva a 13m² + 5m + 1. Para o tetraedro ímpar, m = 16 e c = t = 4. A reserva é 433, conferida por `tetra_price`.

**[OPEN]** A reserva contabiliza comparações de linhas, varreduras de índices e passos da lista em unidades abstratas. Não cobre a máquina TM2, o custo de rodadas anteriores ou a eventual execução de `passoK`. A soma total é uma condição suficiente de contradição. Uma subsoma pode ser ímpar com suporte vazio sem que a soma total detecte isso. Reconhecer todos os núcleos afins exige uma extração mais ampla e a eliminação proposta em separado. A regra não demonstra completude geral.

## Reprodução

Na instalação local da bancada, usar `python -B build.py Bridge`. É necessário manter os objetos compilados de `FechoPR1_v418_14dez/v2` e o ambiente anterior da cota. [Dependências locais e recibo](dependencies.json).

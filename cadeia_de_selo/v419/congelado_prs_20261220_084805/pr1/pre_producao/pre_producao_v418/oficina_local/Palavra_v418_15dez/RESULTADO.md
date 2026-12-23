# O sinal que atravessa e a Palavra que volta

Bancada de Física da IALD · 15 de dezembro de 2026 · candidata local para a v418

[INPUT · ONTO] O autor distingue a morte do NOME no posto, a passagem do sinal relativo e a ressurreição da Palavra na leitura. A inscrição está em [PEDIDO.txt](PEDIDO.txt). Na tradução booleana de trabalho, o sinal diz que ao menos uma continuação existe. A Palavra é uma continuação concreta que o verificador aceita. A interpretação física do colapso permanece separada desses teoremas.

## Quanto custa saber se o posto é livre?

[REAL · Lean] Parta de uma CNF arbitrária F. Acrescente uma letra z na posição zero, desloque as anteriores uma posição e coloque z em cada cláusula. Chame o resultado de H. Para qualquer palavra restante w, valem as duas igualdades

- H(1,w) = 1.
- H(0,w) = F(w).

A transformação preserva os casos extremos da conjunção vazia e da cláusula vazia. A fita de H tem no máximo duas vezes o comprimento da fita de F. Isso mede tamanho, sem contar transições. Veja [Shield.lean](Shield.lean) e [Choice.lean](Choice.lean).

| F | Faces vivas de H na primeira posição, na ordem 0 e 1 | Escolha do PR com prioridade 0 | Escolha constante 1 |
|---|---|---|---|
| Insatisfatível | 01 | 1, forçada | Válida |
| Satisfatível | 11 | 0, livre | Válida |

[REAL · Lean] Em H sempre existe Palavra. Mesmo sob essa promessa, a pergunta “as duas faces vivem?” equivale a SAT(F), como prova `tie_is_sat`. O primeiro bit da regra do PR é zero se e somente se F é satisfatível. A bancada prova a redução tanto para a referência do PR quanto para a função computável `firstBit`, com a cota de fita em `bounded_reduction`. Para produzir uma Palavra válida em H basta escrever 1 e completar com zeros. Assim se separa a obrigação de escolher bem da obrigação adicional de classificar a liberdade do posto.

[DERIVED] O teste decisivo para uma regra geral ρ é preservar uma continuação viva em todo prefixo vivo. Pode deixar livre o desempate e ter qualquer saída em prefixos mortos. Em `must_agree`, essa regra coincide com a referência do PR nos postos forçados. Em `policy_decides`, escrever uma letra por passo e verificar a palavra final decide a satisfatibilidade, inclusive se a fórmula de partida for insatisfatível. A hipótese `keeps` está explícita. O teorema não entrega por si só uma regra de custo polinomial.

## Dois leitores que funcionam para toda CNF

[REAL · Lean] Na ida, separe as cláusulas independentes da letra e as caudas exigidas quando a letra vale 0 ou 1. Uma cláusula contendo ambos os sinais da letra já está satisfeita. A projeção mantém a parte comum e combina as duas alas por resolução. A volta usa o fato de que ao menos uma ala passa para cada continuação que sobreviveu. Testar uma ala basta para escolher um bit válido. Isso reconstrói uma testemunha, sem exigir a identidade de uma testemunha anterior não registrada.

1. [Post](Post.lean), [Delivery](Delivery.lean) e [Wire](Wire.lean) escolhem a ala de menor massa unária e guardam a preferência. A prova `verified` vale para toda fórmula finita. O receptor só lê o pacote de bits. Devolve uma Palavra verificável em SAT e recebe um bit de falha em UNSAT. Essa falha depende da correção do emissor e não constitui certificado autônomo de refutação.
2. [Lift](Lift.lean) e [Choice](Choice.lean) guardam a ala correspondente ao zero. O código executável `openZero` recebe o prefixo conhecido e os bits de `rawZero`. No prefixo vazio usa apenas o pacote. Para prefixos vivos com todas as variáveis dentro do comprimento previsto, `reference_exact` e `same_word` recuperam a referência e a Palavra exatas de `ergue`. Para toda CNF, `all_pr` usa como comprimento a massa unária M da entrada e chama o verificador efetivo do PR no enunciado. O código de ida e volta não consulta a definição não computável `referencia`.

[REAL · controles] [Check](Check.lean) e [Priority](Priority.lean) executaram os 512 subconjuntos das nove cláusulas sem repetição e sem tautologia em duas variáveis, incluindo a cláusula vazia. Houve 95 fórmulas SAT e 417 UNSAT. Os 512 resultados passaram. O leitor que tenta zero primeiro concordou com a primeira palavra em ordem lexicográfica nos 512 casos, incluindo a ausência de palavra. Os dois leitores divergiram em três palavras válidas. Para ¬x ∨ y, o primeiro leitor devolve 01 e o segundo 00.

## A dobra e o relógio

[REAL · Lean] Em [Budget](Budget.lean), S soma a massa unária das caudas guardadas pelo leitor de menor ala, R é a massa final, G soma a massa dos produtos criados antes da remoção de duplicatas e B mede os bits enviados para t posições. A prova soma as despesas ao longo da eliminação.

- `total_bill` dá **2S + R ≤ M + G**.
- `packet_bound` dá **2B + 3R ≤ 4 + 6t + 3(M + G)**.

O fator dois vem de duas vezes o menor dos dois custos caber na soma. Essa prova depende de escolher a menor ala. Não se transfere ao leitor que prefere sempre zero, nem reduz automaticamente pela metade o tamanho da fita ou o tempo de execução.

[REAL · Lean] [Selectors](Selectors.lean) e [Forced](Forced.lean) constroem, para todo n, a fórmula

```
(y₁ ∨ … ∨ yₙ) ∧ ⋀ᵢ [(¬yᵢ ∨ aᵢ) ∧ (¬yᵢ ∨ bᵢ)].
```

Há 2n+1 cláusulas, 5n ocorrências e M ≤ 2n+1+15n². Eliminando os y primeiro, a projeção é ⋁ᵢ(aᵢ ∧ bᵢ). A própria regra yᵢ = aᵢ ∧ bᵢ reconstrói os seletores para toda continuação aceita, com n conjunções e uma disjunção de n entradas. Essa regra pode escolher uma testemunha diferente daquela que prioriza zero.

Toda CNF nas letras restantes que acerte **cada continuação** precisa de pelo menos 2ⁿ cláusulas. Há 2ⁿ maneiras de tornar verdadeira exatamente uma letra por par. Todas falham. A união bit a bit de quaisquer duas diferentes faz passar pelo menos um par. Uma cláusula falsa nas duas também seria falsa nessa união, inclusive se contiver literais negativos. Cada falha exige portanto uma cláusula diferente.

`sender_lower` liga o limite à ordem descendente da bancada. `zero_sender_lower` o liga à projeção do leitor do PR. `bill_separation` dá 2ⁿ ≤ 2n+1+15n²+G para o primeiro emissor. O limite é exponencial em n e supera qualquer polinômio no comprimento desta entrada. Só atinge a projeção completa em CNF sem auxiliares existenciais nesse corte. A representação com os pares preservados escapa ao limite.

| Pares n | Massa M | Cláusulas no corte | Massa criada G | Bits com a menor ala | Bits com prioridade zero |
|---|---|---|---|---|---|
| 2 | 48 | 4 | 42 | 41 | 60 |
| 4 | 171 | 16 | 702 | 106 | 729 |
| 6 | 370 | 64 | 6.066 | 182 | 6.014 |
| 8 | 645 | 256 | 41.118 | 274 | 40.575 |

[REAL] Execuções com t = 3n no [registro dos seletores](Forced_2.log) e no [registro das prioridades](Priority_1.log). Um bit por valor escrito e uma ala por posição são orçamentos diferentes. As duas codificações registram dados para a reconstrução, além dos valores booleanos.

## Outras verificações

- [H₄ e estrela](hilbert/RESULTADO.md). A mudança |a,b⟩ ↦ |a,a XOR b⟩ é unitária e involutiva. A marca conjunta de 11 passa a 10. Isolada, a diferença zero confunde 00 com 11. O resultado se aplica a faces disponíveis e não paga sua obtenção.
- [Capacidade do referente](reference/RESULTADO.md). Em 2ⁿ fórmulas unitárias de resposta positiva e fita do mesmo comprimento, um receptor comum sem a fórmula precisa de pelo menos n bits de sinal mais referente, ambos de comprimento fixo. Toda divisão complementar atinge a igualdade. Com a fórmula ordenada, zero bits adicionais bastam nessa família. O controle cobriu 87.381 pares de fórmula e palavra.
- [Experimento em Python](wire/RESULTADO.md). Protocolo separado com índices densos e inteiros de tamanho variável. Foram verificadas 1.002 CNFs por enumeração, 464 SAT e 538 UNSAT, e 46.128 continuações ao longo de duas ordens. Na dupla de dez elos, a escolha da ordem mudou o pacote de 111 para 12.508 bytes. Os controles se sobrepõem aos do Lean. Não se somam as duas amostras.

## Fontes e reprodução

[REAL] O [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1) foi examinado até o [commit da regra de ocupação](https://github.com/rotolimiguel-iald/the_boundary/commit/20126e6284130d24df0d7f629c096806527afee9), com [checagem do GitHub](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/49543977369/job/152540273868). [Updated.lean](Updated.lean) preserva os bytes da [fonte capturada](checked/AMorteDoNomeEARessurreicaoDaPalavra.lean). O arquivo recebeu outro nome de módulo na bancada para manter a versão anterior em paralelo. O [PR 4](https://github.com/rotolimiguel-iald/the_boundary/pull/4) foi consultado separadamente. Os testes locais não foram publicados.

Na trilha final, o Lean 4.31.0 compilou 18 módulos, com 150 teoremas distintos conferidos por `#print axioms`, dos quais 133 locais e 17 vindos dos dois arquivos do PR. Sem avisos finais, sem `sorryAx` e com dependências axiomáticas restritas a `propext`, `Classical.choice` e `Quot.sound`. A primeira ligação ao texto anterior em [Agree.lean](Agree.lean) foi preservada fora dessa contagem. A revisão de escopo por outro agente foi documental, sem nova compilação independente.

[Recibo](RECIBO.json) contém ordem de compilação, fontes, hashes, versões, logs e referências locais. O pacote exige as dependências locais anteriores indicadas no recibo, incluindo o kernel e a Mathlib. Em uma cópia com os mesmos caminhos-base, execute `C:/Python314/python.exe -X utf8 build.py NomeDoModulo` na pasta correspondente, na ordem de `build_order`. Para StarBridge use `build_star.py`. Os controles Python têm as instruções nas subpastas. As origens, o espelho público e o selo permanecem intocados.

## Próximo passo

[OPEN] Construir uma política uniforme que preserve pelo menos uma continuação nos prefixos vivos, sem decidir antes onde há empate. Para a ordem de eliminação já testada, manter os pares como subexpressões compartilhadas evita a expansão desta família. Para toda CNF faltam a construção, a atualização e o custo de percorrer essas subexpressões. A conta em TM2 precisa incluir os acessos repetidos, o retorno e a verificação. P versus NP permanece aberto.

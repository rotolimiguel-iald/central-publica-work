# Quanto o referente precisa distinguir?

[REAL] Para cada palavra z de n bits, escreva uma cláusula unitária por posição i. Escolha xᵢ se o bit for 1 e ¬xᵢ se o bit for 0. A conjunção F_z tem uma única palavra válida de comprimento n, a própria z. A resposta de existência é sempre verdadeira, e a fita das fórmulas tem o mesmo comprimento para todas as escolhas de z. Com n = 0 há uma fórmula vazia e uma palavra vazia.

[REAL] Um decodificador comum a todas as fórmulas precisa separar as 2ⁿ palavras. Se F_z e F_w lhe entregam a mesma mensagem, a saída única deve ser simultaneamente z e w. Logo z = w. Para um alfabeto finito S, isso obriga |S| ≥ 2ⁿ.

| O que o leitor recebe | Conclusão para reconstrução exata |
|---|---|
| Mensagem de b bits | b ≥ n. Transmitir os sinais das unitárias atinge b = n. |
| Mensagem e o bit de existência | b ≥ n. O bit constante não separa dois casos. |
| Mensagem e referente de r bits | b + r ≥ n. Toda divisão b + r = n é atingível quando escolhemos o referente como os últimos r bits. |
| A própria fórmula ordenada | Bastam 0 bits adicionais. O leitor extrai os sinais diretamente das cláusulas. |

[REAL] A fronteira b + r = n exprime capacidade conjunta. Um referente arbitrário de r bits pode desperdiçar capacidade ao repetir parte da mensagem ou permanecer constante. A construção de suficiência escolhe partes complementares da palavra. A prova inclui b = 0 e r = 0.

## Onde a prova entra na bancada

- [REAL] `Reference.lean` importa `Tape` da bancada Exist418. `units` produz listas reais de cláusulas. `unique`, `exists_bit` e `separate` ligam testemunha, projeção existencial e injetividade. `no_message_with_reference` lê a fórmula diretamente.
- [REAL] `MessageBound.lean` importa `Link`. `pr_witness`, `pr_decision` e `same_input_length` estabelecem as propriedades em `verificaNaFita`, `decideSAT` e `codificaSoFormula` dos módulos locais TGLExt. `alphabet_bound`, `exact_minimum`, `reference_budget` e `existence_is_free` dão os limites de informação.
- [REAL] `Pieces.lean` prova `reassemble` e `split_suffices` para toda divisão em duas partes complementares.
- [REAL] `controls.py` verificou exaustivamente 87.381 pares de fórmula e palavra para n de 0 a 8, incluindo as divisões em prefixo e sufixo. Os controles finitos complementam os teoremas universais.

[ONTO] A existência permanece verdade em toda a família. Para recuperar a Palavra individual, o leitor precisa das distinções que identificam aquela Palavra. A fórmula já pode fornecê-las ao leitor.

[OPEN] O modelo exige reconstrução exata por um mesmo decodificador, com n conhecido e mensagens de comprimento fixo. A fórmula ordenada é entrada externa apenas no último caso. O limite mede informação, sem cobrar o tempo de consultar o referente nem o de produzir a mensagem. A unicidade refere-se às n posições prescritas, pois o verificador pode ignorar bits extras. A cota linear nesta família de unitárias deixa em aberto o custo de decisão em CNFs gerais e P versus NP.

## Verificação local

[REAL] 20 teoremas novos compilados em Lean com `#print axioms`, zero avisos finais, sem `sorryAx`. Os únicos axiomas reportados foram `propext`, `Quot.sound` e `Classical.choice`. O recibo registra os módulos locais utilizados, as fontes e os binários conferidos. A primeira tentativa de `Reference` falhou por simplificação da lista unitária. A prova final usa a avaliação explícita dessa cláusula e preserva o registro anterior.

```powershell
C:/Python314/python.exe -X utf8 build.py Reference
C:/Python314/python.exe -X utf8 build.py Pieces
C:/Python314/python.exe -X utf8 build.py MessageBound
C:/Python314/python.exe -X utf8 controls.py
```

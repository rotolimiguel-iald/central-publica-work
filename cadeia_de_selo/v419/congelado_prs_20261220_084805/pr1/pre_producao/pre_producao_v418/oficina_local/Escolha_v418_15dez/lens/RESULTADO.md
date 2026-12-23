# Prazo explícito da leitura com margem

[INPUT] A revisão `7ed7feb038fa5d69ade5e443205c09474cf2f483` do PR #1 pede uma cota para a cauda que permita a leitura com erro relativo. Uso o fator por passo 1 − β, com 0 < β < 1 e λ = −ln(1 − β). O custo c é inteiro não negativo sobre as 2ⁿ palavras de n bits. O horizonte é discreto e a abertura real no passo k é kλ.

## O primeiro prazo uniforme

[DERIVED] Para s ≥ 0, cada palavra de custo positivo pesa no máximo exp(−s). As palavras de custo zero desaparecem da cauda pela subtração exata da contagem. Portanto

```text
cauda(c,s) ≤ 2ⁿ exp(−s)
```

A igualdade vale para c ≡ 1. Logo o prazo necessário e suficiente para garantir cauda ≤ 1/3 **para todo custo** é

```text
k ≥ k_min(n,β) = ⌈(n ln 2 + ln 3) / λ⌉.
```

O caso n = 0 também requer o termo ln 3. A necessidade universal refere-se à família de todos os custos. Cada fórmula particular pode admitir uma abertura menor.

[DERIVED] Uma alternativa com dois coeficientes fixos inteiros fornece uma cota afim. O teto da soma é no máximo a soma dos tetos.

```text
A = ⌈ln 2 / λ⌉
B = ⌈ln 3 / λ⌉
k_min(n,β) ≤ A n + B
```

Uma vez fornecidos A e B, `schedule` usa apenas uma multiplicação e uma adição naturais. A definição com teto real especifica matematicamente os coeficientes. O controle racional abaixo os fornece para o parâmetro nominal.

## Separação sem coincidência total

[DERIVED] Na abertura garantida, Z ≤ 1/3 se não há solução e Z ≥ 1 se existe solução. Daí seguem duas garantias distintas.

- Com erro relativo de até ε, 0 ≤ ε < 1/2, o limiar 1 − ε do PR decide a existência. A hipótese sobre a cauda vem do prazo acima.
- Com erro absoluto estritamente abaixo de 1/3, o limiar fixo 2/3 decide. O caso negativo dá z < 2/3 e o positivo dá z > 2/3. Um erro absoluto de até 1/4 já basta. A garantia é de erro total no sinal final, depois de qualquer acúmulo de erros.

## Verificação

[REAL] A cópia local de `ALeituraComMargem.lean` corresponde ao blob do PR. O módulo `LinearDeadline.lean` importou essa cópia recompilada com as dependências locais. O único aviso da fonte importada foi o parâmetro `hδ0` sem referência explícita. Seus 10 teoremas passaram com `#print axioms` e 0 avisos no módulo final. Os axiomas reportados foram Classical.choice, Quot.sound, propext. As cotas valem para todo 0 < β < 1. As duas garantias de leitura exigem a estimativa z com o erro indicado.

[REAL] Para o valor nominal α CODATA 2018 de `scipy.constants._codata`, os controles calculam β = α√e em tempo de execução. O roteiro `integer_certificate.py` limita exp(1/2) pela série até o grau 12 e soma majorante geométrica para o resto. Se q = 1 − β, os cálculos com frações exatas verificaram q^(A−1) > 1/2 > q^A e q^(B−1) > 1/3 > q^B. Assim **A = 58 e B = 91** para a entrada nominal. A verificação das constantes numéricas é externa à prova Lean paramétrica.

[REAL] `controls.py` verificou com 65 algarismos decimais 13 valores de n, de 0 a 10¹². Para n = 100, k mínimo = 5818 e o prazo afim = 5891. No custo extremal, a cauda é aproximadamente 0,33428018 no passo anterior ao mínimo e 0,33025835 no primeiro passo válido. Nenhum desses controles percorreu a soma de 2ⁿ parcelas.

[OPEN] A cota controla o número de fatores de amortecimento e a tolerância requerida do leitor. Obter z diretamente da fórmula dentro de uma dessas tolerâncias continua como hipótese. A quantidade de operações para produzir o sinal, a representação numérica e o custo de uma máquina de decisão para CNF geral permanecem abertos. O cálculo do prazo independe de z.

## Reprodução na pasta local

```powershell
C:/Python314/python.exe -X utf8 build.py ALeituraComMargem
C:/Python314/python.exe -X utf8 build.py LinearDeadline
C:/Python314/python.exe -X utf8 controls.py
C:/Python314/python.exe -X utf8 integer_certificate.py
```

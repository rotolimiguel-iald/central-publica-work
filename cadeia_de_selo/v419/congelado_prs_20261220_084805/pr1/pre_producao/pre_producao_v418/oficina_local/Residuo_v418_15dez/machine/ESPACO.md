# Espaço nas cinco pilhas da máquina exaustiva

[REAL] Para qualquer palavra w de L símbolos, em todo passo k com `trace w k = some c`, a configuração c guarda no máximo 2L + 1 símbolos na soma das pilhas de entrada, entrada invertida, esquerda, direita e saída. Vale até para entradas malformadas. O teorema `reaches_double` também dá uma configuração com exatamente 2L símbolos em até L + 1 passos.

[DERIVED] O pico de espaço nas cinco pilhas é linear em L. O relógio e o espaço medem coisas diferentes. Para fórmulas insatisfatíveis, a prova complementar em `ActualSteps.lean` exige ao menos 2^L transições dessa mesma máquina.

## Invariante de `Space.lean`

Durante a inicialização, soma-se o tamanho restante da entrada ao tamanho do contador bipartido. Essa soma fica em L ou abaixo. Depois da inicialização, o contador sozinho continua limitado por L.

A entrada e sua reversão juntas usam no máximo L símbolos, com tolerância de uma célula se o primeiro símbolo for `tick` e o controle estiver em `vol` ou `lit`. A tolerância cobre o `push` padrão de `tiq` na entrada vazia. Ao reencontrar `lit`, esse símbolo inicial é descartado. A saída só ganha um bit quando a máquina para, fora dos estados que têm a tolerância.

A prova usa o passo TM2 do Mathlib. O limite conta símbolos nos instantes entre passos TM2, excluindo o controle finito e os registradores. O armazenamento do histórico inteiro e a RAM do Lean estão fora dessa medida.

## Reprodução

Nesta pasta, execute `C:/Python314/python.exe -B -X utf8 build.py Space`. O recibo `space_dependencies.json` fixa o log final, o fonte, os principais módulos locais reutilizados e o recorte do PR. Nenhuma dependência foi reconstruída nesta etapa.

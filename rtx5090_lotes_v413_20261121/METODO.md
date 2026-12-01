# Ensaio de lotes v413 na RTX 5090

O objetivo é localizar a perda de tempo observada em 20 variáveis e verificar se a contagem exata se beneficia de lotes. A fonte de cada fórmula será identificada antes da medição.

Cada braço recebe as mesmas fórmulas, na mesma ordem dentro de cada par. A soma ponderada A usa o relógio da v413 e aritmética FP64. O contador B devolve 4K em aritmética inteira. O verificador independente exige a tolerância do leitor, a contagem decodificada exata e a rejeição de uma alteração de quatro unidades.

Serão comparados 20, 22 e 24 variáveis, com lotes de 1, 4 e 8 fórmulas. Para cada configuração haverá 3 aquecimentos e 20 pares, dez AB e dez BA, com ordem sorteada por semente fixada. Todas as fórmulas disponíveis de cada tamanho entram na carga. Quando necessário, o corpus inteiro será repetido para completar os lotes. As repetições serão declaradas e representam reutilização de casos conhecidos.

A configuração adicional de oito repetições do cálculo com os dados residentes na GPU mede o custo de reutilização. Seus resultados têm esse alcance. O resultado principal é o tempo completo de uma execução por fórmula.

O relógio do host inclui preparo da tabela de pesos, validação das máscaras, envio, cálculo, retorno e sincronização. Eventos CUDA medem envio, kernels e retorno. O tempo que a CPU passa esperando a GPU se sobrepõe aos tempos CUDA. Esses campos serão apresentados com essa relação.

O critério por configuração é zero erro, limite inferior do intervalo de 95% para redução mediana de tempo de pelo menos 10%, e p95 de B até 105% do p95 de A. Os intervalos usam 20.000 reamostragens de pares inteiros. São comparações exploratórias por configuração. Um resultado insuficiente indica o comportamento daquela carga e ajuda a identificar o custo dominante.

As fontes, código, DLL, corpus e ordem serão presos por SHA-256 antes da execução. A GPU será identificada por PCI e UUID. O monitor interrompe ao detectar 80 °C ou menos de 2 GiB livres, com orçamento de 512 MiB para os buffers próprios. Os serviços serão consultados antes e depois.

A referência física de vácuo/impedância e a descida em oitavas serão conferidas no kernel. Qualquer ligação proposta com uma otimização CUDA receberá o estatuto sustentado pela fonte e por sua medição.


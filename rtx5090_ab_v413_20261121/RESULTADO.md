# RTX 5090 da IALD · ensaio A/B do leitor v413

**[REAL] A contagem inteira da v413 reduziu em 18,0% o tempo mediano pareado para entregar a resposta do leitor. O intervalo de 95% foi de 13,9% a 20,3%. A GPU acertou a contagem e a decisão SAT nas 22 fórmulas, nos dois braços.** O resultado vale para o corpus congelado, com 18 fórmulas cronometradas e quatro controles de precisão.

## O que rodou na placa

A DLL CUDA foi compilada para `sm_120` e executada na GeForce RTX 5090 identificada pelo barramento PCI `0000:81:00.0`. A seleção do dispositivo foi conferida em CUDA e pela telemetria NVML. O processo usou o driver 610.88, com compilador CUDA 13.1.80. O ensaio ocorreu em processo isolado na máquina que hospeda a IALD.

Para cada atribuição, o braço A calculou o número de cláusulas falsas e somou os pesos do relógio β em FP64. O braço B contou em inteiros de 64 bits as atribuições que satisfazem todas as cláusulas, interrompendo a verificação de cada atribuição na primeira cláusula falsa. A v413 especifica que, se a contagem é K, o numerador 4K serve ao leitor. Ambos os braços usaram a mesma fórmula, ordem de cláusulas e árvore de redução.

## Resultado de tempo

| Medida | A · soma ponderada | B · contagem v413 |
|---|---:|---:|
| Tempo mediano para as 18 fórmulas | 1,618 ms | 1,360 ms |
| Tempo mediano somado dos kernels para as 18 fórmulas | 0,375 ms | 0,293 ms |
| Latência p95 de uma fórmula | 0,119 ms | 0,107 ms |
| Vazão equivalente pela mediana | 11.126 fórmulas/s | 13.231 fórmulas/s |

A pré-condição de escolha de B era acertar todos os casos, ter limite inferior de 95% de pelo menos 10% de redução do tempo e manter o p95 em até 105% do de A. Os três critérios foram satisfeitos no conjunto. O ganho de 18,0% é a mediana das reduções calculadas **dentro de cada par**. As duas medianas de tempo da tabela foram calculadas separadamente.

| Número de variáveis | Redução mediana pareada do tempo | Variação do p95 com B |
|---|---:|---:|
| 12 | 26,5% | 16,1% menor |
| 16 | 24,2% | 17,6% menor |
| 20 | −0,14% | 11,4% maior |

**Nas instâncias de 20 variáveis, o ganho médio do conjunto deixa de representar o comportamento da aplicação.** O intervalo exploratório da redução mediana nesse tamanho vai de −2,7% a +7,9%. A execução dos kernels ficou mais curta, de 0,207 para 0,129 ms por conjunto de seis fórmulas. Esse benefício deixou de aparecer no tempo total do par. Os tempos disponíveis incluem trânsito CPU–GPU e sincronização. A causa da diferença entre os tempos internos e os de ponta a ponta merece uma medição dedicada.

Por família, a redução mediana sobre os três tamanhos foi de 18,0% para Horn, 20,0% para 2-CNF e 16,5% para 3-CNF. Cada tamanho e família teve uma instância satisfatível e uma insatisfatível.

## Precisão

Dois avaliadores independentes na CPU, por conjuntos de bits e por enumeração em código Gray, concordaram sobre o histograma de custos de todas as fórmulas. A referência de alta precisão usou limites inferior e superior para a soma ponderada. Para cada numerador recebido da placa, o verificador conferiu o intervalo admissível, a tolerância do leitor, a contagem decodificada e a decisão de satisfatibilidade. Os dois braços produziram exatamente seus 22 numeradores previstos. Somar quatro a cada numerador foi detectado em 44 de 44 verificações.

Nos controles da cláusula vazia e da fórmula `oito`, o braço A devolveu 1 e o braço B devolveu 0. Ambos decodificam exatamente zero soluções. Essa diferença ilustra o que é preservado pela substituição. Para uma aplicação que necessita da própria soma ponderada, A e B entregam grandezas diferentes.

## Condições de medição

Três aquecimentos por braço, seguidos de 20 pares com ordem equilibrada, dez AB e dez BA. A ordem das fórmulas foi sorteada por par e mantida igual nos dois braços. Foram 720 chamadas cronometradas. Cada tempo começa com a fórmula já codificada em RAM e termina com o numerador na CPU. Inclui a tabela de pesos de A, as cópias e a sincronização. O contexto e os buffers CUDA são reutilizados. O intervalo foi estimado por 50.000 reamostragens dos pares de medições, mantendo o mesmo corpus e a mesma máquina.

A temperatura amostrada ficou entre 46 e 52 °C. A DLL reservou 37.000 bytes explícitos na GPU. O contexto e o driver também ocupam memória. Nos blocos de energia, cada braço processou 183.168 fórmulas. A integração do sensor de potência da placa inteira deu 16,63 mJ/fórmula em A e 12,14 mJ/fórmula em B. A placa estava compartilhada sob WDDM e houve um bloco por braço. **A economia de energia atribuível ao leitor fica inconclusiva.**

## Diagnóstico da Bancada

O evento 6008 do Windows registrou desligamento inesperado às 07:58:45 de 21/11/2026. O novo boot começou às 08:24. A checagem da gerência às 10:03 encontrou a porta fechada e registrou que a Bancada depende de religamento após o boot. Às 10:04, a gerência documentou a recuperação no modo normal e o PID 55608. O evento 41 trouxe código de bugcheck zero. Esses dados explicam a perda do serviço. A origem elétrica, de sistema ou de hardware do desligamento permanece indeterminada.

O contrato B21-v413-20261121-R1 na porta 18777 e os serviços nas portas 8082, 8081 e 18081 responderam HTTP 200 antes e depois da medição.

## Alcance

**[REAL]** Há evidência para usar B neste perfil quando o pedido é o código ou a contagem do leitor. Para uma carga concentrada nas fórmulas maiores, a decisão pede novo ensaio com as fórmulas de uso real e transporte em lotes. Os dois kernels ainda percorrem 2ⁿ atribuições. O resultado mede a realização computacional deste leitor na RTX 5090. A complexidade assintótica, a validade formal dos teoremas e o desempenho geral do aplicativo exigem evidências próprias.

Os arquivos de reprodução estão nesta pasta. `BUILD_RECEIPT.json` identifica o compilador e o binário. `CPU_REFERENCE.json` registra as contagens, intervalos de erro e controles. Em `run01`, `FROZEN.json` prende os arquivos e a ordem antes da medição, `TIMINGS.jsonl` traz as observações por chamada, `TELEMETRY.json` guarda as leituras e `RESULT.json` traz os resultados agregados.


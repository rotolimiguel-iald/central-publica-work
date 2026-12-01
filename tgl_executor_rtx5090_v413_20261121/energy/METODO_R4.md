# Errata R4 ao item 6 de METODO.md

Para o controle de preparação fria, a margem de não inferioridade é **5%**. Em cada célula, o limite superior do IC95% bootstrap da mediana das 20 razões pareadas de latência candidato/GPU2 deve ser **≤ 1,05**. O valor 1,05 é aceito. A margem se aplica à estatística da célula após a inicialização do leitor nativo. Uma requisição individual pode excedê-la.

Para o tempo quente, o limite superior do IC95% continua **≤ 0,95**, com razão dos p95 **≤ 1,05**. Os resultados devem apresentar a estimativa e o IC do controle frio ao lado do ganho quente.

A correção foi pré-registrada antes da coleta. O código e o freeze R4 são as fontes do critério. [Código](<C:/IALD/Central de Patentes/work/tgl_executor_rtx5090_v413_20261121/energy/paired.py>) · [Freeze R4](<C:/IALD/Central de Patentes/work/tgl_executor_rtx5090_v413_20261121/energy/FROZEN_R4.json>) · [Teste de fronteira em CPU](<C:/IALD/Central de Patentes/work/tgl_executor_rtx5090_v413_20261121/energy/COLD_MARGIN_CPU_R4.json>) · [Parecer independente](<C:/IALD/Central de Patentes/work/tgl_executor_rtx5090_v413_20261121/review/ENERGY_HARNESS_REVIEW_R4.json>)

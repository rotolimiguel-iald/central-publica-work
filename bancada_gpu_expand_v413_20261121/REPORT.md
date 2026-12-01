# Bancada GPU2 v413 — entrega ao operador

A Bancada **B21-v413-GPU2** e o adaptador do app estão instalados. As 89 verificações pós-instalação passaram, incluindo a conferência dos 10 arquivos instalados. [Entrega técnica](<C:/IALD/Central de Patentes/work/bancada_gpu_expand_v413_20261121/DELIVERY.json>) · [Verificação da instalação](<C:/IALD/Central de Patentes/work/bancada_gpu_expand_v413_20261121/INSTALLED_VERIFICATION_R1.json>)

**Integração ao vivo.** O adaptador do app enviou pedidos à Bancada por HTTP real, com identidade de operador simulada. Seis lotes concluíram com **2.369 contagens exatas**. O sétimo pedido, fora do perfil admitido, recebeu a recusa esperada. [Recibo do teste ao vivo](<C:/IALD/Central de Patentes/work/bancada_gpu_expand_v413_20261121/LIVE_PROBE_R1.json>)

**Ganho do leitor.** Com 31 variáveis e lote completo de 1.024, o tempo mediano do pedido local aquecido caiu de **42,73 para 12,56 ms** com 22 fórmulas distintas repetidas e de **68,52 para 58,01 ms** com 1.024 fórmulas distintas. A revisão em CPU recontou 2.426 fórmulas por DPLL e conferiu os 1.116.160 resultados cronometrados. [Resultados do ensaio](<C:/IALD/Central de Patentes/work/bancada_gpu_expand_v413_20261121/host_test/RESULT.json>) · [Revisão estatística](<C:/IALD/Central de Patentes/work/bancada_gpu_expand_v413_20261121/review/STATISTICAL_REPLAY_R2.json>)

**Política instalada.** Em 12 comparações, processar 512 ou 1.024 fórmulas de uma vez atingiu o critério de ganho sobre sublotes de 64. Essa regra vale para grupos com **exatamente 22 assinaturas distintas de máscaras**, nas estruturas medidas e com 24, 25, 26, 28, 30 ou 31 variáveis. [Política de seleção](<C:/IALD/Central de Patentes/work/bancada_gpu_expand_v413_20261121/production/gpu2/POLICY_GENERATION.json>)

Para os demais perfis admitidos, a rota aprovada usa sublotes de **até 64**, inclusive para o restante do pedido. No teste ao vivo com 31 variáveis, as 1.024 fórmulas do corpus repetido seguiram em um lote. As 1.024 distintas seguiram em **16 sublotes de 64**. [Rotas observadas](<C:/IALD/Central de Patentes/work/bancada_gpu_expand_v413_20261121/LIVE_PROBE_R1.json>)

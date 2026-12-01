# Bancada GPU2 v413 — minuta da entrega

**Exatidão.** A revisão em CPU recontou 2.426 fórmulas por DPLL e conferiu, por posição e por braço, os 1.116.160 resultados cronometrados. Todos corresponderam à contagem exata de atribuições satisfatórias K, codificada como j = 4K. [Revisão estatística](review/STATISTICAL_REPLAY_R2.json)

**Ganho da implementação.** Com 31 variáveis e lote completo de 1.024, o tempo mediano do pedido aquecido caiu de **42,73 para 12,56 ms** no corpus com 22 fórmulas distintas repetidas, e de **68,52 para 58,01 ms** com 1.024 fórmulas distintas. A comparação usa o mesmo lote completo nos leitores anterior e otimizado. [Resultados por célula](host_test/RESULT.json)

**Alcance da agregação.** No leitor otimizado, 12 células atingiram o critério de ganho sobre sublotes de 64. A política de ganho cobre lotes de 512 ou 1.024 com exatamente 22 assinaturas de máscaras distintas por grupo, nas estruturas medidas e nas dimensões n = 24, 25, 26, 28, 30 e 31. Em n = 31 e lote 1.024, o ganho mediano pareado foi 19,11% no corpus repetido e 4,23% no estrato único. Este último ficou abaixo do critério e conserva o processamento em sublotes de até 64. [Resultados por célula](host_test/RESULT.json)

**Etapas operacionais informadas pela coordenação.** Bancada GPU2 instalada conforme o diário `bf7662c758734bf3a5b6f27b83a7aa2d_verified.json`. A instalação dos dois arquivos do app está em andamento. A conclusão da release e a verificação ao vivo continuam pendentes.

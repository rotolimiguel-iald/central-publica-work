# Coerência de Fock em oito separações espectrais

[REAL — extração documental] Wang et al. mediram a coerência de superposições de números de fótons em um ressonador supercondutor de frequência 6,971 GHz. A Figura 1(d) dá oito separações de energia, de 6,971 a 55,768 GHz em unidades de frequência, e uma vida de população para descontar a relaxação em cada aquisição. A Figura 3 resolve o decaimento e a transferência de coerência entre elementos da matriz densidade. O PDF vetorial dos autores, seus marcadores experimentais e os eixos impressos são a origem das tabelas. O artefato suplementar EPAPS E-PRLTAO-103-024949 é descrito pelos autores como animações. [Artigo e DOI](https://doi.org/10.1103/PhysRevLett.103.200404) · [metadados do arXiv](https://arxiv.org/abs/0909.4585) · [cópia do grupo da UCSB](https://web.physics.ucsb.edu/~martinisgroup/papers/Wang2009b.pdf).

| Arquivo | Conteúdo verificado |
|---|---|
| `wang_fig1d.csv` | Oito pares de tempos de população e de coerência ajustados pelos autores e seus extremos de barras. Sete hexágonos com o tempo de desfase derivado. |
| `wang_fig1c.csv` | 29 atrasos até 8 µs com quatro populações e a coerência de módulo 03, totalizando 145 marcadores. |
| `wang_fig3.csv` | 197 marcadores em seis séries de três preparações, com o identificador do traçado vetorial. As curvas teóricas impressas foram excluídas na extração. |
| `wang_extrair.py` e `manifesto_wang.json` | Extração reproduzível, SHA-256 dos insumos e produtos, versões de bibliotecas, contagens, ajustes descritivos e verificação de duplicidade. |

O primeiro ponto da Figura 3(a) tem coordenada de tempo nominal zero, com erro de aproximadamente 0,00001 µs na transformação do eixo. Os dígitos nos CSV preservam a leitura gráfica. As Figuras 1(c) e 3(a) repetem 29 medidas de coerência nos mesmos tempos, com diferença absoluta máxima de 0,000014 em amplitude. As quatro populações somam entre 0,999968 e 1,000003 nos 29 atrasos. Essas verificações identificam duplicação e normalização da reconstrução, que induzem dependência entre canais. Os oito pares de tempos da Figura 1(d) são produtos de ajustes aos dados de cada preparação.

## Desconto da perda de energia

[DERIVED] Para cada superposição de 0 e n, a Eq. (2) dá o resíduo em µs⁻¹, Rₙ = 1/T₀ₙ − 1/(2Tₙₙ). A última coluna é o intervalo entre os valores extremos obtidos variando os dois tempos pelas barras gráficas publicadas. O artigo não identifica nesse painel a cobertura conjunta das barras.

| n | Tₙₙ (µs) | T₀ₙ (µs) | Rₙ (µs⁻¹) | Extremos gráficos de Rₙ (µs⁻¹) |
|---:|---:|---:|---:|---:|
| 1 | 2,328 | 4,489 | 0,0080 | −0,0124 a 0,0290 |
| 2 | 1,458 | 2,478 | 0,0607 | 0,0304 a 0,0911 |
| 3 | 0,905 | 1,495 | 0,1167 | 0,0786 a 0,1547 |
| 4 | 0,693 | 1,079 | 0,2057 | 0,1522 a 0,2579 |
| 5 | 0,413 | 0,666 | 0,2908 | 0,0585 a 0,5287 |
| 6 | 0,319 | 0,538 | 0,2913 | −0,0173 a 0,6081 |
| 7 | 0,312 | 0,579 | 0,1247 | −0,2752 a 0,5030 |
| 8 | 0,200 | 0,544 | −0,6617 | −1,5371 a 0,0712 |

O valor negativo em n=8 pertence ao estimador por diferença de inversos. Ele é mantido. Para n=8 a figura omite o tempo de desfase derivado no eixo logarítmico. Nos demais n os hexágonos representam a combinação dos tempos publicados, com a precisão gráfica da publicação. O artigo obtém T₁ = 2,4 µs e Tφ ≈ 70 µs ao ajustar os dados. O qubit de leitura tem T₁q ≈ 300 ns e T₂q ≈ 120 ns segundo os autores. Esses números caracterizam o qubit e o ressonador, sem uma medida completa da transferência do ruído do qubit à frequência da cavidade.

[DERIVED] Como descrição da Figura 3, um ajuste de amplitude e tempo de vida a A exp(−t/T), com piso zero e pesos iguais para todos os pontos da mesma série, dá 1,485 µs para ρ₀₃, 1,415 µs para ρ₁₃ e 1,102 µs para ρ₂₃. São preparações distintas. O módulo tomográfico admite um piso positivo sob ruído. Os elementos que recebem coerência atingem máximos em tempos finitos. Na preparação 2+3, ρ₁₂ atinge 0,217 a 1,10 µs e ρ₀₁ atinge 0,197 a 3,80 µs. A Eq. (1) contém o transporte de amplitude de ρₘ₊₁,ₙ₊₁ para ρₘₙ. O manifesto inclui os resíduos quadráticos dos ajustes descritivos à coerência superior.

## Identificação e controles

[DERIVED] Para um único oscilador harmônico com intervalo ω, uma perda adicional proporcional a (Δω)² e o termo convencional proporcional a (m−n)² são colineares em todos os níveis. Oito separações melhoram a medição do coeficiente total. Para atribuir suas duas parcelas é necessária uma determinação independente de ao menos um coeficiente ou outro contraste que as separe. A frequência ressonante nominal determina os intervalos de energia. A estabilidade do oscilador local e o espectro de flutuação da cavidade no período da aquisição são parâmetros diferentes.

[OPEN] Na publicação, no registro arXiv e nos materiais localizados, faltam o espectro de ruído independente do mesmo dispositivo no intervalo de aquisição, sua função de transferência, a caracterização rastreável da estabilidade temporal e a covariância conjunta dos estimadores. As vidas de população e de coerência vêm da mesma tomografia. Na aproximação linear, Var(Rₙ) inclui −Cov(T₀ₙ,Tₙₙ)/(T₀ₙ²Tₙₙ²), além das variâncias marginais. A extração fornece dados para forma e controle de relaxação. A significância de separação TGL/modelo usual fica indeterminada.

[KNOWN — controle físico de outro laboratório] Turchette et al. mediram a perda de contraste entre estados de Fock do movimento de um íon, aplicando ruído a eletrodos. A Figura 13 mostra a lei quadrática de desfase com ruído controlado. A seção IV.B.1 diz que a conversão entre tensão e fase contém um fator geométrico desconhecido e a escala horizontal é ajustada. A Figura 14 examina separações 1, 2 e 3 sob ruído natural de amplitude, com aquecimento acompanhado separadamente na Figura 8. O instrumento tem ruído de spin adicional. O experimento distingue esses mecanismos em seu próprio sistema e não calibra o ressonador da UCSB. [Artigo](https://doi.org/10.1103/PhysRevA.62.053807) · [cópia do grupo do artigo, p. 15–16](https://iontrap.umd.edu/wp-content/uploads/2012/12/Decoherence-and-decay-of-motional-quantum-states-of-a-trapped-atom-coupled-to-engineered-reservoirs.pdf).

## Verificação retrospectiva com apenas o controle 01

[DERIVED] Fixando κ = 1/T₁₁ e γφ = 1/T₀₁ − κ/2 só com a linha n=1 da Figura 1(d), obtêm-se 0,429591 e 0,007968 µs⁻¹, respectivamente. A Eq. (1) prevê Γ₁₃ = 2κ+4γφ e Γ₂₃ = 2,5κ+γφ para a amplitude das coerências superiores nas preparações ideais 1+3 e 2+3. Os coeficientes da perda de população e do desfase são considerados comuns às preparações.

| Coerência | Taxa prevista pelo controle 01 (µs⁻¹) | Taxa extraída da Figura 3 (µs⁻¹) | Extraída menos prevista (µs⁻¹) |
|---|---:|---:|---:|
| 13 | 0,891055 | 0,706748 | −0,184307 |
| 23 | 1,081946 | 0,907688 | −0,174259 |

Os alvos decaem mais devagar que as previsões com esse controle. Ambas as previsões incluem T₀₁ e a segunda também inclui T₁₁. Uma perda adicional gₘₙ entraria no contraste como gₘₙ − (n−m)²g₀₁, porque o controle absorve a contribuição g₀₁. Um componente exatamente quadrático comum se cancela. O arquivo `wang_controle01.json` deixa os dois jacobianos e a propagação por C dos controles e dos alvos. O nível de significância dessas diferenças requer a covariância e a calibração discutidas acima.

Para repetir, executar `python -B wang_extrair.py` e depois `python -B wang_controle01.py` nesta pasta, com PyMuPDF, NumPy e SciPy nas versões gravadas no manifesto. A extração verifica o SHA-256 do PDF. A validação retrospectiva verifica os pinos das tabelas e do script de extração antes dos cálculos.

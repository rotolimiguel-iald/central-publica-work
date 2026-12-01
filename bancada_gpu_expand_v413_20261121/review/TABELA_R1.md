# Comparações pareadas da rodada R1

Ganho mediano em %, IC95% bootstrap e pares positivos. A coluna de lote 1 compara B com C. As outras comparam C em blocos de 64 com C em um despacho. A coluna 64 é controle do mesmo tamanho.

| n | B/C · 1 | 64 | 128 | 256 | 512 | 1024 |
|---:|---|---|---|---|---|---|
| 24 | 34.8 [10.3, 46.0] · 19/20 | 0.6 [-0.8, 3.8] · 12/20 | 6.3 [4.6, 8.3] · 17/20 | 8.5 [7.9, 12.0] · 20/20 | 7.9 [7.1, 12.7] · 17/20 | 12.7 [8.3, 16.0] · 17/20 |
| 25 | 52.3 [46.9, 61.3] · 20/20 | -0.1 [-4.7, 2.3] · 9/20 | 4.7 [0.5, 5.6] · 15/20 | 6.5 [-6.1, 8.7] · 13/20 | 8.9 [5.4, 16.3] · 18/20 | 11.0 [4.8, 12.4] · 16/20 |
| 26 | 68.4 [62.2, 71.8] · 20/20 | 0.9 [-6.8, 2.5] · 11/20 | 5.7 [2.2, 9.3] · 15/20 | 6.1 [-0.1, 10.1] · 14/20 | 10.5 [7.8, 15.2] · 17/20 | 14.6 [10.4, 18.5] · 18/20 |
| 28 | B fora do limite | -2.8 [-4.6, -0.1] · 6/20 | 4.9 [1.6, 7.4] · 15/20 | 6.3 [1.0, 9.2] · 15/20 | 8.3 [1.1, 12.0] · 14/20 | 10.2 [8.1, 15.0] · 16/20 |
| 30 | B fora do limite | 0.7 [-2.6, 8.4] · 11/20 | 4.0 [2.0, 5.3] · 16/20 | 7.7 [3.3, 9.9] · 16/20 | 7.4 [4.9, 12.7] · 16/20 | 9.6 [8.3, 14.1] · 16/20 |
| 31 | B fora do limite | 9.2 [2.8, 12.4] · 15/20 | 3.3 [-4.5, 9.6] · 13/20 | 9.6 [5.8, 13.5] · 16/20 | 8.6 [5.5, 11.2] · 18/20 | 10.6 [7.4, 19.1] · 17/20 |

Exatidão por hash do vetor inteiro, na ordem do corpus e contra K recalculado por DPLL. Conferidas 476.280 posições pareadas, 23.814 de aquecimento e 379 de controles. As repetições contam como posições.

Apenas as três células B/C medidas atendem aos quatro critérios congelados. Em n26/1024 houve 18 positivos. O teto de trabalho do braço B impediu a comparação unitária em n28, n30 e n31.

# GPU2 · agregação contra C64

Ganho mediano em %, IC95% bootstrap e pares positivos. Cada requisição usa o mesmo leitor otimizado nos dois braços. Os seis tamanhos de n tiveram controle de identidade em 64. Nenhuma agregação de 128 ou 256 passou.

| n | Lote 512 · corpus | Lote 1024 · corpus | Lote 1024 · todas distintas |
|---:|---|---|---|
| 24 | 22,8 [20,0, 25,6] · 19/20 | 24,0 [20,8, 26,2] · 20/20 | Sem ensaio |
| 25 | 22,0 [19,4, 26,4] · 20/20 | 24,1 [21,9, 26,0] · 20/20 | 6,2 [4,8, 7,9] · 19/20 |
| 26 | 20,2 [18,0, 23,1] · 19/20 | 23,5 [21,4, 27,0] · 20/20 | Sem ensaio |
| 28 | 21,8 [20,5, 23,7] · 20/20 | 19,8 [12,5, 23,5] · 20/20 | Sem ensaio |
| 30 | 22,7 [20,4, 26,2] · 20/20 | 22,4 [19,7, 24,3] · 20/20 | Sem ensaio |
| 31 | 19,6 [16,4, 24,1] · 19/20 | 19,1 [17,3, 22,1] · 20/20 | 4,2 [1,5, 6,5] · 15/20 |

Os 12 ganhos de agregação ocorreram nos lotes repetidos. Os dois controles de 1.024 fórmulas distintas ficaram abaixo do critério. Em implementação, 31 de 32 células passaram. Essa comparação mede o efeito do leitor no mesmo lote.

Posições verificadas por hashes ordenados contra o oráculo CPU: {'controls': 756, 'warmups': 55808, 'paired': 1116160}. Total de 1172724 posições e 2426 IDs. Tempos internos do harness, com entrada decodificada e caminho aquecido.

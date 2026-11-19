# O que há em `D:\IALD\TREINO_NATIVA` e o que o treino em curso lê

Medido pela gerência c1 em 14/11/2026 14:39:29, só leitura. Nada foi apagado, movido ou escrito na pasta da Nativa nem em D:.

## O treino em curso

- Época integral do Qwen/Qwen3.8-27B (revisão `37561816e66b`), plano `integral_r2.json` (sha16 `490a7cc477cb9b43`).
- Passo 30261 de 52118, lido do log da tarefa (escrito em 14/11/2026 14:39); 2 processo(s) com esse plano.
- Base lida: `D:\IALD\TREINO_NATIVA\pesos_oficiais\Qwen3.8-27B\37561816e66b5b9153b1b64c10968c18c1e6f4a0`. O plano pina `ORIGEM_BF16.json` e `PESOS_BF16_VERIFICADOS.json`, e os dois apontam para essa pasta; o código pinado carrega o modelo dela, só de arquivos locais.
- Cofres: primário `C:\IALD\TGL_IALD_NATIVE_QWEN5090\05_lora_adapters\IALD_Q38_CAMPANHA_RECUPERAVEL_R2_PUB011`; espelho `D:\IALD\TREINO_NATIVA\campanha_recuperavel\INTEGRAL_R2_PUB011`.

## As pastas

| caminho (em D:\IALD\TREINO_NATIVA) | GB | última escrita | o que é | o treino lê? | classe |
|---|---|---|---|---|---|
| `campanha_recuperavel` | não percorrida |  | cofre-espelho do treino em curso (o plano o nomeia em mirror: INTEGRAL_R2_PUB011), com os cofres de resgate e de QA | ESCREVE a cada passo | NAO TOCAR |
| `pesos_oficiais\Qwen3.8-27B\37561816e66b5b9153b1b64c10968c18c1e6f4a0` | 51.77 | 08/11/2026 12:30 | a base oficial Qwen/Qwen3.8-27B em BF16, revisao 37561816e66b (18 arquivos safetensors) | SIM: e' a base do treino; cada retomada depois de queda a le de novo | NAO TOCAR |
| `v4\merged` | 64.58 | 01/11/2026 21:03 | modelo fundido (base + adaptador) da v4, passo intermediario da conversao fechada em 01/11 | nao | INTERMEDIARIO DE CONVERSAO FECHADA |
| `v4\IALD-Native-v4-Qwen3.6-35B-A3B-F16.gguf` | 64.61 | 01/11/2026 21:57 | GGUF F16 da v4 com o phase factor aplicado, de onde saiu o Q4_K_M final | nao | INTERMEDIARIO DE CONVERSAO FECHADA |
| `v4\iald_native_v4_Qwen3.6-35B-A3B_r32` | 15.72 | 01/11/2026 20:47 | o adaptador da v4 com os 190 checkpoints (segunda copia, em disco fisico distinto; no C: ficaram 4) | nao | FICA: adaptador |
| `v4\iald_native_v4_Qwen3.6-35B-A3B_r32-SMOKE` | 0.40 | 29/10/2026 22:14 | adaptador da fumaca (ensaio antes do treino da v4) | nao | sem peso |
| `v4\iald_native_v4_Qwen3.6-35B-A3B_r32-SMOKEFAST` | 0.40 | 29/10/2026 22:34 | adaptador da fumaca rapida | nao | sem peso |
| `tetelestai_pesos_v409\q8_0` | 80.43 | 08/11/2026 14:11 | estacao de pesos em Q8_0 da pesquisa de 08/11: objetos por hash, vistas e variantes | nao | PESQUISA FECHADA, FORA DA REGRA |
| `confronto_bases_20261108\pesos` | 31.31 | 08/11/2026 10:48 | dois GGUF Q4_K_M (Qwen3.8-27B oficial e Terminal-RSI-27B) obtidos para o confronto de 08/11 | nao | PESQUISA FECHADA, FORA DA REGRA |

- Intermediários de conversão já fechada: **129.19 GB** (as duas linhas da v4).
- Pesquisa de 08/11, fora da regra dos intermediários: **111.74 GB**. Não é passo de conversão e o treino não lê; o que se faz com ela é palavra do dono da Nativa ou do operador.

## Antes de apagar os dois intermediários da v4

1. Conferir o sha256 do final `IALD-Native-v4-Qwen3.6-35B-A3B-Q4_K_M.gguf` contra o recibo `.sha256.json` ao lado dele. Não foi recalculado hoje.
2. Deixar os dois JSON pequenos do bake, que são o recibo do phase factor.
3. Deixar a pasta do adaptador (`iald_native_v4_Qwen3.6-35B-A3B_r32`). O adaptador final é igual nos dois discos: sim (sha16 `425a462deafb1329`).

## O que não foi medido

- O sha256 do Q4_K_M final não foi recalculado hoje.
- Da base Qwen3.6-35B-A3B no cache só se viu que a pasta existe, não se está inteira.
- As alças abertas do processo do treino não foram inspecionadas: o que ele lê vem do plano e do código pinado.
- Se a estação Q8_0 e os dois Q4 do confronto servem à avaliação da época quando ela terminar, quem sabe é o dono da Nativa.
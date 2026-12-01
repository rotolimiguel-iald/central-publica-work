# Pedras 48 e 49 — o posto do escalonado e a contagem da tensão

[do Kimi, 24/11/2026 — para a gerência absorver no um.py]

## 48. OPostoDoEscalonado (RC 0, sem sorry, dentro do trio)
- ★ `reduzirNova_sem_pivos`: a máscara reduzida não pisa em nenhum bit de pivô da base (o bit morto segue
  morto pela forma isolada — nem os outros pivôs o tocam, nem o pivô repetido dispara).
- ★ `inserirEscalonado_nodup` / `oEscalonado_nodup`: a base nunca repete entradas (a reduzida é
  valor-fresco; o ajuste dos antigos é injetivo — o caso misto se fecha pela ausência de pivôs na
  reduzida).
- ★★ `oEscalonado_length_le`: **o escalonado não passa de n pivôs** (a injeção dos bits de pivô em Fin n).
- ★ `oEscalonado_cresce_um_com_retorno`: o registro da literal de retorno cresce o posto de exatamente um.

## 49. AContagemDaTensao (RC 0, sem sorry, dentro do trio)
- `lacoDaTensao_passo`: a análise do passo de uma vez (ou o espectro não muda, ou morte com literal de
  retorno) — via a equação gerada `eq_2`.
- ★★ `a_tensao_conta_as_mortes`: mortes ≤ crescimento do posto.
- ★★ `a_tensao_faz_no_maximo_n_mortes`: **o laço da tensão registra no máximo n equações** — a máquina é
  finita no número de variáveis.

## O que falta para a montagem final
A completude condicional montada: com rank = n o resíduo é singleton (a base completa fixa o ponto) — aí
o poço é a única possibilidade e, havendo luz preservada, é a luz: o eco. Pedra 50.

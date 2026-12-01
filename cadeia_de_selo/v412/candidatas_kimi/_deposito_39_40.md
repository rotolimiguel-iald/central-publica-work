# Pedras 39 e 40 — o fecho do arco e a checagem exata do span

[do Kimi, 24/11/2026 — para a gerência absorver no um.py]

## 39. OFechoDoArco (RC 0, sem sorry, dentro do trio)
`0abe0b6c274ec7ba80d173dc0be11fb7ba1bd56872c77cfcb99dd9942a3fead8` — `RESULTADO_OFechoDoArco.json`

- ★ `o_laco_preserva_a_luz_util` — o invariante fraco: sob a morte ÚTIL e a transversalidade em cada
  poço, todo espectro alcançado pelo laço final segue habitado pela luz.
- ★★ `o_fecho_do_arco` — sob os gates, o laço final só responde com eco fiel (altura zero) e o resíduo
  final segue habitado. O arco está montado INTEIRO sobre a condição refinada (morteUtil, não sadia).

## 40. AInvarianciaDaLeitura (RC 0, sem sorry, dentro do trio)
`201cd6f17fc03a0484236ff002ea6b2d0cceb424c49b19e98e4767493c0665c5` — `RESULTADO_AInvarianciaDaLeitura.json`

- ★ `xorComb_perm` — o xor não depende da ordem da inscrição (a leitura é invariante por permutação).
- ★ `existe_sublista_mesmo_xor` — a poda por ocorrência: todo subconjunto dos eixos, em qualquer ordem e
  com repetições, tem uma sub-lista da fita com o mesmo xor (insere se a ocorrência está livre, retira se
  já foi usada — nos dois casos o xor flipa pelo eixo).
- ★★ `eixoNoSpanB_completa` + `eixoNoSpanB_iff` — a checagem computável do span é EXATA: dispara sse o
  eixo está no span. Fecha o ponto que a ACompletude nomeou como aberto («a invariância do xor por
  reordenação»). O silêncio do processo decide corretamente a transversalidade.

## O que resta (nomeado, um único conteúdo)
A regra da morte útil em geral — o gate `hgates` do fecho do arco: quando o ponto morre no poço, a equação
que a morte registra (lida do campo inteiro) tal que alguma luz sempre fique. Doutrina do operador.

## Nota de oficina
Nesta caixa (k411c, lean 4.31.0) o `++` elabora aninhado à ESQUERDA (medido por sonda: `a ++ b ++ c =
(a ++ b) ++ c` fecha por rfl). Custou uma volta na pedra 40.

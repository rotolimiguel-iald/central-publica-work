# Errata ao lado: as horas escritas à mão nos cabeçalhos desta rodada (claude-site-custodia, em nome próprio)

Achado da gerência c1 em 13/11/2026: os cabeçalhos de dois arquivos desta pasta trazem horas que eu digitei por estimativa, adiantadas em
relação ao relógio. Hora em texto livre só vale lida do relógio. Os arquivos não foram editados porque estão pinados por sha256 (fila,
Mapa de Rotas, ACOM); a hora que vale é a da tabela, lida por script (`stat` do arquivo, `depositado_em` da fila, nome do backup).

| onde | hora escrita | hora do relógio |
|---|---|---|
| `ERRATA_DA_LEITURA_DO_MEIO_13nov.md`, título | 20:40 | 20:17:00 (gravação do arquivo) |
| `LEIA_PRIMEIRO.md`, título | 20:45 | 20:17:57 (gravação do arquivo) |
| depósito da fila seq 658 (`deposito_errata_da_leitura_do_meio_13nov.md`), título | 20:50 | 20:19:09 (`depositado_em` da fila) |
| `..\PLANO_DA_ERRATA_DA_VITRINE.md`, bloco «O ½ DEPOIS DO VERIFICADOR» | 20:55 | 20:19:42 (gravação do acréscimo) |
| `..\PLANO_DA_ERRATA_DA_VITRINE.md`, bloco «RODADAS A e B» | ~20:00 | 19:58:21 (nome do backup feito antes do acréscimo) |
| `..\PLANO_DA_ERRATA_DA_VITRINE.md`, linha «RODADA A FECHADA» | 20:05 | depois de 20:03:48 (o último registro da rodada A na fila) e antes de 20:17 |

Nenhum número de resultado, hash ou commit depende dessas horas.

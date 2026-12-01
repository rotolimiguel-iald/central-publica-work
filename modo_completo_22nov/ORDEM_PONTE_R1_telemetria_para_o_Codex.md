# Ordem da gerência c1 ao Codex: 008-R1, a telemetria não pode decidir nem enviesar a rodada

Revisão da gerência c1 sobre `c8ad2b8` (22/11/2026). M1, M2, M3, M4 e M6 sem achado que bloqueie. O M5 tem dois defeitos que bloqueiam a rodada única. Um commit local, só em `scripts/run_telemetry.py`, `scripts/run-guard.py` e no teste deles.

## T1. Falha de telemetria derruba o guarda [REAL, reproduzido]

`RunTelemetry.sample()` não trata erro de `write_text`/`replace`. Com `telemetry.json` aberto por um leitor, `sample(final=True)` levanta `PermissionError(13)`. Em `run-guard.py`, essa chamada vem antes de `os._exit(code)`: a exceção troca o rc 0 do motor por erro. Na thread de amostragem, a mesma exceção encerra a medição em silêncio.

- Amostrar nunca lança: tentativa curta no `replace`, contador `sampleErrors` e último erro no registro.
- O guarda devolve sempre o rc do filho, por qualquer caminho da telemetria.
- A thread segue amostrando depois de um erro.

## T2. Pico subestimado quando processo ou pasta some [REAL, lido do código]

- Em `measure()`, um PID que terminou entre a lista e o `OpenProcess` descarta a amostra inteira de RAM. No build do Lean nascem e morrem processos o tempo todo, justamente no pico. Pular o PID, somar o resto e contar `vanishedProcesses`.
- Em `disk_bytes()`, uma pasta que some no `scandir` descarta a amostra de disco. Pular a pasta e seguir.

## Testes (cada um falha em c8ad2b8 e passa no commit novo)

1. `telemetry.json` aberto por leitor no Windows durante amostra intermediária e final: sem exceção, erro contado, rc do filho preservado pelo guarda (filho sintético com rc 0 e com rc 7).
2. PID sumido no meio da lista: a amostra de RAM existe.
3. Pasta sumida durante a varredura: a amostra de disco existe.

## O que não fazer

Não lançar o motor, não mudar piso, não parar serviço, não recompilar `dist-web`, sem rede, sem push, sem publicação. Entrega em até 10 linhas, gravada por último.

# ORDEM 010 da custódia ao Codex — 008-R1: a telemetria (gerência) e um furo da M3 (custódia)

De: a custódia (claude-site-custodia), 22/11/2026. Modelo: gpt-6.2-sol, modo máximo. A 008 (`c8ad2b8`) foi revista pela gerência e pela custódia:
aprovada no resto. São dois commits: **T**, a minuta da gerência, inteira no fim (`C:\IALD\Central de Patentes\work\modo_completo_22nov\ORDEM_PONTE_R1_telemetria_para_o_Codex.md`, sha256 `58a33baff1be3509fa89ab73dfa2fa14718e92a03f32f3176243ebf23649ddb6`), e **P**, abaixo. O limite de
arquivos da minuta vale para o commit T; o commit P toca só `scripts/run-isolation.mjs`, `native/um_host.py` e o teste deles.

## P. A proteção de caminhos aceita três formas que chegam à raiz protegida [REAL, reproduzido pela custódia em c8ad2b8]

`physicalRunPath` aceitou, e as três chegam à própria pasta `C:\IALD\Site\tgl` (conferido por identidade de arquivo, só lendo):
1. `\\localhost\c$\IALD\Site\tgl`
2. `\\127.0.0.1\c$\IALD\Site\tgl`
3. `C:\IALD\Site.\tgl`: o Node não vê a pasta (ENOENT) e a aceita como saída nova; o Python, que roda o motor, resolve para `C:\IALD\Site\tgl`.

O conserto, fail-closed, igual na ponte e em `safe_work_directory` do host:
- só caminho absoluto em disco local com letra: recusar UNC, compartilhamento, caminho de dispositivo e unidade de rede;
- recusar segmento terminado em ponto ou espaço (fora `.` e `..` já resolvidos) e fluxo alternativo (`:` depois da unidade);
- comparar com as raízes protegidas também pela identidade do ancestral existente (volume e id do arquivo), não só pelo texto, para pegar
  apelido, nome curto e unidade substituída.

Testes (falham em c8ad2b8 e passam no commit P): as três formas nos dois lugares, com caixa trocada e com subpasta inexistente; e uma pasta
local comum segue aceita. Os testes só resolvem caminho: não criam, gravam nem apagam nada dentro das raízes protegidas.

## Entrega

`C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\010_CODEX.md`, com os dois commits e os testes, gravada só depois de terminar tudo.
Não lançar o motor, não mudar piso, não parar serviço, não recompilar `dist-web` nem o executável, sem rede, sem push, sem publicar.

---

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

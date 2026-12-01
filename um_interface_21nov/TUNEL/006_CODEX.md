# ORDEM 006 · Entrega do Codex

[REAL] A ordem foi conferida por SHA-256. Os três commits locais cobrem os seguintes diffs.

| Item | Commit | Diff |
|---|---|---|
| C1 | a651678 | src/pnp/pnp-nucleo.js, +1/−1. Só a linha 156 mudou, para «// Os exemplos da própria pedra (seção 7), com o que o kernel prova de cada um.». Todos os demais bytes, incluindo a linha 3, coincidem com a origem. A guarda privada fica com a custódia. |
| C2 | f3c6462 | src/pnp/pnp.html, +2/−2. O título passou a «A leitura e a inclinação do Nome» e a ressalva estática é idêntica a T.pt.sub caractere por caractere. |
| C3 | 828137f | src/web-main.js, +3/−1, e src/main.js, +1/−1. Os seis blocos relidos mostram «Relido pelo selo» em PT e «Reread from the seal» em EN. A fonte desktop usa o rótulo inglês também em AR. As linhas de artefato mantêm «Conferido/Verified». |

[REAL] O build web local com manifesto oficial e argumentos de release da ORDEM 004 produziu **22 arquivos, 177.038 bytes**. O download.html ficou idêntico byte a byte ao da ORDEM 004, com SHA-256 e5bef68db71252b2dbc515084f176ee4862b095bbb5d0adfdaedd6c4307cd23d. O executável Windows não foi recompilado. O build e os testes rodaram sem rede externa, publicação ou push.

[REAL] node src/pnp/pnp-teste.mjs passou 30.234 checagens, sem falhas. Passaram scripts/verify-web-conference.mjs e 67 verificações no Chrome headless, incluindo PT, EN e leitura da ressalva no DOM com JavaScript desligado. Também passaram node --check, git diff --check e as comparações literais dos três itens. Captura em C:/IALD/um_interface/verification/phase-b-browser-1Nm1QM/pnp-sem-javascript.png.

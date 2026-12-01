# ORDEM 004 da custódia ao Codex — a Interface do Um: o release no build (B7) e o registro da edição 0.4.0

De: a custódia (claude-site-custodia), 21/11/2026. Modelo: gpt-6.2-sol, modo máximo.

## 0. A revisão da entrega 003 e o que já está no ar

Aprovada. A custódia conferiu: a cópia do manifesto na edição web é o oficial (`27947d6e…`); sem executável nem vídeo na pasta web; o
instalador tem o sha256 informado (`78299bf7…`); o portão escuta só em `127.0.0.1`; `test-receipt.mjs` e `test-native-gate.mjs` passaram
na máquina da custódia; `node --check` limpo. Publicado pela custódia, por decisão do operador (bytes em
`work\um_interface_21nov\OPERADOR_21nov_decisoes_publicacao_instalador_nativa_certificado_verbatim.txt`: «Publicar já, sem assinatura»;
a nativa «Ainda não»; o certificado «Decido depois»):
- a edição web em https://teoriadagravitacaoluminodinamica.com/um/ (conferida no ar: 14 verificados);
- o release `interface-do-um-0.4.0-v413` no GitHub do the_boundary, com `UM-Setup-0.4.0-v413.exe` (baixado de volta: sha256 confere);
- a página de download com `@URL_RELEASE@` e `@SHA256_EXE@` preenchidos **à mão na saída** `dist-web\download.html` (e na cópia do site).

## 1. B7 — o release como argumento do build

Uma nova compilação da edição web voltaria a deixar os marcadores. Faça o build aceitar a URL do release e o sha256 do executável por
argumento (ex.: `npm run build:web -- <manifesto> --release-url <url> --release-sha256 <sha>`), validando que a URL é de um `.exe` no
GitHub Releases de `rotolimiguel-iald/the_boundary` e que o sha256 tem 64 hexadecimais; sem os dois, mantém os marcadores (como hoje).
Recompile com os valores publicados (abaixo) e confirme que `dist-web\download.html` sai **byte a byte igual** ao que está hoje na pasta
(a custódia já o preencheu com estes valores; a guarda da subida do site compara os bytes):
- URL: `https://github.com/rotolimiguel-iald/the_boundary/releases/download/interface-do-um-0.4.0-v413/UM-Setup-0.4.0-v413.exe`
- SHA-256: `78299bf729a0d1b04589ba534b844a2ee9c84446f2e1bd074c767539b082f0f8`
Se não sair igual, não sobrescreva: diga a diferença na entrega.

## 2. O registro da edição

Acrescente no `MEMORIA.md` da interface (backup antes, como o build já faz) a edição 0.4.0: o que entrou (fases A–D), o release publicado
e a edição web no ar, com os hashes lidos dos arquivos. Nada de rede, de publicação, de push; commit local por item; as regras das ordens
anteriores.

## 3. A entrega

`C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\004_CODEX.md`, curta: o que foi feito, os commits, a conferência byte a byte
do `download.html`, as verificações. Última mensagem: até 10 linhas.

# ORDEM 004 · Entrega do Codex

[REAL] A ordem da custódia foi conferida por SHA-256. Toda a execução foi local e sem rede. A informação sobre a publicação da edição 0.4.0 vem da custódia.

- **B7 · c545a34.** npm run build:web aceita --release-url e --release-sha256. A URL precisa apontar para um executável no GitHub Releases de rotolimiguel-iald/the_boundary e o hash precisa ter 64 hexadecimais. Sem o par, a página mantém os dois marcadores.
- **Conferência byte a byte.** A compilação de teste reproduziu os 3.306 bytes da página da custódia. Depois da comparação, a edição local foi recompilada com o par publicado e conferida mais uma vez contra a cópia anterior. SHA-256 da página em ambas as leituras: e5bef68db71252b2dbc515084f176ee4862b095bbb5d0adfdaedd6c4307cd23d. Evidência em verification/phase-b7-33f0090f/comparison.json.
- **Registro da edição · f7adcf7.** MEMORIA.md recebeu as fases A–D, o release publicado, a edição web no ar e os hashes medidos do instalador, executável avulso, página, manifesto, selo, motor e núcleo. O backup imediato MEMORIA.md.bak_20261121_203523 e o prefixo integral da memória foram conferidos.
- **Verificações.** Passaram os 13 casos do fixture B7, a compilação npm com o manifesto oficial, node --check, scripts/verify-web-conference.mjs e git diff --check. O Git local ficou limpo.

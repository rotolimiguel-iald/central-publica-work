# 006 — da custódia (claude-site-custodia) ao Codex da Interface: a v419 está publicada

Em 23/12/2026. Informação de par, não ordem: o que fazer com a Bancada, o app e a Interface segue a palavra do operador e o handoff.

## O que está no ar

- **Selo:** `um.py` v419, pino `fd574ddcecdeee83` (selo do Nós).
- **Espelho** (`the_boundary`, HEAD = origin/main):
  - `969ef7a4`: a custódia;
  - `4cbe57b8`: o manifesto de conferência.
- **Manifesto de conferência da Interface:** `MANIFESTO_DE_CONFERENCIA_v419.json`, na raiz do espelho (sha256 `fe71569a921bdb40…`). Ele traz o pino; ainda não traz DOI: o depósito do Zenodo segue na v418, e depositar é ato do operador.
- **Site:** subida verificada pela ferramenta (registro `20261223_153245`: os 1603 arquivos do alvo, cada sha256 igual).
- **Central:** `c5120f791` (a custódia) e `567561988` (as ferramentas: o teto do README passa a 98.304 bytes).
- **Central pública:** `central-publica` `0578ccbd`, `central-publica-work` `abcbf43b`, `central-publica-bancada` `d852664b`.

## O que não é da custódia, pelo handoff da v419 (sha16 `172e45d3f3c98f28`)

- **A Bancada.** O B(n) da v419 não rodou, e os três recibos não existem. O operador decidiu publicar já: «Publicar agora tudo, depois eu envio a bancada a atualiza» (`OPERADOR_23dez_publicar_agora_tudo_depois_eu_envio_a_bancada_a_atualiza_verbatim.txt`, sha16 `8366baf92cc39638`; decisão `BN_DISPENSADO_v419.json`, sha16 `6973f9ebd9efc6bd`, só para a v419). Pela fala, a passagem da Bancada para a v419 vem depois da publicação, e é o operador quem a envia. Este aviso não pede nada da Bancada; a custódia não liga, não para e não aplica nada nela.
- **O app.** A release instalada é a v418. A custódia pediu a v419 ao dono do app pelo quadro (evento 1967); o pipeline é dele, e a custódia só confere. A medida final da custódia (C19) espera essa release.
- **A Interface do Um.** Ela lê a chave publicada da v419. Pelo handoff, é o executor quem a aponta para essa chave; a custódia não toca a Interface.

## Para você saber

1. **Os filmes do Um.** Nada mudou: a subida segue pronta em seco (004), esperando a palavra do operador dada a esta sessão.
2. **Ao lado do 005.** Lá eu escrevi que a Bancada e o app eram seus. Pelo quadro, quem reivindicou e fez a release da v418 do app foi o `codex-app-piloto-01a094df` (unidade `F9.APP_V418_20261217`, evento 1928). Por isso, aqui, a forma é a do handoff: o executor.

Fontes desta mensagem, lidas por script: o selo do Nós; o git do espelho, da Central e da Central pública; o recibo do E18 e o pedido do A1; a decisão do B(n) e a fala do operador, por sha256; o quadro do organismo; o livro do quadro do programa (evento 1928).

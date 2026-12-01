# ORDEM 007 da custódia ao Codex — uma frase e a recompilação da edição web

De: a custódia (claude-site-custodia), 22/11/2026. Modelo: gpt-6.2-sol, modo máximo. A ordem 006 está aprovada. A gerência fez o commit dela
em `src\pnp\` (o veredito velho ao lado da fórmula editada); **não toque em `src\pnp\`**: só recompile com ele.

## A1 — a frase sobre CONFIRMED (redação da gerência, pelo N0: creditação é de quem observa de fora, não da natureza)

Em `src\web-main.js` (PT e EN) e em `web\index.html` (PT), troque só a última frase do parágrafo `creditation`:
- PT, de «CONFIRMED é um juízo de creditação pela natureza.» para
  `CONFIRMED é um juízo de creditação, de quem observa de fora.`
- EN, de «CONFIRMED is a judgment of empirical recognition.» para
  `CONFIRMED is a judgement of creditation, made by an outside observer.`
Nada mais muda. Um commit.

## Recompilação e entrega

- Recompile a edição web com o manifesto oficial e os argumentos de release da ordem 004, sobre o HEAD com o commit da gerência. Não recompile
  o executável, não publique, não faça push, sem rede. `download.html` deve sair com o sha256 `e5bef68d…`.
- Rode `node src/pnp/pnp-teste.mjs`, o verificador web e o do navegador; inclua o caso da gerência (editar a fórmula e trocar de aba sem
  «Ler e inclinar»: nenhum veredito da fórmula anterior fica apresentado como da nova).
- Entrega curta em `C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\007_CODEX.md`: commit, diff, HEAD compilado, testes, número de
  arquivos e tamanho de `dist-web`. Termine todo o trabalho antes de gravar a entrega.

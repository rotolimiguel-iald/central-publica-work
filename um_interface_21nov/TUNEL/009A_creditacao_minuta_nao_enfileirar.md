# Minuta da custódia — a creditação não é da natureza (NÃO enfileirar sem a palavra do operador)

Vale só se a palavra do operador chegar antes da largada da rodada B da gerência, e só depois da 008 entregue e revisada. Com a largada
avisada, estes itens passam à 009. Um commit só, separado dos da 008; nada mais muda. Redação da gerência (22/11).

1. `web\index.html` l.49: «A execução científica e a creditação pela natureza são atos distintos.» →
   «A execução científica e a creditação são atos distintos.»
2. `src\sealed-art.js` l.63: «Creditação pela natureza em aberto» → «Creditação em aberto».
3. `src\data.js` l.148: `MODEL_FORMALLY_CLOSED  ≠  NATURE_CONFIRMED` → `MODEL_FORMALLY_CLOSED  ≠  CONFIRMED` (só sai `NATURE_`; nenhum token
   do selo e nada do gate muda).

Depois: recompilar a edição web com o manifesto oficial e os argumentos de release da 004; `download.html` com o sha256 `e5bef68d…`; não
recompilar executável, não tocar em `scripts\`, sem rede, sem publicar, sem push; varrer a árvore por natureza/nature junto de credit/confirm
e listar o que sobrou. A entrega diz o commit, o diff e os testes.

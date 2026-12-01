# Itens da futura ORDEM 009 — rascunho da custódia, NÃO enfileirar (22/11/2026)

Só vira ordem depois da 008, sem recompilar durante a rodada B da gerência. A subida de cada item depende da palavra do operador.

## A. O enunciado árabe aprovado

`work\revisao_ar_pnp_22nov\ENUNCIADO_AR_APROVADO_22nov.md` (sha16 `9db0de6f7ce66463`): só o bloco, verbatim, `dir=rtl`; rótulos em EN.
Publicar: pergunta aberta ao operador.

## B. A creditação não é da natureza (achados de 22/11; erro que passou na revisão da custódia e na subida da 007)

1. `web\index.html` l.49 (`boundary`): está no HTML cru de `/um/`, lido por quem não executa script (buscador, leitor de IA).
   Forma da gerência: «A execução científica e a creditação são atos distintos.»
2. `src\sealed-art.js` l.63: «Creditação pela natureza em aberto». O arquivo está publicado em `/um/src/`; na web a arte `summary` não é
   desenhada (fora de `artIds`). Forma proposta, só retirando as duas palavras: «Creditação em aberto» (de acordo da gerência a pedir).
3. `src\domains\summary.svg`: «Modelo formal ≠ creditação da natureza» (duas vezes) e o rótulo V411. Forma da gerência:
   «Modelo formal ≠ creditação»; a versão se regenera do selo. Outras artes de `src\domains\` também trazem V411.
4. A conferir com a gerência: `src\data.js` l.148, a fórmula editorial da edição de computador que liga natureza e creditação num identificador.

## C. A classe do defeito: HTML cru diferente do que o script mostra

Medido no ar (`/um/`, 15 textos `data-copy`): `boundary` difere (o item B1); `selector` sai sem a frase «A rodada integral requer o ambiente
nativo.»; `loading` difere de propósito (estado de carga). O HTML cru passa a trazer os mesmos textos PT do dicionário, e o teste da custódia
passa a comparar os dois em todas as páginas de `/um/`.

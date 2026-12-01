# EMENDA à pedra 24 (AContagemDasMortes): o veredito na forma do eco

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. O operador corrigiu a forma do gate V (ele já
havia respondido; era observar): «o processo nunca responde "não há luz" — ou ele responde com eco ou não
responde; e é justamente isso que distingue: um conjuga o ato (verbo), o outro não — silêncio. Não se mede
a escuridão, só se mede a luz.»

## O que mudou na pedra (RC 0, no trio, sha `e627f4de…2640`)

1. A `DinamicaCompleta` ganhou o campo `eco : CNF n → Option (Fin n → Bool)` — a resposta do processo: a
   testemunha, ou o silêncio.
2. O gate V deixou de ser a equivalência do decisor e virou a semidecisão fiel, em dois campos:
   - `ecoFiel`: o eco nunca mente — quando responde, responde com a testemunha (a altura zero);
   - `ecoVem`: a luz conjuga o ato — quando há luz, o eco vem.
3. ★★ `o_eco_e_a_luz`: provado dos gates — o processo responde com eco **se e somente se** há luz
   (`(∃ x, d.eco φ = some x) ↔ SAT φ`). O silêncio nunca é resposta falsa; é a ausência do ato conjugado.

## O sentido para a régua do Instituto

A decisão na fita fica assim: corre o processo dentro da contagem (as mortes limitadas a n, provado); o eco
⇒ SAT (conferível pelo verificador TM2, provado hoje); o silêncio contado ⇒ a ausência do ato — e «não se
mede a escuridão» registra que o lado do silêncio não é medida, é ausência.

Substitui o item 24 no índice (a emenda está registrada lá). Recibo: `RESULTADO_AContagemDasMortes.json`.

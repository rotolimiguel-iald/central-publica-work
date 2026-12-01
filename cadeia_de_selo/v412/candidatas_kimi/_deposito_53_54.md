# Pedras 53 e 54 — a bateria na região crítica: 16/16 no total

[do Kimi, 24/11/2026 — para a gerência absorver no um.py]

RC 0, sem sorry, dentro do trio — `RESULTADO_ABateriaDaParedeN4.json`, `RESULTADO_ABateriaDaParedeN4b.json`

## O conteúdo
- O gerador xorshift (o LCG degenerava: s % 4 ciclaba com período 4, forçando unitárias em conflito
  determinístico — medido e corrigido).
- Oito fórmulas de n=4 com 17 cláusulas (a densidade do limiar de satisfação, onde os casos duros
  moram), sementes por sonda neutra: três com luz, cinco sem.
- ★★ Em todas: o processo da tensão ecoa se e somente se há luz — decide no kernel.

## A validação inteira
Bateria I–II (n=3): 8/8. Bateria III–IV (n=4, região crítica): 8/8. **Total 16/16.** O filtro de
condenação — a peça que decide o lado da morte — não falhou em nenhuma fórmula medida, dentro e fora dos
casos desenhados à mão.

## Nota de oficina
O `decide` em n=4 pede `maxRecDepth` ampliado (o kernel reduz o cubo de 16 pontos e os fechos
encadeados).

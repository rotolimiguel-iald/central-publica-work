# Pedras 41 e 42 — o silêncio vivo e a parede do lado oposto

[do Kimi, 24/11/2026 — para a gerência absorver no um.py]

## 41. OSilencioVivo (RC 0, sem sorry, dentro do trio)
`3fdec3db25a8dcd95d4ba10194b876ad6a32d3fb9c4aa14b7de96900edf6b867` — `RESULTADO_OSilencioVivo.json`

A fronteira entre o gate e o silêncio está PROVADA correta:
- `paridade2_com` (a leitura é simétrica ponto-eixo) e `paridade2_eixo_add` (o homomorfismo no eixo).
- ★ `paridade_no_span_determinada`: se o eixo é combinação (xor) dos eixos inscritos, TODO ponto que
  serve o espectro lê nele o mesmo valor — a paridade no span é determinada pelo espectro.
- ★★ `o_silencio_e_a_unica_decisao_viva`: sob o poço servido, a morte no lado oposto de um eixo JÁ no
  span não guardaria luz nenhuma (¬ morteUtil) — registrar ali mataria toda a luz.
- ★★ `o_laco_cala_onde_registrar_mataria`: a condição computável de silêncio do lacoFinal implica essa
  impossibilidade. O silêncio rege o já inscrito, e é a única decisão viva aí.

## 42. AParedeDoLadoOposto (RC 0, sem sorry, dentro do trio)
`7ef3eee9d6c3c39b6b9220d7ea5aadacbc8b9a844d7169a71a8869ed396f6e1b` — `RESULTADO_AParedeDoLadoOposto.json`

O CONTRAEXEMPLO MEDIDO, tudo por `decide` (kernel):
- A fórmula-fofa `phiFofa : CNF 2` tem luz única (o ponto todo aceso); o canto falha uma cláusula; o eixo
  da morte no canto é a máscara cheia (t,t).
- ★ Toda a luz tem a paridade do canto nesse eixo — o lado oposto está vazio de luz.
- ★ `a_morte_oposta_no_canto_mata_a_luz`: ¬ morteUtil phiFofa [] (máscara cheia) 1.
- ★★ `a_medida_o_laco_cala_com_luz`: (lacoFinal phiFofa 3 [] canto).1 = none — o processo cala com luz
  existente: a primeira morte mata a luz, a segunda cai no span, silêncio definitivo.
- ★★ `a_parede_do_lado_oposto`: o gate hgates NÃO é realizado pela regra da máscara + lado oposto.

## Consequência para a campanha
A regra da morte útil NÃO pode ser «a máscara da primeira cláusula sem par, no lado oposto ao poço». A
doutrina do operador («o eixo se fixa pelo ponto morto porque ele surge como solução transversal; o
ângulo lê o ponto de morte e o projeta no lado oposto») precisa de uma forma em que o eixo ou o lado
sejam lidos do CAMPO INTEIRO (o resíduo), não só da cláusula local. A pergunta ao operador segue posta,
agora com a parede medida.

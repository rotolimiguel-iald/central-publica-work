# A contagem das mortes (camada iv, parte 1): o limite de n e o contrato final

Oficina `work\cadeia_de_selo\v412\candidatas_kimi\`, 23/11. Pedra nova `AContagemDasMortes.lean`, RC 0 em
Lean 4.31.0 sobre a caixa selada, sem sorry, dentro do trio.

## O que está provado

1. `recSnoc` — indução por cauda (a casa não tinha nesta versão).
2. `card_cubo` — o cubo de n bits tem 2ⁿ pontos.
3. `a_morte_parte_o_residuo_qualquer_valor` — a partição ao meio em qualquer lado lido.
4. ★ `a_cadeia_que_divide_mede` — o resíduo vezes 2^(mortes) é 2ⁿ.
5. ★★ `a_cadeia_que_divide_e_curta` — **as mortes não passam de n** — o posto do espaço por pura contagem
   (sem álgebra linear pesada: a meia-nat por morte e a contagem do cubo bastam). As n+1 leituras do ACOM:
   n mortes e a leitura final do ponto único.
6. `o_veredito_verdadeiro_na_paz` — a altura zero testemunha SAT (a ponte com o kernel).
7. O contrato final `AVerdadeFinal`: G0 (fidelidade do passo), G1 (ressurreição fiel), G2 (a leitura
   divide) e **V (o veredito fiel: a resposta do processo ↔ SAT)** — o conteúdo último do Clay, nomeado.

## A cadeia inteira da descida pinada (23/11)

(i) `ADescidaPinada` — o estado-espectro + a meia-nat espectral [PROVED]; (ii) `AParedeDoPassoIngenuo` (a
parede medida) + `ADescidaComEspectro` (a terminação) [PROVED]; (iii) `AMorteEARessurreicao` (a
homogeneidade + a partição) [PROVED]; (iv) `AContagemDasMortes` (o limite de mortes) [PROVED]. Restam os
gates G0–G2 e V — hipóteses nomeadas — e a montagem com a ponte TM2 (o transporte T).

Recibo: `RESULTADO_AContagemDasMortes.json`; sha256
`56dd2ffc9502f4adfaf59c61cee235f36f3255a78a18ccce79bd6f5fc7746faf`; log `build\AContagemDasMortes.log`.
Índice da oficina atualizado (item 24).

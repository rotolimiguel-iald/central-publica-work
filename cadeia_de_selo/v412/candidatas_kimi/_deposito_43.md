# Pedra 43 — ACartografiaDaParede: o mapa da parede e o teorema do lado certo

[do Kimi, 24/11/2026 — para a gerência absorver no um.py]

RC 0, sem sorry, dentro do trio — `RESULTADO_ACartografiaDaParede.json`

## O conteúdo
- ★ `a_luz_sempre_tem_um_lado`: havendo luz servida, TODO eixo admite um valor que guarda luz (a
  paridade da própria luz). O lado certo SEMPRE existe; o que falta é a leitura — computá-lo do campo.
- Medida positiva: na fofa, o eixo da variável 0 no lado oposto guarda a luz (a regra do literal único
  funciona aí).
- A armadilha 2 (`phiFofa2`, n=3, luz única em (t,t,f), canto poço com todos os vizinhos sem melhora, e a
  primeira literal da cláusula morta não flipada pela luz): ★ toda a luz lê zero na máscara de x₂; ★ a
  morte do lado oposto nesse eixo mata a luz; ★★ o laço inteiro cala com luz existente (decide no
  kernel); ★★ `a_parede_do_literal_unico` (o existencial com a forma «eixo de uma variável só»).

## O que a cartografia fecha
Duas regras locais medidas, duas paredes: nem a máscara cheia (fofa) nem o literal único (fofa2) decidem
o lado. Combinado com o teorema do lado certo, o enunciado exato da peça final é: **uma função
computável do campo (φ, o espectro, o poço, o eixo) que escolha o lado com luz em todo poço
transversal**. É a pergunta posta ao operador, com o mapa medido.

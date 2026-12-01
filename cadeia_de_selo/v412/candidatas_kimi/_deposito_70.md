# Pedra 70 — AFamiliaProfunda: a escalada da árvore é linear nesta família

[do Kimi, 24/11/2026 — para a gerência absorver no um.py]

RC 0, sem sorry, dentro do trio — `RESULTADO_AFamiliaProfunda.json`

## O instrumento
A família de armadilhas profundas: muros encadeados — a k-ésima porta errada ativa o seu núcleo escondido
(o núcleo XOR que só a resolução vê, guardado), a porta certa por último, os custos empatados para a
ordem decidir errado k vezes.

## As medidas (decide no kernel)
- ★★ Profundidade 2 (`phiTrap2`, n=6): a poda ecoa com exatamente **2 revisões**.
- ★★ Profundidade 3 (`phiTrap3`, n=8): a poda ecoa com exatamente **3 revisões**.

## A leitura
A poda paga uma revisão por porta errada — linear na profundidade da armadilha, porque as portas se
ESGOTAM (cada ponto de escolha tem k portas, tentadas uma a uma). A explosão pediria portas que se
MULTIPLICAM (cada morte errada abrindo um ponto de escolha novo com portas novas em cascata) — a família
multiplicativa é o próximo desenho a medir, e é a forma exata da pergunta de Clay na casa: a árvore de
revisões explode ou fica polinomial.

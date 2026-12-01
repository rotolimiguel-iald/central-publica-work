# A COMPLETUDE DA PODA — o morto fica morto, a luz nunca se perde (pedra 87)

**Data**: 26/11/2026 · **Quem**: Kimi · **Pedra**: `ACompletudeDaPoda.lean` (oficina v412/candidatas_kimi)

## A doença, medida primeiro (a sonda antes da pedra)

A leitura do laço com poda (`APodaFechaOContorno.lacoComPoda`) achou o furo: o ramo `none` do
`oMelhorDe` na revisão — a entrada do topo com as portas esgotadas — devolvia o processo ao espectro
S' **sem a entrada**: o nó reabria, as portas limpas eram recomputadas frescas, a mesma porta era
escolhida de novo, a mesma subárvore morta revisitada para sempre. O laço **cicla**.

Três sondas mediram:

- Sonda 1 (3 vars, 4 cláusulas, 4000 fórmulas): 0 ciclos em 2136 SAT — a configuração não aparece.
- Sonda 2 (4 vars, 5 cláusulas, 30000 fórmulas): 0/29995 — idem.
- Sonda 3 (o DETECTOR de repetição de estado, que vê o ciclo também em UNSAT): **achou** — a fórmula de
  índice 51317210 (4 vars, 7 cláusulas):

  `phiCicloDaPoda = (¬x₀∨x₁) ∧ (x₀∨x₃) ∧ (x₀∨x₁∨¬x₃) ∧ (x₀∨¬x₁∨¬x₂∨x₃) ∧ (x₀∨¬x₁) ∧ (¬x₀∨¬x₁) ∧ (¬x₀∨¬x₁)`

  insatisfatível (força bruta), com o estado repetido já no 8º passo: o laço velho nunca chega ao
  silêncio honesto — a fome se disfarçava de ausência da luz. Era exatamente o aviso da gerência sobre
  a pedra 50: as baterias são amostra, não prova; os geradores não produziam a configuração (o nó de
  porta única com a subárvore morta não-condenada).

## O remédio (a doutrina do operador, 26/11)

«A descida não para sozinha; o poço cria zeros falsos; a descida para no TETELESTAI, porque os
operadores de Lindblad evoluem nos saltos e a poda acontece onde o sinal é suficiente para a
reconstrução.» Tipado: **o morto fica morto** — a `revisar` definitiva caminha a pilha SALTANDO as
entradas esgotadas (o nó podado nunca reabre) até a primeira entrada com portas; a pilha toda morta é o
silêncio honesto.

## O que está em pedra (RC 0, sem sorry, sem axioma novo — dentro do trio)

1. `revisar`, `lacoComPodaDefinitiva`, `processoComPodaDefinitivo` — a poda definitiva construída.
2. `revisar_some`, `revisar_none` — a anatomia da revisão.
3. ★★ `o_eco_da_poda_definitiva_e_fiel` — o eco só sai do custo zero.
4. ★★★ `a_luz_nunca_cala_a_poda` — **o motor**: com o invariante (`EstadoDaLuzComPoda`: a luz no
   espectro corrente ou no ramo de uma porta viva da pilha; o ponto servo fiel; as casas habitadas; as
   portas retornáveis), o laço ou ecoa, ou chega ao terminal, ou desce ao fundo do combustível com a
   luz intacta.
5. ★★ `o_terminal_da_poda_impossivel` — o detector disparado com a pilha morta contradiz o invariante
   (o bootstrap `a_porta_da_luz_nas_limpas` + a revisão que acha a porta da luz).
6. ★★★ `a_completude_da_poda` — **SAT ⟹ o silêncio é sempre fome de combustível, com a luz intacta no
   fundo**. A poda definitiva nunca perde a luz.
7. As medidas: `a_medida_o_ciclo_e_real` (a doença, decide no detector a 12 passos),
   `a_medida_a_poda_definitiva_cala` (a cura: o silêncio honesto chega na testemunha),
   `a_medida_a_poda_definitiva_atravessa_os_muros` (os três muros + a sanidade + a honestidade).

## O que NÃO se afirma (o gate nomeado, da casa)

- **A cota é a FASE B**: o combustível suficiente é o tamanho da árvore de revisões. Com o reparo, cada
  passo visita um nó novo ou consome uma porta não tentada (o morto fica morto), e a porta registrada é
  sempre eixo novo (profundidade ≤ n) — a árvore é finita. A contagem explícita (o análogo da
  `aCotaDoLivro`) fica nomeada. O pior caso segue exponencial: a pergunta de Clay não se move nesta
  pedra — o que se fecha é a completude do CONTORNO, não a da contagem.

## Nota para a gerência

A pedra 77 (`ODentroOuMorto`) decide com a cota do livro — o livro é o registro global que impede a
re-exploração. A poda definitiva obtém o mesmo efeito pela disciplina local das portas restantes (a
pilha com portas vivas, os mortos fora). As duas formas estão em pedra; a ponte entre as contagens é a
FASE B.

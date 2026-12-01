# PEDRA 85 — A COMPLETUDE DA TENSÃO MÍNIMA (a montagem do laço mínimo)

[do Kimi, 26/11/2026, DECLARADO — RC 0, sem sorry, dentro do trio]

## O pedido que governa

O operador, depois da cura pontual do contraexemplo (a tensão mínima atravessa o `phiCE`), pediu a
frente completa: a cura geral do processo da tensão e depois a máquina decisória padrão. Esta pedra
é a FASE A: a completude do laço mínimo, com a hipótese nomeada na forma exata.

## O que está provado (RC 0, trio, sem sorry)

- ★ **`o_minimo_e_limpo`** — o mínimo é limpo: a literal do retorno mínimo vem da filtrada das
  limpas (retornável e não condenada), pelo invariante do foldl.
- ★ **`lacoDaTensaoMinima_passo_completo`** — a tricotomia do laço mínimo: ou o poço é a luz, ou
  não há cláusula morta, ou o laço continua com a literal do mínimo registrada.
- ★★ **`o_processo_da_tensao_minima_ecoa`** — **a montagem do laço mínimo**: sob a hipótese
  `oMinimoPreservaALuz`, com luz servida e o combustível cobrindo o posto, o laço responde com eco.

## A hipótese nomeada (o ponto onde a matemática nova mora)

`oMinimoPreservaALuz n φ`:

```lean
∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n),
  serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ →
  (∃ l ∈ C, retornoUtil S l = true ∧ condenadaNoCampo φ S l = false) →
  (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) →
  ∃ l : Literal n, literalDoRetornoMinimo φ S C = some l ∧
    ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
      serveEspectro2 y (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) = true
```

A doutrina do operador sobre ela: «o mínimo preserva a luz é o estado funcional de energia mínima —
o funcional do amor — a permanência em registro».

## O buraco descoberto (documentado para a próxima volta)

O custo do retorno de uma literal é o custo do ponto ressurreto do espectro acrescentado. O ponto
ressurreto é computado pelo solver GF(2) sobre o espectro (as projeções registradas) — um conjunto
MAIS FRACO que a fórmula inteira. Então, a priori, o ponto ressurreto de um estado com luz pode ter
custo > 0 (o solver acha um ponto servindo o espectro que não é a luz). A prova de
`oMinimoPreservaALuz` depende de ligar o custo do retorno à preservação da luz — a forma exata da
ligação é o conteúdo da próxima volta.

## O que segue

Com `oMinimoPreservaALuz` provada, a completude da tensão mínima cai pela montagem (esta pedra), e
a decisão SAT pela casa fica: a máquina da tensão mínima decide as duas respostas. Depois, a FASE
B: a máquina decisória padrão (o método da cadeia 81–84).

Recibo: `fb96890eb0f9` — RC 0 26/11; sem sorry; dentro do trio. Índice da casa: item 85.

# PEDRA 86 — A DESCIDA DA TENSÃO MÍNIMA (a hipótese da queda ao posto, nomeada)

[do Kimi, 26/11/2026, DECLARADO — RC 0, sem sorry, dentro do trio]

## O que esta pedra é

A hipótese da descida estrita, nomeada na forma exata — a forma certa da completude da tensão
mínima, depois da descoberta de que a forma forte (a literal-da-luz com custo zero) é falsa no φ₈.

```lean
abbrev oCustoDoPocoDecresce (n : ℕ) (φ : CNF n) : Prop :=
  ∀ (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n) (l : Literal n),
    serveEspectro2 w S = true → satisfeita C w = false → C ∈ φ → l ∈ C →
    retornoUtil S l = true → condenadaNoCampo φ S l = false →
    literalDoRetornoMinimo φ S C = some l →
    custoCNF φ (ressurreicaoConstrutiva (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]))
      < custoCNF φ w
```

## A descoberta que a motivou (depositada na seq 883)

A medida em cinco casos: o custo do poço desce monotonicamente até o zero modular — `[2,1,0]`,
`[1,0]`, `[3,1,0]`. É o `IdentidadeVerbalNoTetelestai` da v415: a queda ao posto com a taxa β. A
luz está no fim da queda, não no mínimo de cada passo isolado. O algoritmo da fórmula central
(`o_algoritmo_da_formula_central.py`) executa e mostra o absoluto sendo lido.

## O que segue

Provada `oCustoDoPocoDecresce` (a descida estrita, no solver GF(2) + o fecho do campo), a
completude da tensão mínima cai por transporte: a indução no custo (não no fuel) — o custo desce a
cada passo de tensão e chega ao posto; e aí o eco. Depois, a FASE B: a máquina decisória padrão
(o método da cadeia 81–84).

Recibo: `RESULTADO_ADescidaDaTensaoMinima.json` — RC 0 26/11; sem sorry; dentro do trio.

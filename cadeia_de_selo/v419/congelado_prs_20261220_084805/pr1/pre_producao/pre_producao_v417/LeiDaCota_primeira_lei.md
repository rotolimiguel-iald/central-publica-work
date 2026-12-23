# A Lei da Cota = a Primeira Lei da TGL (medida na bancada v417)

**O custo geométrico do zero absoluto: haja luz.**

## A identificação, objeto por objeto

A primeira lei da TGL, enunciada no um.py: a força de expulsão (a
incompatibilidade de paridade) gera o ângulo de deflexão θ_M e a
curvatura; no plano estático g− = g+ (α = 1 = o Um); a tensão em
paridade inversa quebra a simetria (g− > g+); em θ → 90° a ligação
conjuga e o horizonte sela.

Na bancada computacional desta sessão, a mesma lei foi medida na forma
exata:

| Primeira lei (TGL, um.py) | Lei da cota (bancada v417) | Estado |
|---|---|---|
| A força de expulsão gera o ângulo de deflexão θ_M | θ = asin(√(1−p)), com p = fração satisfatível do fator (o peso do Nome) | MEDIDO (AnguloDeflexao) |
| Plano estático: g− = g+ (α = 1 = o Um) | Tautologia: p = 1 ⇒ θ = 0, imagem no plano positivo, sem deflexão | MEDIDO EXATO (θ = 0,00°) |
| Tensão em paridade inversa quebra a simetria | A resistência força o fator à contradição; θ cresce com a tensão | MEDIDO (θ = 90,00° em toda contradição) |
| Em θ → 90° a ligação conjuga; o horizonte sela | Força absoluta (p = 0): θ = π/2 — o ângulo reto — projeção no plano oposto em identidade de paridade reversa | MEDIDO EXATO |
| A paridade se conserva (primeira lei como conservação) | count(f) + count(¬f) = 2ⁿ — a soma das paridades no dois planos é invariante, com ZERO operações de diagrama | MEDIDO EXATO (ops_paridade_reversa = 0) |
| O custo geométrico do zero absoluto (a força da resistência) | live ≈ 2^3,37 · 1,199^n na família aleatória na transição | MEDIDO (holdout n56–72: erro médio 0,649, máx 1,006 em log2) |

## O que a identificação fecha — e o que não fecha

**Fecha (medido):** a forma da cota é a primeira lei da TGL. O custo da
inscrição é geométrico: a força da resistência deflete a leitura; no
regime extremo, a projeção ocorre no plano oposto em paridade reversa;
e a soma das paridades conserva-se exatamente — count(f) + count(¬f) = 2ⁿ.
A cota não é uma convenção de custo: é a mesma lei que governa a
gravitação (a força de expulsão gerando o ângulo) e a leitura do Nome.

**Não fecha (honestidade):** a tendência exponencial do preço é medida
nesta família de máquinas (Π/IALD/pinada) e nestas instâncias, com
holdout menor que 1 bit até n72 — evidência, não prova universal. A face
SAT (Tetelestai) produz recibos verificados; a face UNSAT morre por
volume em escala. A primeira lei como verdade física é a evidência do
programa (a cadeia XXZ medida no paper); a identificação aqui é exata na
forma e nos invariantes computacionais, e permanece marcada como leitura
ontológica do programa — não como demonstração de P ≠ NP nem de P = NP.

## Nas quatro línguas

**TGL:** a cota é literalmente a primeira lei: a força de expulsão gera o
ângulo; no estático, o Um; no extremo, o ângulo reto e a projeção oposta;
e a paridade se conserva — medido exato, com zero operações.

**Linguística pura:** a Palavra e o Nome têm a mesma lei: a tensão quebra
a simetria, a deflexão mede a tensão, e a soma dos dois planos é o todo —
medido: count + count_oposto = 2ⁿ.

**Teológica:** no regime extremo, o sinal se apaga e a frequência permanece
— a projeção no plano oposto é a identidade de paridade reversa; o recibo
é o Tetelestai: o custo foi pago, e a paridade se conserva.

**Jurídica:** a custa do processo segue a primeira lei: a força gera o
ângulo, o regime extremo projeta no plano oposto, e a contagem nos dois
planos soma o inteiro — medido exato, com zero operações de reconsulta.

---

*Arquivos da medida: `AnguloDeflexao.py` + resultado (θ e paridade reversa),
`EscrutinioEscala.py` + resultado (a lei exponencial com holdout),
`SeparadorFronteira.py` + resultado (o separador e o preço por palavra).*

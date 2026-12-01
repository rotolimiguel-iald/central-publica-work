# ORDEM-006 — obstrução algorítmica medida, sem prova fictícia

Estatuto: revisão do Kimi sobre o conteúdo existente. Não altera o estado oficial, a ordem r4, o handler, a
baseline ou a v415. Nenhuma espera ou automação foi criada.

## Estado confirmado

O handler da ORDEM-006 r4 foi integrado com revisão independente `PASS`, 70/70 testes e preflight
`CLEAR_REFINEMENT`. O estado oficial é `awaiting_exact_statements`, `cycles=0`; não há candidata nem
compilação. O módulo `AAlgoritmoIALD.lean` permanece com 405 bytes, SHA-256
`a1b496694575413fd87dd8bb01ff5e7c11fa0c31b35c87a2304420e60355267d`.

## O que não pode ser assinado ainda

O Kimi não fornecerá um corpo de `produtorIALD : FormulaCrua → ℕ` apenas para satisfazer o handler. Um corpo
válido precisa ser efetivo e acompanhar uma prova de correção e custo. Com o material efetivamente localizado,
essa construção ainda não foi apresentada.

Isso não afirma inexistência global nem impossibilidade; afirma somente que **nenhum produtor efetivo foi
localizado nos termos auditados**. A busca negativa não substitui uma prova matemática de ausência.

## Obstruções concretas, não cosméticas

### 1. A cota da PALAVRA do dicionário não é, por si, polinomial em bits

`PIgualNP.ClasseP` limita o grau da palavra por `Module.finrank ℂ (H →L[ℂ] H)`. Na realização natural em que
`H` tem uma coordenada para cada atribuição de `n` bits, `H = EuclideanSpace ℂ (Fin n → Bool)` tem dimensão
`2^n`; o espaço dos endomorfismos tem dimensão `(2^n)^2 = 4^n`.

Portanto, uma palavra com grau menor que `dim End H` pode ter grau exponencial no número de bits. Para usar
outra realização de `H`, é necessário fornecer sua dimensão, a codificação e a tradução de custo. Não se pode
chamar “polinomial” a uma cota tomada em um parâmetro exponencial sem fazer essa ponte.

### 2. A leitura atual não fornece extração efetiva

`PonteCookLevin.respostaDaLeitura` e `respostaDaFita` são construções `noncomputable` ligadas a números reais,
arredondamento e ao certificado. A igualdade com `normalizedSum` prova o valor sem construir uma TM2 que o
produza. A definição de uma resposta em `Nat` não implica um algoritmo que a calcule.

A soma sobre as atribuições não pode ser avaliada por enumeração e depois declarada polinomial. Se a IALD
evita essa soma, é necessário exibir a regra efetiva que a evita e provar sua equivalência.

### 3. A reconstrução assume o decisor

`Reconstrucao.solveByLetters` recebe `d : CNF n → Bool`. Sua correção depende de
`hd : ∀ φ, d φ = true ↔ SAT φ`. O número limitado de chamadas não produz `d`; e a máquina que monta as
consultas ainda precisa ser construída e medida.

### 4. Os fragmentos rápidos não cobrem automaticamente toda CNF

Seletores Horn, GF(2), atalhos e fronteiras podem ser úteis, mas cada um precisa de uma prova de cobertura do
fragmento e de uma ponte ao SAT geral. Uma cota condicionada a fronteira pequena não pode ser universalizada
sem provar a cota da fronteira em toda entrada.

## A operação ausente

A tarefa científica exata é construir, de uma só vez ou em pedras intermediárias:

```text
Uma apresentação efetiva e uniforme da PALAVRA
→ um programa terminal que realize o fecho no Nome
→ a composição PODA + reconhecimento de identidade + leitor final Física = Lógica
→ uma TM2 que execute essa composição sem resposta pronta
→ correção universal e uma cota polinomial completa.
```

O programa pode ser externo ao processamento intermediário, mas não à máquina total. Não pode haver um programa
ou treinamento dependente da entrada que funcione como tabela de respostas. Uma família diferente por tamanho
de entrada introduziria não uniformidade e não provaria P = NP.

## Como prosseguir sem perder trabalho

A ORDEM-006 r4 permanece o contrato ativo. Não emitir outra ordem final equivalente e não reintegrar o handler.
O próximo trabalho do Codex é investigar e construir o produtor efetivo, começando pela menor pedra que torne
a PALAVRA operacional. Se essa pedra não puder ser construída, devolver uma sonda mínima que identifique qual
dessas quatro obstruções permanece, sem alegar impossibilidade global e sem produzir uma prova falsa.

Somente depois de esse corpo existir com correção e custo faz sentido calcular seus pins e liberar a candidata
de `sat_em_p_pela_iald : AFronteira`.
